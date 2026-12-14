"""음성(TTS) 생성 + 자막(SRT) 만들기.

provider:
  - "none"       : 음성 없이 글자수 기반 예상 자막만 생성 (키 불필요, 기본값).
  - "elevenlabs" : ElevenLabs 로 음성 + 정확한 타이밍 자막 생성.

한국어 자연스러움 최고는 네이버 CLOVA / Supertone / Typecast 지만,
자막 타이밍이 한 번에 나오는 편의성은 ElevenLabs 가 가장 좋습니다.
(다른 TTS를 쓰면 stable-ts / whisperx 로 별도 정렬하세요 — docs 참고)
"""

from __future__ import annotations

import base64
from pathlib import Path

import requests

from .srt import Caption, estimate_srt, parse_script, srt_from_elevenlabs


def narrate(project_dir: Path, cfg: dict) -> dict:
    """script.md → (선택)audio.mp3 + captions.srt. 결과 경로 dict 반환."""
    script_path = project_dir / "script.md"
    if not script_path.exists():
        raise FileNotFoundError(f"대본이 없습니다: {script_path}")
    md = script_path.read_text(encoding="utf-8")
    captions = parse_script(md)
    if not captions:
        raise ValueError("대본에서 자막을 뽑지 못했습니다. script.md 를 확인하세요.")

    tts_cfg = cfg.get("tts", {})
    provider = (tts_cfg.get("provider") or "none").lower()
    cps = float(tts_cfg.get("chars_per_second", 5.0))

    result: dict = {}
    srt_path = project_dir / "captions.srt"

    if provider == "elevenlabs":
        key = (cfg.get("api_keys") or {}).get("elevenlabs", "")
        voice = tts_cfg.get("elevenlabs_voice_id", "")
        if not key or not voice:
            print("⚠  ElevenLabs 키/voice_id 가 없어 예상 자막만 만듭니다.")
            srt = estimate_srt(captions, cps)
        else:
            audio_path = project_dir / "audio.mp3"
            srt = _elevenlabs(captions, key, voice, audio_path)
            result["audio"] = str(audio_path)
    else:
        srt = estimate_srt(captions, cps)
        print("ℹ  음성 없이 '예상 자막'을 만들었습니다(글자수 기반). "
              "CapCut에서 타이밍을 살짝 조정하거나, config에서 TTS를 켜세요.")

    srt_path.write_text(srt, encoding="utf-8")
    result["srt"] = str(srt_path)
    result["caption_count"] = len(captions)
    return result


def _elevenlabs(captions: list[Caption], api_key: str, voice_id: str,
                audio_path: Path) -> str:
    """ElevenLabs with-timestamps 호출 → mp3 저장 + 정렬 SRT 반환."""
    text = " ".join(c.text for c in captions)
    url = f"https://api.elevenlabs.io/v1/text-to-speech/{voice_id}/with-timestamps"
    try:
        r = requests.post(
            url,
            headers={"xi-api-key": api_key, "Content-Type": "application/json"},
            json={"text": text, "model_id": "eleven_multilingual_v2"},
            timeout=60,
        )
        r.raise_for_status()
        data = r.json()
    except Exception as e:  # noqa: BLE001
        print(f"⚠  ElevenLabs 호출 실패({type(e).__name__}). 예상 자막으로 대체합니다.")
        return estimate_srt(captions)

    audio_b64 = data.get("audio_base64") or data.get("audio")
    if audio_b64:
        audio_path.write_bytes(base64.b64decode(audio_b64))
    alignment = data.get("alignment") or data.get("normalized_alignment") or {}
    return srt_from_elevenlabs(alignment, captions)
