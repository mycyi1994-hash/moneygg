"""모션 영상용 공개 데이터 내려받기·가공 (모두 무료·키 불필요).

- 세계 GDP: 세계은행 (datasets/gdp)
- 빅맥 지수: 이코노미스트 (TheEconomist/big-mac-data)
- 원·달러 환율: 미 연준 FRED (datasets/exchange-rates) + 최신 며칠 (fawazahmed0 currency-api)
- 브렌트유: 미 에너지정보청 EIA (datasets/oil-prices)
"""

from __future__ import annotations

import datetime as dt
import io
import json
import tarfile
from pathlib import Path

import requests

from ..config import OUTPUT_DIR
from .countries import info, is_country

RAW = OUTPUT_DIR / "data" / "raw"
GH = "https://raw.githubusercontent.com/"
URLS = {
    "gdp.csv": GH + "datasets/gdp/main/data/gdp.csv",
    "bigmac.csv": GH + "TheEconomist/big-mac-data/master/output-data/big-mac-full-index.csv",
    "fx_daily.csv": GH + "datasets/exchange-rates/main/data/daily.csv",
    "brent.csv": GH + "datasets/oil-prices/main/data/brent-daily.csv",
}


def fetch(name: str, max_age_hours: float = 12) -> Path:
    """공개 CSV 를 내려받아 output/data/raw 에 캐시."""
    path = RAW / name
    if path.exists() and (dt.datetime.now().timestamp() - path.stat().st_mtime) < max_age_hours * 3600:
        return path
    RAW.mkdir(parents=True, exist_ok=True)
    try:
        r = requests.get(URLS[name], timeout=120)
        r.raise_for_status()
        path.write_bytes(r.content)
    except Exception as e:  # noqa: BLE001
        if not path.exists():
            raise RuntimeError(f"데이터를 내려받지 못했습니다({name}): {e}") from e
        print(f"⚠  {name} 새로 받기 실패 → 예전 파일 사용")
    return path


# ------------------------------------------------------------------ 세계 GDP 레이스
def gdp_race(top_n: int = 10, highlight: str = "KOR") -> dict:
    import pandas as pd
    g = pd.read_csv(fetch("gdp.csv"))
    g = g[g["Country Code"].map(is_country)].copy()
    g["rank"] = g.groupby("Year")["Value"].rank(ascending=False, method="first")
    years = sorted(g["Year"].unique())
    piv_v = g.pivot(index="Year", columns="Country Code", values="Value").reindex(years)
    piv_r = g.pivot(index="Year", columns="Country Code", values="rank").reindex(years)
    ids = sorted(set(piv_r.columns[(piv_r <= top_n + 1).any()]) | {highlight})
    ents = [info(c) for c in ids]
    values = {c: [None if pd.isna(x) else float(x) for x in piv_v[c]] for c in ids}
    hl_rank = [int(x) if not pd.isna(x) else 99 for x in piv_r[highlight]]
    name = {e["id"]: e["name"] for e in ents}
    flag = {e["id"]: e["flag"] for e in ents}

    events = []

    def add(year, ev):
        if year in years:
            events.append({"k": years.index(year), **ev})

    # 1~3위 첫 등극 (누구를 추월했는지)
    best = {}
    for y in years:
        row = piv_r.loc[y]
        for c in ids:
            r = row.get(c)
            if pd.isna(r):
                continue
            if c in best and r < best[c] and r <= 3 and y > years[0] + 1:
                prev = piv_r.loc[years[years.index(y) - 1]]
                passed = [o for o in ids if o != c and not pd.isna(row.get(o)) and not pd.isna(prev.get(o))
                          and prev[o] < prev[c] and row[o] > r]
                victim = f"{name[passed[0]]} 추월" if passed else "순위 상승"
                add(y, {"flag": flag[c], "date": str(y), "title": f"{name[c]}, 세계 {int(r)}위 등극!",
                        "sub": f"{victim} · GDP {usd_big(row_val(piv_v, y, c))}", "color": "#ffb02e"})
            best[c] = min(best.get(c, 99), r)
    # 하이라이트(한국) 이정표
    hv = piv_v[highlight]
    chg = hv.pct_change() * 100
    for y in years[1:]:
        if chg.loc[y] <= -20 and y >= 1970:
            add(y, {"icon": "💥", "date": str(y), "title": "IMF 외환위기 · 한국 GDP 폭락" if y == 1998 else f"{name[highlight]} GDP 급감",
                    "sub": f"1년 만에 {chg.loc[y]:.0f}% · 세계 {hl_rank[years.index(y)]}위로 추락", "color": "#ff4d4f", "shake": True})
    first_top = next((y for y in years if piv_r.loc[y, highlight] <= top_n), None)
    if first_top:
        add(first_top, {"flag": flag[highlight], "date": str(first_top), "title": f"{name[highlight]}, 첫 세계 TOP {top_n} 진입!",
                        "sub": f"GDP {usd_big(row_val(piv_v, first_top, highlight))} · 세계 {int(piv_r.loc[first_top, highlight])}위",
                        "color": "#00d2ff"})
    # 인도가 영국을 넘어선 해
    for a, b in (("IND", "GBR"),):
        if a in ids and b in ids:
            yy = next((y for y in years if not pd.isna(piv_r.loc[y, a]) and piv_r.loc[y, a] < piv_r.loc[y, b]
                       and piv_r.loc[y, a] <= 6), None)
            if yy:
                add(yy, {"flag": flag[a], "date": str(yy), "title": f"{name[a]}, {name[b]} 추월!",
                         "sub": f"식민 지배국을 넘어선 세계 {int(piv_r.loc[yy, a])}위", "color": "#ff9233"})
    # 같은 나라의 등극 이벤트는 가장 높은 순위 하나만
    keep, seen = [], set()
    for e in sorted(events, key=lambda e: ("등극" not in e["title"], e["title"][-6:], -e["k"])):
        key = e["title"].split(",")[0] if "등극" in e["title"] else id(e)
        if key in seen:
            continue
        seen.add(key)
        keep.append(e)
    events = sorted(keep, key=lambda e: e["k"])

    last = years[-1]
    fin = piv_r.loc[last].dropna().sort_values()
    medals = ["🥇", "🥈", "🥉"]
    rows = [{"t": f"{last}년 세계 GDP 순위", "size": 34, "color": "#aab3c5", "weight": 700}]
    for i, c in enumerate(fin.index[:3]):
        rows.append({"t": f"{medals[i]} {info(c)['name']}  {usd_big(piv_v.loc[last, c])}", "size": 42 if i == 0 else 38})
    best_r = int(piv_r[highlight].min())
    best_years = [str(y) for y in years if piv_r.loc[y, highlight] == best_r]
    rows += [
        {"t": f"{name[highlight]}은 세계 {hl_rank[-1]}위", "size": 66, "fam": "title", "grad": ["#ffffff", "#7fe7ff"],
         "glow": "#00d2ff", "gap": 26, "flag": flag[highlight]},
        {"t": f"역대 최고 {best_r}위 ({'·'.join(best_years)}년)", "size": 30, "color": "#9fb0c8", "weight": 600},
        {"t": f"{years[0]}년엔 {hl_rank[0]}위였어요", "size": 30, "color": "#9fb0c8", "weight": 600},
    ]
    flags = [e["flag"] for e in ents] + [e.get("flag") for e in events]
    return {
        "keys": [str(y) for y in years], "entities": ents, "values": values, "format": "usd_big",
        "highlight": highlight, "hlRank": hl_rank, "events": events, "flags": [f for f in flags if f],
        "unitLabel": "명목 GDP (미국 달러)", "source": "자료: 세계은행(World Bank)",
        "outro": rows,
    }


