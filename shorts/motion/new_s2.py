"""S안 '요즘 쇼츠' 작업자 B: 국민연금 · 출산율 · 사교육비 · 자영업 · 근로시간.

숫자 원칙: WebSearch 로 확인한 공식 통계·주요 언론 수치만 상수로 두고(출처 주석),
비율·배수·합계·1인당 같은 값은 전부 이 파일에서 계산한다. 사교육비의 S&P500 계산은
output/data/raw 의 spx_monthly.csv(월평균) + fx_daily.csv(원·달러) 로 직접 한다.
"""

from __future__ import annotations

from functools import lru_cache

from . import datasets
from .new_s import ask, beat, build, hook


def _hu(x: float) -> int:
    """반올림(0.5 는 올림)."""
    return int(x + 0.5) if x >= 0 else -int(-x + 0.5)


def _won(x: float) -> str:
    """원 → '1억 1,563만원' / '8,816만원'."""
    man = _hu(x / 1e4)
    eok, rest = divmod(man, 10000)
    if eok and rest:
        return f"{eok}억 {rest:,}만원"
    return f"{eok}억원" if eok else f"{rest:,}만원"


# ================================================================ 1) 국민연금
PEN_AVG = 70.0        # 만원/월, 노령연금 평균 '월 70만원 수준' — 2026년 3월 국민연금공단 자료 (뉴스1 2026.7.6)
PEN_20Y = 112.0539    # 만원, 가입 20년 이상 평균 — 2025년 7월 공표통계 (한국경제·헤럴드경제·전북일보 2025.11.28)
PEN_10_19 = 44.2177   # 만원, 가입 10~19년 평균 (같은 통계)
PEN_MAX = 318.5040    # 만원, 최고 수령액 (같은 통계)
LIV_MIN = 139.2       # 만원, 개인 최소 노후생활비 — 국민연금연구원 10차 국민노후보장패널 부가조사 (2025.12.31)
LIV_OK = 197.6        # 만원, 개인 적정 노후생활비 (같은 조사)
LIV_OK2 = 298.1       # 만원, 부부 적정 노후생활비 (같은 조사)
POV_KR = 39.7         # %, 노인 소득 빈곤율 OECD 1위 — OECD 한눈에 보는 연금 2025 (YTN·세계일보·SBS Biz 2026.7.9)
POV_OECD = 14.8       # %, OECD 평균 (같은 보고서)
POV_76 = 54.0         # %, 76세 이상 (같은 보고서)
FUND_OLD, FUND_45, FUND_55 = 2056, 2064, 2071   # 기금 소진: 개혁 전 / 개혁 후 수익률 4.5% / 5.5% (복지부 장관 설명, MTN 2026.8.22)
PEN_AGE = 65          # 수급 개시 연령 (1969년생 이후)


