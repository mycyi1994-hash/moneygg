"""엔비디아 편 화면 담당 b — 3장 '점 수백만 개' · 4장 '가장 나빴던 해' (k 42~76, 33비트, 모두 새로 그림, 2026-11-11).
안내 = scratchpad/nvidia/brief_vis.md · 담당 목록 = scratchpad/nvidia/vis_b.md. 조각 = web/scenes/paper_noir_nvb.js (nxnvb_…), 자료 = _nv_assets_b.py.

한 흐름 (바탕을 돌림: 우주 → 검정 → 칠판(한 장면 5비트) → 청사진 → 검정·실사 → 문서 → 칠판 → 실사 → …)
  42  3장 표지 + 모나리자(퍼블릭 도메인) → 카메라가 얼굴로 다가가 점으로 쪼개짐 → 물러나며 점이 수백만 개로 잘게
  43  빈 점 격자에 한 점씩 색이 들어가고 그 점의 'R G B' 계산 쪽지 → 같은 그림이 그림책처럼 여러 장 넘어감
  44~48 (한 장면) 왼쪽 화가 한 명이 한 점씩(그룹 내내 계속 칠함) | 오른쪽 작은 사람 600명이 '한꺼번에'에 달려들어 한순간에 완성
        → CPU 칩(큰 일꾼 넷) → GPU 칩(작은 코어 320) + 엔비디아 설명 문장 → 한 귀퉁이 확대: '기다림' 화살표가 끊기고 칸마다 동시에
        → '병렬' + 진행 막대 (왼쪽 막대 = 왼쪽 그림의 실제 진행도)
  49~50 (청사진, 한 장면) NVISION 08 · 두 사람 이름 → 대포 하나가 한 발씩 / 포신 격자가 한꺼번에 → 모나리자 '80밀리초'
  51  금빛 액자 속 붓 수백 개가 벽에 튕기다 빗장이 걸림
  52  Blue Marble(NASA) 위 위도·경도 격자 · 분자 둘레 3D 격자 → 칸마다 같은 식 f(x)
  53  CUDA · 2006.11 → 액자 문이 열리고 붓이 밖으로 + 2026 10-K 원문 '…we opened the parallel processing capabilities of our GPU'
  54  (청사진) 개발자 책상에서 쪽지(점·구름·분자)가 GPU 코어 격자로 날아가고 '같은'에 모든 코어가 금빛
  55  (칠판) 그래픽카드 상자 줄에 CUDA 도장 → 자기 방 책상의 PC 화면에 CUDA 코드
  56  젠슨 사진(CC BY) + 인용 'an expensive, long-term investment…' + 달력이 한 장씩 뜯겨 나감
  57  (칠판) 일리노이대 강의실 · 커크 · 원메이 후 → '세계 첫 CUDA 우수 센터' · 한 해 100만 달러+
  58  닫힌 문 복도를 GPU 를 들고 두드리며 지나감 + 'nobody wanted GPUs'
  59  2009 회계연도 10-K 원문: 2만5천 · 100곳 · 셰브론 · 제너럴 밀스 형광펜 → 시리얼 그릇
  61  타이탄 실사(ORNL, CC BY) 'TOP500 1위 · 2012.11' → 500칸 중 78%+ 금빛
  62  타이탄 실사 + 가장 작은 입자 셋 + 'I can now do my life’s work, in my lifetime'
  63  (칠판) 텅 빈 계산대에 감사 편지, 금전등록기 0 → 금빛 물음표 (Q4)
  64  4장 표지 → 먹구름 둘(노트북 칩 · 금융 위기)이 다가오고 CUDA 쪽지는 비켜남
  65  8-K(2008.7.2) 한 쪽: 머리 → Item 8.01 'weak die/packaging material set' + 노트북 칩에 금
  66~67 (한 장면) 8-K '$150 million to $200 million charge' → 나스닥 종가 하루 막대 −30.7% → 2007~2009 로 물러나며 낭떠러지 −85% · 바닥 약 32억 달러
  68  (칠판) 사람 아이콘 일부가 흐려짐(약 360명 · 6.5%) · 봉투에 0 + 8-K(2008.9.18) 원문
  69~70 (청사진, 한 장면) 매출 막대 41억 → 34억(−16%) · 순손실 → 연구개발비 막대 6.92억 → 8.56억(+24%)
  71  실적 발표문(2009.2.10) 원문: 'one of our best years of innovation' · 'CUDA and Tesla'
  72  (칠판) 눈 오는 밤, 불을 켜 둔 빈 가게 — 문 앞은 비어 있음
  73  (청사진) 매출 선은 33억~50억 띠 안에서 평평 · 연구개발비 선은 13억+ 로 오름 (SEC XBRL)
  74  휴대폰(테그라) → 되돌아 나오는 화살표 → 해마다 상자가 솟았다 밀려남 → 빈 땅 간판 '0달러 시장' → 로봇 팔
  76  평평한 매출 선이 어둠 속으로 이어지고 끝에 작은 깃발 · 물음표 (Q5)

★ 핵심 예시 조각 (8장·10장에서 다시 부름): nxnvb_canvas — 머리말은 paper_noir_nvb.js. 이 파일의 canvas() 도우미를 import 해 써도 됨.
"""
import re

from ._kit import I
from ._oa import V, num
from ._oa_nx import cine, const, dicon, dpath, qmark, space
from ._oa_vis_mj import label, src, word

LIGHT, GOLDT, REDT, GRAYT = "#f3efe6", "#e8c75a", "#d0655b", "#a7a296"
PL = "rgba(6,7,10,0.78)"                                    # 실사 위 글 받침
ORNL = "Photo: Oak Ridge National Laboratory (Titan, 2012), CC BY 2.0"
MONA = "그림: 레오나르도 다빈치 〈모나리자〉 (퍼블릭 도메인) · 재연 그림"
SEC = "미국 증권거래위원회 EDGAR 공개 기록"

VIS = {}
_NOT_CUE = {"gold", "red", "ivory", "dot", "cloud", "mol", "blank", "end"}
_SKIP_KEYS = {"type", "img", "id", "ref", "crew", "align", "font", "color", "s", "name", "board", "la", "lb", "en", "ko", "src", "code",
              "words", "rl", "dl", "lab", "xl", "grade", "plate", "fill", "in", "outIn", "side", "fly", "suf", "pre"}


def _cues_in(node, key=None):
    """조각 안의 cue 이름 후보 (영문 소문자 낱말) — 엔진은 t·out 만 검사하므로 맞춤 조각의 시각 인자도 여기서 검사."""
    if isinstance(node, dict):
        for k, v in node.items():
            if k not in _SKIP_KEYS:
                yield from _cues_in(v, k)
    elif isinstance(node, (list, tuple)):
        for v in node:
            yield from _cues_in(v, key)
    elif isinstance(node, str) and re.fullmatch(r"[a-z][a-z0-9_]*", node) and node not in _NOT_CUE:
        yield node


