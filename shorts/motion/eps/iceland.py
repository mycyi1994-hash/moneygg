"""롱폼 5편 · 은행이 나라 경제의 9배가 되면 생기는 일 — 아이슬란드 (가로 16:9, 약 7분, 그림체: 종이 콜라주, 음악: calm).

풍성함 행동강령(CLAUDE.md) 네 번째 적용 편: 1862~1942년 옛 그림·사진·기록 영상이 주인공, 숫자는 데이터 그래프·칸 세기로,
말에 맞춰 2~3초마다 주석, 오른쪽 글은 처음부터(반쪽 빔 방지), 가장자리 여백(가로 240~1800). 사진·영상은 퍼블릭 도메인만(CC-BY 사진은 뺌).

숫자·사실 근거 (조사 2026-10-19~20, 설명란 txt 에도 적음 — 확인 못 한 숫자는 쓰지 않음):
  아이슬란드 의회 특별조사위원회(SIC) 보고서 2010-04-12 (2·17·21장·기자회견): 세 은행 자산 2003 말 1,451 → 2008.6 말 14,437 (십억 크로나),
    '7년 만에 20배', '2007년 말 GDP의 9배', 2005년 해외 채권 약 140억 유로(그해 GDP보다 많음), 대출 증가 평균 약 50%,
    2007년 말 해외 예금 = 외환보유액의 8배·단기 부채 16배, 아이스세이브 영국 예금 7.74억 → 49억 파운드, 2008년 3월 말 한 주말 1.93억 파운드·'6일',
    '3배면 당국이 규칙을, 9배면 역할이 뒤바뀐다', 10.7 아침 란즈방키·저녁 글리트니르, 10.9 카우프싱, 영국은 일반 방법으로도 가능했다
  통계청: 명목 GDP(THJ01102) → 자산 ÷ GDP 1.64(2003)·5.02(2005)·9.00(2008.6 ÷ 2008년), 인구 2008.1.1 315,459, 수산물 수출 비중(UTA06105) 1949 97.5%,
    성장률(THJ01000) 2009 −8.3·2010 −2.2, 실업률(VIN00911) 2007 2.5 → 2010 8.3, 국민투표(KOS04101) 2010 반대 134,392·찬성 2,599 / 2011 103,207·69,462
  아이슬란드 중앙은행: OMXI15 2007.7.18 9,016 · 2009.6.30 263.7, 1유로 2007.7.24 81.72 · 2008.1.3 92.39 · 2008.12.1 187.00, 통화월보 2003(민영화 연표)
  총리실 2008.9.29(글리트니르 75% 6억 유로)·2008.10.6(대국민 연설) · IMF PR 08/296(85%가 일주일도 안 돼) · legislation.gov.uk SI 2008/2668·2009/1392
  정부 발표 2008.11.20(IMF 21억 달러 + 북유럽·러시아·폴란드 최대 30억 달러) · 알자지라 2008.11.20(1976년 영국 이후 서유럽 첫 IMF 대출) · 2012.4.23(특별법원)
  그레이프바인 2009.2.6(냄비 시위)·2018.2.7(36명 96년) · RTÉ 2009.1.26 · 영국 재무부 2016.1.15(46억 파운드 전액 회수)·45억 파운드 지급
  로베르 쉬망 재단(2009 협정 약 38억 유로) · EFTA 법원 E-16/11 2013.1.28 · 비시르 2015.2.12(알타니 사건)·2015.2.25(크비아브리기아)
  관광청(2010 488,600 → 2018 2,342,200) · IMF PR 15/469(2015 조기 상환) · 재무경제부 2017.3.12(외환 통제 해제) · RTÉ·알자지라·CNN 2026.8.29~30(EU 국민투표)
  환율: FRED DEXKOUS 2008-06-30 1,046.80원 · 중앙은행 2008-06-30 79.26크로나/달러
  사진·영상: 미국 의회도서관(이용 제한 없음) · 레이캬비크 사진박물관 Flickr Commons(저작권 제한 없음) · 코넬대(저작권 제한 없음) ·
    위키미디어 공용(퍼블릭 도메인) · 미 국방부·NASA(미국 정부 저작물) · 미 전략사무국 〈ICELAND〉 1942 (NARA ARC 40149, 미국 정부 저작물)
"""

from __future__ import annotations

import csv

from ..paper import pbeat
from ._kit import DATA, GRAY, INK, RED, I, bars, chapter, clips_of, film, kin, scard, year

BLUE, ICE, GOLD_HI, LIGHT_HI = "#2f6db5", "#6fa8dc", "#e9b44c", "#f3d9a4"