def pension() -> dict:
    half = PEN_AVG / LIV_MIN                 # 최소 생활비 대비
    gap = LIV_OK - PEN_AVG                   # 적정 생활비와의 차이
    r20 = PEN_20Y / LIV_OK                   # 20년 이상 가입자 평균 / 적정 생활비
    gap2 = LIV_OK2 - 2 * PEN_AVG             # 부부 둘 다 평균일 때 부족액
    pov_x = POV_KR / POV_OECD
    born = FUND_45 - PEN_AGE                 # 기금 바닥 해에 65세가 되는 출생 연도
    k_pov = _hu(POV_KR / 10)
    beats = [
        hook("big", 3.5, "이게 *평균* 국민연금", icon="kr", label="국민연금 평균 (노령연금)",
             value=PEN_AVG, unit="만원", sub="매달 받는 돈 · 2026년 3월", react="think"),
        hook("gauge", 3.5, "최소 생활비의 *딱 절반*", label=f"최소 노후생활비 {LIV_MIN:g}만원 중",
             value=PEN_AVG, max=LIV_MIN, unit="만원", color="red", left="0원", right=f"{LIV_MIN:g}만원",
             sub=f"딱 *{half * 100:.0f}%*", react="shock", say="이걸로?"),
        hook("big", 3.3, f"*노인 10명 중 {k_pov}명* 가난", label="한국 노인 빈곤율", value=POV_KR, dec=1, unit="%",
             color="red", sub="OECD 회원국 중 *1위*", react="sad"),
        beat("people", 4.5, f"76세 이상은 *{POV_76:.0f}%*", n=10, k=k_pov, icon="🧓", color="red",
             label=f"65세 이상 10명 중 *{k_pov}명*"),
        beat("bars", 4.5, f"OECD 평균의 *{pov_x:.1f}배*", vertical=True, unit="%", dec=1, hl=0, items=[
            dict(label="한국", value=POV_KR, icon="kr", color="red"),
            dict(label="OECD 평균", value=POV_OECD, icon="🌐")]),
        hook("vs", 4.5, f"*매달 {gap:.0f}만원* 구멍", react="sad",
             a=dict(label="필요한 돈 (적정)", value=LIV_OK, dec=1, unit="만원", icon="🧾"),
             b=dict(label="받는 돈 (평균)", value=PEN_AVG, unit="만원", icon="💰", color="red"),
             result=f"매달 {gap:.0f}만원 부족", resultColor="red"),
        beat("bars", 5.0, [[0, f"*20년* 부어야 {PEN_20Y:.0f}만원"], [2.8, "(2025년 7월 기준)"]],
             vertical=True, unit="만원", dec=1, hl=1, items=[
                 dict(label="10~19년 가입", value=PEN_10_19),
                 dict(label="20년 이상", value=PEN_20Y),
                 dict(label="최고 수령자", value=PEN_MAX)]),
        beat("gauge", 5.0, f"적정 생활비의 *{r20 * 100:.0f}%*", label="20년 넘게 부어도", value=PEN_20Y, dec=1,
             max=LIV_OK, unit="만원", left="0원", right=f"적정 {LIV_OK:g}만원",
             sub=f"적정 생활비의 *{r20 * 100:.0f}%*", react="think"),
        beat("calc", 5.0, f"부부도 *{gap2:.0f}만원* 부족", rows=[
            f"부부 적정 생활비 *{LIV_OK2:g}만원*",
            f"둘 다 평균 {PEN_AVG:.0f}만원씩 = {2 * PEN_AVG:.0f}만원",
        ], result=f"월 {gap2:.0f}만원 부족"),
        hook("big", 4.5, f"*{born % 100:02d}년생*이 65세 되는 해", label="국민연금 기금 바닥 전망",
             prefix=str(FUND_45)[:2], value=FUND_45 % 100, unit="년", count=1.0, color="red",
             sub=f"수익률 4.5% 가정 · 5.5%면 {FUND_55}년", tag=f"개혁 전엔 {FUND_OLD}년", tagColor="blue",
             react="shock", **{"from": FUND_OLD % 100}),
        beat("text", 5.0, "결국 *운용 수익률* 싸움", size=70, lines=[
            f"개혁 전 *{FUND_OLD}년*", f"수익률 4.5%면 *{FUND_45}년*", f"수익률 5.5%면 *{FUND_55}년*"]),
        beat("text", 4.5, "내 노후는 *내가*", size=76, lines=["국민연금 + 퇴직연금", "+ 개인연금", "*연금 3층* 쌓기"],
             react="point"),
    ]
    return build([f"국민연금 평균 월 *{PEN_AVG:.0f}만원*", "최소 생활비의 ~절반~"], beats,
                 ask("당신의 노후 대비는?", "국민연금\n믿는다", "따로\n투자한다"),
                 source="자료: 국민연금공단(2026.3)·국민연금연구원(2025.12)\n"
                        "OECD 한눈에 보는 연금 2025·보건복지부", flags=["kr"])


# ================================================================ 2) 출산율
BIRTH_1970 = 100.7    # 만 명, 1970년 출생아 약 100만 7천 명 (통계청, 전북일보·키드뉴스 인용)
BIRTH_2025 = 25.43    # 만 명, 2025년 출생아 25만 4,300명 (국가데이터처 2025 출생통계 확정, 2026.8.26)
# 합계출산율 (통계청·국가데이터처 발표를 언론 보도로 확인한 해만, 사이는 직선 연결)
TFR = [(1970, 4.53), (1983, 2.06), (1984, 1.74), (1995, 1.63), (1998, 1.46), (2001, 1.30), (2002, 1.18),
       (2005, 1.08), (2011, 1.24), (2012, 1.30), (2013, 1.19), (2014, 1.21), (2015, 1.24), (2017, 1.05),
       (2018, 0.98), (2022, 0.78), (2023, 0.72), (2024, 0.75), (2025, 0.80)]
