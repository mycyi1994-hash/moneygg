"""엔비디아 편 화면 담당 c — 5장 '고양이와 그래픽카드 두 장' · 6장 '코인과 바닥' (pos 74~106, 33비트, 모두 새로 그림, 2026-11-11).
안내 = scratchpad/nvidia/brief_vis.md · 담당 목록 = scratchpad/nvidia/vis_c.md. 공통 조각 = _oa_nx.py · 오픈AI 편 조각(nxg*_ · nxh*_, 이름 그대로)
· 이 구간 전용 조각 = web/scenes/paper_noir_nvc.js (nxnvc_…) · 새 자료 = _nv_assets_c.py.
사실·숫자·날짜·인용은 자막 · 화면 메모 · 사실표(scratchpad/nvidia/facts.csv: N012 N037 N053 N064 N066 N068~N071 N073 N074 N077~N083)와 같게.
문서 화면(논문 첫 쪽 · SEC · FTC · 8-K 보도자료 · 10-K)은 제목 · 날짜 · 실제 문장만 직접 조판(nxh2_paper). 주가 선은 나스닥 공식 일별 종가(분할 반영).

흐름 (바탕을 돌림: 우주 · 분필 칠판 · 청사진 · 실사 · 인화 문서)
 5장  77 장 표지 → 흐릿한 영상 프레임이 신경망으로 흘러들고 빛 알갱이가 고양이 얼굴로 모임
      78 (칠판) 신경세포 → ×·+ 계산 단위 → CPU 2,000개 격자   79 그 격자가 저울 왼쪽 접시로 쏟아지고 GPU 12개가 오른쪽에 → 수평
      80 (청사진) 3장의 점 그림(초상)이 한꺼번에 켜지고 → 같은 점이 곱셈 칸으로, 동시에 계산
      81 알렉스넷 논문 첫 쪽(세 이름 형광펜) + 세 사람 → 실사 GTX 580 두 장   82 GF110 다이 실사 위: 카드 한 장(3GB)에 넘치는 신경망 → 반으로 갈라 두 장, 색 · 모양
      200 사진 벽이 끝없이 늘어남(120만 장) → 연결마다 바뀌는 숫자(파라미터 6천만 개)   83 (칠판) 해 궤적 닷새~엿새 → 틀린 비율 두 기둥 + 논문 문장
      84 수츠케버 실사 + 퍼즐 조각이 GPU 홈에 꼭 맞고 빛 줄기   85 (우주) 10-K 문장 + 빅뱅 → 게임 카드 두 장이 문짝이 되어 열리고 길이 꺾임
      86 (청사진) 깊어지는 신경망 → 칩 · 회로판 · 시스템 · 소프트웨어 층 + 50배   210 젠슨 실사 + '우리가 만들지 않으면, 그들은 올 수 없다'
      87 (청사진) DGX-1 상자에 GPU 8장, 서버 250대가 빨려 듦   88 실사 로켓 발사(NASA) + '클수록 좋다'   89 샌프란시스코 거리 사진 → 분필 선, 상자를 안고 걷는 사람
      90 (우주) 첫 서버 하나 → 10억 배의 빛 밭 + 브록먼   91 밤길 위 빛나는 칩, 앞길이 안개 속에서 휘어짐 (Q6)
 6장  92 장 표지 → 매장 선반의 카드 상자가 날개를 달고 날아감   93 (칠판) 채굴 선반: 문제를 풀면 동전   94 (추락) 같은 선반이 얼어붙음 + 서리
      95 8-K 보도자료 문장 + 실제 주가 하루 −18.8%   96 SEC 보도자료 2022-79 + 과징금   99 (청사진) 영국 분필 지도 + 설계도 사본이 여러 공장으로 + 400억 달러
      100 FTC 보도자료 + 계약서가 찢어짐 + 12.5억 달러   101 (칠판) 전망 점선 ↔ 실제 막대 · 게임 −44% · 창고에 쌓이는 상자   102 채굴 선반의 불이 한꺼번에 꺼짐 (머지)
      103 실제 주가 골짜기(−66%) → 카메라가 바닥으로   104 골짜기 아래로 지나가는 빛 흐름 + 르쿤   105 (청사진) 빠른 GPU · 큰 메모리 · 굵어지는 연결
      106 멜라녹스 공동 보도자료 + 지중해 동쪽 분필 지도   107 (우주) 수천 GPU 점이 한 몸처럼 → 데이터센터 막대가 게임을 넘어섬
      108 (청사진) 칩 다이 속 텐서코어 → 확대하면 스위치 → 800억 개   109 골짜기 바닥의 칩 + 물음표 (Q7)
"""
import json
import math
from pathlib import Path

from ._kit import I
from ._oa import V, num
from ._oa_nx import cine, const, dicon, dpath, flow, net, orb, qmark, space, trace
from ._oa_vis_mj import label, src, word

LIGHT, GOLDT, REDT, GRAYT = "#f3efe6", "#e8c75a", "#d0655b", "#a7a296"
CAPT = "#bdb6a6"
JUR = "Photo: Steve Jurvetson, CC BY 2.0"
JH23 = "Photo: 總統府 (Office of the President, Taiwan), CC BY 2.0"
FF = "Photo: Fritzchens Fritz, CC0"
NASDAQ = "주가: 나스닥 일별 종가 (분할 반영)"

VIS = {}


def put(k, items, kw=None, **vk):
    VIS[k] = {"vis": V(items, **vk), "kw": kw or {}}


def X(typ, t=0, **kw):
    """스스로 움직이는 조각 (등장 효과 없이)."""
    return I(typ, t, **{"in": "none", **kw})


def paper(t, x, y, w, h, **kw):
    """직접 조판한 문서 첫 쪽 (인화지) — 오픈AI 편 조각 nxh2_paper."""
    return X("nxh2_paper", t, x=x, y=y, w=w, h=h, **kw)


def face(t, img, x, y, r=100, **kw):
    """인물 사진 메달 — 오픈AI 편 조각 nxg4_face."""
    return X("nxg4_face", t, img=img, x=x, y=y, r=r, **kw)


def fx0(it):
    """화면에 고정 (카메라가 다가가도 그 자리)."""
    it["depth"] = 0
    return it


# ---------------------------------------------------------------- 분필 지도 (web/assets/geo/world.json, Natural Earth 퍼블릭 도메인)
_GEO = Path(__file__).resolve().parents[1] / "web" / "assets" / "geo" / "world.json"


def _region(lon0, lon1, lat0, lat1, cx, cy, H, hi=(), step=2):
    """경위도 상자 안의 나라 경계를 분필 꺾은선으로 (상자 밖은 끊음). hi = 금빛으로 따로 그릴 나라 코드. → (나머지, 금빛, 투영 함수)"""
    k, s = math.cos(math.radians((lat0 + lat1) / 2)), H / (lat1 - lat0)
    mx, my = (lon0 + lon1) / 2, (lat0 + lat1) / 2

    def P(lo, la):
        return [round(cx + (lo - mx) * s * k, 1), round(cy - (la - my) * s, 1)]

    base, gold = [], []
    try:
        data = json.loads(_GEO.read_text())["c"]
    except (OSError, ValueError, KeyError):
        return base, gold, P
    for f in data:
        for ring in f["r"]:
            run = []
            for j, (lo, la) in enumerate(ring):
                if lon0 <= lo <= lon1 and lat0 <= la <= lat1:
                    if j % step == 0 or not run:
                        run.append(P(lo, la))
                else:
                    if len(run) > 3:
                        (gold if f["iso"] in hi else base).append(run)
                    run = []
            if len(run) > 3:
                (gold if f["iso"] in hi else base).append(run)
    return base, gold, P


def _arrow(x0, y0, x1, y1, head=20):
    a = math.atan2(y1 - y0, x1 - x0)
    return [[[x0, y0], [x1, y1]], [[x1 - head * math.cos(a - 0.45), y1 - head * math.sin(a - 0.45)], [x1, y1],
                                   [x1 - head * math.cos(a + 0.45), y1 - head * math.sin(a + 0.45)]]]


