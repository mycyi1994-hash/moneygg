"""오픈AI 편 화면 g1 (영상미 3판: 맞춤 은유 · 실제 자료 · 변하는 움직임) — 대본 위치 pos 13~39, k = 17, 19, 20, 21, 22, 23, 25, 305, 310, 31, 303, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 304, 45, 46.
견본 = _oa_vis_mj.py (첫 1분 39초, 사용자 승인 판). 안내 = scratchpad/p2/brief_noir3.md. 공통 조각 = _oa_nx.py, 이 구간 전용 조각 = web/scenes/paper_noir_g1.js (nxg1_…).
사실·숫자·이름·날짜·출처 글은 옛 화면(_oa_vis_na~ne.py → _oa_vis_a~e.py, 1차 자료로 확인한 것) 그대로.

한 흐름 (바탕을 돌림: 실사 · 분필 칠판 · 어두운 판 · 우주 · 청사진)
  17 애빌린 위성 타임랩스 위 '건물 여덟 칸 배터리'가 여섯 칸까지 차고 두 칸은 점선(추정)
  19·20 (칠판, 한 장면) 데이터센터를 줄자로 재고 선반을 세다가 지우고 → 전선이 전력계로, 바늘이 튐 → 카메라가 물러나 원자로 냉각탑까지
  21 (빨려 들어감) 불 켜진 캠퍼스로 가스 발전기와 송전탑 줄이 전기를 끌어옴
  22 (우주) 분필 미국 지도, 애빌린의 빛기둥에서 불씨가 날아가 새 부지마다 빛기둥
  23 (청사진) 칩 기판: 엔비디아·AMD 칩이 소켓에 내려앉고, 오픈AI 설계 칩은 점선 설계도 → 브로드컴에서 진짜 칩
  25 (우주) 냉각탑 하나에서 카메라가 물러나며 30기가 솟는 들판
  305·310 같은 길: 소실점으로 달리는 차선마다 빛줄기 (오픈AI · 메타 · xAI → 아마존·앤트로픽)
  31 (칠판) 엔비디아 ⇄ 오픈AI(작은 관문) 사이를 금화가 가고 칩이 돌아오는 고리
  303 하사비스·르쿤 실사 → 같은 길에서 위로 갈라지는 청록 샛길 '다른 길'
  32 (칠판) 저울 한쪽에 모든 것이 쏟아져 끝까지 기욺
  33 올트먼 상원 영상 위 금빛 문장 + 로그 곡선
  34·35 (청사진) 그 곡선이 칩 계단이 됨: 같은 높이를 오르는데 칩 더미는 1 → 10 → 100 → 다음 자릿수(점선)
  36 (가장 작은 칩 속으로) 별이 거꾸로 흐르고 2026 → 2015, 들판의 작은 연구소에 불
  37 2장 표지 → 올트먼 2009 사진 위 'Sam Altman for President'
  38 (우주) 흩어진 스타트업 불빛이 한 점(AGI)으로 모이고, 사람보다 커지며 붉어짐
  39 같은 작은 연구소의 문이 열리고 종이 한 장이 날아옴 → (문 속으로) 40 창립 글: 금빛 사슬이 끊기고 빛이 사람들에게
  41 올트먼·머스크 사진이 분필 선이 되고, 다섯 이름에서 금화(점선 = 약속)가 항아리로
  42 수츠케버 실사로 다가감 → 43 같은 화면이 분필 선이 되어 토론토의 세 사람 → 알렉스넷 판들 → 44 천 칸 벽
  304 1,000칸 두 벽: 153칸 · 262칸이 붉게 · 45 GTX 580 두 장 + 해 궤적 다섯~여섯 · 46 모래시계(칩·데이터 → 결과)
"""
import math

from ._kit import I
from ._oa import V, num
from ._oa_nx import (cine, const, dicon, dpath, flow, gate, ground, hang, mline, morph, net, orb, plane, qmark, rain, scale, space, tower,
                     trace)
from ._oa_nx import phone as nphone
from ._oa_vis_mj import label, src, word

LIGHT, GOLDT, REDT, GRAYT = "#f3efe6", "#e8c75a", "#d0655b", "#a7a296"
TEALT = "#9fc0d4"
SAT = "Contains modified Copernicus Sentinel data 2024–2026"
JUR = "Photo: Steve Jurvetson, CC BY 2.0"

VIS = {}


def put(k, items, kw=None, **vk):
    VIS[k] = {"vis": V(items, **vk), "kw": kw or {}}


def X(typ, t, **kw):
    """이 구간 전용 조각 (web/scenes/paper_noir_g1.js) — 스스로 움직임."""
    return I(typ, t, **{"in": "none", **kw})


def lt(t, s, x, y, size=40, color=LIGHT, **kw):
    """왼쪽 맞춤 이름표 (차선 이름 등)."""
    return I("text", t, s=s, x=x, y=y, size=round(size * 1.2), font="hand", color=color, align="left", enter="fade", plate="rgba(6,7,10,0.82)", **kw)


def stick(x, y, s=1.0):
    """분필 사람 (발 = x, y)."""
    head = [[x + 15 * s * math.cos(a / 10 * 6.283), y - 62 * s + 15 * s * math.sin(a / 10 * 6.283)] for a in range(11)]
    return [head, [[x, y - 47 * s], [x, y - 20 * s]], [[x, y - 20 * s], [x - 12 * s, y]], [[x, y - 20 * s], [x + 12 * s, y]],
            [[x, y - 40 * s], [x - 15 * s, y - 26 * s]], [[x, y - 40 * s], [x + 15 * s, y - 26 * s]]]


def arrow(x0, y0, x1, y1, head=20):
    a = math.atan2(y1 - y0, x1 - x0)
    return [[[x0, y0], [x1, y1]], [[x1 - head * math.cos(a - 0.45), y1 - head * math.sin(a - 0.45)], [x1, y1],
                                   [x1 - head * math.cos(a + 0.45), y1 - head * math.sin(a + 0.45)]]]


