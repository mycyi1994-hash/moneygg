"""종이 콜라주 5편 — 1923년 독일 초인플레이션 (그림체: 옛날 신문 news).

빵 1kg = 2,010억 마르크(1923.11 베를린) · 1달러 = 4조 2,000억 마르크(1914년의 정확히 1조 배) →
반전 1: 가장 큰 승자는 정부 (전쟁 빚 1,640억 마르크 → 16.4페니히) · 반전 2: 금 없이 '갑자기' 멈춤 (렌텐마르크, 0을 12개 지움).
숫자는 모두 아래 자료값에서 계산하고 assert (설명란에 출처).
"""

from __future__ import annotations

import math

from ..paper import pbeat
from ._kit import TEMPO, VOICE, I, year

RED, INK, GRAY, CHALK = "#e0383c", "#23365e", "#7b7466", "#f1eee4"

# ---------------------------------------------------------------- 자료 (모두 확인한 값)
# [R] 독일 통계청(Statistisches Reichsamt) 1925 『Zahlen zur Geldentwertung in Deutschland 1914 bis 1923』
#     베를린 호밀빵 1kg 값(마르크) · 1달러 환율(마르크, 월평균·일별) · 도매물가지수
BREAD = {"1913": 0.28, "1918-12": 0.53, "1922-12": 163.15, "1923-01": 250, "1923-07": 3_465, "1923-08": 69_000,
         "1923-09": 1_512_000, "1923-10": 1_743_000_000, "1923-11": 201_000_000_000}
BREAD_WEEK = [("1923-11-19", 233e9), ("1923-11-26", 428e9), ("1923-12-03", 467e9), ("1923-12-29", 356e9)]
USD = [("1914-07-15", 4.20), ("1918-12-15", 8.28), ("1919-12-15", 46.77), ("1921-12-15", 191.93), ("1922-12-15", 7_589),
       ("1923-01-31", 49_000), ("1923-07-31", 1_100_000), ("1923-10-01", 242_000_000), ("1923-10-31", 72_500_000_000),
       ("1923-11-15", 2_520_000_000_000), ("1923-11-20", 4_200_000_000_000)]
# [HK] 행키·크루스 초인플레이션 표(케이토 연구소): 1923년 10월 월 +29,500%, 물가가 3.70일마다 두 배
OCT_MONTH_X = 1 + 29_500 / 100
DOUBLE_DAYS = 3.70
# [DHM] 독일 역사박물관 LeMO: 전쟁 비용 1,640억 마르크 중 세금 100억 · 1921년 배상금 1,320억 금마르크 이상 ·
#       인쇄기 1,783대가 밤낮없이 · 식당 밥값이 식사 중 두 배 · 전쟁 빚 1,640억 마르크 → 화폐 개혁 때 16.4페니히 ·
#       렌텐마르크 = 토지 담보 (금 아님), 1렌텐마르크 = 1조 마르크, 1달러 = 4.20렌텐마르크
WAR_COST, WAR_TAX, REPARATION, PRESSES = 164e9, 10e9, 132e9, 1_783
RENTEN = 1e12
# [BT] 독일 연방의회 조사처: 월급 주 1회 → 매일 → 점심시간 · 오후면 돈 가치가 또 반 · 손수레로 돈 자루 ·
#      루르 점령(1923.1.11) 뒤 파업 노동자 월급을 돈을 찍어 줌 · 공무원 약 40만 명 감원
FIRED = 400_000


