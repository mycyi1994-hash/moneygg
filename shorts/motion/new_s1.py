"""S안 '요즘 쇼츠' — 작업자 A 5편: 불닭·K방산·K뷰티·코스피·서학개미.

숫자는 모두 2026-10-17 기준 웹 검색으로 확인한 값 (출처 주석). 비율·배수·1인당 값은 여기서 계산.
비트 틀(5편 공통): 0 / 3.5 / 7.0초 훅 3번 → 19.5초 훅 → 39.0초 훅 → 48초 반전 → 53초 댓글 질문 (총 59.5초).
"""

from __future__ import annotations

from datetime import date

from .new_s import ask, beat, build, hook, rev


def _yr(y: int, m: int, d: int) -> float:
    """날짜 → 연도 소수 (그래프 x 축)."""
    n = (date(y + 1, 1, 1) - date(y, 1, 1)).days
    return round(y + (date(y, m, d) - date(y, 1, 1)).days / n, 4)


# ================================================================ 1. 불닭·K라면
# 관세청 수출입통계 라면 연간 수출액 (천 달러). 2025년은 관세청 잠정 15억2,100만 달러(+21.8%, 경향·연합 2026.1.12)
RAMEN_K = {2016: 290366, 2017: 380991, 2018: 413094, 2019: 466996, 2020: 603574,
           2021: 674403, 2022: 765413, 2023: 952403, 2024: 1248385, 2025: 1520861}
RAMEN_CN_2025, RAMEN_CN_UP = 3.85, 47.9          # 억 달러, % — 2025년 최대 시장 중국 (관세청, 경향신문 2026.1)
RAMEN_H1_2026, RAMEN_H1_UP = 9.354, 27.9         # 억 달러, % — 2026년 상반기 (aT, CEO스코어데일리·머니투데이 2026.7.6)
RAMEN_GOAL_2026 = 20                             # 억 달러 — 업계 '사상 첫 20억 달러 도전' (머니투데이 2026.7.6)
BULDAK_CUM = 100                                 # 억 개 — 2026.5월 말 누적 (삼양식품 발표, 경향·디지털데일리 2026.6.5)
BULDAK_CUM_SALES = 7                             # 조원 이상 — 누적 매출 (같은 보도)
BULDAK_PER_YEAR = 20                             # 억 개 — 연간 판매 (같은 보도)
WORLD_POP = 80                                   # 억 명 — 2022년 11월 80억 돌파 (UN)
SY_REV_2025, SY_OP_2025, SY_OP_UP = 23518, 5239, 52.1   # 억원·억원·% — 2025 연결 잠정 (2026.1.29 공시)
SY_Q2_REV, SY_Q2_OVERSEAS = 7703, 6458           # 억원 — 2026년 2분기 매출·해외 매출 (2026.8.14 공시)
SY_MCAP = [("24년 5월", 2.45), ("25년 4월", 7.05), ("25년 6월", 10.05), ("26년 8월", 9.57)]
# 조원 — 농심 추월(파이낸셜뉴스 2024.6.18) / 7.05조(아주경제 2025.4.17) / 첫 10조 133.4만원(SBS Biz 2025.6) / 127만원(한화투자증권 2026.8.18)
SY_HIGH, SY_AUG14 = 163, 127                     # 만원 — 52주 최고가 / 2026.8.14 종가 (한화투자증권 2026.8.18)


