"""버핏 편 화면 d — 5장 '버핏의 내기' + 끝 (비트 56~71): 정반대 → 10년 내기 → 사이즈 → 성적 선 → 수수료 → 막대 → 아내의 신탁 →
보글 → 공정한 반론 → 통 vs 지갑 → 규모 → 에이블 → 한국 → 시간 → 열린 질문 → 첫 장면 회수."""
from ._bf_kit import (GOLD, GOLDT, GRAYT, IVORY, LIGHT, PL, RED, REDT, TAP, arrow, box, car, ch, chi, circle, clip, clock, coin, cross, curve, doc,
                      etch, person, plate, rect, slam, stacks, tank, tankfill)
from ._kit import I
from ._oa import V
from ._oa_nx import cine, const, flow, qmark, space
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


L17 = "버크셔 해서웨이 2017년 주주 서한"

# 10년 내기 연도별 수익률 (2017년 서한 표): 펀드오브펀드 A~E · S&P 인덱스 펀드 (D 는 2017년 없음)
BET = {
    "A": [-16.5, 11.3, 5.9, -6.3, 3.4, 10.5, 4.7, 1.6, -3.2, 12.2],
    "B": [-22.3, 14.5, 6.8, -1.3, 9.6, 15.2, 4.0, 2.5, 1.9, 10.6],
    "C": [-21.3, 21.4, 13.3, 5.9, 5.7, 8.8, 18.9, 5.4, -1.7, 15.6],
    "D": [-29.3, 16.5, 4.9, -6.3, 6.2, 14.2, 0.7, 1.4, 2.5],
    "E": [-30.1, 16.8, 11.9, -2.8, 9.1, 14.4, -2.1, -5.0, 4.4, 18.0],
    "S&P": [-37.0, 26.6, 15.1, 2.1, 16.0, 32.3, 13.6, 1.4, 11.9, 21.8],
}


def _cum(rs):
    v, out = 1.0, [1.0]
    for r in rs:
        v *= 1 + r / 100
        out.append(v)
    return out


GX0, GX1, GY0, GH = 300, 1400, 760, 520            # 그래프 상자: 2007 끝 ~ 2017 끝, 값 0.6 ~ 2.4


def _pts(vals):
    return [(GX0 + (GX1 - GX0) * i / 10, GY0 - GH * (v - 0.6) / 1.8) for i, v in enumerate(vals)]


# 56 — 왼쪽: 진짜 1958년 신문 주식 시세표('종목을 골라 산다') · 오른쪽: 금빛 상자 '?' → '정반대'
put(56, [
    bg(97),
    *chap(5, "버핏의 내기"),
    label(0.1, "버핏이 한 일", 620, 165, size=52, color=LIGHT),
    clip(0, "bf_news_19580330_nyse_weekly_summary", 620, 420, 760, rot=-0.012, zoom=[1.0, 1.04]),
    label(0.5, "종목을 골라 산다", 620, 700, size=46, color=LIGHT),
    label(0.3, "버핏이 권한 것", 1400, 250, size=52, color=GOLDT, depth=0),
    ch(0.5, [rect(1280, 380, 240, 120)], draw=0.8, color=GOLD, fill=[[0, "rgba(232,199,90,0.3)"]], depth=0),
    label(0.7, "?", 1400, 445, size=80, color=GOLDT, out="op", odur=0.3, depth=0),
    ch("op", arrow(1030, 425, 1240, 425) + arrow(1240, 465, 1030, 465), draw=0.6, color=RED),
    word("op", "정반대", 1400, 690, size=120, color=GOLDT, depth=0),
    src(0, "〈이브닝 스타〉 1958.3.30 · 뉴욕 증권거래소 주간 시세표 (Chronicling America)"),
], {"cue": {"op": "정반대였습니다"}}, trans="black")

