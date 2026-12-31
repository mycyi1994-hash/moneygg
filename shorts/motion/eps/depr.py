"""경제 롱폼 8편 '대공황 전 가장 먼저 무너지는 산업' (2026-12-23, 10분 이하).

대본 = _dp_script.py (원문 대조 scratchpad/depr/verify_*.md), 화면 = _dp_vis.py(없으면 임시 화면), 자료표 = _dp_assets.py.
python -m shorts paper depr
"""
from __future__ import annotations

from ..paper import pbeat
from ._kit import I
from ._items import V
from ._dp_script import S, YT, say

HERO = ["뱁슨", "피셔", "편지"]            # 편지 = 1932년 이름 없는 편지를 쓴 사람 (이 편의 보통 사람, o_q → w_page·w_letter → n_back)
JARGON = ["연준", "침체", "만기"]
PLAIN_EN: list = []

try:
    from ._dp_assets import CREDITS as _AC, FILM_VF, FILMS, FOOTAGE, IMAGES as _DL
except ImportError:                       # 자료표가 아직 없을 때 (녹음 단계)
    _AC, FILM_VF, FILMS, FOOTAGE, _DL = [], "", {}, {}, {}
try:
    from ._dp_vis import AMB, HOOKS, MUSN, VIS
except ImportError:
    AMB, HOOKS, MUSN, VIS = {}, set(), {}, {}

IMAGES = {k.rsplit(".", 1)[0]: f"assets/img/{k}" for k in _DL}
STALE: list = []


def _placeholder(note: str) -> dict:
    return V([I("text", 0, s=note[:60] or "(빈 비트)", x=960, y=440, size=46, font="sans")])


def depr() -> dict:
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
        if key == "k_jobs":                                       # 안전모 쓴 건설 노동자가 화면에서 걸어 나옴
            meta["hero"] = True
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
    return {"key": "depr", "series": "econ", "length": (8, 10), "look": "mint", "still": True, "file": "ECON_08_depr", "yt_title": YT,
            "desc": "", "title": ["", ""], "beats": beats, "images": IMAGES, "size": [1920, 1080], "style": "collage",
            "mood": "depr", "music_vary": True, "voice": "tc_68257f68bc6e3c161ab5078d", "tts_legacy": False, "tempo": 1.05,
            "mascot": False, "page": 30, "hook_gap": 60, "workers": 3, "outro": 6.0, "crf": 22, "tc_silence": 200,
            "tight": (0.9, 0.7), "breathe": (0.6, 0.85, 1.4), "jcut": 0.25, "cue_tail": 1.5,
            "mix": {"phone_db": 16.0, "min_lu": 15.0, "fx_lu": 11.0, "gap_lift": 7.0, "fx_free": ["d_snap"]},
            "nine": False, "thumb_by_user": True, # nums 8: 대출 구간(n_local~n_rate)에 30초 숫자 7~8개 — 허락받은 대본이라 그대로 두고 사용자에게 알림 (2026-12-23)
            "r85_rules": {"fall": (0.35, 0.6), "first_num": 12.0, "nums": 8}, "promise": ["집"],
            "hero": HERO, "jargon": JARGON, "plain_en": PLAIN_EN,
            "story": {"claim": "1920년대 호황 속에서 먼저 꺾인 큰 산업은 집 짓기였고, 지금 한국도 집 짓기는 줄었지만 전체는 아직 아니다",
                      "words": ["집", "먼저"], "fall": keys.index("w_fall"), "turn": keys.index("k_92")},
            "next": "", "footage": sorted({it["clip"] for b in beats for it in b["vis"].get("items", []) if it.get("clip")}),
            "assets": {"films": FILMS, "footage": FOOTAGE, "images": dict(_DL), "film_vf": FILM_VF}}


EPISODE = {"depr": depr}
THUMBS: dict = {}
