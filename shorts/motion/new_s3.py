"""S안 작업자 C: 서울 집값(s_pir) · 상위 1%(s_top1) · 가계빚(s_hhdebt) · 예금 이자(s_deposit) · 샤넬백(s_chanel).

숫자는 WebSearch 로 확인한 공식 통계·주요 언론 값을 출처 주석과 함께 상수로 두고,
배수·연수·1인당 같은 값은 모두 아래 함수에서 계산한다 (손으로 쓴 계산값 없음).
"""

from __future__ import annotations

from .new_s import ask, beat, build, hook


def won(x: float) -> str:
    """원 → '16억 739만원' / '3,951만원'."""
    x = round(x)
    eok, rest = divmod(x, 100_000_000)
    man = round(rest / 10_000)
    if man >= 10_000:
        eok, man = eok + 1, 0
    if eok and man:
        return f"{eok:,}억 {man:,}만원"
    if eok:
        return f"{eok:,}억원"
    return f"{man:,}만원"


def manw(x: float) -> str:
    """원 → '375만원' (만원 단위 반올림)."""
    return f"{round(x / 1e4):,}만원"


# ================================================================ 공통: 서울 아파트 · 월급
# KB부동산 월간 주택가격동향 — 서울 아파트 평균 매매가격 (원)
SEOUL_APT = {
    "2019-09": 840_510_000,      # SBS Biz·MTN 2020.9.28 (전년 동월 8억 4,051만원)
    "2020-09": 1_003_120_000,    # 첫 10억 돌파 — SBS Biz·MTN 2020.9.28
    "2025-07": 1_405_720_000,    # 첫 14억 — 헤럴드경제 2026.8.23 기사 내 추이
    "2025-12": 1_508_100_000,    # 첫 15억 — 헤럴드경제 2025.12.27
    "2026-08": 1_607_390_000,    # 첫 16억 (조사기준일 8/10) — 헤럴드경제·파이낸셜뉴스(연합) 2026.8.23
}
GANGNAM11_2026 = 1_990_160_000   # 2026.8 강남 11개구 평균 — 같은 기사
GANGBUK14_2026 = 1_181_290_000   # 2026.8 강북 14개구 평균 — 같은 기사
# 임금근로일자리 월평균 소득(세전, 원) — 통계청 2019년 결과(2021.2.24), 국가데이터처 2024년 결과(2026.2.23)
WAGE_AVG = {2019: 3_090_000, 2024: 3_750_000}
WAGE_MED = {2019: 2_340_000, 2024: 2_880_000}
# KB아파트담보대출PIR 2026년 1분기 서울 — KB Think 2026.6.15
KB_PIR_SEOUL = 10.2
KB_PIR_INCOME = 91_490_000


