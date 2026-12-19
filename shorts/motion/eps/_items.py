"""공용 조각 도우미 (2026-12-19 부품 정리) — 모든 편이 쓰는 짧은 조각 함수: 비트 그림 V · 숫자 num · 글 text · 카드 card · 날짜 date ·
아이콘 icon · 출처 credit · 화면 가득 옛 영상 full · TV tv · 창 win · 사진 pic · 정지 사진 still · 이름표 lower · 원문 quote.

원래 오픈AI 편 도구(_oa.py)에 있던 것을 다른 편들(앤트로픽·엔비디아·버핏·골드·볼커…)이 빌려 쓰던 것 → 공용으로 옮김.
_oa.py 는 여기 것을 그대로 다시 내보내므로 옛 편의 `from ._oa import V, num` 도 그대로 돔. 새 편은 `from ._items import …`.
규칙: 화면 패널 1920×880, 가운데 (960, 440) · 글자·숫자는 가로 240~1800 · 세로 170~830 안 · 오른쪽 칸 글은 depth=0.
"""

from __future__ import annotations

from ._kit import I, kin, scard  # noqa: F401  (kin 은 화면 담당이 그대로 씀)
from ._nx import space

INK, NAVY, RED, YEL, GRAY, WHITE = "#1b1b1f", "#284161", "#8a373a", "#e1c870", "#7b7466", "#ffffff"
LINE = "#44413d"          # 선 그림 회색
PAPERW = "#ecebe6"        # 어두운 판 위 글(종이색)
CHALK = "#efeadf"         # 세로 쇼츠 어두운 판 위 출처 글


def full(t, clip, **kw) -> dict:
    """화면 가득 영상 (청문회·백악관·위성·NASA). 세피아 없이."""
    return I("footage", t, clip=clip, x=960, y=440, w=1920, h=880, frame="none", tint=0, clean=True, **{"in": "none", **kw})


def tv(t, clip, x=1200, y=420, w=760, h=428, label=None, **kw) -> dict:
    """작은 TV 틀 영상 (360p 백악관 영상 등)."""
    it = I("footage", t, clip=clip, x=x, y=y, w=w, h=h, frame="tv", tint=0, clean=True, **kw)
    if label:
        it["label"] = label
    return it


def win(t, clip, x, y, w, h, label=None, **kw) -> dict:
    """사진 틀(테이프) 속 영상."""
    it = I("footage", t, clip=clip, x=x, y=y, w=w, h=h, frame="photo", tint=0, clean=True, **kw)
    if label:
        it["label"] = label
    return it


def pic(t, img, x, y, w, h, cap=None, rot=0.0, **kw) -> dict:
    """사진 (폴라로이드 틀, 켄 번즈). cap = 아래 손글씨."""
    return I("photo", t, img=img, x=x, y=y, w=w, h=h, rot=rot, **({"caption": cap} if cap else {}), **kw)


def still(t, img, **kw) -> dict:
    """화면 가득 사진(정지 화면·위성)."""
    return I("photo", t, img=img, x=960, y=440, w=1920, h=880, frame="none", **{"in": "none", **kw})


def lower(t, name, sub=None, x=110, y=810) -> dict:
    """하단 이름표 (화면 고정)."""
    return I("lower", t, s=name, **({"sub": sub} if sub else {}), x=x, y=y, depth=0)


def quote(t, en, ko, src, x=960, y=440, w=1240, h=None, **kw) -> dict:
    """인용 카드: 영어 원문(남색) · 한국어(검정, 크게) · 출처(손글씨)."""
    rows = ([(en, 40, "serif", NAVY)] if en else []) + [(ko, 56, "serif", INK)] + ([(src, 36, "hand", GRAY)] if src else [])
    hh = h or round(sum(r[1] * 1.22 for r in rows) + 110)
    return scard(t, x, y, w, hh, rows, **kw)