# ---------------------------------------------------------------- 실제 주가 (나스닥 일별 종가, 분할 반영 — scratchpad/nvidia/dl/nvda_daily_nasdaq.csv 에서 옮김)
# 2018.10.1 ~ 2018.12.31 일별 63개: [33] = 2018.11.15 (5.060) · [34] = 2018.11.16 (4.111) → −18.8%
NV18 = [7.234, 7.162, 7.168, 6.982, 6.747, 6.644, 6.639, 6.142, 5.878, 6.163, 5.885, 6.146, 6.077, 5.988, 5.729, 5.78, 5.527, 4.985, 5.196, 4.957,
        4.641, 5.075, 5.271, 5.453, 5.373, 5.294, 5.277, 5.345, 5.15, 5.142, 4.739, 4.983, 4.93, 5.06, 4.111, 3.617, 3.727, 3.618, 3.625, 3.826,
        3.843, 4.002, 3.934, 4.086, 4.251, 3.928, 3.957, 3.69, 3.797, 3.705, 3.723, 3.722, 3.661, 3.59, 3.674, 3.463, 3.377, 3.239, 3.177, 3.328,
        3.279, 3.341, 3.338]
# 2021.3.5 ~ 2023.1.31 주마다 마지막 종가 101개: [39] = 2021.11.29 고점 33.376 · [84] = 2022.10.14 바닥 11.227 → −66.4%
NV22 = [12.46, 12.86, 12.85, 12.84, 13.81, 14.4, 15.91, 15.27, 15.01, 14.81, 14.24, 14.99, 16.24, 17.58, 17.83, 18.64, 19.03, 20.49, 20.05, 18.16,
        19.56, 19.5, 20.37, 20.19, 20.82, 22.64, 22.84, 22.48, 21.9, 22.08, 20.74, 20.83, 21.86, 22.73, 25.57, 29.75, 30.39, 32.99, 31.5, 33.38,
        30.2, 27.8, 29.64, 29.41, 27.25, 26.94, 23.37, 22.84, 24.32, 23.95, 23.64, 24.16, 22.94, 22.1, 26.45, 27.69, 26.71, 23.12, 21.26, 19.52,
        18.55, 18.68, 17.71, 16.69, 18.81, 18.72, 16.97, 15.88, 17.13, 14.52, 15.84, 15.76, 17.32, 18.16, 18.99, 18.71, 17.85, 16.26, 13.65, 14.39,
        13.2, 12.52, 12.14, 12.08, 11.23, 12.47, 13.83, 14.16, 16.33, 15.41, 16.27, 16.88, 17.0, 16.57, 15.21, 14.61, 14.86, 16.9, 17.84, 20.37,
        19.54]
VAL = dict(v=NV22, w=1500, h=520, lo=8, hi=35)          # 103 · 104 · 109 같은 골짜기 (조각 위치 960, 420)
VX = lambda i: 960 - 750 + 1500 * i / (len(NV22) - 1)    # noqa: E731  주 번호 → 패널 x
VY = lambda v: 420 + 260 - 520 * (v - 8) / 27           # noqa: E731  종가 → 패널 y
PEAK, BOT = (VX(39), VY(33.38)), (VX(84), VY(11.23))

# 78 · 79 같은 CPU 격자 (50 × 40 = 2,000칸)
GRID = dict(cols=50, rows=40, cs=15)
GX, GY = 700, 440


# ===================================================================================================== 5장 · 고양이와 그래픽카드 두 장
# 77 — 장 표지(우주) → 흐릿한 영상 프레임들이 신경망으로 흘러들고, 반대편에서 빛 알갱이가 '고양이를'에 고양이 얼굴로 모임
put(77, [
    space(0, seed=77, drift=4),
    label(0.1, "5장", 960, 330, size=64, color=GRAYT, out=2.6),
    word(0.3, "고양이와 그래픽카드 두 장", 960, 470, size=96, color="#ffffff", out=2.6),
    X("nxnvc_cat", 2.6, x=0, y=0, strip=0.2, form="cat", fdur=2.4, inp=[790, 440], cat=[1500, 430, 200], fx0=70, n=320),
    net(2.8, x=960, y=440, w=330, h=300, layers=(4, 6, 6, 3), grow=1.4),
    label("gb", "구글 브레인", 960, 190, size=48, color=LIGHT),
    label("yt", "유튜브 영상에서 뽑은 그림", 420, 620, size=42, color=CAPT),
    word("nn", "신경망", 960, 700, size=88, color=GOLDT),
    label("cat", "스스로 알아본 고양이", 1500, 760, size=42, color=GOLDT, dt=1.6),
], {"cue": {"gb": "브레인은", "yt": "유튜브", "cat": "고양이를", "nn": "신경망을"}}, trans="black")

# 78 — (칠판) 분필 신경세포가 '계산'에서 ×·+ 계산 단위로 바뀜 → 'CPU가'에서 CPU 2,000개 격자가 물결처럼 깔림
put(78, [
    X("nxnvc_neuron", 0, x=820, y=420, s=1.0, draw=1.6, morph="calc", mul="mul", add="add", out="cpu", odur=0.5),
    label(0.3, "뇌의 신경세포", 820, 120, size=50, color=LIGHT, out="calc"),
    label("calc", "그 모양을 흉내 낸 계산 구조", 820, 120, size=50, color=GOLDT, out="cpu"),
    label("mul", "곱셈", 520, 760, size=54, color=GOLDT, out="cpu"),
    label("add", "덧셈", 820, 760, size=54, color=GOLDT, out="cpu"),
    X("nxnvc_cpus", "cpu", x=GX, y=GY, fill=0.0, dur=2.0, **GRID),
    label("exp", "그 고양이 실험", 1580, 300, size=48, color=CAPT, dt=0.2, out="end", odur=0.3),
    label("cpu", "CPU", 1580, 410, size=56, color=LIGHT, out="end", odur=0.3),
    num("two", 2000, 1580, 560, size=130, color=GOLDT, v0=0, roll=1.2, suf="개", out="end", odur=0.3),
], {"cue": {"calc": "계산", "mul": "곱셈과", "add": "덧셈으로", "exp": "실험에는", "cpu": "cpu가", "two": "2,000개"}}, bg="chalk", trans="dissolve")

# 79 — (칠판, 이어짐) 이름 둘 → 그 격자가 '스탠퍼드'에서 저울 왼쪽 접시로 쏟아져 기울고, '12개로'에서 GPU 12개가 오른쪽 접시에 → '성능을'에서 수평 ≈
put(79, [
    X("nxnvc_bal", 0, x=GX, y=GY, piv=[960 - GX, 380 - GY], L=420, go="stan", flyT=1.8, gpu="gpu", eq="eq", **GRID),
    label("bc", "브라이언 카탄자로", 430, 100, size=46, color=LIGHT, plate="rgba(6,7,10,0.85)"),
    label("bc", "엔비디아 연구원", 430, 160, size=36, color=CAPT, dt=0.3, plate="rgba(6,7,10,0.85)"),
    label("ng", "앤드루 응", 1490, 100, size=46, color=LIGHT, plate="rgba(6,7,10,0.85)"),
    label("ng", "스탠퍼드 교수 팀", 1490, 160, size=36, color=CAPT, dt=0.3, plate="rgba(6,7,10,0.85)"),
    label("stan", "CPU 2,000개", 540, 740, size=46, color=CAPT, dt=1.2),
    label("gpu", "GPU 12개", 1380, 740, size=50, color=GOLDT, dt=0.8),
    label("eq", "딥러닝 성능이 같음", 960, 230, size=44, color=GOLDT, dt=0.3),
    label("eq", "“12 NVIDIA GPUs could deliver the deep-learning performance of 2,000 CPUs.”", 960, 830, size=28, color=GRAYT, dt=0.6),
    src("eq", "젠슨 황 블로그 (2016.1.12)"),
], {"cue": {"bc": "브라이언", "stan": "스탠퍼드", "ng": "앤드루", "gpu": "12개로", "eq": "성능을"}, "hook_cue": "gpu"}, bg="chalk", trans="cut")

