"""7편: 1720 남해 거품과 뉴턴 (그림체 collage — 따뜻한 종이 콜라주).

숫자·사실 근거 (설명란에도 적음, 날짜는 당시 영국 율리우스력, 주가는 액면 £100 당 파운드):
  Castaing 〈Course of the Exchange〉 — Neal 1990 《The Rise of Financial Capitalism》 pp.101·111–112:
    1월 1일 128 · 4월 22일 340 · 6월 14일 약 700 · 7월 1일 950(선물 가격, 최고) · 9월 26일 300 · 12월 31일 200 (1년 보유 +56%)
    부채→주식 교환(2월 1일 750만 파운드 넘게 입찰) · 8월 1일까지 자기 주식 담보 대출 1,120만 파운드 넘게 · 경쟁 회사 고발은 이사들이 시작
  Odlyzko 2019 (Notes & Records 73(1)) · Physics Today 2020: 뉴턴 4월 19·23일 약 350에 모두 팔아 약 2만 파운드 이익 →
    6월 14일 약 700에 재매수(두 배) → 8월 24일 제4차 청약(100당 1,000파운드, 시세 약 750)에 최대 한도 → 이익을 모두 잃고 더 잃음.
    손실은 보수적으로 1만 파운드 이상, '2만 파운드'는 조카딸의 말(1797 수어드). 조폐국 수입 연 2,000파운드 남짓.
    '천체' 부분은 훗날 붙음. 토머스 가이: 4~6월 매도로 약 17만 5천 파운드 → 가이 병원.
  Temin & Voth 2004 (AER): 의원 27명·귀족 6명 등에게 주식 옵션 같은 선물, 중산층 연 200파운드.
  Spence 노트(1756, 1820 출간) p.368: 주가가 계속 오르겠냐는 물음에 '사람들의 광기는 계산할 수 없다' (천체 이야기 없음).
  거품법(6 Geo. 1 c. 18) 1720년 6월 11일 — 허가 없는 주식회사 금지(위키백과), '남해회사를 위한 특수 이익 입법'(Harris 1994).
  8월 경쟁 회사 고발 = 폭락의 주범 (Frehen·Goetzmann·Rouwenhorst 2009, NBER w15332).
"""

from __future__ import annotations

from ..paper import pbeat
from ._kit import TEMPO, VOICE, I, series, year

PINK, RED, GREEN, INK, GRAY, CHALK = "#c64b5f", "#e0383c", "#5f8a4b", "#23365e", "#7b7466", "#f1eee4"

# 그래프 (패널 좌표) — JS 의 chart 와 같은 식으로 점 위치를 계산해 표시(핀·글)를 붙임
BOX = (150, 560, 930, 1230)
XR, YR = (1720.0, 1721.0), (0, 1000)


def _px(d: str) -> float:
    return round(BOX[0] + (year(d) - XR[0]) / (XR[1] - XR[0]) * (BOX[2] - BOX[0]), 1)


def _py(v: float) -> float:
    return round(BOX[3] - (v - YR[0]) / (YR[1] - YR[0]) * (BOX[3] - BOX[1]), 1)