def row_val(piv, y, c):
    return float(piv.loc[y, c])


def usd_big(x: float) -> str:
    if x >= 1e13:
        return f"{x / 1e12:.1f}조 달러"
    if x >= 1e12:
        return f"{x / 1e12:.2f}조 달러"
    return f"{x / 1e8:,.0f}억 달러"


# ------------------------------------------------------------------ 빅맥 지수 레이스
def bigmac_race(top_n: int = 10, highlight: str = "KOR", exclude=("VEN",)) -> dict:
    import pandas as pd
    b = pd.read_csv(fetch("bigmac.csv"))
    b = b[~b["iso_a3"].isin(exclude)].copy()
    b["date"] = pd.to_datetime(b["date"])
    dates = sorted(b["date"].unique())
    b["rank"] = b.groupby("date")["dollar_price"].rank(ascending=False, method="first")
    piv_v = b.pivot(index="date", columns="iso_a3", values="dollar_price").reindex(dates)
    piv_r = b.pivot(index="date", columns="iso_a3", values="rank").reindex(dates)
    loc = b.pivot(index="date", columns="iso_a3", values="local_price").reindex(dates)
    ids = sorted(set(piv_r.columns[(piv_r <= top_n + 1).any()]) | {highlight, "USA"})
    ents = [info(c) for c in ids]
    values = {c: [None if pd.isna(x) else round(float(x), 3) for x in piv_v[c]] for c in ids}
    hl_rank = [int(x) if not pd.isna(x) else 99 for x in piv_r[highlight]]
    counts = piv_v.notna().sum(axis=1).tolist()
    keys = [pd.Timestamp(d).strftime("%Y.%m") for d in dates]

    events = []
    hl = loc[highlight]
    prev = None
    for i, d in enumerate(dates):
        p = hl.iloc[i]
        if pd.isna(p):
            continue
        if prev is not None and p > prev and i > 0:
            events.append({"k": i, "icon": "🍔", "date": keys[i],
                           "title": f"한국 빅맥 {int(prev):,}원 → {int(p):,}원",
                           "sub": f"달러로 ${piv_v.iloc[i][highlight]:.2f} · {counts[i]}개국 중 {hl_rank[i]}위",
                           "color": "#ffb02e"})
        prev = p
    # 300원 이상 인상 + 서로 3단계 이상 떨어진 것만 (마지막 인상은 항상 포함)
    def jump(e):
        a_, b_ = e["title"].replace("한국 빅맥 ", "").replace(",", "").replace("원", "").split(" → ")
        return int(b_) - int(a_)
    picked = []
    for e in events:
        if (jump(e) >= 300 or e is events[-1]) and (not picked or e["k"] - picked[-1]["k"] >= 3):
            picked.append(e)
    events = picked
    top1 = piv_v.iloc[-1].idxmax()
    rows = [
        {"t": f"{keys[-1]} 빅맥 가격 (달러 환산)", "size": 32, "color": "#aab3c5", "weight": 700},
        {"t": f"🥇 {info(top1)['name']}  ${piv_v.iloc[-1][top1]:.2f}", "size": 42},
        {"t": f"미국  ${piv_v.iloc[-1]['USA']:.2f}", "size": 36, "flag": "us", "weight": 700},
        {"t": f"한국 {int(hl.iloc[-1]):,}원 = ${piv_v.iloc[-1][highlight]:.2f}", "size": 52, "fam": "title",
         "grad": ["#ffffff", "#ffe08a"], "glow": "#ffb02e", "gap": 22, "flag": "kr"},
        {"t": f"{counts[-1]}개국 중 {hl_rank[-1]}위 · 생각보다 싸다?", "size": 34, "color": "#ffd27a", "weight": 800},
        {"t": "※ 베네수엘라는 환율 왜곡이 커서 제외", "size": 22, "color": "#8c97ab", "weight": 500, "gap": 4},
    ]
    return {
        "keys": keys, "entities": ents, "values": values, "format": "usd_price", "keySize": 112,
        "highlight": highlight, "hlRank": hl_rank, "events": events,
        "flags": [e["flag"] for e in ents] + ["kr", "us"],
        "unitLabel": "빅맥 1개 가격 (달러 환산)", "source": "자료: 이코노미스트 빅맥지수",
        "outro": rows,
    }


