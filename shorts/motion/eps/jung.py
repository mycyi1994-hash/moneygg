"""경제 롱폼 5편 '정주영' — 가진 게 없던 농사꾼의 아들이 어떻게 재벌가를 만들었나 (2026-12-15, 10분 이하).

부자 가문 시리즈 ②. 대본 = _jy_script.py (사실표 scratchpad/jung/research.md · research2.md). 화면 = _jy_vis.py(없으면 임시 화면).
python -m shorts paper jung  (미리보기 --preview, 썸네일 --thumb)
"""
from __future__ import annotations

from ..paper import pbeat
from ._kit import I
from ._items import V
from ._jy_script import S, YT

HERO = ["정주영", "강영락", "한동국", "이충구", "정몽구", "정몽헌", "주인"]
JARGON = ["차관", "정부 보증", "도크", "중화학공업", "수주", "특별검사", "관세", "인수", "계열사", "보급선"]
PLAIN_EN: list = []

try:
    from ._jy_assets import CREDITS as _AC, FILM_VF, FILMS, FOOTAGE, IMAGES as _DL
except ImportError:                       # 자료표가 아직 없을 때 (녹음 단계)
    _AC, FILM_VF, FILMS, FOOTAGE, _DL = [], "", {}, {}, {}
try:
    from ._jy_vis import AMB, HOOKS, MUSN, VIS
except ImportError:
    AMB, HOOKS, MUSN, VIS = {}, set(), {}, {}

IMAGES = {k.rsplit(".", 1)[0]: f"assets/img/{k}" for k in _DL}
STALE: list = []


def _placeholder(note: str) -> dict:
    return V([I("text", 0, s=note[:60] or "(빈 비트)", x=960, y=440, size=46, font="sans")])


def jung() -> dict:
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
        beats.append(pbeat(5, cap, v["vis"], **meta))
    from ._mint_back import pin_edges, strip_src
    strip_src(beats)
    pin_edges(beats)
    return {"key": "jung", "series": "econ", "length": (7, 10), "look": "mint", "still": True, "file": "ECON_05_jung", "yt_title": YT,
            "desc": "", "title": ["", ""], "beats": beats, "images": IMAGES, "size": [1920, 1080], "style": "collage",
            "mood": "jung", "music_vary": True, "voice": "tc_68257f68bc6e3c161ab5078d", "tts_legacy": False, "tempo": 1.05,
            "mascot": False, "page": 30, "hook_gap": 60, "workers": 3, "outro": 6.0, "crf": 22, "tc_silence": 200,
            "tight": (0.9, 0.7), "breathe": (0.6, 0.85, 1.4), "jcut": 0.25, "cue_tail": 1.5,
            "mix": {"phone_db": 16.0, "min_lu": 15.0, "fx_lu": 11.0},
            "nine": False, "r85_rules": {"fall": (0.15, 0.35), "first_num": 12.0}, "promise": ["정주영"],
            "hero": HERO, "jargon": JARGON, "plain_en": PLAIN_EN,
            "story": {"claim": "가진 게 없던 아들이 재벌가가 된 건 남의 가게·남의 돈(차관·정부 보증)으로 큰 일을 먼저 맡았고, 세운 회사를 아들들에게 나눠 맡겼기 때문",
                      "words": ["가게", "남의"], "fall": keys.index("c2_thai"), "turn": keys.index("c5_hynix")},
            "next": "", "footage": sorted({it["clip"] for b in beats for it in b["vis"].get("items", []) if it.get("clip")}),
            "assets": {"films": FILMS, "footage": FOOTAGE, "images": dict(_DL), "film_vf": FILM_VF}}


EPISODE = {"jung": jung}


def _thumb(ep):
    """썸네일: 1998 판문점 얼굴(국립기록원) + 글 2줄. 제목(70원·재벌가)과 말이 겹치지 않게 — 조선소·827일. 숫자는 대본에서 꺼냄."""
    import re
    sil = next(c for c, _, kw in S if kw["k"] == "c3_silence")
    d = re.findall(r"(\d+)일", sil)[0]
    assert d == "827"
    N0 = {"in": "none"}
    return {"vignette": 0.0, "art": [], "over": [
        I("nxthumb_grad", 0, x=960, y=540, w=1920, h=1080, dir="v", stops=[[0, "#0f3a40"], [1, "#04100f"]], **N0),
        I("nxthumb_photo", 0, img="jy_face98", x=560, y=540, w=1120, h=1080, fx=0.42, fy=0.4, zoom=1.25, **N0),
        I("nxthumb_grad", 0, x=1000, y=540, w=400, h=1080, dir="h", stops=[[0, "rgba(4,16,15,0)"], [1, "#04100f"]], **N0),
        I("nxthumb_text", 0, s="부자 가문 ②", x=1480, y=170, size=70, family="Hahmlet", weight=800, fill="#ffffff", box="#1f4fb3", **N0),
        I("nxthumb_text", 0, s="조선소도 없이", x=1480, y=450, size=140, family="Hahmlet", weight=800, fill="#ffffff", maxW=820, **N0),
        I("nxthumb_text", 0, s=f"{d}일", x=1480, y=720, size=220, family="Hahmlet", weight=800, fill="#ffc94a", maxW=820, **N0),
    ]}


THUMBS = {"jung": _thumb}
