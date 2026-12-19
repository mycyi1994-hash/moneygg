"""버핏 편 화면 x3 — '장면 종류 13가지' 3단계 (비트 55~71 중 도우미 3 몫, 2026-11-14).

_bf_vis_x.py 와 같은 규칙: vis.set 으로 바탕(물건)을 고르고 그 바탕의 잉크 테마가 글자색을 맞춤. 좌표 = 패널 (가운데 960, 440, 화면 y − 100).
글·숫자는 그 비트 대본에 있는 것만. 화면 출처 글은 넣지 않음 (설명란 [자료]).
3D 통(mint_vat3d)은 이 구간에서 71 에만 (끝 = 0초 화면으로 돌아옴).
"""
from __future__ import annotations

from ._bf_kit import GOLD, doc, slam, tankfill
from ._bf_vis_d import BET, GH, GX0, GX1, GY0, X0, X1, Y0, YH, _cum, _line, _pts
from ._kit import I
from ._items import V
from ._nx import flow

VIS = {}
LIGHT, GOLDT, SOFT, REDT = "#f3efe6", "#e8c75a", "#cfc9bb", "#d0655b"
FULL = dict(x=960, y=440, w=2040, h=1180)                     # 화면 가득 (카메라가 4.5% 다가가며 흘러도 끝이 안 보임)


def put(k, items, kw=None, **vk):
    vk.setdefault("drift", 0.075)
    VIS[k] = {"vis": V(items, **vk), "kw": kw or {}}


def txt(t, s, x, y, size=46, color=LIGHT, **kw):
    """바탕 위 글 (지폐 판 잉크 테마가 색을 맞춤: 어두운 바탕 = 미색, 밝은 바탕 = 녹색)."""
    return I("text", t, s=s, x=x, y=y, size=size, font="serif", color=color, **kw)


def pen(t, paths, color=LIGHT, width=4.2, draw=1.2, **kw):
    """만년필 손그림 선 (점 목록들)."""
    ps = [[[round(p[0], 1), round(p[1], 1)] for p in path] for path in paths]
    return I("nx_draw", t, paths=ps, x=0, y=0, draw=draw, width=width, color=color, chalk=True, **{"in": "none", **kw})


# ============================================================ 55 — 원본 기록: 1963 증권거래소 (판화 아님, 원래 흑백) · '버핏처럼?'
put(55, [
    I("mint_raw", 0, img="bf_nyse63", zoom=[1.06, 1.12], fx=0.5, fy=0.45, kb=6, vig=0.55, **FULL),
    I("mint_grad", 0, dir="right", stops=[[0.38, "rgba(10,10,10,0)"], [0.6, "rgba(10,10,10,0.62)"], [1, "rgba(10,10,10,0.8)"]], x=960, y=440, w=2040, h=1180),
    txt(0.3, "뉴욕 증권거래소 · 1963", 150, 60, size=36, align="left"),
    txt("ppl", "보통 사람도 종목을 골라", 1180, 330, size=44, color=SOFT, align="left"),
    txt("q", "버핏처럼?", 1170, 500, size=130, color=GOLDT, align="left", enter="pop"),
], {"cue": {"ppl": "보통", "q": "버핏처럼"}}, set="photo", trans="dissolve")

# ============================================================ 56 — 원본 기록: 1958년 신문 주식 시세표 화면 가득 + 빨간 유성 연필 ✗ · '정반대'
put(56, [
    I("mint_raw", 0, img="bf_news_19580330_nyse_weekly_summary", zoom=[1.0, 1.05], fx=0.3, fy=0.4, kb=6, vig=0.4,
      grade="grayscale(1) sepia(0.25) contrast(1.08) brightness(0.92)", grainA=0.1, **FULL),
    I("mint_grad", 0, dir="right", stops=[[0.42, "rgba(10,10,10,0)"], [0.6, "rgba(10,10,10,0.72)"], [1, "rgba(10,10,10,0.88)"]], x=960, y=440, w=2040, h=1180),
    txt(0.2, "1958 · 주식 시세표", 150, 60, size=36, align="left"),
    txt(0.4, "종목을 골라 사기", 1250, 280, size=46, color=SOFT, align="left"),
    txt("op", "버핏이 권한 것은", 1250, 410, size=44, align="left"),
    txt("op", "정반대", 1240, 590, size=150, color=GOLDT, align="left", enter="pop", dt=0.15),
    I("mint_scrawl", "op", mode="text", s="✗", x=420, y=560, size=300, align="left"),
], {"cue": {"op": "정반대였습니다"}}, set="photo", trans="dissolve")

