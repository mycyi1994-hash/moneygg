"""버핏 편 화면 x2 — '장면 종류 13가지' 3단계 도우미 2 (비트 29~52 중 15개, 2026-11-14).

_bf_vis_x.py 와 같은 규칙: vis.set 으로 바탕(scenes/paper_mint_sets.js), 이 파일의 비트가 a~d 의 같은 번호를 덮어씀.
좌표 = 패널 (가운데 960, 440, 패널 y = 화면 y − 100). 글·숫자는 그 비트의 대본에 있는 것만. 화면 출처 글 없음(설명란에만).
3D 통은 이 구간에서 42(금이 가 새는 통)에만. 금고(V) 장면 41~42·48~50 은 빛 방향·크기·구도를 서로 다르게.
"""
from __future__ import annotations

import math

from ._bf_kit import GOLD, IVORY, RED, ch, chi, circle, cross, etch, plate, slam, stacks, tankfill
from ._kit import I
from ._oa import V
from ._oa_nx import flow, rain
from ._oa_vis_mj import label

VIS = {}
LIGHT, GOLDT, SOFT, REDT = "#f3efe6", "#e8c75a", "#cfc9bb", "#d0655b"
FULL = dict(x=960, y=440, w=2040, h=1180)                     # 화면 가득 (카메라가 4.5% 다가가며 흘러도 끝이 안 보임)


def put(k, items, kw=None, **vk):
    vk.setdefault("drift", 0.075)
    VIS[k] = {"vis": V(items, **vk), "kw": kw or {}}


def txt(t, s, x, y, size=46, color=LIGHT, **kw):
    """바탕 위 글 (지폐 판 잉크 테마가 색을 맞춤: 어두운 바탕 = 미색, 밝은 바탕 = 녹색)."""
    return I("text", t, s=s, x=x, y=y, size=size, font="serif", color=color, **kw)


# ============================================================ 29 — 원본 기록: 1955 북동부 홍수 뉴스릴 (보험금이 빠져나가는 쪽) + 꼬리표 셋
put(29, [
    I("mint_raw", 0, clip="bf_flood1", zoom=[1.04, 1.1], fx=0.5, fy=0.5, kb=8, vig=0.5, grade="grayscale(1) contrast(1.08) brightness(0.9)", **FULL),
    I("mint_grad", 0, dir="left", stops=[[0.4, "rgba(10,10,10,0)"], [0.62, "rgba(10,10,10,0.55)"], [1, "rgba(10,10,10,0.8)"]], x=960, y=440, w=2040, h=1180),
    txt(0.3, "1955 · 미국 북동부 홍수 (뉴스릴)", 150, 60, size=36, align="left"),
    I("mint_mtag", "many", x=470, y=270, w=420, h=190, rot=-0.05, s="수백만 명", size=66, sub="보험 가입자", subSize=30, enter="slap"),
    I("mint_mtag", "out", x=470, y=560, w=420, h=190, rot=0.04, s="보험금", size=72, sub="← 빠져나감", subSize=30, enter="slap"),
    I("mint_mtag", "in", x=1490, y=420, w=440, h=190, rot=-0.04, s="새 보험료", size=66, sub="계속 들어옴 →", subSize=30, enter="slap"),
], {"cue": {"many": "수백만", "out": "보험금이", "in": "새"}}, set="photo", trans="dissolve")

# ============================================================ 32 — 증서: 1838년 대출 증서(이자를 냄) vs 플로트 증서(거꾸로)
put(32, [
    I("mint_print", 0, img="bf_sec_tioga_navigation_loan_note_1838", x=560, y=300, w=840, h=492, border=0, rot=-0.05, grade="sepia(0.1) contrast(1.05)"),
    txt(0.2, "은행에서 빌린 돈", 560, 0, size=44, color=GOLDT),
    I("mint_rstamp", "int", x=760, y=520, rot=-0.12, s="이자를 냄", size=54, enter="slam"),
    I("mint_cert", "rev", x=1450, y=300, w=640, h=400, rot=0.045, top="FLOAT", s="플로트", sub="거꾸로", size=130, color="#1f5a3a", ink="#1f3a32", enter="slap"),
    I("mint_rstamp", "free", x=1520, y=560, rot=0.07, s="공짜 돈", size=58, color="#2a7a3a", enter="slam"),
    I("mint_note", "bf", x=960, y=760, w=1060, h=110, pad=24, rot=-0.01, lines=[{"s": "“돈을 받으면서 맡아 두는 공짜 돈” — 버핏", "size": 44, "weight": 700}], enter="slap"),
], {"cue": {"int": "이자를", "rev": "플로트는", "bf": "버핏의", "free": "공짜"}}, set="felt", trans="dissolve")