# ------------------------------------------------------------------ 원·달러 환율
def _recent_usdkrw(after: dt.date) -> list[tuple[str, float]]:
    """FRED 자료 이후 최근 며칠: currency-api (pages.dev → 안 되면 npm 패키지)."""
    out = []
    day = after + dt.timedelta(days=1)
    today = dt.date.today()
    while day <= today:
        rate = None
        try:
            r = requests.get(f"https://{day}.currency-api.pages.dev/v1/currencies/usd.min.json", timeout=15)
            if r.ok:
                rate = r.json()["usd"]["krw"]
        except Exception:  # noqa: BLE001
            pass
        if rate is None:
            try:
                ver = f"{day.year}.{day.month}.{day.day}"
                r = requests.get(f"https://registry.npmjs.org/@fawazahmed0/currency-api/-/currency-api-{ver}.tgz",
                                 timeout=60)
                if r.ok:
                    with tarfile.open(fileobj=io.BytesIO(r.content)) as tf:
                        f = tf.extractfile("package/v1/currencies/usd.min.json")
                        rate = json.load(f)["usd"]["krw"]
            except Exception:  # noqa: BLE001
                pass
        if rate:
            out.append((str(day), float(rate)))
        day += dt.timedelta(days=1)
    return out


def usdkrw_daily():
    import pandas as pd
    fx = pd.read_csv(fetch("fx_daily.csv"))
    fx = fx[fx["Country"] == "South Korea"]
    s = pd.Series(fx["Exchange rate"].values, index=pd.to_datetime(fx["Date"])).dropna().sort_index()
    rec = _recent_usdkrw(s.index[-1].date())
    if rec:
        s = pd.concat([s, pd.Series([v for _, v in rec], index=pd.to_datetime([d for d, _ in rec]))])
        s = s[~s.index.duplicated(keep="last")].sort_index()
    return s


def brent_daily():
    import pandas as pd
    o = pd.read_csv(fetch("brent.csv"))
    return pd.Series(o["Price"].values, index=pd.to_datetime(o["Date"])).dropna().sort_index()


# ------------------------------------------------------------------ 시계열 공통 도우미
def _peak(s, a, b, low=False):
    w = s[a:b]
    d = w.idxmin() if low else w.idxmax()
    return d, float(w.loc[d])