# ===================================================================== 17 — 애빌린: 위성 타임랩스(2025.9 → 2026.10) 위 '건물 여덟 칸 배터리'
# 배터리 칸 = 건물 한 동. 오라클이 넘긴 여섯 칸은 금빛으로 차례로 차고(칩 전력 기준 75%), 나머지 두 칸은 점선으로 깜빡임(에포크 AI 추정).
# 어느 건물이 어느 칸인지는 정하지 않음 (1차 자료에 없음) — 그래서 사진 위가 아니라 따로 선 배터리로.
put(17, [
    cine(0, 960, 440, 1920, 880, clip="s2_late", zoom=(1.0, 1.1), feather=0.05, letterbox=True, rate=0.75, leak=False,
         grade="saturate(0.72) brightness(0.68) contrast(1.18)"),
    I("shade", 0, side="bottom", a=0.95, span=0.58),
    I("shade", 0, side="top", a=0.6, span=0.22),
    label("orc", "오라클 · 2026.9 실적 발표", 400, 112, size=40, color=LIGHT, plate="rgba(6,7,10,0.8)", depth=0),
    X("nxg1_cells", "eight", x=960, y=745, w=1100, h=100, on=[[6, "six"]], step=0.2, est="rest", depth=0),
    word("six", "여섯 동", 600, 650, size=76, color=GOLDT, depth=0),
    label("mw", "칩 전력 기준 75%", 940, 650, size=38, color=LIGHT, plate="rgba(6,7,10,0.8)", depth=0),
    label("ep", "에포크 AI 추정 · 2026.11", 1378, 585, size=34, color=LIGHT, plate="rgba(6,7,10,0.8)", depth=0),
    label("rest", "나머지 두 동", 1378, 655, size=50, color=REDT, plate="rgba(6,7,10,0.8)", depth=0),
    src(0, "위성: " + SAT + " (2025.9 → 2026.10) · 오라클 FY27 1분기 실적 (2026.9.10) · Epoch AI (CC BY 4.0)"),
], {"cue": {"orc": "오라클은", "eight": "여덟", "six": "*여섯", "mw": "넘겼고,", "ep": "에포크", "rest": "나머지"}}, trans="cut")

# ===================================================================== 19 · 20 — (분필 칠판, 한 장면) 크기를 재는 단위
# 19: 데이터센터를 줄자로 재고(넓이?) 선반을 세다가(컴퓨터 대수?) 붉은 줄로 지움 → 전선이 전력계로 이어지고 바늘이 튐 '기가와트'
put(19, [
    X("nxg1_hall", 0.1, x=560, y=640, w=640, h=280, racks=8, draw=1.2, ruler="area", count="pc", dim="not", plug="gw", to=[1150, 572]),
    X("nxg1_gauge", "unit", x=1380, y=560, r=230, draw=1.0, swing="gw", to=0.62, unit="GW"),
    label("area", "넓이?", 560, 780, size=50, color=LIGHT, out="end"),
    label("pc", "컴퓨터 대수?", 560, 290, size=50, color=LIGHT, out="end"),
    dpath("not", [[[470, 765], [650, 765]]], draw=0.3, width=6, color=REDT, out="end"),
    dpath("not", [[[395, 275], [725, 275]]], draw=0.4, width=6, color=REDT, dt=0.15, out="end"),
    word("gw", "기가와트", 1380, 225, size=100, color=GOLDT),
    label("el", "= 그곳이 쓰는 전기의 양", 1380, 660, size=46, color=LIGHT, out="end"),
], {"cue": {"unit": "단위는", "area": "넓이나", "pc": "컴퓨터", "not": "아니라", "gw": "*기가와트*,", "el": "전기의"}},
    group="g1_gw", bg="chalk", trans="dissolve")

# 20: 계기판 아래 숫자가 10억까지 촤라락 → 카메라가 물러나며 오른쪽에 원자로 냉각탑이 그려지고, 탑 → 계기판 → 건물로 전기가 흐름
put(20, [
    num(0.1, 1000000000, 1380, 690, size=62, color=GOLDT, v0=0, roll=1.0, suf=" W"),
    label("w", "= 10억 와트", 1380, 775, size=44, color=LIGHT),
    label("ab", "애빌린 · 1.2GW", 560, 290, size=50, color=GOLDT),
    tower("nuc", 1960, 640, w=360, h=520, draw=1.4, steam=0.6),
    dpath("nuc", [[[1790, 612], [1730, 650], [1662, 572]]], draw=0.6, width=4, dt=0.9),
    flow("nuc", 1790, 612, 1662, 574, n=26, speed=0.5, bend=-0.3, dt=1.4),
    word("nuc", "대형 원자로 한 기", 1960, 735, size=62, color=LIGHT, dt=0.4),
    label("nuc", "평균 약 1GW · 미 에너지부", 1960, 810, size=34, color=GRAYT, dt=0.8),
], {"cue": {"w": "10억", "ab": "애빌린은", "nuc": "원자로"}, "cam": [("ab", 1100, 440, 0.78, 1.6)]}, group="g1_gw", bg="chalk")

