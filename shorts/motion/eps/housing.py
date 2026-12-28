"""경제 롱폼 4편 '인구는 줄어드는데 집값은 왜 오를까?' (housing, 약칭 hp, 2026-12-24, 실제 목소리 6분 44초).

대본 = _hp_script.py · 화면 = _hp_vis.py(비트 이름 k 로 찾음, 없는 비트는 메모를 띄운 임시 화면) · 음악·음량·장소 소리 = _hp_sound.py ·
썸네일 = _hp_thumb.py · 자료 = _hp_assets.py. 기획 문서 = docs/편/housing/.
python -m shorts paper housing --check          (대본·썸네일 검사, 목소리·렌더 없이)
python -m shorts.motion.sheet housing --beats o_buy   (고른 비트만 그려 보기, 저장된 목소리 시각)
"""
from __future__ import annotations

from ..paper import pbeat
from ._kit import I
from ._items import V
from ._hp_assets import CREDIT_OF, CUT_FILMS, FILM_BLUR, FILM_VF, FILMS, FOOTAGE, FOOTAGE_SLOW, IMAGES as _DL
from ._hp_script import CREDITS_SRC, DESC_HEAD, LADDER, S, YT

from . import _hp_sound as _snd
from ._hp_sound import AMB, LVL, MUS, SCORE
from ._hp_thumb import thumb
from ._hp_vis import HOOKS, VIS

HERO = ["20대", "떠난 사람", "산 사람", "산 사람들", "사려는 사람", "사려는 쪽", "찾는 사람", "사는 사람", "네 식구", "살던 사람", "가진 사람", "안 받는 사람", "연구진", "빌린 분"]   # 인물 편이 아님: 원하는 사람 = 통계에 잡힌 사람들 (05a 장 뼈대)
JARGON = ["기준금리", "대출금리", "주민등록 인구", "똘똘한 한 채", "가구 수", "주택담보대출", "대출 한도", "핵심지"]
IMAGES = {k.rsplit(".", 1)[0]: f"assets/img/{k}" for k in _DL}
KEYWORDS = ["서울 집값", "인구 감소", "집값", "아파트값", "부동산", "내 집 마련"]
STALE: list = []
OUTRO = 6.0                                                          # 말이 끝난 뒤 여운 (초)


def _clips(node, out: set | None = None) -> set:
    """화면 어디에 있든(조각·컷·세트 속 화면·유리창 seq) 쓰인 영상 구간 이름. seq 처럼 [구간, 시작, 길이 …] 꼴 목록은 첫 칸이 구간 이름."""
    out = set() if out is None else out
    if isinstance(node, dict):
        if isinstance(node.get("clip"), str) and node["clip"] in FOOTAGE:
            out.add(node["clip"])
        for v in node.values():
            _clips(v, out)
    elif isinstance(node, (list, tuple)):
        if node and isinstance(node[0], str) and node[0] in FOOTAGE:
            out.add(node[0])
        for v in node:
            _clips(v, out)
    return out


