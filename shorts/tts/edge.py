"""무료 임시 목소리 (Microsoft Edge 읽어 주기, edge-tts) — Typecast 키가 없을 때 대신 씀.

typecast.synth 와 같은 결과 {path, text, words:[{text,start,end}], end} 를 돌려줌 → paper.py 가 그대로 씀.
words 는 대본을 띄어쓰기로 나눈 낱말과 개수가 꼭 같게 맞춤 (Edge 가 주는 낱말 시각을 글자 단위로 대본에 맞춰 붙임).
같은 문장·설정은 output/.../voice/ 에 저장해 두고 다시 씀.

주의: Edge 읽어 주기는 상업용 이용 조건이 분명하지 않음 → 수익 영상은 Typecast(필재)로 바꿔서 올리는 게 안전.
    pip install edge-tts
"""

from __future__ import annotations

import asyncio
import hashlib
import json
import os
import re
import ssl
from pathlib import Path

DEFAULT_VOICE = "ko-KR-HyunsuMultilingualNeural"     # 남성, 자연스러운 편 (다른 남성: ko-KR-InJoonNeural)


def _kn(s: str) -> str:
    return re.sub(r"[^0-9a-z가-힣%]", "", s.lower())


def _stream(text: str, voice: str, rate: str, pitch: str, mp3: Path) -> list[tuple[str, float, float]]:
    import edge_tts
    import edge_tts.communicate as ec
    ca = os.environ.get("SSL_CERT_FILE") or os.environ.get("REQUESTS_CA_BUNDLE")
    if ca and os.path.exists(ca):                                  # 회사·클라우드 프록시처럼 인증서를 따로 쓰는 곳
        ec._SSL_CTX = ssl.create_default_context(cafile=ca)
    proxy = os.environ.get("HTTPS_PROXY") or os.environ.get("https_proxy") or None

    async def run():
        c = edge_tts.Communicate(text, voice, rate=rate, pitch=pitch, boundary="WordBoundary", proxy=proxy)
        out = []
        with open(mp3, "wb") as f:
            async for ch in c.stream():
                if ch["type"] == "audio":
                    f.write(ch["data"])
                elif ch["type"] == "WordBoundary":
                    out.append((ch["text"], ch["offset"] / 1e7, ch["duration"] / 1e7))
        return out
    return asyncio.run(run())


def align(text: str, marks: list[tuple[str, float, float]]) -> list[dict]:
    """대본 낱말(띄어쓰기) 하나하나에 시작·끝 시각을 붙임. Edge 낱말을 글자 단위로 맞춰 보고(문장부호 무시),
    못 맞춘 낱말은 앞뒤 시각 사이로 채움."""
    import difflib
    words = text.split()
    a_chars, a_word = [], []                                       # 대본 글자 → 낱말 번호
    for i, w in enumerate(words):
        for ch in _kn(w):
            a_chars.append(ch)
            a_word.append(i)
    b_chars, b_time = [], []                                       # Edge 글자 → 그 글자 시각
    for s, st, du in marks:
        k = _kn(s)
        for j, ch in enumerate(k):
            b_chars.append(ch)
            b_time.append((st + du * j / max(1, len(k)), st + du * (j + 1) / max(1, len(k))))
    sm = difflib.SequenceMatcher(None, a_chars, b_chars, autojunk=False)
    first, last = {}, {}
    for blk in sm.get_matching_blocks():
        for d in range(blk.size):
            wi, (t0, t1) = a_word[blk.a + d], b_time[blk.b + d]
            first.setdefault(wi, t0)
            last[wi] = t1
    out = []
    for i, w in enumerate(words):
        out.append({"text": w, "start": first.get(i), "end": last.get(i)})
    known = [i for i, o in enumerate(out) if o["start"] is not None]
    for i, o in enumerate(out):                                    # 못 맞춘 낱말: 앞뒤 아는 시각 사이를 나눠 씀
        if o["start"] is not None:
            continue
        p = max((k for k in known if k < i), default=None)
        n = min((k for k in known if k > i), default=None)
        t0 = out[p]["end"] if p is not None else 0.0
        t1 = out[n]["start"] if n is not None else t0 + 0.4
        gap = (n if n is not None else i + 1) - (p if p is not None else -1)
        u = (i - (p if p is not None else -1)) / gap
        o["start"] = round(t0 + (t1 - t0) * (u - 1 / gap), 3)
        o["end"] = round(t0 + (t1 - t0) * u, 3)
    for o in out:
        o["start"], o["end"] = round(float(o["start"]), 3), round(float(o["end"]), 3)
    return out


def synth(text: str, out_dir: Path, voice: str | None = None, rate: str = "+12%", pitch: str = "+0Hz") -> dict:
    voice = voice or DEFAULT_VOICE
    key = json.dumps({"t": text, "v": voice, "r": rate, "p": pitch}, ensure_ascii=False, sort_keys=True)
    h = hashlib.sha1(key.encode()).hexdigest()[:12]
    out_dir.mkdir(parents=True, exist_ok=True)
    mp3, meta = out_dir / f"edge_{h}.mp3", out_dir / f"edge_{h}.json"
    if not (mp3.exists() and meta.exists()):
        print(f"   목소리 만드는 중 (Edge 임시 목소리 {voice}, {len(text)}자)…")
        marks = _stream(text, voice, rate, pitch, mp3)
        if not marks:
            raise RuntimeError("Edge 목소리에서 낱말 시각을 받지 못했습니다")
        words = align(text, marks)
        meta.write_text(json.dumps({"text": text, "voice": voice, "rate": rate, "marks": marks, "words": words},
                                   ensure_ascii=False), encoding="utf-8")
    m = json.loads(meta.read_text(encoding="utf-8"))
    return {"path": str(mp3), "text": m["text"], "words": m["words"], "provider": "edge",
            "end": max((w["end"] for w in m["words"]), default=0.0)}