# ================================================================ s_pir: 서울 아파트 vs 월급
def pir() -> dict:
    p19, p20, p257, p2512, p26 = (SEOUL_APT[k] for k in ("2019-09", "2020-09", "2025-07", "2025-12", "2026-08"))
    yr_avg = 12 * WAGE_AVG[2024]
    yr_med = 12 * WAGE_MED[2024]
    y_avg = p26 / yr_avg                         # 평균 월급 다 모으면 몇 년
    y_med = p26 / yr_med
    y19 = p19 / (12 * WAGE_AVG[2019])           # 2019년엔 몇 년
    y_gn = GANGNAM11_2026 / yr_avg
    rise = p26 - p19                             # 7년간 오른 값
    y_rise = rise / yr_avg
    y_half = p26 / (yr_avg / 2)                  # 월급 절반 저축
    apt_pct = (p26 / p19 - 1) * 100
    wage_pct = (WAGE_AVG[2024] / WAGE_AVG[2019] - 1) * 100
    med_y, med_m = int(y_med), round((y_med % 1) * 12)
    eok = lambda v: round(v / 1e8, 1)            # noqa: E731

    beats = [
        hook("vs", 3.5, f"숨만 쉬고 *{y_avg:.1f}년*", vertical=True,
             a=dict(label="서울 아파트 평균 (2026.8)", value=round(p26 / 1e8, 2), dec=2, unit="억원"),
             b=dict(label=f"평균 월급 {manw(WAGE_AVG[2024])} 다 모으면", value=round(y_avg, 1), dec=1, unit="년",
                    color="red"),
             result="한 푼도 안 쓰고"),
        hook("big", 3.5, f"중간 월급이면 *{med_y}년 {med_m}개월*", label=f"중위 월급 {manw(WAGE_MED[2024])}이면",
             value=round(y_med, 1), dec=1, unit="년", color="red", sub="임금근로자 딱 가운데 월급", react="sad"),
        hook("big", 3.5, f"강남은 *{y_gn:.0f}년*", label="강남 11개구 아파트라면", value=round(y_gn, 1), dec=1,
             unit="년", sub=f"평균 {won(GANGNAM11_2026)}", react="shock", say="헐"),
        beat("bars", 4.5, f"7년 만에 *{p26 / p19:.1f}배*", vertical=True, unit="억", dec=1, hl=4,
             items=[dict(label="2019.9", value=eok(p19)), dict(label="2020.9", value=eok(p20)),
                    dict(label="2025.7", value=eok(p257)), dict(label="2025.12", value=eok(p2512)),
                    dict(label="2026.8", value=eok(p26))]),
        beat("vs", 4.5, f"월급은 ~{wage_pct:.0f}%~ 올랐다",
             a=dict(label="서울 아파트", value=round(apt_pct), unit="%", icon="🏢", sub="2019.9 → 2026.8", prefix="+"),
             b=dict(label="평균 월급", value=round(wage_pct), unit="%", icon="💵", sub="2019 → 2024", prefix="+",
                    color="red"),
             result=f"집값이 {apt_pct / wage_pct:.1f}배 빨랐다", react="sad"),
        hook("vs", 4.5, f"7년 사이 *{y_avg - y19:.0f}년* 늘었다", vertical=True,
             a=dict(label="2019년 9월엔", value=round(y19, 1), dec=1, unit="년"),
             b=dict(label="2026년 8월엔", value=round(y_avg, 1), dec=1, unit="년", color="red"),
             result=f"+{y_avg - y19:.1f}년", react="shock"),
        beat("bars", 4.5, f"강남 *{eok(GANGNAM11_2026)}억*, 강북 {eok(GANGBUK14_2026)}억", vertical=True, unit="억",
             dec=1, hl=0, items=[dict(label="강남 11개구", value=eok(GANGNAM11_2026)),
                              dict(label="서울 평균", value=eok(p26)),
                              dict(label="강북 14개구", value=eok(GANGBUK14_2026))]),
        beat("calc", 4.5, "계산해 보면 *이렇다*", rows=[
            f"월급 {manw(WAGE_AVG[2024])} × 12달",
            f"= 연 {manw(yr_avg)}",
            f"{won(p26)} ÷ {manw(yr_avg)}",
        ], result=f"{y_avg:.1f}년", react="think"),
        beat("text", 5.5, f"가구소득 다 모아도 *{KB_PIR_SEOUL:.0f}년*", size=72,
             lines=["대출받아 집 산 가구 기준", f"KB PIR *{KB_PIR_SEOUL}배*", f"가구소득 {manw(KB_PIR_INCOME)}"]),
        hook("big", 4.5, f"오른 값만 *연봉 {y_rise:.0f}년치*", label="7년 동안 오른 집값", value=round(rise / 1e8, 2),
             dec=2, unit="억", color="red", sub=f"{won(p19)} → {won(p26)}", react="shock", say="실화?"),
        beat("gauge", 4.5, f"반만 모으면 *{y_half:.0f}년*", label="월급 절반만 저축하면", value=round(y_half, 1), dec=1,
             max=100, unit="년", left="0년", right="100년", sub="이자·집값 변동은 빼고 계산", react="sad"),
        beat("text", 4.5, "답은 *대출*과 *시간*?", lines=["월급만으론 *불가능*", "결국 대출 + 시간 싸움"],
             react="think"),
    ]
    return build([f"서울 아파트 평균 {p26 // 100_000_000}억", f"월급 다 모아도 *{y_avg:.0f}년*"], beats,
                 ask("서울 집, 당신은?", "지금이라도\n산다", "서울은\n포기"),
                 source="자료: KB부동산 월간 주택가격동향 (2019.9~2026.8)\n"
                        "국가데이터처 임금근로일자리 소득 · KB PIR (2026.1분기)", flags=["kr"])


