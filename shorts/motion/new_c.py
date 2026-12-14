"""C안 게임 시리즈 (도파민 연출): 한일전 5라운드 · 코인 서바이벌.

모든 숫자는 공개 데이터에서 계산하고, 데이터로 받을 수 없는 몇 개(2024년 1인당 GDP·최저임금)는
출처를 적은 상수로 둔다.
"""

from __future__ import annotations

import datetime as dt
import io
import json
import tarfile
from concurrent.futures import ThreadPoolExecutor

from . import datasets

CTA = "구독하고 다음 편 보기 🔔"
RAW = datasets.RAW
GH = datasets.GH

datasets.URLS["height_ncd.csv"] = GH + ("owid/owid-datasets/master/datasets/Human%20Height%20-%20NCD%20RisC%20(2017)/"
                                        "Human%20Height%20-%20NCD%20RisC%20(2017).csv")

# 세계은행 1인당 GDP 2024 (current US$) — FRED PCAGDPKRA646NWDB · PCAGDPJPA646NWDB (2025-12-17 갱신)
WB_PC_2024 = {"KOR": 36238.64, "JPN": 32487.08}
# 최저시급 2026: 한국 10,320원(고용노동부 고시, 2026.1.1~) · 일본 1,177엔(2026년도 지역별 최저임금 전국 가중평균, JIL 2026.10)
MIN_WAGE_2026 = {"KOR_WON": 10320, "JPN_YEN": 1177}


# ---------------------------------------------------------------- currency-api (npm 날짜별 버전)
CUR_DIR = RAW / "curapi"
CUR_KEYS = ["krw", "jpy", "btc", "eth", "bnb", "sol", "xrp", "doge", "ada", "dot", "shib", "luna", "lunc",
            "avax", "xau", "ton", "link", "trx"]


def _cur_get(day: dt.date) -> dict | None:
    """그날 currency-api 스냅샷(usd 기준). 캐시: output/data/raw/curapi/<날짜>.json"""
    import requests
    p = CUR_DIR / f"{day}.json"
    if p.exists():
        return json.loads(p.read_text())
    ver = f"{day.year}.{day.month}.{day.day}"
    try:
        r = requests.get(f"https://registry.npmjs.org/@fawazahmed0/currency-api/-/currency-api-{ver}.tgz", timeout=90)
        if not r.ok:
            return None
        with tarfile.open(fileobj=io.BytesIO(r.content)) as tf:
            u = json.load(tf.extractfile("package/v1/currencies/usd.min.json"))
    except Exception:  # noqa: BLE001
        return None
    out = {"date": u.get("date"), "usd": {k: u["usd"].get(k) for k in CUR_KEYS}}
    CUR_DIR.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(out))
    return out


def _cur_series(days: list[dt.date]):
    """여러 날짜 스냅샷 → DataFrame(index=date, 열=코인 USD 가격 + krw)."""
    import pandas as pd
    with ThreadPoolExecutor(8) as ex:
        snaps = [s for s in ex.map(_cur_get, sorted(set(days))) if s]
    rows = []
    for s in snaps:
        row = {"date": pd.Timestamp(s["date"])}
        for k, v in s["usd"].items():
            if v:
                row[k] = v if k in ("krw", "jpy") else 1 / v
        rows.append(row)
    return pd.DataFrame(rows).drop_duplicates("date").set_index("date").sort_index()