TFR_26_JAN = 0.99     # 2026년 1월 (국가데이터처 인구동향, 한국경제 2026.3.25)
TFR_26_Q2 = 0.88      # 2026년 2분기 (파이낸셜뉴스·노컷뉴스 2026.8.26)
UP_MONTHS = 24        # 출생아 연속 증가 개월 수, 2026년 6월까지 (같은 보도)
TFR_OECD = 1.43       # OECD 평균 (경향신문 2026.2.25)
TFR_TW = 0.695        # 대만 2025년, 사상 최저 (대만 내정부, SBS Biz·헤럴드경제)
POP_2022, POP_2072 = 5167, 3622    # 만 명, 통계청 장래인구추계 2022~2072 중위 (2023.12)
WORK_2022, WORK_2072 = 3674, 1658  # 만 명, 생산연령인구 15~64세 (같은 추계)
OLD_2072 = 47.7       # %, 65세 이상 비중 (같은 추계)
MED_2072 = 63.4       # 세, 중위연령 (같은 추계)
DEP_2072 = 118.5      # 명, 총부양비 = 생산연령 100명당 부양 인구 (같은 추계)
YEAR_LIKE_2072 = 1977  # 2072년 인구가 비슷한 해 (통계청 발표)


def birth() -> dict:
    tfr = dict(TFR)
    now = tfr[2025]
    share = BIRTH_2025 / BIRTH_1970
    frac = _hu(1 / share)                    # 'n분의 1'
    kids = 100 * now / 2                     # 부모 100명 → 자녀 (출산율 그대로 가정)
    grand = 100 * (now / 2) ** 2             # → 손주
    lost = 1 - grand / 100
    loss = POP_2022 - POP_2072
    work_r = WORK_2072 / WORK_2022
    k_old = _hu(OLD_2072 / 10)
    line = dict(series=[dict(label="합계출산율", color="yel", unit="명", dec=2, data=[[x, v] for x, v in TFR])],
                x0=1968.5, x1=2026.5, xticks=[1970, 1990, 2010, 2025], dec=2,
                ctitle="합계출산율 (여성 1명당 아이 수) · ^점선 = 인구 유지선 2.1명^",
                ref=dict(y=2.1, text="", color="green"))
    beats = [
        hook("vs", 3.5, f"아기가 *{frac}분의 1*로", vertical=True, react="shock",
             a=dict(label="1970년 태어난 아기", value=BIRTH_1970, dec=1, unit="만 명"),
             b=dict(label="2025년", value=round(BIRTH_2025, 1), dec=1, unit="만 명", color="red"),
             result=f"{frac}분의 1로"),
        hook("calc", 3.4, f"*{now:.1f}명*이 계속되면", rows=["부모 100명", f"→ 자녀 {kids:.0f}명", f"→ 손주 {grand:.0f}명"],
             result=f"{lost * 100:.0f}% 감소", react="shock"),
        hook("big", 3.3, "*OECD 꼴찌*", label="합계출산율 역대 최저 (2023년)", value=tfr[2023], dec=2, unit="명",
             color="red", sub=f"1970년엔 *{tfr[1970]}명*", tag="OECD 유일 0명대", react="sad"),
        beat("line", 5.8, [[0, "유지선 *2.1명* 아래로"], [3.4, "*2018년* 1명 붕괴"]], chart="tfr", **line,
             marks=[dict(x=2018, text=f"{tfr[2018]}명\n첫 0명대", color="red")], react="sad"),
        beat("bars", 3.7, f"OECD 평균의 *{now / TFR_OECD * 100:.0f}%*", vertical=True, unit="명", dec=2, hl=0, items=[
            dict(label="한국 (2025)", value=now, icon="kr", color="red"),
            dict(label="OECD 평균", value=TFR_OECD, icon="🌐")]),
        hook("big", 4.5, f"*{loss:,}만 명* 사라진다", label="2072년 인구 (통계청 중위 추계)", value=POP_2072,
             unit="만 명", color="red", sub=f"2022년 {POP_2022:,}만 명 → *{YEAR_LIKE_2072}년 수준*", react="shock"),
        beat("people", 4.6, "국민 *절반*이 노인", n=10, k=k_old, icon="🧓", label=f"2072년 65세 이상 *{OLD_2072}%*"),
        beat("vs", 4.8, "*일할 사람* 절반 이하",
             a=dict(label="일할 사람 2022", value=WORK_2022, unit="만 명", icon="👷"),
             b=dict(label="2072년", value=WORK_2072, unit="만 명", icon="👷", color="red"),
             result=f"{work_r * 100:.0f}%로 줄어", resultColor="red"),
        beat("big", 5.0, f"*중간 나이*가 {int(MED_2072)}세", label="2072년 중위연령", value=MED_2072, dec=1, unit="세",
             sub=f"일하는 100명이 *{DEP_2072}명* 부양", react="think"),
        hook("big", 4.4, "근데 *반전*", label="2026년 1월 합계출산율", value=TFR_26_JAN, dec=2, unit="명",
             color="green", sub=f"출생아 *{UP_MONTHS}개월 연속* 증가", react="happy", say="오!"),
        beat("bars", 4.8, "*반등*이 이어진다", vertical=True, unit="명", dec=2, hl=3, items=[
            dict(label="2023", value=tfr[2023]), dict(label="2024", value=tfr[2024]),
            dict(label="2025", value=tfr[2025]), dict(label="'26 2분기", value=TFR_26_Q2, color="green")]),
        beat("vs", 4.2, "이제 *대만*이 더 낮다", react="think",
             a=dict(label="대만 2025", value=TFR_TW, dec=3, unit="명", icon="tw", color="red"),
             b=dict(label="한국 2025", value=now, dec=2, unit="명", icon="kr"),
             result="대만이 더 낮아졌다"),
    ]
    return build([f"1970년 아기 *{int(BIRTH_1970)}만 명*", f"작년엔 ~{int(BIRTH_2025)}만 명~"], beats,
                 ask("출산율, 1명대\n회복할까?", "회복\n한다", "못\n한다"),
                 source="자료: 국가데이터처 출생통계(2026.8)·인구동향(2026.6)\n"
                        "통계청 장래인구추계(2023.12)·대만 내정부", flags=["kr", "tw"])


