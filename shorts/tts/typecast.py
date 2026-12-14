"""Typecast 한국어 내레이션 — 대본 전체를 한 번에 읽히고 낱말별 시각까지 받음 (자막·장면 자르기용).

키:   환경 변수 TYPECAST_API_KEY  (또는 config.yaml 의 api_keys.typecast). 키를 대화창에 붙여 받지 말 것.
목소리: TYPECAST_VOICE_ID 또는 에피소드가 정한 voice. 기본 '수호'(2026-11-09 사용자 지시, 젊은 남성 다큐 목소리, 속도 1.0 ≈ 초당 7.4음절).
      그 전에 만든 편은 '필재'(중년 남성 라디오 톤, 속도 1.05~1.15)로 고정 — 에피소드에 voice 를 적어 둠.
API:  POST https://api.typecast.ai/v1/text-to-speech/with-timestamps  (ssfm-v30, 한국어 kor)
      output.remove_silence_ms = 남길 쉼 길이(ms) → 쇼츠처럼 쉼 없이 빠르게, 시각은 처리된 소리에 그대로 맞음
같은 문장·설정은 output/.../voice/ 에 저장해 두고 다시 써서 크레딧이 또 나가지 않음.
"""

from __future__ import annotations

import base64
import hashlib
import json
import os
from pathlib import Path

import requests

API = "https://api.typecast.ai"
PILJAE = "tc_68257f68bc6e3c161ab5078d"               # 필재 (Piljae) — 2026-11-09 이전 편
SUHO = "tc_656825f6e05ddffee8b0ef5e"                 # 수호 (Suho, 젊은 남성 · Documentary) — 새 편 기본
DEFAULT_VOICE = SUHO
TEMPOS = {SUHO: 1.0, PILJAE: 1.1}                    # 목소리별 기본 속도 (사용자 선택: 수호 1.0 = 같은 문장 7.4음절/초, 필재 1.1 = 6.8)
MODEL = "ssfm-v30"


class TypecastError(RuntimeError):
    pass


def api_key() -> str:
    key = os.environ.get("TYPECAST_API_KEY", "").strip()
    if not key:
        try:
            from ..config import load_config
            key = ((load_config().get("api_keys") or {}).get("typecast") or "").strip()
        except Exception:  # noqa: BLE001
            key = ""
    return key


def synth(text: str, out_dir: Path, voice: str | None = None, tempo: float = 1.1, keep_silence_ms: int = 140,
          prev: str = "", nxt: str = "", lufs: float = -16.0) -> dict:
    """문장(들) → {path, text, words:[{text,start,end}], end}. 같은 요청은 저장해 둔 결과를 씀 (그땐 키가 없어도 됨)."""
    voice = os.environ.get("TYPECAST_VOICE_ID") or voice or DEFAULT_VOICE
    body = {"voice_id": voice, "text": text, "model": MODEL, "language": "kor",
            "prompt": {"emotion_type": "smart", **({"previous_text": prev} if prev else {}),
                       **({"next_text": nxt} if nxt else {})},
            "output": {"audio_format": "wav", "audio_tempo": tempo, "remove_silence_ms": keep_silence_ms,
                       "target_lufs": lufs}}
    h = hashlib.sha1(json.dumps(body, ensure_ascii=False, sort_keys=True).encode()).hexdigest()[:12]
    out_dir.mkdir(parents=True, exist_ok=True)
    wav, meta = out_dir / f"tc_{h}.wav", out_dir / f"tc_{h}.json"
    if not (wav.exists() and meta.exists()):
        key = api_key()
        if not key:
            raise TypecastError("TYPECAST_API_KEY 가 없습니다")
        print(f"   목소리 만드는 중 (Typecast, {len(text)}자)…")
        r = requests.post(f"{API}/v1/text-to-speech/with-timestamps", params={"granularity": "word"},
                          headers={"X-API-KEY": key, "Content-Type": "application/json"}, json=body, timeout=300)
        if r.status_code in (401, 403):
            raise TypecastError("Typecast 키가 틀렸거나 권한이 없습니다 (새 API 키인지 확인)")
        if r.status_code == 402:
            raise TypecastError("Typecast 크레딧이 부족합니다")
        if r.status_code >= 400:
            raise TypecastError(f"Typecast 오류 {r.status_code}: {r.text[:300]}")
        d = r.json()
        wav.write_bytes(base64.b64decode(d["audio"]))
        words = [{"text": w["text"], "start": float(w["start"]), "end": float(w["end"])} for w in d.get("words") or []]
        meta.write_text(json.dumps({"text": text, "voice": voice, "words": words}, ensure_ascii=False), encoding="utf-8")
    m = json.loads(meta.read_text(encoding="utf-8"))
    return {"path": str(wav), "text": m["text"], "words": m["words"],
            "end": max((w["end"] for w in m["words"]), default=0.0)}


