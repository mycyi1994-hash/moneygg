"""오픈AI 편 화면 — 담당 B: 비트 37~84 (2장 '믿음의 시작' + 3장 '크기의 법칙').

3장 = 이 편의 기술 설명: 휴대폰 자판 예시 하나를 끝까지 · 손잡이 세 개 · 선형 눈금의 곡선이 로그 눈금에서 곧은 직선으로 ·
GPT 막대·계산 계단(에포크 AI 추정, CC BY) · 친칠라 대 고퍼. 개념마다 손에 잡히는 그림 하나.
숫자: 학습 계산(FLOP, Epoch AI Notable AI Models) GPT-1 1.76e19 · GPT-2 1.92e21 · GPT-3 3.14e23 · GPT-4 2.1e25(추정) → GPT-1 = 1 로 나눔.
"""

from __future__ import annotations

import math

from ._kit import I, chapter, kin, scard
from ._oa import INK, NAVY, RED, GRAY, YEL, V, card, credit, date, icon, knobs, num, phone, pic, text, win
from ._oa_assets import IMAGES as _IMAGES

# 새 실물 사진 (메인이 _oa_assets._LOCAL 로 옮기고 설명란 크레딧 'Photo: Fritzchens Fritz, CC0' 추가)
_IMAGES.setdefault("gtx580", "assets/img/oa_p_gtx580.jpg")   # 위키미디어 공용 GF110 GeForce GTX 580 DSC04152 (CC0)

G1, G2, G3, G4 = 1.7578125e19, 1.92e21, 3.14e23, 2.1e25          # 학습 계산 (FLOP) — 에포크 AI
R2, R3, R4 = G2 / G1, G3 / G1, G4 / G1                            # 약 109 · 17,863 · 119만
assert 100 < R2 < 120 and 17_000 < R3 < 18_500 and 1_000_000 < R4 < 1_300_000      # 'GPT-1에서 GPT-4까지 약 100만 배'


def q2(t, en, ko, src, x=960, y=440, w=1240, **kw) -> dict:
    """인용 카드 (보조 글도 48px 이상): 영어 원문 · 한국어(크게) · 출처."""
    rows = [(en, 44, "serif", NAVY), (ko, 60, "serif", INK), (src, 48, "hand", GRAY)]
    return scard(t, x, y, w, round(sum(r[1] * 1.22 for r in rows) + 100), rows, **kw)


def chap(kicker: str, head: str, sub: str, out: float = 1.9) -> list[dict]:
    """칠판 장 표지 — out 초에 사라지고 같은 비트의 본 화면이 이어짐."""
    items = chapter(kicker, head, sub)
    for it in items:
        it["out"], it["odur"] = out, 0.35
    return items


def loglin(x0: float, y0: float, x1: float, y1: float, x: float) -> float:
    """로그 y 직선 (x0,y0)–(x1,y1) 위의 x 에서의 y."""
    a, b = math.log10(y0), math.log10(y1)
    return 10 ** (a + (b - a) * (x - x0) / (x1 - x0))


def cxy(box, xr, yr, x, y, log=True) -> list[float]:
    """그래프 조각(chart) 안의 (x, y) 값이 패널 어디에 그려지는지 (paper_kinds.js D.chart 와 같은 식)."""
    f = math.log10 if log else (lambda v: v)
    x0, y0, x1, y1 = box
    return [round(x0 + (x - xr[0]) / (xr[1] - xr[0]) * (x1 - x0), 1),
            round(y1 - (f(y) - f(yr[0])) / (f(yr[1]) - f(yr[0])) * (y1 - y0), 1)]


DEC = {"xr": [0, 7], "yr": [0.3, 5], "log": True,
       "xt": [[0, "1"], [2, "100"], [4, "1만"], [6, "100만"]], "yt": [[0.5, "0.5"], [1, "1"], [2, "2"], [4, "4"]], "ts": 44}

VIS: dict[int, dict] = {}


def add(i: int, items: list, kw: dict | None = None, **vkw) -> None:
    VIS[i] = {"vis": V(items, **vkw), "kw": kw or {}}


# ==================================================================== 2장 · 믿음의 시작
# 강조 규칙(3인 평가 반영): 빨간 상자 강조(*…*)는 30초에 1번 이하 — 38·45·50·57·69·73·80 만. 빨간 도장은 쓰지 않음.
# 동그라미·밑줄은 글자·얼굴 바깥에만. 수츠케버 사진은 k=42 한 번. 단체 사진 속 인물은 화살표 + 이름.
CHALK = "#f1eee4"

add(37, [*chap("2장", "믿음의 시작", "2014 · 실리콘밸리"),
         pic(2.0, "altman09", 600, 430, 450, 540, cap="2009년의 샘 올트먼", rot=-0.03),
         q2(2.3, "Sam Altman for President", "Y콤비네이터의 새 사장, 샘 올트먼", "폴 그레이엄 블로그 · 2014.2.21", x=1290, y=340, w=900),
         card("yc", "폴 그레이엄 · Y콤비네이터 창업자", 1290, 590, w=680, h=110, size=48, font="sans", color=INK, dt=0.4),
         text("young", "젊은 창업자", 1150, 750, size=68, font="serif", color=CHALK),
         I("card", "pres", x=1600, y=750, w=300, h=110, rot=-0.04, fill="#f6e27c", text=[{"s": "새 사장", "y": 18, "size": 58, "font": "hand", "color": INK}]),
         credit(2.0, "Photo: Phil Glockner, CC BY 2.0")],
    {"cue": {"yc": "Y콤비네이터를", "young": "젊은", "pres": "새"}, "sfx": [{"at": 0.05, "type": "chalk", "gain": 0.4}]}, dark=True, trans="tear")

