"""only-AI 1편 · '클수록 똑똑해진다'는 믿음에서 시작된 오픈AI의 AGI 전략, 스타게이트 (가로 16:9, 약 27분, 종이 콜라주 + 진짜 자료).

대본 = eps/_oa_script.py (근거 = 사실표 ID, scratchpad/openai/facts.csv) · 화면 = eps/_oa_vis_*.py (비트 번호 → vis) · 자료 표 = eps/_oa_assets.py.
음악 mood 'ai' (wonder·signal·winter·breakthrough·stop), 목소리 Typecast 수호 1.0, 마스코트 없음, 8.5 행동강령 v2 검사.
"""

from __future__ import annotations

import importlib

from ..paper import pbeat
from ._oa import V, card
from ._oa_assets import CREDITS, DOWNLOAD, FILM_VF, FOOTAGE, IMAGES
from ._oa_script import S

YT = "'클수록 똑똑해진다'는 믿음에서 시작된 오픈AI의 AGI 전략, 스타게이트"
HERO = ["올트먼", "수츠케버", "일리야", "머스크", "아모데이", "카플란", "브록먼", "무라티", "나델라", "토너", "손더스", "르쿤", "하사비스",
        "손정의", "트럼프", "엘리슨", "홀리", "코코타일로", "그레이엄", "블루먼솔", "젠슨 황", "힌턴", "에르난데스", "로저스", "시어", "손더스",
        "테일러", "르브룅", "제인", "클라크", "빌랄로보스", "서머스", "디앤젤로"]
JARGON = ["파라미터", "토큰", "스케일링 법칙", "기가와트", "메가와트", "공익법인", "손실", "사전학습", "에이전트", "정렬", "일반화",
          "로그", "이익 상한", "멱법칙", "월드 모델", "변전소"]
PLAIN_EN = ["AI", "AGI", "GPT", "CEO", "GPU", "AMD", "SSI", "AMI", "MIT", "MGX", "xAI", "LLM", "H100", "Y"]


def _vis() -> dict:
    """화면 담당 파일들(eps/_oa_vis_a·b·c·d.py)의 VIS = {비트 번호: {"vis": …, "kw": {…}}} 를 합침."""
    out = {}
    for part in ["a", "b", "c", "d", "e", "mj", "na", "nb", "nc", "nd", "ne", "g1", "g2", "g3", "g4", "g5", "g6", "g7", "h1", "h2", "h3", "h4", "h5"]:   # mj·n? = 어두운 판(noir) · g = 영상미 3판 · h = 대본 v2 (2026-11-11) 화면 · h5 = 대본 v2.2 (뒤가 우선)
        try:
            out.update(importlib.import_module(f"._oa_vis_{part}", __package__).VIS)
        except ModuleNotFoundError:
            pass
    return out


def _placeholder(note: str) -> dict:
    return V([card(0, note[:60], 960, 440, w=1500, h=200, size=46, font="sans")])


STALE: list = []                     # 대본 v2 로 cue 가 안 맞아 임시 화면이 된 비트 번호 k (화면 다시 그릴 목록)


def _cues_ok(cap: str, v: dict) -> bool:
    from ..paper import _kn, _plain
    words = [_kn(w) for w in _plain(cap).split()]
    kw = v.get("kw") or {}
    need = list((kw.get("cue") or {}).values()) + [w for w in (kw.get("hook_cue"),) if isinstance(w, str) and w not in (kw.get("cue") or {})]
    cue = kw.get("cue") or {}
    for w in need:
        w = cue.get(w, w)
        if not any(x.startswith(_kn(w)) for x in words):
            return False
    for (c, *_r) in kw.get("cam") or []:
        if isinstance(c, str) and c not in cue and not any(x.startswith(_kn(c)) for x in words):
            return False
    return True