# 57 — 판화 〈돈을 둘러싼 싸움〉(브뤼헐 원화, 1570년 이후): 돈자루·금고끼리 싸움 = 10년 내기 · 오른쪽 '10년' + 두 편 이름표
put(57, [
    bg(99, a=0.3),
    etch(0, "bf_eng_coins_01", 720, 440, 1000, zoom=(1.0, 1.07), fin=1.2, depth=0.75),
    slam(0.3, "10년", 1580, 205, size=120, depth=0),
    label(0.5, "2007.12.19 · 내기 시작", 1580, 300, size=40, color=GRAYT, depth=0),
    plate("idx", "S&P 500 인덱스 펀드", 1575, 475, sub="수수료가 쌈", size=46, depth=0),
    plate("hf", "헤지펀드 펀드 5개", 1575, 690, sub="전문가들이 고름", size=46, depth=0),
    src(0, "그림: 피터르 브뤼헐 원화·판 데르 헤이덴 판각 〈돈을 둘러싼 싸움〉 1570년 이후 (메트로폴리탄 미술관, CC0) · 버크셔 해서웨이 2017년 주주 서한"),
], {"cue": {"idx": "수수료가", "hf": "전문가들이"}}, trans="dissolve")

# 58 — 출발선의 두 사람(펜) + 지폐 이름표 · '$500,000 공개 도전' · 테드 사이즈 · 펀드 5개 = 헤지펀드 200여 개
put(58, [
    bg(99),
    slam(0.2, "$500,000", 960, 200, size=100),
    label(0.4, "공개 도전", 960, 290, size=40, color=GRAYT),
    ch(0.3, person(620, 560, 1.2), draw=0.8, color=GOLD),
    plate(0.5, "버핏", 620, 740, sub="버크셔 해서웨이", size=46),
    ch("ted", person(1300, 560, 1.2), draw=0.8, color=IVORY),
    plate("ted", "테드 사이즈", 1300, 740, sub="프로테제 파트너스", size=46),
    label("one", "단 한 명", 960, 470, size=60, color=REDT),
    label("five", "펀드 5개 = 헤지펀드 200여 개", 1300, 395, size=38, color=GRAYT),
    src(0, L17 + " · 2016년 주주 서한"),
], {"cue": {"ted": "테드", "one": "단", "five": "200여"}}, trans="dissolve")

# 59 — 성적 선 2008~2017: 펀드 다섯(가는 선)이 첫해만 위 · 인덱스(금빛)가 9년 내내 앞섬
put(59, [
    bg(101),
    ch(0, [[(GX0, GY0), (GX1 + 30, GY0)], [(GX0, GY0), (GX0, GY0 - GH - 20)]], draw=0.5, color=GRAYT),
    label(0.2, "2007", GX0, GY0 + 50, size=36, color=GRAYT),
    label(0.2, "2017", GX1, GY0 + 50, size=36, color=GRAYT),
    label(0.2, "$1 이 어떻게 됐나", 860, 110, size=44, color=GRAYT),
    *[ch(0.3, [_pts(_cum(BET[f]))], draw=3.6, color=GRAYT, width=2.6, tip=False) for f in "ABCDE"],
    ch(0.3, [_pts(_cum(BET["S&P"]))], draw=3.6, color=GOLD, width=6),
    label("y1", "첫해 (2008): 펀드 다섯이 모두 앞섬", 860, 820, size=38, color=LIGHT),
    label("nine", "그 뒤 9년 내내 인덱스가 앞섬", 1500, 200, size=34, color=GOLDT),
    src(0, L17 + " 표 (연도별 수익률로 그림)"),
], {"cue": {"y1": "첫해에는", "nine": "9년"}}, trans="dissolve")

# 60 — 3D 플로트 통 대신 '펀드 통': 꼭지로 해마다 동전이 새어 나감(수수료) · 수위가 내려감 · 2017년 서한 'Fees never falter'
FT = (520, 560, 380, 300)
put(60, [
    bg(103),
    tankfill(0, *FT, level=(0.82, 0.6), lt=("fee", 9), tap=[*TAP(*FT[2:]), "fee"], fin=0.3),
    slam("fee", "연 약 2.5%", 560, 215, size=100, color=REDT, glow="208,101,91"),
    label("fee", "해마다 떼어 간 수수료", 560, 315, size=40, color=LIGHT),
    doc(0.3, "bf_doc_fees", 1340, 470, 860, hl={"f": "pf"}, rot=0.01, pool=[0.5, 0.5], poolR=1.1),
    src(0, L17 + " · 문장을 다시 조판"),
], {"cue": {"fee": "2.5%", "doc": "그는", "pf": "성과는"}}, trans="dissolve")

