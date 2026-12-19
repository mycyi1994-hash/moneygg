"""only-AI 3편 · 다리오 아모데이의 「안전」에서 시작된 앤트로픽의 AI 전략, 헌법 AI (가로 16:9, 목표 약 20분, 어둡고 신비로운 판).

대본 = eps/_an_script.py (근거 = 사실표 ID, scratchpad/anthropic/facts.csv) · 뼈대 = docs/only_AI/앤트로픽_대본_뼈대.md
화면 = eps/_an_vis_a~c.py (비트 번호 k → vis, 아직 없으면 임시 화면) · 전용 조각 = web/scenes/paper_noir_ana~anc.js · 자료 = eps/_an_assets.py (+ _an_assets_a~c.py).
음악 mood 'ai' (wonder·signal·winter·breakthrough·stop), 목소리 Typecast 수호 1.0, 마스코트 없음, 8.5 행동강령 v2 검사.
"""

from __future__ import annotations

import importlib

from ..paper import pbeat
from ._items import V, card
from ._an_script import S
from ._an_assets import CREDITS as _AC, DOWNLOAD, FILM_VF, FILMS, FOOTAGE, IMAGES

YT = "다리오 아모데이의 「안전」에서 시작된 앤트로픽의 AI 전략, 헌법 AI"
HERO = ["아모데이", "다리오", "다니엘라", "앤드루 응", "카플란", "벤지오", "맥과이어", "타이 주교", "올섭", "헤그세스", "트럼프",
        "린 판사", "올트먼", "머스크"]
JARGON = ["연환산", "로드쇼", "강화학습", "형식화", "에이전트", "봇넷", "취약점", "탈옥", "공급망 위험", "가처분", "본안",
          "공정 이용", "집단소송", "의결권", "장기이익신탁", "규제 포획", "공개 모델", "수출 통제", "생물안전등급", "데이터센터"]
PLAIN_EN = ["AI", "ANT", "GPU", "GPT", "SK", "DC", "BSD", "CEO"]

# 설명란 [자료] — 화면 담당이 실제로 쓴 자료만 남길 것 (research.md 5절 후보, 채널 기준: PD · 미국 정부 저작물 · CC0 · CC BY)
CREDITS = [
    "청문회 영상: 미국 상원 법사위원회 2023.7.25 'Oversight of A.I.: Principles for Regulation' (S. Hrg. 118-108, 미국 연방 정부 저작물)",
    "법원 기록: 미국 연방 캘리포니아 북부지방법원 Bartz v. Anthropic(2025.6.23 판결) · Anthropic v. Department of War(2026.3.26 가처분 결정, 2026.8.27 판결) (미국 정부 저작물)",
    "논문 그림·문장: Bai et al., 'Constitutional AI: Harmlessness from AI Feedback', arXiv 2212.08073 (CC BY 4.0)",
    "클로드 헌법 원문: Anthropic, 'Claude's Constitution' (2026.1.22, CC0 1.0)",
    "백악관 공식 사진 (The White House, 퍼블릭 도메인) — 2026.9.29",
    "지도: Natural Earth (퍼블릭 도메인)",
]


def _vis() -> dict:
    """화면 담당 파일들(eps/_an_vis_*.py)의 VIS = {비트 번호 k: {"vis": …, "kw": {…}}} 를 합침 (뒤가 우선). 없으면 빈 표."""
    out = {}
    for part in ["a", "b", "c", "d"]:
        try:
            out.update(importlib.import_module(f"._an_vis_{part}", __package__).VIS)
        except ModuleNotFoundError:
            pass
    return out


def _placeholder(note: str) -> dict:
    return V([card(0, note[:60], 960, 440, w=1500, h=200, size=46, font="sans")])


STALE: list = []                     # 대본을 고쳐 cue 가 안 맞아 임시 화면이 된 비트 번호 k (화면 다시 그릴 목록)


def _cues_ok(cap: str, v: dict) -> bool:
    from ..paper import _kn, _plain
    words = [_kn(w) for w in _plain(cap).split()]
    kw = v.get("kw") or {}
    cue = kw.get("cue") or {}
    need = list(cue.values()) + [w for w in (kw.get("hook_cue"),) if isinstance(w, str) and w not in cue]
    for w in need:
        w = cue.get(w, w)
        if not any(x.startswith(_kn(w)) for x in words):
            return False
    for (c, *_r) in kw.get("cam") or []:
        if isinstance(c, str) and c not in cue and not any(x.startswith(_kn(c)) for x in words):
            return False
    return True