# ============================================================ 57 — 책상 위: 10년 내기 — 〈돈을 둘러싼 싸움〉 판화 인화 · '2007.12' 도장 · 두 편 쪽지
put(57, [
    I("mint_blotter", 0, x=700, y=400, w=1180, h=760),
    I("mint_print", 0, img="bf_eng_coins_01", x=600, y=330, w=760, h=537, border=18, rot=-0.035, grade="sepia(0.35) contrast(1.05)"),
    I("mint_pen", 0, x=560, y=700, len=520, rot=-0.18),
    I("mint_rstamp", 0.3, x=1500, y=120, rot=-0.08, s="2007.12 · 10년 내기", size=46, back="rgba(240,226,196,0.85)", enter="slam"),
    I("mint_note", "idx", x=1500, y=360, w=560, h=200, pad=30, rot=0.015, edge="#1f5a3a", lines=[
        {"s": "S&P 500 인덱스 펀드", "size": 50, "weight": 800, "gap": 0.5}, {"s": "수수료가 싸다", "size": 32, "weight": 600, "color": "#3f5c50"}], enter="fade"),
    txt("hf", "vs", 1500, 520, size=56, color=GOLDT),
    I("mint_note", "hf", x=1500, y=660, w=560, h=200, pad=30, rot=-0.015, edge="#b0362a", lines=[
        {"s": "헤지펀드들", "size": 50, "weight": 800, "gap": 0.5}, {"s": "전문가들이 골랐다", "size": 32, "weight": 600, "color": "#6a3a30"}], enter="fade"),
], {"cue": {"idx": "수수료가", "hf": "전문가들이"}}, set="desk", trans="dissolve")

# ============================================================ 59 — 금고(어두운 뒷면): 10년 내기 성적 선 — 첫해(2008)만 펀드 다섯이 위, 그 뒤 9년 인덱스가 앞섬
put(59, [
    pen(0, [[(GX0, GY0), (GX1 + 30, GY0)], [(GX0, GY0), (GX0, GY0 - GH - 20)]], color=SOFT, draw=0.5, width=3),
    txt(0.2, "2007", GX0, GY0 + 56, size=38, color=SOFT),
    txt(0.2, "2017", GX1, GY0 + 56, size=38, color=SOFT),
    *[pen(0.3, [_pts(_cum(BET[f]))], color=SOFT, width=2.6, draw=3.6, tip=False) for f in "ABCDE"],
    pen(0.3, [_pts(_cum(BET["S&P"]))], color=GOLD, width=7, draw=3.6),
    txt(0.3, "인덱스 펀드", 1440, 290, size=46, color=GOLDT, align="left"),
    txt(0.3, "펀드 다섯 개", 1440, 620, size=38, color=SOFT, align="left"),
    txt("y1", "첫해 (2008): 펀드 다섯이 모두 앞섬", 860, 110, size=40),
    txt("nine", "그 뒤 9년 내내", 1485, 420, size=40, color=GOLDT, align="left"),
    txt("nine", "인덱스가 앞섬", 1485, 480, size=40, color=GOLDT, align="left", dt=0.15),
], {"cue": {"y1": "첫해에는", "nine": "9년"}}, set="vault", trans="dissolve")

