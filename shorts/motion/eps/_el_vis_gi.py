"""전기요금 편 화면 — 기 파트 (g_hook ~ g_ask). 근거 = docs/편/elec/06_샷표.md, 공통 자리 = _el_kit.py. 왼쪽 = 공장, 오른쪽 = 우리 집.

효과음은 _el_sound.py 가 낱말에 맞춰 넣으므로 조각의 자동 소리는 끈다(sfx=[]). cam 은 [초, x, y, 배율] — 장면 시작부터 초라서 목소리를 다시 만들면 같이 옮길 것.
"""
from __future__ import annotations

import csv
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

from ._cutkit import fl, num, ph, shot, title
from ._el_kit import AVG, X, book, coins, el, meter, pair, src, tag, txt

US38 = "1938년 미국"
NONE = {"in": "none"}                                                 # 처음부터 서 있음
_rows = csv.DictReader(x for x in (Path(__file__).parent / "data" / "el_epsis_price.csv").read_text(encoding="utf-8").splitlines() if not x.startswith('"#'))
PRICE = {int(r["year"]): (Decimal(r["산업용"]), Decimal(r["주택용"])) for r in _rows}      # 해 → (공장, 집) 한 칸 값


def _won(v: Decimal) -> str:
    return f"{v.quantize(Decimal('0.1'), ROUND_HALF_UP)}원"


OLD_F, OLD_H = PRICE[1973]                                            # 5.86 · 15.14 (F14)
assert (_won(OLD_F), _won(OLD_H)) == ("5.9원", "15.1원") and OLD_F * 2 < OLD_H
BACK = (2015, 2005, 1995, 1985)                                       # 넘겨 볼 해. 네 해 모두 공장이 쌈(뒤집힌 2019년은 아직 말하지 않음)
assert all(PRICE[y][0] < PRICE[y][1] for y in BACK)


def _us(t=0.15, x=1828, y=890, **kw):
    return src(t, US38, x=x, y=y, al="r", size=34, **kw)


def _half() -> list:
    """값표가 1973년까지 넘어간 뒤 위로 물러나고, 그 밑에 막대 둘(높이 = 실제 비율)과 집 막대의 절반 금."""
    floor, H, k, up = 836, 300, 1.1 / 1.72, [["집의-0.35", 1], ["집의+0.05", 1.1 / 1.72]]
    half, sh = floor - H / 2, dict(big=True, y=382, s=1.72, name=False, enter="none", d=0.24, sc=[[0, 1], *up], py=(340 - 382 * k) / (1 - k))
    out = []
    for i, (side, c, now, nc, lab) in enumerate((("f", "b", "182원", "r", "공장"), ("h", "r", "159원", "b", "우리 집"))):
        vals = [[0, now, nc, "2025년"], *[[f"예전엔+{j * 0.42:.2f}", _won(PRICE[y][i]), c, f"{y}년"] for j, y in enumerate(BACK)], ["1973년에", _won(PRICE[1973][i]), c, "1973년"]]
        h = round(H * float(PRICE[1973][i] / OLD_H))
        out += [*book(0, side, vals, px=X[side], **sh), el("bar", "집의", x=X[side] - 110, y=floor, w=220, h=h, c=c, d=0.4),
                el("el_plate", 0, s=lab, x=X[side], y=676, size=50, mv=[[0, 0, 0], ["집의-0.35", 0, 0], ["집의+0.05", 0, floor + 48 - 676]], **NONE)]
    return [*out, el("line", "집의-0.1", pts=[[380, floor], [1540, floor]], c="k", w=7, d=0.3),
            el("line", "절반도", pts=[[400, half], [1520, half]], c="k", w=20, d=0.35), el("line", "절반도", pts=[[400, half], [1520, half]], c="y", w=11, d=0.35),
            tag("절반도+0.2", "집의 절반", 960, half - 60, size=58, al="c", sfx=[]),
            src("예전엔", "그해 한 해 평균 · EPSIS", x=92, y=890, te="1973년에"), src("1973년에+0.25", "1973년 한 해 평균 · EPSIS", x=92, y=890)]


