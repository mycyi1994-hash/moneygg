"""경제 롱폼 6편 '세계 시가총액 1위 변화의 역사' (2026-12-16, 10분 이하).

대본 = _mc_script.py (사실표 scratchpad/mcap/research.md). 화면 = _mc_vis.py(없으면 임시 화면).
python -m shorts paper mcap  (미리보기 --preview, 썸네일 --thumb)
"""
from __future__ import annotations

from ..paper import pbeat
from ._kit import I
from ._items import V
from ._mc_script import S, YT, say

HERO = ["록펠러", "모건", "카네기", "찰리 윌슨", "젠슨 황"]
JARGON = ["시가총액", "자본금", "상장", "장중", "거품", "지수"]
PLAIN_EN: list = []

try:
    from ._mc_assets import CREDITS as _AC, FILM_VF, FILMS, FOOTAGE, IMAGES as _DL
except ImportError:                       # 자료표가 아직 없을 때 (녹음 단계)
    _AC, FILM_VF, FILMS, FOOTAGE, _DL = [], "", {}, {}, {}
try:
    from ._mc_vis import AMB, HOOKS, MUSN, VIS
except ImportError:
    AMB, HOOKS, MUSN, VIS = {}, set(), {}, {}

IMAGES = {k.rsplit(".", 1)[0]: f"assets/img/{k}" for k in _DL}
STALE: list = []


def _placeholder(note: str) -> dict:
    return V([I("text", 0, s=note[:60] or "(빈 비트)", x=960, y=440, size=46, font="sans")])


def mcap() -> dict:
    from ._kit import cues_ok as _cues_ok
    from ._kit import bubble_sfx, fill_boxes
    beats = []
    keys = [kw["k"] for _, _, kw in S]
    assert len(set(keys)) == len(keys), "비트 이름(k)이 겹침"
    for cap, note, kw in S:
        key = kw["k"]
        v = VIS.get(key) or {"vis": _placeholder(note), "kw": {}}
        if not _cues_ok(cap, v):
            STALE.append(key)
            print(f"   [경고] 비트 {key} cue 가 자막에 없음 → 임시 화면")
            v = {"vis": _placeholder(note), "kw": {}}
        meta = {k: kw[k] for k in ("hook", "chap", "ask", "pre") if kw.get(k)}
        if key in HOOKS:
            meta["hook"] = True
        if key in MUSN:
            meta["mus"] = MUSN[key]
        meta.update(v.get("kw") or {})
        fill_boxes(v["vis"])
        if bubble_sfx(v["vis"]):
            meta["sfx"] = list(meta.get("sfx") or []) + bubble_sfx(v["vis"])
        if key in AMB and "amb" not in meta:
            meta["amb"] = AMB[key]
        beats.append(pbeat(5, cap, v["vis"], say=say(cap), **meta))
    from ._mint_back import pin_edges, strip_src
    strip_src(beats)
    pin_edges(beats)
    return {"key": "mcap", "series": "econ", "length": (7, 10), "look": "mint", "still": True, "file": "ECON_06_mcap", "yt_title": YT,
            "desc": "", "title": ["", ""], "beats": beats, "images": IMAGES, "size": [1920, 1080], "style": "collage",
            "mood": "mcap", "music_vary": True, "voice": "tc_68257f68bc6e3c161ab5078d", "tts_legacy": False, "tempo": 1.05,
            "mascot": False, "page": 30, "hook_gap": 60, "workers": 3, "outro": 6.0, "crf": 22, "tc_silence": 200,
            "tight": (0.9, 0.7), "breathe": (0.6, 0.85, 1.4), "jcut": 0.25, "cue_tail": 1.5,
            "mix": {"phone_db": 16.0, "min_lu": 15.0, "fx_lu": 11.0},
            "nine": False, "r85_rules": {"fall": (0.15, 0.35), "first_num": 12.0}, "promise": ["1위"],
            "hero": HERO, "jargon": JARGON, "plain_en": PLAIN_EN,
            "story": {"claim": "세계 1위는 늘 그 시대에 가장 많이 팔리던 것을 쥔 회사였고, 해체·거품·기름값·새 기술로 자리를 내줬다",
                      "words": ["1위", "자리"], "fall": keys.index("j_fall"), "turn": keys.index("a_nvda")},
            "next": "", "footage": sorted({it["clip"] for b in beats for it in b["vis"].get("items", []) if it.get("clip")}),
            "assets": {"films": FILMS, "footage": FOOTAGE, "images": dict(_DL), "film_vf": FILM_VF}}


EPISODE = {"mcap": mcap}


def _thumb(ep):
    """썸네일: Puck 1904 스탠더드오일 문어(의회도서관, 진짜 판화) + 이 편의 왕관 + 글 2줄.
    제목(시가총액·1위·400년·동인도회사·엔비디아·애플)과 같은 말을 쓰지 않음 — '가장 비싼 회사'·'3,500배'. 숫자는 대본에서 꺼냄."""
    import re
    cap = next(c for c, _, kw in S if kw["k"] == "o_billion")
    big = re.findall(r"([\d,]+)배", cap)[0]
    assert big == "3,500"
    N0 = {"in": "none"}
    return {"vignette": 0.0, "art": [], "over": [
        I("nxthumb_grad", 0, x=960, y=540, w=1920, h=1080, dir="v", stops=[[0, "#1d2a24"], [1, "#070b09"]], **N0),
        I("nxthumb_photo", 0, img="mc_octopus1904", x=600, y=540, w=1200, h=1080, fx=0.25, fy=0.62, zoom=1.1, **N0),
        I("nxthumb_grad", 0, x=1080, y=540, w=360, h=1080, dir="h", stops=[[0, "rgba(7,11,9,0)"], [1, "#070b09"]], **N0),
        I("mc_crown", 0, x=1500, y=230, size=1.15, halo=True, **N0),
        I("nxthumb_text", 0, s="가장 비싼 회사", x=1500, y=520, size=118, family="Hahmlet", weight=800, fill="#ffffff", maxW=760, **N0),
        I("nxthumb_text", 0, s=f"{big}배", x=1500, y=760, size=230, family="Hahmlet", weight=800, fill="#ffc94a", maxW=780, **N0),
    ]}


THUMBS = {"mcap": _thumb}
