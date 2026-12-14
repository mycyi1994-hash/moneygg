"""롱폼 3편 · 연 19.5% 이자의 정체 — 테라·루나 (가로 16:9, 약 7분, 그림체: 리소 인쇄, 음악: calm).

풍성함 행동강령(CLAUDE.md) 두 번째 적용 편: 장면마다 주인공 하나(1930년대 기록 영상·옛 사진·데이터 그래프·지도)를 처음부터 크게,
말에 맞춰 2~3초마다 주석, 카메라는 늘 흐르고, 장소마다 환경음. 숫자는 아래 자료에서 코드로 계산·assert.

숫자·사실 근거 (조사 2026-10-19, 설명란 txt 에도 적음 — 확인 못 한 숫자는 쓰지 않음):
  미국 법무부(DOJ SDNY) 2025-08-12 유죄 인정 · 2025-12-11 선고 보도자료: 투자자 손실 400억 달러 이상, UST 1개 = 1달러어치 LUNA 교환 약속,
    2021년 5월 92센트 아래로 떨어진 UST 를 '알고리즘이 되돌렸다'는 말은 거짓(한 고빈도 거래 회사가 비밀 합의로 대량 매수),
    차이(Chai) 결제가 테라 블록체인으로 처리된다는 주장도 거짓(기존 결제망), 1년 새 UST 시가총액 약 9배, 징역 15년, 1,900만 달러 이상 몰수
  로이터 2025-12-11: 법정 진술 "I made false and misleading statements about why it regained its peg ... What I did was wrong." (2025년 8월 유죄 인정 때),
    판사 "a fraud on an epic, generational scale", 검찰 구형 12년, 형기 절반 뒤 해외 이송 신청 시 검찰은 반대하지 않기로
  NBER WP 31160 (Liu·Makarov·Schoar 2023, Anatomy of a Run): 앵커 19.5% 고정(다른 주요 스테이블코인보다 훨씬 높음), 순대출 이자 < 예금 이자,
    2022년 4월 하루 보조금 600만 달러, 이자 금고는 LUNA 를 UST 로 바꿔 채움, 붕괴 직전 UST 185억 개 중 앵커 약 120억 개,
    5/7 큰 주소 2개가 앵커에서 3억 7,500만 UST 인출, 방어에 약 25억 달러(80,071 BTC 등, JS Held 감사), 1,000만 UST 넘는 주소는 5/12까지 거의 100% 인출,
    1,000 UST 미만은 5/10까지 예치를 늘리고 5/11에도 80% 남음, 평균 손실 26%(1,000만 UST 초과) vs 76%(1,000 UST 미만)
  코인마켓캡 일봉(루나 id 4172 · UST id 7129): 2021-01-01 0.65달러 → 2022-04-05 장중 119.18달러, 시가총액 합계 최고 576.7억 달러(2022-04-04),
    5/6→5/13 루나 77.46 → 0.000102달러, 발행량 3.43억 → 6.53조 개, 합계 453억 → 24억 달러, UST 5/13 0.154달러, 2021-05-23 장중 0.9186달러
  바이낸스 공개 시세(data.binance.vision LUNABUSD·USTBUSD 1시간 봉): 5/9 23시(UTC) UST 0.755달러
  금융정보분석원(FIU) 2022-05-24 국회 간담회(이코노미스트 보도): 국내 5대 거래소 루나 보유자 5/6 10만 명 → 5/18 28만 명, 과반이 급락 시기에 보유,
    '죽음의 소용돌이' / 국내 거래소 5/13 거래 종료 공지(이코노미스트·CBS노컷뉴스)
  권도형 트윗 2022-05-09 18:36 UTC "Deploying more capital - steady lads"(Decrypt) · 2022-09-18 "I am not 'on the run'"(Forkast)
  체포영장 2022-09-14 · 인터폴 적색수배 2022-09-26 · 2023-03-23 포드고리차 공항 위조 코스타리카 여권(두바이행) · 징역 4개월(2023-06-19, Fortune) ·
    2024-12-31 미국 송환(649일) · SEC 2024-06-13 'Terraform and Kwon to Pay $4.5 Billion' · 신현성 2023-04-25 한국 기소, 2026년 2월 기준 1심 중(혐의 부인)
  연준 역사(Federal Reserve History, Banking Panics of 1930-31): 1930-12-11 뉴욕 4번째로 큰 은행 Bank of United States 영업 중단
  환율(FRED DEXKOUS): 2022-04-04 1,214.72 · 2022-05-09 1,276.29 · 2022-05-13 1,283.51원
  사진·영상: 미국 의회도서관(이용 제한 없음) · 위키미디어 공용(PD·CC0) · 유니버설 뉴스릴 1933 · 〈The Plow That Broke the Plains〉1936(미국 정부) ·
    〈Banks and Credits〉1948(프렐링거, Public Domain)
"""

from __future__ import annotations

import csv
import datetime as dt

from ..paper import pbeat
from ._kit import CHALK, DATA, GRAY, INK, RED, YEL, I, bars, card, chapter, film, kin, series, year

UST_C, LUNA_C, GREEN = "#5aa3e0", "#f2c94c", "#3d7a4f"


