"""only-AI 2편 · 젠슨 황의 '가속 컴퓨팅'에서 시작된 엔비디아의 AI 전략, CUDA (가로 16:9, 사용자 기준 30~40분 · v1.3 약 31분, 어둡고 신비로운 판).

대본 = eps/_nv_script.py (근거 = 사실표 ID, scratchpad/nvidia/facts.csv) · 화면 = eps/_nv_vis_*.py (비트 번호 k → vis, 아직 없음 → 임시 화면).
음악 mood 'ai' (wonder·signal·winter·breakthrough·stop), 목소리 Typecast 수호 1.0, 마스코트 없음, 8.5 행동강령 v2 검사.
"""

from __future__ import annotations

import importlib

from ..paper import pbeat
from ._items import V, card
from ._nv_script import S
from ._nv_assets import CREDITS as _AC, DOWNLOAD, FILM_VF, FILMS, FOOTAGE, IMAGES

YT = "젠슨 황의 '가속 컴퓨팅'에서 시작된 엔비디아의 AI 전략, CUDA"
HERO = ["젠슨", "말라코스키", "프리엠", "새비지", "하이네먼", "커크", "원메이 후", "미치케비치우스", "카탄자로", "앤드루 응",
        "크리제브스키", "수츠케버", "힌턴", "르쿤", "브록먼", "트럼프", "크레스", "최태원", "최 회장", "프랭클린", "주피"]
JARGON = ["시가총액", "기가와트", "의향", "코어", "병렬", "신경망", "추론", "채굴", "트랜지스터", "대역폭", "메모리 벽",
          "공급 약정", "플랫폼", "슈퍼컴퓨터", "3D 그래픽", "테라바이트", "기가바이트", "머지", "딥러닝", "파라미터"]
PLAIN_EN = ["AI", "GPU", "CPU", "CUDA", "CEO", "AMD", "PC", "TV", "LSI", "NV", "DGX", "GPT", "Arm", "APEC", "SK", "DNA",
            "H100", "H200", "H20", "A100", "V100", "TPU", "HBM", "HBM3e", "X"]

# 설명란 [자료] — 화면 담당이 실제로 쓴 자료만 남길 것 (research.md 7절 후보, 채널 기준: PD · 미국 정부 저작물 · CC0 · CC BY)
CREDITS = [   # 화면에 실제로 쓴 자료만 (2026-11-11 화면 a~e 합친 뒤 정리)
    "미국 에너지부 — 포츠머스 기체확산 공장 건설 사진 1952~1953 (미국 정부 저작물)",
    "항공사진: USDA Farm Service Agency, National Agriculture Imagery Program (NAIP) 2023 — 오하이오 파이크 카운티 (퍼블릭 도메인)",
    "백악관 공식 사진 (Official White House Photo, 퍼블릭 도메인) — 2025.4.30 Joyce N. Boghosian · 2025.7.23 AI 정상회의 · 2025.11.18 Daniel Torok",
    "總統府(중화민국 총통부) — 젠슨 황 사진 2023.11.9 (CC BY 2.0)",
    "Masaru Kamikura — 젠슨 황, GTC Japan 2016 (CC BY 2.0)",
    "Steve Jurvetson — 일리야 수츠케버 (2014, CC BY 2.0) · Village Global — 그렉 브록먼 (2019, CC BY 2.0)",
    "© European Union, 2026 — Nicolas Kovarik, 얀 르쿤 (CC BY 4.0)",
    "Fritzchens Fritz — 지포스 GTX 580 카드 · GF110 칩 다이 사진 (CC0)",
    "Oak Ridge National Laboratory — 타이탄 슈퍼컴퓨터 사진 2012 (CC BY 2.0) · Carlos Jones/ORNL — 서밋 슈퍼컴퓨터 사진 (CC BY 2.0)",
    "Norman P. Jouppi 외 — TPU v4 사진 (arXiv 2304.01433, CC BY 4.0)",
    "NASA/Brandon Hancock — 아르테미스 I 발사 2022.11.16 (퍼블릭 도메인) · NASA/NOAA — Blue Marble 2012 (미국 정부 저작물)",
    "Carol M. Highsmith, 미국 의회도서관 — 샌프란시스코 하이드 스트리트 (퍼블릭 도메인)",
    "레오나르도 다빈치 — 모나리자 (퍼블릭 도메인, Wikimedia Commons C2RMF 사본)",
    "문서 화면: SEC EDGAR 공시 원문(1999 공모 설명서, 8-K, 10-K, 10-Q, 실적 발표문) · SEC 보도자료 2022-79 · FTC 보도자료 2021.12.2 · 법무부 보도자료 2025.12.8 · 대통령 문서집 DCPD-202500787 · 알렉스넷 논문(NIPS 2012) 첫 쪽 문장을 다시 조판",
    "그래프: 나스닥 공식 일별 종가(분할 반영) × SEC 공시 발행 주식 수 · 지도: Natural Earth (퍼블릭 도메인)",
]


