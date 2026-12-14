"""ElevenLabs 내레이션 — 줄마다 따로 만들어 장면 길이를 말 길이에 맞춤 (영어 Mystery Lab 용).

키:   환경 변수 ELEVENLABS_API_KEY  (또는 config.yaml 의 api_keys.elevenlabs)
목소리: ELEVENLABS_VOICE_ID (기본 'Brian' — 차분한 영어 내레이터), 모델: ELEVENLABS_MODEL
같은 문장은 output/.../voice/ 에 저장해 두고 다시 쓰므로 다시 렌더링해도 글자 수가 또 나가지 않음.
"""

from __future__ import annotations

import base64
import hashlib
import json
import os
from pathlib import Path

import requests

API = "https://api.elevenlabs.io/v1"
DEFAULT_VOICE = "nPczCjzI2devNBz1zQrb"          # Brian (기본 제공 목소리)
FALLBACK_NAMES = ("Brian", "Daniel", "Adam", "George")
DEFAULT_MODEL = "eleven_multilingual_v2"
SETTINGS = {"stability": 0.45, "similarity_boost": 0.8, "style": 0.15, "use_speaker_boost": True, "speed": 1.05}


class VoiceError(RuntimeError):
    pass


def api_key() -> str:
    key = os.environ.get("ELEVENLABS_API_KEY", "").strip()
    if not key:
        try:
            from ..config import load_config
            key = ((load_config().get("api_keys") or {}).get("elevenlabs") or "").strip()
        except Exception:  # noqa: BLE001
            key = ""
    return key


def _pick_voice(key: str) -> str:
    """기본 목소리가 계정에 없을 때: 목록에서 이름으로 고름."""
    r = requests.get(f"{API}/voices", headers={"xi-api-key": key}, timeout=30)
    r.raise_for_status()
    voices = r.json().get("voices", [])
    for name in FALLBACK_NAMES:
        for v in voices:
            if v.get("name", "").split(" ")[0] == name:
                return v["voice_id"]
    if not voices:
        raise VoiceError("ElevenLabs 계정에 쓸 수 있는 목소리가 없습니다")
    return voices[0]["voice_id"]


def _post(key: str, voice: str, model: str, text: str, prev: str, nxt: str, settings: dict) -> dict:
    r = requests.post(
        f"{API}/text-to-speech/{voice}/with-timestamps",
        params={"output_format": "mp3_44100_128"},
        headers={"xi-api-key": key, "Content-Type": "application/json"},
        json={"text": text, "model_id": model, "previous_text": prev or None, "next_text": nxt or None,
              "voice_settings": settings},
        timeout=120,
    )
    if r.status_code == 401:
        raise VoiceError("ElevenLabs 키가 틀렸거나 권한(Text to Speech)이 없습니다")
    if r.status_code == 404 or (r.status_code == 400 and "voice" in r.text.lower()):
        raise LookupError(r.text[:200])
    if r.status_code >= 400:
        raise VoiceError(f"ElevenLabs 오류 {r.status_code}: {r.text[:300]}")
    return r.json()


def synth_lines(lines: list[str], out_dir: Path, voice: str | None = None, model: str | None = None,
                settings: dict | None = None, per_line: list[dict | None] | None = None) -> list[dict]:
    """문장 목록 → [{path, start, end, chars, cstart}] (end = 마지막 글자가 끝나는 시각, cstart = 글자별 시작 시각)."""
    key = api_key()
    if not key:
        raise VoiceError("ELEVENLABS_API_KEY 가 없습니다")
    voice = os.environ.get("ELEVENLABS_VOICE_ID") or voice or DEFAULT_VOICE
    base = {**SETTINGS, **(settings or {})}
    model = model or os.environ.get("ELEVENLABS_MODEL") or DEFAULT_MODEL
    out_dir.mkdir(parents=True, exist_ok=True)
    out = []
    for i, text in enumerate(lines):
        settings = {**base, **((per_line or [None] * len(lines))[i] or {})}      # 줄마다 속도 등 바꿀 수 있음
        prev = lines[i - 1] if i else ""
        nxt = lines[i + 1] if i + 1 < len(lines) else ""
        h = hashlib.sha1(json.dumps([voice, model, settings, text, prev, nxt]).encode()).hexdigest()[:10]
        mp3, meta = out_dir / f"{i:02d}_{h}.mp3", out_dir / f"{i:02d}_{h}.json"
        if not (mp3.exists() and meta.exists()):
            print(f"   목소리 {i + 1}/{len(lines)}: {text}")
            try:
                data = _post(key, voice, model, text, prev, nxt, settings)
            except LookupError:
                voice = _pick_voice(key)
                print(f"   (기본 목소리가 없어 계정 목소리 {voice} 로 바꿈)")
                data = _post(key, voice, model, text, prev, nxt, settings)
            mp3.write_bytes(base64.b64decode(data["audio_base64"]))
            al = data.get("alignment") or data.get("normalized_alignment") or {}
            starts = al.get("character_start_times_seconds") or [0.0]
            ends = al.get("character_end_times_seconds") or [0.0]
            meta.write_text(json.dumps({"text": text, "start": float(min(starts)), "end": float(max(ends)),
                                        "chars": al.get("characters") or [], "cstart": [float(x) for x in starts]}),
                            encoding="utf-8")
        m = json.loads(meta.read_text(encoding="utf-8"))
        out.append({"path": str(mp3), "text": text, "start": m["start"], "end": m["end"],
                    "chars": m.get("chars", []), "cstart": m.get("cstart", [])})
    return out
