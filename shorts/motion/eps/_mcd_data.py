"""맥도날드 롱폼 숫자 (모두 공개 자료에서 그대로 옮기고, 영상에 쓰는 값은 여기서 계산).

출처: McDonald's Corporation Form 10-K, 2025 회계연도 (2025.12.31 기준, SEC 공시)
  - Revenues from franchised restaurants: Rents 10,442 · Royalties 6,018 · Initial fees 88 (백만 달러)
  - Company-owned and operated sales 9,690 · Other revenues 647 · Total revenues 26,885
  - Systemwide restaurants at year end 45,356 (franchised 43,317), 약 95% 가맹점
  - "the Company owned approximately 56% of the land and approximately 80% of the buildings for restaurants
     in its consolidated markets"
  - Systemwide sales $139.4 billion · Franchised sales 129,675 (그중 conventional franchised 93,761)
  - Future gross minimum rent payments due under existing conventional franchise arrangements: total 31,451
  - 가맹 계약은 보통 20년, 끝나면 땅·건물은 회사가 계속 쥠 (Franchise Arrangements 주석)
"""

from __future__ import annotations

# ---- 10-K 원자료 (백만 달러)
RENTS, ROYALTIES, INITIAL_FEES = 10_442, 6_018, 88
FRANCHISED_REV = 16_548
COMPANY_SALES, OTHER_REV, TOTAL_REV = 9_690, 647, 26_885
STORES, FRANCHISED_STORES = 45_356, 43_317
LAND_PCT, BUILDING_PCT = 56, 80
SYSTEMWIDE_SALES_B = 139.4
FRANCHISED_SALES, CONVENTIONAL_SALES = 129_675, 93_761
MIN_RENT_FUTURE = 31_451
TERM_YEARS = 20

assert RENTS + ROYALTIES + INITIAL_FEES == FRANCHISED_REV
assert FRANCHISED_REV + COMPANY_SALES + OTHER_REV == TOTAL_REV


def eok_usd(million: float) -> int:
    """백만 달러 → 억 달러 (반올림). 10,442 → 104"""
    return round(million / 100)


RENT_EOK = eok_usd(RENTS)                     # 104억 달러
ROYALTY_EOK = eok_usd(ROYALTIES)              # 60억 달러
TOTAL_EOK = eok_usd(TOTAL_REV)                # 269억 달러
MIN_RENT_EOK = eok_usd(MIN_RENT_FUTURE)       # 315억 달러
RENT_X = round(RENTS / ROYALTIES, 1)          # 1.7배
RENT_SHARE = round(RENTS / TOTAL_REV * 100)   # 39% (전체 매출 중 월세)
RENT_OF_FR = round(RENTS / FRANCHISED_REV * 100)          # 63% (가맹점에서 받는 돈 중 월세)
RENT_OF_SALES = round(RENTS / CONVENTIONAL_SALES * 100)   # 11% (일반 가맹점 매출 대비 월세, 평균)
FR_PCT = 95                                               # 10-K 문구 그대로 "approximately 95%" (43,317/45,356 = 95.5%)
assert 95 <= FRANCHISED_STORES / STORES * 100 < 96
assert (RENT_EOK, ROYALTY_EOK, TOTAL_EOK, RENT_X, RENT_SHARE, RENT_OF_FR, RENT_OF_SALES, FR_PCT) == \
    (104, 60, 269, 1.7, 39, 63, 11, 95), (RENT_EOK, ROYALTY_EOK, TOTAL_EOK, RENT_X, RENT_SHARE, RENT_OF_FR, RENT_OF_SALES, FR_PCT)
