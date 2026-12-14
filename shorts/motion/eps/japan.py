"""종이 콜라주 4편 — 일본 버블: 꼭대기에서 산 일본 주식, 본전까지 34년 (그림체: collage).

숫자는 모두 eps/data/japan_nikkei.csv (FRED NIKKEI225 일별 종가, 1985-01-02 ~ 2026-10-16) 에서 코드로 계산하고 assert.
그 밖의 사실(일본은행 금리·대장성 총량 규제·시가총액 순위·록펠러 센터·땅값)은 설명란 출처 그대로.
"""

from __future__ import annotations

import datetime as dt

from ..paper import _merc, pbeat
from ._kit import TEMPO, VOICE, I, series, year

PEAK_D, REC_D, LOW_D = "1989-12-29", "2024-02-22", "2009-03-10"
PLAZA_D = "1985-09-20"                       # 플라자 합의(1985-09-22, 일요일) 직전 마지막 거래일
RATES = [("1987-02-23", 2.5), ("1989-05-31", 3.25), ("1989-10-11", 3.75), ("1989-12-25", 4.25),
         ("1990-03-20", 5.25), ("1990-08-30", 6.0)]                  # 일본은행 공정 할인율 (BOJ 통계)
MIENO_D = "1989-12-17"                       # 미에노 야스시 총재 취임
TOP10 = [("NTT", True), ("일본흥업은행", True), ("스미토모은행", True), ("후지은행", True), ("다이이치칸교은행", True),
         ("IBM", False), ("미쓰비시은행", True), ("엑슨", False), ("도쿄전력", True), ("로열 더치 셸", False)]  # 1989년 7월 말
LAND = (1327, 2452)                          # 일본 땅값 총액 1986 → 1990 (조 엔, RIETI)
COMM_DROP = 79.8                             # 6대 도시 상업지 땅값, 1990년 9월 꼭대기 대비 2021년 9월 (%, 내각부)


def _d(s: str) -> dt.date:
    return dt.date.fromisoformat(s)


def facts() -> dict:
    """FRED 닛케이 일별 종가로 훅·반전 숫자를 계산 (사실 확인표와 같은지 assert)."""
    rows = series("japan_nikkei")
    val = dict(rows)
    peak_v, peak_d = max((v, d) for d, v in rows if d < "2000-01-01")
    assert (peak_d, peak_v) == (PEAK_D, 38915.87)
    rec_d, rec_v = next((d, v) for d, v in rows if d > peak_d and v > peak_v)
    assert (rec_d, rec_v) == (REC_D, 39098.68)
    low_v, low_d = min((v, d) for d, v in rows if "2008-01-01" <= d <= "2009-12-31")
    assert (low_d, low_v) == (LOW_D, 7054.98)
    months = (_d(rec_d).year - _d(peak_d).year) * 12 + _d(rec_d).month - _d(peak_d).month   # 410 → 34년 2개월
    assert divmod(months, 12) == (34, 2)
    left = 1e8 * low_v / peak_v                                       # 꼭대기에 1억 → 19년 뒤
    assert round(left / 1e4) == 1813 and round((1 - low_v / peak_v) * 100) == 82 and low_v < peak_v / 5
    three = peak_v / val[PLAZA_D]
    assert round(three, 2) == 3.07
    # 1990년 1월부터 매달 같은 돈으로 (그달 첫 거래일 종가) 샀다면 → 평가액 / 넣은 돈
    units = cost = 0.0
    last, ratio = None, {}
    for d, v in rows:
        if d < "1990-01-01":
            continue
        if d[:7] != last:
            units, cost, last = units + 1 / v, cost + 1, d[:7]
        ratio[d] = units * v / cost
    last_below = max(d for d, r in ratio.items() if r < 1)
    assert last_below == "2013-09-02" and all(r >= 1 for d, r in ratio.items() if d > last_below)   # 그 뒤로 지금까지 한 번도 원금 아래 X
    r24 = ratio[REC_D]
    m03 = min((r, d) for d, r in ratio.items() if d.startswith("2003"))
    m09 = min((r, d) for d, r in ratio.items() if d.startswith("2009"))
    assert round(r24, 2) == 2.54 and round((1 - m03[0]) * 100) == 54 and round((1 - m09[0]) * 100) == 53
    hikes = len(RATES) - 1
    assert hikes == 5 and RATES[-1][1] == 6.0
    assert (_d("1989-12-25") - _d(MIENO_D)).days == 8 and (_d(PEAK_D) - _d("1989-12-25")).days == 4
    assert sum(jp for _, jp in TOP10) == 7
    assert 2021 - 1989 == 32 and (2021 * 12 + 2 - (1989 * 12 + 12)) // 12 == 31        # 배당 재투자 기록 2021년 2월 = 31년 뒤
    return {"rows": rows, "peak": peak_v, "rec": rec_v, "low": low_v, "left": left, "three": three, "ratio": ratio,
            "last_below": last_below, "r24": r24, "m03": m03, "m09": m09, "plaza": val[PLAZA_D]}


def _monthly(rows, start: str, end: str, keep=()) -> list[list[float]]:
    """일별 → 그달 마지막 종가 (+ keep 날짜는 그날 값 그대로)."""
    last = {}
    for d, v in rows:
        if start <= d <= end:
            last[d[:7]] = (d, v)
    pts = dict(last.values())
    pts.update({d: v for d, v in rows if d in keep and start <= d <= end})
    return [[year(d), round(v, 2)] for d, v in sorted(pts.items())]