def hourly(name: str, x0: float = 0, x1: float = 99) -> list[list[float]]:
    """eps/data/<name>.csv (UTC 시각, 1시간 봉 종가) → [[5월 며칠(소수), 값]…]."""
    out = []
    with open(DATA / f"{name}.csv", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            t = dt.datetime.fromisoformat(r["date"])
            x = round(t.day + t.hour / 24, 4)
            if x0 <= x <= x1:
                out.append([x, float(r["value"])])
    return out


# ---------------------------------------------------------------- 숫자 (조사 문서 그대로, 계산은 여기서)
FX0404, FX0509, FX0513 = 1214.72, 1276.29, 1283.51         # 원/달러 (FRED)
LOSS = 40e9                                                 # 미국 법무부: 투자자 손실 400억 달러 이상
LOSS_JO = LOSS * FX0513 / 1e12                              # 51.3조 원
RATE = 19.5
INT_1Y = 1e8 * RATE / 100                                   # 1억 원 → 1년 이자 1,950만 원
SUB_DAY = 6e6
SUB_EOK = SUB_DAY * FX0404 / 1e8                            # 하루 72.9억 원
UST_ALL, ANCHOR = 185, 120                                  # 억 개
LC, LM = dict(series("luna_close")), dict(series("luna_mcap"))
UC, UM = dict(series("ust_close")), dict(series("ust_mcap"))
LUNA0, LUNA_HIGH = LC["2021-01-01"], 119.18                 # 장중 최고 (코인마켓캡 2022-04-05, NBER 같은 값)
TIMES = int(LUNA_HIGH / LUNA0)                              # 183배
CAP_PEAK = max(LM[d] + UM[d] for d in LM)                   # 576.7억 달러 (2022-04-04)
CAP_JO = CAP_PEAK * FX0404 / 1e12                           # 70.1조 원
WD = 375_000_000                                            # 5/7 앵커 인출
BTC, DEF = 80_071, 2.5e9                                    # 방어에 쓴 비트코인 · 금액
DEF_JO = DEF * FX0509 / 1e12                                # 3.19조 원
UST_H, LUNA_H = hourly("ust_h", 6.5, 14.0), hourly("luna_h", 7.0, 14.0)
UST_LOW = min(v for x, v in UST_H if 9.0 <= x < 10.0)       # 5/9 밤 0.755
L06, L13 = LC["2022-05-06"], LC["2022-05-13"]
DROP = (1 - L13 / L06) * 100                                # 99.99987%
SUP06, SUP13 = LM["2022-05-06"] / L06, LM["2022-05-13"] / L13
SUP_X = SUP13 / SUP06                                       # 약 1만 9천 배
CAP06, CAP13 = LM["2022-05-06"] + UM["2022-05-06"], LM["2022-05-13"] + UM["2022-05-13"]
HOLD06, HOLD18 = 10, 28                                     # 만 명 (FIU)
BIG_LOSS, SMALL_LOSS, SMALL_LEFT = 26, 76, 80               # % (NBER)
JAIL = (dt.date(2024, 12, 31) - dt.date(2023, 3, 23)).days  # 649일
SEC_TF = 3_586_875_883 + 466_952_423 + 420_000_000
SEC_DK = 110_000_000 + 14_320_196 + 80_000_000
assert round(LOSS_JO) == 51 and INT_1Y == 19_500_000 and round(SUB_EOK) == 73 and 0.6 < ANCHOR / UST_ALL < 0.7
assert max(LC.values()) < LUNA_HIGH and TIMES == 183 and round(CAP_PEAK / 1e8) == 577 and round(CAP_JO) == 70
assert 0.74 < UST_LOW < 0.76 and round(L06) == 77 and round(L13, 4) == 0.0001 and f"{DROP:.4f}" == "99.9999"
assert round(SUP06 / 1e6) == 343 and round(SUP13 / 1e11) == 65 and round(SUP_X / 1000) == 19
assert round(CAP06 / 1e8) == 453 and round(CAP13 / 1e8) == 24 and round(DEF_JO, 1) == 3.2 and JAIL == 649
assert SEC_TF == 4_473_828_306 and SEC_DK == 204_320_196 and 45 <= (SEC_TF + SEC_DK) / 1e8 <= 47

P = "assets/img/luna_"
IMAGES = {k: P + v for k, v in {
    "bankus": "bank_us_1930_crowd.jpg", "vault": "bep_money_vault_1914.jpg", "brokers": "brokers_1929_oct25.jpg",
    "fedhall": "nyse_federalhall_1929.jpg", "airport": "podgorica_airport_2017.jpg", "rumor": "puck_dame_rumor_1909.jpg",
    "bubbles": "puck_wallstreet_bubbles_1901.jpg", "sec": "sec_entrance_1937.jpg", "seoul": "seoul_hanriver_2010.jpg",
    "court": "us_courthouse_foley_sq_2019.jpg", "room": "us_courtroom_marshall_2019.jpg", "press": "bep_press_1940b.jpg",
}.items()}
FOOT = ["money_counting", "money_presses", "plow_ad_tripled", "plow_ad_onecrop", "bank_deposit", "bank_exterior", "fdic_plaque",
        "passbook", "plow_ticker", "plow_ticker2", "plow_ticker_crash", "plow_wreck", "money_trucks"]
WORLD = {"lon0": 60.0, "lat0": 30.0, "kx": 5.2}               # 뉴욕·포드고리차·두바이·서울이 한 화면에


def ust_chart(t, t2, x_from=None, x_to=None, marks=(), box=(240, 170, 1290, 770)):
    """UST 1시간 봉 (2022년 5월, UTC) — 1달러 점선 아래로 내려가면 빗금. 여러 비트에 나눠 이어 그림."""
    return I("chart", t, t2=t2, box=list(box), data=UST_H, xr=[6.5, 14.0], yr=[0, 1.1], color=INK, width=8,
             ref={"y": 1.0, "label": "1달러", "t": 0, "color": RED}, under=True, drawFrom=x_from, drawTo=x_to,
             xt=[[d, f"5/{d}"] for d in range(7, 14)], yt=[[0, "0"], [0.5, "50센트"], [1, "1달러"]],
             label="UST 가격 (2022년 5월, 바이낸스 1시간 봉)", marks=list(marks), pencil=True)


def luna() -> dict:
    up = [[year(d), v] for d, v in series("luna_close") if d <= "2022-04-05"]
    dip21 = [[year(d), v] for d, v in series("ust_close") if "2021-04-20" <= d <= "2021-06-15"]
    crash = [[6 + i, LC[f"2022-05-{6 + i:02d}"]] for i in range(8)]
    beats = [
        # ================================================================ 훅 (0~35초): 7일 · 400억 달러 → 한국산 코인 → 19.5% → 반전 3가지
        pbeat(5, f"단 *7일* 만에 무너진 코인.| 미국 검찰이 밝힌 투자자 손실은| *400억 달러* 이상,| 우리 돈 *약 {round(LOSS_JO)}조 원*입니다.",
              {"kind": "items", "items": [
                  I("chart", 0, t2=2.0, box=[240, 170, 1130, 770], data=LUNA_H, xr=[7, 14], yr=[0, 90], color=RED, width=10,
                    xt=[[d, f"5/{d}"] for d in (7, 9, 11, 13)], yt=[[0, "0"], [40, "40달러"], [80, "80달러"]],
                    label="루나 가격 (2022년 5월)", marks=[{"x": 7.0, "label": "77달러", "dy": -40, "dx": 110}, {"x": 13.5, "label": "거의 0", "dy": -70, "dx": -40}]),
                  kin("단 *7일* 만에", -0.3, x=1450, y=170, size=110, maxW=640, step=0.12),
                  I("num", 0, v=400, v0=400, suf="억 달러", x=1450, y=390, size=130, color=RED, enter="big"),
                  I("text", 0.2, s="투자자 손실 (미국 법무부)", x=1450, y=500, size=48, font="hand", color=GRAY),
                  I("underline", "n", x=1450, y=430, w=640, color=RED, width=9),
                  I("text", "won", s=f"≈ 약 {round(LOSS_JO)}조 원", x=1450, y=660, size=100, color=INK, enter="slam"),
              ]}, hook=True, mus="hook", cue={"n": "400억", "won": f"{round(LOSS_JO)}조"}, shake=[("n", 0.7)], amb=("ticker", 0.12),
              prop="luna_coin", react="shock", quip=("won", f"{round(LOSS_JO)}조?!", 0.4), cam=[(0.0, 760, 440, 1.05, 0.1), ("n", 960, 440, 1.0, 1.4)]),
        pbeat(5, "한국인이 만든 코인 *테라와 루나*.| 미국 판사는 이 사건을| *한 세대에 한 번 나올 규모의 사기*라고 불렀습니다.",
              {"kind": "items", "trans": "flash", "items": [
                  I("photo", 0, img="court", x=700, y=380, w=1240, h=559, rot=-0.015, caption="맨해튼 연방법원 (2019)", enter="none"),
                  I("icon", "coin", name="luna_ust", x=1440, y=200, s=0.95, enter="pop"),
                  I("icon", "coin", dt=0.25, name="luna_coin", x=1660, y=200, s=0.95, enter="pop"),
                  card("q", 1480, 560, 640, 300, [("“a fraud on an epic,", 48, "serif", INK), ("generational scale”", 48, "serif", INK),
                                                ("선고 법정, 2025년 12월", 38, "hand", GRAY)], rot=0.02),
                  I("stamp", "q", dt=0.9, s="사기", x=1180, y=720, r=100, rot=-0.18),
              ]}, hook=True, hook_cue="q", cue={"coin": "테라와", "q": "한"}, amb=("room", 0.12), react="shock"),
        pbeat(5, f"모든 건 *연 {RATE}%*라는 이자에서 시작됐습니다.| 1억 원을 맡기면| 1년 이자만 *1,950만 원*.",
              {"kind": "items", "trans": "zoom", "bg": "desk", "items": [
                  I("icon", 0, name="luna_phone", x=520, y=440, s=1.75, enter="big", o={"label": f"{RATE}%", "sub": "연 이자 · 고정", "size": 70}),
                  I("gleam", "rate", x=520, y=380, r=220, n=6),
                  kin(f"연 *{RATE}%*", 0.1, x=1360, y=150, size=130, maxW=820),
                  I("text", "dep", s="1억 원 맡기면 → 1년 이자", x=1360, y=330, size=64, font="hand", color=CHALK),
                  I("num", "int", v=1950, v0=0, roll=0.9, suf="만 원", x=1360, y=540, size=170, color=RED, enter="slam"),
              ]}, hook=True, hook_cue="rate", cue={"rate": "연", "dep": "1억", "int": "1,950만"}, amb=("office", 0.1), react="happy",
              quip=("int", "꿀인데?", 0.5)),
        pbeat(5, "그런데 그 이자, 도대체 어디서 나왔을까요?| 여기엔 *숨은 반전이 세 가지* 있습니다.",
              {"kind": "items", "group": "tl", "trans": "drop", "bg": "cork", "items": [
                  I("timeline", 0, x=960, y=440, w=1600, range=[2017.5, 2026.5], step=1, size=42,
                    ev=[[2018, "테라폼랩스\n설립", 0.2, -1], [2021.2, "앵커\n연 19.5%", 0.6, 1, "2021.3"], [2022.26, "몸값\n꼭대기", 1.0, -1, "2022.4"],
                        [2022.36, "7일 만에\n붕괴", "s1", 1, "2022.5"], [2025.94, "징역\n15년", "s2", -1, "2025.12"]]),
                  kin("숨은 반전 *3가지*", "s", x=1210, y=110, size=96, maxW=900),
                  I("text", "s1", s="이자는 어디서?", x=1210, y=120, size=84, color=RED, enter="slam", out="s", odur=0.2),
                  I("sweep", "s1", dt=0.5, x=960, y=440, w=1700, h=260),
              ]}, hook=True, hook_cue="s", cue={"s1": "도대체", "s": "숨은", "s2": "세"}, react="think", amb=("room", 0.08)),
        pbeat(5, "이자의 정체,| 1달러를 지킨 *진짜 손*,| 그리고 *28만 명*의 비밀.",
              {"kind": "items", "group": "tl", "items": [
                  I("tag", 0.05, x=480, y=650, label="① 19.5%의 정체", w=460, h=104, size=50),
                  I("tag", "hand", x=960, y=650, label="② 진짜 손", w=400, h=104, size=50, seed=2),
                  I("tag", "ppl", x=1430, y=650, label="③ 28만 명", w=420, h=104, size=50, seed=3),
                  I("circle", "id", x=480, y=762, rx=250, ry=78, width=8),
                  I("gleam", "real", x=960, y=740, r=200, n=5),
              ]}, cue={"id": "정체,", "hand": "1달러를", "real": "진짜", "ppl": "28만"}, react="point"),

        # ================================================================ 프롤로그: 1달러짜리 코인
        pbeat(5, "2018년, 권도형과 신현성은| 싱가포르에 본사를 둔| *테라폼랩스*를 함께 시작합니다.",
              {"kind": "items", "trans": "page", "items": [
                  I("map", 0, proj={"lon0": 115.0, "lat0": 18.0, "kx": 14},
                    hi=[{"iso": "KOR", "color": "#e9b44c", "t": "kr"}, {"iso": "SGP", "color": "#e9b44c", "t": "sg"}],
                    labels=[{"s": "한국", "lon": 129.5, "lat": 33.0, "size": 64, "t": "kr"}, {"s": "싱가포르", "lon": 112.0, "lat": -1.0, "size": 56, "t": "sg"}],
                    pins=[{"lon": 126.98, "lat": 37.57, "t": "kr", "label": "서울"}, {"lon": 103.82, "lat": 1.35, "t": "sg", "label": "본사"}],
                    routes=[{"pts": [[126.98, 37.57], [118, 20], [103.82, 1.35]], "t": "sg", "dur": 1.6, "color": RED, "icon": "mcd_plane", "is": 0.3}]),
                  card("tf", 1500, 600, 600, 200, [("2018년", 44, "hand", GRAY), ("테라폼랩스", 84, "serif", INK)], rot=0.02),
              ]}, chap="프롤로그 · *1달러*짜리 코인", mus="setup", cue={"kr": "권도형과", "sg": "싱가포르에", "tf": "테라폼랩스를"},
              cam=[(0.0, 960, 440, 1.0), ("sg", 900, 470, 1.12, 1.4)], amb=("office", 0.1), prop="luna_coin"),
        pbeat(5, "이들이 만든 코인 *UST*는| 언제나 *1달러*를 지키도록 설계된| 이른바 *스테이블코인*이었습니다.",
              {"kind": "items", "trans": "zoom", "items": [
                  I("icon", 0, name="luna_ust", x=600, y=440, s=2.5, enter="big"),
                  I("gleam", 0.2, x=600, y=400, r=260, n=6),
                  kin("1 UST = *1달러*", 0.2, x=1380, y=300, size=120, maxW=860),
                  I("text", "st", s="값이 늘 고정된 코인", x=1380, y=560, size=72, font="hand", color=INK),
                  I("sweep", "st", x=600, y=440, w=640, h=640),
              ]}, hook=True, hook_cue="one", cue={"one": "1달러를", "st": "스테이블코인이었습니다."}, react="think", amb=("office", 0.08)),
        pbeat(5, "보통 스테이블코인은| 금고에 *진짜 달러*를 쌓아 두고 그만큼만 발행합니다.| 그런데 UST 뒤에는| 달러 대신 *짝꿍 코인 루나*가 있었죠.",
              {"kind": "items", "trans": "slide", "bg": "desk", "items": [
                  film(0, "money_counting", x=650, y=410, w=1040, h=700, frame="tv", label="1933년 미국 재무부 (기록 영상)"),
                  kin("보통은 / 금고 속 *달러*", 0.3, x=1590, y=200, size=90, maxW=420, step=0.2, out="inst", odur=0.2),
                  I("stamp", "inst", s="달러 대신?", x=1590, y=200, r=120, rot=-0.16),
                  I("icon", "luna", name="luna_coin", x=1590, y=480, s=1.45, enter="slam"),
                  I("text", "luna", dt=0.3, s="짝꿍 코인 루나", x=1590, y=720, size=58, font="hand", color=CHALK),
              ]}, hook=True, hook_cue="luna", cue={"real": "진짜", "inst": "대신", "luna": "짝꿍"}, amb=("office", 0.12), react="think"),
        pbeat(5, "약속은 이랬습니다.| UST 1개를 내면 *1달러어치 루나*를 새로 찍어 주고,| 1달러어치 루나를 내면 UST 1개를 준다.",
              {"kind": "items", "group": "swap", "trans": "drop", "items": [
                  I("luna_seesaw", 0, x=960, y=420, w=1500, eq="언제든 1 : 1 교환", l1="UST 1개", l2="1달러어치 루나", size=64),
                  kin("루나를 *새로 찍어* 준다", "mint", x=960, y=760, size=92, maxW=1300),
                  I("circle", "u", x=330, y=410, rx=150, ry=125, width=8),
                  I("circle", "l", x=1590, y=410, rx=150, ry=125, width=8),
                  I("arrow", "give", x=1300, y=600, to=[640, 600], color=GREEN, width=10, bend=0.25),
                  I("stamp", "fin", s="1:1", x=960, y=190, r=90, rot=-0.12),
              ]}, cue={"u": "UST", "l": "1달러어치", "mint": "새로", "give": "주고,", "fin": "준다."}, amb=("machine", 0.08), react="think"),
        pbeat(5, "UST가 1달러 아래로 떨어지면| 싸게 사서 루나로 바꾸는 사람이 생기고,| 그만큼 UST가 줄어 값이 다시 오른다는 계산.| *알고리즘*이 1달러를 지킨다는 거였죠.",
              {"kind": "items", "group": "swap", "items": [
                  I("text", "down", s="1달러 ↓", x=330, y=170, size=72, color=RED, enter="slam", out="up", odur=0.15),
                  I("text", "up", s="다시 ↑", x=330, y=170, size=72, color=GREEN, enter="slam", dt=0.1),
                  I("kin", "algo", words=[["알고리즘이", "algo", {"hl": "box"}], ["1달러를", "algo", {}, 0.18], ["지킨다", "algo", {}, 0.36]],
                    x=1180, y=130, size=92, maxW=1100),
                  I("icon", "algo", dt=0.5, name="computer", x=1720, y=150, s=0.9, enter="pop", small=True),
              ]}, hook=True, hook_cue="algo", cue={"down": "아래로", "up": "다시", "algo": "알고리즘이"}, react="point"),
        pbeat(5, f"그리고 2021년 3월, 결정적인 장치가 등장합니다.| UST를 맡기면 *연 20%* 가까운 이자를 주는| *앵커 프로토콜*.| 이자는 *{RATE}%*로 고정이었죠.",
              {"kind": "items", "trans": "page", "bg": "desk", "items": [
                  I("icon", 0, name="luna_phone", x=560, y=450, s=1.75, enter="big", o={"label": f"{RATE}%", "sub": "앵커 · UST 예금", "size": 70, "btnText": "맡기기"}),
                  I("gleam", "anc", x=560, y=400, r=220, n=6),
                  I("stamp", 0.4, s="2021.3", x=930, y=150, r=86, rot=-0.15),
                  kin("*앵커* 프로토콜", 0.3, x=1380, y=260, size=110, maxW=840),
                  kin(f"연 {RATE}% / *고정*", "fix", x=1380, y=560, size=120, maxW=840, step=0.2),
              ]}, hook=True, hook_cue="anc", cue={"anc": "앵커", "fix": "고정이었죠."}, amb=("office", 0.1), react="happy", prop="luna_phone"),
        pbeat(5, "다른 스테이블코인 이자보다| *훨씬 높은* 숫자였죠.| 너무 좋은 약속은 늘 비슷하게 생겼습니다.| 1936년 미국 정부 기록영화 속 땅 광고처럼요.",
              {"kind": "items", "trans": "slide", "items": [
                  film(0, [("plow_ad_onecrop", 3.0), ("plow_ad_tripled", 6.0)], x=700, y=420, w=1120, h=720, frame="film",
                       label="〈The Plow That Broke the Plains〉 1936"),
                  kin("6개월 만에 / 값 *3배*!", "ad", x=1560, y=320, size=96, maxW=470, step=0.2),
                  I("text", "ad", dt=0.6, s="지금 편지 주세요!", x=1560, y=560, size=58, font="hand", color=RED),
              ]}, cue={"high": "훨씬", "ad": "1936년"}, amb=("wind", 0.16), react="think"),
        pbeat(5, f"돈이 몰렸습니다.| 루나 값은 2021년 첫날 *65센트*에서| 2022년 4월 *119달러*까지.| *{TIMES}배*가 됩니다.",
              {"kind": "items", "trans": "zoom", "items": [
                  I("chart", 0.2, t2="top", box=[240, 170, 1250, 770], data=up, xr=[2021.0, 2022.3], yr=[0, 125], color=RED, width=8,
                    xt=[[2021.0, "2021.1"], [2021.5, "2021.7"], [2022.0, "2022.1"], [2022.26, "4월"]], yt=[[0, "0"], [50, "50달러"], [100, "100달러"]],
                    label="루나 가격 (코인마켓캡 일봉)", fill="rgba(224,56,60,0.16)", tip={"pre": "$", "dec": 1, "size": 50, "dy": -10},
                    marks=[{"x": 2021.0, "label": "65센트", "t": "c65", "dy": -70, "dx": 60}, {"x": 2022.26, "y": 116.4, "label": "119달러\n(장중 최고)", "t": "top", "dy": 90, "dx": -160}]),
                  I("icon", 0, name="luna_coin", x=1560, y=260, s=1.35, enter="big"),
                  I("gleam", 0.2, x=1560, y=230, r=200, n=5),
                  I("num", "x", v=TIMES, v0=1, roll=1.0, suf="배", x=1560, y=580, size=160, color=RED, enter="slam"),
                  I("text", "x", dt=0.3, s="1년 3개월 만에", x=1560, y=700, size=58, font="hand", color=INK),
              ]}, hook=True, hook_cue="x", cue={"c65": "65센트에서", "top": "119달러까지.", "x": f"{TIMES}배가"}, shake=[("x", 0.5)],
              amb=("ticker", 0.14), react="shock", quip=("x", f"{TIMES}배?!", 0.4), mus="build1"),
        pbeat(5, f"루나와 UST를 합친 몸값은 한때 *{round(CAP_PEAK / 1e8)}억 달러*,| 우리 돈 *약 {round(CAP_JO)}조 원*이었습니다.",
              {"kind": "items", "trans": "flash", "items": [
                  I("photo", 0, img="bubbles", x=620, y=430, w=980, h=787, rot=-0.02, caption="'월가의 거품, 언제나 똑같다' (퍽 잡지, 1901)", enter="none"),
                  I("gleam", 0.3, x=760, y=300, r=260, n=6),
                  I("num", "cap", v=round(CAP_PEAK / 1e8), v0=0, roll=0.9, suf="억 달러", x=1450, y=330, size=130, color=RED, enter="slam"),
                  I("text", "cap", dt=0.3, s="루나 + UST 시가총액 (2022.4)", x=1450, y=450, size=46, font="hand", color=GRAY),
                  I("text", "won", s=f"≈ 약 {round(CAP_JO)}조 원", x=1450, y=620, size=100, color=INK, enter="slam"),
              ]}, hook=True, hook_cue="cap", cue={"cap": f"{round(CAP_PEAK / 1e8)}억", "won": f"{round(CAP_JO)}조"}, amb=("market", 0.12), react="happy"),

        # ================================================================ 반전 1: 19.5% 의 정체
        pbeat(5, f"첫 번째 반전.| 그 *{RATE}%*는| 어디서 나온 돈이었을까요?",
              {"kind": "items", "dark": True, "trans": "tear", "items": [
                  *chapter("반전 1", f"{RATE}%의 정체", "이자는 어디서 왔나", sub_cue="where"),
                  I("icon", "where", dt=0.3, name="luna_phone", x=1700, y=640, s=0.6, enter="pop", o={"label": f"{RATE}%", "size": 60}),
              ]}, chap=f"반전 1 · *{RATE}%*의 정체", hook=True, mus="drop", cue={"where": "어디서"}, prop="luna_phone",
              sfx=[{"at": 0.05, "type": "chalk", "gain": 0.4}]),
        pbeat(5, "은행은 맡긴 돈을| *더 높은 이자*로 빌려주고,| 그 차이로 예금 이자를 줍니다.",
              {"kind": "items", "trans": "slide", "bg": "desk", "items": [
                  film(0, "bank_deposit", x=700, y=410, w=1060, h=700, frame="film", label="1948년 은행 교육 영화"),
                  kin("빌려준 이자 / > *예금 이자*", "hi", x=1600, y=380, size=92, maxW=560, step=0.25),
                  I("text", "gap", s="이 차이로 이자를 준다", x=1600, y=640, size=50, font="hand", color=CHALK),
              ]}, cue={"hi": "더", "gap": "차이로"}, amb=("room", 0.12), react="think"),
        pbeat(5, "그런데 앵커는 *거꾸로*였습니다.| 빌려 간 사람이 내는 이자가| 맡긴 사람에게 주는 이자보다 *낮았죠*.",
              {"kind": "items", "trans": "zoom", "items": [
                  *bars(0.2, 520, 770, [(42, "들어오는 이자", GREEN, "빌린 사람"), (100, "나가는 이자", RED, f"{RATE}%")], w=280, gap=320, hmax=560),
                  kin("*거꾸로*", "rev", x=1560, y=220, size=140, maxW=600),
                  I("stamp", "low", s="적자", x=1560, y=540, r=140, rot=-0.18),
                  I("arrow", "low", dt=0.2, x=1180, y=420, to=[1380, 520], color=RED, width=12),
                  I("mcd_flow", "inn", x=260, y=300, to=[430, 520], n=2, color=GREEN, speed=0.5),
                  I("mcd_flow", "outt", x=1120, y=230, to=[1360, 120], n=4, color=RED, speed=0.8),
              ]}, hook=True, hook_cue="rev", cue={"rev": "거꾸로였습니다.", "inn": "내는", "outt": "주는", "low": "낮았죠."}, shake=[("low", 0.4)], react="shock", amb=("office", 0.08)),
        pbeat(5, f"모자란 이자는 테라 쪽이| *금고*에 돈을 부어 메웠습니다.| 2022년 4월엔 그 돈이| 하루에만 *600만 달러*, *약 {round(SUB_EOK)}억 원*이었죠.",
              {"kind": "items", "trans": "drop", "items": [
                  I("photo", 0, img="vault", x=640, y=440, w=1020, h=794, rot=-0.02, caption="미국 조폐국 금고 (1914)", enter="none"),
                  I("text", "day", s="하루에만", x=1500, y=170, size=72, font="hand", color=INK),
                  I("text", "usd", s="600만 달러", x=1500, y=320, size=90, color=INK, enter="slam"),
                  I("num", "won", v=round(SUB_EOK), v0=0, roll=0.8, pre="약 ", suf="억 원", x=1470, y=540, size=130, color=RED, enter="slam"),
                  I("text", "won", dt=0.4, s="(2022년 4월, 앵커 보조금)", x=1500, y=660, size=44, font="hand", color=GRAY),
              ]}, hook=True, hook_cue="won", cue={"vault": "금고에", "day": "하루에만", "usd": "600만", "won": f"{round(SUB_EOK)}억"},
              shake=[("won", 0.5)], amb=("room", 0.12), react="shock", quip=("won", "하루에?!", 0.4)),
        pbeat(5, "그 금고를 채운 돈은요?| 테라 쪽이 *루나를 UST로 바꿔서* 마련했습니다.",
              {"kind": "items", "trans": "page", "bg": "desk", "items": [
                  I("icon", 0, name="luna_coin", x=380, y=430, s=1.6, enter="big", o={"label": "루나"}),
                  I("mcd_flow", "conv", x=560, y=430, to=[850, 430], label="UST로 바꿔", n=3, color=RED, sym="L"),
                  I("icon", 0.3, name="dia_vault", x=1060, y=440, s=1.25, enter="pop", o={"open": 1}),
                  I("mcd_flow", "conv", dt=0.6, x=1250, y=430, to=[1480, 430], label="이자로", n=3),
                  I("icon", 0.6, name="luna_phone", x=1690, y=430, s=1.1, enter="pop", o={"label": f"{RATE}%", "size": 66}),
                  kin("이자의 재료 = *루나*", "luna", x=1060, y=120, size=96, maxW=1000),
              ]}, cue={"luna": "루나를", "conv": "UST로"}, react="think", amb=("machine", 0.08)),
        pbeat(5, f"결국 {RATE}%는 장사로 번 돈이 아니라| *루나 값에 기댄 보조금*이었습니다.| 루나 값이 버텨 줘야 돌아가는 구조였죠.",
              {"kind": "items", "trans": "flash", "items": [
                  I("icon", 0, name="luna_phone", x=380, y=440, s=1.6, enter="big", o={"label": f"{RATE}%", "size": 70}),
                  I("kin", 0.1, words=[[f"{RATE}%", 0.1], ["=", 0.3], ["\n", 0], ["보조금", "sub", {"hl": "box"}]], x=1180, y=380, size=150, maxW=1100),
                  I("text", "biz", s="장사로 번 돈? ✕", x=1180, y=720, size=64, font="hand", color=GRAY, enter="slam", out="loop", odur=0.2),
                  I("text", "loop", s="루나 값이 버텨야만", x=1180, y=720, size=70, font="hand", color=RED),
                  I("gleam", "sub", x=1180, y=480, r=320, n=7),
              ]}, hook=True, hook_cue="sub", cue={"biz": "장사로", "sub": "루나", "loop": "버텨"}, react="point", amb=("office", 0.08)),
        pbeat(5, f"그래도 돈은 계속 몰렸습니다.| 무너지기 직전, UST *{UST_ALL}억 개* 가운데| *약 {ANCHOR}억 개*가 앵커에 들어가 있었죠.| *세 개 중 두 개*입니다.",
              {"kind": "items", "trans": "slide", "items": [
                  I("mcd_pie", 0.1, x=600, y=440, r=300, parts=[{"v": ANCHOR, "color": UST_C, "label": f"앵커에\n약 {ANCHOR}억 개"},
                                                              {"v": UST_ALL - ANCHOR, "color": "#d9cfb8", "label": "나머지", "out": 60}],
                    start=-1.9, hl=0, hlAt="ank"),
                  I("text", 0.3, s=f"UST 전체 {UST_ALL}억 개", x=1460, y=170, size=64, color=INK, enter="slam"),
                  I("underline", "sup", x=1460, y=200, w=520, color=RED, width=8),
                  I("gleam", "brk", x=600, y=440, r=300, n=6),
                  kin("세 개 중 / *두 개*", "two", x=1460, y=420, size=130, maxW=700, step=0.2),
                  *[I("icon", "two", dt=0.5 + 0.15 * i, name="luna_ust", x=1300 + i * 170, y=690, s=0.62, enter="pop", small=True,
                      o={"fill": UST_C if i < 2 else "#d9cfb8"}) for i in range(3)],
              ]}, hook=True, hook_cue="two", cue={"brk": "무너지기", "sup": f"{UST_ALL}억", "ank": f"{ANCHOR}억", "two": "세"}, react="shock", amb=("market", 0.1)),
        pbeat(5, "진짜 은행 예금이라면| 나라가 지켜 주는 *예금보험*이 있습니다.| 1948년 미국 교육 영화 속 이 명판처럼요.",
              {"kind": "items", "group": "fdic", "trans": "drop", "bg": "desk", "items": [
                  film(0, [("bank_exterior", 2.6), ("fdic_plaque", 5.0), ("passbook", 3.0)], x=660, y=410, w=1040, h=700, frame="tv",
                       label="1948년 은행 교육 영화"),
                  kin("*예금보험*", "ins", x=1590, y=260, size=104, maxW=420),
                  I("text", "plq", s="1만 달러까지 보호", x=1590, y=470, size=52, font="hand", color=CHALK),
              ]}, cue={"ins": "예금보험이", "plq": "명판처럼요."}, amb=("room", 0.1), react="think"),
        pbeat(5, "하지만 앵커엔| *그런 보험이 없었습니다*.| 은행처럼 이자를 줬지만,| 은행은 아니었던 거죠.",
              {"kind": "items", "group": "fdic", "items": [
                  I("line", "no", pts=[[1400, 290], [1780, 230]], color=RED, width=14),
                  I("stamp", "no", dt=0.3, s="보험 없음", x=1590, y=650, r=140, rot=-0.2),
              ]}, hook=True, hook_cue="no", cue={"no": "그런"}, shake=[("no", 0.5)], react="sad"),

        # ================================================================ 무너진 7일
        pbeat(5, "그리고 2022년 5월,| 모든 게 *7일* 만에 무너집니다.",
              {"kind": "items", "dark": True, "trans": "burn", "items": [
                  *chapter("무너진 7일", "2022년 5월 7일 ~ 13일", "코인판 뱅크런", sub_cue="d7"),
              ]}, chap="무너진 *7일*", hook=True, mus="tension", cue={"d7": "7일"}, prop="luna_ust",
              sfx=[{"at": 0.05, "type": "chalk", "gain": 0.4}]),
        pbeat(5, "5월 7일 토요일.| 큰 지갑 *두 개*가 앵커에서| *3억 7,500만 UST*를 빼 갑니다.",
              {"kind": "items", "trans": "zoom", "bg": "desk", "items": [
                  I("icon", 0, name="luna_phone", x=520, y=440, s=1.75, enter="big",
                    o={"label": "−3.75억", "sub": "앵커 · 출금", "size": 62, "lc": RED, "btnText": "출금 완료", "btn": RED}),
                  I("icon", "two", name="moneybag", x=1230, y=270, s=1.1, enter="pop"),
                  I("icon", "two", dt=0.2, name="moneybag", x=1480, y=270, s=1.1, enter="pop"),
                  I("text", "two", dt=0.4, s="큰 지갑 2개", x=1355, y=420, size=60, font="hand", color=CHALK),
                  I("num", "wd", v=WD, v0=0, roll=0.8, fmt="kr", dec=1, suf=" UST", x=1360, y=610, size=110, color=RED, enter="slam"),
              ]}, hook=True, hook_cue="wd", cue={"two": "두", "wd": "3억"}, shake=[("wd", 0.5)], amb=("ticker", 0.1), react="shock"),
        pbeat(5, "다른 큰손들도 줄줄이 따라 뺐고,| UST 값이 *1달러 아래로* 미끄러지기 시작합니다.",
              {"kind": "items", "trans": "slide", "items": [
                  ust_chart(0.1, "slip", x_to=9.6),
                  I("photo", "more", img="rumor", x=1560, y=440, w=440, h=658, rot=0.03, caption="'소문 아주머니' (퍽, 1909)", enter="slap"),
              ]}, cue={"more": "다른", "slip": "1달러"}, amb=("ticker", 0.12), react="think"),
        pbeat(5, "은행으로 치면 *뱅크런*이었습니다.| 1930년 12월, 뉴욕에서 네 번째로 큰 은행이 문을 닫았을 때| 예금자들은 이렇게 거리로 몰려나왔죠.",
              {"kind": "items", "group": "run", "trans": "page", "items": [
                  I("photo", 0, img="bankus", x=960, y=420, w=1440, h=825, rot=-0.01, frame="none", enter="none", zoom=[1.0, 1.1], kb=9,
                    caption="문 닫은 '뱅크 오브 유나이티드 스테이츠'의 예금자들 (뉴욕)"),
                  I("kin", "run", words=[["뱅크런", "run", {"hl": "box"}]], x=1480, y=130, size=120, plate=True),
                  I("tag", "y30", x=560, y=690, label="1930년 12월 11일 · 뉴욕", w=560, h=96, size=46),
              ]}, hook=True, hook_cue="run", cue={"run": "뱅크런이었습니다.", "y30": "1930년"}, amb=("crowd", 0.2), react="sad"),
        pbeat(5, "테라 쪽은 1달러를 지키려고| 모아 둔 *비트코인 약 8만 개*를 포함해| 약 *25억 달러*를 쏟아붓습니다.",
              {"kind": "items", "trans": "drop", "bg": "desk", "items": [
                  I("icon", 0, name="luna_btc", x=560, y=520, s=2.5, enter="big", o={"n": 11}),
                  I("gleam", 0.2, x=560, y=420, r=300, n=6),
                  I("num", "btc", v=8, v0=0, roll=0.6, pre="약 ", suf="만 개", x=1460, y=250, size=140, color=INK, enter="slam"),
                  I("text", "btc", dt=0.3, s="비트코인", x=1460, y=370, size=60, font="hand", color=CHALK),
                  I("text", "usd", s="≈ 25억 달러", x=1460, y=560, size=110, color=RED, enter="slam"),
                  I("text", "usd", dt=0.3, s=f"(약 {DEF_JO:.1f}조 원)", x=1460, y=680, size=56, font="hand", color=CHALK),
              ]}, hook=True, hook_cue="btc", cue={"btc": "비트코인", "usd": "25억"}, amb=("machine", 0.12), react="think"),
        pbeat(5, "하지만 소용없었습니다.| 5월 9일 밤, UST는 *75센트*까지 밀립니다.",
              {"kind": "items", "trans": "flash", "items": [
                  ust_chart(0.1, "c75", x_from=9.6, x_to=10.1,
                            marks=[{"x": 9.9583, "y": round(UST_LOW, 3), "label": "75센트", "t": "c75", "dy": 80, "dx": 40, "size": 52}]),
                  I("icon", 0, name="luna_ust", x=1580, y=280, s=1.4, enter="big", o={"crack": 0.6}),
                  I("text", "c75", s="75센트", x=1580, y=580, size=130, color=RED, enter="slam"),
                  I("text", "c75", dt=0.3, s="5월 9일 밤 (UTC)", x=1580, y=690, size=50, font="hand", color=GRAY),
              ]}, hook=True, hook_cue="c75", cue={"c75": "75센트까지"}, shake=[("c75", 0.6)], react="shock", amb=("ticker", 0.14)),
        pbeat(5, "같은 날, 권도형은 트위터에 이렇게 씁니다.| *돈을 더 투입하는 중이다.| 침착하게, 친구들.*",
              {"kind": "items", "trans": "slide", "bg": "desk", "items": [
                  I("luna_tweet", 0.1, x=960, y=380, w=1300, h=430, name="Do Kwon", handle="@stablekwon",
                    s="Deploying more capital - steady lads", when="2022년 5월 10일 오전 3:36 (한국 시각) · 재구성", size=64),
                  kin("자금 *더 투입* 중. / 침착하게, 친구들.", "tw", x=960, y=740, size=90, maxW=1500, step=0.18),
              ]}, cue={"tw": "돈을"}, react="think", quip=("tw", "침착…?", 0.8), amb=("office", 0.1)),
        pbeat(5, "그때부터 이른바 *죽음의 소용돌이*가 시작됩니다.| UST를 루나로 바꾸는 사람이 몰리자| 약속대로 루나가 *새로 찍혀 나왔죠*.",
              {"kind": "items", "trans": "zoom", "items": [
                  I("luna_spiral", 0, x=640, y=440, r=430, n=30),
                  I("kin", "dth", words=[["죽음의", "dth", {"hl": "box"}], ["\n", 0], ["소용돌이", "dth", {"hl": "box"}, 0.25]], x=1480, y=300, size=120, maxW=700),
                  I("text", "dth", dt=0.6, s="(금융정보분석원 표현)", x=1480, y=520, size=44, font="hand", color=GRAY),
                  I("luna_printer", "mint", x=1480, y=700, s=0.75, rate0=3, rate1=24, ramp=3),
              ]}, hook=True, hook_cue="dth", cue={"dth": "죽음의", "mint": "새로"}, amb=("machine", 0.16), react="shock"),
        pbeat(5, "루나가 넘쳐 나니 값이 떨어지고,| 값이 떨어지니 더 많이 찍어야 했습니다.| 5월 6일 *3억 4천만 개*였던 루나는| 일주일 뒤 코인마켓캡 기준 *6조 5천억 개*.",
              {"kind": "items", "trans": "page", "bg": "desk", "items": [
                  film(0, "money_presses", x=680, y=410, w=1040, h=700, frame="film", label="1933년 미국 조폐국 인쇄기 (기록 영상)"),
                  I("text", "s06", s="3억 4천만 개", x=1510, y=220, size=84, color=CHALK, enter="slam"),
                  I("text", "s06", dt=0.3, s="5월 6일", x=1510, y=310, size=50, font="hand", color=CHALK),
                  I("arrow", "s13", x=1510, y=350, to=[1510, 450], color=RED, width=12),
                  I("text", "s13", dt=0.2, s="6조 5천억 개", x=1510, y=550, size=94, color=RED, enter="slam"),
                  I("text", "s13", dt=0.5, s="5월 13일", x=1510, y=650, size=50, font="hand", color=CHALK),
              ]}, hook=True, hook_cue="s13", cue={"s06": "3억", "s13": "6조"}, shake=[("s13", 0.6)], amb=("machine", 0.2), react="shock"),
        pbeat(5, "*약 1만 9천 배*로 불어난 거죠.",
              {"kind": "items", "trans": "drop", "items": [
                  I("luna_printer", 0, x=960, y=560, s=1.9, rate0=6, rate1=60, ramp=1.5),
                  kin("약 *1만 9천 배*", 0.1, x=960, y=150, size=130, maxW=1200),
              ]}, cue={}, amb=("machine", 0.22), react="shock", quip=(0.6, "멈춰!!", 0.0)),
        pbeat(5, f"그사이 루나 값은| 5월 6일 *77달러*에서| 13일엔 *1만 분의 1달러*로.| *{DROP:.4f}%*가 사라졌습니다.",
              {"kind": "items", "trans": "slide", "items": [
                  I("chart", 0.2, t2="l13", box=[250, 170, 1240, 770], data=crash, xr=[5.8, 13.3], yr=[0.00005, 200], log=True, color=RED, width=10,
                    xt=[[d, f"5/{d}"] for d in (6, 8, 10, 12, 13)], yt=[[100, "100달러"], [1, "1달러"], [0.01, "1센트"], [0.0001, "0.0001달러"]],
                    label="루나 가격 (코인마켓캡 일봉, 눈금 10배씩)", fill="rgba(224,56,60,0.16)",
                    marks=[{"x": 6, "label": "77달러", "t": "l06", "dy": -60, "dx": 50}, {"x": 13, "label": "0.0001달러", "t": "l13", "dy": -80, "dx": -80}]),
                  I("icon", 0, name="luna_coin", x=1530, y=260, s=1.3, enter="big", out="vanish", leave="poof", odur=0.4),
                  I("dust", "vanish", x=1530, y=260, power=1.6, n=50),
                  I("text", 0.4, s="77달러 → 0.0001달러", x=1530, y=450, size=48, font="hand", color=INK),
                  I("text", "gone", s=f"−{DROP:.4f}%", x=1530, y=600, size=88, color=RED, enter="slam"),
                  I("text", "gone", dt=0.3, s="5월 6일 → 13일", x=1530, y=700, size=50, font="hand", color=GRAY),
              ]}, hook=True, hook_cue="gone", cue={"l06": "77달러에서", "l13": "1만", "gone": f"{DROP:.4f}%가", "vanish": "사라졌습니다."}, shake=[("gone", 0.7)],
              react="shock", amb=("ticker", 0.12)),
        pbeat(5, "테라 블록체인은 멈춰 섰고,| 국내 거래소들도 5월 13일| 줄줄이 *상장 폐지*를 알립니다.",
              {"kind": "items", "trans": "crumple", "items": [
                  film(0, [("plow_ticker", 2.3), ("plow_ticker2", 1.8), ("plow_ticker_crash", 4.0)], x=660, y=410, w=1040, h=700, frame="tv",
                       label="쓰러지는 시세기 (1936년 미국 정부 기록영화)", loop=False),
                  I("stamp", "del", s="상장 폐지", x=1590, y=330, r=150, rot=-0.2),
                  I("text", "del", dt=0.3, s="2022.5.13", x=1590, y=570, size=76, color=INK),
              ]}, cue={"halt": "멈춰", "del": "상장"}, shake=[("del", 0.5)], amb=("ticker", 0.2), react="sad"),
        pbeat(5, f"1달러짜리 UST는 *몇 센트*짜리가 됐고,| 둘을 합친 몸값은 일주일 만에| *{round(CAP06 / 1e8)}억 달러*에서 *{round(CAP13 / 1e8)}억 달러*로.",
              {"kind": "items", "trans": "drop", "items": [
                  *bars(0.2, 480, 780, [(CAP06 / 1e8, "5월 6일", INK, f"{round(CAP06 / 1e8)}억 달러"), (CAP13 / 1e8, "5월 13일", RED, f"{round(CAP13 / 1e8)}억 달러")],
                        w=260, gap=300, hmax=580, vs=56),
                  I("icon", "cent", name="luna_ust", x=1580, y=300, s=1.4, enter="slam", o={"crack": 1, "label": "¢15"}),
                  I("text", "small", s=f"−{round((1 - CAP13 / CAP06) * 100)}%", x=1580, y=620, size=140, color=RED, enter="slam"),
                  I("text", "sum", s="루나 + UST 몸값", x=1000, y=130, size=60, font="hand", color=INK, enter="slam"),
                  I("arrow", "wk", x=640, y=230, to=[1010, 640], color=RED, width=11, bend=-0.25),
                  I("text", "wk", dt=0.3, s="일주일", x=900, y=360, size=60, font="hand", color=RED),
              ]}, hook=True, hook_cue="small", cue={"cent": "몇", "sum": "합친", "wk": "일주일", "small": f"{round(CAP13 / 1e8)}억"}, react="sad", amb=("wind", 0.12)),
        pbeat(5, "그런데 이상한 점이 하나 있습니다.| 1년 전에도 UST는 1달러 아래로 떨어진 적이 있거든요.| 그땐 *멀쩡히* 돌아왔습니다.",
              {"kind": "items", "trans": "page", "items": [
                  I("chart", 0.1, t2="back", box=[250, 170, 1260, 770], data=dip21, xr=[year("2021-04-20"), year("2021-06-15")], yr=[0.85, 1.05], color=INK, width=8,
                    ref={"y": 1.0, "label": "1달러", "t": 0, "color": RED}, under=True,
                    xt=[[year("2021-05-01"), "5/1"], [year("2021-05-23"), "5/23"], [year("2021-06-10"), "6/10"]],
                    yt=[[0.9, "90센트"], [1.0, "1달러"]], label="UST 가격 (2021년 5월, 코인마켓캡 일봉)", fill="rgba(90,163,224,0.18)",
                    tip={"pre": "$", "dec": 3, "size": 48},
                    marks=[{"x": year("2021-05-23"), "label": "장중 92센트 아래", "t": "dip", "dy": 90, "dx": 60}]),
                  I("icon", 0, name="luna_ust", x=1550, y=260, s=1.3, enter="big"),
                  I("text", 0.3, s="2021년 5월", x=1550, y=450, size=64, font="hand", color=INK),
                  kin("*멀쩡히* / 회복?", "back", x=1550, y=640, size=96, maxW=460),
                  I("sticker", "odd", s="?!", x=1300, y=110, size=90),
              ]}, cue={"odd": "이상한", "dip": "1년", "back": "멀쩡히"}, react="think", amb=("ticker", 0.08)),

        # ================================================================ 반전 2: 1달러를 지킨 진짜 손
        pbeat(5, "두 번째 반전.| 2021년에 1달러를 되찾아 준 건| *알고리즘이 아니었습니다*.",
              {"kind": "items", "dark": True, "trans": "tear", "items": [
                  *chapter("반전 2", "1달러를 지킨 진짜 손", "알고리즘이 아니었다", sub_cue="not"),
              ]}, chap="반전 2 · 1달러를 지킨 *진짜 손*", hook=True, mus="stop", cue={"not": "알고리즘이"}, prop="luna_ust",
              sfx=[{"at": 0.05, "type": "chalk", "gain": 0.4}]),
        pbeat(5, "당시 권도형은| 알고리즘이 *스스로* 1달러를 되찾았다고 말했습니다.",
              {"kind": "items", "group": "hand", "trans": "zoom", "items": [
                  I("luna_hand", 0, x=820, y=400, w=1300, cs=1.3, label="알고리즘?", out="end", odur=0.05),
                  I("speech", 0.4, s="알고리즘이 스스로!", x=1500, y=170, size=64, tail=[1000, 330]),
                  I("text", 0.6, s="2021년 5월", x=1560, y=520, size=64, font="hand", color=INK),
                  I("kin", "self", words=[["스스로?", "self", {"hl": "circle"}]], x=1560, y=380, size=100, maxW=480, out="end", odur=0.05),
                  I("gleam", "back", x=820, y=300, r=220, n=5),
              ]}, mus="build2", cue={"self": "스스로", "back": "되찾았다고"}, react="think", amb=("office", 0.1)),
        pbeat(5, "하지만 미국 검찰에 따르면,| 실제로는 한 *고빈도 거래 회사*가| 비밀리에 UST를 *대량으로 사들여* 값을 받쳤습니다.",
              {"kind": "items", "group": "hand", "items": [
                  I("luna_hand", 0, x=820, y=400, w=1300, cs=1.3, label="알고리즘?", reveal="firm", enter="none"),
                  I("kin", "firm", words=[["숨은", "firm"], ["손", "firm", {"hl": "box"}, 0.2]], x=1530, y=330, size=120, maxW=480),
                  card("buy", 1530, 640, 520, 230, [("미국 법무부", 40, "hand", GRAY), ("비밀 합의로", 56, "serif", INK), ("UST 대량 매수", 64, "serif", RED)], rot=0.02),
                  I("stamp", "doj", s="미국 검찰", x=1530, y=170, r=96, rot=-0.15),
              ]}, hook=True, hook_cue="firm", mus_extra=[("drop", "firm")], cue={"doj": "검찰에", "firm": "고빈도", "buy": "대량으로"}, shake=[("firm", 0.4)],
              react="shock", quip=("firm", "손이었어?!", 0.5)),
        pbeat(5, "권도형은 2025년 8월 미국 법정에서 이렇게 인정했습니다.| *1달러를 되찾은 이유에 대해 거짓말을 했다.| 제가 한 일은 잘못이었다.*",
              {"kind": "items", "trans": "page", "items": [
                  I("photo", 0, img="room", x=640, y=430, w=1060, h=707, rot=-0.02, caption="맨해튼 연방법원 법정 (2019)", enter="none"),
                  I("text", "q", s="“What I did was wrong.”", x=1490, y=260, size=54, font="serif", color=INK, enter="type", cps=14),
                  kin("제가 한 일은 / *잘못*이었다", "wrong", x=1490, y=540, size=92, maxW=600, step=0.2),
              ]}, cue={"q": "1달러를", "wrong": "제가"}, react="sad", amb=("room", 0.12)),
        pbeat(5, "미국 검찰은 이 거짓말 뒤에| UST가 크게 불어났다고 봅니다.| 1년 만에 시장 규모가 *약 9배*.",
              {"kind": "items", "trans": "slide", "items": [
                  *bars(0.2, 520, 780, [(1, "2021년 5월", INK, "1"), (9, "2022년 5월", RED, "약 9배")], w=260, gap=320, hmax=600, vs=60),
                  kin("거짓말 위에 / *9배*", "x9", x=1540, y=330, size=110, maxW=520, step=0.2),
                  I("text", "x9", dt=0.5, s="UST 시가총액 (미국 법무부)", x=1540, y=600, size=46, font="hand", color=GRAY),
                  I("text", "lie", s="거짓말 이후", x=830, y=150, size=64, font="hand", color=RED, enter="slam"),
                  I("arrow", "grow", x=660, y=650, to=[1060, 250], color=RED, width=12, bend=-0.25),
              ]}, hook=True, hook_cue="x9", cue={"lie": "거짓말", "grow": "크게", "x9": "약"}, react="shock", amb=("market", 0.1)),
        pbeat(5, "거짓말은 하나 더 있었습니다.| 권도형은 한국 결제 앱 *차이*의 결제가| 테라 블록체인으로 처리된다고 말했지만,| 미국 검찰은 실제론 *기존 결제망*이었다고 밝힙니다.",
              {"kind": "items", "trans": "zoom", "bg": "desk", "items": [
                  I("icon", 0, name="luna_phone", x=520, y=440, s=1.75, enter="big", o={"label": "결제 완료", "sub": "결제 앱 '차이'", "size": 50, "lc": INK, "btnText": "결제하기"}),
                  card(0.4, 1400, 230, 760, 170, [("권도형의 말", 40, "hand", GRAY), ("테라 블록체인으로 처리", 56, "serif", INK)], rot=-0.02),
                  I("stamp", "real", s="사실 아님", x=1670, y=210, r=110, rot=-0.2),
                  card("real", 1400, 590, 760, 190, [("미국 법무부", 40, "hand", GRAY), ("실제론 기존 결제망", 64, "serif", RED)], rot=0.02),
              ]}, cue={"chai": "차이의", "say": "테라", "real": "기존"}, react="think", amb=("market", 0.1)),

        # ================================================================ 반전 3: 28만 명의 비밀
        pbeat(5, "세 번째 반전은| 바로 *우리 이야기*입니다.",
              {"kind": "items", "dark": True, "trans": "burn", "items": [
                  *chapter("반전 3", "28만 명의 비밀", "누가 마지막까지 남았나", sub_cue="us"),
              ]}, chap="반전 3 · *28만 명*의 비밀", hook=True, mus="drop", cue={"us": "우리"}, prop="luna_coin",
              sfx=[{"at": 0.05, "type": "chalk", "gain": 0.4}]),
        pbeat(5, f"폭락 직전인 5월 6일,| 국내 5대 거래소에서 루나를 가진 사람은| *약 {HOLD06}만 명*이었습니다.",
              {"kind": "items", "group": "kr", "trans": "slide", "items": [
                  I("people", 0.1, x=800, y=250, n=HOLD06, cols=HOLD06, gap=140, ps=0.62, fill="rgba(35,54,94,0.22)"),
                  I("text", "n", s=f"{HOLD06}만 명", x=1640, y=240, size=84, color=INK, enter="slam"),
                  I("text", "n", dt=0.3, s="5월 6일", x=1640, y=330, size=48, font="hand", color=GRAY),
                  I("tag", 0.6, x=800, y=340, label="한 사람 = 1만 명 (국내 5대 거래소)", w=760, h=90, size=42, out="end", odur=0.2),
                  I("icon", "coin", name="luna_coin", x=1640, y=560, s=0.95, enter="pop", out="end", odur=0.2),
                  I("gleam", "coin", dt=0.2, x=1640, y=540, r=150, n=4, out="end", odur=0.2),
              ]}, cue={"coin": "루나를", "n": f"{HOLD06}만"}, amb=("street", 0.12), react="think"),
        pbeat(5, f"그런데 폭락 뒤인 5월 18일엔| *약 {HOLD18}만 명*으로 늘어 있었습니다.| 열흘 사이 *{HOLD18 - HOLD06}만 명*이 새로 들어온 거죠.",
              {"kind": "items", "group": "kr", "items": [
                  I("people", "m18", x=820, y=640, n=HOLD18 - HOLD06, cols=9, gap=140, ps=0.62, k=HOLD18 - HOLD06, hl="new"),
                  I("num", "m18", v=HOLD18, v0=HOLD06, roll=0.9, suf="만 명", x=1640, y=600, size=96, color=RED, enter="slam"),
                  I("text", "m18", dt=0.3, s="5/18 · 금융정보분석원", x=1640, y=700, size=38, font="hand", color=GRAY),
                  I("text", "new", s=f"+{HOLD18 - HOLD06}만", x=1640, y=470, size=80, color=RED, enter="slam"),
                  I("text", "after", s="폭락 뒤 → 5월 18일", x=800, y=440, size=64, font="hand", color=RED, enter="slam"),
              ]}, hook=True, hook_cue="m18", cue={"after": "폭락", "m18": f"{HOLD18}만", "new": f"{HOLD18 - HOLD06}만"}, shake=[("m18", 0.4)], react="shock",
              quip=("new", "폭락 중에?!", 0.4)),
        pbeat(5, "보유자 절반 넘게가| *값이 곤두박질치던 때* 루나를 갖게 된 사람들이었고,| 언론은 이를 *죽음의 단타*라고 불렀습니다.",
              {"kind": "items", "trans": "drop", "items": [
                  I("photo", 0, img="fedhall", x=660, y=430, w=1080, h=800, rot=-0.02, caption="1929년 10월 폭락 때 월가에 몰려든 사람들", enter="none"),
                  kin("절반 넘게 / *급락 때* 샀다", "fall", x=1510, y=300, size=92, maxW=540, step=0.2),
                  I("kin", "dan", words=[["죽음의", "dan"], ["단타", "dan", {"hl": "box"}, 0.2]], x=1510, y=620, size=100, maxW=540),
              ]}, hook=True, hook_cue="dan", cue={"fall": "값이", "dan": "죽음의"}, amb=("crowd", 0.18), react="sad"),
        pbeat(5, "미국 연구도 같은 그림을 보여 줍니다.| 1,000만 UST 넘게 맡긴 *큰손*들은| 5월 12일까지 *거의 다* 빠져나갔지만,",
              {"kind": "items", "group": "wal", "trans": "page", "bg": "cork", "items": [
                  I("icon", 0, name="moneybag", x=500, y=360, s=2.2, enter="big"),
                  I("text", 0.2, s="큰손 (1,000만 UST 넘게)", x=500, y=600, size=52, font="serif", color=INK, small=False),
                  I("icon", 0.3, name="piggy", x=1420, y=360, s=2.2, enter="slap", alpha=0.45),
                  I("text", 0.5, s="작은 지갑 (1,000 UST 미만)", x=1420, y=600, size=52, font="serif", color=INK),
                  I("mcd_flow", "out", x=640, y=300, to=[900, 170], n=4, color=RED, sym="$", speed=0.9),
                  I("stamp", "out", dt=0.3, s="탈출 ~100%", x=520, y=760, r=110, rot=-0.15),
                  I("text", "out", dt=0.5, s="5/12까지", x=850, y=140, size=56, font="hand", color=RED),
                  I("text", "nber", s="미국 NBER 연구 (2023)", x=960, y=130, size=58, font="hand", color=GRAY, enter="slam"),
                  I("circle", "tenm", x=500, y=600, rx=310, ry=64, width=8),
                  I("gleam", "big", x=500, y=330, r=220, n=5),
              ]}, cue={"nber": "연구도", "tenm": "1,000만", "big": "큰손들은", "out": "거의"}, amb=("office", 0.1), react="think"),
        pbeat(5, f"1,000 UST도 안 되는 *작은 지갑*들은| 5월 10일까지 오히려 돈을 더 넣었고,| 11일에도 *{SMALL_LEFT}%*가 남아 있었습니다.",
              {"kind": "items", "group": "wal", "items": [
                  I("icon", 0, name="piggy", x=1420, y=360, s=2.2, enter="pop"),
                  I("circle", 0.3, x=1420, y=360, rx=270, ry=210, width=9),
                  I("text", "more", s="5/10까지 더 넣음", x=1420, y=120, size=56, font="hand", color=GREEN),
                  I("num", "left", v=SMALL_LEFT, v0=0, roll=0.7, suf="% 남음", x=1420, y=760, size=96, color=RED, enter="slam"),
              ]}, hook=True, hook_cue="left", cue={"more": "5월", "left": f"{SMALL_LEFT}%가"}, react="shock"),
        pbeat(5, f"평균 손실도 달랐습니다.| 큰손은 *{BIG_LOSS}%*,| 작은 지갑은 *{SMALL_LOSS}%*.",
              {"kind": "items", "trans": "zoom", "items": [
                  *bars(0.1, 600, 780, [(BIG_LOSS, "큰손", INK, f"{BIG_LOSS}%"), (SMALL_LOSS, "작은 지갑", RED, f"{SMALL_LOSS}%")], w=280, gap=380, hmax=560, vs=72),
                  I("text", 0.1, s="평균 손실 (NBER 연구)", x=930, y=110, size=56, font="hand", color=GRAY),
                  I("icon", "big", name="moneybag", x=1560, y=300, s=1.0, enter="pop"),
                  I("icon", "small", name="piggy", x=1560, y=560, s=1.0, enter="pop"),
                  I("circle", "p26", x=600, y=560, rx=130, ry=64, width=8),
                  I("circle", "small", dt=0.4, x=1260, y=180, rx=130, ry=64, width=8),
              ]}, cue={"big": "큰손은", "p26": "26%,", "small": "작은"}, react="sad", amb=("office", 0.08), quip=("small", "더 잃었네…", 0.6)),
        pbeat(5, "정보가 빠른 쪽은 먼저 떠나고,| 늦은 쪽이 마지막까지 남은 거죠.| 90년 전 뉴욕 예금자들도| 이런 팻말을 들었습니다.| *작은 예금자부터 돌려 달라.*",
              {"kind": "items", "trans": "slide", "items": [
                  I("photo", 0, img="bankus", x=960, y=420, w=1440, h=825, rot=0.01, frame="none", enter="none", kbz=False),
                  I("circle", "sign", x=990, y=312, rx=140, ry=80, width=10),
                  card("say", 960, 740, 1100, 170, [("“PAY SMALL DEPOSITORS FIRST”", 46, "serif", INK), ("작은 예금자부터 돌려 달라", 64, "serif", RED)], rot=-0.01, depth=0),
              ]}, hook=True, hook_cue="say", cue={"sign": "팻말을", "say": "작은"}, cam=[("sign", 990, 330, 1.55, 1.4)],
              amb=("crowd", 0.18), react="sad"),

        # ================================================================ 그 후
        pbeat(5, "그럼 권도형은 그 뒤 어떻게 됐을까요?",
              {"kind": "items", "dark": True, "trans": "page", "items": [
                  *chapter("그 후", "도망, 체포, 징역 15년"),
              ]}, chap="그 후 · *징역 15년*", mus="setup", cue={}, prop="luna_gavel", sfx=[{"at": 0.05, "type": "chalk", "gain": 0.4}]),
        pbeat(5, "2022년 9월, 한국 법원이 체포영장을 내자| 권도형은 트위터에 씁니다.| *나는 도망 다니는 게 아니다.*| 며칠 뒤 인터폴은 *적색수배*를 내리죠.",
              {"kind": "items", "trans": "slide", "bg": "desk", "items": [
                  I("luna_tweet", 0, x=880, y=420, w=1240, h=420, name="Do Kwon", handle="@stablekwon",
                    s="I am not \"on the run\" or anything similar", when="2022년 9월 18일 · 재구성", size=56, dt=0.0),
                  I("stamp", "red", s="적색수배", x=1660, y=200, r=130, rot=-0.18),
                  kin("나는 *도망* 중이 아니다", "run", x=880, y=760, size=90, maxW=1300),
              ]}, hook=True, hook_cue="red", cue={"red": "적색수배를", "run": "나는"}, react="think", amb=("office", 0.1)),
        pbeat(5, "그리고 2023년 3월 23일, 몬테네그로 포드고리차 공항.| 두바이행 비행기를 타려던 그는| *위조 여권*으로 붙잡힙니다.",
              {"kind": "items", "trans": "zoom", "items": [
                  I("photo", 0, img="airport", x=700, y=410, w=1240, h=697, rot=-0.015, caption="포드고리차 공항 (2017)", enter="none"),
                  I("icon", "pass", name="luna_passport", x=1620, y=360, s=1.35, enter="slam", o={"label": "COSTA RICA"}),
                  I("stamp", "pass", dt=0.4, s="위조", x=1720, y=560, r=100, rot=-0.2),
                  I("text", "dxb", s="두바이행 ✕", x=1620, y=720, size=64, font="hand", color=RED),
              ]}, hook=True, hook_cue="pass", cue={"dxb": "두바이행", "pass": "위조"}, shake=[("pass", 0.5)], amb=("crowd", 0.12), react="shock"),
        pbeat(5, f"몬테네그로에서 징역 4개월을 받았고,| 미국과 한국이 서로 데려가겠다고 다투는 사이| *{JAIL}일*을 갇혀 지냅니다.",
              {"kind": "items", "trans": "drop", "items": [
                  I("map", 0, proj=WORLD, hi=[{"iso": "MNE", "color": "#e9b44c", "t": 0.1}, {"iso": "USA", "color": "#f3d9a4", "t": "fight"},
                                              {"iso": "KOR", "color": "#f3d9a4", "t": "fight"}],
                    pins=[{"lon": 19.26, "lat": 42.44, "t": 0.2, "label": "몬테네그로"}, {"lon": -74.0, "lat": 40.7, "t": "fight", "label": "뉴욕"},
                          {"lon": 126.98, "lat": 37.57, "t": "fight", "label": "서울"}],
                    routes=[{"pts": [[-74.0, 40.7], [-30, 50], [19.26, 42.44]], "t": "fight", "dur": 1.2, "color": RED},
                            {"pts": [[126.98, 37.57], [75, 45], [19.26, 42.44]], "t": "fight", "dur": 1.2, "color": INK}]),
                  I("icon", "days", name="luna_bars", x=1640, y=470, s=0.7, enter="pop"),
                  I("num", "days", v=JAIL, v0=0, roll=0.9, suf="일", x=1640, y=720, size=110, color=RED, enter="slam", stroke="#fbf8f1"),
                  I("sticker", "tug", s="서로 데려가겠다!", x=1000, y=160, size=60),
              ]}, hook=True, hook_cue="days", cue={"fight": "미국과", "tug": "다투는", "days": f"{JAIL}일을"}, amb=("wind", 0.12), react="think"),
        pbeat(5, "결국 2024년 마지막 날 미국으로 넘겨져,| 2025년 12월 *징역 15년*을 선고받습니다.| 검찰이 구형한 12년보다 무거웠죠.",
              {"kind": "items", "trans": "flash", "items": [
                  I("photo", 0, img="court", x=720, y=400, w=1300, h=586, rot=-0.015, caption="맨해튼 연방법원 (2019)", enter="none"),
                  I("icon", "y15", name="luna_gavel", x=1600, y=200, s=0.9, enter="slam", o={"hit": 1}),
                  I("text", "y15", dt=0.2, s="징역", x=1600, y=420, size=70, color=INK, enter="slam"),
                  I("num", "y15", dt=0.3, v=15, v0=0, roll=0.6, suf="년", x=1600, y=590, size=150, color=RED, enter="slam"),
                  I("text", "ask", s="검찰 구형 12년", x=1600, y=720, size=56, font="hand", color=INK),
              ]}, hook=True, hook_cue="y15", cue={"y15": "징역", "ask": "검찰이"}, shake=[("y15", 0.6)], amb=("room", 0.14), react="shock"),
        pbeat(5, "미국 증권거래위원회와는| 회사와 함께 *약 45억 달러* 규모의 합의를 했고,| 테라폼랩스는 파산해 청산됐습니다.",
              {"kind": "items", "trans": "slide", "items": [
                  I("photo", 0, img="sec", x=600, y=440, w=920, h=728, rot=-0.02, caption="미국 증권거래위원회(SEC) 건물 (1937)", enter="none"),
                  I("text", "deal", s="약 45억 달러", x=1450, y=280, size=110, color=RED, enter="slam"),
                  I("text", "deal", dt=0.3, s="SEC 합의 (2024년 6월)", x=1460, y=400, size=52, font="hand", color=GRAY),
                  I("stamp", "bk", s="파산·청산", x=1460, y=640, r=140, rot=-0.18),
              ]}, cue={"deal": "약", "bk": "파산해"}, amb=("office", 0.12), react="think"),
        pbeat(5, "함께 창업한 신현성은 한국에서 기소돼| 2026년 2월 기준 *아직 1심 재판 중*이고,| 혐의를 부인하고 있습니다.",
              {"kind": "items", "trans": "page", "items": [
                  I("photo", 0, img="seoul", x=960, y=380, w=1420, h=693, rot=-0.01, caption="서울 한강 (2010)", enter="none"),
                  card("trial", 1420, 680, 760, 220, [("신현성 · 한국에서 기소", 44, "hand", GRAY), ("2026년 2월 기준 1심 재판 중", 52, "serif", INK),
                                                     ("혐의 부인", 52, "serif", RED)], rot=0.02),
              ]}, cue={"trial": "2026년"}, amb=("street", 0.12), react="think"),
        pbeat(5, "권도형은 형기 절반을 채우면| 한국으로 옮겨 달라고 신청할 수 있고,| 미국 검찰은 *반대하지 않기로* 했습니다.",
              {"kind": "items", "trans": "zoom", "items": [
                  I("map", 0, proj=WORLD, hi=[{"iso": "USA", "color": "#f3d9a4", "t": 0.1}, {"iso": "KOR", "color": "#e9b44c", "t": "kr"}],
                    pins=[{"lon": -74.0, "lat": 40.7, "t": 0.2, "label": "뉴욕"}, {"lon": 126.98, "lat": 37.57, "t": "kr", "label": "서울?"}],
                    routes=[{"pts": [[-74.0, 40.7], [-40, 62], [60, 62], [126.98, 37.57]], "t": "kr", "dur": 2.0, "color": RED}]),
                  card("half", 1450, 680, 640, 190, [("형기 절반 뒤", 48, "hand", GRAY), ("이송 신청 가능", 66, "serif", INK)], rot=0.02),
                  I("stamp", "ok", s="검찰 반대 안 함", x=520, y=700, r=120, rot=-0.15),
              ]}, hook=True, hook_cue="ok", cue={"half": "절반을", "kr": "한국으로", "ok": "반대하지"}, amb=("wind", 0.1), react="think"),

        # ================================================================ 정리 + 댓글
        pbeat(5, f"연 {RATE}% 이자.| 그 숫자 뒤에는| *루나 값*과, *숨은 손*과,| *마지막까지 남은 사람들*이 있었습니다.",
              {"kind": "items", "trans": "tear", "bg": "desk", "items": [
                  kin(f"연 *{RATE}%*의 뒤에는", 0.1, x=960, y=110, size=92, maxW=1200),
                  I("icon", "luna", name="luna_coin", x=420, y=400, s=1.3, enter="pop"),
                  I("text", "luna", dt=0.2, s="① 루나 값", x=420, y=660, size=60, font="hand", color=CHALK),
                  I("icon", "hand", name="luna_ust", x=960, y=400, s=1.3, enter="pop"),
                  I("text", "hand", dt=0.2, s="② 숨은 손", x=960, y=660, size=60, font="hand", color=CHALK),
                  I("people", "ppl", x=1500, y=400, n=3, cols=3, gap=130, ps=0.7, k=3, hl="ppl"),
                  I("text", "ppl", dt=0.2, s="③ 남은 사람들", x=1500, y=660, size=60, font="hand", color=CHALK),
              ]}, chap="정리", cue={"luna": "루나", "hand": "숨은", "ppl": "마지막까지"}, react="point", amb=("room", 0.08)),
        pbeat(5, f"그때 여러분이라면 어땠을까요?| A, 그래도 {RATE}%면 넣었다.| B, 너무 좋으면 의심부터.| 댓글로 골라 주세요!",
              {"kind": "items", "trans": "drop", "bg": "cork", "items": [
                  card(0.1, 560, 430, 700, 540, [("A", 150, "serif", RED), ("그래도", 60, "hand", INK), (f"{RATE}%면 넣었다", 64, "serif", INK)], rot=-0.03, seed=31),
                  card(0.35, 1360, 430, 700, 540, [("B", 150, "serif", "#2f6db5"), ("너무 좋으면", 60, "hand", INK), ("의심부터", 72, "serif", INK)], rot=0.03, seed=33),
                  I("circle", "a", x=560, y=330, rx=120, ry=110, width=9),
                  I("circle", "b", x=1360, y=330, rx=120, ry=110, width=9),
                  I("icon", "a", dt=0.3, name="luna_phone", x=560, y=110, s=0.32, enter="pop", o={"label": f"{RATE}%", "size": 70}, small=True),
                  I("icon", "b", dt=0.3, name="warn", x=1360, y=110, s=0.7, enter="pop", small=True),
                  I("text", "c", s="댓글로 A, B 골라 주세요!", x=960, y=800, size=60, color=RED, enter="slam"),
              ]}, mus="outro", cue={"a": "A,", "b": "B,", "c": "댓글로"}, react="point"),
    ]
    yt_title = f"연 {RATE}% 이자의 정체"
    desc = (
        f"연 {RATE}% 이자를 준다던 한국산 코인 테라와 루나. 2022년 5월, 단 7일 만에 무너졌고 미국 검찰은 투자자 손실을 400억 달러(약 51조 원) 이상으로 봅니다.\n"
        f"그 이자는 어디서 나왔을까요? 이자의 정체, 1달러를 지킨 진짜 손, 그리고 폭락 중에 오히려 늘어난 28만 명 — 숨은 반전 3가지를 1930년대 기록 영상·옛 사진과 함께 정리했습니다.\n\n"
        f"A는 그래도 {RATE}%면 넣었다, B는 너무 좋으면 의심부터. A vs B? 댓글로 골라 주세요.\n\n"
        "자료 (확인한 숫자, 기준일 2026년 10월 19일)\n"
        "- 투자자 손실 400억 달러 이상, UST 1개 = 1달러어치 LUNA 교환 약속, 2021년 5월 92센트 아래로 떨어진 UST의 회복은 '알고리즘'이 아니라 "
        "한 고빈도 거래 회사의 비밀 대량 매수, 차이(Chai) 결제가 테라 블록체인으로 처리된다는 주장은 사실이 아님(실제 기존 결제망), "
        "1년 새 UST 시가총액 약 9배, 징역 15년 (미국 법무부 뉴욕남부지검 보도자료, 2025년 8월 12일·12월 11일)\n"
        "- 법정 진술 \"I made false and misleading statements about why it regained its peg ... What I did was wrong.\"(2025년 8월 유죄 인정), "
        "판사 \"a fraud on an epic, generational scale\", 검찰 구형 12년, 형기 절반 뒤 해외 이송 신청 시 검찰은 반대하지 않기로 (로이터, 2025년 12월 11일)\n"
        f"- 앵커 예금 이자 {RATE}% 고정(다른 주요 스테이블코인보다 훨씬 높음), 대출 이자가 예금 이자보다 낮았음, 2022년 4월 하루 보조금 600만 달러, "
        f"이자 금고는 LUNA를 UST로 바꿔 채움, 붕괴 직전 UST {UST_ALL}억 개 중 앵커 약 {ANCHOR}억 개, 5월 7일 큰 주소 2개가 3억 7,500만 UST 인출, "
        f"방어에 약 25억 달러(비트코인 {BTC:,}개 등, JS Held 감사보고서), 1,000만 UST 넘는 주소는 5월 12일까지 거의 100% 인출, "
        f"1,000 UST 미만 주소는 5월 10일까지 예치를 늘리고 11일에도 {SMALL_LEFT}% 남음, 평균 손실 {BIG_LOSS}%(1,000만 UST 초과) vs {SMALL_LOSS}%(1,000 UST 미만) "
        "(Liu·Makarov·Schoar, \"Anatomy of a Run: The Terra Luna Crash\", NBER Working Paper 31160, 2023)\n"
        f"- 루나 2021년 1월 1일 0.65달러 → 2022년 4월 5일 장중 119.18달러(약 {TIMES}배), 루나+UST 시가총액 최고 {round(CAP_PEAK / 1e8)}억 달러(2022년 4월 4일), "
        f"5월 6일 → 13일 루나 77.46달러 → 0.000102달러, 발행량 약 3억 4천만 개 → 약 6조 5천억 개(약 1만 9천 배), 합계 시가총액 {round(CAP06 / 1e8)}억 → {round(CAP13 / 1e8)}억 달러, "
        "2021년 5월 23일 UST 장중 0.9186달러 (코인마켓캡 일봉)\n"
        f"- UST 2022년 5월 9일 23시(UTC) {UST_LOW:.3f}달러 (바이낸스 공개 시세 data.binance.vision, USTBUSD 1시간 봉)\n"
        "- 권도형 트윗 \"Deploying more capital - steady lads\" 2022년 5월 9일 18:36 UTC (Decrypt) · \"I am not 'on the run' or anything similar\" 2022년 9월 18일 (Forkast)\n"
        "- 국내 5대 거래소 루나 보유자 5월 6일 약 10만 명 → 5월 18일 약 28만 명, 과반이 가격 급락 시기에 보유, '죽음의 소용돌이' "
        "(금융정보분석원, 2022년 5월 24일 국회 간담회 · 이코노미스트 보도) · 국내 거래소 5월 13일 거래 종료 공지 (이코노미스트·CBS노컷뉴스)\n"
        f"- 체포영장 2022년 9월 14일, 인터폴 적색수배 9월 26일 (Forkast) · 2023년 3월 23일 몬테네그로 포드고리차 공항에서 위조 코스타리카 여권으로 두바이행 직전 체포 (City A.M.·Fortune) · "
        f"위조 여권 징역 4개월 (2023년 6월 19일, Fortune) · 2024년 12월 31일 미국 송환, 구금 {JAIL}일 (미국 법무부 2025년 1월 2일)\n"
        "- SEC 합의 'Terraform and Kwon to Pay $4.5 Billion Following Fraud Verdict' (2024년 6월 13일) · 테라폼랩스 파산·청산 (SEC)\n"
        "- 신현성: 2023년 4월 25일 한국에서 기소, 2026년 2월 보도 기준 1심 재판 중, 혐의 부인 (머니투데이·일요신문)\n"
        "- 1930년 12월 11일 뉴욕 4번째로 큰 은행 Bank of United States 영업 중단 (Federal Reserve History, Banking Panics of 1930-31)\n"
        f"- 원화 환산: 1달러 = 1,283.51원(2022년 5월 13일)·1,214.72원(2022년 4월 4일)·1,276.29원(2022년 5월 9일) (FRED DEXKOUS)\n"
        "- 옛 사진: 미국 의회도서관(이용 제한 없음: New York World-Telegram & Sun 1930년대, National Photo Co. 1914, Puck 1901·1909, Harris & Ewing 1937, "
        "Carol M. Highsmith 2019), 위키미디어 공용(1929 AP 사진 PD-US, 포드고리차 공항 2017 CC0, 서울 한강 CC0)\n"
        "- 옛 영상: 유니버설 뉴스릴 'Money Stream Flows Steadily as Treasury Rushes New Currency'(1933), 〈The Plow That Broke the Plains〉(1936, 미국 정부), "
        "〈Banks and Credits〉(1948) — archive.org, 퍼블릭 도메인\n"
        "- 트윗 화면은 원문을 다시 그린 재구성. 지도: Natural Earth (퍼블릭 도메인). 음악·효과음은 코드로 직접 만듦\n\n"
        "#테라 #루나 #권도형 #코인 #경제사 #경제상식"
    )
    return {"key": "luna", "file": "KR_long_03_luna", "yt_title": yt_title, "desc": desc, "title": ["", ""],
            "images": IMAGES, "geo": "assets/geo/world.json", "footage": FOOT, "beats": beats,
            "size": [1920, 1080], "page": 30, "hook_gap": 25, "crf": 20, "workers": 3, "style": "riso", "mood": "calm",
            "voice": "tc_68257f68bc6e3c161ab5078d", "tempo": 1.15, "edge_voice": "ko-KR-HyunsuMultilingualNeural", "edge_rate": "+15%"}


EPISODE = {"luna": luna}