LADDER = {   # 질문 사다리 (2026-11-11 v2): 장마다 하나, 같은 번호 두 번 금지
    "Q1": "낱말 하나를 맞히는 기계에 왜 원자로 한 기만큼의 전기가 필요한가",
    "Q2": "이 믿음은 누가, 무엇을 보고 시작했나",
    "Q3": "정말 미리 계산할 수 있는 것이었나",
    "Q4": "한 칸에 10배라면 그 돈은 누가 대나",
    "Q4b": "해임의 직접 이유가 아니라면 이 닷새가 드러낸 것은 무엇인가",
    "Q5": "지켜 낸 크기의 길은 지금 통하고 있나",
    "Q6": "그 직선은 앞으로도 이어질까",
    "Q6b": "세 벽을 넘으려면 크기 말고 무엇이 더 있어야 하나",
    "Q7": "사람처럼 배우는 방법은 누가 먼저 찾을까 (열린 질문)",
}


def openai() -> dict:
    vis = _vis()
    beats, fall, turn = [], None, None
    for i, (cap, note, kw) in enumerate(S):
        v = vis.get(kw.get("k", i)) or {"vis": _placeholder(note), "kw": {}}     # 화면은 비트의 고정 번호 k (대본을 빼고 더해도 안 밀림)
        if not _cues_ok(cap, v):                                   # 대본을 고쳐 화면의 cue 낱말이 자막에 없으면 → 임시 화면 (다시 그릴 목록에 오름)
            STALE.append(kw.get("k", i))
            v = {"vis": _placeholder(note), "kw": {}}
        meta = {k: kw[k] for k in ("hook", "chap", "mus", "ask") if kw.get(k)}
        meta.update(v.get("kw") or {})
        beats.append(pbeat(5, cap, v["vis"], **meta))
        fall = i if kw.get("fall") else fall
        turn = i if kw.get("turn") else turn
    desc = "\n".join([
        "2025년 1월, 오픈AI와 소프트뱅크 등은 '스타게이트'라는 이름으로 4년 동안 5,000억 달러(약 667조 원)를 들여 AI 데이터센터를 짓겠다고 밝혔습니다.",
        "그 첫 기지인 텍사스 애빌린은 2년여 만에 빈 들판에서 1.2기가와트 규모의 캠퍼스가 됐습니다.",
        "이 거대한 공사는 '클수록 똑똑해진다'는 오픈AI 안의 오래된 믿음, 스케일링 법칙에서 시작됐습니다.",
        "그 믿음은 어디에서 왔고, 2023년 11월의 닷새와 머스크 소송을 지나 지금 어디에 와 있는지,",
        "그리고 수츠케버·르쿤·하사비스가 '크기만으로는 모자라다'고 말하는 이유를 정리했습니다.",
        "",
        "사람 수준의 AI에 닿는 데 필요한 것은 정말 다음 10배의 들판일까요?",
        "",
        "[숫자 기준] 환율 1달러 = 1,334원 (미 연준 FRED DEXKOUS, 2026년 10월 30일). 2026년 11월 9일까지 공개된 자료 기준.",
        "추정치(에포크 AI의 학습 계산량 추정)와 보도(GPT-6.1 출시 취소 — 로이터·WSJ 보도, 오픈AI 확인 · 마이크로소프트 2023년 100억 달러 · 머스크 측 손해배상 요구액)는 영상에서 그렇게 밝혔습니다.",
        "",
        "[주요 출처]",
        "- 오픈AI 발표: 스타게이트(2025.1.21) · 오라클 4.5GW(2025.7.22) · 새 부지(2025.9.23) · 엔비디아·AMD·브로드컴 계약(2025.9~10) · GPT-5(2025.8.7) · GPT-6 아스트라(2026.9.3, 안전 개요) · 연구 인턴(2026.9.6) · 허깅페이스 보안 사고(2026.7.21) · 모두를 위한 GPT-6(2026.10.7) · 10억 사용자 저장소 글(2026)",
        "- 오픈AI 발표: 이사회 공지(2023.11.17) · 외부 조사 마무리(2024.3.8 — 해임은 안전·개발 속도·재무 때문이 아니라 이사회와 올트먼 사이 신뢰가 무너진 데서 비롯) · 직원 공개 편지(2023.11.20, 와이어드 보도 — 이사회가 물러나지 않으면 마이크로소프트로 옮길 수 있음)",
        "- 샘 올트먼 블로그 '세 가지 관찰'(2025.2) · '기계 지능' 글(사람을 뛰어넘는 기계 지능이 인류 존속의 가장 큰 위협일 것) · 렉스 프리드먼 팟캐스트 #419(2024.3.18) · X 게시물(2025.10.28~29) · 와이어드 MIT 행사 보도(2023.4.17, '거대한 모델의 시대는 끝나 간다 … 다른 방식으로 더 낫게 만들 것')",
        "- 크리제브스키·수츠케버·힌턴 '알렉스넷' 논문(NIPS 2012, ILSVRC-2012 상위 5개 오답률 15.3% · 2위 26.2% · GTX 580 두 장·5~6일) · 오픈AI o1 발표(2024.9.12) · 카플란 외 '신경 언어 모델의 스케일링 법칙'(arXiv 2001.08361, 2020, 저자 10명) · GPT-3 논문(2005.14165, 1,750억 파라미터 · 3,000억 토큰) · GPT-4 기술 보고서(2303.08774) · 친칠라(2203.15556) · 딥마인드 지니 3(2025.8.5)",
        "- 아모데이·에르난데스 'AI와 컴퓨트'(2018.5.16) · 엔비디아 블로그 수츠케버 대담(2023.3.22) · 더버지 뉴립스 보도(2024.12.13) · 드와케시 팟캐스트 수츠케버(2025.11.25)",
        "- 미국 상원 청문회 기록 S. Hrg. 118-037(2023.5.16) · S. Hrg. 119-143(2025.5.8) · 법사위(2024.9.17, 헬렌 토너·윌리엄 손더스 증언 — 청문회 원래 소리로 확인) · 국토안보위(2026.9.30)",
        "- 에포크 AI: 애빌린 데이터센터 디렉터리 · 주요 AI 모델 데이터 · GPT-5 학습 계산 분석(2025.9.26) · 사람 글 데이터 고갈 연구(빌랄로보스 외)",
        "- 미 에너지부·로렌스버클리연구소 데이터센터 전력 보고서(2024.12, 2023년 4.4% → 2028년 6.7~12%) · 미 에너지부 원자력국 '원자로 한 기는 평균 약 1기가와트' · 오라클 실적 발표(2026.9.10, 여섯 동 = 칩 전력 기준 75%)",
        "- 머스크 v. 올트먼 소장(N.D. Cal. 2024.8.5) · NPR·테크크런치 평결 보도(2026.5.18) · 블룸버그(2026.1.17, 손해배상 요구액) · 로이터·WSJ(2026.9.28, GPT-6.1 출시 취소) · 와이어드(2023.4.17) · 테크크런치(2023.11.6·2025.10.6) · 악시오스(2026.9.12, 아모데이·올트먼 속도 조절) · 포춘(2026.9.3, 에이든 클라크) · 비즈니스 인사이더(2025.12, 하사비스) · 테크.eu(2026.3.10)",
        "",
        "[자료]",
        *[f"- {c}" for c in CREDITS],
        "",
        "#오픈AI #스타게이트 #샘올트먼 #스케일링법칙 #AGI #인공지능 #챗GPT",
    ])
    return {"key": "openai", "series": "only-AI", "length": (25, 40), "look": "noir", "file": "AI_01_openai_stargate", "yt_title": YT, "desc": desc, "title": ["", ""],
            "beats": beats, "images": IMAGES, "geo": "assets/geo/world.json", "size": [1920, 1080], "style": "collage", "mood": "ai", "mascot": False,
            "page": 30, "hook_gap": 42, "hook_shake": 0.25, "workers": 3, "outro": 12.0, "crf": 23, "tc_silence": 200, "tight": (0.9, 0.7), "breathe": (0.75, 1.55, 3.0),
            "nine": False, "promise": ["667조 원", "믿음"], "hero": HERO, "jargon": JARGON, "plain_en": PLAIN_EN,
            "story": {"claim": "클수록 똑똑해진다", "words": ["크기", "전기", "믿음"], "fall": fall, "turn": turn},
            "ladder": LADDER,
            "footage": sorted({it.get("clip") for b in beats for it in b["vis"].get("items", []) if it.get("type") in ("footage", "nx_cine") or str(it.get("type", "")).startswith("nx")} - {None}
                              | {c[0] for b in beats for it in b["vis"].get("items", []) for c in it.get("seq", [])}),
            "assets": {"footage": FOOTAGE, "images": DOWNLOAD, "film_vf": FILM_VF}}