# 80 — (청사진) 3장의 점 그림이 다시: 점이 하나씩이 아니라 한꺼번에 켜지고 → '곱셈'에서 같은 점이 곱셈 칸으로 → '한꺼번에'에서 모든 칸이 동시에 계산
put(80, [
    X("nxnvc_pix", 0, x=700, y=425, img="nvb_mona", cols=20, rows=30, cs=19, on=0.6, morph="mul", mul="all", step=2, mc=15, ms=54, mx=260, my=0),
    label(0.2, "3장의 점 그림", 700, 80, size=40, color=GRAYT, out="mul"),
    label("dot", "화면의 점처럼", 1260, 330, size=48, color=LIGHT, out="mul"),
    label("wait", "서로 기다리지 않음", 1260, 420, size=44, color=CAPT, out="mul"),
    word("mul", "곱셈", 1680, 330, size=86, color=LIGHT),
    label("mul", "수백만 개", 1680, 430, size=50, color=CAPT, dt=0.4),
    label("gpu", "GPU가", 250, 640, size=50, color=LIGHT),
    word("all", "한꺼번에", 960, 815, size=84, color=GOLDT),
    src(0, "그림: 레오나르도 다빈치 〈모나리자〉 (퍼블릭 도메인) · 3장의 점 그림 재연"),
], {"cue": {"dot": "화면의", "wait": "기다릴", "mul": "곱셈", "gpu": "gpu가", "all": "한꺼번에"}, "hook_cue": "all"}, bg="blueprint", trans="dissolve")

# 81 — 알렉스넷 논문 첫 쪽(인화지): 토론토 · 세 이름에 형광펜, 오른쪽에 세 사람 → '게임용'에서 실사 GTX 580, '장으로'에서 두 번째 카드
ALEX = dict(kind="conf", title=["ImageNet Classification with Deep", "Convolutional Neural Networks"], ts=33,
            authors=["Alex Krizhevsky      Ilya Sutskever      Geoffrey E. Hinton"], asz=21, aff="University of Toronto",
            venue="Advances in Neural Information Processing Systems 25 (NIPS 2012)")
ABS = ["We trained a large, deep convolutional neural network to classify the 1.2 million",
       "high-resolution images in the ImageNet LSVRC-2010 contest into the 1000 dif-",
       "ferent classes. ... The neural network, which has 60 million parameters and",
       "650,000 neurons, consists of five convolutional layers ...  To make train-",
       "ing faster, we used non-saturating neurons and a very efficient GPU implemen-",
       "tation of the convolution operation. ..."]
GTXG = "saturate(0.7) brightness(0.62) contrast(1.32)"
put(81, [
    paper(0, 540, 440, 700, 820, **ALEX, abs=ABS, bs=16, bars=10,
          hl=[["aff", "tor", "gold"], ["a0", "alex", "red", "Alex Krizhevsky"], ["a0", "ilya", "gold", "Ilya Sutskever"],
              ["a0", "hin", "red", "Geoffrey E. Hinton"], ["x4", "card", "gold", "GPU implemen-"]]),
    label(0.3, "토론토 대학교 · 2012", 1400, 90, size=44, color=GRAYT),
    X("nxg2_people", 0, x=0, y=0, pts=[[1090, 290], [1400, 290], [1710, 290]], sz=130, ts=["alex", "ilya", "hin"], hl={"1": "gold"}, out="card", odur=0.5),
    label("alex", "알렉스", 1090, 450, size=36, color=LIGHT, out="card"),
    label("alex", "크리제브스키", 1090, 500, size=32, color=LIGHT, dt=0.2, out="card"),
    label("ilya", "일리야", 1400, 450, size=36, color=GOLDT, out="card"),
    label("ilya", "수츠케버", 1400, 500, size=32, color=GOLDT, dt=0.2, out="card"),
    label("hin", "제프리 힌턴", 1710, 450, size=36, color=LIGHT, out="card"),
    label("hin", "두 사람의 스승", 1710, 500, size=30, color=GRAYT, dt=0.3, out="card"),
    word("net", "알렉스넷", 1400, 640, size=92, color=GOLDT, out="card"),
    label("obj", "사진 속 사물을 알아맞힘", 1400, 730, size=40, color=CAPT, out="card"),
    cine("card", 1290, 300, 660, 390, img="nvc_gtx580", zoom=(1.45, 1.55), fx=0.5, fy=0.5, feather=0.18, fin=0.6, grade=GTXG),
    cine("two", 1530, 470, 660, 390, img="nvc_gtx580", zoom=(1.8, 1.9), fx=0.62, fy=0.5, feather=0.18, fin=0.6, grade=GTXG),
    label("card", "게임용 그래픽카드", 1400, 700, size=44, color=LIGHT),
    word("two", "GTX 580 × 2", 1400, 790, size=60, color=GOLDT),
    src(0, "논문: Krizhevsky · Sutskever · Hinton (NIPS 2012) · " + FF),
], {"cue": {"tor": "토론토", "alex": "알렉스", "ilya": "일리야", "hin": "제프리", "obj": "사물을", "net": "알렉스넷을", "card": "게임용", "two": "장으로"}},
    trans="dissolve")

# 82 — GTX 580 칩(GF110) 실사를 어둡게 깔고: 카드 한 장(3GB)에 넘치는 신경망 → '반으로'에서 금빛 점선이 가르고 두 장에 → 위 카드엔 색 얼룩, 아래 카드엔 흑백 줄무늬
put(82, [
    cine(0, 960, 440, 1920, 880, img="h2_die", zoom=(1.15, 1.3), fx=0.5, fy=0.5, feather=0.08, leak=False, grade="saturate(0.55) brightness(0.3) contrast(1.25)"),
    label(0.4, "GTX 580 칩 속 (GF110)", 330, 840, size=30, color=GRAYT),
    X("nxnvc_split", 0, x=900, y=440, short="short", cut="cut", col="col", shape="shape"),
    word("gb", "3GB", 1640, 300, size=110, color=GOLDT, out="cut"),
    label("gb", "카드 한 장의 메모리", 1640, 410, size=42, color=CAPT, out="cut"),
    label("short", "모자람", 1640, 500, size=50, color=REDT, out="cut"),
    label("col", "색", 1700, 200, size=60, color=GOLDT),
    label("shape", "모양", 1700, 680, size=60, color=LIGHT),
    src(0, FF + " · 논문 그림을 다시 그림"),
], {"cue": {"gb": "3기가바이트로", "short": "모자랐습니다", "cut": "반으로", "col": "색과", "shape": "모양이라는"}, "hook_cue": "cut"}, trans="dissolve")

# 200 — 사진 벽: 큰 사진 몇 장에서 칸이 끝없이 늘어남(120만 장) → '파라미터는'에서 연결마다 붙은 숫자가 학습하며 바뀜(6천만 개)
put(200, [
    X("nxnvc_tiles", 0, x=960, y=400, w=1560, h=640, at=0.3, dur=3.2, n0=2.4, n1=230, out="param", odur=0.6),
    num("pics", 120, 960, 800, size=110, color=GOLDT, v0=0, roll=1.0, suf="만 장", out="param"),
    label(0.4, "알렉스넷이 배운 사진", 960, 90, size=44, color=CAPT, out="param"),
    X("nxg2_weights", "param", x=0, y=0, box=[300, 190, 1620, 600], layers=[4, 6, 6, 4], num="param", adj="learn2", glow="six", frac=0.24),
    word("six", "6천만 개", 960, 785, size=96, color=GOLDT),
    label("param", "파라미터 = 학습하며 조정되는 숫자", 960, 650, size=44, color=LIGHT, dt=0.4),
], {"cue": {"pics": "120만", "param": "파라미터는", "learn2": "파라미터는", "six": "6천만"}}, trans="dissolve")

