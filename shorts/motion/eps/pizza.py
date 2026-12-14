"""종이 콜라주 3편: 비트코인 피자 (리소 인쇄 그림체).

숫자·사실 근거 (2026-10-19 확인, 설명란에도 적음):
  bitcointalk 글 msg1141 (2010-05-18 00:35 UTC) "I'll pay 10,000 bitcoins for a couple of pizzas.. like maybe 2 large ones so I have
    some left over for the next day." · 같은 날 댓글 "bitcoinmarket.com 에서 지금 41달러" · 피자 두 판 "about 25 dollars total, maybe 30
    if you give the guy a nice tip" (라슬로)
  거래: 블록 57,043, 2010-05-22 18:16 UTC, 정확히 10,000 BTC + 수수료 0.99 BTC (mempool.space) · 19:17 UTC 인증 글 "I just want to report
    that I successfully traded 10,000 bitcoins for pizza... Thanks jercos!" · 파파존스 피자 두 판
  판 사람 jercos (제러미 스터디번트, 2015 인터뷰): 캘리포니아 산타크루즈 근처, 다른 주 카드로 온라인 주문, 비트코인 거래는 IRC 에서,
    본인은 도미노피자로 기억 · 코인은 "약 400달러쯤 됐을 때" 다 써서 경제로 돌아감 (미국 여행 — 텔레그래프 2018 인터뷰·본인 2026 영상)
  라슬로: 2010-05-10 (피자 12일 전) 그래픽카드(OpenCL)로 비트코인을 캐는 맥용 프로그램 공개 · 2010-08-04 "이제 하루 수천 개씩은
    못 만든다" · 피자를 비롯해 여러 물건에 약 10만 BTC 를 씀 (본인 추산, CBS 60분 2019) · "후회하지 않는다", "내가 한 일이 도움이
    됐다고 생각하고 싶다" (코인텔레그래프 2018) · 2018년 2월 라이트닝으로 피자 두 판 0.00649 BTC (약 67달러, 포천)
  시세: 업비트 2026-10-19 12:19 1 BTC = 111,177,000원 · 코인게코 2026-10-19 $82,556 · 업비트 최고 179,869,000원 (2025-10-09) ·
    코인마켓캡 최고 종가 $124,752.53 (2025-10-06) · 그래프 = Blockchain.com 일 평균 시세 (달마다 1일 값)."""

from __future__ import annotations

from ..paper import pbeat
from ._kit import TEMPO, VOICE, I, points, series, year

INK, RED, GRAY, CHALK, PINK = "#23365e", "#e0383c", "#7b7466", "#f1eee4", "#c64b5f"


def _won(v: float) -> str:
    """원 → '1조 1,118억 원' · '5,559억 원' (억 단위 반올림)."""
    eok = round(v / 1e8)
    jo, rest = divmod(eok, 10_000)
    return (f"{jo}조 {rest:,}억 원" if rest else f"{jo}조 원") if jo else f"{rest:,}억 원"


def _usd(v: float) -> str:
    """달러 → '6만 6천 달러' · '123만 달러' · '3억 7,500만 달러' · '12억 4,800만 달러' (1억 넘으면 100만 단위 반올림)."""
    if v >= 1e8:
        v = round(v / 1e6) * 1e6
        eok, man = divmod(round(v / 1e4), 10_000)
        return f"{eok}억 {man:,}만 달러" if man else f"{eok}억 달러"
    if v >= 1e6:
        return f"{round(v / 1e4):,}만 달러"
    man, cheon = divmod(round(v / 1e3), 10)
    return f"{man}만 {cheon}천 달러" if cheon else f"{man}만 달러"


