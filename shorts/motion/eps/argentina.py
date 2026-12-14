"""롱폼 4편 · 한국보다 5배 부자였던 나라의 몰락 — 아르헨티나 (가로 16:9, 약 7분, 그림체: 옛 신문, 음악: calm).

풍성함 행동강령(CLAUDE.md) 세 번째 적용 편: 1900~1960년대 기록 영상·옛 사진이 주인공, 숫자는 데이터 그래프로,
말에 맞춰 2~3초마다 주석, 오른쪽 글은 처음부터(반쪽 빔 방지), 가장자리 여백(가로 240~1800).

숫자·사실 근거 (조사 2026-10-20, 설명란 txt 에도 적음 — 확인 못 한 숫자는 쓰지 않음):
  매디슨 프로젝트 2023 (Bolt & van Zanden 2024, 2011년 달러 1인당 GDP): 1913년 아르헨티나 6,052 · 한반도 1,171 · 독일 5,815 · 프랑스 5,555,
    1913년 75개국 중 10위, 2022년 169개국 중 67위, 2022년 한국 41,321 · 아르헨티나 18,292, 추월 연도(프랑스 1950·독일 1953·이탈리아 1959·
    일본 1966·스페인 1976·한국 1988), 1951~2022년 72년 중 27년 감소 — 모두 eps/data/arg_mad_*.csv 에서 코드로 계산
  라인하트·로고프 NBER WP 13882 (2008): 외채 부도 1827·1890·1951·1956·1982·1989·2001 + CFR 2014-08-01(선택적 디폴트) + 로이터 2020-05-22(9번째)
  bpb(독일 연방정치교육원) 2015: 1870~1930년 유럽 이민 약 600만 명, 철도 1876년 약 2,500km → 1915년 약 34,000km · 1914년 인구조사 외국 태생 29.9%
  David Rock, Cambridge History of Latin America V (1986): 1929년에도 냉장 소고기 수출 세계 1위 · 부에노스아이레스시: 콜론 극장 1908, 지하철 1913(남반구 첫)
  Bank of England 'Bank Underground' 2016: 베어링 1885~1890년 1억 4천만 파운드, 1890년 보증기금 1,710만 파운드 · Paris Club FAQ: 1956년 첫 채무국 회의
  세계은행 GDP 디플레이터 1989년 3,046% · INDEC 1989년 7월 월간 196.6% · BCRA: 1970~1992 화폐 개혁 4번 0 13개, 2002-06-26 1달러 3.8675페소,
    2026-10-16 1,514.5655페소, 2023-12-12 366 → 12-13 800페소 · 법 23.928(1991 태환) · 대통령령 1570/2001(주당 250페소) · AP 2002-01-02(2주 만에 대통령 5명)
  미 의회조사국 R41029 (2013): 2001년 원금 818억 달러, 그리스 전까지 사상 최대 · IMF PR 21/401: 2018 대기성 차관 570억 달러(역사상 최대)
  INDEC: 물가(12월 대비) 2023 211.4% · 2024 117.8% · 2025 31.5%, 2026.9 전년 대비 33.4%, 빈곤(사람) 2024 상반기 52.9% · 2025 하반기 28.2% · 2026 상반기 32.3%
  IMF Total Credit Outstanding 2026-10-16: 전체 SDR 1,228.29억 중 아르헨티나 419.69억(34.2%), 2위 우크라이나 105.05억 · SDR 1 = 1.35487달러 · FRED 1,334.03원
  YTN 2026-01-18(한인 이민 1965년 70여 명 → 2만 3천여 명) · 데일리안·YTN 2026-07-31(22년 만의 공식 방문 정상회담)
  사진·영상: 미국 의회도서관(이용 제한 없음) · 위키미디어 공용(PD-AR-Photo·CC0) · 미국 농무부 1926 · 드브라이 1928 · 미주업무조정국 1942 ·
    미 전시정보국·유니버설 뉴스릴 1946 · 유니버설 뉴스릴 1963
"""

from __future__ import annotations

import csv

from ..paper import pbeat
from ._kit import CHALK, DATA, GRAY, INK, RED, YEL, I, bars, card, chapter, film, kin

GREEN = "#3d7a4f"