def _beat_sfx(key: str) -> list[dict]:
    """음악감독의 소리 표 _hp_sound.SFX = {비트: [{"type", "at", "dur", "gain", …}]} (없어도 됨) → 비트 sfx. at = 말(비트) 시작부터 초(base="beat"),
    그림 시작에 맞추려면 그 줄에 base="pic", 낱말에 맞추려면 cue="이름"(화면 쪽 cue 에 있는 이름)."""
    out = []
    for e in (getattr(_snd, "SFX", None) or {}).get(key, []):
        assert e.get("type"), f"_hp_sound.SFX['{key}']: type(소리 이름)이 없음 {e}"
        out.append({"base": "beat", **e})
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
    from ..retention import _syl
    beats = []
    keys = [kw["k"] for _, _, kw in S]
    assert len(set(keys)) == len(keys), "비트 이름(k)이 겹침"
    lost = set(getattr(_snd, "SFX", None) or {}) - set(keys)
    assert not lost, f"_hp_sound.SFX 에 대본에 없는 비트: {sorted(lost)}"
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
        if key in MUS:
            meta["mus"] = MUS[key]
        if LVL.get(key):
            meta["lvl"] = LVL[key]
        meta.update(v.get("kw") or {})
        fill_boxes(v["vis"])
        v["vis"].setdefault("theme", "hpnight")                      # 자막 띠·바탕색 = 밤 벽 (paper_hp.js). 컷은 이어받음
        if (more := _beat_sfx(key)):                                 # 장소 소리·새 효과음: 화면 쪽 sfx 뒤에
            meta["sfx"] = [*(meta.get("sfx") or []), *more]
        if key in AMB and "amb" not in meta:
            meta["amb"] = AMB[key]
        b = pbeat(5, cap, v["vis"], k=key, **meta)
        b["dur"] = round(_syl(b["say"]) / 6.2 + 0.35, 2)             # 목소리 전 길이 = 음절 수 어림 (retention.estimate 와 같은 셈 — 한 비트가 5~20초로 고르지 않아 5초로 두면 컷·cue 자리가 어긋남)
        beats.append(b)
    beats[-1]["dur"] += OUTRO                                         # 끝 여운도 마지막 비트의 화면 시간 (안 넣으면 어림 시간표에서 하늘 컷이 빠짐)
    from ._mint_back import pin_edges, strip_src
    strip_src(beats)
    pin_edges(beats)
    ep = {"key": "housing", "series": "econ", "bar": "4.1", "length": (8, 10), "look": "mint", "still": True,
            "file": "ECON_04_population_housing", "yt_title": YT,
            "desc": "", "title": ["", ""], "beats": beats, "images": IMAGES, "geo": "assets/geo/world.json", "size": [1920, 1080], "style": "collage",
            "mood": "score", "score": SCORE, "music_vary": True, "voice": "tc_68257f68bc6e3c161ab5078d", "tts_legacy": False, "tempo": 1.05,
            "mascot": False, "page": 30, "hook_gap": 60, "hook_shake": 0.2, "workers": 3, "outro": OUTRO, "crf": 22, "tc_silence": 200,
            "tight": (0.9, 0.7), "breathe": (0.6, 0.85, 1.4), "jcut": 0.25, "cue_tail": 1.5,
            "mix": {"phone_db": 16.0, "min_lu": 15.0, "fx_lu": 11.0},
            "nine": False, "promise": ["서울", "집값"], "hero": HERO, "jargon": JARGON, "keywords": KEYWORDS, "plain_en": [],
            "story": {"claim": "인구가 줄어도 서울에서 집을 찾는 사람은 남았고, 그 가운데 그때 돈을 치를 수 있던 사람들이 몰린 동네의 값이 뛰었다",
                      "words": ["서울", "인구"], "fall": keys.index("c4_jan"), "turn": keys.index("c5_gangnam")},
            "peak": ["c4_jan", "c4_8y"],
            "ladder": LADDER,
            "footage": sorted(_clips(beats)) or sorted(FOOTAGE),    # 화면이 아직 없으면 등록한 구간 전부 (프레임 미리 뽑기)
            "assets": {"films": FILMS, "footage": FOOTAGE, "images": {}, "film_vf": FILM_VF, "cut_films": CUT_FILMS,
                       "film_blur": FILM_BLUR, "footage_slow": FOOTAGE_SLOW},
            "sources": _DL}
    head = DESC_HEAD[:2]
    ep["desc"] = "\n".join([*head, "", *_chapters({**ep, "desc": ""}), *DESC_HEAD[2:], "", "[주요 출처]", *CREDITS_SRC, "",
                            "#서울집값 #인구감소 #아파트값"])
    return ep


EPISODE = {"housing": housing}


THUMBS = {"housing": thumb}