# ---------------------------------------------------------------- 1) 한일전 5라운드
def hanil() -> dict:
    import pandas as pd
    g = pd.read_csv(datasets.fetch("gdp.csv"))
    p = pd.read_csv(datasets.fetch("population.csv"))

    def gv(df, c, y):
        s = df[(df["Country Code"] == c) & (df["Year"] == y)]["Value"]
        return float(s.iloc[0]) if len(s) else None
    pop24 = {c: gv(p, c, 2024) for c in ("KOR", "JPN")}
    gdp24 = {c: WB_PC_2024[c] * pop24[c] for c in ("KOR", "JPN")}
    pc70 = {c: gv(g, c, 1970) / gv(p, c, 1970) for c in ("KOR", "JPN")}

    le = pd.read_csv(datasets.fetch("life_expectancy.csv"))
    ly = int(le[le.Entity.isin(["South Korea", "Japan"])].groupby("Entity").Year.max().min())
    life = {c: float(le[(le.Entity == e) & (le.Year == ly)]["Life expectancy"].iloc[0])
            for c, e in (("KOR", "South Korea"), ("JPN", "Japan"))}

    h = pd.read_csv(datasets.fetch("height_ncd.csv", max_age_hours=24 * 365))
    hy = int(h.Year.max())
    hm = {c: float(h[(h.Entity == e) & (h.Year == hy)]["Mean male height (cm)"].iloc[0])
          for c, e in (("KOR", "South Korea"), ("JPN", "Japan"))}
    hf = {c: float(h[(h.Entity == e) & (h.Year == hy)]["Mean female height (cm)"].iloc[0])
          for c, e in (("KOR", "South Korea"), ("JPN", "Japan"))}

    today = dt.date.today()
    cur = None
    for back in range(0, 6):
        cur = _cur_get(today - dt.timedelta(days=back))
        if cur:
            break
    won_per_yen = cur["usd"]["krw"] / cur["usd"]["jpy"]
    wage = {"KOR": MIN_WAGE_2026["KOR_WON"], "JPN": MIN_WAGE_2026["JPN_YEN"] * won_per_yen}

    def rnd(key, title, sub, unit, dec, vals, note, show=None, big_better=True, extra=None):
        k, j = vals["KOR"], vals["JPN"]
        win = "KOR" if (k > j) == big_better else "JPN"
        hi, lo = max(k, j), min(k, j)
        ratio = hi / lo - 1
        return {"key": key, "title": title, "sub": sub, "unit": unit, "dec": dec,
                "kor": round(k, dec + 2), "jpn": round(j, dec + 2), "show": show or {},
                "winner": win, "ko": ratio >= 0.10, "ratio": round(ratio, 4), "note": note, "extra": extra or {}}

    r_gdp = rnd("gdp", "경제 규모", "GDP 2024 · 세계은행", "조 달러", 2,
                {c: gdp24[c] / 1e12 for c in gdp24},
                f"일본이 {gdp24['JPN'] / gdp24['KOR']:.1f}배 더 크다")
    r_life = rnd("life", "기대수명", f"{ly}년 · UN 세계인구전망", "세", 1, life,
                 f"일본 +{life['JPN'] - life['KOR']:.1f}년 · 일본은 세계 최장수 국가권")
    r_pc = rnd("pc", "1인당 GDP", "2024 · 세계은행", "달러", 0, WB_PC_2024,
               f"1970년엔 일본의 {pc70['KOR'] / pc70['JPN'] * 100:.0f}% → 2024년 역전!",
               extra={"y0": 1970, "kor0": round(pc70["KOR"]), "jpn0": round(pc70["JPN"])})
    r_h = rnd("height", "평균 키", f"{hy}년생 남성 · NCD-RisC", "cm", 1, hm,
              f"여성도 {hf['KOR']:.1f} vs {hf['JPN']:.1f}cm · 한국 승")
    r_w = rnd("wage", "최저시급", "2026년 · 10/17 환율", "원", 0, wage,
              f"일본 {MIN_WAGE_2026['JPN_YEN']:,}엔(전국 평균) = {wage['JPN']:,.0f}원",
              extra={"yen": MIN_WAGE_2026["JPN_YEN"], "date": str(today)})
    # 드라마 순서: 일본 2승 → 한국 3연승
    rounds = [r_gdp, r_life, r_pc, r_h, r_w]
    score = {"KOR": 0, "JPN": 0}
    for r in rounds:
        score[r["winner"]] += 1
        r["score"] = dict(score)
    kor, jpn = score["KOR"], score["JPN"]
    trail = min(r["score"]["KOR"] - r["score"]["JPN"] for r in rounds)
    if kor > jpn:
        hook_post = f"0:{-trail}에서 뒤집었다!" if trail < 0 else "한국 승리!"
    else:
        hook_post = "결과는 일본 승"
    return {
        "flags": ["kr", "jp"], "rounds": rounds, "final": score,
        "hook": {"pre": f"한국 vs 일본 {len(rounds)}판 승부", "big": f"{kor} : {jpn}", "post": hook_post},
        "sources": "세계은행 · UN WPP 2019 · NCD-RisC · 한국 고용노동부 · 일본 노동정책연구연수기구",
        "cta": CTA,
    }


# ---------------------------------------------------------------- 2) 코인 서바이벌
COIN_INFO = {
    "btc": ("비트코인", "BTC", "#f7931a"), "eth": ("이더리움", "ETH", "#8c9eff"), "bnb": ("BNB", "BNB", "#f3ba2f"),
    "sol": ("솔라나", "SOL", "#14f195"), "xrp": ("리플", "XRP", "#00aae4"), "ada": ("에이다", "ADA", "#3468d1"),
    "doge": ("도지코인", "DOGE", "#c2a633"), "avax": ("아발란체", "AVAX", "#e84142"), "shib": ("시바이누", "SHIB", "#ffa409"),
    "dot": ("폴카닷", "DOT", "#e6007a"), "ton": ("톤코인", "TON", "#0098ea"), "link": ("체인링크", "LINK", "#2a5ada"),
    "trx": ("트론", "TRX", "#ff060a"),
}
CANDIDATES = ["btc", "eth", "bnb", "sol", "xrp", "ada", "doge", "avax", "shib", "dot", "ton", "link", "trx"]
COIN_START = dt.date(2024, 3, 14)          # 비트코인 당시 사상 최고가를 찍은 날
COIN_EVENTS = [   # (날짜, 아이콘, 제목, 부제) — 사실로 확인되는 사건만
    ("2024-04-20", "⛏️", "비트코인 반감기", "채굴 보상 절반으로"),
    ("2024-08-05", "📉", "블랙 먼데이", "세계 증시 동반 폭락"),
    ("2024-11-06", "🇺🇸", "미국 대선 결과", "코인 랠리 시작"),
    ("2024-12-05", "💯", "비트코인 10만 달러 돌파", "사상 처음"),
    ("2025-04-07", "🧨", "관세 쇼크", "위험자산 급락"),
    ("2025-10-06", "🏔️", "비트코인 사상 최고가", None),
    ("2025-10-11", "💥", "역대 최대 강제청산", "하루 만에 알트코인 급락"),
]


