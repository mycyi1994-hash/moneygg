"""오픈AI 편 화면 g2 (영상미 3판: 맞춤 은유 · 실제 자료 · 변하는 움직임) — 대본 위치 pos 40~66, k = 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 309, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72.
견본 = _oa_vis_mj.py (첫 1분 39초, 사용자 승인 판). 안내 = scratchpad/p2/brief_noir3.md. 공통 조각 = _oa_nx.py, 이 구간 전용 조각 = web/scenes/paper_noir_g2.js (nxg2_…).
사실·숫자·이름·날짜·출처 글은 옛 화면(_oa_vis_na~ne.py → _oa_vis_a~e.py, 1차 자료로 확인한 것) 그대로.

흐름 (바탕을 돌림: 우주 · 실사 화면 가득 · 분필 칠판 · 청사진 · 어두운 판)
  47 두 사람의 대담(실사) → '규모를'에서 칩 계단(견본의 '규모' 모티프 부름)
  48 GPU 한 장을 든 젠슨 황(실사) → 그 칩이 10배씩 불어나 빛의 밭(변환)
  49 아모데이 상원 영상(실사 화면 가득) + 'AI and Compute' 머리글
  50~51 3.4개월마다 두 배로 솟는 빛 기둥(우주) → 바닥 확대 원 속 무어의 법칙 회색 기둥
  52 약속된 금화 탑이 계산을 먹이다 바닥남(분필 칠판)
  53 패널 사진 속 머스크가 빛 알갱이로 흩어져 떠남(실사 변환) → 소장 실물
  54~55 청사진 그릇: 붉은 상한선 · 마이크로소프트의 금빛이 쏟아짐
  56 금고 속 큰 신경망 → 작은 모델부터 하나씩 → 전체 공개
  57 금빛 흐름이 계산 한 점에 모이고 → 곧은 선이 논문 그림이 됨(우주)
  58~59 3장 표지 → 휴대폰(견본 모티프 부름) → 휴대폰 속으로 빨려 들어가 언어 모델 기계(청사진)
  60·309 손실 언덕과 공(분필 칠판, 같은 자리 컷)
  61~62 논문 저자 열 명 → 실험 점 → 마지막 저자 아모데이(실사)
  63~64 손잡이 세 개 기계(청사진) → 머리 · 책 · 시간
  65 신경망 속으로: 연결마다 숫자(우주) · 66 글이 토큰으로 잘림(분필)
  67~69 공이 정해진 곡선을 굴러 내려감 → 10배 눈금에서 곧은 직선 → 우주를 가로지르는 일곱 자릿수
  70 같은 글 비: 큰 신경망이 더 많이 붙잡음(분필) · 71~72 안개 속 과녁을 미리 찍고 GPT-4 가 정확히 내려앉음(청사진)
"""
import math

from ._kit import I
from ._oa import V, num
from ._oa_nx import (cine, const, dicon, dpath, flow, gate, ground, hang, mline, morph, net, orb, plane, qmark, rain, scale, space, tower,
                     trace)
from ._oa_nx import phone as nphone
from ._oa_vis_mj import label, src, word

LIGHT, GOLDT, REDT, GRAYT = "#f3efe6", "#e8c75a", "#d0655b", "#a7a296"
CAPT = "#bdb6a6"                      # 사진 아래 이름표

JUR = "Photo: Steve Jurvetson, CC BY 2.0"
JH23 = "Photo: 總統府 (Office of the President, Taiwan), CC BY 2.0"
JH18 = "Photo: Raysonho @ Open Grid Scheduler, CC0"
SEN23B = "영상: 미국 상원 법사위 2023.7.25"
ROBBIE = "Photo: Robbie Shade, CC BY 2.0"
COURT = "법원 기록: Musk v. Altman, N.D. Cal. 2024.8.5"

VIS = {}


def put(k, items, kw=None, **vk):
    VIS[k] = {"vis": V(items, **vk), "kw": kw or {}}


def X(typ, t=0, **kw):
    """이 구간 전용 조각 (등장 효과 없이 스스로 움직임)."""
    return I(typ, t, **{"in": "none", **kw})