# ===================================================================== 21 — (어두운 판 · 건물 속으로 빨려 들어옴) 이 많은 전기는 어디에서?
# 건물 바닥 자리 = 견본(_oa_vis_mj.py) 14번과 같은 애빌린 2022 항공사진 위 여덟 동 (그 비트를 부르는 것: 같은 땅, 이번엔 밤)
_B8 = [(0.62, 0.32), (0.70, 0.32), (0.52, 0.465), (0.575, 0.465), (0.63, 0.465), (0.685, 0.465), (0.36, 0.50), (0.42, 0.50)]
put(21, [
    plane(0, 960, 380, "naip22", w=900, h=790, lay="0.0", ldur=0.01, crop=(0.25, 0.18, 0.85, 0.70), hy=-560, ny=440, zf=2.2, wn=2600,
          grade="saturate(0.6) brightness(0.56) contrast(1.2)", litStep=0.08,
          blocks=[(u, v, 93, 75, 83, -3, 0.3, False) for u, v in _B8]),
    I("shade", 0, side="top", a=0.75, span=0.35),
    I("text", "where", s="?", x=980, y=210, size=160, font="serif", color=GOLDT, enter="fade", out="now"),
    dicon("gas", "oa_turbine", 330, 640, s=1.15, draw=0.9),
    flow("gas", 470, 640, 760, 540, n=60, speed=0.45, bend=0.1, dt=0.5),
    label("gas", "현장 가스 발전기", 330, 790, size=46, color=LIGHT, dt=0.3),
    X("nxg1_pylons", "grid", x=0, y=0, **{"from": [1860, 300]}, to=[1480, 700], n=6, hFar=60, hNear=300, step=0.16, end=[1180, 520]),
    label("grid", "전력망", 1700, 790, size=50, color=LIGHT, dt=0.6),
    src(0, "항공사진: USDA NAIP 2022 (퍼블릭 도메인) · 건물 = 2026년 자리"),
], {"cue": {"where": "어디에서", "now": "지금은", "gas": "가스", "grid": "전력망을"}}, trans="zoom", zoomAt=[539, 587])

# ===================================================================== 22 — (우주) 분필 미국 지도: 애빌린의 빛기둥에서 불씨가 날아가 새 부지 다섯 곳마다 빛기둥
_US = {"lon0": -96.5, "lat0": 38.0, "kx": 22}
put(22, [
    space(0, seed=61, drift=3, a=0.7, n=300),
    X("nxg1_usmap", 0, x=760, y=430, proj=_US, draw=1.6, home=[-99.73, 32.45], homeH=190, ripple="start", grow="g45",
      sites=[[-99.35, 32.73, "s1", "섀클퍼드", 120, -30], [-106.8, 32.35, "s2", "도나애나", -30, 62], [-96.98, 30.79, "s3", "밀럼", 70, 54],
             [-80.86, 41.17, "s4", "로즈타운", 30, 62], [-92.0, 44.5, "s5", "중서부 ?", 10, -40]]),
    label(0.4, "애빌린", 600, 545, size=46, color=GOLDT),
    label("fall", "2025 가을까지 · 오라클과", 1620, 300, size=38, color=GRAYT),
    num("g45", 4.5, 1650, 420, size=110, color=GOLDT, v0=0, roll=1.0, dec=1, pre="+", suf="GW"),
    word("s1", "새 부지 다섯 곳", 1650, 560, size=60, color=LIGHT),
    src(0, "오픈AI 발표 (2025.7.22 · 2025.9.23) · 지도: Natural Earth"),
], {"cue": {"start": "시작에", "fall": "2025년", "g45": "4.5기가와트를", "s1": "새", "s2": "부지", "s3": "다섯", "s4": "곳을", "s5": "발표했습니다."}}, trans="dissolve")

# ===================================================================== 23 — (청사진) 칩 기판: 소켓에 칩이 내려앉고 가운데 오픈AI 고리로 금빛 선이 이어짐(손을 잡음)
put(23, [
    X("nxg1_board", 0, x=960, y=430, w=1660, h=640, cs=170, draw=1.2, hub=[0, -185],
      sockets=[[-560, 85, "nv", "chip"], [0, 85, "amd", "chip"], [560, 85, "des", "design", "bc"]]),
    I("text", 0.6, s="오픈AI", x=960, y=259, size=40, font="serif", color=GOLDT, enter="fade"),
    word("nv", "엔비디아", 400, 690, size=58, color=LIGHT),
    label("nv", "10GW 의향서 · 2025.9", 400, 745, size=34, color=GRAYT, dt=0.3),
    word("amd", "AMD", 960, 690, size=58, color=LIGHT),
    label("amd", "6GW · 2025.10", 960, 745, size=34, color=GRAYT, dt=0.3),
    label("design", "오픈AI가 설계한 칩 · 10GW", 1520, 745, size=34, color=REDT),
    word("bc", "브로드컴", 1520, 690, size=58, color=GOLDT),
    label(0.4, "칩 회사들과 잇달아", 360, 168, size=40, color="#cfe0ec"),
    src(0, "오픈AI 발표 (2025.9~10)"),
], {"cue": {"nv": "엔비디아와", "amd": "AMD,", "des": "오픈AI가", "design": "설계한", "bc": "브로드컴입니다."}}, bg="blueprint", trans="dissolve")

# ===================================================================== 25 — (우주) 약속의 합계: 냉각탑 하나(≈ 1GW)에서 카메라가 물러나며 30기가 솟는 들판
put(25, [
    space(0, seed=31, drift=2, a=0.55, n=240),
    ground(0, hy=430, speed=0.03, a=0.7),
    X("nxg1_towers", 0, x=0, y=0, n=30, at="g30", span=2.2, hy=430),
    label(0.4, "올트먼이 밝힌 약속의 합계 · 2025.10 말", 520, 110, size=40, color=GRAYT, depth=0),
    num("g30", 30, 470, 270, size=150, color=GOLDT, v0=1, roll=2.0, suf="GW", depth=0),
    word("usd", "1조 4천억 달러", 1450, 210, size=74, color=LIGHT, depth=0),
    label("krw", "≈ 1,868조 원", 1450, 320, size=56, color=REDT, depth=0),
    src(0, "올트먼 X 게시물·라이브 (2025.10.28~29)"),
], {"cue": {"g30": "30기가와트,", "usd": "1조", "krw": "1,868조"},
    "cam": [(0.0, 1010, 650, 1.6, 0.05), (0.1, 1010, 630, 1.85, 3.2), ("g30", 960, 440, 1.0, 2.4)]}, trans="black")

