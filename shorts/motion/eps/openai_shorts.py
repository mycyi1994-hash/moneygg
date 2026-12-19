"""only-AI 1편 홍보 쇼츠 4편 (세로 9:16, 55~65초, 종이 콜라주 + 진짜 자료).

대본 = eps/_oa_shorts_script.py (근거 = 본편과 같은 사실표 ID) · 화면 = eps/_oa_svis.py (SVIS = {키: {비트 번호: {"vis", "kw"}}}).
세로 패널 1080×960 (가운데 540, 480) · 위 제목 2줄 · 아래 자막. 목소리 Typecast 수호 1.0, 음악 mood 'ai', 마스코트 없음.
"""

from __future__ import annotations

import importlib
import re

from ..paper import pbeat
from ._oa_assets import CREDITS, DOWNLOAD, FILM_VF, FOOTAGE, IMAGES
from ._oa_shorts_script import SHORTS
from ._kit import scard

MAIN = "'클수록 똑똑해진다'는 믿음에서 시작된 오픈AI의 AGI 전략, 스타게이트"
IMG_S = {"thumb_main": "assets/img/oa_thumb_main.jpg", "e_epoch_p1": "assets/img/oa_e_epoch_data_p1.jpg"}
LOCAL = {"thumb_main": "oa_thumb_main.jpg", "e_epoch_p1": "oa_e_epoch_data_p1.jpg"}   # 손으로 만든 그림 (썸네일 = python -m shorts paper openai --thumb 결과 복사)   # 본편 썸네일 (본편 안내 비트 카드, output/paper 의 썸네일을 복사해 둠)
FILES = {"oa_s1": "AI_01s1_abilene", "oa_s2": "AI_01s2_five_days", "oa_s3": "AI_01s3_scaling", "oa_s4": "AI_01s4_giant_models"}

SRC = {   # 쇼츠마다 설명란 '자료' 줄 (본편 사실표와 같은 1차 자료)
    "oa_s1": [
        "오픈AI 발표: 스타게이트(2025.1.21) · 오라클 4.5GW(2025.7.22) · GPT-6 아스트라(2026.9.3)",
        "에포크 AI: 애빌린 데이터센터 디렉터리 (땅 고르기 2024.5.31, 1동 가동 2025.9.26, 나머지 두 동 가동은 추정)",
        "오라클 실적 발표(2026.9.10): 여덟 동 가운데 여섯 동 인도",
        "미 에너지부·로렌스버클리연구소 데이터센터 전력 보고서(2024.12): 2023년 4.4% → 2028년 6.7~12%",
        "미국 상원 상무위 청문회 S. Hrg. 119-143 (2025.5.8)",
    ],
    "oa_s2": [
        "오픈AI 발표: 이사회 공지(2023.11.17) · 복귀 원칙 합의(미국 서부 시각 2023.11.21 밤) · 외부 조사 마무리(2024.3.8)",
        "직원 편지(770명 가운데 700명 넘게 서명, 이사회가 물러나지 않으면 마이크로소프트로 옮길 수 있다는 내용, 2023.11.20 보도) · 수츠케버 X 게시물(2023.11.20)",
        "마이크로소프트 사티아 나델라 X 게시물(2023.11.20)",
    ],
    "oa_s3": [
        "에포크 AI 주요 AI 모델 데이터(학습 계산량은 추정)",
        "GPT-1 보고서(2018) · GPT-2(2019) · GPT-3 논문 arXiv 2005.14165 · GPT-4 기술 보고서 arXiv 2303.08774",
        "카플란 외 '신경 언어 모델의 스케일링 법칙' arXiv 2001.08361 · 친칠라 arXiv 2203.15556",
        "빌랄로보스 외 '사람 글 데이터 고갈' (에포크 AI)",
    ],
    "oa_s4": [
        "오픈AI 발표: 스타게이트(2025.1.21) · 오라클·엔비디아·AMD·브로드컴 계약(2025.7~10)",
        "샘 올트먼 X 게시물(2025.10.28~29): 약속 합계 약 30GW · 1조 4천억 달러",
        "와이어드(2023.4.17): 'the end of the era where it's going to be these, like, giant, giant models ... We'll make them better in other ways.'",
        "샘 올트먼 블로그 '세 가지 관찰'(2025.2.10)",
    ],
}
TAGS = {"oa_s1": "#스타게이트 #애빌린 #데이터센터 #오픈AI #쇼츠", "oa_s2": "#오픈AI #샘올트먼 #수츠케버 #이사회 #쇼츠",
        "oa_s3": "#스케일링법칙 #GPT #오픈AI #에포크AI #쇼츠", "oa_s4": "#샘올트먼 #스타게이트 #오픈AI #AGI #쇼츠"}


def _plain_cap(cap: str) -> str:
    return re.sub(r"[*|^]", "", cap)


def _svis() -> dict:
    try:
        from ._oa_svis import SVIS
    except ModuleNotFoundError:
        SVIS = {}
    out = {k: dict(v) for k, v in SVIS.items()}
    for n in range(1, 5):                       # 영상미 3판 (2026-11-10): 편마다 _oa_svis_s<n>.py 의 VIS 가 우선
        try:
            m = importlib.import_module(f"._oa_svis_s{n}", __package__)
        except ModuleNotFoundError:
            continue
        out.setdefault(f"oa_s{n}", {}).update(getattr(m, "VIS", {}))
    return out


