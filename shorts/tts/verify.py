"""합성한 목소리가 대본대로 읽혔는지 받아쓰기로 확인 (2026-11-11 사용자 지시: 음성 되풀이·빠짐 0곳이 될 때까지 렌더 안 함).

오픈AI 편에서 Typecast 가 긴 덩어리(1,500자 넘게)를 읽다가 앞 문장 끝을 한 번 더 읽거나 문장을 통째로 빼먹은 곳이 6곳 나옴.
자막은 대본대로 나오니 눈으로는 안 보임 → 소리를 받아쓰기(faster-whisper, 이 기계에 받아 둔 모델)해서 대본 글자와 맞댐.

check(wav, text) → {"ok": bool, "ratio": 0~1, "issues": [{"op", "ref", "hyp"}]}
  - 글자만 남겨(띄어쓰기·문장부호 빼고) 맞대고, 8글자 넘게 어긋난 곳(되풀이·빠짐·엉뚱한 말)을 문제로 봄.
  - 숫자 읽기 차이('다섯 개' ↔ '5개') 같은 짧은 차이는 문제로 보지 않음.
받아쓰기 모델이 없으면 확인을 건너뛰고 ok=None 을 돌려줌 (조용히 통과시키지 않고 호출한 쪽이 알림).
"""

from __future__ import annotations

import difflib
import re
from functools import lru_cache
from pathlib import Path

MIN_BAD = 8                       # 이 글자 수보다 길게 어긋나면 되풀이·빠짐으로 봄


def norm(s: str) -> str:
    """글자만 (한글·영문·숫자). 쉼표 숫자 1,750 → 1750."""
    return re.sub(r"[^0-9A-Za-z가-힣]", "", s.replace(",", ""))


@lru_cache(maxsize=1)
def _model():
    from faster_whisper import WhisperModel
    for name in ("mobiuslabsgmbh/faster-whisper-large-v3-turbo", "small"):
        try:
            return WhisperModel(name, device="cpu", compute_type="int8", cpu_threads=4)
        except Exception:
            continue
    raise RuntimeError("받아쓰기 모델을 열 수 없음")


def transcribe(wav: str | Path) -> str:
    import numpy as np
    from scipy.io import wavfile
    from scipy.signal import resample_poly
    sr, y = wavfile.read(str(wav))
    y = y.astype(np.float32) / (32768.0 if y.dtype == np.int16 else 1.0)
    if y.ndim > 1:
        y = y.mean(1)
    if sr != 16000:
        from math import gcd
        g = gcd(sr, 16000)
        y = resample_poly(y, 16000 // g, sr // g).astype(np.float32)
    segs, _ = _model().transcribe(y, language="ko", beam_size=5, condition_on_previous_text=False, vad_filter=False)
    return " ".join(s.text.strip() for s in segs)


GLUE = 3                          # 어긋난 곳 사이에 같은 글자가 이만큼 이하로만 끼면 한 덩어리로 봄


def compare(ref: str, hyp: str) -> dict:
    """어긋난 곳을 덩어리로 묶어 셈. 틀린 말과 맞는 말이 '이었'처럼 몇 글자를 같이 가지면 difflib 이 어긋난 곳을 잘게 쪼개
    8글자 기준을 못 넘던 것(2026-11-11 오픈AI 5:43 '정말 미리 계산할 [좋아지더라는 관찰이었습니다]'를 놓침)을 막음."""
    a, b = norm(ref), norm(hyp)
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    ops = sm.get_opcodes()
    groups, cur = [], None
    for k, (op, i1, i2, j1, j2) in enumerate(ops):
        if op != "equal":
            if cur is None:
                cur = [i1, i2, j1, j2, 0, 0]
            cur[1], cur[3] = i2, j2
            cur[4] += i2 - i1; cur[5] += j2 - j1
        elif cur is not None and (i2 - i1) > GLUE:
            groups.append(cur); cur = None
    if cur is not None:
        groups.append(cur)
    issues = []
    for i1, i2, j1, j2, na, nb in groups:
        if max(na, nb) > MIN_BAD:
            issues.append({"op": "replace" if na and nb else ("delete" if na else "insert"),
                           "ref": a[max(0, i1 - 6):i2 + 6], "hyp": b[max(0, j1 - 6):j2 + 6]})
    return {"ok": not issues, "ratio": round(sm.ratio(), 3), "issues": issues, "hyp": hyp}


def check(wav: str | Path, text: str) -> dict:
    try:
        hyp = transcribe(wav)
    except Exception as e:                                         # 모델이 없거나 열 수 없음 → 확인 못 함
        return {"ok": None, "ratio": None, "issues": [], "error": str(e)[:120]}
    return compare(text, hyp)


def timing_gaps(wav: str | Path, words: list[dict], min_gap: float = 1.0, voiced: float = 0.35) -> list[dict]:
    """Typecast 낱말 시각의 '빈틈'에 말소리가 들어 있으면 끼어든 말(되풀이·엉뚱한 구절)로 봄 (2026-11-12 앤트로픽 쇼츠 3:
    '이만큼 … 만들었습니다' 사이 1.9초에 '같은 계열 페이블 이만큼 만들었습니다'가 끼었는데, 덩어리 전체 받아쓰기는 놓침).
    빈틈 = 이웃한 두 낱말 사이 min_gap 초 이상. 그 안에 말소리 크기(20ms 창 RMS −26 dBFS 이상)가 voiced 초 넘게 있으면 문제
    (숨소리는 −27 dB 아래라 통과 — 오픈AI 17번 덩어리 'o1입니다' 뒤 숨으로 확인)."""
    import subprocess
    import numpy as np
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(wav), "-ac", "1", "-ar", "16000", "-f", "s16le", "-"],
                         capture_output=True).stdout
    a = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    out = []
    for w0, w1 in zip(words, words[1:]):
        g0, g1 = float(w0["end"]) + 0.12, float(w1["start"]) - 0.12      # 낱말 끝·시작의 꼬리는 뺌
        if float(w1["start"]) - float(w0["end"]) < min_gap or g1 <= g0:
            continue
        seg = a[int(g0 * 16000):int(g1 * 16000)]
        if len(seg) < 320:
            continue
        fr = seg[: len(seg) // 320 * 320].reshape(-1, 320)
        db = 20 * np.log10(np.sqrt((fr ** 2).mean(axis=1)) + 1e-9)
        v = float((db > -26).sum()) * 0.02
        if v >= voiced:
            out.append({"op": "gap", "ref": f"{w0['text']} … {w1['text']}",
                        "hyp": f"{w1['start'] - w0['end']:.1f}초 빈틈에 말소리 {v:.1f}초", "at": round(float(w0["end"]), 2)})
    return out