def _vis() -> dict:
    """화면 담당 파일들(eps/_nv_vis_*.py)의 VIS = {비트 번호 k: {"vis": …, "kw": {…}}} 를 합침 (뒤가 우선). 없으면 빈 표."""
    out = {}
    for part in ["a", "b", "c", "d", "e"]:
        try:
            out.update(importlib.import_module(f"._nv_vis_{part}", __package__).VIS)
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


LADDER = {   # 질문 사다리 (2026-11-11 v1.3): 같은 번호 두 번 금지 — 뼈대 docs/only_AI/엔비디아_대본_뼈대.md
    "Q1": "게임 그래픽카드를 만들던 회사가 어떻게 AI 공장의 보증인이 됐나",
    "Q2": "1993년의 젠슨은 무엇을 믿고 회사를 시작했나",
    "Q3": "같은 계산을 놓고 GPU는 CPU와 무엇이 달랐나",
    "Q4": "아무도 원하지 않던 기술에 회사는 무엇을 걸었나",
    "Q5": "게임도 휴대폰도 아닌 곳에서, 그 오랜 고집에 먼저 답한 것은 누구였나",
    "Q6": "내놓는 대로 팔려 나간 게임용 카드는 다 어디로 갔나",
    "Q7": "그 바닥에서 무엇이 판도를 뒤집었나",
    "Q8": "칩이 국가 안보의 문제가 되자 엔비디아에는 무엇이 달라졌나",
    "Q9": "국경 밖의 문이 닫히는 사이, 칩 안쪽에서는 어떤 벽이 높아지고 있었나",
    "Q10": "그렇게 사 모으는 메모리로 정점의 엔비디아는 무엇을 쌓고 있나",
    "Q11": "AI 칩의 왕좌는 앞으로도 엔비디아의 것일까",
    "Q12": "고객마저 자기 칩을 만드는 지금, 엔비디아는 무엇으로 버티나",
    "Q13": "지금 장난감이라 여기는 것 가운데 무엇이 30년 뒤의 GPU가 될까 (열린 질문)",
}


