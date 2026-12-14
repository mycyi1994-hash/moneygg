"""only-AI 2편(엔비디아) 홍보 쇼츠 4편 (세로 9:16, 55~65초, 어두운 판 + 진짜 자료) — 틀은 openai_shorts.py 와 같음.

대본 = eps/_nv_shorts_script.py (근거 = 본편과 같은 사실표 ID, scratchpad/nvidia/facts.csv) · 화면 = eps/_nv_svis_s1~s4.py (VIS = {비트 번호: {"vis", "kw"}}),
이 편들 전용 조각 = web/scenes/paper_noir_nvs1~nvs4.js (nxnvs1_… 등). 세로 패널 1080×960 (가운데 540, 910) · 위 제목 2줄 · 아래 자막.
목소리 Typecast 수호 1.0 (500자 이하 덩어리 · 받아쓰기 대조), 음악 mood 'ai', 마스코트 없음, 8.5 행동강령 v2 검사(r85).
"""

from __future__ import annotations

import importlib
import re

from ..paper import pbeat
from ._kit import I, scard
from ._nv_assets import DOWNLOAD, FILM_VF, FILMS, FOOTAGE, IMAGES
from ._nv_shorts_script import LADDER, SHORTS

MAIN = "젠슨 황의 '가속 컴퓨팅'에서 시작된 엔비디아의 AI 전략, CUDA"
FILES = {"nv_s1": "AI_02s1_ports_guarantee", "nv_s2": "AI_02s2_worst_year", "nv_s3": "AI_02s3_twelve_gpus", "nv_s4": "AI_02s4_sandkyan"}
PROMISE = {"nv_s1": ["가속 컴퓨팅"], "nv_s2": ["CUDA"], "nv_s3": ["CUDA"], "nv_s4": ["CUDA"]}
WORDS = {"nv_s1": ["보증"], "nv_s2": ["연구"], "nv_s3": ["한꺼번에"], "nv_s4": ["국경"]}      # 주제 낱말 (앞에서 깔고 끝에서 회수)
PLAIN_EN = ["AI", "GPU", "CPU", "CUDA", "CEO", "PC", "H100", "H200", "H20", "A100", "X"]
JARGON = ["시가총액", "코어", "신경망", "딥러닝", "공시", "신용등급", "연구개발비", "순손실"]

SRC = {   # 쇼츠마다 설명란 '자료' 줄 (본편 사실표와 같은 1차 자료)
    "nv_s1": [
        "엔비디아 8-K (2026.8.17, SEC EDGAR): SB에너지 PORTS-파이크 캠퍼스 임대 보증 — 상한 1,050억 달러 · 세입자 오픈AI 계열사 · 20년 임대 · 2028년부터 단계 가동 · "
        "파산·임대료 미납 시 부족분 지급 · '제한적 예외를 빼면' 엔비디아 AI 공장만(배타적 호스팅) · 약 3.8GW 추가 확보 선택권",
        "엔비디아 보도자료 (2026.8.17): 젠슨 황 'We are securing long-lived infrastructure for NVIDIA compute …'",
        "미국 에너지부 PPPO 'Portsmouth Background': 1952년 착공, 핵잠수함·핵무기용 농축 우라늄, 2001년 5월 농축 종료",
        "엔비디아 2026 회계연도 10-K: 가속 컴퓨팅 회사로서의 자기 서술",
    ],
    "nv_s2": [
        "엔비디아 8-K (2008.7.2): 노트북용 GPU·칩셋 'weak die/packaging material set', 1.5억~2억 달러 충당",
        "나스닥 공식 일별 종가(분할 반영): 2008.7.3 하루 −30.7% · 2007.10.17 고점 → 2008.11.20 바닥 −85.1% (바닥 시가총액 = 종가 × SEC 공시 주식 수)",
        "엔비디아 8-K (2008.9.18): 약 360명 감원 · 임원 성과급 0 · 실적 발표 (2009.2.10): 2009 회계연도 매출 34억 달러(−16%), 순손실, 젠슨 황 'one of our best years of innovation … CUDA and Tesla'",
        "엔비디아 2009 회계연도 10-K: 연구개발비 6.92억 → 8.56억 달러 · SEC XBRL: 2009~2016 회계연도 연매출 33억~50억 달러",
        "엔비디아 블로그: 국립대만대 졸업식 연설 (2023.5.27, 2007년 CUDA를 모든 GPU에) · GTC 2026 CUDA 20주년 패널 (파울리우스 미치케비치우스 'nobody wanted GPUs')",
    ],
    "nv_s3": [
        "젠슨 황 블로그 (2016.1.12, 엔비디아): 구글 브레인 고양이 실험 CPU 2,000개 · 브라이언 카탄자로와 앤드루 응 팀 'GPU 12개 = CPU 2,000개의 딥러닝 성능'",
        "엔비디아 'CPU와 GPU의 차이' (2009): 수백 개의 코어 · 수천 개의 스레드를 동시에 · 엔비디아 2026 회계연도 10-K: 2006년 CUDA",
        "엔비디아 2026 회계연도 10-K: 2006년 CUDA · 2012년 알렉스넷 'AI의 빅뱅'",
        "크리제브스키 · 수츠케버 · 힌턴 'ImageNet Classification with Deep Convolutional Neural Networks' (NIPS 2012): GTX 580 두 장 · top-5 오류 15.3% vs 26.2%",
        "엔비디아 블로그 수츠케버 대담 (2023.3.22)",
    ],
    "nv_s4": [
        "미국 법무부 보도자료 (2025.12.8, '게이트키퍼 작전'): 최소 1.6억 달러어치 H100·H200 밀수출 혐의 · 엔비디아 라벨을 떼고 'SANDKYAN' 가짜 회사 이름 · 5천만 달러 넘는 GPU·현금 압수 (혐의 단계)",
        "엔비디아 8-K (2022.8.31): A100·H100 중국·러시아 수출 허가 요구 · 8-K (2025.4.15): H20 허가 요구",
        "엔비디아 10-Q (2026.8.26): H20 45억 달러 비용 · 2025.8 허가에도 중국 정부가 구매를 막음 · 'effectively foreclosed … helped our competitors build larger developer and customer ecosystems'",
        "엔비디아 CUDA 설치 안내서 (CUDA를 쓸 수 있는 GPU = 엔비디아 그래픽카드)",
    ],
}
KRW = {"nv_s1": "환율 1달러 = 1,334원 (미 연준 FRED DEXKOUS, 2026년 10월 30일). "}
TAGS = {"nv_s1": "#엔비디아 #오픈AI #포츠머스 #AI공장 #쇼츠", "nv_s2": "#엔비디아 #CUDA #젠슨황 #2008년 #쇼츠",
        "nv_s3": "#엔비디아 #GPU #알렉스넷 #딥러닝 #쇼츠", "nv_s4": "#엔비디아 #수출규제 #H20 #CUDA #쇼츠"}

