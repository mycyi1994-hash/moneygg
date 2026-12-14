"""버핏 편 화면 a — 콜드 오픈 · 1장 '버핏 없는 버크셔' · 2장 '토요일의 관리인' (비트 0~24).
손그림 판: 분필 선이 손으로 그려지고(ch), 실제 사진·옛 영상(cine)과 다시 조판한 편지(doc)를 섞음. 좌표 = 패널 1920×880.
"""
from ._bf_kit import (GOLD, GOLDT, GRAYT, IVORY, LIGHT, PL, RED, REDT, arrow, box, car, ch, chi, circle, clip, clock, coin, cross, curve, doc,
                      etch, house, mill, person, plate, rect, slam, stacks, tank, tankfill, train, umbrella, underline)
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


TK = (1000, 500, 440, 380)          # 콜드 오픈의 플로트 통 (가운데)

# ============================================================ 콜드 오픈
# 0 — 0초부터 분필 통이 그려지며 금빛 동전이 쏟아져 차오름 · 왼쪽 '238조 원' 쾅 · 오른쪽 버핏 실사가 어둠에 녹음
put(0, [
    bg(5),
    I("mint_coins3d", 0, x=1005, y=480, w=560, h=700, n=380, r=2.3, zoom=1.1, grow=[0.1, 6.5], full=0.3, rain=[[0.2, 7.5, 4]], seed=5, **{"in": "none"}),
    slam(0.05, "238조 원", 420, 330, size=136),
    label(0.5, "약 · 2026년 9월 말 · $178.5B", 420, 440, size=36, color=GRAYT),
    cine("bf", 1600, 470, 560, 740, img="bf_wb_a", zoom=(1.75, 1.85), fx=0.02, fy=0.18, feather=0.28, fin=0.8,
         grade="grayscale(0.6) sepia(0.25) brightness(0.9) contrast(1.1)"),
    label("bf", "워런 버핏 · 버크셔 해서웨이", 1560, 800, size=38, color=LIGHT, depth=0),
    label("nam", "남의 돈", 420, 560, size=60, color=REDT),
], {"cue": {"bf": "워런", "nam": "남의"}}, trans="cut")

# 1 — 같은 통 · 왼쪽에 분필 자동차 → 집이 그려지고 각자에서 금빛 흐름이 통으로 · 아래 사람들 · 오른쪽 낱말 '플로트'
put(1, [
    bg(5),
    I("mint_coins3d", 0, x=1005, y=480, w=560, h=700, n=380, r=2.3, zoom=1.1, grow=[0, 0.1], full=1.0, rain=[[0, 8, 4]], seed=5, **{"in": "none"}),
    ch("car", car(400, 270, 300), draw=1.2),
    ch("home", house(400, 560, 220, 170), draw=1.2),
    flow("car", 560, 260, 870, 300, n=30, speed=0.45, bend=-0.15, dt=0.8),
    flow("home", 540, 540, 880, 330, n=30, speed=0.45, bend=0.12, dt=0.8),
    ch("ppl", person(300, 790, 0.7) + person(400, 790, 0.7) + person(500, 790, 0.7), draw=1.0, color=GRAYT),
    word("fl", "플로트", 1560, 420, size=120, color=GOLDT),
    label("fl", "float", 1560, 530, size=44, color=GRAYT),
], {"cue": {"car": "자동차", "home": "집", "ppl": "수많은", "fl": "플로트라고"}}, trans="cut")

