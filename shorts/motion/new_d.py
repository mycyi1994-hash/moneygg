"""D안 웹툰 액션 시리즈 (도파민 연출): 한국 여권 파워 · IMF 금 모으기."""

from __future__ import annotations

import json
import math
import re

from . import datasets

GH = datasets.GH
datasets.URLS.update({
    "passport_matrix.csv": GH + "imorte/passport-index-data/main/passport-index-matrix-iso3.csv",
    "passport_readme.md": GH + "imorte/passport-index-data/main/README.md",
    "countries_meta.json": GH + "mledoze/countries/master/countries.json",
    "world_geo.json": GH + "johan/world.geo.json/master/countries.geo.json",
})
CTA = "구독하고 다음 편 보기 🔔"
OK = ("visa free", "visa on arrival", "eta")


def _cat(v) -> str:
    s = str(v).strip().lower()
    if s == "-1":
        return "self"
    if s.isdigit() or s == "visa free":
        return "visa free"
    return s


def _meta():
    """ISO3 → {name(한국어), flag(소문자 2자리), region, lat, lng}"""
    d = json.loads(datasets.fetch("countries_meta.json", 24 * 30).read_text(encoding="utf-8"))
    out = {}
    for c in d:
        name = c.get("translations", {}).get("kor", {}).get("common") or c["name"]["common"]
        out[c["cca3"]] = {"name": name, "flag": c["cca2"].lower(), "region": c["region"],
                          "lat": c["latlng"][0] if c.get("latlng") else 0, "lng": c["latlng"][1] if c.get("latlng") else 0}
    if "UNK" in out:            # 코소보: 데이터마다 코드가 다름 (UNK ↔ XKX)
        out["XKX"] = out["UNK"]
    # 짧고 익숙한 이름으로
    fix = {"USA": "미국", "GBR": "영국", "ARE": "UAE", "PRK": "북한", "KOR": "한국", "CHN": "중국", "RUS": "러시아",
           "COD": "콩고민주공화국", "COG": "콩고", "CAF": "중앙아프리카", "VNM": "베트남", "NLD": "네덜란드", "CHE": "스위스"}
    for k, v in fix.items():
        if k in out:
            out[k]["name"] = v
    return out


def _equal_earth(lng, lat):
    A1, A2, A3, A4 = 1.340264, -0.081106, 0.000893, 0.003796
    lam, phi = math.radians(lng), math.radians(lat)
    th = math.asin(math.sqrt(3) / 2 * math.sin(phi))
    d = 9 * A4 * th ** 8 + 7 * A3 * th ** 6 + 3 * A2 * th ** 2 + A1
    x = 2 * math.sqrt(3) * lam * math.cos(th) / (3 * d)
    y = A4 * th ** 9 + A3 * th ** 7 + A2 * th ** 3 + A1 * th
    return x, y


def _world_map(width=1000.0):
    """나라별 다각형 (Equal Earth 투영, 남극 제외) → {ISO3: [[x,y,x,y...], ...]}, 높이"""
    g = json.loads(datasets.fetch("world_geo.json", 24 * 30).read_text(encoding="utf-8"))
    X0, Y0 = _equal_earth(-180, 0)[0], _equal_earth(0, 84)[1]
    X1, Y1 = _equal_earth(180, 0)[0], _equal_earth(0, -58)[1]
    sx = width / (X1 - X0)
    shapes = {}
    for f in g["features"]:
        iso = f.get("id")
        if not iso or iso == "ATA":
            continue
        geom = f["geometry"]
        polys = geom["coordinates"] if geom["type"] == "MultiPolygon" else [geom["coordinates"]]
        rings = []
        for poly in polys:
            ring = poly[0]
            pts = []
            for lng, lat in ring:
                x, y = _equal_earth(lng, max(-58, min(84, lat)))
                pts += [round((x - X0) * sx, 1), round((Y0 - y) * sx, 1)]
            if len(pts) >= 6:
                rings.append(pts)
        shapes[iso] = rings
    height = (Y0 - Y1) * sx

    def proj(lng, lat):
        x, y = _equal_earth(lng, lat)
        return round((x - X0) * sx, 1), round((Y0 - y) * sx, 1)
    return shapes, round(height, 1), proj