# ================================================================ 3) 사교육비 → S&P500
HAG_TOTAL = 27.5       # 조원, 2025 초중고 사교육비 총액 (교육부·국가데이터처 2026.3.12)
HAG_TOTAL_CHG = -5.7   # %, 전년(29조 2천억) 대비, 5년 만에 감소 (같은 발표)
HAG_PART = 60.4        # 만원, 사교육 참여 학생 1인당 월평균 (역대 최고, 처음 60만원 돌파)
HAG_ALL = 45.8         # 만원, 전체 학생 1인당 월평균
HAG_RATE = 75.7        # %, 사교육 참여율
HAG_LEVEL = [("초", 51.2, 72), ("중", 63.2, 36), ("고", 79.3, 36)]   # 참여 학생 월평균(만원) · 초1~고3 개월 수
HAG_SEOUL = 80.3       # 만원, 서울 참여 학생 월평균


@lru_cache(maxsize=1)
def _spx_fx():
    import pandas as pd
    spx = pd.read_csv(datasets.fetch("spx_monthly.csv", max_age_hours=24 * 365), parse_dates=["Date"]).set_index("Date")["SP500"]
    spx = spx[spx > 0]
    fx = pd.read_csv(datasets.fetch("fx_daily.csv", max_age_hours=24 * 365), parse_dates=["Date"])
    fx = fx[fx["Country"] == "South Korea"].set_index("Date")["Exchange rate"].astype(float)
    return spx, fx.resample("MS").mean().dropna()


def _dca(amounts: list[float]) -> dict:
    """매달 amounts[i] 원을 그달 환율로 달러로 바꿔 그달 S&P500 월평균에 삼 (배당·세금·수수료 제외).
    끝 달 = S&P500 과 환율이 모두 있는 마지막 달, 그달 값으로 원화 평가."""
    import pandas as pd
    spx, fxm = _spx_fx()
    end = min(spx.index[-1], fxm.index[-1])
    idx = pd.date_range(end - pd.DateOffset(months=len(amounts) - 1), end, freq="MS")
    units = paid = 0.0
    xs, vals, paids = [], [], []
    for m, amt in zip(idx, amounts):
        units += amt / fxm[m] / spx[m]
        paid += amt
        xs.append(round(m.year + (m.month - 1) / 12, 4))
        vals.append(units * spx[m] * fxm[m])
        paids.append(paid)
    return dict(idx=list(idx), x=xs, val=vals, paid=paids, final=vals[-1], total=paid)


def _dips(d: dict, n: int = 2, gap_months: int = 12) -> list[tuple]:
    """평가액이 직전 최고점 대비 가장 많이 빠진 달 n개 (서로 gap_months 이상 떨어진 것)."""
    peak, dd = 0.0, []
    for i, v in enumerate(d["val"]):
        peak = max(peak, v)
        dd.append((v / peak - 1, i))
    out: list[tuple] = []
    for r, i in sorted(dd):
        if r >= 0:
            break
        if all(abs(i - j) >= gap_months for _, j in out):
            out.append((r, i))
        if len(out) == n:
            break
    return sorted(out, key=lambda p: p[1])