# 61 — 3D 동전 탑 6개: A 21.7 · B 42.3 · C 87.7 · D 2.8 · E 27.0 · 인덱스 125.8 (금빛, 'idx' 에 쌓임) · 걸스 Inc.
BV = [("A", 21.7), ("B", 42.3), ("C", 87.7), ("D", 2.8), ("E", 27.0), ("인덱스", 125.8)]
put(61, [
    bg(105),
    stacks(0, 760, 455, 1000, 470, [(v, n, f"{v}%", "idx" if n == "인덱스" else None, "gold" if n == "인덱스" else "ink") for n, v in BV],
           grow=1.3, stagger=0.3, ls=38, vs=40),
    slam("idx", "125.8%", 1560, 260, size=110, depth=0),
    label("idx", "10년 누적", 1560, 350, size=40, color=GRAYT, depth=0),
    label("gi", "상금 → 걸스 Inc. 오마하", 1580, 545, size=32, color=LIGHT, depth=0),
    label("gi", "$2,222,279", 1560, 650, size=60, color=GOLDT, depth=0),
    src(0, L17 + " 표"),
], {"cue": {"idx": "125.8%", "gi": "걸스"}}, trans="dissolve")

# 62 — 분필 원그래프 10 · 90 · 2013년 서한 형광펜
put(62, [
    bg(107),
    ch(0, [circle(540, 460, 230, a0=-90, a1=268)], draw=1.2, color=LIGHT, width=5),
    ch("t10", [[(540, 460), (540, 230)], [(540, 460), (675, 274)]], draw=0.6, color=LIGHT),
    label("t10", "10% 단기 국채", 900, 250, size=40, color=LIGHT),
    ch("t90", [circle(540, 460, 200, a0=-54, a1=266, n=40)], draw=1.2, color=GOLD, width=8),
    label("t90", "90% S&P 500 인덱스 펀드", 540, 760, size=46, color=GOLDT),
    doc(0.3, "bf_doc_trust", 1320, 470, 900, hl={"t10": "t10", "t90": "t90"}, rot=-0.01, pool=[0.5, 0.5], poolR=1.1),
    src(0, "버크셔 해서웨이 2013년 주주 서한 · 문장을 다시 조판"),
], {"cue": {"t10": "10%는", "t90": "90%는"}}, trans="dissolve")

# 63 — 분필 받침대 위 동상 실루엣 · 2016년 서한 'Jack Bogle'
put(63, [
    bg(109),
    ch(0, [rect(390, 520, 360, 180), rect(350, 700, 440, 40)], draw=0.9, color=LIGHT),
    ch("st", person(570, 370, 2.0), draw=1.4, color=GOLD, width=5),
    plate(0.3, "잭 보글", 570, 610, sub="뱅가드 창업자", size=44),        # 받침대 앞면의 이름판
    doc(0.3, "bf_doc_bogle", 1300, 400, 1000, hl={"b": "st"}, rot=0.01, pool=[0.5, 0.5], poolR=1.1),
    label("doc", "미국 투자자를 위해 가장 많은 일을 한 사람", 1300, 700, size=42, color=GOLDT),
    src(0, "버크셔 해서웨이 2016년 주주 서한 · 문장을 다시 조판"),
], {"cue": {"doc": "미국", "st": "동상을"}}, trans="dissolve")

# 64 — 두 선(19.7% · 10.5%)이 다시 · 버크셔 선 아래를 통이 받침
X0, X1, Y0, YH = 330, 1420, 760, 560
import math as _m


def _line(r):
    return [(X0 + (X1 - X0) * i / 60, Y0 - YH * (_m.log10((1 + r) ** i) / _m.log10(1.197 ** 60))) for i in range(0, 61, 3)]


put(64, [
    bg(93),
    ch(0, [[(X0, Y0), (X1 + 40, Y0)], [(X0, Y0), (X0, Y0 - YH - 20)]], draw=0.01, color=GRAYT),
    ch(0, [_line(0.197)], draw=0.01, color=GOLD, width=6),
    ch(0, [_line(0.105)], draw=0.01, color=LIGHT, width=5),
    label(0, "19.7%", 1560, 230, size=70, color=GOLDT, fin=0.05),
    label(0, "10.5%", 1560, 520, size=60, color=LIGHT, fin=0.05),
    label("eye", "종목을 고르는 눈 ✓", 1560, 660, size=44, color=LIGHT),
    tankfill("same", 620, 330, 280, 180, level=(0.2, 0.8), lt=("same", 4), fin=0.4),
    label("same", "그 눈 뒤에 늘 있던 것", 620, 205, size=40, color=GOLDT),
], {"cue": {"eye": "종목을", "same": "같은"}}, trans="cut")

