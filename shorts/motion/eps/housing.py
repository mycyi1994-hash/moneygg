"""경제 롱폼 4편 '인구는 줄어드는데 집값은 왜 오를까?' (housing, 약칭 hp, 2026-12-21, 목표 약 8분 40초).

뼈대만 있는 판: 대본 = _hp_script.py · 화면은 연출팀 샷표(06_샷표) → _hp_vis.py 가 들어오면 VIS 에서 비트 이름(k)으로 찾음.
그 전까지는 비트 메모를 띄운 임시 화면. 기획 문서 = docs/편/housing/.
python -m shorts paper housing --check   (대본·썸네일 검사, 목소리·렌더 없이)
"""
from __future__ import annotations

from ..paper import pbeat
from ._kit import I
from ._items import V
from ._hp_script import CREDITS_SRC, DESC_HEAD, LADDER, S, YT

try:                                                    # 연출팀이 만들 화면 (없으면 임시 화면)
    from ._hp_vis import AMB, HOOKS, MUSN, VIS          # type: ignore
except ModuleNotFoundError:
    VIS, HOOKS, AMB = {}, set(), {}
    MUSN = {"c4_bus": "stop"}                           # 정점 앞 정적 (개요: 버스 정류장 숨 → 0.63 에서 쾅)

HERO = ["맨큐", "웨일", "사람들", "혼자"]                   # 인물 편이 아님: 원하는 사람 = 예측한 두 사람 · 모이는 사람들 · 혼자 사는 사람
JARGON = ["합계출산율", "주택보급률", "공시지가", "장래가구추계", "인구주택총조사"]
KEYWORDS = ["인구 감소", "집값", "부동산", "아파트값", "서울 집값", "저출산", "일본 부동산"]
STALE: list = []


def _placeholder(note: str, y: int = 440) -> dict:
    return V([I("text", 0, s=note[:60] or "(빈 비트)", x=960, y=y, size=46, font="sans")])


def _draft(note: str, kw: dict) -> tuple[dict, dict]:
    """연출팀 화면이 오기 전 임시 화면: 대본의 넘김 표시(cuts·hold·trans)를 샷 시간표로 옮김 → (vis, 비트 설정)."""
    vis = _placeholder(note, 560 if kw.get("hold") else 440)
    if kw.get("trans"):
        vis["trans"] = kw["trans"]
    meta: dict = {"hold": True} if kw.get("hold") else {}
    cuts = kw.get("cuts") or []
    if cuts:
        meta["cue"] = {f"cut{j}": c[0] for j, c in enumerate(cuts)}
        meta["shots"] = [{"at": f"cut{j}", "items": _placeholder(c[1])["items"], **({"resume": True} if len(c) > 2 and c[2] else {})}
                         for j, c in enumerate(cuts)]
    return vis, meta


CHAP_NAME = {"open": "일본 빈집 900만 호, 도쿄 새 아파트 1억 엔", "end": "답: 집값이 따라간 것"}


def _chapters(ep: dict) -> list[str]:
    """설명란 챕터: 장 표시(chap)가 있는 비트의 시작 시각. 목소리 전에는 음절 수 어림(retention.estimate) — 목소리 뒤 다시 지으면 실측."""
    from ..retention import estimate
    data = estimate(ep)
    out, seen = [], set()
    for b in data["beats"]:
        c = b.get("chap")
        if c and c not in seen:
            seen.add(c)
            t = 0 if not out else int(b["t0"])
            out.append(f"{t // 60}:{t % 60:02d} {CHAP_NAME.get(c, c)}")
    return out