def hagwon() -> dict:
    sched = [man * 1e4 for _, man, n in HAG_LEVEL for _ in range(n)]
    total12 = sum(sched)
    d = _dca(sched)
    seoul = _dca([HAG_SEOUL * 1e4] * len(sched))
    alls = _dca([HAG_ALL * 1e4] * len(sched))
    mult = d["final"] / d["total"]
    eok = d["final"] / 1e8
    s_eok = seoul["final"] / 1e8
    lv = {k: man for k, man, _ in HAG_LEVEL}
    rows = [f"{k} {man:g}만 × {n}개월 = {man * n:,.0f}만" for k, man, n in HAG_LEVEL]
    yrs = len(sched) // 12
    marks = []
    for r, i in _dips(d, n=1):                    # 가장 크게 빠진 달 하나만 표시 (상자가 선을 가리지 않게)
        m = d["idx"][i]
        marks.append(dict(x=d["x"][i], text=f"{m.year}년 {m.month}월\n{r * 100:.0f}%", color="red"))
    s0, s1 = d["idx"][0], d["idx"][-1]
    line = dict(series=[dict(color="yel", unit="만원", data=[[x, _hu(v / 1e4)] for x, v in zip(d["x"], d["val"])]),
                        dict(color="blue", unit="만원", data=[[x, _hu(p / 1e4)] for x, p in zip(d["x"], d["paid"])])],
                x0=d["x"][0] - 0.15, x1=d["x"][-1] + 0.15, xticks=[2015, 2018, 2021, 2024],
                ctitle="*S&P500 평가액* vs ^낸 돈^ (만원)")
    lo, hi = min(m for _, m, _ in HAG_LEVEL), max(m for _, m, _ in HAG_LEVEL)
    beats = [
        hook("vs", 3.6, f"넣었다면 *{eok:.1f}억*", vertical=True, react="shock",
             a=dict(label=f"초1~고3 학원비 {yrs}년", value=_hu(total12 / 1e4), unit="만원"),
             b=dict(label="매달 S&P500에 넣었다면", value=round(eok, 1), dec=1, unit="억원", color="yel"),
             result=f"원금의 {mult:.1f}배", resultColor="green"),
        hook("big", 3.4, f"학원비 *매달 {HAG_PART:.0f}만원*", label="학원 다니는 학생 1인당 (월평균)", value=HAG_PART,
             dec=1, unit="만원", sub="2025년 · *역대 최고*", tag=f"처음 {int(HAG_PART // 10 * 10)}만원 돌파", react="shock"),
        hook("bars", 3.6, f"고등학생은 *월 {lv['고']:.0f}만원*", vertical=True, unit="만원", dec=1, hl=2, react="sad",
             items=[dict(label="초등", value=lv["초"]), dict(label="중등", value=lv["중"]),
                    dict(label="고등", value=lv["고"], color="red")]),
        beat("vs", 4.4, f"서울은 *월 {HAG_SEOUL:.0f}만원*",
             a=dict(label="서울", value=HAG_SEOUL, dec=1, unit="만원", icon="🏙️", color="yel"),
             b=dict(label="전국 평균", value=HAG_PART, dec=1, unit="만원", icon="🗺️"),
             result=f"+{HAG_SEOUL - HAG_PART:.1f}만원"),
        beat("calc", 5.4, f"*{yrs}년 합계*를 계산하면", rows=rows, result=f"{yrs}년 {total12 / 1e4:,.0f}만원", stagger=0.6,
             react="think"),
        hook("big", 4.4, f"1년 *{HAG_TOTAL}조원*", label="2025년 사교육비 총액", value=HAG_TOTAL, dec=1, unit="조원",
             color="red", sub=f"학생이 줄어 5년 만에 감소 ({HAG_TOTAL_CHG}%)", react="shock"),
        beat("line", 7.0, [[0, "중간에 *폭락*도 있었지만"], [4.4, f"결국 *{mult:.1f}배*"]], chart="dca", **line,
             marks=marks, react="think"),
        beat("vs", 4.6, f"원금의 *{mult:.1f}배*", react="happy",
             a=dict(label="낸 돈", value=_hu(d["total"] / 1e4), unit="만원", icon="💸"),
             b=dict(label="S&P500 평가액", value=_hu(d["final"] / 1e4), unit="만원", icon="📈", color="yel"),
             result=f"×{mult:.1f}배"),
        beat("gauge", 4.2, f"참여율 *{HAG_RATE}%*", label="사교육 받는 학생 비율", value=HAG_RATE, dec=1, max=100,
             unit="%", left="0%", right="100%", sub=f"*4명 중 {_hu(HAG_RATE / 25)}명*이 학원"),
        hook("big", 4.6, f"*서울은 {s_eok:.1f}억*", label=f"서울 평균(월 {HAG_SEOUL}만원)이라면", value=round(s_eok, 1),
             dec=1, unit="억원", color="yel", sub=f"낸 돈 {_won(seoul['total'])}", react="shock", say="헐"),
        beat("bars", 5.4, "넣은 만큼 *복리*로", hl=2, labW=300, unit="억", dec=1, items=[
            dict(label="전체 학생 평균", sub=f"월 {HAG_ALL}만원", value=alls["final"] / 1e8, vtext=f"{alls['final'] / 1e8:.1f}억"),
            dict(label="학원 다니는 학생", sub=f"월 {lo:.0f}~{hi:.0f}만원", value=d["final"] / 1e8, vtext=f"{eok:.1f}억"),
            dict(label="서울 학원생", sub=f"월 {HAG_SEOUL}만원", value=seoul["final"] / 1e8, vtext=f"{s_eok:.1f}억",
                 color="yel")]),
        beat("text", 4.0, "선택은 *부모 몫*", size=72, lines=["학원비가 나쁜 게 아니라", f"*{yrs}년*이 만든 차이"], react="point"),
    ]
    data = build([f"학원비 {yrs}년 {total12 / 1e4:,.0f}만원", f"미국 주식이면 {eok:.1f}억"], beats,
                 ask("당신이라면?", "학원\n보낸다", "그 돈\n투자한다"),
                 source=f"자료: 교육부·국가데이터처 2025 사교육비 조사 · 가상 계산\n"
                        f"S&P500 월평균(배당 제외)·원달러 월평균 환율, {s0.year}.{s0.month}~{s1.year}.{s1.month}",
                 flags=[])
    data["calc"] = dict(paid=d["total"], final=d["final"], mult=mult, seoul_paid=seoul["total"], seoul_final=seoul["final"],
                        all_paid=alls["total"], all_final=alls["final"], start=f"{s0:%Y-%m}", end=f"{s1:%Y-%m}")
    return data


