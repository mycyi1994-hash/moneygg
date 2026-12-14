"""실사 다큐(cine) 편 공용 도구 — 2편부터 (폰지 1편 eps/ponzi_full.py 의 도구를 모아 다듬음).

9점 행동강령(CLAUDE.md): 진짜 자료 50%↑ · 옛 영상 6편↑ · 같은 구간 2번까지 · 글자만 화면 10%↓ · 늘 움직임 · 음악 3가지↑.
여기 도구는 그 기준을 지키기 쉽게 만든 것:
  film()    화면 가득 옛 영상 몽타주 (컷마다 다른 구간)        box()   틀 안 옛 영상 (옛 TV·필름 띠·사진 틀)
  still()   화면 가득 사진 + 켄 번즈 (+ fg 인물 입체)          clip()  신문 오린 조각 (비율 ar = 높이/가로)
  tx()/sx() 고딕/명조 글자 (오른쪽 칸 글은 depth=0 으로 화면 고정 권장)   cap()  출처·화면 설명 (작은 회색)
  chap()    장 표지 (black 전환, 흐린 옛 영상 뒤판)             PL()/PLS()  흐린 배경(사진/영상)
  usd_krw() 그 해 달러 → 오늘 원화 (미 노동통계국 CPI-U · FRED 환율)    krw()  '214억 원' 같은 글
"""

from __future__ import annotations

from ..paper import pbeat
from ._kit import I, kin, title_card  # noqa: F401  (에피소드에서 함께 씀)

WHITE, GRAY, DIM, RED, YEL, DRED = "#ffffff", "#c9ccd3", "#8b919c", "#e0383c", "#ffd84a", "#b3121f"

# 미 노동통계국 CPI-U (FRED CPIAUCNS 월별 → 연평균, 2026-10-21 받음, 1913년부터). 2025 는 10월 값이 없어 11개월 평균 (1편과 같음)
CPI = {1914: 10.017, 1916: 10.883, 1917: 12.825, 1918: 15.042, 1919: 17.333, 1920: 20.042, 1921: 17.850,
       1922: 16.750, 1923: 17.050, 1925: 17.542, 1927: 17.358, 1928: 17.158, 1929: 17.158, 1930: 16.700, 1931: 15.208, 1932: 13.642,
       1933: 12.933, 1934: 13.383, 1935: 13.725, 1937: 14.383, 1938: 14.092, 1940: 14.008, 1948: 24.042, 1949: 23.808, 2025: 321.943}
KRW = 1334.03                                   # FRED DEXKOUS 2026-10-16 (원/달러, 가장 최근 값)
KRW_DATE = "2026년 10월 16일"


def usd_krw(usd: float, year: int) -> float:
    """그 해 달러 → 2025년 물가 → 원화."""
    return usd * CPI[2025] / CPI[year] * KRW


def krw(won: float, digits: int = 0) -> str:
    """원화 글: 1조 2,345억 원 · 214억 원 · 5,600만 원."""
    if won >= 1e12:
        jo, eok = int(won // 1e12), round(won % 1e12 / 1e8)
        return f"{jo}조 {eok:,}억 원" if eok else f"{jo}조 원"
    if won >= 1e8:
        v = round(won / 1e8, digits)
        return f"{v:,.{digits}f}억 원"
    return f"{round(won / 1e4):,}만 원"


def tx(t, s, x, y, size=56, color=WHITE, font="sans", weight=700, **kw):
    return I("text", t, s=s, x=x, y=y, size=size, color=color, font=font, weight=weight, **kw)


def sx(t, s, x, y, size=72, color=WHITE, **kw):
    return I("text", t, s=s, x=x, y=y, size=size, color=color, font="serif", **kw)


def cap(t, s, x=960, y=812, **kw):
    """출처·화면 설명 (작은 회색 글)."""
    return tx(t, s, x, y, 36, color=DIM, weight=500, **kw)


def film(seq, t=0, **kw):
    """옛 기록 영상을 화면 가득. seq = [(구간, 초)…] — 컷마다 다른 구간 (같은 구간은 편 전체에서 2비트까지)."""
    seq = [[c, d] for c, d in seq]
    return I("footage", t, x=960, y=440, w=1980, h=900, frame="none", tint=kw.pop("tint", 0.12), enter="none", clip=seq[0][0], seq=seq, **kw)


def box(seq, t=0, x=960, y=430, w=1240, h=700, frame="film", **kw):
    """틀 안 옛 영상 (frame: film 필름 띠 · tv 옛 TV · photo 사진 틀 · none)."""
    seq = [[c, d] for c, d in seq]
    return I("footage", t, x=x, y=y, w=w, h=h, frame=frame, clip=seq[0][0], seq=seq, **kw)


def still(img, t=0, **kw):
    """화면 가득 사진 + 켄 번즈 (zoom=[1, 1.08], kb 초, fx/fy 초점, pan=[[x0,y0],[x1,y1]], fg 인물 입체, fit cover|contain)."""
    return I("still", t, img=img, x=960, y=440, enter=kw.pop("enter", "none"), **kw)


def clip(img, t, x, y, w, ar, rot=0.0, **kw):
    """신문 오린 조각 (사진 틀 없이 종이 그대로). ar = 높이/가로."""
    return I("photo", t, img=img, x=x, y=y, w=w, h=round(w * ar), frame="none", rot=rot, kbz=False, **kw)


def V(items, **kw) -> dict:
    return {"kind": "items", "items": items, **kw}


def PL(img: str, dim: float = 0.62) -> dict:
    """흐린 사진 뒤판."""
    return {"img": img, "dim": dim}


def PLS(seq, dim: float = 0.5) -> dict:
    """흐린 옛 영상 뒤판 (seq = [(구간, 초)…])."""
    return {"seq": [[c, d] for c, d in seq], "dim": dim}


def chap(no: int, name: str, sub: str, plate=None, mus="setup", trans="black", **kw):
    """장 표지 (3초). 바로 앞 비트는 black 전환 금지 (검정 두 번 → 화면 검사에 걸림)."""
    vis = V(title_card(f"{no}장", name, sub, sub_cue=0.9), trans=trans, **({"plate": plate} if plate else {}))
    return pbeat(3, f"{no}장, {name}.", vis, chap=f"{no}장 · *{name}*", hook=True, mus=mus, **kw)