def nvidia() -> dict:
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
        "2026년 8월, 엔비디아는 오하이오의 옛 우라늄 농축 공장 터에 들어설 AI 공장의 임대를 보증했습니다. 세입자는 오픈AI, 보증 상한은 1,050억 달러(약 140조 원)입니다.",
        "1993년 24시간 식당에서 게임 그래픽 칩을 구상하던 회사는 어떻게 AI 공장의 보증인이 됐을까요.",
        "화면의 점 수백만 개를 한꺼번에 칠하는 GPU의 원리, 아무도 원하지 않던 CUDA, 딥러닝에 건 젠슨 황의 '우리가 만들지 않으면 그들은 올 수 없다'는 셈법,",
        "가장 나빴던 2008년에도 늘린 연구개발비, 알렉스넷의 그래픽카드 두 장, 누가 사 갈지 고를 수 없던 만능 칩과 2022년의 바닥, 챗GPT 뒤의 폭발과 딥시크 충격,",
        "수출 규제와 메모리 벽, 베라 루빈까지 — 그리고 같은 2006년에 전용 칩 TPU라는 다른 길을 고민한 구글과, CUDA라는 판의 이야기를 정리했습니다.",
        "",
        "지금 우리가 장난감이라 여기는 것 가운데 무엇이 30년 뒤의 GPU가 될까요?",
        "",
        "[숫자 기준] 환율 1달러 = 1,334원 (미 연준 FRED DEXKOUS, 2026년 10월 30일). 2026년 11월 10일까지 공개된 자료 기준.",
        "시가총액은 나스닥 공식 종가 × SEC 공시 주식 수로 계산했습니다(분할 반영). 엔비디아 회계연도는 1월 말에 끝나므로 영상에서는 '2025년 2월~2026년 1월'처럼 기간으로 말했습니다.",
        "회사 전망·성능 배수(베라 루빈 10분의 1, TPU 15~30배·메모리를 바꾸면 세 배라는 논문 추산, HBM4 대역폭 2배)는 회사·논문의 주장으로, 보도(딥시크 날 성명, 앤트로픽 TPU 100만 개)는 보도로, 밀수 사건은 법무부가 밝힌 혐의로 밝혔습니다.",
        "2026년 11월 17일 3분기 실적 발표 전 기준입니다.",
        "",
        "[주요 출처]",
        "- SEC EDGAR(엔비디아, CIK 1045810): 1999년 공모 설명서(NV1·NV2·리바 128·초기 매출·다이아몬드 86%) · 2009 회계연도 10-K(CUDA 개발자 2만5천 명·대학 100곳·제너럴 밀스, 연구개발비·연구 인력) · 2022 회계연도 10-K(채굴 성능 제한 LHR·채굴 전용 칩 CMP) · 2026 회계연도 10-K(고객 22%·14%, 개발자 750만 명, CUDA·생태계 서술, 그록 주석, 연대기) · 2027 회계연도 1·2분기 10-Q(중국 '사실상 배제', H20, 칩 추적 경고, 중국발 공개 모델 위험, 자체 칩 위험)",
        "- SEC 8-K: 노트북 칩 결함(2008.7.2) · 감원(2008.9.18) · 2009.2.10 실적 · 2018.11.15 실적 · 2022.8.31 수출 허가 · Arm 해지(2022.2.8) · 멜라녹스(2019.3.11) · H20(2025.4.15) · SB에너지 PORTS-파이크 임대 보증(2026.8.17, 상한·보증 종료 조건·배타적 호스팅) · 허깅페이스 인수 계약(2026.9.2, 중국발 공개 모델 위험) · 실적 발표(2023.5.24, 2026.2.25, 2026.5.20, 2026.8.26)·CFO 해설",
        "- 나스닥 공식 일별 시세(1999.1.22~2026.11.10, 분할 반영) · SEC XBRL companyfacts(연매출·연구개발비)",
        "- 엔비디아 뉴스룸·블로그: 회사 연대기 · 데니스(2023.9.26) · 국립대만대 졸업식(2023.5.27) · 칼텍 졸업식(2024.6.14, 딥러닝 투자·0달러 시장과 로봇) · 젠슨 블로그(2016.1.12) · CPU와 GPU의 차이(2009) · NVISION 08 · DGX-1(2016.4.5) · 오픈AI 10GW(2025.9.22) · GTC 2023·2026 · 컴퓨텍스 2026 · 델 테크놀로지스 월드(2026.5) · 서울(2026.6) · AI 서밋(2026.7.24) · 메모리 설명(2026.11.5) · GTC 2026 소식(파인먼·로자) · 베라 루빈 · 그록 3 LPX · NVLink Fusion",
        "- 미국 정부: SEC 보도자료 2022-79 · FTC(2021.12.2) · 법무부(2025.12.8) · 대통령 문서집 DCPD-202500787(2025.7.23 연설) · 미 에너지부 PPPO 'Portsmouth Background'(1952년 착공, 핵잠수함·핵무기용 우라늄 농축, 2001년 5월 농축 종료)",
        "- 엔비디아 CUDA 문서: CUDA 설치 안내서(리눅스, CUDA 13.5) · CUDA 툴킷 이용 약관(2026.1.26 갱신) · CUDA 툴킷 기록(1.0 = 2007.6, 13.5.0 = 2026.11)",
        "- 논문: 크리제브스키·수츠케버·힌턴 '알렉스넷'(NeurIPS 2012) · 주피 외 'TPU 데이터센터 성능 분석'(arXiv 1704.04760, 15~30배·와트당 30~80배·학습은 시중 GPU·단순함·물결 계산·메모리를 바꾸면 세 배)",
        "- 기관·다른 회사: 코츠 외 'COTS HPC 시스템으로 딥러닝'(ICML 2013) · 일리노이대 ECE(첫 CUDA 우수 센터, 2008) · TOP500(2012.11) · OLCF 타이탄 · ethereum.org(머지) · 엔비디아 블로그 수츠케버 대담(2023.3.22) · 오픈AI 발표(2026.2.27 투자, 할라피뇨 2026.6.24, 브로드컴 2025.10.13, AMD·세레브라스) · SK하이닉스 HBM4 보도자료(2025.9.12, 재게재본) · 구글 8세대 TPU(2026.4) · 구글 클라우드 A5X(2026.5)·베라 루빈 정식 제공(2026.10.21)",
        "- 보도(영상에서 '보도'로 밝힘): CNBC 등(2025.1.27 엔비디아 성명) · 앤트로픽 TPU 100만 개(2025.10)",
        "",
        "[자료]",
        *[f"- {c}" for c in CREDITS],
        "",
        "#엔비디아 #젠슨황 #CUDA #가속컴퓨팅 #GPU #인공지능 #HBM",
    ])
    return {"key": "nvidia", "series": "only-AI", "length": (30, 40), "look": "noir", "file": "AI_02_nvidia_cuda", "yt_title": YT, "desc": desc, "title": ["", ""],
            "beats": beats, "images": IMAGES, "geo": "assets/geo/world.json", "size": [1920, 1080], "style": "collage", "mood": "ai", "mascot": False,
            "page": 30, "hook_gap": 42, "hook_shake": 0.25, "workers": 3, "outro": 12.0, "crf": 23, "tc_silence": 200, "tight": (0.9, 0.7), "breathe": (0.75, 1.55, 3.0),
            "nine": False, "promise": ["가속 컴퓨팅"], "hero": HERO, "jargon": JARGON, "plain_en": PLAIN_EN,
            "story": {"claim": "우리가 만들지 않으면, 그들은 올 수 없다", "words": ["가속 컴퓨팅", "CUDA", "장난감"], "fall": fall, "turn": turn},
            "ladder": LADDER,
            "footage": sorted({it.get("clip") for b in beats for it in b["vis"].get("items", []) if it.get("type") in ("footage", "nx_cine") or str(it.get("type", "")).startswith("nx")} - {None}
                              | {c[0] for b in beats for it in b["vis"].get("items", []) for c in it.get("seq", [])}),
            "assets": {"films": FILMS, "footage": FOOTAGE, "images": DOWNLOAD, "film_vf": FILM_VF}}