def put(k, items, kw=None, **vk):
    kw = kw or {}
    cues = set((kw.get("cue") or {}).keys())
    for it in items:
        if str(it.get("type", "")).startswith("nxnvb_") or it.get("type") in ("nx_cine", "text", "num", "shade"):
            for c in _cues_in({kk: vv for kk, vv in it.items() if kk not in ("t", "out")}):
                assert c in cues, f"k{k}: 조각 {it.get('type')} 의 cue '{c}' 가 cue={{…}} 에 없음"
    VIS[k] = {"vis": V(items, **vk), "kw": kw}


def X(typ, t, **kw):
    """이 구간 전용 조각 (web/scenes/paper_noir_nvb.js) — 스스로 움직임."""
    return I(typ, t, **{"in": "none", **kw})


def canvas(t, x, y, **kw):
    """★ 모나리자 점 그림 (핵심 예시). 매개변수는 paper_noir_nvb.js 의 nxnvb_canvas 머리말.
    예) canvas(0, 960, 330, cw=300, ch=447, cols=20, rows=30, empty=True, one="a", rate=7, all="b", crew="many", crewAt="a")"""
    return X("nxnvb_canvas", t, x=x, y=y, **kw)


def keep(item, dur=0.05):
    """같은 그룹의 다음 비트가 똑같은 조각을 이어받을 때: 비트 끝에서 바로 사라짐 (겹쳐 그려지지 않게)."""
    return {**item, "out": "end", "odt": 0.32, "odur": dur}


# 나스닥 공식 일별 종가 (분할 반영, ×100 — 비율만 씀) 2007.1~2009.6, 2008.5.15~8.15 는 매일 · 나머지는 이틀에 하루 + 고점·바닥·7.2·7.3
PX = [[2007.0055, 60.133], [2007.011, 56.1], [2007.0219, 55.417], [2007.0274, 57.933], [2007.0411, 58.817], [2007.0466, 52.817], [2007.0575, 53.133], [2007.063, 54.8], [2007.0685, 52.45], [2007.0795, 51.267], [2007.0849, 51.733], [2007.0959, 53.95], [2007.1014, 58.05], [2007.1068, 54.417], [2007.1178, 56.667], [2007.1233, 56.25], [2007.137, 55.017], [2007.1425, 54.55], [2007.1534, 53.583], [2007.1589, 51.667], [2007.1644, 49.617], [2007.1753, 50.767], [2007.1808, 51.367], [2007.1918, 50.55], [2007.1973, 48.183], [2007.2027, 47.25], [2007.2137, 47.25], [2007.2192, 51.05], [2007.2301, 50.583], [2007.2356, 48.683], [2007.2411, 47.967], [2007.2521, 47.733], [2007.2575, 51.5], [2007.2712, 50.05], [2007.2767, 50.55], [2007.2877, 50.7], [2007.2932, 51.817], [2007.2986, 53.15], [2007.3096, 54.25], [2007.3151, 55.867], [2007.326, 54.817], [2007.3315, 54.75], [2007.337, 56.183], [2007.3479, 55.483], [2007.3534, 54.7], [2007.3644, 57.983], [2007.3699, 58.2], [2007.3753, 58.367], [2007.3863, 58.867], [2007.3918, 55.233], [2007.4055, 56.7], [2007.411, 57.732], [2007.4219, 58.45], [2007.4274, 60.633], [2007.4329, 60.917], [2007.4438, 60.5], [2007.4493, 63.05], [2007.4603, 65.95], [2007.4658, 66.433], [2007.4712, 72.7], [2007.4822, 67.5], [2007.4877, 69.983], [2007.4986, 71.717], [2007.5068, 72.6], [2007.5178, 75.067], [2007.5233, 75.467], [2007.5288, 76.45], [2007.5397, 77.506], [2007.5452, 76.0], [2007.5562, 75.917], [2007.5616, 73.567], [2007.5671, 73.75], [2007.5781, 76.267], [2007.5836, 75.367], [2007.5945, 71.5], [2007.6, 75.983], [2007.6055, 73.317], [2007.6164, 75.333], [2007.6219, 70.95], [2007.6329, 74.833], [2007.6384, 80.683], [2007.6438, 80.417], [2007.6548, 77.217], [2007.6603, 81.133], [2007.674, 87.9], [2007.6795, 87.617], [2007.6904, 84.65], [2007.6959, 83.05], [2007.7014, 80.625], [2007.7123, 87.5], [2007.7178, 85.4], [2007.7288, 88.425], [2007.7342, 91.675], [2007.7397, 90.6], [2007.7507, 93.519], [2007.7562, 89.95], [2007.7671, 93.825], [2007.7726, 92.275], [2007.7781, 90.325], [2007.789, 91.8], [2007.7918, 98.85], [2007.7945, 98.775], [2007.8055, 97.9], [2007.811, 95.05], [2007.8164, 86.0], [2007.8274, 87.05], [2007.8329, 88.45], [2007.8438, 91.85], [2007.8493, 90.25], [2007.8548, 83.4], [2007.8658, 81.7], [2007.8712, 79.35], [2007.8822, 75.65], [2007.8877, 74.275], [2007.9014, 73.8], [2007.9068, 82.125], [2007.9123, 78.85], [2007.9233, 79.925], [2007.9288, 85.775], [2007.9397, 85.625], [2007.9452, 88.675], [2007.9507, 87.675], [2007.9616, 85.325], [2007.9671, 87.925], [2007.9781, 89.45], [2007.9863, 87.85], [2007.9973, 85.05], [2008.0055, 81.875], [2008.0164, 67.25], [2008.0219, 72.225], [2008.0273, 67.625], [2008.0383, 66.825], [2008.0437, 58.25], [2008.0574, 59.2], [2008.0628, 64.675], [2008.0738, 61.625], [2008.0792, 62.975], [2008.0847, 67.15], [2008.0956, 60.975], [2008.1011, 61.375], [2008.112, 62.675], [2008.1175, 67.55], [2008.123, 55.675], [2008.1366, 54.45], [2008.1421, 55.8], [2008.153, 56.25], [2008.1585, 54.975], [2008.1694, 52.85], [2008.1749, 52.925], [2008.1803, 48.875], [2008.1913, 47.6], [2008.1967, 49.25], [2008.2077, 44.65], [2008.2131, 44.15], [2008.2268, 50.075], [2008.2322, 49.175], [2008.2377, 49.2], [2008.2486, 52.5], [2008.2541, 49.95], [2008.265, 48.075], [2008.2705, 48.75], [2008.276, 46.325], [2008.2869, 45.3], [2008.2923, 46.45], [2008.3033, 49.675], [2008.3087, 51.1], [2008.3142, 50.375], [2008.3251, 50.5], [2008.3306, 53.75], [2008.3415, 54.9], [2008.347, 55.025], [2008.3525, 56.325], [2008.3634, 53.6], [2008.3689, 59.45], [2008.3716, 61.025], [2008.3798, 59.75], [2008.3825, 58.2], [2008.3852, 57.725], [2008.388, 59.125], [2008.3907, 57.775], [2008.4016, 58.4], [2008.4044, 58.95], [2008.4071, 58.8], [2008.4098, 61.75], [2008.418, 62.0], [2008.4208, 59.9], [2008.4235, 60.6], [2008.4262, 62.125], [2008.429, 60.15], [2008.4372, 59.225], [2008.4399, 55.725], [2008.4426, 53.125], [2008.4454, 53.45], [2008.4481, 53.275], [2008.4563, 52.55], [2008.459, 51.275], [2008.4617, 49.775], [2008.4645, 49.65], [2008.4672, 49.4], [2008.4754, 48.375], [2008.4781, 49.975], [2008.4809, 50.25], [2008.4836, 47.675], [2008.4863, 48.2], [2008.4945, 46.8], [2008.4973, 46.875], [2008.5, 45.075], [2008.5027, 31.225], [2008.5137, 30.25], [2008.5164, 30.075], [2008.5191, 29.55], [2008.5219, 29.475], [2008.5246, 29.175], [2008.5328, 27.85], [2008.5355, 28.15], [2008.5383, 28.3], [2008.541, 28.4], [2008.5437, 28.9], [2008.5519, 29.075], [2008.5546, 28.45], [2008.5574, 29.3], [2008.5601, 27.575], [2008.5628, 28.9], [2008.571, 28.825], [2008.5738, 29.125], [2008.5765, 28.7], [2008.5792, 28.6], [2008.582, 27.1], [2008.5902, 26.45], [2008.5929, 27.975], [2008.5956, 28.725], [2008.5984, 28.275], [2008.6011, 27.5], [2008.6093, 28.075], [2008.612, 27.675], [2008.6148, 30.65], [2008.6175, 32.5], [2008.6202, 32.4], [2008.6311, 33.55], [2008.6366, 34.05], [2008.6475, 33.525], [2008.653, 32.975], [2008.6585, 31.6], [2008.6721, 29.15], [2008.6776, 29.175], [2008.6885, 27.025], [2008.694, 25.75], [2008.7049, 23.25], [2008.7104, 25.0], [2008.7158, 28.525], [2008.7268, 27.125], [2008.7322, 28.675], [2008.7432, 25.25], [2008.7486, 26.025], [2008.7541, 22.575], [2008.765, 18.1], [2008.7705, 17.3], [2008.7814, 20.125], [2008.7869, 17.55], [2008.7923, 19.125], [2008.8033, 18.0], [2008.8087, 16.35], [2008.8197, 17.425], [2008.8251, 20.7], [2008.8306, 21.9], [2008.8415, 22.45], [2008.847, 19.05], [2008.8579, 20.4], [2008.8634, 18.35], [2008.8689, 17.925], [2008.8798, 16.975], [2008.8852, 14.75], [2008.8962, 17.0], [2008.9016, 19.025], [2008.9153, 17.075], [2008.9208, 18.95], [2008.9262, 18.4], [2008.9372, 19.525], [2008.9426, 20.475], [2008.9536, 20.8], [2008.959, 23.3], [2008.9645, 21.3], [2008.9754, 19.775], [2008.9836, 18.775], [2008.9945, 20.05], [2009.0027, 21.775], [2009.0137, 22.93], [2009.0192, 21.0], [2009.0301, 19.025], [2009.0356, 18.275], [2009.0411, 19.975], [2009.0548, 18.9], [2009.0603, 19.275], [2009.0712, 21.1], [2009.0767, 20.7], [2009.0877, 20.95], [2009.0932, 21.8], [2009.0986, 24.675], [2009.1096, 23.3], [2009.1151, 20.8], [2009.1288, 19.575], [2009.1342, 18.55], [2009.1452, 18.15], [2009.1507, 20.0], [2009.1562, 20.7], [2009.1671, 19.7], [2009.1726, 20.65], [2009.1836, 20.75], [2009.189, 23.25], [2009.1945, 24.5], [2009.2055, 24.725], [2009.211, 25.2], [2009.2219, 25.55], [2009.2274, 24.85], [2009.2329, 26.15], [2009.2438, 24.65], [2009.2493, 26.45], [2009.2603, 28.375], [2009.2658, 28.525], [2009.2795, 29.125], [2009.2849, 28.475], [2009.2904, 29.4], [2009.3014, 27.55], [2009.3068, 27.925], [2009.3178, 27.55], [2009.3233, 27.2], [2009.3288, 29.175], [2009.3397, 29.5], [2009.3452, 26.825], [2009.3562, 23.575], [2009.3616, 21.0], [2009.3671, 21.85], [2009.3781, 23.625], [2009.3836, 24.175], [2009.3973, 25.875], [2009.4027, 26.275], [2009.4137, 27.35], [2009.4192, 26.275], [2009.4247, 27.075], [2009.4356, 28.4], [2009.4411, 28.925], [2009.4521, 28.3], [2009.4575, 28.2], [2009.463, 27.95], [2009.474, 26.25], [2009.4795, 28.55], [2009.4904, 28.925]]

