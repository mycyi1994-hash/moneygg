"""버핏 편 화면 b — 3장 '마르지 않는 통' (비트 25~37): 자동차 보험 한 건 → 시간 띠 → 정의 → 물탱크 → 인수 이익 → 투자 → 가이코 → 제인 → 플로트 막대."""
from ._bf_kit import (TAP, GOLD, GOLDT, GRAYT, IVORY, LIGHT, PL, RED, REDT, arrow, bars, box, car, ch, chi, circle, clip, coin, cross, curve, doc,
                      etch, house, person, plate, rect, slam, stacks, tank, tankfill, train, umbrella, underline)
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


def insurer(x, y, s=1.0):
    """분필 보험 회사 건물 (지붕 + 창 3×2)."""
    w, h = 300 * s, 260 * s
    return [rect(x - w / 2, y - h / 2, w, h), [(x - w / 2 - 24 * s, y - h / 2 + 6), (x, y - h / 2 - 90 * s), (x + w / 2 + 24 * s, y - h / 2 + 6)]] + \
        [rect(x - w / 2 + 30 * s + c * 90 * s, y - h / 2 + 40 * s + r * 90 * s, 60 * s, 50 * s) for r in range(2) for c in range(3)]


TL = (300, 1640, 470)                 # 시간 띠: 왼쪽 x, 오른쪽 x, y


def timeline(t=0, draw=1.2):
    x0, x1, y = TL
    return ch(t, [[(x0, y), (x1, y)], [(x0, y - 18), (x0, y + 18)], [(960, y - 18), (960, y + 18)], [(x1, y - 18), (x1, y + 18)]], draw=draw, color=LIGHT)


# 25 — 장 표지 → 왼쪽 분필 자동차 · 오른쪽 보험 회사 · 금빛 '100만 원'이 흘러감
put(25, [
    bg(51),
    *chap(3, "마르지 않는 통"),
    cine(0, 960, 440, 1920, 880, clip="bf_traffic", zoom=(1.0, 1.06), feather=0.12, fin=0.8,
         grade="saturate(0.5) brightness(0.42) contrast(1.1)"),
    label(0.2, "1960년대 미국 고속도로 (기록 영화)", 1480, 830, size=30, color=GRAYT, depth=0),
    ch(0.1, car(430, 560, 360), draw=1.3),
    label(0.5, "운전자 한 명", 430, 700, size=44, color=LIGHT),
    ch(0.3, insurer(1460, 520), draw=1.4, color=LIGHT, width=3.6),
    label(0.7, "보험 회사", 1460, 720, size=44, color=LIGHT),
    flow("pay", 620, 520, 1290, 480, n=26, speed=0.42, bend=-0.1),
    slam("pay", "100만 원", 960, 300, size=120),
    label("pay", "1년 치 보험료 (예시)", 960, 395, size=40, color=GRAYT),
], {"cue": {"pay": "100만"}}, trans="black")

# 26 — 시간 띠: 오늘(돈이 들어옴) ─ 몇 달 뒤(사고?) ─ 더 뒤(보험금) · 1976년 가이코 손해 사정 사진
put(26, [
    bg(53),
    timeline(0),
    ch(0.05, coin(300, 380, 46), draw=0.5, color=GOLD),
    label(0.2, "오늘 · 보험료", 300, 560, size=44, color=GOLDT),
    cine(0, 960, 300, 560, 340, clip="bf_wreck", rate=0.7, zoom=(1.0, 1.05), feather=0.2, fin=0.3),
    label("acc", "몇 달 뒤 · 사고?", 960, 560, size=44, color=LIGHT),
    label("none", "안 날 수도", 960, 630, size=38, color=GRAYT),
    cine("late", 1500, 260, 480, 320, ink="sepia", img="bf_geico76", zoom=(1.0, 1.06), feather=0.18, fin=0.6, grade="grayscale(1) sepia(0.2) brightness(0.8) contrast(1.1)"),
    label("late", "더 뒤 · 보험금", 1560, 560, size=44, color=LIGHT),
    src("late", "Photo: Marion S. Trikosko, U.S. News & World Report, Library of Congress"),
    label("acc", "기록 영화 'Anatomy of an Accident' (1960년대 초)", 960, 100, size=28, color=GRAYT),
], {"cue": {"acc": "사고는", "none": "아예", "late": "보험금이"}}, trans="dissolve")