# ============================================================ 33 — 원래 판(F): 위에서 본 흐름도 — 플로트 동전 → 주식·회사 (통 없음)
put(33, [
    I("mint_coins3d", 0, x=960, y=150, w=460, h=300, n=150, r=1.7, zoom=1.0, grow=[0, 0.1], full=1.0, seed=33, **{"in": "none"}),
    label(0.2, "플로트", 960, 335, size=50, color=GOLDT),
    etch(0.3, "bf_eng_exchange_01", 520, 590, 560, zoom=(1.0, 1.05), fin=0.9),
    etch(0.6, "bf_eng_train_01", 1400, 590, 560, zoom=(1.0, 1.05), fin=0.9),
    ch(0.4, [[(820, 230), (600, 395)], [(1100, 230), (1320, 395)]], draw=0.9, color=IVORY, width=3),
    flow(0.7, 820, 230, 600, 395, n=22, speed=0.5, bend=0.05),
    flow(0.9, 1100, 230, 1320, 395, n=22, speed=0.5, bend=-0.05),
    label("stk", "주식", 520, 825, size=46, color=LIGHT),
    label("co", "회사", 1400, 825, size=46, color=LIGHT),
    label("own", "투자 수익 → 버크셔 몫", 440, 130, size=44, color=GOLDT),
    label("pay", "보험금은 때가 오면", 1500, 130, size=44, color=LIGHT),
], {"cue": {"stk": "주식을", "co": "회사를", "own": "투자", "pay": "보험금은"}}, trans="dissolve")

# ============================================================ 34 — 원본 기록: 1959년 가이코 신문 광고 지면 + 23억 달러 꼬리표 + 데이비드슨의 농담 쪽지
put(34, [
    I("mint_raw", 0, img="bf_news_19590914_geico_ad_headline", zoom=[1.0, 1.06], fx=0.5, fy=0.25, kb=10, vig=0.35, grainA=0.1,
      grade="sepia(0.25) contrast(1.05) brightness(0.92)", **FULL),
    txt(0.2, "가이코 신문 광고 · 1959", 150, 60, size=36, align="left"),
    I("mint_mtag", "buy", x=470, y=640, w=440, h=200, rot=-0.05, s="23억 달러", size=70, sub="1995 · 나머지 절반", subSize=30, enter="slap"),
    I("mint_note", "dv", x=1350, y=560, w=780, h=330, pad=30, rot=0.02, lines=[
        {"s": "95세 데이비드슨의 축하 영상", "size": 30, "weight": 600, "color": "#6a5a40", "gap": 0.75},
        {"s": "“Next time, Warren,", "size": 40, "font": "pen", "weight": 400, "color": "#1d2a4a", "gap": 0.35},
        {"s": "please make an appointment.”", "size": 40, "font": "pen", "weight": 400, "color": "#1d2a4a", "gap": 0.55},
        {"s": "다음엔 약속을 잡고 오게", "size": 46, "weight": 800, "t": "nt"}], enter="slap"),
], {"cue": {"buy": "23억", "dv": "95세의", "nt": "다음엔"}}, set="photo", trans="dissolve")

# ============================================================ 36 — 금고: 어둠 속 금빛 3D 동전 탑이 자람 (플로트 1970 → 2025, 같은 눈금)
put(36, [
    I("mint_spot", 0, x=960, y=420, r=900, a=0.16, sy=0.6),
    etch(0, "bf_eng_banknote_01", 960, 380, 1700, ink="ochre", zoom=(1.0, 1.05), fin=0.6, depth=0.6, alpha=0.3, media=False),
    txt(0.1, "버크셔 보험 플로트", 960, 70, size=72, color=GOLDT),
    flow(0.4, 360, 660, 1560, 200, n=34, speed=0.3, bend=-0.18),
    stacks(0, 960, 440, 1320, 560, [(0.39, "1970", "3,900만 달러", 0.3, "gold"), (278.71, "2000", "279억 달러", "2000년", "gold"),
                                   (1760, "2025", "1,760억 달러", "2025년", "gold")], grow=1.0, ls=42, vs=44),
], {"cue": {"2000년": "2000년", "2025년": "2025년"}}, set="vault", trans="dissolve")

