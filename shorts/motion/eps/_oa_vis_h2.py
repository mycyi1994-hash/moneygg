"""오픈AI 편 대본 v2.1 화면 h2 (2026-11-11) — 2장 '믿음의 시작' · 3장 '크기의 법칙' (pos 18~58, 41비트).
안내 = scratchpad/p2/brief_v2vis.md. 공통 조각 = _oa_nx.py · 앞 구간 조각(nxg1_ · nxg2_ · nxg3_, 이미 실려 있음) · 이 구간 전용 = web/scenes/paper_noir_h2.js (nxh2_…).
사실·숫자·이름·날짜·인용은 자막 · 화면 메모 · 사실표(scratchpad/openai/facts.csv)와 같게. 논문·블로그 첫 쪽은 제목·저자·날짜·실제 문장만 직접 조판(nxh2_paper).

흐름 (바탕을 돌림: 우주 · 인화지 문서 · 분필 칠판 · 청사진 · 실사)
  43 장 표지 → 알렉스넷 논문 첫 쪽(세 이름에 형광펜) · 세 사람 → 분필 알렉스넷  ┐ 한 장면(h2alex)
  304 사진 → 알렉스넷 → '배' · 1,000칸 두 벽 15.3% / 26.2%                       ┘
  45 (g1 그대로) 실사 GTX 580 두 장 → 415 화면의 점이 한꺼번에 켜지고 → 같은 점이 신경망 곱셈 격자로
  46 같은 논문 첫 쪽(서론 마지막 문장 형광펜) + 모래시계 · 47 두 사진(수츠케버 · 젠슨 황)이 분필 선으로
  406 2014년 발표 분필 판: [큰 데이터] + [아주 큰 신경망] → [성공] (6장 k172 에서 다시 띄움: nxh2_slide done=True)
  37 2009 올트먼 실사 + YC 블로그 글 → 스타트업 불빛이 AGI 로 모임 ┐ 한 장면(h2agi)
  38 그 핵이 사람보다 커지며 붉어짐, 밤 지구(NASA) 위로 그늘   ┘
  39 밤 들판의 작은 연구소: 두 사람(실사)의 길이 문 앞에서 만남 → 문이 열리고 종이가 날아옴 → 40 창립 글(인화지) + 사슬이 끊김
  41 (g1 그림 + 젊은 연구자 둘) · 49 아모데이 실사 → 3.4개월마다 두 배로 솟는 빛 기둥 ┐ 50 30만 배 · 무어의 법칙 확대 원 (h2aic)
  56 분필 상자(부피 = 파라미터) GPT-1 · GPT-2 → GPT-2 블로그 글 ┐ 403 상자 꼭대기를 잇는 점선이 빈 큰 상자 앞에서 멈추고 물음표 (h2cube)
  58 3장 표지 → 휴대폰 → 언어 모델 기계 · 309 손실 언덕 · 61 스케일링 법칙 논문 첫 쪽 → 실험 점 → 아모데이 실사
  63 손잡이 셋 → 머리 · 책 · 시간 · 65 파라미터(우주) → 토큰(조각) · 67 (g2 그대로) · 68 곧은 직선 → 우주를 가로지르는 일곱 자릿수
  434 보통 자가 10배 눈금으로 펴지고 점들이 한 줄로 · 70 같은 글 비 → '크기' 손잡이에 금빛
  407 작은 모델 다섯 → 점 → 직선 → 큰 모델 쪽 점선 · 430 실사 선박 모형 수조(1910년대) → 분필 모형 배 → 큰 배 · 72 같은 그래프에 GPT-4 착지
  73 '설계도' + 상자 계단에 GPT-3 상자가 떨어짐 · 431 모래시계와 5,500년 · 422 GPT-3 논문 첫 쪽 + 예시 카드
  77 친칠라 논문 첫 쪽(한 줄 형광펜) → 상자 ×2 ↔ 책 ×2 · 78 (g3 그림 + 손잡이 '글의 양' 금빛) · 33 (g1 그대로)
  34 칩 계단(청사진) ┐ 416 계단 위로 솟는 '가치' 곡선 ┐ 417 사이의 '이익' → 미래의 화폐 (h2stair)
  35 같은 계단 ×1,000 자리에 애빌린 위성 사진 + 원자로 → 다음 자릿수 · 80 (g3 다리 그림) · 408 값이 뛰는 직선 → 올트먼 실사 + 금화 기둥
  52 같은 계단 앞의 작은 저금통 '비영리'
"""
import math

from ._kit import I
from ._oa import V, num
from ._oa_nx import cine, dicon, dpath, flow, ground, orb, space, trace
from ._oa_nx import phone as nphone
from ._oa_vis_mj import label, src, word

LIGHT, GOLDT, REDT, GRAYT = "#f3efe6", "#e8c75a", "#d0655b", "#a7a296"
CAPT = "#bdb6a6"
JUR = "Photo: Steve Jurvetson, CC BY 2.0"
JH23 = "Photo: 總統府 (Office of the President, Taiwan), CC BY 2.0"
SEN23B = "영상: 미국 상원 법사위 2023.7.25"

# 같은 장면(group)을 잇는 비트의 길이(초) — 앞 비트 조각을 뒤 비트의 순간에 사라지게 할 때 씀 (저장된 목소리 기준, 대본을 고치면 다시 잴 것)
DUR = {43: 12.995, 37: 13.449, 49: 15.069, 56: 14.942, 34: 6.607, 416: 13.108}

VIS = {}


def put(k, items, kw=None, **vk):
    VIS[k] = {"vis": V(items, **vk), "kw": kw or {}}


def X(typ, t=0, **kw):
    """스스로 움직이는 조각 (등장 효과 없이)."""
    return I(typ, t, **{"in": "none", **kw})


def paper(t, x, y, w, h, **kw):
    """직접 조판한 논문 첫 쪽 · 블로그 글 (인화지)."""
    return X("nxh2_paper", t, x=x, y=y, w=w, h=h, **kw)


def fixed(it: dict) -> dict:
    it["depth"] = 0
    return it


def arrow(x0, y0, x1, y1, head=20):
    a = math.atan2(y1 - y0, x1 - x0)
    return [[[x0, y0], [x1, y1]], [[x1 - head * math.cos(a - 0.45), y1 - head * math.sin(a - 0.45)], [x1, y1],
                                   [x1 - head * math.cos(a + 0.45), y1 - head * math.sin(a + 0.45)]]]


def stick(x, y, s=1.0):
    """분필 사람 선 (발 = x, y)."""
    head = [[x + 15 * s * math.cos(a / 10 * 6.283), y - 62 * s + 15 * s * math.sin(a / 10 * 6.283)] for a in range(11)]
    return [head, [[x, y - 47 * s], [x, y - 20 * s]], [[x, y - 20 * s], [x - 12 * s, y]], [[x, y - 20 * s], [x + 12 * s, y]],
            [[x, y - 40 * s], [x - 15 * s, y - 26 * s]], [[x, y - 40 * s], [x + 15 * s, y - 26 * s]]]


def presenter(x, y, h):
    """발표하는 분필 사람 (발 = x, y · 키 h, 왼팔을 판 쪽으로 뻗음)."""
    r = h * 0.11
    head = [[round(x + r * math.cos(a / 12 * 6.283), 1), round(y - h + r + r * math.sin(a / 12 * 6.283), 1)] for a in range(13)]
    sy = y - h + 2.9 * r
    return [head, [[x, y - h + 2 * r], [x, y - h * 0.42]], [[x, y - h * 0.42], [x - h * 0.13, y]], [[x, y - h * 0.42], [x + h * 0.13, y]],
            [[x, sy], [x - h * 0.34, sy - h * 0.12]], [[x, sy], [x + h * 0.16, sy + h * 0.24]]]


# ===================================================================================================== 2장 · 믿음의 시작
# 43 — 장 표지(우주) → 알렉스넷 논문 첫 쪽(인화지): 세 이름이 불릴 때마다 형광펜 · 오른쪽에 세 사람 → '알렉스넷을'에서 분필 알렉스넷이 그려짐
ALEX = dict(kind="conf", title=["ImageNet Classification with Deep", "Convolutional Neural Networks"], ts=33,
            authors=["Alex Krizhevsky      Ilya Sutskever      Geoffrey E. Hinton"], asz=21, aff="University of Toronto", venue="NIPS 2012")
put(43, [
    space(0, seed=43, drift=4, out=2.5, odur=0.6),
    label(0.1, "2장", 960, 330, size=64, color=GRAYT, out=2.4),
    word(0.3, "믿음의 시작", 960, 470, size=120, color="#ffffff", out=2.4),
    paper(2.6, 560, 440, 700, 830, **ALEX, bars=16, hl=[["aff", 2.9, "gold"], ["a0", "alex", "red", "Alex Krizhevsky"],
                                                       ["a0", "ilya", "gold", "Ilya Sutskever"], ["a0", "hin", "red", "Geoffrey E. Hinton"]],
          out=DUR[43] + 0.1, odur=0.5),
    label(2.6, "토론토 대학교 연구실 · 2012", 1400, 110, size=44, color=GRAYT, out="net"),
    X("nxg2_people", 0, x=0, y=0, pts=[[1070, 290], [1420, 290], [1730, 290]], sz=150, ts=["alex", "ilya", "hin"], hl={"1": "gold"}, out="net", odur=0.5),
    label("alex", "알렉스 크리제브스키", 1070, 470, size=30, color=LIGHT, out="net"),
    label("ilya", "일리야 수츠케버", 1420, 470, size=36, color=GOLDT, out="net"),
    label("hin", "제프리 힌턴", 1730, 470, size=34, color=LIGHT, out="net"),
    label("hin", "두 사람의 스승", 1730, 528, size=30, color=GRAYT, dt=0.3, out="net"),
    X("nxg1_alex", "net", x=1010, y=460, s=0.75, draw=0, flow=99, out=DUR[43] + 4.0, odur=0.6),
    word("net", "알렉스넷", 1400, 700, size=90, color=GOLDT, dt=0.6, out=DUR[43] + 0.2),
    src(2.4, "논문: Krizhevsky · Sutskever · Hinton (NIPS 2012)", out=DUR[43] + 0.1),
], {"cue": {"alex": "알렉스", "ilya": "일리야", "hin": "제프리", "net": "알렉스넷을"}}, group="h2alex", trans="black")