def _split() -> list:
    """가운데 철탑에서 왼쪽은 굵은 선 하나로 공장까지, 오른쪽은 전봇대를 세워 가며 집 여섯 채로. 모두 같은 땅(y=800)에 섬."""
    W, G, hs = "#ffffff", 800, 0.42
    dim = lambda t, x, w, **kw: el("rect", t, x=x - w / 2, y=G - 7, w=w, h=20, r=10, c="rgba(0,0,0,0.42)", **kw)                # noqa: E731  땅 그림자
    out = [el("rect", 0, x=-60, y=G, w=2040, h=340, c="rgba(4,14,40,0.42)", **NONE), dim(0, 335, 610, **NONE), dim(0, 820, 260, **NONE),
           el("line", 0, pts=[[-40, G], [1960, G]], c=W, w=6, d=0),
           el("el_icon", 0, what="tower", x=820, y=G - 320, s=1.6, c=W, **NONE), el("el_icon", 0, what="factory", x=335, y=G - 220, s=1.1, **NONE),
           el("el_wire", "전기를+0.12", pts=[[668, 276], [405, 524]], c=W, w=28, d=0.7, sag=36, n=3, sp=300)]
    prev = [972, 276]
    for i, x in enumerate((1130, 1430, 1730)):
        t = lambda d=0.0, i=i: f"집집마다+{i * 0.42 + d:.2f}"                # noqa: E731
        out += [el("el_icon", t(), what="pole", x=x, y=G - 210, s=1.05, c=W), el("el_wire", t(), pts=[prev, [x, 406]], c=W, w=6, d=0.3, sag=26, n=2, sp=160)]
        for d, q in ((0.14, -1), (0.24, 1)):
            hx = x + q * 75
            out += [el("el_wire", t(d), pts=[[x + q * 72, 476], [hx, G - 155]], c=W, w=6, d=0.2, n=1, sp=90), dim(t(d), hx, 140), el("el_icon", t(d), what="house", x=hx, y=G - 200 * hs, s=hs)]
        prev = [x, 406]
    return out


