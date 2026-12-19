"""버핏 편 화면 x1 — '장면 종류 13가지' 3단계 도우미 1 (비트 0·1·3·4·5·6·9·11·12·25·27, 2026-11-14).

설계도 2판(scratchpad vd2/plan2.json)의 장면 종류대로: 0 금고(첫 화면) · 1·3·11·25 원본 기록 · 4·12·27 금고 · 5 컬러 사진 · 6 확대경 · 9 증서.
좌표 = 패널 (가운데 960, 440). 지폐 판 가로 화면에서 패널 y 는 화면 y − 100. 글·숫자는 그 비트의 대본에 있는 것만.
화면 출처 글은 넣지 않음 (strip_src, 설명란에만). 3D 통은 비트 4 하나.
"""
from __future__ import annotations

from ._bf_kit import GOLD, ch, person, rect, tankfill
from ._kit import I
from ._items import V

VIS = {}
LIGHT, GOLDT, SOFT, REDT = "#f3efe6", "#e8c75a", "#cfc9bb", "#d0655b"
FULL = dict(x=960, y=440, w=2040, h=1180)                     # 화면 가득 (카메라가 다가가며 흘러도 끝이 안 보임)
DARKR = [[0.45, "rgba(12,16,14,0)"], [0.62, "rgba(12,16,14,0.62)"], [1, "rgba(12,16,14,0.85)"]]   # 오른쪽을 어둡게 (글 자리)


def put(k, items, kw=None, **vk):
    vk.setdefault("drift", 0.075)
    VIS[k] = {"vis": V(items, **vk), "kw": kw or {}}


def txt(t, s, x, y, size=46, color=LIGHT, **kw):
    """바탕 위 글 (지폐 판 잉크 테마가 색을 맞춤: 어두운 바탕 = 미색, 밝은 바탕 = 녹색)."""
    return I("text", t, s=s, x=x, y=y, size=size, font="serif", color=color, **kw)


# ============================================================ 0 — 금고(첫 화면): 어둠 속 금빛 동전이 0초부터 쏟아짐 + '238조 원' 0초부터 크게
put(0, [
    I("mint_beam", 0, x=1430, y=360, top=170, bot=880, h=1120, a=0.24, fin=0.05, **{"in": "none"}),
    I("mint_coins3d", 0, x=1430, y=520, w=600, h=760, n=420, r=2.3, zoom=1.1, grow=[0.0, 6.0], full=0.35, rain=[[0.0, 7.5, 5]], seed=5, **{"in": "none"}),
    txt(0, "약", 150, 470, size=100, color=GOLDT, align="left", depth=1, **{"in": "none"}),
    txt(0, "238조 원", 275, 470, size=180, color=GOLDT, align="left", enter="big", depth=1, **{"from": 1.15}),
    txt("wb", "워런 버핏의 회사 · 버크셔 해서웨이", 155, 580, size=42, align="left"),
    txt("ija", "이자 한 푼 내지 않고 굴리는", 155, 660, size=42, color=SOFT, align="left"),
    txt("nam", "남의 돈", 150, 800, size=110, color=REDT, align="left", enter="pop"),
], {"cue": {"wb": "워런", "ija": "이자", "nam": "남의"}}, set="vault", trans="cut")

# ============================================================ 1 — 원본 기록: 1960년대 미국 고속도로(같은 영상의 뒤 구간) + 보험 꼬리표 · 플로트
put(1, [
    I("mint_rawoff", 0, clip="bf_traffic", off=18.0, zoom=[1.04, 1.1], grade="saturate(0.7) contrast(1.05)", vig=0.45, grainA=0.08, **FULL),
    I("mint_grad", 0, dir="right", stops=DARKR, x=960, y=440, w=2040, h=1180),
    txt(0.2, "1960년대 미국 고속도로 · 기록 영화", 150, 60, size=36, align="left"),
    txt("own", "돈의 주인은 따로", 1260, 130, size=50, align="left"),
    I("mint_mtag", "car", x=1450, y=270, w=420, h=150, rot=-0.05, s="자동차 보험", size=48, enter="slap"),
    I("mint_mtag", "home", x=1470, y=440, w=360, h=150, rot=0.04, s="집 보험", size=48, enter="slap"),
    txt("ppl", "수많은 보통 사람들", 1260, 590, size=46, color=SOFT, align="left"),
    txt("fl", "플로트", 1215, 740, size=130, color=GOLDT, align="left", enter="pop", depth=1),
    txt("fl", "float", 1610, 740, size=40, color=SOFT, align="left", dt=0.3, depth=1),
], {"cue": {"own": "주인은", "car": "자동차", "home": "집", "ppl": "수많은", "fl": "플로트라고"}}, set="photo", trans="cut")

