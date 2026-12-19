"""S안 '요즘 쇼츠' 시리즈: 비트 목록 → 장면 데이터 + 효과음 + 훅 규칙 검사.

화면: 검은 배경 · 상단 고정 제목 2줄 · 가운데 그래프/숫자 · 하단 자막 · 작은 개미 마스코트 (web/scenes/sx.js)
음악: hype.py 의 'clean' (104bpm 칠합 비트)

훅 규칙 (사용자 지시):
  - 0~3초 안에 첫 훅 (0초 첫 화면부터 숫자가 떠 있음)
  - 10초 안에 훅 3번
  - 그 뒤 20초 근처, 40초 근처마다 훅 (간격 21초 이하)
  - 길이 55~65초, 끝은 댓글 A/B 질문

프리셋 예:
    beats = [
        hook("big", 3.3, "*34년* 동안 손해", value=34, unit="년", label="..."),
        beat("line", 5.0, "버블 4년 만에 *3배*", chart="nk", series=[...], rev1=0.2),
        ...
    ]
    data = build(["윗줄", "*아랫줄*"], beats, ask(...), source="자료: ...")
"""

from __future__ import annotations

from . import datasets

HOOK_FIRST = 3.0


def beat(kind: str, dur: float, cap=None, **kw) -> dict:
    b = {"kind": kind, "dur": float(dur), **kw}
    if isinstance(cap, (list, tuple)):
        b["caps"] = [list(c) for c in cap]
    elif cap:
        b["cap"] = cap
    return b


def hook(kind: str, dur: float, cap=None, **kw) -> dict:
    return beat(kind, dur, cap, hook=True, **kw)


def ask(question: str, a: str, b: str, cap: str | None = None) -> dict:
    o = {"question": question, "a": a, "b": b}
    if cap:
        o["cap"] = cap
    return o


# ---------------------------------------------------------------- 선 그래프 시간 계산 (sx.js 와 같은 식)
def _inout_cubic(x: float) -> float:
    return 4 * x ** 3 if x < 0.5 else 1 - (-2 * x + 2) ** 3 / 2


def line_range(b: dict) -> tuple[float, float]:
    xs = [p[0] for s in b["series"] for p in s["data"]]
    return (b.get("x0", min(xs)), b.get("x1", max(xs)))


def rev(b_or_series, x: float, x0: float | None = None, x1: float | None = None) -> float:
    """x 좌표까지 그려진 비율 (rev0/rev1 값 만들 때)."""
    if isinstance(b_or_series, dict):
        x0, x1 = line_range(b_or_series)
    return (x - x0) / (x1 - x0)


def line_time(b: dict, x: float) -> float | None:
    """선이 x 에 도착하는 시각(초, 영상 전체 기준)."""
    x0, x1 = line_range(b)
    frac = (x - x0) / (x1 - x0)
    r0, r1 = b.get("rev0", 0.0), b.get("rev1", 1.0)
    if frac < r0 - 1e-9 or frac > r1 + 1e-9:
        return None
    da = b.get("drawAt", 0.1)
    dd = b.get("drawDur", max(0.6, b["dur"] - 0.8))
    target = (frac - r0) / ((r1 - r0) or 1)
    f = (lambda v: v) if b.get("ease") == "linear" else _inout_cubic
    lo, hi = 0.0, 1.0
    for _ in range(40):
        mid = (lo + hi) / 2
        if f(mid) < target:
            lo = mid
        else:
            hi = mid
    return b["t0"] + da + dd * lo