# 83 — (칠판) 해 궤적 다섯 + 점선 하나 = 닷새에서 엿새 → '이미지넷'에서 틀린 비율 두 기둥(낮을수록 좋음)과 논문 초록 문장
ABS83 = ["... We also entered a variant of this model in the",
         "ILSVRC-2012 competition and achieved a winning",
         "top-5 test error rate of 15.3%, compared to 26.2%",
         "achieved by the second-best entry."]
put(83, [
    X("nxg1_days", 0.2, x=960, y=380, n=6, r=64, gap=16, step=0.28, dash=1, out="inet", odur=0.5),
    word("days", "닷새에서 엿새", 960, 520, size=80, color=LIGHT, out="inet"),
    label("days", "그래픽카드 두 장으로 학습", 960, 620, size=44, color=CAPT, out="inet"),
    label("miss", "후보 다섯 개 안에 정답이 없던 비율", 640, 110, size=42, color=CAPT),
    X("nxnvc_bars", "inet", x=640, y=740, bars=[["알렉스넷", 15.3, "gold", "p153"], ["2위", 26.2, "red", "p262"]], max=30, H=440, bw=180, gap=380, win="ahead", cy=170),
    word("p153", "15.3%", 450, 470, size=80, color=GOLDT),
    label("p262", "26.2%", 830, 300, size=50, color=REDT),
    label("ahead", "낮을수록 좋음", 640, 200, size=38, color=GRAYT),
    paper("inet", 1440, 450, 680, 700, kind="conf", title=["ImageNet Classification with Deep", "Convolutional Neural Networks"], ts=26,
          authors=["Krizhevsky · Sutskever · Hinton"], asz=19, abs=ABS83, bs=19, bars=6, fin=0.6,
          hl=[["x2", "p153", "gold", "15.3%"], ["x2", "p262", "red", "26.2%"]]),
    src(0, "알렉스넷 논문 (NIPS 2012) · 이미지넷 대회 2012"),
], {"cue": {"days": "닷새에서", "inet": "이미지넷", "miss": "다섯", "p153": "15.3%", "p262": "26.2%", "ahead": "앞질렀습니다"}, "hook_cue": "p153"},
    bg="chalk", trans="dissolve")

# 84 — 수츠케버 실사(2014) + 오른쪽: '꼭'에서 퍼즐 조각(이미지넷 + 신경망)이 GPU 홈에 꼭 맞고, '믿기'에서 빛 줄기가 빠르게 흐름
put(84, [
    cine(0, 520, 430, 860, 720, img="sutskever", zoom=(3.0, 3.2), fx=0.61, fy=0.58, feather=0.2),
    label(0.4, "일리야 수츠케버 (2014년 사진)", 520, 830, size=36, color=CAPT),
    label("talk", "2023.3 GTC · 젠슨과의 대담", 1380, 100, size=42, color=GRAYT),
    X("nxnvc_fit", "data", x=1380, y=320, cs=220, fit="fit", fast="fast", lab="이미지넷 + 모델"),
    word("fast", "믿기 힘들 만큼 빨리", 1380, 640, size=70, color=GOLDT),
    I("text", "fast", s="“unbelievably fast”", x=1380, y=740, size=44, font="sans", color=LIGHT, weight=600, enter="fade", dt=0.4),
    I("underline", "fast", x=1380, y=768, w=400, color=GOLDT, width=5, dt=0.5),
    src(0, JUR),
], {"cue": {"talk": "대담에서", "data": "이미지넷", "fit": "꼭", "fast": "믿기"}}, trans="dissolve")

# 85 — (우주) 10-K 문장(인화지) + '빅뱅'에서 뒤로 빛이 터짐 → '게임'에서 문서가 물러나고 카드 두 장이 문짝이 되어 '문으로'에서 열리고, '길이'에서 길이 꺾임
TENK = dict(kind="web", site="NVIDIA · FORM 10-K (2026.2)", title=["Our Company"], ts=40,
            body=["In 2012, the AlexNet neural network, trained", "on NVIDIA GPUs, won the ImageNet computer image",
                  "recognition competition, marking the", "“Big Bang” moment of AI."], bs=27, bars=3, top=86)
put(85, [
    space(0, seed=85, drift=3, a=0.8),
    X("nxnvc_bang", "bang", x=960, y=430, R=1000, n=340),
    paper(0.2, 960, 380, 980, 470, **TENK, hl=[["b3", "bang", "gold", "“Big Bang” moment of AI."]], out="card", odur=0.6),
    label(0.4, "엔비디아 연차보고서", 960, 90, size=42, color=CAPT, out="card"),
    word("bang", "AI의 빅뱅", 960, 730, size=96, color=GOLDT, out="card"),
    X("nxnvc_door", "card", x=960, y=520, cw=130, ch=300, hy=40, open="open", turn="turn", old=[-640, -40]),
    label("card", "게임 카드 두 장", 960, 160, size=48, color=LIGHT),
    dicon("card", "oa_gpu", 300, 420, s=0.5, draw=0.8, color="#8e8a82"),
    label("card", "게임", 300, 540, size=40, color=GRAYT),
    word("turn", "회사의 길이 바뀜", 1500, 300, size=64, color=GOLDT),
], {"cue": {"bang": "빅뱅이라고", "card": "게임", "open": "문으로", "turn": "길이"}, "hook_cue": "bang"}, trans="dissolve")

# 86 — (청사진) 층이 깊어지는 신경망 = 딥러닝 → '칩에서'부터 칩 · 회로판 · 시스템 · 소프트웨어 층이 새로 쌓임 → '50배'
put(86, [
    net(0, x=960, y=290, w=1400, h=300, layers=(3, 5, 6, 6, 6, 6, 6, 6, 5, 2), grow=2.4, out="chip", odur=0.5),
    word("dl", "딥러닝", 960, 540, size=96, color=GOLDT, out="chip"),
    label("dl", "층을 깊게 쌓은 신경망", 960, 630, size=44, color=CAPT, out="chip"),
    label("bil", "수십억 달러 + 여러 해의 엔지니어링", 960, 720, size=46, color=LIGHT, out="chip"),
    label("bil", "“bet on deep learning, investing billions of dollars” — 칼텍 졸업식 (2024.6.14)", 960, 800, size=28, color=GRAYT, dt=0.5, out="chip"),
    X("nxnvc_stack", "chip", x=760, y=720, w=520, d=190, th=32, gap=112,
      layers=[["칩", "chip", 0.0], ["회로판", "chip", 0.7], ["시스템", "sw", -0.4], ["소프트웨어", "sw", 0.3]]),
    label("all", "컴퓨팅의 모든 층을 새로", 760, 130, size=50, color=LIGHT),
    num("fifty", 50, 1500, 420, size=150, color=GOLDT, v0=1, roll=1.2, suf="배"),
    label("yrs", "3년 만에 · 학습 속도", 1500, 560, size=46, color=LIGHT),
    label("fifty", "(회사 주장, 2016)", 1500, 640, size=38, color=GRAYT, dt=0.5),
], {"cue": {"deep": "층을", "dl": "딥러닝에", "bil": "수십억", "chip": "칩에서", "sw": "소프트웨어까지", "all": "모든", "yrs": "3년", "fifty": "50배"}},
    bg="blueprint", trans="dissolve")

# 210 — 젠슨 실사(2023, 어둡게) + 셈법: '우리가'에서 첫 줄, '그들은'에서 금빛 둘째 줄
put(210, [
    cine(0, 560, 440, 1000, 880, img="g2_jensen_2023", zoom=(1.0, 1.12), fx=0.5, fy=0.3, feather=0.2, grade="saturate(0.6) brightness(0.62) contrast(1.15)"),
    label("cal", "2024.6.14 칼텍 졸업식", 1380, 130, size=44, color=CAPT),
    label("cal", "딥러닝 투자를 두고", 1380, 190, size=38, color=GRAYT, dt=0.4),
    label("nobody", "어디까지 커질지 아무도 몰랐다", 1380, 300, size=42, color=GRAYT, out="logic", odur=0.4),
    label("build", "지어 보지 않고는 알 길이 없었다", 1380, 370, size=42, color=GRAYT, out="logic", odur=0.4),
    label("logic", "그 셈법", 1380, 300, size=46, color=LIGHT, dt=0.4),
    word("q1", "우리가 만들지 않으면,", 1380, 410, size=70, color=LIGHT),
    word("q2", "그들은 올 수 없다.", 1380, 530, size=84, color=GOLDT),
    label("q2", "“Our logic is: If we don’t build it, they can’t come.”", 1380, 650, size=30, color=GRAYT, dt=0.6),
    src(0, JH23),
], {"cue": {"cal": "칼텍", "nobody": "아무도", "build": "직접", "logic": "셈법을", "q1": "우리가", "q2": "그들은"}, "hook_cue": "q1"}, trans="dissolve")

