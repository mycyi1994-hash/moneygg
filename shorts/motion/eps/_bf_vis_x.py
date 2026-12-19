"""버핏 편 화면 x — '장면 종류 13가지' (2026-11-14 사용자: "여전히 단순하다 → 더 다채롭게, 애니메이션 말고" → 설계도 2판 → "진행").

장면마다 다른 '돈과 기록에 관한 물건' 위에서 이야기가 펼쳐짐 (vis.set → scenes/paper_mint_sets.js 의 바탕, 바탕마다 잉크 테마).
여기 비트는 _bf_vis_a~d 의 같은 번호를 덮어씀 (buffett._vis 가 a·b·c·d 다음 x 를 읽음).
좌표 = 패널 (가운데 960, 440). 지폐 판 가로 화면에서 패널 y 는 화면 y − 100 (카메라 기준점 440 → 화면 540).
숫자·글은 모두 대본(_bf_script)에 있는 것만. 다시 짠 화면은 '다시 짠 화면'이라고 밝힘.
"""
from __future__ import annotations

import math

from ._kit import I
from ._items import V

VIS = {}
LIGHT, GOLDT, SOFT = "#f3efe6", "#e8c75a", "#cfc9bb"
FULL = dict(x=960, y=440, w=2040, h=1180)                     # 화면 가득 (카메라가 4.5% 다가가며 흘러도 끝이 안 보임)


def put(k, items, kw=None, **vk):
    vk.setdefault("drift", 0.075)
    VIS[k] = {"vis": V(items, **vk), "kw": kw or {}}


def txt(t, s, x, y, size=46, color=LIGHT, **kw):
    """바탕 위 글 (지폐 판 잉크 테마가 색을 맞춤: 어두운 바탕 = 미색, 밝은 바탕 = 녹색)."""
    return I("text", t, s=s, x=x, y=y, size=size, font="serif", color=color, **kw)


def src(t, s, x=1830, align="right", color="#a7a296", **kw):
    """출처 글 (오른쪽 아래, 화면 고정)."""
    return I("text", t, s=s, x=x, y=860, size=24, font="sans", color=color, align=align, depth=0, z=8, **kw)


def srcd(t, s, **kw):
    """출처 글 — 어두운 바탕용 (옅은 미색)."""
    return src(t, s, color=SOFT, **kw)


# ============================================================ 2 — 포스터: 약 9,200배
put(2, [
    I("mint_print", 0, img="bf_sec_waltham_bank_100_dollar_note_1862", x=1770, y=-45, w=900, h=407, border=0, rot=-0.157, grade="saturate(0.85) brightness(0.95)"),
    txt(0.15, "1967 · 1,940만 달러", 160, 560, size=46, align="left"),
    txt("n", "→ 2026.9 · 1,785억 달러", 160, 640, size=58, color=GOLDT, align="left"),
    txt("x", "약", 150, 400, size=190, color=GOLDT, align="left", enter="pop"),
    txt("x", "9,200배", 360, 400, size=260, align="left", enter="pop"),
    txt(0.15, "1967년 그 돈의", 160, 160, size=44, color=GOLDT, align="left"),
    srcd(0, "버크셔 해서웨이 연차 보고서 · 그림: 1862년 월섬 은행 100달러 지폐 (퍼블릭 도메인)"),
], {"cue": {"n": "1,785억", "x": "약"}}, set="poster", poster={"x": 1360, "y": 560, "R": 470}, trans="cut")