def buldak() -> dict:
    ex = {y: v / 1e5 for y, v in RAMEN_K.items()}             # 천 달러 → 억 달러
    grow = ex[2025] / ex[2016]
    overseas = SY_Q2_OVERSEAS / SY_Q2_REV * 100
    mcap_x = SY_MCAP[2][1] / SY_MCAP[0][1]
    goal_pct = RAMEN_H1_2026 / RAMEN_GOAL_2026 * 100
    drop = (SY_AUG14 / SY_HIGH - 1) * 100
    series = [{"label": "라면 수출", "color": "yel", "unit": "억 달러", "dec": 1,
               "data": [[y, round(v, 2)] for y, v in ex.items()]}]
    beats = [
        hook("big", 3.5, f"*불닭 {BULDAK_CUM}억 개* 팔렸다", value=BULDAK_CUM, unit="억 개", icon="🍜",
             label="불닭 누적 판매", sub="2026년 5월 · 출시 14년 만", react="shock"),
        hook("vs", 3.5, "세계 인구보다 *더 팔렸다*",
             a=dict(label="세계 인구", value=WORLD_POP, unit="억 명", icon="🌏"),
             b=dict(label="불닭 판매", value=BULDAK_CUM, unit="억 개", icon="🍜", color="yel"),
             result="지구인 1명당 1개 넘게", react="shock"),
        hook("big", 4.0, "주가 *100만원* 넘었다", value=100, unit="만원", label="라면 회사 삼양식품 주가",
             icon="kr", sub="2025.5.16 첫 종가 100만원 · '황제주'", tag="황제주 등극", tagColor="red", react="proud"),
        beat("line", 4.5, f"라면 수출 *9년 새 {grow:.0f}배*", series=series, x0=2015.7, x1=2025.3,
             xticks=[2016, 2019, 2022, 2025], ctitle="한국 라면 수출 (억 달러, 관세청)",
             marks=[{"x": 2025, "text": f"{ex[2025]:.1f}억 달러\n역대 최대", "color": "yel"}], react="happy"),
        beat("big", 4.0, f"누적 매출 *{BULDAK_CUM_SALES}조원* 넘었다", value=BULDAK_CUM_SALES, unit="조원+",
             label="불닭 누적 매출", sub=f"지금도 1년에 약 {BULDAK_PER_YEAR}억 개", color="yel"),
        hook("big", 4.5, f"매출 *{overseas:.0f}%*가 해외", value=round(overseas), unit="%",
             label="삼양식품 매출 중 해외 (2026년 2분기)", sub=f"해외에서만 {SY_Q2_OVERSEAS:,}억원 · 분기 첫 6천억",
             color="yel", react="proud"),
        beat("calc", 4.5, "*역대 최대* 실적", rows=[
            "2023년 매출 *첫 1조원*",
            f"2025년 매출 *{SY_REV_2025 // 10000}조 {SY_REV_2025 % 10000:,}억*",
            f"영업이익 *{SY_OP_2025:,}억* (+{SY_OP_UP:.0f}%)",
        ], result="2년 만에 *2조* 돌파", resultSize=96, react="happy"),
        beat("bars", 5.0, [[0, f"시총 *{SY_MCAP[0][1]:.1f}조 → {SY_MCAP[2][1]:.0f}조*"],
                           [2.5, f"1년 새 *{mcap_x:.0f}배*"]], vertical=True, hl=2,
             items=[{"label": lab, "value": v, "vtext": f"{v:g}조"} for lab, v in SY_MCAP]),
        beat("big", 5.5, [[0, "1위 시장은 *중국*"], [2.8, f"1년 새 *+{RAMEN_CN_UP}%*"]],
             value=RAMEN_CN_2025, dec=2, unit="억 달러", icon="cn", label="라면 수출 1위 나라 (2025)",
             sub=f"중국 · 전년보다 +{RAMEN_CN_UP}%"),
        hook("big", 4.5, f"올해 *{RAMEN_GOAL_2026}억 달러* 도전", value=round(RAMEN_H1_2026, 2), dec=2, unit="억 달러",
             label="올해 상반기 라면 수출", sub=f"+{RAMEN_H1_UP}% · 반기 사상 최대", color="yel", react="happy"),
        beat("gauge", 4.5, "상반기에 *절반 가까이*", label=f"연 {RAMEN_GOAL_2026}억 달러까지", value=round(goal_pct),
             max=100, unit="%", left="0", right=f"{RAMEN_GOAL_2026}억 달러",
             sub=f"상반기 {RAMEN_H1_2026:.2f}억 달러"),
        beat("text", 5.0, f"주가는 *고점 {drop:.0f}%*", lines=[f"52주 최고 *{SY_HIGH}만원*", f"8월 14일 ~{SY_AUG14}만원~"],
             react="think"),
    ]
    return build(["세계 인구보다 더 팔린", f"불닭 {BULDAK_CUM}억 개"], beats,
                 ask("삼양식품,\n지금 사도 될까?", "지금\n산다", "이미\n늦었다"),
                 source="자료: 관세청·aT 라면 수출, 삼양식품 공시(2025·2026 2분기)\n한화투자증권(2026.8) · 삼양식품 발표(2026.6) · 투자 권유 아님",
                 flags=["kr", "cn"])