def _verified(r: dict, txt: str, out_dir: Path, k: int, n: int, kw: dict, prev: str, nxt: str) -> dict:
    """덩어리 하나를 받아쓰기로 확인 → 문제가 있으면 맥락을 바꿔 다시 합성 (결과는 tc_<h>.verify.json 에 저장해 다시 안 돌림)."""
    from . import verify as V
    tries = [(prev, nxt), (prev[-100:], ""), ("", nxt[:100]), ("", "")]
    for attempt, (p2, n2) in enumerate(tries):
        if attempt:
            for srv in range(4):                                   # 서버 500 은 잠깐 쉬었다 같은 요청을 다시
                try:
                    r = synth(txt, out_dir, prev=p2, nxt=n2, **kw)
                    break
                except TypecastError as e:
                    if srv == 3 or "크레딧" in str(e) or "키가" in str(e):
                        raise
                    print(f"   ↻ Typecast 덩어리 {k + 1} 서버 오류, 다시 ({srv + 1}) — {str(e)[:50]}")
                    import time as _t
                    _t.sleep(8 * (srv + 1))
        vj = Path(r["path"]).with_suffix(".verify.json")
        if vj.exists():
            res = json.loads(vj.read_text(encoding="utf-8"))
            if res.get("hyp") is not None:                         # 저장된 받아쓰기로 지금 기준에 맞춰 다시 맞댐 (대조 방식이 바뀌어도 그대로 통과시키지 않게)
                res = V.compare(txt, res["hyp"])
        else:
            res = V.check(r["path"], txt)
            if res.get("ok") is not None:
                vj.write_text(json.dumps(res, ensure_ascii=False), encoding="utf-8")
        if res.get("ok") is None:
            raise TypecastError(f"받아쓰기 확인을 못 함 ({res.get('error')}) — 소리 확인 없이 렌더하지 않음")
        if res["ok"] and r.get("words"):                           # 낱말 시각의 빈틈에 끼어든 말 (받아쓰기가 놓치는 짧은 되풀이)
            gaps = V.timing_gaps(r["path"], r["words"])
            if gaps:
                res = {**res, "ok": False, "issues": gaps}
        if res["ok"]:
            print(f"   ✓ 덩어리 {k + 1}/{n} 받아쓰기 대조 통과 (일치 {res['ratio']})" + (f" — {attempt}번 다시 만듦" if attempt else ""))
            return r
        bad = "; ".join(f"{i['op']} 대본[{i['ref'][:24]}] 들림[{i['hyp'][:24]}]" for i in res["issues"][:3])
        print(f"   ✗ 덩어리 {k + 1}/{n} 되풀이·빠짐 {len(res['issues'])}곳 → 다시 합성 ({attempt + 1}) — {bad}")
    raise TypecastError(f"덩어리 {k + 1} 은 네 번 만들어도 대본과 다르게 읽힘 → 그 문장을 고쳐 쓰고 다시: {txt[:60]}…")


