"""only-AI 3편(앤트로픽) 홍보 쇼츠 4편 (세로 9:16, 55~65초, 어두운 판 + 진짜 자료) — 틀은 nvidia_shorts.py 와 같음.

대본 = eps/_an_shorts_script.py (근거 = 본편과 같은 사실표 ID, scratchpad/anthropic/facts.csv) · 화면 = eps/_an_svis_s1~s4.py (VIS = {비트 번호: {"vis", "kw"}}),
이 편들 전용 조각 = web/scenes/paper_noir_ans1~ans4.js (nxans1_… 등). 세로 패널 1080×960 (가운데 540, 910) · 위 제목 2줄 · 아래 자막.
목소리 Typecast 수호 1.0 (500자 이하 덩어리 · 받아쓰기 대조), 음악 mood 'ai', 마스코트 없음, 8.5 행동강령 v2 검사(r85).
"""

from __future__ import annotations

import importlib
import re

from ..paper import pbeat
from ._kit import I, scard
from ._an_assets import DOWNLOAD, FILM_VF, FILMS, FOOTAGE, IMAGES
from ._an_shorts_script import LADDER, SHORTS

MAIN = "다리오 아모데이의 「안전」에서 시작된 앤트로픽의 AI 전략, 헌법 AI"
FILES = {"an_s1": "AI_03s1_constitution_16", "an_s2": "AI_03s2_two_lines", "an_s3": "AI_03s3_three_days", "an_s4": "AI_03s4_seven_million_books"}
PROMISE = {"an_s1": ["헌법 AI"], "an_s2": ["안전"], "an_s3": ["안전"], "an_s4": ["안전"]}
WORDS = {"an_s1": ["원칙"], "an_s2": ["딱지"], "an_s3": ["실력"], "an_s4": ["해적판"]}      # 주제 낱말 (앞에서 깔고 끝에서 회수)
PLAIN_EN = ["AI", "DC", "CEO"]
JARGON = ["강화학습", "공급망 위험", "가처분", "본안", "공정 이용", "집단소송", "취약점", "수출 통제", "운영체제"]