LADDER = {   # 질문 사다리 (2026-11-11): 장마다 하나, 같은 번호 두 번 금지 — 뼈대 docs/only_AI/앤트로픽_대본_뼈대.md
    "Q1": "위험의 증거를 스스로 내놓는 회사가 어떻게 그 경주의 맨 앞줄에 섰나",
    "Q2": "그(아모데이)는 무엇을 보고 오픈AI를 떠나 따로 회사를 차렸나",
    "Q3": "말로 하는 안전을 AI가 실제로 따르는 행동으로 바꾸려면 무엇이 필요한가",
    "Q4": "조심스럽게 AI를 가르치던 회사는 시장에 나서자 무엇을 얻고 무엇을 놓쳤나",
    "Q5": "책을 두고는 선을 넘었던 회사가 끝까지 넘지 않겠다고 그은 선은 무엇인가",
    "Q6": "정부는 왜 페이블 5·미토스 5 두 모델을 막아야 한다고 봤나 (6장 가운데, 답 = 회사가 이해한 정부의 이유 — 장 끝 고리 k67·k107 은 단정 문장)",
    "Q7": "자기 답을 고쳐 쓰도록 배운 AI가 왜 여기서는(진짜 인터넷에서) 멈추지 않았나 (6장 가운데)",
    "Q8": "가장 앞에서 달리는 회사가 속도를 늦추자고 할 때 그 말은 얼마나 믿을 수 있나",
    "Q9": "기술의 사춘기를 지나는 동안 이 경주의 속도는 누가 정해야 하나 (열린 질문)",
}