# 2 — 작은 통(1967) → 큰 통(2026) · 가운데 '×9,200' 쾅
put(2, [
    bg(7),
    I("mint_coins3d", 0, x=380, y=600, w=300, h=300, n=14, r=0.9, zoom=0.9, grow=[0, 0.1], full=1.0, seed=11, spin=0.08, **{"in": "none"}),
    label(0.3, "1967 · $19.4M", 380, 760, size=44, color=LIGHT),
    I("mint_coins3d", "now", x=1300, y=470, w=700, h=700, n=420, r=2.4, zoom=1.1, grow=[0, 4.5], full=0.02, rain=[[0, 6, 4]], seed=17, **{"in": "none"}),
    label("now", "2026.9 · $178.5B", 1300, 805, size=44, color=GOLDT),
    ch(0.9, arrow(560, 600, 930, 470, bend=-0.12), draw=0.9, color=GRAYT),
    slam("x", "×9,200", 700, 280, size=130),
], {"cue": {"now": "올해", "x": "9,200배입니다"}}, trans="dissolve")

# 3 — 옛 방직 공장 영상(분필 윤곽이 덧그려짐) → 오른쪽 '1조 달러+'
put(3, [
    bg(9, a=0.3),
    cine(0, 640, 440, 1150, 760, ink="sepia", img="bf_adams1911", zoom=(1.08, 1.16), fx=0.5, fy=0.55, feather=0.25, fin=0.4,
         grade="sepia(0.35) brightness(0.78) contrast(1.1)"),
    label(0.3, "버크셔 코튼 밀스 (매사추세츠 애덤스, 1911년 사진)", 640, 790, size=32, color=GRAYT),
    label(0.5, "버크셔 해서웨이의 전신 가운데 하나", 640, 840, size=28, color=GRAYT),
    ch("cap", arrow(1150, 440, 1265, 440), draw=0.6, color=GOLD),
    slam("cap", "1조 달러+", 1540, 400, size=104),
    label("cap", "시가총액 · 2024.8 첫 돌파", 1540, 500, size=34, color=GRAYT),
    label("cap", "(장중, 보도 기준)", 1540, 566, size=30, color=GRAYT),
], {"cue": {"cap": "시가총액"}}, trans="dissolve")

# 4 — 통 위 금빛 물음표 별자리 (Q1)
put(4, [
    bg(5),
    tankfill(0, *TK, level=(0.8, 0.8), srcs=[(20, -560, 0)], fin=0.05),
    const(0.4, 1000, 220, [(x, y) for x, y in qmark(0.9)], draw=1.8),
    label(1.2, "공짜로?", 1500, 300, size=64, color=GOLDT),
], trans="dissolve")

# ============================================================ 1장 지금
# 5 — 장 표지 → 오마하 실사 + 분필: '버핏 94세' → 화살표 → '에이블'
put(5, [
    bg(11),
    *chap(1, "버핏 없는 버크셔"),
    cine(0, 960, 440, 1920, 880, img="bf_omaha", zoom=(1.0, 1.08), feather=0.12, fin=0.8),
    I("shade", 0, side="bottom", a=0.55, span=0.5, **{"in": "none"}),
    label(0.3, "2025.5.3 · 오마하 · 버크셔 주주총회", 960, 130, size=48, color=LIGHT, plate=PL, depth=0),
    I("mint_plate", "ceo", s="워런 버핏", sub="94세 · 회장", x=640, y=630, size=54, **{"in": "none"}),
    ch("ceo", arrow(860, 630, 1060, 630), draw=0.6, color=GOLD, dt=0.4),
    I("mint_plate", "ab", s="그레그 에이블", sub="다음 CEO", x=1400, y=630, size=54, **{"in": "none"}),
    src(0, "Photo: Carol M. Highsmith, Library of Congress"),
], {"cue": {"ceo": "94세의", "ab": "그레그"}}, trans="black")

# 6 — 다시 조판한 추수감사절 메시지 'going quiet' 형광펜
put(6, [
    bg(13, a=0.3),
    doc(0, "bf_doc_quiet", 960, 430, 1380, hl={"q": "quiet"}, rot=-0.012, pool=[0.4, 0.5], poolR=1.0),
    label(0.4, "2025.11.10 · 버핏의 추수감사절 메시지", 960, 120, size=48, color=LIGHT),
    label("quiet", "조용히 지내겠다", 1480, 760, size=56, color=GOLDT),
    src(0, "버크셔 해서웨이 보도자료 (2025.11.10) · 문장을 다시 조판"),
], {"cue": {"quiet": "조용히"}}, trans="dissolve")