# ================================================================ s_top1: 상위 1% 커트라인
# NH투자증권 100세시대연구소 THE100리포트 121호(2026.4) — 2025 가계금융복지조사 마이크로데이터 (2025.3 말 기준, 억원)
TOP_CUT = {"1": 34.8, "0.5": 47.4, "0.1": 97.1}
TOP1_PREV = 33.0                 # 전년(2024.3 말) 상위 1% 기준선
TOP1_MEAN = 60.8                 # 상위 1% 가구 평균 순자산
# THE100리포트 125호 '상위 1% 부자가구 보고서Ⅱ'(2026.6) — 한경비즈니스·다음뉴스 2026.6.9
TOP1_AGE = [("39세 이하", 13.1), ("40대", 32.0), ("50대", 34.5), ("60대 이상", 44.9)]
TOP1_REGION = {"수도권": 44.8, "비수도권": 22.5}
# 국가데이터처·한국은행·금감원 2025 가계금융복지조사 (2025.12.4 발표, 2025.3 말 기준)
HH_NET_MEAN = 471_440_000        # 가구 평균 순자산 (+5.0%) — 파이낸셜뉴스·뉴시스
HH_NET_GROWTH = 5.0
TOP10_MEAN = 2_171_220_000       # 순자산 상위 10% 가구 평균 (+1억 7,606만원, +8.8%) — 한국경제 2025.12.4
TOP10_GROWTH = 8.8
GINI_NET, GINI_DELTA = 0.625, 0.014   # 순자산 지니계수 ('자산 불평등 최대') — 뉴시스 2025.12.4


def top1() -> dict:
    c1, c05, c01 = TOP_CUT["1"], TOP_CUT["0.5"], TOP_CUT["0.1"]
    avg = HH_NET_MEAN / 1e8
    ratio = c1 / avg
    up = c1 - TOP1_PREV
    up_pct = (c1 / TOP1_PREV - 1) * 100
    reg_x = TOP1_REGION["수도권"] / TOP1_REGION["비수도권"]
    top10_x = TOP10_MEAN / HH_NET_MEAN
    young = TOP1_AGE[0][1]

    beats = [
        hook("vs", 3.5, f"평균 가구의 *{ratio:.1f}배*",
             a=dict(label="평균 가구", value=round(avg, 2), dec=2, unit="억", icon="🏠"),
             b=dict(label="상위 1% 커트라인", value=c1, dec=1, unit="억", icon="👑", color="yel"),
             result=f"{ratio:.1f}배"),
        hook("big", 3.5, f"0.1%는 ~{c01:.0f}억~", label="상위 0.1% 커트라인", value=c01, dec=1, unit="억",
             color="red", sub=f"상위 1%의 {c01 / c1:.1f}배", react="shock"),
        hook("big", 3.5, f"30대는 *{young:.0f}억*이면 1%", label="39세 이하는", value=young, dec=1, unit="억",
             color="yel", sub="이것만 있어도 상위 1%", react="shock", say="헐"),
        beat("bars", 4.5, "위로 갈수록 *껑충*", vertical=True, unit="억", dec=1, hl=1,
             items=[dict(label="평균 가구", value=round(avg, 1)), dict(label="상위 1%", value=c1),
                    dict(label="상위 0.5%", value=c05), dict(label="상위 0.1%", value=c01)]),
        beat("bars", 4.5, "나이 들수록 *높아진다*", vertical=True, unit="억", dec=1, hl=0,
             items=[dict(label=k, value=v) for k, v in TOP1_AGE], react="think"),
        hook("vs", 4.5, f"수도권은 *{reg_x:.0f}배* 필요",
             a=dict(label="수도권", value=TOP1_REGION["수도권"], dec=1, unit="억", icon="🏙️", color="yel"),
             b=dict(label="비수도권", value=TOP1_REGION["비수도권"], dec=1, unit="억", icon="🌾"),
             result=f"{reg_x:.1f}배 차이", react="shock"),
        beat("big", 4.5, f"1년 새 *{up:.1f}억* 올랐다", label="1년 새 오른 커트라인", value=round(up, 1), dec=1,
             unit="억", sub=f"{TOP1_PREV:.0f}억 → {c1}억 (+{up_pct:.1f}%)", react="sad"),
        beat("big", 4.5, f"1% 평균은 *{TOP1_MEAN}억*", label="상위 1% 가구 평균 순자산", value=TOP1_MEAN, dec=1,
             unit="억", color="yel"),
        beat("calc", 5.5, f"상위 10%도 *{top10_x:.1f}배*", rows=[
            f"상위 10% 평균 {won(TOP10_MEAN)}",
            f"전체 평균 {won(HH_NET_MEAN)}",
        ], result=f"{top10_x:.1f}배 차이"),
        hook("vs", 4.5, "부자가 *더 빨리* 불어난다", vertical=True,
             a=dict(label="전체 가구 순자산 증가율", value=HH_NET_GROWTH, dec=1, unit="%", prefix="+"),
             b=dict(label="상위 10% 증가율", value=TOP10_GROWTH, dec=1, unit="%", prefix="+", color="red"),
             result="1년 새 격차 더 벌어짐", react="shock"),
        beat("gauge", 4.5, "자산 격차 *역대 최대*", label="자산 불평등 (순자산 지니계수)", value=GINI_NET, dec=3,
             max=1, unit="", left="0 = 평등", right="1 = 불평등", sub=f"1년 새 +{GINI_DELTA}", react="sad"),
        beat("text", 4.5, "통장 잔고가 *아니다*", size=74, lines=["순자산 = 집 + 예금 + 주식", "*− 빚*"],
             react="think"),
    ]
    return build(["한국 상위 1% 부자", f"커트라인 *{c1}억*"], beats,
                 ask("상위 1%, 뭐로 갈래?", "부동산", "주식·사업"),
                 source="자료: NH투자증권 THE100리포트 121·125호 (2026)\n"
                        "2025 가계금융복지조사 (2025.3 말 기준, 가구 순자산)", flags=["kr"])


