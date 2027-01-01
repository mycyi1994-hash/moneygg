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
