"""전기요금 편 화면의 공통 자리 — 네 파트가 같은 값표·이름표·동전·손잡이를 같은 자리에 쓰게 한다 (왼쪽 = 공장, 오른쪽 = 우리 집).

값표 한 장 = [시각, "182원", 색, "2025년"(, 아래 작은 글)]. 색: r = 더 내는 쪽, b = 덜 내는 쪽, k = 견줄 쪽이 아직 없음. 시각은 초 또는 "낱말".
해가 앞 장보다 작으면 위로 넘어가고(옛날로), 크면 내려와 덮는다(지금으로). 같은 해로 바꾸면 내려와 덮는다.
"""
from __future__ import annotations

from ._cutkit import el, src, tag, txt

X = {"f": 560, "h": 1360}                                    # 공장 · 우리 집 가운데
NAME = {"f": "공장", "h": "우리 집"}
AVG = "한 해 평균 · 부가세·기금 뺌 · EPSIS"                     # 값표 둘이 선 장면의 출처 꼬리 (앞에 해를 붙임)
STAIR6, STAIR3 = [1, 2.07, 3.1, 4.62, 6.88, 11.69], [1.54, 3.1, 4.62]      # 2016년 누진 단계 값 ÷ 그때 첫 단(60.7원): 6단계 → 3단계(93.3·187.9·280.6원)


def book(t, side: str, vals: list, big: bool = True, x: int | None = None, y: int | None = None, s: float | None = None, name: bool = True, **kw) -> list:
    """값표 뭉치 하나(+이름표). big = 값표만 크게, 아니면 계량기 밑 작은 것. kw 는 el_book 에 (lift, fan, sub, d …). enter="none" 이면 처음부터 서 있음."""
    x, y, s = x or X[side], y or (455 if big else 655), s or (1.42 if big else 0.86)
    enter = kw.pop("enter", None)
    e = {"in": enter} if enter else {}
    out = [el("el_book", t, x=x, y=y, s=s, vals=vals, **e, **kw)]
    if name and big:
        out.append(el("el_plate", t, s=NAME[side], x=x, y=y - 270 * s / 2 - 62, size=50, **e))
    return out


def pair(f: list, h: list, t=0, big: bool = True, **kw) -> list:
    """공장·우리 집 값표 둘이 처음부터 서 있음."""
    kw.setdefault("enter", "none")
    return [*book(t, "f", f, big, **kw), *book(t, "h", h, big, **kw)]


def meter(t, side: str, spin=1.2, v=None, **kw) -> dict:
    """작은 값표(big=False) 위에 걸린 계량기. 숫자창은 비움(쓴 양의 근거가 없음) — 전열기 장면에서만 v 를 준다."""
    return el("el_meter", t, x=kw.pop("x", X[side]), y=kw.pop("y", 318), s=kw.pop("s", 0.64), n=kw.pop("n", 4), dec=0, v=0 if v is None else v, spin=spin, lab=NAME[side], lc="k", lk="w", **kw)


def coins(t, side: str, v, big: bool = True, **kw) -> dict:
    """값표 밑의 1원 동전. v = 닢 수 또는 [[시각, 닢 수], …] (앞뒤 시각을 적어 그 사이에 한 닢씩)."""
    return el("el_coins", t, x=kw.pop("x", X[side]), y=kw.pop("y", 712 if big else 826), al="c", v=v, r=kw.pop("r", 26 if big else 20), cols=kw.pop("cols", 12), **kw)


def knobs(t, a: dict, y: int = 430, s: float = 1.12, **kw) -> list:
    """요금 손잡이 셋. a = {"big": 눈금 또는 [[시각, 눈금]…], "small": …, "home": …}. kw = {"big": {lit, hi, mk, ghost}, …}. 2023년 5월까지 올린 자리 = 눈금 2."""
    return [el("el_knob", t, x=x, y=y, s=s, lab=lab, ls=46, a=a[k], **kw.get(k, {})) for k, x, lab in (("big", 400, "큰 공장"), ("small", 960, "작은 공장"), ("home", 1520, "우리 집"))]


__all__ = ["X", "NAME", "AVG", "STAIR6", "STAIR3", "book", "pair", "meter", "coins", "knobs", "el", "src", "tag", "txt"]