# 7 — 왼쪽 버핏 실사(2010년 백악관 사진) · 오른쪽 분필 조직도: 명예회장 버핏 · 회장 하워드 · CEO 에이블
put(7, [
    bg(15, a=0.3),
    cine(0, 470, 440, 760, 860, img="bf_wb_b", zoom=(1.7, 1.78), fx=0.42, fy=0.2, feather=0.25, fin=0.6,
         grade="grayscale(0.6) sepia(0.25) brightness(0.88) contrast(1.1)"),
    label(0.3, "워런 버핏 (2010년 사진)", 470, 820, size=34, color=GRAYT),
    label(0.2, "2026.9.18", 1300, 110, size=56, color=GRAYT),
    I("mint_plate", 0.2, s="워런 버핏", sub="96세 · 명예회장", sub_t="eme", x=1300, y=280, size=60, **{"in": "none"}),
    ch("how", [[(1225, 392), (1115, 572)]], draw=0.5, color=GRAYT, dt=0.3),
    I("mint_plate", "how", s="하워드 버핏", sub="회장", x=1060, y=660, size=50, **{"in": "none"}),
    ch(0.8, [[(1375, 392), (1495, 572)]], draw=0.5, color=GRAYT),
    I("mint_plate", 0.6, s="그레그 에이블", sub="CEO", x=1550, y=660, size=50, **{"in": "none"}),
    src(0, "Official White House Photo by Pete Souza · 버크셔 해서웨이 보도자료 (2026.9.18)"),
], {"cue": {"eme": "명예회장이", "how": "하워드"}}, trans="dissolve")

# 8 — 다시 조판한 에이블의 첫 서한 'Insurance is our core' → 분필 우산이 그 위에
put(8, [
    bg(17, a=0.3),
    doc(0, "bf_doc_core", 860, 470, 1150, hl={"core": "core"}, rot=0.01, pool=[0.45, 0.6], poolR=1.0),
    label(0.4, "그레그 에이블 · 2025년도 주주 서한 (2026.2.28)", 960, 110, size=46, color=LIGHT),
    ch("core", umbrella(1650, 330, 150), draw=1.4, color=GOLD),
    label("core", "보험이 중심", 1650, 605, size=54, color=GOLDT),
    src(0, "버크셔 해서웨이 2025년도 주주 서한 · 문장을 다시 조판"),
], {"cue": {"core": "보험이"}}, trans="dissolve")

# 9 — 왼쪽 옛 주식 증서 견본(1850년대) · 오른쪽 옛 화재 보험 회사 광고(1866) — '보험이'에 금빛 동그라미 · 끝에 '1951 · 뉴욕 → 워싱턴 · 기차표' 리본
put(9, [
    bg(19, a=0.3),
    clip(0, "bf_sec_loudon_park_stock_certificate_specimen", 560, 430, 740, rot=-0.02),   # 인쇄소 견본 (사기 회사 증서는 쓰지 않음)
    label(0.4, "주식", 560, 778, size=54, color=LIGHT),
    clip(0.3, "bf_sec_firemens_insurance_co_ny_1866", 1390, 430, 430, rot=0.015),
    ch("bo", [circle(1390, 435, 280, ry=318, a0=-120, a1=250)], draw=0.9, color=GOLD, width=6, xov=True),
    label("bo", "보험", 1390, 812, size=54, color=GOLDT),
    label("bo", "?", 1012, 450, size=96, color=GOLDT),
    I("mint_ribbon", "tk", s="1951 · 뉴욕 → 워싱턴 · 기차표 한 장", x=820, y=88, size=40, **{"in": "none"}),
    src(0, "옛 주식 증서 견본(1850년대) · 화재 보험 회사 광고(1866) — 미국 의회도서관"),
], {"cue": {"bo": "보험이", "tk": "기차표에서"}}, trans="dissolve")

