"""엔비디아 편 화면 d (2026-11-11) — 7장 '하루 만의 24%' · 8장 '국경과 메모리' (pos 107~142, k 110 ~ 146, 36비트).
안내 = scratchpad/nvidia/brief_vis.md · 담당 목록 = scratchpad/nvidia/vis_d.md · 공통 조각 = _oa_nx.py · 오픈AI 편 조각(paper_noir_h3.js nxh3_page,
paper_noir_h2.js nxh2_paper, g5·g6 등)은 이름 그대로 부름 · 이 구간 전용 조각 = web/scenes/paper_noir_nvd.js (nxnvd_…).
사실·숫자·날짜는 자막·화면 메모·사실표(scratchpad/nvidia/facts.csv, 비트의 ids)와 같음. 숫자는 한 화면에 하나씩.

흐름 (같은 자리·같은 그림으로 이어지는 모티프)
- 7장: 장 표지 → 어둠 속 말풍선 하나 → 말풍선마다 칩 불빛 → 분필 '추론' → 손에 쥔 휴대폰 → 실적 발표문(실제 공시) → 하루 막대 +24.4%(나스닥)
  → 젠슨(CC BY) + 선반이 금빛으로 → 빈 가게에 손님 → 매출 계단 → 웨이퍼의 두 조각(청사진) → 같은 하루 막대가 −16.97%로 꺼짐(눈)
  → 저울 → 백악관 사진(퍼블릭 도메인) → 연설 녹취(대통령 문서집) → 세계 지도의 국경에 걸린 칩 '?'
- 8장: 장 표지 → 같은 지도: 중국·러시아 국경이 붉게 + 8-K → 깎은 칩도 막힘, 사우디·UAE·베트남이 빛남 + 10-Q → 뒷길(점선) + 법무부 발표
  → 창고 라벨 바꿔 달기(분필 재연, 얼굴·이름 없음) → 압수 더미 → 10-Q 'H20' + 좁아지는 길 → 문 두 짝 → 검사대 25% 꼬리표
  → 10-Q '사실상 배제' → 원그래프 1% → 막대 41→31% → 칩 추적·자물쇠 → 지도가 칩 다이로 → 메모리 벽 → 3장의 화가들과 늦게 오는 물감(HBM)
  → HBM 세대 계단 → 젠슨(퍼블릭 도메인) + 한국 지도 → 저녁 식탁 → 의향서 → HBM 단면 둘 → 공급 약정 막대(메모리로 차오름) → 과자 → 산꼭대기 '?'
바탕 돌려 쓰기: 우주 · 검정 판 · 칠판(chalk) · 청사진(blueprint) · 실사(cine) · 실제 문서 인화
끊김 금지: 큰 그림·실사 페이드인 0.6초 이상, 번쩍임 없음, 전환은 dissolve·black·cut 만.
"""
import re

from ._kit import I
from ._oa import V, num
from ._oa_nx import cine, const, dicon, dpath, flow, ground, qmark, space
from ._oa_vis_mj import label, src, word

LIGHT, GOLDT, REDT, GRAYT = "#f3efe6", "#e8c75a", "#d0655b", "#a7a296"
CAPT = "#d9d3c4"                                   # 실사 위 이름표 (밝은 회색)

WHP = "Official White House Photo (퍼블릭 도메인)"
WHP_DT = "Official White House Photo by Daniel Torok (퍼블릭 도메인)"
KAMI = "Photo: Masaru Kamikura, CC BY 2.0"
SEC = "자료: SEC EDGAR 엔비디아 공시 원문 (미국 정부 공개 기록)"
NASDAQ = "주가: 나스닥 공식 일별 종가 (분할 반영)"
GEO = "지도: Natural Earth (퍼블릭 도메인)"
DCPD = "자료: 미국 대통령 문서집 DCPD-202500787 (govinfo)"
DOJ = "자료: 미국 법무부 보도자료 (2025.12.8)"
NVB = "자료: 엔비디아 블로그 (회사 설명)"

VIS = {}

# ---- 조각 속 cue 점검 (엔진은 t·out 만 검사하고, 조각 속 모르는 cue 는 0초로 처리함)
_SKIP = {"type", "s", "label", "img", "clip", "icon", "font", "color", "align", "grade", "name", "text", "sub", "caption", "in", "outIn", "lab", "sign",
         "la", "lb", "mode", "fake_s", "crew", "title", "authors", "body", "site", "date", "kind", "venue", "vals", "steps", "hi", "chips", "rgb", "hl"}
_TOKENS = {"red", "gold", "ghost", "teal", "x", "none", "end", "fade", "wipe", "pile", "label"}
_ID = re.compile(r"[a-z][a-z0-9_]*")


def _strs(v):
    if isinstance(v, str):
        yield v
    elif isinstance(v, (list, tuple)):
        for x in v:
            yield from _strs(x)


def put(k, items, kw=None, **vk):
    kw = kw or {}
    cue = kw.get("cue") or {}
    for it in items:
        for key, v in it.items():
            if key in _SKIP:
                continue
            for s in _strs(v):
                if _ID.fullmatch(s) and s not in _TOKENS:
                    assert s in cue, f"nvd k={k}: 조각 {it.get('type')}.{key} 의 cue '{s}' 가 cue={{…}} 에 없음 ({sorted(cue)})"
        for key in ("hi", "chips", "vals", "steps"):              # 목록 속 cue (나라 빛 · 칩 출발 · 막대 · 계단)
            rows = it.get(key)
            for row in rows if isinstance(rows, list) else []:
                for s in row:
                    if isinstance(s, str) and _ID.fullmatch(s) and s not in _TOKENS:
                        assert s in cue, f"nvd k={k}: {key} 의 cue '{s}' 가 cue={{…}} 에 없음"
        for row in it.get("hl") or []:                                # 형광펜 cue (조판 = [줄, cue, …] · 문서 사진 = [u0, v0, u1, v1, cue, …])
            c = row[1] if it.get("type") == "nxh2_paper" else row[4]
            assert not isinstance(c, str) or c in cue, f"nvd k={k}: 형광펜 cue '{c}' 가 cue={{…}} 에 없음"
    assert kw.get("hook_cue") is None or kw["hook_cue"] in cue, f"nvd k={k}: hook_cue 없음"
    VIS[k] = {"vis": V(items, **vk), "kw": kw}


def N(name, t=0, **kw):
    """이 구간 전용 조각 (web/scenes/paper_noir_nvd.js 의 nxnvd_<name>)."""
    return I("nxnvd_" + name, t, **{"in": "none", **kw})