# 87 — (청사진) 금속 상자에 '8개를'에서 GPU 8장이 꽂히고 → '서버'에서 서버 250대가 오른쪽에 → '처리한다고'에서 그 상자로 빨려 듦
put(87, [
    X("nxnvc_dgx", 0, x=620, y=470, w=520, h=230, gpu="gpu", cpu="cpu", suck="suck", rx=760, ry=40),
    label(0.3, "2016.4 · AI를 위한 상자", 620, 150, size=44, color=CAPT),
    word("dgx", "DGX-1", 620, 270, size=90, color=GOLDT),
    label("gpu", "GPU 8개", 620, 650, size=48, color=LIGHT),
    num("n250", 250, 1380, 140, size=100, color=GOLDT, v0=0, roll=0.9, suf="대"),
    label("cpu", "CPU 서버", 1380, 820, size=46, color=LIGHT),
    label("suck", "상자 하나 = 서버 250대만큼 (회사 설명)", 620, 740, size=40, color=CAPT, dt=0.8),
], {"cue": {"gpu": "8개를", "dgx": "dgx-1", "cpu": "엔비디아는", "n250": "250대만큼을", "suck": "처리한다고"}}, bg="blueprint", trans="dissolve")

# 88 — 실사 로켓 발사(NASA, 밤) 화면 가득: 앤드루 응의 비유, '클수록'에서 카메라가 다가감
put(88, [
    cine(0, 960, 440, 1920, 880, img="nvc_artemis", zoom=(1.2, 1.3), fx=0.6, fy=0.5, feather=0.06, letterbox=True,
         grade="saturate(0.85) brightness(0.95) contrast(1.12)"),
    I("shade", 0, side="right", a=0.8, span=0.5),
    fx0(label("ng", "앤드루 응 · 당시 바이두 수석 과학자", 1480, 190, size=40, color=CAPT)),
    fx0(word("rocket", "AI 컴퓨터는 우주 로켓 같다", 1480, 360, size=54, color=LIGHT)),
    fx0(word("big", "클수록 좋다", 1480, 490, size=104, color=GOLDT)),
    fx0(label("big", "“AI computers are like space rockets:", 1480, 600, size=30, color=GRAYT, dt=0.6)),
    fx0(label("big", "The bigger the better.”", 1480, 648, size=30, color=GRAYT, dt=0.7)),
    fx0(src(0, "사진: NASA/Brandon Hancock — Artemis I 발사 (2022.11.16, 비유 그림) · 인용: DGX-1 발표 (2016.4.5)")),
], {"cue": {"ng": "앤드루", "rocket": "우주", "big": "클수록"}, "cam": [("big", 900, 440, 1.12, 2.4)], "hook_cue": "big"}, trans="dissolve")

# 89 — 샌프란시스코 거리 사진이 '직접'에서 분필 선 그림으로 바뀌고, 상자를 안은 사람이 언덕길을 걸어 올라감 → '챗GPT로'에서 금빛 점선이 앞으로
put(89, [
    trace(0, 960, 440, 1920, 880, img="nvc_sf_hyde", at="carry", dur=1.6, zoom=(1.0, 1.06), fx=0.5, fy=0.55),
    label(0.3, "샌프란시스코 (거리 사진은 예시)", 380, 110, size=38, color=CAPT),
    X("nxnvc_walk", "carry", x=0, y=0, pts=[[260, 860], [700, 770], [1150, 690]], t0=0.3, dur=7.5, hgt=300, h1=210),
    label("carry", "2016 · 첫 DGX → 오픈AI", 1500, 140, size=50, color=GOLDT, dt=0.6),
    dpath("gpt", [[[1250, 600], [1450, 540], [1650, 470]]], draw=1.2, width=4, color=GOLDT),
    label("gpt", "챗GPT로 이어진 출발점", 1560, 400, size=46, color=GOLDT, dt=0.6),
    label("start", "(엔비디아의 소개)", 1560, 460, size=36, color=GRAYT, dt=0.3),
    src(0, "Photo: Carol M. Highsmith, Library of Congress (퍼블릭 도메인)"),
], {"cue": {"carry": "직접", "gpt": "챗gpt로", "start": "출발점이라고"}}, trans="dissolve")

# 90 — (우주) 첫 서버 하나(칩) → '10억'에서 10배씩 불어나 끝없는 빛의 밭 · 왼쪽 위 브록먼
put(90, [
    space(0, seed=90, drift=3, a=0.7),
    X("nxg2_million", 0.2, x=960, y=520, w=1640, h=600, go="new", step=0.3, n=9, cx=0, cy=40, s0=150, ny=-360, size=110, fin="10억 배"),
    label(0.5, "그 첫 서버 (2016)", 960, 700, size=44, color=CAPT, out="new"),
    face("bro", "brockman", 230, 230, r=95, zoom=1.45, fx=0.56, fy=0.4),
    label("bro", "그렉 브록먼", 230, 380, size=40, color=LIGHT),
    label("bro", "오픈AI · 2025.9", 230, 432, size=34, color=GRAYT, dt=0.3),
    label("bil", "“a billion times more computational power than that initial server”", 900, 815, size=27, color=GRAYT, dt=1.8),
    src(0, "Photo: Village Global (Flickr), CC BY 2.0"),
], {"cue": {"bro": "그렉", "new": "새로", "bil": "10억"}, "hook_cue": "bil"}, trans="dissolve")

# 91 — 밤길 위 빛나는 칩, '곧게'에서 앞길이 안개 속으로 휘어짐 (Q6)
put(91, [
    space(0, seed=91, drift=2, a=0.55, n=260),
    X("nxnvc_shelf", 0.2, x=820, y=660, w=900, sell="wing", rate=2.4),
    label("y17", "2017", 1580, 250, size=70, color=GOLDT),
    label("card", "게임용 그래픽카드", 820, 760, size=46, color=LIGHT),
    label("wing", "내놓는 대로 팔려 나감", 1580, 350, size=50, color=LIGHT),
    const("where", 1580, 600, qmark(1.1), draw=1.4),
    label("where", "다 어디로?", 1580, 800, size=50, color=GOLDT, dt=0.4),
], {"cue": {"y17": "2017년,", "card": "게임용", "wing": "팔려", "where": "어디로"}}, trans="dissolve")


# ===================================================================================================== 6장 · 코인과 바닥
# 92 — 장 표지(우주) → (칠판) 채굴 선반: 카드가 줄지어 꽂히고 팬이 돎 → '먼저'에 문제를 풀면 동전이 하나씩 떨어져 쌓임 (옛 93 을 합침)
put(92, [
    space(0, seed=92, drift=4, out=2.6, odur=0.6),
    label(0.1, "6장", 960, 330, size=64, color=GRAYT, out=2.4),
    word(0.3, "코인과 바닥", 960, 470, size=120, color="#ffffff", out=2.4),
    X("nxnvc_rig", 2.6, x=700, y=740, n=6, tiers=2, solve="first", pile=[560, 0]),
    word("mine", "암호화폐 채굴", 1520, 280, size=76, color=GOLDT, out="end", odur=0.3),
    label("same", "같은 계산을 수없이 되풀이해", 1520, 420, size=46, color=LIGHT, out="end", odur=0.3),
    label("coin", "먼저 풀면 코인", 1520, 490, size=46, color=GOLDT, out="end", odur=0.3),
    label("gpu", "한꺼번에 계산하는 GPU에 안성맞춤", 1520, 600, size=42, color=LIGHT, out="end", odur=0.3),
], {"cue": {"mine": "채굴", "same": "같은", "first": "먼저", "coin": "코인을", "gpu": "안성맞춤이었습니다."}, "hook_cue": "mine"}, bg="chalk", trans="black")