# 27 — 왼쪽 옛 금고 상표 판화(1903, 독수리가 금고를 움켜쥠) · 오른쪽 '100만 원' → '맡아 둔 돈'
put(27, [
    bg(53, a=0.3),
    etch(0, "bf_eng_safe_01", 560, 430, 640, zoom=(1.0, 1.07), fin=1.0, depth=0.7),
    slam(0.3, "100만 원", 1350, 230, size=120, depth=0),
    word("keep", "맡아 둔 돈", 1350, 420, size=96, color=GOLDT, depth=0),
    label("own", "언젠가는 돌려줄 돈", 1350, 560, size=46, color=LIGHT, depth=0),
    label("now", "하지만 지금은 회사 손에", 1350, 640, size=46, color=GOLDT, depth=0),
    src(0, "그림: 홀스 세이프 컴퍼니 상표 등록 그림 (1903, 미국 의회도서관)"),
], {"cue": {"keep": "보험", "own": "언젠가는", "now": "지금은"}}, trans="cut")

# 28 — 다시 조판한 1995년 서한 'float is money we hold but don't own'
put(28, [
    bg(55, a=0.3),
    doc(0, "bf_doc_float", 960, 400, 1500, hl={"f": "hold", "pre": 2.6}, rot=-0.01, pool=[0.45, 0.5], poolR=1.0),
    label(0.3, "1995년 주주 서한", 960, 110, size=48, color=LIGHT),
    word("hold", "갖고 있지만, 우리 것은 아닌 돈", 960, 760, size=72, color=GOLDT),
    src(0, "버크셔 해서웨이 1995년 주주 서한 · 문장을 다시 조판"),
], {"cue": {"hold": "갖고"}}, trans="dissolve")

TB = (960, 520, 520, 420)             # 3장의 큰 통

# 29 — 큰 통: 위 수백만 명에게서 동전이 쏟아져 들어오고, 아래 꼭지로 보험금이 조금씩 나감
put(29, [
    bg(57),
    tankfill(0, *TB, level=(0.45, 0.6), lt=(0, 8), srcs=[(-500, -400, "in"), (-200, -420, "in"), (100, -420, "in"), (420, -400, "in")], rate=22,
             tap=(*TAP(*TB[2:]), "out"), fin=0.3),
    *[ch(0.3 + i * 0.08, person(260 + i * 200, 110, 0.55), draw=0.5, color=GRAYT) for i in range(8)],
    label("many", "수백만 명", 1700, 230, size=46, color=LIGHT),
    label("in", "새 보험료", 1440, 330, size=44, color=GOLDT),
    label("out", "보험금", 1280, 820, size=44, color=LIGHT),
    cine("out", 1570, 560, 480, 320, clip="bf_flood1", zoom=(1.0, 1.06), feather=0.2, fin=0.6),
    label("out", "1955 · 북동부 홍수 (뉴스릴)", 1570, 750, size=30, color=GRAYT),
], {"cue": {"many": "수백만", "in": "새", "out": "빠져나가는"}}, trans="dissolve")

# 30 — 같은 통 · 수위가 오름 · 오른쪽 '플로트'
put(30, [
    bg(57),
    tankfill(0, *TB, level=(0.55, 0.88), lt=("up", "up"), srcs=[[-200, -420, 0], [100, -420, 0]], tap=[*TAP(*TB[2:]), 0], fin=0.05),
    label("dry", "좀처럼 마르지 않음", 400, 320, size=46, color=LIGHT),
    ch("up", arrow(1300, 640, 1300, 380), draw=0.8, color=GOLD),
    label("up", "수위 ↑", 1430, 520, size=46, color=GOLDT),
    word("fl", "플로트", 1560, 250, size=120, color=GOLDT),
], {"cue": {"dry": "마르지", "up": "수위는", "fl": "플로트입니다"}}, trans="cut")