# ================================================================ s_hhdebt: 가계빚 2,000조
# 한국은행 가계신용 잔액 (조원). x = 연도+0.99(연말) / 분기말 위치
HH_CREDIT = [
    (2014.99, 1085.3), (2015.99, 1203.1), (2016.99, 1342.5), (2017.99, 1450.8),   # 뉴시스 2020.2.25 등
    (2018.99, 1536.7), (2019.99, 1600.1),
    (2020.99, 1726.1),            # 2020 말 — 경기일보 2021.2.23
    (2021.99, 1862.1),            # 2021 말 — 이코노미스트 2022.2.22
    (2022.74, 1870.6),            # 2022.9 말 — 생글생글 2022.11
    (2024.99, 1927.3),            # 2024 말 — 통계 공표 이후 최대 당시
    (2025.99, 1978.8),            # 2025 말 — 한국은행 2025년 4분기 가계신용(잠정)
    (2026.24, 1993.1),            # 2026.3 말 — SBS Biz
    (2026.49, 2019.8),            # 2026.6 말, 사상 첫 2천조 — 한국은행 2026년 2분기 가계신용(잠정), SBS Biz·노컷뉴스
]
HH_Q2_INC, HH_Q2_DAYS = 25.9, 91          # 2분기 증가액(4년 9개월 만 최대), 4~6월 일수
HH_LOANS = 1891.3                        # 2026.6 말 가계대출 잔액
POP_2025 = 51_117_378                    # 2025.12.31 주민등록 인구 — 행정안전부 (머니투데이 2026.1.4)
BIS_RATIO_2026Q1 = 85.1                  # BIS GDP 대비 가계부채 — 한국경제 2026.9.16
IIF_RATIO_2021Q2 = 104.2                 # IIF, 37개국 중 1위 — 세계일보 2021.11.15