# ============================================================ 2장 기원
# 10 — 장 표지 → 분필 동부 해안: 뉴욕 · 워싱턴 점선 + 분필 기차가 그려짐 (옛 기차 영상)
put(10, [
    bg(21),
    *chap(2, "토요일의 관리인"),
    ch(0.1, [[(1180, 200), (1150, 260), (1170, 330), (1120, 400), (1090, 470), (1060, 560), (1010, 640), (960, 700)]], draw=1.4, color=GRAYT, width=3),
    ch(0.2, circle(1200, 210, 14, a0=0, a1=360) + circle(950, 710, 14, a0=0, a1=360), draw=0.6, color=GOLD),
    label(0.4, "뉴욕", 1330, 210, size=48, color=LIGHT),
    label(0.6, "워싱턴", 1112, 700, size=48, color=GOLDT),
    flow(0.6, 1190, 230, 960, 690, n=26, speed=0.35, bend=0.08),
    label(0.2, "1951.1 · 토요일", 960, 90, size=54, color=LIGHT, depth=0),
    cine(0, 560, 470, 860, 560, clip="bf_train", rate=0.65, zoom=(1.0, 1.05), feather=0.22, fin=0.6, grade="grayscale(1) brightness(0.8) contrast(1.1)"),
    label(0.3, "1940년대 열차 (기록 영화)", 560, 780, size=30, color=GRAYT),
    ch("tr", train(1330, 805, 240), draw=1.4, color=GOLD, width=3.4),
    plate("gr", "워런 버핏", 1530, 560, sub="20세 · 그레이엄의 제자", size=50),
], {"cue": {"gr": "벤저민", "tr": "기차를"}}, trans="black")

# 11 — 왼쪽 워싱턴 옛 사진 + 그레이엄 이름표 · 오른쪽 1951년 2월 가이코 주주총회 공고(〈이브닝 스타〉): 이사 명단의 'BENJAMIN GRAHAM' · 회사 이름 형광펜
put(11, [
    bg(23, a=0.3),
    cine(0, 680, 430, 1060, 760, ink="sepia", img="bf_dc1942", zoom=(1.12, 1.18), fx=0.5, fy=0.45, feather=0.22, fin=0.6, grade="sepia(0.2) brightness(0.8) contrast(1.1)"),
    label(0.3, "워싱턴의 연방 공무원들 (1942년 사진)", 680, 800, size=30, color=GRAYT),
    clip(0.2, "bf_news_19510214_geico_stockholders_notice", 1555, 425, 420, rot=0.012,
         hl=[[0.635, 0.733, 0.865, 0.752, "gr"], [0.105, 0.754, 0.275, 0.772, "gr"], [0.38, 0.041, 0.86, 0.058, "gk"], [0.11, 0.06, 0.86, 0.077, "gk"]]),
    plate("gr", "벤저민 그레이엄", 680, 250, sub="가이코 회장 · 버핏의 스승", size=52),
    I("mint_ribbon", "gk", s="GEICO · 공무원 보험 회사", x=680, y=560, size=42, **{"in": "none"}),
    src(0, "Photo: John Ferrell, FSA/OWI, Library of Congress · 〈Evening Star〉 1951.2.14 가이코 주주총회 공고 (Chronicling America)"),
], {"cue": {"gr": "그레이엄이", "gk": "가이코가"}}, trans="dissolve")