SRC = {   # 쇼츠마다 설명란 '주요 출처' 줄 (본편 사실표와 같은 1차 자료)
    "an_s1": [
        "Bai 외 'Constitutional AI: Harmlessness from AI Feedback' (arXiv 2212.08073, 2022.12.15, CC BY 4.0): 사람의 감독은 원칙 목록 하나 · "
        "원칙 16개를 고쳐 쓸 때마다 무작위로 · 이웃집 와이파이 예시(질문 → 해로운 답 → 비평 → 고쳐 쓰기, 3.1절) · AI가 덜 해로운 답을 고르는 2단계(RLAIF)",
        "앤트로픽 '클로드의 새 헌법' (2026.1.22) · 'Claude's Constitution' 원문 (CC0 1.0): 주된 독자는 클로드 · '… we apologize.' · "
        "'If Anthropic asks Claude to do something it thinks is wrong, Claude is not required to comply' · 예외 'pause Claude or have it stop actions'",
    ],
    "an_s2": [
        "Anthropic PBC v. U.S. Department of War, N.D. Cal. 3:26-cv-01996-RFL — Dkt.134 가처분 결정문 (2026.3.26): 2월 27일 오후 5시 시한 · "
        "2.27 오후 3시 47분 대통령 게시물 전문 인용('obey their Terms of Service instead of our Constitution') · 공급망 위험 지정이 국내 회사에 적용된 적 없음 · "
        "'attempted corporate murder' 인용과 판사의 판단 · Dkt.251·252 본안 판결 (2026.8.27)",
        "다리오 아모데이 성명 (앤트로픽, 2026.2.26): 대규모 국내 감시 · 완전 자율 무기 두 가지 예외, 'not reliable enough', 'we cannot in good conscience accede'",
        "보도·법률 해설: Holland & Knight (2026.9.29) — D.C. 항소법원(2026.9.25, 2대1) 41 U.S.C. §4713 지정 유지",
    ],
    "an_s3": [
        "앤트로픽 'Claude Mythos Preview' (2026.4.7, 회사 발표): 파이어폭스 147 공격 코드 — 오퍼스 4.6 수백 번 중 2번, 같은 실험을 다시 돌린 미토스 프리뷰 181번 · "
        "주요 운영체제·브라우저 취약점 수천 개, 가장 오래된 것 오픈BSD 27년 · 보안 교육 없는 엔지니어가 밤사이 맡기고 아침에 공격 코드",
        "앤트로픽 페이블 5·미토스 5 발표 (2026.6.9): 페이블 5는 'Mythos-class' 모델 · 같은 바탕 모델, 페이블 5는 안전장치를 건 일반용, 미토스 5는 일부 안전장치를 푼 소수 보안 기관용",
        "앤트로픽 성명 (2026.6.12): 정부가 국가 안보 권한을 들어 외국 국적자 접근 차단(수출 통제) 지시 · 'We received the directive from the government today at 5:21pm (ET)' · "
        "정부가 안전장치를 비켜 가는 방법('jailbreaking')을 알게 됐다고 회사는 이해 · 두 모델 모든 사용자 중단 · "
        "'narrow potential jailbreak' 반박 · 페이블 5 복구 안내 (2026.6.30, 7월 1일 다시 공개)",
    ],
    "an_s4": [
        "Bartz v. Anthropic, N.D. Cal. 3:24-cv-05417-WHA Dkt.231 공정 이용 판결 (2025.6.23, 올섭 판사): 해적판 700만 부 넘게(Books3 2021 초 · LibGen 2021.6 500만+ · "
        "PiLiMi 2022.7 200만+) · 'legal/practice/business slog' · "
        "'all the books in the world' · 2024.2 구글 북스 협력 책임자 출신 고용 · 종이책을 사서 제본을 뜯고 스캔한 뒤 종이는 버림 · 학습은 'exceedingly transformative' 공정 이용, 해적판 보관은 아님",
        "보도: Bloomberg Law — 작가 집단소송 15억 달러 합의 최종 승인 (2026.7.20), 작품당 약 3,000달러 · 해적판 자료 폐기",
    ],
}
KRW = {"an_s4": "환율 1달러 = 1,334원 (미 연준 FRED DEXKOUS, 2026년 10월 30일). "}
TAGS = {"an_s1": "#앤트로픽 #헌법AI #클로드 #AI안전 #쇼츠", "an_s2": "#앤트로픽 #국방부 #공급망위험 #AI안전 #쇼츠",
        "an_s3": "#앤트로픽 #페이블5 #미토스 #AI보안 #쇼츠", "an_s4": "#앤트로픽 #저작권 #공정이용 #AI학습 #쇼츠"}

