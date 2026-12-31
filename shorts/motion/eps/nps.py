"""경제 롱폼 9편 '국민연금, 나는 얼마 받을까' (2026-12-28, 사용자 대본 3판).

대본 = _nps_script.py (원문 대조 scratchpad/nps/*.md), 화면 = _nps_vis.py(없으면 임시 화면), 자료표 = _nps_assets.py.
python -m shorts paper nps
"""
from __future__ import annotations

from ..paper import pbeat
from ._kit import I
from ._items import V
from ._nps_script import S, YT, say

HERO = ["어머니", "어르신", "직장인", "1990년생", "노인들", "레이건", "재무부 장관"]   # 어머니 = 신문 칼럼 속 83세 (이 편의 보통 사람, a_mom → b_43 → h_mom)
JARGON = ["보험료율", "유족연금", "기금"]
PLAIN_EN: list = []

try:
    from ._nps_assets import CREDITS as _AC, FILM_VF, FILMS, FOOTAGE, IMAGES as _DL
except ImportError:                       # 자료표가 아직 없을 때 (녹음 단계)
    _AC, FILM_VF, FILMS, FOOTAGE, _DL = [], "", {}, {}, {}
try:
    from ._nps_vis import AMB, HOOKS, MUSN, VIS
except ImportError:
    AMB, HOOKS, MUSN, VIS = {}, set(), {}, {}

IMAGES = {k.rsplit(".", 1)[0]: f"assets/img/{k}" for k in _DL}
STALE: list = []


def _placeholder(note: str) -> dict:
    return V([I("text", 0, s=note[:60] or "(빈 비트)", x=960, y=440, size=46, font="sans")])


def nps() -> dict:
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
        meta = {k: kw[k] for k in ("hook", "chap", "ask", "pre", "tape") if kw.get(k)}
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
    return {"key": "nps", "series": "econ", "length": (8, 10), "look": "mint", "still": True, "file": "ECON_09_nps", "yt_title": YT,
            "desc": "", "title": ["", ""], "beats": beats, "images": IMAGES, "size": [1920, 1080], "style": "collage",
            "mood": "pension", "music_vary": True, "voice": "tc_68257f68bc6e3c161ab5078d", "tts_legacy": False, "tempo": 1.05,
            "mascot": False, "page": 30, "hook_gap": 60, "workers": 3, "outro": 6.0, "crf": 22, "tc_silence": 200,
            "tight": (0.9, 0.7), "breathe": (0.6, 0.85, 1.4), "jcut": 0.25, "cue_tail": 1.5,
            "mix": {"phone_db": 16.0, "min_lu": 15.0, "fx_lu": 11.0, "gap_lift": 7.0, "fx_free": ["n_door"]},
            "nine": False, "thumb_by_user": True,
            "r85_rules": {"fall": (0.35, 0.72), "first_num": 12.0}, "promise": ["연금"],
            "hero": HERO, "jargon": JARGON, "plain_en": PLAIN_EN,
            "story": {"claim": "매달 받는 돈은 1990년대생부터 거의 같고 내는 돈과 낸 기간이 달라진다, 기금이 비어도 끊긴다기보다 법이 다시 바뀐다",
                      "words": ["연금", "내"], "fall": keys.index("e_nov"), "turn": keys.index("g_law")},
            "next": "", "footage": sorted({it["clip"] for b in beats for it in b["vis"].get("items", []) if it.get("clip")}),
            "assets": {"films": FILMS, "footage": FOOTAGE, "images": dict(_DL), "film_vf": FILM_VF}}


EPISODE = {"nps": nps}
THUMBS: dict = {}