def passport_power(hero: str = "KOR") -> dict:
    import pandas as pd
    m = pd.read_csv(datasets.fetch("passport_matrix.csv", 24 * 7)).set_index("Passport")
    cat = m.apply(lambda col: col.map(_cat))
    ok = cat.isin(OK)
    score = ok.sum(axis=1).sort_values(ascending=False)
    rank = score.rank(ascending=False, method="min").astype(int)
    meta = _meta()
    readme = datasets.fetch("passport_readme.md", 24 * 7).read_text(encoding="utf-8")
    mm = re.search(r"Last updated:\s*\*\*(\d+)\s+(\w+)\s+(\d{4})\*\*", readme)
    months = {m_: i for i, m_ in enumerate(["January", "February", "March", "April", "May", "June", "July", "August",
                                              "September", "October", "November", "December"], 1)}
    asof = f"{mm.group(3)}.{months[mm.group(2)]}" if mm else "2026"

    def nm(iso):
        return meta.get(iso, {}).get("name", iso)

    def fl(iso):
        return meta.get(iso, {}).get("flag", "")

    hrow, hcat = m.loc[hero], cat.loc[hero]
    kinds = hcat.value_counts().to_dict()
    total_ok = int(score[hero])

    # 지도: 나라별 상태 + 도장 순서 (대륙별, 서→동)
    shapes, mh, proj = _world_map()
    regions = ["Asia", "Europe", "Americas", "Oceania", "Africa"]
    reg_ko = {"Asia": "아시아", "Europe": "유럽", "Americas": "아메리카", "Oceania": "오세아니아", "Africa": "아프리카"}
    dests = [d for d in m.columns if d != hero]
    oks = [d for d in dests if hcat[d] in OK]
    oks.sort(key=lambda d: (regions.index(meta.get(d, {}).get("region", "Africa"))
                            if meta.get(d, {}).get("region") in regions else 9, meta.get(d, {}).get("lng", 0)))
    order = {d: i for i, d in enumerate(oks)}
    countries = []
    for d in dests + [hero]:
        info = meta.get(d, {})
        px, py = proj(info.get("lng", 0), info.get("lat", 0))
        st = "self" if d == hero else ("ok" if hcat[d] in OK else ("evisa" if hcat[d] == "e-visa" else "visa"))
        countries.append({"iso": d, "st": st, "o": order.get(d, -1), "x": px, "y": py,
                          "small": d not in shapes, "r": regions.index(info["region"]) if info.get("region") in regions else 4})
    region_counts = []
    for r in regions:
        n = sum(1 for d in oks if meta.get(d, {}).get("region") == r)
        last = max(order[d] for d in oks if meta.get(d, {}).get("region") == r)
        region_counts.append({"name": reg_ko[r], "n": n, "last": last})

    # 여권 첫 장 도장 (유명한 나라)
    def label(iso):
        v, c = str(hrow[iso]).strip().lower(), hcat[iso]
        if v.isdigit():
            return f"무비자 {v}일"
        return {"visa free": "무비자", "visa on arrival": "도착비자", "eta": "전자여행허가"}.get(c, c)
    firsts = [{"iso": i, "name": nm(i), "flag": fl(i), "label": label(i)}
              for i in ("JPN", "USA", "FRA", "GBR", "CHN", "VNM") if hcat.get(i) in OK]

    # 순위표
    top = []
    for iso in score.index:
        if len(top) >= 6 and rank[iso] > rank[score.index[5]]:
            break
        top.append({"iso": iso, "name": nm(iso), "flag": fl(iso), "score": int(score[iso]), "rank": int(rank[iso])})
    sixth = [t for t in top if t["rank"] == top[-1]["rank"]]
    if len(sixth) > 1:      # 공동 순위가 많으면 한 줄로 묶음
        top = [t for t in top if t["rank"] < sixth[0]["rank"]]
        tie_n = int((score == sixth[0]["score"]).sum())
        top.append({"iso": "TIE", "name": f"{tie_n}개국 공동", "flag": "", "score": sixth[0]["score"], "rank": sixth[0]["rank"],
                    "flags": [fl(i) for i in score[score == sixth[0]["score"]].index[:5]]})

    def vs(iso):
        return {"iso": iso, "name": nm(iso), "flag": fl(iso), "score": int(score[iso]), "rank": int(rank[iso])}
    usa_only = [d for d in dests if hcat[d] in OK and cat.loc["USA"][d] not in OK and d != "USA"]
    usa_only.sort(key=lambda d: ["CHN", "VNM", "BRA", "RUS", "IND"].index(d) if d in ["CHN", "VNM", "BRA", "RUS", "IND"] else 9)
    jpn_diff = [d for d in dests if hcat[d] in OK and cat.loc["JPN"][d] not in OK and d != "JPN"]
    need = [d for d in dests if hcat[d] not in OK]

    usa = vs("USA")
    hook_post = f"미국 여권보다 {total_ok - usa['score']}개 더!"
    flags = sorted({fl(c["iso"]) for c in countries if fl(c["iso"])} | {fl(hero)})
    return {
        "hero": vs(hero), "total": total_ok, "asof": asof,
        "kinds": {"free": int(kinds.get("visa free", 0)), "voa": int(kinds.get("visa on arrival", 0)),
                  "eta": int(kinds.get("eta", 0)), "evisa": int(kinds.get("e-visa", 0)), "visa": int(kinds.get("visa required", 0))},
        "nCountries": len(score), "shapes": shapes, "mapH": mh, "countries": countries, "regions": region_counts,
        "firsts": firsts, "top": top,
        "vs": [usa, vs("CHN"), vs("PRK"), vs("JPN")],
        "usaOnly": [{"iso": d, "name": nm(d), "flag": fl(d)} for d in usa_only[:6]],
        "jpnDiff": [{"iso": d, "name": nm(d), "flag": fl(d)} for d in jpn_diff],
        "need": [{"iso": d, "name": nm(d), "flag": fl(d), "e": hcat[d] == "e-visa"} for d in need],
        "hook": {"pre": "비자 없이 갈 수 있는 나라", "big": f"{total_ok}개국", "post": hook_post},
        "isoFlag": {c["iso"]: fl(c["iso"]) for c in countries if fl(c["iso"])},
        "flags": flags, "cta": CTA,
        "source": f"Passport Index ({asof} 기준) · 무비자·도착비자·전자여행허가(ETA) 포함",
    }