# ================================================================ 2. K-방산
SIPRI_2025_RANK, SIPRI_2025_SHARE = 4, 6.0       # 2025년 단년 세계 4위, 점유율 6.0% 역대 최고 (SIPRI 2026.3 자료, 한겨레 2026.4.14)
NATO_SUP = [("미국", "us", 58.0), ("한국", "kr", 8.6), ("이스라엘", "il", 7.7), ("프랑스", "fr", 7.4)]
# % — 2021~25 나토 회원국 무기 수입 공급국 비중 (SIPRI 2026.3.9, 헤럴드경제·뉴시스)
KOR_BUYERS = [("폴란드", "pl", 58.0), ("필리핀", "ph", 18.0), ("UAE", "ae", 9.5)]   # % — 2021~25 한국 무기 수출 상대 (SIPRI 2026.3)
DEF_ORDERS = {2020: 30, 2021: 72.5, 2022: 173, 2023: 135, 2024: 95, 2025: 154.4}
# 억 달러 — 방산 수출 수주액 (방위사업청 발표 인용 보도; 2023·2024는 보도 135억·95억, 2025는 산업연구원 154.4억)
K2_KRW, K2_USD, K2_UNITS = 9, 65, 180            # 조원·억 달러·대 — 폴란드 K2 2차 이행계약 2025.8.1 (업계 추정, 뉴시스·데일리안)
K9_SHARE = 48                                    # % — 세계 자주포 수출 점유율 (SIPRI 2000~2017)
HW_MCAP = [("22년 7월", 2.19), ("25년 4월", 37.19), ("25년 7월", 52.21), ("26년 2월", 61.52)]
# 조원 — 한화에어로스페이스 시총: 2조1,900억(일간스포츠 2022.8.5) / 37조1,942억(2025.4) / 52조2,079억(한경 2025.7) / 61조5,151억(증권사 리포트 2026.2.10)
HW_OP_Q2 = 1.3655                                # 조원 — 2026년 2분기 영업이익 (디지털데일리 2026.7.15 등)


def defense() -> dict:
    hw_x = HW_MCAP[-1][1] / HW_MCAP[0][1]
    ord_x = DEF_ORDERS[2025] / DEF_ORDERS[2020]
    per_tank = K2_KRW * 1e12 / K2_UNITS / 1e8                       # 억원
    dip = (DEF_ORDERS[2024] / DEF_ORDERS[2022] - 1) * 100
    beats = [
        hook("big", 3.5, f"무기 수출 *세계 {SIPRI_2025_RANK}위*", value=SIPRI_2025_RANK, unit="위", icon="kr",
             label="2025년 한국 무기 수출 순위", sub=f"세계 점유율 *{SIPRI_2025_SHARE}%* · 역대 최고", react="proud"),
        hook("big", 3.5, f"회사 몸값 *{hw_x:.0f}배*", value=round(HW_MCAP[-1][1], 1), dec=1, unit="조원",
             label="한화에어로스페이스 시가총액", sub=f"2022년 7월 {HW_MCAP[0][1]:.1f}조 → 2026년 2월",
             tag=f"{hw_x:.0f}배", tagColor="red", react="shock"),
        hook("rank", 4.0, [[0, "*미국 다음이 한국*"], [2.0, "나토가 산 무기 *2위*"]], unit="%", dec=1, hl=1,
             rows=[{"label": n, "icon": f, "value": v, "sub": "2021~25 수입 비중" if i == 0 else None}
                   for i, (n, f, v) in enumerate(NATO_SUP)], react="proud"),
        beat("bars", 4.5, [[0, f"2020년엔 *{DEF_ORDERS[2020]}억 달러*"], [2.2, f"5년 만에 *{ord_x:.0f}배*"]],
             vertical=True, hl=5, items=[{"label": str(y), "value": v, "vtext": f"{v:g}억"} for y, v in DEF_ORDERS.items()]),
        beat("big", 4.0, "단일 수출 *역대 최대*", value=K2_KRW, unit="조원", icon="pl",
             label="폴란드 K2 전차 2차 계약", sub=f"{K2_UNITS}대 · 약 {K2_USD}억 달러 (업계 추정)"),
        hook("calc", 4.5, [[0, f"탱크 1대에 *{per_tank:.0f}억*?"], [2.4, "정비·기술이전 *포함*"]],
             rows=[f"계약 약 *{K2_KRW}조원*", f"÷ K2 전차 *{K2_UNITS}대*"],
             result=f"1대 약 *{per_tank:.0f}억원*", react="shock"),
        beat("big", 4.5, "자주포 *거의 절반*", value=K9_SHARE, unit="%", label="K9 자주포 세계 수출 점유율",
             sub="SIPRI · 2000~2017년 집계", color="yel"),
        beat("text", 5.0, [[0, "이제 *미국*까지"], [2.5, "서유럽 *스페인*도"]], size=72,
             lines=["*미 육군*과 K9 계약", "차륜형 시제품 6문 (2026.8)", "스페인 = *11번째* 수출국"], react="happy"),
        beat("bars", 5.5, [[0, f"시총 *{HW_MCAP[0][1]:.1f}조 → {HW_MCAP[-1][1]:.1f}조*"], [2.8, "*현대차*도 제쳤다"]],
             vertical=True, hl=3, items=[{"label": lab, "value": v, "vtext": f"{v:.1f}조"} for lab, v in HW_MCAP]),
        hook("big", 4.5, f"*석 달에 {HW_OP_Q2:.1f}조* 벌었다", value=round(HW_OP_Q2, 2), dec=2, unit="조원",
             label="한화에어로스페이스 2분기 영업이익", sub="2026년 4~6월 · 석 달 동안", color="green", react="happy"),
        beat("rank", 4.5, f"수출의 *{KOR_BUYERS[0][2]:.0f}%*가 폴란드", unit="%", dec=1, hl=0,
             rows=[{"label": n, "icon": f, "value": v, "sub": "2021~25 한국 무기 수출 비중" if i == 0 else None}
                   for i, (n, f, v) in enumerate(KOR_BUYERS)]),
        beat("text", 5.0, "수주는 *롤러코스터*", size=76,
             lines=[f"2022년 *{DEF_ORDERS[2022]}억 달러*", f"2024년 {DEF_ORDERS[2024]}억 (~{dip:.0f}%~)",
                    f"2025년 {DEF_ORDERS[2025]:.0f}억 *반등*"], react="think"),
    ]
    return build([f"무기 수출 세계 {SIPRI_2025_RANK}위", f"몸값 {hw_x:.0f}배 된 회사"], beats,
                 ask("방산주,\n지금 타도 될까?", "더\n간다", "끝물\n이다"),
                 source="자료: SIPRI(2026.3) · 방위사업청·산업연구원 수주 통계\n한화에어로스페이스 공시·증권사 리포트 · 투자 권유 아님",
                 flags=["kr", "pl", "us", "il", "fr", "ph", "ae"])