# ===================================================================== 305 · 310 — 같은 길: 소실점으로 모이는 차선마다 빛줄기가 달림
_VP, _XL = [1650, 380], -80
_LANES = [[20, 220, 0.3, "255,214,130"], [220, 420, "meta", "169,205,226"], [420, 620, "xai", "239,232,216"], [620, 820, None, "127,179,200"]]
_RIV_SRC = "출처: 저커버그 게시물 2025.7.14 · SpaceX S-1 2026.5.20 · 아마존 2025.10.29"
put(305, [
    space(0, seed=43, drift=6, a=0.6, n=260),
    X("nxg1_road", 0, x=0, y=0, vp=_VP, xl=_XL, lanes=_LANES),
    label("same", "같은 길", 1650, 290, size=46, color=GOLDT),
    lt(0.4, "오픈AI · 애빌린", 70, 172, size=46, color=GOLDT),
    lt(0.7, "1.2GW", 70, 222, size=34, color=GRAYT),
    lt("meta", "메타 · 하이페리온", 70, 326, size=46),
    lt("five", "루이지애나 · 최대 5GW 계획", 70, 378, size=34, color=GRAYT),
    lt("xai", "xAI · 콜로서스", 70, 480, size=46),
    lt("onegw", "멤피스 일대 · 약 1GW", 70, 532, size=34, color=GRAYT),
    src(0, _RIV_SRC),
], {"cue": {"same": "같은", "meta": "메타는", "five": "5기가와트까지", "xai": "xAI는", "onegw": "1기가와트를"}}, group="g1_road", trans="dissolve")

put(310, [
    X("nxg1_road", 0, x=0, y=0, vp=_VP, xl=_XL, lanes=[[620, 820, "amz", "127,179,200"]], base=False),
    lt("amz", "아마존 · 앤트로픽", 70, 634, size=46, color=TEALT),
    lt("clu", "인디애나 '레이니어' · 칩 50만 개 가까이", 70, 686, size=34, color=GRAYT),
], {"cue": {"amz": "아마존이", "clu": "클러스터에서"}}, group="g1_road")

# ===================================================================== 31 — (칠판) 돈의 고리: 엔비디아 → (금화, 투자) → 오픈AI(작은 관문) → (칩, 구매) → 엔비디아
put(31, [
    X("nxg1_loop", 0, x=960, y=440, rx=540, ry=235, a="nv", b="buy", c="loop"),
    dicon(0.1, "oa_chip", 420, 410, s=1.15, draw=0.8),
    word(0.2, "엔비디아", 420, 620, size=70, color=LIGHT),
    gate(0.3, 1500, 530, w=180, h=260, draw=1.2, comet=False, racks=True),
    word(0.5, "오픈AI", 1500, 620, size=70, color=LIGHT),
    label(0.4, "일부 분석가들의 경계", 960, 455, size=46, color=GRAYT, out="nv"),
    label("inv", "투자", 960, 160, size=54, color=GOLDT),
    label("buy", "칩 구매", 960, 770, size=54, color=TEALT),
    word("loop", "순환?", 960, 470, size=80, color=REDT),
], {"cue": {"nv": "엔비디아가", "inv": "투자하고,", "buy": "칩을", "loop": "구조이기"}}, bg="chalk", trans="dissolve")

# ===================================================================== 303 — 다른 목소리: 하사비스 · 르쿤 (실사, 크게) → 같은 길에서 위로 갈라지는 청록 샛길 '다른 길'
_ALL = [[20, 220, 0, "255,214,130"], [220, 420, 0, "169,205,226"], [420, 620, 0, "239,232,216"], [620, 820, 0, "127,179,200"]]
put(303, [
    cine(0, 480, 430, 940, 860, img="no10", zoom=(3.0, 3.15), fx=0.266, fy=0.31, feather=0.14, out="only", odur=0.5,
         grade="saturate(0.7) brightness(0.92) contrast(1.12)"),
    label(0.5, "데미스 하사비스", 480, 700, size=56, color=LIGHT, out="only"),
    label(0.7, "구글 딥마인드 CEO", 480, 770, size=40, color=GRAYT, out="only"),
    cine("yann", 1440, 430, 940, 860, img="lecun", zoom=(2.5, 2.6), fx=0.165, fy=0.39, feather=0.14, out="only", odur=0.5,
         grade="saturate(0.45) brightness(0.9) contrast(1.12) hue-rotate(-12deg)"),
    label("yann", "얀 르쿤", 1440, 700, size=56, color=LIGHT, out="only"),
    label("yann", "메타를 떠나 AMI 랩스", 1440, 770, size=40, color=GRAYT, dt=0.2, out="only"),
    src(0, "Photo: Simon Walker / No 10 Downing Street, CC BY 2.0 · © European Union, 2026 — Nicolas Kovarik, CC BY 4.0", out="only"),
    space("only", seed=43, drift=6, a=0.6, n=260),
    X("nxg1_road", "only", x=0, y=0, vp=_VP, xl=_XL, lanes=_ALL, fork="path", forkPts=[[620, 160], [760, -40], [1330, 90]]),
    label("path", "다른 길", 1110, 175, size=54, color=TEALT, dt=0.6),
    word("only", "크기만으로는?", 1390, 640, size=80, color=GOLDT, dt=0.3),
    label("later", "— 6장에서 다시", 1390, 740, size=42, color=GRAYT),
], {"cue": {"yann": "메타를", "only": "크기만으로는", "path": "다른", "later": "뒤에서"}, "hero": True}, trans="dissolve")