# ============================================================ 3 — 원본 기록: 1948 방직 공장 기록 영화(직기 가까이) + '1조 달러+' 꼬리표
put(3, [
    I("mint_raw", 0, clip="bf_loom1", zoom=[1.0, 1.06], grade="saturate(0.75) contrast(1.05)", vig=0.5, grainA=0.08, **FULL),
    I("mint_grad", 0, dir="right", stops=DARKR, x=960, y=440, w=2040, h=1180),
    txt(0.2, "방직 공장 · 1948 기록 영화", 150, 60, size=36, align="left"),
    txt(0.3, "기울어 가던 방직 회사", 1250, 270, size=48, color=SOFT, align="left"),
    I("mint_mtag", "cap", x=1490, y=470, w=520, h=210, rot=-0.05, s="1조 달러+", size=82, sub="시가총액", subSize=32, enter="slam"),
], {"cue": {"cap": "시가총액"}}, set="photo", trans="dissolve")

# ============================================================ 4 — 금고: 어둠 속 통 하나에 빛줄기 (통 1번째) — 질문
put(4, [
    I("mint_beam", 0, x=820, y=330, top=150, bot=760, h=1060, a=0.26, fin=0.4),
    tankfill(0, 820, 500, 440, 380, level=(0.8, 0.8), srcs=[(20, -560, 0)], fin=0.05),
    txt(0.3, "남의 돈 · 수십 년", 1460, 260, size=46, color=SOFT),
    txt(1.0, "공짜로?", 1460, 400, size=118, color=GOLDT, enter="pop"),
], {}, set="vault", trans="dissolve")

# ============================================================ 5 — 컬러 사진: 오늘의 오마하 + 2025.5.3 주주총회 · 버핏 → 에이블
put(5, [
    I("mint_raw", 0, img="bf_omaha", zoom=[1.0, 1.06], fx=0.5, fy=0.4, grade="saturate(0.9) contrast(1.04)", vig=0.35, grainA=0.06, **FULL),
    I("mint_grad", 0, dir="down", stops=[[0.5, "rgba(12,16,14,0)"], [0.74, "rgba(12,16,14,0.6)"], [1, "rgba(12,16,14,0.85)"]], x=960, y=440, w=2040, h=1180),
    I("mint_note", 0, x=420, y=90, w=560, h=170, pad=28, rot=-0.015, lines=[
        {"s": "2025.5.3", "size": 30, "font": "mono", "color": "#6a5a40", "gap": 0.25}, {"s": "버크셔 주주총회", "size": 56, "weight": 800}], **{"in": "none"}),
    txt(0.2, "네브래스카 오마하 (오늘)", 1770, 30, size=34, align="right"),
    I("mint_note", "ceo", x=560, y=640, w=520, h=190, pad=30, rot=-0.02, lines=[
        {"s": "워런 버핏", "size": 64, "weight": 800, "gap": 0.45}, {"s": "94세 · 회장", "size": 36, "weight": 600}], enter="fade"),
    txt("ab", "→", 960, 668, size=96, color=GOLDT, enter="pop"),
    I("mint_note", "ab", x=1360, y=640, w=520, h=190, pad=30, rot=0.02, lines=[
        {"s": "그레그 에이블", "size": 64, "weight": 800, "gap": 0.2}, {"s": "그해 말 CEO", "size": 32, "weight": 600}], enter="slap", dt=0.2),
], {"cue": {"ceo": "94세의", "ab": "그레그"}}, set="color", trans="dissolve")

