"""전기요금 편 — 전(轉) 화면: 값은 이미 2019년에 한 번 뒤집혔고, 내려온 건 우리 집 요금이었다. 근거 = docs/편/elec/06_샷표.md 의 j_* 줄.

왼쪽 = 공장, 오른쪽 = 우리 집. 빨강 = 더 내는 쪽, 파랑 = 덜 내는 쪽, 검정 = 견줄 쪽이 없음. 소리는 _el_sound.py 가 넣으므로 조각의 자동 소리는 끈다(sfx=[]).
j_2019 는 j_before, j_three 앞부분은 j_six, j_wide 는 j_same 장면에 이어진다.
"""
from __future__ import annotations

import json
from pathlib import Path

from ._cutkit import fl, num, ph, shot, title
from ._el_kit import AVG, STAIR3, STAIR6, X, book, coins, el, src, txt

_T = json.loads((Path(__file__).parent / "data" / "el_times.json").read_text(encoding="utf-8"))


def _gap(beat: str, a: str, z: str) -> float:
    """그 비트 안 두 낱말 사이 초 (효과음과 같은 시각표)."""
    at = {w: t for w, t in reversed(_T[beat]["w"])}
    return at[z] - at[a]


def _eio_inv(y: float) -> float:
    """엔진의 eio(들고 나며 느려짐)에서 값이 y 가 되는 때(0~1)."""
    return (y / 4) ** (1 / 3) if y < 0.5 else 1 - ((1 - y) * 2) ** (1 / 3) / 2


def plate(side: str, x: int, y: int, size: int = 50, t=0, **kw) -> dict:
    return el("el_plate", t, s={"f": "공장", "h": "우리 집"}.get(side, side), x=x, y=y, size=size, **{"in": "none", **kw})


def frame(t, x: int, y: int, s: float, **kw) -> dict:
    """값표에 노란 테두리."""
    w, h = 190 * s + 9, 135 * s + 9
    return el("line", t, pts=[[x, y - h], [x + w, y - h], [x + w, y + h], [x - w, y + h], [x - w, y - h], [x, y - h]], c="y", w=18, d=0.45, **kw)


def paper(t, x, y, w, h, *els, bg="#f6edd3", **kw) -> dict:
    return el("card", t, x=x, y=y, w=w, h=h, bg=bg, r=8, els=list(els), sfx=[], **kw)


VIS: dict = {}

# ---------------------------------------------------------------- 정점: 2025년 두 장이 넘어가다 멈추고 → 2019년으로 함께 떨어짐 (j_before + j_2019)
FX, HX, BY, BS = 500, 1420, 545, 1.72
HIT = "2019년에-0.2"                                              # 효과음의 쾅과 같은 때
_lift = [["이미", 0], ["이미+0.45", 0.34], ["뒤집혔습니다", 0.34], ["뒤집혔습니다+0.45", 0.7], ["한 해 평균", 0.5], ["평균으로+0.1", 0.62], ["2019년에-0.24", 0.86], ["2019년에-0.2", 0]]


def _top(side, x, old, new, c0, c1):
    return book(0, side, [[0, old, c0, "2025년"], [HIT, new, c1, "2019년"]], x=x, y=BY, s=BS, name=False, enter="none", d=0.26, lift=_lift,
                sc=[[0, 1], ["2019년에-0.06", 1], ["2019년에+0.02", 1.045], ["2019년에+0.3", 1]])


VIS["j_before"] = [shot(
    "steel",
    *_top("f", FX, "182원", "106.6원", "r", "r"), *_top("h", HX, "159원", "105.0원", "b", "b"),
    plate("f", FX, 248, 54), plate("h", HX, 248, 54),
    src(0.3, "2025년 " + AVG, te=HIT),
    el("rect", "뒤집혔습니다", x=-40, y=-40, w=2000, h=1160, c="#05070b", a=0.22, te="2019년에-0.3", ind=0.5),
    title("2019년에-0.1", "2019년", x=960, y=178, size=128, c="k", al="c", **{"in": "stamp"}, sfx=[]),
    frame("더 비쌌습니다", FX, BY, BS),
    num("공장이", "1.6", "원", x=960, y=530, size=120, c="k", uc="k", usize=54, al="c"),
    txt("공장이+0.1", "차이", x=960, y=620, size=56, c="k", al="c"),
    src("2019년에+0.35", "2019년 " + AVG),
)]