# ===================================================================== 32 — (칠판) 왜 크기에 모든 것을? 저울 한쪽에 칩·금화·번개·건물이 쏟아져 끝까지 기욺
put(32, [
    X("nxg1_tip", 0, x=960, y=250, bl=380, post=430, a=0.6, dur=2.2, n=14),
    word("size", "크기", 600, 650, size=84, color=LIGHT),
    I("text", "q", s="?", x=1320, y=215, size=150, font="serif", color=GOLDT, enter="fade"),
], {"cue": {"size": "크기에", "q": "걸까요?"}}, bg="chalk", trans="dissolve")

# ===================================================================== 33 — 올트먼 상원 영상(실사, 화면 가득) → 블로그 문장이 금빛으로, 로그 곡선이 그려짐
_LOG = [[1292 + 488 * i / 24, round(798 - 300 * math.log10(1 + 9 * i / 24), 1)] for i in range(25)]   # 지능 = 자원의 로그: 처음엔 가파르다 곧 눕는 곡선
put(33, [
    cine(0, 960, 440, 1920, 880, clip="b_altman25", zoom=(1.0, 1.08), feather=0.05, letterbox=True),
    label(0.6, "샘 올트먼 · 2025.5 미국 상원", 420, 112, size=40, color="#d9d3c4", out="ai"),
    I("shade", "blog", side="top", a=0.7, span=0.3),
    label("blog", "샘 올트먼 블로그 · 2025.2 '세 가지 관찰'", 1300, 112, size=40, color=LIGHT),
    label("blog", "“…roughly equals the log of the resources…”", 1300, 172, size=34, color=GRAYT, dt=0.5),
    I("shade", "ai", side="bottom", a=0.9, span=0.62),
    I("text", "intel", s="AI 모델의 지능은", x=110, y=560, size=58, font="serif", color=LIGHT, align="left", enter="fade"),
    I("text", "res", s="학습·실행에 쓴 자원의", x=110, y=650, size=58, font="serif", color=LIGHT, align="left", enter="fade"),
    I("text", "log", s="로그와 대략 같다", x=110, y=770, size=84, font="serif", color=GOLDT, align="left", enter="fade"),
    dpath("ai", [[[1290, 800], [1290, 470]], [[1290, 800], [1780, 800]]], draw=0.6, width=3, color=LIGHT),
    label("ai", "지능", 1250, 455, size=36, color=LIGHT, dt=0.4),
    label("ai", "자원", 1780, 765, size=36, color=LIGHT, dt=0.4),
    dpath("log", [_LOG], draw=1.1, width=5, color=GOLDT),
    src(0, "영상: 미국 상원 상무위원회 (2025.5.8) · 샘 올트먼 블로그 (2025.2)"),
], {"cue": {"blog": "블로그에", "ai": "AI", "intel": "지능은", "res": "자원의", "log": "로그와"}}, trans="cut")

# ===================================================================== 34 · 35 — (청사진) 로그 = 칩 계단: 같은 높이를 오르는데 받침 칩 더미는 10배씩
# 계단 윗면의 오른쪽 끝이 바로 앞 장면의 로그 곡선 위에 놓임 (가로는 10배씩, 세로는 같은 칸씩)
_S0 = [240, 710, 1, 1, 70, 0.4, False]
_S1 = [350, 566, 2, 5, 44, "ten", False]
_S2 = [480, 422, 10, 10, 36, "again", False]
_S3 = [890, 278, 40, 25, 19.6, "digit", True]
_CURVE = [[240, 780], [275, 745], [310, 710], [380, 640], [438, 566], [600, 490], [840, 422], [1200, 345], [1674, 278]]
_AXIS = [[[150, 790], [150, 505]], [[150, 440], [150, 250]], [[136, 272], [150, 250], [164, 272]]]
_AX = [dpath(-9, _AXIS, draw=0.01, width=3.5, color="#cfe0ec"), label(-9, "똑똑함", 150, 485, size=40, color="#cfe0ec"),
       label(-9, "1", 275, 828, size=44, color=LIGHT), label(-9, "×10", 394, 828, size=44, color=GOLDT)]
put(34, [
    dpath(0.1, [_CURVE], draw=1.2, width=5, color=GOLDT, out="smart", odur=0.8),
    X("nxg1_steps", 0, x=0, y=0, ground=780, steps=[_S0, _S1], man=1.15, fill=0.9),
    label(0.5, "1", 275, 828, size=44, color=LIGHT),
    dpath("smart", _AXIS, draw=0.7, width=3.5, color="#cfe0ec"),
    label("smart", "똑똑함", 150, 485, size=40, color="#cfe0ec"),
    dpath("kan", [[[340, 566], [448, 566]]] + arrow(394, 700, 394, 586, head=16), draw=0.5, width=3.5, color=LIGHT, out="ten"),
    label("kan", "한 칸", 394, 520, size=40, color=LIGHT, out="ten"),
    label("ten", "×10", 394, 828, size=44, color=GOLDT),
    label("easy", "로그를 계단으로", 1420, 250, size=46, color="#cfe0ec", depth=0),
    word("ten", "자원 ×10", 1420, 400, size=100, color=GOLDT, depth=0),
], {"cue": {"easy": "이렇게", "smart": "똑똑함을", "kan": "칸", "ten": "*10배*로"},
    "cam": [("smart", 430, 640, 1.9, 1.3)]}, bg="blueprint", trans="dissolve")

put(35, [
    X("nxg1_steps", 0, x=0, y=0, ground=780, steps=[[*_S0[:5], -9, False], [*_S1[:5], -9, False], _S2, _S3], man=1.15, fill=0.9),
    *_AX,
    label(0.1, "한 칸 더", 560, 470, size=40, color=LIGHT, out="again"),
    label("again", "×100", 660, 828, size=46, color=GOLDT, dt=0.6),
    label("digit", "다음 자릿수", 1282, 235, size=50, color=GOLDT),
    dicon("chip", "oa_chip", 1150, 540, s=1.0, draw=0.7, color="#efe8d8"),
    dicon("el", "oa_bolt", 1420, 540, s=1.15, draw=0.7, color=GOLDT),
    label("chip", "칩과 전기", 1282, 730, size=50, color=LIGHT, dt=0.6),
], {"cue": {"again": "다시", "digit": "자릿수의", "chip": "칩과", "el": "전기를"},
    "cam": [(0.0, 430, 640, 1.9, 0.01), ("again", 640, 560, 1.3, 1.2), ("digit", 960, 470, 1.0, 1.4)]}, bg="blueprint", trans="cut")