def _coinmetrics_cap(coin: str):
    import pandas as pd
    path = RAW / "coinmetrics" / f"{coin}.csv"
    if not path.exists():
        import requests
        path.parent.mkdir(parents=True, exist_ok=True)
        r = requests.get(GH + f"coinmetrics/data/master/csv/{coin}.csv", timeout=120)
        r.raise_for_status()
        path.write_bytes(r.content)
    d = pd.read_csv(path, usecols=lambda x: x in ("time", "CapMrktEstUSD"))
    d["time"] = pd.to_datetime(d["time"])
    return d.set_index("time")["CapMrktEstUSD"]


def coins(start: dt.date = COIN_START, invest: float = 1e6) -> dict:
    import pandas as pd
    # 시작일 시총 TOP10 (스테이블코인 제외, CoinMetrics 추정 시가총액)
    caps = {}
    for c in CANDIDATES:
        try:
            s = _coinmetrics_cap(c)
            if pd.Timestamp(start) in s.index:
                caps[c] = float(s[pd.Timestamp(start)])
        except Exception:  # noqa: BLE001
            pass
    top = sorted(caps, key=lambda c: -caps[c])[:10]

    # 가격: currency-api 스냅샷 (주 2회 + 사건 전후 일간 + 최고점 근처 일간)
    today = dt.date.today()
    days = []
    for first in (start, start + dt.timedelta(days=3)):
        d = first
        while d <= today:
            days.append(d)
            d += dt.timedelta(days=7)
    for ds, *_ in COIN_EVENTS:
        e = dt.date.fromisoformat(ds)
        days += [e + dt.timedelta(days=k) for k in range(-2, 3)]
    days += [today - dt.timedelta(days=k) for k in range(0, 4)]

    def load(days):
        cur = _cur_series([x for x in days if start <= x <= today])
        cur = cur[cur.index >= pd.Timestamp(start)].dropna(subset=top + ["krw"])
        # 깨진 스냅샷 제거 (앞뒤보다 동시에 ±40% 이상 튀는 날)
        bad = set()
        for c in top + ["krw"]:
            v = cur[c].values
            for i in range(1, len(v) - 1):
                a, b = v[i] / v[i - 1], v[i] / v[i + 1]
                if (a > 1.4 and b > 1.4) or (a < 0.6 and b < 0.6):
                    bad.add(cur.index[i])
        cur = cur.drop(index=sorted(bad))
        k0 = cur.iloc[0]
        return cur, k0, pd.DataFrame({c: invest / k0["krw"] / k0[c] * cur[c] * cur["krw"] for c in top})
    cur, k0, val = load(days)
    for c in top:                                   # 코인별 최고점 앞뒤는 매일 데이터로 다시 확인
        pk = val[c].idxmax().date()
        days += [pk + dt.timedelta(days=k) for k in range(-6, 7)]
    cur, k0, val = load(days)
    end_date = cur.index[-1]
    final = val.iloc[-1]
    tot = val.sum(axis=1)

    players = []
    for c in top:
        name, sym, col = COIN_INFO.get(c, (c.upper(), c.upper(), "#ffffff"))
        s = val[c]
        players.append({
            "id": c, "name": name, "sym": sym, "color": col,
            "p0": float(k0[c]), "p1": float(cur[c].iloc[-1]),
            "final": round(float(final[c])), "peak": round(float(s.max())), "peakDate": str(s.idxmax().date()),
            "low": round(float(s.min())), "lowDate": str(s.idxmin().date()),
            "status": "win" if final[c] >= invest else ("over" if final[c] < invest * 0.2 else "hurt"),
        })
    order = sorted(range(len(players)), key=lambda i: -players[i]["final"])
    survivors = [players[i]["sym"] for i in order if players[i]["status"] == "win"]
    dead = [players[i]["sym"] for i in order if players[i]["status"] == "over"]

    # 사건: 가장 가까운 데이터 날짜에 붙이기
    events = []
    for ds, icon, title, sub in COIN_EVENTS:
        e = pd.Timestamp(ds)
        if e < cur.index[0] or e > end_date:
            continue
        i = int(abs(cur.index - e).argmin())
        btc = float(cur["btc"].iloc[i])
        if sub is None:
            sub = f"BTC ${btc:,.0f}"
        events.append({"i": i, "date": ds, "icon": icon, "title": title, "sub": sub, "btc": round(btc)})
    # 최고 수익 순간 (MVP)
    best = max(players, key=lambda p: p["peak"])
    bi = int(abs(cur.index - pd.Timestamp(best["peakDate"])).argmin())
    events.append({"i": bi, "date": best["peakDate"], "icon": "🚀", "title": f"{best['name']} {best['peak'] / invest:.1f}배!",
                   "sub": f"100만원 → {best['peak'] / 1e4:,.0f}만원 (최고점)", "mvp": best["id"]})
    events.sort(key=lambda e: e["i"])

    # 코인 아이콘 (spothq/cryptocurrency-icons, CC0) — 없으면 장면에서 글자 원으로 대체
    from .assets import WEB_DIR
    icons = []
    for c in top:
        dest = WEB_DIR / "assets" / "coins" / f"{c}.svg"
        if not dest.exists():
            try:
                import requests
                r = requests.get(GH + f"spothq/cryptocurrency-icons/master/svg/color/{c}.svg", timeout=30)
                if r.ok and r.text.lstrip().startswith("<svg"):
                    dest.parent.mkdir(parents=True, exist_ok=True)
                    dest.write_text(r.text)
            except Exception:  # noqa: BLE001
                pass
        if dest.exists():
            icons.append(c)

    def man(x):
        return round(x / 1e4, 1)
    tmax = float(tot.max())
    return {
        "flags": [], "icons": icons, "start": str(cur.index[0].date()), "end": str(end_date.date()),
        "dates": [str(x.date()) for x in cur.index],
        "values": {c: [round(float(v)) for v in val[c].values] for c in top},
        "total": [round(float(v)) for v in tot.values],
        "btcUsd": [round(float(v)) for v in cur["btc"].values],
        "players": players, "events": events, "invest": invest,
        "btc0": round(float(k0["btc"])), "krw0": round(float(k0["krw"]), 1), "krw1": round(float(cur["krw"].iloc[-1]), 1),
        "result": {"total": round(float(tot.iloc[-1])), "pct": round((float(tot.iloc[-1]) / (invest * len(top)) - 1) * 100, 1),
                   "survivors": survivors, "dead": dead, "max": round(tmax), "maxDate": str(tot.idxmax().date())},
        "hook": {"pre": "코인 TOP10에 100만원씩 넣었다면",
                 "big": f"생존 {len(survivors)}개",
                 "post": f"1,000만원 → {man(float(tot.iloc[-1])):,.0f}만원"},
        "note": "시총 TOP10: CoinMetrics 추정 시가총액(스테이블코인 제외) · 시세: currency-api 일별 · 원화 환산 · 수수료·세금 제외",
        "cta": CTA,
    }