def page(t, img, x, y, w, h, hl=(), **kw):
    """실제 문서 한 쪽 인화 (paper_noir_h3.js nxh3_page): 영화 색 + 가장자리 어둠 + 천천히 다가감 + 금빛 형광펜 hl [[u0,v0,u1,v1,cue,색,초]]."""
    return I("nxh3_page", t, img=img, x=x, y=y, w=w, h=h, hl=[list(r) for r in hl], **{"in": "none", "fin": 0.8, **kw})


def paper(t, **kw):
    """직접 조판한 인화지 (paper_noir_h2.js nxh2_paper)."""
    return I("nxh2_paper", t, **{"in": "none", "fin": 0.7, **kw})


def fixed(it):
    it["depth"] = 0
    return it


# 하루 등락(%) — 나스닥 공식 일별 종가(분할 반영, scratchpad/nvidia/dl/nvda_daily_nasdaq.csv)로 계산
DAYS23 = [("5.5", 4.06), ("5.8", 1.64), ("5.9", -1.99), ("5.10", 1.1), ("5.11", -1.06), ("5.12", -0.83), ("5.15", 2.16), ("5.16", 0.9), ("5.17", 3.3),
          ("5.18", 4.97), ("5.19", -1.31), ("5.22", -0.28), ("5.23", -1.57), ("5.24", -0.49), ("5.25", 24.37), ("5.26", 2.54), ("5.30", 2.99),
          ("5.31", -5.68), ("6.1", 5.12), ("6.2", -1.11), ("6.5", -0.4)]
DAYS25 = [("1.3", 4.45), ("1.6", 3.43), ("1.7", -6.22), ("1.8", -0.02), ("1.10", -3.0), ("1.13", -1.97), ("1.14", -1.1), ("1.15", 3.4), ("1.16", -1.96),
          ("1.17", 3.1), ("1.21", 2.27), ("1.22", 4.43), ("1.23", 0.1), ("1.24", -3.12), ("1.27", -16.97), ("1.28", 8.93), ("1.29", -4.1),
          ("1.30", 0.77), ("1.31", -3.67), ("2.3", -2.84), ("2.4", 1.71)]

# 세계 지도 (대서양 가운데, 미국 왼쪽 · 중국 오른쪽) — 7장 끝 · 8장 앞에서 같은 투영
WPROJ = {"lon0": 5, "lat0": 32, "kx": 6.3}
WBOX = [-135, -15, 155, 75]
US, CN_W = (-98, 39), (104, 33)


def world(t=0, x=960, y=470, draw=1.6, **kw):
    return N("world", t, x=x, y=y, proj=WPROJ, box=WBOX, draw=draw, **kw)


EPROJ = {"lon0": 82, "lat0": 42, "kx": 7.2}          # 8장: 유라시아 (중국·러시아·중동·동남아)
EBOX = [-30, -15, 165, 80]
PL = "rgba(10,11,14,0.62)"                              # 지도 위 글 뒤 옅은 띠


def eurasia(t=0, x=760, y=470, draw=1.6, **kw):
    return N("world", t, x=x, y=y, proj=EPROJ, box=EBOX, draw=draw, **kw)


# ===================================================================================================== 7장 · 하루 만의 24%
# 110 — 장 표지(우주) → 어둠 속에서 말풍선 하나가 켜지고 점 셋이 깜빡이다 답 줄이 쳐짐 → '챗GPT'
put(110, [
    space(0, seed=110, drift=4, a=0.9),
    label(0.1, "7장", 960, 300, size=64, color=GRAYT, out="chat", odt=-0.35, odur=0.5),
    word(0.3, "하루 만의 24%", 960, 440, size=124, color="#ffffff", out="chat", odt=-0.35, odur=0.5),
    N("bubble", "chat", x=960, y=370, w=620, h=300, at=0, reply=1.5),
    word("gpt", "챗GPT", 960, 700, size=112, color=GOLDT),
    label("gpt", "2022년 말 · 대화하는 AI", 960, 800, size=44, color=LIGHT, dt=0.5),
], {"cue": {"chat": "대화하는", "gpt": "챗GPT"}}, trans="black")

# 111 — 왼쪽: GPU 들판이 물결처럼 켜짐(학습) · 오른쪽: 질문 말풍선이 늘 때마다 아래 칩 불빛이 하나씩 켜짐
put(111, [
    I("nxg5_chips", "train", x=520, y=470, w=720, h=440, cell=30, dur=1.8, **{"in": "none"}),
    word("train", "학습", 520, 175, size=100, color=LIGHT),
    label("many", "수많은 GPU", 520, 770, size=48, color=GOLDT),
    dpath(0.2, [[(960, 210), (960, 760)]], draw=0.8, width=2, color="#5a5650"),
    N("asks", "ask", x=1420, y=420, w=680, h=420, n=64, dur=4.2, ch=230),
    word("ask", "질문할 때마다", 1420, 175, size=80, color=LIGHT),
    label("calc", "GPU가 답을 다시 계산", 1420, 770, size=48, color=GOLDT),
], {"cue": {"train": "학습할", "many": "수많은", "ask": "질문할", "calc": "계산합니다."}}, trans="dissolve")

# 112 — 칠판: 질문 쪽지 → GPU → 답 쪽지, '추론' → '늘수록'에 사람이 늘고 화살표가 굵어지며 칩이 달아오름
put(112, [
    N("infer", 0, x=960, y=400, gap=560, q="ask", c="calc", a="il", more="more"),
    word("inf", "추론", 960, 170, size=124, color=GOLDT),
    label("ask", "질문", 400, 540, size=52, color=LIGHT),
    label("il", "답", 1520, 540, size=52, color=GOLDT),
    label("more", "쓰는 사람이 늘수록 계산도 늘어남", 1240, 760, size=46, color=LIGHT),
], {"cue": {"ask": "질문을", "calc": "계산하는", "il": "일을", "inf": "추론이라고", "more": "늘수록"}, "hook_cue": "inf"}, trans="dissolve", bg="chalk")