# ===================================================================================================== 2장 뒷부분 · 계산의 속도
# 47 — 2023.3 엔비디아 대담: 두 사람(실사)이 마주 보고, '클수록 좋다'가 사이에 쓰이고, '규모를'에서 칩 계단이 오름
_ST47 = [1, 2, 3, 4, 5, 6]
put(47, [
    space(0, seed=47, drift=3, a=0.5, n=240),
    cine(0, 400, 415, 620, 770, img="sutskever", zoom=(3.0, 3.25), fx=0.6, fy=0.63, feather=0.2, out="big", odur=0.6,
         grade="saturate(0.7) brightness(1.18) contrast(1.1)"),
    label(0.5, "일리야 수츠케버 (2014년 사진)", 400, 815, size=36, color=CAPT, out="big"),
    cine("jh", 1520, 415, 620, 770, img="g2_jensen_2023", zoom=(1.2, 1.32), fx=0.5, fy=0.33, feather=0.2, out="big", odur=0.6),
    label("jh", "젠슨 황 · 엔비디아 CEO (2023년 사진)", 1520, 815, size=36, color=CAPT, out="big"),
    label("gtc", "엔비디아 GTC 대담", 960, 330, size=48, color=LIGHT, out="str"),
    label("gtc", "2023.3.22", 960, 410, size=46, color=GOLDT, dt=0.3, out="str"),
    dpath("gtc", [[[720, 450], [1200, 450]]], draw=0.8, width=2.5, color="#8e8a82", dt=0.4, out="str"),
    word("str", "클수록 좋다", 960, 380, size=100, color=GOLDT),
    label("very", "아주 강한 믿음", 960, 485, size=48, color=LIGHT, out="big"),
    label("very", "“bigger is better”", 960, 560, size=34, color=GRAYT, dt=0.5, out="big"),
    *[dicon("big", "oa_chip", 600 + i * 118, 765 - j * 66, s=0.34, draw=0.2, dt=round(0.075 * (sum(_ST47[:i]) + j), 3))
      for i, n in enumerate(_ST47) for j in range(n)],                      # 견본의 '규모' 칩 계단 (여기선 천장 없이 오름)
    label("big", "규모를 키우는 것", 1580, 470, size=50, color=GOLDT, dt=0.9),
    src(0, JUR + " · " + JH23, out="big"),
], {"cue": {"jh": "젠슨", "gtc": "2023년", "str": "클수록", "very": "아주", "big": "*규모를"}, "hero": True}, trans="dissolve")

# 48 — 그 자리에서 젠슨 황(실사, GPU 한 장을 든 사진)이 → 카메라가 그 칩으로 다가가고, '10년'에서 칩이 10배씩 불어나 약 100만 배의 빛의 밭
put(48, [
    cine(0, 960, 440, 1920, 880, img="g2_jensen_sc18", zoom=(1.8, 1.86), fx=0.62, fy=0.36, feather=0.08, letterbox=True,
         out="com", odur=0.7),
    label("jen", "젠슨 황 · 엔비디아 CEO (2018년 사진)", 600, 150, size=36, color="#d9d3c4", out="mod"),
    src(0, JH18, out="com"),
    X("nxg2_million", "com", x=960, y=510, w=1640, h=560, go="ten", step=0.27, cx=518, cy=82, s0=150, ny=-345, size=110),
    label("ten", "10년 사이 · 수츠케버가 학습시킨 모델의 계산", 960, 830, size=36, color=GRAYT, dt=1.8),
], {"cue": {"jen": "젠슨", "mod": "모델의", "com": "계산이", "ten": "10년"},
    "cam": [(0.0, 960, 440, 1.0, 0.05), ("mod", 1478, 592, 2.1, 0.9), ("com", 960, 440, 1.0, 1.3)]}, trans="dissolve")

# 49 — 'AI and Compute'(2018.5.16): 아모데이 상원 영상(실사 화면 가득) 위로 가파른 금빛 선 → 블로그 머리글, 얼굴 원과 이름이 이어짐
put(49, [
    cine(0, 960, 440, 1920, 880, clip="sen23b_amodei", zoom=(1.0, 1.1), feather=0.08, letterbox=True, kb=10),
    dpath("num", [[[1180, 720], [1420, 690], [1580, 600], [1690, 440], [1760, 220]]], draw=1.6, width=5, color=GOLDT, out="yr", odur=0.5),
    I("shade", "yr", side="right", a=0.62, span=0.46),
    word("yr", "AI and Compute", 1490, 300, size=78, color=LIGHT),
    label("yr", "오픈AI 블로그 · 2018.5.16", 1490, 385, size=40, color=GOLDT, dt=0.3),
    label("yr", "다리오 아모데이", 1490, 470, size=40, color="#d9d3c4", dt=0.6),
    label("yr", "대니 에르난데스", 1490, 540, size=40, color="#d9d3c4", dt=0.8),
    I("circle", "dario", x=950, y=320, rx=120, ry=140, color=REDT, width=5),
    dpath("dario", [[[1068, 370], [1290, 455]]], draw=0.35, width=2.5, color=LIGHT),
    label("dario", "다리오 아모데이", 1490, 470, size=40, color=GOLDT),
    label("danny", "대니 에르난데스", 1490, 540, size=40, color=GOLDT),
    I("underline", "ana", x=1490, y=325, w=560, color=GOLDT, width=6),
    src(0, SEN23B),
], {"cue": {"num": "숫자로", "yr": "2018년", "dario": "다리오", "danny": "대니", "ana": "분석을"}, "mus": "signal", "hero": True},
    trans="dissolve")