def _thumb(ep):
    """썸네일 한 장 (A/B 없음) — 채널 고유 '어둡고 신비로운 판' (2026-11-12 사용자: 미주일기처럼 → '너무 카피, 다른 느낌으로'):
    미주일기처럼 차분하게 정보를 담되(인물 실사 + 개념 + 짧은 제목) 구도·색은 우리 것 — 검정 판 · 미색 글 · 금빛 강조만.
    (편마다 색·구도·글꼴을 다르게 — 오픈AI = 따뜻한 금빛 · 함렛 세리프 가는 체/굵은 체 짝)
    오른쪽 따뜻한 흑백 인물(올트먼 TED 2025, CC BY 2.0)이 어둠에 녹고, 왼쪽에 세로로 쌓은 세리프 제목 두 줄(‘AGI 전략’ 금색) ·
    금빛 밑줄 · 미색 한 줄. 제목 뒤에 스타게이트 위성사진(Copernicus Sentinel)을 옅은 금빛 결로, 그 위에 금빛 스케일링 곡선 하나."""
    from ._kit import I
    N = {"in": "none"}
    curve = [[60, 1010], [110, 1010], [160, 1010], [210, 1010], [260, 1009], [310, 1006], [360, 1003], [410, 996], [460, 987], [510, 973], [560, 954], [610, 928], [660, 893], [710, 849], [760, 794], [810, 725], [860, 641], [910, 540], [960, 420], [1010, 277], [1060, 110]]   # 왼쪽 아래에서 제목 뒤로 솟는 스케일링 곡선 (얼굴에 닿지 않게)
    return {"vignette": 0.35, "art": [],
            "over": [I("nxthumb_grad", 0, x=960, y=540, w=1920, h=1080, dir="h", stops=[[0, "#0c0b09"], [1, "#050505"]], **N),
                     I("nxthumb_photo", 0, img="s2_after", x=640, y=540, w=1280, h=1080, fx=0.70, fy=0.45, zoom=1.0, alpha=0.40,
                       grade="grayscale(1) sepia(0.65) brightness(0.6) contrast(1.25)", fade={"r": 520, "t": 140, "b": 180}, **N),
                     I("nxthumb_photo", 0, img="altman25", x=1400, y=540, w=1040, h=1080, fx=0.47, fy=0.25, zoom=1.9,
                       grade="grayscale(0.85) sepia(0.35) brightness(0.86) contrast(1.15)", fade={"l": 520, "b": 170}, **N),
                     I("nxthumb_line", 0, pts=curve, width=4, glow=16, alpha=0.5, dot=9, **N),
                     I("nxthumb_text", 0, s="STARGATE · 667조 원", x=120, y=330, size=66, font="sans", weight=600, fill="#d4b26a",
                       align="left", track=8, shadow=False, **N),
                     I("nxthumb_text", 0, s="오픈AI의", x=114, y=500, size=150, family="Hahmlet", weight=300, fill="#ece5d3", align="left", **N),
                     I("nxthumb_text", 0, s="AGI 전략", x=108, y=705, size=212, family="Hahmlet", weight=900, fill="#e8c75a", align="left", **N),
                     I("nxthumb_line", 0, pts=[[122, 818], [690, 818]], width=3, alpha=0.85, **N),
                     I("nxthumb_text", 0, s="‘클수록 똑똑해진다’는 믿음", x=120, y=890, size=70, family="Myeongjo", weight=800, fill="#e9e2d0",
                       align="left", **N)]}


EPISODE = {"openai": openai}
THUMBS = {"openai": _thumb}