# 113 — 우주: 손에 쥔 휴대폰의 화면이 켜짐 + 'AI의 아이폰 순간' → '손에'에 작은 휴대폰들이 하나씩 켜짐
_PH = [[-390 + (i % 9) * 98, -40 + (i // 9) * 108] for i in range(18)]
put(113, [
    space(0, seed=113, drift=3, a=0.75),
    label(0.2, "2023.3.21 · 엔비디아 개발자 행사(GTC) 기조연설", 960, 100, size=42, color=GRAYT),
    N("hand", 0.2, x=470, y=520, at=0, lit="iph"),
    word("iph", "AI의 아이폰 순간", 1270, 300, size=100, color="#ffffff"),
    label("iph", "“The iPhone Moment of AI”", 1270, 400, size=44, color=GOLDT, dt=0.6),
    I("nxg6_phones", "hand", x=1270, y=600, s=1.05, step=0.07, pts=_PH, **{"in": "none"}),
    label("hand", "누구나 손에 쥐고 쓰는 AI", 1270, 790, size=46, color=LIGHT),
], {"cue": {"iph": "아이폰", "hand": "손에"}}, trans="dissolve")

# 114 — 실적 발표문(2023.5.24, 실제 공시) '110억 달러' 형광펜 → '이튿날'에 하루 등락 막대(나스닥), 한 날만 +24.4%로 솟음
put(114, [
    page(0, "nvd_doc_pr23", 760, 440, 1220, 800, zoom=(1.3, 1.45), fx=0.3, fy=0.24, kb=6,
         hl=[[0.055, 0.25, 0.5, 0.287, "out", "gold", 0.9]], out="next", odur=0.6),
    label(0.3, "2023.5.24", 1600, 170, size=64, color=LIGHT, out="next", odur=0.5),
    label(0.5, "실적 발표문 (SEC 공시)", 1600, 250, size=42, color=GRAYT, out="next", odur=0.5),
    label("out", "다음 석 달 매출 전망", 1600, 440, size=46, color=LIGHT, out="next", odur=0.5),
    word("out", "110억 달러", 1600, 540, size=96, color=GOLDT, out="next", odur=0.5),
    label("next", "하루하루 주가 등락 · 2023.5~6", 960, 110, size=44, color=GRAYT),
    N("daybars", "next", x=960, y=640, vals=[list(d) for d in DAYS23], hi=14, hit="pct", at=0.1, step=0.05, w=1300, px=13,
      lab="+24.4%", sub="2023.5.25", ls=110),
    src(0, SEC, out="next"),
    src("next", NASDAQ),
], {"cue": {"out": "110억", "next": "이튿날", "pct": "24%"}, "hook_cue": "pct"}, trans="dissolve")

# 115 — 젠슨(실사, CC BY) · 그날 발표문의 인용 → '가속'에 데이터센터 선반이 회색(범용)에서 금빛(가속)으로 하나씩 바뀜
put(115, [
    cine(0, 470, 440, 860, 880, img="nvd_jensen_gtcj", zoom=(1.75, 1.9), fx=0.47, fy=0.55, feather=0.22, fin=0.8,
         grade="saturate(0.55) brightness(0.8) contrast(1.12)"),
    label(0.6, "젠슨 황 · 2016년 사진", 470, 815, size=40, color=CAPT),
    label(0.3, "2023.5.24 실적 발표문의 젠슨 인용", 1370, 100, size=40, color=GRAYT),
    label(0.5, "“A trillion dollars of installed global data center", 1370, 175, size=40, color=CAPT),
    label(0.7, "infrastructure will transition from general purpose", 1370, 230, size=40, color=CAPT),
    label(0.9, "to accelerated computing …”", 1370, 285, size=40, color=CAPT),
    N("racks", "dc", x=1370, y=730, n=8, rw=74, rh=240, gap=22, acc="acc", step=0.2),
    label("dc", "세계에 깔린 1조 달러어치 데이터센터", 1370, 790, size=42, color=LIGHT),
    label("gen", "범용", 1060, 430, size=56, color=GRAYT),
    word("acc", "가속 컴퓨팅", 1450, 420, size=92, color=GOLDT),
    src(0, KAMI),
], {"cue": {"dc": "데이터센터가", "gen": "범용", "acc": "가속"}, "hero": True}, trans="dissolve")

# 187 — 원근 밤 들판: 불 켜 둔 빈 가게(간판 'CUDA · 2006') → '손님이'에 문이 열리고 사람 점들이 양쪽에서 쏟아져 들어옴
put(187, [
    ground(0, hy=600, vx=960, speed=0.05, a=0.75),
    N("shop", 0, x=960, y=640, w=560, h=360, sign="CUDA · 2006", open="cust", flood="cust", n=170),
    word("yrs", "17년 만에", 1530, 250, size=96, color=GOLDT),
    label("yrs", "2006 → 2023", 1530, 340, size=44, color=GRAYT, dt=0.4),
    label("cust", "손님이 한꺼번에", 400, 250, size=56, color=LIGHT),
], {"cue": {"yrs": "17년", "cust": "손님이"}, "hook_cue": "cust"}, trans="dissolve")

# 116 — 매출 계단: 회계연도 막대 넷이 차례로 솟고 빛 점이 칸마다 뛰어오름 → '8배'
_FY = [[269.7, 0.6, "2022.2~2023.1", ""], [609.2, "was", "2023.2~2024.1", ""], [1305, "y25", "2024.2~2025.1", ""],
       [2159, "b2159", "2025.2~2026.1", "2,159억 달러", "x8"]]
put(116, [
    ground(0, hy=760, vx=840, speed=0.04, a=0.55),
    label(0.2, "엔비디아 연매출 · 회계연도", 960, 100, size=44, color=GRAYT),
    N("stairs", 0, x=840, y=760, vals=_FY, hmax=500, bw=210, gap=80, lsz=32, tsz=56),
    label("y22", "269.7억 달러", 405, 640, size=56, color=LIGHT, out="y25", odur=0.5),
    word("x8", "약 8배", 1610, 330, size=120, color=GOLDT),
    label("x8", "3년 만에", 1610, 210, size=50, color=LIGHT),
    src(0, "자료: SEC XBRL 엔비디아 연매출 (2023~2026 회계연도)"),
], {"cue": {"y22": "계단처럼", "was": "매출은", "y25": "2025년", "b2159": "2,159억", "x8": "8배가"}}, trans="dissolve")

# 117 — 청사진: 웨이퍼 위 '한 번에 찍을 수 있는 가장 큰' 틀 → 두 조각이 빛나고 → 떠올라 빛의 다리로 이어져 한 칩
put(117, [
    N("wafer", 0, x=480, y=450, R=300, ret="big", two="two", join="link", to=[920, 0], grow=1.6),
    label(0.4, "칩을 찍어 내는 실리콘 원판 (웨이퍼)", 480, 90, size=42, color=GRAYT),
    word("bw", "블랙웰", 1400, 110, size=92, color=LIGHT),
    label("bw", "2024.3.18 발표", 1400, 185, size=42, color=GRAYT, dt=0.4),
    label("big", "한 번에 찍을 수 있는 가장 큰 조각", 480, 820, size=44, color=GOLDT),
    label("one", "하나처럼 쓰는 GPU", 1400, 725, size=46, color=LIGHT),
    word("tr", "트랜지스터 2,080억 개", 1400, 810, size=64, color=GOLDT),
], {"cue": {"bw": "블랙웰은", "big": "가장", "two": "두", "link": "연결로", "one": "하나처럼", "tr": "트랜지스터가"}, "hook_cue": "link"}, trans="dissolve",
    bg="blueprint")

# 118 — 검정 판·눈: 같은 하루 막대(나스닥)가 이번엔 한 날만 −16.97%로 꺼짐 → '5,930억'에 막대가 흐려지고 사라진 몸값
put(118, [
    I("nxh4_snow", 0, x=960, y=440, w=1920, h=880, n=80, speed=0.25, a=0.55, **{"in": "none"}),
    label(0.2, "2025.1.27 (월)", 520, 100, size=60, color=LIGHT),
    label("ds", "중국 스타트업 딥시크의 AI 모델", 1380, 100, size=46, color=GRAYT),
    N("daybars", 0.2, x=960, y=300, vals=[list(d) for d in DAYS25], hi=14, hit="fall", at=0.1, step=0.05, w=1300, px=13,
      lab="−16.97%", sub="2025.1.27", ls=96, dim="loss", labOut="loss"),
    word("loss", "약 5,930억 달러", 960, 700, size=110, color=REDT),
    label("gone", "하루 사이 사라진 몸값 (종가 × 주식 수로 계산 · 약 790조 원)", 960, 800, size=40, color=GRAYT),
    src(0, NASDAQ),
], {"cue": {"ds": "딥시크의", "fall": "17%", "loss": "5,930억", "gone": "사라졌습니다."}}, trans="black")

# 119 — 칠판 저울: '적은'에 왼쪽('적은 계산')으로 기욺 → '답할'에 오른쪽으로 '추론' 칩이 떨어져 다시 균형
put(119, [
    N("scale", 0, x=960, y=300, a="less", b="more", la="적은 계산", lb="추론", bl=420, post=420),
    label("sell", "칩이 덜 팔린다?", 540, 150, size=56, color=REDT),
    label("more", "“a perfect example of Test Time Scaling”", 1380, 150, size=42, color=GOLDT),
    label("rep", "그날 엔비디아 대변인 성명 (CNBC 등 보도)", 960, 800, size=42, color=GRAYT),
], {"cue": {"less": "적은", "sell": "덜", "rep": "보도에", "more": "답할"}, "hook_cue": "more"}, trans="dissolve", bg="chalk")

# 121 — 백악관 공식 사진(퍼블릭 도메인): 연설 중 일으켜 세운 젠슨, 천천히 다가감 → '쪼개'에 붉은 금이 그어짐
put(121, [
    cine(0, 960, 440, 1920, 880, img="nvd_wh_summit", zoom=(1.36, 1.46), fx=0.42, fy=0.3, feather=0.1, fin=0.8,
         grade="saturate(0.7) brightness(0.8) contrast(1.12)"),
    label(0.5, "2025.7.23 · 워싱턴 AI 정상회의", 520, 110, size=46, color=CAPT, plate="rgba(10,11,14,0.55)"),
    label("trump", "트럼프 대통령이 연설 중 일으켜 세운 젠슨 황", 560, 185, size=40, color=CAPT, plate="rgba(10,11,14,0.55)"),
    word("split", "쪼개 버리자", 470, 640, size=104, color=REDT),
    dpath("split", [[(220, 700), (310, 676), (380, 712), (470, 684), (550, 716), (640, 690), (730, 706)]], draw=0.6, width=6, color=REDT, dt=0.3),
    src(0, WHP),
], {"cue": {"trump": "트럼프", "split": "쪼개"}, "hero": True}, trans="dissolve")

# 122 — 같은 사진 작은 틀(젠슨) + 연설 녹취(대통령 문서집) '100 percent' · '10 years' 형광펜 → '최소 10년'
put(122, [
    cine(0, 400, 400, 640, 620, img="nvd_wh_summit", zoom=(1.9, 2.0), fx=0.57, fy=0.33, feather=0.16, fin=0.8),
    label(0.4, "젠슨 황 · 2025.7.23", 400, 760, size=40, color=CAPT),
    page(0.2, "nvd_doc_dcpd", 1250, 330, 1180, 410, zoom=(1.0, 1.05), fx=0.5, fy=0.5, kb=6,
         hl=[[0.72, 0.19, 0.928, 0.256, "pct", "gold", 0.6], [0.269, 0.564, 0.979, 0.628, "ten", "gold", 0.8], [0.011, 0.632, 0.077, 0.696, "ten", "gold", 0.3]]),
    label(0.4, "연설 녹취 · 대통령 문서집", 1250, 100, size=40, color=GRAYT),
    word("ten", "최소 10년", 1250, 680, size=104, color=GOLDT),
    label("pct", "‘100%’는 대통령이 전한 말 · 실제 점유율 아님", 1250, 790, size=40, color=GRAYT),
    src(0, DCPD),
], {"cue": {"pct": "100%", "ten": "따라잡는"}, "hook_cue": "ten", "hero": True}, trans="dissolve")

# 124 — 세계 지도(분필): 미국에서 떠난 칩이 중국 국경(붉게 빛남)에 걸려 멈춤 → '무엇이'에 금빛 물음표 별자리
put(124, [
    world(0, draw=1.4, hi=[["CHN", "sec", "red", 0.14]], chips=[[US[0], US[1], CN_W[0], CN_W[1], "chip", 0.84, "GPU", "x"]]),
    I("photo", "pres", img="nvd_wh_summit", x=330, y=170, w=360, h=240, rot=-0.03, tape=False, zoom=[1.7, 1.75], fx=0.57, fy=0.33,
      out="sec", odur=0.6),
    word("sec", "국가 안보", 960, 120, size=96, color=LIGHT),
    const("what", 1510, 420, qmark(1.0), draw=1.6),
    src(0, GEO),
], {"cue": {"pres": "대통령이", "chip": "칩이", "sec": "안보의", "what": "무엇이"}, "hero": True}, trans="dissolve")

# ===================================================================================================== 8장 · 국경과 메모리
# 125 — 장 표지(우주) → 같은 지도: 중국·러시아 국경이 붉게, A100·H100 이 국경에서 멈춤 + 8-K(2022.8.31, 실제 공시) 형광펜
put(125, [
    space(0, seed=125, drift=3, a=0.85),
    label(0.1, "8장", 960, 300, size=64, color=GRAYT, out="y22", odt=-0.3, odur=0.5),
    word(0.3, "국경과 메모리", 960, 440, size=124, color="#ffffff", out="y22", odt=-0.3, odur=0.5),
    eurasia("y22", draw=1.2, hi=[["CHN", "ru", "red", 0.16], ["RUS", "ru", "red", 0.12]],
            chips=[[-25, 56, 31, 56, "chips", 1.0, "A100", "x"], [-25, 36, 74, 37, "chips", 1.0, "H100", "x"]], cs=0.55),
    page("y22", "nvd_doc_8k22_head", 1570, 200, 520, 244, zoom=(1.0, 1.03), kb=6, dt=0.8),
    page("y22", "nvd_doc_8k22", 1570, 560, 560, 382, zoom=(1.02, 1.1), fx=0.5, fy=0.3, kb=6, dt=1.2, feather=0.06,
         hl=[[0.487, 0.213, 0.982, 0.263, "perm", "gold", 0.3], [0.018, 0.263, 0.982, 0.313, "perm", "gold", 0.4],
             [0.018, 0.313, 0.982, 0.363, "perm", "gold", 0.4], [0.018, 0.3625, 0.51, 0.4125, "perm", "gold", 0.3]]),
    label("y22", "8-K · 2022.8.31 제출", 1570, 805, size=40, color=GRAYT, dt=1.2),
    label("perm", "중국·러시아로 보내려면 허가", 560, 800, size=48, color=REDT, plate=PL),
    src("y22", SEC),
], {"cue": {"y22": "2022년", "chips": "A100과", "ru": "러시아로", "perm": "허가를"}, "hook_cue": "ru"}, trans="black")

# 126 — 같은 지도: 깎아 낸 중국용 칩(A800·H800)도 국경에서 막힘 → '사우디'에 사우디·UAE·베트남 테두리가 금빛 + 10-Q 문장
put(126, [
    eurasia(0, draw=0, hi=[["CHN", -1, "red", 0.16], ["RUS", -1, "red", 0.12], ["SAU", "sa", "gold", 0.24], ["ARE", "sa", "gold", 0.34],
                           ["VNM", "sa", "gold", 0.34]],
            chips=[[-25, 44, 73, 41, "low", 1.0, "A800", "x"], [-25, 30, 78, 31, "low", 1.0, "H800", "x"]], cs=0.55),
    label("low", "성능을 낮춘 중국용 칩", 420, 120, size=52, color=LIGHT, plate=PL),
    label("blk", "2023.10 · 그 칩들도 막힘", 420, 200, size=46, color=REDT, plate=PL),
    page("sa", "nvd_doc_10q_d5", 1460, 700, 840, 300, zoom=(1.0, 1.04), fx=0.5, fy=0.3, kb=5, feather=0.05,
         hl=[[0.296, 0.27, 0.702, 0.397, "sa", "gold", 1.2]]),
    label("sa", "사우디 · UAE · 베트남도 허가 대상", 1460, 500, size=46, color=GOLDT, plate=PL),
    src(0, "자료: 엔비디아 10-Q (2026.8.26) · " + GEO),
], {"cue": {"low": "낮춘", "blk": "막혔고,", "sa": "사우디아라비아와"}}, trans="dissolve")

# 127 — 같은 지도: '뒷길이'에 붉은 점선이 국경을 돌아감 → '법무부는'에 법무부 발표(직접 조판) + '최소 1.6억 달러어치'
_ROAD = [(-25, 30), (-12, 8), (20, -12), (55, -10), (80, -6), (100, 2), (110, 12), (114, 22)]
put(127, [
    eurasia(0, draw=0, hi=[["CHN", -1, "red", 0.16], ["RUS", -1, "red", 0.1]], road=_ROAD, roadT="back", rdur=2.2, fade="doj"),
    label("back", "뒷길", 520, 760, size=64, color=REDT, plate=PL, out="doj", odur=0.5),
    paper("doj", x=1330, y=430, w=900, h=760, kind="web", site="U.S. DEPARTMENT OF JUSTICE · Office of Public Affairs", date="December 8, 2025",
          title=["U.S. Authorities Shut Down Major", "China-Linked AI Tech Smuggling", "Network"], ts=50,
          body=["‘Operation Gatekeeper’ Disrupts Trafficking", "Network and Seizes More Than $50 Million in", "Advanced GPUs Destined for China …",
                "", "… exported and attempted to export at least", "$160 million worth of export-controlled", "Nvidia H100 and H200 …"], bs=27,
          bars=0, hl=[["b5", "amt", "gold"]], rot=0.01),
    word("amt", "1.6억 달러+", 470, 330, size=96, color=GOLDT),
    label("amt", "몰래 내보낸 H100·H200 (혐의)", 470, 430, size=44, color=LIGHT),
    src("doj", DOJ),
], {"cue": {"back": "뒷길이", "doj": "법무부에", "amt": "1.6억"}, "hook_cue": "back"}, trans="dissolve")

# 128 — 분필 재연(창고): 상자의 'NVIDIA' 라벨이 들려 떨어지고 → 'SANDKYAN' 가짜 라벨이 탁 → 있지도 않은 회사(점선 건물이 깜빡)
put(128, [
    N("crate", 0, x=700, y=560, peel="peel", fake="sand", ghost="none", fake_s="SANDKYAN"),
    label(0.3, "법무부 발표 · 혐의 내용 재연", 1460, 110, size=42, color=GRAYT),
    label("ware", "창고에서", 300, 160, size=52, color=LIGHT),
    word("sand", "샌드키얀", 1480, 260, size=96, color=REDT),
    label("none", "있지도 않은 회사", 1480, 360, size=50, color=LIGHT),
], {"cue": {"ware": "창고에서", "peel": "떼어", "sand": "샌드키얀이라는", "none": "있지도"}, "hook_cue": "sand", "hero": True}, trans="dissolve", bg="chalk")

# 129 — 분필(창고): 압수한 상자 더미와 돈다발 → '압수'에 띠 두 줄 → '혐의'
put(129, [
    N("crate", 0, x=800, y=760, mode="pile", n=12, at=0.2, seize="seize"),
    word("amt", "5천만 달러+", 1500, 230, size=92, color=GOLDT),
    label("amt", "압수한 GPU와 현금", 1500, 330, size=48, color=LIGHT),
    label(1.0, "아직 혐의 단계 (법무부 발표)", 1500, 410, size=42, color=REDT),
    src(0, DOJ),
], {"cue": {"amt": "5천만", "seize": "압수했습니다."}, "hook_cue": "seize"}, trans="dissolve", bg="chalk")

# 120 — 10-Q 문장(2025.4 H20 허가 · 45억 달러, 실제 공시) 형광펜 + 아래 분필 길이 좁아지고 'H20' 칩이 막힘 → '45억 달러'
put(120, [
    page(0, "nvd_doc_10q_h20", 960, 190, 1560, 243, zoom=(1.0, 1.03), kb=6, feather=0.04,
         hl=[[0.319, 0.143, 0.592, 0.268, "lic", "gold", 0.7], [0.845, 0.4, 0.989, 0.525, "cost", "gold", 0.4], [0.011, 0.529, 0.112, 0.654, "cost", "gold", 0.3]]),
    dpath(0.3, [[(160, 440), (760, 560), (1180, 590)], [(160, 820), (760, 680), (1180, 650)]], draw=1.4, width=4, color="#cfc9bb"),
    label(0.6, "공식 길", 330, 530, size=48, color=LIGHT),
    dicon("h20", "oa_chip", 1340, 620, s=0.55, draw=0.7),
    label("h20", "H20", 1340, 750, size=52, color=LIGHT),
    dpath("lic", [[(1250, 540), (1430, 700)], [(1430, 540), (1250, 700)]], draw=0.5, width=8, color=REDT),
    word("cost", "45억 달러", 1560, 450, size=88, color=REDT),
    label("cost", "엔비디아가 떠안은 비용", 1560, 540, size=42, color=LIGHT),
    src(0, "자료: 엔비디아 10-Q (2026.8.26) — 2025.4 H20 허가 요구 · 45억 달러 비용"),
], {"cue": {"h20": "H20까지", "lic": "수출", "cost": "45억"}}, trans="dissolve")

# 130 — 국경의 문 두 짝: '허가하기'에 미국 쪽 문이 열리고 → '막아'에 중국 쪽 문이 쾅 닫힘 → '재고를'에 상자가 가운데 쌓임
put(130, [
    N("doors", 0, x=960, y=720, open="us", shut="cn", stock="stock", gap=470, n=9),
    label("us", "미국 · 수출 허가 (2025.8~)", 490, 150, size=46, color=LIGHT),
    label("cn", "중국 정부 · 구매를 막음", 1430, 150, size=46, color=REDT),
    label("stock", "팔지 못한 H20 재고", 960, 330, size=50, color=GOLDT),
], {"cue": {"us": "허가하기", "cn": "막아", "stock": "재고를"}, "hook_cue": "cn"}, trans="dissolve")

# 131 — 검사대(분필): 'H200' 상자가 미국 검사대를 지나며 '25%' 꼬리표가 붙고 → '넘기지'에 꼬리표만 떨어져 엔비디아 쪽에 남음 + 10-Q 문장
put(131, [
    page(0.2, "nvd_doc_10q_tariff", 960, 150, 1500, 225, zoom=(1.0, 1.03), fx=0.5, fy=0.2, kb=6, feather=0.04,
         hl=[[0.77, 0.132, 0.989, 0.193, "tax", "gold", 0.4], [0.011, 0.195, 0.258, 0.256, "tax", "gold", 0.4], [0.268, 0.195, 0.779, 0.256, "pass", "gold", 0.7]]),
    N("inspect", 0, x=960, y=680, L=1500, go="feb", chk="chk", tag="tax", keep="pass", home=[-560, -250]),
    label("chk", "미국 검사", 840, 360, size=46, color="#9fc7d8"),
    word("tax", "25% 관세", 1500, 420, size=80, color=GOLDT),
    label("pass", "엔비디아가 떠안음", 400, 330, size=48, color=REDT),
    label("feb", "H200 · 2026.2~", 1560, 820, size=42, color=GRAYT),
], {"cue": {"feb": "2026년", "chk": "검사를", "tax": "25%의", "pass": "넘기지"}}, trans="dissolve")

# 132 — 10-Q(2026.8.26, 실제 공시) 문장 인화: '사실상'에 'effectively foreclosed' → '경쟁사들은'에 둘째 형광펜
put(132, [
    page(0, "nvd_doc_10q_fore", 960, 350, 1600, 540, zoom=(1.12, 1.3), fx=0.5, fy=0.26, kb=7, feather=0.06,
         hl=[[0.147, 0.195, 0.841, 0.251, "fore", "gold", 1.0], [0.29, 0.253, 0.859, 0.309, "comp", "red", 1.0]]),
    label(0.3, "엔비디아 분기 보고서(10-Q) · 2026.8.26", 960, 80, size=42, color=GRAYT),
    word("fore", "사실상 배제", 700, 740, size=104, color=REDT),
    label("comp", "경쟁사의 개발자·고객 무리는 더 커짐", 1400, 740, size=44, color=LIGHT),
    src(0, SEC),
], {"cue": {"fore": "사실상", "comp": "경쟁사들은"}, "hook_cue": "fore"}, trans="dissolve")

# 207 — 원그래프: 데이터센터 매출 원 → '1%'에 머리카락처럼 가는 붉은 조각 '중국 1% 미만' + 10-Q 문장
put(207, [
    N("pie", 0, x=620, y=480, r=300, cut="one", deg=3.0, lx=330),
    label(0.3, "데이터센터 매출 · 2026.5~7", 620, 100, size=46, color=LIGHT),
    label(0.8, "전체 100%", 620, 500, size=56, color=GOLDT),
    word("one", "중국 1% 미만", 1380, 260, size=90, color=REDT),
    page(0.5, "nvd_doc_10q_pct", 1430, 600, 760, 190, zoom=(1.0, 1.04), fx=0.5, fy=0.5, kb=5, feather=0.05,
         hl=[[0.307, 0.463, 0.581, 0.608, "one", "gold", 0.8]]),
    label(0.7, "엔비디아 10-Q · 2026.8.26", 1430, 470, size=40, color=GRAYT),
    src(0, "자료: 엔비디아 10-Q (2026.8.26)"),
], {"cue": {"one": "1%에도"}}, trans="dissolve")

# 216 — 막대 둘: 41%(앞 1년) → 31%(다음 1년), 앞 막대는 흐려짐 + 10-K 문장
put(216, [
    label(0.2, "미국 밖에 본사를 둔 고객의 매출 몫", 700, 100, size=48, color=LIGHT),
    N("bars", 0, x=700, y=740, vals=[[41, "a", "gold", "2024.2~2025.1"], [31, "b", "red", "2025.2~2026.1"]], hmax=470, bw=230, gap=170, dim="b", lsz=34, ghost=True),
    word("a", "41%", 500, 210, size=96, color=GOLDT, out="b", odur=0.6),
    word("b", "31%", 900, 330, size=110, color=REDT),
    page(0.4, "nvd_doc_10k", 1480, 470, 760, 160, zoom=(1.0, 1.04), fx=0.5, fy=0.4, kb=5, feather=0.05, hl=[[0.326, 0.342, 0.55, 0.449, "b", "gold", 0.8]]),
    label(0.6, "2026 회계연도 10-K", 1480, 620, size=40, color=GRAYT),
], {"cue": {"a": "41%에서", "b": "31%로"}, "hook_cue": "b"}, trans="dissolve")

# 133 — 청사진: 칩 위에 '추적'에 위치 핀이 떨어지고 전파가 퍼짐 → '묶는'에 자물쇠가 잠기며 칩 불빛이 약해짐 + 10-Q 문장
put(133, [
    N("lockchip", 0, x=640, y=470, cs=3.0, pin="track", lock="tie"),
    word("track", "위치 추적", 1420, 230, size=92, color="#9fc7d8"),
    word("tie", "성능 제한", 1420, 380, size=92, color=REDT),
    page("warn", "nvd_doc_10q_track", 1420, 640, 820, 240, zoom=(1.0, 1.05), fx=0.45, fy=0.45, kb=5,
         hl=[[0.233, 0.423, 0.601, 0.49, "warn", "gold", 0.9]]),
    label("warn", "10-Q의 경고 · 의무화될 수도", 1420, 800, size=42, color=GRAYT),
], {"cue": {"track": "추적하고", "tie": "묶는", "warn": "경고를"}, "hook_cue": "tie"}, trans="dissolve", bg="blueprint")

# 219 — (Q9) 같은 세계 지도의 붉은 국경이 흐려지고 '안쪽에서는'에 칩 다이가 커지며 나타남 → '벽이'에 길목 자리에 금빛 물음표
put(219, [
    eurasia(0, draw=0, hi=[["CHN", -1, "red", 0.12]], fade="in", fadeTo=0.0, fin=0.4),
    label(0.3, "국경 밖의 문", 560, 120, size=50, color=REDT, out="in", odur=0.5),
    N("die", "in", x=960, y=470, w=600, h=480, zoom=0, jam=999, wall=999),
    label("in", "칩 안쪽", 600, 150, size=56, color=GOLDT, out="end", odur=0.3),
    {**const("wall", 1290, 330, qmark(0.9), draw=1.2), "out": "end", "odur": 0.3},
], {"cue": {"in": "안쪽에서는", "wall": "벽이"}, "hook_cue": "wall"}, trans="dissolve")

# 134 — (같은 다이가 처음부터 다 보임 · cut 으로 이어짐) 계산 칸은 반짝 · '실어'에 길목이 막혀 정체 → '메모리 벽'에 벽돌 벽
put(134, [
    N("die", 0, x=960, y=470, w=600, h=480, zoom=-5, jam="road", wall="wall"),
    label("calc", "계산", 600, 150, size=56, color=GOLDT),
    label("road", "실어 나르는 길", 1230, 545, size=46, color=LIGHT),
    word("wall", "메모리 벽", 1270, 790, size=96, color=REDT),
    src(0, "엔비디아 블로그 메모리 설명 (2026.11.5, 회사 설명)"),
], {"cue": {"calc": "계산은", "road": "실어", "wall": "메모리"}, "hook_cue": "wall"}, trans="cut")

# 137 — (청사진) 가운데 GPU · '넓히려고'에 양옆 빈 자리 → 'HBM입니다'에 금빛 글 → '층층이'에 메모리 층이 하나씩 쌓여 탑이 됨
#        → '통로로'에 탑과 GPU 사이 가는 빛줄기 수십 가닥이 한꺼번에 흐름 (화가 비유는 쓰지 않음 — 다시 꺼내기 세 번)
put(137, [
    dicon(0.2, "oa_gpu", 960, 560, s=0.85, draw=0.9),
    label(0.5, "GPU", 960, 760, size=48, color=LIGHT),
    dpath("wide", [[[560, 330], [560, 760]], [[1360, 330], [1360, 760]]], draw=0.6, width=3, color="#8fb2d1"),
    word("hbm", "HBM", 960, 130, size=110, color=GOLDT),
    label("hbm", "고대역폭 메모리 · GPU 바로 곁에", 960, 235, size=46, color=LIGHT, dt=0.3),
    N("stack", "wide", x=560, y=760, n=10, w=230, lh=28, at="hbm", dur=2.4),
    N("stack", "wide", x=1360, y=760, n=10, w=230, lh=28, at="hbm", dur=2.4),
    label("stack", "메모리 칩을 층층이", 560, 830, size=40, color=GRAYT),
    *[flow("lanes", 680, 520 + i * 26, 840, 520 + i * 18, n=14, speed=0.55, bend=0.0) for i in range(6)],
    *[flow("lanes", 1240, 520 + i * 26, 1080, 520 + i * 18, n=14, speed=0.55, bend=0.0) for i in range(6)],
    label("lanes", "수많은 통로", 1360, 830, size=40, color=GOLDT),
], {"cue": {"wide": "넓히려고", "hbm": "HBM입니다.", "stack": "층층이", "lanes": "통로로"}, "hook_cue": "hbm"}, bg="blueprint", trans="dissolve")

# 192 — 메모리 세대 계단: HBM3(H100 · 2022) → HBM3e → HBM4, 칸마다 칩이 붙음 (회사 설명)
put(192, [
    space(0, seed=192, drift=3, a=0.6),
    label(0.2, "엔비디아의 설명 (회사 주장)", 960, 90, size=42, color=GRAYT),
    N("hbm", 0, x=960, y=760, steps=[[8, 0.5, "HBM3", "H100"], [12, "h3e", "HBM3e", ""], [16, "h4", "HBM4", ""]], sw=500, sh=110),
    label("h3", "2022 · HBM3를 단 첫 GPU", 470, 820, size=40, color=LIGHT),
    label("h4", "가장 먼저 들였다", 700, 300, size=52, color=GOLDT),
    src(0, NVB),
], {"cue": {"h3": "HBM3를", "h3e": "HBM3e와", "h4": "HBM4도"}}, trans="dissolve")

# 138 — 젠슨(백악관 사진, 퍼블릭 도메인) · 한국 지도(분필)의 테두리가 금빛으로 → 인용
_KPROJ = {"lon0": 127.8, "lat0": 36.3, "kx": 52}
put(138, [
    N("world", 0, x=560, y=400, proj=_KPROJ, box=[125, 33.5, 130.5, 39.5], draw=1.2, lw=2.2, hi=[["KOR", "kr", "gold", 0.26]], hw=4.5),
    cine(0, 1420, 440, 960, 880, img="nvd_jensen_wh25", zoom=(1.85, 1.95), fx=0.67, fy=0.36, feather=0.18, fin=0.8),
    label(0.6, "젠슨 황 · 2025년 사진", 1420, 815, size=40, color=CAPT),
    label(0.2, "2026.7.24 · 샌프란시스코 AI 서밋", 560, 90, size=44, color=GRAYT),
    label("nv", "“If not for the invention of HBM memory in Korea …”", 660, 165, size=32, color=CAPT),
    word("kr", "한국에서 HBM이", 560, 660, size=80, color="#ffffff"),
    word("kr", "발명되지 않았다면", 560, 770, size=80, color=GOLDT, dt=0.4),
    src(0, WHP_DT + " · " + NVB),
], {"cue": {"kr": "한국에서", "nv": "엔비디아는"}, "hook_cue": "kr", "hero": True}, trans="dissolve")

# 139 — 분필 저녁 식탁: 이름 카드 '최태원 · SK그룹' → '칩을 더'에 식탁 위 칩 더미가 만날 때마다 커짐 → '다음에'에 점선 더미 + '?'
put(139, [
    N("dinner", 0, x=960, y=560, more="more", next=999),
    label(0.3, "최태원 · SK그룹 회장", 400, 130, size=50, color=LIGHT),
    label(0.5, "같은 자리 · 2026.7.24", 400, 200, size=40, color=GRAYT),
    word("more", "칩을 더", 1500, 200, size=100, color=GOLDT),
    src(0, NVB),
], {"cue": {"more": "칩을"}, "hero": True}, trans="dissolve", bg="chalk")

# 193 — 엔비디아 보도자료 제목(직접 조판) → '의향서'에 금빛 둥근 표시 → 'AI 공장'·'메모리' 분필 그림
put(193, [
    paper(0, x=620, y=440, w=880, h=760, kind="web", site="NVIDIA NEWSROOM", date="July 24, 2026",
          title=["$500-Billion-Plus NVIDIA-SK AI", "Initiative Spans SK Telecom’s AI", "Factory of up to 2 Gigawatts and", "SK hynix’s Long-Term AI Memory",
                 "Partnership"], ts=46, body=[], bars=10, hl=[["t0", "amt", "gold", "$500-Billion-Plus"]], rot=-0.01),
    N("ring", "loi", x=880, y=650, r=100, s="의향서", size=46, rgb="176,62,50", lw=7),
    word("amt", "5,000억 달러+", 1500, 220, size=92, color=GOLDT),
    label("amt", "SK그룹 · 엔비디아 협력 의향서", 1500, 310, size=44, color=LIGHT),
    dicon("fac", "factory", 1300, 580, s=0.5, draw=0.9),
    label("fac", "SK텔레콤 AI 공장", 1300, 790, size=36, color=LIGHT),
    N("stack", "mem", x=1660, y=700, n=8, w=160, lh=22, at=0),
    label("mem", "SK하이닉스 메모리", 1650, 790, size=36, color=GOLDT),
    src(0, "자료: 엔비디아 보도자료 (2026.7.24) 제목"),
], {"cue": {"amt": "5,000억", "loi": "의향서를", "fac": "공장과", "mem": "메모리의"}, "hook_cue": "loi"}, trans="dissolve")

# 140 — (칠판) SK하이닉스 HBM4 단면이 쌓이고 → '데이터'에 옆으로 가는 통로 줄이 촘촘히 켜짐 → '2,048개로' · '두' (회사 발표)
put(140, [
    N("stack", 0.2, x=600, y=760, n=12, w=320, lh=30, at=0),
    label(0.3, "SK하이닉스", 600, 120, size=56, color=LIGHT),
    label("y25", "HBM4 개발 완료 · 2025.9", 600, 200, size=44, color=GOLDT),
    label("y25", "(회사 발표)", 600, 262, size=36, color=GRAYT, dt=0.3),
    dpath("lanes", [[[790, 420 + i * 24], [1160, 420 + i * 24]] for i in range(14)], draw=0.9, width=2, color=GOLDT),
    word("n2048", "통로 2,048개", 1480, 400, size=76, color=GOLDT),
    label("x2", "이전 세대보다", 1480, 520, size=40, color=GRAYT),
    word("x2", "대역폭 두 배", 1480, 610, size=76, color=LIGHT, dt=0.2),
    src(0, "자료: SK하이닉스 보도자료 (2025.9.12, 재게재본)"),
], {"cue": {"y25": "2025년", "lanes": "데이터", "n2048": "2,048개로", "x2": "두"}, "hook_cue": "n2048"}, trans="dissolve", bg="chalk")

# 142 — 공급 약정 막대 둘: 1,190억 → 2,790억 달러, '메모리'에 막대 속이 메모리 칩으로 차오름 + CFO 해설 문장
put(142, [
    label(0.2, "공급 약정 · 부품을 사겠다고 미리 약속한 돈", 760, 90, size=44, color=LIGHT),
    N("bars", 0, x=760, y=760, vals=[[1190, "part", "gold", "2026.4 말"], [2790, "b", "gold", "2026.7 말"]], hmax=520, bw=230, gap=170, dim="b", fill="mem", lsz=34),
    label("a", "1,190억 달러", 560, 470, size=50, color=LIGHT, out="b", odur=0.6),
    word("b", "2,790억 달러", 960, 180, size=88, color=GOLDT),
    page(0.4, "nvd_doc_cfo", 1530, 560, 720, 200, zoom=(1.0, 1.04), fx=0.4, fy=0.45, kb=5, feather=0.05, hl=[[0.011, 0.366, 0.433, 0.489, "mem", "gold", 0.8]]),
    label(0.6, "CFO 해설 · 2026.8.26", 1530, 420, size=40, color=GRAYT),
    label("mem", "주로 메모리 구매", 1530, 720, size=48, color=GOLDT),
], {"cue": {"part": "부품을", "a": "1,190억", "b": "2,790억", "mem": "메모리"}, "hook_cue": "b"}, trans="dissolve")

# 145 — 분필 과자 봉지 'HBM 칩' → '허니바나나맛'에 글자 H·B·M 이 '허니 · 바나나 · 맛'으로 풀림 (가벼운 쉼표)
put(145, [
    N("city", 0.2, x=1480, y=730, w=640, draw=2.0),
    N("snack", 0, x=640, y=470, open="honey", w=400, h=520),
    label(0.3, "2026.6 · 서울", 420, 100, size=50, color=LIGHT),
    label("chey", "젠슨과 최 회장이 나눠 준 과자", 1420, 100, size=44, color=GRAYT),
    src(0, "자료: 엔비디아 블로그 (2026.6)"),
], {"cue": {"chey": "두", "honey": "허니바나나맛이었습니다."}, "hero": True}, trans="dissolve")

# 146 — 우주·분필 산: 꼭대기에 작은 칩 깃발 → 아래 빈 터 점선 → 금빛 물음표 별자리 (질문 Q9)
put(146, [
    space(0, seed=146, drift=3, a=0.8),
    N("peak", 0, x=960, y=470, flag="top", lot="what", pole=140),
    label("mem", "사 모으는 메모리", 1540, 230, size=52, color=GOLDT),
    N("stack", "mem", x=1540, y=520, n=6, w=150, lh=22, at=0, dur=0.8, alpha=0.75),
    dpath("mem", [[(1460, 300), (1620, 300)]], draw=0.5, width=3, color=GOLDT, dt=0.8),
    const("what", 960, 735, qmark(1.05), draw=1.4),
], {"cue": {"mem": "메모리로,", "top": "정점에", "what": "무엇을"}, "hook_cue": "what"}, trans="dissolve")