def _placeholder(note: str) -> dict:
    return {"kind": "items", "items": [scard(0, 540, 480, 960, 220, [(note[:40], 44, "sans", "#1b1b1f")])]}




def _short(key: str) -> dict:
    sh, vis = SHORTS[key], _svis().get(key, {})
    beats, fall, turn = [], None, None
    for i, (cap, note, kw) in enumerate(sh["beats"]):
        v = vis.get(i) or {"vis": _placeholder(note), "kw": {}}
        meta = {k: kw[k] for k in ("hook", "mus", "ask") if kw.get(k)}
        meta.update(v.get("kw") or {})
        beats.append(pbeat(5, cap, v["vis"], **meta))
        fall = i if kw.get("fall") else fall
        turn = i if kw.get("turn") else turn
    used = {it.get("img") for b in beats for it in b["vis"].get("items", [])} - {None}
    desc = "\n".join([
        sh["yt"] + ".",
        "",
        " ".join(_plain_cap(sh["beats"][-1][0]).split()),
        "",
        f"본편: {MAIN}",
        "",
        "[주요 출처]",
        *[f"- {s}" for s in SRC[key]],
        "환율 1달러 = 1,334원 (미 연준 FRED DEXKOUS, 2026년 10월 30일). 2026년 11월 9일까지 공개된 자료 기준.",
        "",
        "[자료]",
        *[f"- {c}" for c in CREDITS],
        "",
        TAGS[key],
    ])
    return {"key": key, "series": "only-AI", "look": "noir", "file": FILES[key], "yt_title": sh["yt"], "desc": desc, "title": sh["title"], "beats": beats,
            "images": {k: v for k, v in {**IMAGES, **IMG_S}.items() if k in used} or IMAGES, "style": "collage", "mood": "ai", "mascot": False,
            "hook_shake": 0.3, "tc_silence": 200, "tight": (0.5, 0.36), "outro": sh.get("outro", 1.8),
            "footage": sorted({it.get("clip") for b in beats for it in b["vis"].get("items", []) if it.get("type") in ("footage", "nx_cine") or str(it.get("type", "")).startswith("nx")} - {None}),
            "assets": {"footage": FOOTAGE, "images": DOWNLOAD, "film_vf": FILM_VF},
            **R85.get(key, lambda *a: {})(sh, fall, turn)}


def _r85(sh, fall, turn) -> dict:
    """8.5 행동강령 v2 검사 (2026-11-11 고친 2~4편부터): 약속 낱말 · 사람 · 주장·주제 낱말 · 추락/반전 비트 · 질문 사다리."""
    return {"r85": sh.get("r85", True), "promise": sh["promise"], "hero": sh["hero"], "ladder": sh["ladder"], "plain_en": PLAIN_EN, "jargon": JARGON,
            "story": {"claim": sh["claim"], "words": sh["words"], "fall": fall, "turn": turn}}


PLAIN_EN = ["AI", "GPU", "CEO", "GPT", "SSI", "X", "MIT"]
JARGON = ["파라미터", "스케일링", "로그", "기가와트", "학습 계산"]
R85 = {k: _r85 for k in SHORTS if SHORTS[k].get("promise")}

# 썸네일 (쇼츠도 한 장 — A/B 없음, 엔비디아 쇼츠와 같은 틀): 어두운 우주 + 큰 금빛 한 줄(10자 이하) + 미색 두 줄
THUMB_TXT = {
    "oa_s1": ("*2년여*", "빈 들판이", "AI 공장"),
    "oa_s2": ("*닷새*", "쫓겨난 올트먼이", "돌아온 이유"),
    "oa_s3": ("*5,300만 배*", "GPT-1 → GPT-6", "스케일링 법칙"),
    "oa_s4": ("*667조 원*", "'거대 모델은 끝'", "스타게이트"),
}


def _thumb(key: str):
    def spec(ep):
        from ._kit import I
        from ._nx import space
        a, b, c = THUMB_TXT[key]
        return {"vignette": 0.6,
                "art": [space(0, seed=23, n=420, drift=0, neb=True, a=0.9, w=1080, h=1920, x=540, y=960),
                        I("shade", 0, side="all", a=0.25, span=1.0, **{"in": "none"})],
                "over": [I("thumb_big", 0, enter="none", s=a, x=540, y=760, size=190, font="pre", fill="#ffffff", accent="#e8c75a",
                           stroke="#141413", rot=0, maxW=1000, z=6),
                         I("thumb_big", 0, enter="none", s=b, x=540, y=980, size=150, font="pre", fill="#ece6d6", accent="#e8c75a", rot=0, maxW=1000, z=6),
                         I("thumb_big", 0, enter="none", s=c, x=540, y=1500, size=150, font="pre", fill="#ece6d6", accent="#e8c75a",
                           strip="#141413", rot=0.02, maxW=900, z=6)]}
    return spec


EPISODE = {k: (lambda k=k: _short(k)) for k in SHORTS}
THUMBS = {k: _thumb(k) for k in THUMB_TXT}