# 50 — 3.4개월마다 두 배(우주): 알렉스넷 벽돌 하나 → 두 배씩 솟는 빛 기둥, 눈금자가 아래로 눌림(카메라가 물러남), '30만'에 숫자
put(50, [
    space(0, seed=50, drift=3, a=0.75, n=320),
    X("nxg2_tower", 0, x=820, y=790, H=600, bw=130, b0=70, at="dbl", dur=2.8, max=300000, ruler="com"),
    label(0.3, "2012 · 알렉스넷", 905, 772, size=36, color=GOLDT, align="left", out="dbl"),
    *[dicon(round(0.6 + 0.3 * j, 2), "oa_gpu", 762 + 116 * j, 672, s=0.44, draw=0.5, color="#efe8d8", out="dbl", odur=0.4) for j in range(2)],   # 알렉스넷의 그래픽카드 두 장 (2장 부름)
    label("dbl", "3.4개월마다 2배", 1250, 560, size=46, color=LIGHT, out="end"),
    label("six", "2012 → 2018 · 6년", 380, 330, size=44, color=GRAYT),
    num("t30", 30, 380, 240, size=120, color=GOLDT, suf="만 배", v0=1, roll=0.8),
    I("text", "over", s="+", x=625, y=240, size=110, font="serif", color=GOLDT, enter="fade"),
], {"cue": {"com": "계산이", "dbl": "3.4개월마다", "six": "6년", "t30": "30만", "over": "넘게"},
    "cam": [(0.0, 900, 600, 1.15, 0.05), ("dbl", 960, 440, 1.0, 3.0)]}, group="aic", trans="dissolve")

# 51 — 무어의 법칙(같은 장면): 기둥 바닥을 확대한 원 — 금빛 기둥은 원 밖으로 뻗고, 회색 기둥은 2년마다 두 배로 겨우 여덟 칸
put(51, [
    X("nxg2_loupe", 0, x=1440, y=460, R=300, b=54, grow="two", gdur=1.8, m=8, hot="steep", **{"from": [820, 772]}),
    label("moore", "무어의 법칙 · 2년마다 2배", 1440, 110, size=44, color=GRAYT),
], {"cue": {"two": "2년마다", "moore": "무어의", "steep": "가파른"}}, group="aic")

# 52 — 문제는 돈(분필 칠판): 약속된 금화 탑에서 동전이 하나씩 날아가 계산을 먹이다 바닥남 → 금빛 선은 멈추고 붉은 계산 비용만 솟음
put(52, [
    X("nxg2_feed", 0, x=0, y=0, coin=[400, 770], n=22, box=[780, 170, 1700, 760], t0="com", feed="free", gone="fol", tail=1.1, ch=17, cw=64),
    word(0.2, "문제는 돈", 400, 250, size=86, color=LIGHT),
    label(0.5, "약속된 돈", 400, 820, size=42, color=GOLDT),
    label("fol", "계산 비용", 1560, 150, size=46, color=REDT, dt=0.6),
], {"cue": {"com": "계산은", "free": "공짜가", "fol": "따라갈"}, "mus": "winter"}, bg="chalk", trans="dissolve")

# 53 — 2018.2 머스크가 이사회를 떠남(실사 변환): 2015년 패널 사진 속 머스크가 빛 알갱이로 흩어져 자리가 빔 → 소장 실물 + 4,400만 달러+
put(53, [
    X("nxg2_dissolve", 0, x=960, y=440, img="musk", w=1920, h=880, zoom=1.25, fx=0.55, fy=0.55, reg=[0.45, 0.40, 0.605, 0.80], at="left",
      dur=1.3, letterbox=True, grade="saturate(0.45) brightness(0.8) contrast(1.15)", out="side", odur=0.5),
    label(0.1, "2018.2", 230, 140, size=60, color=GOLDT, out="side"),
    I("circle", "musk", x=960, y=300, rx=66, ry=82, color=REDT, width=5, out="left", odur=0.4),
    dpath("musk", [[[1190, 150], [1022, 252]]], draw=0.3, width=2.5, color=LIGHT, out="left", odur=0.4),
    label("musk", "일론 머스크 · 공동 의장", 1400, 130, size=44, color=LIGHT, out="side"),
    src(0, ROBBIE, out="side"),
    cine("side", 560, 425, 760, 800, img="court1", zoom=(1.6, 1.75), fx=0.3, fy=0.45, feather=0.12, fin=0.5,
         grade="sepia(0.25) saturate(0.4) brightness(0.72) contrast(1.15)"),
    I("circle", "side", dt=0.6, x=472, y=377, rx=150, ry=42, color=REDT, width=4),
    label("side", "머스크 v. 올트먼 소장 · 2024.8", 1380, 750, size=36, color=CAPT, dt=0.3),
    num("m44", 4400, 1380, 400, size=112, suf="만 달러+", color=GOLDT, v0=0, roll=0.9),
    label("five", "첫 5년 동안 낸 돈", 1380, 520, size=46, color=LIGHT),
    label("side", "머스크 측 주장", 1380, 640, size=44, color=REDT, dt=0.4),
    src("side", COURT),
], {"cue": {"musk": "머스크가", "left": "떠났습니다.", "side": "측은", "five": "5년", "m44": "4,400만"}}, trans="dissolve")

