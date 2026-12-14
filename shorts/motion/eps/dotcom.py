"""9편: 닷컴 버블과 펫츠닷컴 (그림체 riso). 상장 9개월 만에 문 닫은 회사, 11달러 주식이 남긴 17센트 — 그리고 반전 두 개.

숫자·사실 근거 (설명란에도 적음, 2026-10-19 확인):
  FRED NASDAQCOM — 1999-12-31 4,069.31 (1998-12-31 2,192.69 → +85.6%), 꼭대기 2000-03-10 5,048.62, 바닥 2002-10-09 1,114.11 (-77.9%),
    처음 다시 넘은 날 2015-04-23 5,056.06 (AP: 15년 1개월 13일)
  펫츠닷컴 SEC 공시 — 상장 2000-02-11 공모가 11달러 × 750만 주 = 8,250만 달러 (투자설명서·10-K), 2000-11-07 정리 발표·직원 320명 중 255명
    해고 (8-K), 주주 분배 0.09 + 0.075 + 0.00747 = 주당 0.172달러 (10-Q·8-K), 평생 매출 3,440만 달러·1999년 매출총이익률 -132% (감사 10-K/A),
    배송비가 매출의 100~110% (투자설명서), 1999 추수감사절 퍼레이드 풍선 (투자설명서), 이름·주소·상표를 펫스마트닷컴에 37만 5천 달러 (10-K 첨부 10.47),
    양말 인형은 뒤에 12만 5천 달러 (10-Q), 아마존 지분 30.4% (투자설명서)
  츄이 — 2019년 상장 때 펫스마트 소유 (상장 공모가 보도자료), 2025 회계연도 매출 126억 달러 (10-K) → 하루 약 3,460만 달러 (52주 = 364일)
  아마존 — 1999-12-10 종가 106.69달러 → 2001-09-28 5.97달러 (-94.4%), 2026-10-16 종가 250달러 (2022년 20대1 분할 반영 시 1999년 꼭대기의 46.9배)
"""

from __future__ import annotations

import datetime as dt

from ..paper import pbeat
from ._kit import TEMPO, VOICE, I, points, series, year

PINK, RED, INK, GRAY, CHALK, GREEN, YEL = "#c64b5f", "#e0383c", "#23365e", "#7b7466", "#f1eee4", "#5f8a4b", "#ffd84a"