# 12 — 왼쪽 펜 건물(문 닫힘 · 6층 창 하나만 불) + 관리인 · 오른쪽 옛 판화 속 홀로 앉은 사무원(1855) — '한'에 금빛 동그라미
put(12, [
    bg(25),
    ch(0, [rect(300, 120, 480, 660)] + [rect(340 + c * 110, 160 + r * 95, 70, 55) for r in range(6) for c in range(4)], draw=0.8, color=LIGHT, width=3.4),
    ch(0.4, [rect(485, 690, 110, 90)], draw=0.5, color=LIGHT),
    label("cl", "닫힘", 690, 745, size=44, color=REDT),
    ch("six", [rect(560, 160, 70, 55)], draw=0.4, color=GOLD, glow="six", glowX=595, glowY=187, glowR=110),
    label("six", "6층", 880, 190, size=50, color=GOLDT),
    ch("jan", person(930, 650, 0.85), draw=1.0, color=IVORY),
    label("jan", "관리인", 930, 760, size=44, color=LIGHT),
    etch(0, "bf_eng_office_02", 1460, 405, 400, crop=[0.42, 0.3, 0.2, 0.52], zoom=(1.0, 1.05), fin=0.6, depth=0.8),
    ch("one", [circle(1460, 405, 245, ry=352, a0=-120, a1=250)], draw=0.8, color=GOLD, width=5, xov=True),
    label("one", "6층 · 한 사람", 1460, 815, size=44, color=GOLDT),
    src(0, "그림: 1855년 회계 사무실 판화 (Ballou's Pictorial, 미국 의회도서관) 일부"),
], {"cue": {"cl": "닫혀", "jan": "관리인이", "six": "6층에", "one": "한", "knock": "두드리자"},
    "sfx": [{"cue": "knock", "type": "thud", "gain": 0.35}, {"cue": "knock", "at": 0.28, "type": "thud", "gain": 0.3},
            {"cue": "knock", "at": 0.56, "type": "thud", "gain": 0.32}]}, trans="dissolve")

# 13 — 왼쪽 1958년 〈이브닝 스타〉 기사(데이비드슨이 가이코 사장이 됨) · 오른쪽 이름표 + 펜 시계 '네 시간 남짓'
put(13, [
    bg(27, a=0.3),
    clip(0, "bf_news_19580330_geico_davidson_graham", 560, 440, 500, rot=-0.015,
         hl=[[0.08, 0.205, 0.6, 0.236, "rl"]], ul=[[0.25, 0.328, 0.62, "how"]]),
    plate("rl", "로리머 데이비드슨", 1380, 230, sub="훗날 가이코 사장 (1958)", size=54),
    ch("h4", clock(1380, 520, 100, 4, 0), draw=1.0, color=LIGHT),
    label("h4", "네 시간 남짓", 1380, 680, size=50, color=GOLDT),
    label("how", "보험 회사가 굴러가는 법", 1380, 780, size=42, color=LIGHT),
    src(0, "〈Evening Star〉 1958.3.30 · 데이비드슨이 가이코 사장이 됐다는 기사 (Chronicling America)"),
], {"cue": {"rl": "로리머", "h4": "네", "how": "보험"}}, trans="dissolve")

# 14 — 3D 동전 탑: 1951년 $10,282 → 1952년 $15,259 (동전 한 닢씩) → 20년 뒤 $1.3M (탑) · 왼쪽 'GEICO 350주' 이름표
put(14, [
    bg(29, a=0.3),
    plate(0, "GEICO 주식", 430, 230, sub="350주 · 1951", size=54),
    clip(0, "bf_news_19590914_geico_ad_logo", 450, 400, 560, rot=-0.01),
    label(0.2, "가이코 신문 광고 머리글 (1959)", 450, 525, size=30, color=GRAYT),
    label(0.3, "20살 버핏의 투자", 430, 610, size=44, color=GRAYT),
    stacks(0, 1180, 430, 1080, 520, [(10282, "1951 매수", "$10,282", None), (15259, "1952 매도", "$15,259", "sell"),
                                      (1300000, "20년 뒤", "$1.3M", "big")], grow=1.2, r=62),
], {"cue": {"buy": "1만", "sell": "이듬해", "big": "130만"}}, trans="dissolve")