def hhdebt() -> dict:
    pts = dict(HH_CREDIT)
    total = pts[2026.49]
    pc = total * 1e12 / POP_2025
    fam = pc * 4
    per_day = HH_Q2_INC * 1e12 / HH_Q2_DAYS
    h1 = total - pts[2025.99]
    h1_pc = h1 * 1e12 / POP_2025
    rate1 = HH_LOANS * 0.01
    y2021 = pts[2021.99] - pts[2020.99]
    x14 = total / pts[2014.99]
    pop_man = POP_2025 / 1e4

    series = [{"label": "가계신용", "color": "red", "unit": "조", "data": [[x, v] for x, v in HH_CREDIT]}]
    beats = [
        hook("big", 3.5, f"1인당 *{manw(pc)}*", label="국민 1인당 가계빚", value=round(pc / 1e4), unit="만원",
             icon="kr", sub=f"{total:,.1f}조 ÷ {pop_man:,.0f}만명"),
        hook("big", 3.5, f"우리 집 몫 *{fam / 1e8:.2f}억*", label="4인 가족이면", value=round(fam / 1e8, 2), dec=2,
             unit="억원", sub=won(fam), react="sad"),
        hook("big", 3.5, f"3개월에 *{HH_Q2_INC}조*", label="석 달 만에 늘어난 빚", value=HH_Q2_INC, dec=1,
             unit="조원", color="red", sub="4년 9개월 만에 최대 (2026년 2분기)", react="shock", say="헐"),
        beat("line", 5.0, f"2014년 말의 *{x14:.1f}배*", chart="hh", series=series, x0=2014.6, x1=2026.8,
             xticks=[2015, 2020, 2025], ctitle="가계신용 잔액 (한국은행, 조원)",
             ref={"y": 2000, "x": 2026.3, "text": "2,000조", "color": "yel"},
             marks=[{"x": 2021.99, "text": f"2021년 +{y2021:.0f}조", "color": "red"},
                    {"x": 2026.49, "text": f"{total:,.1f}조", "color": "yel"}]),
        beat("big", 4.5, f"하루 *{per_day / 1e8:,.0f}억*씩", label="하루에 늘어난 빚", value=round(per_day / 1e8),
             unit="억원", sub=f"2026년 4~6월 {HH_Q2_DAYS}일 평균", react="shock"),
        hook("text", 4.5, "범인은 ~빚투~", lines=["이번엔 집이 아니라", "*주식 빚투*"], react="think"),
        beat("gauge", 4.5, f"GDP의 *{BIS_RATIO_2026Q1:.0f}%*가 빚", label="GDP 대비 가계빚 (BIS)",
             value=BIS_RATIO_2026Q1, dec=1, max=100, unit="%", left="0%", right="GDP 100%", sub="2026년 1분기"),
        beat("text", 4.5, "한때 *세계 1위* (IIF)", size=70,
             lines=["2021년엔 빚 > GDP", f"*{IIF_RATIO_2021Q2}%*", "37개국 중 1위"], react="sad"),
        beat("calc", 5.5, f"금리 1%p면 *연 {rate1:.0f}조*", rows=[
            f"가계대출 {HH_LOANS:,.1f}조",
            "× 금리 1%p",
        ], result=f"이자 연 {rate1:.1f}조↑", react="think"),
        hook("big", 4.5, f"올해만 *{h1:.0f}조* 늘었다", label="올해 6개월간 늘어난 빚", value=round(h1, 1), dec=1,
             unit="조원", color="red", sub=f"{pts[2025.99]:,.1f}조 → {total:,.1f}조", react="shock", say="실화?"),
        beat("calc", 4.5, f"반년 새 *1인당 {h1_pc / 1e4:.0f}만원*", rows=[
            f"{h1:.0f}조 ÷ {pop_man:,.0f}만명",
        ], result=f"1인당 {manw(h1_pc)}"),
        beat("text", 4.5, f"1인당 *{manw(pc)}*", lines=["빚 2,000조 시대", "*내 몫*은 얼마?"], react="think"),
    ]
    return build(["한국 가계빚 사상 처음", "*2,000조* 돌파"], beats,
                 ask("여윳돈 생기면?", "빚부터\n갚는다", "투자한다"),
                 source="자료: 한국은행 가계신용 (2014~2026.2분기)\n"
                        "행정안전부 주민등록인구 · BIS · IIF", flags=["kr"])


# ================================================================ s_deposit: 1억 예금 이자
DEP_1998_1Y = 16.0          # 1998.1 은행 1년 정기예금 — 서울신문 1998.1.12
DEP_1998_3_6M = 20.0        # 같은 기사 3~6개월 정기예금
CALL_1998 = 30              # 같은 시기 콜금리 연 30%선
# 은행 예금금리 (%): 1998~2007은 순수저축성예금 1~11월 평균 (한국은행, 디지털타임스 2007 보도),
# 2008.12 이후는 예금은행 신규취급액 저축성수신금리 월별 값 (한국은행 금융기관 가중평균금리)
DEP_RATES = [
    (1998.45, 13.84), (2000.45, 7.12), (2002.45, 4.71), (2004.45, 3.78), (2006.45, 4.34), (2007.45, 5.67),
    (2008.96, 5.58),   # 2008.12 — 이투데이 2009.5
    (2009.29, 2.88),   # 2009.4 (당시 사상 최저) — 같은 기사
    (2010.79, 3.01),   # 2010.10 — 아주경제 2013.5.30 등
    (2012.88, 3.02),   # 2012.11
    (2013.29, 2.75),   # 2013.4 (당시 사상 최저)
    (2014.79, 2.18),   # 2014.10 — 비즈워치 2014.11.27
    (2016.46, 1.44),   # 2016.6 (당시 사상 최저) — 뉴스토마토
    (2019.54, 1.69),   # 2019.7 — 뉴데일리 2019.8.29
    (2020.46, 0.89),   # 2020.6 (1996년 통계 이후 첫 0%대) — 데일리안·파이낸셜뉴스 2020.6.30
    (2022.88, 4.29),   # 2022.11 (2008.12 이후 14년 만 최고) — 경향신문 2022.12.30
    (2026.63, 3.21),   # 2026.8 — 한국은행 2026.9.30 발표 (KDI 경제정보센터)
]
INT_TAX = 15.4              # 이자소득세 (소득세 14% + 지방소득세 1.4%)