def _rows(name: str) -> list[dict]:
    with open(DATA / f"{name}.csv", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def _s(name: str) -> dict[str, float]:
    return {r["date"]: float(r["value"]) for r in _rows(name)}


# ---------------------------------------------------------------- 숫자 (조사 원자료 CSV 에서 계산)
ASSETS = _s("isl_bank_assets")                                              # 세 은행 자산, 십억 크로나 (SIC 21장 표 1)
GDP = {d[:4]: v for d, v in _s("isl_gdp").items()}                          # 명목 GDP, 십억 크로나 (통계청)
XG = {("2008-06" if d.startswith("2008") else d[:4]): v / GDP[d[:4]] for d, v in ASSETS.items()}   # 자산 ÷ GDP
POP08 = _s("isl_pop")["2008-01-01"]                                          # 315,459명
ISK_USD, KRW_USD = 79.26, 1046.80                                            # 2008-06-30 (아이슬란드 중앙은행 · FRED)
PER_HEAD = ASSETS["2008-06-30"] * 1e9 / POP08 / ISK_USD * KRW_USD            # 국민 1명당 은행 자산 ≈ 6.04억 원
TENX = ASSETS["2008-06-30"] / ASSETS["2003-12-31"]                           # 9.95 → 약 10배
MARINE = {int(d[:4]): v for d, v in _s("isl_marine").items()}                # 상품 수출 중 수산물 %
OMX = _s("isl_omxi")
OMX_DAY = 1 - OMX["2008-10-14"] / OMX["2008-10-08"]                          # 77%
OMX_ALL = 1 - OMX["2009-06-30"] / OMX["2007-07-18"]                          # 97%
EUR_D, EUR_M = _s("isl_eur_d"), _s("isl_eur_m")
EUR = [[year(d), v] for d, v in EUR_M.items() if d < "2008-09-01"] + [[year(d), v] for d, v in EUR_D.items()] + \
      [[year(d), v] for d, v in EUR_M.items() if "2009-01-01" <= d < "2009-03-01"]
EUR0, EUR_LOW = 92.39, 81.72                                                 # 2008-01-03 · 2007-07-24 (중앙은행 공식 환율)
EUR_TOP = max(EUR_D.values())                                                # 2008-12-01 187.00
KRONA_LOSS = 1 - EUR0 / EUR_TOP                                              # 크로나 가치 51% 증발
UNEMP = {d[:4]: v for d, v in _s("isl_unemp").items()}
GROW = {d[:4]: v for d, v in _s("isl_growth").items()}
TWO_YR = (1 + GROW["2009"] / 100) * (1 + GROW["2010"] / 100) - 1             # −10.3%
VIS = {int(d[:4]): v for d, v in _s("isl_visitors").items()}
VIS_X = VIS[2018] / VIS[2010]                                                # 4.79배
REF10 = 134_392 / (134_392 + 2_599)                                          # 유효표 중 반대 98.1%
REF11 = 103_207 / (103_207 + 69_462)                                         # 59.8%
PER_ICESAVE = 3.8e9 / 319_368                                                # 협정대로였다면 1명당 ≈ 11,898 유로
assert round(XG["2003"], 1) == 1.6 and round(XG["2005"]) == 5 and round(XG["2008-06"], 1) == 9.0 and round(TENX) == 10
assert POP08 == 315_459 and round(PER_HEAD / 1e8) == 6 and MARINE[1949] == 97.5 and min(MARINE[y] for y in range(1990, 2000)) > 200 / 3
assert round(OMX_DAY * 100) == 77 and round(OMX_ALL * 100) == 97 and EUR_TOP == 187.0 and round(KRONA_LOSS * 100) == 51
assert UNEMP["2007"] == 2.5 and UNEMP["2010"] == 8.3 and UNEMP["2010"] / UNEMP["2007"] > 3 and round(TWO_YR * 100) == -10
assert round(VIS_X, 1) == 4.8 and round(VIS[2010] / 1e4) == 49 and round(VIS[2018] / 1e4) == 234
assert round(REF10 * 100, 1) == 98.1 and round(REF11 * 100, 1) == 59.8 and round(PER_ICESAVE / 1000) == 12

P = "assets/img/isl_"
IMAGES = {k: P + v for k, v in {
    "salt": "saltfish_kirkjusandur_pre1898.jpg", "harbour": "reykjavik_harbour_1910_fish.jpg", "dry": "reykjavik_fish_drying_1900.jpg",
    "flakes": "cod_flakes_isafjordur_1907.jpg", "fiord": "cod_on_fiord_isafjordur_1907.jpg", "taylor": "reykjavik_1862_taylor.jpg",
    "women": "women_working_1862_taylor.jpg", "lands": "landsbanki_austurstraeti_1923.jpg", "wash": "women_washing_saltfish_1910s.jpg",
    "trawler": "trawler_jon_forseti_1908_1920.jpg", "carts": "saltfish_handcarts_harbour_1914.jpg", "kirkju": "kirkjusandur_fish_house_1920.jpg",
    "haarde": "haarde_pentagon_2006_usdod.jpg", "sale": "althingi_for_sale_imf_sign.jpg", "modis": "iceland_modis_2019.jpg",
    "volcano": "eyjafjallajokull_hotspots_2010.jpg", "cod": "cod_gadus_callarias_1897.jpg", "parl": "parliament_river_1890.jpg",
}.items()}
RVK, LON, AMS, FRA = (-21.94, 64.15), (-0.13, 51.51), (4.9, 52.37), (8.68, 50.11)
WAS, MOS, WAR, OSL = (-77.04, 38.9), (37.62, 55.75), (21.01, 52.23), (10.75, 59.91)
ISL_P = {"lon0": -14.5, "lat0": 64.95, "kx": 70}          # 아이슬란드가 화면 왼쪽 절반에 크게
NA_P = {"lon0": -6.0, "lat0": 59.0, "kx": 24}             # 레이캬비크 ↔ 런던·프랑크푸르트
UK_P = {"lon0": -8.0, "lat0": 58.5, "kx": 26}             # 레이캬비크 ↔ 런던·암스테르담
IMF_P = {"lon0": -30.0, "lat0": 54.0, "kx": 10.5}         # 워싱턴 ↔ 레이캬비크 ↔ 모스크바
CAL = {"x": 960, "y": 255, "cw": 250, "ch": 215, "gap": 32}
DAYS = [["2008.9", 29, "월"], ["10월", 6, "월"], ["10월", 7, "화"], ["10월", 8, "수"], ["10월", 9, "목"]]


def dx(i: int) -> float:
    """달력 i 번째 날짜 종이의 가운데 x."""
    w = len(DAYS) * (CAL["cw"] + CAL["gap"]) - CAL["gap"]
    return CAL["x"] - w / 2 + i * (CAL["cw"] + CAL["gap"]) + CAL["cw"] / 2


def bar1(t, x, base, v, vmax, label, color, val, w=200, hmax=560, vs=54) -> dict:
    """막대 하나 (여러 막대를 서로 다른 순간에 세울 때)."""
    return bars(t, x, base, [(v, label, color, val)], w=w, hmax=hmax * v / vmax, vs=vs)[0]


def eur_chart(t, t2, **kw) -> dict:
    return I("chart", t, t2=t2, box=[250, 170, 1200, 760], data=EUR, xr=[2007.0, 2009.15], yr=[60, 200], color=BLUE, width=8,
             xt=[[2007, "2007"], [2008, "2008"], [2009, "2009"]], yt=[[60, "60"], [100, "100"], [150, "150"], [200, "200크로나"]],
             label="1유로 = ? 크로나 (아이슬란드 중앙은행)", **kw)


def iceland() -> dict:
    beats = [
        # ================================================================ 훅 (0~35초): GDP의 9배 → 일주일 → 총리 연설 → 1명당 6억 → 반전 3가지
        pbeat(5, "인구 31만여 명, 대구를 말려 팔던 섬나라.| 이 나라 은행 세 곳이| 나라 경제의 *9배*까지 커졌습니다.| 그리고 *일주일*도 안 돼 무너졌죠.",
              {"kind": "items", "items": [
                  I("photo", 0, img="salt", x=640, y=420, w=900, h=643, rot=-0.02, enter="none", pan=[[0.35, 0.5], [0.6, 0.5]],
                    caption="소금 대구를 말리던 레이캬비크 해안 (1898년 이전)"),
                  kin("은행 3곳의 덩치", -0.3, x=1480, y=170, size=92, maxW=640),
                  I("num", 0, v=9, v0=9, suf="배", x=1480, y=440, size=210, color=RED, enter="big", **{"from": 1.15}),
                  I("text", 0.2, s="나라 경제(GDP)의 몇 배", x=1480, y=550, size=46, font="hand", color=GRAY),
                  I("text", "week", s="일주일 만에 붕괴", x=1480, y=700, size=74, color=RED, enter="slam"),
              ]}, hook=True, mus="hook", cue={"week": "일주일도"}, shake=[(0.3, 0.6), ("week", 0.4)], amb=("sea", 0.16), prop="isl_cod",
              react="shock", cam=[(0.0, 960, 440, 1.04, 0.1), ("week", 960, 440, 1.0, 1.2)]),
        pbeat(5, "바로 *아이슬란드*입니다.| 2008년 10월 6일,| 총리는 TV 연설을 이렇게 끝맺었습니다.| *신이여, 아이슬란드를 축복하소서.*",
              {"kind": "items", "trans": "flash", "items": [
                  I("map", 0, proj=ISL_P, hi=[{"iso": "ISL", "color": GOLD_HI, "t": 0.1}],
                    labels=[{"s": "아이슬란드", "lon": -18.4, "lat": 65.0, "size": 64, "t": "isl"}],
                    pins=[{"lon": RVK[0], "lat": RVK[1], "t": "isl", "label": "레이캬비크"}]),
                  I("photo", 0.3, img="haarde", x=1420, y=258, w=700, h=450, rot=0.03, caption="게이르 하르데 총리 (2006년 미 국방부 방문)", enter="slap"),
                  kin("신이여, / 아이슬란드를 / *축복하소서*", "god", x=1420, y=710, size=90, maxW=660, step=0.22),
              ]}, hook=True, hook_cue="god", cue={"isl": "아이슬란드입니다.", "god": "신이여,"}, amb=("wind", 0.14), react="shock"),
        pbeat(5, "2008년 6월 기준으로 나눠 보면| 국민 1명당 은행 자산이 *약 6억 원*.| 어부의 나라가 어떻게| 이런 *은행 강국*이 됐을까요?",
              {"kind": "items", "trans": "zoom", "items": [
                  I("photo", 0, img="modis", x=600, y=420, w=820, h=678, rot=-0.02, enter="none", caption="위성에서 본 아이슬란드 (NASA)"),
                  I("text", 0.2, s="은행 자산 14조 4,370억 크로나 ÷ 315,459명", x=1480, y=170, size=38, font="hand", color=GRAY, maxW=620),
                  I("num", "six", v=6, v0=0, roll=0.9, pre="약 ", suf="억 원", x=1480, y=340, size=130, color=RED, enter="slam"),
                  I("text", "six", dt=0.3, s="국민 1명당 은행 자산", x=1480, y=450, size=52, color=INK),
                  I("icon", "pow", name="bank", x=1480, y=660, s=1.1, enter="pop"),
              ]}, hook=True, hook_cue="six", cue={"six": "약", "pow": "강국이"}, amb=("wind", 0.12), react="think", quip=("six", "6억?!", 0.5)),
        pbeat(5, "여기엔 *숨은 반전이 세 가지* 있습니다.| 그 돈은 아이슬란드 돈이 아니었다는 것,| 영국이 꺼낸 *테러 방지법*,| 그리고 국민이 두 번이나 거부한 *빚의 결말*.",
              {"kind": "items", "trans": "drop", "bg": "cork", "items": [
                  I("timeline", 0, x=960, y=400, w=1600, range=[1940, 2030], step=10, size=48,
                    ev=[[1949, "수출 97%\n물고기", 0.2, -1], [2003, "은행\n민영화", 0.4, 1], [2008, "일주일\n붕괴", 0.6, -1],
                        [2010, "국민투표", "r3", 1], [2016, "빚의\n결말", "r3", -1]]),
                  kin("숨은 반전 *3가지*", 0.2, x=1210, y=120, size=92, maxW=900),
                  I("tag", "r1", x=480, y=650, label="① 남의 돈", w=400, h=100, size=50),
                  I("tag", "r2", x=960, y=650, label="② 테러 방지법", w=440, h=100, size=50, seed=2),
                  I("tag", "r3", x=1440, y=650, label="③ 빚의 결말", w=420, h=100, size=50, seed=3),
              ]}, hook=True, hook_cue="r1", cue={"r1": "그", "r2": "영국이", "r3": "그리고"}, react="point", amb=("room", 0.08)),

        # ================================================================ 1장: 대구의 나라
        pbeat(5, "1942년 미국 정부가 찍은 기록영화 속 아이슬란드.| 그린란드와 노르웨이 사이,| *북대서양 한가운데*의 섬입니다.",
              {"kind": "items", "trans": "page", "items": [
                  film(0, [("iceland1942_title", 2.4), ("iceland1942_route_map", 4.2), ("iceland1942_relief_map", 3.4)], x=660, y=410, w=1040, h=700,
                       frame="tv", label="〈ICELAND〉 1942, 미 전략사무국 기록영화"),
                  kin("북대서양 / *한가운데*", "mid", x=1590, y=420, size=96, maxW=420, step=0.25),
                  I("text", 0.3, s="1942년 기록영화", x=1590, y=200, size=48, font="hand", color=GRAY),
              ]}, chap="1장 · *대구*의 나라", mus="setup", hook=True, hook_cue="mid", cue={"mid": "북대서양"}, amb=("wind", 0.2), prop="ship",
              react="happy"),
        pbeat(5, "이 섬을 먹여 살린 건| 차가운 바다의 *대구*였습니다.| 바닷가 자갈밭 가득| 소금에 절인 대구를 깔아 말렸죠.",
              {"kind": "items", "trans": "zoom", "items": [
                  I("photo", 0, img="dry", x=640, y=410, w=940, h=690, rot=-0.02, enter="none", caption="레이캬비크, 생선 말리는 해안 (1900년 무렵)"),
                  I("photo", 0.3, img="cod", x=1500, y=290, w=600, h=339, rot=0.03, caption="대서양 대구 (1897년 그림)", enter="slap", kbz=False),
                  I("text", "salt", s="소금에 절여 말린 대구", x=1500, y=640, size=56, color=INK, enter="slam"),
                  I("underline", "salt", dt=0.3, x=1500, y=665, w=520, color=RED, width=8),
              ]}, cue={"cod": "대구였습니다.", "salt": "소금에"}, amb=("sea", 0.2), react="happy"),
        pbeat(5, "1907년 미국 잡지에 실린 사진입니다.| 피오르 해안이| *끝도 없이* 대구로 덮여 있죠.",
              {"kind": "items", "trans": "slide", "items": [
                  I("photo", 0, img="fiord", x=520, y=420, w=600, h=690, rot=-0.03, enter="none", caption="이사피외르뒤르 피오르 (1907)"),
                  I("photo", 0.4, img="flakes", x=1080, y=440, w=560, h=650, rot=0.03, caption="대구 말리는 마을 (1907)", enter="slap"),
                  kin("끝도 / *없이*", "end", x=1620, y=360, size=110, maxW=360, step=0.25),
                  I("text", 0.6, s="〈Popular Science Monthly〉 1907", x=1620, y=640, size=38, font="hand", color=GRAY, maxW=380),
              ]}, hook=True, hook_cue="end", cue={"end": "끝도"}, amb=("sea", 0.16), react="shock", quip=("end", "전부 대구?!", 0.5)),
        pbeat(5, "1862년, 미국 작가 베이어드 테일러는| 레이캬비크를 이렇게 그렸습니다.| 항구와 교회,| 그리고 *어부의 오두막*.",
              {"kind": "items", "trans": "page", "items": [
                  I("photo", 0, img="taylor", x=680, y=410, w=900, h=652, rot=-0.02, enter="none", pan=[[0.3, 0.45], [0.7, 0.55]],
                    caption="베이어드 테일러의 레이캬비크 스케치 (1862)"),
                  kin("*어부의* / 오두막", "hut", x=1600, y=380, size=100, maxW=380, step=0.25),
                  I("text", "port", s="항구 · 교회", x=1600, y=640, size=60, font="hand", color=INK),
                  I("text", 0.4, s="미국 의회도서관 소장", x=1600, y=180, size=40, font="hand", color=GRAY),
              ]}, cue={"port": "항구와", "hut": "어부의"}, amb=("birds", 0.14), react="happy"),
        pbeat(5, "다른 그림엔 이런 글씨도 있죠.| 파이프를 문 남자 옆엔 *남자 일하는 중*,| 생선을 나르는 여자들 옆엔| *아이슬란드 여자들 일하는 중*.",
              {"kind": "items", "trans": "zoom", "items": [
                  I("photo", 0, img="women", x=660, y=410, w=980, h=662, rot=-0.02, enter="none", caption="테일러의 스케치 〈Man working · Icelandic women working〉"),
                  I("text", 0.3, s="Man working", x=1560, y=230, size=56, font="hand", color=GRAY),
                  I("text", "man", s="남자 일하는 중", x=1560, y=320, size=66, color=INK, enter="slam"),
                  I("text", 0.5, s="Icelandic women working", x=1560, y=520, size=46, font="hand", color=GRAY, maxW=460),
                  I("text", "wom", s="여자들 일하는 중", x=1560, y=610, size=66, color=RED, enter="slam"),
              ]}, hook=True, hook_cue="wom", cue={"man": "남자", "wom": "생선을"}, amb=("sea", 0.12), react="think", quip=("wom", "남자는 구경만?!", 0.6)),
        pbeat(5, "숫자로 보면 더 분명합니다.| 1949년엔 수출품의 *97.5%*가 물고기였고,| 1990년대에도| *3분의 2*가 넘었습니다.",
              {"kind": "items", "trans": "drop", "items": [
                  I("chart", 0.1, t2="y90", box=[250, 170, 1220, 760], data=[[y + 0.5, v] for y, v in MARINE.items() if y < 2000], xr=[1945, 2000],
                    yr=[0, 100], color=BLUE, width=8, fill="rgba(47,109,181,0.12)", xt=[[1945, "1945"], [1960, "1960"], [1975, "1975"], [1990, "1990"]],
                    yt=[[0, "0"], [50, "50%"], [100, "100%"]], label="상품 수출 중 수산물 비중 (아이슬란드 통계청)",
                    ref={"y": 200 / 3, "label": "3분의 2", "t": "two", "color": RED},
                    marks=[{"x": 1949.5, "label": "97.5%", "t": "y49", "dy": -40, "dx": 40}]),
                  I("num", 0, v=97.5, v0=97.5, dec=1, suf="%", x=1560, y=300, size=150, color=RED, enter="big", **{"from": 1.15}),
                  I("text", 0.3, s="1949년 · 수출 중 물고기", x=1560, y=410, size=46, font="hand", color=INK),
                  I("text", "two", s="1990년대 3분의 2 넘게", x=1560, y=600, size=56, color=INK, enter="slam"),
                  I("icon", 0.3, name="isl_cod", x=1560, y=760, s=1.0, enter="pop"),
              ]}, hook=True, hook_cue="y49", cue={"y49": "97.5%가", "y90": "1990년대에도", "two": "3분의"}, amb=("sea", 0.12), react="proud"),
        pbeat(5, "1942년 수도 레이캬비크의 항구.| 어선과 화물선이| 부두를 빼곡히 메웠습니다.",
              {"kind": "items", "trans": "slide", "items": [
                  film(0, [("reykjavik1942_aerial_city", 2.6), ("reykjavik1942_harbour_pan", 2.8), ("reykjavik1942_fishing_boats", 1.4),
                           ("reykjavik1942_quay_people", 2.8), ("reykjavik1942_cargo_dock", 2.6)], x=680, y=410, w=1060, h=700,
                       frame="film", label="1942년 레이캬비크 항구 (미 전략사무국 기록영화)"),
                  kin("1942년 / *레이캬비크*", 0.3, x=1590, y=360, size=92, maxW=430, step=0.25),
                  I("icon", "boat", name="ship", x=1590, y=640, s=1.0, enter="pop"),
              ]}, cue={"boat": "어선과"}, amb=("sea", 0.22), react="happy"),
        pbeat(5, "이 작은 나라의 큰 은행 둘,| 란즈방키와 뷔나다르방키는| 오랫동안 *나라가 주인*이었습니다.",
              {"kind": "items", "trans": "page", "items": [
                  I("photo", 0, img="lands", x=640, y=420, w=940, h=644, rot=-0.02, enter="none", pan=[[0.4, 0.5], [0.55, 0.45]],
                    caption="레이캬비크 중심가의 란즈방키 (1920년대)"),
                  I("text", 0.3, s="란즈방키 · 뷔나다르방키", x=1500, y=240, size=50, color=INK, maxW=560),
                  I("stamp", "own", s="국영 은행", x=1500, y=480, r=140, rot=-0.15),
                  I("text", "own", dt=0.3, s="나라가 주인", x=1500, y=700, size=64, font="hand", color=RED),
              ]}, hook=True, hook_cue="own", cue={"own": "나라가"}, amb=("street", 0.12), react="think"),

        # ================================================================ 2장: 은행 강국
        pbeat(5, "그런데 2003년, 나라가 두 은행 지분을 모두 팝니다.| 란즈방키는 비외르골뷔르 부자의 회사에,| 뷔나다르방키는 독일 은행이 낀 투자단에.| 그해 3월, 정부 지분은 *0*이 되죠.",
              {"kind": "items", "trans": "drop", "items": [
                  scard(0, 660, 430, 1000, 600, [("2003년 민영화 (재구성)", 40, "hand", GRAY), ("란즈방키 45.8%", 70, "serif", INK),
                                               ("→ 삼손 (비외르골뷔르 부자)", 46, "hand", INK), ("뷔나다르방키 45.8%", 70, "serif", INK),
                                               ("→ 독일 은행이 낀 투자단", 46, "hand", INK)], rot=-0.02, seed=5),
                  I("icon", 0.3, name="bank", x=1520, y=230, s=1.1, enter="pop"),
                  I("num", "zero", v=0, v0=45.8, roll=0.9, suf="%", x=1520, y=520, size=170, color=RED, enter="slam"),
                  I("text", "zero", dt=0.3, s="정부 지분 (2003년 3월)", x=1520, y=640, size=48, font="hand", color=INK),
              ]}, chap="2장 · *은행 강국*", mus="build1", hook=True, hook_cue="zero", cue={"zero": "0이"}, amb=("office", 0.12), react="think",
              prop="bank"),
        pbeat(5, "그 뒤로 은행이 폭발적으로 커집니다.| 세 은행 자산은 2003년 말 1조 4,510억 크로나에서| 2008년 6월 *14조 4,370억 크로나*.| 4년 반 만에 *10배*입니다.",
              {"kind": "items", "trans": "zoom", "items": [
                  *bars(0.2, 330, 770, [(v, ("2008.6" if d.startswith("2008") else d[:4]), RED if d.startswith("2008") else INK, f"{v / 1000:.1f}조")
                                        for d, v in ASSETS.items()], w=130, gap=50, hmax=520, vs=44, step=0.15),
                  I("text", 0.1, s="세 은행 자산 (크로나, 의회 조사위원회)", x=780, y=150, size=44, font="hand", color=GRAY),
                  I("num", "ten", v=10, v0=1, roll=0.8, suf="배", x=1620, y=380, size=170, color=RED, enter="slam"),
                  I("text", "ten", dt=0.3, s="4년 반 만에", x=1620, y=500, size=56, font="hand", color=INK),
                  I("text", "big", s="14조 4,370억", x=1620, y=680, size=60, color=RED, enter="slam"),
              ]}, hook=True, hook_cue="ten", cue={"big": "14조", "ten": "10배입니다."}, amb=("office", 0.12), react="shock"),
        pbeat(5, "나라 경제와 견주면 더 놀랍습니다.| 2003년 GDP의 1.6배였던 은행 자산이| 2005년엔 5배,| 2008년 6월엔 *9배*.",
              {"kind": "items", "trans": "slide", "items": [
                  I("isl_squares", 0, x=960, y=480, sq=180, cols=5, label="세 은행 자산", base="나라 경제 1년치",
                    steps=[["2003", round(XG["2003"], 2), "y03"], ["2005", round(XG["2005"], 2), "y05"], ["2008.6", round(XG["2008-06"], 2), "y08"]]),
              ]}, hook=True, hook_cue="y08", cue={"y03": "2003년", "y05": "2005년엔", "y08": "2008년"}, shake=[("y08", 0.5)], amb=("office", 0.1),
              react="shock", quip=("y08", "9배?!", 0.6)),
        pbeat(5, "의회 조사위원회는 보고서에 이렇게 씁니다.| 금융이 경제의 3배면 정부가 규칙을 정할 수 있지만,| *9배면 역할이 뒤바뀐다*.| 아이슬란드가 그랬다.",
              {"kind": "items", "trans": "drop", "items": [
                  I("clip", 0, x=680, y=430, w=1040, h=720, rot=-0.02, mast="아이슬란드 의회 특별조사위원회 보고서 · 2010.4 (재구성)",
                    head="9배면 뒤바뀐다", hs=110, sub="금융이 경제의 3배면 정부가 규칙을 정한다", date="아이슬란드가 그랬다"),
                  scard(0.3, 1530, 270, 500, 200, [("경제의 3배", 64, "serif", INK), ("규칙은 정부가", 46, "hand", GRAY)], rot=0.02),
                  scard("t9", 1530, 590, 500, 220, [("경제의 9배", 76, "serif", RED), ("역할이 뒤바뀜", 50, "hand", RED)], rot=-0.02, seed=4),
              ]}, cue={"t9": "9배면"}, amb=("office", 0.1), react="think"),
        pbeat(5, "2007년 7월, 주가지수는 *9,016*으로 꼭대기를 찍었고,| 크로나도 1유로에 81.72크로나로| 가장 비싼 값이었습니다.| 대출은 해마다 평균 *50%*씩 늘었죠.",
              {"kind": "items", "trans": "zoom", "items": [
                  I("icon", 0, name="chart", x=560, y=330, s=2.2, enter="big"),
                  I("num", 0, v=9016, v0=9016, x=560, y=650, size=170, color=RED, enter="big", **{"from": 1.15}),
                  I("text", 0.3, s="주가지수 OMXI15 꼭대기 (2007.7.18)", x=560, y=770, size=44, font="hand", color=INK),
                  scard(0.3, 1440, 270, 640, 270, [("2007년 7월 24일", 42, "hand", GRAY), ("1유로 = 81.72크로나", 64, "serif", INK),
                                                  ("크로나가 가장 비쌌던 날", 44, "hand", RED)], rot=0.02),
                  I("circle", "kr", x=1440, y=285, rx=280, ry=60, width=8),
                  I("stamp", "loan", s="매년 +50%", x=1440, y=590, r=130, rot=-0.15),
                  I("text", "loan", dt=0.3, s="대출 증가율 (2004년~붕괴, 평균)", x=1440, y=770, size=42, font="hand", color=INK),
              ]}, hook=True, hook_cue="top", cue={"top": "9,016으로", "kr": "81.72크로나로", "loan": "대출은"}, shake=[("top", 0.4)], amb=("ticker", 0.14),
              react="proud"),
        pbeat(5, "대구를 말리던 바로 그 해안, 키르큐산두르엔| 훗날 *은행 본사*가 들어섭니다.| 어부의 나라가| *은행 강국*이 된 거죠.",
              {"kind": "items", "trans": "page", "items": [
                  I("photo", 0, img="salt", x=620, y=410, w=900, h=643, rot=-0.02, enter="none", pan=[[0.6, 0.5], [0.4, 0.55]],
                    caption="키르큐산두르 해안의 소금 대구 (1898년 이전)"),
                  I("photo", 0.4, img="kirkju", x=1470, y=270, w=640, h=402, rot=0.03, caption="키르큐산두르 생선 가공장 (1920년 무렵)", enter="slap"),
                  I("text", "hq", s="→ 훗날 은행 본사", x=1470, y=600, size=60, color=RED, enter="slam"),
                  kin("어부의 나라 → / *은행 강국*", "pow", x=1470, y=745, size=90, maxW=640, step=0.2),
              ]}, hook=True, hook_cue="hq", cue={"hq": "은행", "pow": "어부의"}, amb=("sea", 0.14), react="proud"),

        # ================================================================ 반전 1: 그 돈은 아이슬란드 돈이 아니었다
        pbeat(5, "첫 번째 반전.| 그 돈은| *아이슬란드 돈이 아니었습니다*.",
              {"kind": "items", "dark": True, "trans": "tear", "items": [
                  *chapter("반전 1", "남의 돈이었다", "해외 채권 · 인터넷 예금", sub_cue="not"),
              ]}, chap="반전 1 · *남의 돈*이었다", hook=True, mus="drop", cue={"not": "아이슬란드"}, prop="globe",
              sfx=[{"at": 0.05, "type": "chalk", "gain": 0.4}]),
        pbeat(5, "2005년 한 해에만 세 은행이| 해외 채권시장에서 *140억 유로*를 빌립니다.| 그해 아이슬란드 GDP보다| 많은 돈이었죠.",
              {"kind": "items", "trans": "slide", "items": [
                  I("map", 0, proj=NA_P, hi=[{"iso": "ISL", "color": GOLD_HI, "t": 0.1}, *[{"iso": c, "color": LIGHT_HI, "t": "bond"} for c in ("GBR", "DEU", "NLD", "LUX")]],
                    pins=[{"lon": RVK[0], "lat": RVK[1], "t": 0.2, "label": "레이캬비크"}, {"lon": LON[0], "lat": LON[1], "t": "bond", "label": "런던"},
                          {"lon": FRA[0], "lat": FRA[1], "t": "bond", "label": "프랑크푸르트"}],
                    routes=[{"pts": [list(LON), [-12, 60], list(RVK)], "t": "bond", "dur": 1.6, "color": RED, "icon": "moneybag", "is": 0.45},
                            {"pts": [list(FRA), [-4, 63], list(RVK)], "t": "bond", "dur": 1.9, "color": RED, "icon": "moneybag", "is": 0.45}]),
                  I("text", "amt", s="140억 유로", x=1500, y=260, size=110, color=RED, enter="slam", stroke="#fbf8f1"),
                  I("text", "amt", dt=0.3, s="2005년 · 해외 채권", x=1500, y=360, size=48, font="hand", color=INK, stroke="#fbf8f1"),
                  I("text", "gdp", s="그해 GDP보다 많음", x=1500, y=480, size=64, color=INK, enter="slam", stroke="#fbf8f1"),
              ]}, hook=True, hook_cue="amt", cue={"bond": "해외", "amt": "140억", "gdp": "GDP보다"}, amb=("sea", 0.12), react="shock"),
        pbeat(5, "2006년 10월엔 영국에| 인터넷 예금 *아이스세이브*를 엽니다.| 영국 예금은 7억 7,400만 파운드에서| 최고 *49억 파운드*까지,| 6배 넘게 불어났죠.",
              {"kind": "items", "trans": "zoom", "items": [
                  I("photo", 0, img="parl", x=600, y=420, w=900, h=676, rot=-0.02, enter="none", caption="런던 템스강과 국회의사당 (1890년대 컬러 인쇄)"),
                  scard(0.3, 1490, 200, 560, 170, [("ICESAVE", 70, "serif", BLUE), ("2006.10 영국 인터넷 예금", 38, "hand", GRAY)], rot=0.02),
                  bar1("p06", 1360, 790, 774, 4900, "2006년 말", INK, "7.7억 £", w=170, hmax=380, vs=46),
                  bar1("p49", 1640, 790, 4900, 4900, "최고", RED, "49억 £", w=170, hmax=380, vs=46),
                  I("text", "six", s="6배 넘게", x=1480, y=345, size=56, color=RED, enter="slam"),
              ]}, hook=True, hook_cue="p49", cue={"ice": "아이스세이브를", "p06": "7억", "p49": "49억", "six": "6배"}, amb=("street", 0.12), react="shock"),
        pbeat(5, "2008년 5월엔 네덜란드에서도 문을 엽니다.| 2007년 말, 세 은행이 해외에서 받은 예금은| 중앙은행 외환보유액의 *8배*.| 나라 전체 단기 빚은 *16배*였습니다.",
              {"kind": "items", "trans": "drop", "items": [
                  I("isl_squares", 0, x=960, y=560, sq=100, cols=8, inner="달러", innerSize=0.32, dec=0, from0=1, base="외환보유액 1", label="2007년 말",
                    steps=[["해외 예금", 8, "x8"], ["단기 빚", 16, "x16"]]),
                  I("flagimg", 0.1, code="nl", x=480, y=200, w=240, h=160),
                  I("text", 0.3, s="2008년 5월 · 네덜란드에도 개설", x=1000, y=215, size=50, color=INK, enter="slam"),
              ]}, hook=True, hook_cue="x16", cue={"x8": "8배.", "x16": "16배였습니다."}, shake=[("x16", 0.5)], amb=("office", 0.1), react="shock"),
        pbeat(5, "실제로 2008년 3월 말, 한 주말에만| 아이스세이브에서 *1억 9,300만 파운드*가 빠져나갔고,| 중앙은행 총재들은 총리에게 보고합니다.| 이런 유출이면 *6일* 버틸 수 있다고.",
              {"kind": "items", "trans": "page", "items": [
                  scard(0, 660, 430, 1000, 620, [("2008년 4월 1일 · 중앙은행 → 총리 (재구성)", 38, "hand", GRAY), ("지난 주말 아이스세이브에서", 56, "serif", INK),
                                               ("1억 9,300만 파운드", 86, "serif", RED), ("빠져나감", 56, "serif", INK)], rot=-0.02, seed=9),
                  I("icon", 0.3, name="hourglass", x=1540, y=300, s=1.3, enter="pop"),
                  I("num", "six", v=6, v0=30, roll=0.9, suf="일", x=1540, y=600, size=170, color=RED, enter="slam"),
                  I("text", "six", dt=0.3, s="버틸 수 있는 날", x=1540, y=720, size=50, font="hand", color=INK),
              ]}, hook=True, hook_cue="six", cue={"six": "6일"}, amb=("office", 0.12), react="shock", quip=("six", "6일?!", 0.5)),

        # ================================================================ 3장: 무너진 일주일
        pbeat(5, "2008년 가을,| 운명의 *일주일*이 옵니다.",
              {"kind": "items", "dark": True, "trans": "burn", "items": [
                  *chapter("3장", "무너진 일주일", "2008년 10월, 레이캬비크", sub_cue="week"),
              ]}, chap="3장 · *일주일*", hook=True, mus="tension", cue={"week": "일주일이"}, prop="clock",
              sfx=[{"at": 0.05, "type": "chalk", "gain": 0.4}]),
        pbeat(5, "시작은 9월 29일.| 정부가 글리트니르 은행 지분 75%를| *6억 유로*에 사들이기로 합니다.| 사실상 국유화였죠.",
              {"kind": "items", "group": "week", "trans": "slide", "items": [
                  I("isl_week", 0, x=CAL["x"], y=CAL["y"], days=[[m, d, w, None, False] for m, d, w in DAYS], cw=CAL["cw"], ch=CAL["ch"], gap=CAL["gap"]),
                  I("stamp", "g75", x=dx(0), y=280, s="글리트니르", r=86, rot=-0.18, color=BLUE),
                  scard(0.4, 700, 620, 820, 300, [("9월 29일 · 정부 발표", 40, "hand", GRAY), ("글리트니르 지분 75%", 64, "serif", INK),
                                                ("6억 유로", 80, "serif", RED)], rot=-0.02, out="end", odur=0.3),
                  I("icon", 0.6, name="bank", x=1450, y=560, s=1.0, enter="pop", out="end", odur=0.3),
                  I("text", "nat", s="사실상 국유화", x=1450, y=770, size=56, color=RED, enter="slam", out="end", odur=0.3),
              ]}, hook=True, hook_cue="eur", cue={"g75": "글리트니르", "eur": "6억", "nat": "사실상"}, amb=("office", 0.14), react="think"),
        pbeat(5, "10월 6일, 긴급법이 통과되고| 하르데 총리가 TV 앞에 섭니다.| 최악의 경우 경제가 은행과 함께| *소용돌이에 빨려 들어가*| 나라가 부도날 수도 있다.",
              {"kind": "items", "group": "week", "items": [
                  I("stamp", 0.2, x=dx(1), y=280, s="긴급법", r=86, rot=0.15),
                  I("photo", "pm", img="haarde", x=600, y=615, w=720, h=400, frame="none", enter="slap", out="end", odur=0.3),
                  kin("*소용돌이*에 / 빨려 들어가", "vortex", x=1400, y=560, size=92, maxW=660, step=0.2, out="end", odur=0.3),
                  I("text", "def", s="국가 부도 가능성", x=1400, y=770, size=56, color=RED, enter="slam", out="end", odur=0.3),
              ]}, hook=True, hook_cue="vortex", cue={"pm": "하르데", "vortex": "소용돌이에", "def": "나라가"}, shake=[("vortex", 0.4)], amb=("wind", 0.16),
              react="sad"),
        pbeat(5, "다음 날 아침엔 *란즈방키*,| 저녁엔 *글리트니르*가| 금융감독청 손에 넘어갑니다.",
              {"kind": "items", "group": "week", "items": [
                  I("stamp", "land", x=dx(2), y=250, s="란즈방키", r=78, rot=-0.16),
                  I("stamp", "glit", x=dx(2) + 24, y=335, s="글리트니르", r=78, rot=0.14),
                  film(0, [("storm1942_ships_gale", 2.6), ("storm1942_ship_rope", 2.4), ("storm1942_waves_town", 2.5), ("storm1942_boat_waves", 2.1)],
                       x=740, y=620, w=760, h=400, frame="film", label="1942년 레이캬비크 폭풍 (기록영화 · 비유)", out="end", odur=0.3),
                  I("text", "land", s="아침 · 란즈방키", x=1480, y=560, size=58, color=INK, enter="slam", out="end", odur=0.3),
                  I("text", "glit", s="저녁 · 글리트니르", x=1480, y=690, size=58, color=RED, enter="slam", out="end", odur=0.3),
              ]}, hook=True, hook_cue="land", cue={"land": "아침엔", "glit": "저녁엔"}, shake=[("land", 0.4)], amb=("wind", 0.22), react="shock"),
        pbeat(5, "10월 8일 아침, 영국이 란즈방키 자산을 묶고,| 다음 날 마지막 남은 *카우프싱*까지.| IMF 표현대로, 은행 시스템의 85%가| *일주일도 안 돼* 무너졌습니다.",
              {"kind": "items", "group": "week", "items": [
                  I("stamp", "uk", x=dx(3), y=280, s="영국 동결", r=84, rot=-0.14, color=BLUE),
                  I("stamp", "kaup", x=dx(4), y=280, s="카우프싱", r=84, rot=0.16),
                  I("num", "pct", v=85, v0=0, roll=0.9, suf="%", x=620, y=610, size=170, color=RED, enter="slam"),
                  I("text", "pct", dt=0.3, s="은행 시스템 (IMF)", x=620, y=740, size=50, font="hand", color=INK),
                  kin("*일주일도* / 안 돼 붕괴", "wk", x=1380, y=630, size=96, maxW=700, step=0.2),
              ]}, hook=True, hook_cue="wk", cue={"uk": "영국이", "kaup": "카우프싱까지.", "pct": "85%가", "wk": "일주일도"}, shake=[("wk", 0.5)],
              amb=("wind", 0.18), react="sad"),
        pbeat(5, "증시가 다시 열린 날,| 은행 세 곳이 0으로 빠지며 지수는 77% 낮아졌고,| 꼭대기와 비교하면 이듬해 여름까지| *97%*가 사라집니다.",
              {"kind": "items", "trans": "zoom", "items": [
                  *bars(0.2, 380, 770, [(OMX["2007-07-18"], "2007.7 꼭대기", INK, "9,016"), (OMX["2008-10-08"], "2008.10.8", INK, "3,005"),
                                        (OMX["2008-10-14"], "10.14 재개", RED, "678"), (OMX["2009-06-30"], "2009.6", RED, "264")],
                        w=170, gap=110, hmax=540, vs=48, step=0.2),
                  I("text", 0.1, s="주가지수 OMXI15 (아이슬란드 중앙은행)", x=800, y=150, size=44, font="hand", color=GRAY),
                  I("text", "d77", s=f"−{OMX_DAY * 100:.0f}%", x=1600, y=290, size=110, color=RED, enter="slam"),
                  I("text", "d77", dt=0.3, s="재개 첫날 (은행 3곳 = 0)", x=1600, y=390, size=42, font="hand", color=INK),
                  I("text", "d97", s=f"−{OMX_ALL * 100:.0f}%", x=1600, y=610, size=160, color=RED, enter="slam"),
                  I("text", "d97", dt=0.3, s="꼭대기 대비 (2009.6)", x=1600, y=720, size=46, font="hand", color=INK),
              ]}, hook=True, hook_cue="d97", cue={"d77": "77%", "d97": "97%가"}, shake=[("d97", 0.5)], amb=("ticker", 0.14), react="shock"),
        pbeat(5, "크로나 값도 반토막.| 연초 1유로에 92크로나였던 환율은| 12월 1일 *187크로나*까지 치솟습니다.",
              {"kind": "items", "trans": "slide", "items": [
                  eur_chart(0.1, "top", drawFrom=2007.6, tip={"dec": 0, "suf": "크로나", "size": 46},
                            marks=[{"x": year("2008-01-03"), "y": EUR0, "label": "92", "t": "y0", "dy": 50},
                                   {"x": year("2008-12-01"), "y": EUR_TOP, "label": "187", "t": "top", "dy": -40, "dx": -60}]),
                  I("text", 0.3, s="크로나 가치", x=1560, y=250, size=56, font="hand", color=INK),
                  I("text", "half", s=f"−{KRONA_LOSS * 100:.0f}%", x=1560, y=400, size=150, color=RED, enter="slam"),
                  I("text", "half", dt=0.3, s="2008년 1월 → 12월 1일", x=1560, y=500, size=42, font="hand", color=GRAY),
                  I("icon", 0.4, name="coin", x=1560, y=680, s=1.1, enter="pop"),
              ]}, hook=True, hook_cue="top", cue={"half": "반토막.", "y0": "연초", "top": "187크로나까지"}, shake=[("top", 0.5)], amb=("ticker", 0.12),
              react="shock"),
        pbeat(5, "11월엔 IMF가 *21억 달러*를 빌려줍니다.| 서유럽 나라가 IMF 돈을 받은 건| 1976년 영국 이후 처음이었죠.| 북유럽과 러시아, 폴란드도| 최대 30억 달러를 보탭니다.",
              {"kind": "items", "trans": "drop", "items": [
                  I("map", 0, proj=IMF_P, hi=[{"iso": "ISL", "color": GOLD_HI, "t": 0.1}, {"iso": "USA", "color": LIGHT_HI, "t": "imf"},
                                              *[{"iso": c, "color": LIGHT_HI, "t": "nord"} for c in ("NOR", "SWE", "FIN", "DNK", "RUS", "POL")]],
                    pins=[{"lon": RVK[0], "lat": RVK[1], "t": 0.2, "label": "레이캬비크"}, {"lon": WAS[0], "lat": WAS[1], "t": "imf", "label": "워싱턴 (IMF)"}],
                    routes=[{"pts": [list(WAS), [-50, 58], list(RVK)], "t": "imf", "dur": 1.6, "color": RED, "icon": "moneybag", "is": 0.4},
                            {"pts": [list(OSL), [-5, 66], list(RVK)], "t": "nord", "dur": 1.4, "color": RED, "icon": "moneybag", "is": 0.3},
                            {"pts": [list(MOS), [10, 68], list(RVK)], "t": "nord", "dur": 1.8, "color": RED, "icon": "moneybag", "is": 0.3},
                            {"pts": [list(WAR), [0, 62], list(RVK)], "t": "nord", "dur": 1.6, "color": RED, "icon": "moneybag", "is": 0.3}]),
                  scard("imf", 600, 300, 520, 180, [("2008년 11월 · IMF", 42, "hand", GRAY), ("21억 달러", 76, "serif", RED)], rot=0.02),
                  I("text", "first", s="서유럽은 1976년 영국 이후 처음", x=600, y=470, size=44, font="hand", color=INK, stroke="#fbf8f1", maxW=560),
                  scard("nord", 1480, 700, 600, 180, [("북유럽·러시아·폴란드", 42, "hand", GRAY), ("최대 30억 달러", 70, "serif", RED)], rot=-0.02),
              ]}, hook=True, hook_cue="imf", cue={"imf": "21억", "first": "1976년", "nord": "북유럽과"}, amb=("office", 0.1), react="think"),
        pbeat(5, "충격은 컸습니다.| 2009년과 2010년, 두 해 동안 경제가 약 10% 줄었고,| 실업률은 2.5%에서 *8.3%*로| 3배 넘게 뜁니다.",
              {"kind": "items", "trans": "page", "items": [
                  film(0, [("storm1942_sunset_wreck", 2.2), ("storm1942_wreck_wing", 1.8), ("storm1942_wreck_tails", 1.3)], x=560, y=380, w=760, h=480,
                       frame="photo", label="폭풍 뒤 레이캬비크 (1942 · 비유)"),
                  *bars("un", 1180, 780, [(UNEMP[y], y, RED if y >= "2009" else INK, f"{UNEMP[y]}%") for y in ("2007", "2008", "2009", "2010")],
                        w=110, gap=50, hmax=420, vs=40, step=0.25),
                  I("text", 0.2, s="실업률 (아이슬란드 통계청)", x=1420, y=150, size=44, font="hand", color=GRAY),
                  I("text", "gdp", s=f"경제 {TWO_YR * 100:.0f}% (2009~2010)", x=560, y=760, size=56, color=RED, enter="slam"),
              ]}, hook=True, hook_cue="u83", cue={"gdp": "두", "un": "실업률은", "u83": "8.3%로"}, shake=[("u83", 0.4)], amb=("wind", 0.14), react="sad"),

        # ================================================================ 반전 2: 영국의 테러 방지법
        pbeat(5, "두 번째 반전.| 영국이 꺼내 든 건| *테러 방지법*이었습니다.",
              {"kind": "items", "dark": True, "trans": "tear", "items": [
                  *chapter("반전 2", "테러 방지법", "2008년 10월 8일 오전 10시 10분", sub_cue="law"),
              ]}, chap="반전 2 · 영국의 *테러 방지법*", hook=True, mus="drop", cue={"law": "테러"}, prop="isl_snow",
              sfx=[{"at": 0.05, "type": "chalk", "gain": 0.4}]),
        pbeat(5, "10월 8일 오전 10시 10분,| 영국은 「반테러·범죄·보안법」으로| 란즈방키 자산을 *동결*합니다.| 2001년에 만든 테러 대응 법이었죠.",
              {"kind": "items", "group": "freeze", "trans": "slide", "items": [
                  I("photo", 0, img="parl", x=560, y=420, w=820, h=616, rot=-0.02, enter="none", caption="런던 국회의사당 (1890년대)"),
                  scard(0.2, 1400, 400, 720, 500, [("영국 재무부 · 2008.10.8 (재구성)", 36, "hand", GRAY), ("란즈방키 동결 명령", 64, "serif", INK),
                                                 ("10시 10분 발효", 52, "serif", INK), ("근거: 반테러·범죄·보안법", 44, "serif", RED)], rot=0.02, seed=11),
                  I("isl_frost", 0.2, x=1400, y=400, w=720, h=500, rot=0.02, at="frz", dur=2.4),
                  I("stamp", "frz", dt=0.8, s="동결", x=1600, y=600, r=110, rot=-0.15, color=BLUE),
              ]}, hook=True, hook_cue="frz", cue={"frz": "동결합니다."}, amb=("wind", 0.16), react="shock"),
        pbeat(5, "그런데 동결 대상엔 란즈방키만이 아니라| *아이슬란드 정부*가 가진 돈까지| 들어 있었습니다.",
              {"kind": "items", "group": "freeze", "items": [
                  I("flagimg", "gov", x=1060, y=760, w=170, h=122),
                  I("text", "gov", dt=0.2, s="+ 아이슬란드 정부 돈까지", x=1480, y=780, size=56, color=RED, enter="slam", maxW=600),
                  I("circle", "gov", dt=0.4, x=1060, y=760, rx=120, ry=90, width=8),
              ]}, hook=True, hook_cue="gov", cue={"gov": "아이슬란드"}, shake=[("gov", 0.4)], react="shock", quip=("gov", "정부까지?!", 0.5)),
        pbeat(5, "아이슬란드 의회 조사위원회는| 영국이 이 법 없이도| 보통의 방법으로 같은 목적을 이룰 수 있었다고 봤습니다.| 동결은 이듬해 *6월 15일*에야 풀리죠.",
              {"kind": "items", "trans": "zoom", "items": [
                  I("map", 0, proj=UK_P, hi=[{"iso": "ISL", "color": GOLD_HI, "t": 0.1}, {"iso": "GBR", "color": "#b9d4ee", "t": 0.1}],
                    pins=[{"lon": RVK[0], "lat": RVK[1], "t": 0.2, "label": "레이캬비크"}, {"lon": LON[0], "lat": LON[1], "t": 0.2, "label": "런던"}],
                    routes=[{"pts": [list(LON), [-12, 60], list(RVK)], "t": 0.4, "dur": 1.6, "color": ICE, "icon": "isl_snow", "is": 0.4}]),
                  scard(0.3, 1530, 270, 520, 230, [("아이슬란드 의회 조사위원회", 38, "hand", GRAY), ("보통 방법으로도", 56, "serif", INK),
                                                 ("같은 목적 가능", 56, "serif", INK)], rot=0.02),
                  scard("rev", 1530, 640, 500, 190, [("동결 해제", 44, "hand", GRAY), ("2009.6.15", 80, "serif", RED)], rot=-0.02, seed=6),
              ]}, cue={"rev": "6월"}, amb=("sea", 0.12), react="think"),
        pbeat(5, "테러를 막으려고 만든 법이| *한 나라의 은행*을 겨눈 셈입니다.",
              {"kind": "items", "trans": "flash", "items": [
                  kin("테러를 막으려던 법이 / *한 나라의 은행을* / 겨누다", 0.1, x=960, y=360, size=110, maxW=1400, step=0.3),
                  I("icon", "bank", name="bank", x=1500, y=700, s=1.0, enter="pop"),
                  I("icon", "bank", dt=0.3, name="isl_snow", x=1660, y=640, s=0.7, enter="pop"),
              ]}, hook=True, hook_cue="bank", cue={"bank": "한"}, react="shock", quip=("bank", "테러?!", 0.5), amb=("wind", 0.12)),

        # ================================================================ 4장: 냄비와 프라이팬
        pbeat(5, "그해 겨울, 사람들이 거리로 나옵니다.| 11월 의회 발코니엔 이런 현수막이 걸렸죠.| *팝니다*, 크로나를 지우고 *21억 달러*.| IMF 대출과 같은 돈에 *팔렸다*는 거죠.",
              {"kind": "items", "trans": "drop", "items": [
                  I("photo", 0, img="sale", x=640, y=420, w=960, h=680, rot=-0.02, enter="none", fx=0.5, fy=0.5, caption="아이슬란드 의회 앞 (2008년 11월 22일)"),
                  I("circle", "sale", x=637, y=432, rx=120, ry=74, width=9),
                  scard(0.3, 1500, 250, 560, 230, [("발코니 현수막 (재구성)", 38, "hand", GRAY), ("TIL SÖLU = 팝니다", 58, "serif", INK),
                                                 ("KR → $2,100,000,000", 46, "serif", RED)], rot=0.02),
                  I("text", "usd", s="21억 달러 = IMF 대출", x=1500, y=470, size=54, color=INK, enter="slam"),
                  I("stamp", "sold", s="SOLD", x=1500, y=660, r=120, rot=-0.18),
              ]}, chap="4장 · *냄비*와 프라이팬", mus="setup", hook=True, hook_cue="sold", cue={"sale": "팝니다,", "usd": "21억", "sold": "팔렸다는"},
              amb=("crowd", 0.2), react="shock", prop="isl_pot"),
        pbeat(5, "2009년 1월 20일, 의회가 다시 열리자| 수천 명이 의회를 둘러싸고| *냄비와 프라이팬*을 두드립니다.| 이름하여 *주방용품 혁명*.",
              {"kind": "items", "trans": "zoom", "items": [
                  I("isl_pots", 0, x=960, y=660, n=4, sp=400, ps=1.6, pan0=True),
                  kin("*냄비*와 프라이팬 / *주방용품* 혁명", [0.3, 0.5, "rev", "rev"], x=960, y=215, size=96, maxW=1200),
              ]}, hook=True, hook_cue="pots", cue={"pots": "냄비와", "rev": "주방용품"}, amb=("crowd", 0.3), react="happy",
              sfx=[{"cue": "pots", "type": "clang", "gain": 0.35}, {"cue": "pots", "at": 0.45, "type": "clang", "gain": 0.3},
                   {"cue": "rev", "type": "clang", "gain": 0.3}]),
        pbeat(5, "엿새 뒤, 연립정부가 깨지고| 하르데 총리가 물러납니다.| 그는 2012년 특별법원에 섭니다.| 1905년에 생긴 이 법원의 *첫 재판*이었죠.",
              {"kind": "items", "trans": "slide", "items": [
                  I("clip", 0, x=680, y=430, w=1000, h=700, rot=-0.02, mast="2012년 · 레이캬비크 (재구성)", head="전 총리, 법정에", hs=110,
                    sub="1905년에 생긴 특별법원의 첫 재판", date="위기의 책임을 묻다"),
                  scard("quit", 1500, 230, 560, 180, [("2009년 1월 26일", 42, "hand", GRAY), ("연립정부 붕괴", 66, "serif", RED)], rot=0.02),
                  I("icon", "court", name="luna_gavel", x=1500, y=500, s=1.1, enter="pop"),
                  I("text", "first", s="1905년 이후 첫 재판", x=1500, y=720, size=58, color=INK, enter="slam"),
              ]}, hook=True, hook_cue="first", cue={"quit": "연립정부가", "court": "2012년", "first": "첫"}, amb=("crowd", 0.12), react="think"),
        pbeat(5, "결과는 혐의 4개 중 1개만 유죄,| 그리고 *형은 없음*.| 위기 앞에서 내각회의를| 따로 열지 않았다는 이유였습니다.",
              {"kind": "items", "trans": "page", "items": [
                  scard(0, 660, 430, 960, 600, [("특별법원 판결 · 2012.4.23 (재구성)", 38, "hand", GRAY), ("혐의 4개", 70, "serif", INK),
                                              ("유죄 1개", 84, "serif", RED), ("위기 때 내각회의를 따로 열지 않음", 44, "serif", INK)], rot=-0.02, seed=13),
                  I("stamp", "none", s="형 없음", x=1520, y=360, r=150, rot=-0.15),
                  I("icon", "cab", name="scale", x=1520, y=660, s=1.2, enter="pop", o={"tilt": 0.2}),
              ]}, cue={"none": "형은", "cab": "내각회의를"}, amb=("room", 0.1), react="shock", quip=("none", "형 없음?!", 0.5)),

        # ================================================================ 반전 3: 못 갚는다던 빚의 결말
        pbeat(5, "세 번째 반전.| 국민이 두 번이나 *못 갚는다*고 한 빚.| 그 결말입니다.",
              {"kind": "items", "dark": True, "trans": "burn", "items": [
                  *chapter("반전 3", "못 갚는다던 빚의 결말", "아이스세이브", sub_cue="debt"),
              ]}, chap="반전 3 · *빚*의 결말", hook=True, mus="stop", cue={"debt": "못"}, prop="moneybag",
              sfx=[{"at": 0.05, "type": "chalk", "gain": 0.4}]),
        pbeat(5, "영국과 네덜란드는| 자기 나라 예금자에게 먼저 돈을 내줍니다.| 영국 정부가 낸 돈만 *45억 파운드*.| 그리고 아이슬란드에 갚으라고 하죠.",
              {"kind": "items", "trans": "slide", "items": [
                  I("map", 0, proj=UK_P, hi=[{"iso": "ISL", "color": GOLD_HI, "t": 0.1}, {"iso": "GBR", "color": LIGHT_HI, "t": 0.1},
                                             {"iso": "NLD", "color": LIGHT_HI, "t": 0.1}],
                    pins=[{"lon": RVK[0], "lat": RVK[1], "t": 0.2, "label": "레이캬비크"}, {"lon": LON[0], "lat": LON[1], "t": 0.2, "label": "런던"},
                          {"lon": AMS[0], "lat": AMS[1], "t": 0.3, "label": "암스테르담"}],
                    routes=[{"pts": [list(LON), [-12, 60], list(RVK)], "t": "pay", "dur": 1.6, "color": RED, "icon": "envelope", "is": 0.4},
                            {"pts": [list(AMS), [-6, 62], list(RVK)], "t": "pay", "dur": 1.8, "color": RED, "icon": "envelope", "is": 0.4}]),
                  I("num", "uk", v=45, v0=0, roll=0.8, pre="£", suf="억", x=1520, y=300, size=130, color=RED, enter="slam", stroke="#fbf8f1"),
                  I("text", "uk", dt=0.3, s="영국 정부가 예금자에게", x=1520, y=410, size=46, font="hand", color=INK, stroke="#fbf8f1"),
                  scard("pay", 1570, 620, 440, 180, [("청구서", 40, "hand", GRAY), ("아이슬란드가 갚아라", 52, "serif", RED)], rot=-0.02),
              ]}, hook=True, hook_cue="uk", mus="build2", cue={"uk": "45억", "pay": "갚으라고"}, amb=("office", 0.12), react="think"),
        pbeat(5, "2009년 협정대로였다면| 국민 1명당 약 *1만 2천 유로*를 떠안을 판.| 대통령이 서명을 거부했고,| 국민투표가 열립니다.",
              {"kind": "items", "trans": "zoom", "items": [
                  I("people", 0.1, x=640, y=420, n=10, cols=5, gap=170, ps=0.75, k=10, hl="per"),
                  I("text", "per", s="1명당 약 1만 2천 유로", x=640, y=770, size=72, color=RED, enter="slam"),
                  scard(0.3, 1480, 230, 600, 210, [("2009년 6월 협정", 42, "hand", GRAY), ("영국·네덜란드에", 54, "serif", INK), ("나라가 갚는다", 54, "serif", INK)],
                        rot=0.02),
                  scard("veto", 1480, 500, 560, 190, [("2010년 1월", 42, "hand", GRAY), ("대통령 서명 거부", 62, "serif", RED)], rot=-0.02, seed=7),
                  I("text", "vote", s="→ 국민투표", x=1480, y=730, size=66, color=INK, enter="slam"),
              ]}, hook=True, hook_cue="per", cue={"per": "1만", "veto": "대통령이", "vote": "국민투표가"}, amb=("room", 0.1), react="think"),
        pbeat(5, "2010년 3월, 유효표의 *98.1%*가 반대.| 2011년 4월, 다시 *59.8%*가 반대.| 2013년 1월엔 유럽자유무역연합 법원도| 아이슬란드 손을 들어 줍니다.",
              {"kind": "items", "trans": "drop", "items": [
                  I("mcd_pie", 0.1, x=480, y=410, r=230, parts=[{"v": REF10 * 100, "color": RED, "label": f"반대\n{REF10 * 100:.1f}%"},
                                                                 {"v": 100 - REF10 * 100, "color": "#d9cfb8", "label": "찬성", "out": 40}],
                    start=-1.4, hl=0, hlAt="v10"),
                  I("text", 0.3, s="2010년 3월", x=480, y=730, size=56, color=INK, enter="slam"),
                  I("mcd_pie", 0.4, x=1060, y=410, r=230, parts=[{"v": REF11 * 100, "color": RED, "label": f"반대\n{REF11 * 100:.1f}%"},
                                                                  {"v": 100 - REF11 * 100, "color": "#d9cfb8", "label": f"찬성\n{100 - REF11 * 100:.1f}%"}],
                    start=-1.4, hl=0, hlAt="v11"),
                  I("text", 0.6, s="2011년 4월", x=1060, y=730, size=56, color=INK, enter="slam"),
                  I("text", 0.3, s="아이스세이브 국민투표", x=1600, y=170, size=48, font="hand", color=GRAY),
                  I("stamp", "efta", s="아이슬란드 승소", x=1600, y=380, r=140, rot=-0.15),
                  I("text", "efta", dt=0.3, s="EFTA 법원 · 2013.1.28", x=1600, y=620, size=44, font="hand", color=INK),
              ]}, hook=True, hook_cue="v10", cue={"v10": "98.1%가", "v11": "59.8%가", "efta": "유럽자유무역연합"}, shake=[("v10", 0.4)],
              amb=("crowd", 0.14), react="proud"),
        pbeat(5, "그럼 빚은 그냥 사라졌을까요?| 2016년 1월, 영국 재무부의 발표.| *46억 파운드, 전액 회수*.| 국민 세금이 아니라| 망한 란즈방키에 남은 재산으로 다 갚아진 겁니다.",
              {"kind": "items", "trans": "zoom", "items": [
                  scard(0, 620, 330, 880, 380, [("영국 재무부 발표 · 2016.1.15 (재구성)", 38, "hand", GRAY), ("아이스세이브", 56, "serif", INK),
                                              ("마지막 돈까지 회수", 70, "serif", INK)], rot=-0.02, seed=15),
                  I("num", "full", v=46, v0=0, roll=0.9, pre="£", suf="억", x=560, y=660, size=140, color=RED, enter="slam"),
                  I("stamp", "full", dt=0.4, s="전액 회수", x=980, y=650, r=110, rot=-0.15),
                  I("photo", "estate", img="lands", x=1480, y=360, w=620, h=425, rot=0.03, caption="망한 란즈방키에 남은 재산으로", enter="slap"),
                  I("text", "tax", s="국민 세금 아님", x=1480, y=740, size=64, color=RED, enter="slam"),
              ]}, hook=True, hook_cue="full", mus_extra=[("drop", "full")], cue={"full": "46억", "tax": "국민", "estate": "망한"}, shake=[("full", 0.5)],
              amb=("office", 0.12), react="shock", quip=("tax", "반전!", 0.5)),
        pbeat(5, "은행은 *망하게 두고*,| 빚은 *은행 재산으로*.| 이게 세 번째 반전입니다.",
              {"kind": "items", "trans": "flash", "items": [
                  kin("은행은 *망하게* 두고 / 빚은 *은행 재산으로*", 0.1, x=960, y=380, size=120, maxW=1500, step=0.35),
                  I("icon", 0.8, name="bank", x=760, y=720, s=0.9, enter="pop"),
                  I("icon", 1.4, name="moneybag", x=1180, y=720, s=0.9, enter="pop"),
              ]}, react="proud", amb=("room", 0.08)),

        # ================================================================ 5장: 감옥과 관광객
        pbeat(5, "은행가들은 법정에 섰습니다.| 2015년 대법원은 카우프싱 최고경영자에게| *징역 5년 6개월*.| 아이슬란드 금융범죄 역사상 가장 무거운 형이었죠.",
              {"kind": "items", "trans": "page", "items": [
                  I("clip", 0, x=660, y=430, w=1000, h=700, rot=-0.02, mast="2015년 2월 12일 · 레이캬비크 (재구성)", head="징역 5년 6개월", hs=110,
                    sub="대법원, 카우프싱 최고경영자에게", date="금융범죄 역사상 가장 무거운 형"),
                  I("icon", 0.3, name="handcuff", x=1520, y=290, s=1.3, enter="pop"),
                  I("people", "four", x=1520, y=590, n=4, cols=4, gap=110, ps=0.42, k=4, hl="four", tie=True),
                  I("text", "four", dt=0.3, s="알타니 사건 4명 · 4~5년 6개월", x=1520, y=750, size=42, font="hand", color=INK, maxW=560),
              ]}, chap="5장 · *감옥*과 관광객", mus="setup", hook=True, hook_cue="five", cue={"five": "징역", "four": "가장"}, amb=("room", 0.12),
              react="proud", prop="handcuff"),
        pbeat(5, "대주주 올라프손이 형을 살러 간 곳은| *담장도 창살도 없는* 개방 교도소.| 1954년 농장을 고쳐 만든 곳이었죠.",
              {"kind": "items", "trans": "slide", "items": [
                  I("icon", 0, name="house", x=600, y=440, s=2.6, enter="big"),
                  I("text", 0.3, s="크비아브리기아 개방 교도소", x=600, y=780, size=50, font="hand", color=INK),
                  I("icon", 0.3, name="luna_bars", x=1440, y=320, s=1.2, enter="pop"),
                  I("line", "bars", dt=0.3, pts=[[1300, 190], [1580, 450]], color=RED, width=14),
                  I("line", "bars", dt=0.5, pts=[[1580, 190], [1300, 450]], color=RED, width=14),
                  I("text", "farm", s="1954년 농장 → 교도소", x=1440, y=640, size=58, color=INK, enter="slam"),
              ]}, hook=True, hook_cue="bars", cue={"bars": "담장도", "farm": "1954년"}, amb=("birds", 0.14), react="shock", quip=("bars", "담장이 없어?!", 0.5)),
        pbeat(5, "현지 신문 집계로는 2018년 초까지| 은행가 36명에게| 합계 *96년형*.",
              {"kind": "items", "trans": "zoom", "items": [
                  I("people", 0.1, x=760, y=440, n=36, cols=9, gap=110, ps=0.38, k=36, hl="b36", tie=True),
                  I("num", "y96", v=96, v0=0, roll=0.9, suf="년", x=1580, y=380, size=170, color=RED, enter="slam"),
                  I("text", "b36", s="은행가 36명 · 합계", x=1580, y=520, size=54, color=INK, enter="slam"),
                  I("text", 0.4, s="(현지 신문 집계, 2018년 초)", x=1580, y=640, size=40, font="hand", color=GRAY),
              ]}, hook=True, hook_cue="y96", cue={"b36": "은행가", "y96": "96년형."}, amb=("room", 0.1), react="proud"),
        pbeat(5, "경제는 다시 일어섭니다.| 2010년엔 화산이 터져 유럽 하늘길이 막히기도 했죠.| 그해 49만 명이던 외국인 방문객은| 2018년 *234만 명*, 4.8배가 됩니다.",
              {"kind": "items", "trans": "drop", "items": [
                  I("photo", 0, img="volcano", x=520, y=410, w=700, h=691, rot=-0.02, enter="none", caption="에이야퍄들라이외퀴들 화산 (2010년 4월, NASA)"),
                  I("chart", 0.2, t2="v18", box=[1000, 200, 1760, 720], data=[[y + 0.5, v / 1e4] for y, v in VIS.items() if 2000 <= y <= 2025],
                    xr=[2000, 2026], yr=[0, 260], color=RED, width=8, fill="rgba(224,56,60,0.12)", xt=[[2000, "2000"], [2010, "2010"], [2018, "2018"], [2025, "2025"]],
                    yt=[[0, "0"], [100, "100만"], [200, "200만"]], label="외국인 방문객 (아이슬란드 관광청)",
                    marks=[{"x": 2010.5, "label": "49만", "t": "v10", "dy": -50}, {"x": 2018.5, "label": "234만", "t": "v18", "dy": -50, "dx": -30}]),
                  I("text", "x48", s=f"{VIS_X:.1f}배", x=1220, y=300, size=96, color=RED, enter="slam"),
              ]}, hook=True, hook_cue="v18", cue={"vol": "화산이", "v10": "49만", "v18": "234만", "x48": "4.8배가"}, amb=("fire", 0.12), react="happy"),
        pbeat(5, "2015년엔 IMF 빚을 일정보다 먼저 다 갚았고,| 2017년 3월엔| 외환 통제도 풀었습니다.",
              {"kind": "items", "trans": "slide", "items": [
                  I("photo", 0, img="modis", x=600, y=420, w=820, h=678, rot=-0.02, enter="none", pan=[[0.4, 0.4], [0.6, 0.6]], caption="위성에서 본 아이슬란드 (NASA)"),
                  scard(0.2, 1480, 290, 560, 200, [("2015년 10월", 44, "hand", GRAY), ("IMF 빚 조기 완납", 60, "serif", INK)], rot=0.02),
                  I("stamp", "imf", dt=0.4, s="완납", x=1660, y=400, r=90, rot=-0.15),
                  scard("cap", 1480, 640, 560, 200, [("2017년 3월 14일", 44, "hand", GRAY), ("외환 통제 해제", 60, "serif", INK)], rot=-0.02),
              ]}, hook=True, hook_cue="imf", cue={"imf": "IMF", "cap": "2017년"}, amb=("wind", 0.12), react="happy"),
        pbeat(5, "그리고 올해 8월,| EU 가입 협상을 다시 하자는 국민투표에서| 반대가 *52.8%*.| 어장을 지키자는 쪽이 이겼다는 분석이 나왔죠.| 다시, *대구*로 돌아온 셈입니다.",
              {"kind": "items", "trans": "zoom", "items": [
                  film(0, [("reykjavik1942_boats_dock", 1.9), ("reykjavik1942_fishing_boats", 1.4), ("reykjavik1942_harbour_cranes", 3.0),
                           ("reykjavik1942_quay_people", 3.0)], x=640, y=410, w=1000, h=660, frame="tv", label="레이캬비크 항구의 어선 (1942)"),
                  I("text", 0.3, s="2026.8.29 · EU 가입 협상 재개?", x=1500, y=170, size=40, font="hand", color=GRAY, maxW=520),
                  I("icon", "cod", name="isl_cod", x=1500, y=290, s=1.0, enter="pop"),
                  *bars("no", 1380, 770, [(52.8, "반대", RED, "52.8%"), (47.2, "찬성", INK, "47.2%")], w=150, gap=90, hmax=340, vs=48),
              ]}, hook=True, hook_cue="no", cue={"no": "반대가", "cod": "대구로"}, amb=("sea", 0.2), react="happy"),

        # ================================================================ 정리 + 댓글
        pbeat(5, "은행이 나라 경제의 9배까지 커졌다가| 일주일 만에 무너진 나라.| 아이슬란드는 은행을 살리는 대신| *망하게 두고*, 국내 예금을 지켰습니다.",
              {"kind": "items", "trans": "tear", "bg": "cork", "items": [
                  I("photo", 0, img="salt", x=430, y=360, w=600, h=428, rot=-0.04, enter="none", caption="대구의 나라 (1898년 이전)"),
                  I("stamp", "nine", s="GDP ×9", x=960, y=330, r=130, rot=-0.12),
                  I("photo", 0.4, img="sale", x=1490, y=360, w=600, h=428, rot=0.03, fx=0.5, fy=0.42, caption="2008년 11월, 의회 앞", enter="slap"),
                  kin("*망하게 두고* / 국내 예금은 지켰다", "let", x=960, y=705, size=90, maxW=1300, step=0.25),
              ]}, chap="정리", hook=True, hook_cue="let", cue={"nine": "9배까지", "let": "망하게"}, react="think", amb=("sea", 0.1)),
        pbeat(5, "여러분이라면?| A, 아이슬란드처럼 은행은 망하게 두고 예금만 지킨다.| B, 세금을 넣어서라도 은행을 살린다.| 댓글로 골라 주세요!",
              {"kind": "items", "trans": "drop", "bg": "cork", "items": [
                  scard(0.1, 560, 430, 700, 560, [("A", 150, "serif", RED), ("은행은 망하게 두고", 54, "hand", INK), ("예금만 지킨다", 70, "serif", INK)],
                       rot=-0.03, seed=31),
                  scard(0.35, 1360, 430, 700, 560, [("B", 150, "serif", BLUE), ("세금을 넣어서라도", 54, "hand", INK), ("은행을 살린다", 70, "serif", INK)],
                       rot=0.03, seed=33),
                  I("circle", "a", x=560, y=320, rx=120, ry=110, width=9),
                  I("circle", "b", x=1360, y=320, rx=120, ry=110, width=9),
                  I("text", "c", s="댓글로 A, B 골라 주세요!", x=960, y=800, size=60, color=RED, enter="slam", stroke="#fbf8f1"),
              ]}, mus="outro", cue={"a": "A,", "b": "B,", "c": "댓글로"}, react="point"),
    ]
    yt_title = "은행이 나라 경제의 9배가 되면 생기는 일"
    desc = (
        f"인구 31만여 명, 대구를 말려 팔던 섬나라 아이슬란드. 이 나라 은행 세 곳의 자산은 나라 경제(GDP)의 {XG['2008-06']:.0f}배까지 커졌고, "
        "2008년 10월 일주일도 안 돼 무너졌습니다.\n"
        "그 돈이 아이슬란드 돈이 아니었다는 것, 영국이 꺼낸 테러 방지법, 그리고 국민이 두 번이나 거부한 빚의 결말 — 숨은 반전 3가지를 "
        "1862~1942년 옛 그림·사진·기록 영상과 함께 정리했습니다.\n\n"
        "A는 은행은 망하게 두고 예금만 지킨다, B는 세금을 넣어서라도 은행을 살린다. A vs B? 댓글로 골라 주세요.\n\n"
        "자료 (확인한 숫자, 기준일 2026년 10월 20일)\n"
        "- 세 은행 자산 2003년 말 1조 4,510억 → 2008년 6월 말 14조 4,370억 크로나, '7년 만에 20배', '2007년 말 GDP의 9배', 2005년 해외 채권 약 140억 유로"
        "(그해 GDP보다 많음), 대출 증가율 평균 약 50%, 2007년 말 해외 예금 = 중앙은행 외환보유액의 8배·단기 부채 16배, 아이스세이브 영국 예금 "
        "7억 7,400만 → 49억 파운드, 2008년 3월 말 한 주말 1억 9,300만 파운드 인출·'6일 버틸 수 있다', '금융이 GDP의 3배면 당국이 규칙을 정하지만 "
        "9배면 역할이 뒤바뀐다', 10월 7일 란즈방키(아침)·글리트니르(저녁), 10월 9일 카우프싱 관리, 영국은 일반적인 방법으로도 같은 목적을 이룰 수 있었다 "
        "(아이슬란드 의회 특별조사위원회 보고서 2·17·21장·기자회견, 2010년 4월 12일)\n"
        f"- GDP 대비 {XG['2003']:.1f}배(2003)·{XG['2005']:.1f}배(2005)·{XG['2008-06']:.1f}배(2008년 6월 자산 ÷ 2008년 GDP) = 위 자산 ÷ 명목 GDP "
        "(아이슬란드 통계청 THJ01102, 직접 계산)\n"
        f"- 인구 2008년 1월 1일 315,459명 (아이슬란드 통계청) · 국민 1명당 은행 자산 약 {PER_HEAD / 1e8:.0f}억 원 = 14조 4,370억 크로나 ÷ 315,459명 "
        "÷ 79.26크로나/달러 × 1,046.80원/달러 (2008년 6월 30일 환율: 아이슬란드 중앙은행·FRED, 직접 계산)\n"
        "- 상품 수출 중 수산물 1949년 97.5%, 1990년대 67~80% (아이슬란드 통계청 UTA06105, 직접 계산)\n"
        "- 2003년 민영화: 란즈방키 45.8% 삼손, 뷔나다르방키 45.8% 에글라(하우크 & 아우프호이저 등) 투자단, 3월 국가 지분 0 "
        "(아이슬란드 중앙은행 Monetary Bulletin 2003/3·2003/4)\n"
        f"- 주가지수 OMXI15 2007년 7월 18일 9,016, 2008년 10월 14일 678.4(10월 8일 대비 −{OMX_DAY * 100:.0f}%, 세 은행 0 처리), "
        f"2009년 6월 30일 263.7(꼭대기 대비 −{OMX_ALL * 100:.0f}%) (아이슬란드 중앙은행 Financial Stability 2009, 인디펜던트·AFP) · "
        "1유로 2007년 7월 24일 81.72, 2008년 1월 3일 92.39, 12월 1일 187.00크로나 (아이슬란드 중앙은행 공식 환율)\n"
        "- 키르큐산두르 2 = 지금 이스란즈방키(옛 글리트니르) 본사 (레이캬비크시, 2015년 1월 29일)\n"
        "- 9월 29일 글리트니르 지분 75%를 6억 유로에 (총리실) · 10월 6일 긴급법, 하르데 총리 대국민 연설 '최악의 경우 … 국가 부도', 'God bless Iceland' "
        "(총리실) · '은행 시스템의 약 85%를 차지한 3대 은행이 일주일도 안 돼 무너졌다' (IMF 보도자료 08/296, 2008년 11월 19일 · 알자지라)\n"
        "- 영국 'The Landsbanki Freezing Order 2008' 10월 8일 10시 10분 발효, 근거 Anti-terrorism, Crime and Security Act 2001, 아이슬란드 정부 자금 포함, "
        "2009년 6월 15일 해제 (legislation.gov.uk SI 2008/2668·2009/1392)\n"
        "- IMF 21억 달러, 북유럽·러시아·폴란드 최대 30억 달러 (아이슬란드 정부, 2008년 11월 20일) · 1976년 영국 이후 서유럽 나라에 대한 첫 IMF 대출 "
        f"(알자지라, 2008년 11월 20일) · 실질 성장률 2009년 {GROW['2009']}%·2010년 {GROW['2010']}%, 실업률 2007년 {UNEMP['2007']}% → 2010년 "
        f"{UNEMP['2010']}% (아이슬란드 통계청)\n"
        "- 2008년 11월 22일 의회 발코니 현수막: 'TIL SÖLU'(팝니다), 'KR'(크로나)을 지우고 $2,100,000,000, IMF 리본·SOLD 도장 = IMF 대출 21억 달러 "
        "(위키미디어 공용 사진, 퍼블릭 도메인)\n"
        "- 2009년 1월 20일 의회 앞 냄비·프라이팬 시위 '주방용품 혁명' (레이캬비크 그레이프바인, 2009년 2월 6일) · 1월 26일 연립정부 붕괴 (RTÉ) · "
        "2012년 4월 23일 특별법원 판결: 4개 혐의 중 1개 유죄, 형 없음, 1905년 설립 후 첫 사건 (알자지라)\n"
        "- 영국 정부가 아이스세이브 예금자에게 45억 파운드 지급, 2016년 1월 15일 누적 46억 파운드 전액 회수 (영국 재무부) · 2009년 협정 약 38억 유로 "
        f"(로베르 쉬망 재단) → 국민 1명당 약 {PER_ICESAVE:,.0f}유로 (2009년 1월 1일 인구 319,368명, 직접 계산) · 국민투표 2010년 3월 6일 반대 134,392표 "
        f"(유효표의 {REF10 * 100:.1f}%), 2011년 4월 9일 반대 {REF11 * 100:.1f}% (아이슬란드 통계청) · EFTA 법원 E-16/11 판결 2013년 1월 28일\n"
        "- 2015년 2월 12일 대법원 알타니 사건: 카우프싱 최고경영자 징역 5년 6개월 등 4명 4년~5년 6개월, 금융사기 역사상 가장 무거운 형 (비시르) · "
        "대주주 올라부르 올라프손이 수감된 크비아브리기아 = 담장·창살 없는 개방 교도소, 1954년 농장을 교도소로 (비시르, 2015년 2월 25일) · "
        "은행가 36명 합계 96년형 (레이캬비크 그레이프바인 2018년 2월 7일, 프레타블라디드 집계)\n"
        f"- 외국인 방문객 2010년 {VIS[2010]:,.0f}명 → 2018년 {VIS[2018]:,.0f}명 (아이슬란드 관광청) · 2010년 4월 에이야퍄들라이외퀴들 화산 분화 (NASA) · "
        "IMF 빚 조기 상환 2015년 10월 (IMF 보도자료 15/469) · 외환 통제 해제 2017년 3월 14일 (재무경제부) · "
        "EU 가입 협상 재개 국민투표 2026년 8월 29일 반대 52.8% (RTÉ·알자지라·CNN)\n"
        "- 옛 그림·사진: 미국 의회도서관(이용 제한 없음: 베이어드 테일러 스케치 1862, 런던 국회의사당 포토크롬 1890년대), 레이캬비크 사진박물관 "
        "(Flickr Commons, 저작권 제한 없음: 란즈방키 1920년대), 코넬대 하월 컬렉션(1900년 무렵), 위키미디어 공용(퍼블릭 도메인: 시그퓌스 에이뮌손 "
        "1898년 이전, Popular Science Monthly 1907, 키르큐산두르 1920년 무렵, 의회 앞 시위 2008, 미국 수산위원회 대구 그림 1897), "
        "미 국방부(2006), NASA(2010·2019)\n"
        "- 옛 영상: 〈ICELAND〉(1942, 미 합동참모본부 전략사무국 현장촬영반, 미국 국립기록원 ARC 40149) — archive.org, 미국 정부 저작물. "
        "폭풍 장면은 1942년 기록으로, 2008년 위기의 비유로만 씀\n"
        "- 문서·신문 화면은 원문을 다시 그린 재구성. 지도: Natural Earth (퍼블릭 도메인). 음악·효과음은 코드로 직접 만듦\n\n"
        "#아이슬란드 #금융위기 #은행 #경제사 #경제상식 #2008금융위기"
    )
    return {"key": "iceland", "file": "KR_long_05_iceland", "yt_title": yt_title, "desc": desc, "title": ["", ""],
            "images": IMAGES, "geo": "assets/geo/world.json", "footage": clips_of(beats), "beats": beats, "flags": ["nl", "is"],
            "size": [1920, 1080], "page": 30, "hook_gap": 25, "crf": 23, "workers": 3, "style": "collage", "mood": "calm",
            "voice": "tc_68257f68bc6e3c161ab5078d", "tempo": 1.15, "edge_voice": "ko-KR-HyunsuMultilingualNeural", "edge_rate": "+15%"}


EPISODE = {"iceland": iceland}