# 304 — (같은 장면) 사진 속 사물이 알렉스넷으로 흘러가 '배'를 맞힘 → '1,000가지로'에서 1,000칸 벽 → 2위 팀 벽과 나란히, 153칸 · 262칸이 붉게
put(304, [
    label("photo", "사진 속 사물", 470, 250, size=44, color=LIGHT, out="k1000"),
    *[dicon("photo", nm, 245 + j * 150, 400, s=0.5, draw=0.5, dt=round(0.15 * j, 2), out="k1000") for j, nm in enumerate(["apple", "ship", "house", "clock"])],
    dpath("guess", arrow(780, 460, 985, 460), draw=0.5, width=4, color=LIGHT, out="k1000"),
    flow("guess", 1020, 460, 1790, 460, n=46, speed=0.55, bend=0.0, out="k1000"),
    label("ans", "→ 정답: 배", 1600, 640, size=50, color=GOLDT, out="k1000"),
    X("nxg1_wall", "k1000", x=520, y=455, cols=40, rows=25, cs=15, draw=0, red=[153, "p153"], rdur=1.2, win="ahead", seed=11),
    num("k1000", 1000, 1400, 440, size=110, color=GOLDT, v0=6, roll=0.8, suf="가지", out="e26"),
    label("inet", "이미지넷 대회 · 2012", 1400, 290, size=44, color=GRAYT, out="e26"),
    label("cand", "알렉스넷", 520, 205, size=50, color=LIGHT),
    label("cand", "후보 5개 안에 정답이 없던 비율", 960, 95, size=44, color=GRAYT, out="deep"),
    word("p153", "15.3%", 520, 730, size=78, color=GOLDT),
    label("e26", "2위 팀", 1400, 205, size=50, color=GRAYT),
    X("nxg1_wall", "e26", x=1400, y=455, cols=40, rows=25, cs=15, draw=0, red=[262, "p262"], rdur=1.4, seed=12),
    word("p262", "26.2%", 1400, 730, size=78, color=REDT),
    label("p262", "낮을수록 좋음", 1400, 805, size=36, color=GRAYT, dt=0.5),
    label("ahead", "크게 앞섬", 520, 805, size=40, color=GOLDT),
    label("deep", "딥러닝 시대를 연 연구", 960, 95, size=50, color=GOLDT),
    src(0.2, "알렉스넷 논문 (NIPS 2012)"),
], {"cue": {"photo": "사진", "guess": "알아맞히는", "ans": "신경망입니다.", "k1000": "1,000가지로", "inet": "이미지넷", "cand": "후보",
            "p153": "15.3%", "e26": "2위", "p262": "26.2%", "ahead": "앞질러", "deep": "딥러닝"}}, group="h2alex")

# 415 — 화면의 점 격자: 한 점씩이 아니라 '동시에' 모두 켜져 그림(돛배)이 됨 → '그래서'에서 같은 점이 신경망 곱셈 격자로 바뀌고 '한꺼번에' 모든 칸이 곱해짐
put(415, [
    cine("so", 960, 390, 1260, 760, img="h2_die", zoom=(1.2, 1.45), fx=0.5, fy=0.48, feather=0.16, fin=1.0, leak=False,
         grade="saturate(0.75) brightness(0.42) contrast(1.25)"),
    X("nxh2_pix", 0.3, x=960, y=390, cols=48, rows=27, cs=22, one=0.4, on="same", morph="so", mul="all", sum="fit", ms=58),
    label(0.5, "화면의 점", 230, 300, size=46, color=LIGHT, out="so"),
    label(0.8, "한 점씩?", 230, 390, size=44, color=GRAYT, out="same", odur=0.2),
    word("same", "동시에", 230, 400, size=86, color=GOLDT, out="so"),
    label("so", "GTX 580 칩 속 (GF110)", 1640, 790, size=32, color=GRAYT, dt=0.6),
    src("so", "Photo: Fritzchens Fritz (GF110 칩), CC0"),
    label("net", "신경망의 곱셈", 230, 300, size=46, color=LIGHT),
    label("mul", "칸마다 곱하기 ×", 230, 380, size=36, color=GRAYT),
    word("all", "한꺼번에", 230, 500, size=74, color=GOLDT),
    label("fit", "꼭 알맞았다", 960, 800, size=50, color=GOLDT),
], {"cue": {"same": "동시에", "so": "그래서", "net": "신경망의", "mul": "곱셈을", "all": "한꺼번에", "fit": "알맞았습니다."}},
    trans="dissolve")

# 46 — 같은 논문 첫 쪽(43): 서론 마지막 문장에 형광펜 · 오른쪽 모래시계 위쪽의 칩·데이터가 떨어져 아래에 금빛 '결과'
ALEX46 = dict(ALEX, bars=6, sec="1   Introduction", bars2=2,
              body=["Our network takes between five and six days to train on two",
                    "GTX 580 3GB GPUs. All of our experiments suggest that our",
                    "results can be improved simply by waiting for faster GPUs",
                    "and bigger datasets to become available."])
put(46, [
    paper(0, 500, 440, 680, 830, **ALEX46, fin=0.5, hl=[["b2", 0.7, "gold", "simply by waiting for faster GPUs"], ["b3", 1.3, "gold", "and bigger datasets"]]),
    X("nxg1_glass", "fast", x=1080, y=470, w=200, h=230, draw=1.0, flow="wait", fdur=3.0),
    label("fast", "알렉스넷 논문 · 서론의 마지막 문장", 1440, 120, size=36, color=GRAYT),
    label("fast", "더 빠른 그래픽카드", 1530, 300, size=44, color=LIGHT, dt=0.3),
    label("data", "+ 더 큰 데이터", 1530, 380, size=44, color=LIGHT),
    word("wait", "기다리기만 해도", 1530, 520, size=66, color=GOLDT),
    I("underline", "wait", dt=0.7, x=1530, y=560, w=520, color=GOLDT, width=8),
    label("res", "결과는 더 좋아진다", 1530, 670, size=52, color=REDT),
    label("res", "결과", 1080, 760, size=40, color=GOLDT, dt=0.3),
    src(0, "알렉스넷 논문 (NIPS 2012)"),
], {"cue": {"fast": "빠른", "data": "데이터를", "wait": "기다리기만", "res": "결과는"},
    "cam": [(0.0, 520, 630, 1.75, 0.05), (1.9, 960, 440, 1.0, 1.0)]}, bg="chalk", trans="dissolve")

# 47 — 2023.3 엔비디아 GTC 대담: 두 사람(실사)이 마주 보고, 가운데 '클수록 좋다' → '믿음이'에서 두 사진이 분필 선으로 바뀌고 믿음만 빛남
put(47, [
    space(0, seed=47, drift=3, a=0.5, n=240),
    trace(0, 400, 415, 620, 770, img="sutskever", at="bel", dur=1.3, zoom=(3.0, 3.2), fx=0.6, fy=0.63),
    label(0.5, "일리야 수츠케버 (2014년 사진)", 400, 815, size=34, color=CAPT, out="bel"),
    trace("jh", 1520, 415, 620, 770, img="g2_jensen_2023", at="bel", dur=1.3, zoom=(1.2, 1.3), fx=0.5, fy=0.33),
    label("jh", "젠슨 황 · 엔비디아 CEO (2023년 사진)", 1520, 815, size=34, color=CAPT, out="bel"),
    label("gtc", "엔비디아 GTC 대담", 960, 270, size=46, color=LIGHT),
    label("gtc", "2023.3.22", 960, 345, size=44, color=GOLDT, dt=0.3),
    word("str", "클수록 좋다", 960, 470, size=92, color=GOLDT),
    label("very", "아주 강한 믿음", 960, 585, size=48, color=LIGHT),
    label("very", "“bigger is better”", 960, 655, size=34, color=GRAYT, dt=0.5),
    orb("bel", 960, 440, r=70, fin=0.8),
    src(0, JUR + " · " + JH23, out="bel"),
], {"cue": {"jh": "젠슨", "gtc": "대담에서", "str": "클수록", "very": "아주", "bel": "믿음이"}, "hero": True}, trans="dissolve")

# 406 — 2014년 발표(분필 판): 영사기 빛 아래 판이 그려지고 '2014', [큰 데이터] + [아주 큰 신경망] → ? → '성공은'에서 금빛 별 '성공 · 보장'
#       원문 인용 없이 요지만 (사실표 O10: 화면에 직접 인용하지 말 것). 6장 k172 에서 같은 판을 X("nxh2_slide", 0, done=True, …) 로 다시 띄움.
SLIDE = dict(x=830, y=420, w=1100, h=600)
put(406, [
    X("nxh2_slide", 0, **SLIDE, on=0.2, yr="yr", data="d", net="net", win="win"),
    orb(0.5, 830, 440, r=40, out="yr", odur=0.6),
    label(0.9, "믿음", 830, 560, size=44, color=GOLDT, out="yr"),
    dpath(0.6, presenter(1660, 760, 330), draw=1.0, width=4, color=LIGHT),
    label("talk", "일리야 수츠케버", 1660, 822, size=36, color=LIGHT),
], {"cue": {"talk": "발표에", "yr": "2014년", "d": "큰", "net": "신경망을", "win": "성공은"}}, bg="chalk", trans="dissolve")

# 37 — 같은 2014년: 2009년의 올트먼(실사) + Y콤비네이터 블로그 글 'Sam Altman for President' → '관심은'에서 흩어진 스타트업 불빛이 한 점(AGI)으로 모임
YC = dict(kind="web", site="Y Combinator Blog", title=["Sam Altman for President"], ts=40, date="February 21, 2014", authors=["by Paul Graham"],
          body=["I'm delighted to announce that Sam", "Altman has agreed to become president", "of Y Combinator starting next batch."], bs=26, bars=5)