# ===================================================================== 3장 · 점 수백만 개
# 42 — 장 표지 + 모나리자 → 얼굴로 다가가 점으로 쪼개짐 → 물러나며 점이 잘게 (수백만 개)
put(42, [
    space(0, seed=42, drift=3, a=0.75, n=320),
    label(0.1, "3장", 520, 330, size=64, color=GRAYT, depth=0, out="small", odur=0.5),
    word(0.3, "점 수백만 개", 520, 460, size=112, color="#ffffff", depth=0, out="small", odur=0.5),
    canvas(0.0, 1240, 420, cw=470, ch=700, cols=40, rows=60, photo=True, split="dots", fine="mil", fin=1.0, plate=False),
    label("dots", "작은 점", 1700, 160, size=50, color=GOLDT, depth=0, out="now", odur=0.4),
    label("now", "화면 한 장의 점", 520, 330, size=50, color=LIGHT, depth=0),
    word("mil", "수백만 개", 520, 470, size=118, color=GOLDT, depth=0),
    src(0, MONA),
], {"cue": {"small": "작은", "dots": "점들이", "now": "요즘", "mil": "수백만"},
    "cam": [("small", 1222, 255, 2.4, 1.3), ("now", 960, 440, 1.0, 1.4)]}, trans="black")

# 43 — 빈 점 격자에 한 점씩 색이 들어가고 그 점의 R G B 계산 → 같은 그림이 여러 장 넘어감
put(43, [
    canvas(0, 640, 400, cw=400, ch=596, cols=20, rows=30, empty=True, one=0.3, rate=9, rgb=True, stop="game", pages="game", np=6, fin=0.6),
    label(0.4, "점 하나마다", 1380, 170, size=50, color=LIGHT),
    word("color", "무슨 색?", 1380, 290, size=96, color=GOLDT, out="game", odur=0.4),
    label("calc", "= 계산 한 번", 1380, 400, size=50, color=LIGHT, out="game", odur=0.4),
    word("game", "1초에 수십 장", 1380, 330, size=86, color=GOLDT),
    label("game", "게임 화면은 쉬지 않고 새로 그림", 1380, 450, size=42, color=GRAYT),
], {"cue": {"color": "색을", "calc": "계산해야", "game": "게임은"}}, trans="dissolve")

