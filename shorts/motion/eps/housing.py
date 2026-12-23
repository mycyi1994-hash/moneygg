"""경제 롱폼 4편 '인구는 줄어드는데 집값은 왜 오를까?' 대본 4판 3차 고침 — 2025년을 앞으로 당겨 '왜'를 먼저 푼다 (housing, 약칭 hp, 2026-12-23, 약 7분 30초).

뼈대만 있는 판: 대본 = _hp_script.py · 화면은 연출팀 샷표(06_샷표) → _hp_vis.py 가 들어오면 VIS 에서 비트 이름(k)으로 찾음.
그 전까지는 비트 메모를 띄운 임시 화면. 기획 문서 = docs/편/housing/.
python -m shorts paper housing --check   (대본·썸네일 검사, 목소리·렌더 없이)
"""
from __future__ import annotations

from ..paper import pbeat
from ._kit import I
from ._items import V
from ._hp_assets import CREDIT_OF, FILM_VF, FILMS, FOOTAGE, IMAGES as _DL
from ._hp_script import CREDITS_SRC, DESC_HEAD, LADDER, S, THUMB_AVG, YT

try:                                                    # 연출팀이 만들 화면 (없으면 임시 화면)
    from ._hp_vis import AMB, HOOKS, MUSN, VIS          # type: ignore
except ModuleNotFoundError:
    VIS, HOOKS, AMB = {}, set(), {}
    MUSN = {"c4_jan": "stop"}                           # 정점 앞 정적 (창 스물다섯이 다 꺼진 판, 말 없이 4초)

HERO = ["20대", "떠난 사람", "산 사람", "산 사람들", "사려는 사람", "사려는 쪽", "찾는 사람", "사는 사람", "네 식구", "살던 사람", "가진 사람", "안 받는 사람", "연구진", "빌린 분"]   # 인물 편이 아님: 원하는 사람 = 통계에 잡힌 사람들 (05a 장 뼈대)
JARGON = ["기준금리", "대출금리", "주민등록 인구", "똘똘한 한 채", "가구 수", "주택담보대출", "대출 한도", "핵심지"]
IMAGES = {k.rsplit(".", 1)[0]: f"assets/img/{k}" for k in _DL}
KEYWORDS = ["서울 집값", "인구 감소", "집값", "아파트값", "부동산", "내 집 마련"]
STALE: list = []


def _clips(node, out: set | None = None) -> set:
    """화면 어디에 있든(조각·컷·세트 속 화면) 쓰인 옛 영상 구간 이름."""
    out = set() if out is None else out
    if isinstance(node, dict):
        if isinstance(node.get("clip"), str) and node["clip"] in FOOTAGE:
            out.add(node["clip"])
        for v in node.values():
            _clips(v, out)
    elif isinstance(node, (list, tuple)):
        for v in node:
            _clips(v, out)
    return out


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


CHAP_NAME = {"open": "2022년 1월, 서울 아파트값이 그때까지 가장 높았던 달", "end": "답: 오르는 동네는 그해 집값을 낼 수 있던 사람에 따라 달라진 것으로 보인다, 그리고 내 동네 집값에서 확인할 숫자"}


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
            "desc": "", "title": ["", ""], "beats": beats, "images": IMAGES, "geo": "assets/geo/world.json", "size": [1920, 1080], "style": "collage",
            "mood": "score", "score": {}, "music_vary": True, "voice": "tc_68257f68bc6e3c161ab5078d", "tts_legacy": False, "tempo": 1.05,
            "mascot": False, "page": 30, "hook_gap": 60, "hook_shake": 0.2, "workers": 3, "outro": 6.0, "crf": 22, "tc_silence": 200,
            "tight": (0.9, 0.7), "breathe": (0.6, 0.85, 1.4), "jcut": 0.25, "cue_tail": 1.5,
            "mix": {"phone_db": 16.0, "min_lu": 15.0, "fx_lu": 11.0},
            "nine": False, "promise": ["서울", "집값"], "hero": HERO, "jargon": JARGON, "keywords": KEYWORDS, "plain_en": [],
            "story": {"claim": "인구가 줄어도 서울에서 집을 찾는 사람은 남았고, 그 가운데 그때 돈을 치를 수 있던 사람들이 몰린 동네의 값이 뛰었다",
                      "words": ["서울", "인구"], "fall": keys.index("c4_jan"), "turn": keys.index("c5_gangnam")},
            "peak": ["c4_jan", "c4_8y"],
            "ladder": LADDER,
            "footage": sorted(_clips(beats)) or sorted(FOOTAGE),    # 화면이 아직 없으면 등록한 구간 전부 (프레임 미리 뽑기)
            "assets": {"films": FILMS, "footage": FOOTAGE, "images": {}, "film_vf": FILM_VF, "cut_films": ["kr55assist_market", "kr55assist_build"]},
            "sources": _DL}
    head = DESC_HEAD[:2]
    ep["desc"] = "\n".join([*head, "", *_chapters({**ep, "desc": ""}), *DESC_HEAD[2:], "", "[주요 출처]", *CREDITS_SRC, "",
                            "#서울집값 #인구감소 #아파트값"])
    return ep


EPISODE = {"housing": housing}


def _thumb(ep):
    """썸네일 시안 A (01_약속 추천, 제목 T1 과 짝): 해 질 녘 서울 단지 + 글 2줄 '2025년 12월 서울 아파트 평균' / '15억 810만' (F32 KB부동산, 보도 — 본편 c2_pay 에서도 말함).
    사진은 아직 없음 → 지금은 글자만 얹은 판이라 무엇의 평균인지도 글('서울 아파트')로 말함. 아파트 단지 사진이 들어오면 '아파트'를 빼도 되는지 168px 로 다시 볼 것."""
    N0 = {"in": "none"}
    return {"vignette": 0.0, "art": [], "over": [
        I("nxthumb_grad", 0, x=960, y=540, w=1920, h=1080, dir="v", stops=[[0, "#10141a"], [1, "#050608"]], **N0),
        I("nxthumb_text", 0, s="2025년 12월 서울 아파트 평균", x=960, y=330, size=110, family="Hahmlet", weight=800, fill="#ffffff", maxW=1500, **N0),
        I("nxthumb_text", 0, s=THUMB_AVG, x=960, y=640, size=210, family="Hahmlet", weight=800, fill="#ffb341", maxW=1600, **N0),
    ]}


THUMBS = {"housing": _thumb}