# ============================================================ 60 — 앞면(증권 종이): 3D 동전 더미에서 해마다 금빛이 빠져나감(수수료) · '약 2.5%' · 2017년 서한 'Fees never falter.'
put(60, [
    I("mint_coins3d", 0, x=470, y=560, w=520, h=560, n=300, r=2.0, zoom=1.05, grow=[0, 0.1], full=1.0, seed=17, spin=0.05, **{"in": "none"}),
    flow("fee", 600, 470, 960, 230, n=26, speed=0.4, bend=-0.18),
    slam("fee", "약 2.5%", 470, 190, size=104, color=REDT, glow="208,101,91"),
    txt("fee", "해마다 떼어 간 돈 (자산 대비)", 470, 290, size=38, color="#a7a296"),
    doc(0.3, "bf_doc_fees", 1380, 520, 820, hl={"f": "pf"}, rot=0.01, pool=[0.5, 0.5], poolR=1.1),
    txt("pf", "성과는 오가지만, 수수료는 흔들리지 않는다", 1380, 760, size=38, color=GOLDT),
], {"cue": {"fee": "2.5%", "pf": "성과는"}}, trans="dissolve")

# ============================================================ 61 — 포스터: 둘로 나눈 화면 — 녹색 '125.8%' vs 회색 '87.7%' (10년 뒤)
put(61, [
    I("mint_grad", 0, dir="right", stops=[[0.5, "rgba(58,60,58,0)"], [0.502, "rgba(58,60,58,0.86)"], [1, "rgba(52,54,52,0.9)"]], x=960, y=440, w=2040, h=1180),
    I("mint_x3_ring", 0, x=480, y=410, R=330, n=3, a=0.42, speed=0.04),
    I("mint_x3_glow", 0, x=960, y=440, **{"from": [-1200, -120], "to": [1200, 120]}, r=620, a=0.2, dur=12, color="232,199,90"),
    txt(0.15, "10년 뒤", 960, 70, size=44, color=GOLDT),
    txt(0.2, "버핏 쪽 · S&P 500 인덱스 펀드", 480, 230, size=40),
    txt("idx", "125.8%", 480, 470, size=200, color=GOLDT, enter="pop"),
    txt(0.2, "다섯 펀드 가운데 가장 잘한 곳", 1440, 230, size=40, color="#d8d6cc"),
    txt("best", "87.7%", 1440, 470, size=180, color="#bdbcb4", enter="pop"),
    txt("gi", "상금은 오마하의 소녀 지원 단체 걸스 Inc.로", 960, 700, size=40, color=SOFT),
], {"cue": {"idx": "125.8%", "best": "87.7%", "gi": "걸스"}}, set="poster", poster={"x": 480, "y": 520, "R": 430}, trans="dissolve")

# ============================================================ 62 — 확대경: 2013년 서한 'Put 10% … 90% in a very low-cost S&P 500 index fund.' (얕은 초점, 글줄을 따라 흐름)
put(62, [
    I("mint_loupe", 0, img="bf_doc_trust", x=960, y=290, scale=2.0, u=0.288, v=0.555, band=150, blur=10, crawl=700, kb=9,
      hl=[0.06, 0.566, 0.747, 0.662], hlt="t90"),
    I("mint_note", 0.3, x=1400, y=650, w=760, h=230, pad=34, rot=-0.015, lines=[
        {"s": "아내에게 남길 돈", "size": 30, "weight": 600, "color": "#6a5a40", "gap": 0.3},
        {"s": "10% 단기 국채", "size": 44, "t": "t10", "gap": 0.25},
        {"s": "90% 아주 싼 S&P 500 인덱스 펀드", "size": 44, "color": "#9a5e10", "t": "t90"}]),
], {"cue": {"t10": "10%는", "t90": "90%는"}}, set="loupe", trans="dissolve")