# ================================================================ 인구 대비 특허 레이스
from urllib.parse import quote as _q  # noqa: E402

_PAT = "Patent and publication rates  - OWID based on World Bank & UN"
datasets.URLS["owid_patents.csv"] = GH + "owid/owid-datasets/master/datasets/" + _q(_PAT) + "/" + _q(_PAT + ".csv")
datasets.URLS.setdefault("countries_meta.json", GH + "mledoze/countries/master/countries.json")
# WIPO IP Facts and Figures 2024 (2023년 자료) — 거주자 특허 출원, GDP 1,000억 달러(PPP)당: 한국 7,309건(1위) · 일본 3,974건(3위)
WIPO_GDP_2023 = {"KOR": 7309, "JPN": 3974}


def _ko_names() -> dict:
    d = json.loads(datasets.fetch("countries_meta.json", 24 * 30).read_text(encoding="utf-8"))
    out = {}
    for c in d:
        nm = c.get("translations", {}).get("kor", {}).get("common") or c["name"]["common"]
        out[c["cca3"]] = (nm, c["cca2"].lower())
    fix = {"USA": "미국", "GBR": "영국", "KOR": "한국", "PRK": "북한", "CHN": "중국", "RUS": "러시아", "NLD": "네덜란드",
           "CHE": "스위스", "DEU": "독일", "NZL": "뉴질랜드"}
    for k, v in fix.items():
        if k in out:
            out[k] = (v, out[k][1])
    return out