# ---------------------------------------------------------------- 46장이 모두 파랑, 마지막 한 장만 빨강
_fan = dict(x=960, y=366, s=1.36, py=135, sc=[[0, 1.42], ["46년-0.55", 1.42], ["46년-0.25", 1]])      # 크게 섰다가 펴지며 물러남
VIS["j_46"] = [shot(
    "navy",
    el("el_book", 0, **_fan, **{"in": "none"}, vals=[[0, "106.6원", "r", "2019년"]], fan=[["46년-0.3", 0], ["46년+0.4", 1]], fc="b", te="한 번도"),
    el("el_book", "한 번도", **{**_fan, "sc": 1}, **{"in": "none"}, vals=[[0, "", "r", ""]], fan=1, fc="r"),
    plate("f", 960, 88, 48, te="46년-0.35"),
    title("46년+0.2", "1973~\n2018년", x=92, y=650, size=84, c="w"),
    txt("46년+0.3", "공장이 더 쌈", x=92, y=800, size=46, c="B"),
    title("한 번도", "2019년", x=1828, y=702, size=84, c="w", al="r"),
    txt("한 번도+0.12", "공장이 더 비쌈", x=1828, y=800, size=46, c="R", al="r"),
    src("46년+0.6", "해마다 집과 견줌 · EPSIS"),
)]

# ---------------------------------------------------------------- 2015년: 공장이 16원 싸게 → 2006년 52닢이 16닢으로
CX = [453 + 94 * i for i in range(13)]                            # 동전 열셋 줄 × 네 닢 = 52닢(2006년), 남는 네 줄 = 16닢(2015년)
R0, R1, PUSH = CX[0] - 120, CX[9] - 120, 1.55                      # 공장 쪽 나무판이 미는 길과 시간


def _wood_bar(x, s, size, **kw):
    """동전 줄 양 끝의 나무 자(왼쪽 공장 · 오른쪽 우리 집)."""
    ticks = [el("rect", 0, x=(0 if s == "우리 집" else 110 - (34 if k % 5 == 0 else 20)), y=14 + k * 25, w=(34 if k % 5 == 0 else 20), h=4, c="rgba(60,35,10,0.75)", **{"in": "none"}) for k in range(21)]
    tx = 68 if s == "우리 집" else 42
    return el("card", 0, x=x, y=541, w=110, h=530, bg="#d9b272", r=6, sfx=[], els=[*ticks, txt(0, "\n".join(s.replace(" ", "")), x=tx, y=265, size=size, c="k", al="c", lh=1.15, **{"in": "none"})], **{"in": "none"}, **kw)


def _col(i: int) -> dict:
    v = [[0.05 + 0.06 * i, 0], [0.23 + 0.06 * i, 4]]
    if i < 9:
        d = round(PUSH * _eio_inv(max(0.004, min(1, (CX[i] - 64 - CX[0] + 64) / (R1 - R0) + 0.012))), 2)
        v += [[f"공장 요금이+{d}", 4], [f"공장 요금이+{d + 0.08:.2f}", 0]]
    return el("el_coins", 0, x=CX[i], y=400, v=v, r=43.5, cols=1, al="c")


VIS["j_2015"] = [
    shot("steel",
         *book(0, "f", [[0, "106.6원", "r", "2019년"], ["2015년만+0.05", "107.4원", "b", "2015년"]], enter="none"),
         *book(0, "h", [[0, "105.0원", "b", "2019년"], ["2015년만+0.05", "123.7원", "r", "2015년"]], enter="none"),
         title("2015년만+0.2", "2015년", x=960, y=190, size=128, c="k", al="c"),
         coins(0, "h", [["16원-0.1", 0], ["16원+0.8", 16]], x=1390, y=738, r=28, cols=8),
         num("16원-0.1", "16", "원 차이", x=960, y=768, size=124, c="r", uc="k", usize=60, al="c"),
         src("2015년만+0.5", "2015년 " + AVG), at="2015년만"),
    shot("wood",
         *[_col(i) for i in range(13)],
         _wood_bar(1701, "우리 집", 58),
         _wood_bar(R0, "공장", 62, mv=[["공장 요금이", 0, 0], [f"공장 요금이+{PUSH}", R1 - R0, 0]]),
         title(0.1, "2006년", x=278, y=176, size=104, te="줄어든-0.15"),
         num("차이가", "52", "원 차이", x=720, y=176, size=140, c="w", usize=70, te="줄어든-0.15"),
         txt("집보다+0.2", "2006→2015년", x=150, y=676, size=46, c="y"),
         txt("집보다+0.2", "공장 +45원 · 집 +9원", x=150, y=744, size=56),
         title("줄어든-0.1", "2015년", x=150, y=352, size=104),
         num("줄어든", "16", "원 차이", x=150, y=532, size=230, c="y", usize=96),
         src(0.5, "집과 공장의 차이 · 2006년과 2015년 · EPSIS"), at="한때는"),
]