# 44~48 — 한 장면(칠판): 왼쪽 화가 한 명(한 점씩, 그룹 내내 계속) | 오른쪽 작은 사람 600명(한꺼번에)
_L, _R = (560, 290), (1240, 290)
_CV = dict(cw=300, ch=447, cols=20, rows=30, empty=True)
put(44, [
    label(0.1, "두 가지", 900, 60, size=56, color=LIGHT, out="painter", odur=0.4),
    canvas(0.1, *_L, **_CV, crew="one", crewAt="painter", one="one", rate=6, id="cpuL", fdx=110, fh=250, fin=0.6),
    canvas(0.4, *_R, **_CV, crew="many", crewAt="brush", all="all", alld=0.7, id="gpuR", box=[175, -220, 455, 224], fin=0.6),
    {**label("painter", "솜씨 좋은 화가 한 명", 560, -10, size=48, color=LIGHT), "out": "end", "odt": 0.32},
    label("one", "하나씩 차례로", 560, 590, size=46, color=GRAYT),
    {**label("brush", "붓을 든 수백 명", 1300, -10, size=48, color=GOLDT), "out": "end", "odt": 0.32},
    label("all", "한꺼번에", 1240, 590, size=52, color=GOLDT),
], {"cue": {"painter": "화가", "one": "하나씩", "brush": "붓을", "all": "한꺼번에"}}, bg="chalk", group="paint", trans="dissolve")

put(45, [
    I("shade", "cpu", side="right", a=0.55, span=0.5, out="end", odt=0.32, odur=0.4),
    word("cpu", "CPU", 560, 44, size=88, color=GOLDT),
    X("nxnvb_chip", "core", x=600, y=725, w=440, h=150, cols=4, rows=1, big=True, draw="core", lit="core", busy="smart"),
    label("core", "코어 = 계산하는 일꾼", 600, 845, size=40, color=LIGHT),
    label("few", "코어 몇 개뿐", 1060, 690, size=44, color=GRAYT, out="end", odt=0.32, odur=0.4),
    label("smart", "하나하나 아주 영리함", 1060, 760, size=42, color=GOLDT, out="end", odt=0.32, odur=0.4),
], {"cue": {"cpu": "CPU입니다", "core": "코어는", "few": "몇", "smart": "영리해"}}, bg="chalk", group="paint")

put(46, [
    I("shade", "gpu", side="left", a=0.5, span=0.42, out="end", odt=0.32, odur=0.4),
    word("gpu", "GPU", 1240, 44, size=88, color=GOLDT),
    X("nxnvb_chip", "cores", x=1330, y=725, w=600, h=150, cols=40, rows=8, draw="gpu", lit="cores", busy="sim", margin=12),
    {**X("nxnvb_quote", "nv", x=900, y=290, en=["“a GPU is composed of", "hundreds of cores", "that can handle", "thousands of threads", "simultaneously.”"],
         ko=[], src="엔비디아 · 2009", w=300, ens=28, tin="nv", cps=40, ko_at="nv"), "out": "end", "odt": 0.32, "odur": 0.3},
    label("sim", "수천 가지 일을 동시에", 1330, 845, size=40, color=GOLDT),
], {"cue": {"gpu": "GPU입니다", "nv": "엔비디아의", "cores": "코어로", "sim": "동시에"}}, bg="chalk", group="paint")

put(47, [
    X("nxnvb_plate", 0, x=960, y=760, w=2100, h=330, a=0.96, fin=0.6, out="end", odt=0.32, odur=0.6),
    X("nxnvb_plate", 0, x=560, y=290, w=420, h=560, a=0.75, fin=0.6, out="end", odt=0.32, odur=0.6),
    X("nxnvb_patch", 0.2, x=1240, y=290, cols=6, rows=4, cell=92, src=[7, 6], chain="next", cut="wait", go="so", fin=0.6, out="end", odt=0.32, odur=0.3),
    label("dot", "점 하나의 색", 640, 200, size=48, color=LIGHT, out="end", odt=0.32),
    label("next", "옆 점을 기다리면?", 640, 300, size=44, color=REDT, out="wait", odur=0.3),
    label("wait", "기다리지 않아도 됨", 640, 300, size=46, color=LIGHT, out="so", odur=0.3),
    label("so", "칸마다 따로", 640, 300, size=50, color=GOLDT, out="end", odt=0.32),
    label("so", "동시에", 640, 390, size=64, color=GOLDT, dt=0.3, out="end", odt=0.32),
], {"cue": {"dot": "점", "next": "옆", "wait": "기다리지", "so": "그래서"}}, bg="chalk", group="paint")

put(48, [
    X("nxnvb_plate", 0, x=960, y=760, w=2100, h=330, a=0.97, fin=0.8),
    word("par", "병렬", 900, 250, size=130, color=GOLDT),
    label("par", "계산", 900, 370, size=56, color=LIGHT),
    X("nxnvb_race", "par", x=930, y=725, w=640, gap=110, ref="cpuL", go="all", la="한 명", lb="수백 명", fin=0.5),
    label("fast", "아무리 빨라도", 900, 470, size=40, color=GRAYT),
], {"cue": {"all": "한꺼번에", "par": "병렬", "fast": "빨라도"},
    "cam": [(0.0, 960, 440, 1.0, 1.2)]}, bg="chalk", group="paint")

# 49~50 — (청사진) NVISION 08 · 두 사람 → 대포 하나 vs 포신 격자 (재연 그림, 원본 영상은 쓰지 않음)
_GUN = dict(cw=280, ch=418, cols=20, rows=30, empty=True)
put(49, [
    label(0.2, "NVISION 08 · 2008.8 · 산호세", 900, -10, size=46, color=GRAYT),
    label("nv", "엔비디아 행사", 900, 60, size=40, color=LIGHT, out="end", odt=0.32),
    label("mb", "미국 TV 프로그램 '미스버스터즈'", 900, 230, size=46, color=GOLDT, out="gun", odur=0.4),
    word("adam", "애덤 새비지", 900, 360, size=84, color=LIGHT, out="gun", odur=0.4),
    word("jamie", "제이미 하이네먼", 900, 480, size=84, color=LIGHT, out="gun", odur=0.4),
    keep(canvas("gun", 560, 270, **_GUN, crew="gun", gun=[0, 400], fin=0.6)),
    keep(canvas("gun", 1240, 270, **_GUN, crew="guns", gun=[0, 395], gw=280, nb=14, mb=5, fin=0.6)),
    label("gun", "페인트볼 대포 둘 (재연 그림)", 900, 830, size=40, color=GRAYT),
], {"cue": {"nv": "엔비디아의", "mb": "미스버스터즈", "adam": "애덤", "jamie": "제이미", "gun": "페인트볼"}}, bg="blueprint", group="cannon", trans="dissolve")

