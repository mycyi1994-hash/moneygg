"""경제 롱폼 '세계 시가총액 1위 변화의 역사' (topcap · 약칭 tc, 2026-12-20 뼈대, 약 8~9분).

가장 비싼 회사라면 가장 튼튼할 텐데, 왜 1위는 계속 바뀌나 — 2000년 3월 시스코가 세계 1위가 된 날이 꼭대기였다(콜드 오픈)
→ 스탠더드오일(쪼개도 주인의 재산은 불었다) → AT&T(꼭대기를 지나도 올라오는 회사가 없으면 버틴다) → IBM 다리 → NTT(1위였던 5월이 꼭대기)
→ 시스코·GE(정점: 그날 오후로 돌아감) → 애플과 석유(반례) → 엔비디아(지금) → 끝: 1위에 오른 무렵이 꼭대기인 경우가 많았다 + 예측 질문.
지금은 작가 뼈대: 대본(_tc_script.py)만 있고, 화면은 비트 메모를 띄우는 임시 판. 화면(_tc_vis.py)·자료(_tc_assets.py)·
소리(mood 'score' 악보)·썸네일 확정은 연출·미술·소리·포장팀 몫.
python -m shorts paper topcap --check  (대본·썸네일 검사만)
"""
from __future__ import annotations

import re

from ..paper import pbeat
from ._kit import I
from ._items import V
from ._tc_script import (CREDITS_MEDIA, CREDITS_SRC, DESC_HEAD, DESC_NUM, DESC_TAGS, LADDER, S, YT, beat_secs,
                         chapter_lines)

HERO = ["록펠러", "루스벨트", "AT&T", "IBM", "NTT", "시스코", "펠프스", "GE", "엑슨모빌", "아람코", "애플", "엔비디아",
        "마이크로소프트", "삼성전자", "국민연금"]
JARGON = ["시가총액", "종가", "보통주", "독점", "다우지수", "배당", "주주"]
PLAIN_EN = ["AT", "T", "IBM", "NTT", "GE", "AI", "SK"]
MOOD = "score"                                      # 소리팀이 편 전용 악보(ep['score'])를 채움 — 재탕 금지
STALE: list = []


def _placeholder(note: str, y: int = 440) -> dict:
    return V([I("text", 0, s=note[:60] or "(빈 비트)", x=960, y=y, size=46, font="sans")])


def _pace(cap: str, note: str, kw: dict, depth: int) -> tuple[dict, dict]:
    """대본의 완급 표시(tr · hold · cuts) → 임시 그림판과 비트 설정 (연출팀 06_샷표 가 화면으로 바꿀 때까지).
    tr = 새 그림으로 넘어가는 뜻(cut 은 진짜 컷: 디졸브로 바꾸지 않음) · hold = 앞 그림을 붙듦(임시 글은 아래 줄로 내려 겹치지 않게) ·
    cuts = [(낱말, 그림)…] 한 문장 안에서 그 낱말에 맞춰 진짜 컷 (몰아치기)."""
    v = _placeholder(note, 440 + 110 * min(depth, 3))
    extra: dict = {}
    if kw.get("hold"):
        extra["hold"] = True
    elif kw.get("tr"):
        v.update(trans=kw["tr"], trans_fixed=True, **({"hardcut": True} if kw["tr"] == "cut" else {}))
    if kw.get("cuts"):
        extra["cue"] = {f"c{j}": w for j, (w, _n) in enumerate(kw["cuts"])}
        extra["shots"] = [{"at": f"c{j}", "trans": "cut", "items": [I("text", 0, s=n[:60], x=960, y=440, size=46, font="sans")]}
                          for j, (_w, n) in enumerate(kw["cuts"])]
    return v, extra


