"""오픈AI 편 화면 도구 (only-AI 1편). 비트 그림(vis)을 짧게 쓰려고 만든 묶음 — 화면 패널 1920×880, 가운데 (960, 440).

규칙 (CLAUDE.md · 미주일기 영상미 분석):
  - 바탕: 종이 75% · 어두운 판(dark=True) 20% 안팎. 잉크 3색 = 남색 NAVY · 버건디 RED · 노랑 형광 YEL.
  - 2~3초마다 그림이 스스로 움직임(그려짐·타자·숫자 촤라락·조각 등장). 화면 글은 낱말 하나 + 이름표 정도, 설명은 자막이 맡음.
  - 진짜 자료(청문회·백악관 영상, 위성, 사진, 법원 기록)는 크게. 영상은 tint=0 (현대 영상이라 세피아 없음).
  - 글자·숫자는 가로 240~1800 · 세로 170~830 안. 오른쪽 칸 글은 depth=0. 출처 글은 오른쪽 아래 작게(credit).
"""

from __future__ import annotations

from ._kit import I, kin, scard  # noqa: F401  (kin 은 화면 담당이 그대로 씀)

INK, NAVY, RED, YEL, GRAY, WHITE = "#1b1b1f", "#284161", "#8a373a", "#e1c870", "#7b7466", "#ffffff"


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


def sat_split(t=0, cap=True) -> list[dict]:
    """위성 반반: 왼쪽 2024-01 빈 들판 · 오른쪽 2026-10 건물 8동."""
    out = [I("photo", t, img="s2_before", x=480, y=440, w=958, h=880, frame="none", **{"in": "none"}),
           I("photo", t, img="s2_after", x=1440, y=440, w=958, h=880, frame="none", **{"in": "none"}),
           I("line", t, pts=[[960, 0], [960, 880]], color="#fbf8f1", width=10, **{"in": "none"})]
    if cap:
        out += [card(t, "2024.1", 330, 150, w=280, h=110, size=56, font="sans"),
                card(t, "2026.10", 1610, 150, w=300, h=110, size=56, font="sans"),
                credit(t, "Contains modified Copernicus Sentinel data 2024–2026")]
    return out


def phone(t, text_s="오늘 저녁 메뉴는", chips=(("김치찌개", 1.0), ("치킨", 1.3), ("뭐야", 1.6)), x=700, y=440, w=420, **kw) -> dict:
    """휴대폰 자판 '다음 낱말 추천' (scenes/paper_openai.js oa_phone)."""
    return I("oa_phone", t, text=text_s, chips=[list(c) for c in chips], x=x, y=y, w=w, **kw)


def knobs(t, x=960, y=420, **kw) -> dict:
    """손잡이 세 개: 크기 · 글의 양 · 계산 (spin=돌기 시작, stop=멈춘 손잡이 번호, stopT)."""
    return I("oa_knobs", t, x=x, y=y, **kw)


def stairs(t, steps, x=960, y=500, **kw) -> dict:
    """10배 계단: steps = [[칸 글, 상자 글, 시각]…]."""
    return I("oa_stairs", t, steps=[list(s) for s in steps], x=x, y=y, **kw)


def bldg(t, fill, x=960, y=440, label=None, **kw) -> dict:
    """애빌린 건물 8동: fill = [[몇 동까지, 시각, 추정?]…]."""
    return I("oa_bldg", t, fill=[list(f) for f in fill], x=x, y=y, **({"label": label} if label else {}), **kw)


def cycle(t, nodes, edges, x=960, y=450, **kw) -> dict:
    return I("oa_cycle", t, nodes=[list(n) for n in nodes], edges=[list(e) for e in edges], x=x, y=y, **kw)


def board(t, seats, x=960, y=430, **kw) -> dict:
    return I("oa_board", t, seats=[list(s) for s in seats], x=x, y=y, **kw)


def era(t, cells, x=960, y=420, **kw) -> dict:
    return I("oa_era", t, cells=[list(c) for c in cells], x=x, y=y, **kw)


def V(items: list, group: str | None = None, **kw) -> dict:
    """비트 그림(vis): V([조각…], '그룹', dark=True, trans='slide', bg='desk' …)."""
    return {"kind": "items", "items": items, **({"group": group} if group else {}), **kw}
