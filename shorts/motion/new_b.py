"""B안 핀테크 앱 시리즈 (도파민 연출): 대출 이자의 공포 · 반토막의 함정.

모든 숫자는 여기서 계산해 장면(JS)으로 넘긴다 (손으로 쓴 숫자 금지).
"""

from __future__ import annotations

from . import datasets

CTA = "구독하고 다음 편 보기 🔔"

datasets.URLS.setdefault("btc_cm.csv", datasets.GH + "coinmetrics/data/master/csv/btc.csv")


# ---------------------------------------------------------------- 표기 도우미
def won(x: float) -> str:
    """원화: 3억 5,935만원 / 2,387,076원 / 72만원."""
    x = float(x)
    if x >= 1e8:
        eok, man = int(x // 1e8), round((x % 1e8) / 1e4)
        if man >= 10000:
            eok, man = eok + 1, 0
        return f"{eok:,}억 {man:,}만원" if man else f"{eok:,}억원"
    if x >= 1e4:
        return f"{round(x / 1e4):,}만원"
    return f"{round(x):,}원"


def eok1(x: float) -> str:
    """3.59억 → '3.6억'  (소수 첫째 자리)."""
    v = round(x / 1e8, 1)
    return f"{v:g}억"


def eok2(x: float) -> str:
    v = round(x / 1e8, 2)
    return f"{v:g}억"


def ym(months: int) -> str:
    y, m = divmod(int(months), 12)
    return f"{y}년 {m}개월" if m else f"{y}년"


# ---------------------------------------------------------------- 대출 이자
def _pmt(P, rate, years):
    r, n = rate / 12, years * 12
    return P * r / (1 - (1 + r) ** -n)


def _schedule(P, rate, years, extra=0.0, equal_principal=False):
    """월별 (회차, 이자, 원금상환, 잔액)."""
    r, n = rate / 12, years * 12
    m = _pmt(P, rate, years)
    bal, rows, k = float(P), [], 0
    while bal > 0.5 and k < n:
        k += 1
        it = bal * r
        pr = P / n if equal_principal else m - it + extra
        pr = min(pr, bal)
        bal -= pr
        rows.append((k, it, pr, bal))
    return rows


def loan_data(P: int = 500_000_000, rate: float = 0.04, years: int = 30, extra: int = 500_000) -> dict:
    rows = _schedule(P, rate, years)
    pay = _pmt(P, rate, years)
    total_int = sum(r[1] for r in rows)
    first_it, first_pr = rows[0][1], rows[0][2]
    k10 = 120
    int10 = sum(r[1] for r in rows[:k10])
    prin10 = P - rows[k10 - 1][3]
    cross = next(r[0] for r in rows if r[2] > r[1])
    # 연도별 (이자, 원금) 합계 — 그래프용
    yearly = []
    for y in range(years):
        part = rows[y * 12:(y + 1) * 12]
        yearly.append([round(sum(r[1] for r in part)), round(sum(r[2] for r in part))])
    # 금리별 비교
    rates = []
    for rp in (3, 4, 5, 6):
        rr = _schedule(P, rp / 100, years)
        ti = sum(r[1] for r in rr)
        rates.append({"rate": rp, "interest": round(ti), "pay": round(_pmt(P, rp / 100, years)), "label": won(ti), "short": eok2(ti)})
    diffs = [rates[i + 1]["interest"] - rates[i]["interest"] for i in range(len(rates) - 1)]
    for i, dlt in enumerate(diffs):
        rates[i + 1]["diff"] = "+" + eok2(dlt)
    over = next((x for x in rates if x["interest"] > P), None)
    # 줄이는 법
    ep = _schedule(P, rate, years, equal_principal=True)
    ep_int = sum(r[1] for r in ep)
    y15 = _schedule(P, rate, 15)
    y15_int = sum(r[1] for r in y15)
    ex = _schedule(P, rate, years, extra=extra)
    ex_int = sum(r[1] for r in ex)
    short_m = years * 12 - len(ex)
    tips = [
        {"icon": "📉", "title": "원금균등 상환으로", "interest": round(ep_int), "save": round(total_int - ep_int),
         "note": f"대신 첫 달엔 {won(ep[0][1] + ep[0][2])} 내야 해요"},
        {"icon": "⏱️", "title": "기간을 15년으로", "interest": round(y15_int), "save": round(total_int - y15_int),
         "note": f"매달 {won(_pmt(P, rate, 15))} 감당할 수 있다면"},
        {"icon": "💪", "title": f"매달 {extra // 10000}만원 더 갚으면", "interest": round(ex_int), "save": round(total_int - ex_int),
         "note": f"{ym(short_m)} 일찍 끝 ({ym(len(ex))} 만에 완납)"},
    ]
    one_pp = round(sum(diffs[:2]) / 2 / 1e8)      # 금리 1%p ≈ N억 (3→4, 4→5 평균)
    d = {
        "P": P, "rate": rate * 100, "years": years, "pay": round(pay), "totalInterest": round(total_int),
        "totalPaid": round(pay * years * 12),
        "first": {"interest": round(first_it), "principal": round(first_pr), "share": round(first_it / pay * 100, 1)},
        "months": [{"interest": round(r[1]), "principal": round(r[2])} for r in rows[:3]],
        "ten": {"paid": round(pay * k10), "interest": round(int10), "principal": round(prin10),
                "balance": round(P - prin10), "share": round(prin10 / P * 100, 1)},
        "cross": {"month": cross, "label": ym(cross)},
        "yearly": yearly, "rates": rates, "over": over and over["rate"], "tips": tips,
        "hook": {"pre": f"{eok1(P)} 빌려 {years}년 갚으면".replace(".0억", "억"), "big": f"이자만 {eok1(total_int)}",
                 "post": f"금리 1%p 차이가 약 {one_pp}억"},
        "onePP": one_pp,
        "labels": {"P": won(P), "pay": won(pay) if pay < 1e4 else f"{round(pay):,}원", "totalInterest": won(total_int),
                   "totalPaid": won(pay * years * 12), "firstInt": f"{round(first_it):,}원",
                   "firstPr": f"{round(first_pr):,}원", "tenPaid": won(pay * k10), "tenInt": won(int10),
                   "tenPr": won(prin10), "tenBal": won(P - prin10)},
        "cta": CTA,
        "note": "※ 고정금리·원리금균등 가정 · 중도상환수수료·금리 변동·세금 미반영 · 실제 조건은 은행마다 달라요",
    }
    return d


# ---------------------------------------------------------------- 반토막의 함정
def _need(loss_pct: float) -> float:
    """손실률(%) → 본전까지 필요한 상승률(%)."""
    return (1 / (1 - loss_pct / 100) - 1) * 100


def _case(df, col, tcol, p0, p1, name, sub, icon, before_m=12, after_m=8, step=1):
    """기간 [p0,p1] 의 고점 → 이후 저점 → 고점 회복. 그래프용 시계열(고점·바닥·회복 지점 포함)."""
    import pandas as pd
    seg = df[(df[tcol] >= p0) & (df[tcol] <= p1)]
    pk = seg.loc[seg[col].idxmax()]
    after = df[df[tcol] > pk[tcol]]
    rec = after[after[col] >= pk[col]]
    rd = rec[tcol].iloc[0]
    before_rec = after[after[tcol] < rd]
    tr = before_rec.loc[before_rec[col].idxmin()]
    dd = tr[col] / pk[col] - 1
    lo = pk[tcol] - pd.DateOffset(months=before_m)
    hi = rd + pd.DateOffset(months=after_m)
    win = df[(df[tcol] >= lo) & (df[tcol] <= hi)]
    keep = set(win.index[::step]) | {pk.name, tr.name, rec.index[0], win.index[0], win.index[-1]}
    ser = win.loc[sorted(keep)]
    dec = [round(ts.year + (ts.dayofyear - 1) / 365.25, 4) for ts in ser[tcol]]
    pos = {ix: i for i, ix in enumerate(ser.index)}
    years = (rd - pk[tcol]).days / 365.25
    return {
        "name": name, "sub": sub, "icon": icon,
        "peak": {"date": f"{pk[tcol]:%Y.%m}", "v": float(pk[col]), "i": pos[pk.name]},
        "trough": {"date": f"{tr[tcol]:%Y.%m}", "v": float(tr[col]), "i": pos[tr.name]},
        "rec": {"date": f"{rd:%Y.%m}", "v": float(rec[col].iloc[0]), "i": pos[rec.index[0]]},
        "dd": round(dd * 100, 1), "need": round(_need(-dd * 100)), "years": round(years, 1),
        "series": [round(float(v), 2) for v in ser[col]], "t": dec,
        "y0": int(f"{ser[tcol].iloc[0]:%Y}"), "y1": int(f"{ser[tcol].iloc[-1]:%Y}"),
    }


def half_data() -> dict:
    import pandas as pd
    s = pd.read_csv(datasets.fetch("spx_monthly.csv"), parse_dates=["Date"])[["Date", "SP500"]]
    b = pd.read_csv(datasets.fetch("btc_cm.csv", max_age_hours=24 * 30), usecols=["time", "PriceUSD"], parse_dates=["time"]).dropna()
    cases = [
        _case(s, "SP500", "Date", "2007-01-01", "2008-01-01", "2008 금융위기", "미국 S&P500", "🏦"),
        _case(s, "SP500", "Date", "2000-01-01", "2001-01-01", "2000 닷컴 버블", "미국 S&P500", "💻"),
        _case(b, "PriceUSD", "time", "2021-10-01", "2021-12-31", "2022 코인 겨울", "비트코인", "🪙", before_m=8, after_m=4, step=3),
        _case(s, "SP500", "Date", "1929-01-01", "1930-01-01", "1929 대공황", "미국 S&P500", "🏚️", before_m=12, after_m=6),
    ]
    steps = [{"loss": x, "need": round(_need(x), 1)} for x in (10, 20, 30, 50, 70, 90)]
    for st in steps:
        n = st["need"]
        st["needLabel"] = f"+{n:g}%" if n < 100 else f"+{round(n):,}%"
    curve = [[x, round(_need(x), 1)] for x in range(0, 91)]
    return {
        "hook": {"pre": "주식이 반토막 나면", "big": f"+{round(_need(50))}%", "post": "올라야 겨우 본전"},
        "steps": steps, "cases": cases, "curve": curve, "cta": CTA,
        "src": "자료: S&P500 월평균 지수(Shiller, 배당 제외) · 비트코인 일별 종가(CoinMetrics)",
        "note": "※ 과거 결과가 미래를 보장하지 않아요 · 투자 권유 아님",
    }


# ---------------------------------------------------------------- 엔화 바닥 (100엔당 원화)
def _cur_day(day):
    """그날 currency-api 스냅샷(usd 기준) — npm 패키지 판(날짜=버전). 캐시: output/data/raw/curapi_b/<날짜>.json"""
    import io
    import json
    import tarfile

    import requests
    path = datasets.RAW / "curapi_b" / f"{day}.json"
    if path.exists():
        return json.loads(path.read_text())
    ver = f"{day.year}.{day.month}.{day.day}"
    try:
        r = requests.get(f"https://registry.npmjs.org/@fawazahmed0/currency-api/-/currency-api-{ver}.tgz", timeout=90)
        if not r.ok:
            return None
        with tarfile.open(fileobj=io.BytesIO(r.content)) as tf:
            d = json.load(tf.extractfile("package/v1/currencies/usd.min.json"))
    except Exception:  # noqa: BLE001
        return None
    path.parent.mkdir(parents=True, exist_ok=True)
    out = {"date": d.get("date", str(day)), "krw": d["usd"]["krw"], "jpy": d["usd"]["jpy"]}
    path.write_text(json.dumps(out))
    return out


def yen_series():
    """100엔당 원화 (일별). FRED(미 연준) 원·달러, 엔·달러 교차환율 + 최근 며칠은 currency-api."""
    import datetime as dt

    import pandas as pd
    fx = pd.read_csv(datasets.fetch("fx_daily.csv"))

    def ser(c):
        x = fx[fx["Country"] == c]
        return pd.Series(x["Exchange rate"].values, index=pd.to_datetime(x["Date"])).dropna()
    c = (ser("South Korea") / ser("Japan") * 100).dropna().sort_index()
    day = c.index[-1].date() + dt.timedelta(days=1)
    today = dt.date.today()
    add = {}
    while day <= today:
        snap = _cur_day(day)
        if snap:
            add[pd.Timestamp(snap["date"])] = snap["krw"] / snap["jpy"] * 100
        day += dt.timedelta(days=1)
    if add:
        c = pd.concat([c, pd.Series(add)])
        c = c[~c.index.duplicated(keep="last")].sort_index()
    return c


def yen_data(budget: int = 1_000_000) -> dict:
    import pandas as pd
    c = yen_series()
    now_d, now = c.index[-1], float(c.iloc[-1])
    c00 = c["2000":]
    pk_d, pk = c00.idxmax(), float(c00.max())
    prev = c[c.index < pd.Timestamp(now_d.year, 1, 1)]
    lower = prev[prev <= now]
    low_d = lower.index[-1]
    years = int(((now_d - low_d).days + 60) // 365.25)           # 'N년 만' (CLAUDE 규칙과 같은 반올림)
    # 차트: 2000~ 주간 평균
    wk = c["2000":].resample("W").mean().dropna()
    pts = [[round(d.year + (d.dayofyear - 1) / 365.25, 3), round(float(v), 1)] for d, v in wk.items()]
    pts.append([round(now_d.year + (now_d.dayofyear - 1) / 365.25, 3), round(now, 1)])

    def at(day):
        s = c[:day]
        return s.index[-1], float(s.iloc[-1])
    # 사건 (확인된 사실 + 데이터 값)
    ev = []
    for when, title, sub in (("2008-09-15", "글로벌 금융위기", "원화 급락 · 엔화 급등"),
                             ("2013-04-04", "아베노믹스 돈풀기", "일본은행 대규모 양적완화"),
                             ("2024-07-10", "달러당 160엔대", "엔화 약세 가속")):
        d0, v0 = at(when)
        ev.append({"t": pts and round(d0.year + (d0.dayofyear - 1) / 365.25, 3), "date": f"{d0:%Y.%m}", "v": round(v0), "title": title, "sub": sub})
    # 100만원 환전
    yen_pk, yen_now = budget / pk * 100, budget / now * 100
    # 일본 물가 예시 (엔 금액은 예시)
    items = [{"icon": "🍜", "name": "라멘 한 그릇", "yen": 1000}, {"icon": "🏨", "name": "도쿄 숙소 1박", "yen": 15000},
             {"icon": "🍣", "name": "초밥 세트", "yen": 3000}]
    for it in items:
        it["then"] = round(it["yen"] * pk / 100)
        it["now"] = round(it["yen"] * now / 100)
    # 엔테크 성적표: 그때 1,000만원어치 샀다면 지금
    buys = []
    for label, day in (("2009년 2월 (엔화 최고점)", pk_d.strftime("%Y-%m-%d")), ("2020년 3월 (코로나)", "2020-03-19"),
                       ("2023년 1월", "2023-01-06"), ("1년 전", (now_d - pd.Timedelta(days=365)).strftime("%Y-%m-%d"))):
        d0, v0 = at(day)
        val = 10_000_000 * now / v0
        buys.append({"label": label, "date": f"{d0:%Y.%m.%d}", "rate": round(v0), "value": round(val), "pct": round((now / v0 - 1) * 100, 1)})
    drop = (now / pk - 1) * 100
    return {
        "now": round(now, 1), "nowDate": f"{now_d:%Y.%m.%d}", "peak": round(pk, 1), "peakDate": f"{pk_d:%Y.%m.%d}",
        "lowYears": years, "lowDate": f"{low_d:%Y.%m}", "lowV": round(float(lower.iloc[-1]), 1),
        "drop": round(drop, 1), "pts": pts, "events": ev,
        "budget": budget, "yenPeak": round(yen_pk), "yenNow": round(yen_now), "yenRatio": round(yen_now / yen_pk, 2),
        "items": items, "buys": buys,
        "hook": {"pre": "100엔 환전하면", "big": f"{round(now):,}원", "post": f"{years}년 만의 최저"},
        "src": "자료: 미국 연준(FRED) 원·달러·엔·달러 환율\n최근 값: currency-api · 환전 수수료 제외",
        "flags": ["jp", "kr"],
    }


# ---------------------------------------------------------------- 카드 리볼빙의 함정
def revol_data(spend: int = 1_000_000, ratio: float = 0.10, rate: float = 0.17, days: int = 30, months: int = 12,
               min_pay: int = 50_000) -> dict:
    """결제성 리볼빙: 결제액 = (이월잔액 + 새 사용액) × 약정결제비율 + 수수료(이월잔액 × 연율 × 일수/365).
    (신한카드 공시 예시와 같은 구조, 월 30일 가정)
    원금 최소 결제액 min_pay: 비율 적용 금액이 5만원 미만이면 5만원, 잔액이 그보다 적으면 전액 (신한카드 약관·씨티카드 안내)"""
    fee = lambda bal: bal * rate * days / 365   # noqa: E731
    # A. 매달 spend 쓰고 약정비율만 결제 (눈덩이)
    carry, rows, tot_fee = 0.0, [], 0.0
    for m in range(1, months + 1):
        f = fee(carry)
        billed = carry + spend
        pay = billed * ratio + f
        carry = billed * (1 - ratio)
        tot_fee += f
        rows.append({"m": m, "carry": round(carry), "fee": round(f), "pay": round(pay)})
    steady = spend * (1 - ratio) / ratio                         # 계속하면 수렴하는 이월잔액
    steady_fee = fee(steady)
    # B. 한 번 spend 만큼 리볼빙하고 새로 안 쓰면: 매달 원금의 ratio 씩, 단 최소 min_pay (잔액이 더 적으면 전액)
    bal, m, fee_b, path, pays, min_from = float(spend), 0, 0.0, [], [], 0
    while bal > 0.5:
        m += 1
        f = fee(bal) if m > 1 else 0.0           # 첫 달은 이월 전이라 수수료 없음
        if bal * ratio < min_pay and not min_from:
            min_from = m                          # 이 달부터 최소 결제액(5만원)으로 갚음
        p = min(bal, max(bal * ratio, min_pay))
        fee_b += f
        bal -= p
        path.append(round(bal))
        pays.append(round(p + f))
    return {
        "spend": spend, "ratio": round(ratio * 100), "rate": round(rate * 100, 1), "rows": rows,
        "carry12": rows[-1]["carry"], "fee12": round(tot_fee), "feeMonth12": rows[-1]["fee"], "x12": round(rows[-1]["carry"] / spend, 1),
        "steady": round(steady), "steadyFee": round(steady_fee), "steadyFeeYear": round(steady_fee * 12),
        "single": {"months": m, "fee": round(fee_b), "label": ym(m), "path": path, "pays": pays, "minPay": min_pay,
                   "minFrom": min_from},
        "first": {"pay": round(spend * ratio), "carry": round(spend * (1 - ratio)), "fee": round(fee(spend * (1 - ratio)))},
        "hook": {"pre": f"매달 {spend // 10000}만원 쓰고 {round(ratio * 100)}%만 내면", "big": f"빚 {won(rows[-1]['carry'])}",
                 "post": "딱 1년 만에"},
        "tips": [
            {"icon": "💯", "title": "결제비율 100%로 바꾸기", "note": "카드 앱에서 바로 변경 · 해지도 가능"},
            {"icon": "⚡", "title": "이월된 돈 먼저 갚기", "note": "선결제 가능 · 중도상환수수료 없음"},
            {"icon": "🔍", "title": "가입돼 있는지 확인", "note": "결제비율이 100%가 아니면 리볼빙 중"},
        ],
        "src": "자료: 여신금융협회 공시 (2026.1)\n신한카드 약관 · KB국민카드 안내",
        "note": f"연 {round(rate * 100)}%·월 {days}일 가정, 카드사마다 달라요",
        "rateRange": "카드사 평균 연 15~18%대",
    }


def b_yen():
    return "b_yen", yen_data(), "pop2"


def b_revol():
    return "b_revol", revol_data(), "pop2"


def b_loan():
    return "b_loan", loan_data(), "pop2"


def b_half():
    return "b_half", half_data(), "pop2"


PRESETS: dict = {
    "b_loan": ("[B안·도파민] 대출 이자의 공포 (5억 30년, 이자만 3.6억)", b_loan),
    "b_half": ("[B안·도파민] 반토막의 함정 (-50%면 +100% 올라야 본전)", b_half),
    "b_yen": ("[B안] 엔화 18년 만의 바닥 (100엔 환전하면?)", b_yen),
    "b_revol": ("[B안] 카드 리볼빙의 함정 (10%만 내면 1년 뒤 빚)", b_revol),
}