def card(t, s, x, y, w=420, h=150, size=50, font="hand", color=INK, rot=0.0, **kw) -> dict:
    """작은 쪽지 카드 한 줄."""
    return scard(t, x, y, w, h, [(s, size, font, color)], rot=rot, **kw)


def date(t, s, x, y, **kw) -> dict:
    """날짜 쪽지 (노란 포스트잇 느낌)."""
    return scard(t, x, y, max(260, 38 * len(s) + 60), 120, [(s, 54, "hand", INK)], fill="#f6e27c", rot=kw.pop("rot", -0.03), **kw)


def num(t, v, x, y, size=180, color=RED, v0=None, **kw) -> dict:
    """촤라락 숫자. pre/suf/unit 은 kw 로."""
    return I("num", t, v=v, v0=v if v0 is None else v0, x=x, y=y, size=size, color=color, **kw)


def text(t, s, x, y, size=64, font="serif", color=INK, **kw) -> dict:
    return I("text", t, s=s, x=x, y=y, size=size, font=font, color=color, **kw)


def icon(t, name, x, y, s=1.0, **kw) -> dict:
    return I("icon", t, name=name, x=x, y=y, s=s, **kw)


def credit(t, s) -> dict:
    """출처 글 (오른쪽 아래, 작게, 화면 고정)."""
    return I("text", t, s=s, x=1800, y=856, size=28, font="sans", color=GRAY, align="right", depth=0, z=8)


def V(items: list, group: str | None = None, **kw) -> dict:
    """비트 그림(vis): V([조각…], '그룹', dark=True, trans='slide', bg='desk' …)."""
    return {"kind": "items", "items": items, **({"group": group} if group else {}), **kw}


# ---- 선 그림·낱말 (원래 _oa_vis_mj) · 세로 쇼츠 바탕·출처·이름표 (원래 _oa_svis) — 여러 편이 같이 씀
def word(t, s, x, y, size=110, color=NAVY, **kw):
    """핵심 낱말 하나: 굵은 명조, 왼쪽에서 오른쪽으로 써짐."""
    return I("text", t, s=s, x=x, y=y, size=size, font="serif", color=color, enter="wipe", w=int(size * 0.95 * len(s)) + 40, **kw)


def label(t, s, x, y, size=46, color=GRAY, **kw):
    """손글씨 이름표·날짜. 어두운 판에서는 1.2배 (레퍼런스는 글자 높이가 화면의 3.5~5%)."""
    return I("text", t, s=s, x=x, y=y, size=round(size * 1.2) if size < 56 else size, font="hand", color=color, **kw)


def prt(t, img, x, y, w, h, cap=None, rot=0.0, **kw):
    """인화 사진: 흰 테두리 + 그림자, 테이프 없음, 천천히 다가감."""
    return I("photo", t, img=img, x=x, y=y, w=w, h=h, rot=rot, tape=False, zoom=kw.pop("zoom", [1.0, 1.05]),
             **({"caption": cap} if cap else {}), **kw)


def line(t, pts, color=LINE, width=4, **kw):
    return I("line", t, pts=pts, color=color, width=width, **kw)


def src(t, s, **kw):
    return I("text", t, s=s, x=1830, y=860, size=24, font="sans", color=GRAY, align="right", depth=0, z=8, **kw)


def vspace(t=0, seed=7, **kw) -> dict:
    """세로 패널 깊은 우주 (맨 앞에, 화면 고정)."""
    return space(t, seed=seed, x=540, y=910, w=1300, h=1100, **kw)


def vcredit(t, s, light=False) -> dict:
    extra = {"stroke": "rgba(0,0,0,0.7)"} if light else {}
    return I("text", t, s=s, x=1050, y=1378, size=24, font="sans", color=CHALK if light else GRAY, align="right", depth=0, z=9, **extra)


def vlower(t, name, sub=None, y=1330) -> dict:
    return I("lower", t, s=name, **({"sub": sub} if sub else {}), x=50, y=y, depth=0, size=54, ss=32)