put(37, [
    cine(0, 560, 440, 940, 880, img="altman09", zoom=(1.0, 1.1), fx=0.5, fy=0.26, feather=0.12, out="gwan", odur=0.7),
    label(0.6, "샘 올트먼 · 2009년 사진", 420, 800, size=38, color="#d9d3c4", out="gwan"),
    paper("yc", 1440, 380, 700, 600, **YC, hl=[["b1", "pres", "gold", "president"], ["b2", "pres", "gold", "of Y Combinator"]], out="gwan", odur=0.7),
    word("pres", "Y콤비네이터 새 사장", 1440, 790, size=60, color=GOLDT, out="gwan"),
    src(0.2, "Photo: Phil Glockner, CC BY 2.0 · Y Combinator 블로그 (2014.2.21)", out="gwan"),
    space("gwan", seed=38, drift=3, a=0.7, fin=0.8),
    X("nxg1_swarm", "gwan", x=0, y=0, c=[960, 360], n=300, go="man", grow=99, red=99, r=72),
    label("gwan", "수많은 스타트업", 330, 110, size=42, color=GRAYT, out="man"),
    word("agi", "AGI", 960, 640, size=110, color=GOLDT, out=DUR[37] + 0.2),
    label("agi", "범용 인공지능 · 사람처럼 생각하는 기계", 960, 730, size=40, color=GRAYT, dt=0.3, out=DUR[37] + 0.2),
], {"cue": {"yc": "Y콤비네이터는", "pres": "새", "gwan": "관심은", "man": "사람처럼", "agi": "AGI로"}, "hero": True}, group="h2agi", trans="dissolve")

# 38 — (같은 장면) 블로그 문장: 그 핵이 사람(분필)보다 커지며 붉어지고, 밤 지구(NASA)에 붉은 빛이 드리움
put(38, [
    label("blog", "샘 올트먼 블로그 · 'Machine intelligence, part 1'", 560, 92, size=36, color=GRAYT),
    I("text", "blog", s="“…probably the greatest threat to the continued existence of humanity.”", x=560, y=150, size=28, font="serif",
      color=LIGHT, enter="wipe", w=960, dur=1.4, dt=0.3, maxW=900),
    dpath("man", stick(470, 800, 3.2), draw=0.9, width=5, color=LIGHT),
    label("man", "사람", 470, 845, size=34, color=GRAYT, dt=0.5),
    X("nxh2_core", 0, x=960, y=360, r=72, k1=2.5, grow="beyond", red="threat"),
    cine("hum", 1560, 560, 440, 440, img="g6_earth", zoom=(1.0, 1.06), feather=0.04, fin=0.6, leak=False,
         grade="saturate(0.9) brightness(1.05) contrast(1.1)"),
    label("hum", "인류", 1270, 700, size=44, color=LIGHT, dt=0.3),
    word("threat", "가장 큰 위협", 1540, 280, size=84, color=REDT),
    src("hum", "밤 지구: NASA Earth Observatory 'Black Marble' (미국 정부 저작물)"),
], {"cue": {"blog": "블로그에", "man": "사람을", "beyond": "뛰어넘는", "hum": "인류의", "threat": "위협일"}}, group="h2agi")

# 39 — 2015.12.11 (밤 들판): 두 사람(실사)에게서 점선 길이 나와 작은 연구소 문 앞에서 만남 → 문이 열리고, 끝에 종이 한 장이 날아옴(창립 글)
put(39, [
    space(0, seed=55, drift=2, a=0.5, n=220),
    ground(0, hy=660, speed=0.04, a=0.75),
    X("nxg1_lab", 0, x=960, y=660, s=1.15, draw=1.0, lit=1.0, door="door", paper=7.4),
    word(0.1, "2015.12.11", 960, 130, size=90, color=LIGHT),
    cine(0.3, 290, 420, 380, 460, img="altman09", zoom=(1.7, 1.75), fx=0.5, fy=0.24, feather=0.2, fin=0.6),
    label(0.6, "샘 올트먼", 290, 690, size=40, color=LIGHT),
    cine(0.5, 1630, 420, 380, 460, img="sutskever", zoom=(3.2, 3.3), fx=0.61, fy=0.63, feather=0.2, fin=0.6),
    label(0.8, "일리야 수츠케버", 1630, 690, size=40, color=LIGHT),
    dpath("two", [[[420, 470], [600, 560], [780, 600], [930, 640]]], draw=1.2, width=4, color=GOLDT),
    dpath("two", [[[1500, 470], [1320, 560], [1140, 600], [990, 640]]], draw=1.2, width=4, color=GOLDT),
    label("meet", "두 사람의 길", 960, 260, size=46, color=GOLDT, out="door"),
    label("door", "오픈AI, 문을 열다", 960, 260, size=50, color=GOLDT),
    label("ilya", "연구 책임", 1630, 750, size=44, color=GOLDT),
    I("circle", "ilya", x=1630, y=420, rx=150, ry=190, color=GOLDT, width=4),
    src(0.3, "Photo: Phil Glockner, CC BY 2.0 · Steve Jurvetson, CC BY 2.0"),
], {"cue": {"two": "두", "meet": "만납니다.", "door": "문을", "ilya": "수츠케버가"}}, trans="dissolve")

# 40 — 창립 글 (39의 문 속으로): 'Introducing OpenAI' 인화지에 낱말이 불릴 때마다 형광펜 · 오른쪽 금빛 사슬이 '않고'에서 끊어지고 빛이 사람들에게
OPEN = dict(kind="web", site="OpenAI", title=["Introducing OpenAI"], ts=46, date="December 11, 2015", bs=27, bars=7,
            body=["OpenAI is a non-profit artificial intelligence", "research company. Our goal is to advance digital",
                  "intelligence in the way that is most likely to", "benefit humanity as a whole, unconstrained by a",
                  "need to generate financial return."])
put(40, [
    paper(0, 560, 440, 900, 820, **OPEN, fin=0.5,
          hl=[["b0", "np", "gold", "non-profit"], ["b3", "fin", "gold", "unconstrained by a"], ["b4", "fin2", "gold", "need to generate financial return."],
              ["b3", "hum", "gold", "benefit humanity as a whole,"], ["b1", "dig", "gold", "advance digital"], ["b2", "dig", "gold", "intelligence"]]),
    orb(0.3, 1480, 400, r=56),
    X("nxg1_chain", "fin", x=1170, y=400, len=620, lw=44, brk="free", draw=0.6),
    flow("hum", 1480, 450, 1180, 760, n=36, speed=0.4, bend=0.12),
    flow("hum", 1480, 450, 1480, 760, n=26, speed=0.45, bend=0.0),
    flow("hum", 1480, 450, 1780, 760, n=36, speed=0.4, bend=-0.12),
    X("nxg1_crowd", "hum", x=1480, y=820, n=22, w=640, lit=0.3),
    word("np", "비영리 연구 회사", 1480, 190, size=62, color=LIGHT, out="fin"),
    word("fin", "재정적 이익에 얽매이지 않고", 1480, 190, size=48, color=LIGHT, out="hum"),
    word("hum", "인류 전체에 이로운 방향으로", 1480, 190, size=48, color=GOLDT),
    src(0, "오픈AI 창립 글 'Introducing OpenAI' (2015.12.11)"),
], {"cue": {"np": "비영리", "fin": "재정적", "fin2": "이익을", "free": "않고", "hum": "인류", "dig": "디지털"}, "hero": True},
    trans="zoom", zoomAt=[960, 560])

# 41 — 공동 의장 (실사 둘) → '머스크와'에서 분필 선이 되고, 다섯 이름에서 금화(점선 = 약속)가 항아리로 → '안드레이'에서 젊은 연구자 둘이 합류
_NAMES = [("p1", 0.0, "머스크", 560), ("p1", 0.6, "올트먼", 760), ("p3", 0.0, "브록먼", 960), ("p4", 0.0, "호프먼", 1160), ("p5", 0.0, "틸 등", 1360)]
put(41, [
    trace(0, 480, 440, 940, 880, img="altman22", at="p1", dur=1.4, zoom=(1.7, 1.78), fx=0.57, fy=0.2, out="kar", odur=0.7),
    trace(0.3, 1440, 440, 940, 880, img="musk", at="p1", dur=1.4, zoom=(3.1, 3.25), fx=0.555, fy=0.5, out="kar", odur=0.7),
    label(0.2, "공동 의장", 960, 112, size=50, color=REDT, out="p1"),
    label(0.6, "샘 올트먼 (2022년 사진)", 420, 790, size=36, color="#d9d3c4", out="p1"),
    label(0.9, "일론 머스크 (2015년 사진)", 1500, 790, size=36, color="#d9d3c4", out="p1"),
    *[label(c, s, x, 360, size=46, color=LIGHT, dt=d) for c, d, s, x in _NAMES],
    X("nxg1_jar", "p1", x=960, y=800, w=260, h=310, draw=0.8, promise=True, per=3,
      drops=[[x - 960, 380 - 800, c, d] for c, d, s, x in _NAMES]),
    num("bil", 10, 960, 205, size=110, color=GOLDT, v0=0, roll=0.8, suf="억 달러"),
    label("bil", "합쳐서 약속", 960, 280, size=38, color=LIGHT, dt=0.4),
    X("nxg2_people", 0, x=0, y=0, pts=[[400, 560], [1520, 560]], sz=170, ts=["kar", "sch"], hl={"0": "gold", "1": "gold"}, hlT={"0": "young", "1": "young"}),
    label("kar", "안드레이 카르파시", 400, 790, size=40, color=LIGHT),
    label("sch", "존 슐먼", 1520, 790, size=40, color=LIGHT),
    label("young", "젊은 연구자들", 400, 450, size=36, color=GOLDT),
    src(0, "Photo: Village Global (Flickr), CC BY 2.0 · Robbie Shade, CC BY 2.0", out="kar"),
], {"cue": {"p1": "머스크와", "p3": "그레그", "p4": "리드", "p5": "피터", "bil": "10억", "kar": "안드레이", "sch": "존", "young": "젊은"}},
    trans="dissolve")