# 31 — 3D 동전 탑 두 개: 받은 보험료(금) > 나간 보험금 + 비용(먹색) → 차이에 금빛 괄호 '남는 돈 = 인수 이익'
# 탑 꼭대기 (stacks 계산과 같게: r 70 · 두께 14 · 기울기 0.32 → 31닢 / 25닢): 금 탑 y≈194, 먹 탑 y≈274
put(31, [
    bg(59, a=0.35),
    stacks(0, 760, 420, 760, 460, [(100, "받은 보험료", "", 0.25, "gold"), (80, "나간 보험금 + 비용", "", "cost", "ink")], grow=1.6, ls=42),
    ch("gain", [[(640, 194), (1080, 194)], [(1080, 194), (1100, 194), (1100, 274), (1080, 274)]], draw=0.7, color=GOLD, width=4),
    word("gain", "남는 돈", 1450, 330, size=96, color=GOLDT, depth=0),
    label("gain", "= 인수 이익", 1450, 470, size=60, color=GOLDT, depth=0, dt=0.3),
    label(0.3, "보험 회사의 장부", 1450, 160, size=44, color=GRAYT, depth=0),
], {"cue": {"cost": "나간", "gain": "이익을"}}, trans="dissolve")

# 32 — 은행: 이자를 냄(붉은 화살) vs 플로트: 오히려 돈이 들어옴(금빛) · 아래 2019년 서한 'get paid for holding it'
put(32, [
    bg(61, a=0.35),
    chi(0, "bank", 420, 250, s=1.1, draw=1.0),
    label(0.3, "은행 대출", 420, 120, size=44, color=LIGHT),
    ch(0.6, arrow(560, 260, 820, 260), draw=0.6, color=RED),
    label(0.8, "이자를 냄", 690, 330, size=40, color=REDT),
    ch("rev", insurer(1250, 270, 0.6), draw=1.0, color=LIGHT),
    label("rev", "플로트", 1250, 120, size=46, color=GOLDT),
    ch("rev", arrow(1640, 260, 1420, 260), draw=0.6, color=GOLD, dt=0.5),
    label("rev", "오히려 돈이 들어옴", 1560, 340, size=40, color=GOLDT),
    doc(0.3, "bf_doc_paid", 960, 640, 1300, hl={"free": "free", "paid": "free"}, rot=0.008, pool=[0.5, 0.5], poolR=1.1),
    src("paid", "버크셔 해서웨이 2019년 주주 서한 · 문장을 다시 조판"),
], {"cue": {"rev": "플로트는", "paid": "버핏의", "free": "돈을"}}, trans="dissolve")

# 33 — 통에서 관이 뻗어 옛 판화 두 장으로: 주식(1837 런던 왕립거래소) · 회사(1880 미국 기관차) / '투자 수익 → 버크셔 몫'
put(33, [
    bg(63, a=0.3),
    tankfill(0, 420, 520, 360, 320, level=(0.8, 0.8), fin=0.3),
    etch(0.2, "bf_eng_exchange_01", 1440, 255, 520, zoom=(1.0, 1.05), fin=0.9, depth=0.8),
    etch(0.5, "bf_eng_train_01", 1440, 640, 520, zoom=(1.0, 1.05), fin=0.9, depth=0.8),
    ch(0.4, [[(640, 470), (900, 470), (900, 255), (1160, 255)], [(900, 470), (900, 640), (1160, 640)]], draw=1.2, color=GRAYT, width=3),
    flow(0.9, 640, 470, 1160, 255, n=18, speed=0.5, bend=0.0),
    flow(0.9, 640, 470, 1160, 640, n=18, speed=0.5, bend=0.0),
    label("stk", "주식", 1440, 405, size=46, color=LIGHT),
    label("stk", "회사", 1440, 785, size=46, color=LIGHT, dt=0.4),
    label("own", "투자 수익 → 버크셔 몫", 470, 230, size=44, color=GOLDT),
    label("pay", "보험금은 때가 오면", 420, 790, size=42, color=LIGHT),
    src(0, "그림: 런던 왕립거래소 (1837) · 미국 기관차 (1880) 판화"),
], {"cue": {"stk": "주식을", "own": "투자", "pay": "보험금은"}}, trans="dissolve")