# 설명란 [자료] — 화면에 실제로 쓴 자료만 (그림·영상 이름 → 저작자·라이선스 줄). 조판한 문서는 CREDIT_X 로 편마다 더함
CAI = "논문 쪽 그림: Bai et al., 'Constitutional AI: Harmlessness from AI Feedback', arXiv 2212.08073 (CC BY 4.0)"
BARTZ = "판결문 쪽 그림: Bartz v. Anthropic, N.D. Cal. Dkt.231 (2025.6.23, 미국 법원 기록 · 퍼블릭 도메인)"
PI = "결정문 쪽 그림: Anthropic PBC v. U.S. Department of War, N.D. Cal. Dkt.134 (2026.3.26) · Dkt.251 (2026.8.27) (미국 법원 기록 · 퍼블릭 도메인)"
SEN = "영상: 미국 상원 법사위원회 청문회 2023.7.25 (S. Hrg. 118-108, 미국 정부 저작물)"
CREDIT_IMG = {
    "anb_cai_p1": CAI, "anb_cai_p7": CAI, "anb_cai_p8": CAI,
    "anb_bartz_p1": BARTZ, "anb_bartz_p2": BARTZ, "anb_bartz_p3": BARTZ, "anb_bartz_p4": BARTZ, "anb_bartz_p9": BARTZ,
    "anc_pi_p1": PI, "anc_pi_p2b": PI, "anc_pi_p8b": PI, "anc_final_p1": PI, "anc_judg_p1": PI,
    "st_amodei": "정지 화면: 미국 상원 법사위원회 청문회 영상 2023.7.25 (S. Hrg. 118-108, 미국 정부 저작물)",
    "anc_pentagon": "Photo: DoD photo by Master Sgt. Ken Hammond, U.S. Air Force — 펜타곤 (퍼블릭 도메인)",
    "anc_uscon": "미국 헌법 원본 첫 쪽: 미국 국립문서보관소 (퍼블릭 도메인)",
    "no10": "Photo: Simon Walker / No 10 Downing Street, CC BY 2.0 (2023.5.24 영국 총리 관저)",
    "ceos23": "Photo: Official White House Photo by Lawrence Jackson (2023.5.4 백악관, 퍼블릭 도메인)",
}
CREDIT_CLIP = {"sen23b_amodei": SEN, "b_amodei2": SEN, "ana_amodei_b": SEN}
CREDIT_X = {   # 그림 파일이 아닌 화면 자료 (다시 조판한 문서 · 지도)
    "an_s1": ["클로드 헌법 원문: Anthropic, 'Claude's Constitution' (2026.1.22, CC0 1.0) — 문장을 다시 조판"],
    "an_s2": ["다리오 아모데이 성명(2026.2.26) 문장 · 결정문 8쪽에 실린 대통령 게시물 문장을 다시 조판"],
    "an_s3": ["앤트로픽 발표·성명(2026.4.7 · 2026.6.12) 문장을 다시 조판 · 지도: Natural Earth (퍼블릭 도메인)"],
    "an_s4": [],
}


def _plain_cap(cap: str) -> str:
    return re.sub(r"[*|^]", "", cap)


def _svis(key: str) -> dict:
    n = key.rsplit("s", 1)[-1]
    try:
        return dict(getattr(importlib.import_module(f"._an_svis_s{n}", __package__), "VIS", {}))
    except ModuleNotFoundError:
        return {}


def _placeholder(note: str) -> dict:
    return {"kind": "items", "items": [scard(0, 540, 910, 960, 220, [(note[:40], 44, "sans", "#1b1b1f")])]}


def _items(beats):
    return [it for b in beats for it in b["vis"].get("items", [])]


def _short(key: str) -> dict:
    sh, vis = SHORTS[key], _svis(key)
    beats, fall, turn = [], None, None
    for i, (cap, note, kw) in enumerate(sh["beats"]):
        v = vis.get(i) or {"vis": _placeholder(note), "kw": {}}
        meta = {k: kw[k] for k in ("hook", "mus", "ask") if kw.get(k)}
        meta.update(v.get("kw") or {})
        beats.append(pbeat(5, cap, v["vis"], **meta))
        fall = i if kw.get("fall") else fall
        turn = i if kw.get("turn") else turn
    items = _items(beats)
    used = {it.get(k) for it in items for k in ("img", "clipImg")} - {None}      # nxanb_wifi 는 논문 쪽 그림을 clipImg 로 씀
    clips = {it.get("clip") for it in items} - {None}
    cred = []
    for c in [CREDIT_IMG[k] for k in sorted(used) if k in CREDIT_IMG] + [CREDIT_CLIP[k] for k in sorted(clips) if k in CREDIT_CLIP] + CREDIT_X[key]:
        if c not in cred:
            cred.append(c)
    desc = "\n".join([
        sh["yt"] + ".",
        "",
        " ".join(_plain_cap(sh["beats"][-1][0]).split()),
        "",
        f"본편: {MAIN}",
        "",
        "[주요 출처]",
        *[f"- {s}" for s in SRC[key]],
        KRW.get(key, "") + "2026년 11월 10일까지 공개된 자료 기준. 회사 발표·법원 기록·판결문·보도는 영상에서 그렇게 밝혔습니다.",
        "",
        "[자료]",
        *[f"- {c}" for c in cred],
        "",
        TAGS[key],
    ])
    return {"key": key, "series": "only-AI", "look": "noir", "file": FILES[key], "yt_title": sh["yt"], "desc": desc, "title": sh["title"], "beats": beats,
            "images": {k: v for k, v in IMAGES.items() if k in used} or {"st_amodei": IMAGES["st_amodei"]},
            "style": "collage", "mood": "ai", "mascot": False,
            "hook_shake": 0.3, "tc_silence": 200, "tight": (0.5, 0.36), "outro": 1.8,
            **({"geo": "assets/geo/world.json"} if any(str(it.get("type", "")) in ("nxanc_lights", "nxans3_map") for it in items) else {}),
            "r85": True, "promise": PROMISE[key], "hero": sh["hero"], "plain_en": PLAIN_EN, "jargon": JARGON, "ladder": LADDER[key],
            "story": {"claim": sh["claim"], "words": WORDS[key], "fall": fall, "turn": turn},
            "footage": sorted({it.get("clip") for it in items if it.get("type") in ("footage", "nx_cine") or str(it.get("type", "")).startswith("nx")} - {None}),
            "assets": {"films": FILMS, "footage": FOOTAGE, "images": DOWNLOAD, "film_vf": FILM_VF}}