# ============================================================ 10 — 옛 지도: 뉴욕 → 워싱턴 기찻길
CITIES = [
    {"lon": -73.96, "lat": 40.81, "name": "뉴욕", "big": True, "dx": 26, "dy": -24, "sub": "컬럼비아 대학", "sdx": 130, "sdy": -26},
    {"lon": -75.16, "lat": 39.95, "name": "필라델피아", "dx": 22, "dy": 8},
    {"lon": -76.61, "lat": 39.29, "name": "볼티모어", "dx": -20, "dy": -14, "align": "right"},
    {"lon": -77.04, "lat": 38.90, "name": "워싱턴 D.C.", "big": True, "dx": -24, "dy": 54, "align": "right"},
]
ROUTE = [[-73.96, 40.81], [-74.6, 40.4], [-75.16, 39.95], [-76.0, 39.55], [-76.61, 39.29], [-77.04, 38.90]]
put(10, [
    I("mint_map", 0, x=960, y=390, w=1800, h=900, bounds=[-80.6, -69.2, 37.4, 42.4], route=ROUTE, rt=["bf", 1.8], cities=CITIES, compass=[690, -110, 110]),
    I("mint_note", 0, x=300, y=70, w=320, h=130, pad=24, lines=[{"s": "1951년 1월", "size": 26, "color": "#7a5a20", "font": "sans", "weight": 700, "gap": 0.2},
                                                             {"s": "어느 토요일", "size": 48, "weight": 800}]),
    I("mint_print", "tr", clip="bf_train", frame=59, x=400, y=330, w=430, h=250, rot=-0.07, cap="유선형 열차 · 1948 영화", grade="grayscale(1) sepia(0.25) contrast(1.05)", enter="drop"),
    I("mint_ticket", "wash", x=1480, y=600, h=225, rot=0.07, top="COACH · ONE WAY", s="뉴욕 → 워싱턴", sub="20살 학생 · 1951.1", hole="#a5bcb6", enter="slap"),
    src(0, "다시 짠 지도 · 해안선 Natural Earth · 열차: 1948 영화 (퍼블릭 도메인)"),
], {"cue": {"bf": "20살의", "tr": "기차를", "wash": "워싱턴으로"}}, set="map", trans="dissolve")

# ============================================================ 16 — 밀착 인화지: 방직 공장 사진 6장
FR = [{"img": "bf_adams1911"}, {"img": "bf_hine_kilburn"}, {"img": "bf_nb_outside"}, {"img": "bf_nb_enter"}, {"img": "bf_nb_night", "z": 1.12},
      {"clip": "bf_loom2", "frame": 119}]
put(16, [
    I("mint_contact", 0, x=970, y=425, frames=FR, cols=3, cw=430, ch=290, gx=30, gy=70),
    I("mint_scrawl", "bh", x=1430, y=245, rx=245, ry=172, rot=-0.07, seed=4),
    I("mint_scrawl", "bh", mode="text", s="뉴베드퍼드의 방직 공장 (1941) ↘", x=1000, y=28, size=48, dt=0.4),
    I("mint_scrawl", "p", mode="text", s="1962 · 주당 7달러 50센트", x=280, y=28, size=48),
    I("mint_lens", 0.3, img="bf_nb_enter", u=0.6, v=0.52, span=0.32, r=150, ring="black", x=560, y=575, enter="drop"),
    src(0, "사진: 루이스 하인 1911·1912, 잭 델러노 1941 (미국 의회도서관) · 1948 방직 영화", x=270, align="left"),
], {"cue": {"bh": "버크셔", "p": "주당"}}, set="lighttable", trans="dissolve")

# ============================================================ 19 — 확대경: 매수 제안서 11달러 37.5센트
put(19, [
    I("mint_loupe", 0, img="bf_doc_tender", x=960, y=300, scale=2.2, u=0.246, v=0.655, band=90, blur=10, hl=[0.058, 0.612, 0.333, 0.699], hlt="m"),
    I("mint_lens", "m", img="bf_doc_tender", u=0.125, v=0.655, span=0.082, r=200, x=490, y=300, paper="#ece3cc", enter="drop"),
    I("mint_note", 0.3, x=1480, y=630, w=600, h=250, rot=-0.02, lines=[
        {"s": "약속: 11달러 50센트", "size": 40, "strike": True},
        {"s": "실제: 11달러 37.5센트", "size": 48, "color": "#b0362a"},
        {"s": "8분의 1달러가 모자람", "size": 36}]),
    src(0, "버크셔 해서웨이 2014년 주주 서한 · 문장을 다시 조판"),
], {"cue": {"m": "11달러"}}, set="loupe", trans="dissolve")

# ============================================================ 21 — 원본 기록: 밤의 방직 공장 (판화 아님, 원래 흑백)
put(21, [
    I("mint_raw", 0, img="bf_nb_night", zoom=[1.12, 1.18], fx=0.5, fy=0.42, kb=9, vig=0.5, **FULL),
    txt(0.3, "뉴베드퍼드 방직 공장의 밤 · 1941", 150, 60, size=36, align="left"),
    txt("stu", "“엄청나게", 1150, 560, size=64, align="left"),
    txt("stu", "멍청한 결정”", 1150, 650, size=64, align="left", dt=0.15),
    txt("tie", "기울어 가는 방직 사업에 돈이 묶임", 1150, 740, size=36, color=SOFT, align="left"),
    srcd(0, "사진: 잭 델러노, 1941 · 미국 의회도서관 · 버크셔 2014년 주주 서한"),
], {"cue": {"stu": "엄청나게", "tie": "묶였기"}}, set="photo", trans="dissolve")

