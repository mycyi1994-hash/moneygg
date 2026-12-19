"""오픈AI 편 화면 도구 (only-AI 1편). 비트 그림(vis)을 짧게 쓰려고 만든 묶음 — 화면 패널 1920×880, 가운데 (960, 440).

규칙 (CLAUDE.md · 미주일기 영상미 분석):
  - 바탕: 종이 75% · 어두운 판(dark=True) 20% 안팎. 잉크 3색 = 남색 NAVY · 버건디 RED · 노랑 형광 YEL.
  - 2~3초마다 그림이 스스로 움직임(그려짐·타자·숫자 촤라락·조각 등장). 화면 글은 낱말 하나 + 이름표 정도, 설명은 자막이 맡음.
  - 진짜 자료(청문회·백악관 영상, 위성, 사진, 법원 기록)는 크게. 영상은 tint=0 (현대 영상이라 세피아 없음).
  - 글자·숫자는 가로 240~1800 · 세로 170~830 안. 오른쪽 칸 글은 depth=0. 출처 글은 오른쪽 아래 작게(credit).
"""

from __future__ import annotations

from ._items import (GRAY, INK, NAVY, RED, WHITE, YEL, I, V, card, credit, date, full, icon, kin, lower, num, pic,  # noqa: F401  (옛 편 호환: 공용 도우미를 다시 내보냄)
                     quote, scard, still, text, tv, win)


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