def deposit() -> dict:
    r = dict(DEP_RATES)
    now, r2020, r2008, r2022, r1998avg = r[2026.63], r[2020.46], r[2008.96], r[2022.88], r[1998.45]
    P = 1e8
    i98 = P * DEP_1998_1Y / 100
    i_now = P * now / 100
    i20 = P * r2020 / 100
    after = i_now * (1 - INT_TAX / 100)
    need = i98 / (now / 100)                     # 1998년 이자를 지금 받으려면
    live = 300e4 * 12 / (now / 100)              # 이자로 월 300만원 (예시)
    m100 = 100e4 * 12 / (now / 100)              # 이자로 월 100만원
    ratio = i98 / i_now
    bars = [("98.1", DEP_1998_1Y), ("08.12", r2008), ("20.6", r2020), ("22.11", r2022), ("26.8", now)]

    series = [{"label": "예금금리", "color": "yel", "unit": "%", "dec": 2, "data": [[x, v] for x, v in DEP_RATES]}]
    beats = [
        hook("vs", 3.5, "1억 맡기면 *1년 이자*", vertical=True,
             a=dict(label=f"1998년 1월 · 연 {DEP_1998_1Y:.0f}%", value=round(i98 / 1e4), unit="만원"),
             b=dict(label=f"2026년 8월 · 연 {now}%", value=round(i_now / 1e4), unit="만원", color="red"),
             result=f"{ratio:.0f}분의 1"),
        hook("big", 3.5, f"한 달 이자 *{i20 / 12 / 1e4:.1f}만원*", label=f"2020년 6월 · 연 {r2020}%",
             value=round(i20 / 1e4), unit="만원", color="red", sub="통계 작성 이후 첫 0%대", react="shock", say="헐"),
        hook("big", 3.5, f"6개월만 맡겨도 *{DEP_1998_3_6M:.0f}%*", label="1998년 1월 3~6개월 예금",
             value=DEP_1998_3_6M, unit="%", color="yel", sub=f"콜금리는 연 {CALL_1998}%선", react="shock"),
        beat("line", 5.0, "금리는 *내리막*", chart="dep", series=series, x0=1997.6, x1=2027.2,
             xticks=[2000, 2010, 2020], ctitle="은행 예금금리 (한국은행, %)",
             marks=[{"x": 1998.45, "text": f"IMF {r1998avg}%", "color": "yel", "below": False},
                    {"x": 2020.46, "color": "red"},
                    {"x": 2026.63, "text": f"지금 {now}%", "color": "yel"}]),
        beat("bars", 4.0, "1억의 *1년 이자*", vertical=True, hl=0,
             items=[dict(label=k, value=round(P * v / 100 / 1e4), vtext=manw(P * v / 100)) for k, v in bars]),
        hook("big", 4.5, f"지금은 *{need / 1e8:.0f}억* 맡겨야", label=f"1998년 이자 {manw(i98)} 받으려면",
             value=round(need / 1e8, 2), dec=2, unit="억원", color="red", sub=f"지금 금리 {now}%로 계산",
             react="shock"),
        beat("big", 4.5, f"세후 *{manw(after)}*", label=f"세금 {INT_TAX}% 떼면", value=round(after / 1e4, 1), dec=1,
             unit="만원", sub=f"{manw(i_now)} → {after / 1e4:.1f}만원", react="sad"),
        beat("vs", 4.5, "반짝 *4%대*도 끝", vertical=True,
             a=dict(label="2022년 11월 · 14년 만에 최고", value=r2022, dec=2, unit="%"),
             b=dict(label="2026년 8월", value=now, dec=2, unit="%", color="red")),
        beat("bars", 5.5, "위기 때마다 *요동*", unit="%", dec=2, hl=3, labW=300,
             items=[dict(label="IMF 1998 평균", value=r1998avg), dict(label="금융위기 08.12", value=r2008),
                    dict(label="코로나 20.6", value=r2020), dict(label="지금 26.8", value=now)]),
        hook("big", 4.5, f"*{live / 1e8:.0f}억* 있어야 이자 생활", label="이자로 월 300만원 받으려면",
             value=round(live / 1e8, 1), dec=1, unit="억원", color="red", sub=f"연 3,600만원 ÷ {now}%",
             react="shock", say="헉"),
        beat("calc", 4.5, f"월 100만원엔 *{m100 / 1e8:.1f}억*", rows=[
            "매달 이자 100만원 받으려면",
            f"연 1,200만원 ÷ {now}%",
        ], result=won(m100)),
        beat("text", 4.5, "이자 생활자는 *옛말*", lines=["이자로 먹고살던 시대", "*끝났다*"], react="think"),
    ]
    return build(["1억 맡기면 1년 이자", f"1998년엔 *{manw(i98)}*"], beats,
                 ask("목돈 1억 생기면?", "예금\n(안전)", "투자\n(수익)"),
                 source="자료: 서울신문 1998.1.12 · 한국은행 금융기관 가중평균금리\n"
                        "세전 단리 · 1998~2007년은 순수저축성예금 평균", flags=["kr"])