# ---------------------------------------------------------------- 효과음 자동 배치
def _auto_sfx(beats: list[dict], end: float) -> list[dict]:
    s: list[dict] = []
    for i, b in enumerate(beats):
        t0, kind = b["t0"], b["kind"]
        if i == 0:
            s.append({"t": 0.0, "type": "thud", "gain": 1.0})
        elif b.get("hook"):
            if t0 > 12:
                s.append({"t": round(t0 - 0.8, 3), "type": "riser", "dur": 0.8, "gain": 0.4})
            s.append({"t": t0, "type": "thud", "gain": 0.9})
        else:
            s.append({"t": t0, "type": "whoosh", "gain": 0.3})
        first_instant = i == 0 and b.get("instant", True)
        if kind == "big" and not first_instant and b.get("count", 0.9):
            s.append({"t": t0 + 0.05, "type": "slot", "dur": b.get("count", 0.9), "gain": 0.35})
        if kind == "gauge" and not first_instant:
            s.append({"t": t0 + 0.1, "type": "slot", "dur": b.get("count", 1.0), "gain": 0.35})
        if kind == "vs" and not first_instant:
            s.append({"t": t0 + 0.05, "type": "pop", "gain": 0.45})
            s.append({"t": t0 + (0.5 if b.get("vertical") else 0.3), "type": "pop", "gain": 0.45})
            if b.get("result"):
                c = b.get("count", 0.8)
                s.append({"t": t0 + (0.5 if b.get("vertical") else 0.6) + c, "type": "ding", "gain": 0.5})
        if kind == "rank" and not first_instant:
            n, st = len(b["rows"]), b.get("stagger", 0.28)
            for j in range(n):
                s.append({"t": t0 + 0.05 + j * st, "type": "pop", "gain": 0.4})
        if kind == "bars" and not first_instant:
            s.append({"t": t0 + 0.05, "type": "swoosh", "gain": 0.3})
        if kind == "calc" and not first_instant:
            st = b.get("stagger", 0.5)
            for j in range(len(b.get("rows", []))):
                s.append({"t": t0 + 0.05 + j * st, "type": "pop", "gain": 0.4})
            if b.get("result"):
                s.append({"t": t0 + 0.15 + len(b.get("rows", [])) * st, "type": "ding", "gain": 0.6})
        if kind == "people" and not first_instant:
            k, st = b.get("k", 1), b.get("stagger", 0.14)
            for j in range(min(k, 12)):
                s.append({"t": t0 + 0.45 + j * st, "type": "tick", "gain": 0.6})
        if kind == "text" and not first_instant:
            st = b.get("stagger", 0.22)
            for j in range(len(b.get("lines", []))):
                s.append({"t": t0 + 0.05 + j * st, "type": "pop", "gain": 0.3})
        if kind == "line":
            for m in b.get("marks", []):
                tm = line_time(b, m["x"])
                if tm is not None and tm > t0 + 0.05:
                    s.append({"t": round(tm, 3), "type": "pop", "gain": 0.5})
        for at, _ in (b.get("caps") or [])[1:]:
            s.append({"t": round(t0 + at, 3), "type": "pop", "gain": 0.22})
        for e in b.get("sfx", []):                      # 비트별 추가 효과음 (at = 비트 안 시각)
            s.append({**{k: v for k, v in e.items() if k != "at"}, "t": round(t0 + e.get("at", 0), 3)})
    s.append({"t": end, "type": "pop", "gain": 0.55})
    s.append({"t": end + 0.32, "type": "pop", "gain": 0.4})
    s.append({"t": end + 0.48, "type": "pop", "gain": 0.4})
    s.append({"t": end + 0.95, "type": "ding", "gain": 0.45})
    return s


# ---------------------------------------------------------------- 훅 규칙 검사
def check_hooks(beats: list[dict], end: float, total: float) -> None:
    hooks = [b["t0"] for b in beats if b.get("hook")]
    errs = []
    if not hooks or hooks[0] > 0.01:
        errs.append("첫 비트(0초)가 훅이어야 함")
    if len([h for h in hooks if h <= 10]) < 3:
        errs.append("10초 안에 훅 3번 필요")
    pts = hooks + [end]
    for a, b in zip(pts, pts[1:]):
        if b - a > 21:
            errs.append(f"훅 간격 {a:.1f}→{b:.1f}초가 21초 넘음")
    for target in (20, 40):
        if end > target + 3 and not any(abs(h - target) <= 3.5 for h in hooks):
            errs.append(f"{target}초 근처(±3.5초)에 훅 없음")
    if not 55 <= total <= 66:
        errs.append(f"길이 {total:.1f}초 (55~65초여야 함)")
    if errs:
        raise ValueError("훅 규칙 위반: " + "; ".join(errs))


def build(title, beats: list[dict], ask_: dict, *, source: str, flags=(), outro_dur: float = 6.5,
          check: bool = True) -> dict:
    """비트에 시작/끝 시각을 매기고 효과음·검사를 붙여 sx 장면 데이터로."""
    t = 0.0
    out = []
    for b in beats:
        b = dict(b)
        b["t0"] = round(t, 3)
        t += float(b["dur"])
        b["t1"] = round(t, 3)
        out.append(b)
    out[0].setdefault("instant", True)
    end = round(t, 3)
    total = round(end + outro_dur, 2)
    if check:
        check_hooks(out, end, total)
    return {
        "title": list(title), "beats": out, "outro": {**ask_, "t0": end, "source": source},
        "total": total, "sfx": _auto_sfx(out, end), "flags": sorted(set(flags)),
    }


