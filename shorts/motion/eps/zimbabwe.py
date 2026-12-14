"""6편: 짐바브웨 100조 달러 (리소 인쇄 그림체).

숫자·사실 근거 (설명란에도 적음, 2026-10-19 확인):
  지폐 Z$100,000,000,000,000 = 10^14 (0이 14개), 2009.1.16 발행, 1월 15일 관보(SI 3/2009) 표지 가격 $1 900 000 000
  (관보 원본 PDF), 최고 액면이었던 기간 1.16~2.2 = 17일 (위키백과 Zimbabwean one hundred trillion dollar note)
  2008년 11월 중순 월 796억 %, 물가가 24.7시간마다 두 배 — 역사상 2위 (1위 1946 헝가리 15.0시간), 전년 대비 897해 %
  (8.97×10^22 %, 2008.11.14) — 행키·크루스 초인플레이션 표 (케이토 연구소)
  0 지우기: 2006.8.1 3개 · 2008.8.1 10개 · 2009.2.2 12개 = 25개 (2009년 1달러 = 1980년 10^25 달러)
  1980년 Z$1 = US$1.47 (위키백과) · 1997.11.14 '검은 금요일' 하루 71.5% 폭락(참전 용사 예산 외 지급 뒤, 메일앤가디언)
  2000.2 농장 몰수 시작, 담배 2억 3,700만 kg(2000) → 4,800만 kg(2008) (위키백과 Land reform in Zimbabwe)
  IMF: 2000~07 GDP 40% 감소, 초인플레이션은 중앙은행(RBZ)의 '준재정 활동'을 돈을 찍어 메운 탓
  2009.4.12 짐바브웨 달러 사용 중지(VOA) · 2015.6.15~9.30 지폐 Z$250조 = US$1 → 100조 지폐 = 40센트(비즈니스테크)
  수집가: 2016년 최대 57달러(가디언) = 40센트의 142배 · 발행 첫날 약 30달러(BBC, 매체마다 다름)
  2019년 다시 꺼낸 짐바브웨 달러 2024.4.5 US$1 = Z$30,000 → 금 담보 ZiG, 2024.9 42.55% 평가절하 (위키백과 Zimbabwean ZiG)
"""

from __future__ import annotations

import datetime as dt

from ..paper import _merc, pbeat
from ._kit import TEMPO, VOICE, I

RED, PINK, INK, GRAY = "#e0383c", "#c64b5f", "#23365e", "#7b7466"
PROJ = {"lon0": 25.0, "lat0": -10.0, "kx": 9.0}            # 아프리카 남부가 패널 가운데