# 49 — 'AI and Compute'(2018.5.16): 아모데이 상원 영상(실사) 위 블로그 머리글 → '계산은'에서 우주로 바뀌고 '3.4개월마다' 두 배씩 솟는 빛 기둥
put(49, [
    cine(0, 960, 440, 1920, 880, clip="sen23b_amodei", zoom=(1.0, 1.1), feather=0.08, letterbox=True, kb=10, out="com2", odur=0.7),
    word(0.4, "계산의 속도", 1490, 300, size=78, color=LIGHT, out="yr"),   # v2.2: 앞 문장이 늘어 'yr' 이 5초 뒤 → 첫 화면에 낱말 하나 (빈 화면 검사)
    dpath("num", [[[1180, 720], [1420, 690], [1580, 600], [1690, 440], [1760, 220]]], draw=1.6, width=5, color=GOLDT, out="yr", odur=0.5),
    I("shade", 0.4, side="right", a=0.62, span=0.46, out="com2", odur=0.7),
    word("yr", "AI and Compute", 1490, 300, size=78, color=LIGHT, out="com2"),
    label("yr", "오픈AI 블로그 · 2018.5.16", 1490, 385, size=40, color=GOLDT, dt=0.3, out="com2"),
    I("circle", "dario", x=950, y=320, rx=120, ry=140, color=REDT, width=5, out="com2"),
    dpath("dario", [[[1068, 370], [1290, 455]]], draw=0.35, width=2.5, color=LIGHT, out="com2"),
    label("dario", "다리오 아모데이", 1490, 470, size=40, color=GOLDT, out="com2"),
    label("danny", "대니 에르난데스", 1490, 540, size=40, color=GOLDT, out="com2"),
    I("underline", "ana", x=1490, y=325, w=560, color=GOLDT, width=6, out="com2"),
    I("text", "ana", s="“…a 3.4-month doubling time…”", x=1490, y=630, size=32, font="serif", color="#d9d3c4", enter="fade", dt=0.4, out="com2"),
    src(0, SEN23B, out="com2"),
    space("com2", seed=50, drift=3, a=0.75, n=320, fin=0.8),
    X("nxg2_tower", "com2", x=820, y=790, H=600, bw=130, b0=70, at="dbl", dur=2.8, max=300000, ruler="dbl"),
    label("com2", "2012 · 알렉스넷", 905, 772, size=36, color=GOLDT, align="left", out="dbl", dt=0.4),
    *[dicon("com2", "oa_gpu", 762 + 116 * j, 672, s=0.44, draw=0.5, dt=round(0.4 + 0.3 * j, 2), color="#efe8d8", out="dbl", odur=0.4) for j in range(2)],
    label("dbl", "3.4개월마다 2배", 380, 470, size=46, color=LIGHT),
], {"cue": {"num": "숫자로", "yr": "2018년", "dario": "다리오", "danny": "대니", "ana": "분석에", "com2": "계산은", "dbl": "3.4개월마다"},
    "cam": [("com2", 900, 600, 1.15, 0.6), ("dbl", 960, 440, 1.0, 2.8)], "mus": "signal", "hero": True}, group="h2aic", trans="dissolve")

# 50 — (같은 장면) 1년이면 열 배 넘게 · 6년 30만 배+ → 기둥 바닥을 확대한 원: 금빛 기둥 ↔ 2년마다 두 배인 회색 기둥(무어의 법칙)
put(50, [
    label("yr1", "1년이면 ×10 넘게", 380, 560, size=44, color=GOLDT),
    label("six", "2012 → 2018 · 6년", 380, 330, size=44, color=GRAYT),
    num("t30", 30, 380, 240, size=120, color=GOLDT, suf="만 배", v0=1, roll=0.8),
    I("text", "over", s="+", x=625, y=240, size=110, font="serif", color=GOLDT, enter="fade"),
    X("nxg2_loupe", "semi", x=1440, y=470, R=300, b=54, grow="two", gdur=1.8, m=8, hot="steep", **{"from": [820, 772]}),
    label("moore", "무어의 법칙 · 반도체 2년마다 2배", 1440, 110, size=42, color=GRAYT),
    src(0, "오픈AI 'AI and Compute' (2018.5.16)"),
], {"cue": {"yr1": "1년이면", "six": "6년", "t30": "30만", "over": "넘게.", "semi": "반도체가", "two": "2년마다", "moore": "무어의", "steep": "가파른"}},
    group="h2aic")


# ===================================================================================================== 2장 끝 · 언어 모델에서 확인
# 56 — (분필 칠판) 부피 = 파라미터 개수인 상자: 카메라가 바닥 가까이, GPT-1(1억 남짓) · GPT-2(15억) 상자가 떨어짐 → '커진'에서 물러나며 GPT-2 블로그 글
_S1, _S2, _S3 = 40, 98.6, 482     # 한 변 = 40 × (개수 / 1억)^(1/3) : 1억 → 40, 15억 → 98.6, 1,750억 → 482 (g3 와 같음)
_X1, _X2, _X3, _FL = 220, 420, 1000, 800
GPT2 = dict(kind="web", site="OpenAI Blog", title=["Better Language Models", "and Their Implications"], ts=40, date="February 14, 2019", bs=26, bars=4,
            body=["We've trained a large-scale unsupervised", "language model which generates coherent", "paragraphs of text …"])
put(56, [
    dpath(0.1, [[[60, _FL], [1860, _FL]]], draw=0.9, width=3, color="#8e8a82"),
    X("nxg3_cube", 0, x=_X1, y=_FL, side=_S1, land="g1", drop=110),
    X("nxg3_cube", 0, x=_X2, y=_FL, side=_S2, land="g2", drop=150),
    fixed(label("lm", "오픈AI · 언어 모델", 640, 130, size=46, color=GRAYT, out="g1")),
    fixed(word("lm", "그 흐름을 확인하다", 640, 230, size=72, color=LIGHT, out="g1")),
    fixed(label("g1", "GPT-1 · 2018.6", 528, 545, size=40, color=GRAYT, out="big", dt=0.55)),
    fixed(word("n1", "1억 개 남짓", 528, 480, size=60, color=GOLDT, out="big")),
    fixed(label("g2", "GPT-2 · 2019.2", 1060, 340, size=40, color=GRAYT, out="big", dt=0.55)),
    fixed(word("n15", "15억 개", 1060, 270, size=76, color=GOLDT, out="big")),
    label("big", "GPT-1", _X1, 730, size=30, color=GRAYT, dt=0.9),
    label("big", "GPT-2", _X2, 672, size=30, color=GRAYT, dt=0.9),
    paper("big", 1340, 360, 820, 560, **GPT2, dt=0.6, hl=[["b1", "front", "gold", "generates coherent"], ["b2", "para", "gold", "paragraphs of text"]],
          out=DUR[56] + 0.2, odur=0.5),
    word("para", "앞뒤가 맞는 문단", 1340, 730, size=60, color=GOLDT, out=DUR[56] + 0.2),
    src("big", "오픈AI 블로그 (2019.2.14)", out=DUR[56] + 0.2),
], {"cue": {"lm": "언어", "g1": "GPT는", "n1": "1억", "g2": "GPT-2는", "n15": "15억", "big": "커진", "front": "앞뒤가", "para": "문단을"},
    "cam": [(0.0, 400, 690, 2.2, 0.05), ("big", 960, 440, 1.0, 1.4)], "hero": True}, group="h2cube", bg="chalk", drift=0, trans="dissolve")

# 403 — (같은 장면) 여기까지는 '관찰': 두 상자 꼭대기를 잇는 선이 점선으로 앞으로 뻗다 빈 큰 상자(점선) 앞에서 멈추고, 큰 물음표
put(403, [
    dpath("here", [[[_X1 + 8, _FL - _S1 - 6], [_X2 + 20, _FL - _S2 - 14]]], draw=0.6, width=5, color=LIGHT),
    label("obs", "여기까지는 관찰", 330, 560, size=46, color=GRAYT),
    X("nxh2_value", "big", x=0, y=0, pts=[[_X2 + 20 + 20 * i, _FL - _S2 - 14 - 13.5 * i] for i in range(0, 15)], col=LIGHT, dur=1.8, dash=True),
    X("nxg3_cube", 0, x=_X3, y=_FL, side=_S3, land="big", ghost=True, fall=1.4),
    word("pre", "미리 계산할 수 있을까", 960, 110, size=70, color=GOLDT),
    I("text", "q", s="?", x=1010, y=640, size=220, font="serif", color=GOLDT, enter="fade"),
], {"cue": {"here": "여기까지는", "big": "커질수록", "obs": "관찰이었습니다.", "real": "정말", "pre": "미리", "q": "것이었을까요?"}},
    group="h2cube")


# ===================================================================================================== 3장 · 크기의 법칙
# 58 — 장 표지(우주) → 휴대폰: '오늘 저녁 메뉴는'이 쳐지고 다음 낱말 셋 → '챗GPT'에서 휴대폰 속 언어 모델 기계(낱말이 신경망으로, 후보 막대)
put(58, [
    space(0, seed=58, drift=4, out=2.3),
    label(0.1, "3장", 960, 330, size=64, color=GRAYT, out=2.2),
    word(0.3, "크기의 법칙", 960, 470, size=120, color="#ffffff", out=2.2),
    nphone(2.3, 960, 450, chips=(("김치찌개", "c1"), ("치킨", "c1"), ("뭐야", "c1")), typeT="typ", w=330, size=34, out="gpt", odur=0.6),
    label("rec", "다음 낱말 추천", 1450, 560, size=48, color=GOLDT, out="gpt"),
    X("nxg2_lm", "gpt", x=0, y=0, words=[["오늘", 230], ["저녁", 460], ["메뉴는", 700]], wy=440, bw=200, net=[1080, 440, 440, 470],
      outs=[["김치찌개", 0.62], ["치킨", 0.28], ["뭐야", 0.10]], ox=1400, oy=320, dy=120, bl=250, bx=230, rd="seen", nx="nxt", pk="hit"),
    word("lm", "언어 모델", 1080, 130, size=80, color=LIGHT),
], {"cue": {"typ": "'오늘", "c1": "다음", "rec": "추천합니다.", "gpt": "챗GPT", "lm": "언어", "seen": "지금까지", "nxt": "낱말을", "hit": "맞히는"},
    "cam": [("c1", 960, 500, 1.22, 1.4), ("gpt", 960, 440, 1.0, 0.8)]}, trans="black")

