"""4편 월튼 대본 숫자 — 손으로 쓴 숫자 금지(CLAUDE.md 2절). 기준일 2026-12-11(금) 종가·환율.

실행: python scratchpad/walton/numbers.py  → 대본에 쓰는 숫자를 출력하고 assert 로 확인.
출처는 research.md 사실표 번호(F..)로 적음.
"""
from datetime import date

KRW = 1327.7          # F40 2026-12-11 서울 외환시장 주간 종가(15:30)
WMT = 124.17          # F41 2026-12-11 WMT 종가(달러)

# 블룸버그 2025 부자 가문(2025-12-09 순자산 기준) — F01
walton_usd = 513.4e9
walton_krw = walton_usd * KRW
assert 680e12 <= walton_krw < 685e12, walton_krw          # "약 680조 원"

# 샘 월튼 나이 — 1918-03-29 생 (F02)
born = date(1918, 3, 29)
def age(d: date) -> int:
    return d.year - born.year - ((d.month, d.day) < (born.month, born.day))
assert age(date(1945, 9, 1)) == 27          # 뉴포트 인수
assert age(date(1950, 5, 9)) == 32          # 벤턴빌 이사
assert age(date(1962, 7, 2)) == 44          # 첫 월마트

# 1953년 맏아들 롭(1944-10-28 생) 나이 — F12
assert 1953 - 1944 - 1 in (8, 9)            # 1953년 중 8~9살 → 대본은 '아홉 살 무렵'이 아니라 '여덟아홉 살'로 쓸지 F12 원문 따라 정함

# 1970 공모 100주 (F09: 공모가 16.50달러, 100주 → 2024-02 분할 뒤 614,400주)
ipo_cost = 100 * 16.50
assert ipo_cost == 1650
shares_now = 614_400
assert shares_now == 100 * 2**11 * 3        # 2대1 분할 11번 + 3대1 1번
value_usd = shares_now * WMT
value_krw = value_usd * KRW
assert 1_010e8 < value_krw < 1_016e8, value_krw   # "약 1,000억 원" (배당 제외)
multiple = value_usd / ipo_cost
assert 46_000 < multiple < 46_300, multiple       # 약 4만 6천 배

# 가문 보유 지분 (F45: 2026 위임장 설명서, 기준일 2026-04-10)
we = 3_002_673_393; trust = 513_524_456
assert we + trust == 3_516_197_849
family_usd = (we + trust) * WMT
assert 435e9 < family_usd < 438e9, family_usd     # 약 4,370억 달러

# 한국: 1998 매장 4곳 → 2006 16곳, 매각가 8,250억 원 (F20, F27)
assert 16 - 4 == 12
per_store = 8250e8 / 16
assert 515e8 < per_store < 516e8                  # 매장당 약 516억 원

# 월마트 한국 체류 기간 1998-07 → 2006-05
assert 2006 - 1998 == 8

if __name__ == "__main__":
    print(f"월튼 재산 {walton_krw/1e12:,.1f}조 원 (5,134억 달러 × {KRW})")
    print(f"1970 공모 100주 {ipo_cost:,.0f}달러 → {shares_now:,}주 × {WMT} = {value_usd/1e6:,.1f}백만 달러 = {value_krw/1e8:,.0f}억 원 ({multiple:,.0f}배)")
    print(f"가문 지분 {(we+trust)/1e8:,.2f}억 주 → {family_usd/1e9:,.0f}억 달러")
    print(f"매장당 매각가 {per_store/1e8:,.1f}억 원")