# 94 — (추락, 칠판 이어짐) 같은 선반 — '식었습니다'에서 팬이 서서히 멈추고 동전이 공중에 멈추며, 오른쪽에서 서리가 번지고 화면이 어두워짐
put(94, [
    X("nxnvc_rig", 0, x=700, y=740, n=6, tiers=2, done=True, solve=-8.2, stop="cool", pile=[560, 0]),          # solve = 92 의 끝에서 이어지게 (v1.3: 92 = 17.4초 · 먼저 9.19초)
    word("date", "2018.11", 1520, 300, size=96, color=LIGHT),
    label("heat", "그 열기가", 1520, 420, size=50, color=GRAYT),
    I("shade", "cool", side="all", a=0.45),
    X("nxg5_frost", "cool", x=960, y=440, w=1920, h=880, at=0.0, dur=2.6),
    label("cool", "한꺼번에 식음", 1520, 500, size=54, color="#bcd3e6", dt=0.4),
], {"cue": {"date": "2018년", "heat": "열기가", "cool": "식었습니다"}}, bg="chalk", trans="cut")

# 95 — 8-K 실적 보도자료(2018.11.15) 인화: 젠슨의 문장에 형광펜 → 오른쪽 실제 주가 선(2018.10~12, 일별) '다음'에서 하루 −18.8% 가 붉게
PR18 = dict(kind="web", site="EX-99.1 · FORM 8-K · NOVEMBER 15, 2018", title=["NVIDIA Announces Financial Results", "for Third Quarter Fiscal 2019"], ts=36,
            date="SANTA CLARA, Calif. — Nov. 15, 2018",
            body=["“Our near-term results reflect excess channel", "inventory post the crypto-currency boom,", "which will be corrected. ...”"], bs=27, bars=7)
put(95, [
    paper(0, 560, 440, 760, 800, **PR18, hl=[["b1", "boom", "gold", "post the crypto-currency boom"], ["b0", "inv", "red", "excess channel"]]),
    label(0.3, "젠슨 황 · 실적 발표 2018.11.15", 1380, 110, size=42, color=CAPT),
    word("boom", "붐이 끝난 뒤", 1380, 230, size=76, color=GOLDT),
    label("inv", "유통 재고 = 팔리지 않고 쌓인 카드", 1380, 340, size=44, color=LIGHT, dt=0.3),
    X("nxnvc_boxes", "inv", x=1380, y=850, w=680, h=290, pile=0.5, n=24, rate=0.1),
    src(0, "보도자료: 엔비디아 8-K (SEC EDGAR)"),
], {"cue": {"boom": "붐이", "inv": "재고가"}}, trans="dissolve")

# 96 — SEC 보도자료 2022-79 인화(미국 정부 저작물): '알리지'에서 'failed to disclose…' 형광펜 → '550만'에서 과징금 → '인정하지도'에서 합의 문장
SEC = dict(kind="web", site="U.S. SECURITIES AND EXCHANGE COMMISSION · PRESS RELEASE 2022-79", title=["SEC Charges NVIDIA Corporation with", "Inadequate Disclosures about Impact", "of Cryptomining"], ts=34,
           date="Washington D.C., May 6, 2022",
           body=["... the company failed to disclose that cryptomining", "was a significant element of its material revenue",
                 "growth from the sale of its graphics processing units", "(GPUs) designed and marketed for gaming. ...", "",
                 "Without admitting or denying the SEC’s findings,", "NVIDIA agreed to a cease-and-desist order and to", "pay a $5.5 million penalty."], bs=23, bars=2)
put(96, [
    paper(0, 640, 440, 900, 820, **SEC, hl=[["b0", "hide", "gold", "failed to disclose that cryptomining"], ["b7", "fine", "red", "$5.5 million penalty."],
                                          ["b5", "admit", "gold", "Without admitting or denying"]]),
    label("sec", "미국 증권거래위원회", 1530, 140, size=46, color=LIGHT),
    label("mine", "2017년 무렵 · 채굴이 큰 몫", 1530, 230, size=40, color=CAPT),
    word("fine", "과징금 550만 달러", 1530, 420, size=64, color=REDT),
    I("underline", "fine", dt=0.5, x=1530, y=460, w=520, color=REDT, width=7),
    label("admit", "인정도 부인도 없이 합의", 1530, 560, size=48, color=LIGHT),
    src(0, "SEC 보도자료 2022-79 (미국 정부 저작물)"),
], {"cue": {"sec": "증권거래위원회는", "mine": "채굴이", "hide": "알리지", "fine": "550만", "admit": "인정하지도"}, "hook_cue": "fine"}, trans="dissolve")

# 218 — (칠판) 그래픽카드 한 장에서 두 갈래 길: 위 게임 패드 · 아래 코인 → '묶어'에 아래 길에 자물쇠 'LHR' → '전용'에 따로 선 칩 'CMP'
#        → '같은'에 두 길이 함께 금빛으로 흐름 → '마음대로'에 붉은 글 '누가 사 갈지 고를 수 없음' (2022 회계연도 10-K)
_LOCK = [[[700, 600], [800, 600], [800, 680], [700, 680], [700, 600]], [[718, 600], [718, 566], [750, 548], [782, 566], [782, 600]]]
put(218, [
    dicon(0, "oa_gpu", 330, 470, s=0.9, draw=1.0),
    label(0.4, "게임용 그래픽카드", 330, 650, size=44, color=LIGHT),
    dpath(0.6, [[[520, 430], [720, 360], [930, 330]], [[520, 510], [720, 600], [930, 690]]], draw=1.0, width=4, color="#cfc6b2"),
    X("nxnva_toy", 0.8, x=1180, y=300, glow="same"),
    dicon(1.0, "bitcoin", 1050, 690, s=0.6, draw=0.8),
    dpath("tie", _LOCK, draw=0.6, width=5, color=REDT),
    label("tie", "채굴 성능 제한 (LHR)", 750, 770, size=42, color=REDT),
    dicon("own", "oa_chip", 1560, 690, s=0.5, draw=0.7),
    label("own", "채굴 전용 칩 (CMP)", 1560, 580, size=42, color=GOLDT),
    flow("same", 540, 430, 930, 330, n=40, speed=0.4, bend=0.1),
    flow("same", 540, 510, 930, 690, n=40, speed=0.4, bend=-0.1),
    word("free", "누가 사 갈지 고를 수 없음", 960, 90, size=64, color=REDT),
    src(0, "엔비디아 2022 회계연도 10-K (SEC EDGAR)"),
], {"cue": {"tie": "묶어", "own": "전용", "same": "같은", "free": "마음대로"}, "hook_cue": "free"}, bg="chalk", trans="dissolve")

