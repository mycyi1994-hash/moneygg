"""물건 판(engine cut) 화면 도우미 — 좌표는 1920×1080 화면 그대로. 조각 뜻은 web/scenes/cut.js, 기준은 docs/편집법.md.

자리 약속: 왼쪽 여백 92 · 왼쪽 위 꼬리표 y 24~82(장 안) → 제목은 y 130 부터 · 오른쪽 위(x 1640~1880, y 30~140)는 로고 자리라 비움 · 자막 띠 y 944~1030 → 그림은 y 920 까지.
"""
from __future__ import annotations


def shot(bg, *els, at=None, trans: str = "cut", **kw) -> dict:
    """bg = 바탕 이름("wall"·"wood"…) 또는 ph()/fl(). at = None(비트 시작) · 초 · "낱말"."""
    return {"bg": {"tex": bg} if isinstance(bg, str) else bg, "els": list(els), "trans": trans, **({"at": at} if at is not None else {}), **kw}


def ph(img: str, **kw) -> dict:
    """화면 가득 사진. grad='b'|'l'|'r'|'t' 글이 놓일 쪽을 어둡게, dark 0~0.6, z=[처음, 끝] 다가감, fx·fy 볼 자리, gray, blur."""
    return {"img": img, **kw}


def fl(film: str, at: float = 0.0, **kw) -> dict:
    """화면 가득 영상. at = 구간 안 시작 초."""
    return {"film": film, "at": at, **kw}


def el(k: str, t=0, **kw) -> dict:
    return {"k": k, "t": t, **kw}


def title(t, s, x=92, y=180, size=84, c="w", **kw) -> dict:
    """제목·이름·해: 굵은 명조."""
    return el("t", t, s=s, x=x, y=y, size=size, f="serif", c=c, **kw)


def num(t, s, unit="", x=92, y=330, size=190, c="y", usize=None, uc="w", **kw) -> dict:
    """큰 숫자 + 작은 단위."""
    return el("t", t, runs=[{"s": s, "size": size, "c": c}, *([{"s": unit, "size": usize or round(size * 0.5), "c": uc}] if unit else [])], x=x, y=y, size=size, **kw)


def txt(t, s, x=92, y=300, size=54, c="w", **kw) -> dict:
    return el("t", t, s=s, x=x, y=y, size=size, c=c, **kw)


def src(t, s, x=92, y=895, **kw) -> dict:
    return el("src", t, s=s, x=x, y=y, **kw)


def tag(t, s, x, y, bg="y", size=50, **kw) -> dict:
    return el("tag", t, s=s, x=x, y=y, bg=bg, size=size, **kw)