# ================================================================ 3. K-뷰티
BEAUTY = {2012: 10, 2021: 92, 2022: 79.5, 2023: 84.6, 2024: 102, 2025: 114}
# 억 달러 — 화장품 수출 (식약처; 2012년은 '처음 10억 달러 돌파', 2025년 114억은 역대 최대 · 식약처 2026.5.22)
WORLD_2025 = [("프랑스", "fr", 243), ("한국", "kr", 114), ("미국", "us", 108)]   # 억 달러 — 2025 세계 화장품 수출 순위 (식약처)
DEST_2025 = [("미국", "us", 22), ("중국", "cn", 20), ("일본", "jp", 11)]        # 억 달러 — 2025 한국 화장품 수출 상대 (식약처)
CN_2021, CN_2025 = 48.8, 20.2                    # 억 달러 — 대중국 수출 (식약처, 코스모닝)
US_IMP_KR, US_IMP_FR = 18, 10                    # 억 달러 — 2025 미국 수입 화장품 (USITC, 헤럴드경제 2026.5.11)
SURPLUS_2025 = 101                               # 억 달러 — 화장품 무역수지 첫 100억 돌파 (식약처)
H1_2026, H1_UP, Q2_2026 = 70, 27.3, 39           # 억 달러·%·억 달러 — 2026 상반기 (식약처 2026.7.7)
SME_H1, SME_UP, SME_EU_UP = 50.7, 30.7, 62.4     # 억 달러·%·% — 중소기업 화장품 수출 2026 상반기 (중소벤처기업부 2026.7)