# ============================================================ 37 — 금고: 어둠 속 동전 더미 + '함정?'
put(37, [
    I("mint_spot", 0, x=700, y=360, r=640, a=0.22, beam=260),
    I("mint_coins3d", 0, x=700, y=520, w=600, h=560, n=300, r=2.2, zoom=1.05, grow=[0, 0.1], full=1.0, seed=37, **{"in": "none"}),
    txt(0.3, "공짜 돈", 1420, 300, size=64, color=GOLDT),
    txt("trap", "함정?", 1420, 520, size=140, color=REDT, enter="pop"),
], {"cue": {"trap": "함정도"}}, set="vault", trans="dissolve")

# ============================================================ 40 — 확대경: 1999년 서한 '재임 중 최악' 한 줄 + 배런스 보도 쪽지
put(40, [
    I("mint_loupe", 0, img="bf_doc_1999", x=960, y=300, scale=1.45, u=0.478, v=0.49, band=80, blur=9, crawl=50, hl=[0.157, 0.429, 0.799, 0.556], hlt="worst"),
    I("mint_note", 0.3, x=560, y=640, w=720, h=220, pad=28, rot=-0.025, lines=[
        {"s": "배런스 (보도)", "size": 28, "font": "mono", "color": "#6a5a40", "gap": 0.3},
        {"s": "“What's Wrong, Warren?”", "size": 48, "weight": 800, "gap": 0.3},
        {"s": "버크셔 몸값 < 야후", "size": 38, "color": "#b0362a", "t": "yh"}]),
    I("mint_rstamp", "worst", x=1460, y=650, rot=-0.08, s="재임 중 최악의 해", size=50, enter="slam"),
], {"cue": {"yh": "야후보다도", "worst": "최악의"}}, set="loupe", trans="dissolve")

# ============================================================ 41 — 금고: 아무것도 없는 어둠 + 날짜 + 숫자 (9·11: 사진·불·건물 없음)
put(41, [
    txt(0.1, "2001.9.11", 960, 230, size=130, color=LIGHT),
    txt("ins", "버크셔의 보험 회사들", 960, 360, size=46, color=SOFT),
    slam("loss", "약 24억 달러", 960, 540, size=130, color=REDT, glow="208,101,91"),
    txt("loss", "세전 손실", 960, 660, size=46, color=SOFT, dt=0.3),
], {"cue": {"ins": "테러로", "loss": "세전"}}, set="vault", trans="dissolve", trans_fixed=True)

# ============================================================ 42 — 금고: 금이 가 새는 3D 통 (이 구간의 유일한 통) + 제너럴 리 · '비싼 돈'
put(42, [
    I("mint_spot", 0, x=760, y=300, r=700, a=0.2, beam=320),
    tankfill(0, 760, 470, 520, 460, level=(0.82, 0.82), crack=(-120, 120, "cheap"), drain=0.25, fin=0.3),
    plate(0.3, "제너럴 리", 1480, 170, size=52),
    txt("cheap", "싸게 받은 보험료", 1480, 360, size=50, color=REDT),
    txt("exp", "공짜가 아니라", 1480, 500, size=50, color=SOFT),
    txt("exp", "비싼 돈", 1480, 650, size=110, color=GOLDT, enter="pop", dt=0.4),
], {"cue": {"cheap": "싸게", "exp": "공짜가"}}, set="vault", trans="dissolve")

# ============================================================ 45 — 원본 기록: 1961 뉴욕 증권거래소 (원래 흑백) + 엇갈리는 두 선 · 꼬리표
put(45, [
    I("mint_raw", 0, img="bf_nyse61", zoom=[1.06, 1.12], fx=0.5, fy=0.5, kb=9, vig=0.5, grade="grayscale(1) contrast(1.1) brightness(0.82)", **FULL),
    I("mint_grad", 0, dir="right", stops=[[0.45, "rgba(10,10,10,0)"], [0.64, "rgba(10,10,10,0.7)"], [1, "rgba(10,10,10,0.85)"]], x=960, y=440, w=2040, h=1180),
    txt(0.2, "뉴욕 증권거래소 · 1961", 150, 60, size=36, align="left"),
    txt(0.3, "2000 → 2002", 640, 200, size=56, color=LIGHT),
    I("nx_draw", "sp", paths=[[[260, 320], [520, 400], [800, 500], [1080, 640]]], x=0, y=0, draw=1.2, width=6, color=LIGHT, chalk=True, **{"in": "none"}),
    I("nx_draw", "bk", paths=[[[260, 640], [520, 520], [800, 470], [1080, 360]]], x=0, y=0, draw=1.2, width=7, color=GOLD, chalk=True, **{"in": "none"}),
    I("mint_mtag", "bk", x=1500, y=260, w=420, h=200, rot=-0.04, s="+29.7%", size=82, sub="버크셔", subSize=32, enter="pop"),
    I("mint_mtag", "sp", x=1500, y=580, w=420, h=200, rot=0.04, s="−37.6%", size=82, sub="S&P 500", subSize=32, enter="pop"),
], {"cue": {"sp": "S&P", "bk": "버크셔는"}}, set="photo", trans="dissolve")

