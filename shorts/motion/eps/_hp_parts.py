"""housing(4편) 전용 조각 도우미 1 — 밤 아파트 벽(hp_win)과 사진 위 빛·어둠(hp_lit). 그림 코드 = web/scenes/paper_hp.js.

  win(연도, …)        밤 아파트 벽: 창 25개 = 서울 25개 구 + 1층 이름 없는 창 (비트의 첫 조각으로)
  win_more(…)         hold·resume 비트에서 앞 비트의 벽에 '할 일'만 더 얹음 (벽은 한 번만 그려지고 상태가 이어짐)
  near(…)             같은 벽의 창 둘만 화면 가득 (불빛 하나가 벽을 건너감)
  lit(…)              진짜 사진 위: dim(단계로 어두워짐) · twinkle(불빛 깜박임) · one(불빛 하나) · on_pass(전철) · soft(앞·뒤 초점)
  clicks(…)           off 로 창이 꺼지는 순간 25개(초) — 효과음 담당용
  pct · downs · order 화면·효과음에 쓸 값 (모두 CSV 에서 계산)

시각을 적는 자리는 모두: 초(그 그림이 시작한 때부터) · cue 이름 · 'cue+0.3' / 'cue-0.2' · [cue, 0.3].
없는 cue 이름은 브라우저 오류로 남아 그리기가 멈춤. 두 조각 모두 자동 효과음이 없으니 소리는 비트 `sfx` 에 따로 적을 것.
한국부동산원 값은 data/hp_reb_gu_annual.csv(해마다 오른 비율) · data/hp_reb_apt_sale_index.csv(달마다 지수) 에서 읽음 — 손으로 쓴 숫자 없음.
"""
from __future__ import annotations

import csv
from functools import lru_cache

from ._hp_items import CEN, FULL, N
from ._kit import DATA, I

# 창 자리 (왼쪽 위 → 오른쪽 아래, 샷표 3.2절). paper_hp.js 의 GU 와 같은 차례
GU = ("은평구", "강북구", "도봉구", "노원구", "중랑구",
      "서대문구", "종로구", "성북구", "동대문구", "광진구",
      "강서구", "마포구", "중구", "성동구", "강동구",
      "양천구", "영등포구", "용산구", "강남구", "송파구",
      "구로구", "금천구", "관악구", "동작구", "서초구")
HOME = "1층"                                                       # 26번째, 이름 없는 창 (lit 의 칸 이름)
YEARS = (2022, 2023, 2024, 2025, 2026)                             # 2026 = 1월~11월
HOME_BOX = [1000, 834, 1200, 926]                                  # 카메라가 가운데(960,440,1.0)일 때 1층 창 상자 = 1920x1080 화면 좌표 (portal 용, 아래 win 설명)


@lru_cache
def gu_year() -> dict[int, dict[str, float]]:
    """{연도: {구: 그해 오른 비율 %}} — 2026 은 1월~11월."""
    with open(DATA / "hp_reb_gu_annual.csv", encoding="utf-8") as f:
        rows = {r["gu"]: r for r in csv.DictReader(f)}
    assert set(rows) == set(GU), set(rows) ^ set(GU)
    col = {2026: "2026_jan_nov_pct"}
    return {y: {g: float(rows[g][col.get(y, f"{y}_pct")]) for g in GU} for y in YEARS}