# ================================================================ 4) 자영업 폐업
CLOSE = {2019: 922_159, 2022: 867_292, 2023: 986_487, 2024: 1_008_282}
# ↑ 폐업 신고 사업자(개인+법인) — 국세청 국세통계 (2025.7.6 발표, 세계일보·SBS Biz·이투데이)
SLUMP_N, SLUMP_P = 506_198, 50.2   # 2024 폐업 사유 '사업 부진' 명, % (2010년 이후 처음 50% 초과)
CLOSE_RATE = 9.04      # %, 2024 폐업률
SHOP_FOOD = 45         # %, 폐업자 중 소매·음식점 비중 (약 45%, 같은 보도)
LONG5, LONG5_P = 317_406, 32.5     # 2025 5년 이상 버티다 폐업, 폐업자 중 % (국세청 2026.7.6, 파이낸셜뉴스·헤럴드경제)
FOOD5 = 41_659         # 곳, 2025 5년 이상 음식점 폐업 (2007년 이후 최다)
NEW_VS_CLOSE = 83.5    # %, 2025 신규 사업자 대비 폐업자 (2013년 이후 12년 만에 최고)
SLUMP_P_2025 = 50.4    # %, 2025 '사업 부진' 비중 (2009년 이후 최고)
SELF = [("한국", 23.2, "kr"), ("OECD 평균", 15.6, "🌐"), ("일본", 9.5, "jp"), ("미국", 6.0, "us")]
# ↑ 자영업자 비중 2023 (한국은행 2025.5 보고서·OECD, 구미신문 / 미국은 목회데이터연구소 넘버스 289호)
SOLO = 424.1           # 만 명, 고용원 없는 자영업자 2025년 8월 (국가데이터처, 경향신문·파이낸셜뉴스 2025.11.5)
NONWAGE = 22.6         # %, 취업자 중 비임금근로자 2025년 8월 (역대 최저, 같은 발표)