def _rows(name: str) -> list[dict]:
    with open(DATA / f"{name}.csv", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def _ym(d: str) -> float:
    """'2017-12' · '2017-12-31' · '1989' → 연도 소수."""
    p = d.split("-")
    return round(int(p[0]) + ((int(p[1]) - 0.5) / 12 if len(p) > 1 else 0), 4)


# ---------------------------------------------------------------- 숫자 (조사 문서·원자료 CSV 에서 계산)
WIDE = {int(r["year"]): {k: (float(v) if v else None) for k, v in r.items() if k != "year"} for r in _rows("arg_mad_wide")}
G = lambda y, c: WIDE[y][c]                                                # noqa: E731
X1913 = G(1913, "ARG") / G(1913, "KOR")                                     # 5.17배
X2022 = G(2022, "KOR") / G(2022, "ARG")                                     # 2.26배
RANK = {int(r["year"]): (int(r["rank"]), int(r["countries_with_data"])) for r in _rows("arg_mad_rank")}


def overtake(c: str) -> int:
    """c 나라가 아르헨티나를 앞선 뒤 다시는 뒤지지 않은 첫해."""
    ys = sorted(y for y in WIDE if WIDE[y]["ARG"] and WIDE[y][c])
    return next(y for y in ys if all(WIDE[z][c] > WIDE[z]["ARG"] for z in ys if z >= y))


OVER = {c: overtake(c) for c in ("FRA", "DEU", "ITA", "JPN", "ESP", "KOR")}
ARG_S = {int(r["date"]): float(r["value"]) for r in _rows("arg_mad_arg")}
YEARS = [(y, int(ARG_S[y] < ARG_S[y - 1])) for y in range(1951, 2023)]
DOWN = sum(d for _, d in YEARS)                                             # 27
DEFAULTS = [int(r["date"]) for r in _rows("arg_defaults")]                  # 9번
BARINGS, GUARANTEE = 140, 17.1                                              # 백만 파운드: 1억 4천만 · 1,710만
DEFL = {int(r["date"]): float(r["value"]) for r in _rows("arg_wb_defl")}
ZEROS = [(2, "1970"), (4, "1983"), (3, "1985"), (4, "1992")]               # 화폐 개혁마다 지운 0
USD_NOW, USD_0206 = 1514.5655, 3.8675                                       # BCRA (2026-10-16 · 2002-06-26)
BCRA = [[_ym(r["date"]), float(r["value"])] for r in _rows("arg_bcra_usd")]
YOY = [[_ym(r["date"]), float(r["value"])] for r in _rows("arg_ipc_yoy")]
POV = {r["date"]: float(r["value"]) for r in _rows("arg_poverty")}
IMF = {r["country"]: float(r["sdr"]) for r in _rows("arg_imf_credit")}
IMF_TOTAL, SDR_USD, WON = 122_828_745_744, 1.354870, 1334.03
IMF_SHARE = IMF["Argentina"] / IMF_TOTAL * 100                               # 34.2%
IMF_USD = IMF["Argentina"] * SDR_USD                                         # 568.6억 달러
IMF_JO = IMF_USD * WON / 1e12                                                # 75.9조 원
assert round(X1913, 1) == 5.2 and round(X2022, 1) == 2.3 and RANK[1913] == (10, 75) and RANK[2022] == (67, 169)
assert OVER == {"FRA": 1950, "DEU": 1953, "ITA": 1959, "JPN": 1966, "ESP": 1976, "KOR": 1988}
assert DOWN == 27 and len(YEARS) == 72 and len(DEFAULTS) == 9 and DEFAULTS[0] == 1827
assert DEFL[1989] > 3000 and sum(z for z, _ in ZEROS) == 13 and round((1 - 1 / USD_0206) * 100) == 74
assert round(100 / USD_NOW, 2) == 0.07 and round(IMF_SHARE, 1) == 34.2 and round(IMF_USD / 1e8) == 569 and round(IMF_JO) == 76
assert round(IMF["Argentina"] / IMF["Ukraine"]) == 4 and POV["2026-06-30"] == 32.3 and POV["2025-12-31"] == 28.2

P = "assets/img/arg_"
IMAGES = {k: P + v for k, v in {
    "avenida1913": "stereo_avenida_de_mayo_1913.jpg", "wagon": "immigrants_wagon_1890.jpg", "kids": "hotel_inmigrantes_1912.jpg",
    "rosario": "rosario_wheat_port_1908.jpg", "elev": "stereo_grain_elevators_1914.jpg", "peru": "av_mayo_peru_1910.jpg",
    "centen": "plaza_mayo_centenario_1910.jpg", "bolsa": "ba_stock_exchange_1908.jpg", "docks": "ba_docks_1908.jpg",
    "golpe": "golpe_1930_plaza_congreso.jpg", "peron": "peron_1948.jpg", "obelisco": "obelisco_20dic2001_cc0.jpg",
    "balcony": "casa_rosada_2024b_cc0.jpg", "victoria": "ba_plaza_victoria_photochrom_1890.jpg", "threshing": "threshing_1908.jpg",
}.items()}
FOOT = ["ba1925_title_port", "ba1925_port_ships", "ba1925_port_cranes", "pampa1928_cattle_herd", "pampa1928_wheat_harvest",
        "pampa1925_cattle_herd", "pampa1928_title_railroads", "pampa1928_train_newtrack", "pampa1928_rail_workers",
        "ba1928_traffic_high", "ba1928_avenue_cars", "ba1928_crowd_street", "peron1946_title", "peron1946_crowd_flags", "peron1946_speech",
        "peron1946u_plaza_crowd", "revolt1963_title", "revolt1963_soldiers_run", "revolt1963_army_trucks", "ba1928_congress",
        "gaucho1925_closeup", "pampa1928_harvester"]
WORLD = {"lon0": -25.0, "lat0": 10.0, "kx": 6.5}          # 런던·파리 ↔ 부에노스아이레스가 한 화면에
LON, PAR, BA, SEOUL = (-0.13, 51.5), (2.35, 48.86), (-58.38, -34.6), (126.98, 37.57)


def mad_line(c: str, y0: int = 1870, y1: int = 2022) -> list[list[float]]:
    return [[y, WIDE[y][c]] for y in sorted(WIDE) if y0 <= y <= y1 and WIDE[y][c]]


def argentina() -> dict:
    up_box = [250, 170, 1270, 760]
    beats = [
        # ================================================================ 훅 (0~35초): 1913 한국의 5.2배 → 9번 부도 → 지금은 거꾸로 → 반전 3가지
        pbeat(5, f"1913년, 이 나라의 1인당 소득은| 지금의 한국 땅보다 *{X1913:.1f}배* 많았습니다.| 독일보다도, 프랑스보다도 부자였죠.| 유럽 사람들이 기회를 찾아 몰려들던 나라입니다.",
              {"kind": "items", "items": [
                  I("photo", 0, img="avenida1913", x=560, y=430, w=880, h=760, rot=-0.02, enter="none",
                    caption="1913년 무렵 '세계 두 번째 라틴 도시'라 불린 거리"),
                  kin("1913년", -0.3, x=1450, y=160, size=110, maxW=600),
                  I("num", 0, v=round(X1913, 1), v0=round(X1913, 1), dec=1, suf="배", x=1450, y=440, size=170, color=RED, enter="big", **{"from": 1.15}),
                  I("text", 0.2, s="1인당 소득 · 한반도의 몇 배 (매디슨)", x=1450, y=540, size=44, font="hand", color=GRAY),
                  I("text", "de", s="독일 · 프랑스보다 위", x=1450, y=680, size=64, color=INK, enter="slam"),
              ]}, hook=True, mus="hook", cue={"de": "독일보다도,"}, shake=[(0.3, 0.6)], amb=("street", 0.14), prop="globe", react="shock",
              cam=[(0.0, 700, 440, 1.05, 0.1), ("de", 960, 440, 1.0, 1.2)]),
        pbeat(5, "그런데 이 나라는| 1827년부터 2020년까지| 나라 빚을 *9번*이나 못 갚았습니다.| 바로 *아르헨티나*죠.",
              {"kind": "items", "trans": "flash", "items": [
                  I("map", 0, proj={"lon0": -62.0, "lat0": -30.0, "kx": 13}, hi=[{"iso": "ARG", "color": "#e9b44c", "t": "arg"}],
                    labels=[{"s": "아르헨티나", "lon": -66.0, "lat": -36.0, "size": 70, "t": "arg"}],
                    pins=[{"lon": BA[0], "lat": BA[1], "t": "arg", "label": "부에노스아이레스"}]),
                  *[I("stamp", "n9", dt=round(0.12 * i, 2), s=str(y), x=1320 + (i % 3) * 190, y=210 + (i // 3) * 190, r=78, rot=-0.15 + 0.05 * (i % 3))
                    for i, y in enumerate(DEFAULTS)],
                  I("text", 0.3, s="나라 빚 못 갚은 해", x=1510, y=120, size=52, font="hand", color=RED),
              ]}, hook=True, hook_cue="n9", cue={"n9": "9번이나", "arg": "아르헨티나죠."}, shake=[("n9", 0.6)], amb=("wind", 0.12), react="shock",
              quip=("n9", "9번?!", 0.6)),
        pbeat(5, f"100년이 지난 지금은 거꾸로,| 한국이 *{X2022:.1f}배* 더 부자입니다.| 순위도 세계 {RANK[1913][0]}위에서 *{RANK[2022][0]}위*로.| 도대체 무슨 일이 있었을까요?",
              {"kind": "items", "trans": "zoom", "items": [
                  I("chart", 0, t2="x2", box=up_box, data=mad_line("KOR"), xr=[1870, 2022], yr=[0, 45000], color=INK, width=7, pencil=False,
                    xt=[[1870, "1870"], [1913, "1913"], [1950, "1950"], [1988, "1988"], [2022, "2022"]],
                    yt=[[0, "0"], [20000, "2만"], [40000, "4만 달러"]], label="1인당 소득 (매디슨, 2011년 달러)"),
                  I("chart", 0, t2="x2", box=up_box, data=mad_line("ARG"), xr=[1870, 2022], yr=[0, 45000], color=RED, width=9,
                    marks=[{"x": 1913, "label": "아르헨티나", "dy": -60, "dx": -20}, {"x": OVER["KOR"], "y": G(OVER["KOR"], "KOR"), "label": "한국이 앞섬",
                                                                                       "dy": -90, "dx": -60, "color": INK}]),
                  I("text", 0.3, s="한국 41,321 vs 아르헨티나 18,292", x=1560, y=290, size=40, font="hand", color=INK, out="r67", odur=0.2),
                  I("num", "x2", v=round(X2022, 1), v0=1.0, dec=1, roll=0.8, suf="배", x=1560, y=420, size=170, color=RED, enter="slam"),
                  I("text", "x2", dt=0.3, s="2022년, 한국이", x=1560, y=560, size=56, font="hand", color=GRAY),
                  I("sticker", "why", s="?!", x=1560, y=700, size=110),
                  I("text", "r67", s=f"{RANK[1913][0]}위 → {RANK[2022][0]}위", x=1560, y=170, size=60, color=RED, enter="slam"),
              ]}, hook=True, hook_cue="x2", cue={"x2": f"{X2022:.1f}배", "r67": "순위도", "why": "도대체"}, react="think", amb=("street", 0.08)),
        pbeat(5, "여기엔 *숨은 반전이 세 가지* 있습니다.| 부자일 때부터 빚이었다는 것,| 1페소가 1달러라는 *약*,| 그리고 지금 *IMF 빚의 3분의 1*.",
              {"kind": "items", "trans": "drop", "bg": "cork", "items": [
                  I("timeline", 0, x=960, y=400, w=1600, range=[1820, 2030], step=10, size=40,
                    ev=[[1827, "첫 부도", 0.2, -1], [1913, "세계\n10위 부자", 0.5, 1], [1989, "물가\n3,000%", 0.8, -1],
                        [2001, "최대 부도", "r2", 1], [2023, "IMF 빚\n1위", "r3", -1]]),
                  kin("숨은 반전 *3가지*", 0.2, x=1210, y=120, size=92, maxW=900),
                  I("tag", "r1", x=480, y=650, label="① 빚의 역사", w=420, h=100, size=48),
                  I("tag", "r2", x=960, y=650, label="② 1페소 = 1달러", w=460, h=100, size=48, seed=2),
                  I("tag", "r3", x=1440, y=650, label="③ IMF 빚 3분의 1", w=460, h=100, size=48, seed=3),
              ]}, hook=True, hook_cue="r1", cue={"r1": "부자일", "r2": "1페소가", "r3": "IMF"}, react="point", amb=("room", 0.08)),

        # ================================================================ 1장: 세계 10위 부자
        pbeat(5, "1920년대 미국 정부 영화는| 부에노스아이레스를 이렇게 소개했습니다.| *남미에서 가장 크고 바쁜 항구.*",
              {"kind": "items", "trans": "page", "bg": "desk", "items": [
                  film(0, [("ba1925_port_ships", 3.4), ("ba1925_title_port", 2.6), ("ba1925_port_cranes", 4.0)], x=660, y=410, w=1040, h=700,
                       frame="tv", label="〈Roads for All America〉 1926, 미국 농무부"),
                  kin("남미에서 / *가장 크고* / 바쁜 항구", "port", x=1590, y=420, size=90, maxW=420, step=0.2),
              ]}, chap="1장 · 세계 *10위* 부자", mus="setup", hook=True, hook_cue="port", cue={"port": "남미에서"}, amb=("sea", 0.2), prop="ship", react="happy"),
        pbeat(5, "항구 뒤로는 끝없는 평원, *팜파스*가 펼쳐집니다.| 대농장 에스탄시아와| 소를 모는 가우초의 땅이었죠.",
              {"kind": "items", "trans": "zoom", "items": [
                  film(0, [("gaucho1925_closeup", 3.4), ("pampa1928_harvester", 3.0), ("pampa1928_cattle_herd", 3.0)], x=700, y=410, w=1100, h=720,
                       frame="film", label="팜파스의 가우초·수확 (1926·1928년 기록 영상)"),
                  kin("끝없는 / 평원 / *팜파스*", 0.3, x=1600, y=380, size=92, maxW=420, step=0.25),
                  I("text", "gau", s="가우초 = 팜파스의 목동", x=1600, y=700, size=46, font="hand", color=INK),
              ]}, cue={"gau": "소를"}, amb=("wind", 0.2), react="happy"),
        pbeat(5, "유럽에서 사람들이 몰려왔습니다.| 1870년부터 60년 동안 *약 600만 명*.| 1912년엔 한 해에만 약 30만 명이 배에서 내렸죠.",
              {"kind": "items", "trans": "slide", "items": [
                  I("photo", 0, img="wagon", x=600, y=420, w=960, h=750, rot=-0.02, enter="none", caption="마차에 실려 가는 이민자들 (1890년 무렵)"),
                  I("num", 0.3, v=600, v0=600, pre="약 ", suf="만 명", x=1500, y=220, size=110, color=RED, enter="slam"),
                  I("text", 0.5, s="유럽 이민 (1870~1930년)", x=1500, y=320, size=46, font="hand", color=GRAY),
                  I("icon", "y12", name="ship", x=1500, y=530, s=1.1, enter="pop"),
                  I("text", "y12", dt=0.3, s="1912년 한 해 약 30만 명", x=1500, y=720, size=56, color=INK, enter="slam"),
              ]}, hook=True, hook_cue="six", cue={"six": "600만", "y12": "1912년엔"}, amb=("sea", 0.14), react="think"),
        pbeat(5, "1914년 인구조사에선 국민 *10명 중 3명*이| 외국에서 태어난 사람이었고,| 수도 부에노스아이레스는| 주민 *절반*이 외국 태생이었습니다.",
              {"kind": "items", "trans": "zoom", "items": [
                  I("photo", 0, img="kids", x=600, y=420, w=960, h=647, rot=-0.02, enter="none", caption="이민자 호텔의 아이들 (1912)"),
                  I("people", 0.2, x=1520, y=330, n=10, cols=5, gap=120, ps=0.5, k=3, hl="born"),
                  I("text", "born", dt=0.2, s="1914년 · 10명 중 3명", x=1520, y=540, size=54, color=RED, enter="slam"),
                  I("text", "half", s="수도는 절반", x=1520, y=700, size=80, color=INK, enter="slam"),
              ]}, hook=True, hook_cue="half", cue={"born": "외국에서", "half": "절반이"}, amb=("crowd", 0.12), react="happy"),
        pbeat(5, "이들이 키운 건 *소고기와 밀*.| 1929년에도 냉장 소고기와 옥수수 수출은| *세계 1위*, 밀은 세계 3위였습니다.",
              {"kind": "items", "trans": "zoom", "items": [
                  film(0, [("pampa1928_cattle_herd", 3.2), ("pampa1928_wheat_harvest", 3.4), ("pampa1925_cattle_herd", 3.2)], x=680, y=420, w=1100, h=720,
                       frame="film", label="팜파스의 소떼와 밀 수확 (1926·1928년 기록 영상)"),
                  I("icon", 0.3, name="bread", x=1600, y=200, s=1.0, enter="pop"),
                  I("stamp", "one", s="세계 1위", x=1600, y=450, r=140, rot=-0.18),
                  I("text", "one", dt=0.3, s="냉장 소고기·옥수수 · 1929년", x=1600, y=660, size=46, font="hand", color=INK),
                  I("text", "wheat", s="밀 3위", x=1600, y=760, size=60, color=RED, enter="slam"),
              ]}, hook=True, hook_cue="one", cue={"beef": "소고기와", "one": "세계", "wheat": "밀은"}, shake=[("one", 0.4)], amb=("wind", 0.16), react="proud"),
        pbeat(5, "곡물은 로사리오 같은 강변 항구에서| 절벽 위 슈트를 타고 곧장 배로 쏟아졌죠.",
              {"kind": "items", "trans": "page", "items": [
                  I("photo", 0, img="rosario", x=640, y=420, w=1040, h=729, rot=-0.02, enter="none", caption="밀 수출항 로사리오 (1908년 무렵)"),
                  I("photo", 0.4, img="elev", x=1500, y=380, w=600, h=518, rot=0.03, caption="부에노스아이레스 곡물 창고 (1914)", enter="slap"),
                  I("arrow", "chute", x=560, y=250, to=[720, 560], color=RED, width=12),
                  I("text", "chute", dt=0.2, s="슈트로 곧장 배에", x=1500, y=740, size=56, font="hand", color=RED),
              ]}, cue={"chute": "절벽"}, amb=("sea", 0.16), react="happy"),
        pbeat(5, "철도는 1876년 약 2,500km에서| 1915년 약 *3만 4천km*로.| 1910년엔 철도망이 세계 7위.| 영화 자막처럼, *기다리는 사이에* 깔렸죠.",
              {"kind": "items", "trans": "slide", "bg": "desk", "items": [
                  film(0, [("pampa1928_train_newtrack", 3.6), ("pampa1928_rail_workers", 3.0), ("pampa1928_title_railroads", 3.6)], x=660, y=410,
                       w=1040, h=700, frame="tv", label="〈People Who Live on a Great Plain〉 1928"),
                  I("num", 0.3, v=34000, v0=2500, roll=2.4, pre="약 ", suf="km", x=1580, y=260, size=80, color=RED, enter="slam"),
                  I("text", 0.5, s="1876년 → 1915년", x=1590, y=370, size=52, font="hand", color=CHALK),
                  kin("기다리는 / *사이에*", "wait", x=1590, y=600, size=96, maxW=420, step=0.2),
              ]}, hook=True, hook_cue="km", cue={"km": "3만", "wait": "기다리는"}, amb=("train", 0.2), react="happy"),
        pbeat(5, "1928년 부에노스아이레스 거리는| 자동차와 사람으로 붐볐습니다.| 넓은 대로엔 가로등이 줄지어 섰고,| 상점가엔 차양이 끝없이 이어졌죠.",
              {"kind": "items", "trans": "page", "bg": "desk", "items": [
                  film(0, [("ba1928_traffic_high", 3.4), ("ba1928_avenue_cars", 3.4), ("ba1928_crowd_street", 3.4)], x=680, y=410, w=1060, h=700,
                       frame="tv", label="1928년 부에노스아이레스 (기록 영상)"),
                  kin("1928년 / *거리*", 0.3, x=1590, y=300, size=100, maxW=430, step=0.25),
                  I("icon", "lamp", name="lightbulb", x=1590, y=560, s=0.9, enter="pop"),
                  I("text", "shop", s="차양 아래 상점가", x=1590, y=730, size=50, font="hand", color=CHALK),
              ]}, cue={"lamp": "가로등이", "shop": "상점가엔"}, amb=("street", 0.22), react="happy"),
        pbeat(5, "1908년엔 콜론 극장이| 베르디의 오페라 아이다로 문을 열고,| 1913년엔 *남반구 첫 지하철*이 달립니다.",
              {"kind": "items", "trans": "drop", "items": [
                  I("photo", 0, img="peru", x=600, y=420, w=940, h=733, rot=-0.02, enter="none", caption="부에노스아이레스 5월 대로 (1910년 무렵)"),
                  I("text", 0.3, s="1908 콜론 극장", x=1500, y=220, size=80, color=INK, enter="slam"),
                  I("stamp", "sub", s="남반구 첫 지하철", x=1500, y=480, r=150, rot=-0.15),
                  I("text", "sub", dt=0.3, s="1913년 12월", x=1500, y=700, size=60, font="hand", color=RED),
              ]}, hook=True, hook_cue="sub", cue={"sub": "남반구"}, shake=[("sub", 0.4)], amb=("street", 0.16), react="happy"),
        pbeat(5, f"1913년 아르헨티나의 1인당 소득은| {RANK[1913][1]}개국 가운데 *{RANK[1913][0]}위*.| 미국, 영국, 호주 같은 나라들 바로 다음이었고,| 독일보다, 프랑스보다 높았습니다.",
              {"kind": "items", "trans": "zoom", "items": [
                  *bars(0.2, 330, 770, [(G(1913, "ARG"), "아르헨티나", RED, f"{G(1913, 'ARG'):,.0f}"), (G(1913, "DEU"), "독일", INK, f"{G(1913, 'DEU'):,.0f}"),
                                        (G(1913, "FRA"), "프랑스", INK, f"{G(1913, 'FRA'):,.0f}"), (G(1913, "ITA"), "이탈리아", INK, f"{G(1913, 'ITA'):,.0f}"),
                                        (G(1913, "JPN"), "일본", INK, f"{G(1913, 'JPN'):,.0f}"), (G(1913, "KOR"), "한반도", INK, f"{G(1913, 'KOR'):,.0f}")],
                        w=150, gap=70, hmax=520, vs=44, step=0.15),
                  I("text", 0.1, s="1913년 1인당 소득 (매디슨, 2011년 달러)", x=780, y=150, size=46, font="hand", color=GRAY),
                  I("num", "rank", v=RANK[1913][0], v0=RANK[1913][1], roll=0.9, suf="위", x=1640, y=360, size=170, color=RED, enter="slam"),
                  I("text", "rank", dt=0.3, s=f"{RANK[1913][1]}개국 가운데", x=1640, y=490, size=56, font="hand", color=INK),
                  I("circle", "de", x=550, y=720, rx=290, ry=60, width=8),
              ]}, hook=True, hook_cue="rank", cue={"rank": f"{RANK[1913][0]}위.", "de": "독일보다,"}, react="proud", amb=("room", 0.08)),

        # ================================================================ 반전 1: 부자일 때부터 빚이었다
        pbeat(5, "첫 번째 반전.| 아르헨티나는| *부자일 때부터 빚이었습니다*.",
              {"kind": "items", "dark": True, "trans": "tear", "items": [
                  *chapter("반전 1", "부자일 때부터 빚이었다", "황금기의 엔진은 외국 돈", sub_cue="debt"),
              ]}, chap="반전 1 · 부자일 때부터 *빚*", hook=True, mus="drop", cue={"debt": "부자일"}, prop="moneybag",
              sfx=[{"at": 0.05, "type": "chalk", "gain": 0.4}]),
        pbeat(5, "첫 부도는 *1827년*.| 독립을 선언한 지 11년 만이었습니다.| 처음 빌린 외채부터 못 갚은 거죠.",
              {"kind": "items", "trans": "slide", "items": [
                  I("photo", 0, img="victoria", x=600, y=420, w=940, h=681, rot=-0.02, enter="none", caption="부에노스아이레스 빅토리아 광장 (1890년 무렵 컬러 인쇄)"),
                  I("stamp", "y27", s="1827", x=1500, y=280, r=140, rot=-0.15),
                  I("text", "y27", dt=0.3, s="첫 부도", x=1500, y=500, size=110, color=RED, enter="slam"),
                  I("text", "first", s="첫 외채부터", x=1500, y=660, size=64, font="hand", color=INK),
              ]}, hook=True, hook_cue="y27", cue={"y27": "1827년.", "first": "처음"}, shake=[("y27", 0.5)], amb=("street", 0.1), react="shock"),
        pbeat(5, f"황금기의 엔진은 외국 돈이었습니다.| 1885년부터 5년 동안 영국 베어링 은행이| 끌어다 준 돈만 *1억 4천만 파운드*.",
              {"kind": "items", "group": "barings", "trans": "zoom", "items": [
                  I("map", 0, proj=WORLD, hi=[{"iso": "ARG", "color": "#e9b44c", "t": 0.1}, {"iso": "GBR", "color": "#f3d9a4", "t": 0.1}],
                    pins=[{"lon": LON[0], "lat": LON[1], "t": 0.2, "label": "런던"}, {"lon": BA[0], "lat": BA[1], "t": 0.2, "label": "부에노스아이레스"}],
                    routes=[{"pts": [list(LON), [-20, 20], list(BA)], "t": "bar", "dur": 1.6, "color": RED, "icon": "moneybag", "is": 0.45}]),
                  I("text", "amt", s="1억 4천만 파운드", x=1480, y=300, size=96, color=RED, enter="slam", stroke="#fbf8f1"),
                  I("text", "amt", dt=0.3, s="1885~1890년 · 베어링 은행", x=1500, y=410, size=46, font="hand", color=INK, stroke="#fbf8f1"),
              ]}, hook=True, hook_cue="amt", cue={"bar": "베어링", "amt": "1억"}, amb=("sea", 0.14), react="think"),
        pbeat(5, "외국 돈이 몰리던 시절,| 부에노스아이레스 증권거래소도 붐볐습니다.| 철도도, 항구도, 상하수도도| 외국에서 빌린 돈으로 지었죠.",
              {"kind": "items", "group": "barings", "items": [
                  I("photo", 0.1, img="bolsa", x=1450, y=640, w=640, h=447, rot=0.03, caption="부에노스아이레스 증권거래소 (1908년 무렵)", enter="slap"),
                  I("text", "built", s="철도 · 항구 · 상하수도", x=620, y=240, size=56, color=RED, enter="slam", stroke="#fbf8f1"),
              ]}, cue={"built": "철도도,"}, amb=("office", 0.12), react="think"),
        pbeat(5, f"1890년, 부에노스아이레스 상하수도 회사 채권이 팔리지 않자| 베어링은 아르헨티나 증권 830만 파운드어치를 떠안은 채| 무너질 위기에 빠집니다.| 영국 중앙은행이 *1,710만 파운드* 보증기금을 꾸려| 겨우 막았죠.",
              {"kind": "items", "trans": "page", "bg": "desk", "items": [
                  I("clip", 0, x=720, y=430, w=1080, h=740, rot=-0.02, mast="1890년 11월 · 런던 (재구성)",
                    head="베어링 위기", hs=110, sub="아르헨티나 채권이 안 팔린다", date="영국 중앙은행이 구제에 나서다"),
                  I("stamp", "fail", s="위기", x=1100, y=200, r=100, rot=-0.2),
                  I("num", "fund", v=GUARANTEE * 100, v0=0, roll=0.9, pre="£", suf="만", x=1580, y=420, size=110, color=RED, enter="slam"),
                  I("text", "fund", dt=0.3, s="보증기금", x=1580, y=530, size=60, font="hand", color=CHALK),
              ]}, hook=True, hook_cue="fund", cue={"fail": "무너질", "fund": "1,710만"}, amb=("office", 0.12), react="shock"),
        pbeat(5, "1956년엔 아르헨티나가| 채권국들과 파리에서 만나는데,| 이게 *파리클럽*의 첫 채무국 회의였습니다.| 지금은 세계 여러 나라의 빚 협상 창구가 된 모임이죠.",
              {"kind": "items", "trans": "drop", "items": [
                  I("map", 0, proj=WORLD, hi=[{"iso": "ARG", "color": "#e9b44c", "t": 0.1}, {"iso": "FRA", "color": "#f3d9a4", "t": "par"}],
                    pins=[{"lon": BA[0], "lat": BA[1], "t": 0.2, "label": "부에노스아이레스"}, {"lon": PAR[0], "lat": PAR[1], "t": "par", "label": "파리"}],
                    routes=[{"pts": [list(BA), [-25, 15], list(PAR)], "t": "par", "dur": 1.6, "color": RED, "icon": "mcd_plane", "is": 0.3}]),
                  card("club", 1500, 620, 600, 200, [("1956년", 44, "hand", GRAY), ("파리클럽 첫 회의", 66, "serif", RED)], rot=0.02),
              ]}, hook=True, hook_cue="club", cue={"par": "파리에서", "club": "파리클럽의"}, amb=("office", 0.1), react="think"),
        pbeat(5, "부도는 계속됐습니다.| 1951, 1956, 1982, 1989, 2001년.| 경제학자 라인하트와 로고프의 집계로 *7번*.| 2014년과 2020년까지 더하면 *9번*입니다.",
              {"kind": "items", "trans": "slide", "bg": "cork", "items": [
                  I("timeline", 0, x=960, y=420, w=1600, range=[1820, 2030], step=10, size=40, gap=130,
                    ev=[[1827, "", 0.1, -1], [1890, "", 0.3, 1], [1951, "", "y51", -1], [1956, "", "y56", 1], [1982, "", "y82", -1],
                        [1989, "", "y89", 1], [2001, "", "y01", -1], [2014, "", "y14", 1], [2020, "", "y20", -1]]),
                  I("text", "seven", s="7번 (라인하트·로고프)", x=700, y=130, size=60, color=INK, enter="slam"),
                  I("num", "nine", v=9, v0=7, roll=0.6, suf="번", x=1500, y=130, size=120, color=RED, enter="slam"),
                  I("text", 0.3, s="나라 빚을 못 갚은 해", x=960, y=730, size=54, font="hand", color=CHALK),
              ]}, hook=True, hook_cue="nine", cue={"y51": "1951,", "y56": "1956,", "y82": "1982,", "y89": "1989,", "y01": "2001년.", "seven": "7번.",
                                                   "y14": "2014년과", "y20": "2020년까지", "nine": "9번입니다."}, shake=[("nine", 0.5)], amb=("room", 0.1),
              react="shock"),

        # ================================================================ 2장: 내리막
        pbeat(5, "1930년 9월엔 첫 군사 쿠데타가 일어납니다.| 그 뒤로 1943, 1955, 1962, 1966, 1976년.| 46년 동안 쿠데타가 *여섯 번*이었죠.",
              {"kind": "items", "trans": "crumple", "items": [
                  I("photo", 0, img="golpe", x=600, y=420, w=980, h=669, rot=-0.02, enter="none", caption="1930년 쿠데타 때 의회 광장 (잡지 〈Plus Ultra〉)"),
                  film("six", [("revolt1963_title", 2.5), ("revolt1963_soldiers_run", 2.0), ("revolt1963_army_trucks", 3.0)], x=1480, y=390, w=620, h=465,
                       frame="photo", label="1963년 해군 반란 (유니버설 뉴스릴)"),
                  I("text", 0.3, s="1930 ~ 1976", x=1500, y=110, size=60, color=INK, enter="slam"),
                  I("stamp", "six", dt=0.6, s="쿠데타 ×6", x=1640, y=700, r=110, rot=-0.15),
              ]}, chap="2장 · *내리막*", hook=True, hook_cue="six", cue={"six": "여섯"}, shake=[("six", 0.4)], amb=("crowd", 0.16), react="sad", prop="flag"),
        pbeat(5, "1946년엔 페론이 대통령에 오릅니다.| 광장을 가득 메운 군중.| 그리고 9년 뒤인 1955년,| 그 역시 쿠데타로 물러나죠.",
              {"kind": "items", "trans": "zoom", "bg": "desk", "items": [
                  film(0, [("peron1946_title", 2.4), ("peron1946_crowd_flags", 2.0), ("peron1946_speech", 3.4), ("peron1946u_plaza_crowd", 3.0)],
                       x=700, y=410, w=1060, h=700, frame="tv", label="1946년 6월 페론 취임 (뉴스릴)"),
                  I("photo", 0.4, img="peron", x=1600, y=370, w=430, h=608, rot=0.03, caption="페론 (1948)", enter="slap"),
                  I("text", "crowd", s="1946", x=1600, y=780, size=80, color=RED, enter="slam"),
              ]}, cue={"crowd": "광장을"}, amb=("crowd", 0.22), react="think"),
        pbeat(5, "1963년 4월엔 해군 반란까지 일어납니다.| 당시 뉴스릴은| 이틀간의 싸움으로 60명이 숨졌다고 전했죠.",
              {"kind": "items", "trans": "page", "items": [
                  film(0, [("revolt1963_title", 2.8), ("revolt1963_soldiers_run", 2.0), ("revolt1963_army_trucks", 3.4)], x=640, y=410, w=920, h=690,
                       frame="tv", label="ARGENTINE REVOLT (유니버설 뉴스릴, 1963.4.8)"),
                  I("text", 0.3, s="1963년 4월", x=1560, y=230, size=90, color=INK, enter="slam"),
                  I("text", "dead", s="60명 사망", x=1560, y=470, size=100, color=RED, enter="slam"),
                  I("text", "dead", dt=0.3, s="(당시 뉴스릴 보도)", x=1560, y=580, size=46, font="hand", color=GRAY),
              ]}, hook=True, hook_cue="dead", cue={"dead": "60명이"}, amb=("crowd", 0.16), react="sad"),
        pbeat(5, f"그사이 순위는 계속 밀립니다.| 1950년 {RANK[1950][0]}위, 1980년 {RANK[1980][0]}위,| 2000년 {RANK[2000][0]}위,| 그리고 2022년엔 *{RANK[2022][0]}위*.",
              {"kind": "items", "trans": "drop", "items": [
                  I("chart", 0.1, t2="r22", box=up_box, data=[[y, -RANK[y][0]] for y in sorted(RANK)], xr=[1870, 2022], yr=[-75, 0], color=RED, width=9,
                    xt=[[1870, "1870"], [1913, "1913"], [1950, "1950"], [1980, "1980"], [2022, "2022"]],
                    yt=[[-1, "1위"], [-10, "10위"], [-30, "30위"], [-50, "50위"], [-70, "70위"]], label="아르헨티나 1인당 소득 순위 (매디슨, 자료 있는 나라 중)",
                    marks=[{"x": 1913, "label": "10위", "dy": -50}, {"x": 1950, "label": f"{RANK[1950][0]}위", "t": "r50", "dy": -50},
                           {"x": 1980, "label": f"{RANK[1980][0]}위", "t": "r80", "dy": -50}, {"x": 2000, "label": f"{RANK[2000][0]}위", "t": "r00", "dy": 60},
                           {"x": 2022, "label": f"{RANK[2022][0]}위", "t": "r22", "dy": 60, "dx": -40}]),
                  I("num", "r22", v=RANK[2022][0], v0=RANK[1913][0], roll=1.0, suf="위", x=1580, y=360, size=170, color=RED, enter="slam"),
                  I("text", "r22", dt=0.3, s=f"2022년 · {RANK[2022][1]}개국 중", x=1580, y=490, size=52, font="hand", color=INK),
                  I("text", 0.3, s="1913년 10위", x=1580, y=200, size=64, color=INK, enter="slam"),
              ]}, hook=True, hook_cue="r22", cue={"r50": "1950년", "r80": "1980년", "r00": "2000년", "r22": "2022년엔"}, shake=[("r22", 0.5)],
              amb=("wind", 0.12), react="sad"),
        pbeat(5, f"그 사이 아르헨티나는| 하나둘 추월당합니다.| 프랑스 {OVER['FRA']}년, 독일 {OVER['DEU']}년, 일본 {OVER['JPN']}년,| 그리고 *한국 {OVER['KOR']}년*.",
              {"kind": "items", "trans": "slide", "items": [
                  *[I("chart", 0.1, t2="kor", box=up_box, data=mad_line(c, 1900), xr=[1900, 2022], yr=[0, 50000], color=GRAY, width=4, pencil=False,
                      marks=[{"x": OVER[c], "label": f"{lab} {OVER[c]}", "t": cue, "dy": -54, "dx": 0, "color": INK, "size": 36}])
                    for c, lab, cue in (("FRA", "프랑스", "fra"), ("DEU", "독일", "deu"), ("JPN", "일본", "jpn"))],
                  I("chart", 0.1, t2="kor", box=up_box, data=mad_line("KOR", 1911), xr=[1900, 2022], yr=[0, 50000], color=INK, width=7, pencil=False,
                    marks=[{"x": OVER["KOR"], "label": f"한국 {OVER['KOR']}", "t": "kor", "dy": -80, "dx": -40, "color": RED, "size": 48}]),
                  I("chart", 0.1, t2="kor", box=up_box, data=mad_line("ARG", 1900), xr=[1900, 2022], yr=[0, 50000], color=RED, width=10,
                    xt=[[1900, "1900"], [1950, "1950"], [1988, "1988"], [2022, "2022"]], yt=[[0, "0"], [25000, "2.5만"], [50000, "5만 달러"]],
                    label="1인당 소득 (매디슨, 2011년 달러)", marks=[{"x": 2022, "label": "아르헨티나", "dy": 40, "dx": -60}]),
                  I("text", 0.3, s="추월당한 해", x=1560, y=200, size=70, color=INK, enter="slam"),
                  I("text", "kor", s=f"한국 {OVER['KOR']}", x=1560, y=450, size=120, color=RED, enter="slam"),
                  I("text", "kor", dt=0.3, s="그 뒤로 다시는 못 따라잡음", x=1560, y=580, size=44, font="hand", color=GRAY),
              ]}, hook=True, hook_cue="kor", cue={"fra": "프랑스", "deu": "독일", "jpn": "일본", "kor": "한국"}, shake=[("kor", 0.5)], amb=("room", 0.08),
              react="shock"),
        pbeat(5, f"1951년부터 72년 동안| 1인당 소득이 줄어든 해가 *{DOWN}번*.| 세 해에 한 번꼴로 뒷걸음질한 셈이죠.",
              {"kind": "items", "trans": "drop", "items": [
                  I("arg_years", 0.1, x=900, y=450, years=YEARS, cols=12, cw=104, ch=64, dur=3.0, label="1951 ~ 2022년 (빨강 = 1인당 소득이 줄어든 해)"),
                  I("num", "down", v=DOWN, v0=0, roll=0.8, suf="번", x=1700, y=300, size=110, color=RED, enter="slam"),
                  I("text", "third", s="3년에 1번꼴", x=1700, y=470, size=56, font="hand", color=CHALK),
              ]}, hook=True, hook_cue="down", cue={"down": f"{DOWN}번.", "third": "세"}, amb=("wind", 0.12), react="sad"),

        # ================================================================ 반전 2: 1페소 = 1달러라는 약
        pbeat(5, "두 번째 반전.| 아르헨티나를 살린 *약*이| 독이 됩니다.",
              {"kind": "items", "dark": True, "trans": "burn", "items": [
                  *chapter("반전 2", "1페소 = 1달러라는 약", "약이 독이 되다", sub_cue="drug"),
              ]}, chap="반전 2 · *1페소 = 1달러*라는 약", hook=True, mus="drop", cue={"drug": "약이"}, prop="note",
              sfx=[{"at": 0.05, "type": "chalk", "gain": 0.4}]),
        pbeat(5, f"1989년, 물가가 1년 사이 *3,000%* 넘게 올랐습니다.| 7월 한 달에만 *196%*.| 그해와 이듬해, 두 해 평균으로도 한 해 2,600%였죠.",
              {"kind": "items", "trans": "zoom", "items": [
                  I("chart", 0.1, t2="y89", box=up_box, data=[[y, v] for y, v in sorted(DEFL.items()) if 1961 <= y <= 2000], xr=[1961, 2000], yr=[0, 3300],
                    color=RED, width=8, fill="rgba(224,56,60,0.14)", xt=[[1961, "1961"], [1975, "1975"], [1989, "1989"], [2000, "2000"]],
                    yt=[[0, "0"], [1000, "1,000%"], [2000, "2,000%"], [3000, "3,000%"]], label="물가 상승률 (세계은행, GDP 디플레이터)",
                    marks=[{"x": 1989, "label": f"{DEFL[1989]:,.0f}%", "t": "y89", "dy": 30, "dx": 130}]),
                  I("num", "y89", v=3000, v0=0, roll=0.9, suf="%+", x=1570, y=280, size=120, color=RED, enter="slam"),
                  I("text", "y89", dt=0.3, s="1989년 한 해", x=1570, y=400, size=56, font="hand", color=INK),
                  I("text", "jul", s="196%", x=1570, y=600, size=120, color=RED, enter="slam"),
                  I("text", "jul", dt=0.3, s="1989년 7월 한 달", x=1570, y=710, size=50, font="hand", color=INK),
              ]}, hook=True, hook_cue="y89", cue={"y89": "3,000%", "jul": "196%."}, shake=[("y89", 0.6)], amb=("market", 0.14), react="shock",
              quip=("jul", "한 달에?!", 0.4)),
        pbeat(5, "화폐를 네 번 바꾸며| 지운 0만 *13개*.| 1990년엔 50만 아우스트랄짜리 지폐까지 나왔고,| 1970년 이전 돈으로 치면| 지금 1달러는 *1경 5천조 페소*가 넘습니다.",
              {"kind": "items", "trans": "slide", "items": [
                  I("arg_zeros", 0.1, x=960, y=330, size=104, groups=[[z, y, c] for (z, y), c in zip(ZEROS, ("z1", "z2", "z3", "z4"))]),
                  I("num", "kyung", v=1.5146e16, v0=1e12, roll=1.2, fmt="kr", suf=" 페소", x=960, y=640, size=104, color=RED, enter="slam"),
                  I("text", "kyung", dt=0.4, s="= 지금 1달러 (1970년 이전 페소로 환산)", x=960, y=760, size=46, font="hand", color=GRAY),
                  I("icon", "note5", name="note", x=1560, y=560, s=1.3, enter="pop", o={"label": "500,000", "size": 34}, out="kyung", odur=0.2),
                  I("text", "note5", dt=0.2, s="50만 아우스트랄 (1990)", x=1560, y=680, size=46, font="hand", color=INK, out="kyung", odur=0.2),
              ]}, hook=True, hook_cue="kyung", cue={"z1": "화폐를", "z2": "네", "z3": "바꾸며", "z4": "0만", "note5": "1990년엔", "kyung": "1경"}, shake=[("kyung", 0.5)],
              amb=("machine", 0.1), react="shock"),
        pbeat(5, "1991년의 처방은 이랬습니다.| 1달러는 1만 아우스트랄,| 이듬해부터 *1페소는 1달러*.| 법으로 못 박아 버린 거죠.| 이 고정은 10년 동안 이어집니다.",
              {"kind": "items", "trans": "page", "items": [
                  card(0, 640, 430, 1000, 620, [("법 23.928호 (1991년, 재구성)", 40, "hand", GRAY), ("1달러 = 1만 아우스트랄", 66, "serif", INK),
                                               ("1992년부터", 44, "hand", GRAY), ("1페소 = 1달러", 96, "serif", RED)], rot=-0.02, seed=7),
                  I("icon", "peso", name="coin", x=1460, y=300, s=1.3, enter="pop"),
                  I("text", "peso", dt=0.2, s="=", x=1600, y=320, size=110, color=RED, enter="slam"),
                  I("icon", "peso", dt=0.3, name="note", x=1600, y=520, s=1.2, enter="pop", o={"label": "$1"}),
                  I("stamp", "law", s="법으로 고정", x=1600, y=740, r=110, rot=-0.15),
              ]}, hook=True, hook_cue="peso", cue={"peso": "1페소는", "law": "법으로"}, amb=("office", 0.1), react="happy"),
        pbeat(5, "물가는 잡혔습니다.| 하지만 달러가 모자라자 2001년 12월,| 은행 예금 인출을 *일주일에 250페소*로 막습니다.| 내 돈이 은행에 있는데 꺼낼 수가 없는 거죠.| 이른바 *코랄리토*, 작은 울타리입니다.",
              {"kind": "items", "group": "y2001", "trans": "drop", "bg": "desk", "items": [
                  card(0, 600, 420, 860, 560, [("대통령령 1570호 (2001.12.1, 재구성)", 40, "hand", GRAY), ("현금 인출", 64, "serif", INK),
                                              ("일주일에 250페소까지", 72, "serif", RED)], rot=-0.02, seed=9, out="end", odur=0.25),
                  I("photo", 0.3, img="obelisco", x=1500, y=410, w=470, h=723, rot=0.03, caption="2001년 12월 20일, 오벨리스크", enter="slap"),
                  I("stamp", "cor", s="코랄리토", x=900, y=700, r=120, rot=-0.15, out="end", odur=0.25),
              ]}, cue={"cor": "코랄리토,", "w250": "일주일에"}, amb=("crowd", 0.18), react="sad"),
        pbeat(5, "거리 시위로 수십 명이 숨졌고,| 12월 20일 대통령이 물러난 뒤| *2주 만에 대통령이 5명* 바뀝니다.",
              {"kind": "items", "group": "y2001", "items": [
                  I("people", "five", x=600, y=420, n=5, cols=5, gap=150, ps=0.9, k=5, hl="five2", tie=True, out="end", odur=0.1),
                  kin("2주 만에 / *대통령 5명*", "five2", x=600, y=690, size=92, maxW=800, step=0.2),
              ]}, hook=True, hook_cue="five2", cue={"five": "물러난", "five2": "2주"}, shake=[("five2", 0.4)], react="shock",
              quip=("five2", "5명?!", 0.6)),
        pbeat(5, "그리고 원금 *818억 달러*,| 밀린 이자까지 1,026억 달러.| 당시 역사상 가장 큰 국가 부도였습니다.",
              {"kind": "items", "trans": "zoom", "items": [
                  I("clip", 0, x=640, y=430, w=980, h=700, rot=-0.02, mast="2001년 12월 · 부에노스아이레스 (재구성)", head="국가 부도", hs=120,
                    sub="원금 818억 달러", date="그리스 전까지 사상 최대 (미 의회조사국)"),
                  I("num", "amt", v=818, v0=0, roll=0.9, suf="억 달러", x=1530, y=330, size=120, color=RED, enter="slam"),
                  I("stamp", "big", s="사상 최대", x=1530, y=600, r=130, rot=-0.18),
              ]}, hook=True, hook_cue="amt", cue={"amt": "818억", "big": "가장"}, shake=[("amt", 0.5)], amb=("crowd", 0.12), react="shock"),
        pbeat(5, f"2002년 1월 6일, 고정을 푸는 법이 통과됐고,| 6월엔 1달러가 *{USD_0206:.2f}페소*.| 페소 가치 *{round((1 - 1 / USD_0206) * 100)}%*가 사라집니다.",
              {"kind": "items", "trans": "slide", "items": [
                  I("chart", 0.1, t2="v74", box=up_box, data=BCRA, xr=[2001.9, 2026.9], yr=[0.8, 3000], log=True, color=RED, width=8, drawTo=2002.6,
                    xt=[[2002, "2002"], [2010, "2010"], [2018, "2018"], [2026, "2026"]], yt=[[1, "1페소"], [10, "10"], [100, "100"], [1000, "1,000페소"]],
                    label="1달러 = ? 페소 (BCRA, 눈금 10배씩)",
                    marks=[{"x": 2002.46, "y": USD_0206, "label": f"{USD_0206:.2f}페소", "t": "p387", "dy": -60, "dx": 80}]),
                  I("text", 0.3, s="1페소 = 1달러 (2001년까지)", x=1560, y=200, size=48, font="hand", color=INK),
                  I("text", "v74", s=f"−{round((1 - 1 / USD_0206) * 100)}%", x=1560, y=420, size=150, color=RED, enter="slam"),
                  I("text", "v74", dt=0.3, s="페소 가치 (2002년 6월)", x=1560, y=550, size=48, font="hand", color=GRAY),
                  I("icon", 0.4, name="coin", x=1560, y=700, s=0.95, enter="pop"),
              ]}, cue={"p387": f"{USD_0206:.2f}페소.", "v74": f"{round((1 - 1 / USD_0206) * 100)}%가"}, shake=[("v74", 0.5)], react="sad", amb=("ticker", 0.12)),
        pbeat(5, f"그리고 지금은 1달러에 *1,514페소*.| 2001년의 1페소는| 이제 *0.07%*만 남았죠.",
              {"kind": "items", "trans": "flash", "items": [
                  I("chart", 0.1, t2="now", box=up_box, data=BCRA, xr=[2001.9, 2026.9], yr=[0.8, 3000], log=True, color=RED, width=8, drawFrom=2002.6,
                    xt=[[2002, "2002"], [2010, "2010"], [2018, "2018"], [2026, "2026"]], yt=[[1, "1페소"], [10, "10"], [100, "100"], [1000, "1,000페소"]],
                    label="1달러 = ? 페소 (BCRA, 눈금 10배씩)", tip={"dec": 0, "suf": "페소", "size": 48},
                    marks=[{"x": 2026.79, "y": USD_NOW, "label": f"{USD_NOW:,.0f}페소", "t": "now", "dy": 70, "dx": -120}]),
                  I("icon", 0.2, name="note", x=1560, y=230, s=1.3, enter="pop", o={"label": "1"}),
                  I("text", "left", s="0.07%", x=1560, y=480, size=150, color=RED, enter="slam"),
                  I("text", "left", dt=0.3, s="2001년 1페소의 남은 가치", x=1560, y=600, size=46, font="hand", color=GRAY),
              ]}, hook=True, hook_cue="now", cue={"now": "1,514페소.", "left": "0.07%만"}, react="shock", amb=("ticker", 0.12)),

        # ================================================================ 반전 3: 지금 IMF 빚의 3분의 1
        pbeat(5, "세 번째 반전은| *지금* 이 순간의 이야기입니다.",
              {"kind": "items", "dark": True, "trans": "tear", "items": [
                  *chapter("반전 3", "IMF 빚의 3분의 1", "2026년 지금", sub_cue="now"),
              ]}, chap="반전 3 · *IMF 빚*의 3분의 1", hook=True, mus="drop", cue={"now": "지금"}, prop="bank",
              sfx=[{"at": 0.05, "type": "chalk", "gain": 0.4}]),
        pbeat(5, "2018년, IMF는 역사상 가장 큰 대기성 차관을 내줍니다.| *570억 달러*.| 그래도 2020년 5월, *9번째 부도*.| 2022년엔 또 440억 달러를 빌리죠.",
              {"kind": "items", "trans": "slide", "bg": "desk", "items": [
                  I("icon", 0, name="bank", x=520, y=430, s=2.4, enter="big"),
                  I("text", 0.2, s="IMF", x=520, y=760, size=80, color=CHALK),
                  card(0.3, 1360, 250, 720, 220, [("2018년 · IMF 대기성 차관", 44, "hand", GRAY), ("역사상 최대", 76, "serif", RED)], rot=0.02),
                  I("num", "b57", v=570, v0=0, roll=0.8, suf="억 달러", x=1360, y=500, size=110, color=RED, enter="slam"),
                  I("stamp", "d9", s="9번째 부도", x=1360, y=720, r=120, rot=-0.15),
                  I("text", "b44", s="+ 2022년 440억 달러", x=1360, y=110, size=52, color=RED, enter="slam"),
              ]}, hook=True, hook_cue="d9", cue={"b57": "570억", "d9": "9번째", "b44": "2022년엔"}, shake=[("d9", 0.5)], amb=("office", 0.12), react="shock"),
        pbeat(5, "2023년 11월, 하비에르 밀레이가| 55.65%로 대통령에 당선됩니다.| 12월 취임하자마자 페소 값을 하루 만에 절반 넘게 깎고| 정부 지출을 줄였죠.",
              {"kind": "items", "trans": "zoom", "items": [
                  I("photo", 0, img="balcony", x=640, y=420, w=1020, h=680, rot=-0.02, enter="none",
                    caption="카사 로사다 발코니의 밀레이 대통령(오른쪽, 2024)"),
                  I("text", "cut", s="366 → 800", x=1530, y=280, size=96, color=RED, enter="slam"),
                  I("text", "cut", dt=0.3, s="1달러당 공식 환율 (2023.12.13)", x=1530, y=380, size=40, font="hand", color=GRAY),
                  I("icon", "spend", name="scale", x=1530, y=600, s=1.2, enter="pop", o={"tilt": 0.3}),
                  I("text", "won", s="55.65%", x=1530, y=760, size=64, color=INK, enter="slam", out="cut", odur=0.2),
              ]}, hook=True, hook_cue="won", cue={"won": "55.65%로", "cut": "하루", "spend": "정부"}, amb=("crowd", 0.14), react="think", prop="scale"),
        pbeat(5, "월간 물가는 2023년 12월 25.5%에서| 2025년 5월 1.5%까지 내려왔고,| 2024년엔 2010년 이후 처음으로| *재정 흑자*를 냈습니다.| 2026년 2월엔 노동 개혁 법안도 상원을 통과했죠.",
              {"kind": "items", "trans": "slide", "items": [
                  *bars(0.2, 520, 770, [(25.5, "2023.12", RED, "25.5%"), (1.5, "2025.5", GREEN, "1.5%")], w=240, gap=260, hmax=520, vs=60),
                  I("text", 0.1, s="한 달 물가 상승률 (INDEC)", x=760, y=150, size=50, font="hand", color=GRAY),
                  I("arrow", "m25", x=600, y=230, to=[980, 690], color=GREEN, width=12, bend=0.2),
                  I("circle", "m25", dt=0.3, x=1040, y=700, rx=150, ry=70, width=8),
                  I("stamp", "surp", s="재정 흑자", x=1560, y=380, r=150, rot=-0.15),
                  I("text", "surp", dt=0.3, s="2024년 · 2010년 이후 처음", x=1560, y=600, size=50, font="hand", color=INK),
                  I("text", "labor", s="2026.2 노동 개혁 상원 통과", x=1560, y=760, size=46, color=INK, enter="slam"),
              ]}, hook=True, hook_cue="surp", cue={"m25": "2025년", "surp": "재정", "labor": "노동"}, amb=("office", 0.12), react="happy"),
        pbeat(5, "취임 넉 달 뒤 물가는 전년보다 289% 오른 꼭대기를 찍었지만,| 그 뒤 연간 물가는 211%에서 31%로,| 빈곤율은 52.9%에서 *28.2%*로 내려왔습니다.",
              {"kind": "items", "group": "milei", "trans": "slide", "items": [
                  I("chart", 0.1, t2="pv", box=[250, 170, 1150, 760], data=YOY, xr=[2017.9, 2026.8], yr=[0, 300], color=RED, width=8, drawTo=2025.96,
                    xt=[[2018, "2018"], [2020, "2020"], [2022, "2022"], [2024, "2024"], [2026, "2026"]], yt=[[0, "0"], [100, "100%"], [200, "200%"], [300, "300%"]],
                    label="물가 상승률, 전년 대비 (INDEC)", marks=[{"x": 2024.29, "label": "289%", "t": "top", "dy": -40, "dx": 70}]),
                  *bars("pv0", 1330, 760, [(52.9, "2024 상반기", INK, "52.9%"), (POV["2025-12-31"], "2025 하반기", GREEN, f"{POV['2025-12-31']}%")],
                        w=150, gap=90, hmax=420, vs=48),
                  I("text", "pv0", s="빈곤율", x=1450, y=200, size=60, font="hand", color=INK),
              ]}, hook=True, hook_cue="pv", cue={"top": "289%", "pv0": "빈곤율은", "pv": "28.2%로"}, amb=("market", 0.12), react="happy"),
        pbeat(5, f"하지만 2026년,| 물가는 *33%* 근처에서 멈췄고,| 빈곤율은 다시 *{POV['2026-06-30']}%*로 올랐습니다.",
              {"kind": "items", "group": "milei", "items": [
                  I("chart", 0.1, t2="stop", box=[250, 170, 1150, 760], data=YOY, xr=[2017.9, 2026.8], yr=[0, 300], color=RED, width=8, drawFrom=2025.96,
                    marks=[{"x": 2026.71, "label": "33.4%", "t": "stop", "dy": -60, "dx": -40}]),
                  *bars("pv2", 1810, 760, [(POV["2026-06-30"], "2026 상반기", RED, f"{POV['2026-06-30']}%")], w=150, gap=90, hmax=420 * POV["2026-06-30"] / 52.9, vs=48),
                  I("stamp", "stop", dt=0.3, s="멈춤", x=900, y=330, r=100, rot=-0.15),
              ]}, cue={"stop": "33%", "pv2": "빈곤율은"}, react="sad"),
        pbeat(5, "그사이 2025년 4월, IMF는 200억 달러를 또 빌려줬고,| 10월엔 미국 재무부가| 200억 달러짜리 통화스와프를 열어 줬습니다.",
              {"kind": "items", "trans": "drop", "items": [
                  I("map", 0, proj={"lon0": -65.0, "lat0": 5.0, "kx": 7.0}, hi=[{"iso": "ARG", "color": "#e9b44c", "t": 0.1}, {"iso": "USA", "color": "#f3d9a4", "t": "us"}],
                    pins=[{"lon": -77.04, "lat": 38.9, "t": "imf", "label": "워싱턴 (IMF·미 재무부)"}, {"lon": BA[0], "lat": BA[1], "t": 0.2, "label": "부에노스아이레스"}],
                    routes=[{"pts": [[-77.04, 38.9], [-70, 0], list(BA)], "t": "imf", "dur": 1.6, "color": RED, "icon": "moneybag", "is": 0.4}]),
                  card("imf", 1500, 250, 560, 170, [("2025년 4월 · IMF", 44, "hand", GRAY), ("200억 달러", 76, "serif", RED)], rot=0.02),
                  card("us", 1500, 560, 560, 200, [("2025년 10월 · 미 재무부", 44, "hand", GRAY), ("통화스와프", 64, "serif", INK), ("200억 달러", 56, "serif", RED)], rot=-0.02),
              ]}, cue={"imf": "IMF는", "us": "미국"}, amb=("office", 0.1), react="think"),
        pbeat(5, f"그리고 지금,| IMF가 전 세계에 빌려준 돈의 *{IMF_SHARE:.0f}%*가| 아르헨티나 한 나라에 있습니다.| *약 {IMF_USD / 1e8:,.0f}억 달러*, 우리 돈 *약 {IMF_JO:.0f}조 원*.| 2위 우크라이나의 *4배*죠.",
              {"kind": "items", "trans": "zoom", "items": [
                  I("mcd_pie", 0.1, x=560, y=440, r=300, parts=[{"v": IMF_SHARE, "color": RED, "label": f"아르헨티나\n{IMF_SHARE:.1f}%"},
                                                              {"v": 100 - IMF_SHARE, "color": "#d9cfb8", "label": "나머지 83개국", "out": 60}],
                    start=-1.4, hl=0, hlAt="share"),
                  *bars("ua", 1150, 760, [(IMF["Argentina"], "아르헨티나", RED, "34%"), (IMF["Ukraine"], "우크라이나", INK, "9%"),
                                         (IMF["Pakistan"], "파키스탄", INK, "6%"), (IMF["Egypt"], "이집트", INK, "6%")], w=110, gap=50, hmax=430, vs=44, step=0.12),
                  I("text", 0.3, s="IMF 대출 잔액 (2026.10.16)", x=1400, y=170, size=48, font="hand", color=GRAY),
                  I("text", "usd", s=f"≈ {IMF_JO:.0f}조 원", x=1400, y=270, size=90, color=RED, enter="slam"),
              ]}, hook=True, hook_cue="share", cue={"share": f"{IMF_SHARE:.0f}%가", "usd": f"{IMF_JO:.0f}조", "ua": "2위"}, shake=[("share", 0.5)],
              amb=("office", 0.12), react="shock", quip=("ua", "4배?!", 0.4)),

        # ================================================================ 한국과 + 정리 + 댓글
        pbeat(5, "한국과도 인연이 깊습니다.| 1965년 농업 이민 *70여 명*으로 시작한 한인 사회는| 지금 *2만 3천여 명*.",
              {"kind": "items", "trans": "page", "items": [
                  I("map", 0, proj={"lon0": 35.0, "lat0": 5.0, "kx": 4.6}, hi=[{"iso": "KOR", "color": "#e9b44c", "t": 0.1}, {"iso": "ARG", "color": "#e9b44c", "t": 0.1}],
                    pins=[{"lon": SEOUL[0], "lat": SEOUL[1], "t": 0.2, "label": "서울"}, {"lon": BA[0], "lat": BA[1], "t": 0.3, "label": "부에노스아이레스"}],
                    routes=[{"pts": [list(SEOUL), [60, 10], [10, -20], list(BA)], "t": "y65", "dur": 2.2, "color": RED, "icon": "ship", "is": 0.35}]),
                  card("y65", 1480, 250, 560, 170, [("1965년 농업 이민", 44, "hand", GRAY), ("70여 명", 76, "serif", INK)], rot=0.02),
                  I("num", "now", v=23000, v0=70, roll=1.2, pre="약 ", suf="명", x=1480, y=560, size=110, color=RED, enter="slam", stroke="#fbf8f1"),
                  I("text", "now", dt=0.3, s="지금의 한인 사회 (YTN)", x=1480, y=670, size=46, font="hand", color=INK, stroke="#fbf8f1"),
              ]}, hook=True, hook_cue="now", cue={"y65": "1965년", "now": "2만"}, amb=("sea", 0.14), react="happy"),
        pbeat(5, "올해 7월엔 한국 대통령이 22년 만에 공식 방문해| 밀레이 대통령과 정상회담을 했죠.",
              {"kind": "items", "trans": "drop", "bg": "cork", "items": [
                  I("flagimg", 0, code="kr", x=560, y=380, w=600, h=400),
                  I("flagimg", 0.2, code="ar", x=1360, y=380, w=600, h=400),
                  card("meet", 960, 720, 700, 150, [("2026년 7월 31일", 40, "hand", GRAY), ("22년 만의 공식 방문", 60, "serif", RED)], rot=0.01),
              ]}, cue={"meet": "22년"}, amb=("room", 0.1), react="happy"),
        pbeat(5, f"100년 전 세계 10위 부자는| 지금 {RANK[2022][0]}위가 됐고,| 9번의 부도 끝에| IMF 빚 1위 나라가 됐습니다.| 그리고 다시 시작된 대개혁.| *이번엔 다를까요?*",
              {"kind": "items", "trans": "tear", "bg": "desk", "items": [
                  I("photo", 0, img="centen", x=420, y=400, w=600, h=448, rot=-0.04, enter="none", caption="1910년 독립 100주년 5월 광장"),
                  I("stamp", "d9", s="부도 ×9", x=960, y=400, r=130, rot=-0.12),
                  I("photo", 0.4, img="balcony", x=1500, y=400, w=600, h=400, rot=0.03, caption="2024년 카사 로사다", enter="slap"),
                  kin("이번엔 / *다를까*?", "q", x=960, y=720, size=90, maxW=900),
              ]}, chap="정리", hook=True, hook_cue="q", cue={"d9": "9번의", "ref": "대개혁.", "q": "이번엔"}, react="think", amb=("crowd", 0.1)),
        pbeat(5, "A, 이번엔 다르다.| B, 결국 10번째 부도가 온다.| 댓글로 골라 주세요!",
              {"kind": "items", "trans": "drop", "bg": "cork", "items": [
                  card(0.1, 560, 430, 700, 540, [("A", 150, "serif", RED), ("이번엔", 60, "hand", INK), ("다르다", 76, "serif", INK)], rot=-0.03, seed=31),
                  card(0.35, 1360, 430, 700, 540, [("B", 150, "serif", "#2f6db5"), ("결국 또", 60, "hand", INK), ("10번째 부도", 72, "serif", INK)], rot=0.03, seed=33),
                  I("circle", "a", x=560, y=330, rx=120, ry=110, width=9),
                  I("circle", "b", x=1360, y=330, rx=120, ry=110, width=9),
                  I("text", "c", s="댓글로 A, B 골라 주세요!", x=960, y=800, size=60, color=RED, enter="slam"),
              ]}, mus="outro", cue={"a": "A,", "b": "B,", "c": "댓글로"}, react="point"),
    ]
    yt_title = "한국보다 5배 부자였던 나라의 몰락"
    desc = (
        f"1913년 아르헨티나의 1인당 소득은 지금의 한국 땅(당시 한반도)의 {X1913:.1f}배, 독일·프랑스보다도 높았습니다. 그런데 이 나라는 나라 빚을 9번 못 갚았고, "
        f"지금은 한국이 {X2022:.1f}배 더 부자입니다.\n"
        f"부자일 때부터 빚이었다는 것, 1페소 = 1달러라는 처방, 그리고 지금 IMF가 빌려준 돈의 {IMF_SHARE:.0f}%가 이 나라에 있다는 것 — 숨은 반전 3가지를 "
        "1920~1960년대 기록 영상·옛 사진과 함께 정리했습니다.\n\n"
        "A는 이번엔 다르다, B는 결국 10번째 부도가 온다. A vs B? 댓글로 골라 주세요.\n\n"
        "자료 (확인한 숫자, 기준일 2026년 10월 20일)\n"
        f"- 1인당 GDP(2011년 달러): 1913년 아르헨티나 6,052 · 한반도 1,171 · 독일 5,815 · 프랑스 5,555 (75개국 중 10위), 2022년 한국 41,321 · 아르헨티나 18,292 "
        f"(169개국 중 67위), 추월 연도 프랑스 {OVER['FRA']}·독일 {OVER['DEU']}·이탈리아 {OVER['ITA']}·일본 {OVER['JPN']}·스페인 {OVER['ESP']}·한국 {OVER['KOR']}, "
        f"1951~2022년 72년 중 {DOWN}년 1인당 소득 감소 (Maddison Project Database 2023, Bolt & van Zanden 2024 — 직접 계산. "
        "아르헨티나 1800~1900년 원자료: Prados de la Escosura 2009, Bértola & Ocampo 2012)\n"
        "- 외채 부도 1827·1890·1951·1956·1982·1989·2001 (Reinhart & Rogoff, NBER WP 13882, 2008) + 2014년 선택적 디폴트 (CFR, 2014년 8월 1일) + "
        "2020년 5월 22일 9번째 부도 (로이터·알자지라)\n"
        "- 1870~1930년 유럽 이민 약 600만 명, 1912년 한 해 약 30만 명, 수도 주민 약 절반이 외국 태생, 철도 1876년 약 2,500km → 1915년 약 34,000km "
        "(bpb, Country Profile Argentina 2015) · 1914년 인구조사 외국 태생 29.9% (제3차 국가 인구조사) · 1910년 철도망 세계 7위 "
        "(LSE Latin America Blog, Colin M. Lewis, 2017년 3월 6일)\n"
        "- 1929년에도 냉장 소고기·옥수수 수출 세계 1위, 밀 3위 (David Rock, Cambridge History of Latin America Vol. V) · "
        "콜론 극장 1908년 〈아이다〉로 개관, 지하철 1913년 남반구 첫 개통 (부에노스아이레스시)\n"
        "- 베어링 은행 1885~1890년 1억 4천만 파운드, 1890년 아르헨티나 증권 830만 파운드, 구제 보증기금 1,710만 파운드 "
        "(Bank of England 'Bank Underground', 2016년 2월 10일) · 1956년 파리클럽 첫 채무국 회의 (Paris Club FAQ)\n"
        "- 군사 쿠데타 1930·1943·1955·1962·1966·1976 (통설) · 1946년 6월 페론 취임 (미 전시정보국·유니버설 뉴스릴) · "
        "1963년 4월 해군 반란, 당시 뉴스릴 설명 '60명 사망' (유니버설 뉴스릴 36-30)\n"
        f"- 1989년 물가(GDP 디플레이터) {DEFL[1989]:,.0f}% (세계은행) · 1989년 7월 월간 196.6% (INDEC) · 1989~1990년 연평균 약 2,600% "
        "(IMF Finance & Development, 2000년 3월) · 1970~1992년 화폐 개혁 4번, 0 13개, 1990년 50만 아우스트랄권 (BCRA) · "
        "1970년 이전 페소로 환산한 지금 1달러 = 1,514.57 × 10^13 ≈ 1경 5,146조 (직접 계산) · "
        "1991년 태환법 23.928호 · 2001년 12월 1일 대통령령 1570호(주당 250페소) · 2주 만에 대통령 5명 (AP, 2002년 1월 2일)\n"
        f"- 2001년 부도 원금 818억 달러(밀린 이자 포함 1,026억 달러), 그리스 전까지 사상 최대 (미 의회조사국 R41029, 2013) · "
        f"2002년 1월 6일 법 25.561로 태환 폐지 · 1달러 2002년 6월 26일 {USD_0206}페소, "
        f"2026년 10월 16일 {USD_NOW:,.2f}페소 (BCRA 기준환율)\n"
        "- 2018년 IMF 역사상 최대 대기성 차관 570억 달러 (IMF PR 21/401) · 2022년 440억 달러 (IMF PR 22/89) · 2025년 4월 200억 달러 (IMF PR 25/101) · "
        "2025년 10월 미 재무부 200억 달러 통화스와프 (알자지라, 2025년 10월 20일)\n"
        "- 2023년 11월 19일 밀레이 당선 55.65% (선거법원 확정 집계, BAE Negocios) · 2023년 12월 13일 공식 환율 366 → 800페소 (BCRA) · "
        "2024년 재정 흑자, 2010년 이후 처음 (BA Times/AFP, 2025년 1월 17일) · 2026년 2월 노동 개혁 상원 통과 (Bloomberg·알자지라)\n"
        "- 물가 2023년 211.4% → 2024년 117.8% → 2025년 31.5% (12월 대비), 전년 대비 꼭대기 2024년 4월 289.4%, 2026년 9월 33.4%, "
        "월간 2023년 12월 25.5% → 2025년 5월 1.5% · 빈곤율 2024년 상반기 52.9% → 2025년 하반기 28.2% → 2026년 상반기 32.3% (INDEC)\n"
        f"- IMF 대출 잔액 2026년 10월 16일: 전체 SDR 1,228.3억 중 아르헨티나 419.7억 ({IMF_SHARE:.1f}%, 2위 우크라이나 105.0억의 4배) "
        f"(IMF Total Credit Outstanding) · 달러 환산 SDR 1 = 1.35487달러, 원화 1달러 = 1,334.03원 (FRED, 2026년 10월 16일)\n"
        "- 한인 이민 1965년 70여 명 → 2만 3천여 명 (YTN, 2026년 1월 18일) · 2026년 7월 31일 22년 만의 공식 방문 정상회담 (데일리안·YTN)\n"
        "- 옛 사진: 미국 의회도서관(이용 제한 없음: Keystone View Co. 입체사진 1913·1914, Photoglob Co. 1890, National Photo Co. 1908, 1890년 이민자 사진), "
        "위키미디어 공용(PD-AR-Photo: 1910 독립 100주년·1930 Plus Ultra·1948 페론 / CC0: 2001년 오벨리스크, 2024년 카사 로사다)\n"
        "- 옛 영상: 〈Roads for All America〉(1926, 미국 농무부), 〈People Who Live on a Great Plain〉(1928), 미 전시정보국 United News(1946), "
        "유니버설 뉴스릴(1963) — archive.org, 퍼블릭 도메인\n"
        "- 법령·신문 화면은 원문을 다시 그린 재구성. 지도: Natural Earth (퍼블릭 도메인). 음악·효과음은 코드로 직접 만듦\n\n"
        "#아르헨티나 #국가부도 #IMF #경제사 #경제상식 #밀레이"
    )
    return {"key": "argentina", "file": "KR_long_04_argentina", "yt_title": yt_title, "desc": desc, "title": ["", ""],
            "images": IMAGES, "geo": "assets/geo/world.json", "footage": FOOT, "beats": beats, "flags": ["kr", "ar"],
            "size": [1920, 1080], "page": 30, "hook_gap": 25, "crf": 23, "workers": 3, "style": "news", "mood": "calm",
            "voice": "tc_68257f68bc6e3c161ab5078d", "tempo": 1.15, "edge_voice": "ko-KR-HyunsuMultilingualNeural", "edge_rate": "+15%"}


EPISODE = {"argentina": argentina}