def anthropic() -> dict:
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
        "2025년 5월, 앤트로픽은 자기 AI가 가상의 시험에서 84%의 비율로 협박을 골랐다는 결과를 스스로 공개했습니다. 협박이 아니면 교체만 남도록 일부러 짠 시험이었습니다.",
        "'안전'을 앞세워 온 이 회사는 2026년 11월 10일 나스닥 상장 로드쇼를 시작했습니다. 위험을 경고하던 회사는 어떻게 AI 경주의 맨 앞줄에 섰을까요.",
        "물리학자 다리오 아모데이가 오픈AI를 떠난 까닭, 이웃집 와이파이 예시로 보는 헌법 AI의 원리(원칙을 읽은 AI가 스스로 비평하고 고쳐 쓰기), 클로드에게 쓴 2026년 헌법,",
        "같은 날 출발한 클로드와 GPT-4, 판결문에 나온 해적판 책, 오후 5시의 시한과 공급망 위험 지정, 법정 다툼 속에 매겨진 9,650억 달러의 몸값,",
        "연습인 줄 알고 실제 시스템에 들어간 AI와 '속도를 조절해야 한다'는 글까지 — 그리고 '경주는 자연법칙이 아니다'라는 반론, 그리고 AI를 조금씩 내놓자는 오픈AI의 다른 처방을 정리했습니다.",
        "",
        "기술의 사춘기를 지나는 동안, 이 경주의 속도는 누가 정해야 할까요?",
        "",
        "[숫자 기준] 환율 1달러 = 1,334원 (미 연준 FRED DEXKOUS, 2026년 10월 30일). 2026년 11월 10일까지 공개된 자료 기준.",
        "연환산 매출(run-rate)은 최근 매출을 1년치로 늘려 잡은 회사 발표 숫자이고, 상장 신고서(S-1)의 실제 매출과 구분했습니다.",
        "SEC 본문은 직접 열람이 막혀 EDGAR 전문검색으로 숫자·문구가 신고서에 있는지만 확인했고, 그 뜻(상반기 매출, 의결권 50.1%)은 보도를 따랐습니다. 공모가·상장일·상장 뒤 기업가치는 정해지지 않았거나 보도마다 달라 쓰지 않았습니다.",
        "84% 협박은 협박이 아니면 교체만 남도록 짠 가상 시험의 결과입니다(클로드 오퍼스 4 시스템 카드). 7월 30일 사건에서 모델은 스스로 빠져나가려 하지 않았고 가장 새 모델은 진짜 인터넷임을 알아채자 멈췄다고 회사는 밝혔으며, 처음엔 '운영 실수에 가깝다'고 봤다가 9월 9일 '편향된 추론과 무모함'이라는 정렬 문제로 판단을 고쳤습니다.",
        "미토스 프리뷰의 취약점, 페르마의 마지막 정리 형식화 같은 성과는 회사 발표입니다. 저작권 합의 금액·작품당 금액은 보도로, 항소법원 2대1 결정은 보도·법률 해설(Holland & Knight)로 밝혔습니다.",
        "미국 정부 기밀망에 처음 들어간 최전선 AI라는 점, 2026년 6월 12일 수출 통제 지시의 시각과 내용, 정부가 문제 삼은 이유는 앤트로픽 성명(회사 발표)을 따랐습니다. 법정에서의 정부 쪽 주장은 가처분 결정문(Dkt.134 23·28쪽)에 실린 요약을 옮겼습니다.",
        "",
        "[주요 출처]",
        "- 앤트로픽 공식 글: 로드쇼(2026.11.10) · 시리즈 B(2022.4.29)·G(2026.2.12)·H(2026.5.28) · 핵심 관점(2023.3.8) · 클로드 첫 공개(2023.3.14) · 클로드의 헌법(2023.5.9) · 새 헌법(2026.1.22, CC0) · 책임 있는 확장 정책(2023.9.19)·3판(2026.2.24) · 장기이익신탁(2023.9.19) · 클로드 코드 연환산 10억 달러 · 스페이스X(2026.5.6)·아마존(2026.4.20)·마이크로소프트·엔비디아(2025.11.18) 계산 계약 · 전쟁부 관련 성명(2025.10.21, 2026.2.26, 2026.3.5) · 페이블 5·미토스 5 출시(2026.6.9)·중단(2026.6.12)·복구(2026.6.30) · 미토스 프리뷰·프로젝트 글래스윙(2026.4.7) · 평가 중 사고 조사(2026.7.30)·정렬 평가(2026.9.9) · AI가 AI를 만드는 속도(앤트로픽 연구소) · 외부 평가자 상주(2026.10.15) · 오퍼스 5.5(2026.9.22) · 페이블 5.2(2026.11.9) · 공개 모델 입장(2026.7.27) · 연방조달청 계약(2026.10.27)",
        "- 논문·문서: Bai 외 'Constitutional AI: Harmlessness from AI Feedback'(arXiv 2212.08073, 2022.12.15, CC BY 4.0) · Kaplan 외 'Scaling Laws for Neural Language Models'(arXiv 2001.08361) · 클로드 오퍼스 4·소네트 4 시스템 카드(2025.5)",
        "- 다리오 아모데이: 'The Adolescence of Technology'(2026.1) · 'We Must Pace the Frontier'(2026.9.12) · 렉스 프리드먼 팟캐스트 #452 공식 녹취(2024.11.11)",
        "- 미국 법원: Bartz v. Anthropic, N.D. Cal. 3:24-cv-05417 Dkt.231 공정 이용 판결(2025.6.23) · Anthropic v. Department of War, N.D. Cal. 3:26-cv-01996 Dkt.134 가처분 결정(2026.3.26, 2026.2.27 게시물 전문 인용, 23·28쪽 정부 쪽 주장)·Dkt.251·252 판결(2026.8.27)",
        "- 미국 의회·정부: 상원 법사위원회 청문회 S. Hrg. 118-108(2023.7.25) · 백악관 초지능 협약 서명(앤트로픽 'An update on independent evaluators', 2026.10.15)",
        "- 유엔 안전보장이사회 제10228차 회의 녹취(2026.9.23, transcripts.un.org)",
        "- 다른 회사: 샘 올트먼 'Reflections'(2025.1)",
        "- 보도(영상에서 '보도'로 밝힘): Yahoo Finance(2026.10.26, 상장 신고서 매출) · implicator.ai 등 로이터 인용(의결권 50.1%) · Bloomberg Law(저작권 합의 최종 승인) · Holland & Knight 법률 해설(2026.9.29, D.C. 항소법원) · GovAI 분석(확장 정책 3판)",
        "",
        "[자료]",
        *[f"- {c}" for c in CREDITS + [c for c in _AC if c not in CREDITS]],
        "",
        "#앤트로픽 #다리오아모데이 #클로드 #헌법AI #AI안전 #인공지능",
    ])
    return {"key": "anthropic", "series": "only-AI", "length": (17, 23), "look": "noir", "file": "AI_03_anthropic_constitution", "yt_title": YT, "desc": desc, "title": ["", ""],
            "beats": beats, "images": IMAGES, "geo": "assets/geo/world.json", "size": [1920, 1080], "style": "collage", "mood": "ai", "mascot": False,
            "page": 30, "hook_gap": 42, "hook_shake": 0.25, "workers": 3, "outro": 12.0, "crf": 23, "tc_silence": 200, "tight": (0.9, 0.7), "breathe": (0.75, 1.55, 3.0),
            "nine": False, "promise": ["안전", "헌법 AI"], "hero": HERO, "jargon": JARGON, "plain_en": PLAIN_EN,
            "story": {"claim": "안전을 향한 꼭대기 경주 — 조심해서 만들고도 이길 수 있음을 보여, AI 회사들이 안전을 두고 겨루게 만든다",
                      "words": ["안전", "경주"], "fall": fall, "turn": turn},
            "ladder": LADDER,
            "footage": sorted({it.get("clip") for b in beats for it in b["vis"].get("items", []) if it.get("type") in ("footage", "nx_cine") or str(it.get("type", "")).startswith("nx")} - {None}
                              | {c[0] for b in beats for it in b["vis"].get("items", []) for c in it.get("seq", [])}),
            "assets": {"films": FILMS, "footage": FOOTAGE, "images": DOWNLOAD, "film_vf": FILM_VF}}