def beauty() -> dict:
    fr_pct = WORLD_2025[1][2] / WORLD_2025[0][2] * 100
    cn_chg = (CN_2025 / CN_2021 - 1) * 100
    pace = H1_2026 * 2
    beats = [
        hook("big", 3.5, "화장품 수출 *세계 2위*", value=BEAUTY[2025], unit="억 달러", icon="kr",
             label="2025년 한국 화장품 수출", sub="역대 최대 · *세계 2위*", react="proud"),
        hook("vs", 3.5, "미국에서 *프랑스 꺾었다*",
             a=dict(label="한국", value=US_IMP_KR, unit="억 달러", icon="kr", color="yel"),
             b=dict(label="프랑스", value=US_IMP_FR, unit="억 달러", icon="fr"),
             result="미국 수입 화장품 1위 (2025)"),
        hook("rank", 4.0, [[0, "*미국까지* 제쳤다"], [2.0, "세계 수출 *2위* 한국"]], unit="억 달러", hl=1,
             rows=[{"label": n, "icon": f, "value": v, "sub": "2025 화장품 수출" if i == 0 else None}
                   for i, (n, f, v) in enumerate(WORLD_2025)], react="shock"),
        beat("bars", 4.5, [[0, "2012년 *처음 10억*"], [2.2, "13년 새 *10배 넘게*"]], vertical=True, hl=5,
             items=[{"label": str(y), "value": v, "vtext": "10억+" if y == 2012 else f"{v:.0f}억"} for y, v in BEAUTY.items()]),
        beat("vs", 4.0, "중국은 *반토막 이하*", vertical=True,
             a=dict(label="2021년 중국 수출", value=CN_2021, dec=1, unit="억 달러", icon="cn"),
             b=dict(label="2025년", value=CN_2025, dec=1, unit="억 달러", color="red"),
             result=f"{cn_chg:.0f}%", react="sad"),
        hook("rank", 4.5, "1위 시장이 *미국*으로", unit="억 달러", hl=0,
             rows=[{"label": n, "icon": f, "value": v, "sub": "2025 수출 1위 (처음)" if i == 0 else None}
                   for i, (n, f, v) in enumerate(DEST_2025)], react="shock"),
        beat("big", 4.5, f"*{SURPLUS_2025}억 달러* 남겼다", value=SURPLUS_2025, unit="억 달러", color="green",
             label="화장품 무역수지 (2025)", sub="처음으로 100억 달러 흑자", react="happy"),
        beat("big", 5.0, [[0, "올해는 *더 빠르다*"], [2.5, f"2분기만 *{Q2_2026}억 달러*"]], value=H1_2026,
             unit="억 달러", label="2026년 상반기 수출", sub=f"+{H1_UP}% · 상반기 역대 최대", color="yel"),
        beat("big", 5.5, [[0, "주인공은 *중소기업*"], [2.8, f"유럽에서 *+{SME_EU_UP:.0f}%*"]], value=SME_H1, dec=1,
             unit="억 달러", label="중소기업 화장품 수출 (상반기)", sub=f"+{SME_UP}% · 유럽 +{SME_EU_UP}%"),
        hook("gauge", 4.5, "프랑스의 *절반 가까이*", label=f"1위 프랑스({WORLD_2025[0][2]}억 달러)까지",
             value=round(fr_pct), max=100, unit="%", left=f"한국 {WORLD_2025[1][2]}억", right=f"프랑스 {WORLD_2025[0][2]}억",
             react="think"),
        beat("calc", 4.5, f"이 속도면 *{pace}억*", rows=[f"상반기 *{H1_2026}억 달러*", "× 2 (단순 계산)"],
             result=f"*{pace}억 달러* 페이스", resultSize=96),
        beat("text", 5.0, "1년 만에 *한 계단*", lines=["2024년 *세계 3위*", "2025년 *세계 2위*", "다음은 ~1위~?"],
             react="happy"),
    ]
    return build(["프랑스 꺾고 미국 1위", "K뷰티 세계 2위"], beats,
                 ask("K뷰티,\n프랑스 따라잡을까?", "10년 안에\n1위", "2위가\n한계"),
                 source="자료: 식약처 화장품 수출 실적(2026.5·7) · 산업통상부\n미국 국제무역위원회 통계 보도 · 140억은 단순 계산",
                 flags=["kr", "fr", "us", "cn", "jp"])


# ================================================================ 4. 코스피 9천 찍고 5천
KOSPI = [  # 코스피 종가 (한국거래소, 언론 보도 종합)
    (_yr(2024, 12, 30), 2399.49),   # 2024년 마지막 거래일 (연합·뉴스1)
    (_yr(2025, 10, 10), 3610.60),   # 당시 종가 사상 최고 (다음 2025.10.10)
    (_yr(2025, 12, 30), 4214.17),   # 2025년 +75.6% G20·OECD 1위 (헤럴드경제·스마트투데이)
    (_yr(2026, 1, 27), 5084.85),    # 첫 종가 5천 (뉴시스·쿠키뉴스)
    (_yr(2026, 2, 25), 6083.86),    # 첫 6천 (비즈워치·시대일보)
    (_yr(2026, 5, 6), 7384.56),     # 첫 7천, 하루 +6.45% (머니투데이·세계일보)
    (_yr(2026, 5, 26), 8047.51),    # 첫 종가 8천 (미디어워치·비즈워치)
    (_yr(2026, 6, 17), 8864.24),    # (메트로 2026.6.17)
    (_yr(2026, 6, 22), 9114.55),    # 종가 사상 최고 (뉴시스·경향 2026.7.29)
    (_yr(2026, 6, 23), 8203.84),    # 하루 -9.99%, 서킷브레이커 (서울신문 2026.6.23)
    (_yr(2026, 7, 29), 5663.24),    # 7월 월간 -33.2% (뉴스토마토·뉴시스 2026.7.29)
    (_yr(2026, 10, 16), 5668.05),   # +2.05% (머니투데이·한국경제 2026.10.16)
]
KOSPI_JUL = -33.2                                 # % — 7월 월간 등락률, 1990년 이후 최대 (뉴스토마토 2026.7.29)
IMF_OCT97 = -27                                   # % — 1997년 10월 (같은 보도)
JUN23_PT = -910.71                                # 포인트 — 6.23 하락 폭
JUN23_IND, JUN23_FOR = 7.1775, 4.6775             # 조원 — 6.23 개인 순매수 / 외국인 순매도 (서울신문 2026.6.23)
MARGIN_PEAK, MARGIN_JUL = 38.6328, 28.9350        # 조원 — 신용융자 6.24 고점 / 7월 말 (뉴시스 2026.8.4)
FORCED_JUL = 8700                                 # 억원 — 7월 반대매매 누적 (금융투자협회 집계 보도)
TOP_YEARS = [("1987년", 92.6), ("1999년", 82.8), ("2025년", 75.6)]   # % — 역대 연간 상승률 TOP3 (헤럴드경제 2025.12.30)