put(50, [
    canvas(0, 560, 270, **_GUN, crew="gun", gun=[0, 400], one="one", rate=5, fin=0.01, id="gunL"),
    canvas(0, 1240, 270, **_GUN, crew="guns", gun=[0, 395], gw=280, nb=14, mb=5, all="all", alld=0.12, fin=0.01),
    label("one", "한 발씩 · 천천히", 560, 535, size=46, color=LIGHT),
    label("other", "수많은 포신 · 한꺼번에", 1240, 535, size=46, color=GOLDT),
    word("blink", "80밀리초", 900, 250, size=72, color=GOLDT),
    label("blink", "엔비디아 행사 소개", 900, 330, size=34, color=GRAYT),
], {"cue": {"one": "대포는", "other": "다른", "all": "한꺼번에", "blink": "깜빡할", "mona": "모나리자를"}}, bg="blueprint", group="cannon")

# 51 — 금빛 액자 속 붓 수백 개 (그림에만 묶임)
put(51, [
    canvas(0, 960, 330, cw=300, ch=447, cols=20, rows=30, fin=0.8, plate=False, dim=[0.0, 0.45]),
    X("nxnvb_frame", 0.2, x=960, y=330, w=320, h=470, n=320, lock="tied", fin=0.6),
    label("draw", "그림 그리는 일에만", 960, 700, size=56, color=LIGHT),
    label("tied", "묶여 있던 붓", 1500, 330, size=50, color=REDT),
], {"cue": {"draw": "그리는", "tied": "묶여"}}, trans="dissolve")

# 52 — 날씨(Blue Marble) · 분자: 공간을 칸으로 나누고 칸마다 같은 식
put(52, [
    X("nxnvb_globe", 0.1, x=560, y=360, r=300, grid="grid", eq="eq", fin=1.0),
    label("wx", "날씨", 560, 730, size=60, color=LIGHT),
    X("nxnvb_mol", "mol", x=1320, y=360, size=72, draw="mol", grid="grid", eq="eq"),
    label("mol", "분자", 1320, 730, size=60, color=LIGHT),
    word("eq", "칸마다 같은 식", 960, 820, size=60, color=GOLDT),
    label("sci", "과학자들의 계산", 960, -10, size=46, color=GRAYT),
    src(0, "Blue Marble 2012: NASA / NOAA Suomi NPP (미국 정부 저작물)"),
], {"cue": {"sci": "과학자들도", "wx": "날씨를", "mol": "분자의", "grid": "칸으로", "eq": "같은"}}, trans="dissolve")

# 53 — CUDA · 2006.11 → 액자 문이 열리고 붓이 밖으로 + 2026 10-K 원문
put(53, [
    label(0.1, "2006.11", 470, 110, size=60, color=LIGHT),
    word("cuda", "CUDA", 470, 270, size=150, color=GOLDT),
    label("gf", "지포스 8800과 함께", 470, 400, size=46, color=GRAYT),
    X("nxnvb_frame", 0, x=1180, y=300, w=260, h=380, n=240, open="open", to=[1560, 300], spread=520, paint=True, fin=0.8),
    label("open", "계산에도 쓰게", 1560, 560, size=50, color=GOLDT),
    X("nxnvb_doc", "calc", x=960, y=690, w=1560, h=170, img="nvb_10k26", v0=[0.3, 0.262, 1.8], fin=0.6,
      hl=[[0.7321, 0.1994, 0.9146, 0.2467, "open", "gold", 0.7], [0.0854, 0.242, 0.4116, 0.2893, "open", "gold", 1.0]]),
    src("calc", "엔비디아 2026 회계연도 연차보고서(10-K) · " + SEC),
], {"cue": {"gf": "지포스", "cuda": "CUDA를", "calc": "계산에도", "open": "열어"}}, trans="dissolve")

# 54 — (청사진) 개발자 책상 → 쪽지 수천 장이 GPU 코어로
put(54, [
    X("nxnvb_dispatch", 0, x=960, y=380, desk=[-560, 170], grid=[330, -10, 760, 500], cols=24, rows=16, go="dev",
      kinds=[["dev", "blank"], ["dot", "dot"], ["wx", "cloud"], ["mol", "mol"]], all="same", n=170),
    label("dev", "개발자", 400, 790, size=50, color=LIGHT),
    label("cores", "GPU의 수많은 코어", 1290, 60, size=46, color=LIGHT),
    label("dot", "점", 330, 170, size=60, color="#d9906e", out="wx", odur=0.3),
    label("wx", "날씨의 칸", 330, 170, size=60, color="#8fb2d1", out="mol", odur=0.3),
    label("mol", "분자", 330, 170, size=60, color="#b39ad1", out="same", odur=0.3),
    word("same", "같은 모양의 계산", 1290, 760, size=64, color=GOLDT),
], {"cue": {"dev": "개발자가", "cores": "코어에", "dot": "점이든", "wx": "날씨의", "mol": "분자든", "same": "같은"}}, bg="blueprint", trans="dissolve")

# 229 — (어두운 판) 왼쪽 쪽지 한 장 '점 하나를 밝게' → 'CUDA가'에 쪽지에서 금빛 화살 다발이 오른쪽 점 그림으로 퍼지고
#        → '한꺼번에'에 빈 점 격자(모나리자) 전체가 한 번에 칠해져 밝아짐 (3장 예시 이어 가기)
_FAN = [[[700, 400], [1010, 120 + i * 110]] for i in range(6)]
put(229, [
    space(0, seed=229, drift=2, a=0.45, n=200),
    dpath(0.2, [[[250, 300], [650, 300], [650, 500], [250, 500], [250, 300]]], draw=0.8, width=4, color="#efe8d8"),
    label(0.5, "‘점 하나를 밝게’", 450, 380, size=56, color=GOLDT),
    label(0.7, "짧은 명령 하나", 450, 450, size=40, color=LIGHT),
    label("photo", "사진을 밝게 하는 일", 450, 200, size=46, color=GRAYT),
    dpath("cuda", _FAN, draw=0.9, width=3, color=GOLDT),
    label("cuda", "CUDA가 나눠 맡김", 450, 600, size=50, color=LIGHT),
    canvas(0.2, 1330, 420, cw=420, ch=626, cols=30, rows=45, empty=True, all="all", alld=0.7, fin=0.6),
    label("mil", "수백만 개의 점", 1330, 800, size=44, color=GRAYT),
    word("all", "한꺼번에", 450, 730, size=92, color=GOLDT),
    src(0, MONA),
], {"cue": {"photo": "사진을", "cuda": "CUDA가", "mil": "수백만", "all": "한꺼번에"}, "hook_cue": "all"}, trans="dissolve")

# 55 — (칠판) 그래픽카드 상자 줄에 CUDA 도장 → 자기 방 PC 화면의 CUDA 코드
_CODE = ["__global__ void paint(float *dots) {",
         "  int i = blockIdx.x * blockDim.x + threadIdx.x;",
         "  dots[i] = shade(i);   // 점 하나 = 일꾼 하나",
         "}",
         "paint<<<blocks, 256>>>(dots);"]