# ============================================================ 23 — 책상 위: 두 쪽짜리 편지 · 860만 달러
put(23, [
    I("mint_blotter", 0, x=765, y=390, w=1230, h=760),
    I("mint_page", 0, x=660, y=390, w=700, h=640, rot=0.061, lines=0, pageno="2 / 2"),
    I("mint_page", 0, img="bf_doc_1967", x=610, y=375, w=700, h=650, rot=-0.044, pageno="1 / 2"),
    I("mint_clipm", 0, x=330, y=95, rot=0.05),
    I("mint_print", 0.2, img="bf_omaha", x=1430, y=200, w=528, h=340, rot=0.105, cap="오마하 (오늘)", grade="saturate(0.9)"),
    I("mint_pen", 0, x=620, y=650, len=560, rot=-0.24),
    I("mint_mtag", "won", x=1060, y=640, w=300, h=170, rot=-0.157, s="860만", sub="달러 · 1967", enter="slap"),
    I("mint_card", "law", x=1490, y=610, w=520, h=316, lh=60, size=42, rot=-0.035, lines=[
        {"s": "변호사 — 없음", "mark": "x"}, {"s": "회계 감사 — 없음", "mark": "x"}, {"s": "계약서 — 편지 두 쪽", "mark": "v"}], enter="slap"),
    srcd(0, "다시 짠 화면 · 편지 원문 다시 조판 · 사진: 캐럴 하이스미스 (미국 의회도서관)"),
], {"cue": {"won": "860만", "law": "변호사도"}}, set="desk", trans="dissolve")

# ============================================================ 28 — 빛에 비춤: 갖고 있지만 우리 것은 아닌 돈
put(28, [
    I("mint_watermark", 0, img="bf_wm_vat", x=650, y=380, w=620, a=0.5, fin=1.8),
    txt(0.2, "버핏이 내린 플로트의 정의", 1060, 200, size=32, color=GOLDT, align="left"),
    txt("g", "갖고 있지만,", 1060, 360, size=92, align="left"),
    txt("u", "우리 것은", 1060, 480, size=92, align="left"),
    txt("u", "아닌 돈.", 1060, 600, size=92, align="left", dt=0.2),
    txt("u", "money we hold but don’t own", 1060, 690, size=34, color="#5a5040", align="left", dt=0.5),
    src(0, "버크셔 해서웨이 주주 서한 · 비침 무늬: 이 영상의 통 그림"),
], {"cue": {"g": "갖고", "u": "우리"}}, set="backlit", trans="dissolve")

# ============================================================ 39 — 시세판: 닷컴 열풍과 반 토막
SPARK = [[i / 23, min(1.0, ((i ** 1.25) * 3.1 + 10 * math.sin(i * 1.3) + 12) / 160)] for i in range(24)]
put(39, [
    I("mint_raw", 0, img="bf_nyse63", grade="blur(5px) brightness(0.32) sepia(0.4)", grain=False, vig=0.5, media=False, **FULL),
    I("mint_board", 0, x=960, y=330, w=1460, h=640, rule=[-660, -185, 1320], rows=[
        {"s": "1999 · 닷컴 열풍", "x": -660, "y": -215, "size": 44, "color": "#ffb341"},
        {"s": "인터넷 기업", "x": -660, "y": -82, "t": "net"},
        {"s": "▲ ▲ ▲ ▲", "x": 40, "y": -82, "color": "#5cff7a", "glow": "rgba(80,255,120,0.7)", "t": "net"},
        {"s": "버크셔 해서웨이", "x": -660, "y": 48, "t": "brk"},
        {"s": "▼ 거의 반 토막", "x": 40, "y": 48, "color": "#ff5a48", "glow": "rgba(255,80,60,0.75)", "t": "half"},
        {"s": "1998.6", "x": -660, "y": 284, "size": 30, "color": "#ffb341", "t": "y98"},
        {"s": "2000.3", "x": -20, "y": 284, "size": 30, "color": "#ffb341", "t": "y98"},
    ], spark={"pts": SPARK, "x": -650, "y": 100, "w": 520, "h": 150, "t": "y98", "draw": 1.8}),
    I("mint_tape", 0, x=960, y=745, w=2140, rot=-0.028, s="BRK ▼ ··· 인터넷 ▲ ··· BRK ▼ ··· 인터넷 ▲ ··· BRK ▼ ··· 인터넷 ▲ ···", speed=70),
    srcd(0, "다시 짠 시세판 · 뒤: 뉴욕 증권거래소 1963 (미국 의회도서관)"),
], {"cue": {"net": "인터넷", "brk": "버크셔", "y98": "1998년", "half": "반"}}, set="board", trans="dissolve")