def jayoung() -> dict:
    n24 = CLOSE[2024]
    per_day = n24 / 365
    per_hour = per_day / 24
    per_min = per_hour / 60
    one_in = 100 / CLOSE_RATE
    kr, jp = SELF[0][1], SELF[2][1]
    inc = (n24 - CLOSE[2022]) / 1e4
    k_self = _hu(NONWAGE / 10)
    beats = [
        hook("big", 3.5, f"하루 *{per_day:,.0f}명* 문 닫았다", icon="🏪", label="2024년 하루 평균 폐업",
             value=_hu(per_day), unit="명", color="red", sub=f"1년 *{n24 / 1e4:.1f}만 명*", react="shock"),
        hook("calc", 3.5, f"*1분에 {_hu(per_min)}명*꼴", rows=[f"{n24:,}명 ÷ 365일", f"= 하루 {per_day:,.0f}명",
                                                             f"= 한 시간 {per_hour:.0f}명"],
             result=f"1분에 {per_min:.1f}명", react="shock"),
        hook("bars", 3.5, f"일본의 *{kr / jp:.1f}배*", unit="%", dec=1, hl=0, react="sad",
             items=[dict(label=n, value=v, icon=ic) for n, v, ic in SELF]),
        beat("people", 4.5, f"나 홀로 사장 *{SOLO:.0f}만 명*", n=10, k=k_self, icon="🧑", hlIcon="🧑‍🍳",
             label=f"일하는 10명 중 *{k_self}명 넘게*"),
        beat("bars", 4.6, f"2년 새 *{inc:.0f}만 명* 늘었다", vertical=True, unit="만 명", dec=1, hl=len(CLOSE) - 1,
             react="think", items=[dict(label=str(y), value=v / 1e4, color="red" if y == 2024 else None)
                                   for y, v in CLOSE.items()]),
        hook("big", 4.4, "*절반은 장사가 안 돼서*", label="폐업 이유 1위 '사업 부진'", value=SLUMP_P, dec=1, unit="%",
             color="red", sub=f"{SLUMP_N:,}명 · 2010년 이후 처음 절반 넘어", react="sad"),
        beat("gauge", 4.6, f"*소매·음식점* {SHOP_FOOD}%", label="폐업자 중 소매·음식점", value=SHOP_FOOD, max=100,
             unit="%", color="orange", left="0%", right="100%", sub="*거의 절반*"),
        beat("big", 4.8, f"*{_hu(one_in)}곳 중 1곳* 사라졌다", label="폐업률 (2024)", value=CLOSE_RATE, dec=2, unit="%",
             sub=f"운영 중인 사업자 *{_hu(one_in)}곳 중 1곳*"),
        beat("vs", 4.8, f"*100곳 열면 {_hu(NEW_VS_CLOSE)}곳* 닫아", react="think",
             a=dict(label="새로 연 가게", value=100, unit="곳", icon="🆕"),
             b=dict(label="문 닫은 가게", value=NEW_VS_CLOSE, dec=1, unit="곳", icon="🔒", color="red"),
             result="12년 만에 최고 (2025)", resultColor="red"),
        hook("big", 4.4, "*베테랑 사장님*도 못 버텼다", label="5년 넘게 버티다 폐업 (2025)", value=round(LONG5 / 1e4, 1),
             dec=1, unit="만 명", color="red", sub=f"2005년 이후 최다 · 폐업자의 *{LONG5_P}%*", react="shock"),
        beat("big", 5.0, "*단골집*도 사라진다", icon="🍜", label="5년 넘은 음식점 폐업 (2025)", value=FOOD5, unit="곳",
             sub="2007년 이후 최다", react="sad"),
        beat("text", 4.4, "*갈수록* 장사가 안 된다", size=74, react="think",
             lines=["2025년 폐업 이유", f"'사업 부진' *{SLUMP_P_2025}%*", "2009년 이후 최고"]),
    ]
    return build([f"하루 *{per_day:,.0f}명*이", "가게 문을 닫는다"], beats,
                 ask("당신의 선택은?", "그래도\n창업", "월급이\n최고"),
                 source="자료: 국세청 국세통계(2025.7·2026.7)·한국은행·OECD(2023)\n"
                        "국가데이터처 경제활동인구조사(2025.8)", flags=["kr", "jp", "us"])


# ================================================================ 5) 근로시간
HOURS = [("한국", 1833, "kr"), ("미국", 1800, "us"), ("OECD 평균", 1736, "🌐"),
         ("일본", 1598, "jp"), ("프랑스", 1498, "fr"), ("독일", 1332, "de")]
# ↑ 2025년 취업자 연평균 노동시간 (OECD, 2026.7.5 보도: 헤럴드경제·경기일보·세계일보)
KR_RANK, N_CTRY = 6, 36    # OECD 36개국 중 6위 (같은 보도)
KR_2000 = 2512             # 시간, 2000년 (OECD, 아주경제·전북일보)
PROD_2021, PROD_2024 = 77.0, 72.4   # 1인당 노동생산성, OECD 평균 대비 % (한국경제 2026.1.12)
TARGET_2030 = 1700         # 정부 목표: 2030년까지 1,700시간대 (고용노동부 로드맵)
BUDGET = 9300              # 억원, 실노동시간 단축·주 4.5일제 지원 예산 약 9,300억원 (헤럴드경제·데일리안)
DAY_H = 8                  # 하루 8시간으로 환산


