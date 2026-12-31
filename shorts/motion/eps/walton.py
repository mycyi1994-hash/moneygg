"""경제 롱폼 4편 '월튼 가문' — 가게를 뺏기고 한국에서도 쫓겨난 집안이 어떻게 세계 1위 부자가 됐나 (2026-12-14, 9분 안팎).

부자 가문 시리즈 첫 편. 대본 = _wt_script.py (사실표 scratchpad/walton/research.md). 화면(_wt_vis.py)·자료·음악은 다음 단계 —
지금은 대본 검사(paper.script_check)를 돌리려고 임시 화면만 둠.
python -m shorts paper walton  (미리보기 --preview, 썸네일 --thumb)
"""
from __future__ import annotations

from ..paper import pbeat
from ._kit import I
from ._items import V
from ._wt_script import S, YT

HERO = ["샘 월튼", "월튼", "밥 클라크", "구학서", "부시", "주부", "집주인"]
JARGON = ["상장", "이익 공유", "가맹점", "계약갱신요구권", "위성 통신망", "외환위기", "증여세", "상속세", "공제", "신탁", "적자", "임대차보호법"]
PLAIN_EN: list = []

from ._wt_assets import CREDITS as _AC, FILM_VF, FILMS, FOOTAGE, IMAGES as _DL
from ._wt_vis import AMB, HOOKS, MUSN, VIS

IMAGES = {k.rsplit(".", 1)[0]: f"assets/img/{k}" for k in _DL}
STALE: list = []


def _placeholder(note: str) -> dict:
    return V([I("text", 0, s=note[:60] or "(빈 비트)", x=960, y=440, size=46, font="sans")])


def walton() -> dict:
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
    return {"key": "walton", "series": "econ", "length": (7, 10), "look": "mint", "still": True, "file": "ECON_04_walton", "yt_title": YT,
            "desc": "", "title": ["", ""], "beats": beats, "images": IMAGES, "size": [1920, 1080], "style": "collage",
            "mood": "walton", "music_vary": True, "voice": "tc_68257f68bc6e3c161ab5078d", "tts_legacy": False, "tempo": 1.05,
            "mascot": False, "page": 30, "hook_gap": 60, "workers": 3, "outro": 6.0, "crf": 22, "tc_silence": 200,
            "tight": (0.9, 0.7), "breathe": (0.6, 0.85, 1.4), "jcut": 0.25, "cue_tail": 1.5,
            "mix": {"phone_db": 16.0, "min_lu": 15.0, "fx_lu": 11.0},
            # 첫 숫자 3초 규칙은 이 편에서 12초로: 4.3 '첫 문장 = 가장 센 구체적 사실'(사용자 2026-12-14)이 먼저, 680조는 10초 안
            "nine": False, "r85_rules": {"fall": (0.15, 0.35), "first_num": 12.0}, "promise": ["월마트"],
            "hero": HERO, "jargon": JARGON, "plain_en": PLAIN_EN,
            "story": {"claim": "첫 가게를 뺏긴 집안이 세계 1위가 된 건, 무엇이 팔리는지 남보다 먼저 알았고 가게가 작을 때 아이들에게 미리 물려줬기 때문",
                      "words": ["가게", "물려"], "fall": keys.index("c1_lost"), "turn": keys.index("c4_turn")},
            "next": "", "footage": sorted({it["clip"] for b in beats for it in b["vis"].get("items", []) if it.get("clip")}),
            "assets": {"films": FILMS, "footage": FOOTAGE, "images": {}, "film_vf": FILM_VF}}


EPISODE = {"walton": walton}


def _thumb(ep):
    """썸네일: 쫓겨난 그 간판(BEN FRANKLIN 체인 가게, 의회도서관) + 글 2줄. 제목(뺏겼다)과 말이 겹치지 않게. 숫자는 대본에서 꺼냄."""
    import re
    rank = next(c for c, _, kw in S if kw["k"] == "o_rank")
    big = re.findall(r"(\d+조)", rank)[0]
    assert big == "680조"
    N0 = {"in": "none"}
    return {"vignette": 0.0, "art": [], "over": [
        I("nxthumb_grad", 0, x=960, y=540, w=1920, h=1080, dir="v", stops=[[0, "#1a140c"], [1, "#050403"]], **N0),
        I("nxthumb_photo", 0, img="wt_benfranklin_sign1980", x=560, y=540, w=1120, h=1080, fx=0.45, fy=0.4, zoom=1.15, **N0),
        I("nxthumb_grad", 0, x=1000, y=540, w=400, h=1080, dir="h", stops=[[0, "rgba(5,4,3,0)"], [1, "#050403"]], **N0),
        I("nxthumb_text", 0, s="부자 가문 ①", x=1480, y=170, size=70, family="Hahmlet", weight=800, fill="#ffffff", box="#1f4fb3", **N0),
        I("nxthumb_text", 0, s="쫓겨난 가게", x=1480, y=450, size=150, family="Hahmlet", weight=800, fill="#ffffff", maxW=820, **N0),
        I("nxthumb_text", 0, s=f"지금 {big}", x=1480, y=720, size=170, family="Hahmlet", weight=800, fill="#ffc94a", maxW=820, **N0),
    ]}


THUMBS = {"walton": _thumb}