def dotcom() -> dict:
    # ---- 숫자는 모두 여기서 계산·확인
    ipo, shares = 11.0, 7_500_000
    raised = ipo * shares
    paid = 0.09 + 0.075 + 0.00747                                      # 주주 분배 세 번
    left_pct = paid / ipo * 100
    days = (dt.date(2000, 11, 7) - dt.date(2000, 2, 11)).days
    staff, cut = 320, 255
    nas = dict(series("dotcom_nasdaq"))
    peak, bottom, back = nas["2000-03-10"], nas["2002-10-09"], nas["2015-04-23"]
    drop = (1 - bottom / peak) * 100
    y1999 = (nas["1999-12-31"] / 2192.69 - 1) * 100                   # 1998-12-31 종가 2,192.69 (FRED)
    life_sales, gm99 = 34.4e6, -132
    chewy_year = 12.60e9
    chewy_day = chewy_year / 364                                       # 2025 회계연도 = 52주
    chewy_r = round(chewy_day, -5)                                     # 약 3,460만 달러
    amzn_hi, amzn_lo, amzn_now, split = 106.69, 5.97, 250.00, 20
    amzn_drop = (1 - amzn_lo / amzn_hi) * 100
    amzn_x = amzn_now / (amzn_hi / split)
    assert raised == 82_500_000 and round(paid, 3) == 0.172 and round(left_pct, 1) == 1.6 and days == 270
    assert round(cut / staff * 10) == 8 and (peak, bottom, back) == (5048.62, 1114.11, 5056.06)
    assert round(drop) == 78 and round(y1999, 1) == 85.6 and round(chewy_day / 1e4) == 3462 and chewy_r == 34_600_000 and abs(chewy_day - life_sales) / life_sales < 0.01
    assert round(amzn_drop) == 94 and round(amzn_x) == 47
    rows = series("dotcom_nasdaq")
    nas_a = points([r for r in rows if r[0] <= "2000-03-10"])
    nas_b = points([r for r in rows if "2000-03-10" <= r[0] <= "2002-10-09"])
    nas_all = points([r for r in rows if r[0] <= "2015-04-30"])
    xp, xb, xr = year("2000-03-10"), year("2002-10-09"), year("2015-04-23")
    box = [150, 580, 940, 1210]
    yt = [[1000, "1,000"], [3000, "3,000"], [5000, "5,000"]]

    def px(x, xa, xb_):
        return round(box[0] + (x - xa) / (xb_ - xa) * (box[2] - box[0]), 1)

    def py(v):
        return round(box[3] - v / 5600 * (box[3] - box[1]), 1)

    beats = [
        # ---- 훅 (0~10초): 17센트 쾅 → 반전 두 번 예고
        pbeat(5.0, "상장 9개월 만에 문 닫은 회사.| 11달러짜리 주식이 돌려준 돈은| 고작 *17센트*였습니다.",
              {"kind": "items", "items": [
                  I("text", 0, s="상장 9개월 만에 폐업", x=540, y=570, size=74, font="serif", enter="big", **{"from": 1.25}),
                  I("icon", 0, name="cert", x=290, y=880, s=1.1, rot=-0.07, o={"label": "PETS.COM"}, enter="big", **{"from": 1.2}),
                  I("text", 0, s="1주 = 11달러", x=290, y=1105, size=60, font="hand", color=INK, enter="big"),
                  I("num", 0, v=17, x=740, y=950, size=260, color=PINK, unit="센트", us=88, uy=108, enter="big", **{"from": 1.6}),
                  I("circle", "ipo", x=290, y=1086, rx=175, ry=55, color=PINK),
                  I("arrow", "c17", x=450, y=1070, to=[610, 1000], color=RED, bend=-0.3),
                  I("stamp", "c17", s="폐업", x=330, y=840, r=88, rot=-0.25),
                  I("text", "c17", dt=0.3, s=f"공모가의 {left_pct:.1f}%", x=740, y=1200, size=64, font="hand", color=RED),
              ]},
              hook=True, mus="hook", cue={"ipo": "11달러짜리", "c17": "17센트였습니다."}, shake=[("c17", 0.9)],
              cam=[("c17", 540, 930, 1.04)], quip=("c17", "17센트?!", 0.4)),
        pbeat(4.6, "닷컴 버블의 얼굴, 펫츠닷컴.| 그런데 이 몰락엔| *반전이 두 번* 숨어 있습니다.",
              {"kind": "items", "trans": "drop", "items": [
                  I("bubble", 0, x=540, y=690, r0=60, r1=200, grow=1.4, label="닷컴 버블", size=62),
                  I("icon", "face", name="sockdog", x=330, y=1110, s=0.85, enter="slam"),
                  I("speech", "face", dt=0.35, s="나야 나!", x=560, y=960, tail=[430, 1040], size=50),
                  I("note", "twist", x=650, y=1215, w=200, h=150, s="반전 1", size=52, rot=-0.06),
                  I("note", "twist", dt=0.3, x=860, y=1205, w=170, h=150, s="반전 2", size=52, rot=0.05),
              ]},
              hook=True, hook_cue="twist", mus="setup", cue={"face": "얼굴,", "twist": "반전이"}, shake=[("twist", 0.6)]),
        # ---- 배경: 1999년 닷컴 열풍 → 양말 인형 스타 → 퍼레이드 풍선
        pbeat(5.6, f"1999년엔 이름 뒤에 *닷컴*만 붙여도| 주가가 뛰었죠.| 나스닥은 그해에만 *{y1999:.1f}%* 올랐습니다.",
              {"kind": "dotcom_web", "trans": "page", "addr": "www.아무거나.com", "title": "인터넷 1999", "items": [
                  I("card", 0.5, x=250, y=760, w=250, h=140, s="책 가게", size=58, tape=False),
                  I("card", 0.7, x=540, y=760, w=250, h=140, s="장난감", size=58, tape=False),
                  I("card", 0.9, x=830, y=760, w=250, h=140, s="개 사료", size=58, tape=False),
                  *[I("sticker", "com", dt=0.22 * i, s=".com", x=x + 30, y=850, size=70, color=PINK, seed=20 + i) for i, x in enumerate((250, 540, 830))],
                  I("icon", "nas", name="chart", x=260, y=945, s=0.6),
                  I("text", "nas", dt=0.1, s="1999년 나스닥", x=260, y=1036, size=40, font="hand", color=GRAY),
                  I("num", "pct", v=y1999, dec=1, pre="+", suf="%", x=660, y=1030, size=150, color=PINK, enter="slam"),
              ]},
              mus="build1", cue={"addr": "1999년엔", "com": "닷컴만", "nas": "나스닥은", "pct": f"{y1999:.1f}%"}, shake=[("pct", 0.5)]),
        pbeat(5.0, "인터넷으로 무거운 개 사료까지 배달해 주는| 펫츠닷컴은 *양말 인형* 광고로| 단숨에 스타가 됐죠.",
              {"kind": "items", "trans": "slide", "items": [
                  I("icon", 0.1, name="computer", x=290, y=760, s=1.2, o={"text": "pets.com", "size": 34}),
                  I("icon", "food", name="dotcom_sack", x=300, y=1135, s=0.95, o={"label": "개 사료"}, enter="drop"),
                  I("icon", "sock", name="sockdog", x=750, y=900, s=1.4, enter="slam"),
                  I("speech", "sock", dt=0.4, s="사료 배달\n왔어요!", x=770, y=600, tail=[790, 760], size=46),
                  I("sticker", "star", s="인기 스타!", x=700, y=1215, size=72, color=PINK),
              ]},
              cue={"food": "개", "sock": "양말", "star": "스타가"}),
        pbeat(4.2, "1999년 추수감사절 퍼레이드엔| 대형 풍선으로 *둥실* 떠오를 정도였어요.",
              {"kind": "dotcom_parade", "trans": "slide", "items": [
                  I("card", 0.1, x=540, y=515, w=640, h=104, s="1999 추수감사절 퍼레이드", size=46, rot=-0.02),
              ]},
              react="happy", cue={"parade": "추수감사절", "balloon": "풍선으로"},
              sfx=[{"cue": "balloon", "type": "whoosh", "dur": 1.0, "gain": 0.25}]),
        # ---- 상장 → 한 달 뒤 꼭대기 → 곤두박질 → 270일 만에 정리
        pbeat(5.0, f"2000년 2월, 드디어 상장.| 한 주에 *{ipo:.0f}달러*,| 단숨에 {raised / 1e4:,.0f}만 달러를 모았습니다.",
              {"kind": "items", "trans": "drop", "items": [
                  I("text", 0.1, s="2000년 2월 11일", x=540, y=540, size=56, font="serif", enter="type"),
                  I("icon", "ipo", name="cert", x=420, y=820, s=1.3, rot=0.03, o={"label": "PETS.COM"}, enter="place", w=390, h=260),
                  I("tag", "p11", x=790, y=640, label=f"{ipo:.0f}달러", w=220, h=100, size=48),
                  I("icon", "money", name="moneybag", x=800, y=1050, s=0.75),
                  I("num", "money", v=raised, v0=0, fmt="kr", suf=" 달러", x=480, y=1170, size=76, color=PINK, roll=0.9),
              ]},
              hook=True, hook_cue="p11", cue={"ipo": "상장.", "p11": f"{ipo:.0f}달러,", "money": f"{raised / 1e4:,.0f}만"},
              sfx=[{"cue": "money", "at": 0.85, "type": "kaching", "gain": 0.35}]),
        pbeat(7.4, f"그리고 딱 한 달 뒤, 나스닥이| *{int(peak):,}*로 꼭대기를 찍고| 곤두박질칩니다.| 2년 반 만에 *{drop:.0f}%*가 날아갔죠.",
              {"kind": "items", "trans": "zoom", "items": [
                  I("chart", 0.15, t2="peak", box=box, data=nas_a, xr=[1995, 2003.5], yr=[0, 5600], label="나스닥 지수", tip={"dec": 0},
                    xt=[[1995, "1995"], [1997, "1997"], [1999, "1999"], [2001, "2001"], [2003, "2003"]], yt=yt,
                    marks=[{"x": xp, "y": peak, "label": f"{int(peak):,}\n2000.3.10", "t": "peak", "dx": -160, "dy": -20, "lead": False}]),
                  I("bubble", "peak", x=px(xp, 1995, 2003.5), y=py(peak) - 70, r0=20, r1=62, grow=0.5, pop="fall"),
                  I("chart", "fall", t2="pct", box=box, data=nas_b, xr=[1995, 2003.5], yr=[0, 5600], axis="rgba(0,0,0,0)", color=PINK,
                    tip={"dec": 0}, ease="linear",
                    marks=[{"x": xb, "y": bottom, "label": f"{bottom:,.0f}", "t": "pct", "dy": 64}]),
                  I("stamp", "pct", s=f"-{drop:.0f}%", x=835, y=700, r=100, rot=-0.15),
              ]},
              hook=True, hook_cue="fall", mus="build2", mus_extra=[("drop", "fall")],
              cue={"peak": f"{int(peak):,}로", "fall": "곤두박질칩니다.", "pct": f"{drop:.0f}%가"},
              shake=[("fall", 0.8), ("pct", 0.7)], sfx=[{"cue": "fall", "type": "whoosh", "dur": 0.6, "gain": 0.35}]),
        pbeat(4.6, f"펫츠닷컴은 버티지 못했습니다.| 2000년 11월, 상장 *{days}일 만에*| 문을 닫기로 하죠.",
              {"kind": "items", "trans": "crumple", "items": [
                  I("icon", 0.1, name="calendar", x=290, y=700, s=1.1, o={"label": "2.11", "size": 56}),
                  I("text", 0.3, s="상장", x=290, y=865, size=52, font="hand"),
                  I("arrow", "nov", x=430, y=700, to=[640, 700], color=PINK, bend=0.1),
                  I("icon", "nov", name="calendar", x=780, y=700, s=1.1, o={"label": "11.7", "size": 56}),
                  I("text", "nov", dt=0.2, s="정리 발표", x=780, y=865, size=52, font="hand", color=RED),
                  I("num", "days", v=days, v0=0, roll=0.9, suf="일", x=480, y=1130, size=150, color=PINK, enter="slam"),
                  I("stamp", "days", dt=1.0, s="폐업", x=810, y=1110, r=88, rot=-0.2),
              ]},
              hook=True, hook_cue="days", mus="setup", react="sad", cue={"nov": "11월,", "days": f"{days}일"}),
        pbeat(3.6, f"직원 {staff}명 중 *{cut}명*이 해고됐습니다.",
              {"kind": "items", "trans": "slide", "items": [
                  I("people", "staff", x=540, y=840, n=10, cols=5, gap=160, ps=0.62, k=round(cut / staff * 10), hl="out"),
                  I("text", "out", dt=0.3, s=f"{staff}명 중 {cut}명 해고", x=540, y=1215, size=60, font="hand", color=RED),
              ]},
              react="sad", cue={"staff": "직원", "out": f"{cut}명이"}),
        pbeat(4.4, f"주주 손에 남은 건| 한 주에 *17센트*, 공모가의 {left_pct:.1f}%였죠.",
              {"kind": "dotcom_shrink", "trans": "slide", "items": [
                  I("text", "pct", s="공모가의", x=760, y=1000, size=48, font="hand", color=GRAY),
                  I("stamp", "pct", dt=0.2, s=f"{left_pct:.1f}%", x=760, y=1130, r=95, rot=-0.15),
              ]},
              cue={"c17": "17센트,", "pct": "공모가의"}),
        pbeat(5.0, "회사 이름과 주소는 37만 5천 달러에,| *양말 인형*은 12만 5천 달러에 팔렸고요.",
              {"kind": "items", "trans": "drop", "items": [
                  I("card", "name", x=320, y=690, w=420, h=150, s="pets.com", size=70, font="serif"),
                  I("tag", "name", dt=0.35, x=320, y=770, label="37만 5천 달러", w=320, h=100, size=44),
                  I("icon", "sock", name="sockdog", x=750, y=840, s=1.1, enter="slam"),
                  I("tag", "sock", dt=0.35, x=760, y=1035, label="12만 5천 달러", w=320, h=100, size=44),
              ]},
              react="shock", cue={"name": "회사", "sock": "양말"}, quip=("sock", "인형값 실화?", 0.7)),
        # ---- 반전 1: 아이디어는 맞았고 계산이 틀렸다 (배송비 > 매출, 매출총이익률 -132%) → 츄이
        pbeat(4.6, "첫 번째 반전.| 아이디어는 틀리지 않았습니다.| *틀린 건 계산*이었죠.",
              {"kind": "items", "dark": True, "trans": "burn", "items": [
                  I("text", 0.15, s="반전 1", x=540, y=600, size=86, font="hand", color=CHALK),
                  I("text", "idea", s="아이디어는 틀리지 않았다", x=540, y=770, size=72, font="serif", color=CHALK, enter="wipe", w=900),
                  I("text", "math", s="틀린 건 계산", x=540, y=950, size=112, font="serif", color="#ffffff", enter="slam"),
                  I("circle", "math", dt=0.4, x=757, y=912, rx=150, ry=86, color="#ff6b6b", width=9),
              ]},
              hook=True, hook_cue="math", mus="stop", cue={"idea": "아이디어는", "math": "틀린"}, shake=[("math", 0.8)]),
        pbeat(4.4, "무거운 사료를 실어 나르다 보니| *배송비가 매출과 맞먹었거든요*.",
              {"kind": "dotcom_truck", "trans": "slide", "items": [
                  I("card", "ship", x=770, y=630, w=360, h=270, rot=0.03, lines=True, text=[
                      {"s": "영수증", "y": -80, "size": 50, "font": "serif"},
                      {"s": "매출 100", "y": 6, "size": 46},
                      {"s": "배송비 100~110", "y": 82, "size": 46, "color": RED}]),
                  I("underline", "ship", dt=0.3, x=770, y=735, w=300, color=RED),
                  I("sticker", "ship", dt=0.7, s="적자!", x=800, y=1190, size=84, color=RED),
              ]},
              cue={"bag": "무거운", "ship": "배송비가"}, shake=[("ship", 0.6)],
              sfx=[{"cue": "bag", "type": "whoosh", "dur": 0.8, "gain": 0.3}]),
        pbeat(4.6, f"1999년 매출총이익률은| *마이너스 {abs(gm99)}%*.| 팔면 팔수록 손해였습니다.",
              {"kind": "items", "trans": "page", "items": [
                  I("bar", 0.2, x=310, y=1180, w=150, h=220, color=GREEN, label="매출 100", val="100"),
                  I("bar", "gm", x=530, y=1180, w=150, h=510, color=RED, label="원가 232", val="232"),
                  I("text", "gm", dt=0.2, s=f"{gm99}%", x=820, y=760, size=118, color=PINK, enter="slam"),
                  I("text", "gm", dt=0.5, s="매출총이익률 1999", x=820, y=850, size=40, font="hand", color=GRAY),
                  *[I("icon", "loss", dt=0.18 * i, name="coin", x=760 + 70 * i, y=1110 - 26 * i, s=0.5, enter="drop", o={"sym": "$"}) for i in range(3)],
              ]},
              react="shock", cue={"gm": "마이너스", "loss": "팔면"}),
        pbeat(4.6, "그럼 인터넷으로 반려동물 용품 파는 건| 애초에 안 되는 사업이었을까요?| 아닙니다.",
              {"kind": "items", "trans": "slide", "items": [
                  I("icon", 0.2, name="computer", x=330, y=800, s=1.15, o={"text": "반려동물 쇼핑", "size": 30}),
                  I("icon", 0.7, name="dotcom_sack", x=330, y=1150, s=0.62, o={"label": "사료"}, enter="drop"),
                  I("sticker", "q", s="?", x=770, y=760, size=220, color=PINK),
                  I("stamp", "no", s="아니요", x=640, y=1120, r=112, rot=-0.12),
              ]},
              react="think", mus="build2", cue={"q": "애초에", "no": "아닙니다."}),
        pbeat(5.4, f"지금 미국의 츄이라는 회사는| 1년에 *{chewy_year / 1e8:,.0f}억 달러*,| 하루에 약 {chewy_r / 1e4:,.0f}만 달러어치를 팝니다.",
              {"kind": "items", "trans": "zoom", "items": [
                  *[I("icon", "chewy", dt=0.14 * i, name="dotcom_box", x=x, y=y, s=0.55, enter="drop")
                    for i, (x, y) in enumerate(((250, 1170), (400, 1170), (325, 1072), (250, 975), (400, 975)))],
                  I("num", "year", v=chewy_year, v0=0, fmt="kr", suf=" 달러", x=720, y=760, size=100, color=PINK, roll=0.9, enter="slam"),
                  I("text", "year", dt=0.25, s="1년 매출 (2025 회계연도)", x=720, y=850, size=40, font="hand", color=GRAY),
                  I("num", "day", v=chewy_r, v0=0, fmt="kr", suf=" 달러", x=720, y=1010, size=86, color=INK, roll=0.8),
                  I("text", "day", dt=0.25, s="하루 매출", x=720, y=1090, size=46, font="hand", color=GRAY),
              ]},
              hook=True, hook_cue="year", mus_extra=[("drop", "year")], react="happy",
              cue={"chewy": "츄이라는", "year": f"{chewy_year / 1e8:,.0f}억", "day": "하루에"}),
        pbeat(4.6, f"펫츠닷컴이 평생 판 게 *{life_sales / 1e4:,.0f}만 달러*.| 츄이의 하루 매출과 비슷하죠.",
              {"kind": "items", "trans": "slide", "items": [
                  I("icon", 0.1, name="scale", x=540, y=990, s=1.55, o={"tilt": 0}),
                  I("card", "life", x=310, y=820, w=330, h=170, text=[{"s": "펫츠닷컴 평생", "y": -26, "size": 42},
                                                                    {"s": f"{life_sales / 1e4:,.0f}만 달러", "y": 44, "size": 46, "color": RED}]),
                  I("card", "eq", x=770, y=820, w=330, h=170, text=[{"s": "츄이 하루", "y": -26, "size": 42},
                                                                  {"s": f"{chewy_r / 1e4:,.0f}만 달러", "y": 44, "size": 46, "color": RED}]),
                  I("sticker", "eq", dt=0.6, s="평생 = 하루", x=650, y=1240, size=76, color=PINK),
              ]},
              cue={"life": "평생", "eq": "츄이의"}, quip=("eq", "평생이 하루?!", 0.8)),
        pbeat(5.6, "게다가 2019년 상장할 때 츄이의 모회사가| 바로 펫츠닷컴 이름을 사 갔던| *펫스마트*였어요.",
              {"kind": "items", "bg": "cork", "trans": "page", "items": [
                  I("note", "chewy", x=780, y=640, w=300, h=200, s="츄이\n2019 상장", size=46, rot=0.04),
                  I("note", "name", x=300, y=700, w=300, h=200, s="pets.com 이름\n2000년", size=44, rot=-0.05),
                  I("card", "ps", x=540, y=1090, w=380, h=160, s="펫스마트", size=72, rot=-0.02, enter="place"),
                  I("yarn", "ps", dt=0.05, dur=0.45, x=300, y=612, to=[500, 1012]),
                  I("yarn", "ps", dt=0.25, dur=0.45, x=780, y=552, to=[585, 1012]),
              ]},
              mus="setup", react="point", cue={"chewy": "츄이의", "name": "펫츠닷컴", "ps": "펫스마트였어요."}),
        # ---- 반전 2: 지분 30% 아마존도 94% 폭락 → 살아남아 47배 → 나스닥 15년
        pbeat(5.0, "두 번째 반전.| 펫츠닷컴 지분 *30%*를 가진 회사가 있었는데,| 바로 아마존입니다.",
              {"kind": "dotcom_pie", "dark": True, "trans": "tear", "cx": 320, "cy": 950, "frac": 0.304, "items": [
                  I("text", 0.15, s="반전 2", x=540, y=590, size=86, font="hand", color=CHALK),
                  I("text", "stake", dt=0.5, s="지분 30.4%", x=320, y=1222, size=58, font="hand", color="#ff9fb0"),
                  I("icon", "amzn", name="dotcom_box", x=770, y=920, s=1.0, o={"face": "happy"}, enter="slam"),
                  I("text", "amzn", dt=0.3, s="아마존", x=770, y=1140, size=86, font="serif", color="#ffffff"),
              ]},
              hook=True, hook_cue="amzn", mus="stop", cue={"stake": "30%를", "amzn": "아마존입니다."},
              shake=[("amzn", 0.7)]),
        pbeat(4.8, f"아마존 주가도 {int(amzn_hi)}달러대에서| *{int(amzn_lo)}달러대*까지, {amzn_drop:.0f}%나 무너졌죠.",
              {"kind": "dotcom_stairs", "trans": "drop", "items": [
                  I("num", "from", v=amzn_lo, v0=amzn_hi, dec=2, suf="달러", x=720, y=640, size=92, color=PINK, roll=1.1),
                  I("text", "from", dt=0.1, s="1999.12.10", x=230, y=545, size=40, font="hand", color=GRAY),
                  I("text", "to", dt=0.3, s="2001.9.28", x=760, y=1300, size=40, font="hand", color=GRAY),
                  I("stamp", "pct", s=f"-{amzn_drop:.0f}%", x=780, y=830, r=95, rot=-0.15),
              ]},
              react="shock", mus="build2", cue={"from": f"{int(amzn_hi)}달러대에서", "to": f"{int(amzn_lo)}달러대까지,", "pct": f"{amzn_drop:.0f}%나"}),
        pbeat(5.0, f"하지만 아마존은 살아남았고,| 지금 주가는 1999년 꼭대기의| *{amzn_x:.0f}배*입니다.",
              {"kind": "dotcom_rise", "trans": "flash", "items": [
                  I("bar", "survive", dt=0.3, x=600, y=1180, w=110, h=10, color=GREEN, label=f"1999년", val=f"{amzn_hi / split:.2f}달러", vs=40),
                  I("bar", "x47", dt=-0.6, x=800, y=1180, w=130, h=470, color=PINK, label="2026년 10월", val=f"{amzn_now:.0f}달러", vs=44, dur=0.7),
                  I("num", "x47", v=round(amzn_x), pre="×", x=520, y=700, size=170, color=PINK, enter="slam"),
                  I("text", "x47", dt=0.45, s="종가 · 액면분할 반영", x=640, y=1320, size=36, font="hand", color=GRAY),
              ]},
              hook=True, hook_cue="x47", mus_extra=[("drop", "x47")], react="proud",
              cue={"survive": "살아남았고,", "x47": f"{amzn_x:.0f}배입니다."}, shake=[("x47", 0.8)], quip=("x47", "47배?!", 0.5)),
        pbeat(4.6, "나스닥도 꼭대기를 되찾는 데| *15년 1개월*이 걸렸습니다.",
              {"kind": "items", "trans": "page", "items": [
                  I("chart", 0.1, t2="back", box=box, data=[p for p in nas_all if p[0] <= xp], xr=[1995, 2016], yr=[0, 5600],
                    label="나스닥 지수", tip={"dec": 0}, ease="linear",
                    xt=[[1995, "1995"], [2000, "2000"], [2005, "2005"], [2010, "2010"], [2015, "2015"]], yt=yt),
                  I("chart", "back", t2="yrs", box=box, data=[p for p in nas_all if p[0] >= xp], xr=[1995, 2016], yr=[0, 5600],
                    axis="rgba(0,0,0,0)", tip={"dec": 0}, under=True, ease="linear",
                    ref={"y": peak, "label": "2000년 꼭대기 = 본전선", "t": "back", "lx": 600}),
                  I("span", "yrs", x=round((px(xp, 1995, 2016) + px(xr, 1995, 2016)) / 2), y=py(peak) - 100,
                    w=round(px(xr, 1995, 2016) - px(xp, 1995, 2016)), label="15년 1개월", size=62),
              ]},
              hook=True, hook_cue="yrs", mus="setup", cue={"back": "꼭대기를", "yrs": "15년"}),
        pbeat(4.6, "같은 폭락을 맞아도| 계산이 맞는 회사는 살아남았고,| 틀린 회사는 사라졌습니다.",
              {"kind": "items", "trans": "slide", "items": [
                  I("card", "right", x=320, y=840, w=380, h=440, text=[{"s": "계산 O", "y": -150, "size": 66, "color": GREEN, "font": "serif"},
                                                                     {"s": "살아남음", "y": 175, "size": 56}]),
                  I("icon", "right", dt=0.25, name="dotcom_box", x=320, y=850, s=0.75, o={"face": "happy", "band": True}, enter="pop"),
                  I("card", "wrong", x=760, y=840, w=380, h=440, text=[{"s": "계산 X", "y": -150, "size": 66, "color": RED, "font": "serif"},
                                                                     {"s": "사라짐", "y": 175, "size": 56}]),
                  I("icon", "wrong", dt=0.25, name="sockdog", x=760, y=855, s=0.72, alpha=0.5, enter="pop"),
                  I("stamp", "wrong", dt=0.8, s="폐업", x=800, y=900, r=80, rot=-0.2),
              ]},
              cue={"right": "계산이", "wrong": "틀린"}),
        pbeat(5.6, "그럼 지금의 AI 열풍은요?| *A는 닷컴 버블 재방송, B는 이번엔 다르다*.| 댓글로 골라 주세요!",
              {"kind": "ab", "trans": "drop", "q": "지금 AI 열풍은?", "a": "닷컴 버블\n재방송", "b": "이번엔\n다르다",
               "foot": "댓글로 A, B 골라 주세요!"},
              mus="outro", react="point", cue={"a": "A는", "b": "B는", "foot": "댓글로"},
              sfx=[{"cue": "a", "type": "slap", "gain": 0.4}, {"cue": "b", "type": "slap", "gain": 0.4}]),
    ]
    yt_title = "11달러 주식이 17센트로, 상장 9개월 만에 망한 닷컴 회사의 반전 2가지"
    desc = (
        f"2000년 2월 공모가 11달러로 상장한 펫츠닷컴은 {days}일(약 9개월) 만에 문을 닫기로 했고, 주주에게 돌아간 돈은 한 주에 약 17센트"
        f"(공모가의 {left_pct:.1f}%)였습니다. 닷컴 버블의 상징이 된 이 회사의 몰락에는 반전이 두 번 숨어 있습니다. "
        "아이디어가 아니라 계산이 틀렸다는 것, 그리고 같은 폭락을 맞은 대주주 아마존은 살아남았다는 것.\n\n"
        "지금의 AI 열풍, 닷컴 버블 재방송 A vs 이번엔 다르다 B? 댓글로 골라 주세요.\n\n"
        "자료 (확인한 숫자)\n"
        f"- 나스닥 종합지수: 1999년 한 해 +{y1999:.1f}%(1998.12.31 2,192.69 → 1999.12.31 4,069.31), 꼭대기 2000.3.10 종가 {peak:,.2f}, "
        f"바닥 2002.10.9 종가 {bottom:,.2f}(-{drop:.1f}%), 처음 다시 넘은 날 2015.4.23 종가 {back:,.2f} (FRED NASDAQCOM, AP 2015.4.23 '15년 1개월 13일 만')\n"
        f"- 펫츠닷컴 상장 2000.2.11, 공모가 11달러 × 750만 주 = 8,250만 달러 (SEC 투자설명서, 10-K 2000 회계연도)\n"
        f"- 2000.11.7 정리 발표, 직원 320명 중 255명 해고 (SEC 8-K 2000.11.7). 상장부터 정리 발표까지 {days}일\n"
        f"- 주주 분배 0.09 + 0.075 + 0.00747 = 주당 약 0.172달러 = 공모가의 {left_pct:.1f}% (SEC 10-Q 2002년 3분기, 8-K 2004)\n"
        "- 1999년 추수감사절 퍼레이드에 양말 인형 풍선 (SEC 투자설명서)\n"
        "- 배송비가 매출의 100~110% (SEC 투자설명서), 1999년 매출총이익률 -132%, 2000.11.4까지 평생 매출 3,440만 달러 (SEC 10-K/A 감사 재무제표)\n"
        "- 이름·인터넷 주소·상표를 펫스마트의 온라인 쇼핑몰 회사 펫스마트닷컴에 37만 5천 달러에 매각(2000.12.20 계약, 인형 제외), 양말 인형은 뒤에 12만 5천 달러에 매각 (SEC 10-K 첨부 10.47, 10-Q)\n"
        f"- 츄이: 2019년 상장 당시 펫스마트 소유 (츄이 상장 공모가 보도자료), 2025 회계연도 매출 126억 달러 (SEC 10-K) → 52주로 나누면 하루 약 {chewy_r / 1e4:,.0f}만 달러\n"
        "- 아마존: 상장 직후 펫츠닷컴 지분 30.4% (펫츠닷컴 투자설명서)\n"
        f"- 아마존 주가: 1999.12.10 종가 106.69달러 → 2001.9.28 종가 5.97달러(-{amzn_drop:.1f}%) (아마존 10-K 2001, 야후 파이낸스), "
        f"2026.10.16 종가 250달러 = 2022년 20대1 액면분할을 반영한 1999년 꼭대기(5.33달러)의 약 {amzn_x:.0f}배 (야후 파이낸스)\n"
        "- 나스닥·아마존 값은 배당을 뺀 가격 기준입니다. 막대(매출 100 · 원가 232)는 매출총이익률 -132%를 알기 쉽게 바꾼 그림입니다\n\n"
        "#닷컴버블 #펫츠닷컴 #아마존 #나스닥 #경제사 #투자 #쇼츠"
    )
    return {"key": "dotcom", "file": "KR_paper_09_dotcom", "yt_title": yt_title, "desc": desc,
            "title": ["11달러 주식이 *17센트*로", "닷컴 버블 *반전 2가지*"],
            "images": {}, "beats": beats, "mood": "paper", "voice": VOICE, "tempo": TEMPO, "style": "riso"}


EPISODE = {"dotcom": dotcom}