# ============================================================ 48 — 금고: 1884년 월가 공황 판화 금색 음각(왼쪽 빛) + 골드만삭스 50억 달러 · 배당 10%
put(48, [
    I("mint_spot", 0, x=560, y=380, r=760, a=0.2),
    etch(0, "bf_eng_exchange_03", 580, 420, 920, crop=[0.02, 0.535, 0.96, 0.40], ink="ochre", zoom=(1.0, 1.07), fin=1.1, feather=0.08, lo=0.04, hi=0.42),
    txt(0.2, "2008.9 · 금융 위기", 580, 30, size=52, color=REDT),
    plate("gs", "골드만삭스", 1500, 180, size=54),
    slam("gs", "50억 달러", 1470, 410, size=112, dt=0.3),
    slam("div", "배당 10%", 1500, 610, size=96),
], {"cue": {"gs": "골드만삭스에", "div": "10%의"}}, set="vault", trans="dissolve")

# ============================================================ 49 — 금고: 가운데 아래 동전 더미에서 금빛 흐름이 은행·공장·회사로 (위에서 내리는 빛) + '현금 = 산소'
put(49, [
    I("mint_spot", 0, x=960, y=600, r=620, a=0.2, sy=0.7, beam=300),
    I("mint_coins3d", 0, x=960, y=600, w=520, h=360, n=200, r=1.9, zoom=1.0, grow=[0, 0.1], full=1.0, rain=[[0.2, 11.0, 3]], seed=49, **{"in": "none"}),
    *[chi(0.3 + i * 0.3, n, 600 + i * 360, 215, s=0.62, draw=0.8, color=IVORY) for i, n in enumerate(["bank", "factory", "briefcase"])],   # 은행·공장·회사(서류 가방)
    *[flow(0.6 + i * 0.3, 960, 470, 600 + i * 360, 320, n=20, speed=0.5, bend=(-0.1, 0.0, 0.1)[i]) for i in range(3)],
    txt("wk", "3주 동안", 1560, 430, size=44, color=SOFT),
    slam("wk", "156억 달러", 1560, 560, size=96, dt=0.2),
    txt("ox", "현금 = 산소", 390, 430, size=64, color=GOLDT, enter="pop"),
    txt("al", "있을 때는 아무도 생각하지 않지만", 390, 530, size=36, color=SOFT),
    txt("al", "없을 때는 그것만 생각하게 된다", 390, 592, size=36, color=LIGHT, dt=0.6),
], {"cue": {"wk": "156억", "ox": "산소에", "al": "있을"}}, set="vault", trans="dissolve")

# ============================================================ 50 — 금고: 위에서 쏟아지는 금비 · 골무(✗) vs 양동이 = 플로트 (통 대신 펜으로 그린 양동이 + 동전)
_BK = (1180, 640)
_bucket = [[(_BK[0] - 190, _BK[1] - 130), (_BK[0] - 140, _BK[1] + 120), (_BK[0] + 140, _BK[1] + 120), (_BK[0] + 190, _BK[1] - 130)],
           [(_BK[0] - 190, _BK[1] - 130), (_BK[0] + 190, _BK[1] - 130)],
           [(_BK[0] - 190 + 380 * (1 - math.cos(a)) / 2, _BK[1] - 130 - 120 * math.sin(a)) for a in [i * math.pi / 20 for i in range(21)]]]