@lru_cache
def gu_index() -> dict[str, dict[str, float]]:
    """{구: {'202607': 지수}} (2026년 6월 = 100)."""
    out: dict[str, dict[str, float]] = {g: {} for g in GU}
    with open(DATA / "hp_reb_apt_sale_index.csv", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            g = r["region"].split(">")[-1]
            if r["region"].startswith("서울>") and g in out:
                out[g][r["month"]] = float(r["index_2026_06_eq_100"])
    assert all(out.values())
    return out


def _prev(m: str) -> str:
    y, k = map(int, m.split("-"))
    return f"{y - (k == 1)}-{12 if k == 1 else k - 1:02d}"


def _change(g: str, a: str, b: str) -> float:
    ix = gu_index()[g]
    return (ix[b.replace("-", "")] / ix[a.replace("-", "")] - 1) * 100


def downs(month: str) -> list[str]:
    """그달 지수가 전달보다 내린 구 (많이 내린 차례). downs('2026-08') → ['강남구', '서초구']"""
    d = {g: _change(g, _prev(month), month) for g in GU}
    return sorted((g for g in GU if d[g] < 0), key=d.get)


def order(year: int = 2022) -> list[str]:
    """그해 내린 구를 많이 내린 차례로. order(2022)[0] = '노원구'"""
    v = gu_year()[year]
    return sorted((g for g in GU if v[g] < 0), key=v.get)


def pct(gu: str, year: int) -> str:
    """화면에 쓸 값. pct('송파구', 2025) → '+22.5%'"""
    return f"{gu_year()[year][gu]:+.1f}%"


def clicks(t0: float, t1: float, slow: float = 2.0, year: int = 2022) -> list[float]:
    """off=(t0, t1, slow) 로 창이 하나씩 꺼지는 순간들 (초, 많이 내린 구부터). 효과음 m_click 을 이 시각에 놓으면 그림과 맞음.
    그림은 0.14초에 걸쳐 꺼지므로 딸깍은 이 값 그대로. clicks(4.7, 8.7) → 25개, 처음엔 촘촘하고 끝으로 갈수록 벌어짐."""
    n = len(order(year))
    return [round(t0 + (t1 - t0) * (k / (n - 1)) ** slow, 3) for k in range(n)]


def _check() -> None:                                               # 샷표에 적힌 값과 자료가 맞는지 (다르면 불러올 때 멈춤)
    y = gu_year()
    assert pct("송파구", 2025) == "+22.5%" and pct("도봉구", 2025) == "+0.9%"
    assert max(GU, key=y[2025].get) == "송파구"
    assert all(v < 0 for v in y[2022].values()) and order(2022)[0] == "노원구" and order(2022)[-1] == "서초구"
    assert set(order(2026)) == {"강남구", "서초구"}
    assert not downs("2026-07") and set(downs("2026-08")) == {"강남구", "서초구"}
    assert set(downs("2026-09")) == set(downs("2026-10")) == {"강남구", "서초구", "송파구"}
    assert set(downs("2026-11")) == {"강남구", "서초구", "송파구", "동작구", "강동구"}


_check()


def win(year=None, t=0, *, month=None, on=None, off=None, floor=None, lit=None, dim=None, focus=None, label=None, size=None, xy=None,
        quiet=None, breeze=None, sweep=None, spread=None, **kw) -> dict:
    """밤 아파트 벽 hp_win. 비트의 첫 조각으로 놓고 그 뒤에 air()·글을 놓음. 카메라(cam)는 비트에 주면 벽이 움직이고 연도·구 이름·숫자는 화면에 붙어 있음.

    year   2025  또는  [[시각, 2025], ['그때그때', 2026]]. 창 밝기 = 그해 오른 비율(가장 덜 오른 구 = floor, 가장 많이 오른 구 = 1.0), 내린 구 = 꺼짐.
           2022 는 25개가 모두 내려 다 꺼짐. 값이 바뀌면 창마다 0~0.32초 어긋나게 바뀜(spread).
    month  [[초, '2026-08'], …] 달마다 전달보다 내린 구만 꺼짐. 첫 달 전에는 직전 달(7월)까지의 2026년 밝기 + 글자 '2026년'.
    on     (시작, 끝[, 첫 창]) 어두운 벽에서 하나씩 켜짐, 첫 창(기본 송파구)에서 옆으로 번짐.
    off    (시작, 끝[, 느려짐 2.0]) 그해(year) 내린 구를 많이 내린 차례로 하나씩 끔. year 를 2022 로 바꾸는 줄과 같이 주면 연도 글자만 먼저 바뀌고
           불은 off 때부터 꺼짐. 꺼지는 시각은 clicks(시작초, 끝초, 느려짐).
    floor  켜진 창의 가장 낮은 밝기(기본 0.15). 모두 또렷이 켜져 보여야 하면 0.5.
    lit    [[시각, 창, 밝기 0~1.3[, 걸리는 초 0.16]], …] 창 하나만 직접. 창 = 구 이름 또는 '1층'(HOME). 밝기 1 넘으면 더 번짐.
    dim    [[시각, 값[, 걸리는 초 0.9]], …] 벽 전체 밝기(1 = 그대로, 0.35 = 희미). 1층 창은 dim 을 안 받음.
    focus  [(시각, '송파구'[, 글, 숫자 뜨는 시각, 끝 시각, 색])] 왼쪽에 구 이름 56px + 숫자 180px + 그 창까지 가는 금·테.
           글을 비우면 그때 연도(첫 year)의 pct. 왼쪽 240~900 은 알아서 어두워짐. 다음 focus 가 오면 앞 것은 내려감. 5% 넘으면 금색, 아니면 흰색.
    label  None = 처음부터 연도(연·월) 글자 · False = 숨김 · (시작, 끝) = 그 사이만(하나는 None 가능).
    size   연도 글자 크기(기본 44, c5_tax·e_right 는 64). xy = (왼쪽 x, 글자 밑줄 y), 기본 (240, 208).
    quiet  [(시작, 끝 또는 None, 'left' 또는 [x0, y0, x1, y1], 밝기 0.25)] 글이 놓일 자리만 어둡게. 'left' = 화면 왼쪽 900 까지.
           왼쪽에 직접 글을 놓을 때 꼭 줄 것(focus 는 저절로).
    breeze '강남구' 처럼 주면 그 창 커튼만 바람에 크게 흔들림 (다 꺼진 벽에서 혼자 움직이는 것).
    sweep  [(시각, 걸리는 초 3.2[, 세기 0.42[, 방향 1/-1]])] 골목을 도는 차 전조등이 벽을 훑고 지나감. 기본은 없음 — 다 꺼진 벽을 오래 붙들 때 '멈춤' 검사를 넘기는 용도.

    움직임: 비트 drift 는 put() 기본값(0.02)을 그대로 둘 것 — 0.004 로 낮추고 cam 도 없으면 2초 멈춤에 걸림(재 봄: 0.3~0.5). 다 꺼진 벽은 sweep 이 있어야 넘김.
    portal: 1층 창 상자를 X.screen 으로 남기므로 다음 비트에 trans='portal' 만 주면(portal 값 없이) 카메라가 어디 있든 그 창으로 들어감.
            unportal 로 이 벽에 돌아올 때도 마찬가지. 값을 꼭 적어야 하면 HOME_BOX (샷표의 734~826 은 그림칸 좌표라 100 을 더해야 함).

    예  put(VIS, 'c1_gu', …, shots=[{'at': 'most', 'items': [win(2025, focus=[('pct1', '송파구'), ('dobong', '도봉구', None, 'pct2')], label=(1.3, None)), air()],
             'cam': [(1.3, 1180, 470, 1.18, 1.2), (3.5, 1010, 330, 1.18, 0.9)]}])
    """
    ys = [[0, year]] if isinstance(year, int) else [list(q) for q in year or []]
    d: dict = {"vals": {str(y): [gu_year()[y][g] for g in GU] for y in sorted({y for _, y in ys} | {2025})}}
    if ys:
        d["year"] = year if isinstance(year, int) else ys
    if month:
        b = _prev(month[0][1])
        d["month"] = [list(q) for q in month]
        d["base"] = "ytd"
        d["vals"]["ytd"] = [round(_change(g, f"{int(b[:4]) - 1}-12", b), 3) for g in GU]
        d["downs"] = {m: downs(m) for _, m in month}
        d["month0"] = f"{b[:4]}년"
    if focus:
        d["focus"] = []
        for f in focus:
            c, g, s, ts, te, col = (*f, *[None] * (6 - len(f)))
            y = ys[0][1] if ys else 2025
            s = s or pct(g, y)
            d["focus"].append([c, g, s, ts, te, col or ("#ffc93c" if float(s.strip("%")) >= 5 else "#e9eef5")])
    if xy:
        d["lx"], d["ly"] = xy
    d.update({k: ([list(q) if isinstance(q, tuple) else q for q in v] if isinstance(v, (list, tuple)) else v)
              for k, v in dict(on=on, off=off, floor=floor, lit=lit, dim=dim, label=label, size=size, quiet=quiet, breeze=breeze, sweep=sweep, spread=spread).items() if v is not None})
    for q in (*(c for _, c, *_ in d.get("lit", [])), *(f[1] for f in d.get("focus", [])), *([breeze] if breeze else [])):
        assert q in GU or q == HOME, f"hp_win: 없는 창 '{q}' (구 이름 끝까지, 또는 '{HOME}')"
    return I("hp_win", t, **{**FULL, **N, "cont": True, **d, **kw})     # cont = 장면(세트)이라 '글이 늦게 온 빈 상자' 검사에서 뺌


def win_more(t=0, **kw) -> dict:
    """hold=True(또는 resume) 비트에서 앞 비트의 벽에 할 일만 더함. 파라미터는 win 과 같고 시각은 '이 비트' 기준. 처음 상태는 적지 않음(앞 비트 그대로 이어짐).
    label=False 는 '이 비트부터 연도 글자를 내림'. 예) c3_but: win_more(year=[['y22', 2022]], off=('all', 8.7)) · c4_jan: win_more(label=False, breeze='강남구')"""
    return win(kw.pop("year", None), t, **kw)


def near(hop=None, t=0, *, lit=None, cells=("성북구", "동대문구"), **kw) -> dict:
    """같은 건물의 창 둘만 화면 가득 (hp_win near). 왼쪽 = 살림이 찬 집, 오른쪽 = 상자 몇 개 놓인 빈 집.
    hop  [시작, 건너기, 닿음] 불빛 하나가 왼쪽 스탠드에서 떨어져(시작) 벽을 건너(건너기) 오른쪽 방 스탠드에 앉음(닿음) → 그 순간 오른쪽 창이 켜짐.
         두 개만 주면 [시작, 닿음]. 왼쪽 창은 켜진 채로 있음.
    lit  직접 켜고 끄고 싶을 때 [[시각, 창 이름, 밝기]] (없으면 왼쪽 처음부터 켜짐 + 오른쪽은 닿을 때).
    글자는 없음. 두 창 아래 콘크리트 띠와 벽(그림칸 y 620~830, 가운데)에 글 자리를 비워 둠. cam 은 (960,440) 둘레 1.0~1.08.
    예  near(['one', 'apart', 'home'])   # c3_hh: 한 · 따로 · 집은"""
    a, b = cells
    ev = lit or [[0, a, 1.0], *([[hop[-1], b, 1.0, 0.3]] if hop else [])]
    return win(None, t, near=list(cells), hop=list(hop) if hop else None, lit=ev, label=False, **kw)


def lit(t=0, *, dim=None, rect=None, twinkle=None, one=None, on_pass=None, soft=None, band=None, out=None, **kw) -> dict:
    """사진·세트 위에 얹는 빛과 어둠 hp_lit. 사진(세트) 바로 다음, 글 앞에 놓음. 화면 가득만.

    dim      [[시각, 검정 진하기 0~1[, 걸리는 초 0.8]], …] 단계로 어두워졌다 풀림. 첫 줄 시각이 0 이하면 처음부터 그 값.
             hold·resume 비트에서 lit(dim=[…]) 을 또 놓으면 앞 값에서 이어짐(처음 값을 다시 적지 않음).
    rect     'screen' = 앞에 놓인 세트의 창 상자 안만 어두워짐 (창 상자가 없으면 오류). 커튼 안쪽 가장자리도 조금 어두워지므로,
             부엌은 kitchen(dim=[…]) (_hp_parts3) 쪽이 더 깨끗함. 둘 중 하나만.
    twinkle  True(0.8) 또는 세기 0~1. 사진 속 밝은 점만 그 자리에서 깜박임(밑 그림을 읽어서 만드니 카메라가 움직여도 안 어긋남).
    one      {'x', 'y', 'at', 'r': 26, 'd': 켜지는 초 0.7, 'stick': False} 불빛 하나. x·y 는 그림칸 좌표(글 조각과 같은 좌표).
             stick=True 면 비트 카메라(cam)와 같이 움직임 = 사진에 붙음(e_ask), 아니면 화면에 고정(c4_jan 의 선 끝).
    on_pass  {'y', 'x0', 'x1', 'at', 'dur', 's': 1, 'dir': 1, 'fade': 90, 'water': 58} 다리 위로 지나가는 전철 불빛 여섯 칸 (화면 조각 이름은 pass).
             사진과 같이 움직임(x0·x1·y 는 그림칸 좌표). dir=-1 이면 오른쪽에서 왼쪽. water = 물에 비친 자리까지의 거리(False 면 없음).
    soft     [[시각, '앞' 또는 '뒤', 흐림 px[, 걸리는 초 1.4]], …] 띠 아래(앞) · 위(뒤)를 흐림. 0 이면 또렷.
    band     [y0, y1] 앞과 뒤가 갈리는 띠 (사진과 같이 움직이는 그림칸 좌표, 기본 [430, 520]).
    좌표     글·one·on_pass·band 는 모두 '그림칸 좌표'(가운데 960,440). portal=[…] 만 1920x1080 '화면 좌표'라 y 에 100 을 더해야 함.
    out      이 시각에 조각 전체가 0.4초에 사라짐.

    예  lit(twinkle=True, dim=[[7, .12], [8.2, .24]], one={'x': 767, 'y': 583, 'at': 11.4})
        lit(rect='screen', dim=[[0, .15], ['bill', .5]])    lit(on_pass={'y': 868, 'x0': 0, 'x1': 1920, 'at': 0.4, 'dur': 3.0})"""
    assert rect in (None, "screen")
    for e in soft or []:
        assert e[1] in ("앞", "뒤"), e
    d = dict(dim=[list(q) for q in dim] if dim else None, rect=rect, twinkle=twinkle, one=one, soft=[list(q) for q in soft] if soft else None, band=band, out=out)
    d["pass"] = on_pass
    return I("hp_lit", t, **{**CEN, "w": 2040, "h": 1180, **N, **{k: v for k, v in d.items() if v is not None}, **kw})