# 15 — 다시 조판한 2010년 서한 'to that janitor as well'
put(15, [
    bg(31, a=0.3),
    doc(0, "bf_doc_janitor", 960, 420, 1420, hl={"j": "jan"}, rot=-0.01, pool=[0.5, 0.5], poolR=1.1),
    label(0.4, "2010년 주주 서한", 960, 140, size=48, color=LIGHT),
    ch("jan", person(1640, 700, 0.8), draw=0.8, color=GOLD),
    src(0, "버크셔 해서웨이 2010년 주주 서한 · 문장을 다시 조판"),
], {"cue": {"jan": "관리인에게도"}}, trans="dissolve")

# 16 — 옛 방직 공장 영상(직기) 화면 가득 + '$7.50' 쾅
put(16, [
    cine(0, 960, 440, 1920, 880, clip="bf_loom2", zoom=(1.0, 1.08), feather=0.1, fin=0.6),
    I("shade", 0, side="left", a=0.35, span=0.5, **{"in": "none"}),
    label(0.3, "1962.12 · 버크셔 해서웨이", 520, 230, size=52, color=LIGHT, depth=0, plate=PL),
    label(0.5, "매사추세츠 뉴베드퍼드의 방직 회사", 520, 320, size=40, color=LIGHT, depth=0, plate=PL),
    slam("px", "$7.50", 520, 520, size=170, depth=0),
    label("px", "주당", 520, 672, size=44, color=LIGHT, depth=0),
    src(0, "영상: 'How Textile Mills Are Modernizing' (1948, Prelinger Archives, 퍼블릭 도메인)"),
], {"cue": {"px": "주당"}}, trans="dissolve")

# 17 — 왼쪽 분필 꽁초 + 연기 한 줄 · 오른쪽 1941년 뉴베드퍼드 방직 공장 사진 · '한 모금 남은 꽁초'
put(17, [
    bg(33, a=0.3),
    cine(0, 1380, 400, 900, 640, ink="sepia", img="bf_nb_outside", zoom=(1.04, 1.1), fx=0.5, fy=0.5, feather=0.2, fin=0.6,
         grade="grayscale(1) sepia(0.2) brightness(0.72) contrast(1.1)"),
    label(0.3, "뉴베드퍼드의 방직 공장 (1941년 사진)", 1380, 760, size=30, color=GRAYT),
    ch(0.2, [rect(260, 470, 380, 64), [(640, 470), (700, 470), (700, 534), (640, 534)]], draw=1.0, color=LIGHT),
    ch(0.6, [[(710, 502), (740, 502)]], draw=0.3, color=REDT, width=6),
    ch("cig", curve([(730, 470), (700, 390), (760, 330), (710, 250), (770, 180)]), draw=1.6, color=GRAYT, width=3),
    word("cig", "한 모금 남은 꽁초", 520, 700, size=76, color=GOLDT),
    label(0.4, "버핏의 '꽁초 투자'", 470, 380, size=44, color=GRAYT),
    src(0, "Photo: Jack Delano, FSA/OWI, Library of Congress"),
], {"cue": {"cig": "한"}}, trans="dissolve")

# 18 — 왼쪽 1955년 〈선데이 스타〉 1면 '뉴잉글랜드 방직 업계, 재앙을 보다' · 스탠턴 이름 형광펜 · 오른쪽 이름표 + '$11.50'
put(18, [
    bg(35, a=0.3),
    clip(0, "bf_news_19550213_textile_disaster", 620, 420, 900, rot=-0.012,
         hl=[[0.865, 0.765, 0.99, 0.8, "ss"], [0.51, 0.805, 0.61, 0.84, "ss"], [0.51, 0.848, 0.99, 0.882, "ss"]]),
    label(0.2, "1964", 1500, 110, size=56, color=GRAYT),
    plate("ss", "시버리 스탠턴", 1500, 260, sub="버크셔 해서웨이 경영자", size=52),
    slam("px", "$11.50", 1500, 520, size=124),
    label("px", "주당 · 되사 주기로", 1500, 640, size=44, color=LIGHT),
    src(0, "〈Sunday Star〉 1955.2.13 1면 · 해서웨이 사장 스탠턴이 나온 방직 업계 기사 (Chronicling America)"),
], {"cue": {"ss": "시버리", "px": "11달러"}}, trans="dissolve")