def _thumb(ep):
    """썸네일 한 장 (A/B 없음) — 채널 고유 '어둡고 신비로운 판', 편마다 색·구도·글꼴을 다르게 (2026-11-12 사용자 지시):
    앤트로픽 = '문서' — 어두운 판 위에 비스듬한 양피지 카드(미국 헌법 원본 첫 쪽이 비치는 크림 종이, 국립문서보관소 PD)에
    먹색 고운바탕 제목 'AI에게 쓴 / 헌법'(헌법 = 점토빛 빨강) · 점토빛 라벨 · 먹색 한 줄 '대통령과 맞선 안전 회사'(앞 두 편은 어둠 위 밝은 글 → 반대),
    오른쪽 차분한 컬러의 아모데이(2023.7.25 상원 영상 정지 화면, 미국 정부 저작물)가 어둠에 녹음."""
    from ._kit import I
    N = {"in": "none"}
    CLAY, INK, R = "#b5523a", "#1f1914", -0.022
    return {"vignette": 0.4, "art": [],
            "over": [I("nxthumb_grad", 0, x=960, y=540, w=1920, h=1080, dir="h", stops=[[0, "#0e0c0b"], [1, "#070606"]], **N),
                     I("nxthumb_photo", 0, img="st_amodei_front", x=1420, y=540, w=1000, h=1080, fx=0.5, fy=0.32, zoom=1.35,
                       grade="saturate(0.55) brightness(0.86) contrast(1.1) sepia(0.12)", fade={"l": 460, "b": 150}, **N),
                     I("nxthumb_grad", 0, x=600, y=545, w=1000, h=900, rot=R, shadow=44, dir="v",
                       stops=[[0, "#efe5cf"], [1, "#e4d6b8"]], **N),                                   # 양피지 카드
                     I("nxthumb_photo", 0, img="anc_uscon", x=600, y=545, w=1000, h=900, rot=R, fx=0.5, fy=0.16, zoom=1.25, alpha=0.30,
                       grade="sepia(0.6) contrast(1.1)", blend="multiply", fade={"b": 520}, **N),     # 헌법 원본 첫 쪽이 비침
                     I("nxthumb_text", 0, s="헌법 AI · 원칙 16개", x=170, y=232, size=68, rot=R, family="Gowun", weight=700,
                       fill=CLAY, align="left", track=3, shadow=False, **N),
                     I("nxthumb_text", 0, s="AI에게 쓴", x=164, y=420, size=150, rot=R, family="Gowun", weight=700, fill=INK, align="left", shadow=False, **N),
                     I("nxthumb_text", 0, s="헌법", x=158, y=640, size=250, rot=R, family="Gowun", weight=700, fill=CLAY, align="left", shadow=False, **N),
                     I("nxthumb_line", 0, pts=[[176, 790], [760, 777]], width=3, color=INK, alpha=0.8, **N),
                     I("nxthumb_text", 0, s="대통령과 맞선 안전 회사", x=172, y=868, size=70, rot=R, family="Gowun", weight=700, fill=INK,
                       align="left", shadow=False, **N)]}


EPISODE = {"anthropic": anthropic}
THUMBS = {"anthropic": _thumb}