# ============================================================ 6 — 확대경: 2025.11 추수감사절 메시지 'going quiet' (한 줄만 또렷)
put(6, [
    I("mint_loupe", 0, img="bf_doc_quiet", x=960, y=300, scale=2.0, u=0.287, v=0.548, band=90, blur=10, crawl=110, kb=6,
      hl=[0.292, 0.505, 0.52, 0.592], hlt="q"),
    I("mint_note", 0.3, x=1450, y=640, w=640, h=250, pad=34, rot=-0.02, lines=[
        {"s": "2025.11 · 주주들에게", "size": 28, "font": "mono", "color": "#6a5a40", "gap": 0.35},
        {"s": "이제 연차 서한은 그만", "size": 40, "t": "an"}, {"s": "“조용히 지내겠다”", "size": 56, "color": "#b0362a", "t": "q"}]),
], {"cue": {"an": "연차", "q": "조용히"}}, set="loupe", trans="dissolve")

# ============================================================ 9 — 증서: 녹색 펠트 위 옛 주식 증서 · 옛 화재 보험 증권 + 기차표 한 장
put(9, [
    I("mint_print", 0, img="bf_sec_loudon_park_stock_certificate_specimen", x=520, y=360, w=700, h=532, border=0, rot=-0.06, grade="sepia(0.1)"),
    I("mint_print", 0, img="bf_sec_fire_assurance_policy_1815", x=1340, y=380, w=420, h=565, border=0, rot=0.04, grade="sepia(0.1)"),
    I("mint_mtag", 0.4, x=430, y=700, w=250, h=130, rot=0.05, s="주식", size=60),
    I("mint_mtag", "bo", x=1560, y=720, w=250, h=130, rot=-0.04, s="보험", size=60, enter="slap"),
    I("mint_scrawl", "bo", x=1340, y=380, rx=270, ry=330, rot=0.04, color="#e6cf8f", width=7, seed=9),
    txt("bo", "?", 935, 440, size=150, color=GOLDT, enter="pop"),
    I("mint_ticket", "tk", x=960, y=690, rot=-0.06, top="1951", s="뉴욕 → 워싱턴", sub="한 대학원생의 기차표", hole="#1f3d30", enter="drop"),
], {"cue": {"bo": "보험이", "tk": "기차표에서"}}, set="felt", trans="dissolve")

# ============================================================ 11 — 원본 기록: 워싱턴 1942 + 1951 가이코 주주총회 공고(그레이엄 이름에 동그라미)
put(11, [
    I("mint_raw", 0, img="bf_dc1942", zoom=[1.1, 1.16], fx=0.5, fy=0.45, vig=0.5, **FULL),
    txt(0.2, "워싱턴 · 1942", 150, 60, size=36, align="left"),
    I("mint_print", 0.2, img="bf_news_19510214_geico_stockholders_notice", x=1500, y=390, w=360, h=633, border=12, rot=0.03, grade="sepia(0.2) contrast(1.05)", enter="drop"),
    I("mint_scrawl", "gr", x=1603, y=550, rx=54, ry=16, rot=0.03, width=5, seed=11, draw=0.5),          # BENJAMIN (줄 끝)
    I("mint_scrawl", "gr", x=1400, y=555, rx=48, ry=16, rot=0.03, width=5, seed=13, draw=0.5, dt=0.35),  # GRAHAM (다음 줄 처음)
    I("mint_mtag", "gk", x=600, y=320, w=440, h=180, rot=-0.04, s="GEICO", size=72, sub="공무원 보험 회사", subSize=30, enter="slap"),
    I("mint_note", "gr", x=600, y=640, w=600, h=200, pad=30, rot=0.02, lines=[
        {"s": "벤저민 그레이엄", "size": 60, "weight": 800, "gap": 0.45}, {"s": "가이코 회장 · 버핏의 스승", "size": 36, "weight": 600}], enter="fade"),
], {"cue": {"gr": "그레이엄이", "gk": "가이코가"}}, set="photo", trans="dissolve")