VIS = {
    "g_hook": [shot(fl("el_river_switch", 2.23, rate=0.86, z=[1.02, 1.06], fy=0.3, grad="bl", ga=0.55, dark=0.0, br=1.2),            # 손이 손잡이를 쥔 채 돌림
                    _us(0, **NONE), txt(0.15, "2025년 한국", x=92, y=600, size=60), num("제일", "전기의 51%", x=92, y=730, size=180),
                    src("제일+0.3", "판매전력량 · EPSIS", x=92, y=890)),
               shot(fl("el_river_switch", 7.92, rate=0.7, z=[1.34, 1.38], fx=0.0, fy=0.34, grad="bl", ga=0.5, dark=0.0, br=1.2),     # 바늘이 크게 돌아감
                    _us(0, **NONE),
                    txt(0, "2025년 한국", x=92, y=600, size=60, **NONE),
                    num(0, "전기의 51%", x=92, y=730, size=180, **NONE),
                    src(0, "판매전력량 · EPSIS", x=92, y=890, **NONE), at="손님이")],

    "g_who": [shot(fl("el_river_steel", 20.45, z=[1.02, 1.1], fx=0.4, fy=0.97, grad="l", ga=0.4, dark=0.0, br=1.15),
                   _us(0, **NONE),
                   title("공장입니다-0.3", "산업용 전기", x=92, y=700, size=150),
                   src("공장입니다", "2025년 판매전력량의 51% · EPSIS", x=92, y=890))],

    "g_unit": [shot("wood",
                    el("el_strip", 0, x=480, y=800, s=0.95, n=3, plugs=[{"i": 1, "t": 0.5}], lamp=1, **NONE),
                    el("el_heater", 0, x=480, y=400, s=1.36, on=[[0, 0], ["전열기를+0.1", 0], ["전열기를+0.9", 1]], **NONE),
                    num(0.05, "1,000", "W", x=960, y=430, size=250, te="한 시간-0.12"),
                    tag("한 시간-0.1", "1,000W", 480, 640, size=64, al="c", sfx=[]),
                    el("el_meter", "한 시간-0.1", x=1170, y=490, s=1.16, n=4, dec=0, v=[["칸입니다", 0], ["칸입니다+0.22", 1]], spin=1.7, sfx=[], **{"in": "right"}),
                    num("한 칸", "1", "kWh", x=1496, y=450, size=250, usize=100),
                    src("한 칸+0.15", "1kW를 한 시간 = 1kWh", x=1496, y=620), at="1,000와트")],

    "g_182": [shot("steel",
                   el("el_meter", 0, x=960, y=476, s=0.52, n=4, dec=0, v=1, spin=1.2, sc=[[0, 1.45], ["182원을-0.55", 1.45], ["182원을-0.12", 1], ["우리-0.1", 1], ["우리+0.35", 0.865]],
                      mv=[[0, -276, 0], ["182원을-0.55", -276, 0], ["182원을-0.12", 0, 0], ["우리-0.1", 0, 0], ["우리+0.35", 0, -296]], **NONE),      # 앞 장면에서 넘어온 그 한 칸. 값 둘이 서면 위로 비킴
                   num(0, "1", "kWh", x=800, y=480, size=184, usize=74, te="182원을-0.55", **NONE),
                   *book("182원을", "f", [[0, "182원", "k", "2025년"], ["159원입니다", "182원", "r", "2025년"]], name=False), el("el_plate", "공장은", s="공장", x=X["f"], y=201, size=50),
                   *book("159원입니다", "h", [[0, "159원", "b", "2025년"]], name=False), el("el_plate", "159원입니다-0.35", s="우리 집", x=X["h"], y=201, size=50),
                   coins("둘 다", "f", [[0, 0], ["한 해", 23]], y=712, r=28, cols=8, sfx=[]),
                   tag("한 해", "23원 차이", 850, 752, size=64, sfx=[]),
                   src("182원을+0.3", "2025년 " + AVG, x=X["f"] + 110, y=690, al="c", te="우리"),
                   src("159원입니다+0.3", "2025년 " + AVG, x=X["h"], y=838, al="c"),
                   cam=[[0, 708, 440, 1.36], ["우리-0.2", 708, 442, 1.38], ["우리+0.37", 960, 512, 1.06]])],

    "g_1973": [shot("paper", *_half(), at="예전엔")],

    "g_why": [shot(fl("el_river_line", 2.25, rate=0.9, z=[1.04, 1.1], grad="b", ga=0.55, dark=0.0, br=1.3),
                   _us(0, **NONE),
                   title("싸게", "높은 전압", x=92, y=230, size=150), nosrc=True, at="큰"),
              shot("blue", *_split(),
                   tag("집집마다+0.7", "나누는 설비 값 · 길에서 새는 전기", 1430, 880, size=52, al="c", bg="#fff", sfx=[]),
                   src("집집마다+0.25", "에너지경제연구원 설명", x=820, y=880, al="c"), at="전기를", trans="whip", cam=[[0, 745, 510, 1.3], ["집집마다-0.3", 745, 510, 1.31], ["집집마다+0.2", 960, 540, 1]])],

    "g_decades": [shot(ph("el_yard1976", z=[1.0, 1.08], fy=0.4, grad="l", ga=0.6, dark=0.0, gray=1),
                       title("수십", "1970년대 울산", x=92, y=150, size=92),
                       *book("공장이-0.1", "f", [[0, "덜 냄", "b"]], x=250, y=745, s=0.8), *book("공장이+0.35", "h", [[0, "더 냄", "r"]], x=580, y=745, s=0.8),
                       src("공장이", "해마다 한 해 평균 · EPSIS", x=92, y=895), trans="dissolve")],

    "g_flip": [shot("steel",
                    *pair([[0, _won(OLD_F), "b", "1973년"], ["뒤집혔습니다", "182원", "r", "2025년"]], [[0, _won(OLD_H), "r", "1973년"], ["뒤집혔습니다", "159원", "b", "2025년"]],
                          y=480, s=1.72, d=0.18, lift=[[0, 0], ["그런데", 0], ["그런데+0.5", 0.3], ["뒤집혔습니다-0.16", 0.42], ["뒤집혔습니다-0.02", 0]]),
                    coins(0, "h", [[0, int(OLD_H - OLD_F)], ["뒤집혔습니다", int(OLD_H - OLD_F)], ["뒤집혔습니다+0.4", 0]], y=783, r=25, sfx=[]),           # 벌어진 값이 집 밑에서 공장 밑으로
                    coins(0, "f", [[0, 0], ["뒤집혔습니다", 0], ["뒤집혔습니다+0.6", 23]], y=783, r=25, sfx=[]),
                    src(0, "1973년 한 해 평균 · EPSIS", x=960, y=895, al="c", te="뒤집혔습니다"), src("뒤집혔습니다+0.25", "2025년 " + AVG, x=960, y=895, al="c")),
               shot(ph("el_nightview", z=[1.02, 1.1], fx=0.5, fy=0.75, grad="l", ga=0.4, dark=0.0, br=1.2),
                    *book("또", "h", [[0, "?", "k"], ["우리", "더 냄", "r"]], x=560, y=530, s=1.6, d=0.28, lift=[[0, 0], ["비싸게", 0], ["비싸게+0.35", 0.6], ["우리-0.3", 0.6], ["우리-0.03", 0]]),
                    tag("또", "또 뒤집히면", 560, 140, size=56, al="c", sfx=[]),
                    at="또", nosrc=True)],

    "g_ask": [shot("concrete",
                   meter(0, "f", v=1, y=300, s=0.66, spin=1.2, **NONE), meter(0, "h", v=1, y=300, s=0.66, spin=0.9, **NONE),
                   *pair([[0, "182원", "r", "2025년"]], [[0, "159원", "b", "2025년"]], big=False, y=676, s=1.15),
                   el("rect", "더", x=-60, y=-60, w=1020, h=1200, c="rgba(8,10,14,0.52)"),                                          # 공장 쪽이 어두워지고 우리 집만 남음
                   src("우리+0.15", "2025년 한 해 평균 · EPSIS", x=960, y=889, al="c"),
                   at="우리", cam=[[0, 960, 540, 1.0], [1.2, 960, 540, 1.01], [2.64, 1010, 548, 1.06]])],
}
