"""대본 → 자막(SRT) 변환.

두 가지 방법:
  1) estimate_srt   : 글자수 기반 예상 타이밍 (키/음성 불필요, 지금 바로 됨).
                      CapCut에서 불러온 뒤 살짝 밀고 당기면 됨.
  2) srt_from_elevenlabs : ElevenLabs 가 돌려준 글자별 타임스탬프로 정확히.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

from ..util import korean_syllable_count

# 비트 태그와 강조 마커
_BEAT_RE = re.compile(r"^\s*\[(HOOK|CONTEXT|PAYOFF|CTA)\]\s*", re.IGNORECASE)
_EMPH_RE = re.compile(r"\[강조:\s*(.*?)\]")
_COMMENT_RE = re.compile(r"<!--.*?-->", re.DOTALL)
_SENT_SPLIT = re.compile(r"(?<=[.!?。？！])\s+|\n+")


@dataclass
class Caption:
    text: str            # 화면에 보일 자막(강조 마커 제거된 순수 텍스트)
    emphasis: bool = False
    beat: str = ""


def parse_script(md: str) -> list[Caption]:
    """대본 텍스트를 자막 줄 단위로 쪼갠다."""
    md = _COMMENT_RE.sub("", md)
    captions: list[Caption] = []
    for raw_line in md.splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        beat = ""
        m = _BEAT_RE.match(line)
        if m:
            beat = m.group(1).upper()
            line = _BEAT_RE.sub("", line)
        # 한 줄 안에서도 문장 단위로 분리(쇼츠 자막은 짧게)
        for sent in _SENT_SPLIT.split(line):
            sent = sent.strip()
            if not sent:
                continue
            emph = bool(_EMPH_RE.search(sent))
            clean = _EMPH_RE.sub(lambda mm: mm.group(1), sent).strip()
            if clean:
                captions.append(Caption(text=clean, emphasis=emph, beat=beat))
    return captions


def _fmt_ts(seconds: float) -> str:
    if seconds < 0:
        seconds = 0
    h = int(seconds // 3600)
    m = int((seconds % 3600) // 60)
    s = int(seconds % 60)
    ms = int(round((seconds - int(seconds)) * 1000))
    if ms == 1000:
        s += 1
        ms = 0
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def estimate_srt(captions: list[Caption], chars_per_second: float = 5.0,
                 gap: float = 0.12, min_dur: float = 0.8) -> str:
    """글자수 비례로 각 자막 길이를 배분해 SRT 문자열 생성."""
    blocks = []
    t = 0.0
    for i, cap in enumerate(captions, 1):
        n = max(1, korean_syllable_count(cap.text))
        dur = max(min_dur, n / chars_per_second)
        start, end = t, t + dur
        blocks.append(f"{i}\n{_fmt_ts(start)} --> {_fmt_ts(end)}\n{cap.text}\n")
        t = end + gap
    return "\n".join(blocks)


def total_estimated_seconds(captions: list[Caption], chars_per_second: float = 5.0,
                            gap: float = 0.12, min_dur: float = 0.8) -> float:
    t = 0.0
    for cap in captions:
        n = max(1, korean_syllable_count(cap.text))
        t += max(min_dur, n / chars_per_second) + gap
    return t


def srt_from_elevenlabs(alignment: dict, captions: list[Caption]) -> str:
    """ElevenLabs /with-timestamps 의 글자별 타이밍을 자막 줄에 정렬.

    alignment = {characters:[...], character_start_times_seconds:[...],
                 character_end_times_seconds:[...]}
    각 자막 텍스트를 순서대로 소비하며 시작/끝 시간을 찾는다.
    """
    chars = alignment.get("characters", [])
    starts = alignment.get("character_start_times_seconds", [])
    ends = alignment.get("character_end_times_seconds", [])
    if not chars or len(chars) != len(starts):
        # 정렬 정보가 이상하면 예상 방식으로 폴백
        return estimate_srt(captions)

    # 전체 낭독 텍스트에서 커서를 옮기며 각 자막 구간 매칭
    joined = "".join(chars)
    cursor = 0
    blocks = []
    for i, cap in enumerate(captions, 1):
        target = re.sub(r"\s+", "", cap.text)
        # target 의 각 글자를 joined 에서 순서대로 찾음
        seg_start_idx = seg_end_idx = None
        matched = 0
        j = cursor
        while j < len(chars) and matched < len(target):
            if chars[j].strip() == "":
                j += 1
                continue
            if chars[j] == target[matched]:
                if seg_start_idx is None:
                    seg_start_idx = j
                seg_end_idx = j
                matched += 1
            j += 1
        if seg_start_idx is None:
            continue
        cursor = (seg_end_idx or seg_start_idx) + 1
        start = starts[seg_start_idx]
        end = ends[seg_end_idx if seg_end_idx is not None else seg_start_idx]
        blocks.append(f"{i}\n{_fmt_ts(start)} --> {_fmt_ts(end)}\n{cap.text}\n")
    return "\n".join(blocks) if blocks else estimate_srt(captions)