# ============================================================ 64 — 앞면(증권 종이): 60년 두 선 (버크셔 주주 · S&P 500) · '종목을 고르는 눈 ✓' · 그 눈 뒤에 늘 있던 것 = ?
put(64, [
    pen(0, [[(X0, Y0), (X1 + 40, Y0)], [(X0, Y0), (X0, Y0 - YH - 20)]], color="#a7a296", draw=0.01, width=3),
    pen(0.2, [_line(0.197)], color=GOLD, width=6, draw=3.2),
    pen(0.2, [_line(0.105)], color=LIGHT, width=5, draw=3.2),
    flow(3.4, X0, Y0, X1, Y0 - YH, n=22, speed=0.28, bend=0.0),
    txt(0, "버크셔를 들고 있던 주주", 1000, 220, size=40, color=GOLDT),
    txt(0, "S&P 500", 1300, 575, size=40),
    txt(0, "60년", 860, 815, size=40, color="#a7a296"),
    txt("eye", "종목을 고르는 눈 ✓", 1640, 300, size=46),
    txt("same", "그 눈 뒤에 늘 있던 것", 1640, 470, size=40, color=GOLDT),
    pen("same", [[(1520, 560), (1760, 560), (1760, 760), (1520, 760), (1520, 556)]], color=GOLD, draw=0.5, width=4, dt=0.1),
    txt("same", "?", 1640, 715, size=130, color=GOLDT, enter="pop", dt=0.35),
], {"cue": {"eye": "종목을", "same": "같은"}}, trans="cut")

# ============================================================ 65 — 빛에 비춤: 버핏의 엔진 = 플로트 (통은 비침 무늬로만) · 보통 사람의 계좌에는 그런 통이 없음
put(65, [
    I("mint_watermark", 0, img="bf_wm_vat", x=1340, y=380, w=600, a=0.5, fin=0.8),
    I("mint_x3_glow", 0, x=960, y=440, **{"from": [100, -260], "to": [600, 180]}, r=520, a=0.2, dur=9, color="255,244,215", op="lighter"),
    txt(0.1, "이유는 그 통에", 200, 200, size=38, color=GOLDT, align="left"),
    txt(0.3, "버핏의 엔진 =", 200, 360, size=92, align="left"),
    txt("fl", "플로트", 200, 490, size=120, color="#9a5e10", align="left", enter="pop"),
    txt("no", "보통 사람의 계좌에는", 200, 640, size=44, color="#5a5040", align="left"),
    txt("no", "그런 통이 없다", 200, 715, size=56, color=REDT, align="left", dt=0.2),
], {"cue": {"fl": "플로트였습니다", "no": "보통"}}, set="backlit", trans="dissolve")

# ============================================================ 66 — 금고(어두운 뒷면): 〈돈 포장〉 판화 금색 음각 = 너무 커진 몸집 · 2023년 서한 인용
put(66, [
    I("mint_etch", 0, img="bf_eng_coins_03", x=560, y=420, w=820, crop=[0.0, 0.08, 1.0, 0.84], ink="ochre", zoom=[1.0, 1.05], fin=1.2, feather=0.1),
    txt(0.3, "버크셔조차 몸집이 너무 커졌다", 1100, 180, size=40, color=SOFT, align="left"),
    txt("ltr", "버핏 · 2023년 주주 서한", 1100, 300, size=36, color=GOLDT, align="left"),
    txt("eye", "“눈이 튀어나올 만한", 1100, 410, size=62, align="left"),
    txt("eye", "성과는 이제 불가능하다.”", 1100, 490, size=62, align="left", dt=0.15),
], {"cue": {"ltr": "버핏은", "eye": "눈이"}}, set="vault", trans="dissolve")

# ============================================================ 67 — 확대경: 에이블 2025년도 서한 'the math of compounding works against us' (글줄을 따라 흐름) · 2025 수익률 쪽지
put(67, [
    I("mint_loupe", 0, img="bf_doc_math", x=960, y=300, scale=2.26, u=0.605, v=0.426, band=100, blur=10, crawl=260, kb=11, hl=[0.436, 0.371, 0.937, 0.481], hlt="m"),
    I("mint_note", "y", x=1440, y=660, w=620, h=250, pad=34, rot=0.02, lines=[
        {"s": "그해 (2025년)", "size": 30, "weight": 600, "color": "#6a5a40", "gap": 0.3},
        {"s": "버크셔  10.9%", "size": 52, "weight": 800, "gap": 0.45}, {"s": "S&P 500  17.9%", "size": 52, "weight": 800, "color": "#9a5e10"}], enter="fade"),
], {"cue": {"m": "복리의", "y": "그해"}}, set="loupe", trans="dissolve")