def kospi() -> dict:
    pts = KOSPI
    v = dict(pts)
    x_peak, x_now = _yr(2026, 6, 22), _yr(2026, 10, 16)
    peak, now, end24, end25 = v[x_peak], v[x_now], v[_yr(2024, 12, 30)], v[_yr(2025, 12, 30)]
    left = 1e8 * now / peak / 1e4                                    # 만원
    since24 = now / end24                                            # 배
    y2025 = (end25 / end24 - 1) * 100
    jul_low = v[_yr(2026, 7, 29)]
    fall = (jul_low / peak - 1) * 100
    need = (peak / now - 1) * 100
    margin_cut = MARGIN_PEAK - MARGIN_JUL
    series = [{"label": "코스피", "color": "yel", "data": [[x, round(y, 2)] for x, y in pts]}]
    x0, x1 = 2024.9, 2026.85
    pk = f"{int(peak):,}"                                            # 9,114 (지수는 소수점 버림 표기)
    ln = dict(series=series, x0=x0, x1=x1, xticks=[2025, 2026], yticks=[3000, 6000],
              ctitle="코스피 (종가, 주요 시점)", ref={"y": round(peak), "x": x_peak, "text": f"사상 최고 {pk}", "color": "red"})
    r = lambda x: rev(ln, x)                                         # noqa: E731
    beats = [
        hook("big", 3.5, f"1억이 *{left:,.0f}만원*", value=round(left), unit="만원", color="red",
             label="코스피 꼭대기(6/22)에 1억 넣었다면", sub=f"{pk} → {int(now):,} (10월 16일)",
             tag=f"{(now / peak - 1) * 100:.1f}%", tagColor="red", react="shock"),
        hook("big", 3.5, "*IMF보다* 더 떨어졌다", value=KOSPI_JUL, dec=1, unit="%", color="red",
             label="코스피 7월 한 달", sub=f"1997년 10월 외환위기 {IMF_OCT97}%보다 더", react="shock"),
        hook("big", 4.0, "하루 만에 *-9.99%*", value=-9.99, dec=2, unit="%", color="red", label="6월 23일 하루",
             sub=f"{JUN23_PT:,.0f}포인트 · 서킷브레이커", react="shock"),
        beat("line", 4.5, [[0, f"2년 전엔 *{int(end24):,}*"], [2.3, f"2025년 *+{y2025:.1f}%*"]], chart="ks", **ln,
             rev0=0.0, rev1=r(_yr(2025, 12, 30)),
             marks=[{"x": _yr(2025, 12, 30), "text": f"2025년\n+{y2025:.1f}%", "color": "yel"}], react="happy"),
        beat("line", 4.0, "올해 *5천 → 9천*", chart="ks", **ln, rev0=r(_yr(2025, 12, 30)), rev1=r(x_peak),
             marks=[{"x": _yr(2026, 1, 27), "text": "첫 5천", "color": "yel", "below": True},
                    {"x": x_peak, "text": f"{pk}\n사상 최고", "color": "yel"}], react="proud"),
        hook("line", 4.5, f"그리고 *4개월 {fall:.0f}%*", chart="ks", **ln, rev0=r(x_peak), rev1=1.0,
             marks=[{"x": _yr(2026, 7, 29), "text": f"7/29 {int(jul_low):,}", "color": "red", "below": True}], react="sad"),
        beat("vs", 4.5, f"개미는 *{JUN23_IND:.0f}조* 샀다",
             a=dict(label="개인", value=round(JUN23_IND, 2), dec=2, unit="조", icon="🙋", color="yel", sub="순매수"),
             b=dict(label="외국인", value=round(JUN23_FOR, 2), dec=2, unit="조", icon="🌐", color="red", sub="순매도"),
             result="6월 23일 폭락한 날"),
        beat("big", 5.0, [[0, f"빚투 *약 {margin_cut:.0f}조* 증발"], [2.5, f"7월 반대매매 *{FORCED_JUL:,}억*"]],
             value=round(MARGIN_JUL, 1), dec=1, unit="조원", label="빚투 (신용융자 잔고)", **{"from": round(MARGIN_PEAK, 1)},
             sub=f"6/24 {MARGIN_PEAK:.1f}조 → 7월 말 {MARGIN_JUL:.1f}조", color="red", react="sad"),
        beat("rank", 5.5, [[0, "2025년은 *역대 3위*"], [2.8, "*역대급 급등* 다음은?"]], hl=2,
             rows=[{"label": y, "value": p, "vtext": f"+{p}%", "sub": "코스피 연간 상승률" if i == 0 else None}
                   for i, (y, p) in enumerate(TOP_YEARS)], react="think"),
        hook("vs", 4.5, f"2년 전 1억은 *{since24:.2f}억*",
             a=dict(label="2024년 말에 1억", value=round(since24, 2), dec=2, unit="억", icon="📈", color="yel"),
             b=dict(label="꼭대기에 1억", value=round(now / peak, 2), dec=2, unit="억", icon="📉", color="red"),
             result="언제 샀느냐가 전부", react="think"),
        beat("big", 4.5, f"지금은 *{int(now):,}*", value=round(now, 2), dec=2, label="10월 16일 코스피", **{"from": round(peak, 2)},
             sub="+2.05% · 외국인 9거래일 만에 순매수"),
        beat("gauge", 5.0, f"고점까지 *+{need:.1f}%* 필요", label=f"사상 최고 {pk}까지", value=int(now),
             max=round(peak), left="0", right=pk, sub=f"다시 가려면 *+{need:.1f}%*", color="red", react="sad"),
    ]
    data = build(["코스피 9천 찍고 5천", f"꼭대기 1억이 {left:,.0f}만원"], beats,
                 ask("지금 코스피,\n어떻게 볼까?", "줍줍\n기회", "더\n떨어진다"),
                 source="자료: 한국거래소 코스피 종가(언론 보도 종합, ~2026.10.16)\n금융투자협회 반대매매·신용융자 · 배당·세금 제외 · 투자 권유 아님",
                 flags=["kr"])
    # 이 편은 0초 '쿵'이 음량 맞춤(loudnorm) 시작부에서 튀어 +2.8 dBTP 가 나와서 첫 타격음만 낮춤 (-1.3 dBTP 확인)
    for e in data["sfx"]:
        if e["t"] == 0.0 and e["type"] == "thud":
            e["gain"] = 0.4
    return data