# 99 — (청사진) 분필 서유럽 지도에 영국이 금빛 → 설계도 한 장이 여러 공장으로 사본을 빌려줌 → '400억'
_UKB, _UKG, _UKP = _region(-11.5, 12.5, 48.3, 60.6, 560, 400, 600, hi=("GBR",))
_ARM = _UKP(0.12, 52.2)                                                   # 영국 남동부 (Arm 본사 쪽 — 화면에는 나라 이름만)
_FAC = [(1180, 300), (1420, 220), (1680, 300), (1300, 620), (1580, 620)]
put(99, [
    dpath(0, _UKB + _UKG, draw=1.6, width=2, color="#8fa9bd"),
    dpath("uk", _UKG, draw=1.2, width=3.5, color=GOLDT),
    I("text", "arm", s="●", x=_ARM[0], y=_ARM[1] + 12, size=34, font="sans", color=GOLDT),
    label("arm", "Arm · 영국", _ARM[0] + 150, _ARM[1] - 40, size=46, color=GOLDT),
    label("dream", "더 큰 꿈", 1430, 90, size=50, color=LIGHT),
    dicon("design", "oa_chip", 1430, 430, s=0.75, draw=1.0, color="#cfe0ec"),
    label("design", "칩 설계도", 1430, 540, size=42, color=LIGHT),
    *[dicon("lend", "factory", fx, fy, s=0.42, draw=0.6, dt=0.15 * i, color="#bcd0de") for i, (fx, fy) in enumerate(_FAC)],
    *[dpath("lend", _arrow(1430 + (fx - 1430) * 0.25, 430 + (fy - 430) * 0.25, 1430 + (fx - 1430) * 0.7, 430 + (fy - 430) * 0.7, 14),
            draw=0.4, width=3, color=GOLDT, dt=0.15 * i) for i, (fx, fy) in enumerate(_FAC)],
    label("lend", "여러 회사에 빌려줌", 1430, 760, size=42, color=CAPT, dt=0.5),
    num("bil", 400, 560, 800, size=96, color=GOLDT, v0=0, roll=0.9, suf="억 달러"),
    label("bil", "2020.9.13 · 인수 계약", 1100, 820, size=36, color=GRAYT, dt=0.4),
], {"cue": {"dream": "꿈도", "design": "설계도를", "lend": "빌려주는", "uk": "영국", "arm": "arm을", "bil": "400억"}}, bg="blueprint", trans="dissolve")

# 100 — FTC 보도자료(2021.12.2, 미국 정부 저작물) 인화: '반도체'에서 문장 형광펜 → '접었습니다'에서 계약서가 둘로 찢어짐 → '12.5억'
FTC = dict(kind="web", site="FEDERAL TRADE COMMISSION · PRESS RELEASE", title=["FTC Sues to Block $40 Billion", "Semiconductor Chip Merger"], ts=40,
           date="December 2, 2021", body=["“The FTC is suing to block the largest", "semiconductor chip merger in history ...”"], bs=27, bars=8)
put(100, [
    paper(0, 580, 440, 800, 780, **FTC, hl=[["b0", "big", "gold", "largest"], ["b1", "big", "gold", "semiconductor chip merger in history"]], out="pre", odur=0.6),
    label("ftc", "미국 연방거래위원회 · 소송", 1400, 110, size=44, color=CAPT),
    X("nxnvc_tear", 0.3, x=1400, y=450, w=400, h=540, tear="fold", title="NVIDIA × Arm"),
    label("fold", "2022.2 · 계약 해지", 1400, 800, size=46, color=LIGHT, dt=0.6),
    word("money", "12.5억 달러", 580, 400, size=96, color=REDT),
    label("pre", "미리 낸 돈 · 돌려받지 못함", 580, 520, size=46, color=LIGHT, dt=0.2),
    src(0, "FTC 보도자료 (2021.12.2, 미국 정부 저작물) · 엔비디아 8-K (2022.2.8)"),
], {"cue": {"ftc": "연방거래위원회는", "big": "반도체", "fold": "접었습니다", "pre": "미리", "money": "12.5억"}, "hook_cue": "big"}, trans="dissolve")

# 101 — (칠판) 전망 점선 막대 ↔ 실제 막대가 모자라게 멈춤(67억) → '게임'에서 게임 카드 −44% → '팔리지'에서 창고에 상자가 쌓임
put(101, [
    label(0, "2022.5~7 · 석 달 매출", 640, 110, size=44, color=CAPT),
    X("nxnvc_race", 0, x=330, y=270, max=90, w=620, rh=180, bh=80,
      rows=[["전망", 81, "ghost", [[0.1, 81]], "81억 달러"], ["실제", 67, "gold", [["act", 67]], ""]], gap=[0, 1, "act"]),
    word("act", "67억 달러", 640, 640, size=96, color=GOLDT, out="game", odur=0.5),
    dicon("game", "oa_gpu", 300, 690, s=0.5, draw=0.8, color="#cfc6b2"),
    label("game", "게임 매출 · 직전 석 달보다", 700, 610, size=40, color=CAPT),
    word("p44", "−44%", 700, 730, size=104, color=REDT),
    label("inv", "팔리지 않은 재고", 1450, 300, size=50, color=LIGHT, dt=0.3),
    X("nxnvc_boxes", "inv", x=1450, y=850, w=680, h=290, pile=0.5, n=24, rate=0.1),
    src(0, "엔비디아 8-K 잠정 실적 (2022.8.8)"),
], {"cue": {"out": "전망한", "act": "67억", "game": "게임", "p44": "44%", "inv": "팔리지"}}, bg="chalk", trans="dissolve")

# 102 — (어두운 판) 같은 채굴 선반 — '버렸고'에서 불이 한꺼번에 꺼지고, '사라졌습니다'에서 흐려지며 사라짐
put(102, [
    X("nxnvc_rig", 0, x=700, y=740, n=6, tiers=2, done=True, solve=-6, off="quit", fade="gone", pile=[560, 0]),
    word("date", "2022.9.15", 1500, 220, size=90, color=GOLDT),
    label("eth", "이더리움", 1500, 330, size=50, color=LIGHT),
    label("merge", "‘머지’ — 채굴 방식을 버림", 1500, 400, size=46, color=LIGHT),
    label("merge", "“The Merge was executed on September 15, 2022.", 1440, 480, size=26, color=GRAYT, dt=0.6),
    label("merge", "... officially deprecating proof-of-work”", 1440, 518, size=26, color=GRAYT, dt=0.7),
    label("gone", "GPU 채굴 수요가 사라짐", 1500, 640, size=48, color=REDT),
    src(0, "ethereum.org (The Merge)"),
], {"cue": {"date": "2022년", "eth": "이더리움이", "merge": "머지라는", "quit": "버렸고", "gone": "사라졌습니다"}, "hook_cue": "quit"}, trans="dissolve")

# 103 — 실제 주가 골짜기(2021.3~2023.1, 주마다): 선이 그려지고 아래가 어두운 땅 → '66%'에서 붉은 낙폭 → '바닥의'에서 카메라가 바닥으로 내려가 몸값
put(103, [
    I("shade", 0, side="top", a=0.5, span=0.35),
    X("nxnvc_line", 0, x=960, y=420, **VAL, dur=2.8, fill=True,
      marks=[[39, "2021.11 고점", "peak", LIGHT, -60, 36], [84, "2022.10.14 바닥", "bot", GOLDT, 70, 38]]),
    dpath("p66", [[[PEAK[0], PEAK[1]], [BOT[0] + 70, PEAK[1]]], [[BOT[0] + 70, PEAK[1]], [BOT[0] + 70, BOT[1]]]], draw=0.8, width=4, color=REDT),
    fx0(label("cold", "그래도 시장의 눈은 차가웠다", 480, 730, size=46, color=CAPT)),
    fx0(word("p66", "−66%", 1730, 400, size=104, color=REDT)),
    fx0(src(0, NASDAQ)),
], {"cue": {"cold": "차가웠습니다.", "peak": "고점에서", "bot": "바닥까지", "p66": "66%"}, "hook_cue": "p66"},
    trans="dissolve")

# 104 — (같은 골짜기, 어둡게) '다른'에서 땅 아래로 금빛 흐름이 지나감 → '얀'에서 르쿤 사진 메달
put(104, [
    space(0, seed=104, drift=2, a=0.45, n=220),
    I("nx_ground", 0, x=0, y=0, hy=520, vx=960, speed=0.05, a=0.4, depth=0, **{"in": "none"}),
    flow(0.2, 60, 800, 1860, 740, n=150, speed=0.3, bend=-0.06, w=24),
    label(0.3, "무너지는 사이에도", 420, 120, size=44, color=CAPT),
    word("grow", "다른 흐름", 420, 220, size=80, color=GOLDT),
    face("lecun", "lecun", 1600, 190, r=110, zoom=4.2, fx=0.169, fy=0.388),
    label("lecun", "얀 르쿤", 1600, 350, size=48, color=LIGHT, plate="rgba(6,7,10,0.82)"),
    label("fb", "2016년 페이스북 AI 연구 책임", 1560, 412, size=36, color=CAPT, dt=0.2, plate="rgba(6,7,10,0.82)"),
    label("fb", "(사진은 2026년)", 1600, 462, size=30, color=GRAYT, dt=0.4, plate="rgba(6,7,10,0.82)"),
    src("lecun", "Photo: © European Union, 2026 — Nicolas Kovarik, CC BY 4.0"),
], {"cue": {"other": "다른", "grow": "자라고", "lecun": "얀", "fb": "페이스북의"}}, trans="dissolve")