# ================================================================ 시범편: 1989년 닛케이
# 닛케이225 연말 종가(1stock1·macrotrends·BCRP 표, 지지통신) + 최고/최저 종가(주요 언론). 확인된 해만 씀.
NIKKEI = [
    (1985.99, 13083), (1986.99, 18821), (1987.99, 21564), (1988.99, 30159),
    (1989.99, 38915.87),                      # 1989.12.29 사상 최고 종가 (버블 꼭대기)
    (1990.99, 23849), (1991.99, 22984), (1992.99, 16925), (1995.99, 19868), (1997.99, 15259),
    (1998.99, 13842), (2000.99, 13786), (2002.99, 8579), (2003.99, 10677), (2005.99, 16111),
    (2007.99, 15308), (2008.99, 8860),
    (2009.19, 7054.98),                       # 2009.3.10 버블 붕괴 후 최저 종가
    (2009.99, 10546), (2011.99, 8455), (2012.99, 10395), (2013.99, 16291), (2015.99, 19034),
    (2018.99, 20015), (2020.99, 27444), (2021.99, 28792), (2022.99, 26095), (2023.99, 33464),
    (2024.14, 39098.68),                      # 2024.2.22 34년 2개월 만에 최고치 경신
    (2024.99, 39894.54), (2025.99, 50339.48),
    (2026.32, 60537.36),                      # 2026.4.27 첫 6만 돌파
    (2026.41, 66329.50),                      # 2026.5.29 사상 최고 종가
]


def _spx_month(ym: str) -> float:
    import pandas as pd
    d = pd.read_csv(datasets.fetch("spx_monthly.csv", max_age_hours=24 * 365), parse_dates=["Date"]).set_index("Date")["SP500"]   # 없으면 받음 (예전엔 캐시가 있어야만 돌았음)
    return float(d[ym].iloc[0])