put(55, [
    X("nxnvb_belt", 0, x=960, y=400, stamp="all", room="student", code=_CODE, fs=24, cps=30),
    label(0.2, "2007 · 결정", 960, -10, size=48, color=GRAYT, out="student", odur=0.4),
    word("all", "모든 GPU에", 960, 90, size=80, color=GOLDT, out="student", odur=0.4),
    label("game", "게임용 그래픽카드에도", 960, 700, size=50, color=LIGHT, out="student", odur=0.4),
    label("student", "학생의 방, 게임용 PC로", 960, 760, size=50, color=GOLDT),
], {"cue": {"all": "모든", "game": "게임용", "student": "학생들은"}}, bg="chalk", trans="dissolve")

# 56 — 젠슨 사진 + 인용 + 달력이 뜯겨 나감
put(56, [
    space(0, seed=56, drift=2, a=0.4, n=200),
    label(0.2, "젠슨 황의 회고", 700, 90, size=44, color=GRAYT),
    X("nxnvb_quote", "cost", x=700, y=230, en=["“an expensive, long-term investment”"], ko=["비싸고 오래 걸리는 투자"],
      src="엔비디아 블로그 · 2023.5.27 국립대만대 졸업식 연설", w=880, ens=40, kos=60, tin="cost", ko_at="crit"),
    X("nxnvb_cal", "years", x=1440, y=470, w=260, h=290, go="years", per=0.75, n=9),
    label("none", "여러 해 동안", 700, 640, size=50, color=LIGHT),
    word("none", "성과 없음", 700, 750, size=80, color=REDT),
], {"cue": {"cost": "비싸고", "crit": "비판을", "years": "여러", "none": "성과가"}}, trans="dissolve")

# 57 — (칠판) 일리노이대 강의실 · 커크 · 원메이 후 → 세계 첫 CUDA 우수 센터
put(57, [
    X("nxnvb_hall", 0, x=960, y=340, board="CUDA", fill="guest", n=28),
    label("hwu", "원메이 후 교수 · 일리노이대", 420, 80, size=44, color=LIGHT),
    label("kirk", "데이비드 커크", 1640, 330, size=48, color=LIGHT),
    label("kirk", "엔비디아 수석과학자", 1640, 395, size=36, color=GRAYT, dt=0.2),
    label("guest", "객원 강사", 1640, 470, size=40, color=GOLDT),
    word("first", "세계 첫 CUDA 우수 센터", 960, 700, size=70, color=GOLDT),
    label("money", "2008 · 한 해 지원 100만 달러 넘게 (일리노이대 발표)", 960, 790, size=40, color=LIGHT),
], {"cue": {"kirk": "데이비드", "hwu": "원메이", "guest": "객원", "first": "첫", "money": "100만"}}, bg="chalk", trans="dissolve")

# 58 — 닫힌 문 복도 + 'nobody wanted GPUs'
put(58, [
    X("nxnvb_doors", 0, x=960, y=770, n=5, gap=300, walk="paul", per=1.4),
    X("nxnvb_quote", "early", x=960, y=150, en=["“nobody wanted GPUs” … “We had to go and beg them”"], ko=["아무도 GPU를 원하지 않았다"],
      src="", w=1000, ens=36, kos=66, tin="early", ko_at="nobody"),
    label("beg", "써 달라고 찾아가서 빌어야 했다", 960, 360, size=50, color=LIGHT),
    label("paul", "파울리우스 미치케비치우스 · 초기 CUDA 개발자", 960, 850 - 30, size=36, color=GRAYT),
    src(0, "엔비디아 블로그 · 2026 GTC CUDA 20주년 패널"),
], {"cue": {"early": "초기", "paul": "파울리우스", "nobody": "아무도", "beg": "빌어야"}}, trans="dissolve")

# 59 — 2009 회계연도 10-K 원문 → 시리얼 그릇
put(59, [
    X("nxnvb_doc", 0, x=700, y=400, w=1180, h=560, img="nvb_10k09", v0=[0.45, 0.47, 1.3], fin=0.7,
      view=[["use", 0.58, 0.75, 1.75, 1.4]],
      hl=[[0.2815, 0.4294, 0.5686, 0.4784, "dev", "gold"], [0.8955, 0.66, 0.9463, 0.709, "uni", "gold", 0.3], [0.0537, 0.7061, 0.4533, 0.7551, "uni", "gold"],
          [0.3025, 0.7521, 0.3518, 0.8012, "chev", "gold", 0.5], [0.4579, 0.7521, 0.7302, 0.8012, "cereal", "red", 1.0]]),
    label(0.3, "엔비디아 2009 회계연도 연차보고서 (10-K, 2009.3)", 700, 60, size=40, color=GRAYT),
    label("dev", "개발자 2만5천 명+", 1580, 120, size=46, color=GOLDT),
    label("uni", "대학 100곳+", 1580, 200, size=46, color=GOLDT),
    X("nxnvb_bowl", "cereal", x=1580, y=500, r=140),
    label("cereal", "시리얼 회사 제너럴 밀스", 1580, 760, size=46, color=LIGHT),
    src(0, SEC),
], {"cue": {"dev": "개발자", "uni": "대학", "use": "사용처", "chev": "셰브론과", "cereal": "시리얼"}}, trans="dissolve")

# 61 — 타이탄 실사 → TOP500 500칸 중 78%+
put(61, [
    cine(0, 960, 420, 1920, 980, img="nvb_titan", zoom=(1.04, 1.16), fx=0.5, fy=0.5, feather=0.07, fin=0.8, kb=16),
    I("shade", 0, side="bottom", a=0.62, span=0.35),
    label("titan", "타이탄 · 미국 오크리지 국립연구소", 520, 690, size=46, color=LIGHT, plate=PL, depth=0),
    label("first", "TOP500 1위 · 2012.11", 520, 770, size=50, color=GOLDT, plate=PL, depth=0),
    I("shade", "now", side="right", a=0.9, span=0.52),
    X("nxnvb_top500", "now", x=1440, y=330, cols=25, rows=20, cell=21, go="pct", dur=1.3, pct=0.78, depth=0),
    num("pct", 78, 1440, 640, size=96, color=GOLDT, suf="% 넘게", v0=0, roll=1.2, depth=0),
    label("pct", "상위 500대 중 엔비디아 기술 · 2026 연차보고서", 1440, 730, size=34, color=LIGHT, depth=0),
    src(0, ORNL),
], {"cue": {"titan": "타이탄이", "first": "1위에", "now": "지금은", "pct": "78%"}}, trans="dissolve")

# 62 — 타이탄 실사 + 가장 작은 입자 셋 + 한 연구자의 말
put(62, [
    cine(0, 960, 420, 1920, 980, img="nvb_titan2", zoom=(1.12, 1.24), fx=0.38, fy=0.42, feather=0.07, fin=0.6, kb=16),
    I("shade", 0, side="all", a=0.58, span=1.0),
    X("nxnvb_quark", "small", x=1480, y=210, r=78, fin=0.6),
    label("force", "가장 작은 입자 사이의 힘", 1480, 380, size=42, color=LIGHT, plate=PL, depth=0),
    X("nxnvb_quote", "thanks", x=800, y=560, en=["“I can now do my life’s work,", "in my lifetime.”"], ko=["평생의 연구를, 내 생애 안에"],
      src="한 연구자의 말 · 젠슨 황 블로그 2016.1.12", w=1000, ens=40, kos=64, tin="thanks", ko_at="life", depth=0),
    src(0, ORNL),
], {"cue": {"small": "가장", "force": "힘을", "thanks": "덕분에", "life": "생애"}}, trans="dissolve")