put(50, [
    I("mint_spot", 0, x=1180, y=520, r=700, a=0.22, beam=420),
    rain(0, _BK[0], _BK[1] - 110, w=620, top=760, n=320, speed=0.5),
    I("mint_coins3d", 0.2, x=_BK[0], y=_BK[1] + 20, w=330, h=230, n=170, r=1.5, zoom=1.0, grow=[0.3, 8.0], full=0.3, rain=[[0.5, 9.0, 3]], seed=50, **{"in": "none"}),
    ch(0.2, _bucket, draw=1.0, color=GOLD, width=5),
    ch(0.3, [[(440, 560), (460, 690), (540, 690), (560, 560), (440, 560)]], draw=0.7, color=IVORY, width=4),
    txt(0.4, "골무", 500, 780, size=46, color=SOFT),
    ch("bk", cross(500, 625, 75), draw=0.5, color=RED, width=7, dt=0.3, xov=True),
    txt("yd", "양동이", 1560, 600, size=56, color=LIGHT),
    txt("fl", "= 플로트", 1560, 720, size=76, color=GOLDT, enter="pop"),
    txt(0.2, "하늘에서 금비가 내릴 때", 500, 330, size=44, color=GOLDT),
], {"cue": {"bk": "골무가", "yd": "양동이를", "fl": "플로트였습니다"}}, set="vault", trans="dissolve")

# ============================================================ 51 — 책상 위: 미리 갚은 세 봉투 (골드만삭스·GE·스위스 리) + 128억 달러 꼬리표 + 메모 카드
put(51, [
    I("mint_blotter", 0, x=765, y=390, w=1230, h=760),
    I("mint_envelope", 0.2, x=520, y=210, w=560, h=300, rot=-0.06, to="골드만삭스", post="2011", enter="drop"),
    I("mint_envelope", 0.5, x=760, y=420, w=560, h=300, rot=0.04, to="GE", post="2011", stampColor="#7a3a2a", enter="drop"),
    I("mint_envelope", 0.8, x=540, y=630, w=560, h=300, rot=-0.03, to="스위스 리", post="2011", stampColor="#2a3a6a", enter="drop"),
    I("mint_mtag", "back", x=1450, y=300, w=440, h=200, rot=-0.08, s="128억 달러", size=70, sub="2011 · 미리 갚음", subSize=30, enter="slap"),
    I("mint_card", "yr", x=1460, y=620, w=600, h=210, lh=66, size=44, rot=0.03, lines=[{"s": "해마다 세전 12억 달러"}, {"s": "를 안겨 주던 돈"}], enter="pop"),
    I("mint_pen", 0, x=1060, y=790, len=520, rot=-0.2),
], {"cue": {"back": "128억", "yr": "해마다"}}, set="desk", trans="dissolve")

# ============================================================ 52 — 전광판: 1965 → 2025 해마다 평균 · 버크셔 19.7% / S&P 500 10.5% (점 막대)
BX, BY = 960, 330
put(52, [
    I("mint_raw", 0, img="bf_nyse61", grade="blur(6px) brightness(0.3) sepia(0.4)", grain=False, vig=0.5, media=False, **FULL),
    I("mint_board", 0, x=BX, y=BY, w=1460, h=640, rule=[-660, -185, 1320], rows=[
        {"s": "1965 → 2025 · 해마다 평균", "x": -660, "y": -215, "size": 44, "color": "#ffb341"},
        {"s": "버크셔 해서웨이", "x": -660, "y": -110, "t": "bk"},
        {"s": "19.7%", "x": 400, "y": -110, "size": 72, "color": "#5cff7a", "glow": "rgba(80,255,120,0.7)", "t": "bk"},
        {"s": "S&P 500", "x": -660, "y": 90, "t": "sp"},
        {"s": "10.5%", "x": 400, "y": 90, "size": 72, "color": "#ffb341", "t": "sp"},
    ]),
    I("mint_ledbar", 0, x=BX - 660 + 500, y=BY - 40, w=1000, h=40, val=1.0, g="bk", grow=1.4),
    I("mint_ledbar", 0, x=BX - 660 + 500, y=BY + 160, w=1000, h=40, val=10.5 / 19.7, g="sp", grow=1.4, color="#ffb341", glow="rgba(255,170,60,0.7)"),
    I("mint_tape", 0, x=960, y=745, w=2140, rot=0.022, s="BRK 19.7% ··· S&P 500 10.5% ··· BRK 19.7% ··· S&P 500 10.5% ···", speed=70),
], {"cue": {"bk": "버크셔", "sp": "S&P"}}, set="board", trans="dissolve")
