"""버핏 편 화면 c — 4장 '노아의 규칙' (비트 38~55): 제너럴 리 → 닷컴 → 배런스 → 9·11 → 새는 통 → 노아 → 원칙 → 반등 → 2008 → 결과 → 지금 → Q5."""
import math

from ._bf_kit import (GOLD, GOLDT, GRAYT, IVORY, LIGHT, PL, RED, REDT, arrow, box, ch, chi, circle, coin, cross, curve, doc, etch, paper, person,
                      plate, rect, series, slam, stacks, tank, tankfill, umbrella)
from ._kit import I
from ._oa import V
from ._oa_nx import cine, const, flow, qmark, rain, space
from ._oa_vis_mj import label, src, word

VIS = {}


def put(k, items, kw=None, **vk):
    vk.setdefault("drift", 0.065)                  # 분필 그림이 다 그려진 뒤에도 카메라가 아주 천천히 다가감 (멈춤 줄이기)
    VIS[k] = {"vis": V(items, **vk), "kw": kw or {}}


def bg(seed=5, a=0.45, **kw):
    return space(0, seed=seed, drift=2, a=a, n=220, fin=0.05, **kw)


def chap(n, title):
    """장 표지 없음 (2026-11-13 사용자: '1, 2, 3장 이런 식으로 하지 말 것')."""
    return []


TB = (960, 520, 520, 420)
NYSE = "Photo: Thomas J. O'Halloran, U.S. News & World Report, Library of Congress"

# 38 — 그랑빌 판화 〈비가 오기 시작할 때〉(1843: 우산 = 보험의 보험) · 지폐 이름표 '제너럴 리' · '$22B' · '버크셔 주식 272,200주'
put(38, [
    bg(71),
    *chap(4, "노아의 규칙"),
    etch(0, "bf_eng_umbrella_02", 560, 445, 560, crop=[0.0, 0.0, 1.0, 0.97], zoom=(1.0, 1.07), fin=1.2, depth=0.7),
    plate(0.3, "제너럴 리", 1390, 190, sub="재보험 회사 · 1998.12", size=56),
    slam("px", "$22B", 1390, 410, size=140),
    label("stk", "값 = 버크셔 주식 272,200주", 1390, 530, size=44, color=GOLDT),
    label("stk", "발행 주식이 21.8% 늘어남", 1390, 605, size=38, color=GRAYT),
    label(0.6, "재보험 = 보험 회사가 드는 보험", 1390, 720, size=40, color=GRAYT),
    src(0, "그림: 그랑빌 〈As It Starts Raining〉 1843 · 버크셔 해서웨이 1998·2016년 주주 서한"),
], {"cue": {"px": "220억", "stk": "주식으로"}}, trans="black")

# 39 — 1963 뉴욕 증권거래소 사진(어둡게) + 분필 두 선: 인터넷 기업 ↑ · 버크셔 ↓ · '반 토막'
put(39, [
    cine(0, 960, 440, 1920, 880, ink="sepia", img="bf_nyse63", zoom=(1.0, 1.08), feather=0.1, fin=0.5, grade="saturate(0.3) brightness(0.45) contrast(1.1)"),
    label(0.2, "뉴욕 증권거래소 (1963년 사진)", 1540, 770, size=32, color=LIGHT, depth=0, plate=PL),
    ch("dot", [[(300, 640), (520, 600), (720, 520), (900, 380), (1060, 200)]], draw=1.4, color=LIGHT, width=5),
    label("dot", "인터넷 기업 ↑", 1260, 200, size=46, color=LIGHT, plate=PL),
    ch("brk", [[(300, 300), (520, 330), (720, 420), (900, 520), (1060, 640)]], draw=1.4, color=RED, width=6),
    label("brk", "버크셔 ↓", 1180, 650, size=46, color=REDT, plate=PL),
    slam("half", "−48.9%", 1560, 430, size=120, color=REDT, glow="208,101,91"),
    label("half", "$80,900 (1998.6)", 1560, 540, size=34, color=LIGHT),
    label("half", "→ $41,300 (2000.3)", 1560, 600, size=34, color=LIGHT),
    src(0, NYSE),
], {"cue": {"dot": "인터넷", "brk": "버크셔", "half": "반"}}, trans="dissolve")

