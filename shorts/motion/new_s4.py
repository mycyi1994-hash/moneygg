"""S안 작업자 D: 미국 나랏빚 · 버핏 · 하이퍼인플레이션 · 짜장면 vs 최저시급.

숫자 원칙: 확인된 값은 출처 주석과 함께 상수로 두고, 배수·비율·초당·1인당 같은 값은 여기서 계산.
환율은 output/data/raw/currency_latest.json (currency-api, 2026-10-17) 에서 읽음.
"""

from __future__ import annotations

import json
from datetime import date

from . import datasets
from .new_s import ask, beat, build, hook


# ---------------------------------------------------------------- 공통 도우미
def _usdkrw() -> tuple[float, str]:
    path = datasets.RAW / "currency_latest.json"
    if not path.exists():                                         # 새 기계: 그날(2026-10-17) 스냅숏이 없음 → 오늘 환율로 (이미 올린 편과 숫자가 다를 수 있음을 알림)
        import sys

        from .new_d import _currency_latest
        _currency_latest()
        print("⚠  환율 스냅숏(currency_latest.json)이 없어 오늘 환율로 계산함 — 이미 올린 S안 4탄과 숫자가 다를 수 있음", file=sys.stderr)
    d = json.loads(path.read_text())
    return float(d["usd"]["krw"]), str(d["date"])


def _dy(d: date) -> float:
    """날짜 → 소수 연도 (그래프 x 좌표)."""
    start = date(d.year, 1, 1)
    return d.year + (d - start).days / ((date(d.year + 1, 1, 1) - start).days)