# 54 — 2019.3 이익 상한 회사(청사진): 비영리 집 아래로 관이 내려와 새 그릇이 그려지고, 금빛이 붉은 상한선 아래까지 차오름
_HOUSE = [[[760, 300], [760, 190], [960, 100], [1160, 190], [1160, 300], [760, 300]]]
put(54, [
    dpath(0, _HOUSE, draw=0.8, width=4, color="#d6e2ec"),
    label(0.4, "비영리 오픈AI", 960, 262, size=44, color=LIGHT),
    label(0.2, "2019.3", 560, 190, size=60, color=GOLDT),
    dpath("oa", [[[960, 300], [960, 430]]], draw=0.5, width=4, color="#d6e2ec"),
    X("nxg2_vessel", "cap", x=960, y=780, w=380, h=330, cap=0.74, fill=0.4, fdur=1.2, draw=0.7),
    word("cap", "이익 상한 회사", 430, 430, size=72, color=REDT),
    label("cap", "상한", 1235, 552, size=44, color=REDT, dt=0.5, align="left"),
], {"cue": {"oa": "오픈AI는", "cap": "*이익"}, "mus": "breakthrough"}, group="struct", bg="blueprint", trans="dissolve")

# 55 — 넉 달 뒤 마이크로소프트 10억 달러(같은 청사진): 오른쪽에서 관이 들어와 금빛이 그릇으로 쏟아짐
put(55, [
    dpath(0.1, [[[1920, 400], [1240, 400], [1240, 470], [1090, 470]]], draw=0.8, width=4, color="#d6e2ec"),
    label(0.3, "마이크로소프트 · 2019.7.22", 1480, 330, size=42, color=LIGHT),
    flow("bil", 1700, 400, 1040, 560, n=80, speed=0.55, bend=0.05, w=26),
    num("bil", 10, 1610, 545, size=100, suf="억 달러", color=GOLDT, v0=0, roll=0.8),
    label("inv", "투자", 1620, 650, size=46, color=GRAYT),
], {"cue": {"bil": "*10억", "inv": "투자했습니다."}}, group="struct", bg="blueprint")

# 56 — GPT-2(2019.2.14) 15억 개 · 단계적 공개: 금고 안 큰 신경망 → '전체'에 창살이 내려와 붉은 자물쇠 → 작은 모델부터 하나씩 나오고 마지막에 금고가 열림
put(56, [
    X("nxg2_release", 0, x=1280, y=440, R=245, hot="p15", lock="all", steps=["step", 7.6, 8.0], open=8.4,
      spots=[[290, 650, 62], [520, 590, 84], [780, 520, 106]]),
    label(0, "GPT-2 · 2019.2.14", 520, 120, size=46, color=GRAYT),
    num("p15", 15, 520, 255, size=130, suf="억 개", color=GOLDT, v0=1, roll=0.8),
    label("p15", "파라미터", 520, 340, size=46, color=LIGHT, dt=0.3),
    *[label(t, s, x, y, size=38, color=GRAYT) for t, s, x, y in (("step", "1단계", 290, 760), (7.6, "2단계", 520, 730), (8.0, "3단계", 780, 690))],
    label(8.4, "전체 공개", 1280, 800, size=46, color=GOLDT),
], {"cue": {"p15": "15억", "all": "전체", "step": "단계적으로"}}, trans="dissolve")