# 40 — 분필 신문 'What's Wrong, Warren?'(보도) · 야후보다 작은 몸값 · 1999년 서한 '최악의 해'
put(40, [
    bg(73, a=0.35),
    ch(0, [rect(220, 120, 700, 420), [(260, 260), (880, 260)]] + [[(260, 300 + i * 40), (880 - (i % 3) * 60, 300 + i * 40)] for i in range(5)], draw=1.2, color=LIGHT, width=3.4),
    label(0.3, "BARRON'S · 1999.12.27", 570, 170, size=36, color=GRAYT),
    label(0.5, "What's Wrong, Warren?", 570, 222, size=44, color=LIGHT),
    label("yh", "버크셔 시총 $83B < 야후 $120B (보도)", 1360, 200, size=40, color=REDT),
    doc(0.3, "bf_doc_1999", 1200, 700, 1150, hl={"w": "worst"}, rot=0.01, pool=[0.5, 0.5], poolR=1.1),
    src(0, "배런스 1999.12.27 (보도) · 버크셔 해서웨이 1999년 주주 서한 · 문장을 다시 조판"),
], {"cue": {"yh": "야후보다도", "worst": "최악의"}}, trans="dissolve")

# 41 — 어두운 판 · 조용히 그려지는 도시 윤곽 · '2001.9.11' · '세전 약 24억 달러'
_SKY = [(240, 720), (240, 600), (330, 600), (330, 540), (420, 540), (420, 640), (520, 640), (520, 480), (600, 480), (600, 620), (700, 620),
        (700, 560), (820, 560), (820, 660), (960, 660), (960, 520), (1060, 520), (1060, 640), (1180, 640), (1180, 580), (1300, 580),
        (1300, 680), (1420, 680), (1420, 600), (1540, 600), (1540, 720), (1680, 720)]
put(41, [
    bg(75, a=0.25),
    label(0.1, "2001.9.11", 960, 170, size=80, color=LIGHT),
    ch(0.2, [_SKY + [(1680, 760), (240, 760), (240, 716)]], draw=1.5, color=GRAYT, width=4, fill=[[0, "rgba(108,103,90,0.5)"]]),
    label("ins", "버크셔의 보험 회사들", 960, 290, size=50, color=GRAYT),
    slam("loss", "약 24억 달러", 960, 420, size=110, color=REDT, glow="208,101,91"),
    label("loss", "세전 손실 · 2001년", 960, 830, size=42, color=LIGHT),
    src(0, "버크셔 해서웨이 2001년 연차보고서"),
], {"cue": {"ins": "테러로", "loss": "세전"}}, trans="black")

# 42 — 통에 금이 가고 물이 샘 · '2001년 플로트 비용 12.8%'
put(42, [
    bg(57),
    tankfill(0, *TB, level=(0.82, 0.82), crack=(-200, 150, "cheap"), drain=0.25, fin=0.3),
    label(0.3, "제너럴 리", 960, 230, size=50, color=LIGHT),
    label("cheap", "싸게 받은 보험료", 420, 330, size=46, color=REDT),
    slam("cost", "12.8%", 1520, 400, size=130, color=REDT, glow="208,101,91"),
    label("cost", "2001년 플로트 비용", 1520, 510, size=42, color=LIGHT),
    src(0, "버크셔 해서웨이 2001년 주주 서한"),
], {"cue": {"cheap": "싸게", "cost": "비싼"}}, trans="dissolve")

# 43 — 폭풍 속 배 판화(1836, 테마 잉크로 새김) · 2001년 서한 'I violated the Noah rule'
put(43, [
    bg(77, a=0.35),
    I("mint_etch", 0, img="bf_eng_masts", x=470, y=455, w=760, crop=[0.03, 0.035, 0.94, 0.795], zoom=[1.0, 1.07], fin=1.2, depth=0.7, **{"in": "none"}),
    doc(0.3, "bf_doc_noah", 1370, 290, 960, hl={"n": "noah", "ark": "ark"}, rot=-0.01, pool=[0.5, 0.5], poolR=1.1),
    ch("ark", [circle(610, 545, 215, ry=150, a0=-160, a1=215)], draw=0.8, color=GOLD, width=6, xov=True),
    label("ark", "비를 예측하는 것은 소용없다", 1370, 640, size=48, color=LIGHT),
    label("ark", "방주를 지어야 한다", 1370, 725, size=60, color=GOLDT, dt=0.6),
    src(0, "그림: 스탠필드·윌모어 〈돛대를 잘라 내다〉 1836 · 버크셔 해서웨이 2001년 주주 서한(문장 다시 조판)"),
], {"cue": {"noah": "노아의", "ark": "방주를"}}, trans="dissolve")