# 63 — (칠판) 텅 빈 계산대에 감사 편지, 등록기 0 → 금빛 물음표 (Q4)
put(63, [
    X("nxnvb_counter", 0, x=960, y=520, drop="thanks", zero="sales"),
    label("sales", "게임 회사의 매출", 1560, 380, size=46, color=LIGHT),
    const("bet", 960, 230, qmark(1.5), draw=1.6),
    label("bet", "무엇을 걸었을까", 560, 330, size=54, color=GOLDT),
], {"cue": {"thanks": "감사는", "sales": "매출이", "bet": "걸었을까요"}}, bg="chalk", trans="dissolve")

# ===================================================================== 4장 · 가장 나빴던 해
# 64 — 장 표지 → 먹구름 둘이 다가오고 CUDA 쪽지는 비켜남
put(64, [
    space(0, seed=64, drift=2, a=0.6, n=260),
    label(0.1, "4장", 960, 300, size=64, color=GRAYT, out="y08", odur=0.5),
    word(0.3, "가장 나빴던 해", 960, 430, size=120, color="#ffffff", out="y08", odur=0.5),
    X("nxnvb_storm", "y08", x=960, y=380, come="two", aside="unrel", la="노트북 칩", lb="금융 위기", fin=0.8),
    label("y08", "2008년", 960, 20, size=66, color=LIGHT),
    label("unrel", "CUDA와는 상관없는 악재", 960, 760, size=44, color=GRAYT),
], {"cue": {"y08": "2008년", "unrel": "CUDA와는", "two": "악재"}}, trans="black")

# 65 — 8-K(2008.7.2) 한 쪽: 머리 → Item 8.01 + 노트북 칩에 금
put(65, [
    X("nxnvb_doc", 0, x=700, y=410, w=1100, h=820, img="nvb_8k0702", v0=[0.5, 0.15, 1.0], fin=0.7,
      view=[["nb", 0.6, 0.64, 1.9, 1.6]],
      hl=[[0.6075, 0.2121, 0.6859, 0.225, "jul", "gold", 0.5], [0.6573, 0.6318, 0.8455, 0.6447, "weak", "gold"], [0.4064, 0.6439, 0.5578, 0.6568, "fail", "red"]]),
    label(0.3, "SEC 8-K · 2008.7.2", 1530, 60, size=46, color=GRAYT),
    X("nxnvb_laptop", "first", x=1530, y=560, crack="weak"),
    label("first", "노트북", 1530, 640, size=52, color=LIGHT),
    label("fail", "높은 비율로 고장", 1530, 720, size=46, color=REDT),
    src(0, SEC),
], {"cue": {"first": "첫째는", "jul": "7월", "nb": "노트북에", "weak": "약한", "fail": "고장"}}, trans="dissolve")

# 66~67 — (한 장면) 8-K 충당금 문장 → 하루 막대 −30.7% → 물러나며 낭떠러지 −85% · 바닥 약 32억 달러
_PXV = dict(x=960, y=420, w=1300, h=430, pts=PX, ticks=[[2007.0, "2007"], [2008.0, "2008"],
                                                         [2008.4167, "6월", 0.6], [2008.5, "7월", 0.6], [2008.5833, "8월", 0.6]])
put(66, [
    X("nxnvb_doc", 0, x=960, y=80, w=1500, h=190, img="nvb_8k0702", v0=[0.5, 0.627, 2.1], fin=0.6,
      hl=[[0.4673, 0.6197, 0.678, 0.6326, "set", "gold"]], out="next", odur=0.6),
    label(0.4, "수리·교환 비용 1.5억~2억 달러를 떼어 둠", 960, 230, size=44, color=LIGHT, out="next", odur=0.5),
    keep(X("nxnvb_price", "next", **_PXV, v0=[2008.40, 2008.62], draw=["next", 2008.5027, 1.4, 2008.40], bars=True,
           red=[[2008.5, 2008.5027, "drop"]], marks=[[2008.5027, "2008.7.3 · −30.7%", "drop", "red", 230, 0, 56]], fin=0.6)),
    label("next", "나스닥 종가 (주식 분할 반영)", 420, 760, size=34, color=GRAYT),
], {"cue": {"set": "떼어", "next": "다음", "drop": "30.7%"}}, group="px", trans="dissolve")

put(67, [
    X("nxnvb_price", 0, **_PXV, v0=[2008.40, 2008.62], view=["y07", 2007.0, 2009.5, 2.2], draw=["y07", 2009.5, 2.2, 2008.5027], bars=True,
      red=[[2007.7918, 2008.8852, "pct"]], fin=0.01,
      marks=[[2007.7918, "2007.10 고점", "y07", "gold", 0, -36, 44], [2008.8852, "2008.11 바닥", "low", "red", 0, 64, 44]]),
    label("fin", "세계 금융 위기", 600, 70, size=54, color=LIGHT),
    word("pct", "−85%", 1320, 150, size=120, color=REDT),
    label("cap", "바닥의 몸값(시가총액) 약 32억 달러", 1380, 730, size=44, color=LIGHT),
    label("cap", "종가 × 공시 주식 수", 1380, 795, size=32, color=GRAYT, dt=0.2),
], {"cue": {"fin": "금융", "y07": "2007년", "low": "바닥까지", "pct": "85%", "cap": "32억"}}, group="px")

# 68 — (칠판) 감원(일부가 흐려짐) · 임원 성과급 0 + 8-K(2008.9.18) 원문
put(68, [
    X("nxnvb_people", 0, x=600, y=260, cols=16, rows=6, gap=46, cutn=7, cut="out", env=[840, 0], zero="zero"),
    label("out", "약 360명 · 전체의 6.5%", 600, 530, size=46, color=REDT),
    label("exec", "임원 성과급", 1440, 120, size=50, color=LIGHT),
    X("nxnvb_doc", "staff", x=960, y=705, w=1560, h=230, img="nvb_8k0918", v0=[0.5, 0.3, 1.0], fin=0.6,
      view=[["exec", 0.5, 0.74, 1.0, 1.2]],
      hl=[[0.1931, 0.2879, 0.4657, 0.3417, "out", "red"], [0.4807, 0.2879, 0.7105, 0.3417, "out", "red", 1.2],
          [0.1879, 0.7279, 0.7337, 0.7817, "zero", "gold", 1.2]]),
    src("staff", "SEC 8-K · 2008.9.18 · " + SEC),
], {"cue": {"staff": "직원", "out": "내보냈고", "exec": "임원들이", "zero": "푼도"}}, bg="chalk", trans="dissolve")

