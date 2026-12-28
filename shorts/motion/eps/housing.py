"""경제 롱폼 4편 '인구는 줄어드는데 집값은 왜 오를까?' (housing, 약칭 hp, 2026-12-24, 실제 목소리 6분 44초).

대본 = _hp_script.py · 화면 = _hp_vis.py(비트 이름 k 로 찾음, 없는 비트는 메모를 띄운 임시 화면) · 음악·음량·장소 소리 = _hp_sound.py ·
썸네일 = _hp_thumb.py · 자료 = _hp_assets.py. 기획 문서 = docs/편/housing/.
python -m shorts paper housing --check          (대본·썸네일 검사, 목소리·렌더 없이)
python -m shorts.motion.sheet housing --beats o_buy   (고른 비트만 그려 보기, 저장된 목소리 시각)
"""
from __future__ import annotations

import re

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


# 목소리 손질 (paper.touch_up · breathe 의 fix) — 2026-12-28 완성본 소리 검수. 다시 합성하지 않고 이 자리들만.
VOICE_FIX = [
    {"say": "15억 원을 넘었습니다.", "cut": 0.085},                       # 1:57 '넘었습니 … 다': 쉼이 말끝 한가운데 들어갔음 ('다'는 낱말 끝 시각 뒤 0.06초까지 들림)
    {"before": "그래도 이런 말을", "mute": 0.46},                         # 0:14 대본에 없는 '어…'
    {"say": "이 9억 원은 기억해 두세요.", "gain": 3.0, "stretch": 1.12},   # 2:17 편에서 가장 작고 빠른 문장인데 끝(6:17)에 다시 쓰는 숫자
    {"say": "그런데 대출을 묶은 뒤에도", "gain": -2.0},                   # 바로 다음 말이 5.7dB 크게 튐
]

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


def _pics(node, out: set | None = None) -> set:
    """화면(items·컷·부품 속 어디든)에 쓰인 사진 이름 (_hp_assets.IMAGES 에 있는 것만)."""
    out = set() if out is None else out
    if isinstance(node, str) and node in IMAGES:
        out.add(node)
    for v in node.values() if isinstance(node, dict) else node if isinstance(node, (list, tuple)) else ():
        _pics(v, out)
    return out


def _credits(beats: list) -> list[str]:
    """설명란 [자료] = 화면에 실제로 쓴 사진·영상만 (대본의 mat 은 화면을 고치기 전 자료라 쓰지 않음). NASA 사진은 번호만 한 줄로,
    CC BY 조건 주소와 '고쳐 씀' 표시는 끝에 한 줄로 묶음 (설명란 5,000자)."""
    files = [f for f in _DL if f.rsplit(".", 1)[0] in _pics(beats)] + list(dict.fromkeys(FOOTAGE[c][0] for c in sorted(_clips(beats))))
    rows = list(dict.fromkeys(CREDIT_OF[f] for f in files))
    nasa = [r for r in rows if r.startswith("사진: NASA (")]
    by = re.compile(r" \((creativecommons\.org/licenses/by/[\d.]+/)\)")
    links = sorted({m for r in rows for m in by.findall(r)})
    return ["- 사진: NASA (" + "; ".join(sorted(r[len("사진: NASA ("):-1] for r in nasa)) + ")"] \
        + [f"- {by.sub('', r).replace(' (잘라내기·색 보정)', '').replace(' (잘라내기·색 보정·간판 글자 지움)', '').replace(' (@assanges)', ' (assanges)').replace('commons.wikimedia.org/wiki/File:', 'File:')}" for r in rows if r not in nasa] \
        + [f"- 'File:이름' 은 commons.wikimedia.org/wiki/ 뒤에 붙인 주소. 사진은 돌리거나 잘라내고 색을 보정했으며 일부는 간판 글자를 지웠음. CC BY 조건: {links[-1]} (2.0·3.0 은 끝 숫자만 바꾼 주소)"]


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


CHAP_NAME = {"open": "2022년 1월, 서울 아파트값이 그때까지 가장 높았던 달", "end": "답, 그리고 내 동네 집값에서 확인할 숫자"}