def synth_chunks(says: list[str], out_dir: Path, voice: str | None = None, tempo: float = 1.1, keep_silence_ms: int = 140,
                 lufs: float = -16.0, max_chars: int = 1900, breaks: set[int] | None = None, gap: float = 0.35,
                 ctx_chars: int = 1500, verify: bool = False) -> dict:
    """긴 대본 (Typecast 는 한 번에 2,000자까지) → 비트 경계에서 1,900자 이하 덩어리로 나눠 읽고 이어 붙임.
    스마트 이모션이 덩어리 사이에서도 이어지게 앞 덩어리 끝·뒤 덩어리 앞을 previous_text·next_text 로 함께 보냄.
    says = 비트마다 말할 글, breaks = 되도록 여기서 끊을 비트 번호(장 시작). 덩어리 사이엔 gap 초 쉼.
    반환은 synth 와 같음 {path, text, words, end, provider}. 덩어리마다 따로 저장되므로 같은 대본은 키 없이 다시 씀.
    verify=True (2026-11-11 기준): 덩어리마다 받아쓰기로 대본과 맞대고(shorts/tts/verify.py), 되풀이·빠짐이 있으면
    앞뒤 맥락을 바꿔 그 덩어리만 다시 합성(최대 3번). 그래도 남으면 멈춤 — 소리 오류가 있는 채로 렌더하지 않음."""
    import numpy as np
    from scipy.io import wavfile

    from ..media.bgm import SR
    from ..motion.render import _decode
    breaks = breaks or set()
    chunks, cur = [], []
    for i, s in enumerate(says):
        cand = " ".join([says[j] for j in cur] + [s])
        if cur and (len(cand) > max_chars or (i in breaks and len(" ".join(says[j] for j in cur)) >= max_chars * 0.45)):
            chunks.append(cur)
            cur = []
        assert len(s) <= max_chars, f"비트 하나가 {max_chars}자를 넘음: {s[:40]}…"
        cur.append(i)
    if cur:
        chunks.append(cur)
    texts = [" ".join(says[j] for j in c) for c in chunks]
    parts, words, t, used = [], [], 0.0, []
    for k, txt in enumerate(texts):
        prev = texts[k - 1][-ctx_chars:] if k else ""
        nxt = texts[k + 1][:ctx_chars] if k + 1 < len(texts) else ""
        r = None
        for attempt, cut in enumerate((None, None, 600, 200, 0)):   # 서버 500 이 나면 같은 덩어리만: 잠깐 쉬고 다시 → 그래도 안 되면 앞뒤 맥락을 줄여서 (다른 덩어리는 다시 안 만듦)
            p2, n2 = (prev, nxt) if cut is None else (prev[-cut:] if cut else "", nxt[:cut] if cut else "")
            try:
                r = synth(txt, out_dir, voice=voice, tempo=tempo, keep_silence_ms=keep_silence_ms, prev=p2, nxt=n2, lufs=lufs)
                break
            except SystemExit:
                raise
            except Exception as e:
                if attempt == 4:
                    raise
                print(f"   ↻ Typecast 덩어리 {k + 1} 다시 시도 ({attempt + 1}) — {str(e)[:60]}")
                import time as _t
                _t.sleep(8 * (attempt + 1))
        if verify:
            r = _verified(r, txt, out_dir, k, len(texts), dict(voice=voice, tempo=tempo, keep_silence_ms=keep_silence_ms, lufs=lufs),
                          prev, nxt)
        x = _decode(r["path"], SR)
        used.append(Path(r["path"]).name)
        words += [{"text": w["text"], "start": round(w["start"] + t, 3), "end": round(w["end"] + t, 3)} for w in r["words"]]
        parts += [x, np.zeros(int(gap * SR), dtype=x.dtype)]
        t += len(x) / SR + gap
    # 이어 붙인 파일 이름에 실제로 쓴 덩어리 파일들을 넣음: 글자는 같고 덩어리만 다시 만든 경우(받아쓰기 대조로 되풀이를 고침)
    # 예전엔 옛 이어 붙임 파일을 그대로 써서 고친 소리가 영상에 안 들어가고 자막 시각과도 어긋났음 (2026-11-11 오픈AI 5:43)
    h = hashlib.sha1("|".join(texts + used + [str(voice), str(tempo), str(keep_silence_ms), str(lufs), str(gap)]).encode()).hexdigest()[:12]
    out = out_dir / f"tc_chunks_{h}.wav"
    if not out.exists():
        y = np.concatenate(parts[:-1]) if parts else np.zeros(1)
        wavfile.write(str(out), SR, (np.clip(y, -1, 1) * 32767).astype(np.int16))
    print(f"   Typecast {len(texts)}덩어리 ({', '.join(str(len(x)) for x in texts)}자) 이어 붙임")
    return {"path": str(out), "text": " ".join(texts), "words": words, "provider": "typecast",
            "end": max((w["end"] for w in words), default=0.0), "chunks": len(texts)}