# ===================================================================== 36 — (가장 작은 칩 속으로) 별이 거꾸로 흐르고 2026 → 2015, 밤 들판의 작은 연구소에 불이 켜짐
put(36, [
    space(0, seed=53, drift=-40, a=0.8, n=380),
    I("text", 0.2, s="2026", x=960, y=220, size=130, font="serif", color=LIGHT, enter="fade", out="yr", odur=0.15),
    num("yr", 2015, 960, 220, size=130, color=GOLDT, v0=2026, roll=1.2, fmt="plain"),
    label("yr", "약 11년 전", 960, 320, size=46, color=GRAYT, dt=0.5),
    ground("vow", hy=700, speed=0.03, a=0.7),
    X("nxg1_lab", "vow", x=880, y=700, s=1.2, draw=1.4, lit="lab"),
    label("vow", "이익에 얽매이지 않겠다며", 1450, 560, size=42, color=LIGHT, dt=0.3),
    word("lab", "작은 연구소", 1450, 660, size=74, color=REDT),
], {"cue": {"yr": "11년", "vow": "이익에", "lab": "작은"}}, trans="zoom", zoomAt=[275, 815])

# ===================================================================== 37 — 2장 표지(우주, 2.4초) → 2009년의 올트먼(실사, 크게) 위에 'Sam Altman for President'
put(37, [
    space(0, seed=31, drift=4, out=2.4),
    label(0.1, "2장", 960, 330, size=64, color=GRAYT, out=2.4),
    word(0.3, "믿음의 시작", 960, 470, size=120, color="#ffffff", out=2.4),
    cine(2.4, 700, 440, 1260, 880, img="altman09", zoom=(1.0, 1.1), fx=0.5, fy=0.26, feather=0.12),
    label(2.9, "샘 올트먼 · 2009년 사진", 420, 800, size=40, color="#d9d3c4"),
    label("yc", "Y콤비네이터 · 폴 그레이엄", 1510, 250, size=46, color=GRAYT),
    I("text", "pres", s="“Sam Altman for President”", x=1500, y=400, size=50, font="serif", color=GOLDT, enter="wipe", w=720, dur=1.0),
    label("pres", "Y콤비네이터 블로그 · 2014.2.21", 1510, 480, size=36, color=GRAYT, dt=1.2),
    word("pres", "새 사장", 1510, 640, size=100, color=LIGHT, dt=0.4),
    src(2.4, "Photo: Phil Glockner, CC BY 2.0"),
], {"cue": {"yc": "Y콤비네이터를", "sam": "샘", "pres": "새"}}, trans="black")

# ===================================================================== 38 — (우주) 흩어진 스타트업 불빛이 한 점(AGI)으로 모이고 → 사람보다 커지며 → 붉어짐
_MAN = stick(560, 790, 3.6)
put(38, [
    space(0, seed=38, drift=3, a=0.7),
    X("nxg1_swarm", 0, x=0, y=0, c=[1000, 380], n=300, go="man", grow="beyond", red="threat", r=72),
    label(0.4, "수많은 스타트업", 330, 110, size=42, color=GRAYT, out="man"),
    word("agi", "AGI", 1000, 650, size=110, color=GOLDT, out="blog"),
    label("agi", "범용 인공지능 · 사람처럼 생각하는 기계", 1000, 740, size=40, color=GRAYT, dt=0.3, out="blog"),
    dpath("blog", _MAN, draw=0.9, width=5, color=LIGHT),
    label("blog", "사람", 560, 830 - 10, size=36, color=GRAYT, dt=0.5),
    label("blog", "샘 올트먼 블로그 · '기계 지능'", 1500, 112, size=40, color=GRAYT),
    word("exist", "인류 존속의", 1480, 620, size=66, color=LIGHT),
    word("threat", "가장 큰 위협", 1480, 735, size=92, color=REDT),
], {"cue": {"man": "사람처럼", "agi": "*AGI*로", "blog": "블로그에는", "beyond": "뛰어넘는", "exist": "인류의", "threat": "위협일"}}, trans="dissolve")

# ===================================================================== 39 — (밤 들판) 36의 작은 연구소: 문이 열리고 빛이 쏟아짐, 종이 한 장이 날아옴
put(39, [
    space(0, seed=55, drift=2, a=0.5, n=220),
    ground(0, hy=640, speed=0.04, a=0.75),
    X("nxg1_lab", 0, x=960, y=640, s=1.25, draw=0.01, lit=0, door="open", paper="chang"),
    word(0.1, "2015.12.11", 960, 150, size=90, color=LIGHT),
    label("open", "오픈AI, 문을 열다", 1540, 470, size=46, color=GOLDT),
    label("chang", "창립 글 · Introducing OpenAI", 1540, 545, size=36, color=GRAYT),
], {"cue": {"open": "문을", "chang": "창립"}}, trans="dissolve")