def _chapters(ep: dict) -> list[str]:
    """설명란 챕터: 장 표시(chap)가 있는 비트의 시작 시각. 여기서는 음절 수 어림(retention.estimate)이고, 렌더가 설명란을 쓸 때 실제 목소리 시각으로 바꿈(paper.real_chapters)."""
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
    ep = {"key": "housing", "series": "econ", "bar": "4.1", "length": (8, 10), "look": "mint", "still": True, "glide": True,
            "file": "ECON_04_population_housing", "yt_title": YT,
            "desc": "", "title": ["", ""], "beats": beats, "images": IMAGES, "geo": "assets/geo/world.json", "size": [1920, 1080], "style": "collage",
            "mood": "score", "score": SCORE, "music_vary": True, "voice": "tc_68257f68bc6e3c161ab5078d", "tts_legacy": False, "tempo": 1.05,
            "mascot": False, "page": 30, "hook_gap": 60, "hook_shake": 0.2, "workers": 3, "outro": OUTRO, "crf": 22, "tc_silence": 200,
            "respeak": [("그래서 모자란 돈은 주택담보대출로 메우는데,", 200, 200, {"tempo": 1.5, "keep_silence_ms": 80}),        # '외우는데' 로 들리던 곳 (원래 2.0초 → 2.4초)
                        ("계획을 접었습니다.", 100, 0)],                                                                      # '저었습니다' 로 들리던 곳
            "tight": (0.9, 0.7), "breathe": (0.6, 0.85, 1.4, 2.0, VOICE_FIX), "jcut": 0.25, "cue_tail": 1.5,
            "mix": {"phone_db": 16.0, "min_lu": 15.0, "fx_lu": 11.0},
            "nine": False, "promise": ["서울", "집값"], "hero": HERO, "jargon": JARGON, "keywords": KEYWORDS, "plain_en": [],
            "story": {"claim": "인구가 줄어도 서울에서 집을 찾는 사람은 남았고, 그 가운데 그때 돈을 치를 수 있던 사람들이 몰린 동네의 값이 뛰었다",
                      "words": ["서울", "인구"], "fall": keys.index("c4_jan"), "turn": keys.index("c5_gangnam")},
            "peak": ["c4_jan", "c4_8y"],
            "ladder": LADDER,
            "bar_waive": {                                          # 못 맞춘 합격선과 까닭 (성적표에는 ✗ 로 남음 — 전달할 때 먼저 말함)
                "움직이는 옛 영상(앞)": "2013년 서울 영상을 권리 문제로 모두 빼서, 쓸 수 있는 움직이는 서울 영상이 2009년 지하철 32초뿐 (전체 6분 45초의 8%)",
                "붙들기(한 그림에 문장 3개+)": "처음 보는 사람이 '한 화면이 너무 길다'고 짚은 두 곳(2:49 한국은행, 6:25 공책)을 일부러 나눠서 한 곳(4:39 돈 막대)만 남음. 20초 넘는 롱테이크는 세 곳",
                "풍성함": "점수 = 풍성한 화면 × (1 + 진짜 자료) × (1 + 장소 소리). 숫자를 그려 보여 주는 장면(창 벽·돈 막대·통장·공책)이 시간의 절반이라 진짜 자료가 51% 에 머물고, "
                       "나머지 둘을 100% 로 채워도 3.0 이 한계 (정적·하늘 장면은 일부러 소리를 비움)"},
            "footage": sorted(_clips(beats)) or sorted(FOOTAGE),    # 화면이 아직 없으면 등록한 구간 전부 (프레임 미리 뽑기)
            "assets": {"films": FILMS, "footage": FOOTAGE, "images": {}, "film_vf": FILM_VF, "cut_films": CUT_FILMS,
                       "film_blur": FILM_BLUR, "footage_slow": FOOTAGE_SLOW},
            "sources": _DL}
    head = DESC_HEAD[:2]
    was = "25개 구로 나누면 23건입니다"
    plus = was + "(거래가 적다던 2024년 10월도 3,812건, 약 152건)"                         # 3:44 벽의 152채꼴 (_hp_vis_b SOLD_24, F117 = 같은 보도)
    assert sum(was in d for d in DESC_HEAD) == 1
    ep["desc"] = "\n".join([*head, "", *_chapters({**ep, "desc": ""}), *(d.replace(was, plus) for d in DESC_HEAD[2:]), "", "[주요 출처]", *CREDITS_SRC[:CREDITS_SRC.index("[자료]") + 1], *_credits(beats), "",
                            "#서울집값 #인구감소 #아파트값"])
    assert len(ep["desc"]) <= 5000, f"유튜브 설명란은 5,000자까지 ({len(ep['desc'])}자)"
    return ep


EPISODE = {"housing": housing}


THUMBS = {"housing": thumb}