def _since(s, d, v, low=False):
    """d 이전에 v 이상(이하)이었던 마지막 날 → 'N년 만의 최고(최저)'."""
    before = s[: d - __import__("pandas").Timedelta(days=60)]
    hit = before[before <= v] if low else before[before >= v]
    if hit.empty:
        return f"{s.index[0].year}년 이후 {'최저' if low else '최고'}"
    yrs = int(((d - hit.index[-1]).days + 60) // 365.25)
    return f"{yrs}년 만의 {'최저' if low else '최고'}"


def _chg(s, d, days):
    import pandas as pd
    base = s[: d - pd.Timedelta(days=days)]
    return (float(s.loc[d]) / float(base.iloc[-1]) - 1) * 100 if len(base) else 0.0


def _episodes(s, k=3, gap_days=365, low=False):
    """서로 1년 이상 떨어진 최고(최저) 구간 k개."""
    picked = []
    for d, v in (s.sort_values(ascending=low)).items():
        if all(abs((d - p).days) >= gap_days for p, _ in picked):
            picked.append((d, float(v)))
        if len(picked) == k:
            break
    return picked


def _ts(index):
    return [int(d.value // 10**6) for d in index]


# ------------------------------------------------------------------ 원·달러 환율 타임라인
def fx_timeline() -> dict:
    import pandas as pd
    s = usdkrw_daily()
    ev = []

    def add(d, title, sub, icon, color, shake=False, tag=None):
        ev.append({"date": int(pd.Timestamp(d).value // 10**6), "title": title, "sub": sub, "icon": icon,
                   "color": color, "shake": shake, "tag": tag, "datestr": pd.Timestamp(d).strftime("%Y.%m")})

    d, v = _peak(s, "1997-10", "1998-03")
    add(d, "IMF 외환위기", f"1달러 {v:,.0f}원 · 두 달 만에 +{_chg(s, d, 70):.0f}%", "💥", "#ff3b4f", True, "IMF")
    d0 = s["2008-09-15":].index[0]
    add(d0, "리먼 브라더스 파산", "글로벌 금융위기 시작", "🏦", "#ff9a3d")
    d, v = _peak(s, "2008-10", "2009-06")
    add(d, "금융위기 최고점", f"1달러 {v:,.0f}원 · {_since(s, d, v)}", "🔥", "#ff3b4f", True, "금융위기")
    d, v = _peak(s, "2020-02", "2020-05")
    add(d, "코로나 쇼크", f"1달러 {v:,.0f}원까지 급등", "🦠", "#ffb02e")
    d, v = _peak(s, "2022-08", "2022-12")
    add(d, "미국 초고속 금리인상 · 킹달러", f"1달러 {v:,.0f}원 · {_since(s, d, v)}", "💵", "#ff9a3d", True)
    d0 = s["2024-12-03":].index[0]
    _, v2 = _peak(s, "2024-12", "2025-01")
    add(d0, "12·3 비상계엄 사태", f"연말 {v2:,.0f}원까지 상승", "⚠️", "#ffb02e")
    d, v = _peak(s, "2025-03", "2025-05")
    add(d, "미국 상호관세 충격", f"1달러 {v:,.0f}원 · {_since(s, d, v)}", "📦", "#ff9a3d")
    last_year = s[s.index >= s.index[-1] - pd.Timedelta(days=400)]
    d, v = last_year.idxmax(), float(last_year.max())
    if d < s.index[-1] - pd.Timedelta(days=20):
        add(d, f"{_since(s, d, v)}치", f"1달러 {v:,.0f}원", "📈", "#ff3b4f", True, f"{d:%Y}")
    ev.sort(key=lambda e: e["date"])

    top = _episodes(s, 3)
    names = {1997: "IMF", 1998: "IMF", 2008: "금융위기", 2009: "금융위기"}
    names.update({y: "최근" for y in range(s.index[-1].year - 1, s.index[-1].year + 1)})
    medals = ["🥇", "🥈", "🥉"]
    now = float(s.iloc[-1])
    rows = [{"t": "원·달러 환율 역대 TOP 3", "size": 32, "color": "#aab3c5", "weight": 700}]
    for i, (d, v) in enumerate(top):
        label = f" {names[d.year]}" if d.year in names else ""
        rows.append({"t": f"{medals[i]} {d:%Y.%m}{label}  {v:,.0f}원", "size": 42 if i == 0 else 38})
    rows += [
        {"t": f"지금 1달러 = {now:,.0f}원", "size": 60, "fam": "title", "grad": ["#ffffff", "#ffd0d6"],
         "glow": "#ff4057", "gap": 24},
        {"t": f"100만원 → ${1e6 / now:,.0f}  ({s.index[-1]:%Y.%m.%d} 기준)", "size": 30, "color": "#9fb0c8", "weight": 600},
    ]
    return {
        "dates": _ts(s.index), "values": [round(float(x), 2) for x in s.values], "unit": "won",
        "unitLabel": "원·달러 환율", "valueLabel": "1달러 =", "events": ev, "stat": "fx",
        "heat": [1000, 1250, 1450], "yMin": 500, "slowWidth": 70, "slowK": 5,
        "refLines": [{"v": 1500, "label": "1,500원 선", "color": "#ff5a6e"}],
        "outro": rows, "triumphant": False,
    }


# ------------------------------------------------------------------ 국제유가 타임라인
def oil_timeline() -> dict:
    import pandas as pd
    s = brent_daily()
    fx = usdkrw_daily().reindex(s.index.union(usdkrw_daily().index)).ffill().reindex(s.index).bfill()
    ev = []

    def add(d, title, sub, icon, color, shake=False, tag=None):
        ev.append({"date": int(pd.Timestamp(d).value // 10**6), "title": title, "sub": sub, "icon": icon,
                   "color": color, "shake": shake, "tag": tag})

    d, v = _peak(s, "1990-07", "1991-01")
    add(d, "걸프전 쇼크", f"3개월 만에 +{_chg(s, d, 90):.0f}% · ${v:.2f}", "💥", "#ff3b4f", True, "걸프전")
    d, v = _peak(s, "1998-06", "1999-03", low=True)
    add(d, "유가 대폭락", f"아시아 외환위기 여파 · ${v:.2f} ({_since(s, d, v, True)})", "📉", "#38bdf8", False, "최저")
    d, v = _peak(s, "2008-01", "2008-12")
    add(d, "역대 최고가", f"1배럴 ${v:.2f} · {_since(s, d, v)}", "🔥", "#ff3b4f", True, "역대 최고")
    d, v = _peak(s, "2008-07", "2009-06", low=True)
    add(d, "금융위기 폭락", f"5개월 만에 {_chg(s, d, 176):.0f}% · ${v:.2f}", "📉", "#38bdf8")
    d1, v1 = _peak(s, "2014-01", "2014-12")
    d, v = _peak(s, "2014-06", "2016-06", low=True)
    add(d, "셰일 혁명 · 유가 전쟁", f"${v1:.0f} → ${v:.0f} 폭락", "🛢️", "#38bdf8")
    d, v = _peak(s, "2020-01", "2020-06", low=True)
    add(d, "코로나 · 마이너스 유가", f"미국 WTI 사상 첫 마이너스 · 브렌트 ${v:.2f}", "🦠", "#38bdf8", False, "코로나")
    d, v = _peak(s, "2022-01", "2022-12")
    add(d, "러시아 우크라이나 침공", f"${v:.2f} · {_since(s, d, v)}", "⚔️", "#ff9a3d", True)
    last_year = s[s.index >= s.index[-1] - pd.Timedelta(days=300)]
    d, v = last_year.idxmax(), float(last_year.max())
    add(d, f"{_since(s, d, v)}치", f"1배럴 ${v:.2f} · {d:%Y년 %-m월}", "🔥", "#ff3b4f", True, f"{d:%Y}")
    ev.sort(key=lambda e: e["date"])

    top = _episodes(s, 3)
    medals = ["🥇", "🥈", "🥉"]
    now = float(s.iloc[-1])
    pct = (s >= now).mean() * 100
    rows = [{"t": "브렌트유 역대 TOP 3", "size": 32, "color": "#aab3c5", "weight": 700}]
    for i, (d, v) in enumerate(top):
        rows.append({"t": f"{medals[i]} {d:%Y.%m}  ${v:.2f}", "size": 42 if i == 0 else 38})
    rows += [
        {"t": f"지금 1배럴 ${now:.2f}", "size": 60, "fam": "title", "grad": ["#ffffff", "#ffe2b8"],
         "glow": "#ff9f1c", "gap": 24},
        {"t": f"{s.index[0]:%Y}년 이후 상위 {pct:.1f}% 수준", "size": 32, "color": "#ffcf8a", "weight": 800},
        {"t": f"역대 최저 ${float(s.min()):.2f} ({s.idxmin():%Y.%m})", "size": 28, "color": "#9fb0c8", "weight": 600},
    ]
    return {
        "dates": _ts(s.index), "values": [round(float(x), 2) for x in s.values], "unit": "usd",
        "fx": [round(float(x), 2) for x in fx.values],
        "unitLabel": "브렌트유 (미국 달러)", "valueLabel": "1배럴 =", "events": ev, "stat": "oil",
        "heat": [30, 70, 110], "yMin": 0, "slowWidth": 70, "slowK": 5,
        "refLines": [{"v": 100, "label": "100달러 선", "color": "#ff9a3d"}],
        "outro": rows, "triumphant": False,
    }


# ------------------------------------------------------------------ 1인당 GDP 추월의 역사
URLS["population.csv"] = GH + "datasets/population/main/data/population.csv"


def percapita_chase(hero: str = "KOR",
                    rivals=("GHA", "PHL", "TUR", "MEX", "PRT", "GRC", "ESP", "SAU", "ITA", "JPN")) -> dict:
    """한국 1인당 GDP 가 다른 나라들을 차례로 추월하는 이야기 (세계은행 GDP ÷ 인구)."""
    import pandas as pd
    g = pd.read_csv(fetch("gdp.csv"))
    p = pd.read_csv(fetch("population.csv"))
    m = g.merge(p, on=["Country Code", "Year"], suffixes=("_g", "_p"))
    m["pc"] = m["Value_g"] / m["Value_p"]
    pv = m.pivot(index="Year", columns="Country Code", values="pc")
    years = [int(y) for y in pv.index if not pd.isna(pv.loc[y, hero])]
    pv = pv.loc[years]
    h = pv[hero]
    out = []
    for c in rivals:
        s = pv[c]
        if s.loc[: years[0] + 5].isna().all():      # 초반 자료가 없으면 '추월'이 착시가 되므로 제외
            print(f"⚠  {c}: {years[0]}년대 자료가 없어 제외")
            continue
        both = (~s.isna()).tolist()
        ahead = (h > s).tolist()
        # 마지막으로 앞지른 해 (두 해 모두 자료가 있을 때만, 이후로 계속 앞섬)
        pass_year = None
        if ahead[-1]:
            for i in range(len(years) - 1, 0, -1):
                if ahead[i] and both[i] and both[i - 1] and not ahead[i - 1]:
                    pass_year = years[i]
                    break
        inf = info(c)
        out.append({**inf, "values": [None if pd.isna(x) else round(float(x), 1) for x in s], "passYear": pass_year,
                    "ratio": round(float(h.iloc[-1] / s.iloc[-1]), 3)})
    out.sort(key=lambda r: (r["passYear"] is None, r["passYear"] or 0, -r["ratio"]))
    hi = info(hero)
    return {
        "years": years, "hero": {**hi, "values": [round(float(x), 1) for x in h]},
        "rivals": out, "flags": [hi["flag"]] + [r["flag"] for r in out],
        "stats": {"first": round(float(h.iloc[0])), "last": round(float(h.iloc[-1])),
                  "mult": round(float(h.iloc[-1] / h.iloc[0])), "y0": years[0], "y1": years[-1]},
        "source": "자료: 세계은행 · 1인당 GDP(명목 달러) = GDP ÷ 인구",
    }


# ------------------------------------------------------------------ 시안 A·B·C 용 데이터 (투자·국뽕)
URLS.update({
    "gold_monthly.csv": GH + "datasets/gold-prices/main/data/monthly.csv",
    "spx_monthly.csv": GH + "datasets/s-and-p-500/main/data/data.csv",
    "vix_daily.csv": GH + "datasets/finance-vix/main/data/vix-daily.csv",
    # 주의: 이 저장소는 파일 이름이 서로 바뀌어 있음 (inflation-gdp.csv 가 실제 소비자물가)
    "inflation_a.csv": GH + "datasets/inflation/main/data/inflation-gdp.csv",
    "inflation_b.csv": GH + "datasets/inflation/main/data/inflation-consumer.csv",
    "cpi_us.csv": GH + "datasets/cpi-us/main/data/cpiai.csv",
    "life_expectancy.csv": GH + ("owid/owid-datasets/master/datasets/"
                                 "Life%20expectancy%20-%20Riley%20(2005)%2C%20Clio%20Infra%20(2015)%2C%20and%20UN%20(2019)/"
                                 "Life%20expectancy%20-%20Riley%20(2005)%2C%20Clio%20Infra%20(2015)%2C%20and%20UN%20(2019).csv"),
})


def _monthly(name, col):
    import pandas as pd
    df = pd.read_csv(fetch(name))
    return pd.Series(df[col].values, index=pd.to_datetime(df.iloc[:, 0])).dropna().sort_index()


def gold_history() -> dict:
    """금값 190년: 고정 시대 → 닉슨 쇼크 → 100배, 그리고 '고점에 사면 26년'."""
    s = _monthly("gold_monthly.csv", "Price")
    d71 = s["1971-08"].index[0]
    p80 = s["1979":"1981"].idxmax()
    rec80 = s[(s.index > p80) & (s >= s[p80])].index[0]
    low99 = s["1998":"2001"].idxmin()
    p11 = s["2010":"2012"].idxmax()
    low15 = s["2013":"2016"].idxmin()
    p20 = s["2019":"2021"].idxmax()
    ath = s.idxmax()
    ev = [
        (s["1934-01"].index[0], "📜", "금값 고정", "미국, 금값을 법으로 고정", "1온스 = 35달러 · 이후 37년간 묶임", False),
        (d71, "💥", "닉슨 쇼크", "닉슨 쇼크 · 금 태환 정지", f"달러-금 연결이 끊김 · 당시 ${s[d71]:.0f}", True),
        (p80, "🔥", "1차 고점", f"1차 고점 ${s[p80]:,.0f} (월평균)", f"다시 넘기까지 {int((rec80 - p80).days // 365.25)}년", True),
        (low99, "🧊", "바닥", f"바닥 ${s[low99]:,.0f}", f"1980년 고점보다 {s[low99] / s[p80] - 1:.0%}", False),
        (p11, "🔥", "2차 고점", f"2차 고점 ${s[p11]:,.0f}", "유럽 재정위기", False),
        (low15, "🧊", "다시 하락", f"다시 {s[low15] / s[p11] - 1:.0%}", f"2011년 고점 대비 · ${s[low15]:,.0f}", False),
        (p20, "🦠", "코로나 최고가", f"코로나 · 당시 최고 ${s[p20]:,.0f}", "불안할수록 금으로", False),
        (ath, "👑", "사상 최고", f"사상 최고 ${s[ath]:,.0f}", f"{ath:%Y년 %-m월} (월평균)", True),
    ]
    events = [{"date": int(d.value // 10**6), "icon": i, "short": sh_, "title": t, "sub": sub, "shake": sh,
               "chip": f"{d:%Y.%m}", "price": float(s[d])} for d, i, sh_, t, sub, sh in ev]
    return {
        "dates": [int(d.value // 10**6) for d in s.index], "values": [float(x) for x in s.values],
        "events": events, "unit": "usd",
        "stats": {"y0": s.index[0].year, "y1": s.index[-1].year, "now": float(s.iloc[-1]), "nowDate": f"{s.index[-1]:%Y.%m}",
                  "p71": float(s[d71]), "mult71": round(float(s.iloc[-1] / s[d71])), "p80": float(s[p80]),
                  "wait80": int((rec80 - p80).days // 365.25), "ath": float(s[ath]), "athDate": f"{ath:%Y.%m}"},
        "source": "자료: 세계금협회·런던금시장 월평균 (datasets/gold-prices)",
    }


def cash_value_kr(base_year: int = 1990, amount: float = 1e8) -> dict:
    """1990년 1억을 금고에 넣어뒀다면 — 한국 소비자물가로 본 현금 가치."""
    import pandas as pd
    k = None
    for name in ("inflation_a.csv", "inflation_b.csv"):    # 한국 2022년 소비자물가(5.1%)로 진짜 CPI 파일 판별
        inf = pd.read_csv(fetch(name))
        cand = inf[inf["Country Code"] == "KOR"].set_index("Year")["Inflation"].sort_index()
        if 4.5 <= float(cand.get(2022, 0)) <= 5.6:
            k = cand
            break
    if k is None:
        raise RuntimeError("한국 소비자물가 자료를 확인할 수 없습니다 (2022년 값 검증 실패)")
    years = [y for y in k.index if y >= base_year]
    level, value = 1.0, [amount]
    for y in years[1:]:
        level *= 1 + k[y] / 100
        value.append(amount / level)
    rates = [round(float(k[y]), 2) for y in years]
    cagr = level ** (1 / (years[-1] - years[0])) - 1
    cpi = _monthly("cpi_us.csv", "Index")
    us_mult = float(cpi.iloc[-1] / cpi.iloc[0])
    top = sorted(((float(k[y]), y) for y in years[1:]), reverse=True)[:3]
    peak = max(years[1:], key=lambda y: float(k[y]))
    notes = {peak: "최고 기록", 1998: "IMF 외환위기", 2008: "글로벌 금융위기", 2022: "고물가 시대"}
    events = [{"year": int(y), "title": (f"물가 {float(k[y]):.1f}% · {label}" if y == peak else f"{label} · 물가 {float(k[y]):.1f}%"),
               "sub": f"그해 1억의 가치 {round(float(value[years.index(y)]) / 1e4):,}만원"}
              for y, label in sorted(notes.items()) if y in years]
    return {
        "events": events,
        "years": [int(y) for y in years], "values": [round(float(v)) for v in value], "rates": rates,
        "stats": {"base": int(base_year), "last": int(years[-1]), "amount": float(amount), "final": round(value[-1]),
                  "mult": round(float(level), 2), "cagr": round(float(cagr) * 100, 2),
                  "usStart": cpi.index[0].year, "usEnd": f"{cpi.index[-1]:%Y.%m}", "usMult": round(us_mult, 1),
                  "topYears": [{"year": int(y), "rate": round(r, 1)} for r, y in top]},
        "source": "자료: 세계은행 소비자물가 상승률(한국) · 미국 노동통계국 CPI",
    }


def stock_holding(periods=(1, 3, 5, 10, 15, 20)) -> dict:
    """미국 주식(S&P500) 155년: 몇 년 들고 있으면 플러스였나 (가격지수, 배당 제외)."""
    import numpy as np
    s = _monthly("spx_monthly.csv", "SP500")
    out = []
    for h in periods:
        r = (s.shift(-12 * h) / s - 1).dropna()
        out.append({"years": h, "win": round(float((r > 0).mean() * 100), 1), "n": int(len(r)),
                    "worst": round(float(r.min() * 100)), "worstFrom": f"{r.idxmin():%Y.%m}",
                    "best": round(float(r.max() * 100)), "bestFrom": f"{r.idxmax():%Y.%m}",
                    "median": round(float(r.median() * 100))})
    jan = s[s.index.month == 1]
    yr = (jan.shift(-1) / jan - 1).dropna()
    annual = [{"year": int(d.year), "r": round(float(v * 100), 1)} for d, v in yr.items()]
    return {"periods": out, "annual": annual, "y0": int(s.index[0].year), "y1": f"{s.index[-1]:%Y.%m}",
            "upYears": int((yr > 0).sum()), "nYears": int(len(yr)),
            "source": "자료: 로버트 실러 S&P500 월평균 지수(배당 제외) · 1871년부터 매달 샀다고 가정"}


def life_expectancy(hero: str = "KOR", min_pop: float = 1e6,
                    watch=("USA", "GBR", "DEU", "FRA", "CAN", "NOR", "SWE", "ITA", "AUS", "CHE", "JPN", "HKG")) -> dict:
    """기대수명 순위 (UN 추정, 인구 100만 이상 나라)."""
    import pandas as pd
    import pycountry
    le = pd.read_csv(fetch("life_expectancy.csv"))

    def iso(n):
        try:
            return pycountry.countries.lookup(n).alpha_3
        except LookupError:
            return None
    le["iso"] = le["Entity"].map({n: iso(n) for n in le["Entity"].unique()})
    le = le.dropna(subset=["iso"])
    pop = pd.read_csv(fetch("population.csv"))
    big = set(pop[(pop["Year"] == 2019) & (pop["Value"] >= min_pop)]["Country Code"])
    le = le[le["iso"].isin(big) & (le["Year"] >= 1950)]
    pv = le.pivot_table(index="Year", columns="iso", values="Life expectancy")
    years = [int(y) for y in pv.index]
    rank = pv.rank(axis=1, ascending=False, method="first")
    h = pv[hero]
    ids = sorted(set(rank.columns[(rank <= 10).any()]) | set(watch) | {hero})
    ents = []
    for c in ids:
        inf = info(c)
        s = pv[c]
        both, ahead = (~s.isna()).tolist(), (h > s).tolist()
        pass_year = None
        if c != hero and ahead[-1]:
            for i in range(len(years) - 1, 0, -1):
                if ahead[i] and both[i] and both[i - 1] and not ahead[i - 1]:
                    pass_year = years[i]
                    break
        ents.append({**inf, "values": [None if pd.isna(x) else round(float(x), 2) for x in s],
                     "ranks": [None if pd.isna(x) else int(x) for x in rank[c]], "passYear": pass_year})
    return {
        "years": years, "entities": ents, "hero": hero,
        "rank": [int(x) for x in rank[hero]], "n": int(pv.notna().sum(axis=1).iloc[-1]),
        "flags": [e["flag"] for e in ents],
        "stats": {"y0": years[0], "y1": years[-1], "v0": round(float(h.iloc[0]), 1), "v1": round(float(h.iloc[-1]), 1),
                  "r0": int(rank[hero].iloc[0]), "r1": int(rank[hero].iloc[-1])},
        "source": "자료: UN 세계인구전망(2019) · Our World in Data · 인구 100만 이상 나라",
    }


VIX_NAMES = {"1998-10": "러시아 디폴트·LTCM", "2001-09": "9·11 테러", "2002-08": "닷컴 붕괴·회계 부정",
             "2008-11": "글로벌 금융위기", "2010-05": "플래시 크래시·유럽 위기", "2011-08": "미국 신용등급 강등",
             "2015-08": "중국 위안화 쇼크", "2020-03": "코로나 팬데믹", "2020-10": "코로나 재확산·미국 대선",
             "2025-04": "미국 상호관세 충격"}


def vix_fear(level: float = 40) -> dict:
    """공포지수(VIX)가 level 을 넘어 정점일 때 샀다면 1년 뒤 S&P500 수익률."""
    import pandas as pd
    v = pd.read_csv(fetch("vix_daily.csv"))
    v.index = pd.to_datetime(v["DATE"])
    mv = v["CLOSE"].resample("MS").max()
    sp = _monthly("spx_monthly.csv", "SP500")
    eps = []
    for d, x in mv[mv >= level].items():
        if eps and (d - eps[-1]["start"]).days < 240:
            if x > eps[-1]["vix"]:
                eps[-1].update(vix=float(x), peak=d)
            continue
        eps.append({"start": d, "peak": d, "vix": float(x)})
    out = []
    for e in eps:
        d = e["peak"]
        r0, r12 = sp.get(d), sp.get(d + pd.DateOffset(months=12))
        ret = None if (r0 is None or r12 is None) else round(float(r12 / r0 - 1) * 100, 1)
        out.append({"month": f"{d:%Y.%m}", "vix": round(e["vix"], 1), "name": VIX_NAMES.get(f"{d:%Y-%m}", "시장 공포"),
                    "ret": ret, "date": int(d.value // 10**6)})
    done = [o["ret"] for o in out if o["ret"] is not None]
    vm = v["CLOSE"].resample("W").max()
    return {
        "episodes": out, "dates": [int(d.value // 10**6) for d in vm.index], "vix": [round(float(x), 1) for x in vm.values],
        "stats": {"wins": sum(r > 0 for r in done), "n": len(done), "avg": round(sum(done) / len(done), 1),
                  "max": round(float(v["CLOSE"].max()), 1), "maxDate": f"{v['CLOSE'].idxmax():%Y.%m}",
                  "now": round(float(v["CLOSE"].iloc[-1]), 1), "nowDate": f"{v.index[-1]:%Y.%m.%d}"},
        "source": "자료: CBOE 공포지수(VIX) · 실러 S&P500 월평균(배당 제외)",
    }