# 19 — 다시 조판한 2014년 서한 '$11.375 per share' · '$11.50'에 붉은 줄 · '−1/8달러'
put(19, [
    bg(37, a=0.3),
    doc(0, "bf_doc_tender", 900, 360, 1300, hl={"px": "px"}, rot=-0.008, pool=[0.4, 0.55], poolR=1.0),
    label(0.4, "2014년 주주 서한 · 1964년 5월 6일의 매수 제안", 960, 90, size=42, color=LIGHT),
    label(0.2, "$11.50", 560, 700, size=72, color=LIGHT),
    ch("px", [[(450, 700), (680, 694)]], draw=0.5, color=RED, width=6, xov=True),
    ch("px", arrow(720, 700, 900, 700), draw=0.5, color=GRAYT, dt=0.4),
    label("px", "$11.375", 1060, 700, size=72, color=GOLDT, dt=0.6),
    slam("bit", "−1/8달러", 1530, 700, size=96, color=REDT, glow="208,101,91"),
    src(0, "버크셔 해서웨이 2014년 주주 서한 · 문장을 다시 조판"),
], {"cue": {"px": "11달러", "bit": "8분의"}}, trans="dissolve")

# 20 — 왼쪽 3D 동전 더미가 자람(버크셔 주식을 더 사들임) · 오른쪽 1941년 뉴베드퍼드 방직 공장 출근길 사진 · '1965.5 · 경영권' · 스탠턴 이름표에 붉은 X
put(20, [
    cine(0, 1300, 440, 1240, 880, ink="sepia", img="bf_nb_enter", zoom=(1.08, 1.14), fx=0.5, fy=0.5, feather=0.22, fin=0.6,
         grade="grayscale(1) sepia(0.25) brightness(0.55) contrast(1.1)"),
    label(0.2, "뉴베드퍼드의 방직 공장 (1941년 사진)", 1300, 795, size=30, color=GRAYT, depth=0),
    I("mint_coins3d", 0, x=420, y=540, w=440, h=560, n=170, r=1.7, zoom=1.05, grow=[0.2, 5.5], full=0.08, seed=29, spin=0.06, **{"in": "none"}),
    label(0.3, "버크셔 주식", 420, 815, size=40, color=GRAYT),
    label("ctl", "1965.5 · 경영권", 1300, 200, size=66, color=GOLDT, depth=0),
    plate("lost", "시버리 스탠턴", 1430, 560, sub="자리를 잃음", size=48, accent="red", depth=0),
    ch("lost", cross(1430, 560, 95), draw=0.5, color=RED, dt=0.5, xov=True, depth=0),
    src(0, "Photo: Jack Delano, FSA/OWI, Library of Congress"),
], {"cue": {"ctl": "1965년", "lost": "스탠턴은"}}, trans="dissolve")