# 65 — 큰 통(플로트) vs 작은 지갑(통 없음)
put(65, [
    bg(5),
    tankfill(0, 640, 480, 460, 400, level=(0.85, 0.85), srcs=[(20, -560, 0)], fin=0.3),
    label(0.3, "버핏의 엔진 = 플로트", 640, 120, size=50, color=GOLDT),
    ch("you", [rect(1250, 440, 360, 240), [(1250, 520), (1610, 520)], circle(1560, 560, 18, a0=0, a1=360)], draw=1.0, color=LIGHT, width=4),
    label("you", "보통 사람의 계좌", 1430, 380, size=46, color=LIGHT),
    label("no", "통이 없음", 1430, 760, size=54, color=REDT),
], {"cue": {"you": "보통", "no": "그런"}}, trans="dissolve")

# 66 — 2023년 서한 'no possibility of eye-popping performance'
put(66, [
    bg(111, a=0.3),
    tankfill(0, 380, 520, 300, 360, level=(0.95, 0.95), fin=0.3),
    label(0.3, "너무 커진 통", 380, 830, size=44, color=GRAYT),
    doc(0.3, "bf_doc_eye", 1180, 420, 1150, hl={"e": "eye"}, rot=-0.01, pool=[0.5, 0.5], poolR=1.1),
    word("eye", "눈이 튀어나올 성과는 불가능", 1180, 680, size=64, color=GOLDT),
    src(0, "버크셔 해서웨이 2023년 주주 서한 · 문장을 다시 조판"),
], {"cue": {"eye": "눈이"}}, trans="dissolve")

# 67 — 에이블 2025년도 서한 'math of compounding works against us' (왼쪽 위) + 오른쪽 3D 동전 탑 두 개 (2025년 버크셔 10.9% · S&P 500 17.9%)
put(67, [
    bg(113, a=0.3),
    doc(0.3, "bf_doc_math", 760, 300, 1050, hl={"m": "m"}, rot=0.008, pool=[0.5, 0.5], poolR=1.1),
    plate(0.3, "버크셔 vs S&P 500", 1540, 300, sub="2025년 · 한 해 수익률", size=46, depth=0),
    stacks("y", 1540, 600, 420, 250, [(10.9, "버크셔", "10.9%", "y", "gold"), (17.9, "S&P 500", "17.9%", None, "ink")],
           grow=1.0, stagger=0.4, ls=34, vs=40, depth=0),
    src(0, "그레그 에이블 · 버크셔 해서웨이 2025년도 주주 서한 · 문장을 다시 조판"),
], {"cue": {"m": "복리의", "y": "그해"}}, trans="dissolve")

# 68 — 우주정거장에서 본 한반도의 밤 (NASA) · 왼쪽에 분필 막대 '20조 원+ (보도)'
put(68, [
    cine(0, 960, 440, 1920, 880, img="bf_korea_night", zoom=(1.15, 1.25), fx=0.62, fy=0.7, feather=0.12, fin=0.6),
    I("shade", 0, side="left", a=0.65, span=0.45, **{"in": "none"}),
    label(0.3, "우주정거장에서 본 한반도의 밤 (2014)", 1480, 130, size=36, color=LIGHT, depth=0, plate=PL),
    ch("etf", [[(380, 760), (380, 430), (560, 430), (560, 760)]], draw=0.8, color=GOLD, width=5, fill=[[0, "rgba(232,199,90,0.28)"]], depth=0),
    slam("etf", "20조 원+", 470, 255, size=96, depth=0),
    label("etf", "국내 최대 S&P 500 ETF 순자산", 470, 810, size=36, color=LIGHT, depth=0, plate=PL),
    label("rep", "2026.7.1 · 보도 기준", 470, 380, size=36, color=LIGHT, depth=0, plate=PL),
    src(0, "Image: NASA (iss038e038300) · 순자산: 머니투데이(2026.7.2)"),
], {"cue": {"etf": "20조", "rep": "보도에"}}, trans="dissolve")