# ============================================================ 43 — 금고(어두운 뒷면): 노아의 규칙 — 방주 판화 금색 음각
put(43, [
    I("mint_etch", 0, img="bf_eng_ark_01", x=760, y=340, w=1380, crop=[0.0, 0.05, 1.0, 0.9], ink="ochre", zoom=[1.0, 1.05], fin=1.2, feather=0.08),
    txt(0.3, "버크셔 2001년 주주 서한", 1250, 210, size=30, color=GOLDT, align="left"),
    txt("noah", "“나는 노아의", 1250, 330, size=64, align="left"),
    txt("noah", "규칙을 어겼다.”", 1250, 412, size=64, align="left", dt=0.15),
    txt("rain", "비를 예측하는 것은 소용없다.", 1250, 500, size=32, color=SOFT, align="left"),
    txt("ark", "방주를 지어야 한다.", 1250, 548, size=32, color=SOFT, align="left"),
    srcd(0, "그림: 크리스핀 더 파세 〈방주로 들어감〉 1612 · 메트로폴리탄 미술관 (퍼블릭 도메인)"),
], {"cue": {"noah": "나는", "rain": "비를", "ark": "방주를"}}, set="vault", trans="dissolve")

# ============================================================ 47 — 장부: 25년 중 21년 이익 (손실 4해만 빨간 잉크)
LOSS = {2001, 2002, 2017, 2022}
ROWS = [[y, "손실" if y in LOSS else "이익", "x" if y in LOSS else "v", y in LOSS] for y in range(2001, 2026)]
assert sum(1 for r in ROWS if not r[3]) == 21
put(47, [
    I("mint_ledger", 0, x=960, y=400, w=1660, h=860, rows=ROWS, split=13, title="버크셔 보험 영업 손익", title2="2014 – 2025", ring=[-330, 330, 100]),
    I("mint_rstamp", "n21", x=1580, y=30, rot=-0.1, s="이익 21 / 25년", size=46, enter="slam"),
    srcd(0, "버크셔 해서웨이 연차 보고서 2001~2025 정리 · 다시 짠 화면"),
], {"cue": {"n21": "21년입니다"}}, set="ledger", trans="dissolve")

# ============================================================ 53 — 증서: 1달러 → 약 6만 1천 달러
put(53, [
    I("mint_print", 0, img="bf_sec_new_bedford_railroad_stock_certificate_1876", x=1300, y=370, w=960, h=641, border=0, rot=0.052, grade="saturate(0.9)"),
    I("mint_cert", 0, x=400, y=395, w=500, h=330, rot=-0.087, top="1965", s="1달러", sub="1965년에 넣은 돈", size=120),
    txt(0.4, "60년 →", 662, 470, size=42, color=GOLDT, align="left"),
    I("mint_note", "x", x=1310, y=460, w=760, h=190, pad=30, rot=0.017, paper="#f4ecd8", edge="#1f5a3a", lines=[
        {"s": "2025", "size": 24, "font": "mono", "color": "#1f5a3a", "gap": 0.3}, {"s": "약 6만 1천 달러", "size": 96, "weight": 800}], enter="slam"),
    srcd(0, "다시 짠 화면 · 뒤 증서: 1876년 철도 회사 주식 증서 (상징, 퍼블릭 도메인)"),
], {"cue": {"x": "약"}}, set="felt", trans="dissolve")