# ---------------------------------------------------------------- 공장 값은 4년 동안 제자리
VIS["j_flat"] = [shot(
    fl("el_river_smoke", 5.8, grad="b", ga=0.66, dark=0.06, con=1.2, br=1.06, z=[1.38, 1.44], fx=0.68, fy=0.5),
    *book(0, "한국 공장", [["2015년부터-0.5", "107.4원", "k", "2015년"], *[[f"4년+{0.1 + 0.25 * k:.2f}", v, "k", y] for k, (v, y) in enumerate((("107.1원", "2016년"), ("107.4원", "2017년"), ("106.5원", "2018년"), ("106.6원", "2019년")))]],
          x=1356, y=520, s=1.86, name=False, enter="drop", d=0.18),
    plate("한국 공장", 1356, 200, 56, t=0.1, **{"in": "fade"}),
    txt("2015년부터", "1938년 미국", x=92, y=826, size=38, f="mid"),
    txt("4년", "4년 내내", x=92, y=500, size=72),
    num("4년+0.9", "1원 안쪽", x=92, y=624, size=150),
    src(0.5, "한국 산업용 한 해 평균 · 2015~2019년 · EPSIS"),
)]

# ---------------------------------------------------------------- 내려온 건 우리 집
_dn = [["우리-0.1", 0, 0], ["우리+0.5", 0, 212]]
_hx, _hy, _hs = 1310, 338, 1.5
VIS["j_home"] = [shot(
    ph("el_dobong", grad="bl", ga=0.66, dark=0.24, z=[1.03, 1.08]),
    *[el("line", 0, pts=[[_hx + k * 154, -400], [_hx + k * 154, _hy - 218]], c="#d9d3c2", w=8, d=0, mv=_dn) for k in (-1, 1)],
    *book(0, "h", [[0, "123.7원", "k", "2015년"], ["우리+0.1", "105.0원", "b", "2019년"]], x=_hx, y=_hy, s=_hs, name=False, enter="none", d=0.3, mv=_dn),
    title(0.12, "우리 집", x=92, y=560, size=104),
    el("tri", "우리+0.1", x=150, y=735, s=52, c="B", dir="d"),
    num("우리+0.1", "18.7", "원", x=226, y=730, size=180, c="B", uc="w"),
    src(0.3, "주택용 한 해 평균 · 2015년에서 2019년 · EPSIS"),
    trans="whip")]

# ---------------------------------------------------------------- 여섯 단 계단 → 세 단 (j_six + j_three 앞)
_st = dict(x=664, y=507, s=1.04, tone="c")
_s6 = _gap("j_six", "많이", "여섯이었습니다") / 5
_SX, _SW, _SB, _SU = 92.0, 1144 / 6, 850.2, 58.24                  # el_stairs 가 _st 자리에서 그리는 왼쪽 끝 · 단 너비 · 바닥 · 한 배 높이


def _mix(f: float) -> str:
    """콘크리트 단의 색(바닥 0 → 열두 배 높이 1)."""
    return "#" + "".join(f"{round(a + (b - a) * f):02x}" for a, b in zip((0x7c, 0x81, 0x85), (0xa9, 0xad, 0xb0)))