def southsea() -> dict:
    rows = [(d, int(v)) for d, v in series("southsea_castaing")]
    price = dict(rows)
    jan, peak, crash, dec = price["1720-01-01"], price["1720-07-01"], price["1720-09-26"], price["1720-12-31"]
    sell, buy, sub, mkt_aug = 350, 700, 1_000, 750          # 뉴턴: 4월 매도 · 6월 재매수 · 8월 청약가 · 그때 시세 (Odlyzko 2019)
    profit, loss_min, loss_niece = 20_000, 10_000, 20_000
    mint, middle, guy, mps, lords, lent = 2_000, 200, 175_000, 27, 6, 11_200_000
    times = peak / jan                                         # 반년 만에 7.4배
    year_ret = round((dec - jan) / jan * 100)                  # 1720년 내내 보유 +56%
    assert (jan, peak, crash, dec) == (128, 950, 300, 200) and int(times) == 7
    assert buy / sell == 2 and sub > mkt_aug and loss_niece // mint == 10 and loss_niece // middle == 100
    assert year_ret == 56 and lent // 10_000 == 1_120 and max(price.values()) == peak

    def pts(a: str, b: str) -> list:
        return [[year(d), v] for d, v in rows if a <= d <= b]

    ax = {"box": list(BOX), "xr": list(XR), "yr": list(YR), "ts": 34,
          "xt": [[year("1720-01-01"), "1월"], [year("1720-04-01"), "4월"], [year("1720-07-01"), "7월"],
                 [year("1720-10-01"), "10월"], [year("1720-12-31"), "12월"]],
          "yt": [[200, "200"], [400, "400"], [600, "600"], [800, "800"], [1000, "1,000"]]}
    apr, jun, sep = ("1720-04-22", sell), ("1720-06-14", buy), ("1720-09-26", crash)
    beats = [
        # ---- 훅 (0~12초): 2만 파운드 벌고 → 두 배 값에 다시 → 천재도 개미 → 반전 두 개
        pbeat(4.0, "1720년 봄, 뉴턴은 주식을 팔아| *2만 파운드*를 벌었습니다.",
              {"kind": "items", "group": "open", "items": [
                  I("photo", 0, img="newton", x=280, y=800, w=320, h=420, rot=-0.05, caption="아이작 뉴턴", fx=0.55, fy=0.3,
                    zoom=[1.0, 1.1], kb=8, enter="big", **{"from": 1.15}),
                  I("text", 0, s="1720년 봄", font="hand", size=54, x=760, y=545, color=GRAY, enter="big", **{"from": 1.1}),
                  I("text", 0, s="주식을 팔아", size=60, x=760, y=632, enter="big", **{"from": 1.1}),
                  I("num", 0, v=profit // 10_000, suf="만", size=220, x=740, y=830, color=RED, unit="파운드를 벌었다", us=58, uy=100,
                    enter="big", **{"from": 1.35}),
                  I("stamp", "earn", s="이익", x=472, y=1028, r=66, rot=0.22, color=GREEN),
              ]},
              hook=True, mus="hook", cue={"earn": "벌었습니다."}, shake=[(0.3, 1.0)]),
        pbeat(3.0, "그런데 두 달 뒤,| *두 배 값*에 다시 샀죠.",
              {"kind": "items", "group": "open", "items": [
                  I("tag", 0.05, label=f"4월 {sell}", x=618, y=1020, w=210, h=100, size=46),
                  I("tag", "two", label=f"6월 {buy}", x=840, y=1020, w=200, h=100, size=46, seed=3),
                  I("arrow", "two", x=690, y=1135, to=[752, 1135], bend=-0.4, color=RED),
                  I("sticker", "two", dt=0.25, s=f"×{buy // sell}", x=725, y=1268, size=110),
              ]},
              hook=True, hook_cue="two", cue={"two": "배", "again": "다시"}),
        pbeat(3.2, "만유인력을 밝힌 천재도| 거품 앞에선 *개미*였던 거죠.",
              {"kind": "items", "items": [
                  I("photo", 0.05, img="newton", x=320, y=850, w=300, h=390, rot=0.04, caption="만유인력", fx=0.55, fy=0.3),
                  I("icon", "grav", name="apple", x=330, y=605, s=0.55, enter="drop", dur=0.7),
                  I("bubble", "bub", x=770, y=760, r0=50, r1=180, grow=1.0, label="거품", size=60),
                  I("sticker", "ant", s="= 개미", x=780, y=1040, size=96, color=PINK),
                  I("arrow", "ant", dt=0.2, x=640, y=1130, to=[262, 1262], bend=0.25, color=PINK),
              ]},
              mus="setup", react="shock", cue={"grav": "만유인력을", "bub": "거품", "ant": "개미였던"},
              quip=("ant", "나?!", 0.05)),
        pbeat(4.0, "사실 이 유명한 이야기엔| 잘 알려지지 않은 *반전이 두 개* 있습니다.",
              {"kind": "items", "bg": "cork", "trans": "drop", "items": [
                  I("photo", 0.1, img="hogarth", x=540, y=665, w=420, h=330, rot=-0.02, caption="호가스 〈남해 계획〉 1721",
                    enter="place", hand="bottom"),
                  I("note", "twist", x=310, y=1110, w=280, h=210, rot=-0.06, s="반전 1\n?", size=56),
                  I("note", "twist", dt=0.3, x=770, y=1110, w=280, h=210, rot=0.05, s="반전 2\n?", size=56),
                  I("yarn", "two", x=420, y=855, to=[310, 1022]),
                  I("yarn", "two", dt=0.25, x=660, y=855, to=[770, 1022]),
              ]},
              hook=True, hook_cue="twist", cue={"twist": "반전이", "two": "두"}),
        # ---- 배경: 무역 회사의 진짜 사업 = 나랏빚 → 주가가 높을수록 남는 주식 → 의원 선물 · 대출
        pbeat(5.0, "남해회사는 이름은 무역 회사였지만,| 1720년 진짜 사업은 *나랏빚 바꿔 주기*였습니다.",
              {"kind": "items", "trans": "slide", "items": [
                  I("map", 0, proj={"lon0": -35, "lat0": 25, "kx": 5.2}, hi=[{"iso": "GBR", "t": 0.2, "color": PINK}],
                    pins=[{"lon": -0.1, "lat": 51.5, "t": 0.35, "label": "런던", "size": 48}],
                    routes=[{"pts": [[-2, 50], [-12, 44], [-28, 30], [-48, 18], [-66, 13], [-77, 10]], "t": "trade", "dur": 2.0,
                             "icon": "ship", "is": 0.3}],
                    labels=[{"s": "남쪽 바다", "lon": -70, "lat": -12, "t": "real", "size": 56, "color": PINK}]),
                  I("card", "real", x=700, y=585, w=470, h=150, rot=0.03, s="진짜 사업 = 나랏빚", size=54, color=PINK,
                    enter="place", hand="right"),
              ]},
              cue={"trade": "무역", "real": "진짜"},
              cam=[(0.0, 716, 760, 1.6, 0.01), ("trade", 560, 900, 1.0, 1.3)]),
        pbeat(4.8, "나랏빚 증서를 회사 주식으로 바꿔 주는데,| *주가가 높을수록* 회사엔 주식이 남았죠.",
              {"kind": "items", "trans": "slide", "items": [
                  I("icon", 0.1, name="cert", x=265, y=630, s=1.0, o={"label": "나랏빚 증서", "trim": INK}),
                  I("arrow", "swap", x=430, y=620, to=[630, 620], bend=-0.2, color=PINK),
                  I("icon", "swap", dt=0.2, name="cert", x=800, y=630, s=1.0, o={"label": "남해 주식", "trim": PINK}),
                  I("text", "high", s="같은 빚을 바꿔 줄 때 (예시)", font="hand", size=42, color=GRAY, x=540, y=800),
                  I("text", "high", dt=0.1, s="주가 낮으면", font="hand", size=46, x=230, y=920),
                  *[I("icon", "high", dt=0.2 + 0.07 * i, name="cert", x=410 + i * 108, y=905, s=0.3, enter="pop",
                      o={"label": "주식", "trim": PINK}) for i in range(5)],
                  I("text", "high", dt=0.8, s="주가 높으면", font="hand", size=46, x=230, y=1110),
                  *[I("icon", "high", dt=0.95 + 0.07 * i, name="cert", x=(410, 518, 650, 758, 866)[i], y=1095, s=0.3, enter="pop",
                      o={"label": "주식", "trim": PINK}) for i in range(5)],
                  I("circle", "left", x=758, y=1095, rx=175, ry=72, color=RED),
                  I("text", "left", dt=0.3, s="남는 주식!", font="hand", size=50, color=RED, x=758, y=1215),
              ]},
              cue={"swap": "주식으로", "high": "주가가", "left": "남았죠."}),
        pbeat(4.2, "그래서 주가를 띄우려고| 의원 *27명*과 귀족 6명에게 주식을 *선물*하고,",
              {"kind": "items", "trans": "zoom", "items": [
                  I("text", "mp", s=f"의원 {mps}명", font="hand", size=58, x=540, y=575, color=RED),
                  I("people", 0.1, x=540, y=770, n=mps, cols=9, gap=88, ps=0.34, k=mps, hl="mp", tie=True),
                  *[I("icon", "lord", dt=0.07 * i, name="tophat", x=310 + i * 92, y=1010, s=0.42, enter="pop") for i in range(lords)],
                  I("text", "lord", dt=0.45, s=f"귀족 {lords}명", font="hand", size=50, x=540, y=1110),
                  I("icon", "gift", name="southsea_gift", x=810, y=1170, s=0.75, o={"label": "주식"}, enter="place", hand="right", w=190, h=170),
              ]},
              cue={"mp": "27명과", "lord": "귀족", "gift": "선물하고,"}),
        pbeat(3.8, "남해 주식을 맡기면 돈까지 빌려줬습니다.| 8월까지 *1,120만 파운드* 넘게요.",
              {"kind": "items", "trans": "slide", "items": [
                  I("photo", 0.05, img="ward", x=320, y=700, w=420, h=290, rot=-0.04, caption="교환 골목, 1720 (워드 1847)"),
                  I("speech", "money", dt=0.2, s="빌린 돈으로 또 사자!", size=40, x=600, y=578, tail=[340, 668]),
                  I("icon", "pledge", name="cert", x=230, y=1060, s=0.6, o={"label": "남해 주식", "trim": PINK}),
                  I("arrow", "money", x=330, y=1060, to=[450, 1060], bend=-0.3, color=INK),
                  I("icon", "money", dt=0.15, name="moneybag", x=540, y=1050, s=0.75, o={"sym": "£"}, enter="drop"),
                  I("num", "big", v0=0, v=lent // 10_000, suf="만", roll=0.7, size=128, x=775, y=760, color=RED, unit="파운드 넘게", us=56, uy=88,
                    enter="slam"),
                  I("stamp", "big", dt=0.6, s="대출", x=800, y=1060, r=80, rot=-0.18),
              ]},
              hook=True, hook_cue="big", cue={"pledge": "남해", "money": "돈까지", "big": "1,120만"}),
        # ---- 그래프: 반년 만에 7배 → 뉴턴 4월 매도 → 6월 재매수 → 8월 청약 → 9월 폭락
        pbeat(4.4, "주가는 1월 *128파운드*에서| 7월 *950파운드*까지, 반년 만에 *7배*.",
              {"kind": "items", "group": "chart", "trans": "page", "items": [
                  I("chart", 0.1, t2="peak", data=pts("1720-01-01", "1720-07-01"), fill="rgba(198,75,95,0.10)", tip={"dec": 0},
                    label="남해회사 주가 (파운드, 1720년)",
                    marks=[{"x": year("1720-01-01"), "label": f"{jan}", "dy": -44, "dx": 30, "t": 0.15},
                           {"x": year("1720-07-01"), "label": f"{peak}", "dy": -44, "t": "peak"}], **ax),
                  I("sticker", "seven", s=f"{int(times)}배!", x=800, y=640, size=110),
              ]},
              hook=True, hook_cue="seven", mus="build1", cue={"peak": "950파운드까지,", "seven": "7배."}),
        pbeat(3.8, "뉴턴은 4월, 350파운드쯤에| 몽땅 팔아 *2만 파운드*를 남겼고,",
              {"kind": "items", "group": "chart", "items": [
                  I("pin", "apr", x=_px(apr[0]), y=_py(apr[1]), color=GREEN),
                  I("img", "apr", dt=0.15, img="newton", x=232, y=880, w=118, h=118, round=True, zoom=[2.1], fx=0.55, fy=0.33),
                  I("arrow", "apr", dt=0.25, x=270, y=935, to=[_px(apr[0]) - 18, _py(apr[1]) - 14], bend=0.2, color=GREEN, width=5),
                  I("text", "apr", dt=0.3, s="뉴턴, 몽땅 매도", font="hand", size=46, color=GREEN, x=_px(apr[0]) + 140, y=_py(apr[1]) + 64),
                  I("sticker", "gain", s="+2만 파운드", x=495, y=1160, size=66, color=GREEN),
              ]},
              cue={"apr": "4월,", "gain": "2만"}, cam=[("apr", 470, 950, 1.25, 0.8)]),
        pbeat(2.6, "6월엔 *700파운드*에 다시 샀습니다.",
              {"kind": "items", "group": "chart", "items": [
                  I("pin", "jun", x=_px(jun[0]), y=_py(jun[1]), color=RED),
                  I("text", "jun", dt=0.2, s=f"다시 매수 {buy}", font="hand", size=46, color=RED, x=_px(jun[0]) - 130, y=_py(jun[1]) - 26),
                  I("sticker", "again", s="×2", x=830, y=850, size=100, out="end", leave="fade"),
              ]},
              cue={"jun": "700파운드에", "again": "다시"}, cam=[("jun", 520, 860, 1.3, 0.7)]),
        pbeat(4.4, "8월엔 시세가 750파운드쯤인데| *1,000파운드*짜리 청약까지 넣었죠.",
              {"kind": "items", "group": "chart", "items": [
                  I("card", 0.05, x=640, y=880, w=540, h=420, rot=0.03, lines=True, enter="place", hand="right", leave="fly", out="in", odt=0.7, fly="right",
                    text=[{"s": "제4차 청약서 · 1720년 8월", "y": -140, "font": "serif", "size": 40}]),
                  I("text", "mkt", s=f"시세 {mkt_aug}", size=58, x=640, y=840, enter="type", out="in", odt=0.7, leave="fly", fly="right", rot=0.03),
                  I("text", "sub", s=f"청약가 {sub:,}", size=66, color=RED, x=640, y=950, enter="type", out="in", odt=0.7, leave="fly", fly="right", rot=0.03),
                  I("stamp", "in", s="최대 한도", x=790, y=1035, r=82, rot=-0.18, out="in", odt=0.7, leave="fly", fly="right"),
              ]},
              mus="stop", mus_cue="sub", cue={"mkt": "750파운드쯤인데", "sub": "1,000파운드짜리", "in": "넣었죠."},
              cam=[(0.0, 560, 900, 1.0, 0.6)], quip=("mkt", "또 사?!", 0.2)),
        pbeat(3.4, "그리고 9월, 주가는 *300파운드*로 무너졌습니다.",
              {"kind": "items", "group": "chart", "items": [
                  I("chart", 0.05, t2="crash", data=pts("1720-07-01", "1720-09-26"), color=RED, width=8, tip={"dec": 0},
                    marks=[{"x": year(sep[0]), "label": f"{crash}", "dy": 58, "t": "crash"}],
                    **{**ax, "xt": [], "yt": []}),
                  I("dust", "crash", x=_px(sep[0]), y=_py(sep[1]), power=1.2),
                  I("stamp", "fall", s="폭락", x=830, y=870, r=100, rot=-0.15),
              ]},
              hook=True, hook_cue="crash", mus="drop", mus_cue="crash", react="sad", shake=[("fall", 0.9)],
              cue={"crash": "300파운드로", "fall": "무너졌습니다."}),
        # ---- 잃은 돈: 최소 1만, 조카딸 말로는 2만 → 조폐국 수입 10배 · 중산층 100배
        pbeat(3.6, "뉴턴이 잃은 돈은 최소 1만 파운드,| 조카딸 말로는 *2만 파운드*.",
              {"kind": "items", "trans": "crumple", "items": [
                  I("photo", 0.05, img="newton", x=290, y=820, w=330, h=440, rot=-0.06, caption="1721년, 빈손", fx=0.55, fy=0.3),
                  I("text", "min", s="최소", font="hand", size=58, color=GRAY, x=760, y=590),
                  I("text", "min", dt=0.1, s=f"{loss_min // 10_000}만 파운드", size=100, x=760, y=715, out="niece2", leave="poof"),
                  I("text", "niece2", s=f"{loss_niece // 10_000}만 파운드", size=112, color=RED, x=760, y=715, enter="slam"),
                  I("icon", "niece", name="person", x=830, y=1070, s=0.8, o={"fill": "rgba(198,75,95,0.25)"}),
                  I("text", "niece", dt=0.2, s="조카딸", font="hand", size=46, x=830, y=1215),
                  I("speech", "niece", dt=0.35, s="2만 파운드\n잃으셨대요", size=48, x=640, y=930, tail=[790, 1010]),
              ]},
              react="sad", cue={"min": "최소", "niece": "조카딸", "niece2": "2만"}),
        pbeat(4.4, "2만 파운드면 조폐국 1년 수입의 *10배*,| 중산층 1년 수입의 *100배*입니다.",
              {"kind": "items", "trans": "slide", "items": [
                  I("text", 0.1, s=f"조폐국 1년 수입 ({mint:,}파운드 남짓)", font="hand", size=44, x=540, y=570),
                  *[I("icon", 0.35 + 0.12 * i, name="coin", x=150 + i * 87, y=690, s=0.62, o={"sym": "£", "size": 56}, enter="pop")
                    for i in range(loss_niece // mint)],
                  I("num", "mint", v=loss_niece // mint, pre="×", size=120, color=RED, x=540, y=870, enter="slam"),
                  I("text", "mid", s=f"중산층 1년 수입 ({middle}파운드)", font="hand", size=44, x=540, y=990),
                  I("icon", "mid", dt=0.15, name="house", x=360, y=1150, s=0.75),
                  I("num", "hund", v=loss_niece // middle, pre="×", size=140, color=RED, x=660, y=1190, enter="slam"),
              ]},
              cue={"mint": "10배,", "mid": "중산층", "hund": "100배입니다."}),
        # ---- 반전 1: 그 명언은 원래 그런 말이 아니었다
        pbeat(3.6, "첫 번째 반전.| 뉴턴의 그 명언, *원래 그런 말이 아니었습니다*.",
              {"kind": "items", "dark": True, "trans": "tear", "items": [
                  I("text", 0.15, s="반전 1", font="hand", size=76, color=CHALK, x=540, y=565),
                  I("text", 0.35, s="뉴턴의 그 유명한 명언", size=70, color=CHALK, x=540, y=700, enter="wipe", w=980),
                  I("text", "orig", s="원래 그런 말이 아니었다", size=80, color="#ffffff", x=540, y=840, enter="wipe", w=1000, maxW=960),
                  I("marker", "orig", dt=0.45, x=540, y=870, w=880, color=PINK, width=9, ma=0.9),
                  I("photo", 0.5, img="newton", x=540, y=1135, w=200, h=250, rot=0.05, fx=0.55, fy=0.3),
                  I("sticker", "orig", dt=0.6, s="?!", x=700, y=1060, size=100, color="#ff6b6b"),
              ]},
              hook=True, hook_cue="orig", mus="drop", mus_cue="orig", react="think", cue={"orig": "원래"}),
        pbeat(5.2, "'천체의 움직임은 계산해도| 인간의 광기는 계산 못 한다.'| 보통 *폭락 뒤 한탄*으로 알려졌죠.",
              {"kind": "items", "trans": "page", "film": True, "items": [
                  I("photo", 0.05, img="newton", x=320, y=880, w=420, h=560, rot=-0.03, caption="아이작 뉴턴", fx=0.55, fy=0.3,
                    zoom=[1.0, 1.12], kb=6),
                  I("speech", 0.3, s="천체의 움직임은\n계산해도\n인간의 광기는\n계산 못 한다", size=46, x=765, y=690, tail=[392, 842]),
                  I("text", "crash", s="폭락 뒤의 한탄?", font="hand", size=56, color=RED, x=760, y=1050),
                  I("underline", "crash", dt=0.3, x=760, y=1075, w=330, color=RED),
              ]},
              mus="tension", cue={"crash": "폭락"}, cam=[(0.5, 470, 860, 1.08, 3.0)]),
        pbeat(4.6, "그런데 가장 오래된 기록엔| *천체* 얘기가 없고,| 주가가 *오르던 때* 한 말이었어요.",
              {"kind": "items", "bg": "desk", "trans": "slide", "items": [
                  I("card", 0.05, x=540, y=820, w=760, h=440, rot=-0.02, lines=True, enter="place", hand="bottom", tape=False,
                    text=[{"s": "스펜스의 메모 · 1756년", "y": -160, "size": 42, "color": GRAY}]),
                  I("text", "old", s="'사람들의 광기는", size=58, x=540, y=780, enter="type", rot=-0.02, color=INK),
                  I("text", "old", dt=0.85, s="계산할 수 없다'", size=58, x=540, y=870, enter="type", rot=-0.02, color=INK),
                  I("text", "sky", s="'천체' 이야기 없음", font="hand", size=54, color=RED, x=540, y=980, rot=-0.02),
                  I("circle", "sky", dt=0.25, x=540, y=962, rx=220, ry=52, color=RED),
                  I("icon", "up", name="arrowUp", x=330, y=1150, s=0.45),
                  I("stamp", "up", dt=0.2, s="오르던 중", x=620, y=1150, r=92, rot=-0.12),
              ]},
              mus="build1", mus_cue="sky", cue={"old": "기록엔", "sky": "천체", "up": "오르던"}),
        pbeat(3.4, "거품을 알아보고 팔았던 천재도| 결국 *두 배 값*에 다시 들어간 거죠.",
              {"kind": "items", "trans": "slide", "items": [
                  I("photo", 0.05, img="newton", x=310, y=840, w=360, h=470, rot=0.04, caption="아이작 뉴턴", fx=0.55, fy=0.3),
                  I("text", 0.2, s="알고 팔았는데…", font="hand", size=58, x=760, y=600),
                  I("num", "two", v=2, pre="×", size=190, color=RED, x=760, y=830, enter="slam"),
                  I("sticker", "again", s="또 샀다!", x=760, y=1040, size=84, color=PINK),
              ]},
              cue={"two": "배", "again": "다시"}, quip=("two", "알면서?!", 0.05)),
        # ---- 반전 2: 거품을 막는 법이 거품을 지켰다
        pbeat(3.4, "두 번째 반전.| 거품을 막는 법이| 오히려 *거품을 지켰습니다*.",
              {"kind": "items", "dark": True, "trans": "tear", "items": [
                  I("text", 0.15, s="반전 2", font="hand", size=76, color=CHALK, x=540, y=565),
                  I("text", "law", s="거품을 막는 법이", size=74, color=CHALK, x=540, y=700, enter="wipe", w=980),
                  I("text", "inv", s="오히려 거품을 지켰다", size=82, color="#ffffff", x=540, y=840, enter="wipe", w=1000, maxW=960),
                  I("marker", "inv", dt=0.45, x=540, y=870, w=820, color=PINK, width=9, ma=0.9),
                  I("photo", "law", dt=0.2, img="folly", x=330, y=1135, w=210, h=250, rot=-0.05, caption="1720 풍자화"),
                  I("speech", "inv", dt=0.45, s="주식 사세요~", size=40, x=505, y=985, tail=[372, 1080]),
                  I("bubble", "inv", x=730, y=1120, r0=40, r1=130, grow=0.9, label="거품", size=48),
              ]},
              hook=True, hook_cue="inv", mus="stop", cue={"law": "법이", "inv": "오히려"}),
        pbeat(5.0, "1720년 6월 '거품법'은| 허가 없는 회사를 *금지*했는데,| 사실상 *남해회사를 위한 법*이었죠.",
              {"kind": "items", "trans": "drop", "items": [
                  I("icon", 0.15, name="southsea_scroll", x=300, y=820, s=0.95, o={"label": "거품법", "sub": "1720. 6"},
                    enter="place", hand="left", w=330, h=420),
                  *[I("card", "ban", dt=0.15 * i, x=720, y=590 + i * 150, w=300, h=110, rot=(-0.04, 0.03, -0.02)[i], s="무허가 회사",
                      size=42, seed=11 + i) for i in range(3)],
                  *[I("stamp", "ban", dt=0.45 + 0.15 * i, s="금지", x=878, y=600 + i * 150, r=52, rot=-0.2) for i in range(3)],
                  I("icon", "ssc", name="cert", x=730, y=1140, s=0.62, o={"label": "남해회사", "trim": PINK}),
                  I("arrow", "ssc", dt=0.25, x=430, y=1040, to=[610, 1135], bend=0.3, color=RED),
                  I("text", "ssc", dt=0.5, s="누구 좋으라고?", font="hand", size=50, color=RED, x=520, y=1268),
              ]},
              cue={"ban": "금지했는데,", "ssc": "남해회사를"}),
        pbeat(5.2, "8월엔 남해회사 이사들이| 경쟁 회사들을 *고발*했는데,| 이게 폭락의 *주범*으로 꼽힙니다.",
              {"kind": "items", "bg": "cork", "trans": "slide", "items": [
                  I("card", 0.1, x=290, y=600, w=330, h=130, rot=-0.04, s="남해회사 이사들", size=44, seed=21),
                  I("card", "rival", x=790, y=600, w=300, h=130, rot=0.04, s="경쟁 회사들", size=44, seed=22),
                  I("clip", "sue", x=540, y=860, w=420, h=250, rot=-0.02, mast="고발장", date="1720년 8월", head="면허 위반!", hs=58),
                  I("yarn", "sue", dt=0.3, x=330, y=640, to=[470, 760]),
                  I("yarn", "sue", dt=0.55, x=610, y=760, to=[760, 640]),
                  I("card", "crash", x=540, y=1150, w=300, h=130, rot=0.03, s="주가 폭락", size=52, color=RED, seed=23),
                  I("yarn", "crash", dt=0.2, x=540, y=985, to=[540, 1088]),
                  I("stamp", "main", s="주범", x=790, y=1150, r=88, rot=-0.18),
              ]},
              hook=True, hook_cue="main", mus="build2", mus_extra=[("drop", "main")],
              cue={"rival": "경쟁", "sue": "고발했는데,", "crash": "폭락의", "main": "주범으로"},
              cam=[(0.0, 420, 700, 1.22, 0.01), ("rival", 660, 720, 1.22, 0.7), ("crash", 540, 920, 1.0, 0.8)]),
        pbeat(3.0, "경쟁자를 치려다| *자기 주가*까지 무너뜨린 셈이죠.",
              {"kind": "items", "trans": "crumple", "items": [
                  I("icon", 0.05, name="cert", x=290, y=780, s=0.8, o={"label": "남해회사", "trim": PINK}),
                  I("card", 0.1, x=790, y=780, w=290, h=130, rot=0.04, s="경쟁 회사", size=46),
                  I("arrow", 0.25, x=420, y=730, to=[640, 730], bend=-0.25, color=RED),
                  I("arrow", "self", x=760, y=880, to=[330, 905], bend=0.55, color=RED, width=8),
                  I("dust", "self", dt=0.45, x=290, y=780, power=1.2),
                  I("icon", "self", dt=0.4, name="chart", x=290, y=1100, s=0.75, o={"down": True}),
                  I("sticker", "self", dt=0.5, s="부메랑!", x=650, y=1110, size=96),
              ]},
              react="shock", cue={"self": "자기"}, shake=[("self", 0.6)]),
        # ---- 덤: 일찍 판 사람 · 1년 내내 들고 있었다면
        pbeat(4.6, "반면 일찍 판 토머스 가이는| 약 *17만 5천 파운드*를 벌어| 지금도 있는 *병원*을 세웠죠.",
              {"kind": "items", "trans": "page", "items": [
                  I("icon", 0.1, name="person", x=290, y=760, s=1.0, o={"hat": True, "fill": "rgba(95,138,75,0.25)"}),
                  I("text", 0.3, s="토머스 가이", font="hand", size=50, x=290, y=930),
                  I("text", "early", s="4~6월에 팔아서", font="hand", size=46, color=GRAY, x=730, y=570),
                  I("text", "gain", s="17만 5천 파운드", size=84, color=GREEN, x=730, y=680, enter="slam", maxW=520),
                  I("icon", "hosp", name="southsea_hospital", x=700, y=1010, s=0.9, o={"label": "GUY'S HOSPITAL", "size": 28},
                    enter="place", hand="bottom", w=340, h=270),
                  I("text", "hosp", dt=0.5, s="가이 병원 (런던)", font="hand", size=46, x=700, y=1215),
              ]},
              hook=True, hook_cue="gain", react="happy", cue={"early": "일찍", "gain": "17만", "hosp": "병원을"},
              quip=("gain", "부럽다…", 0.3)),
        pbeat(4.0, "그리고 1720년 내내 들고만 있었어도| 결과는 *56% 수익*이었어요.",
              {"kind": "items", "trans": "slide", "items": [
                  I("chart", 0.1, t2="hold", box=[170, 610, 910, 1090], xr=list(XR), yr=list(YR), data=pts("1720-01-01", "1720-12-31"),
                    fill="rgba(35,54,94,0.08)", ts=34,
                    xt=[[year("1720-01-01"), "1월"], [year("1720-07-01"), "7월"], [year("1720-12-31"), "12월"]],
                    yt=[[500, "500"], [1000, "1,000"]],
                    marks=[{"x": year("1720-01-01"), "label": f"{jan}", "dy": -44, "dx": 30, "t": 0.15},
                           {"x": year("1720-12-31"), "label": f"{dec}", "dy": -44, "dx": -24, "t": "hold"}]),
                  I("span", "ret", x=540, y=1232, w=740, label=f"+{year_ret}%", size=70, color=GREEN),
                  I("text", 0.2, s="1년 내내 들고만 있었다면?", font="hand", size=50, x=560, y=560),
              ]},
              cue={"hold": "있었어도", "ret": "56%"}),
        pbeat(3.6, "뉴턴을 무너뜨린 건 계산이 아니라| *두 번째 매수*였던 셈이죠.",
              {"kind": "items", "trans": "slide", "items": [
                  I("photo", 0.05, img="newton", x=290, y=830, w=330, h=440, rot=-0.05, caption="아이작 뉴턴", fx=0.55, fy=0.3),
                  I("card", "calc", x=760, y=640, w=380, h=130, rot=-0.03, s="1차 · 4월 매도", size=48, color=GREEN, seed=31),
                  I("card", "second", x=760, y=860, w=380, h=130, rot=0.03, s="2차 · 6월 재매수", size=48, color=RED, seed=32),
                  I("circle", "buy", x=760, y=860, rx=225, ry=90, color=RED),
                  I("stamp", "buy", dt=0.35, s="패인", x=790, y=1080, r=82, rot=-0.2),
              ]},
              cue={"calc": "계산이", "second": "두", "buy": "매수였던"}),
        pbeat(5.0, "뉴턴은 왜 다시 샀을까요?| *A는 욕심, B는 남들 따라*.| 댓글로 골라 주세요!",
              {"kind": "ab", "trans": "drop", "q": "뉴턴은 왜 다시 샀을까?", "a": "욕심", "b": "남들\n따라",
               "foot": "댓글로 A, B 골라 주세요!"},
              mus="outro", react="point", cue={"a": "A는", "b": "B는", "foot": "댓글로"}),
    ]
    yt_title = f"천재 뉴턴도 개미였다, {profit // 10_000}만 파운드 벌고 두 배 값에 다시 산 남해 거품"
    desc = (
        f"1720년 영국 남해회사 주식 거품에 천재 뉴턴도 휘말렸습니다. 4월에 팔아 약 {profit:,}파운드를 벌었지만, "
        f"두 달 뒤 두 배 값에 다시 사고 8월엔 {sub:,}파운드짜리 청약까지 넣었다가 번 돈을 모두 잃고 더 잃었습니다. "
        "그런데 이 유명한 이야기에는 반전이 두 개 있습니다. 뉴턴의 '광기' 명언은 폭락 뒤가 아니라 주가가 오르던 때 한 말이었고 "
        "'천체' 이야기는 훗날 붙었습니다. 그리고 거품을 막겠다던 거품법은 사실상 남해회사를 위한 법이었습니다.\n\n"
        "뉴턴은 왜 다시 샀을까요? A 욕심 vs B 남들 따라, 댓글로 골라 주세요.\n\n"
        "자료 (확인한 숫자, 날짜는 당시 영국 율리우스력, 주가는 액면 100파운드당 파운드)\n"
        f"- 남해회사 주가: 1월 1일 {jan}, 4월 22일 340, 6월 14일 약 {buy}, 7월 1일 {peak}(선물 가격, 최고), 9월 26일 {crash}, "
        f"12월 31일 {dec} (Castaing 〈Course of the Exchange〉, Larry Neal 《The Rise of Financial Capitalism》 1990, pp.101·111–112)\n"
        f"- 반년 만에 {times:.1f}배 ({jan} → {peak}), 1720년 내내 보유했다면 +{year_ret}% ({jan} → {dec}) (Neal 1990)\n"
        f"- 뉴턴: 4월 19·23일 약 {sell}에 모두 팔아 약 {profit:,}파운드 이익, 6월 14일 약 {buy}에 재매수, "
        f"8월 24일 제4차 청약(100당 {sub:,}파운드, 당시 시세 약 {mkt_aug})에 최대 한도로 신청, 번 돈을 모두 잃고 더 잃음 "
        "(Andrew Odlyzko, 'Newton's financial misadventures in the South Sea Bubble', Notes and Records 73(1), 2019; Physics Today 2020년 7월)\n"
        f"- 잃은 돈: 보수적으로 {loss_min:,}파운드 이상(Odlyzko 2019). '{loss_niece:,}파운드'는 조카딸의 말로, "
        "1797년 윌리엄 수어드가 처음 기록\n"
        f"- 조폐국 수입 연 {mint:,}파운드 남짓(Odlyzko 2019), 넉넉한 중산층 연 {middle}파운드(Temin & Voth 2004, American Economic Review)\n"
        "- 나랏빚을 남해회사 주식으로 바꿔 주는 계획(2월 1일 750만 파운드 넘게 입찰): 주가가 높을수록 회사에 남는 주식이 많음 "
        "(Neal 1990, Temin & Voth 2004). 주식 그림의 장 수는 이해를 돕는 예시\n"
        f"- 의원 {mps}명·귀족 {lords}명 등에게 주식 옵션 같은 선물(Temin & Voth 2004), "
        f"8월 1일까지 자기 주식을 맡고 빌려준 돈 {lent:,}파운드 넘게(Neal 1990)\n"
        "- '광기' 발언: 스펜스의 메모(1756년, 1820년 출간, p.368) — 남해 주가가 계속 오르겠냐는 물음에 "
        "'사람들의 광기는 계산할 수 없다'고 답함. '천체' 부분은 훗날 덧붙여짐(Odlyzko 2019, Wikiquote)\n"
        "- 거품법(6 Geo. 1 c. 18): 1720년 6월 11일 승인, 허가 없는 주식회사 금지, 1825년까지 유지(위키백과 Bubble Act 1720). "
        "'남해회사를 위한 특수 이익 입법'(Ron Harris 1994, Journal of Economic History)\n"
        "- 1720년 8월 경쟁 회사 고발: 남해회사 이사들이 시작(Neal 1990), 폭락의 주범(Frehen·Goetzmann·Rouwenhorst 2009, NBER w15332)\n"
        f"- 토머스 가이: 4~6월에 팔아 약 {guy:,}파운드를 벌고 가이 병원을 세움(Odlyzko 2019)\n"
        "- '무슨 사업인지 비밀인 회사' 이야기는 실제로 있었는지 확인되지 않아 다루지 않음(Odlyzko)\n"
        "- 그림(모두 퍼블릭 도메인): 고드프리 크넬러 원작 〈아이작 뉴턴〉(1689, 사본, 위키미디어 공용), "
        "윌리엄 호가스 〈남해 계획〉(1721, 메트로폴리탄 미술관 오픈 액세스), "
        "에드워드 매슈 워드 〈남해 거품, 1720년 교환 골목〉(1847, 테이트, 위키미디어 공용), "
        "네덜란드 풍자 판화(1720, 하버드 베이커 도서관, 위키미디어 공용)\n"
        "- 지도: Natural Earth (퍼블릭 도메인)\n\n"
        "#남해거품 #뉴턴 #경제사 #거품 #주식 #투자 #경제상식 #쇼츠"
    )
    return {"key": "southsea", "file": "KR_paper_07_southsea", "yt_title": yt_title, "desc": desc,
            "title": [f"뉴턴, *{profit // 10_000}만 파운드* 벌고", "*두 배 값*에 다시 샀다"],
            "images": {"newton": "assets/img/newton_kneller.jpg", "hogarth": "assets/img/hogarth_southsea.png",
                       "ward": "assets/img/ward_southsea.jpg", "folly": "assets/img/bubble_folly.jpg"},
            "geo": "assets/geo/world.json", "beats": beats, "mood": "paper", "voice": VOICE, "tempo": TEMPO, "style": "collage"}


EPISODE = {"southsea": southsea}