def zimbabwe() -> dict:
    note = 10 ** 14
    zeros = len(str(note)) - 1                                 # 14
    cuts = {2006: 3, 2008: 10, 2009: 12}
    total_cut = sum(cuts.values())                             # 25
    month_pct, yoy_pct = 79.6e9, 8.97e22                       # 월 796억 % · 전년 대비 897해 %
    month_x = 1 + month_pct / 100                              # 한 달에 약 7.96억 배
    hae = yoy_pct / 1e20                                       # 1해 = 10^20
    days = (dt.date(2009, 2, 2) - dt.date(2009, 1, 16)).days   # 최고 액면 17일
    gazette = 1_900_000_000
    buyback = note / 250e12                                    # 2015년 정부 환매: Z$250조 = US$1
    collector, day_one = 57, 30
    times = int(collector / buyback)                           # 142배
    tob0, tob1 = 237, 48                                       # 백만 kg
    yoy_digits = f"{897 * 10 ** 20:,}"                          # 8.97×10^22 를 정수로 (소수 오차 없이)
    old = f"{10 ** total_cut:,}"                               # 2009년 1달러 = 1980년 돈 (1 뒤에 0이 25개)
    assert zeros == 14 and total_cut == 25 and days == 17 and gazette == 19 * 10 ** 8
    assert round(month_x / 1e8) == 8 and round(hae) == 897
    assert yoy_digits.replace(",", "") == "897" + "0" * 20 and abs(897 * 10 ** 20 - yoy_pct) / yoy_pct < 1e-9
    assert abs(buyback - 0.4) < 1e-12 and times == 142 and round(tob0 / tob1) == 5
    assert old.replace(",", "") == "1" + "0" * 25
    zw = _merc(29.8, -19.0, PROJ)
    kn = {3: "세", 10: "열", 12: "열두", 14: "열네", 25: "스물다섯"}      # 말할 때 '개'는 고유어 수 (Typecast 가 자연스럽게 읽도록)
    assert set(kn) == {zeros, total_cut, *cuts.values()}

    beats = [
        # ---- 훅 (0~10초): 0이 14개 쾅 → 두 번 뒤집힘 → 24.7시간마다 두 배
        pbeat(3.6, f"0이 무려 *{kn[zeros]} 개*.| 짐바브웨의 *100조 달러* 지폐입니다.",
              {"kind": "zimbabwe_hook", "top": "짐바브웨, 2009년", "big": "100조 달러"},
              hook=True, mus="hook", cue={"zero": kn[zeros], "note": "100조"}, shake=[(0.3, 1.0), ("note", 0.8)],
              sfx=[{"at": 0.28, "type": "slap", "gain": 0.55}, {"cue": "zero", "type": "roll", "dur": 0.85, "gain": 0.32},
                   {"cue": "zero", "type": "pop", "gain": 0.3}, {"cue": "note", "type": "stamp", "gain": 0.6}]),
        pbeat(3.2, "그런데 이 지폐의 운명은| 마지막에 *두 번 뒤집힙니다*.",
              {"kind": "zimbabwe_flip", "head": "이 지폐의 운명은…", "t1": "반전 1", "t2": "반전 2"},
              hook=True, hook_cue="flip", mus="setup", cue={"flip": "두"}, quip=("flip", "두 번이나?!", 0.3),
              sfx=[{"cue": "flip", "type": "whoosh", "dur": 0.28, "gain": 0.35}, {"cue": "flip", "at": 0.4, "type": "whoosh", "dur": 0.28, "gain": 0.35},
                   {"cue": "flip", "at": 0.22, "type": "slap", "gain": 0.45}, {"cue": "flip", "at": 0.62, "type": "slap", "gain": 0.45}]),
        pbeat(4.2, "2008년 11월, 이 나라 물가는| *24.7시간마다 두 배*로 뛰었습니다.",
              {"kind": "zimbabwe_double", "trans": "drop", "date": "2008년 11월", "tag": "물건값", "big": "24.7시간마다 ×2"},
              hook=True, hook_cue="dbl", mus="build1", cue={"date": "2008년", "dbl": "24.7시간마다"},
              sfx=[{"cue": "date", "at": 0.1, "type": "type", "dur": 0.8, "gain": 0.3}, {"cue": "dbl", "type": "stamp", "gain": 0.5}]
              + [{"cue": "dbl", "at": 0.3 * i, "type": "pop", "gain": 0.22} for i in range(8)]),
        pbeat(4.6, f"한 달이면 *{round(month_x / 1e8)}억 배* 가까이,| 1년으로 치면 무려 *{round(hae)}해 퍼센트*.",
              {"kind": "items", "items": [
                  I("card", 0.05, x=290, y=760, w=430, h=380, rot=-0.04, seed=11, text=[{"s": "한 달이면", "y": -120, "size": 52}]),
                  I("text", "eok", s=f"×{round(month_x / 1e8)}억", x=290, y=810, size=130, color=RED, enter="slam"),
                  I("text", "eok", dt=0.3, s="배 가까이", x=290, y=900, size=50, font="hand", color=INK),
                  I("card", "year", x=790, y=760, w=430, h=380, rot=0.04, seed=12, text=[{"s": "1년이면", "y": -120, "size": 52}]),
                  I("text", "hae", s=f"{round(hae)}해 %", x=790, y=820, size=112, color=RED, enter="slam"),
                  I("text", "hae", dt=0.4, s=f"{yoy_digits} %", x=540, y=1115, size=44, enter="type", cps=36, color=INK),
                  I("marker", "hae", dt=1.4, x=540, y=1104, w=820, z=-1),
                  I("sticker", "hae", dt=1.5, s="0이 20개!", x=640, y=1235, size=64, rot=-0.06),
              ]},
              cue={"eok": f"{round(month_x / 1e8)}억", "year": "1년으로", "hae": f"{round(hae)}해"}, shake=[("eok", 0.6), ("hae", 0.7)]),
        pbeat(4.6, "역사상 *두 번째*로 빠른 속도였죠.| 1등은 1946년 헝가리, 열다섯 시간마다 두 배.",
              {"kind": "items", "trans": "zoom", "items": [
                  I("text", 0.1, s="물가가 두 배 되는 시간", x=540, y=560, size=52, font="hand", color=GRAY),
                  I("card", "second", x=310, y=930, w=400, h=420, rot=-0.03, seed=21, text=[
                      {"s": "2위", "y": -130, "size": 70, "font": "serif", "color": PINK}, {"s": "짐바브웨 2008", "y": -40, "size": 46},
                      {"s": "24.7시간", "y": 80, "size": 76, "font": "serif", "color": RED}]),
                  I("icon", "second", dt=0.25, name="medal", x=175, y=700, s=0.55, o={"label": "2", "fill": "#c0c4cc", "size": 40}),
                  I("card", "hun", x=760, y=880, w=400, h=520, rot=0.03, seed=22, text=[
                      {"s": "1위", "y": -170, "size": 70, "font": "serif", "color": INK}, {"s": "헝가리 1946", "y": -70, "size": 46},
                      {"s": "15시간", "y": 60, "size": 76, "font": "serif", "color": INK}]),
                  I("icon", "hun", dt=0.25, name="medal", x=900, y=610, s=0.6, o={"label": "1", "size": 40}),
              ]},
              cue={"second": "두", "hun": "1등은"}, quip=("hun", "2등이라니…", 0.7)),
        # ---- 배경: 지도 → 1980년엔 미국 달러보다 비쌌다 → 검은 금요일 → 농장 → 돈 찍기
        pbeat(5.6, "무대는 아프리카 남쪽의 짐바브웨.| 1980년 처음 나온 이 나라 돈은| 원래 *미국 달러보다 비쌌습니다*.",
              {"kind": "items", "trans": "drop", "items": [
                  I("map", 0, proj=PROJ, hi=[{"iso": "ZWE", "t": "zw", "color": PINK}],
                    pins=[{"lon": 29.8, "lat": -19.0, "t": "zw", "label": "짐바브웨", "size": 46}],
                    labels=[{"s": "아프리카", "lon": 18.0, "lat": 8.0, "size": 70, "t": 0}]),
                  I("tag", "pricier", x=zw[0] + 70, y=zw[1] - 230, label="Z$1 = US$1.47", w=300, h=86, size=38),
                  I("text", "y80", s="1980년", x=zw[0] - 120, y=zw[1] - 150, size=44, font="hand", color=INK),
              ]},
              hook=True, hook_cue="pricier", mus="setup", cue={"zw": "짐바브웨.", "y80": "1980년", "pricier": "미국"},
              cam=[("zw", zw[0] + 20, zw[1] - 90, 1.7, 1.0)]),
        pbeat(5.4, "그런데 1997년 11월 14일, '검은 금요일'.| 짐바브웨 달러는 *하루 만에 71.5%*가| 날아갔습니다.",
              {"kind": "items", "trans": "page", "items": [
                  I("clip", "date", x=540, y=670, w=760, h=380, rot=-0.02, seed=31, mast="1997년 11월 14일 금요일", ms=38,
                    head="검은 금요일", hs=78, hc=RED, enter="place", hand="right"),
                  I("circle", "bf", x=540, y=615, rx=240, ry=62),
                  I("bar", "day", x=330, y=1255, w=150, h=300, color="#8fa9b8", label="전날", val="100"),
                  I("bar", "day", dt=0.5, x=560, y=1255, w=150, h=86, color=RED, label="다음 날", val="28.5"),
                  I("arrow", "day", dt=0.5, x=410, y=930, to=[540, 1120], color=RED),
                  I("icon", "bf", dt=0.3, name="calendar", x=800, y=1150, s=1.0, o={"top": "금요일", "label": "14"}),
                  I("stamp", "day", dt=0.9, s="71.5%", x=800, y=930, r=105, rot=-0.15),
              ]},
              hook=True, hook_cue="day", mus="build1", cue={"date": "1997년", "bf": "'검은", "day": "하루"}),
        pbeat(4.0, "참전 용사들에게| 예산에도 없던 돈을 주기로 한 직후였죠.",
              {"kind": "items", "items": (
                  [I("icon", "vet", dt=0.12 * i, name="person", x=230 + i * 150, y=1130, s=0.85, o={"fill": "rgba(95,138,75,0.45)"}) for i in range(3)]
                  + [I("icon", "vet", dt=0.45 + 0.15 * i, name="envelope", x=230 + i * 150, y=930, s=0.5, enter="drop") for i in range(3)]
                  + [I("card", "money", x=780, y=740, w=380, h=320, rot=0.04, lines=True, seed=41, text=[
                      {"s": "정부 예산", "y": -90, "size": 54, "font": "serif"}, {"s": "참전 용사 지급", "y": 10, "size": 44},
                      {"s": "없음", "y": 100, "size": 60, "color": RED}]),
                     I("stamp", "money", dt=0.7, s="예산 밖", x=840, y=1075, r=96, rot=-0.2),
                     I("text", 0.1, s="1997년", x=300, y=600, size=60, font="hand", color=GRAY)])},
              cue={"vet": "참전", "money": "예산에도"}),
        pbeat(4.6, "2000년엔 농장 몰수가 시작됐고,| 담배 생산은 8년 만에 *약 5분의 1*로 줄었습니다.",
              {"kind": "items", "trans": "slide", "items": [
                  I("card", "farm", x=310, y=620, w=420, h=190, rot=-0.04, seed=51, text=[
                      {"s": "2000년", "y": -24, "size": 46}, {"s": "농장 몰수 시작", "y": 52, "size": 50, "font": "serif", "color": RED}]),
                  I("stamp", "farm", dt=0.5, s="몰수", x=560, y=560, r=70, rot=0.2),
                  I("bar", "tob", x=360, y=1250, w=170, h=320, color="#7fa35a", label="2000년", val="2억 3,700만 kg", vs=40),
                  I("bar", "t1", x=700, y=1250, w=170, h=round(320 * tob1 / tob0), color="#7fa35a", label="2008년", val="4,800만 kg", vs=40),
                  I("icon", "tob", dt=0.3, name="zim_leaf", x=360, y=800, s=0.55),
                  I("icon", "t1", dt=0.3, name="zim_leaf", x=700, y=1060, s=0.3),
                  I("stamp", "t1", dt=0.5, s="5분의 1", x=780, y=800, r=108, rot=-0.12),
              ]},
              hook=True, hook_cue="t1", cue={"farm": "농장", "tob": "담배", "t1": "약"}),
        pbeat(5.2, "경제는 7년 새 40% 쪼그라들었고,| 모자란 돈은 중앙은행이| *돈을 찍어서* 메웠습니다.",
              {"kind": "items", "items": [
                  I("card", 0.05, x=400, y=590, w=560, h=170, rot=-0.02, seed=61, text=[
                      {"s": "경제 규모", "y": -22, "size": 48}, {"s": "2000→2007년", "y": 44, "size": 44}]),
                  I("icon", 0.4, name="chart", x=800, y=600, s=0.9, o={"down": True}),
                  I("text", "gdp", s="40%↓", x=800, y=760, size=84, color=RED, enter="slam"),
                  I("icon", "lack", name="bank", x=250, y=1060, s=1.0, o={"label": "중앙은행", "size": 34}),
                  I("arrow", "print", x=380, y=1000, to=[470, 980], bend=-0.3),
                  I("icon", "print", name="zim_press", x=650, y=1010, s=0.95, enter="slam"),
                  I("speech", "print", dt=0.6, s="철컥! 철컥!", x=560, y=790, tail=[630, 880], shout=True, size=46),
              ]},
              cue={"gdp": "40%", "lack": "모자란", "print": "돈을"}),
        # ---- 0을 지우다: 3개 → 10개 → 12개 = 25개
        pbeat(6.4, f"물가를 못 잡자 정부는 0을 지우기 시작했습니다.| 2006년에 {kn[cuts[2006]]} 개, 2008년엔 {kn[cuts[2008]]} 개,| 2009년엔 *{kn[cuts[2009]]} 개*.",
              {"kind": "zimbabwe_cut", "group": "cut", "trans": "tear", "phase": 0, "head": "0을 싹둑"},
              hook=True, hook_cue="y09", mus="build1", cue={"cut": "0을", "y06": "2006년에", "y08": "2008년엔", "y09": "2009년엔"},
              sfx=[{"cue": c, "type": "crunch", "gain": 0.55} for c in ("y06", "y08", "y09")]
              + [{"cue": c, "at": 0.25, "type": "poof", "gain": 0.25} for c in ("y06", "y08", "y09")]
              + [{"cue": c, "at": -0.02, "type": "slap", "gain": 0.35} for c in ("y06", "y08", "y09")]),
        pbeat(5.4, f"모두 *{kn[total_cut]} 개*.| 2009년의 1달러는 1980년 돈으로 치면| 1 뒤에 0이 {kn[total_cut]} 개 붙는 돈이죠.",
              {"kind": "zimbabwe_cut", "group": "cut", "phase": 1, "stamp": f"0×{total_cut}",
               "l1": "2009년 1달러 = 1980년 돈으로", "l2": f"{old}달러"},
              cue={"tot": kn[total_cut], "y80": "1980년"}, shake=[("tot", 0.8)],
              sfx=[{"cue": "tot", "type": "stamp", "gain": 0.6}, {"cue": "y80", "at": 0.1, "type": "type", "dur": 1.3, "gain": 0.3}]),
        # ---- 지폐 등장 → 관보 19억 → 17일 → 사용 중지
        pbeat(4.4, "100조 달러 지폐는 바로 그 무렵,| 2009년 1월 16일에 나왔습니다.",
              {"kind": "items", "trans": "drop", "bg": "desk", "items": [
                  I("icon", "note", name="zim_note", x=540, y=760, s=1.3, w=520, h=250, enter="place", hand="bottom"),
                  I("card", "date", x=700, y=1120, w=440, h=150, rot=0.03, seed=71),
                  I("text", "date", dt=0.15, s="2009. 1. 16", x=700, y=1142, size=64, enter="type", cps=11, color=INK),
              ]},
              mus="setup", cue={"note": "100조", "date": "2009년"}),
        pbeat(5.6, f"재밌는 건 이 지폐를 허가한 관보,| 정부 공식 문서 한 부 값이| *19억 짐바브웨 달러*였다는 겁니다.",
              {"kind": "items", "trans": "slide", "bg": "desk", "items": [
                  I("icon", "gaz", name="zim_gazette", x=540, y=850, s=0.95, w=640, h=820, enter="place", hand="left"),
                  I("circle", "price", x=540 + 168 * 0.95, y=850 - 296 * 0.95, rx=150, ry=62),
                  I("sticker", "price", dt=0.35, s="19억 달러!", x=560, y=812, size=88, rot=-0.08),
              ]},
              hook=True, hook_cue="price", cue={"gaz": "관보,", "price": "19억"},
              cam=[("price", 540 + 168 * 0.95 - 60, 850 - 296 * 0.95 + 120, 1.35, 0.6)]),
        pbeat(4.4, f"게다가 이 지폐가 가장 큰 돈이었던 기간은| *딱 {days}일*이었습니다.",
              {"kind": "items", "trans": "zoom", "items": [
                  I("icon", 0.1, name="calendar", x=290, y=790, s=1.4, o={"top": "2009년 1월", "label": "16"}),
                  I("icon", "days", name="calendar", x=790, y=790, s=1.4, o={"top": "2009년 2월", "label": "2"}),
                  I("span", "days", dt=0.15, x=540, y=1050, w=520, label=f"{days}일"),
                  I("note", 0.3, x=540, y=560, w=560, h=110, rot=-0.02, text=[{"s": "그다음엔 0을 12개 지움", "size": 44}]),
                  I("stamp", "days", dt=0.8, s=f"{days}일", x=560, y=1230, r=92, rot=-0.12),
              ]},
              cue={"days": "딱"}),
        pbeat(4.4, "그리고 2009년 4월,| 짐바브웨는 *자기 나라 돈 사용을 멈췄습니다*.",
              {"kind": "items", "items": [
                  I("icon", 0.1, name="zim_note", x=540, y=800, s=1.25),
                  I("stamp", "stop", s="중지", x=640, y=820, r=130, rot=-0.18),
                  I("text", "apr", s="2009년 4월", x=540, y=560, size=60, font="hand", color=GRAY),
              ] + [I("icon", "stop", dt=0.6 + 0.15 * i, name="coin", x=300 + 240 * i, y=1170, s=0.8, o={"sym": "$"}, enter="drop") for i in range(3)]},
              mus="stop", react="sad", cue={"apr": "2009년", "stop": "자기"}),
        # ---- 반전 1: 돈으로는 휴지, 기념품으론 보물 (30달러 → 40센트 → 57달러 = 142배)
        pbeat(4.0, "첫 번째 반전.| 휴지가 된 이 돈이 *보물*이 됩니다.",
              {"kind": "zimbabwe_chapter", "dark": True, "trans": "crumple", "kicker": "반전 1", "head": "돈으로는 휴지",
               "head2": "기념품으론 보물", "word": "보물", "icon": "zim_note", "is": 0.75},
              hook=True, hook_cue="word", mus="drop", cue={"reveal": "휴지가", "word": "보물이"}, shake=[("word", 0.7)],
              sfx=[{"cue": "reveal", "type": "chalk", "gain": 0.4}, {"cue": "word", "type": "scribble", "gain": 0.45}]),
        pbeat(6.0, f"발행 첫날, 이 지폐는 약 {day_one}달러.| 2015년 정부가 옛 돈을 거둬들일 땐| 한 장에 *{round(buyback * 100)}센트*였죠.",
              {"kind": "items", "group": "val", "items": [
                  I("text", 0.1, s="100조 달러 지폐 한 장의 값", x=540, y=560, size=52, font="hand", color=GRAY),
                  I("bar", "d1", x=300, y=1180, w=170, h=round(300 * day_one / collector), color="#8fa9b8", label="2009 첫날", ls=38, val=f"약 {day_one}달러", vs=44),
                  I("note", "y15", x=500, y=760, w=420, h=130, rot=0.04, text=[{"s": "250조 달러 = 1달러", "size": 44}]),
                  I("bar", "c40", x=560, y=1180, w=170, h=6, color=RED, label="2015 정부", ls=38, val=f"{round(buyback * 100)}센트", vs=44),
                  I("sticker", "c40", dt=0.4, s="40¢", x=560, y=1000, size=78, rot=-0.1),
              ]},
              mus="setup", cue={"d1": "발행", "y15": "2015년", "c40": f"{round(buyback * 100)}센트였죠."}),
        pbeat(5.4, f"그런데 2016년 수집가들은| 최대 *{collector}달러*를 냈습니다.| 정부가 쳐준 값의 *{times}배*죠.",
              {"kind": "items", "group": "val", "items": [
                  I("bar", "p57", x=820, y=1180, w=170, h=300, color=PINK, label="2016 수집가", ls=38, val=f"{collector}달러", vs=48),
                  I("stamp", "x142", s=f"×{times}", x=840, y=660, r=112, rot=-0.12),
              ]},
              hook=True, hook_cue="x142", mus="build2", mus_extra=[("drop", "x142")],
              cue={"col": "수집가들은", "p57": f"{collector}달러를", "x142": f"{times}배죠."}, shake=[("x142", 0.9)]),
        pbeat(3.8, "돈으로 쓸 때보다| *기념품일 때* 더 비싸진 셈이죠.",
              {"kind": "items", "trans": "slide", "items": [
                  I("icon", "souv", name="zim_frame", x=540, y=820, s=1.05, w=660, h=380, enter="place", hand="bottom", o={"plate": f"2016 · {collector}달러"}),
                  I("text", 0.1, s="돈 < 기념품", x=540, y=560, size=72, color=INK),
              ]},
              mus="setup", react="happy", cue={"souv": "기념품일"}, quip=("souv", "굿즈가 이겼다!", 0.6)),
        # ---- 반전 2: 0을 25개 지웠는데 또 무너짐 (3만 짐바브웨 달러 → ZiG 42.55%)
        pbeat(4.4, f"두 번째 반전.| 0을 {kn[total_cut]} 개나 지웠는데도| 돈은 *또* 무너졌습니다.",
              {"kind": "zimbabwe_chapter", "dark": True, "trans": "tear", "kicker": "반전 2", "head": f"0을 {total_cut}개나 지웠는데",
               "head2": "또 무너졌다", "word": "또", "icon": "arrowDown", "is": 0.6},
              hook=True, hook_cue="word", mus="stop", cue={"reveal": "0을", "word": "또"}, shake=[("word", 0.7)],
              sfx=[{"cue": "reveal", "type": "chalk", "gain": 0.4}, {"cue": "word", "type": "scribble", "gain": 0.45}]),
        pbeat(5.2, "2019년 다시 꺼낸 짐바브웨 달러는| 2024년 4월, *1달러에 3만 짐바브웨 달러*.",
              {"kind": "items", "trans": "drop", "items": [
                  I("icon", "y19", name="calendar", x=290, y=720, s=1.3, o={"top": "2019년", "label": "부활", "size": 56}),
                  I("icon", "y19", dt=0.4, name="note", x=560, y=930, s=1.2, w=280, h=130, enter="place", hand="right",
                    o={"label": "Z$", "sub": "2019", "fill": "#d9c9a8"}),
                  I("arrow", "rate", x=420, y=720, to=[650, 720], bend=0.25),
                  I("icon", "rate", name="calendar", x=790, y=720, s=1.3, o={"top": "2024년 4월", "label": "?!", "size": 56}),
                  I("text", "rate", dt=0.3, s="1달러 = 3만 짐바브웨 달러", x=540, y=1125, size=74, color=RED, enter="slam", maxW=940),
                  I("underline", "rate", dt=0.8, x=540, y=1155, w=760),
                  I("icon", "rate", dt=1.0, name="bundle", x=780, y=1250, s=0.55, o={"n": 6, "label": "Z$"}),
              ]},
              mus="build1", cue={"y19": "2019년", "rate": "1달러에"}),
        pbeat(5.0, "금을 담보로 한 새 돈 '지그'를 냈지만,| 같은 해 9월 *42.55% 평가절하*.",
              {"kind": "items", "trans": "burn", "items": [
                  I("icon", "zig", name="coin", x=540, y=760, s=2.0, o={"sym": "ZiG", "size": 40}),
                  I("tag", "zig", dt=0.4, x=800, y=560, label="금 담보", w=220, h=90, size=42),
                  I("icon", "dev", name="arrowDown", x=290, y=1110, s=0.85, enter="slam"),
                  I("text", "dev", dt=0.15, s="42.55%↓", x=640, y=1140, size=110, color=RED, enter="slam"),
                  I("text", "dev", dt=0.6, s="평가절하 (2024년 9월)", x=640, y=1240, size=44, font="hand", color=INK),
              ]},
              hook=True, hook_cue="dev", cue={"zig": "'지그'를", "dev": "42.55%"}),
        # ---- 왜 → 댓글 질문
        pbeat(4.6, "결국 문제는 0의 개수가 아니라,| *돈을 찍어 메우는 습관*이었던 셈이죠.",
              {"kind": "items", "trans": "slide", "items": [
                  I("text", "zeros", s="0의 개수", x=540, y=590, size=78, color=INK),
                  I("line", "zeros", dt=0.7, pts=[[330, 600], [750, 560]], color=RED, width=12),
                  I("icon", "habit", name="zim_press", x=470, y=1000, s=1.0, enter="pop"),
                  I("circle", "habit", dt=0.5, x=500, y=960, rx=330, ry=210),
                  I("sticker", "habit", dt=0.9, s="진짜 범인", x=740, y=760, size=66, rot=0.1),
              ]},
              mus="setup", react="think", cue={"zeros": "0의", "habit": "돈을"}),
        pbeat(5.0, "여러분이라면 이 지폐,| *A는 액자에 걸어 둔다, B는 바로 판다*.| 댓글로 골라 주세요!",
              {"kind": "items", "trans": "drop", "items": [
                  I("zimbabwe_ab", 0, q="이 지폐, 나라면?", a="액자에\n걸어 둔다", b="바로\n판다", foot="댓글로 A, B 골라 주세요!",
                    ca="a", cb="b", cf="foot", sfx=False)]},
              mus="outro", react="point", cue={"a": "A는", "b": "B는", "foot": "댓글로"},
              sfx=[{"cue": "a", "type": "slap", "gain": 0.4}, {"cue": "b", "type": "slap", "gain": 0.4}]),
    ]
    yt_title = f"0이 {zeros}개 붙은 100조 달러 지폐, 휴지가 보물이 된 반전 2가지"
    desc = (
        f"짐바브웨의 100조 달러 지폐, 0이 무려 {zeros}개입니다. 2008년 11월 이 나라 물가는 24.7시간마다 두 배가 됐고, "
        f"정부는 0을 {total_cut}개나 지웠습니다. 그런데 이 지폐의 운명은 마지막에 두 번 뒤집힙니다. "
        f"돈으로는 40센트였던 지폐가 수집가에게는 최대 {collector}달러, 그리고 0을 지운 뒤에도 돈은 또 무너졌습니다.\n\n"
        "100조 달러 지폐, 액자에 건다 A vs 바로 판다 B? 댓글로 골라 주세요.\n\n"
        "자료 (확인한 숫자)\n"
        f"- 100조 짐바브웨 달러 지폐 = 100,000,000,000,000 (0이 {zeros}개), 2009년 1월 16일 발행, "
        f"최고 액면이었던 기간 1월 16일~2월 2일 {days}일 (위키백과 Zimbabwean one hundred trillion dollar note)\n"
        "- 지폐 발행을 허가한 관보(2009년 1월 15일, SI 3/2009) 표지 가격 $1 900 000 000 (관보 원본, archive.gazettes.africa)\n"
        f"- 2008년 11월 중순 물가 상승률 월 796억 %, 물가가 24.7시간마다 두 배 — 역사상 두 번째 (1위 1946년 헝가리 15.0시간), "
        f"전년 대비 약 {round(hae)}해 %(8.97×10^22 %, 2008.11.14) (행키·크루스 '세계 초인플레이션 표', 케이토 연구소)\n"
        "- 1980년 1짐바브웨 달러 = 1.47미국 달러 (위키백과 Zimbabwean dollar)\n"
        "- 1997년 11월 14일 '검은 금요일': 참전 용사에게 예산에 없던 지급을 약속한 뒤 하루 71.5% 폭락 (Mail & Guardian, 2007.11.11)\n"
        f"- 2000년 2월 농장 몰수 시작, 담배 생산 2억 3,700만 kg(2000) → 4,800만 kg(2008) (위키백과 Land reform in Zimbabwe)\n"
        "- IMF: 2000~2007년 GDP 40% 감소, 초인플레이션은 중앙은행의 준재정 활동을 돈을 찍어 메운 탓 (IMF 2015년 9월 자료)\n"
        f"- 0 지우기: 2006년 8월 3개, 2008년 8월 10개, 2009년 2월 12개 = {total_cut}개 (위키백과 Zimbabwean dollar)\n"
        "- 2009년 4월 12일 짐바브웨 달러 사용 중지 (VOA, 2009.4.13)\n"
        "- 2015년 6~9월 옛 돈 환수: 지폐 250조 짐바브웨 달러 = 1미국 달러 → 100조 지폐 1장 = 40센트 (BusinessTech, 2015)\n"
        f"- 발행 첫날 가치 약 30달러 (BBC, 매체마다 다르게 보도) · 2016년 수집가 최대 {collector}달러 (가디언, 2016) = 40센트의 {times}배\n"
        "- 2019년 다시 꺼낸 짐바브웨 달러 2024년 4월 5일 1달러 = 3만 짐바브웨 달러, 금 담보 새 통화 ZiG 2024년 9월 42.55% 평가절하 "
        "(위키백과 Zimbabwean ZiG)\n"
        "- 화면의 지폐·관보는 실제 도안이 아닌 그림입니다\n\n"
        "#짐바브웨 #초인플레이션 #100조달러 #경제사 #돈 #경제상식 #쇼츠"
    )
    return {"key": "zimbabwe", "file": "KR_paper_06_zimbabwe", "yt_title": yt_title, "desc": desc,
            "title": [f"0이 {zeros}개, *100조 달러* 지폐", "*두 번* 뒤집힌 운명"],
            "images": {}, "geo": "assets/geo/world.json", "beats": beats, "mood": "paper",
            "voice": VOICE, "tempo": TEMPO, "style": "riso"}


EPISODE = {"zimbabwe": zimbabwe}