def pizza() -> dict:
    btc, fee = 10_000, 0.99
    krw_now, usd_now = 111_177_000, 82_556                         # 업비트 · 코인게코 (2026-10-19)
    krw_ath, usd_ath_close = 179_869_000, 124_752.53               # 업비트 최고 (2025-10-09) · 코인마켓캡 최고 종가 (2025-10-06)
    usd_2010 = 41                                                  # 2010-05-18 댓글: 지금 팔면 41달러
    total_btc = 100_000                                            # 라슬로 본인 추산 (피자 포함 여러 물건)
    now = btc * krw_now                                            # 1조 1,118억
    pie = now / 2                                                  # 한 판 5,559억
    fee_won = fee * krw_now                                        # 1억 1천만
    times = round(btc * usd_now / usd_2010)                        # 약 2천만 배
    total_now = total_btc * krw_now                                # 11조 1,177억
    y11, y13, y21 = btc * 6.61, btc * 122.70, btc * 37_536.63     # 2011·2013 (Blockchain.com) · 2021 (코인마켓캡) 5월 22일
    peak = btc * usd_ath_close
    assert _won(now) == "1조 1,118억 원" and _won(pie) == "5,559억 원" and 1.1e8 < fee_won < 1.11e8
    assert 20_000_000 < times < 20_200_000 and _won(total_now) == "11조 1,177억 원" and btc * krw_ath > 1.79e12
    assert (_usd(y11), _usd(y13), _usd(y21), _usd(peak)) == ("6만 6천 달러", "123만 달러", "3억 7,500만 달러", "12억 4,800만 달러")
    assert _usd(btc * usd_now) == "8억 2,600만 달러"

    # 1만 BTC 의 달러 가치 그래프 (로그): 2010-05-22 41달러 → Blockchain.com 달마다 → 오늘(코인게코)
    rows = [("2010-05-22", usd_2010 / btc)] + series("pizza_btc_usd") + [("2026-10-19", float(usd_now))]
    data = [[x, round(v * btc, 2)] for x, v in points(rows)]
    assert data[0][1] == 41 and data[-1][1] == 825_560_000 and max(v for _, v in data) > 1.2e9
    box = [190, 590, 940, 1210]
    xr, yr = [2010, 2027.2], [10, 2e10]

    def at(x: float, v: float) -> tuple[float, float]:             # 그래프 좌표 → 패널 좌표 (paper_kinds.js chart 와 같은 식)
        import math
        f = (math.log10(v) - 1) / (math.log10(yr[1]) - 1)
        return (round(box[0] + (x - xr[0]) / (xr[1] - xr[0]) * (box[2] - box[0]), 1), round(box[3] - f * (box[3] - box[1]), 1))

    today = at(year("2026-10-19"), btc * usd_now)
    pk = [x for x, v in data if v == max(v for _, v in data)][0]

    beats = [
        # ---- 훅 (0~13초): 피자 두 판 = 1조 1,118억 → 한 판 5,559억 → "다들 반만 안다, 반전 두 개"
        pbeat(5.6, f"2010년, 피자 두 판에 낸 1만 비트코인.| 오늘 값으로 *{_won(now)}*입니다.",
              {"kind": "items", "items": [
                  I("text", 0, s="2010년, 피자 두 판", x=540, y=528, size=62, font="hand", color=INK, enter="big"),
                  I("icon", 0, name="pizza", x=330, y=730, s=1.3, rot=-0.12, enter="big"),
                  I("icon", 0, name="pizza", x=610, y=745, s=1.3, rot=0.2, enter="big"),
                  I("tag", "btc", x=860, y=560, label="1만 BTC", w=230, size=46),
                  I("icon", "btc", dt=0.15, name="bitcoin", x=860, y=800, s=0.85, enter="pop"),
                  I("icon", "btc", dt=0.3, name="bitcoin", x=800, y=880, s=0.7, enter="pop"),
                  I("text", 0, s=_won(now), x=540, y=1080, size=150, color=RED, maxW=980, enter="big", **{"from": 1.3}),
                  I("underline", "won", dt=0.15, x=540, y=1108, w=860, width=9, color=RED),
                  I("text", "today", s="(업비트 2026년 10월 19일 시세)", x=540, y=1190, size=38, font="hand", color=GRAY),
              ]}, hook=True, mus="hook", cue={"btc": "1만", "today": "오늘", "won": "1조"},
              shake=[(0.3, 1.0), ("won", 0.6)], quip=("won", "헐…", 0.9),
              sfx=[{"cue": "won", "type": "kaching", "gain": 0.35}]),
        pbeat(5.4, f"한 판에 *{_won(pie)}*.| 송금 수수료로 낸 0.99개만 해도| 1억 원이 넘죠.",
              {"kind": "items", "items": [
                  I("icon", 0, name="pizza", x=540, y=665, s=1.7, rot=0.1, enter="pop"),
                  I("text", 0.15, s="한 판에", x=540, y=905, size=56, font="hand", color=INK),
                  I("text", "one", s=_won(pie), x=540, y=1025, size=128, color=RED, enter="slam"),
                  I("icon", "fee", name="bitcoin", x=330, y=1180, s=0.5, enter="pop"),
                  I("text", "fee", dt=0.2, s="0.99 BTC", x=330, y=1268, size=40, font="hand", color=INK),
                  I("arrow", "eok", x=400, y=1180, to=[520, 1180], color=RED),
                  I("card", "eok", s="수수료만 1억 1천만 원", x=745, y=1185, w=400, h=120, size=44, rot=0.03),
              ]}, hook=True, hook_cue="one", cue={"one": "한", "fee": "송금", "eok": "1억"}),
        pbeat(5.0, "그런데 이 유명한 이야기,| 다들 *반만* 알고 있습니다.| 반전이 두 개 있거든요.",
              {"kind": "pizza_scene", "trans": "zoom", "props": [
                  {"type": "half", "t": 0, "x": 540, "y": 790, "ps": 2.3, "cut": "half", "enter": "none"}],
               "items": [
                  I("sticker", "half", dt=0.55, s="반쪽?!", x=800, y=640, size=84),
                  I("card", "two", s="반전 1", x=330, y=1180, w=300, h=150, rot=-0.06, size=60, font="serif", enter="drop"),
                  I("card", "two", dt=0.3, s="반전 2", x=720, y=1185, w=300, h=150, rot=0.05, size=60, font="serif", enter="drop"),
              ]}, hook=True, hook_cue="half", mus="setup", cue={"half": "반만", "two": "반전이"},
              sfx=[{"cue": "half", "type": "whoosh", "dur": 0.45, "gain": 0.35}]),
        # ---- 2010년 (옛 필름): 게시판 글 → 41달러 vs 25달러 → 거래 → 인증 글
        pbeat(8.4, "2010년 5월 18일, 한 프로그래머가| 비트코인 게시판에 글을 올립니다.|"
                   " *피자 두 판에 1만 비트코인을 내겠다*.| 남으면 다음 날 먹겠다면서요.",
              {"kind": "pizza_scene", "trans": "page", "props": [
                  {"type": "win", "t": "post", "dt": -0.25, "x": 540, "y": 950, "w": 920, "h": 560, "enter": "pop",
                   "title": "비트코인 게시판", "author": "라슬로", "date": "2010년 5월 18일",
                   "lines": [{"s": "I'll pay 10,000 bitcoins for", "t": "offer", "y": 250, "size": 50},
                             {"s": "a couple of pizzas..", "y": 316, "size": 50},
                             {"s": "like maybe 2 large ones so I have", "t": "left", "y": 400, "size": 38, "color": GRAY},
                             {"s": "some left over for the next day.", "y": 452, "size": 38, "color": GRAY}]}],
               "items": [
                  I("note", "date", s="2010. 5. 18", x=290, y=560, w=330, h=150, rot=-0.07, size=56, enter="place", hand="left"),
                  I("circle", "offer", dt=1.0, x=470, y=884, rx=215, ry=52, seed=3),
                  I("card", "offer", dt=1.6, s="피자 두 판에 1만 비트코인!", x=600, y=1300, w=560, h=110, size=46, rot=-0.02),
                  I("sticker", "left", dt=0.4, s="내일 먹을 것까지", x=760, y=575, size=58, rot=0.05),
              ]}, cue={"date": "2010년", "post": "게시판에", "offer": "피자", "left": "남으면"},
              sfx=[{"cue": "post", "at": -0.25, "type": "pop", "gain": 0.35}, {"cue": "offer", "type": "type", "dur": 1.9, "gain": 0.3},
                   {"cue": "left", "type": "type", "dur": 2.3, "gain": 0.22}]),
        pbeat(6.0, f"당시 1만 비트코인의 값은 *{usd_2010}달러*.| 피자 두 판 값은 25달러,| 팁을 얹으면 30달러쯤이었죠.",
              {"kind": "items", "items": [
                  I("icon", 0, name="scale", x=540, y=920, s=1.6, o={"tilt": -0.07}, enter="pop"),
                  I("icon", "v41", name="bitcoin", x=300, y=860, s=0.62, enter="drop"),
                  I("card", "v41", dt=0.1, s=f"1만 BTC = {usd_2010}달러", x=290, y=600, w=400, h=120, size=46, rot=-0.04),
                  I("icon", "p25", name="pizza", x=770, y=850, s=0.5, enter="drop"),
                  I("icon", "p25", dt=0.15, name="pizza", x=810, y=815, s=0.5, rot=0.4, enter="drop"),
                  I("card", "p25", dt=0.1, s="피자 2판 = 25달러", x=790, y=600, w=400, h=120, size=46, rot=0.04),
                  I("text", "tip", s="+ 팁 = 약 30달러", x=770, y=1110, size=46, font="hand", color=RED),
                  I("text", "v41", dt=0.6, s="게시판 댓글 시세", x=290, y=1110, size=36, font="hand", color=GRAY),
              ]}, hook=True, hook_cue="v41", cue={"v41": f"{usd_2010}달러.", "p25": "25달러,", "tip": "팁을"},
              quip=("tip", "거의 같네?", 0.5)),
        pbeat(5.6, "나흘 뒤인 5월 22일,| 드디어 *1만 비트코인*이 넘어가고| 피자 두 판이 도착합니다.",
              {"kind": "pizza_scene", "trans": "drop", "props": [
                  {"type": "box", "t": "arrive", "x": 390, "y": 1115, "s": 0.82, "rot": -0.1, "enter": "drop"},
                  {"type": "box", "t": "arrive", "dt": 0.18, "x": 660, "y": 1135, "s": 0.82, "rot": 0.08, "enter": "drop"}],
               "items": [
                  I("card", 0.1, s="블록 57,043 · 2010년 5월 22일", x=540, y=540, w=760, h=110, size=44, font="sans", rot=-0.01),
                  I("icon", 0.25, name="person", x=190, y=790, s=0.85), I("card", 0.25, s="라슬로", x=190, y=920, w=210, h=80, size=40),
                  I("icon", 0.45, name="person", x=890, y=790, s=0.85, o={"fill": "rgba(224,56,60,0.25)"}),
                  I("card", 0.45, s="?", x=890, y=920, w=120, h=80, size=48),
                  I("arrow", "coins", x=300, y=760, to=[780, 760], color=RED, bend=-0.12),
                  I("icon", "coins", dt=0.15, name="bitcoin", x=420, y=720, s=0.5, enter="pop"),
                  I("icon", "coins", dt=0.3, name="bitcoin", x=540, y=705, s=0.5, enter="pop"),
                  I("icon", "coins", dt=0.45, name="bitcoin", x=660, y=715, s=0.5, enter="pop"),
                  I("stamp", "arrive", dt=0.7, s="거래 완료", x=850, y=1130, r=92, rot=-0.18),
              ]}, hook=True, hook_cue="coins", cue={"d22": "5월", "coins": "1만", "arrive": "피자"}, shake=[("arrive", 0.5)],
              sfx=[{"cue": "arrive", "at": 0.22, "type": "slap", "gain": 0.5}, {"cue": "arrive", "at": 0.4, "type": "slap", "gain": 0.45}]),
        pbeat(5.0, "그리고 인증 글까지 올렸죠.| *1만 비트코인을 피자와 바꾸는 데 성공했다*고요.",
              {"kind": "pizza_scene", "trans": "page", "props": [
                  {"type": "win", "t": 0.05, "x": 540, "y": 880, "w": 940, "h": 560, "enter": "pop",
                   "title": "비트코인 게시판", "author": "라슬로", "date": "2010년 5월 22일",
                   "lines": [{"s": "I just want to report that I successfully", "t": "cert", "y": 250, "size": 38, "cps": 34},
                             {"s": "traded 10,000 bitcoins for pizza.", "y": 306, "size": 38, "cps": 34},
                             {"s": "Thanks jercos!", "t": "ok", "dt": 0.2, "y": 410, "size": 56, "color": RED, "cps": 20}]}],
               "items": [
                  I("circle", "ok", dt=1.0, x=250, y=1000, rx=210, ry=58, seed=6),
                  I("text", "ok", dt=1.2, s="← 저코스, 고마워!", x=690, y=1012, size=46, font="hand", color=INK),
                  I("sticker", "ok", dt=0.3, s="인증 완료!", x=700, y=1290, size=72, rot=-0.05),
              ]}, cue={"cert": "인증", "ok": "1만"},
              sfx=[{"at": 0.05, "type": "pop", "gain": 0.3}, {"cue": "cert", "type": "type", "dur": 2.2, "gain": 0.28},
                   {"cue": "ok", "at": 0.2, "type": "type", "dur": 0.7, "gain": 0.3}]),
        # ---- 값: 6만 6천 → 123만 → 3억 7,537만 → 12억 4,753만 달러 (로그 그래프) → 오늘도 2천만 배
        pbeat(14.0, f"그 1만 비트코인은 1년 뒤 *{_usd(y11)}*,| 3년 뒤엔 *{_usd(y13)}*,|"
                    f" 2021년엔 *{_usd(y21)}*.| 작년 10월 꼭대기에선 *12억 달러*를 넘었습니다.",
              {"kind": "items", "group": "chart", "trans": "burn", "burnAt": [0.15, 0.95], "items": [
                  I("chart", 0.2, t2="top", dt2=1.3, box=box, data=data, xr=xr, yr=yr, log=True,
                    xt=[[2010, "2010"], [2013, "2013"], [2017, "2017"], [2021, "2021"], [2025, "2025"]],
                    yt=[[100, "100달러"], [1e4, "1만"], [1e6, "100만"], [1e8, "1억"], [1e10, "100억"]],
                    ref={"y": usd_2010, "label": f"피자 두 판 = {usd_2010}달러", "t": 0.2, "lx": 560}, tip={"fmt": "kr", "suf": " 달러", "size": 44, "keep": True, "dy": 72},
                    label="1만 비트코인의 값 (달러 · 로그 눈금)",
                    marks=[{"x": year("2011-05-22"), "label": _usd(y11), "t": "v1", "dy": 72, "dx": 70},
                           {"x": year("2013-05-22"), "label": _usd(y13), "t": "v3", "dy": 62, "dx": 90},
                           {"x": year("2021-05-22"), "label": _usd(y21), "t": "v21", "dy": 90, "dx": -40},
                           {"x": pk, "label": f"꼭대기\n{_usd(peak)}", "t": "top", "dy": -96, "dx": -150}]),
              ]}, hook=True, hook_cue="v1", mus="build1",
              cue={"v1": "6만", "v3": "123만", "v21": "3억", "top": "꼭대기에선"},
              cam=[("v1", 470, 930, 1.12), ("top", 640, 880, 1.06)]),
        pbeat(5.6, f"지금 값으로도 {usd_2010}달러의 *2천만 배*.| 아마 역사상 가장 비싼 피자 두 판일 겁니다.",
              {"kind": "items", "group": "chart", "items": [
                  I("dust", 0.1, x=today[0], y=today[1], power=0.4),
                  I("text", "x2k", s="× 2,000만", x=560, y=960, size=150, color=RED, stroke="#fffdf6", enter="slam"),
                  I("icon", "most", name="pizza", x=640, y=1120, s=0.7, enter="drop"),
                  I("icon", "most", dt=0.18, name="pizza", x=830, y=1130, s=0.7, rot=0.3, enter="drop"),
              ]}, mus="stop", mus_cue="most", cue={"x2k": "2천만", "most": "아마"}, shake=[("x2k", 0.7)],
              quip=("x2k", "피자가?!", 0.5)),
        # ---- 반전 1: 파파존스는 비트코인을 받지 않았다 (10대 저코스가 카드로 주문, 코인은 채팅방에서)
        pbeat(4.4, "첫 번째 반전.| 파파존스는 *비트코인을 한 푼도 받지 않았습니다*.",
              {"kind": "pizza_scene", "dark": True, "trans": "tear", "props": [
                  {"type": "box", "t": "never", "dt": 0.15, "x": 360, "y": 1150, "s": 0.78, "rot": -0.06, "enter": "drop"}],
               "items": [
                  I("text", 0.15, s="반전 1", x=540, y=560, size=84, font="hand", color=CHALK),
                  I("text", "rev", s="파파존스는", x=540, y=712, size=86, color=CHALK, enter="wipe", w=900, h=110,
                    sfx={"type": "chalk", "gain": 0.4, "dur": 0.5}),
                  I("text", "never", s="비트코인을 받지 않았다", x=540, y=862, size=90, color="#ffffff", enter="wipe", w=1000, h=120,
                    sfx={"type": "chalk", "gain": 0.4, "dur": 0.7}),
                  I("circle", "never", dt=0.45, x=770, y=832, rx=250, ry=72, color="#ff6b6b", width=9, seed=4),
                  I("stamp", "never", dt=0.55, s="0 BTC", x=720, y=1150, r=96, rot=-0.15, color="#ff6b6b"),
              ]}, hook=True, mus="drop", cue={"rev": "파파존스는", "never": "한"}, shake=[("never", 0.6)],
              quip=("never", "엥?!", 0.5),
              sfx=[{"cue": "never", "at": 0.35, "type": "slap", "gain": 0.45}]),
        pbeat(4.6, "피자를 주문해 준 사람은| 캘리포니아에 사는 10대 청년, *저코스*였어요.",
              {"kind": "items", "trans": "slide", "items": [
                  I("map", 0, proj={"lon0": -98.5, "lat0": 37.5, "kx": 13.2}, sea="rgba(110,140,170,0.16)",
                    hi=[{"iso": "USA", "t": 0, "color": "#e9c46a"}],
                    pins=[{"lon": -82.0, "lat": 29.6, "t": 0.3, "label": "라슬로 · 플로리다", "dy": -52},
                          {"lon": -122.03, "lat": 36.97, "t": "ca", "label": "캘리포니아", "dy": -52}],
                    routes=[{"pts": [[-121.5, 36.8], [-112, 38.5], [-100, 37.8], [-90, 34.5], [-82.4, 29.9]], "t": "jer",
                             "dur": 0.8, "color": RED, "icon": "pizza", "is": 0.24}]),
                  I("sticker", "jer", s="저코스 (jercos)", x=470, y=1235, size=70, rot=-0.04),
                  I("card", "teen", s="10대", x=300, y=600, w=170, h=100, size=54, rot=-0.06),
              ]}, cue={"ca": "캘리포니아에", "teen": "10대", "jer": "저코스"}),
        pbeat(6.6, "그는 온라인으로 피자를 주문하고| *자기 카드로 결제*했어요.| 비트코인은 채팅방에서 따로 받았고요.",
              {"kind": "pizza_scene", "trans": "slide", "props": [
                  {"type": "ccard", "t": "card", "x": 330, "y": 540, "s": 0.55, "rot": -0.1, "enter": "pop", "label": "카드"},
                  {"type": "box", "t": "card", "dt": 0.9, "x": 730, "y": 545, "s": 0.5, "rot": 0.08, "enter": "pop"}],
               "items": [
                  I("icon", 0.1, name="person", x=160, y=690, s=0.7), I("text", 0.1, s="저코스", x=160, y=800, size=42, font="hand"),
                  I("icon", "order", name="house", x=540, y=690, s=0.85), I("text", "order", s="피자 가게", x=540, y=800, size=42, font="hand"),
                  I("icon", 0.3, name="person", x=920, y=690, s=0.7), I("text", 0.3, s="라슬로", x=920, y=800, size=42, font="hand"),
                  I("arrow", "card", x=240, y=680, to=[450, 680], color=RED),
                  I("arrow", "card", dt=0.8, x=630, y=680, to=[840, 680], color=RED),
                  I("text", "card", dt=1.0, s="피자 배달", x=735, y=640, size=36, font="hand", color=RED),
                  I("arrow", "chat", x=900, y=900, to=[190, 900], color=INK, bend=-0.2, width=7),
                  I("card", "chat", dt=0.3, s="채팅방(IRC)에서 1만 BTC", x=545, y=1120, w=560, h=120, size=46, rot=0.02),
                  I("icon", "chat", dt=0.2, name="bitcoin", x=700, y=985, s=0.45, enter="pop"),
                  I("icon", "chat", dt=0.35, name="bitcoin", x=545, y=1000, s=0.45, enter="pop"),
                  I("icon", "chat", dt=0.5, name="bitcoin", x=390, y=985, s=0.45, enter="pop"),
              ]}, cue={"order": "온라인으로", "card": "자기", "chat": "채팅방에서"},
              sfx=[{"cue": "card", "type": "pop", "gain": 0.35}, {"cue": "card", "at": 0.9, "type": "pop", "gain": 0.3}]),
        pbeat(6.2, "가게 입장에선 그냥| *카드로 결제된 평범한 주문*이었죠.| 정작 저코스는 도미노피자로 기억한답니다.",
              {"kind": "pizza_scene", "trans": "zoom", "props": [
                  {"type": "receipt", "t": 0.1, "x": 370, "y": 880, "w": 330, "h": 460, "rot": -0.04, "enter": "slap",
                   "rows": ["피자 2판", "결제: 카드", "비트코인: 0"], "rs": 46}],
               "items": [
                  I("sticker", "plain", dt=0.3, s="평범한 주문!", x=720, y=660, size=78, rot=0.07),
                  I("stamp", "plain", dt=0.7, s="카드", x=520, y=1040, r=80, rot=-0.2),
                  I("icon", "dom", name="person", x=790, y=1150, s=0.7),
                  I("speech", "dom", dt=0.5, s="도미노피자였던\n거 같은데?", x=760, y=930, tail=[790, 1060], size=44),
              ]}, hook=True, hook_cue="plain", cue={"plain": "카드로", "dom": "정작"}, quip=("dom", "어라?", 1.2),
              sfx=[{"at": 0.1, "type": "slap", "gain": 0.35}]),
        # ---- 반전 2: 라슬로는 그래픽카드 채굴의 선구자 → 하루 수천 개 → 10만 BTC → 11조 원, 후회 안 함
        pbeat(4.8, "두 번째 반전.| 피자를 산 라슬로는| *그래픽카드 채굴의 선구자*였습니다.",
              {"kind": "pizza_scene", "dark": True, "trans": "tear", "props": [
                  {"type": "gpu", "t": "pio", "dt": 0.6, "x": 540, "y": 1130, "s": 0.78, "enter": "pop"}],
               "items": [
                  I("text", 0.15, s="반전 2", x=540, y=560, size=84, font="hand", color=CHALK),
                  I("text", "las", s="라슬로는", x=540, y=705, size=84, color=CHALK, enter="wipe", w=800, h=110,
                    sfx={"type": "chalk", "gain": 0.4, "dur": 0.5}),
                  I("text", "pio", s="그래픽카드 채굴의 선구자", x=540, y=855, size=86, color="#ffffff", enter="wipe", w=1000, h=120,
                    sfx={"type": "chalk", "gain": 0.4, "dur": 0.7}),
                  I("underline", "pio", dt=0.8, x=540, y=885, w=880, color="#ff6b6b", width=8),
              ]}, hook=True, mus="stop", cue={"las": "피자를", "pio": "그래픽카드"},
              sfx=[{"cue": "pio", "at": 0.6, "type": "pop", "gain": 0.35}]),
        pbeat(5.2, "피자 주문 *12일 전*,| 그래픽카드로 비트코인을 캐는| 프로그램을 공개했거든요.",
              {"kind": "pizza_scene", "group": "gpu", "trans": "drop", "props": [
                  {"type": "gpu", "t": "gpu", "x": 540, "y": 800, "s": 1.15, "enter": "drop"}],
               "items": [
                  I("icon", "d12", name="calendar", x=230, y=1140, s=0.8, o={"top": "2010년 5월", "label": "10일"}, out="end"),
                  I("icon", "d12", dt=0.35, name="calendar", x=790, y=1140, s=0.8, o={"top": "2010년 5월", "label": "22일"}, out="end"),
                  I("span", "d12", dt=0.7, x=510, y=1150, w=380, label="12일", size=56, out="end"),
                  I("text", "gpu", dt=0.2, s="\"It will use your GPU to generate bitcoins.\"", x=540, y=560, size=40, font="sans",
                    maxW=980, enter="type", cps=30, color=INK, out="end"),
              ]}, mus="build1", cue={"d12": "12일", "gpu": "그래픽카드로", "pub": "프로그램을"},
              sfx=[{"cue": "gpu", "at": 0.22, "type": "slap", "gain": 0.45}]),
        pbeat(4.0, "덕분에 그는 하루에 *수천 개*씩| 비트코인을 캘 수 있었어요.",
              {"kind": "pizza_scene", "group": "gpu", "props": [
                  {"type": "rain", "t": 0.1, "x": 540, "y": 760, "enter": "none", "rate": 16, "max": 54, "floor": 470, "spread": 600, "cs": 0.3}],
               "items": [
                  I("sticker", "k", s="하루 수천 개!", x=540, y=600, size=96, rot=-0.04),
              ]}, cue={"k": "수천"}, sfx=[{"at": 0.2, "type": "roll", "dur": 1.6, "gain": 0.25}]),
        pbeat(6.0, "그 코인으로 피자를 계속 사 먹었고,| 이것저것 쓴 게 본인 추산| *약 10만 비트코인*입니다.",
              {"kind": "pizza_scene", "group": "tower", "trans": "slide", "props": [
                  {"type": "stack", "t": 0.1, "x": 300, "y": 1190, "n0": 1, "n1": 14, "span": 2.8, "enter": "none", "seed": 5}],
               "items": [
                  I("text", "est", s="(본인 추산 · 피자 포함 여러 물건)", x=730, y=845, size=34, font="hand", color=GRAY, maxW=560),
                  I("num", "num", v0=10_000, v=total_btc, roll=1.0, suf=" BTC", x=730, y=750, size=100, color=INK, maxW=580),
              ]}, mus="build2", cue={"more": "피자를", "est": "본인", "num": "10만"},
              sfx=[{"at": 0.1 + 0.21 * i, "type": "slap", "gain": 0.22} for i in range(13)]),
        pbeat(5.0, f"오늘 값으로 *11조 원*이 넘죠.| 그런데 그는 *후회하지 않는다*고 말합니다.",
              {"kind": "pizza_scene", "group": "tower", "items": [
                  I("text", "t11", s=f"= {_won(total_now)}", x=730, y=985, size=84, color=RED, maxW=580, enter="slam"),
                  I("icon", "reg", name="person", x=880, y=1240, s=0.6),
                  I("speech", "reg", dt=0.4, s="후회 안 해요.", x=700, y=1150, tail=[840, 1190], size=52),
              ]}, hook=True, hook_cue="t11", mus_extra=[("drop", "t11")], cue={"t11": "11조", "reg": "후회하지"},
              shake=[("t11", 0.9)], react="happy"),
        pbeat(3.6, "자기가 한 일이| *도움이 됐다고 생각하고 싶다*면서요.",
              {"kind": "items", "trans": "slide", "items": [
                  I("icon", 0.1, name="lightbulb", x=540, y=660, s=1.1, o={"on": True}, enter="pop"),
                  I("text", 0.3, s="\"I'd like to think that what I did helped.\"", x=540, y=930, size=40, font="sans",
                    maxW=980, enter="type", cps=34, color=INK),
                  I("card", "help", dt=0.4, s="내가 한 일이 도움이 됐다고 생각하고 싶다", x=540, y=1110, w=900, h=120, size=42, rot=-0.02),
              ]}, mus="setup", cue={"help": "도움이"}, react="happy"),
        pbeat(5.0, "피자를 판 저코스도| 400달러쯤 됐을 때| *여행 경비로 다 써 버렸답니다*.",
              {"kind": "pizza_scene", "trans": "crumple", "props": [
                  {"type": "car", "t": "trip", "dt": -0.3, "x": 170, "y": 1110, "to": [770, 1110], "move": 2.4, "s": 0.9, "luggage": True,
                   "enter": "none"}],
               "items": [
                  I("line", 0, pts=[[60, 1180], [1020, 1180]], width=8, color=INK, dur=0.5),
                  I("line", 0.2, pts=[[60, 1235], [1020, 1235]], width=4, color=GRAY, dash=[24, 18], dur=0.5),
                  I("text", "jer", s="저코스도", x=540, y=560, size=70, font="hand", color=INK),
                  I("tag", "d400", x=540, y=640, label="약 400달러", w=320, size=52),
              ]}, cue={"jer": "저코스도", "d400": "400달러쯤", "trip": "여행"}, quip=("trip", "둘 다?!", 0.5),
              sfx=[{"cue": "trip", "type": "whoosh", "dur": 1.0, "gain": 0.25}]),
        pbeat(6.4, "그리고 2018년, 라슬로는| 다시 피자 두 판을 샀습니다.| 이번엔 *0.00649 비트코인*으로요.",
              {"kind": "pizza_scene", "trans": "page", "props": [
                  {"type": "box", "t": "again", "x": 330, "y": 820, "s": 0.85, "rot": -0.08, "enter": "drop"},
                  {"type": "box", "t": "again", "dt": 0.18, "x": 640, "y": 840, "s": 0.85, "rot": 0.07, "enter": "drop"},
                  {"type": "bolt", "t": "tiny", "dt": 0.2, "x": 860, "y": 820, "s": 0.8, "enter": "pop"}],
               "items": [
                  I("text", "y18", s="2010년: 10,000 BTC", x=540, y=560, size=60, font="serif", color=GRAY),
                  I("line", "tiny", pts=[[250, 540], [830, 540]], width=9, color=RED, dur=0.35),
                  I("text", "tiny", s="2018년: 0.00649 BTC", x=540, y=1110, size=78, color=RED, enter="slam"),
                  I("text", "tiny", dt=0.6, s="(라이트닝 결제 · 약 67달러)", x=540, y=1200, size=38, font="hand", color=GRAY),
              ]}, hook=True, hook_cue="tiny", cue={"y18": "2018년,", "again": "다시", "tiny": "0.00649"},
              sfx=[{"cue": "again", "at": 0.22, "type": "slap", "gain": 0.45}, {"cue": "again", "at": 0.4, "type": "slap", "gain": 0.4},
                   {"cue": "tiny", "at": 0.2, "type": "pop", "gain": 0.35}]),
        # ---- 댓글 질문
        pbeat(5.4, "피자 두 판에 1만 비트코인,| *A는 비싼 실수, B는 값진 실험*.| 댓글로 골라 주세요!",
              {"kind": "items", "trans": "drop", "items": [                 # 리소에서 형광펜이 빨간 글자를 가리지 않게 밑줄로
                  I("text", 0.2, s="피자 두 판에 1만 BTC", x=540, y=580, size=78, color=INK, maxW=960),
                  *[I("card", c, dt=-0.05, x=x, y=905, w=360, h=400, rot=r, seed=41 + j, text=[
                      {"s": w1, "y": 40, "size": 64, "font": "serif", "color": col}, {"s": w2, "y": 112, "size": 64, "font": "serif", "color": col}],
                      **{"from": 1.5}) for j, (c, x, r, w1, w2, col) in enumerate(
                      [("a", 300, -0.05, "비싼", "실수", PINK), ("b", 770, 0.05, "값진", "실험", INK)])],
                  I("icon", "a", dt=0.25, name="coin", x=300, y=790, s=1.0, enter="pop", o={"fill": PINK, "sym": "A", "color": "#ffffff", "size": 72}),
                  I("icon", "b", dt=0.25, name="coin", x=770, y=795, s=1.0, enter="pop", o={"fill": INK, "sym": "B", "color": "#ffffff", "size": 72}),
                  I("text", "b", dt=0.2, s="VS", x=540, y=935, size=64, color=RED, enter="pop"),
                  I("text", "foot", dt=-0.05, s="댓글로 A, B 골라 주세요!", x=540, y=1250, size=66, font="hand", color=RED, **{"from": 1.6}),
                  I("underline", "foot", dt=0.25, x=540, y=1280, w=640, width=8, color=RED),
              ]},
              mus="outro", react="point", cue={"a": "A는", "b": "B는", "foot": "댓글로"},
              autosfx=True),
    ]
    _check_props(beats)
    yt_title = f"피자 두 판에 {_won(now)}, 비트코인 피자의 반전 2가지"
    desc = (
        f"2010년 5월, 한 프로그래머가 피자 두 판 값으로 1만 비트코인을 냈습니다. 오늘(2026년 10월 19일 업비트) 값으로 {_won(now)}입니다. "
        "그런데 이 유명한 이야기에는 반전이 두 개 있습니다. 파파존스는 비트코인을 한 푼도 받지 않았고, "
        "'가장 비싼 피자'를 먹은 그는 사실 그래픽카드 채굴의 선구자였습니다.\n\n"
        "피자 두 판에 1만 비트코인, 비싼 실수 A vs 값진 실험 B? 댓글로 골라 주세요.\n\n"
        "자료 (확인한 숫자)\n"
        "- 2010년 5월 18일 00:35(UTC) 비트코인 포럼(bitcointalk) 글: \"I'll pay 10,000 bitcoins for a couple of pizzas.. like maybe 2 large ones "
        "so I have some left over for the next day.\" 같은 날 댓글: 지금 팔면 41달러 (bitcointalk.org topic 137)\n"
        "- 라슬로: 피자 두 판은 25달러쯤, 팁을 얹으면 30달러쯤 (같은 글타래)\n"
        "- 2010년 5월 22일 18:16(UTC) 블록 57,043: 정확히 10,000 BTC 송금, 수수료 0.99 BTC (mempool.space 거래 기록). "
        "19:17 인증 글 \"I just want to report that I successfully traded 10,000 bitcoins for pizza... Thanks jercos!\"\n"
        f"- 시세: 업비트 2026년 10월 19일 12:19 1 BTC = {krw_now:,}원 → 1만 BTC = {_won(now)}, 한 판 {_won(pie)}, 수수료 0.99 BTC = 약 1억 1천만 원. "
        f"코인게코 같은 날 ${usd_now:,} → 1만 BTC = ${btc * usd_now:,} (41달러의 약 {times / 1e4:,.0f}만 배)\n"
        "- 1만 BTC 가치: 2011년 5월 22일 6만 6천 달러, 2013년 5월 22일 123만 달러 (Blockchain.com 일 평균 시세), 2021년 5월 22일 3억 7,500만 달러, "
        "최고 종가 2025년 10월 6일 12억 4,800만 달러 (코인마켓캡, 1 BTC $124,752.53). 그래프는 Blockchain.com 일 평균 시세의 달마다 값, 로그 눈금\n"
        "- 판 사람 jercos(제러미 스터디번트) 2015년 인터뷰(Bitcoin Who's Who): 캘리포니아 산타크루즈 근처에 살았고, 다른 주 카드로 온라인 주문, "
        "비트코인 거래는 IRC 채팅으로. 파파존스로 알려졌지만 본인은 도미노피자로 기억. 코인은 약 400달러쯤 됐을 때 다 써서 경제로 돌아갔다고 말함\n"
        "  (여행 경비로 썼다는 이야기: 텔레그래프 2018년 인터뷰를 인용한 폭스 비즈니스 2021년 5월 24일 기사, 본인 2026년 영상)\n"
        "- 라슬로: 2010년 5월 10일(피자 12일 전) 그래픽카드로 비트코인을 캐는 맥용 프로그램 공개 (bitcointalk topic 124). "
        "2010년 8월 4일 '이제 하루 수천 개씩은 못 만든다'고 씀\n"
        "- 피자를 비롯해 여러 물건에 쓴 비트코인 약 10만 개 (본인 추산, CBS 60분 2019년 5월 16일 · 비트코인 매거진 2019년 5월 22일). "
        f"오늘 업비트 값으로 약 {_won(total_now)}\n"
        "- \"You know, I don't regret it.\" \"I'd like to think that what I did helped.\" (코인텔레그래프 2018년 5월 27일 인터뷰)\n"
        "- 2018년 2월 라이트닝 네트워크로 피자 두 판을 0.00649 BTC(약 67달러)에 구매 (포천 2018년 2월 26일)\n"
        "- 그래픽카드 채굴 '최초'인지는 논란이 있어(아트포즈 등) '선구자'로 표현했습니다. 비트코인 시세는 매일 바뀝니다. 투자 권유가 아닙니다\n\n"
        "#비트코인 #비트코인피자데이 #비트코인피자 #경제사 #투자 #쇼츠"
    )
    return {"key": "pizza", "file": "KR_paper_03_pizza", "yt_title": yt_title, "desc": desc,
            "title": [f"피자 두 판에 *{_won(now)}*", "비트코인 피자의 *반전 2가지*"],
            "images": {}, "geo": "assets/geo/world.json", "beats": beats, "mood": "paper",
            "voice": VOICE, "tempo": TEMPO, "style": "riso"}


def _check_props(beats: list[dict]) -> None:
    """이 편 전용 소품(props)의 t·out 이 cue 이름이면 그 비트 cue 에 있어야 함 (items 는 paper.build 가 검사)."""
    for b in beats:
        names = set(b.get("cue") or {})
        for p in b["vis"].get("props") or []:
            for k in ("t", "out"):
                v = p.get(k)
                assert not isinstance(v, str) or v == "end" or v in names, (b["cap"][:20], k, v)
            for ln in p.get("lines") or []:
                assert not isinstance(ln.get("t"), str) or ln["t"] in names, (b["cap"][:20], ln["t"])
            if p.get("cut") is not None:
                assert p["cut"] in names, (b["cap"][:20], p["cut"])


EPISODE = {"pizza": pizza}