def _thumb(ep):
    """썸네일 한 장 (A/B 없음) — 채널 고유 '어둡고 신비로운 판', 편마다 색·구도·글꼴을 다르게 (2026-11-12 사용자 지시):
    엔비디아 = 차가운 강철빛 + 낮은 빨강(불씨) · 거울 구도(인물 왼쪽, 제목 오른쪽 정렬) · IBM 플렉스 산스 KR.
    글귀는 첫 30초의 고리 그대로(끌림 평가: 제목 되풀이 → 콜드 오픈 약속): 큰 글자 '1,050억 달러의 / 보증'(불씨색) ·
    라벨 '엔비디아의 AI 전략 · CUDA' · 한 줄 '옛 우라늄 공장 터의 AI 공장'. 뒤에 포츠머스 우라늄 농축 공장 건설 사진
    (미국 에너지부 1952~53, 퍼블릭 도메인)을 옅은 강철 결로. 왼쪽 강철빛 흑백 인물(젠슨 황, 總統府 2023, CC BY 2.0)."""
    from ._kit import I
    N = {"in": "none"}
    EMB, ICE = "#de5a42", "#e6ebf0"
    return {"vignette": 0.35, "art": [],
            "over": [I("nxthumb_grad", 0, x=960, y=540, w=1920, h=1080, dir="h", stops=[[0, "#05070a"], [1, "#0b1119"]], **N),
                     I("nxthumb_photo", 0, img="nva_doe_c2", x=1320, y=540, w=1200, h=1080, fx=0.55, fy=0.45, zoom=1.0, alpha=0.42,
                       grade="grayscale(1) brightness(0.48) contrast(1.35)", tint="rgba(40,70,110,0.25)", fade={"l": 420, "t": 120, "b": 160}, **N),
                     I("nxthumb_photo", 0, img="g2_jensen_2023", x=520, y=540, w=1040, h=1080, fx=0.55, fy=0.40, zoom=1.08,
                       grade="grayscale(1) brightness(0.95) contrast(1.28)", tint="rgba(40,70,110,0.16)", fade={"r": 520, "b": 170}, **N),
                     I("nxthumb_grad", 0, x=200, y=540, w=400, h=1080, dir="h", stops=[[0, "rgba(4,6,9,0.9)"], [1, "rgba(4,6,9,0)"]], **N),   # 뒤 회색 벽 누름
                     I("nxthumb_text", 0, s="엔비디아의 AI 전략 · CUDA", x=1800, y=318, size=66, family="PlexKR", weight=700, fill=EMB,
                       align="right", track=3, shadow=False, **N),
                     I("nxthumb_text", 0, s="1,050억 달러의", x=1800, y=490, size=140, family="PlexKR", weight=700, fill=ICE, align="right", **N),
                     I("nxthumb_text", 0, s="보증", x=1806, y=700, size=230, family="PlexKR", weight=700, fill=EMB, align="right", **N),
                     I("nxthumb_line", 0, pts=[[1230, 822], [1800, 822]], width=3, color=EMB, alpha=0.9, **N),
                     I("nxthumb_text", 0, s="옛 우라늄 공장 터의 AI 공장", x=1800, y=896, size=72, family="PlexKR", weight=700, fill="#cdd5dd",
                       align="right", **N)]}


EPISODE = {"nvidia": nvidia}
THUMBS = {"nvidia": _thumb}