# ===================================================================== 40 — 창립 글 (문 속으로): 빛나는 핵을 묶은 금빛 사슬이 '얽매이지 않고'에서 끊어지고, 빛이 사람들에게 번짐
put(40, [
    I("text", 0.1, s="“OpenAI is a non-profit artificial intelligence research company.”", x=960, y=118, size=34, font="serif", color=GRAYT,
      enter="wipe", w=1200, dur=1.4),
    word("np", "비영리 연구 회사", 960, 235, size=82, color=LIGHT),
    orb("goal", 960, 470, r=58),
    X("nxg1_chain", "fin", x=480, y=470, len=960, lw=50, brk="free", draw=0.6),
    word("fin", "재정적 이익에 얽매이지 않고", 960, 375, size=60, color=LIGHT),
    flow("hum", 960, 520, 420, 730, n=40, speed=0.4, bend=0.12),
    flow("hum", 960, 520, 960, 730, n=30, speed=0.45, bend=0.0),
    flow("hum", 960, 520, 1500, 730, n=40, speed=0.4, bend=-0.12),
    X("nxg1_crowd", "hum", x=960, y=805, n=46, w=1640, lit=0.3),
    word("hum", "인류 전체에 가장 이로운 방향으로", 960, 640, size=56, color=GOLDT, dt=0.2),
    label(0.4, "오픈AI 창립 글 · 2015.12.11", 1600, 60, size=32, color=GRAYT),
], {"cue": {"np": "비영리", "goal": "목표는", "fin": "재정적", "free": "않고", "hum": "인류"}}, trans="zoom", zoomAt=[960, 671])

# ===================================================================== 41 — 공동 의장 (실사 둘) → '머스크와'에서 둘 다 분필 선이 되고, 다섯 이름에서 금화(점선 = 약속)가 항아리로
_NAMES = [("p1", 0.0, "머스크", 560), ("p1", 0.6, "올트먼", 760), ("p3", 0.0, "브록먼", 960), ("p4", 0.0, "호프먼", 1160), ("p5", 0.0, "틸 등", 1360)]   # '올트먼,' 은 앞의 '올트먼과'와 겹쳐 p1 + 0.6초
put(41, [
    trace(0, 480, 440, 940, 880, img="altman22", at="p1", dur=1.4, zoom=(1.7, 1.78), fx=0.57, fy=0.2),   # 게티 촬영 표기가 있는 TechCrunch 사진 대신 (2026-11-10)
    trace(0.3, 1440, 440, 940, 880, img="musk", at="p1", dur=1.4, zoom=(3.1, 3.25), fx=0.555, fy=0.5),
    label(0.2, "공동 의장", 960, 112, size=50, color=REDT, out="p1"),
    label(0.6, "샘 올트먼 (2022년 사진)", 420, 790, size=36, color="#d9d3c4", out="p1"),
    label(0.9, "일론 머스크 (2015년 사진)", 1500, 790, size=36, color="#d9d3c4", out="p1"),
    *[label(c, s, x, 360, size=46, color=LIGHT, dt=d) for c, d, s, x in _NAMES],
    X("nxg1_jar", "p1", x=960, y=800, w=260, h=310, draw=0.8, promise=True, per=3,
      drops=[[x - 960, 380 - 800, c, d] for c, d, s, x in _NAMES]),
    num("bil", 10, 960, 205, size=110, color=GOLDT, v0=0, roll=0.8, suf="억 달러"),
    label("bil", "합쳐서 약속", 960, 280, size=38, color=LIGHT, dt=0.4),
    src(0, "Photo: Village Global (Flickr), CC BY 2.0 · Robbie Shade, CC BY 2.0"),
], {"cue": {"p1": "머스크와", "p3": "그레그", "p4": "리드", "p5": "피터", "bil": "10억"}}, trans="dissolve")

# ===================================================================== 42 — 수츠케버 (실사, 화면 가득) 카메라가 얼굴로 다가감
put(42, [
    cine(0, 960, 440, 1920, 880, img="sutskever", zoom=(1.05, 1.05), fx=0.6, fy=0.62, feather=0.05, letterbox=True),
    I("circle", "ilya", x=1134, y=440, rx=40, ry=50, color=REDT, width=4),
    label(0.3, "연구 책임으로 합류", 420, 112, size=40, color=GRAYT, depth=0),
    word("ilya", "일리야 수츠케버", 420, 700, size=72, color=LIGHT, depth=0, plate="rgba(10,11,14,0.85)"),
    label("google", "당시 구글 브레인 · 2014년 패널", 470, 785, size=36, color="#d9d3c4", depth=0),
    src(0, JUR),
], {"cue": {"google": "구글에", "ilya": "일리야"}, "cam": [(0.6, 1134, 440, 1.6, 2.6)]}, trans="dissolve")

# ===================================================================== 43 · 44 — (칠판, 한 장면) 42의 화면이 그대로 분필 선이 되고 → 토론토의 세 사람 → 알렉스넷 판들 → 1,000칸 벽
put(43, [
    trace(0, 960, 440, 1920, 880, img="sutskever", at=0.15, dur=1.0, zoom=(1.05, 1.05), fx=0.6, fy=0.62, out="tor", odur=0.6),
    label("tor", "토론토 대학교 연구실 · 2012", 960, 92, size=44, color=GRAYT, out="end"),
    dicon("hin", "person", 420, 225, s=0.85, draw=0.7, out="end"),
    label("hin", "제프리 힌턴", 420, 385, size=46, color=LIGHT, out="end"),
    label("hin", "스승", 420, 440, size=36, color=GRAYT, dt=0.3, out="end"),
    dicon("tor", "person", 960, 225, s=0.85, draw=0.7, dt=0.3, out="end"),
    label("tor", "일리야 수츠케버", 960, 385, size=46, color=GOLDT, dt=0.3, out="end"),
    dicon("alex", "person", 1500, 225, s=0.85, draw=0.7, out="end"),
    label("alex", "알렉스 크리제브스키", 1500, 385, size=46, color=LIGHT, out="end"),
    label("alex", "동료", 1500, 440, size=36, color=GRAYT, dt=0.3, out="end"),
    dpath("net", [[[420, 465], [470, 540]], [[960, 465], [900, 540]], [[1500, 465], [1150, 540]]], draw=0.5, width=3, color="#cfc6b2", out="end"),
    X("nxg1_alex", "net", x=330, y=660, draw=0, flow=1.6),
    word("net", "알렉스넷", 1610, 670, size=96, color=GOLDT, dt=0.4, out="end"),
], {"cue": {"ago": "그보다", "tor": "토론토", "hin": "제프리", "alex": "알렉스", "net": "알렉스넷을"}, "cam": [(0.0, 1134, 440, 1.6, 0.01), ("ago", 960, 440, 1.0, 1.4)]},
    group="g1_alex", bg="chalk", trans="cut")