def topcap() -> dict:
    from ._kit import script_meta
    keys = [kw["k"] for _, _, kw in S]
    assert len(set(keys)) == len(keys), "비트 이름(k)이 겹침"
    beats, depth = [], 0
    for cap, note, kw in S:                                         # k = 비트 이름 (정점·샷 표가 이 이름으로 찾음)
        depth = depth + 1 if kw.get("hold") else 0
        v, extra = _pace(cap, note, kw, depth)
        beats.append(pbeat(round(beat_secs(cap, {}), 2), cap, v, k=kw["k"], **script_meta(kw), **extra))
    desc = "\n".join([*DESC_HEAD, "", *chapter_lines(), "", DESC_TAGS, "", *DESC_NUM, "", "[주요 출처]", *CREDITS_SRC,
                      "", "[자료]", *CREDITS_MEDIA])
    return {"key": "topcap", "series": "econ", "bar": "4.1", "length": (8, 15), "look": "mint", "still": True, "file": "ECON_topcap",
            "yt_title": YT, "desc": desc, "title": ["", ""], "beats": beats, "images": {}, "size": [1920, 1080], "style": "collage",
            "mood": MOOD, "score": {}, "voice": "tc_68257f68bc6e3c161ab5078d", "tts_legacy": False, "tempo": 1.05,
            "mascot": False, "page": 30, "hook_gap": 60, "workers": 3, "outro": 6.0, "crf": 22,
            "tight": (0.9, 0.7), "breathe": (0.6, 0.85, 1.4), "jcut": 0.25, "cue_tail": 1.5,
            "mix": {"phone_db": 16.0, "min_lu": 15.0, "fx_lu": 11.0},
            "nine": False, "r85_rules": {"fall": (0.35, 0.55)}, "promise": ["1위"], "hero": HERO, "jargon": JARGON, "plain_en": PLAIN_EN,
            "story": {"claim": "세계 1위에 오른 무렵이 그 회사 값이 가장 높던 때인 경우가 많았고, 1위 회사의 값이 내려오는 사이 그때 오르던 회사가 자리를 가져갔다",
                      "words": ["1위", "꼭대기"], "fall": keys.index("ntt_pay"), "turn": keys.index("oil_turn")},
            "peak": ["pk_scene", "ge_pay"],                 # 다시 그 객장 → 쾅(2년 반 뒤) → 그 여름 GE → 18년 뒤 다우 탈락 → 펠프스 → GE 87% (4판, 정점 ≥ 40초)
            "ladder": LADDER,
            "footage": [],
            "assets": {"films": {}, "footage": {}, "images": {}}}


EPISODE = {"topcap": topcap}


def _thumb(ep):
    """썸네일 시안 C (01_약속) — 1922 증권거래소 시세기 통제실 사진 + '고점 두 달 뒤' · '−45%'. 숫자는 대본 o_drop 비트에서 꺼냄.
    포장팀이 아는 얼굴·시리즈 틀을 더해 확정."""
    drop = next(c for c, _, kw in S if kw["k"] == "o_drop")
    pct = re.findall(r"(\d+)% 넘게", drop)[0]
    assert pct == "45"
    N0 = {"in": "none"}
    return {"vignette": 0.0, "art": [], "over": [
        I("nxthumb_grad", 0, x=960, y=540, w=1920, h=1080, dir="v", stops=[[0, "#0d1410"], [1, "#030504"]], **N0),
        I("nxthumb_photo", 0, img="luna_ticker_room_nyse_1922", x=560, y=540, w=1120, h=1080, fx=0.5, fy=0.45, zoom=1.1,
          grade="grayscale(1) sepia(0.35) contrast(1.2) brightness(0.8)", fade={"r": 320}, **N0),
        I("nxthumb_text", 0, s="고점 두 달 뒤", x=1420, y=330, size=110, family="Hahmlet", weight=800, fill="#ffffff", maxW=900, **N0),
        I("nxthumb_text", 0, s=f"−{pct}%", x=1420, y=600, size=230, family="Hahmlet", weight=800, fill="#ff5a4a", maxW=900, **N0),
    ]}


THUMBS = {"topcap": _thumb}