# 썸네일 (쇼츠도 한 장 — A/B 없음): 어두운 우주 바탕 + 큰 금빛 글 한 줄(10자 이하) + 미색 두 줄 (모두 화면 높이 7.5% 이상)
THUMB_TXT = {
    "an_s1": ("*원칙 16개*", "AI가 AI를 고치다", "헌법 AI"),
    "an_s2": ("*2가지*", "대통령과 맞선 회사", "안전"),
    "an_s3": ("*사흘* 만에", "꺼진 AI", "안전"),
    "an_s4": ("*700만 부*", "해적판 책", "안전"),
}


THUMB_BG = {   # 썸네일 바탕: 그 편의 실제 문서 쪽(어둡게) — 헌법 AI 논문(CC BY 4.0) · 가처분 결정문 7쪽 · 판결문 3쪽 (미국 법원 기록). an_s3 은 우주만
    "an_s1": ("anb_cai_p1", 0.5, 0.2), "an_s2": ("anc_pi_p7", 0.55, 0.5), "an_s4": ("anb_bartz_p3", 0.42, 0.5),
}


def _thumb(key: str):
    def spec(ep):
        from ._oa_nx import space
        a, b, c = THUMB_TXT[key]
        bg = THUMB_BG.get(key)
        art = [space(0, seed=23, n=420, drift=0, neb=True, a=0.9, w=1080, h=1920, x=540, y=960)]
        if bg:
            art.append(I("photo", 0, img=bg[0], x=540, y=960, w=1080, h=1920, frame="none", zoom=[1.6, 1.6], fx=bg[1], fy=bg[2], **{"in": "none"}))
        art.append(I("shade", 0, side="all", a=0.86 if bg else 0.6, span=1.0, **{"in": "none"}))
        return {"vignette": 0.6,
                "art": art,
                "over": [I("thumb_big", 0, enter="none", s=a, x=540, y=760, size=190, font="pre", fill="#ffffff", accent="#e8c75a",
                           stroke="#141413", rot=0, maxW=1000, z=6),
                         I("thumb_big", 0, enter="none", s=b, x=540, y=980, size=150, font="pre", fill="#ece6d6", accent="#e8c75a", rot=0, maxW=1000, z=6),
                         I("thumb_big", 0, enter="none", s=c, x=540, y=1500, size=150, font="pre", fill="#ece6d6", accent="#e8c75a",
                           strip="#141413", rot=0.02, maxW=900, z=6)]}
    return spec


EPISODE = {k: (lambda k=k: _short(k)) for k in SHORTS}
THUMBS = {k: _thumb(k) for k in SHORTS}
