"""전기요금 2판 화면의 공통 자리 — 네 파트가 같은 전봇대·눈금·봉투를 같은 자리·같은 뜻으로 쓰게 한다. 왼쪽 = 공장, 오른쪽 = 우리 집.

물건은 모두 web/scenes/cut_el.js(el_…) · cut_ev.js(ev_…) 에 이미 있다. 각 C.kind 위 한 줄이 쓰는 법. 새 물건을 또 만들지 말 것(모자라면 그 물건에 매개변수를 더함).
시각은 초 또는 "낱말"(그 비트 대본에 있는 말의 앞부분).
"""
from __future__ import annotations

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


# 눈금 자리(0~1): 파트가 바뀌어도 이어지게. 2016 집이 위 → 겨울에 내림 → 2023 집 8원 오르고 멈춤, 공장이 두 번 더 → 4월에 공장 9원 내림
G = {"2011": (0.30, 0.36), "2016": (0.42, 0.62), "2016w": (0.42, 0.44), "2023": (0.55, 0.50), "2023e": (0.72, 0.50), "2024": (0.86, 0.50), "2027": (0.80, 0.50)}

__all__ = ["NAME", "LEAN", "G", "post", "gauge", "el", "src", "tag", "title", "txt"]