# 설명란 [자료] — 화면에 실제로 쓴 자료만 (그림 이름 → 저작자·라이선스 줄). 조판한 문서·그래프는 CREDIT_X 로 편마다 더함
CREDIT_IMG = {
    "nva_doe_c1": "미국 에너지부 — 포츠머스 기체확산 공장 건설 사진 1952~1953 (미국 정부 저작물)",
    "nva_doe_c2": "미국 에너지부 — 포츠머스 기체확산 공장 건설 사진 1952~1953 (미국 정부 저작물)",
    "nva_naip": "항공사진: USDA Farm Service Agency, NAIP 2023 — 오하이오 파이크 카운티 (퍼블릭 도메인)",
    "nva_doc_8k": "문서 화면: 엔비디아 8-K (2026.8.17), SEC EDGAR 공개 기록",
    "nve_jh_wh25": "Official White House Photo by Joyce N. Boghosian — 2025.4.30 젠슨 황 (퍼블릭 도메인)",
    "g2_jensen_2023": "總統府(중화민국 총통부) — 젠슨 황 사진 2023.11.9 (CC BY 2.0)",
    "nvd_jensen_gtcj": "Masaru Kamikura — 젠슨 황, GTC Japan 2016 (CC BY 2.0)",
    "nvb_8k0702": "문서 화면: 엔비디아 8-K (2008.7.2), SEC EDGAR 공개 기록",
    "nvb_8k0918": "문서 화면: 엔비디아 8-K (2008.9.18), SEC EDGAR 공개 기록",
    "nvb_pr0210": "문서 화면: 엔비디아 실적 발표문 (2009.2.10), SEC EDGAR 공개 기록",
    "nvb_10k09rd": "문서 화면: 엔비디아 2009 회계연도 10-K, SEC EDGAR 공개 기록",
    "nvb_10k26": "문서 화면: 엔비디아 2026 회계연도 10-K, SEC EDGAR 공개 기록",
    "nvb_mona": "레오나르도 다빈치 — 모나리자 (퍼블릭 도메인, Wikimedia Commons C2RMF 사본) — 점 그림 재연의 색",
    "nvc_gtx580": "Fritzchens Fritz — 지포스 GTX 580 카드 사진 (CC0)",
    "nvb_titan": "Oak Ridge National Laboratory — 타이탄 슈퍼컴퓨터 사진 2012 (CC BY 2.0)",
    "h2_die": "Fritzchens Fritz — GF110(지포스 GTX 580) 칩 다이 사진 (CC0)",
    "sutskever": "Steve Jurvetson — 일리야 수츠케버 (2014, CC BY 2.0)",
    "nvd_doc_8k22": "문서 화면: 엔비디아 8-K (2022.8.31), SEC EDGAR 공개 기록",
    "nvd_doc_8k22_head": "문서 화면: 엔비디아 8-K (2022.8.31), SEC EDGAR 공개 기록",
    "nvd_doc_10q_d5": "문서 화면: 엔비디아 10-Q (2026.8.26), SEC EDGAR 공개 기록",
    "nvd_doc_10q_h20": "문서 화면: 엔비디아 10-Q (2026.8.26), SEC EDGAR 공개 기록",
    "nvd_doc_10q_fore": "문서 화면: 엔비디아 10-Q (2026.8.26), SEC EDGAR 공개 기록",
    "nvd_wh_summit": "Official White House Photo (2025.7.23 AI 정상회의, 퍼블릭 도메인)",
}
CREDIT_X = {   # 그림 파일이 아닌 화면 자료 (다시 조판한 문서 · 그래프 · 지도)
    "nv_s1": [],
    "nv_s2": ["그래프: 나스닥 공식 일별 종가(분할 반영) · SEC XBRL(연매출·연구개발비)"],
    "nv_s3": ["문서 화면: 알렉스넷 논문(NIPS 2012) 첫 쪽 · 엔비디아 2026 회계연도 10-K 문장을 다시 조판"],
    "nv_s4": ["문서 화면: 미국 법무부 보도자료(2025.12.8) 문장을 다시 조판 · 지도: Natural Earth (퍼블릭 도메인)"],
}