def _currency_latest() -> dict:
    """npm @fawazahmed0/currency-api 최신판 (usd 기준 환율·금값). 하루 캐시."""
    import io
    import tarfile

    import requests
    path = datasets.RAW / "currency_latest.json"
    import datetime as dt
    if path.exists() and (dt.datetime.now().timestamp() - path.stat().st_mtime) < 12 * 3600:
        return json.loads(path.read_text())
    meta = requests.get("https://registry.npmjs.org/@fawazahmed0/currency-api", timeout=30).json()
    ver = meta["dist-tags"]["latest"]
    r = requests.get(f"https://registry.npmjs.org/@fawazahmed0/currency-api/-/currency-api-{ver}.tgz", timeout=120)
    with tarfile.open(fileobj=io.BytesIO(r.content)) as tf:
        d = json.load(tf.extractfile("package/v1/currencies/usd.min.json"))
    datasets.RAW.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps({"date": d["date"], "usd": d["usd"]}))
    return {"date": d["date"], "usd": d["usd"]}


def gold_drive(tons: float = 227, people_man: int = 350) -> dict:
    """IMF 금 모으기(1998) 로 모은 금 227톤의 가치: 그때 vs 지금."""
    import pandas as pd
    oz = tons * 1000 * 32.1507466
    fx = datasets.usdkrw_daily()
    g = pd.read_csv(datasets.fetch("gold_monthly.csv"))
    g["Date"] = pd.to_datetime(g["Date"])
    g = g.set_index("Date")["Price"]
    cur = _currency_latest()
    gold_now, fx_now, now_date = 1 / cur["usd"]["xau"], float(fx.iloc[-1]), cur["date"]
    # 1997 환율 폭등
    f97 = fx["1997-06":"1998-03"]
    wk = f97.resample("W").mean().dropna()
    peak_d, peak_v = f97.idxmax(), float(f97.max())
    fx_before = float(fx["1997-01"].mean())
    # 금 모으기 당시 (1998.1~4)
    g98 = float(g["1998-01":"1998-04"].mean())
    fx98 = float(fx["1998-01":"1998-04"].mean())
    then_usd, then_krw = oz * g98, oz * g98 * fx98
    now_usd, now_krw = oz * gold_now, oz * gold_now * fx_now
    # 월별 가치 (원화)
    fxm = fx.resample("MS").mean()
    gm = g["1998-01":]
    rows = []
    for d, price in gm.items():
        if d in fxm.index and pd.notna(fxm[d]):
            rows.append((d, float(price), float(fxm[d])))
    rows.append((pd.Timestamp(now_date), gold_now, fx_now))
    months = [f"{d.year}.{d.month:02d}" for d, _, _ in rows]
    vals = [oz * p * f for _, p, f in rows]
    golds = [p for _, p, _ in rows]
    # 이정표: 10조·20조·30조·40조·50조 처음 넘은 달
    marks = []
    for th in (10e12, 20e12, 30e12, 40e12, 50e12):
        k = next((i for i, v in enumerate(vals) if v >= th), None)
        if k is not None:
            marks.append({"k": k, "label": f"{int(th / 1e12)}조 돌파", "when": months[k]})
    ath = int(max(range(len(golds)), key=lambda i: golds[i]))
    ctx_ev = []
    for ym, lab in (("2001.08", "IMF 빚 다 갚음"), ("2008.09", "글로벌 금융위기"), ("2020.03", "코로나 쇼크")):
        if ym in months:
            ctx_ev.append({"k": months.index(ym), "label": lab, "when": ym})
    pop = pd.read_csv(datasets.fetch("population.csv"))
    kp = pop[pop["Country Code"] == "KOR"].sort_values("Year").iloc[-1]
    per = now_krw / float(kp["Value"])
    ratio = now_krw / then_krw

    def jo(x):
        return f"{x / 1e12:.1f}조원"
    return {
        "tons": tons, "bars": int(tons * 1000), "people": people_man,
        "fxBefore": round(fx_before), "fxPeak": round(peak_v), "fxPeakDate": f"{peak_d.year}.{peak_d.month}.{peak_d.day}",
        "fx97": [round(float(v)) for v in wk.values], "fx97Dates": [f"{d.year}.{d.month}" for d in wk.index],
        "gold98": round(g98, 1), "fx98": round(fx98), "thenUsd": then_usd, "thenKrw": then_krw,
        "goldNow": round(gold_now), "fxNow": round(fx_now, 1), "nowDate": now_date, "nowKrw": now_krw, "nowUsd": now_usd,
        "ratio": ratio, "ratioUsd": now_usd / then_usd, "perCapita": per, "popYear": int(kp["Year"]),
        "months": months, "vals": [round(v / 1e8) for v in vals], "golds": [round(x) for x in golds],
        "marks": marks, "ath": {"k": ath, "gold": round(golds[ath]), "when": months[ath], "val": round(vals[ath] / 1e8)},
        "events": ctx_ev,
        "hook": {"pre": f"IMF 때 국민이 모은 금 {tons:g}톤", "big": jo(now_krw), "post": f"그때 판 값의 {ratio:.0f}배"},
        "cta": CTA,
        "source": (f"금 모으기 약 {people_man}만 명·{tons:g}톤: 언론 보도(뉴시스 등) · IMF 상환: 국가기록원 · "
                   f"금값: 월평균 + {now_date} 시세(${gold_now:,.0f}) · 환율: FRED·currency-api"),
        "flags": ["kr", "us"],
    }


