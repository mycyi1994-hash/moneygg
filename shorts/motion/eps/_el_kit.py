"""전기요금 2판 화면의 공통 자리 — 네 파트가 같은 전봇대·눈금·봉투를 같은 자리·같은 뜻으로 쓰게 한다. 왼쪽 = 공장, 오른쪽 = 우리 집.

물건은 모두 web/scenes/cut_el.js(el_…) · cut_ev.js(ev_…) 에 이미 있다. 각 C.kind 위 한 줄이 쓰는 법. 새 물건을 또 만들지 말 것(모자라면 그 물건에 매개변수를 더함).
시각은 초 또는 "낱말"(그 비트 대본에 있는 말의 앞부분).
"""
from __future__ import annotations

import csv
from pathlib import Path

from ._cutkit import el, src, tag, title, txt

NAME = {"f": "공장", "h": "우리 집"}
GROUND = "#8d8775"
# 전봇대의 형편(기울기, 도) — 파트 사이에 값이 이어지게 여기서만 정함
LEAN = {"start": 0, "2011": 3, "fuel": 9, "debt": 5, "steel": 2, "2025": 0, "april": 1.5, "now": 4.5}


def post(t=0, ground: bool = True, town: bool = True, **kw) -> list:
    """가운데 전봇대 한 벌(땅·왼쪽 공장·오른쪽 우리 집·전봇대). kw = el_post 의 tilt·debt·fac·crack·slot·drum·note·box·lab."""
    night = kw.get("night")
    out = [el("rect", t, x=-200, y=860, w=2320, h=420, c="#1a1d22" if night else GROUND)] if ground else []
    if town:
        out += [el("el_icon", t, what="factory", x=210, y=660, s=1.0), el("el_icon", t, what="house", x=1690, y=690, s=0.85)]
    return [{**e, "in": "none"} for e in out] + [el("el_post", t, x=930, y=862, **kw)]


def gauge(t=0, x: int = 960, y: int = 480, s: float = 1.2, **kw) -> dict:
    """요금 상자 속 눈금 둘. v = 공장 추, lv = 우리 집 추 (0~1). red = [[시각,"f"|"h"|""]] 더 내는 쪽. 축도 값도 없는 그림이라 숫자를 붙이지 않는다(8원 하나만 말과 함께)."""
    return el("ev_gauge", t, x=x, y=y, s=s, **kw)


# 눈금 자리(0~1): 색 막대의 길이(20 + 400v)가 실제 한 칸 값(EPSIS 해 평균)에 비례하게 셈함 — 두 쪽 차이를 부풀리지 않음 (2027-01-02 화면 사실 검수)
def lv(won: float) -> float:
    """한 칸 값(원) → 눈금 높이."""
    return round((2.0 * won - 20) / 400, 4)


PRICE = {int(r["year"]): (float(r["산업용"]), float(r["주택용"])) for r in csv.DictReader(x for x in (Path(__file__).parent / "data" / "el_epsis_price.csv").read_text(encoding="utf-8").splitlines() if not x.startswith('"#'))}
G = {str(y): (lv(PRICE[y][0]), lv(PRICE[y][1])) for y in (2011, 2016, 2017, 2018, 2022, 2023, 2024, 2025)}
G["2027"] = (lv(PRICE[2025][0] - 9), lv(PRICE[2025][1]))                     # 4월 공장 평균 9원 내림 (F84), 집은 그대로
HOME = G["2025"][1]                                                          # 2023년 5월에 멈춘 우리 집 추

__all__ = ["NAME", "LEAN", "G", "HOME", "lv", "post", "gauge", "el", "src", "tag", "title", "txt"]