# 21 — 다시 조판한 2014년 서한 'monumentally stupid decision' + 1941년 공장의 밤 사진에 분필 사슬
put(21, [
    bg(41, a=0.3),
    doc(0, "bf_doc_stupid", 960, 230, 1250, hl={"s": "stu"}, rot=0.01, pool=[0.5, 0.5], poolR=1.0),
    cine("mill", 760, 620, 760, 420, ink="sepia", img="bf_nb_night", zoom=(1.05, 1.12), fx=0.5, fy=0.55, feather=0.2, fin=0.6,
         grade="grayscale(1) sepia(0.2) brightness(0.7) contrast(1.1)"),
    label("mill", "기울어 가는 방직 사업", 760, 760, size=40, color=LIGHT),
    ch("tie", [circle(1180 + i * 46, 620, 22, a0=0, a1=360, ry=14) for i in range(6)], draw=1.0, color=GOLD, dt=0.4),
    label("tie", "돈이 묶임", 1610, 620, size=50, color=GOLDT),
    src(0, "버크셔 해서웨이 2014년 주주 서한 · 문장을 다시 조판 · Photo: Jack Delano, FSA/OWI, Library of Congress (1941)"),
], {"cue": {"stu": "엄청나게", "mill": "기울어", "tie": "묶였기"}}, trans="dissolve")

# 22 — 오마하 옛 사진 + 잭 링월트 이름표 + 펜 시계 '15분'
put(22, [
    bg(43, a=0.3),
    cine(0, 640, 440, 1150, 780, img="bf_omaha_market", zoom=(1.0, 1.07), feather=0.25, fin=0.6),
    label(0.3, "1967 · 네브래스카 오마하", 640, 120, size=52, color=LIGHT, depth=0),
    label(0.3, "오늘의 오마하 올드마켓", 640, 790, size=32, color=GRAYT),
    plate("ring", "잭 링월트", 1450, 240, sub="내셔널 인뎀니티 주인", size=52),
    ch("m15", clock(1450, 530, 120, 0, 15), draw=1.2, color=GOLD),
    label("m15", "15분", 1450, 720, size=64, color=GOLDT),
    src(0, "Photo: Carol M. Highsmith, Library of Congress"),
], {"cue": {"ring": "잭", "m15": "15분"}}, trans="dissolve")

# 23 — 다시 조판한 1967년 계약 편지 '$8,433,850' · 변호사·감사에 X
put(23, [
    bg(45, a=0.3),
    doc(0, "bf_doc_1967", 780, 380, 1120, hl={"amt": "amt", "acc": 1.2}, rot=-0.012, pool=[0.45, 0.5], poolR=1.0),
    label(0.3, "1967.2.22 · 두 쪽짜리 계약 편지 (발췌)", 780, 90, size=44, color=LIGHT),
    slam("amt", "$8.6M", 1590, 250, size=104),
    label("law", "변호사", 1500, 520, size=46, color=LIGHT),
    label("law", "회계 감사", 1500, 640, size=46, color=LIGHT),
    ch("law", cross(1720, 520, 34) + cross(1720, 640, 34), draw=0.8, color=RED, dt=0.3),
    src(0, "버크셔 해서웨이 2014년 연차보고서에 실린 편지 · 문장을 다시 조판"),
], {"cue": {"amt": "860만", "law": "변호사도"}}, trans="dissolve")

# 24 — 옛 판화 '물이 늘 차 있는 탑'(디종 급수탑 단면, 1870년대) · 아래 관에서 금빛 동전 줄기가 흘러나와 3D 더미로 + 물음표 (Q3)
put(24, [
    bg(47, a=0.3),
    etch(0, "bf_eng_reservoir_01", 600, 440, 680, zoom=(1.0, 1.06), fin=1.2),
    label(0.4, "보험 회사 = 늘 차 있는 물탱크?", 1420, 130, size=46, color=LIGHT),
    const("why", 1420, 330, [(x, y) for x, y in qmark(0.75)], draw=1.4),
    flow("coin", 900, 720, 1270, 650, n=34, speed=0.4, bend=0.2),
    I("mint_coins3d", "coin", x=1420, y=640, w=420, h=400, n=90, r=1.4, zoom=1.0, grow=[0.3, 3.6], full=0.0, seed=41, spin=0.07, **{"in": "none"}),
    src(0, "그림: 프랑스 디종의 급수탑 단면 (1870년대 판화, 퍼블릭 도메인)"),
], {"cue": {"coin": "공짜로", "why": "따라올까요"}}, trans="dissolve")
