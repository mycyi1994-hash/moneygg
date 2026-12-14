"""2편 · 1929 대공황 — "꼭대기에서 산 미국 주식, 본전까지 25년" (그림체: 옛날 신문).

숫자·사실 근거 (설명란에도 적음):
  다우지수 일별 종가 (MeasuringWorth DJA, eps/data/crash1929_dow.csv = 주마다 마지막 종가 + 주요 날짜)
    1929.9.3 381.17(꼭대기) · 10.24 검은 목요일 299.47(-2.09%, 개장 직후 약 11% 폭락 — Federal Reserve History) ·
    10.28 260.64(-12.82%) · 10.29 230.07(-11.73%, 16,410,030주 = 1929.3.26 기록 8,246,740주의 두 배) ·
    11.13 198.69 → 1930.4.17 294.07(+48% 반등) → 1932.7.8 41.22(바닥) · 1937.3.10 194.40 → 1938.3.31 98.95 ·
    1954.11.23 382.74 (꼭대기를 처음 넘은 날 = 25년 81일)
  증권사 대출(NYSE 회원사 차입) 1929.9.30 85억 4,900만 달러 (NBER) · 은행 약 9,000곳 영업 정지 1930~33 (FDIC) ·
  통화량 1930 가을~1933 겨울 "30% 가까이" 감소 · 침체는 1929년 8월 시작 (NBER 경기 순환표) ·
  실업률 1929 3.2% → 1933 24.9% (BLS) · 버냉키 2002.11.8 연설 "You're right, we did it. We're very sorry." ·
  배당·물가 반영 시 1929 꼭대기 매수자도 1936년 말 본전 (Hulbert 뉴욕타임스 2009, Ibbotson 자료, Shiller 자료 계산) ·
  1932년 바닥 배당수익률 약 14% · 구두닦이 소년 일화는 1929년 기록 없음(가장 이른 인쇄 1957년) — Quote Investigator 2026
"""

from __future__ import annotations

import datetime as dt

from ..paper import pbeat
from ._kit import TEMPO, VOICE, I, points, series, year