def weimar() -> dict:
    bread_old, bread_now = BREAD["1913"], BREAD["1923-11"]
    bread_x = bread_now / bread_old                                    # 약 7,179억 배
    usd_old, usd_now = USD[0][1], USD[-1][1]
    debt_pf = WAR_COST / RENTEN * 100                                  # 페니히 (1렌텐마르크 = 100페니히)
    bread_dec = BREAD_WEEK[-1][1] / RENTEN                             # 12월 29일 빵값 (렌텐마르크)
    kg = (WAR_COST / RENTEN) / bread_dec                               # 그 돈으로 살 수 있는 호밀빵 (kg)
    zeros = round(math.log10(RENTEN))
    tax_pct = WAR_TAX / WAR_COST * 100
    assert bread_x > 7e11 and round(bread_x / 1e8) == 7179
    assert usd_now / usd_old == 1e12 and round(usd_now / 1e8) == 42_000
    assert abs(debt_pf - 16.4) < 1e-9 and 0.45 < kg < 0.5 and zeros == 12
    assert round(OCT_MONTH_X) == 296 and 6 < tax_pct < 6.2
    assert max(v for _, v in BREAD_WEEK) == 467e9 and BREAD_WEEK[-1][1] < BREAD_WEEK[2][1]
    big_note = 100 * 10 ** 12                                          # 100조 마르크 지폐
    assert len(str(big_note)) - 1 == 14

    chart_box = [170, 560, 930, 1230]
    chart_common = {"box": chart_box, "xr": [1914, 1924], "yr": [1, 1e13], "log": True, "axis": INK}
    usd_pts = [[year(d), v] for d, v in USD]
    split = next(i for i, (d, _) in enumerate(USD) if d.startswith("1922-12"))
    bread_pts = [[year(d), v] for d, v in BREAD_WEEK]

    beats = [
        # ---- 훅 (0~10초): 빵값 쾅 → 7,000억 배 → 반전 두 개
        pbeat(4.6, "1923년 11월 베를린,| 호밀빵 1킬로그램이 *2,010억 마르크*였습니다.",
              {"kind": "items", "items": [
                  I("text", 0, s="1923년 11월 · 베를린", font="hand", size=58, x=540, y=505, enter="none"),
                  I("num", 0, v=bread_now, fmt="kr", size=215, color=RED, x=560, y=760, enter="big", **{"from": 1.35},
                    unit="마르크", us=72, uy=96),
                  I("photo", 0, img="bread", x=310, y=1095, w=430, h=314, rot=-0.05, caption="빵 수레에 몰린 베를린 사람들",
                    enter="none", zoom=[1.0, 1.12]),
                  I("icon", "kg", name="bread", x=810, y=1040, s=0.95),
                  I("card", "kg", dt=0.25, x=800, y=1185, w=300, h=96, rot=0.03, text=[{"s": "호밀빵 1kg", "size": 50}]),
                  I("underline", "num", x=560, y=883, w=380),
              ]},
              hook=True, mus="hook", cue={"kg": "1킬로그램이", "num": "2,010억"}, shake=[(0.3, 1.0)]),
        pbeat(4.2, "10년 전엔 *0.28마르크*.| 같은 빵값이 *7,000억 배* 넘게 뛴 거죠.",
              {"kind": "items", "trans": "slide", "items": [
                  I("text", 0.05, s="1913년", font="hand", size=54, x=270, y=575),
                  I("icon", 0.05, name="bread", x=270, y=730, s=0.8),
                  I("num", "old", v=bread_old, dec=2, suf=" 마르크", size=74, x=270, y=900),
                  I("text", 0.3, s="1923년 11월", font="hand", size=54, x=810, y=575),
                  I("icon", 0.3, name="bread", x=810, y=730, s=0.8),
                  I("text", "same", s="2,010억 마르크", size=64, color=RED, x=810, y=900),
                  I("arrow", "same", x=420, y=740, to=[650, 740], bend=-0.2, color=RED),
                  I("text", "x", s=f"× {round(bread_x / 1e8):,}억 배", size=128, color=RED, x=540, y=1140, enter="slam"),
              ]},
              hook=True, hook_cue="x", cue={"old": "0.28마르크.", "same": "같은", "x": "7,000억"}, shake=[("x", 0.9)],
              quip=("x", "7,000억 배?!", 0.5)),
        pbeat(5.4, "그런데 이 난리엔 *반전이 두 개* 있습니다.| 누가 몰래 웃었는지,| 그리고 어떻게 끝냈는지.",
              {"kind": "items", "trans": "drop", "items": [
                  I("card", 0.1, x=540, y=555, w=660, h=118, text=[{"s": "1923년 독일, 반전 2가지", "font": "serif", "size": 56}], tape=False),
                  I("pin", 0.25, x=540, y=505),
                  I("sticker", "two", s="반전 2개!", x=540, y=715, size=100),
                  I("card", "who", x=300, y=965, w=330, h=250, rot=-0.05, enter="place", hand="left",
                    text=[{"s": "누가 몰래", "size": 56}, {"s": "웃었나?", "size": 56, "color": RED}], tape=False),
                  I("card", "how", x=790, y=975, w=330, h=250, rot=0.05, enter="drop",
                    text=[{"s": "어떻게", "size": 56}, {"s": "끝냈나?", "size": 56, "color": RED}], tape=False),
                  I("yarn", "how", dt=0.45, x=320, y=865, to=[770, 875]),
                  I("sticker", "how", dt=1.0, s="?!", x=545, y=1210, size=110),
              ]},
              hook=True, hook_cue="two", mus="setup", cue={"two": "반전이", "who": "누가", "how": "그리고"}),
        # ---- 배경: 전쟁 비용 → 배상금 → 루르 점령 → 돈 찍기
        pbeat(5.0, "시작은 전쟁이었습니다.| 1차 대전에 든 돈 *1,640억 마르크* 중| 세금으로 걷은 건 *100억*뿐이었죠.",
              {"kind": "items", "trans": "page", "group": "war", "items": [
                  I("text", 0.05, s="1차 세계대전 비용", size=62, x=540, y=540),
                  I("text", 0.4, s="1914 ~ 1918", font="hand", size=54, x=820, y=650),
                  I("icon", 0.55, name="bomb", x=820, y=810, s=0.65),
                  I("bar", "cost", x=360, y=1240, w=190, h=560, color="#8a8578", label="전쟁 비용", val="1,640억", vs=56),
                  I("bar", "tax", x=740, y=1240, w=190, h=round(560 * WAR_TAX / WAR_COST), color=RED, label="세금", val="100억", vs=56),
                  I("sticker", "tax", dt=0.7, s=f"겨우 {tax_pct:.0f}%", x=760, y=1020, size=84),
              ]},
              cue={"cost": "1,640억", "tax": "세금으로"}),
        pbeat(5.0, "나머지는 빚으로 메웠고,| 1921년엔 *1,320억 금마르크*가 넘는| 배상금까지 떠안았습니다.",
              {"kind": "items", "group": "war", "items": [
                  I("stamp", "debt", s="빚", x=360, y=930, r=86, rot=-0.15),
                  I("clip", "rep", x=735, y=735, w=540, h=330, rot=0.04, mast="1921년", head="배상금\n1,320억 금마르크", hs=56,
                    enter="place", hand="right", z=2),
                  I("circle", "rep", dt=0.9, x=735, y=790, rx=250, ry=70, seed=8, z=3),
              ]},
              hook=True, hook_cue="rep", cue={"debt": "빚으로", "rep": "1,320억"}, quip=("rep", "빚 위에 빚…", 0.8)),
        pbeat(6.4, "1923년 1월엔 공업 지대 *루르*가 점령당했고,| 정부는 파업한 노동자들 월급을| *돈을 찍어서* 줬습니다.",
              {"kind": "items", "trans": "slide", "items": [
                  I("map", 0, proj={"lon0": 10.4, "lat0": 51.0, "kx": 64}, hi=[{"iso": "DEU", "t": 0.1, "color": "#9a9384"}],
                    pins=[{"lon": 7.2, "lat": 51.45, "t": "ruhr", "label": "루르 공업 지대", "dy": -52, "size": 46}],
                    labels=[{"s": "독일", "lon": 11.6, "lat": 51.9, "size": 80, "t": 0.2, "color": INK}]),
                  I("card", 0.1, x=540, y=520, w=420, h=96, text=[{"s": "1923년 1월 11일", "font": "serif", "size": 48}], tape=False),
                  I("people", "strike", x=650, y=1190, n=5, cols=5, gap=92, ps=0.36),
                  I("card", "strike", dt=0.3, x=650, y=1060, w=200, h=84, text=[{"s": "파업", "size": 50, "color": RED}], tape=False),
                  I("stamp", "print", s="돈 찍기", x=850, y=600, r=100, rot=0.18),
              ]},
              cue={"ruhr": "루르가", "strike": "파업한", "print": "찍어서"}, cam=[("ruhr", 430, 880, 1.3, 0.9), ("strike", 540, 910, 1.0)]),
        pbeat(3.6, "인쇄기 *1,783대*가 밤낮없이 돌았죠.",
              {"kind": "weimar_press", "trans": "zoom", "zoomAt": [800, 330], "items": [
                  I("num", "num", v=PRESSES, v0=0, roll=0.7, suf="대", size=150, color=RED, x=650, y=650, enter="slam"),
                  I("text", 0.05, s="인쇄기", font="hand", size=58, x=650, y=490),
              ]},
              hook=True, hook_cue="num", mus="build1", cue={"num": "1,783대가", "night": "밤낮없이"}, shake=[("num", 0.8)],
              sfx=[{"at": 0.1, "type": "projector", "dur": 3.2, "gain": 0.3}]),
        # ---- 1달러 = 4.2 → 4조 2,000억 (로그 그래프)
        pbeat(3.4, "그러자 1914년 *4.2마르크*였던 1달러가…",
              {"kind": "items", "trans": "page", "group": "usd", "items": [
                  I("chart", "y14", t2="dollar", dt2=0.4, data=usd_pts[: split + 1], **chart_common,
                    xt=[[1914, "1914"], [1918, "1918"], [1921, "1921"], [1923, "1923"]],
                    yt=[[1, "1"], [100, "100"], [1e4, "1만"], [1e6, "100만"], [1e8, "1억"], [1e10, "100억"], [1e12, "1조"]],
                    ref={"y": usd_old, "label": "1914년 1달러 = 4.2마르크", "t": "y14", "lx": 420, "size": 40},
                    tip={"fmt": "kr", "dec": 0, "size": 46, "dy": -10}, label="1달러 = ? 마르크 (눈금 한 칸 = 100배)"),
              ]},
              mus="build2", cue={"y14": "1914년", "dollar": "1달러가…"}),
        pbeat(4.6, "1923년 11월엔 *4조 2,000억 마르크*.| 정확히 *1조 배*가 됐습니다.",
              {"kind": "items", "group": "usd", "items": [
                  I("chart", 0, t2="jo4", data=usd_pts[split:], **chart_common, yt=[], xt=[], ease="linear",
                    tip={"fmt": "kr", "dec": 0, "size": 46, "dx": -150},
                    marks=[{"x": year(USD[-1][0]), "label": "4조 2,000억", "t": "jo4", "dy": -6, "dx": -250, "size": 60, "lead": False}]),
                  I("stamp", "jo1", s="1조 배", x=440, y=760, r=120, rot=-0.18),
              ]},
              hook=True, hook_cue="jo4", mus_extra=[("drop", "jo4")], cue={"jo4": "4조", "jo1": "1조"}, shake=[("jo1", 0.8)]),
        pbeat(5.0, "10월엔 물가가 *3.7일마다 두 배*로 뛰었습니다.| 한 달 새 도매 물가가 *296배*.",
              {"kind": "items", "trans": "slide", "items": [
                  I("icon", 0.05, name="hourglass", x=200, y=690, s=0.95),
                  I("text", "dbl", s=f"{DOUBLE_DAYS:.1f}일", size=70, color=RED, x=200, y=880),
                  I("icon", 0.15, name="calendar", x=200, y=1060, s=1.2, o={"label": "10월", "top": "1923", "size": 48}),
                  *[I("tag", "dbl", dt=0.18 * i + 0.2, label=f"×{2 ** (i + 1)}", x=470 + 130 * (i % 4), y=500 + 230 * (i // 4),
                      w=120, h=88, size=40, seed=i) for i in range(8)],
                  I("text", "m", s=f"한 달 ×{round(OCT_MONTH_X)}", size=120, color=RED, x=660, y=1120, enter="slam"),
              ]},
              cue={"dbl": "3.7일마다", "m": "296배."}, shake=[("m", 0.6)]),
        # ---- 그때 사람들 (옛 필름)
        pbeat(4.6, "월급은 일주일에 한 번에서 매일로,| 나중엔 *점심시간*마다 줬습니다.",
              {"kind": "items", "trans": "flash", "film": True, "items": [
                  I("text", 0.05, s="월급 받는 날", font="serif", size=62, x=540, y=540),
                  I("icon", 0.2, name="calendar", x=215, y=790, s=1.2, o={"label": "7일", "top": "주급", "size": 54}),
                  I("arrow", "day", x=325, y=790, to=[435, 790], color=RED),
                  I("icon", "day", name="calendar", x=545, y=790, s=1.2, o={"label": "1일", "top": "일급", "size": 54}),
                  I("arrow", "lunch", x=655, y=790, to=[770, 790], color=RED),
                  I("icon", "lunch", name="clock", x=860, y=790, s=0.85, o={"t": 0}),
                  I("text", "lunch", dt=0.3, s="점심시간!", font="hand", size=64, color=RED, x=860, y=960),
                  I("icon", "lunch", dt=0.5, name="envelope", x=540, y=1120, s=0.9),
                  I("text", "lunch", dt=0.7, s="월급봉투", font="hand", size=46, x=540, y=1240),
              ]},
              mus="setup", cue={"day": "매일로,", "lunch": "점심시간마다"}, sfx=[{"at": 0.05, "type": "projector", "dur": 1.4, "gain": 0.3}]),
        pbeat(5.6, "오후면 돈 가치가| 또 *반토막* 났거든요.| 노동자들은 손수레로 *돈 자루*를 실어 날랐죠.",
              {"kind": "weimar_cart", "trans": "slide", "items": [
                  I("sticker", "half", dt=0.5, s="반값!", x=820, y=760, size=96),
              ]},
              hook=True, hook_cue="half", cue={"pm": "오후면", "half": "반토막", "cart": "손수레로", "sack": "자루를"},
              sfx=[{"cue": "pm", "type": "roll", "dur": 1.1, "gain": 0.2}, {"cue": "half", "type": "scribble", "dur": 0.3, "gain": 0.4},
                   {"cue": "half", "at": 0.4, "type": "whoosh", "dur": 0.5, "gain": 0.25}, {"cue": "cart", "type": "whoosh", "dur": 1.2, "gain": 0.3},
                   {"cue": "sack", "type": "slap", "gain": 0.4}]),
        pbeat(4.4, "식당에선 *밥 먹는 사이 밥값이 두 배*가| 되기도 했고요.",
              {"kind": "weimar_bill", "trans": "drop", "bg": "desk", "items": [
                  I("stamp", "double", dt=0.1, s="×2", x=800, y=1080, r=96, rot=-0.2),
              ]},
              hook=True, hook_cue="double", cue={"eat": "밥", "double": "두"}, shake=[("double", 0.6)],
              sfx=[{"cue": "eat", "at": 0.45 + 0.45 * i, "type": "crunch", "gain": 0.35} for i in range(3)]
              + [{"cue": "double", "type": "scribble", "dur": 0.35, "gain": 0.4}],
              quip=("double", "밥값 두 배?!", 0.5), react="shock"),
        pbeat(3.6, "아이들은 돈다발로| *블록 쌓기*를 했습니다.",
              {"kind": "items", "trans": "slide", "bg": "desk", "items": [
                  I("photo", 0.05, img="toys", x=420, y=860, w=450, h=494, rot=-0.04, enter="place", hand="bottom",
                    caption="1923년 12월 미국 잡지 사진", zoom=[1.0, 1.1]),
                  I("speech", "block", x=800, y=560, s="더 높이!", tail=[560, 690], size=52),
                  *[I("icon", "block", dt=0.25 + 0.2 * i, name="bundle", x=850, y=1210 - 62 * i, s=0.42, enter="drop",
                      o={"n": 3, "label": ""}) for i in range(3)],
              ]},
              cue={"block": "블록"}),
        pbeat(4.6, "지폐엔 0을 덧찍다 못해| 결국 *100조 마르크*짜리까지 나왔죠.",
              {"kind": "items", "trans": "slide", "items": [
                  I("photo", 0.05, img="over", x=300, y=660, w=400, h=260, rot=-0.06, print=True, caption="1,000 → 10억 덧찍기"),
                  I("circle", "stamped", x=315, y=690, rx=150, ry=80, seed=3),
                  I("photo", "note", img="note", x=580, y=1000, w=740, h=360, rot=0.03, print=True, enter="slam"),
                  I("text", "note", dt=0.4, s="100,000,000,000,000", size=62, color=RED, x=560, y=1268, enter="type", cps=30),
                  I("sticker", "note", dt=1.0, s="0이 14개!", x=810, y=560, size=80),
              ]},
              cue={"stamped": "덧찍다", "note": "100조"}, shake=[("note", 0.5)]),
        # ---- 반전 1: 가장 큰 승자는 정부
        pbeat(4.4, "첫 번째 반전.| 이 난리의 *가장 큰 승자*는| 바로 정부였습니다.",
              {"kind": "items", "dark": True, "trans": "burn", "burnAt": [0.5, 1.0], "items": [
                  I("text", 0.15, s="반전 1", font="hand", size=78, color=CHALK, x=540, y=560),
                  I("text", "win", s="가장 큰 승자는?", size=84, color=CHALK, x=540, y=730, enter="type", cps=12),
                  I("text", "gov", s="정부", size=190, color="#ff6b6b", x=540, y=1010, enter="slam"),
                  I("circle", "gov", dt=0.3, x=540, y=950, rx=230, ry=125, color="#ff6b6b", seed=4),
                  I("icon", "gov", dt=0.5, name="bank", x=540, y=1240, s=0.55, o={"color": CHALK, "fill": "rgba(241,238,228,0.12)"}),
              ]},
              hook=True, hook_cue="gov", mus="tension", mus_extra=[("drop", "gov")], cue={"win": "가장", "gov": "정부였습니다."}),
        pbeat(6.4, "전쟁 빚 *1,640억 마르크*가| 새 돈으로는 *16.4페니히*.| 그해 말 빵값으론 호밀빵 반 킬로그램도 못 사는 돈이죠.",
              {"kind": "items", "trans": "slide", "items": [
                  I("text", 0.05, s="전쟁 빚", font="hand", size=58, x=540, y=520),
                  I("text", 0.1, s="1,640억 마르크", size=104, x=540, y=650),
                  I("arrow", "pf", x=540, y=690, to=[540, 800], bend=0, color=RED),
                  I("text", "pf", s=f"{debt_pf:.1f}페니히", size=132, color=RED, x=540, y=920, enter="slam"),
                  I("icon", "bread", name="bread", x=420, y=1150, s=0.85),
                  I("line", "bread", dt=0.3, pts=[[420, 1060], [420, 1240]], color=RED, width=7, dash=[14, 10]),
                  I("text", "bread", dt=0.7, s=f"= 호밀빵 {kg:.2f}kg", font="hand", size=58, color=INK, x=760, y=1170),
              ]},
              hook=True, hook_cue="pf", cue={"pf": "16.4페니히.", "bread": "호밀빵"}, quip=("pf", "16.4페니히?!", 0.5)),
        pbeat(4.8, "빚을 내서 회사를 사들인 휴고 슈티네스는| *인플레이션 왕*으로 불렸죠.",
              {"kind": "items", "trans": "drop", "items": [
                  I("card", 0.05, x=290, y=600, w=330, h=150, rot=-0.04, text=[{"s": "빚을 냄", "size": 56}], tape=False),
                  I("pin", 0.2, x=290, y=540),
                  I("card", "buy", x=790, y=640, w=360, h=150, rot=0.05, text=[{"s": "회사 사들이기", "size": 52}], tape=False),
                  I("pin", "buy", dt=0.1, x=790, y=580),
                  I("yarn", "buy", dt=0.15, x=300, y=560, to=[780, 600]),
                  I("icon", "stinnes", name="tophat", x=540, y=930, s=1.1),
                  I("card", "stinnes", dt=0.15, x=540, y=1060, w=380, h=100, text=[{"s": "휴고 슈티네스", "font": "serif", "size": 50}], tape=False),
                  I("yarn", "stinnes", dt=0.4, x=780, y=700, to=[600, 1010]),
                  I("sticker", "king", s="인플레이션 왕", x=560, y=1230, size=90, color=RED),
              ]},
              cue={"buy": "회사를", "stinnes": "휴고", "king": "인플레이션"}),
        pbeat(4.4, "반대로 정부에 돈을 빌려준 사람들 손엔| *종잇조각*만 남았습니다.",
              {"kind": "items", "trans": "slide", "items": [
                  I("icon", 0.1, name="person", x=300, y=930, s=1.6, o={"sad": True}),
                  I("icon", "lend", name="cert", x=700, y=800, s=1.15, enter="place", hand="right", o={"label": "국채", "size": 44},
                    w=345, h=230),
                  I("stamp", "paper", s="종잇조각", x=720, y=1040, r=120, rot=-0.15),
              ]},
              cue={"lend": "빌려준", "paper": "종잇조각만"}),
        # ---- 반전 2: 금 없이 '갑자기' 멈춤
        pbeat(5.0, "두 번째 반전.| 이 미친 물가는 금 한 덩이 없이| *갑자기* 멈췄습니다.",
              {"kind": "items", "dark": True, "trans": "crumple", "items": [
                  I("text", 0.15, s="반전 2", font="hand", size=78, color=CHALK, x=540, y=560),
                  I("icon", "gold", name="coin", x=540, y=770, s=1.3, o={"sym": "금", "fill": "#d9b25a"}),
                  I("line", "gold", dt=0.3, pts=[[440, 670], [640, 870]], color="#ff6b6b", width=12),
                  I("line", "gold", dt=0.5, pts=[[640, 670], [440, 870]], color="#ff6b6b", width=12),
                  I("text", "stop", s="갑자기 멈췄다", size=110, color=CHALK, x=540, y=1080, enter="slam"),
                  I("underline", "stop", dt=0.3, x=540, y=1115, w=640, color="#ff6b6b"),
              ]},
              hook=True, hook_cue="stop", mus="stop", cue={"gold": "금", "stop": "갑자기"}),
        pbeat(5.6, "1923년 11월, 새 돈 *렌텐마르크*.| 옛 돈 1조 마르크를 1렌텐마르크로,| *0을 12개* 지운 거죠.",
              {"kind": "weimar_zeros", "trans": "page", "items": [
                  I("text", 0.2, s="1923년 11월", font="hand", size=58, x=540, y=505),
                  I("text", "rm", s="새 돈 · 렌텐마르크", font="serif", size=68, x=540, y=600),
                  I("text", "one", s="= 1 렌텐마르크", size=100, color=RED, x=540, y=1150, enter="slam"),
              ]},
              hook=True, hook_cue="z", mus="build2", cue={"rm": "렌텐마르크.", "old": "1조", "one": "1렌텐마르크로,", "z": "0을"},
              sfx=[{"cue": "old", "type": "type", "dur": 0.9, "gain": 0.35}, {"cue": "z", "type": "scribble", "dur": 0.8, "gain": 0.4}]),
        pbeat(5.6, "담보는 금이 아니라 *땅*이었고,| 1달러는 다시 *4.2*.| 1914년 그 숫자로 돌아왔습니다.",
              {"kind": "items", "trans": "slide", "items": [
                  I("icon", "land", name="cert", x=300, y=640, s=1.0, o={"label": "토지 담보", "size": 40}, enter="place", hand="left",
                    w=300, h=200),
                  I("icon", "land", dt=0.4, name="house", x=650, y=640, s=0.8),
                  I("icon", "land", dt=0.55, name="factory", x=850, y=650, s=0.62),
                  I("tag", "four", x=230, y=830, label="1914 · 4.2", w=250, h=96, size=44, seed=2),
                  I("text", "four", dt=0.2, s="1달러 = 4.2", size=110, color=RED, x=625, y=1010, enter="slam"),
                  I("tag", "back", x=790, y=1085, label="1923.11 · 4.2", w=280, h=96, size=44, seed=5),
              ]},
              hook=True, hook_cue="four", mus_extra=[("drop", "four")], cue={"land": "땅이었고,", "four": "4.2.", "back": "1914년"},
              quip=("back", "제자리!", 0.4), react="happy"),
        pbeat(5.4, "진짜 비결은 *돈 찍기를 멈춘 것*.| 공무원 약 *40만 명*을 내보내며| 허리띠를 졸랐죠.",
              {"kind": "weimar_press", "stop": "halt", "trans": "slide", "items": [
                  I("stamp", "halt", s="중단", x=560, y=1000, r=130, rot=-0.2),
                  I("text", "fired", s=f"공무원 약 {FIRED // 10_000}만 명", size=96, color=RED, x=540, y=620, enter="slam"),
              ]},
              hook=True, hook_cue="fired", cue={"halt": "멈춘", "fired": "40만"}, shake=[("fired", 0.6)],
              sfx=[{"at": 0.05, "type": "projector", "dur": 1.0, "gain": 0.25}, {"cue": "halt", "type": "clang", "gain": 0.3}]),
        pbeat(4.0, "빵값도 12월 들어| *내려가기 시작*했습니다.",
              {"kind": "items", "trans": "slide", "items": [
                  I("chart", 0.1, t2="down", data=bread_pts, box=[190, 600, 900, 1180], xr=[year("1923-11-15"), year("1924-01-02")],
                    yr=[0, 6e11], tip={"fmt": "kr"}, label="베를린 호밀빵 1kg 값 (주별)",
                    xt=[[year("1923-11-19"), "11.19"], [year("1923-12-03"), "12.3"], [year("1923-12-29"), "12.29"]],
                    yt=[[2e11, "2천억"], [4e11, "4천억"], [6e11, "6천억"]],
                    marks=[{"x": year("1923-12-03"), "label": "꼭대기 4,670억", "dy": -60, "size": 44},
                           {"x": year("1923-12-29"), "label": "3,560억", "dy": 70, "size": 44, "dx": -40}]),
              ]},
              cue={"down": "시작했습니다."}),
        # ---- 댓글 A/B
        pbeat(5.0, "빚을 녹여 버린 정부,| *A는 영리했다, B는 국민을 털었다*.| 댓글로 골라 주세요!",
              {"kind": "ab", "trans": "drop", "q": "1923년 독일 정부는?", "a": "영리했다", "b": "국민을\n털었다",
               "foot": "댓글로 A, B 골라 주세요!"},
              mus="outro", react="point", cue={"a": "A는", "b": "B는", "foot": "댓글로"}),
    ]
    yt_title = "빵 1kg에 2,010억 마르크, 1923년 독일 초인플레이션의 진짜 승자"
    desc = (
        "1923년 11월 베를린, 호밀빵 1kg이 2,010억 마르크였습니다. 10년 전엔 0.28마르크였던 빵입니다. "
        "1달러는 4조 2,000억 마르크, 1914년의 정확히 1조 배가 됐습니다. 그런데 이 난리의 가장 큰 승자는 정부였고, "
        "끝은 금 한 덩이 없이 갑자기 찾아왔습니다.\n\n"
        "1923년 독일 정부, 영리했다 A vs 국민을 털었다 B? 댓글로 골라 주세요.\n\n"
        "자료 (확인한 숫자)\n"
        "- 베를린 호밀빵 1kg: 1913년 0.28마르크, 1923년 11월 2,010억 마르크 (월평균). 주별로는 11월 19일 2,330억, "
        "12월 3일 4,670억(꼭대기), 12월 29일 3,560억 마르크 — 독일 통계청 『Zahlen zur Geldentwertung in Deutschland 1914 bis 1923』(1925)\n"
        "- 1달러 환율: 1914년 7월 4.20마르크, 1922년 12월 7,589마르크, 1923년 11월 20일 4조 2,000억 마르크 — 같은 자료\n"
        "- 1923년 10월 도매 물가 한 달 +29,500%(약 296배), 3.70일마다 두 배 — 행키·크루스 초인플레이션 표(케이토 연구소)\n"
        "- 1차 대전 비용 1,640억 마르크 중 세금 100억, 1921년 배상금 1,320억 금마르크 이상, 인쇄기 1,783대, "
        "식사 중 밥값이 두 배가 되기도 함, 전쟁 빚 1,640억 마르크가 화폐 개혁 때 16.4페니히 — 독일 역사박물관(DHM) LeMO\n"
        "- 1923년 1월 11일 루르 점령 뒤 파업 노동자 임금을 돈을 찍어 지급, 월급이 주급 → 일급 → 점심시간 지급, "
        "오후면 돈 가치가 또 반으로, 손수레로 돈 자루를 나름, 공무원 약 40만 명 감원 — 독일 연방의회 조사처(2023)\n"
        "- 렌텐마르크(1923년 11월): 1렌텐마르크 = 1조 마르크, 1달러 = 4.20렌텐마르크, 금이 아닌 토지 담보 — DHM\n"
        f"- '호밀빵 {kg:.2f}kg'은 16.4페니히를 1923년 12월 29일 빵값(3,560억 마르크 = 0.356렌텐마르크)으로 나눈 계산\n"
        "- 휴고 슈티네스 '인플레이션 왕': 빚을 내 회사를 사들임 — DHM, 연방의회 조사처\n"
        "- 참고: 1925년 일부 국채는 액면의 2.5%로 재평가됨 (위키백과 Hyperinflation in the Weimar Republic)\n"
        "- 그림(모두 퍼블릭 도메인, 위키미디어 공용): 아장스 뫼리스 〈빵 수레에 몰린 베를린 군중〉(1923, 프랑스 국립도서관), "
        "『리터러리 다이제스트』 1923년 12월 8일 〈돈다발로 노는 아이들〉, 100조 마르크 지폐, 10억 마르크를 덧찍은 1,000마르크 지폐\n"
        "- 지도: Natural Earth (퍼블릭 도메인)\n\n"
        "#초인플레이션 #바이마르 #독일 #경제사 #돈 #인플레이션 #쇼츠"
    )
    return {"key": "weimar", "file": "KR_paper_05_weimar", "yt_title": yt_title, "desc": desc,
            "title": ["빵 1kg에 *2,010억 마르크*", "1923년 독일의 *진짜 승자*"],
            "images": {"bread": "assets/img/berlin_bread_1923.jpg", "toys": "assets/img/marks_toys_1923.jpg",
                       "note": "assets/img/note_100billionen.jpg", "over": "assets/img/billionmarks.jpg"},
            "geo": "assets/geo/world.json", "beats": beats, "mood": "paper", "voice": VOICE, "tempo": TEMPO,
            "style": "news"}


EPISODE = {"weimar": weimar}