# ================================================================ 5. 서학개미 268조
US_HOLD = [  # 국내 투자자 미국 주식 보관액 (억 달러, 한국예탁결제원 세이브로 인용 보도)
    (_yr(2025, 12, 31), 1636),      # 2025년 말 (헤럴드경제·매일신문 2026.1.19~20)
    (_yr(2026, 1, 15), 1705),       # 첫 250조 (같은 보도)
    (_yr(2026, 1, 23), 1629),       # (뉴시스 2026.2)
    (_yr(2026, 5, 29), 2041.6),     # 5월 말 (SBS Biz 2026.8)
    (_yr(2026, 6, 2), 2063),        # 사상 최고 (SBS Biz·연합뉴스 2026.10.7)
    (_yr(2026, 6, 30), 1948.5),     # 6월 말 (SBS Biz 2026.8)
    (_yr(2026, 7, 31), 1714.7),     # 7월 말 (같은 보도)
    (_yr(2026, 9, 30), 1942),       # 9월 말 (SBS Biz 2026.10.7)
    (_yr(2026, 10, 5), 2002),       # 4개월 만에 2천억 재돌파 (SBS Biz·연합뉴스 2026.10.7)
]
HOLD_KRW_JO = 268.3025                           # 조원 — 10/5 보관액 보도 환산 (SBS Biz 2026.10.7)
POP_2025 = 51117378                              # 명 — 주민등록인구 2025년 말 (행정안전부 연보 2026.8.25)
TOP3_JAN = [("테슬라", 276), ("엔비디아", 179), ("알파벳", 72)]   # 억 달러 — 2026.1.15 보관액 (헤럴드경제·경향신문 2026.1.19~20)
JAN15_USD, JAN15_KRW = 1705, 251.2448            # 억 달러·조원 — 1/15 총 보관액과 보도 환산 (환율 계산용)
NET_BUY = [("7월", 46.6862), ("8월", 19.6234), ("9월", 10.0128)]   # 억 달러 — 월별 순매수, 6~9월 4개월 연속 (SBS Biz 2026.10.7)