def worktime() -> dict:
    h = {n: v for n, v, _ in HOURS}
    ic = {n: c for n, _, c in HOURS}
    kr, de, jp = h["한국"], h["독일"], h["일본"]
    gap_de = kr - de
    days = gap_de / DAY_H
    cut = KR_2000 - kr
    more = sorted(((n, kr - v) for n, v, _ in HOURS[1:]), key=lambda p: -p[1])
    beats = [
        hook("vs", 3.5, f"독일보다 *{gap_de}시간* 더", react="shock", say="헉",
             a=dict(label="한국", value=kr, unit="시간", icon="kr"),
             b=dict(label="독일", value=de, unit="시간", icon="de", color="blue"),
             result=f"+{gap_de}시간", resultColor="red"),
        hook("calc", 3.4, f"매년 *{days:.0f}일* 더 출근", rows=[f"{gap_de}시간 ÷ 하루 {DAY_H}시간"],
             result=f"약 {days:.0f}일", react="shock"),
        hook("big", 3.3, "그런데 *생산성*은?", label=f"연간 노동시간 · OECD {N_CTRY}개국 중", value=KR_RANK, unit="위",
             count=0, sub="2025년 · 오래 일하는 순", react="think"),
        beat("bars", 5.6, [[0, f"한국 *{kr:,}시간*"], [2.8, f"독일은 *{de:,}시간*"]], unit="시간", hl=0,
             items=[dict(label=n, value=v, icon=c) for n, v, c in HOURS]),
        beat("vs", 3.9, f"일본보다도 *{kr - jp}시간*",
             a=dict(label="한국", value=kr, unit="시간", icon="kr"),
             b=dict(label="일본", value=jp, unit="시간", icon="jp"),
             result=f"+{kr - jp}시간", resultColor="red"),
        hook("big", 4.4, f"오래 일하는데 *{PROD_2024:.0f}%*", label="1인당 노동생산성 (2024)", value=PROD_2024, dec=1,
             unit="%", color="red", sub="OECD 평균 = 100", react="sad"),
        beat("vs", 4.6, "생산성은 *4년째 뒷걸음*", vertical=True,
             a=dict(label="2021년 생산성 (OECD 평균 대비)", value=PROD_2021, unit="%"),
             b=dict(label="2024년", value=PROD_2024, dec=1, unit="%", color="red"),
             result="4년 연속 하락"),
        beat("vs", 4.6, f"그래도 *{cut}시간* 줄었다", react="happy",
             a=dict(label="2000년", value=KR_2000, unit="시간", icon="⏰"),
             b=dict(label="2025년", value=kr, unit="시간", icon="⏰", color="green"),
             result=f"-{cut}시간", resultColor="green"),
        beat("text", 4.6, "한때 *세계 최장* 노동", size=72, lines=["2007년까지 OECD *1위*", "2008년 멕시코에 넘겨"]),
        hook("big", 4.4, "*주 4.5일제* 온다?", label="정부 목표 (2030년)", value=TARGET_2030, unit="시간대",
             color="yel", sub=f"주 4.5일제 지원 약 {BUDGET:,}억원", react="shock"),
        beat("bars", 5.2, "한국이 *더 일한 시간*", unit="시간", prefix="+", hl=0,
             items=[dict(label=n, value=v, icon=ic[n]) for n, v in more]),
        beat("text", 4.4, "답은 *생산성*", size=80, lines=["오래 일한다고", "*더 잘 사는 건*", "아니다"], react="point"),
    ]
    return build(["독일보다 1년에", f"~{gap_de}시간~ 더 일한다"], beats,
                 ask("주 4.5일제,\n당신은?", "찬성\n덜 일하자", "반대\n월급 줄면 싫다"),
                 source="자료: OECD 연간 노동시간(2025, 2026.7 보도)\n"
                        "한국경제(OECD 노동생산성 2024)·고용노동부", flags=["kr", "us", "jp", "fr", "de"])


PRESETS = {
    "s_pension": ("[S안] 국민연금 평균 월 70만원, 최소 생활비의 딱 절반", lambda: ("sx", pension(), "clean")),
    "s_birth": ("[S안] 부모 100명이 손주 16명, 한국 출산율의 공포", lambda: ("sx", birth(), "clean")),
    "s_hagwon": ("[S안] 학원비 8,816만원, 미국 주식에 넣었으면 2억 2천만원", lambda: ("sx", hagwon(), "clean")),
    "s_jayoung": ("[S안] 하루 2,762명이 가게 문을 닫는다", lambda: ("sx", jayoung(), "clean")),
    "s_worktime": ("[S안] 한국인, 독일보다 1년에 501시간 더 일한다", lambda: ("sx", worktime(), "clean")),
}