# 44 — 계약서 다섯 장(두 장에 붉은 X) · 2024년 서한 'nervous, but not paralyzed' · 오른쪽 메도스 판화 〈The Lawyer's Clerk〉(1840: 펜을 문 사무원)
put(44, [
    bg(79),
    etch(0, "bf_eng_office_03", 1490, 440, 520, crop=[0.0, 0.02, 1.0, 0.86], zoom=(1.0, 1.06), fin=1.1, depth=0.7),
    *[ch(0.2 + i * 0.18, paper(300 + i * 130, 200, 110, 150, lines=3), draw=0.5, color=LIGHT, width=3) for i in range(5)],
    ch("no", cross(430, 200, 46) + cross(690, 200, 46), draw=0.8, color=RED, width=6),
    label("no", "보험료가 모자란 계약 = 거절", 560, 345, size=44, color=REDT),
    doc(0.3, "bf_doc_nervous", 700, 545, 880, hl={"n": "nerv"}, rot=0.012, pool=[0.5, 0.5], poolR=1.1),
    word("nerv", "긴장하되, 얼어붙지 않게", 700, 760, size=58, color=GOLDT),
    src(0, "그림: 메도스 〈The Lawyer's Clerk〉 1840 · 버크셔 해서웨이 2024년 서한(다시 조판) · 마이크 골드버그의 말을 버핏이 인용"),
], {"cue": {"no": "모자란", "nerv": "긴장한"}}, trans="dissolve")

# 45 — 1961 증권거래소 사진(어둡게) + 분필 두 선이 엇갈림: S&P −37.6% · 버크셔 +29.7%
put(45, [
    cine(0, 960, 440, 1920, 880, ink="sepia", img="bf_nyse61", zoom=(1.0, 1.07), feather=0.1, fin=0.5, grade="saturate(0.3) brightness(0.42) contrast(1.1)"),
    label(0.2, "뉴욕 증권거래소 (1961년 사진)", 1540, 770, size=32, color=LIGHT, depth=0, plate=PL),
    label(0.3, "2000 → 2002", 960, 120, size=54, color=LIGHT),
    ch("sp", [[(360, 300), (720, 380), (1080, 470), (1440, 620)]], draw=1.2, color=LIGHT, width=5),
    label("sp", "S&P 500 −37.6%", 1480, 680, size=48, color=LIGHT, plate=PL, depth=0),
    ch("bk", [[(360, 560), (720, 430), (1080, 400), (1440, 330)]], draw=1.2, color=GOLD, width=6),
    label("bk", "버크셔 +29.7%", 1480, 300, size=52, color=GOLDT, plate=PL, depth=0),
    src(0, NYSE + " · 수익률: 버크셔 2025년도 서한 표로 계산"),
], {"cue": {"sp": "S&P", "bk": "버크셔는"}}, trans="dissolve")