# 309 — 손실(분필 칠판): 손실 언덕이 그려지고, 정답 '김치찌개'에 절반(50%)을 주면 공은 낮은 곳 · 100분의 1(1%)이면 언덕 꼭대기
_HB = [560, 170, 1460, 700]
_HILL = dict(box=_HB, f="nll", col=LIGHT, xl="정답에 준 확률", yl="손실", bar=True, pbar=True, rb=24, hill=True, gl=[[0.5, "50%"], [0.01, "1%"]])
put(309, [
    X("nxg2_curve", 0, x=0, y=0, draw="loss", dd=1.2, guide=True, trail=True, ball=[["ans", 0.9, "ivory"], ["half", 0.5, "gold"], ["hund", 0.01, "red"]], **_HILL),
    word("loss", "손실", 1660, 300, size=130, color=REDT),
    label("ans", "정답 · 김치찌개", 1650, 450, size=44, color=GOLDT),
    label("half", "확률 50% → 작다", 1650, 540, size=40, color=GOLDT),
    label("hund", "확률 1% → 크다", 1650, 615, size=40, color=REDT),
    label("small", "작다", 470, 640, size=44, color=REDT, out="hund"),
    label("big", "크다", 470, 215, size=50, color=REDT),
], {"cue": {"loss": "손실이라는", "ans": "정답이", "half": "절반쯤", "small": "작고,", "hund": "100분의", "big": "큽니다."}}, bg="chalk", trans="dissolve")

# 61 — 2020.1 카플란과 동료 아홉 명: 논문 첫 쪽(인화지) 저자 열 명 → 오른쪽에 분필 사람 열 → '꼼꼼하게' 실험 점 → '마지막 저자'에 붉은 밑줄 → 아모데이(실사)
KAP = dict(kind="arxiv", title=["Scaling Laws for Neural Language Models"], ts=32,
           authors=["Jared Kaplan    Sam McCandlish    Tom Henighan    Tom B. Brown", "Benjamin Chess    Rewon Child    Scott Gray",
                    "Alec Radford    Jeffrey Wu    Dario Amodei"], asz=19, aff="OpenAI", stamp="arXiv:2001.08361  ·  23 Jan 2020",
           abs=["We study empirical scaling laws for language model performance",
                "on the cross-entropy loss. The loss scales as a power-law with",
                "model size, dataset size, and the amount of compute used for",
                "training, with some trends spanning more than seven orders", "of magnitude. …"], bs=18, bars=10)