def _plain_cap(cap: str) -> str:
    return re.sub(r"[*|^]", "", cap)


def _svis(key: str) -> dict:
    n = key.rsplit("s", 1)[-1]
    try:
        return dict(getattr(importlib.import_module(f"._nv_svis_s{n}", __package__), "VIS", {}))
    except ModuleNotFoundError:
        return {}


def _placeholder(note: str) -> dict:
    return {"kind": "items", "items": [scard(0, 540, 910, 960, 220, [(note[:40], 44, "sans", "#1b1b1f")])]}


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
    used = {it.get("img") for b in beats for it in b["vis"].get("items", [])} - {None}
    cred = []
    for c in [CREDIT_IMG[k] for k in sorted(used) if k in CREDIT_IMG] + CREDIT_X[key]:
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
        KRW.get(key, "") + "2026년 11월 10일까지 공개된 자료 기준. 혐의·회사 주장·보도는 영상에서 그렇게 밝혔습니다.",
        "",
        "[자료]",
        *[f"- {c}" for c in cred],
        "",
        TAGS[key],
    ])
    return {"key": key, "series": "only-AI", "look": "noir", "file": FILES[key], "yt_title": sh["yt"], "desc": desc, "title": sh["title"], "beats": beats,
            "images": {k: v for k, v in IMAGES.items() if k in used} or {"nva_naip": IMAGES["nva_naip"]},
            "style": "collage", "mood": "ai", "mascot": False,
            "hook_shake": 0.3, "tc_silence": 200, "tight": (0.5, 0.36), "outro": 1.8,
            **({"geo": "assets/geo/world.json"} if any(it.get("type") == "nxnvd_world" for b in beats for it in b["vis"].get("items", [])) else {}),
            "r85": True, "promise": PROMISE[key], "hero": sh["hero"], "plain_en": PLAIN_EN, "jargon": JARGON, "ladder": LADDER[key],
            "story": {"claim": sh["claim"], "words": WORDS[key], "fall": fall, "turn": turn},
            "footage": sorted({it.get("clip") for b in beats for it in b["vis"].get("items", []) if it.get("type") in ("footage", "nx_cine") or str(it.get("type", "")).startswith("nx")} - {None}),
            "assets": {"films": FILMS, "footage": FOOTAGE, "images": DOWNLOAD, "film_vf": FILM_VF}}


# 썸네일 (쇼츠도 한 장 — A/B 없음): 어두운 우주 바탕 + 큰 금빛 글 한 줄(10자 이하) + 미색 두 줄 (모두 화면 높이 7.5% 이상)
THUMB_TXT = {
    "nv_s1": ("*1,050억 달러*", "옛 우라늄 공장 터", "가속 컴퓨팅"),
    "nv_s2": ("*−30.7%*", "그해 더 건 것", "CUDA"),
    "nv_s3": ("*12 = 2,000*", "GPU와 CPU", "CUDA"),
    "nv_s4": ("*SANDKYAN*", "라벨을 바꾼 칩", "CUDA"),
}


def _thumb(key: str):
    def spec(ep):
        from ._oa_nx import space
        a, b, c = THUMB_TXT[key]
        return {"vignette": 0.6,
                "art": [space(0, seed=17, n=420, drift=0, neb=True, a=0.9, w=1080, h=1920, x=540, y=960),
                        I("shade", 0, side="all", a=0.25, span=1.0, **{"in": "none"})],
                "over": [I("thumb_big", 0, enter="none", s=a, x=540, y=760, size=190, font="pre", fill="#ffffff", accent="#e8c75a",
                           stroke="#141413", rot=0, maxW=1000, z=6),
                         I("thumb_big", 0, enter="none", s=b, x=540, y=980, size=150, font="pre", fill="#ece6d6", accent="#e8c75a", rot=0, maxW=1000, z=6),
                         I("thumb_big", 0, enter="none", s=c, x=540, y=1500, size=150, font="pre", fill="#ece6d6", accent="#e8c75a",
                           strip="#141413", rot=0.02, maxW=900, z=6)]}
    return spec


EPISODE = {k: (lambda k=k: _short(k)) for k in SHORTS}
THUMBS = {k: _thumb(k) for k in SHORTS}