def _step(i: int) -> dict:
    """아직 서지 않은 단은 아무것도 안 보이게, 단 하나씩만 세움 (el_stairs 는 높이 0 인 단에도 바닥선·이름표를 그림). 크기·색은 el_stairs 와 같음."""
    h, t = STAIR6[i] * _SU, f"많이+{_s6 * i:.2f}"
    ox, oy, n = _SX + _SW * i + 40, 840.0, max(2, round(STAIR6[i] * 2))
    st, now = {"in": "none"}, []
    x0, top = _SX + _SW * i - ox, _SB - h - oy
    for k in range(n):                                              # 위로 갈수록 밝은 띠
        now.append(el("rect", 0, x=x0, y=top + h * k / n, w=_SW + 0.6, h=h / n + (0.8 if k < n - 1 else 0), c=_mix(STAIR6[i] * (1 - (k + 0.5) / n) / 12), **st))
    prev = [[x0, _SB - STAIR6[i - 1] * _SU - oy]] if i else []
    now.append(el("line", 0, pts=[*prev, [x0 if i else x0 + 6, top], [x0 + _SW - 6, top]], c="r", w=12.5, d=0.26))
    gh = min(124.8, h)
    now += [el("rect", 0, x=x0 + 6.2, y=top + gh * k / 16, w=_SW - 12.5, h=gh / 16, c=f"rgba(255,210,60,{0.75 * (1 - gh / 124.8 * (k + 0.5) / 16):.3f})", **st) for k in range(16)]
    now += [el("rect", 0, x=x0 + 4.2, y=top - 7.3, w=_SW - 8.3, h=14.6, c="#ffd333", **st),
            el("t", 0, s=f"{i + 1}단계", x=x0 + _SW / 2, y=_SB - 27 - oy, size=37.4, al="c", c="#2e3235", **st)]
    return el("card", t, x=ox + 0.5, y=oy + 0.5, w=1, h=1, bg="#7c8185", els=now, sfx=[], **{"in": "fade"}, te=f"많이+{_s6 * 5 + 0.5:.2f}")


VIS["j_six"] = [shot(
    "concrete",
    *[_step(i) for i in range(6)],
    # 여섯이 다 선 뒤 이어받아 셋으로 합쳐짐. 합쳐지는 동안은 디딤판 불을 끔(el_stairs 의 불은 윤곽선보다 먼저 세 단 자리로 건너뜀)
    el("el_stairs", "정부가-0.02", **_st, h0=STAIR6, h1=STAIR3, m=[["정부가", 0], ["셋으로", 1]], te="셋으로+0.1", **{"in": "none"}),
    el("el_stairs", f"많이+{_s6 * 5 + 0.5:.2f}", **_st, h0=STAIR6, h1=STAIR3, on=6, te="정부가-0.02", **{"in": "none"}),
    el("el_stairs", "셋으로", **_st, h0=STAIR6, h1=STAIR3, on=3, m=1),
    title(0.1, "누진제", x=92, y=200, size=124, te="2016년-0.35"),
    txt(0.3, "한 칸 값 기준", x=92, y=306, size=46, c="c", te="2016년-0.35"),
    txt("여섯이었습니다", "첫 단의", x=1300, y=238, size=60),
    num("여섯이었습니다+0.1", "11.7", "배", x=1296, y=362, size=190, c="R", te="셋으로-0.15"),
    title("2016년", "2016년 12월", x=92, y=200, size=124),
    num("셋으로", "3", "배", x=1296, y=430, size=340, c="B", usize=150),
    src(0.5, "산업부 2016-11-24"),
    at="요금은")]                                                    # '내려온 건 우리 집 요금' 답이 1.5초 서 있은 뒤

VIS["j_three"] = [shot(
    ph("el_bulb", grad="r", ga=0.7, dark=0.12, z=[1.02, 1.1], fx=0.5, fy=0.45),
    *book(0, "h", [[0, "121.5원", "k", "2016년"], ["13원을-0.1", "108.5원", "b", "2017년"]], x=1300, y=470, s=1.5, name=False, enter="drop", d=0.3),
    plate("h", 1300, 204, 50),
    el("tri", "13원을", x=1120, y=796, s=52, c="B", dir="d"),
    num("13원을", "13", "원", x=1196, y=792, size=180, c="B", usize=100),
    src(0.4, "주택용 한 해 평균 · 2016년과 2017년 · EPSIS"),
    at="한 칸에")]