# 57 — 왜 계산에 돈을 모았을까(우주): 사방의 금빛 흐름이 한 점(계산)에 모이고 → '키우면'에서 곧은 선이 뻗어 → 그 선이 2020.1 논문 그림이 됨
_PP = [1150, 130, 1730, 760]           # 논문 한 장
put(57, [
    space(0, seed=57, drift=4, a=0.8),
    *[flow(round(0.2 + 0.3 * i, 2), x0, y0, 560, 430, n=95, speed=0.38, bend=b, w=44)
      for i, (x0, y0, b) in enumerate([(0, 70, 0.15), (1100, 0, -0.18), (0, 820, -0.12), (980, 880, 0.2)])],
    orb(0.3, 560, 430, r=80),
    label(0.8, "계산", 560, 560, size=46, color=LIGHT),
    orb("good", 560, 430, r=120, fin=0.8),
    dpath("num", [[[620, 470], [1290, 680]]], draw=0.9, width=5, color=GOLDT),
    dpath("jan", [[[_PP[0], _PP[1]], [_PP[2], _PP[1]], [_PP[2], _PP[3]], [_PP[0], _PP[3]], [_PP[0], _PP[1]]]], draw=0.7, width=3, color="#d8d1c1"),
    I("text", "jan", s="Scaling Laws for", x=1440, y=215, size=44, font="serif", color=LIGHT, enter="fade", dt=0.4),
    I("text", "jan", s="Neural Language Models", x=1440, y=270, size=40, font="serif", color=LIGHT, enter="fade", dt=0.5),
    label("jan", "arXiv · 2020.1", 1440, 335, size=38, color=GOLDT, dt=0.7),
    dpath("jan", [[[1200, 395 + 30 * i], [1680 - (120 if i % 3 == 2 else 0), 395 + 30 * i]] for i in range(5)], draw=0.8, width=2, color="#6f6c66", dt=0.8),
    dpath("pap", [[[1230, 560], [1230, 720], [1650, 720]]], draw=0.5, width=2.5, color="#d8d1c1"),
    dpath("pap", [[[1240, 575], [1640, 705]]], draw=0.6, width=5, color=GOLDT, dt=0.3),
], {"cue": {"good": "키우면", "num": "숫자로", "jan": "2020년", "pap": "논문입니다."}, "mus": "signal"}, trans="dissolve")


# ===================================================================================================== 3장 · 크기의 법칙
# 58 — 장 표지(우주) → 휴대폰(견본 4번째 화면의 부름): '오늘 저녁 메뉴는'이 쳐지고 다음 낱말 셋이 떠오름, 카메라가 다가감
put(58, [
    space(0, seed=58, drift=4, out=2.3),
    label(0.1, "3장", 960, 330, size=64, color=GRAYT, out=2.2),
    word(0.3, "크기의 법칙", 960, 470, size=120, color="#ffffff", out=2.2),
    nphone(2.3, 960, 450, chips=(("김치찌개", "c1"), ("치킨", "c1"), ("뭐야", "c1")), typeT="typ", w=330, size=34),
    label("rec", "다음 낱말 추천", 1450, 560, size=48, color=GOLDT),
], {"cue": {"typ": "오늘", "c1": "다음", "rec": "추천합니다."}, "cam": [("c1", 960, 500, 1.22, 1.4)]}, trans="black")

# 59 — 휴대폰 화면 속으로 빨려 들어가면(청사진) 언어 모델 기계: 지금까지 나온 낱말이 신경망으로 흘러가고, 다음 낱말 후보가 막대와 함께 나오고, 하나를 맞힘
put(59, [
    X("nxg2_lm", 0, x=0, y=0, words=[["오늘", 230], ["저녁", 460], ["메뉴는", 700]], wy=440, bw=200, net=[1080, 440, 440, 470],
      outs=[["김치찌개", 0.62], ["치킨", 0.28], ["뭐야", 0.10]], ox=1400, oy=320, dy=120, bl=250, bx=230, rd="seen", nx="next", pk="hit"),
    word("lm", "언어 모델", 1080, 130, size=80, color=LIGHT),
], {"cue": {"lm": "언어", "seen": "지금까지", "next": "다음에", "hit": "맞히는"}}, bg="blueprint", trans="zoom", zoomAt=[960, 330])

# 60 — 손실(분필 칠판): 정답에 준 확률 ↔ 손실의 언덕, 공이 낮은 확률 쪽으로 오르면 손실(붉은 막대)이 커지고, 높은 확률 쪽으로 굴러 내려가면 작아짐
_HB = [560, 170, 1460, 700]
_HILL = dict(box=_HB, f="nll", col=LIGHT, xl="정답에 준 확률", yl="손실", bar=True, pbar=True, rb=24, hill=True, gl=[[0.5, "50%"], [0.01, "1%"]])
put(60, [
    X("nxg2_curve", 0, x=0, y=0, draw="loss", dd=1.2, ball=[["ans", 0.6, "ivory"], ["low", 0.04, "red"], ["good", 0.92, "gold"]], **_HILL),
    word("loss", "손실", 1700, 320, size=130, color=REDT),
], {"cue": {"loss": "*손실*이라는", "ans": "정답", "low": "낮게", "good": "낮을수록"}}, bg="chalk", trans="dissolve")