def d_gold():
    return "d_gold", gold_drive(), "hype"


# ---------------------------------------------------------------- 가발 → 반도체 (수출 70년)
EXPORT = {   # 출처: 산업통상(자원)부 수출입동향, 국가기록원, 뉴시스·MTN·머니투데이·헤럴드경제 보도
    "y1954": 0.24e8, "y1964": 1.1905e8, "wig1964": 1.4e4, "wig1965": 1.55e6, "wigShare": 10,
    "y1977": 100e8, "y1995": 1000e8, "y2024": 6838e8, "semi2024": 1419e8, "y2025": 7093e8,
    "m2606": 1022.5e8, "semi2606": 448.2e8, "m2609": 1209.4e8, "semi2609": 603e8, "semiShare2609": 49.9,
    "ytd2609": 8145e8, "ytdGrowth": 56.8,
}


def export_story() -> dict:
    e = dict(EXPORT)
    eok = lambda x: f"{x / 1e8:,.0f}억"  # noqa: E731
    ratio = e["semi2609"] / e["y1964"]
    steps = [
        {"year": "1964", "v": 1e8, "label": "1억 달러 돌파", "sub": "11월 30일 '수출의 날'"},
        {"year": "1977", "v": e["y1977"], "label": "100억 달러", "sub": "목표보다 4년 빨리"},
        {"year": "1995", "v": e["y1995"], "label": "1,000억 달러", "sub": "10월 돌파"},
        {"year": "2024", "v": e["y2024"], "label": f"{eok(e['y2024'])} 달러", "sub": f"반도체 {eok(e['semi2024'])} 달러"},
        {"year": "2025", "v": e["y2025"], "label": f"{eok(e['y2025'])} 달러", "sub": "역대 최대"},
        {"year": "2026", "v": e["ytd2609"], "label": f"{eok(e['ytd2609'])} 달러", "sub": "1~9월 누적"},
    ]
    return {
        **e, "ratio": ratio, "wigX": e["wig1965"] / e["wig1964"], "toTrillion": 1e12 - e["ytd2609"],
        "steps": steps,
        "hook": {"pre": "반도체 한 달 수출", "big": f"{eok(e['semi2609'])} 달러", "post": f"가발 팔던 1964년의 {ratio:.0f}배"},
        "recap": ["가발 팔던 나라 → 반도체 강국", f"1964년 1억 달러 → 올해 1~9월 {eok(e['ytd2609'])} 달러",
                  f"9월 반도체만 {eok(e['semi2609'])} 달러 (수출의 {e['semiShare2609']:.0f}%)"],
        "question": "올해 수출 1조 달러,\n넘을까?", "a": "넘는다", "b": "못 넘는다",
        "source": "자료: 산업통상부 수출입동향 · 국가기록원\n뉴시스 · MTN · 머니투데이 · 헤럴드경제",
        "flags": ["kr", "us", "cn", "jp", "tw"],
    }