def housing() -> dict:
    from ._kit import cues_ok as _cues_ok
    from ._kit import fill_boxes, script_meta
    beats = []
    keys = [kw["k"] for _, _, kw in S]
    assert len(set(keys)) == len(keys), "비트 이름(k)이 겹침"
    for i, (cap, note, kw) in enumerate(S):
        key = kw["k"]
        v = VIS.get(key)
        if v is None or not _cues_ok(cap, v):
            if v is not None:
                STALE.append(key)
                print(f"   [경고] 비트 {i} {key} cue 가 자막에 없음 → 임시 화면")
            dv, dm = _draft(note, kw)
            v = {"vis": dv, "kw": dm}
        meta = script_meta(kw)
        if key in HOOKS:
            meta["hook"] = True
        if key in MUSN:
            meta["mus"] = MUSN[key]
        meta.update(v.get("kw") or {})
        fill_boxes(v["vis"])
        if key in AMB and "amb" not in meta:
            meta["amb"] = AMB[key]
        beats.append(pbeat(5, cap, v["vis"], k=key, **meta))
    from ._mint_back import pin_edges, strip_src
    strip_src(beats)
    pin_edges(beats)
    ep = {"key": "housing", "series": "econ", "bar": "4.1", "length": (8, 10), "look": "mint", "still": True,
            "file": "ECON_04_population_housing", "yt_title": YT,
            "desc": "", "title": ["", ""], "beats": beats, "images": {}, "geo": "assets/geo/world.json", "size": [1920, 1080], "style": "collage",
            "mood": "score", "score": {}, "music_vary": True, "voice": "tc_68257f68bc6e3c161ab5078d", "tts_legacy": False, "tempo": 1.05,
            "mascot": False, "page": 30, "hook_gap": 60, "hook_shake": 0.2, "workers": 3, "outro": 6.0, "crf": 22, "tc_silence": 200,
            "tight": (0.9, 0.7), "breathe": (0.6, 0.85, 1.4), "jcut": 0.25, "cue_tail": 1.5,
            "mix": {"phone_db": 16.0, "min_lu": 15.0, "fx_lu": 11.0},
            "nine": False, "promise": ["집값", "아파트"], "hero": HERO, "jargon": JARGON, "keywords": KEYWORDS, "plain_en": [],
            "story": {"claim": "집값은 아이 수보다 사람이 들어오고 가구가 느는 쪽에서 더 뚜렷하게 움직여, 합계출산율이 가장 낮은 서울과 도쿄로 사람이 몰리고 값이 오른다",
                      "words": ["집값", "아이"], "fall": keys.index("c2_akiya"), "turn": keys.index("c4_seoul")},
            "peak": ["c4_tokyo", "c4_price"],
            "ladder": LADDER,
            "footage": [], "assets": {}, "sources": {}}
    head = DESC_HEAD[:2]
    ep["desc"] = "\n".join([*head, "", *_chapters({**ep, "desc": ""}), *DESC_HEAD[2:], "", "[주요 출처]", *CREDITS_SRC, "",
                            "#집값 #인구감소 #일본부동산"])
    return ep


EPISODE = {"housing": housing}


def _thumb(ep):
    """썸네일 시안 B (01_약속): 빈 교실 + 창밖 서울 단지, 글 2줄 '2025 서울 아파트' / '+8.98%'. 숫자는 대본에서 꺼냄."""
    import re
    rate = re.findall(r"(\d+\.\d+)%", " ".join(c for c, _, _ in S if "서울 아파트값" in c))[0]
    assert rate == "8.98"
    N0 = {"in": "none"}
    return {"vignette": 0.0, "art": [], "over": [
        I("nxthumb_grad", 0, x=960, y=540, w=1920, h=1080, dir="v", stops=[[0, "#10141a"], [1, "#050608"]], **N0),
        I("nxthumb_text", 0, s="2025 서울 아파트", x=1300, y=330, size=110, family="Hahmlet", weight=800, fill="#ffffff", maxW=1100, **N0),
        I("nxthumb_text", 0, s=f"+{rate}%", x=1300, y=640, size=240, family="Hahmlet", weight=800, fill="#ffb341", maxW=1100, **N0),
    ]}


THUMBS = {"housing": _thumb}