# ================================================================ s_chanel: 샤넬백 7년 만에 2.6배
# 샤넬 클래식 플랩백 미디엄(11.12) 국내 판매가 (만원), x = 연도 + 월 위치
CHANEL_MED = [
    (2019.83, 715),     # 2019.11 — '올들어 3번째 인상…클래식 미디엄 1200만원 넘었다'(2022.8) 보도의 2019.11 가격
    (2021.45, 864),     # 2021.7 인상 직전 — 쿠키뉴스 2021.7.1
    (2021.5, 971),      # 2021.7 — 쿠키뉴스 2021.7.1
    (2021.83, 1124),    # 2021.11 — 메디게이트뉴스 2022.3.3 (3월 인상 전 가격)
    (2022.17, 1180),    # 2022.3.3 — 메디게이트뉴스
    (2022.58, 1239),    # 2022.8 — 인사이트
    (2022.83, 1316),    # 2022.11 — 인사이트
    (2025.95, 1666),    # 2025년 말 — 경향신문 2026.1.13 (인상 전)
    (2026.04, 1790),    # 2026.1.13 — 경향신문
    (2026.54, 1880),    # 2026.7 — 파이낸셜뉴스 2026.7.14
]
CHANEL_MONTHS = 80                  # 2019.11 → 2026.7
CHANEL_MAXI_2026 = (1892, 2033)     # 클래식 맥시 2026.1.13 인상 전/후 — 경향신문 2026.1.13
CHANEL_RAISES_2021 = 4              # 2021년 2·7·9·11월 — 메디게이트뉴스 2022.3.3
DEPOSIT_NOW = 3.21                  # 예금은행 저축성수신금리 2026.8 (한국은행)