# ============================================================ 69 — 컬러 사진: 시간은 언제나 이긴다
put(69, [
    I("mint_raw", 0, img="bf_wb_b", x=980, y=490, w=2200, h=1300, fx=0.2, fy=0.3, zoom=[1.0, 1.05], grade="saturate(0.92) contrast(1.05)", vig=0.45, grainA=0.08),
    I("mint_grad", 0, x=960, y=440, w=2040, h=1180),
    I("mint_note", "time", x=1430, y=335, w=700, h=420, pad=44, rot=0.026, lines=[
        {"s": "2026.9.18 · 주주들에게", "size": 24, "font": "mono", "color": "#6a5a40", "gap": 0.9},
        {"s": "시간은", "size": 92, "weight": 800, "gap": 0.1}, {"s": "언제나 이긴다.", "size": 92, "weight": 800, "gap": 0.5},
        {"s": "— 워런 버핏, 96세", "size": 42, "font": "pen", "color": "#1d2a4a"}], enter="slap"),
    srcd(0, "사진: 피트 수자, 2010 · 백악관 (퍼블릭 도메인)"),
], {"cue": {"time": "시간은"}}, set="color", trans="dissolve")


# ============================================================ 14 — 기록 카드: 1951 매수 → 1952 매도 → 20년 뒤 (마지막 줄만 빨간 잉크)
put(14, [
    I("mint_print", 0, img="bf_news_19510214_geico_stockholders_notice", x=1560, y=330, w=330, h=580, border=0, rot=0.06, grade="sepia(0.2) contrast(1.05)"),
    I("mint_print", 0, img="bf_news_19590914_geico_ad_logo", x=700, y=90, w=760, h=132, border=0, rot=-0.02, grade="sepia(0.15)"),
    I("mint_card", 0, x=760, y=470, w=1040, h=420, lh=86, size=52, rot=-0.015, lines=[
        {"s": "1951 · 가이코 350주 매수 — 1만 282달러", "t": "buy"},
        {"s": "1952 · 매도 — 1만 5,259달러", "t": "sell"},
        {"s": "20년 뒤 그 주식 — 약 130만 달러", "color": "#c0392b", "t": "big"}]),
    I("mint_pen", 0, x=1180, y=770, len=520, rot=-0.32),
    txt(0.2, "20살 버핏의 첫 보험 주식", 330, 760, size=40, align="left"),
    srcd(0, "〈Evening Star〉 1951.2.14 가이코 주주총회 공고(이사 명단에 벤저민 그레이엄) · 1959 가이코 광고 머리글 (Chronicling America)"),
], {"cue": {"buy": "1만", "sell": "이듬해", "big": "130만"}}, set="ledger", trans="dissolve")

# ============================================================ 17 — 원본 기록: 방직 공장 바깥 (1941) + 펜으로 그린 꽁초
put(17, [
    I("mint_raw", 0, img="bf_nb_outside", zoom=[1.1, 1.16], fx=0.6, fy=0.5, kb=9, vig=0.45, **FULL),
    I("mint_grad", 0, dir="left", stops=[[0.42, "rgba(10,10,10,0)"], [0.62, "rgba(10,10,10,0.7)"], [1, "rgba(10,10,10,0.85)"]], x=960, y=440, w=2040, h=1180),
    txt(0.3, "뉴베드퍼드의 방직 공장 · 1941", 150, 60, size=36, align="left"),
    I("nx_draw", 0.4, paths=[[[260, 470], [640, 470], [640, 534], [260, 534], [260, 470]], [[640, 470], [700, 470], [700, 534], [640, 534]]],
      x=0, y=0, draw=1.0, width=4.2, color=LIGHT, chalk=True, **{"in": "none"}),
    I("nx_draw", 0.8, paths=[[[710, 502], [740, 502]]], x=0, y=0, draw=0.3, width=6, color="#d0655b", chalk=True, **{"in": "none"}),
    I("nx_draw", "cig", paths=[[[730, 470], [712, 420], [742, 372], [716, 318], [752, 262], [728, 210]]], x=0, y=0, draw=1.6, width=3, color="#cfc9bb", chalk=True, **{"in": "none"}),
    txt(0.3, "버핏의 '꽁초 투자'", 260, 400, size=40, color=SOFT, align="left"),
    txt("cig", "한 모금 남은 꽁초", 260, 660, size=76, color=GOLDT, align="left", enter="pop"),
    srcd(0, "사진: 잭 델러노, 1941 · 미국 의회도서관"),
], {"cue": {"cig": "한"}}, set="photo", trans="dissolve")