def japan() -> dict:
    F = facts()
    peak, rec, low = F["peak"], F["rec"], F["low"]
    rows = F["rows"]
    pk, rc = f"{peak:,.0f}", f"{rec:,.0f}"                                # 38,916 · 39,099
    pk_t = f"{int(peak):,}"                                               # 38,915 (말할 때·화면 표기)
    low_t = f"{int(low):,}"                                               # 7,054
    yp, yr_, yl = year(PEAK_D), year(REC_D), year(LOW_D)
    # 닛케이 큰 그래프 (1985 ~ 2024): 상자 · 범위가 같아야 세 조각이 이어짐
    BOX, XR, YR = [150, 540, 990, 1150], [1985, 2025], [0, 42000]
    px = lambda x: BOX[0] + (x - XR[0]) / (XR[1] - XR[0]) * (BOX[2] - BOX[0])        # noqa: E731
    py = lambda v: BOX[3] - (v - YR[0]) / (YR[1] - YR[0]) * (BOX[3] - BOX[1])        # noqa: E731
    keep = (PEAK_D, REC_D, LOW_D, "1992-08-18", "2003-04-28")
    rise = _monthly(rows, "1985-01-01", PEAK_D, keep)
    fall = _monthly(rows, PEAK_D, LOW_D, keep)
    back = _monthly(rows, LOW_D, REC_D, keep)
    yt = [[10000, "1만"], [20000, "2만"], [30000, "3만"], [40000, "4만"]]
    xt = [[1990, "1990"], [2000, "2000"], [2010, "2010"], [2020, "2020"]]
    chart = dict(box=BOX, xr=XR, yr=YR, yt=yt, xt=xt, color="#23365e", width=6, pencil=True)
    ref = {"y": peak, "label": f"본전선 {pk_t}", "color": "#e0383c", "lx": 640}
    # 적립식 (평가액 ÷ 넣은 돈) 월말 그래프
    rmon = {}
    for d, r in F["ratio"].items():
        if d <= REC_D:
            rmon[d[:7]] = (d, r)
    dca = [[year(d), round(r, 3)] for d, r in sorted(rmon.values())]
    for d in (F["m03"][1], F["m09"][1], F["last_below"]):
        dca.append([year(d), round(F["ratio"][d], 3)])
    dca.sort()
    cut = year("2013-09-03")
    DBOX, DYR = [170, 560, 990, 1080], [0.3, 2.8]
    dch = dict(box=DBOX, xr=[1990, 2024.3], yr=DYR, yt=[[0.5, "반 토막"], [1, "원금"], [2, "2배"]],
               xt=[[1990, "1990"], [2000, "2000"], [2010, "2010"], [2020, "2020"]], color="#5f8a4b", width=6)
    dref = {"y": 1.0, "label": "원금선", "color": "#e0383c", "lx": 880}
    # 지도 (일본으로 다가감)
    proj = {"lon0": 120, "lat0": 30, "kx": 2.9}
    jx, jy = _merc(138.5, 37.0, proj)
    tx, ty = _merc(139.69, 35.69, proj)
    # 금리 막대
    rate_bars = []
    for i, (d, r) in enumerate(RATES):
        lab = f"{d[2:4]}.{int(d[5:7])}"
        rate_bars.append(I("bar", "five" if i else 0.2, dt=0.0 if i == 0 else 0.28 * (i - 1), x=190 + i * 140, y=1150, w=96,
                           h=round(r / 6 * 470), color="#a39b88" if i == 0 else ("#e0383c" if i == len(RATES) - 1 else "#c64b5f"),
                           label=lab, val=f"{r:g}%", vs=40, ls=36, dur=0.45))
    rate_bars[-1].update(t="six", dt=0.0)
    land_h = round(LAND[0] / LAND[1] * 470)
    yrs_tr = 31
    beats = [
        # ---- 훅 (0~13초): 34년 쾅 → 1억이 1,813만 원 → '반쪽짜리 진실' (반전 두 개 예고)
        pbeat(5.0, "1989년 꼭대기에서 산 일본 주식,| 본전까지 *34년*이 걸렸습니다.",
              {"kind": "items", "items": [
                  I("photo", 0, enter="big", img="kabuto", x=300, y=830, w=380, h=470, rot=-0.06, caption="도쿄 증권거래소", from_=1.08,
                    zoom=[1.0, 1.1], fx=0.5, fy=0.45),
                  I("text", 0, enter="none", s="닛케이 지수, 본전까지", x=750, y=600, size=50, font="hand", color="#7b7466"),
                  I("num", 0, enter="big", v=34, suf="년", x=750, y=850, size=250, color="#e0383c", **{"from": 1.3}),
                  I("text", "ok", s=f"{pk_t} → {rc}", x=750, y=965, size=48, font="hand"),
                  I("text", "ok", dt=0.4, s="1989 ─────▶ 2024", x=750, y=1050, size=42, font="hand", color="#7b7466"),
                  I("stamp", "yrs", dt=0.25, s="본전", x=780, y=1215, r=92, rot=-0.18),
              ]},
              hook=True, mus="hook", cue={"ok": "본전까지", "yrs": "34년이"}, shake=[(0.3, 1.0), ("yrs", 0.8)],
              quip=("yrs", "34년?!", 0.3)),
        pbeat(4.6, f"꼭대기에서 1억을 넣었다면,| 19년 뒤엔 *{round(F['left'] / 1e4):,}만 원*만 남았죠.",
              {"kind": "items", "items": [
                  I("text", 0.1, s="1989년 12월 29일, 꼭대기에", x=540, y=575, size=52, font="hand", color="#7b7466"),
                  I("icon", "eok", name="bundle", x=290, y=850, s=1.15, o={"label": "1억", "n": 7}, out="left", leave="poof"),
                  I("num", "eok", v=1e8, fmt="kr", suf=" 원", x=690, y=860, size=130, out="left", odur=0.12),
                  I("num", "left", enter="none", v0=1e8, v=F["left"], fmt="kr", suf=" 원", x=690, y=860, size=130,
                    color="#e0383c", roll=0.9),
                  I("icon", "left", enter="slam", name="arrowDown", x=290, y=860, s=1.2),
                  I("text", "yrs", s="19년 뒤 · 2009년 3월 10일", x=690, y=980, size=44, font="hand"),
                  I("stamp", "left", dt=1.0, s=f"-{round((1 - low / peak) * 100)}%", x=760, y=1185, r=100, rot=-0.15),
              ]},
              hook=True, hook_cue="left", cue={"eok": "1억을", "yrs": "19년", "left": "1,813만"}, shake=[("left", 0.8)]),
        pbeat(5.4, "그런데 이 34년, 사실은| *반쪽짜리 진실*입니다.| 반전이 두 개 있거든요.",
              {"kind": "japan_half", "trans": "drop", "top": "꼭대기 → 본전까지", "num": "34년", "reveal": "반쪽짜리 진실",
               "c1": "반전 1", "c2": "반전 2"},
              hook=True, hook_cue="half", mus="setup", cue={"half": "반쪽짜리", "two": "반전이"}, shake=[("half", 0.7)],
              sfx=[{"cue": "half", "type": "rip", "gain": 0.6}, {"cue": "two", "type": "slap", "gain": 0.45},
                   {"cue": "two", "at": 0.3, "type": "slap", "gain": 0.45}]),
        # ---- 배경 (13~38초): 지도 → 시가총액 7/10 → 록펠러 센터 → 황궁=캘리포니아 소문 → 땅값 총액
        pbeat(4.4, "1980년대 일본은| 세계가 부러워하던 *경제 대국*이었습니다.",
              {"kind": "items", "trans": "slide", "items": [
                  I("map", 0, enter="fade", proj=proj, hi=[{"iso": "JPN", "t": "jp", "color": "#c64b5f"}],
                    pins=[{"lon": 139.69, "lat": 35.69, "t": "big", "label": "도쿄", "size": 44}],
                    labels=[{"s": "일본", "lon": 141.5, "lat": 40.5, "size": 56, "color": "#c64b5f", "t": "jp"}]),
                  *[I("icon", "big", dt=0.12 * k, enter="pop", name="coin", o={"sym": "¥"}, x=tx + dx, y=ty + dy, s=0.13)
                    for k, (dx, dy) in enumerate([(-34, -40), (30, -52), (44, 18)])],
                  I("card", "big", dt=0.2, x=540, y=1215, w=600, h=150, s="1980년대 · 세계가 부러워한 경제", depth=0.001,
                    size=46, rot=-0.02),
              ]},
              cue={"jp": "일본은", "big": "경제"}, cam=[("jp", jx, jy, 3.6, 1.1)]),
        pbeat(5.0, "1989년 7월 말, 세계 시가총액 10위 안에| *일본 회사가 7곳*이었죠.",
              {"kind": "japan_top10", "trans": "page", "head": "세계 시가총액 Top 10 · 1989년 7월 말",
               "rows": [[n, jp] for n, jp in TOP10], "stamp": "7 / 10"},
              hook=True, hook_cue="seven", cue={"list": "세계", "seven": "일본"}, shake=[("seven", 0.7)],
              quip=("seven", "7곳이나?!", 0.5),
              sfx=[{"cue": "list", "type": "type", "dur": 1.6, "gain": 0.3}, {"cue": "seven", "at": 0.45, "type": "stamp", "gain": 0.55}]
              + [{"cue": "seven", "at": 0.05 * i, "type": "scribble", "dur": 0.2, "gain": 0.22} for i in range(0, 7, 3)]),
        pbeat(5.0, "미쓰비시 부동산은 8억 4,600만 달러에| 뉴욕 *록펠러 센터*의 주인이 됐죠.",
              {"kind": "japan_rock", "trans": "slide", "items": [
                  I("tag", "buy", x=820, y=560, label="$846M", w=220, h=96, size=44),
                  I("note", "rock", dt=0.2, enter="place", hand="left", x=330, y=1110, w=330, h=200, rot=-0.05,
                    text=[{"s": "록펠러 그룹", "size": 44}, {"s": "지분 51%", "size": 52, "color": "#e0383c"}]),
                  I("stamp", "own", dt=0.25, s="매각", x=820, y=1110, r=90, rot=0.16),
              ]},
              cue={"buy": "8억", "rock": "록펠러", "own": "주인이"}, shake=[("own", 0.5)], react="shock",
              sfx=[{"cue": "rock", "type": "whoosh", "dur": 0.5, "gain": 0.25}, {"cue": "own", "type": "pop", "gain": 0.4}]),
        pbeat(4.6, "도쿄 황궁 땅값이| *캘리포니아 전체*보다 비싸다는| 소문까지 돌았죠.",
              {"kind": "items", "trans": "drop", "items": [
                  I("photo", 0.1, img="moat", x=360, y=860, w=470, h=600, rot=-0.04, caption="황궁 해자 · 히로시게 1856",
                    zoom=[1.0, 1.12], fx=0.5, fy=0.45),
                  I("speech", "cal", x=380, y=600, s="여기가\n캘리포니아보다?", tail=[320, 760], size=42),
                  I("text", 0.4, s="황궁 땅", x=790, y=640, size=60, font="serif"),
                  I("text", "cal", s=">", x=790, y=760, size=90, font="serif", color="#e0383c"),
                  I("card", "cal", dt=0.2, x=790, y=890, w=300, h=150, text=[{"s": "캘리포니아", "size": 46}, {"s": "전체", "size": 46}],
                    rot=0.04),
                  I("stamp", "rumor", s="소문", x=790, y=1110, r=88, rot=-0.2),
              ]},
              cue={"cal": "캘리포니아", "rumor": "소문까지"}, react="think"),
        pbeat(5.6, f"실제로 일본 땅값을 다 합치면,| 4년 만에 {LAND[0]:,}조 엔에서| *{LAND[1]:,}조 엔*이 됐습니다.",
              {"kind": "items", "trans": "slide", "items": [
                  I("text", 0.1, s="일본 땅값 총액", x=540, y=575, size=58, font="serif"),
                  *[I("icon", 0.35 + 0.22 * k, enter="pop", name=nm, x=150 + 80 * k, y=745 if nm == "house" else 790, s=0.38,
                      o={"h": 260} if nm == "building" else {}) for k, nm in enumerate(["house", "building", "house", "building"])],
                  I("bar", "a", x=360, y=1140, w=190, h=land_h, color="#a39b88", label="1986년", val=f"{LAND[0]:,}조 엔", vs=44),
                  I("bar", "b", x=720, y=1140, w=190, h=470, color="#c64b5f", label="1990년", val=f"{LAND[1]:,}조 엔", vs=48),
                  I("sticker", "b", dt=0.8, s=f"{LAND[1] / LAND[0]:.1f}배!", x=520, y=800, size=66),
              ]},
              cue={"a": f"{LAND[0]:,}조", "b": f"{LAND[1]:,}조"}),
        # ---- 정점 → 붕괴 → 34년 (38~62초)
        pbeat(5.2, f"그리고 1989년 마지막 거래일,| 닛케이 지수는 *{pk_t}*까지 치솟았습니다.| 4년 만에 3배였죠.",
              {"kind": "items", "trans": "zoom", "items": [
                  I("text", 0, s="닛케이 지수 (1985~1989)", x=540, y=500, size=40, font="hand", color="#7b7466"),
                  I("chart", 0.1, t2="peak", box=[170, 560, 990, 1150], data=_monthly(rows, PLAZA_D, PEAK_D, (PLAZA_D, PEAK_D)),
                    xr=[1985.6, 1990.1], yr=[0, 42000], yt=yt, xt=[[1986, "1986"], [1987, "1987"], [1988, "1988"], [1989, "1989"]],
                    color="#23365e", width=7, tip={"dec": 0, "size": 46},
                    marks=[{"x": year(PLAZA_D), "label": f"플라자 합의\n{F['plaza']:,.0f}", "dy": -150, "dx": 60, "t": "last", "size": 38},
                           {"x": yp, "label": pk_t, "dy": -40, "dx": -120, "t": "peak", "size": 48}]),
                  I("stamp", "three", s="×3", x=760, y=930, r=90, rot=-0.12),
              ]},
              hook=True, hook_cue="peak", mus="build1", cue={"last": "마지막", "peak": pk_t, "three": "3배였죠."},
              shake=[("peak", 0.8)], cam=[("peak", 640, 820, 1.07, 0.5), ("three", 540, 910, 1.0, 0.8)]),
        pbeat(5.6, f"그다음은 끝없는 미끄럼틀이었습니다.| 2009년 3월엔 *{low_t}*,| 꼭대기의 5분의 1도 안 되죠.",
              {"kind": "items", "trans": "slide", "group": "nk", "items": [
                  I("chart", 0, t2=0.5, data=rise, **chart, ref={**ref, "t": 0.4}),
                  I("chart", 0.5, t2="low", data=fall, **chart, under=True, ref={"y": peak, "color": "#e0383c"},
                    tip={"dec": 0, "size": 44, "dy": 20},
                    marks=[{"x": year("1992-08-18"), "label": "1992", "dy": 60, "size": 36, "color": "#7b7466"},
                           {"x": yl, "label": low_t, "dy": 70, "t": "low", "size": 52}]),
                  I("stamp", "fifth", s="1/5", x=700, y=760, r=86, rot=0.12, out="end"),
              ]},
              cue={"slide": "미끄럼틀이었습니다.", "low": low_t, "fifth": "5분의"}, react="sad", shake=[("low", 0.6)],
              quip=("low", "헉…", 0.6)),
        pbeat(5.6, "다시 꼭대기를 넘은 건| *2024년 2월 22일*.| 무려 34년 2개월 만이었습니다.",
              {"kind": "items", "group": "nk", "items": [
                  I("chart", 0, t2="date", data=back, **chart, under=True, ref={"y": peak, "color": "#e0383c"}, tip={"dec": 0, "size": 44},
                    marks=[{"x": yr_, "label": rc, "dy": 62, "dx": -92, "t": "date", "size": 46, "color": "#5f8a4b"}]),
                  I("span", "span", x=round((px(yp) + px(yr_)) / 2), y=round(py(peak) - 66), w=round(px(yr_) - px(yp)),
                    label="34년 2개월", size=60),
                  I("stamp", "span", dt=0.9, s="본전", x=640, y=800, r=88, rot=-0.15),
              ]},
              hook=True, hook_cue="date", cue={"date": "2024년", "span": "34년"}, react="idle"),
        # ---- 반전 1 (62~82초): 34년은 꼭대기 몰빵 → 배당 재투자 2021년 → 적립식 2013년부터 이익
        pbeat(4.4, "첫 번째 반전.| 34년은 *꼭대기에 몰빵한 사람* 얘기입니다.",
              {"kind": "items", "dark": True, "trans": "tear", "items": [
                  I("text", 0.15, s="반전 1", x=540, y=575, size=76, font="hand", color="#f1eee4"),
                  I("text", "reveal", enter="wipe", s="34년 = 꼭대기에", x=540, y=740, size=84, color="#f1eee4", w=900, h=110),
                  I("text", "reveal", dt=0.45, enter="wipe", s="한 번에 몰빵한 사람", x=540, y=870, size=92, color="#ffffff", w=980, h=120),
                  I("underline", "reveal", dt=0.7, x=540, y=900, w=760, color="#ff6b6b", width=9),
                  I("icon", "reveal", dt=0.75, enter="drop", name="moneybag", x=540, y=1120, s=0.9, o={"sym": "¥", "color": "#23365e"}, dur=0.5),
              ]},
              hook=True, hook_cue="reveal", mus="drop", mus_cue="reveal", cue={"reveal": "꼭대기에"}, shake=[("reveal", 0.7)],
              sfx=[{"cue": "reveal", "type": "chalk", "gain": 0.4}]),
        pbeat(5.6, "배당금을 다시 넣었다면| 기록은 이미 *2021년 2월*에 깨졌습니다.| 3년이나 먼저요.",
              {"kind": "items", "trans": "slide", "items": [
                  I("text", 0.1, s="배당금까지 다시 넣으면", x=540, y=560, size=54, font="hand", color="#7b7466"),
                  I("icon", 0.3, name="piggy", x=300, y=820, s=1.05),
                  *[I("icon", "div", dt=0.18 * k, enter="drop", name="coin", o={"sym": "¥"}, x=270 + 30 * k, y=700 - 10 * k, s=0.45, dur=0.5)
                    for k in range(3)],
                  I("icon", "rec", name="calendar", o={"top": "기록 경신", "label": "2021.2", "size": 44, "lc": "#e0383c"},
                    x=760, y=760, s=1.25),
                  I("icon", "early", name="calendar", o={"top": "가격만 보면", "label": "2024.2", "size": 44, "head": "#7b7466"},
                    x=760, y=1110, s=0.95, rot=0.05),
                  I("arrow", "early", dt=0.2, x=640, y=1100, to=[640, 820], bend=0.35, width=7),
                  I("sticker", "early", dt=0.5, s="3년 먼저!", x=400, y=1120, size=76),
              ]},
              mus="setup", cue={"div": "배당금을", "rec": "2021년", "early": "3년이나"}),
        pbeat(6.2, "1990년 1월부터 매달 똑같이 샀다면?| *2013년 9월*부터는| 한 번도 원금 아래로 안 내려갔습니다.",
              {"kind": "items", "trans": "page", "group": "dca", "items": [
                  I("text", 0, s="매달 같은 돈으로 샀다면 (평가액 ÷ 넣은 돈)", x=560, y=505, size=36, font="hand", color="#7b7466"),
                  I("chart", 0.2, t2="since", data=[p for p in dca if p[0] <= cut], **dch, ref={**dref, "t": 0.2}, under=True,
                    underColor="rgba(224,56,60,0.18)"),
                  I("chart", "since", t2="never", dt2=0.6, data=[p for p in dca if p[0] >= cut], **dch, ref=dref, pencil=True),
                  I("line", "since", x=0, y=0, pts=[[round(DBOX[0] + (cut - 1990) / 34.3 * (DBOX[2] - DBOX[0])), DBOX[1] + 20],
                                                   [round(DBOX[0] + (cut - 1990) / 34.3 * (DBOX[2] - DBOX[0])), DBOX[3]]],
                    color="#e0383c", width=4, dash=[12, 9], dur=0.5),
                  I("tag", "since", dt=0.3, x=round(DBOX[0] + (cut - 1990) / 34.3 * (DBOX[2] - DBOX[0])), y=560,
                    label="2013.9 ~", w=210, h=86, size=40),
              ]},
              hook=True, hook_cue="since", cue={"since": "2013년", "never": "원금"}),
        pbeat(5.0, f"2024년 2월엔 넣은 돈의 *{int(F['r24'] * 10) / 10}배*.| 물론 중간에 반 토막도 두 번 났지만요.",
              {"kind": "items", "group": "dca", "items": [
                  I("num", "x", enter="slam", v=F["r24"], dec=2, pre="×", x=470, y=700, size=110, color="#5f8a4b"),
                  I("circle", "half", x=round(DBOX[0] + (year(F["m03"][1]) - 1990) / 34.3 * (DBOX[2] - DBOX[0])),
                    y=round(DBOX[3] - (F["m03"][0] - DYR[0]) / (DYR[1] - DYR[0]) * (DBOX[3] - DBOX[1])), rx=60, ry=46, width=7),
                  I("circle", "half", dt=0.35, x=round(DBOX[0] + (year(F["m09"][1]) - 1990) / 34.3 * (DBOX[2] - DBOX[0])),
                    y=round(DBOX[3] - (F["m09"][0] - DYR[0]) / (DYR[1] - DYR[0]) * (DBOX[3] - DBOX[1])), rx=60, ry=46, width=7, seed=8),
                  I("text", "half", dt=0.6, s=f"-{round((1 - F['m03'][0]) * 100)}% · -{round((1 - F['m09'][0]) * 100)}%", x=520, y=1000,
                    size=48, font="hand", color="#e0383c"),
              ]},
              cue={"x": f"{int(F['r24'] * 10) / 10}배.", "half": "반"}, quip=("half", "버티기 힘들다", 0.3)),
        # ---- 반전 2 (82~108초): 일부러 터뜨렸다 → 금리 다섯 번 → 크리스마스 인상 → 나흘 뒤 꼭대기 → 대출 고삐
        pbeat(4.4, "두 번째 반전.| 이 거품은 사실 *일부러 터뜨린* 겁니다.",
              {"kind": "items", "dark": True, "trans": "crumple", "items": [
                  I("text", 0.15, s="반전 2", x=540, y=575, size=76, font="hand", color="#f1eee4"),
                  I("text", "reveal", enter="wipe", s="거품을 일부러", x=540, y=740, size=92, color="#ffffff", w=900, h=120),
                  I("bubble", 0.3, x=540, y=1040, r0=40, r1=170, grow=1.4, label="거품", pop="pop"),
                  I("icon", "reveal", dt=0.25, enter="slap", name="japan_needle", x=820, y=840, s=0.8),
                  I("sticker", "pop", dt=0.25, s="펑!", x=540, y=1050, size=110, color="#ff6b6b"),
              ]},
              hook=True, hook_cue="reveal", mus="stop", cue={"reveal": "일부러", "pop": "터뜨린"}, shake=[("pop", 0.8)],
              react="shock"),
        pbeat(5.0, "일본은행은 금리를 다섯 번 올렸습니다.| 2.5%에서 *6%*까지.",
              {"kind": "items", "trans": "slide", "items": [
                  I("text", 0.1, s="일본은행 기준 금리 (공정 할인율)", x=540, y=560, size=46, font="hand", color="#7b7466"),
                  *rate_bars,
                  I("arrow", "six", dt=0.05, x=260, y=860, to=[830, 610], bend=-0.15, width=8, dur=0.35),
                  I("icon", 0.2, name="bank", x=195, y=700, s=0.5, o={"label": "BOJ", "size": 34}),
              ]},
              mus="build2", cue={"five": "다섯", "six": "6%까지."}, shake=[("six", 0.6)]),
        pbeat(5.0, "특히 새 총재 미에노는 취임 8일 만인| *크리스마스*에 금리를 올렸고,",
              {"kind": "items", "bg": "desk", "trans": "page", "items": [
                  I("card", 0.1, enter="place", x=540, y=760, w=780, h=360, rot=-0.02, lines=True, text=[]),
                  I("text", "inaug", enter="type", s="12월 17일  새 총재 미에노 취임", x=200, y=700, size=48, align="left", cps=24,
                    color="#23365e"),
                  I("text", "xmas", enter="type", s="12월 25일  금리 인상!", x=200, y=820, size=56, align="left", color="#e0383c", cps=12),
                  I("icon", "xmas", enter="pop", name="japan_tree", x=310, y=1140, s=0.9),
                  I("icon", "xmas", dt=0.25, name="calendar", o={"top": "1989.12", "label": "25", "size": 70, "lc": "#e0383c"},
                    x=640, y=1120, s=1.2, rot=0.05),
                  I("sticker", "xmas", dt=0.9, s="메리 크리스마스?", x=730, y=930, size=52, rot=-0.06),
              ]},
              cue={"inaug": "취임", "xmas": "크리스마스에"},
              sfx=[{"cue": "xmas", "at": 1.15, "type": "ding", "gain": 0.35}]),
        pbeat(5.0, "주가는 그 *나흘 뒤*,| 34년 동안 못 넘을 꼭대기를 찍었습니다.",
              {"kind": "items", "trans": "cut", "bg": "desk", "items": [
                  I("icon", 0, enter="none", name="calendar", o={"top": "1989.12"}, x=330, y=800, s=1.6),
                  I("num", 0, enter="none", v0=25, v=29, fmt="plain", x=330, y=905, size=120, color="#e0383c", roll=0.9, rollAt=0.2),
                  I("text", "four", s="+4일", x=330, y=1110, size=64, font="hand", color="#f1eee4"),
                  I("card", "four", dt=0.2, x=740, y=830, w=430, h=420, rot=0.03, text=[]),
                  I("chart", "four", dt=0.3, t2="top", box=[560, 680, 920, 980], data=_monthly(rows, "1989-01-01", PEAK_D, (PEAK_D,)),
                    xr=[1989.0, 1990.05], yr=[29000, 40000], color="#23365e", width=6, pencil=True,
                    marks=[{"x": yp, "label": pk_t, "dy": -36, "dx": -40, "t": "top", "size": 44}]),
                  I("stamp", "top", dt=0.15, s="꼭대기", x=740, y=1150, r=96, rot=-0.15),
              ]},
              hook=True, hook_cue="top", mus_extra=[("drop", "top")], cue={"four": "나흘", "top": "꼭대기를"},
              shake=[("top", 1.0)], react="shock"),
        pbeat(5.0, "이듬해 3월엔 대장성이| 부동산 대출의 고삐까지 *확 조였습니다*.",
              {"kind": "items", "bg": "cork", "trans": "burn", "burnAt": [0.5, 1.0], "items": [
                  I("note", 0.15, x=250, y=620, w=280, h=210, rot=-0.05, text=[{"s": "금리", "size": 44}, {"s": "6%", "size": 70, "color": "#e0383c"}]),
                  I("clip", "mof", enter="place", x=660, y=720, w=540, h=420, rot=0.03, mast="대장성 통지", date="1990년 3월 27일",
                    head="부동산 대출\n총량 규제", hs=66),
                  I("icon", "mof", dt=0.5, name="chart", o={"down": True}, x=420, y=1110, s=1.1, rot=-0.04),
                  I("yarn", "mof", dt=0.8, x=250, y=540, to=[600, 540], sag=0.12, dur=0.5),
                  I("yarn", "tie", x=600, y=540, to=[470, 1030], sag=0.08, dur=0.45),
                  I("stamp", "tie", dt=0.2, s="쓴 약", x=780, y=1080, r=92, rot=0.12),
              ]},
              mus="setup", cue={"mof": "대장성이", "tie": "확"}, react="think"),
        pbeat(5.6, "주가는 결국 돌아왔지만,| 큰 도시 상업지 땅값은 2021년에도| 꼭대기보다 *80% 가까이* 낮았습니다.",
              {"kind": "items", "trans": "slide", "items": [
                  I("text", 0.1, s="6대 도시 상업지 땅값", x=540, y=560, size=54, font="serif"),
                  I("bar", "land", x=370, y=1140, w=200, h=470, color="#c64b5f", label="1990년 9월", val="꼭대기", vs=46),
                  I("bar", "low", x=720, y=1140, w=200, h=round(470 * (1 - COMM_DROP / 100)), color="#a39b88", label="2021년 9월",
                    val=f"-{COMM_DROP}%", vs=52, vc="#e0383c"),
                  I("sticker", "low", dt=0.6, s="아직도!", x=760, y=760, size=84),
              ]},
              hook=True, hook_cue="low", cue={"land": "상업지", "low": "80%"}, shake=[("low", 0.6)], react="sad"),
        pbeat(4.8, "결국 34년이라는 숫자는| *꼭대기에서 한 번에* 산 사람의 숫자였던 거죠.",
              {"kind": "items", "trans": "drop", "items": [
                  I("card", 0.2, x=540, y=600, w=760, h=140, rot=-0.02, text=[{"s": "꼭대기에 한 번에 → 34년", "size": 52, "color": "#e0383c"}]),
                  I("card", "once", dt=0.4, x=540, y=800, w=760, h=140, rot=0.02,
                    text=[{"s": f"배당까지 다시 넣으면 → {yrs_tr}년", "size": 50}]),
                  I("card", "once", dt=1.0, x=540, y=1000, w=760, h=140, rot=-0.015,
                    text=[{"s": "매달 나눠 사면 → 2013년부터 이익", "size": 46, "color": "#5f8a4b"}]),
                  I("circle", "once", dt=1.6, x=540, y=1000, rx=400, ry=95, color="#e0383c", width=7),
              ]},
              cue={"once": "꼭대기에서"}, react="think"),
        pbeat(6.0, "거품이 꺼진 건 누구 탓일까요?| *A는 금리를 올린 일본은행, B는 미쳐 버린 시장*.| 댓글로 골라 주세요!",
              {"kind": "ab", "trans": "drop", "q": "거품이 꺼진 건 누구 탓?", "a": "금리 올린\n일본은행", "b": "미쳐 버린\n시장",
               "foot": "댓글로 A, B 골라 주세요!"},
              mus="outro", react="point", cue={"a": "A는", "b": "B는", "foot": "댓글로"},
              sfx=[{"cue": "a", "type": "slap", "gain": 0.4}, {"cue": "b", "type": "slap", "gain": 0.4}]),
    ]
    for b in beats:                                   # photo 'from_' → 'from' (파이썬 예약어 피함)
        for it in b["vis"].get("items", []):
            if "from_" in it:
                it["from"] = it.pop("from_")
    yt_title = "꼭대기에서 산 일본 주식 본전까지 34년, 아무도 말 안 하는 반전 2가지"
    r24 = F["r24"]
    desc = (
        f"1989년 12월 29일 꼭대기({pk_t})에서 산 일본 주식은 2024년 2월 22일({rc})에야 본전을 찾았습니다. 34년 2개월. "
        f"꼭대기에 1억을 넣었다면 19년 뒤 2009년 3월엔 {round(F['left'] / 1e4):,}만 원만 남았죠. "
        "그런데 이 34년에는 반전이 두 개 있습니다. 34년은 꼭대기에 한 번에 몰빵한 사람의 이야기였고, "
        "그 거품은 일본은행이 금리를 다섯 번 올려 일부러 터뜨린 것이었습니다.\n\n"
        "거품이 꺼진 건 누구 탓일까요? A 금리를 올린 일본은행 vs B 미쳐 버린 시장. 댓글로 골라 주세요.\n\n"
        "자료 (확인한 숫자)\n"
        f"- 닛케이225 종가: 1989-12-29 {peak:,.2f}(꼭대기) → 2024-02-22 {rec:,.2f}(처음으로 넘음, 34년 2개월), "
        f"2009-03-10 {low:,.2f}(꼭대기 대비 -{(1 - low / peak) * 100:.1f}%), 1985-09-20 {F['plaza']:,.2f}(플라자 합의 직전) "
        "(미국 세인트루이스 연준 FRED 'NIKKEI225' 일별 종가, nippon.com 2024-02-22)\n"
        f"- 꼭대기에 1억 → 2009-03-10 약 {round(F['left'] / 1e4):,}만 원 (위 종가로 계산, 배당 제외)\n"
        "- 배당을 다시 넣은 닛케이225 토탈 리턴 지수는 2021년 2월에 이미 사상 최고를 넘음 (Nikkei Inc. 발표)\n"
        f"- 1990년 1월부터 매달 같은 돈으로 샀다면(그달 첫 거래일 종가, 배당 제외): 2013년 9월 3일부터 지금까지 원금 아래로 내려간 적 없음, "
        f"2024-02-22 평가액 = 넣은 돈의 {r24:.2f}배, 2003-04-28·2009-03-10 에는 각각 -{(1 - F['m03'][0]) * 100:.0f}%·"
        f"-{(1 - F['m09'][0]) * 100:.0f}% (FRED 종가로 직접 계산)\n"
        "- 1989년 7월 말 세계 시가총액 10위: NTT, 일본흥업은행, 스미토모은행, 후지은행, 다이이치칸교은행, IBM, 미쓰비시은행, 엑슨, "
        "도쿄전력, 로열 더치 셸 → 일본 회사 7곳 (일본 내각부 자료, BusinessWeek 인용)\n"
        "- 1989년 10월 미쓰비시 부동산, 록펠러 센터를 가진 록펠러 그룹 지분 51%를 8억 4,600만 달러에 인수 (Christian Science Monitor 1989-11-01)\n"
        "- '도쿄 황궁 땅값이 캘리포니아 전체보다 비싸다'는 당시 신문에 실린 말일 뿐 근거가 확인된 계산은 아님 (Bloomberg 2019 등) — 영상에서도 '소문'으로 표시\n"
        f"- 일본 땅값 총액: 1986년 {LAND[0]:,}조 엔 → 1990년 {LAND[1]:,}조 엔 (일본 경제산업연구소 RIETI)\n"
        "- 일본은행 공정 할인율: 2.5%(1987-02-23) → 3.25%(1989-05-31) → 3.75%(1989-10-11) → 4.25%(1989-12-25) → "
        "5.25%(1990-03-20) → 6.0%(1990-08-30), 다섯 번 인상 (일본은행 통계). 첫 인상(1989년 5월)은 전임 스미타 총재 때\n"
        "- 미에노 야스시 총재 취임 1989-12-17, 8일 뒤 12-25 인상, 그 나흘 뒤 12-29 닛케이 꼭대기\n"
        "- 대장성 '토지 관련 융자 억제에 대하여' 통지 1990-03-27: 부동산 대출이 전체 대출보다 빨리 늘지 못하게 함 (총량 규제, 1991년 말 해제)\n"
        f"- 6대 도시 상업지 땅값: 1990년 9월 꼭대기 대비 2021년 9월 -{COMM_DROP}% (일본 내각부 월례 경제 지표)\n"
        "- 그림(모두 퍼블릭 도메인, 위키미디어 공용): 고이즈미 기시오 〈가부토초 증권거래소〉(1937), "
        "우타가와 히로시게 〈소토사쿠라다 벤케이보리〉(1856, 지금의 황궁 해자) / 지도: Natural Earth (퍼블릭 도메인)\n"
        "- 투자 권유가 아니며, 과거 수익이 미래를 보장하지 않습니다\n\n"
        "#일본버블 #닛케이 #일본주식 #경제사 #투자 #경제상식 #쇼츠"
    )
    return {"key": "japan", "file": "KR_paper_04_japan", "yt_title": yt_title, "desc": desc,
            "title": ["꼭대기에서 산 일본 주식", "본전까지 *34년 2개월*"],
            "images": {"kabuto": "assets/img/kabutocho_1937.jpg", "moat": "assets/img/hiroshige_moat.jpg"},
            "geo": "assets/geo/world.json", "beats": beats, "mood": "paper", "voice": VOICE, "tempo": TEMPO, "style": "collage"}


EPISODE = {"japan": japan}