# 46 — 1892년 금전등록기 상표 판화 · 금빛 동전 14개가 차례로 '2003~2016 · 14년 연속 보험 이익'
put(46, [
    bg(81),
    etch(0, "bf_eng_register_01", 560, 440, 600, zoom=(1.0, 1.06), fin=1.1, depth=0.7),
    *[ch(0.05 + i * 0.14, coin(1090 + (i % 7) * 95, 545 + (i // 7) * 100, 38), draw=0.3, color=GOLD, width=4) for i in range(14)],
    label(0.1, "2003", 1090, 740, size=40, color=GRAYT),
    label(0.1, "2016", 1660, 740, size=40, color=GRAYT),
    word("run", "14년 연속", 1375, 260, size=100, color=GOLDT),
    label("run", "보험 이익 · 2003 → 2016", 1375, 370, size=44, color=LIGHT),
    src(0, "그림: 보스턴 금전등록기 회사 상표 (1892, 미국 의회도서관) · 버크셔 해서웨이 2017년 주주 서한"),
], {"cue": {"run": "14년"}}, trans="dissolve")

# 47 — 3D 동전 탑 25개 (2001~2025): 이익 난 해 = 금빛 탑 · 손실 4해(2001·2002·2017·2022) = 붉은 동전 두어 닢
LOSS = {2001, 2002, 2017, 2022}
put(47, [
    bg(83),
    stacks(0, 960, 470, 1400, 260, [(0.3 if yr in LOSS else 1.0, "", "", None, "red" if yr in LOSS else "gold") for yr in range(2001, 2026)],
           grow=0.45, stagger=0.13),
    label(0.2, "최근 25년 · 2001 → 2025", 560, 160, size=46, color=GRAYT),
    label(0.4, "2001", 288, 690, size=38, color=GRAYT),
    label(0.4, "2025", 1632, 690, size=38, color=GRAYT),
    slam("n21", "21 / 25", 1390, 175, size=120),
    label("n21", "보험에서 이익이 난 해", 1390, 285, size=40, color=LIGHT),
    label("n21", "손실: 2001 · 2002 · 2017 · 2022", 960, 770, size=40, color=REDT),
    src(0, "버크셔 해서웨이 서한·연차보고서의 인수손익 표로 직접 셈"),
], {"cue": {"n21": "21년입니다"}}, trans="dissolve")

# 48 — 2008: 1884년 월가 공황 판화(프랭크 레슬리 주간지, '그림' 표시) + '$5B · 배당 10%' · 골드만삭스
put(48, [
    bg(85, a=0.35),
    label(0.2, "2008.9 · 금융 위기", 580, 140, size=52, color=REDT),
    etch(0, "bf_eng_exchange_03", 580, 470, 760, crop=[0.02, 0.535, 0.96, 0.40], zoom=(1.0, 1.07), fin=1.1, depth=0.7),
    label(0.3, "그림: 1884년 월가 공황", 580, 795, size=34, color=GRAYT),
    slam("gs", "$5B", 1400, 360, size=150),
    label("gs", "골드만삭스 · 2008.9.23", 1400, 480, size=44, color=LIGHT),
    slam("div", "배당 10%", 1400, 620, size=90),
    src(0, "그림: 프랭크 레슬리 주간지 1884.5.24 (미국 의회도서관) · 골드만삭스 보도자료 (2008.9.23) · 버크셔 해서웨이 2008년 연차보고서"),
], {"cue": {"gs": "골드만삭스에", "div": "10%의"}}, trans="black")

# 49 — 통에서 은행·공장·회사로 금빛 흐름 '3주 · $15.6B' · 아래 2014년 서한 'oxygen'
put(49, [
    bg(87),
    tankfill(0, 400, 440, 320, 300, level=(0.85, 0.6), lt=(0.5, 4), fin=0.3),
    *[chi(0.4 + i * 0.3, n, 1060 + i * 240, 190, s=0.62, draw=0.8) for i, n in enumerate(["bank", "factory", "building"])],
    *[flow(0.6 + i * 0.3, 560, 380, 1040 + i * 240, 240, n=20, speed=0.5, bend=-0.08) for i in range(3)],
    slam("wk", "3주 · $15.6B", 1300, 360, size=86),
    doc(0.3, "bf_doc_oxygen", 1220, 640, 980, hl={"o": "ox"}, rot=-0.008, pool=[0.5, 0.5], poolR=1.1),
    src(0, "버크셔 해서웨이 2014년 주주 서한 · 문장을 다시 조판"),
], {"cue": {"wk": "156억", "ox": "산소에"}}, trans="dissolve")

# 50 — 하늘에서 금비 · 작은 골무(X) vs 큰 양동이(통) · 2009년 서한
put(50, [
    bg(89),
    rain(0, 1150, 600, w=560, top=600, n=240, speed=0.5),
    cine(0, 500, 280, 380, 440, img="bf_wb_b", zoom=(2.0, 2.08), fx=0.3, fy=0.08, oval=True, fin=0.5),
    ch(0.3, [[(460, 560), (480, 680), (560, 680), (580, 560), (460, 560)]], draw=0.7, color=LIGHT),
    label(0.5, "골무", 520, 740, size=46, color=LIGHT),
    tankfill("bk", 1150, 575, 380, 260, level=(0.1, 0.8), lt=("bk", 5), fin=0.4),
    label("bk", "양동이", 1150, 815, size=50, color=GOLDT),
    ch("bk", cross(520, 620, 70), draw=0.5, color=RED, dt=0.3),
    label("fl", "= 플로트", 1550, 450, size=60, color=GOLDT),
    src(0, "버크셔 해서웨이 2009년 주주 서한"),
], {"cue": {"bk": "골무가", "fl": "플로트였습니다"}}, trans="dissolve")

# 51 — 지폐 이름표 세 회사 → 금빛 흐름이 금고(1903 홀스 금고 상표 판화)로 되돌아옴 '$12.8B' (2011)
put(51, [
    bg(91),
    etch(0, "bf_eng_safe_01", 980, 450, 520, zoom=(1.0, 1.06), fin=1.1, depth=0.7),
    *[plate(0.3 + i * 0.25, n, 410, 260 + i * 180, size=48) for i, n in enumerate(["골드만삭스", "GE", "스위스 리"])],
    *[flow("back", 590, 260 + i * 180, 900, 470, n=18, speed=0.5, bend=0.06) for i in range(3)],
    label(0.2, "2011 · 조기 상환", 960, 110, size=48, color=GRAYT),
    slam("back", "$12.8B", 1530, 380, size=110),
    label("yr", "해마다 세전 $12억을 주던 돈", 1500, 500, size=36, color=GRAYT, depth=0),
    src(0, "그림: 홀스 금고 회사 상표 (1903, 미국 의회도서관) · 버크셔 해서웨이 2011년 주주 서한"),
], {"cue": {"back": "128억", "yr": "해마다"}}, trans="dissolve")

# 52 — 60년 두 선 (로그 눈금, 연평균으로 단순화): 버크셔 19.7% · S&P 10.5%
X0, X1, Y0, YH = 330, 1420, 760, 560
def _line(r):
    return [(X0 + (X1 - X0) * i / 60, Y0 - YH * (math.log10((1 + r) ** i) / math.log10(1.197 ** 60))) for i in range(0, 61, 3)]
put(52, [
    bg(93),
    ch(0, [[(X0, Y0), (X1 + 40, Y0)], [(X0, Y0), (X0, Y0 - YH - 20)]], draw=0.6, color=GRAYT),
    label(0.2, "1965", X0, Y0 + 50, size=38, color=GRAYT),
    label(0.2, "2025", X1, Y0 + 50, size=38, color=GRAYT),
    ch(0.1, [_line(0.197) + [(X1, Y0), (X0, Y0)]], draw=1.4, color=GOLD, width=6, fill=[[0, "rgba(232,199,90,0.35)"]]),
    slam("bk", "19.7%", 1630, 230, size=104),
    label("bk", "버크셔 · 해마다 평균", 1630, 320, size=34, color=GOLDT),
    ch("sp", [_line(0.105)], draw=2.2, color=LIGHT, width=5),
    label("sp", "10.5%", 1630, 520, size=80, color=LIGHT),
    label("sp", "S&P 500 (배당 포함)", 1662, 595, size=28, color=GRAYT, depth=0),
    label(0.3, "로그 눈금 · 연평균으로 단순화한 선", 900, 120, size=36, color=GRAYT),
    src(0, "버크셔 해서웨이 2025년도 주주 서한 표"),
], {"cue": {"bk": "버크셔", "sp": "S&P"}}, trans="dissolve")

# 53 — 3D 동전 한 닢 → 거대한 더미 '$60,994'
put(53, [
    bg(95),
    I("mint_coins3d", 0, x=860, y=470, w=640, h=680, n=320, r=2.3, zoom=1.05, grow=[0.3, 3.4], full=0.004, seed=13, **{"in": "none"}),
    label(0.1, "$1 · 1964", 380, 470, size=60, color=LIGHT),
    label(0.15, "60년 뒤에는?", 1480, 380, size=56, color=GRAYT, out="big", odt=-0.35),
    slam("big", "$60,994", 1480, 380, size=130),
    label("big", "2025 · 버크셔 주가 기준", 1480, 500, size=38, color=GRAYT),
    src(0, "2025년도 서한 표의 누적 상승률 6,099,294%로 계산"),
], {"cue": {"big": "6만"}}, trans="dissolve")

# 54 — 지금의 통 '$178.5B' · 에이블의 자사주 '$9.6B'
put(54, [
    bg(5),
    tankfill(0, 760, 500, 460, 400, level=(0.8, 0.86), lt=(0, 8), srcs=[(-170, -520, 0.2), (20, -560, 0.4), (190, -520, 0.6)], fin=0.3),
    label(0.3, "2026.9.30", 330, 230, size=50, color=GRAYT),
    slam("fl", "$178.5B", 1450, 300, size=120),
    label("fl", "플로트", 1450, 418, size=46, color=GOLDT),
    slam("bb", "$9.6B", 1450, 580, size=100, color=LIGHT, glow="239,232,216"),
    label("bb", "3분기 자사주 매입", 1450, 670, size=42, color=LIGHT),
    src(0, "버크셔 해서웨이 2026년 3분기 실적 발표 (2026.11.7)"),
], {"cue": {"fl": "1,785억", "bb": "96억"}}, trans="dissolve")

# 55 — (Q5) 어두운 증권거래소 사진 앞 분필 사람 + 물음표
put(55, [
    cine(0, 960, 440, 1920, 880, ink="sepia", img="bf_nyse63", zoom=(1.08, 1.12), feather=0.12, fin=0.5, grade="saturate(0.2) brightness(0.32) contrast(1.1)"),
    ch(0.3, person(760, 640, 1.6), draw=1.0, color=IVORY, width=5),
    const("q", 1180, 420, [(x, y) for x, y in qmark(0.9)], draw=1.4),
    label("q", "버핏처럼?", 1180, 640, size=60, color=GOLDT, plate=PL),
    src(0, NYSE),
], {"cue": {"q": "버핏처럼"}}, trans="dissolve")