# ============================================================ 68 — 컬러 사진: 우주정거장에서 본 한반도의 밤 (NASA) · 국내 최대 S&P 500 ETF 순자산 20조 원+
put(68, [
    I("mint_raw", 0, img="bf_korea_night", zoom=[1.15, 1.24], fx=0.62, fy=0.7, kb=8, grade="saturate(1.05) contrast(1.05)", vig=0.35, grainA=0.05, **FULL),
    I("mint_grad", 0, dir="left", stops=[[0.45, "rgba(8,10,14,0)"], [0.66, "rgba(8,10,14,0.6)"], [1, "rgba(8,10,14,0.82)"]], x=960, y=440, w=2040, h=1180),
    txt(0.3, "우주정거장에서 본 한반도의 밤 (2014)", 1770, 60, size=36, align="right"),
    txt(0.3, "한국 투자자들도 S&P 500을 산다", 200, 230, size=42, color=SOFT, align="left"),
    I("mint_note", "etf", x=520, y=470, w=640, h=290, pad=36, rot=-0.02, lines=[
        {"s": "국내 최대 S&P 500 ETF 순자산", "size": 34, "weight": 700, "color": "#6a5a40", "gap": 0.35},
        {"s": "20조 원+", "size": 110, "weight": 800, "color": "#9a5e10", "gap": 0.3},
        {"s": "올해 · 보도에 따르면", "size": 30, "weight": 600, "color": "#6a5a40"}], enter="slap"),
], {"cue": {"etf": "20조"}}, set="color", trans="dissolve")

# ============================================================ 70 — 포스터: 마지막 질문을 큰 글자로 (판정하지 않음)
put(70, [
    txt(0.15, "버핏의 60년이 남긴 교훈은", 960, 110, size=46, color=GOLDT),
    txt("pick", "어떤 종목을", 520, 330, size=96),
    txt("pick", "고르느냐", 520, 450, size=96, dt=0.15),
    txt("or", "아니면", 960, 560, size=44, color=SOFT),
    txt("money", "어떤 돈으로,", 1400, 330, size=96, color=GOLDT),
    txt("money", "얼마나 오래 버티느냐", 1400, 450, size=80, color=GOLDT, dt=0.3),
    txt("q", "?", 960, 790, size=170, color=GOLDT, enter="pop"),
], {"cue": {"pick": "어떤", "or": "아니면", "money": "돈으로", "q": "버티느냐였을까요"}}, set="poster", poster={"x": 960, "y": 820, "R": 380}, trans="dissolve")

# ============================================================ 71 — 금고(어두운 뒷면): 0초 화면으로 돌아옴 — 자동차 보험료가 금빛으로 통에 흘러듦 · '238조 원' (통 5번째)
TK = (1060, 500, 440, 380)
put(71, [
    tankfill(0, *TK, level=(0.8, 0.86), lt=(0, 10), srcs=[(-170, -520, 0), (20, -560, 0.3), (190, -520, 0.6)], fin=0.05),
    pen(0, [[(250, 690), (270, 640), (330, 625), (370, 585), (470, 585), (520, 625), (570, 635), (580, 690), (250, 690)],
            [(290, 690), (300, 712), (330, 716), (345, 690)], [(490, 690), (500, 712), (530, 716), (545, 690)]], color=LIGHT, draw=1.0),
    flow(0.6, 580, 620, 840, 520, n=30, speed=0.45, bend=-0.15),
    txt(0.4, "누군가 낸 자동차 보험료", 410, 790, size=36, color=SOFT),
    txt(0.3, "오마하", 1060, 800, size=40, color=SOFT),
    slam("won", "238조 원", 450, 330, size=130),
    txt("won", "아직 마르지 않은 남의 돈", 420, 440, size=40, dt=0.3),
], {"cue": {"won": "238조"}}, set="vault", trans="dissolve")