def chanel() -> dict:
    p = dict(CHANEL_MED)
    p0, p1 = p[2019.83], p[2026.54]
    x = p1 / p0
    cagr = x ** (12 / CHANEL_MONTHS) - 1
    up26 = p1 - p[2025.95]
    jump = p[2021.83] - p[2021.5]
    jump_pct = (p[2021.83] / p[2021.5] - 1) * 100
    apt_x = SEOUL_APT["2026-08"] / SEOUL_APT["2019-09"]
    wage_x = WAGE_AVG[2024] / WAGE_AVG[2019]
    mo_now = p1 * 1e4 / WAGE_AVG[2024]
    mo19 = p0 * 1e4 / WAGE_AVG[2019]
    mo_med = p1 * 1e4 / WAGE_MED[2024]
    years = round(CHANEL_MONTHS / 12)

    series = [{"label": "클래식 미디엄", "color": "yel", "unit": "만원", "data": [[a, v] for a, v in CHANEL_MED]}]
    beats = [
        hook("vs", 3.5, f"가방 하나 *{p1:,}만원*", vertical=True,
             a=dict(label="2019년 11월", value=p0, unit="만원"),
             b=dict(label="2026년 7월", value=p1, unit="만원", color="yel"),
             result=f"+{p1 - p0:,}만원"),
        hook("bars", 3.5, "*서울 아파트*보다 더 올랐다", vertical=True, unit="배", dec=1, hl=0,
             items=[dict(label="샤넬백", value=round(x, 2)), dict(label="서울 아파트", value=round(apt_x, 2)),
                    dict(label="평균 월급", value=round(wage_x, 2))], react="shock"),
        hook("big", 3.5, f"월급 *{mo_now:.0f}달치*", label=f"평균 월급 {manw(WAGE_AVG[2024])}으로",
             value=round(mo_now, 1), dec=1, unit="개월", color="red", sub=f"2019년엔 {mo19:.1f}개월",
             react="shock", say="헐"),
        beat("line", 5.0, "인상, 또 *인상*", chart="ch", series=series, x0=2019.5, x1=2026.8,
             xticks=[2020, 2022, 2024, 2026], ctitle="클래식 미디엄 국내 판매가 (만원)",
             marks=[{"x": 2019.83, "text": f"{p0:,}만원", "color": "yel", "below": False},
                    {"x": 2022.83, "text": f"{p[2022.83]:,}만원", "color": "red"},
                    {"x": 2026.54, "text": f"{p1:,}만원", "color": "yel"}]),
        beat("text", 4.0, "2·7·9·11월 *인상*", lines=["2021년 한 해에만", f"*{CHANEL_RAISES_2021}번* 인상"],
             react="think"),
        hook("big", 4.5, f"올해만 *{up26}만원*", label="2026년에만 오른 값", value=up26, unit="만원", color="red",
             sub=f"{p[2025.95]:,}만원 → {p1:,}만원 · 두 번 인상", react="shock"),
        beat("big", 4.5, f"한 번에 *{jump}만원*", label="2021년 11월 한 번에", value=jump, unit="만원",
             sub=f"{p[2021.5]:,}만원 → {p[2021.83]:,}만원 (+{jump_pct:.1f}%)", react="sad"),
        beat("calc", 4.5, f"중간 월급이면 *{mo_med:.1f}달*", rows=[
            f"{p1:,}만원 ÷ 중위 월급 {manw(WAGE_MED[2024])}",
        ], result=f"{mo_med:.1f}개월"),
        beat("big", 5.5, f"맥시는 *{CHANEL_MAXI_2026[1] // 1000}천만원* 돌파", label="더 큰 클래식 맥시는",
             value=CHANEL_MAXI_2026[1], unit="만원", color="yel",
             sub=f"2026년 1월 {CHANEL_MAXI_2026[0]:,}만원 → {CHANEL_MAXI_2026[1]:,}만원", react="shock"),
        hook("big", 4.5, f"매년 *{cagr * 100:.1f}%*씩", label="연평균 가격 상승률", value=round(cagr * 100, 1), dec=1,
             unit="%", color="yel", sub=f"예금 금리 {DEPOSIT_NOW}%의 약 {cagr * 100 / DEPOSIT_NOW:.0f}배",
             react="shock", say="실화?"),
        beat("vs", 4.5, f"2019년엔 ~{mo19:.1f}달~이면 됐다", vertical=True,
             a=dict(label="2019년 · 평균 월급으로", value=round(mo19, 1), dec=1, unit="개월"),
             b=dict(label="2026년 · 평균 월급으로", value=round(mo_now, 1), dec=1, unit="개월", color="red"),
             result=f"{mo_now / mo19:.1f}배 더 일해야", react="sad"),
        beat("text", 4.5, "샤넬코리아 *본사 방침*", size=66,
             lines=["가격 결정권은 *브랜드*에", "환율·원가 오르면 또 인상"], react="think"),
    ]
    return build([f"샤넬백 {years}년 만에", f"*{x:.1f}배* 올랐다"], beats,
                 ask("샤넬백, 당신이라면?", "그래도\n산다", "절대\n안 산다"),
                 source="자료: 샤넬코리아 판매가 언론 보도 (2019~2026)\n"
                        "KB부동산 · 국가데이터처 임금근로일자리 소득", flags=["kr"])


PRESETS = {
    "s_pir": ("[S안] 서울 아파트 평균 16억, 월급 다 모아도 36년", lambda: ("sx", pir(), "clean")),
    "s_top1": ("[S안] 한국 상위 1% 부자 커트라인 34.8억", lambda: ("sx", top1(), "clean")),
    "s_hhdebt": ("[S안] 한국 가계빚 사상 첫 2,000조 돌파", lambda: ("sx", hhdebt(), "clean")),
    "s_deposit": ("[S안] 1998년엔 1억 이자 1,600만원, 지금은 321만원", lambda: ("sx", deposit(), "clean")),
    "s_chanel": ("[S안] 샤넬백 7년 만에 2.6배, 서울 아파트보다 더 올랐다", lambda: ("sx", chanel(), "clean")),
}