def _won(x: float) -> str:
    """원화 큰 금액: 5경 3,828조원 / 1,335조원 / 1억 5,653만원."""
    if x >= 1e16:
        g, j = int(x // 1e16), round((x % 1e16) / 1e12)
        return f"{g}경 {j:,}조원" if j else f"{g}경원"
    if x >= 1e12:
        return f"{x / 1e12:,.0f}조원"
    if x >= 1e8:
        e, m = int(x // 1e8), round((x % 1e8) / 1e4)
        return f"{e}억 {m:,}만원" if m else f"{e}억원"
    return f"{round(x / 1e4):,}만원"


def _r(x: float, d: int = 1) -> float:
    return round(float(x), d)


# ================================================================ 1. 미국 나랏빚 1초에 1억원
# 미 재무부 Debt to the Penny 총부채(Total Public Debt Outstanding)
DEBT_NOW = (date(2026, 10, 14), 40_329_229_827_541)       # IndexBox·nationaldebtfacts 보도 (Treasury 수치)
DEBT_38T = (date(2025, 10, 21), 38_019_813_354_700.26)    # 38조 달러 첫 돌파 (Al Jazeera·Money Metals)
DEBT_39T = (date(2026, 3, 17), 39_016_762_910_245.14)     # 39조 달러 첫 돌파 (Fortune·Fiscal Times·Money Metals)
DEBT_40T = (date(2026, 8, 18), 40_047_000_000_000)        # 40조 달러 첫 돌파 40.047조 (CNBC·워싱턴포스트·블룸버그)
DEBT_MILES = [                                            # 주요 돌파 시점 (조 달러)
    (date(1981, 10, 22), 1),       # Reason (하원 예산위는 10.23)
    (date(2008, 10, 1), 10),       # 2008년 10월 (AllSides·TheWorldData) — 월 초로 표시
    (date(2017, 9, 15), 20),       # 2017년 9월 중순 (AllSides·CBS)
    (date(2022, 2, 1), 30),        # 2022.2.1 보도 (TheWorldData 등)
]
DEFICIT_FY26 = 1.992e12            # 2026 회계연도 적자 (미 재무부 월간재정보고서 — CNBC·CRFB 2026.10.16)
REVENUE_FY26 = 5.403e12            # 2026 회계연도 수입 (Yahoo Finance 보도)
SPEND_FY26 = 7.396e12              # 2026 회계연도 지출 (Yahoo Finance 보도)
INTEREST_FY26_MIN = 1.0e12         # 2026 회계연도 순이자, 처음 1조 달러 돌파 (TokenPost·ZeroHedge, FY2025 9,700억 CBO)
DEBT_PER_PERSON = 117_279          # 1인당 (미 의회 합동경제위 JEC, Fortune 2026.9.9 보도)
KR_BUDGET_2026 = 727.9e12          # 한국 2026년 예산 총지출 (2025.12.2 국회 통과)


def usdebt() -> dict:
    rate, rdate = _usdkrw()
    (d0, v0), (d1, v1) = DEBT_38T, DEBT_NOW
    secs = (d1 - d0).days * 86400
    ps_usd = (v1 - v0) / secs                           # 최근 1년 평균 1초당 증가
    ps = ps_usd * rate
    per_min, per_hour, per_day, per_year = ps * 60, ps * 3600, ps * 86400, ps * 86400 * 365
    total_krw = v1 * rate
    days_39, days_40 = (DEBT_39T[0] - DEBT_38T[0]).days, (DEBT_40T[0] - DEBT_39T[0]).days
    months_1t = round((days_39 + days_40) / 2 / 30.44)
    interest_krw = INTEREST_FY26_MIN * rate
    vs_budget = interest_krw / KR_BUDGET_2026
    share = INTEREST_FY26_MIN / REVENUE_FY26 * 100
    pp = DEBT_PER_PERSON * rate
    pp_txt = f"{int(pp // 1e8)}억 {int((pp % 1e8) // 1e7)}천만원"
    sec_eok = round(ps / 1e8)                           # 9,965만원 → 약 1억원

    miles = DEBT_MILES + [(DEBT_38T[0], DEBT_38T[1] / 1e12), (DEBT_39T[0], DEBT_39T[1] / 1e12),
                          (DEBT_40T[0], DEBT_40T[1] / 1e12), (DEBT_NOW[0], DEBT_NOW[1] / 1e12)]
    data = [[_r(_dy(d), 3), _r(v, 2)] for d, v in miles]
    yrs10 = [(DEBT_MILES[i + 1][0] - DEBT_MILES[i][0]).days / 365.25 for i in range(3)]
    yrs10.append((DEBT_40T[0] - DEBT_MILES[3][0]).days / 365.25)
    span = DEBT_NOW[0].year - DEBT_MILES[0][0].year
    times = v1 / 1e12 / DEBT_MILES[0][1]

    beats = [
        hook("big", 3.3, f"1초에 *약 {sec_eok}억원*씩 는다", label="미국 나랏빚, 1초마다", value=round(ps / 1e4),
             unit="만원", icon="us", sub=f"최근 1년 평균 · 하루 {per_day / 1e12:.1f}조원", react="shock"),
        hook("big", 3.5, "원화로 *5경* 원이 넘는다", label=f"미국 나랏빚 총액 ({d1.year}.{d1.month}.{d1.day})",
             value=_r(v1 / 1e12, 2), dec=2, unit="조 달러", color="red", sub=f"원화로 {_won(total_krw)}", count=0.8),
        hook("vs", 3.7, f"1조 달러가 *{months_1t}개월* 만에",
             a=dict(label="38조→39조 달러", value=days_39, unit="일", icon="⏳"),
             b=dict(label="39조→40조 달러", value=days_40, unit="일", icon="⏳", color="yel"),
             result=f"1조 달러 느는 데 {months_1t}개월", react="shock"),
        beat("line", 5.0, [[0, "1조 → 40조 달러"], [2.5, f"{span}년 만에 *{times:.0f}배*"]], chart="debt",
             series=[{"label": "미국 나랏빚", "color": "red", "unit": "조 달러", "dec": 0, "data": data}],
             x0=1979.5, x1=2027.6, xticks=[1990, 2000, 2010, 2020], ctitle="미국 나랏빚 (조 달러, 돌파 시점 연결)",
             marks=[{"x": data[1][0], "text": "10조 (2008)", "color": "orange"},
                    {"x": data[3][0], "text": "30조 (2022)", "color": "orange"}], react="think"),
        beat("bars", 4.5, [[0, "10조 달러 쌓는 데"], [2.0, f"*{yrs10[0]:.0f}년* → *{yrs10[3]:.1f}년*"]], vertical=True,
             items=[{"label": "1→10조", "value": _r(yrs10[0])}, {"label": "10→20조", "value": _r(yrs10[1])},
                    {"label": "20→30조", "value": _r(yrs10[2])}, {"label": "30→40조", "value": _r(yrs10[3])}],
             unit="년", dec=1, hl=3, react="sad"),
        hook("big", 4.0, f"이자만 *{_won(interest_krw)}* 넘게", label="미국이 1년에 내는 이자", value=1,
             unit="조 달러 돌파", color="red", sub="2026 회계연도 순이자 · 사상 처음", react="shock"),
        beat("vs", 4.5, f"한국 1년 예산의 *{vs_budget:.1f}배*",
             a=dict(label="미국 1년 이자", value=round(interest_krw / 1e12), unit="조원+", icon="us", color="red"),
             b=dict(label="한국 1년 예산", value=_r(KR_BUDGET_2026 / 1e12), unit="조원", dec=1, icon="kr"),
             result=f"한국 예산의 {vs_budget:.1f}배 넘게", resultColor="red", react="shock"),
        beat("gauge", 5.0, f"세금 *{round(100 / share)}분의 1*이 이자로", label="미국 수입 중 이자로 나가는 돈",
             value=_r(share), dec=1, unit="%", max=100, color="red", left="0%", right="100%",
             sub=f"수입 {REVENUE_FY26 / 1e12:.1f}조 달러 중 이자 1조 달러+", react="sad"),
        beat("big", 5.5, f"1명당 *{pp_txt}*", label="미국인 1명당 나랏빚", value=round(pp / 1e4), unit="만원",
             icon="us", sub=f"${DEBT_PER_PERSON:,} · 2026년 9월 (미 의회 합동경제위)", react="think"),
        hook("big", 4.5, "*2조 달러* 더 쓴다", label="2026 회계연도 적자", value=_r(DEFICIT_FY26 / 1e12, 3), dec=3,
             unit="조 달러", color="red", sub=f"번 돈 {REVENUE_FY26 / 1e12:.1f}조 vs 쓴 돈 {SPEND_FY26 / 1e12:.1f}조 달러",
             react="shock"),
        beat("calc", 5.0, f"하루에 *{per_day / 1e12:.1f}조원*", rows=[
            f"1분 → {per_min / 1e8:.1f}억원",
            f"1시간 → {per_hour / 1e8:,.0f}억원",
            f"하루 → {per_day / 1e12:.1f}조원",
        ], result=f"1년 {per_year / 1e12:,.0f}조원", react="shock"),
        beat("text", 4.0, "지금도 *늘어나는 중*", lines=["이 영상 1분 보는 동안", f"*{per_min / 1e8:.0f}억원* 늘었다"],
             size=80, react="sad"),
    ]
    return build(["미국 나랏빚", f"*1초에 {sec_eok}억원*씩 늘어난다"], beats,
                 ask("미국 빚,\n결국 어떻게 될까?", "그래도\n안 망한다", "언젠가\n달러 위기"),
                 source=f"자료: 미 재무부 Debt to the Penny·월간재정보고서, 미 의회 합동경제위\n"
                        f"1초당 = {d0.year}.{d0.month}.{d0.day}~{d1.year}.{d1.month}.{d1.day} 평균 · 1달러 {rate:,.1f}원({rdate})",
                 flags=["us", "kr"])


# ================================================================ 2. 1965년 버핏에게 100만원
# 버크셔 해서웨이 2025년 연례 서한 (2026.2.28 공개) 성과표 — Yahoo Finance·Visual Capitalist·KuCoin 보도
CAGR_BRK, CAGR_SPX = 19.7, 10.5                 # 1965~2025 연평균 (주당 시장가치 / S&P500 배당 포함)
GAIN_BRK_PCT, GAIN_SPX_PCT = 6_099_294, 46_061  # 1964~2025 누적 상승률(%) — 2024 서한 5,502,284%·39,054%와 2025년치로 검산 일치
Y2025_BRK, Y2025_SPX = 10.9, 17.9               # 2025년 한 해 (A주 10.85%, S&P 배당 포함)
Y1974_BRK, Y1974_SPX = -48.7, -26.4             # 1974년 (연례 서한 성과표, 2021·2022 서한)
BET_SPX, BET_HF = 125.8, 36.3                   # 2008~2017 10년 내기 누적 (2017 서한: 인덱스 연 8.5%)
BET_STAKE_USD = 1_000_000                       # 내기 금액 100만 달러
WILL_SPX, WILL_BOND = 90, 10                    # 2013 서한: 아내 몫 90% S&P500 인덱스펀드, 10% 단기 국채
BUFFETT_BORN = date(1930, 8, 30)                # 2025년 말 CEO 퇴임, 2026.1.1 그렉 에이블 CEO
YEARS_BF = 2025 - 1965 + 1                      # 61년


def buffett() -> dict:
    mb, ms = 1 + GAIN_BRK_PCT / 100, 1 + GAIN_SPX_PCT / 100
    seed = 1_000_000
    vb, vs_ = seed * mb, seed * ms
    ratio = mb / ms
    age = 2026 - BUFFETT_BORN.year - ((10, 17) < (BUFFETT_BORN.month, BUFFETT_BORN.day))
    gb, gs = mb ** (1 / YEARS_BF), ms ** (1 / YEARS_BF)      # 공식 누적 배수에 맞춘 연평균 → 매끈한 곡선
    xs = list(range(1965, 2027))
    brk = [[x, _r(seed * gb ** (x - 1965) / 1e8, 3)] for x in xs]
    spx = [[x, _r(seed * gs ** (x - 1965) / 1e8, 4)] for x in xs]
    eok_b, eok_s = round(vb / 1e8), _r(vs_ / 1e8)
    diff = _r(CAGR_BRK - CAGR_SPX)
    ln = dict(series=[{"label": "", "color": "yel", "unit": "억원", "dec": 0, "endLabel": False, "data": brk},
                      {"label": "", "color": "blue", "unit": "억원", "dec": 1, "endLabel": False, "data": spx}],
              x0=1965, x1=2026, xticks=[1970, 1990, 2010], ctitle="연평균 수익률로 계산한 곡선 (100만원 기준)",
              marks=[{"x": 2026, "s": 0, "text": f"버크셔\n{eok_b}억원", "color": "yel"},
                     {"x": 2026, "s": 1, "text": f"S&P500 {eok_s}억원", "color": "blue"}])

    beats = [
        hook("big", 3.3, f"100만원이 *{eok_b}억원*으로", label="61년 뒤, 버크셔 해서웨이", value=eok_b, unit="억원",
             icon="us", color="yel", sub=f"{YEARS_BF}년 만에 {mb / 1e4:.1f}만 배 (연 {CAGR_BRK}%)", react="shock"),
        hook("vs", 3.5, f"미국 평균의 *{ratio:.0f}배*",
             a=dict(label="버크셔 해서웨이", value=eok_b, unit="억원", icon="📈", color="yel"),
             b=dict(label="미국 주식 평균", value=eok_s, unit="억원", dec=1, icon="us", sub="S&P500 (배당 포함)"),
             result=f"{ratio:.0f}배 차이", react="shock"),
        hook("bars", 3.7, "근데 작년엔 *S&P500*에 졌다", vertical=True,
             items=[{"label": "버크셔 2025년", "value": Y2025_BRK}, {"label": "S&P500 2025년", "value": Y2025_SPX}],
             unit="%", dec=1, hl=1, react="think"),
        beat("line", 5.5, [[0, f"연 *{CAGR_BRK}%* × {YEARS_BF}년"], [2.8, f"복리가 만든 *{mb / 1e4:.0f}만 배*"]],
             chart="bf", **ln, react="happy"),
        beat("calc", 4.0, f"차이는 1년 *{diff}%p*", rows=[
            f"연 {CAGR_BRK}% × {YEARS_BF}년 → {mb:,.0f}배",
            f"연 {CAGR_SPX}% × {YEARS_BF}년 → {ms:,.0f}배",
        ], result=f"{diff}%p 차이 → {ratio:.0f}배", react="think"),
        hook("big", 4.0, "버핏도 *반토막* 났다", label="1974년 버크셔 주가", value=Y1974_BRK, dec=1, unit="%",
             color="red", sub=f"같은 해 S&P500 {Y1974_SPX}%", react="shock"),
        beat("text", 4.5, "버틴 사람이 이겼다", lines=["반토막이 나도", f"*{YEARS_BF}년* 버티면", f"*{mb / 1e4:.0f}만 배*"],
             size=80, react="proud"),
        beat("big", 5.0, f"*{age}세*, 드디어 은퇴", label="버핏 나이", value=age, unit="세",
             sub="2025년 말 CEO 은퇴 · 후계자 그렉 에이블", react="proud"),
        beat("text", 5.5, "버핏의 *10년 내기*",
             lines=["2008년 헤지펀드와", f"*{BET_STAKE_USD // 10000}만 달러* 내기", "10년 수익률 대결"], size=76, react="think"),
        hook("vs", 4.5, "*인덱스펀드* 압승",
             a=dict(label="S&P500 인덱스펀드", value=BET_SPX, unit="%", dec=1, icon="📈", color="yel"),
             b=dict(label="헤지펀드 5곳 평균", value=BET_HF, unit="%", dec=1, icon="💼"),
             result="버핏 승 (2008~2017 누적)", react="happy"),
        beat("text", 5.0, "버핏이 남긴 *진짜 조언*",
             lines=["버핏 유언장", f"아내 몫 *{WILL_SPX}%*는 S&P500", f"{WILL_BOND}%는 단기 국채"], size=72, react="point"),
        beat("big", 4.0, f"그냥 사도 *{ms:,.0f}배*", label="같은 100만원, S&P500에 넣었어도", value=eok_s, dec=1,
             unit="억원", color="blue", sub=f"{YEARS_BF}년 · 연 {CAGR_SPX}% (배당 포함)", react="happy"),
    ]
    return build(["1965년 버핏에게 100만원", f"지금 *{eok_b}억원*"], beats,
                 ask("당신의 선택은?", "버핏처럼\n개별 종목", "S&P500\n인덱스"),
                 source="자료: 버크셔 해서웨이 연례 서한(1965~2025 성과표, 2013·2017년)\n"
                        "달러 수익률을 원화에 그대로 적용(환율·세금 제외) · 투자 권유 아님",
                 flags=["us"])


# ================================================================ 3. 1억이 1년 만에 1,738만원 되는 나라
VE_2025 = 475.28        # 베네수엘라 2025년 물가 상승률 (BCV 2026.3 발표 — Bloomberg·Orinoco Tribune)
IMF_2026 = [            # IMF 세계경제전망 2026년 4월, 2026년 물가 상승률 전망 상위 5개국
    ("베네수엘라", "ve", 387.4), ("수단", "sd", 75.1), ("이란", "ir", 68.9),
    ("아르헨티나", "ar", 30.4), ("튀르키예", "tr", 28.6),
]
ARG = [("2023", 211.4), ("2024", 117.8), ("2025", 31.5), ("2026.9", 33.4)]   # INDEC (연간=12월 기준, 2026.9=전년 동월 대비)
ZW_DOUBLE_HOURS = 24.7  # 짐바브웨 2008.11 물가 2배까지 걸린 시간 (스티브 행크, 카토연구소)
ZW_MONTHLY = "796억 %"  # 2008.11 월간 물가 상승률 79.6 billion % (행크)
ZW_NOTE_USD = 30        # 100조 짐바브웨 달러 지폐 2009.1.16 발행 첫날 가치 약 30달러 (BBC 보도)
HU_DOUBLE_HOURS = 15    # 헝가리 1946.7 — 15시간마다 2배, 역대 1위 (행크)
KR_CPI = 2.9            # 한국 2026년 9월 소비자물가 전년 동월 대비 (국가데이터처 2026.10.2)


def _ves_weekly():
    import pandas as pd
    fx = pd.read_csv(datasets.fetch("fx_daily.csv", max_age_hours=24 * 365))
    v = fx[fx.Country == "Venezuela"].dropna().copy()       # 미 연준 H.10 (GitHub datasets/exchange-rates)
    v["Date"] = pd.to_datetime(v.Date)
    s = v.set_index("Date")["Exchange rate"]
    end = s.index[-1]
    start_day = end - pd.DateOffset(years=1)
    s = s[s.index >= s[:start_day].index[-1]]
    a, b = float(s.iloc[0]), float(s.iloc[-1])
    wk = s.iloc[::5].tolist() + ([] if len(s) % 5 == 1 else [b])
    idx = list(s.index[::5]) + ([] if len(s) % 5 == 1 else [end])
    pts = [[_r(_dy(d.date()), 3), round(x, 1)] for d, x in zip(idx, wk)]
    return pts, a, b, s.index[0].date(), end.date()


def hyper() -> dict:
    rate, rdate = _usdkrw()
    left = 1e8 / (1 + VE_2025 / 100)
    pts, a, b, da, db = _ves_weekly()
    fx_x = b / a
    vs_kr = VE_2025 / KR_CPI
    k1, k5, k10 = (1e8 / (1 + KR_CPI / 100) ** n for n in (1, 5, 10))
    note_krw = ZW_NOTE_USD * rate
    arg_top = max(v for _, v in ARG)

    beats = [
        hook("big", 3.3, f"1억이 *{left / 1e4:,.0f}만원*으로", label="베네수엘라 1억원, 1년 뒤", value=round(left / 1e4),
             unit="만원", **{"from": 10000}, icon="ve", color="red", sub=f"2025년 물가 상승률 {VE_2025:.0f}%", react="shock"),
        hook("line", 3.7, f"환율 1년 만에 *{fx_x:.1f}배*", chart="ves",
             series=[{"label": "볼리바르", "color": "red", "unit": "", "dec": 0, "data": pts}],
             x0=pts[0][0], x1=pts[-1][0], xticks=[2026], ctitle="1달러 = 몇 볼리바르? (미 연준 H.10)",
             marks=[{"x": pts[0][0], "text": f"{a:,.0f}볼리바르", "color": "orange", "below": False},
                    {"x": pts[-1][0], "text": f"{b:,.0f}볼리바르\n1년 만에 {fx_x:.1f}배", "color": "red"}],
             drawDur=1.9, react="shock"),
        hook("rank", 3.5, "물가 상승률 *세계 TOP5*", chart="imf", reverse=True,
             rows=[{"label": n, "icon": c, "value": v, "sub": "2026년 IMF 전망"} for n, c, v in IMF_2026],
             unit="%", dec=1, react="think"),
        beat("rank", 4.5, f"1위는 *{IMF_2026[0][2]:.0f}%* (IMF 전망)", chart="imf", reverse=True, hl=0,
             rows=[{"label": n, "icon": c, "value": v, "sub": "2026년 IMF 전망"} for n, c, v in IMF_2026],
             unit="%", dec=1, react="shock"),
        beat("vs", 4.5, f"한국의 *{vs_kr:.0f}배*",
             a=dict(label="베네수엘라 2025년", value=_r(VE_2025), unit="%", dec=1, icon="ve", color="red"),
             b=dict(label="한국 2026년 9월", value=KR_CPI, unit="%", dec=1, icon="kr"),
             result=f"한국의 {vs_kr:.0f}배", resultColor="red", react="shock"),
        hook("big", 4.5, "*하루*마다 물가 2배", label="짐바브웨 2008년, 물가 2배까지", value=ZW_DOUBLE_HOURS, dec=1,
             unit="시간", icon="zw", color="red", sub=f"월간 물가 상승률 {ZW_MONTHLY}", react="shock"),
        beat("big", 5.0, f"100조 달러 = *{note_krw / 1e4:.0f}만원*", label="100조 짐바브웨 달러 지폐", value=ZW_NOTE_USD,
             unit="달러", icon="💵", sub=f"2009년 1월 발행 첫날 가치 · 약 {note_krw / 1e4:.0f}만원", react="sad"),
        beat("text", 4.5, "역사상 *최악*은 따로", lines=["역대 1위는 헝가리", "1946년", f"*{HU_DOUBLE_HOURS}시간*마다 2배"],
             icon="hu", iconSize=140, size=76, react="shock"),
        beat("bars", 5.5, [[0, "아르헨티나 물가는?"], [2.6, f"*{arg_top:.0f}%* → 30%대로"]], vertical=True,
             items=[{"label": y, "value": v} for y, v in ARG], unit="%", dec=1, hl=0, react="think"),
        hook("big", 4.5, "*남 얘기*가 아니다", label=f"한국 물가 {KR_CPI}%가 10년 이어지면", value=round(k10 / 1e4),
             unit="만원", **{"from": 10000}, icon="kr", color="yel", sub="현금 1억원의 실제 가치 (가정)", react="think"),
        beat("calc", 5.0, "현금은 *가만히 있어도* 준다", rows=[
            f"1년 뒤 → {k1 / 1e4:,.0f}만원",
            f"5년 뒤 → {k5 / 1e4:,.0f}만원",
            f"10년 뒤 → {k10 / 1e4:,.0f}만원",
        ], result=f"10년에 {(1e8 - k10) / 1e4:,.0f}만원 증발", react="sad"),
        beat("text", 4.0, "물가를 이기는 자산은?", lines=["그럼 내 돈은", "*어디에* 둬야 할까?"], react="think"),
    ]
    return build(["1억이 1년 만에", f"*{left / 1e4:,.0f}만원* 되는 나라"], beats,
                 ask("물가 방어,\n뭐가 최고?", "금·달러", "주식"),
                 source="자료: 베네수엘라 중앙은행 · IMF(2026.4) · 아르헨티나 INDEC · 국가데이터처\n"
                        f"미 연준 H.10 환율({da.year}.{da.month}.{da.day}~{db.year}.{db.month}.{db.day}) · 스티브 행크 · 투자 권유 아님",
                 flags=["ve", "sd", "ir", "ar", "tr", "zw", "hu", "kr"])


# ================================================================ 4. 짜장면 vs 최저시급
JJ_NAT = [(1970, 100), (1990, 1073), (2000, 2500), (2023, 6361)]   # 한국물가정보 전국 평균 (경향·여성신문·불교방송 보도; 2000년은 '2,500원' 보도)
JJ_SEOUL_2026_4 = 7731   # 한국소비자원 참가격 서울 2026년 4월 (전월 +0.5%, 전년 +3.1% 보도)
SEOUL_2026_3 = [         # 한국소비자원 참가격 서울 2026년 3월 (YTN 2026.4.17) — 짜장면은 4월값÷1.005 와 같은 7,692원 보도
    ("삼계탕", 18154), ("냉면", 12538), ("비빔밥", 11615), ("칼국수", 10038), ("짜장면", 7692),
]
MW = [(1990, 690), (2000, 1600), (2010, 4110), (2023, 9620), (2026, 10320)]   # 최저임금위원회·고용노동부 (2000=1999.9~2000.8 적용분)
MW_2027 = 10700          # 2027년 최저임금 (2026.7.14 최저임금위원회 의결)
MW_HOURS_MONTH = 209     # 월 환산 기준 시간


def jjajang() -> dict:
    jj = dict(JJ_NAT)
    mw = dict(MW)
    now = JJ_SEOUL_2026_4
    x70 = now / jj[1970]
    x_jj, x_mw = now / jj[1990], mw[2026] / mw[1990]
    bowls90, bowls26 = mw[1990] / jj[1990], mw[2026] / now
    min90, min26 = jj[1990] / mw[1990] * 60, now / mw[2026] * 60
    s3 = dict(SEOUL_2026_3)
    per_h = {k: mw[2026] / v for k, v in s3.items()}
    sam_h = s3["삼계탕"] / mw[2026]
    sam_txt = f"{int(sam_h)}시간 {round((sam_h % 1) * 60)}분"
    up27 = (MW_2027 / mw[2026] - 1) * 100

    beats = [
        hook("big", 3.3, f"짜장면이 *{x70:.0f}배* 올랐다", label=f"짜장면 1970년 {jj[1970]}원 → 2026년 {now:,}원",
             value=round(x70), unit="배", icon="🍜", color="yel", sub="2026년 4월 서울 평균 (한국소비자원)", react="shock"),
        hook("vs", 3.5, "1시간 일해도 *못 먹었다*",
             a=dict(label="1990년 최저시급", value=mw[1990], unit="원", icon="⏰"),
             b=dict(label="1990년 짜장면", value=jj[1990], unit="원", icon="🍜", color="red"),
             result=f"1시간 일해도 {bowls90:.2f}그릇", resultColor="red", react="sad"),
        hook("vs", 3.7, "반전, *시급*이 더 올랐다",
             a=dict(label="짜장면 1990→2026", value=_r(x_jj), unit="배", dec=1, icon="🍜"),
             b=dict(label="최저시급 1990→2026", value=_r(x_mw), unit="배", dec=1, icon="💰", color="yel"),
             result=f"시급이 {x_mw / x_jj:.0f}배 더 올랐다", react="happy"),
        beat("bars", 5.0, [[0, "짜장면 *50년* 가격"], [2.6, f"1970년 {jj[1970]}원 → *{now:,}원*"]], vertical=True,
             items=[{"label": str(y), "value": v} for y, v in JJ_NAT] + [{"label": "2026 서울", "value": now}],
             unit="원", hl=4, react="think"),
        beat("bars", 4.5, f"최저시급은 *{x_mw:.0f}배*", vertical=True,
             items=[{"label": str(y), "value": v} for y, v in MW], unit="원", hl=4, react="happy"),
        hook("vs", 4.0, f"지금은 *{bowls26:.1f}그릇*",
             a=dict(label="1990년 1시간", value=_r(bowls90, 2), unit="그릇", dec=2, icon="🍜"),
             b=dict(label="2026년 1시간", value=_r(bowls26, 2), unit="그릇", dec=2, icon="🍜", color="yel"),
             result=f"{bowls26 / bowls90:.0f}배로 늘었다", react="proud"),
        beat("big", 4.5, "칼국수는 *1만원* 시대", label="서울 칼국수 1인분 (2026년 3월)", value=s3["칼국수"], unit="원",
             icon="🍜", tag="처음 1만원 돌파", tagColor="red", react="shock"),
        beat("rank", 5.0, "그래도 *짜장면*이 제일 싸다",
             rows=[{"label": k, "value": v, "sub": "서울 1인분 · 2026년 3월"} for k, v in SEOUL_2026_3],
             unit="원", hl=4, react="think"),
        beat("calc", 5.5, "최저시급 *1시간*이면", rows=[
            f"칼국수 → {per_h['칼국수']:.2f}그릇",
            f"비빔밥 → {per_h['비빔밥']:.2f}그릇",
            f"냉면 → {per_h['냉면']:.2f}그릇",
        ], result=f"삼계탕은 {sam_txt} 일해야", react="sad"),
        hook("big", 4.5, f"내년엔 *{MW_2027:,}원*", label="2027년 최저시급 (2026년 7월 의결)", value=MW_2027, unit="원",
             icon="kr", color="yel", sub=f"+{up27:.1f}% · 월 {MW_2027 * MW_HOURS_MONTH:,}원 (209시간)", react="think"),
        beat("big", 5.0, f"짜장면 한 그릇 = *{min26:.0f}분*", label="서울 짜장면 1그릇 =", value=round(min26),
             unit="분 노동", sub=f"{now:,}원 ÷ 시급 {mw[2026]:,}원", react="happy"),
        beat("vs", 4.0, "일하는 시간은 *절반*으로", vertical=True,
             a=dict(label="1990년 짜장면 1그릇", value=round(min90), unit="분"),
             b=dict(label="2026년 짜장면 1그릇", value=round(min26), unit="분", color="yel"),
             result=f"{round(min90)}분 → {round(min26)}분", resultColor="yel", react="proud"),
    ]
    return build([f"짜장면 {jj[1970]}원 → {now:,}원", "*최저시급*은 몇 배?"], beats,
                 ask(f"2027년 최저시급\n{MW_2027:,}원", "충분하다", "부족하다"),
                 source="자료: 한국물가정보(1970~2023 전국 평균) · 한국소비자원 참가격(서울)\n"
                        "최저임금위원회·고용노동부 (2000년 시급은 1999.9~2000.8 적용분)",
                 flags=["kr"])


PRESETS = {
    "s_usdebt": ("[S안] 미국 나랏빚 1초에 1억원씩 늘어난다", lambda: ("sx", usdebt(), "clean")),
    "s_buffett": ("[S안] 1965년 버핏에게 100만원 맡겼다면 지금 610억원", lambda: ("sx", buffett(), "clean")),
    "s_hyper": ("[S안] 1억이 1년 만에 1,738만원 되는 나라", lambda: ("sx", hyper(), "clean")),
    "s_jjajang": ("[S안] 1시간 일해도 짜장면 한 그릇 못 먹던 시절", lambda: ("sx", jjajang(), "clean")),
}