# 34 — 1959년 가이코 신문 광고(〈이브닝 스타〉) · 오른쪽 '$2.3B' · 95세 데이비드슨의 농담
put(34, [
    bg(65, a=0.3),
    clip(0, "bf_news_19590914_geico_ad_logo", 540, 130, 700, rot=0.0),
    clip(0.1, "bf_news_19590914_geico_ad_headline", 540, 430, 700, rot=-0.012),
    plate(0.3, "GEICO", 1370, 175, sub="Government Employees Insurance Co.", size=50, depth=0),
    slam("buy", "$2.3B", 1370, 318, size=94, depth=0),
    label("buy", "1995 · 나머지 절반", 1370, 432, size=38, color=GRAYT, depth=0),
    ch("dv", rect(940, 462, 860, 356), draw=1.0, color=GRAYT, depth=0),
    label("dv", "1996 · 95세 데이비드슨의 축하 영상", 1370, 530, size=36, color=GRAYT, depth=0),
    label("dv", "“Next time, Warren,", 1370, 602, size=36, color=LIGHT, depth=0, dt=0.5),
    label("dv", "please make an appointment.”", 1370, 680, size=36, color=LIGHT, depth=0, dt=0.8),
    label("nt", "다음엔 약속을 잡고 오게", 1370, 768, size=44, color=GOLDT, depth=0),
    src(0, "가이코 광고 〈이브닝 스타〉 1959.9.14 (Chronicling America) · 버크셔 해서웨이 1995·2010년 주주 서한"),
], {"cue": {"buy": "23억", "dv": "95세의", "nt": "다음엔"}}, trans="dissolve")

# 35 — 왼쪽 옛 회계 사무실 판화(1855) · 오른쪽 면접 문답 → 이름표 '아지트 제인'
put(35, [
    bg(67, a=0.3),
    etch(0, "bf_eng_office_01", 600, 420, 860, zoom=(1.0, 1.07), fin=1.1, depth=0.7),
    label(0.3, "1986 · 어느 토요일 아침", 1450, 140, size=42, color=GRAYT, depth=0),
    label("ask", "“보험 경력은?”", 1450, 250, size=50, color=LIGHT, depth=0),
    label("no", "“None.” — 없음", 1450, 335, size=50, color=LIGHT, depth=0),
    label("pf", "“Nobody's perfect.”", 1450, 440, size=58, color=GOLDT, depth=0),
    plate("pf", "아지트 제인", 1450, 595, sub="1986년 합류", size=52, depth=0),
    label("big", "세계에서 손꼽히는 보험으로", 1450, 760, size=44, color=GOLDT, depth=0),
    src(0, "그림: 〈The counting room〉 하퍼 앤드 브라더스 (1855, 미국 의회도서관) · 버크셔 해서웨이 주주 서한"),
], {"cue": {"ask": "보험", "no": "없다고", "pf": "완벽한", "big": "세계에서"}}, trans="dissolve")

# 36 — 3D 동전 탑 (같은 눈금): 플로트 1970·1980·1990·2000·2010·2025 (옛 FV 표 = 2019년 서한 표·2025 연차) · 뒤에 옅은 지폐 견본 판화(1828)
put(36, [
    bg(69, a=0.35),
    etch(0, "bf_eng_banknote_01", 960, 380, 1700, zoom=(1.0, 1.04), fin=0.8, depth=0.6, alpha=0.2, media=False),
    label(0.2, "버크셔 보험 플로트 (같은 눈금)", 960, 95, size=44, color=GRAYT),
    stacks(0, 960, 430, 1320, 560, [(0.39, "1970", "$3,900만", 0.3, "gold"), (2.37, "1980", "$2.4억", 1.1, "gold"), (16.32, "1990", "$16억", 1.9, "gold"),
                                   (278.71, "2000", "$279억", "2000년", "gold"), (658.32, "2010", "$658억", 4.0, "gold"),
                                   (1760, "2025", "$1,760억", "2025년", "gold")], grow=1.0, ls=42, vs=44),
    src(0, "버크셔 해서웨이 2019년 주주 서한 표 · 2025년 연차보고서 · 뒤 그림: 지폐 판화 견본 (1828년께, 메트로폴리탄 미술관)"),
], {"cue": {"2000년": "2000년", "2025년": "2025년"}}, trans="dissolve")

# 37 — 큰 통 바닥에 가는 금이 감 (Q4)
put(37, [
    bg(57),
    tankfill(0, *TB, level=(0.88, 0.88), srcs=[[100, -420, 0]], crack=(-200, 150, "trap"), fin=0.05),
    const("trap", 1560, 330, [(x, y) for x, y in qmark(0.8)], draw=1.4),
    label("trap", "함정?", 1560, 560, size=56, color=REDT),
], {"cue": {"trap": "함정도"}}, trans="dissolve")