_ICO38 = ["rocket", "computer", "phone", "lightbulb", "chart"]
add(38, [*[icon(round(0.3 + 0.18 * j, 2), nm, 1180 + (j % 3) * 260, 330 + (j // 3) * 230, 0.95, enter="pop", out="blog", odur=0.3)
           for j, nm in enumerate(_ICO38)],
         text("q38", "?", 130, 230, size=150, color=RED, enter="slam"),
         kin("사람처럼 / 생각하는 기계", "man", x=480, y=320, size=78, maxW=580),
         kin("*AGI*", "agi", x=480, y=580, size=160),
         text("agi", "범용 인공지능", 480, 760, size=58, font="hand", color=NAVY, dt=0.3),
         scard("blog", 1390, 440, 900, 470, [("probably the greatest threat to", 44, "serif", NAVY),
                                             ("the continued existence of humanity", 44, "serif", NAVY),
                                             ("사람을 뛰어넘는 기계 지능은", 56, "serif", INK),
                                             ("아마 인류 존속의 가장 큰 위협", 56, "serif", INK),
                                             ("샘 올트먼 블로그 '기계 지능'", 48, "hand", GRAY)], rot=0.01),
         I("marker", "threat", x=1390, y=420, w=760, color=YEL, ma=0.45, width=38)],
    {"cue": {"q38": "기계,", "man": "사람처럼", "agi": "AGI", "blog": "블로그에는", "threat": "위협일"}}, trans="slide")

add(39, [I("card", 0, x=980, y=470, w=1180, h=430, rot=-0.01, enter="place",
           text=[{"s": "오픈AI 블로그", "y": -120, "size": 50, "font": "hand", "color": NAVY},
                 {"s": "Introducing OpenAI", "y": 20, "size": 104, "font": "serif", "color": INK},
                 {"s": "2015년 12월 11일", "y": 130, "size": 52, "font": "sans", "color": NAVY}]),
         I("card", 0.35, x=430, y=210, w=330, h=120, rot=-0.04, fill="#f6e27c", text=[{"s": "2015.12.11", "y": 18, "size": 56, "font": "hand", "color": INK}]),
         icon("open", "flag", 1500, 230, 1.1, enter="pop"),
         I("sweep", "open", x=980, y=470, w=1180, h=430, dur=0.9, dt=0.3),
         text("chang", "창립 글은 이렇게 시작한다", 980, 790, size=58, font="hand", color=NAVY)],
    {"cue": {"chang": "창립", "open": "문을"}}, trans="drop")

add(40, [scard(0, 960, 490, 1560, 360, [("unconstrained by a need to generate financial return", 44, "serif", NAVY),
                                      ("재정적 이익을 낼 필요에 얽매이지 않고,", 60, "serif", INK),
                                      ("인류 전체에 가장 이로운 방향으로", 60, "serif", INK),
                                      ("오픈AI 창립 글 · 2015.12.11", 48, "hand", GRAY)]),
         I("marker", "fin", x=960, y=452, w=1060, color=YEL, ma=0.45, width=40),
         I("marker", "res", x=960, y=525, w=880, color=YEL, ma=0.45, width=40),
         card("np", "비영리 연구 회사", 560, 210, w=540, h=130, size=58, font="serif", color=RED, rot=-0.03)],
    {"cue": {"res": "인류", "np": "비영리", "fin": "재정적"}}, trans="page")

add(41, [card(0, "샘 올트먼", 400, 420, w=420, h=140, size=66, font="serif", color=INK, rot=-0.03),
         text(0.2, "Y콤비네이터 사장", 400, 540, size=50, font="hand", color=NAVY),
         pic(0.3, "musk", 930, 470, 600, 400, cap="2015.8 'AI 위험' 토론", rot=0.025, zoom=[3.3, 3.5], fx=0.555, fy=0.53),
         card(0.6, "공동 의장", 930, 245, w=360, h=110, size=56, font="serif", color=RED, rot=-0.03),
         text(0.9, "일론 머스크", 1250, 300, size=54, font="serif", color=RED, stroke="rgba(251,248,241,0.92)"),
         I("arrow", 1.1, x=1140, y=325, to=[995, 378], color=RED, width=7),
         text("co", "공동 창업자들", 1560, 220, size=58, font="hand", color=NAVY),
         num("bil", 10, 1560, 420, size=104, suf="억 달러"),
         text("bil", "합쳐서 약속", 1560, 530, size=58, font="hand", color=NAVY, dt=0.2),
         card("brock", "브록먼 · 호프먼 · 틸 등", 1580, 670, w=480, h=110, size=46, font="sans"),
         I("underline", "reid", x=1580, y=738, w=400, color=RED, width=6),
         credit(0, "Photo: Robbie Shade, CC BY 2.0")],
    {"cue": {"co": "머스크와", "reid": "리드", "bil": "10억", "brock": "그레그"}}, trans="slide")

add(42, [pic(0, "sutskever", 700, 420, 860, 640, cap="2014년 스탠퍼드 패널 (당시 구글 브레인)", zoom=[1.0, 1.05]),
         card("ilya", "수츠케버", 980, 230, w=280, h=96, size=50, font="serif", color=RED, rot=0.02),
         I("arrow", "ilya", x=930, y=285, to=[800, 435], color=RED, width=8, dt=0.2),
         card(0.3, "공동 창업자 · 연구 책임", 1490, 300, w=560, h=130, size=48, font="serif", color=NAVY),
         text("ilya", "일리야 수츠케버", 1490, 480, size=76),
         text("google", "당시 구글 브레인", 1490, 580, size=56, font="hand", color=NAVY),
         credit(0, "Photo: Steve Jurvetson, CC BY 2.0")],
    {"cue": {"ilya": "일리야", "google": "구글에"}}, trans="zoom")

add(43, [card(0, "일리야 수츠케버", 960, 440, w=560, h=170, size=72, font="serif", color=INK),
         kin("3년 전 · 2012", 0.3, x=960, y=690, size=110, out="alexnet"),
         text("toronto", "토론토 대학교 연구실", 960, 220, size=62, font="hand", color=NAVY),
         I("card", "hinton", x=440, y=440, w=420, h=170, rot=-0.03,
           text=[{"s": "제프리 힌턴", "y": -6, "size": 56, "font": "serif", "color": NAVY}, {"s": "스승", "y": 54, "size": 50, "font": "hand", "color": INK}]),
         I("card", "alex", x=1490, y=440, w=500, h=170, rot=0.03,
           text=[{"s": "알렉스 크리제브스키", "y": -6, "size": 52, "font": "serif", "color": NAVY}, {"s": "동료", "y": 54, "size": 50, "font": "hand", "color": INK}]),
         card("alexnet", "알렉스넷 · 2012", 960, 700, w=600, h=130, size=72, font="serif", color=RED),
         I("sweep", "alexnet", x=960, y=700, w=600, h=130, dur=0.8, dt=0.4)],
    {"cue": {"toronto": "토론토", "hinton": "제프리", "alex": "알렉스", "alexnet": "알렉스넷을"}}, trans="dissolve")

_OBJ = [("apple", "사과"), ("house", "집"), ("ship", "배"), ("globe", "지구본"), ("clock", "시계"), ("pizza", "피자")]
add(44, [*[I("card", round(0.12 * j, 2), x=420 + (j % 3) * 360, y=300 + (j // 3) * 290, w=300, h=240, rot=(-0.02, 0.02, -0.01)[j % 3],
             text=[{"s": lab, "y": 90, "size": 52, "font": "hand", "color": INK}]) for j, (_, lab) in enumerate(_OBJ)],
         *[icon(round(0.12 * j + 0.05, 2), nm, 420 + (j % 3) * 360, 270 + (j // 3) * 290, 0.72) for j, (nm, _) in enumerate(_OBJ)],
         text("nn", "사진 속 사물을 맞히는 신경망", 780, 800, size=54, font="hand", color=NAVY),
         card("inet", "이미지넷 대회 · 2012", 1560, 260, w=520, h=130, size=58, font="serif", color=INK),
         num("k1000", 1000, 1500, 470, size=110, v0=6, suf="가지", color=RED),
         text("k1000", "사진을 가려내는 대회", 1500, 600, size=54, font="hand", color=NAVY, dt=0.3)],
    {"cue": {"nn": "신경망입니다.", "inet": "2012년,", "k1000": "1,000가지로"}}, trans="slide")

add(304, [I("bar", 0.3, x=520, y=760, w=190, h=180, color=RED, label="알렉스넷", val="15.3%", vs=64, ls=50, lw=300),
          I("bar", "e26", x=860, y=760, w=190, h=308, color=GRAY, label="2위 팀", val="26.2%", vs=64, ls=50, lw=300),
          text(0, "후보 5개 안에 정답이 없던 비율", 690, 190, size=54, font="hand", color=NAVY),
          text("miss", "낮을수록 좋음", 690, 258, size=48, font="sans", color=GRAY),
          I("circle", "p153", x=520, y=545, rx=165, ry=78, color=RED, width=7),
          scard(0.5, 1440, 360, 820, 330, [("a winning top-5 test error rate of 15.3%,", 44, "serif", NAVY),
                                              ("compared to 26.2%", 44, "serif", NAVY),
                                              ("알렉스넷 논문 (NIPS 2012)", 48, "hand", GRAY)], rot=0.02),
          text("ahead", "크게 앞섬", 1440, 600, size=72, font="hand", color=RED, enter="slam"),
          kin("딥러닝 시대를 / 연 연구", "deep", x=1440, y=740, size=66, maxW=700)],
    {"cue": {"miss": "놓친", "p153": "15.3%", "e26": "2위", "ahead": "앞질렀고,", "deep": "딥러닝"}}, trans="page")

add(45, [I("sticker", "sur", s="놀라운 건 장비!", x=1500, y=170, size=54, color=RED),
         pic(0, "gtx580", 640, 450, 820, 532, cap="GeForce GTX 580 실물", rot=-0.02, zoom=[1.0, 1.06], fx=0.45, fy=0.5),
         text("few", "×2", 1000, 250, size=120, color=RED, enter="slam"),
         text("gpu", "GeForce GTX 580", 1380, 290, size=60, font="hand", color=NAVY),
         text("gpu", "게임용 그래픽카드", 1380, 375, size=56, font="hand", color=INK, dt=0.2),
         kin("*두 장*", "few", x=1380, y=510, size=130),
         text("days", "5~6일 학습", 1380, 690, size=76, font="serif", color=RED),
         credit(0, "Photo: Fritzchens Fritz, CC0 · 알렉스넷 논문 (NIPS 2012)")],
    {"cue": {"sur": "놀라운", "gpu": "게임용", "few": "두", "days": "닷새에서"}}, trans="flash")

add(46, [scard(0, 960, 360, 1500, 360, [("simply by waiting for faster GPUs and bigger datasets", 44, "serif", NAVY),
                                      ("더 빠른 그래픽카드와 더 큰 데이터를", 60, "serif", INK),
                                      ("기다리기만 해도 결과는 좋아진다", 60, "serif", INK),
                                      ("크리제브스키·수츠케버·힌턴 · NIPS 2012", 48, "hand", GRAY)]),
         I("marker", "con", x=960, y=395, w=860, color=YEL, ma=0.45, width=40),
         icon("fast", "oa_gpu", 560, 730, 0.9, enter="pop"),
         text("fast", "+", 760, 750, size=90, color=NAVY, dt=0.4),
         icon("data", "oa_books", 960, 740, 0.9, enter="pop"),
         I("arrow", "res46", x=1100, y=730, to=[1260, 730], color=RED, width=8),
         icon("res46", "chart", 1380, 720, 1.1, enter="pop", dt=0.3)],
    {"cue": {"con": "기다리기만", "fast": "빠른", "data": "데이터를", "res46": "결과는"}}, trans="drop")

add(47, [text(0, "엔비디아 GTC 대담", 960, 210, size=66, font="hand", color=CHALK, out="str", odur=0.3),
         I("card", 0.3, x=1560, y=205, w=320, h=110, rot=0.04, fill="#f6e27c", text=[{"s": "2023.3.22", "y": 18, "size": 56, "font": "hand", "color": INK}], out="str", odur=0.3),
         card(0.15, "젠슨 황", 560, 470, w=540, h=190, size=84, font="serif", color=INK, rot=-0.02, out="str", odur=0.3),
         text(0.3, "↔", 960, 480, size=120, color=YEL, out="str", odur=0.3),
         card(0.4, "일리야 수츠케버", 1360, 470, w=700, h=190, size=84, font="serif", color=INK, rot=0.02, out="str", odur=0.3),
         I("marker", "jensen", x=560, y=520, w=440, color=YEL, ma=0.45, width=30, out="str"),
         q2("str", "bigger is better", "클수록 좋다는 아주 강한 믿음", "수츠케버 · 엔비디아 GTC 대담 · 2023.3.22", x=960, y=330, w=1300),
         I("marker", "str", x=960, y=332, w=820, color=YEL, ma=0.4, width=42, dt=0.4),
         text("goal", "오픈AI의 목표 가운데 하나", 960, 610, size=60, font="hand", color=CHALK),
         text("big", "규모를 키우는 것", 960, 740, size=92, font="serif", color=YEL)],
    {"cue": {"jensen": "젠슨", "str": "클수록", "goal": "목표", "big": "규모를"}, "hero": True}, dark=True, trans="page")

add(48, [text(0, "그 자리에서 · 젠슨 황 (엔비디아 CEO)", 960, 200, size=54, font="hand", color=NAVY),
         icon(0.2, "oa_gpu", 420, 600, 1.6), I("arrow", 0.6, x=640, y=600, to=[1150, 600], color=RED, width=8, bend=-0.25),
         icon(0.9, "oa_dc", 1450, 620, 2.4),
         text(0.4, "2012", 420, 790, size=54, font="sans", color=INK), text(1.0, "10년 뒤", 1450, 800, size=54, font="sans", color=INK),
         num("mil", 100, 960, 420, size=190, v0=1, suf="만 배", color=RED, roll=1.0),
         I("circle", "comp48", x=420, y=600, rx=200, ry=120, color=RED, width=6),
         text("ten48", "10년", 900, 520, size=64, color=NAVY)],
    {"cue": {"comp48": "학습시킨", "ten48": "10년", "mil": "100만"}}, trans="zoom")

add(49, [kin("계산은 얼마나 / 빨리 커져 왔나?", 0, x=760, y=430, size=92, maxW=1000, out="res", odur=0.3),
         I("card", "res", x=740, y=440, w=1100, h=440, rot=-0.01, enter="place",
           text=[{"s": "오픈AI 블로그 · 2018.5.16", "y": -130, "size": 50, "font": "hand", "color": NAVY},
                 {"s": "AI and Compute", "y": 10, "size": 104, "font": "serif", "color": INK},
                 {"s": "AI와 컴퓨트 — 얼마나 빨리 커져 왔나", "y": 120, "size": 54, "font": "serif", "color": NAVY}]),
         date(0.3, "2018.5", 1500, 260, out="dario", odur=0.3),
         icon(0.5, "chart", 1500, 470, 1.6, enter="pop", out="dario", odur=0.3),
         text("num49", "숫자로", 1500, 680, size=64, font="hand", color=RED, out="dario", odur=0.3),
         win("dario", "sen23b_amodei", 1500, 350, 520, 293, label="다리오 아모데이 (2023 상원)", rot=0.03),
         card("danny", "대니 에르난데스", 1500, 680, w=460, h=120, size=52, font="serif", color=NAVY),
         credit("dario", "영상: 미국 상원 법사위 2023.7.25")],
    {"cue": {"num49": "숫자로", "res": "연구자들이었습니다.", "dario": "다리오", "danny": "대니"}, "mus": "signal", "hero": True}, trans="slide")

add(50, [I("chart", 0.2, t2="x30", box=[300, 200, 1280, 740], data=[[2012, 1], [2018, 300_000]], xr=[2012, 2018.2], yr=[1, 2_000_000],
           log=True, color=RED, width=9, xt=[[2012, "2012"], [2014, "2014"], [2016, "2016"], [2018, "2018"]],
           yt=[[1, "1"], [100, "100"], [10_000, "1만"], [1_000_000, "100만"]], ts=44, label="가장 큰 AI 학습 계산 (2012 = 1)",
           marks=[{"x": 2018, "y": 300_000, "label": "30만 배+", "t": "x30", "size": 52, "dx": -60, "dy": -60}]),
         card(0.3, "3.4개월마다 2배", 1560, 330, w=440, h=140, size=54, font="serif", color=RED),
         kin("*30만 배*", "x30", x=1560, y=560, size=100),
         I("gleam", "grew", x=1560, y=560, r=200, n=7, color=YEL),
         credit(0, "오픈AI 'AI and Compute' (2018) 분석을 다시 그림")],
    {"cue": {"grew": "커졌다는", "x30": "30만"}}, group="aic", trans="drop")

add(51, [I("chart", 0.2, t2=2.0, box=[300, 200, 1280, 740], data=[[2012, 1], [2018, 8]], xr=[2012, 2018.2], yr=[1, 2_000_000],
           log=True, color=GRAY, width=6),
         text(0.8, "무어의 법칙 (2년마다 2배)", 880, 630, size=56, font="hand", color=INK),
         text("steep", "훨씬 가파르다", 1530, 700, size=80, font="serif", color=RED)],
    {"cue": {"steep": "가파른"}}, group="aic")

add(52, [icon(0, "piggy", 600, 420, 2.4, enter="none"),
         text("prom", "비영리 약속", 600, 720, size=60, font="serif", color=NAVY),
         I("chart", 0.3, t2=2.6, box=[1080, 220, 1700, 680], data=[[0, 1], [6, 300_000]], xr=[0, 6.2], yr=[1, 2_000_000], log=True,
           color=RED, width=8, pencil=False),
         text(0.4, "계산 비용", 1390, 750, size=60, font="serif", color=RED),
         text("follow", "→ 따라갈 수 없다", 640, 815, size=58, font="hand", color=RED)],
    {"cue": {"prom": "약속만으로는", "follow": "따라갈"}, "mus": "winter"}, trans="page")

add(53, [I("photo", 0, img="court2", x=560, y=450, w=560, h=720, rot=-0.02, zoom=[1.0, 1.04], fx=0.5, fy=0.3,
           caption="머스크 v. 올트먼 소장 (2024.8)"),
         card(0.3, "2018.2", 1450, 210, w=280, h=110, size=54, font="hand", color=INK, fill="#f6e27c"),
         text(0.4, "일론 머스크", 1450, 320, size=62, font="serif", color=INK),
         text("left", "이사회를 떠남", 1450, 410, size=58, font="hand", color=RED),
         num("m44", 4400, 1450, 540, size=120, suf="만 달러+"),
         text("m44", "첫 5년 동안 낸 돈", 1450, 650, size=56, font="hand", color=NAVY, dt=0.2),
         card("side", "머스크 측 주장 · 2024 소장", 1450, 770, w=560, h=100, size=48, font="sans", color=INK),
         credit(0, "법원 기록: Musk v. Altman, N.D. Cal. 2024.8.5")],
    {"cue": {"side": "측은", "left": "떠났습니다.", "m44": "4,400만"}}, trans="slide")

add(54, [card(0, "비영리 오픈AI", 960, 210, w=560, h=130, size=58, font="serif", color=NAVY),
         I("card", 0.3, x=1560, y=220, w=280, h=110, rot=0.04, fill="#f6e27c", text=[{"s": "2019.3", "y": 18, "size": 56, "font": "hand", "color": INK}]),
         I("arrow", 0.8, x=960, y=285, to=[960, 400], color=INK, width=6),
         card(1.4, "이익 상한 회사", 960, 480, w=640, h=150, size=66, font="serif", color=RED),
         text("cap", "투자자의 이익에 한도를 둔 회사", 960, 640, size=56, font="hand", color=NAVY)],
    {"cue": {"cap": "이익"}, "mus": "breakthrough"}, group="struct", trans="drop")

add(55, [card(0.1, "마이크로소프트 · 2019.7.22", 1520, 330, w=560, h=120, size=46, font="sans", color=NAVY),
         I("arrow", 0.5, x=1400, y=400, to=[1250, 450], color=NAVY, width=6),
         text("bil10", "10억 달러", 1540, 560, size=86, font="serif", color=RED),
         card("inv", "투자 발표 · 오픈AI 블로그", 1560, 690, w=560, h=110, size=48, font="sans", color=INK, rot=0.03)],
    {"cue": {"bil10": "10억", "inv": "투자했습니다."}}, group="struct")

add(56, [card(0, "GPT-2 · 2019.2.14", 600, 240, w=600, h=130, size=60, font="serif", color=INK),
         num("p15", 15, 600, 470, size=160, suf="억 개", color=NAVY),
         text("p15", "파라미터", 600, 600, size=60, font="hand", color=NAVY, dt=0.2),
         text("hold", "처음엔 전체 공개 보류", 600, 730, size=56, font="hand", color=RED),
         text(0.3, "단계적 공개", 1420, 190, size=58, font="serif", color=RED),
         *[card(round(0.6 + 0.3 * j, 2), s, 1420, 320 + 130 * j, w=460, h=100, size=48, font="sans", color=INK if j < 3 else RED)
           for j, s in enumerate(["1단계 · 작은 모델", "2단계 · 중간 모델", "3단계 · 큰 모델", "전체 공개"])],
         I("arrow", "step", x=1140, y=300, to=[1140, 720], color=RED, width=8)],
    {"cue": {"p15": "15억", "step": "단계적으로", "hold": "공개하지"}}, trans="zoom")

add(57, [kin("왜 계산에 / *돈을 모았을까*", 0.2, x=640, y=400, size=96, maxW=800),
         I("underline", "mon", x=640, y=490, w=520, color=YEL, width=7),
         text("good", "키우면 얼마나 좋아지나", 640, 680, size=62, font="hand", color=YEL),
         I("card", 0.5, x=1360, y=440, w=700, h=560, rot=0.03, enter="place",
           text=[{"s": "arXiv · 2020.1", "y": -180, "size": 50, "font": "hand", "color": NAVY},
                 {"s": "Scaling Laws for", "y": -40, "size": 62, "font": "serif", "color": INK},
                 {"s": "Neural Language", "y": 40, "size": 62, "font": "serif", "color": INK},
                 {"s": "Models", "y": 120, "size": 62, "font": "serif", "color": INK}]),
         I("card", "jan", x=1640, y=770, w=280, h=110, rot=0.04, fill="#f6e27c", text=[{"s": "2020.1", "y": 18, "size": 56, "font": "hand", "color": INK}]),
         I("marker", "paper", x=1360, y=402, w=520, color=YEL, ma=0.4, width=40)],
    {"cue": {"paper": "논문입니다.", "jan": "2020년", "mon": "돈을", "good": "키우면"}, "mus": "signal"}, dark=True, trans="tear")

# ==================================================================== 3장 · 크기의 법칙 (손그림 사이 60초마다 실제 자료: 62·67·72 영상 · 75 에포크 · 80 사진 · 81 영상)
add(58, [*chap("3장", "크기의 법칙", "다음 낱말 맞히기"),
         phone(2.1, x=760, y=440, w=380, typeT="typ", chips=[["김치찌개", "c1"], ["치킨", "c2"], ["뭐야", "rec"]]),
         text("typ", "오늘 저녁 메뉴는,", 1420, 240, size=76, font="serif", color=CHALK, enter="type"),
         I("arrow", "chi", x=1180, y=280, to=[965, 335], color=YEL, width=7),
         *[card(cu, s, 1420, 400 + 120 * j, w=320, h=100, size=54, font="sans", color=INK, rot=(-0.02, 0.02, -0.01)[j])
           for j, (s, cu) in enumerate([("김치찌개", "c1"), ("치킨", "c2"), ("뭐야", "rec")])],
         I("arrow", "c1", x=1240, y=440, to=[990, 600], color=YEL, width=7, dt=0.2),
         text("rec", "다음 낱말 추천", 1420, 780, size=62, font="hand", color=YEL, dt=0.3)],
    {"cue": {"rec": "추천합니다.", "typ": "오늘", "chi": "치면", "c1": "다음", "c2": "몇"},
     "sfx": [{"at": 0.05, "type": "chalk", "gain": 0.4}]}, dark=True, trans="burn")

add(59, [phone(0, x=600, y=440, w=380, typeT=-9, chips=[["김치찌개", -1], ["치킨", -1], ["뭐야", -1]], pick=[0, "next"], enter="none"),
         kin("언어 모델 = / 다음 낱말 맞히기", "lm", x=1330, y=340, size=88, maxW=820),
         I("underline", "basic", x=1330, y=450, w=640, color=RED, width=6),
         text("seen", "지금까지 나온 글 → 다음 낱말", 1330, 560, size=56, font="hand", color=NAVY),
         icon("next", "oa_robot", 1330, 720, 1.1, enter="pop")],
    {"cue": {"basic": "기본은", "seen": "지금까지", "lm": "언어", "next": "다음에"}}, trans="slide")

# 손실: 자판이 낱말마다 준 확률(예시 숫자) — 정답에 준 확률이 낮을수록 손실이 큼
add(60, [text(0, "오늘 저녁 메뉴는 ___", 560, 200, size=62, font="serif", color=INK),
         *[I("bar", round(0.3 + 0.2 * j, 2), x=330 + 230 * j, y=650, w=150, h=h, color=NAVY, label=lab, val=v, vs=52, ls=48, lw=220, small=True)
           for j, (lab, v, h) in enumerate([("김치찌개", "60%", 360), ("치킨", "30%", 180), ("뭐야", "10%", 60)])],
         text(0.9, "자판이 준 확률 (예시)", 560, 770, size=52, font="hand", color=NAVY),
         text("loss", "손실", 1420, 270, size=120, font="serif", color=RED),
         text("ans", "← 정답", 700, 470, size=56, font="hand", color=RED),
         text("wrong", "정답에 준 확률 ↓ → 손실 ↑", 1420, 470, size=58, font="hand", color=NAVY),
         text("low", "손실 ↓ = 잘 맞힘", 1420, 640, size=66, font="serif", color=NAVY)],
    {"cue": {"loss": "손실이라는", "ans": "정답", "wrong": "낮게", "low": "낮을수록"}}, trans="drop")

add(309, [text(0, "정답이 '김치찌개'일 때", 960, 190, size=66, font="serif", color=INK, out="sure", odur=0.3),
          card(0.2, "자판 A", 560, 300, w=260, h=100, size=54, font="hand", color=NAVY, rot=-0.03),
          I("bar", "half", x=450, y=760, w=160, h=250, color=NAVY, label="김치찌개 확률", val="50%", vs=58, ls=46, lw=280),
          I("bar", "smallA", x=680, y=760, w=160, h=60, color=RED, label="손실", val="작다", vs=58, ls=46, lw=200),
          card("hund", "자판 B", 1360, 300, w=260, h=100, size=54, font="hand", color=NAVY, rot=0.03),
          I("bar", "hund", x=1250, y=760, w=160, h=8, color=NAVY, label="김치찌개 확률", val="1%", vs=58, ls=46, lw=280),
          I("bar", "bigB", x=1480, y=760, w=160, h=290, color=RED, label="손실", val="크다", vs=58, ls=46, lw=200),
          I("line", 0, pts=[[960, 280], [960, 800]], color=GRAY, width=4, dash=[14, 12]),
          kin("손실 ↓ = / 더 자신 있게 맞힘", "sure", x=960, y=175, size=60, maxW=1100)],
    {"cue": {"half": "절반쯤", "smallA": "작고,", "hund": "100분의", "bigB": "큽니다.", "sure": "줄었다는"}}, trans="slide")

_KAPLAN, _DARIO = (381, 582, 266), (1144, 618, 280)            # 저자 줄의 Jared Kaplan · Dario Amodei 위치 (미리보기로 잼)
add(61, [I("card", 0, x=760, y=440, w=1180, h=580, rot=-0.01, enter="place",
           text=[{"s": "arXiv 2001.08361 · 2020.1.23", "y": -200, "size": 50, "font": "hand", "color": NAVY},
                 {"s": "Scaling Laws for", "y": -70, "size": 86, "font": "serif", "color": INK},
                 {"s": "Neural Language Models", "y": 30, "size": 86, "font": "serif", "color": INK},
                 {"s": "Jared Kaplan · Sam McCandlish · … · Dario Amodei", "y": 150, "size": 44, "font": "sans", "color": NAVY}]),
         I("marker", "kaplan", x=_KAPLAN[0], y=_KAPLAN[1], w=_KAPLAN[2], color=YEL, ma=0.5, width=38),
         text(0.3, "카플란과 동료", 1600, 250, size=56, font="hand", color=NAVY, out="end"),
         num("ten", 9, 1600, 410, size=150, suf="명", out="end"),
         text("meas", "손실을 쟀다", 1600, 600, size=60, font="serif", color=RED, out="end"),
         {**credit(0, "arXiv 2001.08361 (카플란 외, 오픈AI)"), "slot": "cr"}],
    {"cue": {"kaplan": "재러드", "ten": "아홉", "meas": "꼼꼼하게"}}, group="kaplan", trans="page")

add(62, [I("underline", "dario", x=_DARIO[0], y=_DARIO[1], w=_DARIO[2], color=RED, width=7),
         pic("dario", "ceos23", 1560, 360, 460, 330, cap="다리오 아모데이 · 2023.5 백악관", rot=0.03, zoom=[7.6, 7.8], fx=0.19, fy=0.29),
         text("anth", "훗날 앤트로픽 창업", 1560, 640, size=56, font="hand", color=RED),
         {**credit(0, "Official White House Photo by Lawrence Jackson"), "slot": "cr"}],
    {"cue": {"dario": "다리오", "anth": "앤트로픽을"}, "hero": True}, group="kaplan")

add(63, [text(0, "세 손잡이", 960, 190, size=68, font="hand", color=NAVY),
         knobs(0, x=960, y=410, spin="turn", sc=1.35),
         pic("comp", "gtx580", 1690, 640, 240, 156, cap="계산 = 그래픽카드", rot=0.03, zoom=[1.2, 1.25], fx=0.45, fy=0.5)],
    {"cue": {"turn": "돌린", "comp": "계산의"}}, group="knobs", trans="slide")

add(64, [text("head", "머리 크기", 393, 800, size=66, font="hand", color=RED),
         text("book", "읽은 책", 960, 800, size=66, font="hand", color=RED),
         text("time", "공부 시간", 1527, 800, size=66, font="hand", color=RED),
         I("sticker", "easy", s="쉽죠?", x=260, y=230, size=56, color=RED)],
    {"cue": {"head": "머리의", "book": "읽은", "time": "공부한", "easy": "쉽습니다."}}, group="knobs")

_LX, _LY = [330, 640, 950], [230, 440, 650]
_E65 = [(a, b, c) for a in range(2) for b in range(3) for c in range(3)]
add(65, [*[I("circle", round(0.05 * (a * 3 + b), 2), x=_LX[a], y=_LY[b], rx=32, ry=32, color=NAVY, width=12) for a in range(3) for b in range(3)],
         *[I("line", round(0.2 + 0.03 * n, 2), pts=[[_LX[a] + 32, _LY[b]], [_LX[a + 1] - 32, _LY[c]]], color=GRAY, width=4)
           for n, (a, b, c) in enumerate(_E65)],
         *[text("adj", s, x, y, size=50, font="sans", color=RED, stroke="rgba(251,248,241,0.92)", dt=round(0.35 * j, 2))
           for j, (s, x, y) in enumerate([("0.42", 485, 310), ("-1.3", 795, 520), ("0.07", 485, 625)])],
         *[I("line", "link", pts=[[_LX[a] + 32, _LY[b]], [_LX[a + 1] - 32, _LY[c]]], color=RED, width=8, dt=round(0.15 * j, 2))
           for j, (a, b, c) in enumerate([(0, 0, 1), (0, 2, 2), (1, 1, 0), (1, 2, 1)])],
         kin("파라미터 = / 조정되는 숫자", 0.3, x=1450, y=380, size=80, maxW=640),
         text("link", "머릿속 연결의 수", 1450, 620, size=56, font="hand", color=NAVY),
         I("underline", "cnt", x=1450, y=470, w=520, color=RED, width=6)],
    {"cue": {"cnt": "개수로", "adj": "조금씩", "link": "연결의"}}, trans="drop")

add(66, [text(0, "오늘 저녁 메뉴는", 960, 230, size=84),
         I("underline", 0.3, x=960, y=270, w=700, color=NAVY, width=6),
         *[card("unit", s, 560 + 270 * j, 450, w=230, h=130, size=60, font="serif", color=INK, dt=round(0.3 * j, 2), rot=(-0.03, 0.02, -0.02, 0.03)[j])
           for j, s in enumerate(["오늘", "저녁", "메뉴", "는"])],
         I("span", "unit2", x=965, y=590, w=1060, label="토큰 4개", size=54),
         kin("토큰 = 글을 읽는 단위", "tok", x=960, y=720, size=84, maxW=1300)],
    {"cue": {"unit2": "단위입니다.", "tok": "토큰으로", "unit": "낱말이나"}}, trans="page")

_PL = [[x, 4.0 * x ** -0.5] for x in (1, 2, 4, 8, 15, 25, 40, 60, 80, 100)]
add(67, [I("chart", 0, t2=2.6, box=[560, 200, 1300, 720], data=_PL, xr=[1, 100], yr=[0, 4.3], color=RED, width=8, fill="rgba(138,55,58,0.12)",
           xt=[[1, "1"], [50, "50"], [100, "100"]], yt=[[1, "1"], [2, "2"], [4, "4"]], ts=44, label="손실 ↓   →   계산 (보통 눈금)"),
         kin("놀라울 만큼 단순", 0.3, x=1010, y=330, size=80, maxW=600),
         *[icon("three", "oa_knob", 300, 270 + 200 * j, 0.9, dt=round(0.3 * j, 2)) for j in range(3)],
         *[text("three", s, 440, 290 + 200 * j, size=58, font="hand", color=NAVY, dt=round(0.3 * j + 0.1, 2)) for j, s in enumerate(["크기", "글", "계산"])],
         text("curve", "정해진 곡선", 1000, 520, size=60, font="hand", color=RED),
         text("steady", "꾸준히 ↓", 1610, 560, size=72, font="hand", color=NAVY)],
    {"cue": {"three": "세", "curve": "정해진", "steady": "꾸준히"}, "mus": "signal"}, trans="slide")

_B68 = [360, 200, 1360, 720]
add(68, [I("chart", 0, t2=1.4, box=_B68, data=[[0, 4.0], [7, 0.4]], color=RED, width=9, fill="rgba(138,55,58,0.2)",
           label="손실 ↓   →   계산 (10배 눈금)", **DEC),
         I("chart", 0, t2=0.6, box=[1500, 260, 1780, 480], data=_PL, xr=[1, 100], yr=[0, 4.3], color=GRAY, width=5, pencil=False,
           label="보통 눈금", out="gok", odur=0.4),
         I("arrow", 0.7, x=1490, y=560, to=[1380, 520], color=GRAY, width=5, out="gok", odur=0.4),
         text(0.2, "10배 간격 눈금", 860, 815, size=52, font="hand", color=NAVY),
         I("span", "tick", x=round((cxy(_B68, [0, 7], [0.3, 5], 0, 1)[0] + cxy(_B68, [0, 7], [0.3, 5], 1, 1)[0]) / 2),
           y=690, w=round(cxy(_B68, [0, 7], [0.3, 5], 1, 1)[0] - cxy(_B68, [0, 7], [0.3, 5], 0, 1)[0]), label="×10", size=48),
         I("span", "nun", x=round((cxy(_B68, [0, 7], [0.3, 5], 1, 1)[0] + cxy(_B68, [0, 7], [0.3, 5], 2, 1)[0]) / 2),
           y=690, w=round(cxy(_B68, [0, 7], [0.3, 5], 2, 1)[0] - cxy(_B68, [0, 7], [0.3, 5], 1, 1)[0]), label="×10", size=48),
         I("sweep", "gok", x=860, y=460, w=1000, h=520, dur=0.9),
         text("line", "곧은 직선", 1050, 290, size=96, font="serif", color=RED, out="end")],
    {"cue": {"tick": "10배", "nun": "눈금으로", "gok": "곡선은", "line": "곧은"}}, group="curve2", trans="zoom")

add(69, [kin("*스케일링 법칙*", "law", x=960, y=290, size=104),
         I("line", "range", pts=[cxy(_B68, [0, 7], [0.3, 5], 0, 4.0), cxy(_B68, [0, 7], [0.3, 5], 7, 0.4)], color=YEL, width=30, alpha=0.55),
         I("span", "x7", x=860, y=650, w=1000, label="×1,000만 (일곱 자릿수)", size=52),
         num("tm", 1000, 1560, 520, size=90, v0=1, suf="만 배+", color=RED),
         scard("x7", 1590, 330, 500, 190, [("spanning more than", 44, "serif", NAVY), ("seven orders of magnitude", 44, "serif", NAVY),
                                         ("카플란 외 2020 초록", 46, "hand", GRAY)], rot=0.02, dt=0.5)],
    {"cue": {"tm": "1,000만", "law": "스케일링", "range": "직선은", "x7": "일곱"}}, group="curve2")

add(70, [icon(0, "oa_head", 480, 420, 1.7), icon(0, "oa_head", 1060, 420, 2.5),
         icon(0.2, "oa_books", 480, 720, 0.9), icon(0.2, "oa_books", 1060, 740, 0.9),
         text(0.3, "작은 모델", 480, 205, size=56, font="hand", color=NAVY), text("big", "큰 모델", 1060, 175, size=60, font="hand", color=RED),
         text("same", "같은 양의 글", 770, 815, size=54, font="hand", color=NAVY),
         I("gleam", "more", x=1060, y=380, r=230, n=9, color=YEL),
         kin("같은 글로 / 더 많이 배운다", "more", x=1560, y=470, size=72, maxW=520)],
    {"cue": {"big": "큰", "same": "같은", "more": "많이"}}, trans="slide")

_B71 = [360, 300, 1360, 760]
add(71, [kin("왜 중요했을까?", 0, x=960, y=200, size=84),
         I("chart", 0.2, t2=2.2, box=_B71, data=[[0, 4.0], [4.5, loglin(0, 4.0, 7, 0.4, 4.5)]],
           color=YEL, width=9, **{**DEC, "xt": [], "yt": []}),
         I("line", "pred", pts=[cxy(_B71, [0, 7], [0.3, 5], 4.5, loglin(0, 4.0, 7, 0.4, 4.5)), cxy(_B71, [0, 7], [0.3, 5], 7, 0.4)],
           color=YEL, width=6, dash=[18, 14]),
         I("circle", "pred", x=cxy(_B71, [0, 7], [0.3, 5], 7, 0.4)[0], y=cxy(_B71, [0, 7], [0.3, 5], 7, 0.4)[1], rx=26, ry=26, color=YEL, width=8, dt=0.5),
         text("pred", "미리 안다", 1580, 300, size=76, font="hand", color=YEL, dt=0.3),
         text("cost", "얼마를 쓰면", 1580, 395, size=56, font="hand", color=CHALK),
         text("cost", "얼마나 좋아질지", 1580, 470, size=56, font="hand", color=CHALK, dt=0.7),
         text("calc", "계산할 수 있다", 1580, 560, size=64, font="serif", color=YEL),
         pic("calc", "s2_after", 1580, 715, 300, 150, cap="애빌린 · 2026", rot=0.03, zoom=[1.0, 1.05], dt=0.5),
         credit("calc", "Contains modified Copernicus Sentinel data 2026")],
    {"cue": {"pred": "미리", "cost": "얼마를", "calc": "계산할"}}, dark=True, trans="flash")

_M = [{"x": x, "y": loglin(0, 4.0, 7, 0.5, x), "t": round(0.3 + 0.25 * j, 2)} for j, x in enumerate((0.5, 1.2, 1.9, 2.6, 3.3))]
add(72, [I("chart", 0, t2=1.6, box=[300, 200, 1250, 740], data=[[0, 4.0], [7, 0.5]], color=NAVY, width=7, fill="rgba(40,65,97,0.14)",
           marks=[*_M, {"x": 7, "y": 0.5, "t": "gpt4b", "label": "GPT-4", "size": 54, "dy": -70, "dx": -40}], **DEC),
         scard(0.3, 1560, 300, 560, 260, [("models trained with no more", 44, "serif", NAVY), ("than 1/1,000th the compute", 44, "serif", NAVY),
                                            ("GPT-4 기술 보고서 초록", 46, "hand", GRAY)], rot=0.02),
         card("gpt4a", "GPT-4 기술 보고서 · 2023.3", 760, 215, w=500, h=92, size=46, font="sans", color=INK),
         text("k1", "1/1,000", 1560, 560, size=110, color=RED),
         text("k1", "계산으로 예측", 1560, 670, size=56, font="hand", color=NAVY, dt=0.2),
         I("sweep", "exact", x=775, y=470, w=950, h=540, dur=0.9),
         text("exact", "예측 = 실제", 1000, 360, size=60, font="hand", color=RED, dt=0.3)],
    {"cue": {"gpt4a": "GPT-4를", "k1": "1,000분의", "gpt4b": "GPT-4의", "exact": "정확히"}}, trans="page")

_X13 = 15 / 1.17                                                     # GPT-2 15억 ÷ GPT-1 1.17억
assert 12.5 < _X13 < 13.5
add(73, [text(0, "파라미터 수 (모델 크기)", 480, 250, size=56, font="hand", color=NAVY),
         kin("*클수록 좋다는* / 믿음의 결과", 0.2, x=1420, y=320, size=84, maxW=680),
         I("line", 0.3, pts=[[400, 700], [720, 700], [720, 260], [1060, 260]], color=RED, width=8, dash=[20, 12]),
         text("stair", "계단처럼 쌓였다", 1420, 520, size=78, font="serif", color=NAVY, dt=0.2),
         I("bar", "g1", x=560, y=740, w=220, h=40, color=NAVY, label="GPT-1 · 2018", val="1억 개 남짓", vs=52, ls=46, lw=320, small=True),
         I("bar", "g2", x=900, y=740, w=220, h=480, color=NAVY, label="GPT-2 · 2019", val="15억 개", vs=56, ls=46, lw=320, small=True),
         text("g2", f"약 {round(_X13)}배", 1420, 690, size=96, color=RED, dt=1.0)],
    {"cue": {"stair": "계단처럼", "g1": "GPT-1의", "g2": "GPT-2는"}, "mus": "breakthrough"}, trans="slide")

add(74, [I("bar", 0, x=440, y=780, w=200, h=8, color=NAVY, label="GPT-1", val="1억", vs=46, ls=46, lw=240, small=True, enter="none"),
         I("bar", 0, x=700, y=780, w=200, h=10, color=NAVY, label="GPT-2", val="15억", vs=46, ls=46, lw=240, small=True, enter="none"),
         I("bar", 0.3, x=1000, y=780, w=240, h=540, color=RED, label="GPT-3 · 2020", ls=46, lw=340, small=True),
         num("g3", 1750, 1480, 330, size=110, v0=15, suf="억 개", color=RED),
         text("prev", "이전 비슷한 모델보다", 1500, 520, size=54, font="hand", color=NAVY),
         text("ten", "열 배나 큰", 1500, 660, size=96, font="serif", color=RED)],
    {"cue": {"g3": "GPT-3는", "prev": "그때까지", "ten": "열"}}, trans="zoom")

add(75, [I("chart", 0, t2=2.0, box=[320, 200, 1250, 740], data=[[2018.4, 1], [2019.1, R2], [2020.4, R3], [2023.2, R4]],
           xr=[2018, 2023.6], yr=[0.5, 5_000_000], log=True, color=RED, width=8, fill="rgba(138,55,58,0.2)",
           xt=[[2018, "2018"], [2020, "2020"], [2023, "2023"]], yt=[[1, "1"], [100, "100"], [10_000, "1만"], [1_000_000, "100만"]], ts=44,
           label="학습에 쓴 계산 (GPT-1 = 1)",
           marks=[{"x": 2018.4, "y": 1, "label": "GPT-1", "dy": -60, "size": 46}, {"x": 2019.1, "y": R2, "label": "GPT-2", "dy": -60, "size": 46},
                  {"x": 2020.4, "y": R3, "label": "GPT-3", "dy": -60, "size": 46}, {"x": 2023.2, "y": R4, "label": "GPT-4", "dy": 60, "size": 46}]),
         text(0.2, "계산으로 보면", 1530, 250, size=70, font="serif", color=INK),
         text("big2", "차이는 더 크다", 1530, 350, size=58, font="hand", color=RED),
         text("mil", "100만 배 넘게", 1530, 480, size=86, font="serif", color=RED),
         text("epoch", "에포크 AI 추정", 1530, 610, size=54, font="hand", color=NAVY),
         text("g14", "GPT-1 → GPT-4", 1530, 710, size=56, font="sans", color=INK),
         credit(0, "데이터: Epoch AI (CC BY 4.0)")],
    {"cue": {"g14": "GPT-1에서", "big2": "차이는", "epoch": "에포크", "mil": "100만"}}, trans="page")

add(76, [win(0, "b_altman23", 520, 400, 680, 383, label="샘 올트먼 · 2023.5 상원", rot=-0.02),
         num("cost", 1, 1380, 250, size=130, suf="억 달러+", color=RED),
         text(0.2, "GPT-4 한 번 학습", 1380, 120, size=54, font="serif", color=INK),
         scard("more", 1380, 520, 760, 260, [("\u201cThe process cost over $100 million.\u201d", 46, "serif", NAVY),
                                            ("GPT-4 학습에 1억 달러 넘게", 54, "serif", INK),
                                            ("와이어드 · 2023.4.17", 46, "hand", GRAY)], rot=0.02),
         credit(0, "영상: 미국 상원 법사위 2023.5.16")],
    {"cue": {"cost": "1억", "more": "들었습니다."}, "hero": True}, trans="drop")

add(77, [card("dm", "딥마인드 · 친칠라 논문 2022.3", 960, 210, w=800, h=120, size=50, font="sans", color=NAVY),
         icon(0.2, "scale", 960, 520, 2.4),
         text("size2", "크기 ×2", 600, 620, size=70, color=NAVY),
         text("text2", "글 ×2", 1320, 620, size=70, color=RED),
         text("fix", "셈법을 바로잡음", 1560, 360, size=58, font="hand", color=RED)],
    {"cue": {"dm": "딥마인드가", "fix": "바로잡았습니다.", "size2": "모델을", "text2": "읽힐"}, "mus": "signal"}, trans="slide")

add(78, [text(0, "같은 계산", 960, 190, size=60, font="hand", color=NAVY),
         icon(0.2, "oa_head", 540, 400, 1.3), text(0.4, "친칠라 700억", 540, 620, size=56, color=NAVY),
         *[icon("four", "oa_books", 330 + 140 * j, 760, 0.6, dt=round(0.15 * j, 2)) for j in range(4)],
         icon(0.3, "oa_head", 1320, 380, 2.0), text(0.5, "고퍼 2,800억", 1320, 640, size=56, color=INK),
         icon(0.6, "oa_books", 1320, 760, 0.6),
         text("four", "글 ×4", 820, 700, size=60, font="hand", color=RED, dt=0.6),
         text("big78", "크기 ×4", 1620, 260, size=60, font="hand", color=INK),
         I("underline", "same78", x=960, y=220, w=280, color=RED, width=6),
         I("sticker", "beat", s="이겼다!", x=820, y=420, size=66, color=RED)],
    {"cue": {"same78": "같은", "big78": "2,800억", "four": "네", "beat": "고퍼를"}}, trans="page")

add(79, [knobs(0, x=960, y=400, sc=1.3),
         I("circle", "text", x=960, y=440, rx=230, ry=280, color=RED, width=9),
         card("later", "기억해 두기", 1560, 790, w=400, h=110, size=56, font="hand", color=RED, rot=-0.04)],
    {"cue": {"text": "글의", "later": "뒤에서"}}, trans="zoom")

add(80, [I("chart", 0, t2=1.4, box=[220, 230, 700, 620], data=[[0, 4.0], [7, 0.4]], color=RED, width=7, **{**DEC, "xt": [], "yt": []}),
         text("less", "덜 틀린다 (손실 ↓)", 460, 720, size=58, font="hand", color=RED),
         pic(0.3, "altman_tc17", 1560, 400, 400, 500, cap="샘 올트먼 (2017)", rot=0.02, zoom=[1.15, 1.22], fx=0.47, fy=0.25),
         text("smart", "덜 틀림 = 똑똑함 ?", 1030, 300, size=64, font="serif", color=INK),
         text("belief", "여기서부터가 믿음", 1030, 420, size=62, font="hand", color=RED),
         card("log", "올트먼의 로그 문장", 1030, 580, w=520, h=110, size=54, font="hand", color=INK),
         kin("*사업의 언어*", "biz", x=1030, y=740, size=80),
         credit(0.3, "Photo: TechCrunch, CC BY 2.0")],
    {"cue": {"less": "덜", "smart": "똑똑해지는", "belief": "믿음이고,", "log": "로그", "biz": "사업의"}}, trans="slide")

add(81, [scard(0, 520, 360, 640, 300, [("렉스 프리드먼 팟캐스트", 56, "serif", INK), ("#419 · 2024.3.18", 48, "hand", NAVY),
                                       ("샘 올트먼 출연", 48, "hand", RED)], rot=-0.02),
         icon(0.3, "bubble", 520, 600, 1.3, enter="pop"),
         q2(0.3, "the currency of the future", "계산 능력은 미래의 화폐", "렉스 프리드먼 팟캐스트 · 2024.3", x=1360, y=330, w=820),
         I("marker", "cur", x=1360, y=332, w=600, color=YEL, ma=0.45, width=40),
         icon("cur", "coin", 1360, 610, 1.3, dt=0.3),
         I("gleam", "cur", x=1360, y=610, r=120, n=6, color=YEL, dt=0.6),
         text("rare", "가장 귀한 자원", 1060, 760, size=80, font="serif", color=RED),
         text("maybe", "될지도 모른다", 1560, 770, size=58, font="hand", color=NAVY),
         credit(0, "렉스 프리드먼 팟캐스트 #419 (2024.3.18)")],
    {"cue": {"cur": "미래의", "rare": "귀한", "maybe": "될지도"}}, trans="drop")

_B82 = [300, 220, 1300, 640]
_A82, _Z82 = cxy(_B82, [0, 7], [0.3, 5], 0, 4.0), cxy(_B82, [0, 7], [0.3, 5], 7, 0.5)
_E82 = [_Z82[0] + 300, round(_Z82[1] + 300 * (_Z82[1] - _A82[1]) / (_Z82[0] - _A82[0]), 1)]       # 같은 기울기로 300px 더
add(82, [I("chart", 0, t2=1.6, box=_B82, data=[[0, 4.0], [7, 0.5]], color=YEL, width=8, fill="rgba(225,200,112,0.12)", **{**DEC, "xt": [], "yt": []}),
         kin("아직 아무도 / 답하지 못한 질문", 0.4, x=1180, y=290, size=72, maxW=780),
         I("line", 1.6, pts=[_Z82, _E82], color=YEL, width=6, dash=[16, 14]),
         text(2.2, "?", 1700, 560, size=220, color=YEL, enter="slam"),
         kin("이 직선은 어디까지?", "where", x=1250, y=770, size=72, maxW=1000)],
    {"cue": {"where": "어디까지"}, "mus": "winter"}, dark=True, trans="flash")

add(83, [card("said", "수츠케버의 말", 430, 200, w=360, h=96, size=50, font="serif", color=NAVY),
         icon(0, "oa_head", 430, 430, 1.6), icon(0.3, "oa_books", 430, 650, 0.6),
         text("bil83", "사람 평생 약 10억 낱말", 430, 760, size=56, font="serif", color=NAVY),
         *[icon(round(0.3 + 0.12 * j, 2), "oa_books", 1270 + (j % 3) * 210, 640 - (j // 3) * 150, 0.9) for j in range(9)],
         text("g3", "GPT-3 · 3,000억 토큰", 1480, 770, size=56, font="serif", color=RED),
         I("arrow", "x300", x=640, y=640, to=[1100, 560], color=RED, width=8),
         text("x300", "300배", 870, 440, size=120, font="serif", color=RED)],
    {"cue": {"bil83": "10억", "said": "말한", "x300": "300배입니다.", "g3": "GPT-3가"}}, trans="page")

add(84, [icon(0, "oa_head", 560, 400, 2.4), icon(0.2, "oa_books", 560, 730, 0.7),
         I("gleam", "learn", x=560, y=360, r=190, n=7, color=YEL),
         icon(0, "oa_robot", 1360, 400, 2.6),
         *[icon(round(0.2 + 0.1 * j, 2), "oa_books", 1250 + (j % 3) * 110, 770 - (j // 3) * 70, 0.55) for j in range(6)],
         text(0.6, "?", 1640, 240, size=140, color=GRAY),
         text("diff", "≠", 960, 440, size=200, color=RED, enter="slam"),
         card("end", "끝에서 다시", 960, 790, w=440, h=110, size=50, font="hand", color=RED, rot=-0.03)],
    {"cue": {"learn": "배우지", "diff": "차이는", "end": "끝에서"}}, trans="zoom")

assert sorted(VIS) == list(range(37, 85)) + [304, 309], sorted(set(range(37, 85)) - set(VIS))
