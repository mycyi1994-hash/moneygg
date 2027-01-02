"""elec 줄거리 기둥 재계산. 요금 단가는 보도 값(02_사실표 F36·F37), 판매단가는 EPSIS CSV."""
import csv, pathlib

rows = [l for l in open(pathlib.Path(__file__).with_name("el_epsis_price.csv"), encoding="utf-8-sig")
        if not l.startswith(('#', '"#'))]
P = {int(r["year"]): (float(r["주택용"]), float(r["산업용"])) for r in csv.DictReader(rows)}
assert all(P[y][1] < P[y][0] for y in range(1973, 2019))            # 46년 내내 산업용이 쌈
assert [y for y in range(1973, 2026) if P[y][1] > P[y][0]] == [2019, 2023, 2024, 2025]
assert round(172.9 - P[2025][0], 2) == 13.93


def pre_tax(k, summer=False, extra=14):
    a, b = (300, 450) if summer else (200, 400)
    base = 910 if k <= a else 1600 if k <= b else 7300
    energy = min(k, a) * 120 + max(0, min(k, b) - a) * 214.6 + max(0, k - b) * 307.3
    return base + energy + k * extra


def bill(k, summer=False, extra=14):
    c = int(pre_tax(k, summer, extra))
    return int((c + round(c * 0.1) + int(c * 0.027 / 10) * 10) / 10) * 10


assert bill(332) == 66010 and bill(419, True) == 77760
assert bill(332, extra=22) - bill(332) == 2990
unit = lambda k, s=False: pre_tax(k, s) / k
first = lambda th, s=False: next(k for k in range(100, 1000) if unit(k, s) > th)
assert (first(181.9), first(172.9), first(181.9, True), first(172.9, True)) == (371, 311, 451, 451)
assert round(unit(332), 1) == 176.4 and round(unit(332, True), 1) == 147.9
year_same = (10 * pre_tax(332) + 2 * pre_tax(332, True)) / (12 * 332)
year_419 = (10 * pre_tax(332) + 2 * pre_tax(419, True)) / (10 * 332 + 2 * 419)
assert round(year_same, 1) == 171.7 and year_same < 172.9
assert round(year_419, 1) == 174.1
print("ok", round(unit(311), 3), round(unit(371), 3), round(year_same, 2), round(year_419, 2))

# ---- 02_사실표 F72~ 계산 줄 (2027-01-01 파트 책임자 요청)
def _csv(name):
    ls = [l for l in open(pathlib.Path(__file__).with_name(name), encoding="utf-8-sig") if not l.startswith(('#', '"#'))]
    return list(csv.DictReader(ls))


ALL = {int(r["year"]): {k: float(v) for k, v in r.items() if k != "year"} for r in _csv("el_epsis_price.csv")}
uses = ["주택용", "일반용", "교육용", "산업용", "농사용", "가로등", "심야"]
assert max(uses, key=lambda u: ALL[2025][u]) == "산업용" and max(uses, key=lambda u: ALL[2024][u]) == "일반용"
share = {y: ALL[y]["산업용"] / ALL[y]["주택용"] for y in range(1973, 2026)}
assert [y for y, v in share.items() if v < .5] == [1973, 1974, 1975, 1976]
assert [round(share[y] * 100) for y in range(1973, 1977)] == [39, 33, 44, 47] and round(share[2021] * 100) == 97
gap = {y: P[y][0] - P[y][1] for y in P}                              # 집 − 공장
assert max(range(1973, 2026), key=gap.get) == 2006
assert (round(gap[2006], 1), round(gap[2015], 1)) == (52.4, 16.3)
assert (round(P[2015][1] - P[2006][1], 1), round(P[2015][0] - P[2006][0], 1)) == (45.5, 9.4)
assert max(range(2017, 2023), key=lambda y: abs(gap[y])) == 2021 and round(gap[2021], 2) == 3.68
assert round(172.9 - P[2025][0] - 8, 2) == 5.93 and round(173 - P[2025][0]) == 14
settle = {int(r["year"]): float(r["settle"]) for r in _csv("el_epsis_settle.csv")}
assert (round(settle[2021], 2), round(settle[2022], 2)) == (95.0, 153.03)
assert ALL[2022]["합계"] < settle[2022] and ALL[2021]["합계"] > settle[2021]
smp = {(int(r["year"]), int(r["month(99=연간)"])): float(r["통합"]) for r in _csv("el_epsis_smp_monthly.csv")}
assert max(range(1, 13), key=lambda m: smp[(2022, m)]) == 12 and round(smp[(2022, 12)], 2) == 267.63
assert round(8.49 + 100.01, 2) == round(P[2017][0], 2) == 108.5      # KEEI 18-05 표 2-3: 판매단가 = 기본요금 + 사용량

# 아파트(주택용 고압): 2016-12 요금표(KEEI 19-02) − 분리 5원 + 2022-04~2023-05 인상 31.7원
hv_rate = tuple(round(x - 5 + 31.7, 1) for x in (78.3, 147.3, 215.6))
assert hv_rate == (105.0, 174.0, 242.3)
assert tuple(round(x - 5 + 31.7, 1) for x in (93.3, 187.9, 280.6)) == (120.0, 214.6, 307.3)


def hv_unit(k, summer=False, extra=14):
    a, b = (300, 450) if summer else (200, 400)
    base = 730 if k <= a else 1260 if k <= b else 6060
    return (base + min(k, a) * 105 + max(0, min(k, b) - a) * 174 + max(0, k - b) * 242.3 + k * extra) / k


hv_first = lambda th, s=False: next(k for k in range(100, 1000) if hv_unit(k, s) > th)
assert round(hv_unit(332), 1) == 150.2 and (hv_first(172.9), hv_first(172.9, True)) == (421, 545)
print("ok F72~")

# ---- 02_사실표 F220·F227·F236 (2027-01-02 파트 책임자 요청)
assert P[2016] == (121.52, 107.11) and P[2022] == (121.32, 118.66) and P[2023] == (149.75, 153.71)
assert all(P[y][1] > P[y][0] for y in (2023, 2024, 2025))
m26 = [smp[(2026, m)] for m in range(1, 11)]
assert (min(m26), max(m26)) == (103.53, 148.39) and round(sum(m26) / 10, 1) == 118.8 and max(m26) < 172.9
assert round(P[2025][0] + 8, 2) == 166.97 and round(173 - (P[2025][0] + 8), 2) == 6.03 and round(172.9 - (P[2025][0] + 8), 2) == 5.93
print("ok F220~")