# 105 — (청사진) GPU 두 개: '빠른'에서 칩이 커지며 빛남 · '메모리'에서 메모리 탑 · 'GPU끼리'에서 점선 연결 → '훨씬'에서 굵은 금빛 다발
put(105, [
    X("nxnvc_link", 0.2, x=960, y=450, d=860, gpu="gpu", mem="mem", link="link", fast="fast"),
    label("big", "신경망이 커질수록", 960, 110, size=48, color=LIGHT),
    label("gpu", "더 빠른 GPU", 530, 680, size=44, color=LIGHT),
    label("mem", "큰 메모리", 1390, 680, size=44, color="#9fc0d4"),
    word("fast", "훨씬 빠른 통신", 960, 800, size=76, color=GOLDT),
    label("link", "“much faster GPU-to-GPU communication”", 960, 200, size=34, color=GRAYT),
    src(0, "얀 르쿤 · DGX-1 발표 (2016.4.5)"),
], {"cue": {"big": "커질수록", "gpu": "빠른", "mem": "메모리,", "link": "gpu끼리", "fast": "훨씬"}}, bg="blueprint", trans="dissolve")

# 106 — 멜라녹스 공동 보도자료(2019.3.11, 8-K) 인화 + 지중해 동쪽 분필 지도의 금빛 핀 → '69억' → '2020년'에 완료
_MEB, _, _MEP = _region(27.0, 41.0, 28.5, 37.5, 1420, 380, 470, step=1)
_YOK = _MEP(35.11, 32.66)                                                 # 요크넘 (보도자료 날짜 줄의 도시)
MLNX = dict(kind="web", site="EXHIBIT 99.1 · FORM 8-K", title=["NVIDIA to Acquire Mellanox", "for $6.9 Billion"], ts=40,
            date="SANTA CLARA, Calif., and YOKNEAM, Israel — March 11, 2019",
            body=["NVIDIA will acquire all of the issued and", "outstanding common shares of Mellanox for",
                  "$125 per share in cash, representing a total", "enterprise value of approximately $6.9 billion."], bs=24, bars=6)
put(106, [
    paper(0, 560, 440, 780, 800, **MLNX, hl=[["t1", "usd", "gold", "$6.9 Billion"], ["d", "isr", "gold", "YOKNEAM, Israel"], ["b3", "usd", "gold", "approximately $6.9 billion."]]),
    dpath(0.3, _MEB, draw=2.4, width=2, color="#8e8a82"),
    I("text", "mlnx", s="●", x=_YOK[0], y=_YOK[1] + 12, size=34, font="sans", color=GOLDT),
    label("mlnx", "멜라녹스 · 이스라엘", _YOK[0] - 10, _YOK[1] - 50, size=44, color=GOLDT),
    label("isr", "데이터센터 네트워크 회사", 1420, 110, size=40, color=CAPT),
    num("usd", 69, 1420, 720, size=110, color=GOLDT, v0=0, roll=0.9, pre="약 ", suf="억 달러"),
    label("done", "2020.4.27 인수 완료", 1420, 805, size=44, color=LIGHT),
    src(0, "엔비디아 · 멜라녹스 공동 보도자료 (8-K, 2019.3.11) · 지도: Natural Earth"),
], {"cue": {"buy": "샀습니다", "isr": "이스라엘의", "mlnx": "멜라녹스를", "usd": "69억", "done": "2020년"}, "hook_cue": "mlnx"}, trans="dissolve")

# 107 — (우주) 흩어진 GPU 점 수천 개가 '한'에서 빛나는 선으로 이어지고 '고속'에서 한 몸처럼 맥박 → '데이터센터'에서 막대 경주: 데이터센터가 게임을 넘어섬
put(107, [
    space(0, seed=107, drift=3, a=0.6),
    X("nxnvc_mesh", 0, x=960, y=400, w=1560, h=560, n=1000, link="one", beat="link", dim="dc"),
    word("k", "GPU 수천 개", 960, 760, size=72, color=LIGHT, out="dc"),
    label("link", "한 몸처럼 묶는 고속 연결망", 960, 850, size=40, color=GOLDT, out="dc"),
    label("then", "2020.5~7 · 석 달 매출", 960, 130, size=44, color=CAPT),
    X("nxnvc_race", "dc", x=620, y=380, max=20, w=780, rh=170, bh=86,
      rows=[["데이터센터", 17.5, "gold", [["dc", 15.6], ["pass", 17.5]], "17.5억 달러"], ["게임", 16.5, "gray", [["game", 16.5]], "16.5억 달러"]]),
    word("pass", "데이터센터 > 게임", 960, 780, size=76, color=GOLDT),
    src("dc", "엔비디아 8-K 실적 (2020.8.19) · 멜라녹스 포함, 이 분기에 넘어섬"),
], {"cue": {"k": "수천", "one": "한", "link": "고속", "then": "그러자", "dc": "데이터센터", "game": "게임", "pass": "넘어섰습니다"}}, trans="dissolve")

# 108 — (청사진) 칩 다이: '텐서코어를'에서 금빛 곱셈 칸이 켜짐 → '스위치인'에서 카메라가 한 칸으로 다가가 켜고 끄는 스위치 → '800억'에서 물러남
_SW = (135, 144)                                                          # 다이 오른쪽 아래 한 묶음 (카메라가 이리로 다가감)
put(108, [
    X("nxnvc_die", 0, x=900, y=440, dsz=720, tc="tc", sw="sw", sx=_SW[0], sy=_SW[1], ss=36),
    fx0(label("work", "AI만을 위한 일꾼", 960, 70, size=44, color=CAPT, out="y22")),
    fx0(word("tc", "텐서코어", 1580, 340, size=74, color=GOLDT, out="y22")),
    fx0(label("tc", "AI의 곱셈 전문 · 2017", 1580, 440, size=40, color=LIGHT, out="y22")),
    fx0(label("sw", "트랜지스터 = 켜고 끄는 아주 작은 스위치", 960, 800, size=44, color=LIGHT, out="n800", plate="rgba(6,7,10,0.85)")),
    fx0(word("n800", "800억 개", 1580, 340, size=90, color=GOLDT)),
    fx0(label("h100", "H100 · 2022.3.22 발표", 1580, 450, size=42, color=LIGHT)),
], {"cue": {"work": "일꾼을", "tc": "텐서코어를", "y22": "2022년", "sw": "스위치인", "n800": "800억", "h100": "h100을"},
    "cam": [("sw", 900 + _SW[0], 440 + _SW[1], 3.4, 1.4), ("n800", 960, 440, 1.0, 1.2)]}, bg="blueprint", trans="dissolve")

# 109 — 골짜기 바닥(103 과 같은 선, 어둡게)에 칩 하나 · 위쪽 어둠에 세 줄이 차례로 → '무엇이'에서 물음표 별자리 (Q7)
put(109, [
    X("nxnvc_line", 0, x=960, y=420, **VAL, done=True, fill=True, dim=0.2),
    I("shade", 0, side="top", a=0.6, span=0.4),
    dicon("bot", "oa_chip", BOT[0], BOT[1] - 50, s=0.45, draw=0.8, color=GOLDT),
    orb("bot", BOT[0], BOT[1] - 50, r=40),
    const("what", 1220, 290, qmark(1.5), draw=1.6),
    word("what", "무엇이 판도를 뒤집었을까", 960, 805, size=64, color=GOLDT),
], {"cue": {"bot": "바닥에서", "what": "무엇이"}}, trans="dissolve")