def seohak() -> dict:
    v = dict(US_HOLD)
    per_cap = HOLD_KRW_JO * 1e12 / POP_2025 / 1e4                   # 만원
    fx_jan = JAN15_KRW * 1e12 / (JAN15_USD * 1e8)                    # 원/달러 (보도 환산 기준)
    tesla_jo = TOP3_JAN[0][1] * 1e8 * fx_jan / 1e12
    x_end25, x_now = _yr(2025, 12, 31), _yr(2026, 10, 5)
    ytd = (v[x_now] / v[x_end25] - 1) * 100
    series = [{"label": "보관액", "color": "yel", "unit": "억 달러", "data": [[x, y] for x, y in US_HOLD]}]
    x0, x1 = 2025.95, 2026.82
    ln = dict(series=series, x0=x0, x1=x1, xticks=[], yticks=[1600, 1800, 2000],
              ctitle="미국 주식 보관액 (억 달러, 예탁결제원)")
    r = lambda x: rev(ln, x)                                         # noqa: E731
    x_top, x_jul = _yr(2026, 6, 2), _yr(2026, 7, 31)
    beats = [
        hook("big", 3.5, f"미국 주식 *{HOLD_KRW_JO:.0f}조*", value=round(HOLD_KRW_JO), unit="조원", icon="us",
             label="한국인이 가진 미국 주식", sub=f"{v[x_now]:,.0f}억 달러 · 10월 5일 (예탁결제원)", react="shock"),
        hook("big", 3.5, f"1명당 *{per_cap:.0f}만원*꼴", value=round(per_cap), unit="만원", label="국민 1명당",
             sub=f"주민등록인구 {POP_2025 / 1e4:,.0f}만 명으로 나눔", color="yel"),
        hook("rank", 4.0, "1위는 *테슬라*", unit="억 달러", hl=0, reverse=True,
             rows=[{"label": n, "value": val, "sub": "1월 15일 · 10월에도 1위" if i == 0 else None}
                   for i, (n, val) in enumerate(TOP3_JAN)], react="proud"),
        beat("text", 4.5, "4위가 *3배 레버리지*", lines=["4위는 *SOXL*", "반도체 *3배* 레버리지 ETF"], size=80,
             react="shock"),
        beat("line", 4.0, "6월 2일 *사상 최고*", **ln, rev0=0.0, rev1=r(x_top),
             marks=[{"x": x_top, "text": f"사상 최고\n{v[x_top]:,.0f}억 달러", "color": "yel", "below": True}]),
        hook("text", 4.5, "개미들 *국장 갔다가*", lines=["4~5월 코스피 *8천 돌파*", "미국 주식 팔고 *국장행*"], size=76,
             react="think"),
        beat("line", 4.5, "7월엔 *미국 주식도* 출렁", **ln, rev0=r(x_top), rev1=r(x_jul),
             marks=[{"x": x_jul, "text": f"7월 말\n{v[x_jul]:,.0f}억", "color": "red", "below": True}], react="sad"),
        beat("bars", 5.0, [[0, f"7월에만 *{NET_BUY[0][1]:.1f}억 달러*"], [2.5, "*4개월 연속* 순매수"]], vertical=True, hl=0,
             items=[{"label": m, "value": round(x, 1), "vtext": f"{x:.1f}억"} for m, x in NET_BUY]),
        beat("line", 5.5, [[0, "다시 *2천억 달러*"], [2.8, "4개월 만에 *재돌파*"]], **ln, rev0=r(x_jul), rev1=1.0,
             marks=[{"x": x_now, "text": f"10월 5일\n{v[x_now]:,.0f}억", "color": "yel"}], react="happy"),
        hook("big", 4.5, f"테슬라에만 *{int(tesla_jo)}조* 넘게", value=round(tesla_jo, 1), dec=1, unit="조원",
             label="테슬라 한 종목 (1월 15일)", sub=f"{TOP3_JAN[0][1]}억 달러 · 보도 환율로 환산", color="red", react="shock"),
        beat("vs", 4.5, f"올해만 *+{ytd:.0f}%*", vertical=True,
             a=dict(label="2025년 말", value=v[x_end25], unit="억 달러"),
             b=dict(label="10월 5일", value=v[x_now], unit="억 달러", color="yel"),
             result=f"+{ytd:.0f}%", resultColor="green"),
        beat("text", 5.0, "개미의 선택은 *미장*", lines=["코스피 9,114 → ~5,668~", "미국 증시는 *연일 최고*"], size=76,
             react="think"),
    ]
    return build(["개미가 산 미국 주식", f"{HOLD_KRW_JO:.0f}조, 1위는?"], beats,
                 ask("너의 선택은?", "미장", "국장"),
                 source="자료: 한국예탁결제원 세이브로 보관액 보도(2026.1·10)\n행정안전부 주민등록인구 · 종목별 금액은 1월 15일 기준",
                 flags=["us"])


PRESETS = {
    "s_buldak": ("[S안] 세계 인구보다 많이 팔린 한국 라면, 불닭 100억 개", lambda: ("sx", buldak(), "clean")),
    "s_defense": ("[S안] 한국 무기 수출 세계 4위, 몸값 28배 된 회사", lambda: ("sx", defense(), "clean")),
    "s_beauty": ("[S안] 프랑스 꺾고 미국 1위, 한국 화장품 수출 세계 2위", lambda: ("sx", beauty(), "clean")),
    "s_kospi": ("[S안] 코스피 9천 찍고 5천, 고점 1억이 6,219만원", lambda: ("sx", kospi(), "clean")),
    "s_seohak": ("[S안] 개미들이 미국 주식에 넣은 돈 268조, 1위는 테슬라", lambda: ("sx", seohak(), "clean")),
}