def nikkei() -> dict:
    pts = NIKKEI
    peak = dict(pts)[1989.99]
    bottom = dict(pts)[2009.19]
    back = dict(pts)[2024.14]
    top = dict(pts)[2026.41]
    crash90 = dict(pts)[1990.99] / peak - 1
    bubble = peak / dict(pts)[1985.99]
    low_left = 1e8 * bottom / peak                       # 1억 → 바닥 때
    from_peak = top / peak                               # 꼭대기에 산 사람 (지금 최고점 기준)
    from_bottom = top / bottom                           # 바닥에 산 사람
    spx_x = _spx_month("2024-02") / _spx_month("1989-12")
    years_peak = 2026 + 5 / 12 - (1989 + 12 / 12)        # 1989.12 → 2026.5 ≈ 36.4년
    years_bottom = 2026 + 5 / 12 - (2009 + 3 / 12)       # 2009.3 → 2026.5 ≈ 17.2년

    series = [{"label": "닛케이225", "color": "yel", "unit": "엔", "data": [[x, round(v)] for x, v in pts]}]
    x0, x1 = 1985.6, 2026.6
    ln = dict(series=series, x0=x0, x1=x1, xticks=[1990, 2000, 2010, 2020], unit="엔",
              ctitle="닛케이225 (연말·최고/최저 종가)", ref={"y": round(peak), "x": 1989.99, "text": "1989년 꼭대기", "color": "red"})
    r = lambda x: (x - x0) / (x1 - x0)                   # noqa: E731

    beats = [
        hook("vs", 3.4, "꼭대기에 산 *1억*", vertical=True,
             a=dict(label="1989년 꼭대기에 1억", value=1, unit="억원"),
             b=dict(label="20년 뒤 최악일 때", value=round(low_left / 1e4), unit="만원", color="red"),
             result=f"{(bottom / peak - 1) * 100:.0f}%", react="shock"),
        hook("big", 3.2, "본전까지 *34년 2개월*", value=34, unit="년 2개월", label="본전 찾는 데 걸린 시간",
             sub="1989.12.29 → 2024.2.22", count=0.6, react="sad"),
        hook("text", 3.3, "끝까지 보면 *반전*", lines=["근데 *2026년*", "결말이 ~반전~"], react="think"),
        beat("line", 4.6, f"버블 4년 만에 *{bubble:.1f}배*", chart="nk", **ln, rev0=0.0, rev1=r(1989.99),
             marks=[{"x": 1989.99, "text": f"{peak:,.0f}엔\n꼭대기", "color": "yel"}], react="happy"),
        beat("line", 5.0, [[0, f"1990년 한 해에만 *{crash90 * 100:.0f}%*"], [2.6, "그 뒤로 *20년 내리막*"]],
             chart="nk", **ln, rev0=r(1989.99), rev1=r(2008.99),
             marks=[{"x": 1990.99, "text": f"{crash90 * 100:.0f}%", "color": "red"}], react="sad"),
        hook("big", 3.6, "바닥은 *2009년 3월*", value=round(bottom), unit="엔", label="2009년 3월 10일 바닥",
             color="red", sub=f"꼭대기의 *{bottom / peak * 100:.0f}%*", react="shock"),
        beat("line", 5.6, [[0, "엔저로 *반등* 시작"], [3.0, "2024년 2월 *드디어 본전*"]],
             chart="nk2", **ln, rev0=r(2008.99), rev1=r(2024.14),
             marks=[{"x": 2009.19, "text": f"{bottom:,.0f}엔", "color": "red", "below": True},
                    {"x": 2024.14, "text": f"{back:,.0f}엔\n34년 만에 회복", "color": "green"}], react="happy"),
        beat("vs", 5.0, f"같은 34년, 미국은 *{spx_x:.0f}배*",
             a=dict(label="일본 닛케이", value=round(back / peak, 2), dec=2, unit="배", icon="jp", sub="1989.12→2024.2"),
             b=dict(label="미국 S&P500", value=round(spx_x, 1), dec=1, unit="배", icon="us", color="green", sub="같은 기간"),
             result=f"미국이 {spx_x / (back / peak):.0f}배 더 벌었다", react="sad"),
        beat("line", 4.8, [[0, "그리고 *2026년*"], [2.4, f"*{top:,.0f}엔* 사상 최고"]],
             chart="nk3", **ln, rev0=r(2024.14), rev1=1.0,
             marks=[{"x": 2026.41, "text": f"{top:,.0f}엔\n사상 최고", "color": "yel"}], react="proud"),
        hook("big", 3.6, f"바닥에 샀다면 *{from_bottom:.1f}배*", value=round(from_bottom, 1), dec=1, unit="배",
             label="2009년 바닥에 샀다면", color="yel", sub=f"꼭대기에 산 사람은 *{from_peak:.1f}배*", react="shock"),
        beat("calc", 5.6, "*언제 사느냐*가 전부", rows=[
            "1989년 꼭대기에 1억",
            f"→ {years_peak:.0f}년 뒤 *{from_peak:.1f}억*",
            "2009년 바닥에 1억",
            f"→ {years_bottom:.0f}년 뒤 *{from_bottom:.1f}억*",
        ], result=f"같은 주식, *{from_bottom / from_peak:.1f}배* 차이", stagger=0.55, react="think"),
        beat("text", 4.0, "또 꼭대기일까?", lines=["지금 닛케이는", "*사상 최고* 근처"], react="think"),
    ]
    data = build(["1989년 일본 주식 산 사람", "*34년 동안 손해* 봤다"], beats,
                 ask("지금 일본 주식?", "더 오른다\n산다", "또 버블\n안 산다"),
                 source="자료: 닛케이225 연말·최고/최저 종가 (닛케이·JPX, 주요 언론)\n"
                        "S&P500 월평균(Shiller) · 배당 제외 · 투자 권유 아님", flags=["jp", "us"])
    return data


PRESETS = {
    "s_nikkei": ("[S안] 1989년 일본 주식 산 사람, 34년 동안 손해", lambda: ("sx", nikkei(), "clean")),
}

# 작업자별 프리셋 파일 (있으면 합침). 한 파일이 깨져도 나머지 영상은 만들 수 있게 경고만 출력.
for _mod in ("new_s1", "new_s2", "new_s3", "new_s4"):
    try:
        _m = __import__(f"{__package__}.{_mod}", fromlist=["PRESETS"])
        PRESETS.update(getattr(_m, "PRESETS", {}))
    except ModuleNotFoundError as _e:
        if _mod not in str(_e):
            print(f"⚠  {_mod} 불러오기 실패: {_e}")
    except Exception as _e:  # noqa: BLE001
        print(f"⚠  {_mod} 불러오기 실패: {type(_e).__name__}: {_e}")