# ============================================================ 18 — 원본 기록: 공장 입구 (1941) + 1955년 신문 1면 오림(스탠턴 이름에 빨간 동그라미)
put(18, [
    I("mint_raw", 0, img="bf_nb_enter", zoom=[1.1, 1.16], fx=0.5, fy=0.5, kb=9, vig=0.5, **FULL),
    I("mint_print", 0.2, img="bf_news_19550213_textile_disaster", x=560, y=430, w=780, h=579, border=14, rot=-0.035, grade="sepia(0.2) contrast(1.08)", enter="drop"),
    I("mint_scrawl", "ss", x=560 + (0.56 - 0.5) * 780, y=430 + (0.845 - 0.5) * 579, rx=120, ry=48, rot=-0.035, width=7, seed=6),
    I("mint_note", "ss", x=1440, y=250, w=560, h=200, pad=30, rot=0.02, lines=[
        {"s": "1964", "size": 28, "font": "mono", "color": "#6a5a40", "gap": 0.3}, {"s": "시버리 스탠턴", "size": 60, "weight": 800, "gap": 0.45},
        {"s": "버크셔 해서웨이 경영자", "size": 30, "weight": 600}], enter="fade"),
    I("mint_mtag", "px", x=1460, y=560, w=420, h=200, rot=-0.06, s="$11.50", size=78, sub="주당 · 되사 주기로", subSize=30, enter="slap"),
    srcd(0, "사진: 잭 델러노, 1941 · 〈Sunday Star〉 1955.2.13 1면 (Chronicling America)"),
], {"cue": {"ss": "시버리", "px": "11달러"}}, set="photo", trans="dissolve")

# ============================================================ 20 — 금고(어두운 뒷면): 1835년 직조 공장 판화 금색 음각 + 1965.5 경영권 · 스탠턴 자리를 잃음
put(20, [
    I("mint_etch", 0, img="bf_eng_mill_01", x=700, y=420, w=1200, crop=[0.0, 0.0, 1.0, 1.0], ink="ochre", zoom=[1.0, 1.05], fin=1.2, feather=0.1),
    txt("ctl", "1965.5", 1500, 200, size=96, color=GOLDT, enter="pop", depth=1),
    txt("ctl", "버크셔 해서웨이 경영권", 1500, 280, size=42, dt=0.2, depth=1),
    I("mint_plate", "lost", s="시버리 스탠턴", x=1500, y=520, sub="자리를 잃음", size=48, accent="red"),
    srcd(0, "그림: 토머스 앨럼 〈역직기로 짜는 공장〉 1835 · 미국 의회도서관 (퍼블릭 도메인)"),
], {"cue": {"ctl": "1965년", "lost": "스탠턴은"}}, set="vault", trans="dissolve")

# ============================================================ 22 — 컬러 사진: 오늘의 오마하 올드마켓 + 잭 링월트 · 15분
put(22, [
    I("mint_raw", 0, img="bf_omaha_market", x=960, y=440, w=2040, h=1180, zoom=[1.02, 1.08], fx=0.5, fy=0.55, grade="saturate(0.9) contrast(1.04)", vig=0.4, grainA=0.06),
    I("mint_grad", 0, dir="right", stops=[[0.45, "rgba(12,16,14,0)"], [0.64, "rgba(12,16,14,0.6)"], [1, "rgba(12,16,14,0.82)"]], x=960, y=440, w=2040, h=1180),
    txt(0.3, "네브래스카 오마하 (오늘)", 150, 60, size=40, align="left"),
    I("mint_note", "ring", x=1460, y=280, w=600, h=230, pad=32, rot=-0.02, lines=[
        {"s": "1967 · 내셔널 인뎀니티 주인", "size": 32, "weight": 600, "color": "#6a5a40", "gap": 0.3}, {"s": "잭 링월트", "size": 72, "weight": 800}], enter="slap"),
    I("mint_mtag", "m15", x=1500, y=580, w=380, h=190, rot=0.05, s="15분", size=84, sub="만에 거래 끝", subSize=30, enter="slap"),
    srcd(0, "사진: 캐럴 하이스미스, 오늘의 오마하 올드마켓 · 미국 의회도서관"),
], {"cue": {"ring": "잭", "m15": "15분"}}, set="color", trans="dissolve")