# ---------------------------------------------------------------- 2018년 폭염 · 2019년부터 여름마다
VIS["j_heat"] = [shot(
    "wall",
    el("el_ac", 0, x=1240, y=352, s=1.3, blow=[[0, 0], ["폭염", 0], ["폭염+0.4", 1]], **{"in": "none"}),
    title(0.15, "2018년", x=92, y=236, size=150, c="k"),
    txt("폭염", "그해 여름만", x=96, y=366, size=54, c="k"),
    paper("두", 1420, 690, 470, 260, title(0, "7·8월", x=235, y=130, size=146, c="k", al="c", **{"in": "none"}), bg="#ffdc5c", rot=4, **{"in": "drop"}),
    paper("여름", 452, 690, 720, 330,
          txt(0, "집마다 평균", x=44, y=62, size=52, c="k", **{"in": "none"}),
          el("tri", 0, x=92, y=180, s=44, c="b", dir="d", **{"in": "none"}),
          num(0, "19.5", "%", x=160, y=176, size=170, c="b", uc="b", usize=120, **{"in": "none"}),
          txt(0, "정부 예상", x=676, y=282, size=52, c="k", al="r", **{"in": "none"})),
    src(0.4, "산업부 2018-08-07"),
)]

_note = dict(px=480, py=600, sc=[["공장이-0.35", 1], ["공장이+0.05", 0.5]], mv=[["공장이-0.35", 0, 0], ["공장이+0.05", 960, 80]])      # 쪽지가 작아지며 두 값표 사이로 (옮김은 줄어든 배율로 셈)
VIS["j_summer"] = [shot(
    ph("el_acwall", grad="lb", ga=0.62, dark=0.1, z=[1.03, 1.12], fy=0.41),
    title(0.15, "2019년", x=92, y=240, size=150),
    el("mark", "2019년이", x=92, y=322, w=517, h=20, c="y", mul=0, sfx=[]),
    txt(0.3, "사진은 유럽", x=92, y=826, size=38, f="mid"),
    paper("아예", 480, 600, 760, 270, title(0, "7·8월", x=44, y=135, size=150, c="k", **{"in": "none"}),
          el("stamp", "여름마다", s="해마다", x=584, y=132, size=90, c="b", r=-7, sfx=[]), bg="#ffdc5c", rot=-2, **_note, **{"in": "drop"}),
    *book("공장이", "f", [[0, "106.6원", "r", "2019년"]], y=640, s=0.9, enter="left"), *book("공장이", "h", [[0, "105.0원", "b", "2019년"]], y=640, s=0.9, enter="right"),
    frame("비쌌던", X["f"], 640, 0.9),
    txt("그해입니다", "같은 해", x=960, y=790, size=72, c="y", al="c"),
    src(0.4, "산업부 2019-07-01", te="공장이"),
    src("공장이+0.3", "2019년 " + AVG),
)]

# ---------------------------------------------------------------- 2022년까지 거의 같은 값 → 2025년 크게 벌어짐 (j_same + j_wide)
_mf = [["둘은", 0, 0], ["둘은+0.5", 112, 0], ["공장이", 112, 0], ["공장이+0.5", -60, 0]]
_mh = [[t, -x, 0] for t, x, _ in _mf]
VIS["j_same"] = [shot(
    "steel",
    *book(0, "f", [[0, "106.6원", "r", "2019년"], ["올리기", "118.7원", "b", "2022년"], ["공장이", "182원", "r", "2025년"]], enter="none", name=False, mv=_mf),
    *book(0, "h", [[0, "105.0원", "b", "2019년"], ["올리기", "121.3원", "r", "2022년"], ["공장이", "159원", "b", "2025년"]], enter="none", name=False, mv=_mh),
    plate("f", X["f"], 201, mv=_mf), plate("h", X["h"], 201, mv=_mh),
    txt("같은", "2017~2022년 내내", x=960, y=722, size=54, c="k", al="c", te="공장이-0.2"),
    title("같은+0.15", "4원 안쪽", x=960, y=812, size=104, c="k", al="c", te="공장이-0.2"),
    coins(0, "f", [["크게", 0], ["크게+0.7", 23]], x=500, y=738, r=31, cols=12),
    num("비싸진+0.15", "23", "원 차이", x=1090, y=772, size=170, c="r", uc="k", usize=80),
    src("올리기+0.4", "2022년 " + AVG, te="공장이-0.2"),
    src("공장이+0.3", "2025년 " + AVG),
)]