def patent_race(top_n: int = 7, min_pop: float = 1e6) -> dict:
    """인구 100만 명당 거주자 특허 출원(세계은행·UN, OWID 계산) 1985~2015 순위 레이스."""
    import pandas as pd
    import pycountry
    d = pd.read_csv(datasets.fetch("owid_patents.csv", 24 * 30))
    col = "Patent application rates (OWID based on World Bank & UN)"
    d = d.dropna(subset=[col])
    fixiso = {"South Korea": "KOR", "North Korea": "PRK", "Russia": "RUS", "Iran": "IRN", "Vietnam": "VNM",
              "Czech Republic": "CZE", "Macedonia": "MKD", "Moldova": "MDA", "Bolivia": "BOL", "Venezuela": "VEN",
              "Tanzania": "TZA", "Syria": "SYR", "Laos": "LAO", "Taiwan": "TWN", "Hong Kong": "HKG", "Macao": "MAC"}

    def iso(n):
        if n in fixiso:
            return fixiso[n]
        try:
            return pycountry.countries.lookup(n).alpha_3
        except LookupError:
            return None
    d = d.assign(iso=d.Entity.map(iso)).dropna(subset=["iso"])
    pop = pd.read_csv(datasets.fetch("population.csv"))
    pop15 = pop[pop.Year == 2015].set_index("Country Code")["Value"]
    keep = [i for i in d.iso.unique() if pop15.get(i, 0) >= min_pop]
    d = d[d.iso.isin(keep)]
    years = list(range(int(d.Year.min()), int(d.Year.max()) + 1))
    pv = d.pivot_table(index="iso", columns="Year", values=col).reindex(columns=years)
    pv = pv.interpolate(axis=1, limit_area="inside")
    # 한 번이라도 상위 top_n 에 든 나라만 (+ 한국)
    show = set(["KOR"])
    for y in years:
        show |= set(pv[y].dropna().sort_values(ascending=False).head(top_n).index)
    pv = pv.loc[sorted(show)]
    names = _ko_names()
    ranks = {}
    for y in years:
        col_y = pd.concat([pv[y]], axis=1).dropna()
        allv = d[d.Year == y].set_index("iso")[col] if y in set(d.Year) else None
        full = pv[y].dropna() if allv is None else allv
        r = full.sort_values(ascending=False).rank(ascending=False, method="min")
        ranks[y] = int(r.get("KOR", 0)) or None
        del col_y
    kor, jpn = pv.loc["KOR"], pv.loc["JPN"]
    pass_year = next(y for y in years if kor[y] > jpn[y])
    first_top = {}
    for y in years:
        if ranks[y] and ranks[y] <= 2 and "two" not in first_top:
            first_top["two"] = y
        if ranks[y] and ranks[y] <= top_n and "top" not in first_top:
            first_top["top"] = y
    y0, y1 = years[0], years[-1]
    countries = []
    for i in pv.index:
        nm, fl = names.get(i, (i, i[:2].lower()))
        countries.append({"id": i, "name": nm, "flag": fl,
                          "values": [None if pd.isna(v) else round(float(v)) for v in pv.loc[i, years].values]})
    yt, y2 = first_top.get("top", y0), first_top.get("two", y0)
    events = [
        {"year": yt, "kind": "enter", "title": f"한국 TOP {top_n} 진입", "sub": f"{ranks[yt]}위 · {kor[yt]:,.0f}건", "mood": "happy"},
        {"year": y2, "kind": "two", "title": "한국 세계 2위!", "sub": f"{kor[y2]:,.0f}건 · 1위 일본 {jpn[y2]:,.0f}건", "mood": "shock"},
    ]
    # 2위 이후 ~ 추월 전: 가장 크게 뛴 해 / 가장 크게 꺾인 해 / 위기 전 수준 회복
    mid = [y for y in years if y2 < y < pass_year]
    yoy = {y: kor[y] / kor[y - 1] for y in mid}
    yb = max(yoy, key=yoy.get)
    events.append({"year": yb, "kind": "boom", "title": "1년 만에 2배!" if yoy[yb] >= 1.95 else f"1년 만에 +{(yoy[yb] - 1) * 100:.0f}%",
                   "sub": f"{kor[yb - 1]:,.0f}건 → {kor[yb]:,.0f}건 ({yb - 1}→{yb})", "mood": "shock", "stamp": "×2!" if yoy[yb] >= 1.95 else "UP!"})
    yc = min(yoy, key=yoy.get)
    if yoy[yc] < 0.9:
        imf = yc in (1997, 1998, 1999)
        events.append({"year": yc, "kind": "crash", "title": "IMF 외환위기 직격탄" if imf else "출원 급감",
                       "sub": f"{kor[yc - 1]:,.0f}건 → {kor[yc]:,.0f}건 ({(yoy[yc] - 1) * 100:.0f}%)", "mood": "sad",
                       "stamp": "IMF" if imf else "DOWN"})
        yr = next((y for y in years if y > yc and kor[y] > kor[yc - 1]), None)
        if yr and yr < pass_year:
            events.append({"year": yr, "kind": "rebound", "title": "V자 반등!", "sub": f"{kor[yr]:,.0f}건 · 위기 전보다 많아짐", "mood": "happy", "stamp": "V"})
    ych = next((y for y in years if y2 < y < pass_year and kor[y] >= 0.85 * jpn[y]), None)
    if ych:
        events.append({"year": ych, "kind": "chase", "title": "일본 턱밑 추격", "sub": f"격차 {jpn[ych] - kor[ych]:,.0f}건 · 일본의 {kor[ych] / jpn[ych] * 100:.0f}%",
                       "mood": "think", "stamp": f"{kor[ych] / jpn[ych] * 100:.0f}%"})
    events.append({"year": pass_year, "kind": "pass", "title": "일본 추월, 세계 1위!",
                   "sub": f"한국 {kor[pass_year]:,.0f}건 vs 일본 {jpn[pass_year]:,.0f}건", "mood": "happy"})
    if "CHN" in pv.index:
        ycn = next((y for y in years if not pd.isna(pv.loc["CHN", y]) and "CHN" in pv[y].dropna().sort_values(ascending=False).head(top_n).index), None)
        if ycn:
            rk_cn = int(pv[ycn].dropna().rank(ascending=False, method="min")["CHN"])
            events.append({"year": ycn, "kind": "rival", "flag": "cn", "title": f"중국 TOP {top_n} 진입", "sub": f"{rk_cn}위 · {pv.loc['CHN', ycn]:,.0f}건 · 무섭게 추격",
                           "mood": "think", "stamp": "NEW!"})
    events.sort(key=lambda e: e["year"])
    # 한국 'N건 돌파' 도장 (사건과 같은 해면 생략), 출발 직후 순위 상승(▲)
    miles = []
    for th in (1000, 2000, 3000):
        i = next((i for i in range(1, len(years)) if kor[years[i]] >= th > kor[years[i - 1]]), None)
        if i is not None and all(e["year"] != years[i] for e in events):
            k = (i - 1) + (th - kor[years[i - 1]]) / (kor[years[i]] - kor[years[i - 1]])
            miles.append({"k": round(k, 3), "label": f"{th:,}건 돌파!"})
    climbs = [{"year": y, "up": ranks[y - 1] - ranks[y], "rank": ranks[y]} for y in years[1:]
              if ranks[y] and ranks[y - 1] and ranks[y] < ranks[y - 1] and ranks[y] > top_n]
    # 화면 순위(해마다): 이웃한 두 나라의 앞뒤가 2년 연속 유지될 때만 자리 바꿈 (비슷한 나라끼리 깜빡임 방지)
    def has(c, y):
        return not pd.isna(pv.loc[c, y])
    ords = []
    for yi, y in enumerate(years):
        o = [c for c in (ords[-1] if ords else []) if has(c, y)]
        for c in sorted([c for c in pv.index if has(c, y) and c not in o], key=lambda c: -pv.loc[c, y]):
            o.insert(next((j for j, x in enumerate(o) if pv.loc[x, y] < pv.loc[c, y]), len(o)), c)
        fut = years[yi:yi + 2]
        for _ in range(len(o)):
            sw = False
            for j in range(len(o) - 1):
                a, b = o[j], o[j + 1]
                both = [q for q in fut if has(a, q) and has(b, q)]
                if both and all(pv.loc[b, q] > pv.loc[a, q] for q in both):
                    o[j], o[j + 1] = b, a
                    sw = True
            if not sw:
                break
        ords.append(o)
    ratio0 = kor[y0] / jpn[y0]
    growth = kor[y1] / kor[y0]
    return {
        "years": years, "countries": countries, "topN": top_n, "korRanks": [ranks[y] for y in years],
        "events": events, "passYear": pass_year, "miles": miles, "climbs": climbs, "ords": ords,
        "kor0": round(float(kor[y0])), "jpn0": round(float(jpn[y0])), "kor1": round(float(kor[y1])), "jpn1": round(float(jpn[y1])),
        "rank0": ranks[y0], "nCountries0": int((d.Year == y0).sum()), "growth": round(float(growth), 1),
        "ratio0": round(float(ratio0) * 100, 1), "wipo": WIPO_GDP_2023,
        "flags": sorted({c["flag"] for c in countries}),
        "hook": {"pre": "인구 100만 명당 특허 출원", "big": "세계 1위", "post": f"{y0}년엔 일본의 {ratio0 * 100:.0f}%"},
        "source": "자료: 세계은행·UN (OWID 계산)\n거주자 특허 출원 · 인구 100만 명 이상 국가\n2023년: WIPO IP Facts and Figures 2024",
    }


