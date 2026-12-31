"""경제 롱폼 7편 'AI 시대 중산층이 사라지는 이유' (2026-12-21, 10분 이하).

대본 = _am_script.py (원문 대조 scratchpad/aimid/verify.md · verify_next.md, 사람이 읽는 판 script_v3.md).
화면 = _am_vis.py(없으면 임시 화면), 자료표 = _am_assets.py.
python -m shorts paper aimid  (미리보기 --preview, 썸네일 --thumb)
"""
from __future__ import annotations

from ..paper import pbeat
from ._kit import I
from ._items import V
from ._am_script import S, YT, say

HERO = ["재시", "브리뇰프슨", "케네디", "패트먼", "오터"]
JARGON = ["노동소득분배율", "분위", "순자산", "노출", "보완", "숙련"]
PLAIN_EN: list = []

try:
    from ._am_assets import CREDITS as _AC, FILM_VF, FILMS, FOOTAGE, IMAGES as _DL
except ImportError:                       # 자료표가 아직 없을 때 (녹음 단계)
    _AC, FILM_VF, FILMS, FOOTAGE, _DL = [], "", {}, {}, {}
try:
    from ._am_vis import AMB, HOOKS, MUSN, VIS
except ImportError:
    AMB, HOOKS, MUSN, VIS = {}, set(), {}, {}

IMAGES = {k.rsplit(".", 1)[0]: f"assets/img/{k}" for k in _DL}
STALE: list = []


def _placeholder(note: str) -> dict:
    return V([I("text", 0, s=note[:60] or "(빈 비트)", x=960, y=440, size=46, font="sans")])


def aimid() -> dict:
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
    return {"key": "aimid", "series": "econ", "length": (7, 10), "look": "mint", "still": True, "file": "ECON_07_aimid", "yt_title": YT,
            "desc": "", "title": ["", ""], "beats": beats, "images": IMAGES, "size": [1920, 1080], "style": "collage",
            "mood": "aimid", "music_vary": True, "voice": "tc_68257f68bc6e3c161ab5078d", "tts_legacy": False, "tempo": 1.05,
            "mascot": False, "page": 30, "hook_gap": 60, "workers": 3, "outro": 6.0, "crf": 22, "tc_silence": 200,
            "tight": (0.9, 0.7), "breathe": (0.6, 0.85, 1.4), "jcut": 0.25, "cue_tail": 1.5,
            "mix": {"phone_db": 16.0, "min_lu": 15.0, "fx_lu": 11.0},
            "nine": False, "thumb_by_user": True, "r85_rules": {"fall": (0.35, 0.6), "first_num": 12.0}, "promise": ["중산층"],
            "hero": HERO, "jargon": JARGON, "plain_en": PLAIN_EN,
            "story": {"claim": "AI는 소득 가운데 칸의 일과 가장 많이 겹쳐 신입 자리부터 비우고, 다시 배우기와 돕는 쪽 쓰임이 그 칸을 지킨다",
                      "words": ["가운데", "중산층"], "fall": keys.index("b_now"), "turn": keys.index("t_train")},
            "next": "", "footage": sorted({it["clip"] for b in beats for it in b["vis"].get("items", []) if it.get("clip")}),
            "assets": {"films": FILMS, "footage": FOOTAGE, "images": dict(_DL), "film_vf": FILM_VF}}


EPISODE = {"aimid": aimid}
THUMBS: dict = {}