def crash1929() -> dict:
    dow = series("crash1929_dow")
    d = dict(dow)
    peak, low, back = d["1929-09-03"], d["1932-07-08"], d["1954-11-23"]
    thu, tue = d["1929-10-24"], d["1929-10-29"]
    rally0, rally1 = d["1929-11-13"], d["1930-04-17"]
    top37, low38 = d["1937-03-10"], d["1938-03-31"]
    assert (peak, low, back) == (381.17, 41.22, 382.74)
    assert max(v for k, v in dow if k < "1954-11-23") == peak                        # 1954.11.23 전엔 꼭대기를 못 넘음
    assert next(k for k, v in dow if k > "1929-09-03" and v > peak) == "1954-11-23"
    days = (dt.date(1954, 11, 23) - dt.date(1954, 9, 3)).days                         # 25년 + 81일
    assert days == 81
    drop = 1 - low / peak
    assert round(drop * 100) == 89 and round(drop * 1000) == 892
    won = round(10_000_000 * low / peak, -4)                                          # 1천만 원 → 108만 원
    assert won == 1_080_000
    need = peak / low                                                                 # 본전까지 9.2배 (+825%)
    assert round(need, 1) == 9.2 and round((need - 1) * 100) == 825
    assert round((rally1 / rally0 - 1) * 100) == 48 and round((1 - low / rally1) * 100) == 86
    assert round((1 - low38 / top37) * 100) == 49                                     # 1937~38 다시 반 토막
    vol_tue, vol_rec = 16_410_030, 8_246_740
    assert round(vol_tue / vol_rec, 1) == 2.0
    loans = 8_549_000_000
    assert round(loans / 1e8) == 85                                                   # 85억 달러
    assert round((thu / 305.85 - 1) * 100, 2) == -2.09 and round((tue / d["1929-10-28"] - 1) * 100, 2) == -11.73
    assert 2002 - 1929 == 73 and 1957 - 1929 == 28
    data = points(dow)
    up = [p for p in data if p[0] <= year("1929-09-03")]
    BOX = [150, 600, 975, 1250]
    XT = [[1929, "1929"], [1932, "1932"], [1942, "1942"], [1954, "1954"]]
    YT = [[100, "100"], [200, "200"], [300, "300"], [400, "400"]]
    xs = lambda yv: BOX[0] + (yv - 1928) / 28 * (BOX[2] - BOX[0])                   # noqa: E731  그래프 x (패널 좌표)
    ys = lambda v: BOX[3] - v / 420 * (BOX[3] - BOX[1])                               # noqa: E731
    y_peak, y_back = year("1929-09-03"), year("1954-11-23")

    beats = [
        # ---- 훅 (0~10초): 결론 숫자 쾅 → "함정 두 개"
        pbeat(4.6, "1929년 꼭대기에서 산 미국 주식,| 본전 찾는 데 *25년*이 걸렸습니다.",
              {"kind": "items", "items": [
                  I("photo", 0, img="crowd", x=290, y=870, w=360, h=470, rot=-0.05, caption="1929 월가", enter="big", **{"from": 1.2}),
                  I("text", 0, s="꼭대기에서 산 주식", x=770, y=590, size=56, font="serif", enter="big", **{"from": 1.3}),
                  I("num", 0, v=25, suf="년", x=770, y=850, size=240, color="#e0383c", enter="big", **{"from": 2.2}),
                  I("text", 0.6, s="본전까지 걸린 시간", x=770, y=970, size=46, font="hand", color="#7b7466"),
                  I("underline", "yrs", x=770, y=880, w=330),
                  I("stamp", "done", s="본전", x=820, y=1170, r=96, rot=-0.18),
              ]},
              hook=True, mus="hook", cue={"yrs": "25년이", "done": "걸렸습니다."}, shake=[(0.3, 1.0), ("done", 0.6)],
              quip=("done", "헐…", 0.5)),
        pbeat(4.4, "그런데 이 25년이라는 숫자엔| *함정이 두 개* 숨어 있습니다.",
              {"kind": "items", "bg": "cork", "trans": "page", "items": [
                  I("clip", 0.15, x=540, y=650, w=520, h=300, rot=0.02, mast="1929 → 1954", head="본전까지 25년", hs=66, enter="place"),
                  I("circle", "num", x=655, y=628, rx=108, ry=54, dt=0.1),
                  I("card", "trap", x=300, y=1080, w=300, h=180, rot=-0.06, s="함정 1 ?", size=58, font="hand", color="#e0383c", seed=21),
                  I("card", "trap", dt=0.3, x=780, y=1080, w=300, h=180, rot=0.05, s="함정 2 ?", size=58, font="hand", color="#e0383c", seed=22),
                  I("yarn", "hide", x=540, y=790, to=[300, 1000]),
                  I("yarn", "hide", dt=0.25, x=540, y=790, to=[780, 1000]),
              ]},
              hook=True, hook_cue="trap", cue={"num": "숫자엔", "trap": "함정이", "hide": "숨어"}),
        # ---- 배경: 1년 8개월 만에 거의 두 배 + 빚
        pbeat(4.6, "1920년대 말 미국은 주식 열풍이었죠.| 다우지수는 1년 8개월 만에 *거의 두 배*.",
              {"kind": "items", "group": "up", "trans": "slide", "items": [
                  I("chart", 0.2, t2="double", box=[170, 640, 940, 1220], data=up, xr=[1927.95, 1929.8], yr=[150, 420],
                    xt=[[1928, "1928"], [1929, "1929"]], yt=[[200, "200"], [300, "300"], [400, "400"]], label="다우지수",
                    tip={"dec": 0}, marks=[{"x": up[0][0], "label": f"{up[0][1]:.0f}", "dy": 56},
                                           {"x": y_peak, "label": f"{peak:.0f}", "dy": -54, "t": "double"}]),
                  I("text", "double", dt=0.2, s=f"×{peak / up[0][1]:.2f}", x=430, y=760, size=96, color="#e0383c", enter="slam", out="end"),
              ]},
              cue={"double": "거의"}),
        pbeat(4.6, f"그것도 *빚을 내서* 샀습니다.| 증권사가 빌려준 돈만 {round(loans / 1e8)}억 달러.",
              {"kind": "items", "group": "up", "items": [
                  I("sticker", "debt", s="빚투", x=540, y=1130, size=96, rot=-0.1),
                  I("card", "loan", x=360, y=820, w=460, h=290, rot=-0.03, seed=35, text=[]),
                  I("text", "loan", dt=0.1, s="증권사가 빌려준 돈", x=360, y=735, size=42, font="hand", color="#23365e"),
                  I("num", "loan", dt=0.3, v=round(loans / 1e8), v0=0, roll=0.8, suf="억 달러", x=360, y=850, size=88, color="#e0383c", enter="slam"),
                  I("text", "loan", dt=0.9, s="1929년 9월 30일", x=360, y=925, size=36, font="hand", color="#7b7466"),
                  I("icon", "loan", dt=0.5, name="bundle", x=830, y=1090, s=0.9, enter="place", hand="right", o={"label": "$", "n": 7}, w=260, h=180),
              ]},
              cue={"debt": "빚을", "loan": "증권사가"}, quip=("debt", "빚투?!", 0.4), react="shock"),
        # ---- 검은 목요일 · 검은 화요일
        pbeat(4.4, "1929년 10월 24일 목요일,| 장이 열리자마자 *11%가 폭락*합니다.",
              {"kind": "items", "trans": "flash", "film": 0.55, "items": [
                  I("text", 0.1, s="1929년 10월 24일 목요일", x=540, y=600, size=60, enter="type", cps=16),
                  I("icon", 0.3, name="ticker", x=300, y=990, s=1.3, enter="drop"),
                  I("crash1929_tape", 0.3, x=0, y=0, vals=[[peak, "9/3"], [thu, "10/24"]], sfx=False),
                  I("num", "drop", v=-11, suf="%", x=740, y=930, size=200, color="#e0383c", enter="slam"),
              ]},
              hook=True, hook_cue="drop", cue={"open": "열리자마자", "drop": "11%가"}, sfx=[{"cue": "open", "type": "bell3", "gain": 0.35}]),
        pbeat(4.2, "이날 거래량 약 1,300만 주.| 이른바 *검은 목요일*입니다.",
              {"kind": "items", "bg": "desk", "trans": "slide", "items": [
                  I("photo", 0.1, img="crowd", x=380, y=850, w=420, h=560, rot=-0.04, caption="증권거래소 앞 군중", enter="place", hand="left"),
                  I("speech", 0.9, s="팔아!\n팔아!", x=760, y=700, tail=[560, 820], shout=True, size=54),
                  I("sticker", "black", s="검은 목요일", x=760, y=1110, size=78, rot=-0.06),
              ]},
              cue={"black": "검은"}, shake=[("black", 0.6)]),
        pbeat(5.0, f"닷새 뒤 화요일엔 1,641만 주가 쏟아지며| 하루에 *{abs(tue / d['1929-10-28'] - 1) * 100:.1f}%* 또 무너졌죠.",
              {"kind": "items", "bg": "desk", "group": "tue", "trans": "drop", "items": [
                  I("photo", 0.1, img="nyt", x=540, y=900, w=640, h=530, rot=0.03, frame="none", enter="place", fx=0.5, fy=0.32, zoom=[1.35, 1.6]),
                  I("circle", "vol", x=540, y=760, rx=290, ry=90, color="#e0383c"),
                  I("sticker", "fall", s=f"-{abs(tue / d['1929-10-28'] - 1) * 100:.1f}%", x=820, y=1150, size=92),
              ]},
              cue={"vol": "1,641만", "fall": f"{abs(tue / d['1929-10-28'] - 1) * 100:.1f}%"}, react="shock"),
        # ---- 바닥까지 (한 그래프를 이어 그림)
        pbeat(4.6, f"그 뒤로 3년 가까이 미끄러져| 1932년 7월, 다우는 *{low:.0f}*.",
              {"kind": "items", "group": "chart", "trans": "burn", "burnAt": [0.15, 0.1], "items": [
                  I("chart", 0, t2="low", box=BOX, data=data, xr=[1928, 1956], yr=[0, 420], drawFrom=y_peak, drawTo=year("1932-07-08"),
                    xt=XT, yt=YT, tip={"dec": 0}, ease="linear",
                    marks=[{"x": y_peak, "label": f"꼭대기 {peak:.0f}", "dy": -50, "dx": 60}, {"x": year("1932-07-08"), "label": f"{low:.0f}", "dy": 60, "t": "low", "size": 52}]),
              ]},
              hook=True, hook_cue="low", cue={"low": f"{low:.0f}."}, cam=[(0.3, 330, 930, 1.35, 1.2)]),
        pbeat(4.8, f"꼭대기에서 *{round(drop * 100)}%*가 사라진 거죠.| 1천만 원이 {won // 10_000:.0f}만 원이 된 셈입니다.",
              {"kind": "items", "group": "chart", "items": [
                  I("stamp", "pct", s=f"-{round(drop * 100)}%", x=740, y=780, r=120, rot=-0.15, out="end"),
                  I("card", "won", x=720, y=1050, w=460, h=170, rot=0.03, seed=31, out="end", text=[
                      {"s": "1,000만 원", "y": -14, "size": 50, "font": "serif", "color": "#7b7466"},
                      {"s": f"→ {won // 10_000:.0f}만 원", "y": 52, "size": 62, "font": "serif", "color": "#e0383c"}]),
              ]},
              cue={"pct": f"{round(drop * 100)}%가", "won": "1천만"}, shake=[("pct", 0.7)], cam=[(0.0, 540, 910, 1.0, 0.8)]),
        pbeat(5.0, f"중간에 {round((rally1 / rally0 - 1) * 100)}% 반등도 있었지만, 그건 *덫*이었어요.| 거기서 또 {round((1 - low / rally1) * 100)}%가 빠졌으니까요.",
              {"kind": "items", "group": "chart", "items": [
                  I("chart", "trap", dur=0.01, box=BOX, data=data, xr=[1928, 1956], yr=[0, 420], drawFrom=year("1932-07-08"), drawTo=year("1932-07-08"),
                    xt=[], yt=[], pencil=False, marks=[
                        {"x": year("1930-04-17"), "label": f"반등 +{round((rally1 / rally0 - 1) * 100)}%", "dy": -56, "dx": 70, "t": "up"},
                        {"x": year("1932-07-08"), "label": f"다시 -{round((1 - low / rally1) * 100)}%", "dy": -100, "dx": 120, "t": "down"}]),
                  I("sticker", "trap", s="덫!", x=430, y=700, size=84, color="#e0383c", out="end"),
              ]},
              cue={"up": "반등도", "trap": "덫이었어요.", "down": "빠졌으니까요."}, quip=("trap", "속았다…", 0.6), react="sad"),
        pbeat(4.4, f"이렇게 {round(drop * 100)}% 빠지면, 본전까지는| *{need:.1f}배*로 올라야 합니다.",
              {"kind": "items", "group": "chart", "items": [
                  I("card", 0.1, x=700, y=880, w=470, h=300, rot=-0.03, seed=33, out="end", text=[{"s": "본전까지", "y": -96, "size": 44, "font": "hand"}]),
                  I("num", "need", v=need, v0=1, dec=1, roll=0.7, pre="×", x=700, y=900, size=160, color="#e0383c", enter="slam", out="end"),
                  I("text", "need", dt=0.7, s=f"(+{round((need - 1) * 100)}%)", x=700, y=990, size=52, font="serif", color="#7b7466", out="end"),
              ]},
              hook=True, hook_cue="need", cue={"need": f"{need:.1f}배로"}, quip=("need", f"{need:.0f}배?!", 0.6)),
        pbeat(5.6, f"다우가 다시 {peak:.0f}을 넘은 날은| *1954년 11월 23일*.| 25년 81일 만이었죠.",
              {"kind": "items", "group": "chart", "items": [
                  I("chart", 0.1, t2="day", box=BOX, data=data, xr=[1928, 1956], yr=[0, 420], drawFrom=year("1932-07-08"), drawTo=y_back,
                    xt=[], yt=[], tip={"dec": 0}, under=True, ref={"y": peak, "label": f"본전선 {peak:.0f}", "t": 0.1, "lx": 560},
                    marks=[{"x": y_back, "label": "1954.11.23", "dy": -40, "dx": -150, "t": "day", "lead": False}]),
                  I("span", "long", x=(xs(y_peak) + xs(y_back)) / 2, y=515, w=xs(y_back) - xs(y_peak), label="25년 81일", size=58),
              ]},
              hook=True, hook_cue="day", cue={"day": "1954년", "long": "25년"}, cam=[(0.2, 560, 910, 1.0, 1.2)]),
        # ---- 전설 하나 (구겨 버림)
        pbeat(5.6, "이 시절 유명한 이야기가 있죠.| 구두닦이 소년까지 주식 얘기를 하자| *케네디 대통령의 아버지가 다 팔았다*.",
              {"kind": "items", "trans": "page", "items": [
                  I("icon", 0.1, name="person", x=290, y=1060, s=1.05, enter="drop"),
                  I("text", 0.4, s="구두닦이 소년", x=290, y=1225, size=40, font="hand", color="#7b7466"),
                  I("speech", "boy", s="이 주식\n오른대요!", x=330, y=780, tail=[300, 940], size=50),
                  I("arrow", "sold", x=470, y=830, to=[650, 900], color="#e0383c"),
                  I("icon", "sold", name="person", x=790, y=1020, s=1.45, o={"hat": True, "tie": True}, enter="place", hand="right", w=260, h=330),
                  I("text", "sold", dt=0.5, s="조셉 케네디", x=790, y=1235, size=40, font="hand"),
                  I("sticker", "all", s="다 팔아!", x=790, y=690, size=82, rot=0.06),
              ]},
              cue={"boy": "구두닦이", "sold": "케네디", "all": "다"}),
        pbeat(4.6, "그런데 1929년 기록엔 이 이야기가 없습니다.| 처음 나온 건 *30년 가까이 뒤*였어요.",
              {"kind": "items", "trans": "crumple", "items": [
                  I("clip", 0.1, x=540, y=760, w=560, h=330, rot=-0.02, mast="1929년 신문", head="(기록 없음)", hs=64, enter="drop"),
                  I("text", "late", s="처음 인쇄 1957년", x=540, y=1050, size=64, font="serif", enter="type"),
                  I("stamp", "late", dt=1.0, s="전설", x=800, y=1180, r=96, rot=0.2),
              ]},
              hook=True, hook_cue="late", cue={"late": "30년"}, quip=("late", "지어낸 거야?", 0.9)),
        # ---- 함정 1: 범인은 주가가 아니라 은행
        pbeat(4.0, "첫 번째 함정.| *주가 폭락이 대공황을 만든 게 아닙니다*.",
              {"kind": "items", "dark": True, "trans": "tear", "items": [
                  I("text", 0.15, s="함정 1", x=540, y=600, size=78, font="hand", color="#f1eee4"),
                  I("text", 0.35, s="주가 폭락이", x=540, y=770, size=92, enter="wipe", w=900),
                  I("text", "not", s="대공황을 만든 게 아니다", x=540, y=900, size=84, color="#ffffff", enter="wipe", w=1000),
                  I("marker", "not", dt=0.5, x=540, y=930, w=840, color="#ff6b6b", width=10, ma=0.9),
                  I("circle", "not", dt=0.8, x=868, y=868, rx=125, ry=66, color="#ff6b6b", width=9),
              ]},
              hook=True, mus="drop", cue={"not": "대공황을"}, quip=("not", "뭐라고?", 0.9)),
        pbeat(4.6, "경기는 폭락 두 달 전에 이미 꺾였고,| 진짜 재앙은 *은행*이었어요.",
              {"kind": "items", "trans": "slide", "items": [
                  I("icon", 0.1, name="calendar", x=300, y=760, s=1.3, o={"top": "1929", "label": "8월"}, enter="pop"),
                  I("text", 0.5, s="침체 시작", x=300, y=930, size=48, font="hand"),
                  I("arrow", "bank", x=430, y=800, to=[650, 840], color="#e0383c"),
                  I("icon", "real", name="bank", x=770, y=880, s=1.2, o={"label": "BANK"}, enter="slam"),
                  I("stamp", "bank", s="범인", x=780, y=1150, r=96, rot=-0.12),
              ]},
              cue={"real": "진짜", "bank": "은행이었어요."}, mus="setup"),
        pbeat(5.6, "4년 동안 은행 약 9천 곳이 문을 닫았고,| 시중의 돈은 *30% 가까이* 줄어들었습니다.",
              {"kind": "items", "trans": "drop", "items": [
                  I("crash1929_banks", 0.1, x=330, y=900, cols=5, rows=4, gap=100, hl="close", sfx=False),
                  I("num", "close", v=9000, v0=0, roll=0.8, pre="약 ", suf="곳", x=760, y=700, size=96, color="#e0383c", enter="slam"),
                  I("text", "close", dt=0.4, s="문 닫은 은행 1930~33", x=760, y=770, size=38, font="hand", color="#7b7466"),
                  I("crash1929_money", "money", x=760, y=1080, k0=1.0, k1=0.7),
              ]},
              cue={"close": "9천", "money": "돈은"}, sfx=[{"cue": "close", "at": 0.04 * i, "type": "stamp", "gain": 0.25} for i in range(0, 20, 4)]),
        pbeat(6.0, "실업률은 3%에서 *25%*로.| 시카고엔 갱단 두목 알 카포네가 연| 무료 급식소 앞에 줄이 늘어섰죠.",
              {"kind": "items", "trans": "slide", "items": [
                  I("bar", 0.1, x=250, y=1140, w=110, h=40, color="#7b7466", val="3.2%", label="1929"),
                  I("bar", "rate", x=420, y=1140, w=110, h=320, color="#e0383c", val="24.9%", label="1933"),
                  I("photo", "capone", x=760, y=840, w=430, h=330, rot=0.04, img="soup", caption="1931 시카고", enter="place", hand="right"),
                  I("speech", "capone", dt=0.9, s="공짜 수프!", x=780, y=600, tail=[760, 700], size=46),
              ]},
              hook=True, hook_cue="rate", cue={"rate": "25%로.", "capone": "알"}, quip=("capone", "알 카포네?!", 0.6), react="shock"),
        pbeat(6.2, "그리고 73년 뒤인 2002년, 미 연준 이사 벤 버냉키가| 이렇게 사과합니다.| *맞아요, 우리가 그랬습니다. 정말 미안합니다.*",
              {"kind": "items", "bg": "desk", "trans": "page", "items": [
                  I("card", 0.1, x=540, y=840, w=880, h=430, rot=-0.01, lines=True, seed=41, enter="place", text=[]),
                  I("text", 0.4, s="2002년 11월 8일 · 버냉키 연설", x=540, y=700, size=40, font="serif", color="#7b7466", enter="type", cps=22),
                  I("text", "sorry", s="“맞아요, 우리가 그랬습니다.", x=540, y=820, size=58, color="#23365e", enter="type", cps=11),
                  I("text", "very", s="정말 미안합니다.”", x=540, y=910, size=64, color="#e0383c", enter="type", cps=9),
                  I("stamp", "very", dt=1.4, s="사과", x=820, y=1110, r=92, rot=0.15),
              ]},
              hook=True, hook_cue="sorry", cue={"sorry": "맞아요,", "very": "정말"}, quip=("very", "중앙은행이?!", 1.0)),
        # ---- 함정 2: 25년은 가격만 센 숫자
        pbeat(4.2, "두 번째 함정.| *25년은 주가만 센 숫자*입니다.",
              {"kind": "items", "dark": True, "trans": "tear", "items": [
                  I("text", 0.15, s="함정 2", x=540, y=600, size=78, font="hand", color="#f1eee4"),
                  I("text", "only", s="25년은", x=540, y=780, size=110, color="#ffffff", enter="wipe", w=700),
                  I("text", "only", dt=0.4, s="주가만 센 숫자", x=540, y=920, size=92, enter="wipe", w=900),
                  I("circle", "price", x=372, y=890, rx=140, ry=64, color="#ff6b6b", width=9),
              ]},
              hook=True, mus="stop", cue={"only": "25년은", "price": "주가만"}),
        pbeat(5.2, "1932년 바닥에선 배당이 주가의 *14%*나 됐고,| 물가도 크게 떨어졌죠.",
              {"kind": "items", "trans": "slide", "items": [
                  I("icon", 0.1, name="moneybag", x=300, y=820, s=1.2, o={"sym": "$"}, enter="drop"),
                  I("num", "div", v=14, suf="%", pre="배당 ", x=700, y=780, size=120, color="#e0383c", enter="slam"),
                  I("text", "div", dt=0.5, s="1932년 바닥 · 주가 대비", x=700, y=860, size=38, font="hand", color="#7b7466"),
                  I("icon", "cheap", name="bread", x=560, y=1110, s=0.9, enter="pop"),
                  I("icon", "cheap", dt=0.15, name="arrowDown", x=780, y=1100, s=0.6, enter="pop"),
                  I("text", "cheap", dt=0.4, s="물가 ↓", x=900, y=1000, size=48, font="hand", color="#e0383c"),
              ]},
              mus="build2", cue={"div": "배당이", "cheap": "물가도"}),
        pbeat(5.4, "배당과 물가까지 따지면,| 꼭대기에서 산 사람도 *약 7년 만에*| 본전을 찾았습니다.",
              {"kind": "items", "trans": "zoom", "items": [
                  I("num", 0.1, v=25, suf="년", x=280, y=850, size=150, color="#7b7466", enter="pop"),
                  I("line", "seven", pts=[[160, 810], [400, 880]], color="#e0383c", width=12, dur=0.3),
                  I("arrow", "seven", dt=0.3, x=430, y=830, to=[560, 830], color="#e0383c"),
                  I("text", "seven", dt=0.45, s="약", x=640, y=780, size=64, color="#e0383c"),
                  I("num", "seven", dt=0.5, v=7, suf="년", x=820, y=870, size=200, color="#e0383c", enter="slam"),
                  I("text", "found", s="1936년 말 본전 (배당·물가 반영)", x=560, y=1060, size=40, font="hand"),
              ]},
              hook=True, hook_cue="seven", mus_extra=[("drop", "seven")], cue={"seven": "7년", "found": "본전을"},
              quip=("seven", "7년?!", 0.6), react="happy"),
        pbeat(4.0, f"물론 1937년에 다시 *반 토막*이 나긴 했지만요.",
              {"kind": "items", "trans": "slide", "items": [
                  I("chart", 0.1, t2="half", box=[200, 640, 900, 1180], data=[p for p in data if 1936.5 <= p[0] <= 1938.4], xr=[1936.5, 1938.4], yr=[60, 220],
                    xt=[[1937, "1937"], [1938, "1938"]], yt=[[100, "100"], [200, "200"]], tip={"dec": 0}, label="다우지수 1937~38"),
                  I("stamp", "half", s=f"-{round((1 - low38 / top37) * 100)}%", x=700, y=760, r=100, rot=0.15),
              ]},
              cue={"half": "반"}, react="sad"),
        pbeat(4.6, "결국 25년은 가장 비싼 날 한 번에 사서,| *가격만 본* 숫자인 셈이죠.",
              {"kind": "items", "trans": "drop", "items": [
                  I("clip", 0.1, x=540, y=780, w=560, h=330, rot=0.02, mast="1929 → 1954", head="본전까지 25년", hs=66),
                  I("circle", "once", x=655, y=736, rx=108, ry=54, color="#e0383c"),
                  I("note", "price", x=780, y=1120, w=300, h=180, rot=-0.06, s="가격만!", size=60, color="#e0383c"),
              ]},
              mus="setup", cue={"once": "가장", "price": "가격만"}),
        pbeat(5.6, "대공황의 진짜 범인은 뭘까요?| *A는 주가 폭락, B는 은행과 중앙은행*.| 댓글로 골라 주세요!",
              {"kind": "ab", "trans": "drop", "q": "대공황 진짜 범인은?", "a": "주가\n폭락", "b": "은행과\n중앙은행", "foot": "댓글로 A, B 골라 주세요!"},
              mus="outro", react="point", cue={"a": "A는", "b": "B는", "foot": "댓글로"}),
    ]
    yt_title = "1929년 꼭대기에서 산 미국 주식 본전까지 25년, 이 숫자의 함정 2가지"
    desc = (
        f"1929년 9월 꼭대기(다우 {peak:.2f})에서 산 미국 주식은 1932년 {low:.2f}까지 {round(drop * 100)}% 떨어졌고, "
        f"다시 꼭대기를 넘은 날은 1954년 11월 23일, 25년 81일 뒤였습니다. 그런데 이 25년에는 함정이 두 개 있습니다. "
        "대공황을 키운 건 주가 폭락보다 은행 위기였고(미국 중앙은행 버냉키 2002년 사과), "
        "배당과 물가까지 따지면 꼭대기에서 산 사람도 1936년 말쯤 본전을 찾았습니다.\n\n"
        "대공황 진짜 범인, A 주가 폭락 vs B 은행과 중앙은행? 댓글로 골라 주세요.\n\n"
        "자료 (확인한 숫자)\n"
        f"- 다우지수 종가: 1929.9.3 {peak:.2f}(꼭대기), 1932.7.8 {low:.2f}(바닥), 1954.11.23 {back:.2f}(꼭대기를 처음 넘은 날) — MeasuringWorth DJA 일별 자료, Federal Reserve History\n"
        f"- 1929.10.24 검은 목요일: 개장 직후 약 11% 폭락, 종가 {thu:.2f}(-2.09%), 거래량 약 1,300만 주 (Federal Reserve History)\n"
        f"- 1929.10.29: 종가 {tue:.2f}(-11.73%), 거래량 16,410,030주 = 1929.3.26 기록(8,246,740주)의 약 두 배\n"
        f"- 1929.11.13 {rally0:.2f} → 1930.4.17 {rally1:.2f}(+48%) → 1932.7.8 {low:.2f}(-86%)\n"
        "- 증권사 대출(NYSE 회원사 차입) 1929.9.30 85억 4,900만 달러 (NBER)\n"
        "- 침체 시작 1929년 8월 (NBER 경기 순환표), 은행 약 9,000곳 영업 정지 1930~33 (FDIC), "
        "통화량 1930년 가을~1933년 겨울 30% 가까이 감소 (Federal Reserve History)\n"
        "- 실업률 1929년 3.2% → 1933년 24.9% (미국 노동통계국 추정치)\n"
        "- 벤 버냉키(당시 연준 이사) 2002.11.8 연설: \"You're right, we did it. We're very sorry.\" (federalreserve.gov)\n"
        "- 배당 재투자·물가 반영 시 1929 꼭대기 매수자도 1936년 말 본전: Mark Hulbert, 뉴욕타임스 2009.4.26 · Ibbotson 자료 · Shiller 자료로 계산\n"
        "  (1932년 바닥 배당수익률 약 14%, 1936년 말 물가는 1929년보다 약 19% 낮음. 다만 1937~38년 다우가 다시 49% 하락)\n"
        "- 구두닦이 소년·케네디 일화: 1929년 기록 없음, 가장 이른 인쇄는 1957년 (Quote Investigator, 로버트 실러)\n"
        "- 1천만 원 → 108만 원, 본전까지 9.2배(+825%)는 위 종가로 계산한 값입니다\n"
        "- 사진(모두 퍼블릭 도메인, 위키미디어 공용): 1929년 10월 뉴욕 증권거래소 앞 군중, 뉴욕타임스 1929.10.30 1면, "
        "1931년 시카고 무료 급식소 앞 실업자 행렬(미국 국립문서보관소)\n\n"
        "#대공황 #경제사 #주식 #폭락 #경제상식 #쇼츠"
    )
    return {"key": "crash1929", "file": "KR_paper_02_crash1929", "yt_title": yt_title, "desc": desc,
            "title": ["1929년 꼭대기 산 주식", "본전까지 *25년*의 함정"],
            "images": {"crowd": "assets/img/nyse_crowd_1929.jpg", "nyt": "assets/img/nyt_19291030.jpg",
                       "soup": "assets/img/soup_kitchen_1931.jpg"},
            "beats": beats, "mood": "paper", "voice": VOICE, "tempo": TEMPO, "style": "news"}


EPISODE = {"crash1929": crash1929}