# 309 — 예: 정답 '김치찌개'에 절반(50%)을 주면 공은 낮은 곳(손실 작다), 100분의 1(1%)을 주면 언덕 꼭대기(손실 크다) → 다시 굴러 내려감 = 더 자신 있게
put(309, [
    X("nxg2_curve", 0, x=0, y=0, dd=0, guide=True, trail=True,
      ball=[[0, 0.92, "gold"], ["half", 0.5, "ivory"], ["hund", 0.01, "red"], ["less", 0.5, "gold"], ["sure", 0.95, "gold"]], **_HILL),
    I("text", 0, s="손실", x=1700, y=320, size=130, font="serif", color=REDT, **{"in": "none"}),
    label(0.2, "정답 · 김치찌개", 1630, 470, size=44, color=GOLDT),
    label("small", "작다", 470, 640, size=44, color=REDT, out="hund"),
    label("big", "크다", 470, 215, size=50, color=REDT, out="less"),
], {"cue": {"half": "절반쯤", "small": "작고,", "hund": "100분의", "big": "큽니다.", "less": "줄었다는", "sure": "자신"}}, bg="chalk", trans="cut")

# 61 — 2020.1 카플란과 동료 아홉 명: 논문 제목 아래 분필 사람이 하나(금빛 · 카플란) 그리고 아홉이 그려지고 → '꼼꼼하게'에서 수많은 실험 점이 찍힘
_PX = [(180 + 165 * (i % 5), 390 + 220 * (i // 5)) for i in range(10)]      # 저자 열 명 (마지막 = 다리오 아모데이)
put(61, [
    I("text", 0, s="Scaling Laws for Neural Language Models", x=560, y=150, size=44, font="serif", color=LIGHT, enter="wipe", w=1000),
    label(0.3, "arXiv 2001.08361 · 2020.1.23 · 오픈AI", 560, 225, size=32, color=GRAYT),
    X("nxg2_people", 0, x=0, y=0, pts=_PX, sz=130, ts=["kaplan"], at="nine", step=0.09, hl={"0": "gold"}),
    label("kaplan", "재러드 카플란", _PX[0][0], 525, size=36, color=GOLDT, dt=0.3),
    X("nxg2_scatter", "loss", x=0, y=0, box=[1120, 170, 1800, 720], at="meas", dur=1.8, n=170, out=9.4, odur=0.5),
    label("loss", "손실", 1170, 150, size=40, color=GRAYT, out=9.4),
    label("loss", "크기 · 글 · 계산", 1640, 780, size=38, color=GRAYT, out=9.4),
], {"cue": {"kaplan": "재러드", "nine": "아홉", "loss": "손실이", "meas": "꼼꼼하게"}}, group="kaplan", trans="dissolve")

# 62 — 마지막 저자 다리오 아모데이: 마지막 분필 사람이 붉게 → 오른쪽에 그 얼굴(실사, 49에서 본 사람), '앤트로픽을'에서 이름표
put(62, [
    X("nxg2_people", "dario", x=0, y=0, pts=[_PX[9]], sz=130, ts=[0], hl={"0": "red"}),
    I("circle", "dario", x=_PX[9][0], y=_PX[9][1] + 30, rx=95, ry=105, color=REDT, width=5),
    cine("dario", 1450, 420, 760, 720, img="st_amodei", zoom=(1.3, 1.4), fx=0.48, fy=0.3, feather=0.16, fin=0.6),
    dpath("dario", [[[935, 600], [1100, 520]]], draw=0.4, width=2.5, color=LIGHT),
    label("dario", "다리오 아모데이", _PX[9][0], 745, size=36, color=REDT, dt=0.2),
    label("dario", "2023년 영상", 1450, 805, size=34, color=CAPT, dt=0.3),
    label("anth", "훗날 앤트로픽 창업", 1450, 110, size=54, color=REDT),
    src("dario", SEN23B),
], {"cue": {"dario": "다리오", "anth": "앤트로픽을"}, "hero": True}, group="kaplan")

# 63 — 세 손잡이(청사진 기계): 손잡이 셋이 그려지고 '돌린'에서 들썩, '크기'에 신경망이 커지고, '읽힌'에 글이 흘러들고, '계산의'에 전기가 들어감
_DL = [[560, 640], [960, 640], [1360, 640]]
_K63 = 7.0                              # 63 의 길이(초) — 64 에서 이름표를 바꿔 다는 시각 계산용
put(63, [
    X("nxg2_dials", 0, x=0, y=0, dials=_DL, R=86, net=[960, 260, 640, 300], spin="turn", d=["size", "text", "comp"]),
    label("size", "크기", 560, 805, size=48, color=LIGHT, out=_K63 + 0.9),
    label("text", "글의 양", 960, 805, size=48, color=LIGHT, out=_K63 + 1.7),
    label("comp", "계산", 1360, 805, size=48, color=LIGHT, out=_K63 + 3.2),
], {"cue": {"turn": "돌린", "size": "크기,", "text": "읽힌", "comp": "계산의"}}, group="knobs", bg="blueprint", trans="dissolve")

# 64 — 사람으로 치면(같은 기계): 신경망 둘레에 금빛 머리 윤곽이 그려지고, 이름표가 머리 크기 · 읽은 책 · 공부 시간으로 바뀜
_HEAD = [[[870, 600], [800, 520], [690, 440], [655, 330], [680, 205], [770, 120], [900, 78], [1040, 80], [1160, 130], [1240, 215],
          [1262, 300], [1300, 360], [1265, 380], [1275, 430], [1250, 470], [1200, 495], [1140, 500], [1110, 600]]]
put(64, [
    dpath("head", _HEAD, draw=1.1, width=5, color=GOLDT),
    label("head", "머리 크기", 560, 805, size=48, color=GOLDT),
    label("book", "읽은 책", 960, 805, size=48, color=GOLDT),
    label("time", "공부 시간", 1360, 805, size=48, color=GOLDT),
], {"cue": {"head": "머리의", "book": "읽은", "time": "공부한"}}, group="knobs", bg="blueprint")

# 65 — 파라미터(우주): 그 머릿속 신경망으로 빨려 들어가면 연결마다 숫자가 붙어 있고, 학습하며 조금씩 바뀌고, '연결의'에서 연결이 빛남
put(65, [
    space(0, seed=65, drift=3, a=0.6),
    X("nxg2_weights", 0, x=0, y=0, box=[260, 250, 1660, 760], layers=[4, 6, 6, 4], num="cnt", adj="adj", glow="link", frac=0.24),
    word("cnt", "파라미터", 960, 140, size=96, color=LIGHT),
], {"cue": {"cnt": "*파라미터*의", "adj": "조금씩", "link": "연결의"}}, trans="zoom", zoomAt=[960, 360])

# 66 — 토큰(분필 칠판): '오늘 저녁 메뉴는'이 낱말로 잘리고, '메뉴는'이 붉은 선에 '메뉴 | 는' 조각으로 잘린 뒤, 조각들이 차례로 모델에 들어감
put(66, [
    word("tok", "토큰", 960, 150, size=100, color=GOLDT),
    X("nxg2_tokens", 0, x=0, y=0, parts=[["오늘", 0], ["저녁", 1], ["메뉴", 2], ["는", 2]], cx=760, ty=450, size=118,
      cut="unit", cut2="piece", feed="read", to=[1560, 400], nw=380, nh=300),
], {"cue": {"tok": "*토큰*으로", "unit": "낱말이나", "piece": "조각으로,", "read": "모델이"}}, bg="chalk", trans="dissolve")

# 67 — 결과는 단순: 손실 공이 정해진 곡선을 따라 굴러 내려감 ('발목을'에 붉은 사슬이 걸렸다 '않는 한'에 풀림, 손잡이가 하나씩 켜질 때마다 한 걸음)
_LB = [430, 180, 1480, 700]
_LAW = dict(box=_LB, f="pow", D=2, A=4, B=0.5, ylo=0.3, yhi=5, xl="크기 · 글 · 계산", yl="손실")
put(67, [
    X("nxg2_curve", 0, x=0, y=0, m=0, draw="simple", dd=1.2, col=LIGHT, rb=22, trail=True, hill=True,
      ball=[["ankle", 1.3, "ivory"], ["any", 4, "ivory"], ["grow", 11, "gold"], ["loss", 30, "gold"], ["steady", 92, "gold"]],
      chain=["ankle", "un"], **_LAW),
    word("simple", "놀라울 만큼 단순", 1180, 120, size=64, color=LIGHT),
    *[x for j, (c, s) in enumerate((("any", "크기"), ("grow", "글"), ("loss", "계산")))
      for x in (dicon("three", "oa_knob", 1720, 290 + 170 * j, s=1.1, draw=0.5, dt=round(0.2 * j, 2), glow=c, glowR=110),
                label("three", s, 1600, 302 + 170 * j, size=40, color=LIGHT, dt=round(0.2 * j + 0.1, 2), align="right"))],
], {"cue": {"simple": "놀라울", "ankle": "발목을", "un": "않는", "three": "세", "any": "어느", "grow": "키워도", "loss": "손실은",
            "steady": "꾸준히"}, "mus": "signal"}, trans="dissolve")

# 68 — 같은 그래프(같은 자리 컷): '눈금으로'에서 두 축이 10배 간격으로 다시 펴지며 곡선이 곧은 직선이 되고, '곧은'에서 금빛으로
put(68, [
    X("nxg2_curve", 0, x=0, y=0, lg="eye", ldur=1.6, dd=0, col=LIGHT, rb=22, hill=True, ball=[[0, 92, "gold"]], x10=3.0, **_LAW),
    X("nxg2_curve", "line", x=0, y=0, m=1, draw=0, dd=0.8, col=GOLDT, cw=8, noAxes=True, **_LAW),
    word("line", "곧은 직선", 1260, 230, size=96, color=GOLDT),
    label("tick", "10배 간격 눈금", 1260, 120, size=44, color=GRAYT),
], {"cue": {"tick": "10배", "eye": "눈금으로", "line": "*곧은"}}, trans="cut")

# 69 — 스케일링 법칙(우주): 그 직선이 별 사이로 뻗고, 10배 눈금이 하나씩 켜지며 일곱 자릿수 · 1,000만 배 넘는 범위
put(69, [
    space(0, seed=69, drift=3, a=0.85),
    X("nxg2_curve", 0, x=0, y=0, box=[280, 230, 1640, 650], f="pow", D=7, A=4, B=0.25, ylo=0.05, yhi=6, m=1, draw=0.2, dd=1.4,
      col=GOLDT, cw=7, beam=True, tk="seven", tks=0.2, ks=30, xl="계산", yl="손실", run="range", rdur=1.6),
    word("law", "스케일링 법칙", 960, 130, size=90, color=GOLDT),
    label("law", "카플란 외 · 2020", 960, 215, size=40, color=GRAYT, dt=0.4),
    num("tm", 1000, 1460, 380, size=84, v0=1, suf="만 배+", color=LIGHT, roll=0.8),
], {"cue": {"law": "*스케일링", "range": "직선은", "seven": "일곱", "tm": "1,000만"}}, trans="dissolve")

# 70 — 큰 모델일수록 같은 글에서 더 많이 배움(분필 칠판): 똑같은 글 비가 두 신경망에 내리고, 큰 신경망이 훨씬 많이 붙잡아 금빛으로 차오름
put(70, [
    X("nxg2_sieve", 0, x=0, y=0, nets=[[560, 540, 300, 240, [3, 4, 3], 0.16], [1320, 520, 640, 420, [5, 8, 9, 8, 5], 0.82]],
      top=200, at=1.0, gap=0.06, n=56, v=560, rw=260),
    dicon(0.1, "oa_books", 560, 120, s=0.42, draw=0.6),
    dicon(0.1, "oa_books", 1320, 120, s=0.42, draw=0.6),
    label("same", "같은 양의 글", 940, 130, size=46, color=LIGHT),
    label(0.4, "작은 모델", 560, 780, size=46, color=GRAYT),
    label("big", "큰 모델", 1320, 795, size=52, color=GOLDT),
], {"cue": {"big": "큰", "same": "같은"}}, bg="chalk", trans="dissolve")

# 71 — 왜 중요했나 = 결과를 미리 앎(청사진): 잰 직선을 안개 속으로 점선으로 이어 그려 과녁을 미리 찍고, '얼마를'에 가로(돈) · '좋아질지'에 세로(손실)를 읽음
_PB = [380, 200, 1560, 700]
_PRED = dict(box=_PB, D=7, A=4, B=0.25, ylo=0.01, yhi=8, known=4)
put(71, [
    X("nxg2_predict", 0, x=0, y=0, ext="pre", tgt="why", cost="cost", gain="good", xl="계산", yl="손실", **_PRED),
    word("pre", "미리 안다", 960, 110, size=88, color=GOLDT, out="end"),
], {"cue": {"pre": "*미리", "why": "때문입니다.", "cost": "얼마를", "good": "좋아질지"}}, group="pred", bg="blueprint", trans="dissolve")

# 72 — GPT-4(같은 청사진): 계산 1/1,000 이하의 작은 모델 점들이 켜지고, 그 차이(×1,000)가 괄호로, '정확히'에서 GPT-4 가 과녁에 내려앉음
put(72, [
    X("nxg2_gpt4", 0, x=0, y=0, dots="small", br="k1", land="exact", ks=[1.4, 2.1, 2.8, 3.4, 4.0], **_PRED),
    label("gpt4a", "GPT-4 기술 보고서 · 2023.3", 960, 100, size=44, color=LIGHT),
    label("gpt4a", "“no more than 1/1,000th the compute”", 960, 165, size=32, color=GRAYT, dt=0.5),
    label("k1", "계산 1/1,000", 1307, 800, size=42, color=GOLDT, dt=0.4),
    label("exact", "GPT-4", 1560, 430, size=52, color=GOLDT),
], {"cue": {"gpt4a": "GPT-4를", "k1": "1,000분의", "small": "작은", "exact": "정확히"}}, group="pred", bg="blueprint")