# ================================================================ 미국 집·주식·금·달러 배틀로얄
datasets.URLS["cs_national.csv"] = GH + "datasets/house-prices-us/main/data/national-month.csv"


def royale(start: str = "1990-01", invest: float = 1e8) -> dict:
    """1990년 1억원씩: 미국 집(케이스-실러)·주식(S&P500 지수, 배당 제외)·금·달러 현금 → 원화 환산 월별 가치."""
    import pandas as pd

    def ser(name, col):
        x = pd.read_csv(datasets.fetch(name, 24 * 7))
        x.index = pd.to_datetime(x["Date"]).dt.to_period("M")
        return x[col][~x.index.duplicated()]
    cs, sp, g, c = (ser("cs_national.csv", "National-US"), ser("spx_monthly.csv", "SP500"),
                    ser("gold_monthly.csv", "Price"), ser("cpi_us.csv", "Index"))
    c = c.reindex(pd.period_range(c.index[0], c.index[-1], freq="M")).interpolate()   # 2025.10 미발표 달 보간
    fx = datasets.usdkrw_daily()
    fxm = fx.resample("MS").mean()
    fxm.index = fxm.index.to_period("M")
    p0 = pd.Period(start, "M")
    end = min(cs.index[-1], sp.index[-1], g.index[-1], c.index[-1], fxm.index[-1])
    m = pd.period_range(p0, end, freq="M")
    usd0 = invest / fxm[p0]
    val = pd.DataFrame({"stock": usd0 * sp[m] / sp[p0] * fxm[m], "gold": usd0 * g[m] / g[p0] * fxm[m],
                        "house": usd0 * cs[m] / cs[p0] * fxm[m], "cash": usd0 * fxm[m]}, index=m)
    real = val.div(fxm[m], axis=0).div(c[m] / c[p0], axis=0) / usd0      # 미국 물가 반영 실질 배수(달러 기준)
    fin = val.iloc[-1]
    order = fin.sort_values(ascending=False).index.tolist()
    names = {"stock": "미국 주식", "gold": "금", "house": "미국 집", "cash": "달러 현금"}
    subs = {"stock": "S&P500", "gold": "금 현물", "house": "케이스-실러", "cash": "금고 보관"}
    icons = {"stock": "📈", "gold": "🥇", "house": "🏠", "cash": "💵"}
    cols = {"stock": "#39ff88", "gold": "#ffd400", "house": "#ff9a3d", "cash": "#2de2ff"}

    def ym(p):
        return f"{p.year}.{p.month:02d}"
    ids = ["stock", "gold", "house", "cash"]
    short = {"stock": "주식", "gold": "금", "house": "집", "cash": "달러"}
    n = len(m)
    # 화면 순위: 출발 직후 혼전(모두 1억 근처)은 처음 1년 넘게 유지된 순서로 고정,
    # 그 뒤로는 이웃한 두 선수의 앞뒤가 3달 넘게 유지될 때만 자리 바꿈 (한두 달짜리 깜빡 역전은 무시)
    raw = [sorted(ids, key=lambda k: (-val[k].iloc[i], ids.index(k))) for i in range(n)]
    i0 = next(i for i in range(n) if all(raw[j] == raw[i] for j in range(i, min(n, i + 12))))
    V = {k: val[k].values for k in ids}
    disp = [list(raw[i0])] * (i0 + 1)
    for i in range(i0 + 1, n):
        o = disp[-1][:]
        for _ in range(3):
            sw = False
            for j in range(3):
                a, b = o[j], o[j + 1]
                if all(V[b][q] > V[a][q] for q in range(i, min(n, i + 3))):
                    o[j], o[j + 1] = b, a
                    sw = True
            if not sw:
                break
        disp.append(o)
    # 사건 (데이터로 확인되는 것만)
    ev = []
    imf = val.loc["1997-11":"1998-02"]["cash"].idxmax()
    fx97 = fx["1997-11":"1998-02"]
    ev.append({"m": ym(imf), "kind": "boom", "icon": "💥", "title": "IMF 외환위기: 환율 폭등",
               "sub": f"1달러 최고 {fx97.max():,.0f}원 · 달러 자산 전부 급등", "mood": "shock", "who": "cash"})
    spm = sp[m]                                     # 사건 낙폭은 달러 기준(지수 그대로)
    dot_pk = spm["1999":"2001"].idxmax()
    dot_bt = spm[dot_pk:pd.Period("2003-12", "M")].idxmin()
    ev.append({"m": ym(dot_pk), "kind": "boom", "icon": "🚀", "title": "닷컴 버블 정점",
               "sub": f"S&P500 {p0.year}년의 {spm[dot_pk] / spm[p0]:.1f}배", "mood": "happy", "who": "stock"})
    ev.append({"m": ym(dot_bt), "kind": "crash", "icon": "📉", "title": "닷컴 버블 붕괴",
               "sub": f"S&P500 {(spm[dot_bt] / spm[dot_pk] - 1) * 100:.0f}% ({ym(dot_pk)}→{ym(dot_bt)})", "mood": "sad", "who": "stock"})
    gfc_pk = spm["2006":"2008"].idxmax()
    gfc_bt = spm[gfc_pk:pd.Period("2010-12", "M")].idxmin()
    gfc = (spm[gfc_bt] / spm[gfc_pk] - 1) * 100
    gfc_krw = (val["stock"][gfc_bt] / val["stock"][gfc_pk] - 1) * 100
    ev.append({"m": ym(gfc_bt), "kind": "crash", "icon": "🏦", "title": "금융위기: 주식 반토막" if gfc <= -50 else "금융위기 폭락",
               "sub": f"S&P500 {gfc:.0f}% · 원화로는 {gfc_krw:.0f}%", "mood": "shock", "who": "stock"})
    been = {disp[0][0]}
    for i in range(1, n):
        who, was = disp[i][0], disp[i - 1][0]
        if who == was:
            continue
        stay = all(d[0] == who for d in disp[i:])
        title = (f"{short[who]} 재역전" + (", 이후 쭉 1위" if stay else "")) if who in been else f"역전! {short[who]}이 1위"
        been.add(who)
        ev.append({"m": ym(m[i]), "kind": "flip", "icon": icons[who], "title": title, "who": who,
                   "sub": f"{short[who]} {val[who].iloc[i] / 1e8:.1f}억 vs {short[was]} {val[was].iloc[i] / 1e8:.1f}억",
                   "mood": "happy" if who == "stock" else "think"})
    cv = val.loc["2020-01":"2020-06"]["stock"].idxmin()
    ev.append({"m": ym(cv), "kind": "crash", "icon": "🦠", "title": "코로나 폭락", "sub": f"주식 {val['stock'][cv] / 1e8:.1f}억으로 주춤", "mood": "shock", "who": "stock"})
    gpk = g.loc["2025-01":str(end)].idxmax()
    ev.append({"m": ym(gpk), "kind": "boom", "icon": "🥇", "title": "금값 사상 최고", "sub": f"1온스 ${g[gpk]:,.0f}", "mood": "happy", "who": "gold"})
    ev.sort(key=lambda e: e["m"])
    months = [ym(p) for p in m]
    for e in ev:
        e["i"] = months.index(e["m"])
    # 'N억 돌파' 도장 (IMF·역전 순간과 겹치면 생략)
    busy = [(e["i"], 3) for e in ev if e["kind"] == "flip" or (e["kind"] == "boom" and e["m"] < "2000")]
    busy += [(e["i"], 2) for e in ev if e["kind"] == "crash"]
    miles = []
    for k in ids:
        for th in (2, 5, 10, 20, 40):
            i = next((i for i in range(n) if val[k].iloc[i] >= th * 1e8), None)
            if i is not None and i > 0 and all(abs(i - b) > w for b, w in busy):
                miles.append({"id": k, "i": i, "label": f"{th}억 돌파!"})
    miles.sort(key=lambda x: x["i"])
    big = f"{fin['stock'] / 1e8:.1f}억"
    return {
        "months": months, "invest": invest, "ids": ids, "ord": ["".join(k[0] for k in d) for d in disp], "miles": miles,
        "values": {k: [round(float(v)) for v in val[k].values] for k in val},
        "real": {k: round(float(real[k].iloc[-1]), 2) for k in real}, "cpiX": round(float(c[end] / c[p0]), 2),
        "final": {k: round(float(fin[k])) for k in fin.index}, "order": order,
        "names": names, "subs": subs, "icons": icons, "cols": cols, "events": ev,
        "fx0": round(float(fxm[p0])), "fx1": round(float(fxm[end])), "start": ym(p0), "end": ym(end),
        "hook": {"pre": f"{p0.year}년 1억, 미국 주식에 넣었다면", "big": big, "post": "집·금·달러 다 제쳤다"},
        "source": (f"자료: S&P500(배당 제외)·케이스-실러·금값\n원화 환산: 1달러 {fxm[p0]:,.0f}원 → {fxm[end]:,.0f}원\n"
                   "실질 = 미국 소비자물가 반영 · 세금 제외\n과거가 미래를 보장하지 않아요"),
        "flags": ["us", "kr"],
    }


PRESETS = {
    "c_hanil": ("[C안] 한일전 5라운드: 한국 vs 일본 (격투게임)", lambda: ("c_hanil", hanil(), "chip2")),
    "c_coins": ("[C안] 비트코인 신고가 날 코인 TOP10에 100만원씩 → 생존 게임", lambda: ("c_coins", coins(), "chip2")),
    "c_patent": ("[C안] 인구 대비 특허 출원 세계 1위 한국 (특허 레이스)", lambda: ("c_patent", patent_race(), "chip2")),
    "c_royale": ("[C안] 1990년 1억, 미국 집·주식·금·달러 배틀로얄", lambda: ("c_royale", royale(), "chip2")),
}