# ============================================================ 12 — 금고: 닫힌 건물(금색 선) · 6층 창 하나만 불빛 · 관리인 · 1855 사무실 판화의 한 사람
put(12, [
    txt(0.2, "1951.1 · 토요일", 150, 60, size=36, align="left"),
    ch(0, [rect(300, 120, 480, 660)] + [rect(340 + c * 110, 160 + r * 95, 70, 55) for r in range(6) for c in range(4)], draw=0.8, color=LIGHT, width=3.4),
    ch(0.4, [rect(485, 690, 110, 90)], draw=0.5, color=LIGHT),
    txt("cl", "닫힘", 690, 745, size=44, color=REDT),
    ch("six", [rect(560, 160, 70, 55)], draw=0.4, color=GOLD, glow="six", glowX=595, glowY=187, glowR=120),
    txt("six", "6층", 880, 190, size=50, color=GOLDT),
    ch("jan", person(930, 650, 0.85), draw=1.0, color=LIGHT),
    txt("jan", "관리인", 930, 760, size=44),
    I("mint_etch", 0, img="bf_eng_office_02", x=1460, y=405, w=400, crop=[0.42, 0.3, 0.2, 0.52], ink="ochre", zoom=[1.0, 1.05], fin=0.6, feather=0.12),
    I("mint_scrawl", "one", x=1460, y=405, rx=250, ry=352, color="#e6cf8f", width=6, seed=12),
    txt("one", "6층 · 한 사람", 1460, 815, size=44, color=GOLDT),
], {"cue": {"cl": "닫혀", "jan": "관리인이", "six": "6층에", "one": "한", "knock": "두드리자"},
    "sfx": [{"cue": "knock", "type": "thud", "gain": 0.35}, {"cue": "knock", "at": 0.28, "type": "thud", "gain": 0.3},
            {"cue": "knock", "at": 0.56, "type": "thud", "gain": 0.32}]}, set="vault", trans="dissolve")

# ============================================================ 25 — 원본 기록: 1960년대 고속도로(같은 영상의 앞 구간: 운전자 한 명) + 보험료 영수증
put(25, [
    I("mint_raw", 0, clip="bf_traffic", zoom=[1.0, 1.05], grade="saturate(0.75) contrast(1.05)", vig=0.45, grainA=0.08, **FULL),
    I("mint_grad", 0, dir="right", stops=DARKR, x=960, y=440, w=2040, h=1180),
    txt(0, "미국 고속도로 · 1960년대 기록 영화", 150, 60, size=36, align="left", **{"in": "none"}),
    txt("drv", "한 운전자", 1250, 230, size=56, align="left"),
    I("mint_note", "pay", x=1480, y=520, w=560, h=300, pad=34, rot=0.03, lines=[
        {"s": "자동차 보험료 · 예시", "size": 26, "font": "mono", "color": "#6a5a40", "gap": 0.4},
        {"s": "1년 치", "size": 40, "weight": 600, "gap": 0.2}, {"s": "100만 원", "size": 100, "weight": 800, "color": "#b0362a"}], enter="slam"),
], {"cue": {"drv": "운전자가", "pay": "100만"}}, set="photo", trans="dissolve")

# ============================================================ 27 — 금고: 금고 판화(1903 상표 그림) 금색 음각 + '100만 원' 꼬리표 · 맡아 둔 돈
put(27, [
    I("mint_beam", 0, x=560, y=300, top=150, bot=760, h=1000, a=0.18, fin=0.6),
    I("mint_etch", 0, img="bf_eng_safe_01", x=560, y=430, w=640, ink="ochre", zoom=[1.0, 1.07], fin=1.0, feather=0.1),
    I("mint_mtag", 0.3, x=860, y=640, w=340, h=150, rot=0.1, s="100만 원", size=56),
    txt("keep", "맡아 둔 돈", 1380, 300, size=96, color=GOLDT, enter="pop"),
    txt("own", "언젠가는 돌려줄 돈", 1380, 440, size=46),
    txt("now", "하지만 지금은 회사 손에", 1380, 520, size=46, color=GOLDT),
], {"cue": {"keep": "보험", "own": "언젠가는", "now": "지금은"}}, set="vault", trans="dissolve")