def d_export():
    return "d_export", export_story(), "hype"


# ---------------------------------------------------------------- 엔비디아 vs 나라 GDP
MCAP = {   # 시가총액: 2026.10.13~15 집계(companiesmarketcap·finhacker·macrotrends 등, 약), 조 달러
    "nvda": 5.3, "aapl": 5.0, "googl": 4.2, "msft": 3.8, "samsung": 1.1,
}
GDP26 = [  # IMF 세계경제전망 2026 명목 GDP 전망(4월), 조 달러 — 한국은 10월 전망 '첫 2조 달러 돌파'
    ("FRA", "프랑스", "fr", 3.60), ("IND", "인도", "in", 4.15), ("GBR", "영국", "gb", 4.26),
    ("JPN", "일본", "jp", 4.38), ("DEU", "독일", "de", 5.45),
]


def mcap_battle() -> dict:
    m = dict(MCAP)
    rounds = [{"iso": i, "name": n, "flag": f, "gdp": g, "win": m["nvda"] > g} for i, n, f, g in GDP26]
    big4 = round(m["nvda"] + m["aapl"] + m["googl"] + m["msft"], 1)
    return {
        **m, "rounds": rounds, "big4": big4, "chn": 20.85, "usa": 32.38, "kor": 2.0,
        "big4Chn": big4 / 20.85, "big4Usa": big4 / 32.38,
        "hook": {"pre": "엔비디아 회사 하나 =", "big": f"{m['nvda']:.1f}조 달러", "post": "일본 경제보다 크다"},
        "recap": ["엔비디아 하나 > 일본 경제", f"빅테크 4개 합치면 {big4:.1f}조 달러 (중국의 {big4 / 20.85 * 100:.0f}%)",
                  "삼성전자·SK하이닉스, 한국 첫 '1조 달러 클럽'"],
        "question": "내년 시가총액 1위는?", "a": "엔비디아", "b": "애플",
        "source": "시가총액: 2026.10.13~15 집계(약) · GDP: IMF 2026 전망\n시총은 회사 몸값, GDP는 나라의 1년 생산 (단순 비교)",
        "flags": ["fr", "in", "gb", "jp", "de", "cn", "us", "kr"],
    }


def d_mcap():
    return "d_mcap", mcap_battle(), "hype"


def d_passport():
    return "d_passport", passport_power(), "hype"


PRESETS: dict = {
    "d_passport": ("[D안] 비자 없이 163개국, 한국 여권 세계 2위", d_passport),
    "d_gold": ("[D안] IMF 금 모으기 227톤, 지금 시세로는?", d_gold),
    "d_export": ("[D안] 가발 팔던 나라가 반도체로 한 달 603억 달러", d_export),
    "d_mcap": ("[D안] 엔비디아 회사 하나가 일본 경제보다 크다 (시총 vs GDP)", d_mcap),
}