_PX = [(1170 + 150 * (i % 5), 300 + 200 * (i // 5)) for i in range(10)]
put(61, [
    paper(0, 540, 440, 760, 860, **KAP, fin=0.5, hl=[["a0", "kap", "gold", "Jared Kaplan"], ["x1", "loss", "gold", "The loss scales as a power-law"],
                                                     ["a2", "last", "red", "Dario Amodei"]]),
    X("nxg2_people", 0, x=0, y=0, pts=_PX, sz=120, ts=["kap"], at="nine", step=0.09, hl={"0": "gold", "9": "red"}, hlT={"9": "last"}, out="meas", odur=0.5),
    label("kap", "재러드 카플란", _PX[0][0], 420, size=34, color=GOLDT, dt=0.3, out="meas"),
    label("nine", "+ 동료 아홉 명", 1470, 690, size=40, color=LIGHT, dt=0.6, out="meas"),
    X("nxg2_scatter", "meas", x=0, y=0, box=[1130, 170, 1800, 700], at=0.0, dur=1.6, n=170, out="dario", odur=0.5),
    label("meas", "손실", 1180, 150, size=40, color=GRAYT, out="dario"),
    label("meas", "크기 · 글 · 계산", 1640, 760, size=38, color=GRAYT, out="dario"),
    cine("dario", 1450, 400, 720, 660, img="st_amodei", zoom=(1.3, 1.4), fx=0.48, fy=0.3, feather=0.16, fin=0.6),
    label("dario", "다리오 아모데이 · 마지막 저자", 1450, 770, size=40, color=REDT, dt=0.2),
    label("anth", "훗날 앤트로픽 창업", 1450, 110, size=50, color=REDT),
    src(0, "논문: Kaplan et al., arXiv 2001.08361 (2020) · " + SEN23B),
], {"cue": {"kap": "재러드", "nine": "아홉", "loss": "손실이", "meas": "꼼꼼하게", "last": "마지막", "anth": "앤트로픽을", "dario": "다리오"}, "hero": True},
    trans="dissolve")

# 63 — 세 손잡이(청사진 기계): 손잡이가 '돌린'에서 들썩, '크기와'에 신경망이 커지고, '글의'에 글이 흘러들고, '계산.'에 전기 → 사람으로 치면 머리 · 책 · 공부 시간
_DL = [[560, 640], [960, 640], [1360, 640]]
_HEAD = [[[870, 600], [800, 520], [690, 440], [655, 330], [680, 205], [770, 120], [900, 78], [1040, 80], [1160, 130], [1240, 215],
          [1262, 300], [1300, 360], [1265, 380], [1275, 430], [1250, 470], [1200, 495], [1140, 500], [1110, 600]]]
put(63, [
    X("nxg2_dials", 0, x=0, y=0, dials=_DL, R=86, net=[960, 260, 640, 300], spin="turn", d=["size", "text", "comp"]),
    label("size", "모델의 크기", 560, 805, size=48, color=LIGHT, out="head"),
    label("text", "글의 양", 960, 805, size=48, color=LIGHT, out="book"),
    label("comp", "계산", 1360, 805, size=48, color=LIGHT, out="time"),
    dpath("head", _HEAD, draw=1.1, width=5, color=GOLDT),
    label("head", "머리", 560, 805, size=50, color=GOLDT, dt=0.3),
    label("book", "책", 960, 805, size=50, color=GOLDT, dt=0.3),
    label("time", "공부한 시간", 1360, 805, size=50, color=GOLDT, dt=0.3),
], {"cue": {"turn": "돌린", "size": "크기와", "text": "글의", "comp": "계산.", "head": "머리와", "book": "책,", "time": "공부한"}},
    bg="blueprint", trans="dissolve")

# 65 — 파라미터(우주): 신경망 연결마다 숫자가 붙고 학습하며 조금씩 바뀌고 '머릿속'에서 연결이 빛남 → '글은'에서 분필 글이 낱말 조각(토큰)으로 잘려 모델로
put(65, [
    space(0, seed=65, drift=3, a=0.6),
    X("nxg2_weights", 0, x=0, y=0, box=[260, 250, 1660, 760], layers=[4, 6, 6, 4], num="cnt", adj="adj", glow="link", frac=0.24, out="txt", odur=0.6),
    word("cnt", "파라미터", 960, 140, size=96, color=LIGHT, out="txt"),
    label("link", "머릿속 연결과 비슷", 960, 225, size=42, color=GOLDT, out="txt"),
    X("nxg2_tokens", "txt", x=0, y=0, parts=[["오늘", 0], ["저녁", 1], ["메뉴", 2], ["는", 2]], cx=760, ty=450, size=118,
      cut="unit", cut2="piece", feed="read", to=[1560, 400], nw=380, nh=300),
    word("tok", "토큰", 960, 150, size=100, color=GOLDT),
], {"cue": {"cnt": "파라미터로", "adj": "조금씩", "link": "머릿속", "txt": "글은", "unit": "낱말", "piece": "조각인", "tok": "토큰을", "read": "단위로"}},
    trans="zoom", zoomAt=[960, 360])

# 68 — 같은 그래프(67에서 컷): '눈금으로'에서 두 축이 10배 간격으로 펴지며 곡선이 곧은 직선 → '스케일링'에서 이름 → '구간에서는' 우주를 가로지르는 일곱 자릿수
_LB = [430, 180, 1480, 700]
_LAW = dict(box=_LB, f="pow", D=2, A=4, B=0.5, ylo=0.3, yhi=5, xl="크기 · 글 · 계산", yl="손실")
put(68, [
    X("nxg2_curve", 0, x=0, y=0, lg="eye", ldur=1.6, dd=0, col=LIGHT, rb=22, hill=True, ball=[[0, 92, "gold"]], x10=3.0, out="rng", odur=0.6, **_LAW),
    X("nxg2_curve", "line", x=0, y=0, m=1, draw=0, dd=0.8, col=GOLDT, cw=8, noAxes=True, out="rng", odur=0.6, **_LAW),
    label("tick", "10배 간격 눈금", 1260, 120, size=44, color=GRAYT, out="law"),
    word("line", "곧은 직선", 1260, 230, size=96, color=GOLDT, out="law"),
    word("law", "스케일링 법칙", 1240, 170, size=88, color=GOLDT, out="rng"),
    label("law", "카플란 외 · 2020", 1240, 255, size=40, color=GRAYT, dt=0.4, out="rng"),
    space("rng", seed=69, drift=3, a=0.85, fin=0.8),
    X("nxg2_curve", "rng", x=0, y=0, box=[280, 230, 1640, 650], f="pow", D=7, A=4, B=0.25, ylo=0.05, yhi=6, m=1, draw=0.2, dd=1.4,
      col=GOLDT, cw=7, beam=True, tk="tm", tks=0.2, ks=30, xl="계산", yl="손실", run="span", rdur=1.6),
    word("rng", "스케일링 법칙", 960, 130, size=86, color=GOLDT),
    num("tm", 1000, 1460, 380, size=84, v0=1, suf="만 배+", color=LIGHT, roll=0.8),
], {"cue": {"tick": "10배", "eye": "눈금으로", "line": "*곧은", "law": "스케일링", "rng": "구간에서는", "tm": "1,000만", "span": "범위에서"}}, trans="cut")

# 434 — 10배 눈금이란(청사진): 보통 자에서 1 · 10 · 100 이 왼쪽에 몰려 있다가 '1에서'에 같은 간격으로 펴지고 '한 칸' 괄호 → 점 넷이 한 칸씩 같은 비율로 내려가 반듯한 줄
put(434, [
    X("nxh2_ruler", 0, x=0, y=0, x0=330, x1=1590, yb=660, log="one", cell="same", pts="row", ratio="each", line="line", py=[170, 270, 370, 470]),
    label(0.2, "보통 눈금", 960, 760, size=40, color=GRAYT, out="one"),
    word("eye", "10배 간격 눈금", 960, 180, size=84, color=LIGHT, out="row"),
    label("one", "1 → 10", 540, 560, size=48, color=GOLDT, out="row"),
    label("ten2", "10 → 100", 960, 560, size=48, color=GOLDT, out="row"),
    word("line", "반듯한 줄", 1480, 160, size=80, color=GOLDT),
], {"cue": {"eye": "눈금에서는", "one": "1에서", "ten2": "10에서", "same": "똑같은", "row": "가로가", "each": "때마다", "line": "반듯한"}}, bg="blueprint", trans="dissolve")

# 70 — 큰 모델일수록 같은 글에서 더 많이 배움(분필 칠판): 같은 글 비가 두 신경망에 내리고 큰 쪽이 훨씬 많이 붙잡음 → 계산이 한정되면 '크기' 손잡이에 금빛
put(70, [
    X("nxg2_sieve", 0, x=0, y=0, nets=[[560, 540, 300, 240, [3, 4, 3], 0.16], [1320, 520, 640, 420, [5, 8, 9, 8, 5], 0.82]],
      top=200, at=1.0, gap=0.06, n=56, v=560, rw=260),
    dicon(0.1, "oa_books", 560, 120, s=0.42, draw=0.6, out="comp"),
    dicon(0.1, "oa_books", 1320, 120, s=0.42, draw=0.6, out="comp"),
    label("same", "같은 양의 글", 940, 130, size=46, color=LIGHT, out="comp"),
    label(0.4, "작은 모델", 560, 780, size=46, color=GRAYT),
    label("big", "큰 모델", 1320, 795, size=52, color=GOLDT),
    label("comp", "계산이 한정돼 있다면", 960, 100, size=46, color=LIGHT),
    dicon("read", "oa_knob", 560, 220, s=0.8, draw=0.5),
    label("read", "글 더 읽히기", 760, 232, size=38, color=GRAYT, align="left"),
    dicon("model", "oa_knob", 1320, 220, s=0.8, draw=0.5, glow="model", glowR=110),
    label("model", "모델 키우기", 1460, 232, size=42, color=GOLDT, align="left"),
], {"cue": {"big": "큰", "same": "같은", "comp": "계산이", "read": "읽히기보다", "model": "모델을"}, "hero": True}, bg="chalk", trans="dissolve")

# 407 — 직선을 쓰는 법(청사진 그래프): 크기가 다른 작은 모델 다섯이 아래에 그려지고 → 손실 점을 찍고 → 금빛 직선 → '큰'에 안개 속 과녁 → '늘여'에 점선
_FIT = dict(box=[380, 210, 1560, 690], D=7, kn=4, ks=[0.6, 1.4, 2.2, 3.0, 3.8], xl="모델 크기 · 계산", yl="손실")
put(407, [
    X("nxh2_fit", 0, x=0, y=0, models="size", dots="dots", join="join", ext="ext", big="big", tag="큰 모델", **_FIT),
    word(0.3, "직선을 쓰는 법", 960, 110, size=72, color=LIGHT, out="join"),
    label("size", "작은 모델 여러 개", 280, 790, size=36, color=LIGHT),
    I("text", 0.8, s="?", x=1380, y=470, size=150, font="serif", color=GOLDT, enter="fade", alpha=0.55, out="big"),
    word("join", "직선을 큰 모델 쪽으로", 960, 110, size=66, color=GOLDT),
], {"cue": {"size": "크기가", "dots": "점으로", "join": "잇는", "big": "큰", "ext": "늘여"}}, bg="blueprint", trans="dissolve")

# 430 — 작은 실험으로 큰 실험을: 실사 선박 모형 시험 수조(1910~1925년 무렵) → '모형'에서 분필 선 → 물통 속 작은 모형 배 → '짓는'에서 같은 비율의 큰 배
put(430, [
    trace(0, 700, 430, 1260, 860, img="h2_basin", at="model", dur=1.0, zoom=(1.0, 1.1), fx=0.3, fy=0.55, out="float", odur=0.6),
    label(0.5, "선박 모형 시험 수조 · 미 해군 워싱턴 조선소 (1910~1925년 무렵)", 700, 795, size=32, color="#d9d3c4", out="float"),
    label(0.2, "작은 실험 몇 번", 1610, 280, size=44, color=LIGHT, out="model"),
    word("bigx", "큰 실험", 1610, 400, size=80, color=GOLDT, out="model"),
    label("pre", "미리 내다보기", 1610, 520, size=50, color=LIGHT, out="model"),
    src(0, "Photo: National Photo Company Collection, Library of Congress (퍼블릭 도메인)", out="float"),
    X("nxh2_ship", "water", x=0, y=0, sm=[420, 330, 300], bg=[1180, 700, 1150], small=0.0, big="build"),
    label("water", "작은 모형 배", 420, 520, size=44, color=LIGHT, dt=0.6),
    word("build", "큰 배", 1560, 180, size=88, color=GOLDT, dt=0.6),
], {"cue": {"bigx": "큰", "pre": "미리", "model": "모형", "water": "물에", "float": "띄워", "build": "짓는"}}, trans="dissolve")

# 72 — 같은 그래프(407): 직선과 점선 · 과녁이 이미 있고, '1,000분의'에 작은 모델과 과녁 사이 ×1,000 괄호 → '정확히'에서 GPT-4 가 과녁에 내려앉음
GPT4 = dict(kind="arxiv", title=["GPT-4 Technical Report"], ts=30, authors=["OpenAI"], asz=20, stamp="arXiv:2303.08774", ss=18,
            abs=["… This allowed us to accurately predict some", "aspects of GPT-4's performance based on", "models trained with no more than 1/1,000th",
                 "the compute of GPT-4."], bs=18, bars=2, top=70)
put(72, [
    X("nxh2_fit", 0, x=0, y=0, models=-9, dots=-9, join=-9, ext=-9, big=-9, br="k1", land="exact", tag="GPT-4", **_FIT),
    paper("g4", 1310, 250, 520, 360, **GPT4, hl=[["x2", "k1", "gold", "no more than 1/1,000th"], ["x0", "pre", "gold", "accurately predict"]]),
    label("k1", "계산 1/1,000", 1000, 800, size=42, color=GOLDT, dt=0.4),
    src(0, "GPT-4 기술 보고서 (arXiv 2303.08774, 2023.3)"),
], {"cue": {"g4": "GPT-4를", "k1": "1,000분의", "pre": "미리", "exact": "정확히"}, "hero": True}, bg="blueprint", trans="dissolve")

# 73 — 믿음이 설계도가 됨(청사진): 카메라가 바닥 가까이 — GPT-1 · GPT-2 상자(56) → '1,750억'에서 물러나며 GPT-3 상자가 떨어져 쾅
put(73, [
    dpath(0.1, [[[60, _FL], [1860, _FL]]], draw=0.8, width=3, color="#cfe0ec"),
    X("nxg3_cube", 0, x=_X1, y=_FL, side=_S1, land=0.3, drop=110, color="ivory"),
    X("nxg3_cube", 0, x=_X2, y=_FL, side=_S2, land=0.6, drop=150, color="ivory"),
    fixed(label(0.1, "믿음이", 640, 120, size=46, color=GRAYT, out="g3")),
    fixed(word("plan", "계산할 수 있는 설계도", 640, 220, size=70, color=LIGHT, out="g3")),
    fixed(label("kap", "카플란 팀 논문 → 넉 달 뒤", 1220, 380, size=42, color=GOLDT, out="g3")),
    X("nxg3_cube", 0, x=_X3, y=_FL, side=_S3, land="big", drop=640, fall=0.45),
    label("g3", "GPT-1", _X1, 730, size=30, color=GRAYT, dt=0.8),
    label("g3", "GPT-2", _X2, 672, size=30, color=GRAYT, dt=0.8),
    label("big", "GPT-3 · 2020.5", 470, 300, size=44, color=GRAYT),
    num("big", 1750, 470, 410, size=104, color=GOLDT, suf="억 개", v0=15, roll=0.9),
    label("big", "파라미터", 470, 490, size=40, color=LIGHT, dt=0.4),
], {"cue": {"plan": "설계도가", "kap": "카플란", "g3": "GPT-3의", "big": "1,750억"},
    "cam": [(0.0, 400, 690, 2.2, 0.05), ("g3", 960, 440, 1.0, 1.5)], "sfx": [{"cue": "big", "at": 0.45, "type": "thud", "gain": 0.5}]},
    bg="blueprint", drift=0, trans="dissolve")

# 431 — 1,750억을 1초에 하나씩(우주): 모래시계 모래가 흐르고 1 · 2 · 3 … → 1,750억 → 5,500년+
put(431, [
    space(0, seed=431, drift=3, a=0.8),
    X("nxg1_glass", 0.1, x=520, y=440, w=210, h=250, draw=0.8, flow="sec", fdur=3.6),
    num(0.2, 1750, 1300, 260, size=100, color=LIGHT, suf="억", v0=1750),
    label("sec", "1초에 하나씩 세면", 1300, 380, size=48, color=GRAYT),
    num("sec", 3, 1300, 500, size=80, color=LIGHT, v0=1, roll=0.9, out="cnt", odur=0.2),
    num("cnt", 175000000000, 1300, 500, size=72, color=LIGHT, v0=3, roll=0.7, out="yr", odur=0.3),
    num("yr", 5500, 1300, 560, size=140, color=GOLDT, suf="년+", v0=0, roll=0.8),
    label("yr", "쉬지 않고 센다면", 1300, 680, size=40, color=GRAYT, dt=0.5),
], {"cue": {"sec": "1초에", "cnt": "세면", "yr": "5,500년이"}}, trans="dissolve")

# 422 — GPT-3 논문 첫 쪽(인화지) 제목에 형광펜 → 오른쪽 예시 카드 셋(고양이 → cat …) → '따로'에 새 문제 '바다 → ?' → '해냈다는'에 sea
GPT3 = dict(kind="arxiv", title=["Language Models are Few-Shot Learners"], ts=32,
            authors=["Tom B. Brown    Benjamin Mann    Nick Ryder", "Melanie Subbiah    … (외)"], asz=20, aff="OpenAI",
            stamp="arXiv:2005.14165  ·  28 May 2020", bars=18)
_EX = [("ex", 0.0, "고양이", "cat", 250), ("ex", 0.35, "사과", "apple", 360), ("ex", 0.7, "하늘", "sky", 470)]
put(422, [
    paper(0, 560, 440, 740, 860, **GPT3, fin=0.5, hl=[["t0", "title", "gold"]]),
    label("few", "몇 개의 예시만으로", 1420, 120, size=46, color=GOLDT),
    *[x for c, d, a, b, y in _EX for x in (
        dpath(c, [[[1170, y - 46], [1670, y - 46], [1670, y + 30], [1170, y + 30], [1170, y - 46]]], draw=0.4, width=2.5, color="#cfc6b2", dt=d),
        label(c, f"{a}  →  {b}", 1420, y + 10, size=46, color=LIGHT, dt=d + 0.15))],
    dpath("unt", [[[1170, 574], [1670, 574], [1670, 650], [1170, 650], [1170, 574]]], draw=0.4, width=3.5, color=GOLDT),
    label("unt", "바다  →", 1360, 630, size=50, color=LIGHT, dt=0.2),
    I("text", "unt", s="?", x=1560, y=632, size=60, font="serif", color=GOLDT, enter="fade", dt=0.2, out="done", odur=0.2),
    label("done", "sea", 1560, 630, size=54, color=GOLDT),
    label("unt", "가르치지 않은 일", 1420, 740, size=44, color=GRAYT, dt=0.4),
    src(0, "논문: Brown et al., arXiv 2005.14165 (2020)"),
], {"cue": {"title": "제목은", "few": "예시만으로", "ex": "개만", "unt": "따로", "done": "해냈다는"}, "hero": True}, trans="dissolve")

# 77 — 2022 딥마인드(분필 칠판): 친칠라 논문 첫 쪽에 한 줄 형광펜(고쳐 넣은 한 줄) → '모델을'에서 상자가 두 배로, '읽을'에 책 더미가 두 배로, 금빛 쌍화살표
CHIN = dict(kind="arxiv", title=["Training Compute-Optimal", "Large Language Models"], ts=32,
            authors=["Jordan Hoffmann    Sebastian Borgeaud    Arthur Mensch    …"], asz=19, aff="DeepMind",
            stamp="arXiv:2203.15556  ·  29 Mar 2022",
            abs=["… we find that for compute-optimal training, the model size", "and the number of training tokens should be scaled equally:",
                 "for every doubling of model size the number of training", "tokens should also be doubled."], bs=19, bars=8)
put(77, [
    paper(0, 960, 440, 820, 840, **CHIN, fin=0.5, hl=[["x2", "fix", "gold"], ["x3", "fix", "gold"]], out="size2", odur=0.6),
    label(0.2, "딥마인드 · 친칠라 논문", 1640, 120, size=40, color=GRAYT, out="size2"),
    dpath("fix", [[[680, 390], [664, 390], [664, 446], [680, 446]]], draw=0.4, width=6, color=REDT, out="size2"),
    label("fix", "고쳐 넣은 한 줄", 395, 430, size=36, color=REDT, out="size2"),
    dpath("size2", [[[200, 740], [1720, 740]]], draw=0.6, width=3, color="#8e8a82"),
    X("nxg3_cube", "size2", x=580, y=740, side=230, side2=290, grow="two", land=0.2, drop=0, fall=0.6, color="ivory"),
    word("size2", "모델 크기 ×2", 580, 300, size=66, color=LIGHT),
    X("nxg3_books", "text2", x=1340, y=740, n=4, n2=8, grow=0.7, bw=250, bh=40),
    word("text2", "읽을 글 ×2", 1340, 300, size=66, color=REDT),
    dpath("both", [[[910, 560], [1170, 560]], [[940, 535], [910, 560], [940, 585]], [[1140, 535], [1170, 560], [1140, 585]]], draw=0.6, width=5, color=GOLDT),
    label("both", "함께", 1040, 520, size=44, color=GOLDT),
    src(0, "논문: Hoffmann et al., arXiv 2203.15556 (2022)"),
], {"cue": {"fix": "고쳐", "size2": "모델을", "two": "두", "text2": "읽을", "both": "늘려야"}, "mus": "signal"}, bg="chalk", trans="dissolve")

# 78 — 친칠라 vs 고퍼 (g3 그림) + 둘째 문장: '카플란'에서 손잡이 둘(크기 · 글의 양) → '손잡이였던'에 '글의 양'이 금빛
put(78, [
    X("nxg3_critter", 0.2, x=430, y=730, kind="chin", scl=1.45, draw=1.2, win="win"),
    X("nxg3_books", 0.6, x=780, y=740, n=2, n2=8, grow="four", bw=170, bh=28, seed=8),
    X("nxg3_critter", 0.8, x=1400, y=730, kind="goph", scl=2.1, draw=1.4, lose="win"),
    X("nxg3_books", 1.2, x=1810, y=740, n=2, bw=150, bh=28, seed=3, dim="win"),
    label("chin", "친칠라", 430, 320, size=50, color=LIGHT, out="kap"),
    label("big", "고퍼 (네 배 큰 모델)", 1400, 350, size=46, color=GRAYT, out="kap"),
    dicon("same", "oa_bolt", 430, 200, s=0.38, draw=0.5, color=GOLDT, out="kap"),
    dicon("same", "oa_bolt", 1400, 230, s=0.38, draw=0.5, color=GOLDT, dt=0.2, out="kap"),
    dpath("same", [[[520, 200], [1310, 215]]], draw=0.8, width=2.5, color="#8e8a82", dt=0.3, out="kap"),
    label("same", "같은 계산", 920, 180, size=48, color=GOLDT, out="kap"),
    label("four", "글 ×4", 780, 400, size=48, color=REDT, dt=0.6),
    word("win", "이겼다", 930, 330, size=84, color=GOLDT, out="kap"),
    dicon("kap", "oa_knob", 760, 200, s=0.8, draw=0.5),
    label("kap", "크기", 760, 330, size=44, color=LIGHT, dt=0.2),
    dicon("kap", "oa_knob", 1160, 200, s=0.8, draw=0.5, dt=0.2, glow="knob", glowR=120),
    label("kap", "글의 양", 1160, 330, size=44, color=LIGHT, dt=0.4, out="knob", odur=0.2),
    label("knob", "글의 양", 1160, 330, size=48, color=GOLDT),
    word("knob", "크기만큼 중요", 960, 110, size=60, color=GOLDT),
], {"cue": {"chin": "친칠라는", "same": "같은", "four": "네", "big": "큰", "win": "이겼습니다.", "kap": "카플란", "knob": "손잡이였던"}, "hero": True},
    trans="dissolve")

# 34 · 416 · 417 — (청사진, 한 장면) 로그 = 칩 계단: 같은 높이를 오르는데 받침 칩 더미는 10배씩 → 계단 위로 솟는 '가치' → 사이의 '이익' → 미래의 화폐
_S0 = [240, 710, 1, 1, 70, 0.3, False]
_SA = [350, 566, 2, 5, 44, "ten", False]
_SB = [480, 422, 10, 10, 36, "again", False]
_AXIS = [[[150, 790], [150, 505]], [[150, 440], [150, 250]], [[136, 272], [150, 250], [164, 272]]]
put(34, [
    X("nxg1_steps", 0, x=0, y=0, ground=780, steps=[_S0, _SA, _SB], man=1.15, fill=0.9),
    label(0.5, "1", 275, 828, size=44, color=LIGHT),
    dpath("smart", _AXIS, draw=0.7, width=3.5, color="#cfe0ec"),
    label("smart", "똑똑함", 150, 485, size=40, color="#cfe0ec"),
    dpath("kan", [[[340, 566], [448, 566]]] + arrow(394, 700, 394, 586, head=16), draw=0.5, width=3.5, color=LIGHT, out="ten"),
    label("kan", "한 칸", 394, 520, size=40, color=LIGHT, out="ten"),
    label("ten", "×10", 394, 828, size=44, color=GOLDT),
    label("again", "×100", 660, 828, size=46, color=GOLDT, dt=0.6),
    fixed(word("ten", "자원 ×10", 1560, 300, size=96, color=GOLDT, out="again")),
    fixed(word("again", "다시 ×10", 1560, 300, size=96, color=GOLDT, out=DUR[34] + 0.4)),
], {"cue": {"smart": "똑똑함을", "kan": "칸", "ten": "*10배*로,", "again": "다시"}, "hero": True,
    "cam": [(0.0, 430, 640, 1.9, 0.05), ("again", 640, 560, 1.3, 1.2)]}, group="h2stair", bg="blueprint", trans="dissolve")

_VAL = [[560, 422], [760, 410], [960, 380], [1120, 330], [1260, 260], [1370, 180], [1450, 100]]
_COST = [[560, 422], [1450, 330]]
put(416, [
    I("text", "why", s="?", x=1180, y=460, size=170, font="serif", color=GOLDT, enter="fade", out="obs"),
    label("alt", "샘 올트먼 블로그 · '세 가지 관찰' (2025.2)", 560, 92, size=36, color=GRAYT),
    I("text", "obs", s="“The socioeconomic value of linearly increasing intelligence", x=560, y=150, size=27, font="serif", color=LIGHT,
      enter="wipe", w=920, dur=1.2, maxW=900),
    I("text", "obs", s="is super-exponential in nature.”", x=560, y=192, size=27, font="serif", color=LIGHT, enter="wipe", w=520, dur=0.8, dt=0.9),
    dpath("kan", [[[560, 422], [1450, 330]]], draw=1.0, width=3, color="#cfe0ec"),
    label("kan", "한 칸에 자원 ×10", 1320, 410, size=36, color="#cfe0ec", dt=0.4),
    X("nxh2_value", "val", x=0, y=0, pts=_VAL, col=REDT, dur=2.6),
    word("sup", "초지수적", 1600, 520, size=80, color=REDT),
    label("val", "가치", 1560, 150, size=50, color=REDT, dt=1.2),
], {"cue": {"why": "왜", "alt": "올트먼은", "obs": "관찰을", "kan": "칸씩", "val": "가치는", "sup": "초지수적으로,"},
    "cam": [("why", 960, 440, 1.0, 1.6)]}, group="h2stair")

put(417, [
    X("nxh2_value", 0, x=0, y=0, pts=_VAL, line=False, gain="gain", base=_COST),
    label("cost", "비용", 1500, 360, size=40, color="#cfe0ec"),
    word("gain", "이익", 1250, 330, size=74, color=GOLDT),
    I("shade", "y24", side="all", a=0.93, span=1.0),
    X("nxg3_coin", "y24", x=960, y=470, mint="fut", rare=99, maybe=99, r=150),
    fixed(label("y24", "샘 올트먼 · 렉스 프리드먼 팟캐스트 #419 · 2024.3.18", 960, 100, size=38, color=GRAYT)),
    label("comp", "계산 능력", 960, 720, size=48, color=LIGHT, out="fut"),
    word("fut", "미래의 화폐", 1500, 470, size=84, color=GOLDT),
    I("text", "cur", s="“compute is going to be the currency of the future”", x=960, y=800, size=32, font="serif", color="#d9d3c4", enter="fade"),
], {"cue": {"cost": "비용이", "gain": "이익이라는", "y24": "2024년", "comp": "능력이", "fut": "미래의", "cur": "화폐가"}, "hero": True}, group="h2stair")

# 35 — 같은 계산의 계단(청사진, 다시): 셋째 칸 ×1,000 자리에 애빌린 위성 사진(2026.10, 건물 8동) + 원자로 → '다음'에서 화면 밖으로 솟는 점선 칸 '다음 자릿수'
_SC = [890, 278, 40, 25, 19.6, "nuc", False]
_SG = [1700, 40, 12, 30, 20, "next", True]
put(35, [
    X("nxg1_steps", 0, x=0, y=0, ground=780, steps=[[*_S0[:5], -9, False], [*_SA[:5], -9, False], [*_SB[:5], -9, False], _SC, _SG], man=1.15, fill=0.6),
    dpath(-9, _AXIS, draw=0.01, width=3.5, color="#cfe0ec"),
    label(-9, "똑똑함", 150, 485, size=40, color="#cfe0ec", out="sat", odur=0.4),
    label(0.3, "×10", 394, 828, size=44, color=GOLDT, out="sat", odur=0.4),
    label(0.3, "×100", 660, 828, size=46, color=GOLDT, out="sat", odur=0.4),
    label("next", "똑똑함", 150, 485, size=40, color="#cfe0ec", dt=1.2),
    label("next", "×10", 394, 828, size=44, color=GOLDT, dt=1.2),
    label("next", "×100", 660, 828, size=46, color=GOLDT, dt=1.2),
    label(0.2, "낱말 하나 맞히기", 300, 480, size=36, color=LIGHT, out="sat", odur=0.3),
    cine("sat", 1282, 529, 784, 502, img="s2_after", zoom=(1.0, 1.08), feather=0.08, fin=0.7, leak=False,
         grade="saturate(0.85) brightness(1.0) contrast(1.1)"),
    label("sat", "×1,000", 1282, 828, size=48, color=GOLDT),
    label("sat", "애빌린 · 2026.10 · 건물 여덟 동", 1282, 330, size=36, color=LIGHT, plate="rgba(6,7,10,0.8)"),
    fixed(dicon("nuc", "oa_s_tower", 380, 270, s=0.42, draw=0.9, out="next", odur=0.5)),
    fixed(label("nuc", "대형 원자로 한 기 남짓", 390, 110, size=40, color=LIGHT, out="next")),
    label("digit", "다음 자릿수", 1450, 120, size=50, color=GOLDT),
    dicon("chip", "oa_chip", 1790, 300, s=0.42, draw=0.6, color="#efe8d8"),
    dicon("el", "oa_bolt", 1790, 470, s=0.5, draw=0.6, color=GOLDT),
    label("el", "칩과 전기", 1450, 200, size=44, color=LIGHT, dt=0.4),
    src("sat", "Contains modified Copernicus Sentinel data 2026"),
], {"cue": {"sat": "대형", "nuc": "원자로", "next": "다음", "digit": "자릿수의", "chip": "칩과", "el": "있어야"},
    "cam": [("sat", 1180, 500, 1.15, 1.2), ("next", 960, 440, 1.0, 1.2)]}, bg="blueprint", trans="dissolve")

# 80 — (분필 칠판, g3 다리 그림) 직선이 보여 주는 것은 '덜 틀린다'까지 — 건너편 '똑똑해진다' 사이는 골짜기, '믿음입니다'에서 금실이 건넘
put(80, [
    X("nxg3_bridge", 0, line=0.3, right="smart", belief="belief", biz=99),
    label(0.4, "직선이 보여 주는 것", 420, 140, size=40, color=GRAYT),
    word("less", "덜 틀린다", 430, 670, size=72, color=LIGHT),
    label("less", "손실 ↓", 430, 760, size=40, color=GRAYT),
    orb("smart", 1480, 420, r=46),
    word("smart", "똑똑해진다", 1490, 670, size=72, color=GOLDT),
    label("smart", "= 똑똑하다?", 1490, 760, size=40, color=GRAYT, dt=0.5),
    label("belief", "믿음", 960, 450, size=56, color=GOLDT),
], {"cue": {"less": "'덜", "smart": "똑똑해진다는", "belief": "믿음입니다."}, "hero": True}, bg="chalk", trans="dissolve")

# 408 — 직선을 따라 값도 뛰었다: 분필 직선 위 금화 기둥이 칸마다 커짐 → '올트먼은'에서 올트먼 상원 영상(실사) + 금화 기둥 '1억 달러+' (와이어드)
put(408, [
    space(0, seed=408, drift=3, a=0.55, out="alt", odur=0.6),
    dpath(0.1, [[[260, 760], [1560, 260]]], draw=1.0, width=4, color=GOLDT, out="alt", odur=0.6),
    *[X("nxg3_coins", "val", x=x, y=y, cols=[[0, n]], cw=46, at=0.15 * j, each=0.035, out="alt", odur=0.6)
      for j, (x, y, n) in enumerate([(460, 683, 2), (860, 529, 7), (1260, 375, 18)])],
    label("val", "학습에 드는 값", 560, 330, size=50, color=GOLDT, out="alt"),
    cine("alt", 960, 440, 1920, 880, clip="b_altman23", zoom=(1.0, 1.1), feather=0.08, letterbox=True, fx=0.42, fin=0.6),
    I("shade", "alt", side="right", a=0.62, span=0.42),
    label("alt", "샘 올트먼 (2023.5 상원 영상)", 380, 120, size=38, color="#d9d3c4", dt=0.3),
    label("g4", "GPT-4 한 번 학습", 1560, 130, size=42, color="#d9d3c4"),
    X("nxg3_coins", "g4", x=1560, y=800, cols=[[-140, 18], [0, 26], [140, 15]], cw=64, at=0.0, each=0.034),
    num("cost", 1, 1560, 250, size=110, suf="억 달러+", color=GOLDT, v0=0),
    label("more", "“The process cost over $100 million.”", 1560, 318, size=30, color="#d9d3c4"),
    label("more", "와이어드 · 2023.4.17", 1560, 370, size=34, color="#d9d3c4", dt=0.3),
    src("alt", "영상: 미국 상원 법사위 2023.5.16 · 와이어드 (2023.4.17)"),
], {"cue": {"val": "값도", "alt": "올트먼은", "g4": "GPT-4를", "cost": "1억", "more": "들었다고"}, "hero": True}, trans="dissolve")

# 52 — 같은 계단(청사진) 앞의 작은 저금통: 칸마다 ×10 → '누가'에 큰 물음 → '비영리'에서 계단 앞 작은 분필 저금통 '비영리'
put(52, [
    X("nxg1_steps", 0, x=0, y=0, ground=780, steps=[[*_S0[:5], -9, False], [*_SA[:5], -9, False], [*_SB[:5], -9, False], [*_SC[:5], "ten", False]],
      man=1.15, fill=0.8),
    dpath(-9, _AXIS, draw=0.01, width=3.5, color="#cfe0ec"),
    label(0.2, "1", 275, 828, size=44, color=LIGHT),
    label(0.2, "×10", 394, 828, size=44, color=GOLDT),
    label(0.2, "×100", 600, 828, size=44, color=GOLDT),
    label("ten", "×1,000", 1282, 828, size=48, color=GOLDT, dt=0.6),
    word("who", "그 돈은 누가?", 1282, 170, size=84, color=GOLDT),
    X("nxh2_pig", "np", x=1060, y=785, s=1.35, coin=0.5, n=2),
    label("np", "비영리", 1060, 500, size=56, color=LIGHT, dt=0.4, plate="rgba(6,7,10,0.85)"),
], {"cue": {"ten": "열", "who": "누가", "np": "비영리"}, "hero": True}, bg="blueprint", trans="dissolve")