put(44, [
    label("photo", "사진 속 사물", 470, 200, size=44, color=LIGHT),
    *[dicon(round(0.7 + 0.15 * j, 2), nm, 230 + j * 160, 330, s=0.5, draw=0.5) for j, nm in enumerate(["apple", "ship", "house", "clock"])],
    dpath(1.4, arrow(430, 420, 430, 535, head=18), draw=0.5, width=3.5, color=LIGHT),
    X("nxg1_wall", "inet", x=1500, y=320, cols=40, rows=25, cs=14, draw=0, sort="k1000", rate=60, maxLit=330, **{"from": [1340 - 1500, 660 - 320]}),
    label("inet", "이미지넷 대회 · 2012", 1550, 570, size=42, color=GRAYT),
    num("k1000", 1000, 1550, 690, size=100, color=GOLDT, v0=6, roll=0.8, suf="가지"),
], {"cue": {"photo": "사진", "inet": "2012년,", "k1000": "1,000가지로"}}, group="g1_alex", bg="chalk")

# ===================================================================== 304 — (어두운 판) 1,000칸 두 벽: 알렉스넷은 153칸, 2위 팀은 262칸이 붉게 (= 15.3% · 26.2%)
put(304, [
    label(0.1, "후보 5개 안에 정답이 없던 비율", 960, 95, size=44, color=GRAYT, out="ahead"),
    label("deep", "딥러닝 시대를 연 연구", 960, 95, size=50, color=GOLDT),
    label(0.3, "알렉스넷", 520, 205, size=50, color=LIGHT),
    X("nxg1_wall", 0.3, x=520, y=455, cols=40, rows=25, cs=15, draw=0, red=[153, "p153"], rdur=1.2, win="ahead", seed=11),
    word("p153", "15.3%", 520, 730, size=78, color=GOLDT),
    label("e26", "2위 팀", 1400, 205, size=50, color=GRAYT),
    X("nxg1_wall", "e26", x=1400, y=455, cols=40, rows=25, cs=15, draw=0, red=[262, "p262"], rdur=1.4, seed=12),
    word("p262", "26.2%", 1400, 730, size=78, color=REDT),
    label("ahead", "크게 앞섬", 520, 805, size=40, color=GOLDT),
    label("miss", "낮을수록 좋음", 1400, 805, size=36, color=GRAYT),
    src(0, "알렉스넷 논문 (NIPS 2012)"),
], {"cue": {"miss": "놓친", "p153": "15.3%", "e26": "2위", "p262": "26.2%", "ahead": "앞질렀고,", "deep": "딥러닝"}}, trans="dissolve")

# ===================================================================== 45 — 장비 (실사): 게임용 그래픽카드 한 장 → '두'에서 두 번째 → 해 궤적 다섯(+점선 하나) = 닷새에서 엿새
put(45, [
    cine(0, 520, 410, 920, 640, img="gtx580", zoom=(1.45, 1.55), fx=0.5, fy=0.48, feather=0.2, grade="saturate(0.65) brightness(0.6) contrast(1.35)"),
    cine("two", 1400, 410, 920, 640, img="gtx580", zoom=(1.8, 1.9), fx=0.62, fy=0.5, feather=0.2, fin=0.5, grade="saturate(0.65) brightness(0.6) contrast(1.35)"),
    label("gpu", "게임용 그래픽카드 · GeForce GTX 580", 960, 92, size=42, color=LIGHT),
    word("two", "두 장", 960, 450, size=120, color=GOLDT),
    X("nxg1_days", "days", x=700, y=800, n=6, r=56, gap=14, step=0.3, dash=1),
    word("days", "닷새에서 엿새", 1450, 790, size=62, color=LIGHT, dt=0.3),
    src(0, "Photo: Fritzchens Fritz, CC0 · 알렉스넷 논문 (NIPS 2012)"),
], {"cue": {"gpu": "게임용", "two": "*두", "days": "닷새에서"}}, trans="dissolve")

# ===================================================================== 46 — (칠판) 논문 문장: 모래시계 위쪽의 칩·데이터가 떨어져 아래쪽에 금빛 '결과'가 쌓임
put(46, [
    I("text", 0.2, s="“…simply by waiting for faster GPUs and bigger datasets…”", x=960, y=110, size=40, font="serif", color=LIGHT, enter="wipe", w=1200, dur=1.6),
    label(0.3, "알렉스넷 논문 · NIPS 2012", 960, 180, size=36, color=GRAYT),
    X("nxg1_glass", 0.4, x=600, y=520, w=240, h=250, draw=1.0, flow="wait", fdur=3.0),
    label("fast", "더 빠른 그래픽카드", 1330, 330, size=46, color=LIGHT),
    label("data", "+ 더 큰 데이터", 1330, 410, size=46, color=LIGHT),
    word("wait", "기다리기만 해도", 1330, 540, size=84, color=GOLDT),
    I("underline", "wait", dt=0.7, x=1330, y=585, w=620, color=GOLDT, width=8),
    label("res", "결과는 더 좋아진다", 1330, 690, size=54, color=REDT),
    label("res", "결과", 820, 760, size=40, color=GOLDT, dt=0.3),
], {"cue": {"fast": "빠른", "data": "데이터를", "wait": "기다리기만", "res": "결과는"}}, bg="chalk", trans="dissolve")