# 69 — 오른쪽 버핏(2011년 백악관 사진, 따뜻한 흑백이 천천히 다가감) · 왼쪽 분필 모래시계에 금빛이 떨어짐 · '시간은 언제나 이긴다'
put(69, [
    bg(115, a=0.3),
    cine(0, 1380, 430, 1000, 860, img="bf_wb_a", zoom=(1.7, 1.95), fx=0.03, fy=0.2, feather=0.25, fin=0.8, kb=12,
         grade="grayscale(0.85) sepia(0.3) brightness(0.8) contrast(1.1)"),
    ch(0, [[(300, 200), (580, 200)], [(300, 740), (580, 740)], [(320, 200), (320, 280), (440, 470), (320, 660), (320, 740)],
           [(560, 200), (560, 280), (440, 470), (560, 660), (560, 740)]], draw=1.4, color=LIGHT, width=4),
    tankfill(0.6, 440, 640, 200, 200, level=(0.1, 0.55), lt=(0.6, 6), srcs=[(0, -150, 0.6)], rate=12, kind="bf_tank"),   # 모래시계 아랫칸이 통
    label(0.3, "2026.9.18 · 명예회장이 되던 날 · 96세", 960, 90, size=42, color=LIGHT, depth=0),
    label("ft", "“Father Time always wins.”", 1380, 668, size=46, color=LIGHT, depth=0, plate=PL),
    word("ft", "시간은 언제나 이긴다", 1380, 785, size=70, color=GOLDT, depth=0, plate=PL),
    src(0, "Official White House Photo by Pete Souza (2011) · 버크셔 해서웨이 보도자료 (2026.9.18)"),
], {"cue": {"ft": "시간은"}}, trans="dissolve")

# 70 — (Q6) 뒤러 〈멜랑콜리아 I〉(1514) 윗부분: 저울('어떤 종목') · 모래시계('어떤 돈으로 · 얼마나 오래') — 판정하지 않음
put(70, [
    bg(117, a=0.3),
    etch(0, "bf_eng_time_02", 1000, 450, 820, crop=(0.35, 0.03, 0.6, 0.37), zoom=(1.0, 1.04), fin=1.2),
    label(0.4, "어떤 종목", 400, 330, size=54, color=LIGHT, depth=0),
    ch("pick", [circle(844, 441, 112, ry=192, a0=-150, a1=215)], draw=0.7, color=LIGHT, width=5, xov=True),
    ch("pick", [[(530, 360), (720, 410)]], draw=0.4, color=LIGHT, width=4, xov=True),
    label("money", "어떤 돈으로", 1610, 300, size=54, color=GOLDT, depth=0),
    label("money", "얼마나 오래", 1610, 385, size=54, color=GOLDT, depth=0, dt=0.4),
    ch("money", [circle(1037, 362, 80, ry=175, a0=-150, a1=215)], draw=0.7, color=GOLD, width=6, xov=True),
    ch("money", [[(1450, 345), (1130, 355)]], draw=0.4, color=GOLD, width=4, xov=True, dt=0.3),
    label("q", "?", 1610, 640, size=150, color=GOLDT, depth=0),
    src(0, "그림: 알브레히트 뒤러 〈멜랑콜리아 I〉 1514 윗부분 — 저울과 모래시계 (메트로폴리탄 미술관, CC0)"),
], {"cue": {"pick": "어떤", "money": "돈으로", "q": "버티느냐였을까요"}}, trans="dissolve")

# 71 — 첫 장면 회수: 분필 자동차에서 금빛이 통으로 · '238조 원'
TK = (1000, 500, 440, 380)
put(71, [
    space(0, seed=5, drift=2, a=0.45, n=220, fin=0.05),
    ch(0, car(400, 330, 300), draw=1.0),
    flow(0.6, 560, 320, 860, 320, n=30, speed=0.45, bend=-0.15),
    tankfill(0, *TK, level=(0.8, 0.86), lt=(0, 10), srcs=[(-170, -520, 0), (20, -560, 0.3), (190, -520, 0.6)], fin=0.05),
    label(0.3, "오마하", 1000, 795, size=44, color=GRAYT),
    slam("won", "238조 원", 1530, 330, size=108),
    label("won", "아직 마르지 않은 남의 돈", 1530, 435, size=38, color=LIGHT),
], {"cue": {"won": "238조"}}, trans="dissolve")