# 69~70 — (청사진, 한 장면) 매출 막대 41억 → 34억(−16%) · 순손실 → 연구개발비 6.92억 → 8.56억(+24%)
_BARS = dict(x=900, y=650, rev=[41.0, 34.2], rd=[6.92, 8.56], hmax=470, lab=["2007.2~2008.1", "2008.2~2009.1"], bw=170, gap=300,
             rl=["41억 달러", "34억 달러"], dl=["6.92억", "8.56억 달러"])
put(69, [
    label(0.2, "매출", 340, 120, size=60, color=LIGHT),
    keep(X("nxnvb_bars", 0.2, **_BARS, go=0.5, loss="loss", fin=0.5)),   # 2026-11-12 화면 평가: 막대가 3초 늦어 빈 판 → 시작 직후부터
    src(0, "엔비디아 2009 회계연도 10-K · 실적 발표(2009.2.10) · " + SEC),
], {"cue": {"rev": "매출은", "loss": "순손실을"}}, bg="blueprint", group="fin", trans="dissolve")

put(70, [
    X("nxnvb_bars", 0, **_BARS, go=-5, loss=-5, rdAt="rd", upAt="up", fin=0.01),
    label("rd", "연구개발비", 1600, 330, size=60, color=GOLDT),
    label("more", "연구 인력 3,255 → 3,772명", 1500, 420, size=42, color=LIGHT),   # 2026-11-12: 오른쪽 끝 잘림(렌더 전 검사)
], {"cue": {"rd": "연구개발비는", "up": "24%", "more": "인력도"}}, bg="blueprint", group="fin")

# 71 — 실적 발표문(2009.2.10) 원문: 'one of our best years of innovation' · 'CUDA and Tesla'
put(71, [
    X("nxnvb_doc", 0, x=740, y=410, w=1250, h=780, img="nvb_pr0210", v0=[0.5, 0.22, 1.0], fin=0.7,
      view=[["hard", 0.4, 0.84, 1.5, 1.6]],
      hl=[[0.1742, 0.8361, 0.4417, 0.8616, "best", "gold"], [0.0994, 0.8603, 0.3492, 0.8858, "cuda", "gold"]]),
    label(0.3, "실적 발표 · 2009.2.10", 1600, 60, size=44, color=GRAYT),
    label("hard", "극도로 어려운 한 해", 1600, 180, size=44, color=REDT),
    word("best", "혁신에서는", 1600, 280, size=72, color=GOLDT),
    label("best", "가장 좋은 해 중 하나", 1600, 360, size=44, color=GOLDT, dt=0.3),
    word("cuda", "CUDA", 1600, 470, size=90, color=GOLDT),
    label("tesla", "테슬라 · 계산 전용 GPU", 1600, 580, size=44, color=LIGHT),
    src(0, SEC),
], {"cue": {"hard": "극도로", "best": "혁신에서는", "cuda": "CUDA와,", "tesla": "테슬라였습니다"}}, trans="dissolve")

# 72 — (칠판) 눈 오는 밤, 불을 켜 둔 빈 가게
put(72, [
    X("nxnvb_shop", 0, x=960, y=620, light="most", wait="guest"),
    label("worst", "가장 나쁜 해", 300, 120, size=50, color=GRAYT),
    label("most", "가장 많이 걸다", 1620, 120, size=50, color=GOLDT),
    word("guest", "아직 오지 않은 손님", 960, 780, size=64, color=GOLDT),
], {"cue": {"worst": "나쁜", "most": "많이", "guest": "손님이었습니다"}}, bg="chalk", trans="dissolve")

# 73 — (청사진) 매출 선 평평 ↔ 연구개발비 선 오름 (SEC XBRL, 2008.2~2016.1)
_REV = [34.25, 33.26, 35.43, 39.98, 42.80, 41.30, 46.82, 50.10]
_RD = [8.56, 9.09, 8.49, 10.03, 11.47, 13.36, 13.60, 13.31]
put(73, [
    X("nxnvb_lines", 0, x=960, y=380, w=1300, h=470, rev=_REV, rd=_RD, ymax=58, go=0.3, rdAt="rd", band=[33, 50, "stay"],
      xl=["2008.2~2009.1", "2015.2~2016.1"],
      labels=[[7, 50.1, "연매출 33억~50억 달러", "stay", "ivory", -140, -40, 46], [0, 8.56, "8.6억", "rd", "gold", 0, -30, 42],
              [7, 13.31, "연구개발비 13억 달러+", "13", "gold", -150, -40, 46]], fin=0.5),
    label(0.2, "그 뒤 8년 · 매출은 더디게", 960, -10, size=52, color=LIGHT),
    src(0, "SEC XBRL (엔비디아 연차보고서) · 회계연도는 1월 말에 끝남"),
], {"cue": {"stay": "머물렀고,", "rd": "연구개발비는", "13": "13억"}}, bg="blueprint", trans="dissolve")

# 74 — 휴대폰 → 되돌아 나옴 → 해마다 밀려남 → 빈 땅 '0달러 시장' → 로봇 팔
put(74, [
    X("nxnvb_zero", 0, x=960, y=400, phone=[-620, 20], back="back", kick="year", kper=1.0, kickAt=[0, 170], sign="zero", robot="robot",
      land=[120, 260], robotAt=[620, 260], rsc=1.5),
    label("phone", "휴대폰 칩", 340, 650, size=48, color=LIGHT),
    {**X("nxnvb_quote", "year", x=1000, y=40, en=["“one year later, we were kicked out of those markets”"], ko=[], w=1000, ens=34, tin="year", cps=50),
     "out": "guest", "odur": 0.3},
    X("nxnvb_quote", "zero", x=1000, y=40, en=["“where there are no customers, there are also no competitors”"], ko=[], w=1000, ens=34, tin="zero", cps=50),
    label("guest", "손님이 없어 경쟁자도 없는 곳", 1000, 140, size=44, color=LIGHT),
    label("robot", "로봇", 1600, 740, size=60, color=GOLDT),
    src(0, "젠슨 황 칼텍 졸업식 연설 · 엔비디아 블로그 2024.6.14"),
], {"cue": {"phone": "휴대폰", "back": "물러났습니다", "year": "해마다", "guest": "손님이", "zero": "0달러", "robot": "로봇이었습니다"}}, trans="dissolve")

# 76 — 평평한 매출 선이 어둠 속으로 이어지고 끝에 깃발 · 물음표 (Q5)
put(76, [
    X("nxnvb_lines", 0, x=800, y=520, w=1000, h=420, rev=_REV, rd=_RD, ymax=58, go=-5, rdAt=-5, ext=0.5, flag="will", q="when", fin=0.7),
    word("will", "오랜 고집", 1180, 150, size=96, color=GOLDT),
    dicon("who", "person", 1560, 600, s=0.75, draw=1.0, color="rgba(167,162,150,0.75)"),
    label("who", "답한 것은 누구?", 1560, 800, size=50, color=LIGHT),
], {"cue": {"will": "고집에", "who": "답한", "when": "누구였을까요?"}}, trans="dissolve")
