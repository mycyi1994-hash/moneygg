"""8편 LTCM — 노벨상 천재들의 펀드, 9개월 만에 자본 90% 증발 (그림체: 옛 신문).

숫자·사실 근거 (설명란에도 적음, 확인 2026-10-19):
  [PWG] 미국 대통령 금융시장 실무단 보고서 1999.4.28 — 1997년 말 레버리지 28대 1, 1997년 말 투자자에게 약 27억 달러를 돌려줘
        자본 48억 달러로 줄임, '자본을 줄여 레버리지를 키우기로 함'
  [GAO] 미국 회계감사원 GGD-00-67R 2000.2.23 — 1998년 1~9월 자본 90% 넘게 잃음, 9월 23일 오전 11시 30분 버크셔 해서웨이·AIG·
        골드만삭스의 2억 5천만 달러 인수 제안(12시 30분 만료) 무산, 14개 금융회사 컨소시엄(11곳 각 약 3억 달러, 소시에테 제네랄
        1억 2,500만, 파리바·리먼 각 1억 달러) = 펀드 지분 90%, 베어스턴스·크레디 아그리콜 불참, 1999년 12월 16일까지 전액 반환
  [GAO99] GGD-00-3 1999.10.29 — 1997년 말 파생상품 명목 금액 1조 달러 넘음
  [McD] 뉴욕 연준 맥도너 총재 하원 증언 1998.10.1 — 공적 자금은 한 푼도 쓰지 않음, 러시아 8월 17일 루블 절하·채무 지급 유예
  [FRH] 미국 연준 역사 에세이 — 1994년 2월 거래 시작, 수수료 뗀 수익률 1994년 20%(2월부터)·1995년 43%·1996년 41%·1997년 17%,
        1998년 8월 손실 18억 달러(44%)
  [WSJ] 월스트리트저널 1998.11.16 — 8월 21일 하루 약 5억 달러 손실, 파트너 16명 지분 16억 달러 → 3천만 달러
  [NOB] 노벨재단 — 1997년 10월 14일 발표 '파생상품 가치를 정하는 새 방법', 숄스 수상 당시 소속 'Long Term Capital Management,
        Greenwich, CT', 숄스 수상 강연 p.145 'There will be losses sustained as in many other business activities.'
  [로웬스타인] 《When Genius Failed》(2000) — 모델은 하루 3,500만 달러 넘게 잃기 어렵다고 봄 (이 책에만 있는 숫자라 출처를 밝힘)
  [연준] 베어스턴스 2008년 3월 연준 긴급 대출 (federalreserve.gov/regreform/reform-bearstearns.htm)"""

from __future__ import annotations

import datetime as dt
import math

from ..paper import pbeat
from ._kit import TEMPO, VOICE, I, year

D = dt.date


def ltcm() -> dict:
    # ---------------------------------------------------------------- 숫자 (모두 코드로 계산·검사)
    ret = {1994: 0.20, 1995: 0.43, 1996: 0.41, 1997: 0.17}            # 수수료 뗀 연 수익률 [FRH] (1994년은 2월 24일부터)
    v, grow = 1000.0, [[year("1994-02-24"), 1000.0]]
    for y, r in ret.items():
        v *= 1 + r
        grow.append([year(f"{y}-12-31"), round(v, 1)])
    end97 = v
    assert round(end97) == 2831 and 2800 < end97 < 2900                # 1,000달러 → 4년 만에 2,800달러 넘게
    cap = {"1998-01-01": 48, "1998-07-31": 41, "1998-08-21": 31, "1998-08-31": 23}   # 자본 (억 달러) [PWG][WSJ]
    aug = cap["1998-07-31"] - cap["1998-08-31"]
    assert aug == 18 and round(aug / cap["1998-07-31"] * 100) == 44     # 8월 손실 18억 달러 = 44%
    sep = cap["1998-01-01"] * 0.10                                      # [GAO] 1~9월 90% 넘게 잃음 → 10% 선 아래
    assert sep < 5                                                      # '5억 달러도 안 남음'
    banks = [300] * 11 + [125, 100, 100]                                # 컨소시엄 14곳 (백만 달러) [GAO]
    bail = sum(banks)
    assert len(banks) == 14 and bail == 3625                            # 36억 2,500만 달러
    eok, man = divmod(bail, 100)                                        # 백만 달러 → 억·만
    bail_kr = f"{eok}억 {man * 100:,}만 달러"
    assert bail_kr == "36억 2,500만 달러"
    nobel, rescue, start, funded, repaid = D(1997, 10, 14), D(1998, 9, 23), D(1994, 2, 24), D(1998, 9, 28), D(1999, 12, 16)
    mon = lambda a, b: (b.year - a.year) * 12 + (b.month - a.month) + (b.day - a.day) / 31     # noqa: E731
    assert 11 <= mon(nobel, rescue) < 12                                # 노벨상 발표 11개월 뒤 구제
    assert round(mon(start, rescue)) == 55                              # 4년 7개월 (1994.2.24 ~ 1998.9.23)
    assert mon(funded, repaid) < 15                                     # 15개월 안에 전액 반환
    lost = 1 - 30 / 1600                                                # 파트너 지분 16억 → 3천만 달러 [WSJ]
    assert round(lost * 100) == 98
    assert 2008 - 1998 == 10                                            # 베어스턴스: 10년 뒤 구제
    years, months = divmod(round(mon(start, rescue)), 12)
    assert (years, months) == (4, 7)

    # ---------------------------------------------------------------- 그림 재료
    k1 = {"pre": "", "suf": "", "dec": 0}
    chart_box = [170, 590, 950, 1180]
    cap_pts = [[year(d), float(x)] for d, x in cap.items()]
    sep_pt = [year("1998-09-22"), round(sep, 1)]
    xt98 = [[year("1998-01-01"), "1월"], [year("1998-04-01"), "4월"], [year("1998-07-01"), "7월"], [year("1998-09-01"), "9월"]]
    yt98 = [[10, "10"], [20, "20"], [30, "30"], [40, "40"], [50, "50"]]
    ring = []                                                           # 14곳 은행: LTCM 둘레 타원
    for i in range(14):
        a = -math.pi / 2 + 2 * math.pi * i / 14
        ring.append((round(540 + 410 * math.cos(a)), round(905 + 335 * math.sin(a))))
    assert all(not (x > 950 and y > 1000) and not (x < 230 and y > 1250) for x, y in ring)

    beats = [
        # ---- 훅 (0~10초): 결론 숫자 쾅 → 이름 → '반전 두 개'
        pbeat(4.6, "노벨상 수상자 두 명이 굴린 펀드가,| 9개월 만에 *자본 90% 이상*을 날렸습니다.",
              {"kind": "items", "items": [
                  I("icon", 0, name="medal", o={"label": "노벨상"}, x=185, y=740, s=0.95, rot=-0.12, enter="big", sfx=False, **{"from": 1.15}),
                  I("icon", 0, name="medal", o={"label": "노벨상"}, x=200, y=1040, s=0.95, rot=0.1, enter="big", sfx=False, **{"from": 1.15}),
                  I("text", 0, s="9개월 만에", x=660, y=600, size=78, font="hand", color="#23365e", enter="big", sfx=False, **{"from": 1.15}),
                  I("num", 0, v=90, suf="%", x=660, y=920, size=290, color="#e0383c", enter="big", **{"from": 1.2}),
                  I("text", "cap", s="1998년 1월 → 9월, 자본", x=660, y=1045, size=46, font="hand", color="#7b7466"),
                  I("stamp", "gone", s="증발", x=800, y=1185, r=112, rot=-0.22),
                  I("dust", "gone", x=660, y=900, power=1.2),
              ]},
              hook=True, mus="hook", cue={"cap": "9개월", "gone": "날렸습니다."}, shake=[(0.3, 1.0), ("gone", 0.8)],
              cam=[("gone", 580, 930, 1.05)]),
        pbeat(4.8, "이름은 롱텀 캐피털 매니지먼트.| 그런데 이 몰락엔 *반전이 두 개* 숨어 있습니다.",
              {"kind": "items", "trans": "page", "items": [
                  I("text", 0.1, s="Long-Term Capital Management", x=540, y=600, size=56, enter="type", cps=22),
                  I("text", "ltcm", s="LTCM", x=540, y=790, size=200, weight=800, enter="slam"),
                  I("underline", "ltcm", dt=0.3, x=540, y=820, w=520, width=9),
                  I("card", "two", x=330, y=1070, w=300, h=200, rot=-0.06, s="반전 ①", size=64, color="#e0383c", fill="#f6f1e6"),
                  I("card", "two", dt=0.25, x=750, y=1070, w=300, h=200, rot=0.07, s="반전 ②", size=64, color="#e0383c", fill="#f6f1e6"),
                  I("sticker", "two", dt=0.6, s="?!", x=540, y=1180, size=96),
              ]},
              hook=True, cue={"ltcm": "롱텀", "two": "반전이"}, shake=[("two", 0.6)]),
        # ---- 배경: 설립 · 드림팀 (책상 위에 손이 사진을 놓음)
        pbeat(4.8, "1994년, 살로먼 브러더스 부회장 출신| 존 메리웨더가 이 펀드를 세웁니다.",
              {"kind": "items", "group": "team", "bg": "desk", "trans": "drop", "items": [
                  I("icon", 0.2, name="ltcm_portrait", o={"label": "존 메리웨더"}, x=300, y=830, s=1.0, rot=-0.05,
                    enter="place", w=300, h=380, hand="left"),
                  I("card", "who", x=760, y=700, w=380, h=170, rot=0.04, text=[{"s": "전 살로먼 브러더스", "size": 40}, {"s": "부회장", "size": 40}],
                    font="hand", enter="place", hand="right", fill="#f3ead2"),
                  I("text", "year", s="1994. 2. 24  거래 시작", x=760, y=880, size=46, enter="type", color="#f1eee4"),
              ]},
              mus="setup", cue={"who": "살로먼", "year": "존"}),
        pbeat(5.2, "파트너엔 1997년 *노벨경제학상*을 받는| 마이런 숄스와 로버트 머튼도 있었죠.",
              {"kind": "items", "group": "team", "bg": "desk", "items": [
                  I("icon", "nobel", name="medal", o={"label": "노벨상"}, x=650, y=1110, s=0.9, rot=-0.08, enter="slam"),
                  I("icon", "nobel", dt=0.2, name="medal", o={"label": "노벨상"}, x=860, y=1090, s=0.9, rot=0.09, enter="slam"),
                  I("card", "names", x=540, y=1250, w=560, h=110, rot=-0.02, text=[{"s": "마이런 숄스 · 로버트 머튼", "size": 44}],
                    font="hand", fill="#f3ead2"),
                  I("yarn", "names", dt=0.4, x=360, y=700, to=[640, 1030], sag=0.08, pins=False),
              ]},
              hook=True, hook_cue="nobel", cue={"nobel": "노벨경제학상을", "names": "마이런"},
              cam=[("nobel", 650, 1000, 1.08)]),
        # ---- 성적: 수익률 막대 → 1,000달러가 2,831달러
        pbeat(4.6, "성적은 놀라웠습니다.| 수수료를 떼고도 1995년 *43%*, 1996년 *41%*.",
              {"kind": "items", "trans": "slide", "items": [
                  I("text", 0.1, s="연 수익률 (수수료 뗀 뒤)", x=540, y=560, size=50, font="hand", color="#7b7466"),
                  I("bar", 0.3, x=250, y=1180, w=130, h=round(20 * 11), color="#7b7466", label="1994*", val=20, suf="%"),
                  I("bar", "y95", x=430, y=1180, w=130, h=round(43 * 11), color="#e0383c", label="1995", val=43, suf="%"),
                  I("bar", "y96", x=610, y=1180, w=130, h=round(41 * 11), color="#e0383c", label="1996", val=41, suf="%"),
                  I("bar", "y96", dt=0.5, x=790, y=1180, w=130, h=round(17 * 11), color="#7b7466", label="1997", val=17, suf="%"),
                  I("circle", "y96", dt=0.9, x=520, y=650, rx=210, ry=80, width=8),
                  I("text", 0.6, s="*1994년은 2월 24일부터", x=540, y=1310, size=34, font="hand", color="#7b7466"),
              ]},
              mus="build1", cue={"y95": "1995년", "y96": "1996년"}),
        pbeat(4.6, "1994년에 천 달러를 넣었다면,| 4년 만에 *2,800달러*가 넘었을 겁니다.",
              {"kind": "items", "trans": "zoom", "items": [
                  I("chart", 0.1, t2="big", box=chart_box, data=grow, xr=[1994.0, 1998.05], yr=[0, 3200],
                    xt=[[1994.15, "1994"], [1995, "1995"], [1996, "1996"], [1997, "1997"], [1997.99, "1998"]],
                    yt=[[1000, "1,000"], [2000, "2,000"], [3000, "3,000"]], label="1,000달러를 넣었다면",
                    ref={"y": 1000, "label": "넣은 돈 1,000달러", "t": 0.3, "lx": 560}, tip={**k1, "suf": "달러"}, fill="rgba(198,22,28,0.08)",
                    marks=[{"x": grow[-1][0], "label": f"{round(end97):,}달러", "t": "big", "dy": -60, "dx": -60, "size": 48}]),
                  I("sticker", "big", dt=0.5, s="2.8배!", x=420, y=760, size=90, rot=-0.1),
              ]},
              cue={"big": "2,800달러가"}),
        # ---- 비결 = 빚 (1달러로 28달러) · 파생상품 1조 달러
        pbeat(5.0, "비결은 빚이었습니다.| 자기 돈 1달러로 *28달러어치*를 굴렸죠.",
              {"kind": "items", "trans": "drop", "items": (
                  [I("text", 0.1, s="1997년 말", x=540, y=560, size=50, font="hand", color="#7b7466"),
                   I("icon", "one", name="coins", o={"n": 1}, x=430, y=1180, s=1.0),
                   I("text", "one", dt=0.15, s="자기 돈 1", x=430, y=1290, size=48, font="hand")]
                  + [I("icon", "big", dt=0.02 * i - 0.25, name="coins", o={"n": 1}, x=720, y=1180 - 19 * i, s=1.0, enter="pop", sfx=False)
                     for i in range(28)]
                  + [I("text", "big", dt=0.35, s="굴린 돈 28", x=720, y=1290, size=48, font="hand", color="#e0383c"),
                     I("text", "big", dt=0.3, s="28 : 1", x=440, y=770, size=130, color="#e0383c", enter="slam"),
                     I("arrow", "big", dt=0.45, x=470, y=1120, to=[650, 920], bend=0.2, color="#e0383c")])},
              hook=True, hook_cue="big", cue={"one": "1달러로", "big": "28달러어치를"}, shake=[("big", 0.5)],
              quip=("big", "빚이 28배?!", 0.4),
              sfx=[{"cue": "big", "at": -0.25, "type": "roll", "dur": 0.6, "gain": 0.3}]),
        pbeat(3.8, "파생상품 계약 규모는| *1조 달러*가 넘었고요.",
              {"kind": "items", "trans": "slide", "items": (
                  [I("text", 0.1, s="파생상품 계약 (명목 금액)", x=540, y=580, size=48, font="hand", color="#7b7466")]
                  + [I("icon", "tril", dt=0.07 * i, name="bundle", o={"n": 5, "label": "$"}, x=300 + (i % 4) * 160, y=1180 - (i // 4) * 70,
                       s=0.5, enter="drop", sfx=i % 3 == 0 and None) for i in range(10)]
                  + [I("num", "tril", v=1, suf="조 달러+", x=540, y=820, size=160, color="#e0383c", enter="slam")])},
              cue={"tril": "1조"}, shake=[("tril", 0.5)]),
        # ---- 몰락: 러시아 → 8월 21일 하루 5억 달러 → 모델은 3,500만 → 8월 18억 → 9월 90%
        pbeat(4.6, "그런데 1998년 8월 17일,| 러시아가 *빚을 못 갚겠다고* 선언합니다.",
              {"kind": "items", "trans": "tear", "items": [
                  I("map", 0, proj={"lon0": -18, "lat0": 50, "kx": 4.6},
                    hi=[{"iso": "RUS", "t": "ru", "color": "#e0383c"}],
                    pins=[{"lon": 37.6, "lat": 55.75, "t": "ru", "label": "모스크바"},
                          {"lon": -73.6, "lat": 41.03, "t": "hit", "label": "LTCM (그리니치)", "dy": 60}],
                    routes=[{"pts": [[37.6, 55.75], [10, 58], [-30, 54], [-73.6, 41.03]], "t": "ru", "dur": 1.2, "color": "#e0383c"}]),
                  I("text", 0.1, s="1998. 8. 17", x=540, y=560, size=64, enter="type", cps=16, stroke="#efe9da"),
                  I("stamp", "hit", s="지급 유예", x=760, y=1150, r=110, rot=-0.15),
              ]},
              mus="stop", cue={"ru": "러시아가", "hit": "선언합니다."}),
        pbeat(4.4, "나흘 뒤 8월 21일 금요일,| 하루 만에 *약 5억 달러*가 사라집니다.",
              {"kind": "items", "trans": "flash", "items": [
                  I("icon", 0.05, name="calendar", o={"top": "1998", "label": "8.21", "size": 52}, x=280, y=660, s=1.15, rot=-0.06),
                  I("text", 0.4, s="금요일", x=280, y=800, size=50, font="hand", color="#e0383c"),
                  I("text", "day", s="하루 만에", x=700, y=640, size=64, font="hand"),
                  I("num", "loss", v=5, pre="약 ", suf="억 달러", x=660, y=920, size=140, color="#e0383c", enter="slam"),
                  I("icon", "loss", dt=0.3, name="arrowDown", x=860, y=1130, s=0.9),
                  I("text", "loss", dt=0.6, s="자본 31억 달러로 (월스트리트저널)", x=500, y=1080, size=36, font="hand", color="#7b7466"),
              ]},
              hook=True, hook_cue="loss", cue={"day": "하루", "loss": "약"}, shake=[("loss", 0.9)], quip=("loss", "하루에?!", 0.2),
              react="shock"),
        pbeat(5.6, "로웬스타인의 책에 따르면, 모델은| 하루 손실이 *3,500만 달러*를 넘기 어렵다고 봤죠.",
              {"kind": "items", "trans": "slide", "items": [
                  I("text", 0.1, s="로저 로웬스타인 《When Genius Failed》", x=540, y=560, size=36, font="hand", color="#7b7466"),
                  I("icon", 0.3, name="computer", o={"text": "최대 -3,500만"}, x=300, y=780, s=1.15),
                  I("speech", "model", x=420, y=1010, s="걱정 마세요!", tail=[330, 900], size=44),
                  I("bar", "model", x=640, y=1200, w=150, h=36, color="#7b7466", label="모델 예상", val="3,500만", vs=40),
                  I("bar", "model", dt=0.9, x=850, y=1200, w=150, h=520, color="#e0383c", label="실제", val="약 5억", vs=46, dur=0.9),
              ]},
              cue={"model": "3,500만"}, react="think"),
        pbeat(4.6, "8월 한 달에만 *18억 달러*,| 자본의 44%가 날아갔습니다.",
              {"kind": "items", "group": "cap", "trans": "crumple", "items": [
                  I("chart", 0.05, t2="pct", box=chart_box, data=cap_pts, xr=[1998.0, 1998.8], yr=[0, 55], xt=xt98, yt=yt98,
                    label="LTCM 자본 (억 달러)", ref={"y": 48, "label": "1월 48억", "t": 0.2, "lx": 360}, tip={**k1, "suf": "억"},
                    marks=[{"x": cap_pts[1][0], "label": "41억", "t": "aug", "dy": -56, "dx": -40},
                           {"x": cap_pts[3][0], "label": "23억", "t": "pct", "dy": -20, "dx": -90}]),
                  I("num", "aug", v=18, pre="-", suf="억 달러", x=400, y=1010, size=92, color="#e0383c", enter="slam"),
                  I("stamp", "pct", dt=0.3, s="-44%", x=440, y=1160, r=88, rot=-0.18),
              ]},
              cue={"aug": "18억", "pct": "44%가"}, shake=[("pct", 0.5)]),
        pbeat(4.0, "9월엔 1월 자본의| *90% 넘게*가 사라졌죠.",
              {"kind": "items", "group": "cap", "items": [
                  I("chart", 0.05, t2="ninety", box=chart_box, data=[cap_pts[3], sep_pt], xr=[1998.0, 1998.8], yr=[0, 55],
                    axis="rgba(0,0,0,0)", tip={**k1, "pre": "", "suf": "억"},
                    marks=[{"x": sep_pt[0], "label": "5억도 안 남음", "t": "ninety", "dy": 0, "dx": -190, "size": 46}]),
                  I("num", "ninety", v=90, suf="% 증발", x=420, y=815, size=112, color="#e0383c", enter="slam"),
              ]},
              hook=True, hook_cue="ninety", cue={"ninety": "90%"}, shake=[("ninety", 0.9)], react="sad"),
        # ---- 구제: 버핏 쪽 제안(한 시간 만료) → 14곳 36억 2,500만 달러 → 세금 0 · 15개월 안에 반환 → 베어스턴스
        pbeat(5.4, "9월 23일 오전 11시 반,| 버핏의 버크셔 해서웨이 쪽에서| *2억 5천만 달러*에 사겠다는 제안이 옵니다.",
              {"kind": "ltcm_offer", "group": "offer", "bg": "desk", "trans": "drop", "phase": 0, "cx": 820, "cy": 640, "items": [
                  I("card", 0.3, x=400, y=930, w=480, h=560, rot=-0.04, lines=True, fill="#f6f1e6", enter="place", hand="bottom", text=[
                      {"s": "인수 제안서", "y": -200, "size": 54, "font": "serif"},
                      {"s": "버크셔 해서웨이", "y": -110, "size": 40},
                      {"s": "AIG · 골드만삭스", "y": -60, "size": 40},
                      {"s": "1998. 9. 23", "y": 10, "size": 40}]),
                  I("text", "offer", s="2억 5천만 달러", x=400, y=1080, size=70, color="#e0383c", enter="slam"),
                  I("text", "offer", dt=0.4, s="12:30 마감", x=400, y=1160, size=44, font="hand", color="#e0383c"),
              ]},
              mus="build2", cue={"offer": "2억"}),
        pbeat(4.2, "답할 시간은 *딱 한 시간*.| 12시 반이 지나자 제안은 사라졌습니다.",
              {"kind": "ltcm_offer", "group": "offer", "bg": "desk", "phase": 1, "cx": 820, "cy": 640, "items": [
                  I("stamp", "gone", s="만료", x=420, y=900, r=120, rot=-0.25),
                  I("sticker", "hour", s="1시간!", x=820, y=920, size=80, rot=0.08),
              ]},
              cue={"spin": "12시", "hour": "딱", "gone": "사라졌습니다."},
              sfx=[{"cue": "spin", "type": "roll", "dur": 1.2, "gain": 0.3}]),
        pbeat(6.2, "결국 뉴욕 연준이 불러 모은 금융회사 14곳이| *36억 2,500만 달러*를 넣어 LTCM을 살립니다.",
              {"kind": "items", "group": "rescue", "bg": "cork", "trans": "burn", "burnAt": [0.42, 0.5], "items": (
                  [I("card", 0.1, x=540, y=830, w=320, h=150, rot=0.02, s="LTCM", size=84, font="serif", fill="#f3ead2")]
                  + [I("icon", "banks", dt=0.08 * i, name="bank", x=x, y=y, s=0.36, enter="pop", sfx=i % 2 == 0 and None)
                     for i, (x, y) in enumerate(ring)]
                  + [I("yarn", "banks", dt=0.4 + 0.08 * i, x=x, y=y, to=[540 + (x - 540) * 0.25, 830 + (y - 905) * 0.25], sag=0.05, pins=False,
                       sfx=False) for i, (x, y) in enumerate(ring)]
                  + [I("text", "banks", dt=0.2, s="14곳", x=540, y=930, size=60, font="hand", color="#e0383c"),
                     I("text", "cash", s=bail_kr, x=540, y=1035, size=80,
                       color="#e0383c", enter="slam", stroke="#f6f1e6")])},
              hook=True, hook_cue="cash", mus_extra=[("drop", "cash")], cue={"banks": "14곳이", "cash": "36억"},
              shake=[("cash", 1.0)], sfx=[{"cue": "banks", "type": "roll", "dur": 1.0, "gain": 0.25}]),
        pbeat(4.4, "세금은 한 푼도 안 들었고,| 돈은 *15개월 안에* 전부 돌아왔습니다.",
              {"kind": "items", "trans": "slide", "items": [
                  I("text", 0.1, s="세금", x=300, y=590, size=60, font="hand"),
                  I("icon", 0.2, name="piggy", x=300, y=790, s=0.95),
                  I("stamp", "tax", s="0원", x=300, y=800, r=100, rot=-0.15),
                  I("icon", "back", name="bank", x=780, y=700, s=0.7),
                  I("arrow", "back", dt=0.2, x=560, y=1000, to=[740, 800], bend=-0.25, color="#c4161c"),
                  I("icon", "back", dt=0.3, name="calendar", o={"top": "1999", "label": "12.16", "size": 46}, x=790, y=1040, s=0.85, rot=0.05),
                  I("text", "back", dt=0.6, s="15개월 안에 전액 반환", x=540, y=1270, size=50, font="hand", color="#c4161c"),
              ]},
              mus="setup", cue={"tax": "세금은", "back": "15개월"}, quip=("back", "다행…", 0.4), react="happy"),
        pbeat(4.6, "끝까지 빠진 베어스턴스는| 10년 뒤 2008년, *자기가 구제*를 받게 되죠.",
              {"kind": "items", "trans": "slide", "items": [
                  I("icon", 0.1, name="bank", o={"label": "베어스턴스", "size": 34}, x=330, y=860, s=1.1),
                  I("speech", 0.6, s="우린 빠질게요", x=420, y=600, tail=[350, 720], size=46),
                  I("icon", "y08", name="calendar", o={"top": "10년 뒤", "label": "2008", "size": 54}, x=780, y=720, s=1.1, rot=0.06),
                  I("stamp", "save", s="구제", x=780, y=1050, r=105, rot=-0.18),
                  I("text", "save", dt=0.4, s="연준 긴급 대출", x=560, y=1230, size=46, font="hand", color="#e0383c"),
              ]},
              cue={"y08": "10년", "save": "자기가"}, quip=("save", "인생 몰라", 0.2)),
        # ---- 반전 1: 노벨상 기록의 소속 = LTCM · 수상 강연 '손실은 생길 것' · 1년도 안 돼 자기 펀드에서
        pbeat(5.0, "첫 번째 반전.| 노벨상 기록에 적힌 숄스의 소속이| 바로 *LTCM*입니다.",
              {"kind": "items", "dark": True, "trans": "tear", "items": [
                  I("text", 0.15, s="반전 1", x=540, y=560, size=76, font="hand", color="#f1eee4"),
                  I("card", "rec", x=540, y=880, w=860, h=360, rot=-0.02, fill="#f3ead2", text=[]),
                  I("text", "rec", dt=-0.3, s="1997 노벨경제학상", x=540, y=770, size=44, enter="type", cps=30, color="#23365e"),
                  I("text", "rec", dt=0.15, s="Myron S. Scholes", x=540, y=850, size=56, enter="type", cps=30, color="#23365e"),
                  I("text", "rec", dt=0.75, s="소속: Long Term Capital Management", x=540, y=960, size=42, enter="type", cps=36, color="#c4161c"),
                  I("circle", "rev", x=540, y=945, rx=390, ry=58, width=9, color="#ff6b6b"),
              ]},
              hook=True, mus="drop", mus_cue="rev", hook_cue="rev", cue={"rec": "노벨상", "rev": "LTCM입니다."},
              shake=[("rev", 0.6)]),
        pbeat(5.0, "수상 강연에서 그는 이렇게 말했죠.| *손실은 생길 것이다*.",
              {"kind": "items", "trans": "zoom", "film": True, "items": [
                  I("card", 0.1, x=540, y=900, w=900, h=540, rot=-0.02, lines=True, fill="#f3ead2",
                    text=[{"s": "Nobel Lecture · 1997. 12 · 숄스", "y": -190, "size": 40, "font": "serif"}]),
                  I("text", 0.25, s="There will be losses", x=540, y=860, size=62, enter="type", cps=24),
                  I("text", 1.15, s="sustained…", x=540, y=950, size=62, enter="type", cps=22),
                  I("text", "q", s="손실은 생길 것이다", x=540, y=1080, size=78, color="#c4161c", enter="slam"),
              ]},
              mus="tension", cue={"q": "손실은"}, sfx=[{"at": 0.0, "type": "projector", "dur": 2.5, "gain": 0.22}]),
        pbeat(4.2, "그리고 1년도 안 돼,| 그 손실이 *자기 펀드*에서 터졌습니다.",
              {"kind": "items", "trans": "flash", "items": [
                  I("icon", 0.1, name="medal", o={"label": "노벨상"}, x=320, y=800, s=1.15, rot=-0.08),
                  I("arrow", "boom", x=420, y=760, to=[640, 820], bend=-0.2, color="#e0383c"),
                  I("card", "boom", x=780, y=860, w=330, h=170, rot=0.04, s="LTCM", size=80, font="serif", fill="#f3ead2"),
                  I("icon", "boom", dt=0.25, name="bomb", x=780, y=1110, s=0.75),
                  I("stamp", "own", s="자기 펀드", x=520, y=1130, r=112, rot=-0.16),
              ]},
              cue={"boom": "손실이", "own": "자기"}, shake=[("own", 0.7)], quip=("own", "본인 얘기?!", 0.15)),
        # ---- 반전 2: 내보낸 투자자가 오히려 운이 좋았다 (27억 달러 돌려줌 → 파트너는 거의 다 잃음)
        pbeat(4.4, "두 번째 반전.| *쫓겨난 투자자들*이 오히려 운이 좋았습니다.",
              {"kind": "items", "dark": True, "trans": "tear", "items": [
                  I("text", 0.15, s="반전 2", x=540, y=600, size=76, font="hand", color="#f1eee4"),
                  I("text", "out", s="쫓겨난 투자자들이", x=540, y=820, size=80, color="#f1eee4", enter="wipe", w=900, h=90),
                  I("text", "luck", dt=-0.45, s="오히려 운이 좋았다", x=540, y=980, size=86, color="#ffffff", enter="wipe", w=900, h=100, dur=0.4),
                  I("underline", "luck", dt=0.05, x=540, y=1010, w=700, width=9, color="#ff6b6b"),
              ]},
              hook=True, mus="stop", cue={"out": "쫓겨난", "luck": "운이"}),
        pbeat(5.8, "1997년 말 LTCM은| 바깥 투자자에게 *27억 달러*를 돌려보냈습니다.| 빚을 늘려 더 크게 걸려고요.",
              {"kind": "items", "group": "door", "trans": "drop", "items": [
                  I("icon", 0.1, name="ltcm_door", x=760, y=1120, s=1.0),
                  I("icon", "give", name="person", x=520, y=1080, s=0.8, enter="pop"),
                  I("icon", "give", dt=0.15, name="person", x=360, y=1100, s=0.8, enter="pop"),
                  I("icon", "give", dt=0.3, name="person", x=200, y=1080, s=0.8, enter="pop"),
                  I("icon", "cash", name="moneybag", x=440, y=1150, s=0.45, enter="drop"),
                  I("icon", "cash", dt=0.15, name="moneybag", x=280, y=1170, s=0.45, enter="drop"),
                  I("num", "cash", v=27, suf="억 달러", x=380, y=700, size=110, color="#c4161c", enter="slam", out="end"),
                  I("arrow", "cash", dt=0.3, x=640, y=760, to=[300, 880], bend=0.25, color="#c4161c", out="end"),
                  I("text", "lev", s="빚 늘려 더 크게!", x=760, y=560, size=58, font="hand", color="#c4161c", out="end"),
              ]},
              mus="build2", cue={"give": "바깥", "cash": "27억", "lev": "빚을"}),
        pbeat(5.6, "돈을 돌려받은 쪽은 수익을 챙겨 나갔고,| 남은 파트너들은 *자기 돈을 거의 다* 잃었죠.",
              {"kind": "items", "group": "door", "items": [
                  I("sticker", "kept", s="수익 챙김", x=330, y=930, size=64, color="#5f8a4b", rot=-0.08),
                  I("card", "part", x=740, y=560, w=420, h=130, rot=0.03, s="남은 파트너 16명", size=44, fill="#f3ead2"),
                  I("num", "part", dt=0.5, v0=1.6e9, v=3e7, fmt="kr", suf=" 달러", rollAt=0.3, roll=0.9, x=740, y=720, size=78,
                    color="#c4161c", enter="slam"),
                  I("text", "part", dt=0.8, s="월스트리트저널 1998.11 · 16억 → 3천만", x=600, y=780, size=34, font="hand", color="#7b7466"),
                  I("stamp", "most", dt=0.1, s=f"-{round(lost * 100)}%", x=760, y=1040, r=100, rot=-0.2),
              ]},
              hook=True, hook_cue="most", mus_extra=[("drop", "most")], cue={"kept": "수익을", "part": "남은", "most": "거의"},
              shake=[("most", 0.8)], react="shock"),
        # ---- 마무리: 이름은 '롱텀' → 4년 7개월 → 댓글 A/B
        pbeat(5.0, f"이름은 '롱텀', 장기 자본이었지만| 구제받기까지 *{years}년 {months}개월*이었습니다.",
              {"kind": "items", "trans": "page", "items": [
                  I("text", 0.1, s="Long-Term = 장기", x=540, y=580, size=64, font="serif"),
                  I("icon", "span", name="calendar", o={"top": "시작", "label": "94.2", "size": 46}, x=230, y=820, s=0.9, rot=-0.06),
                  I("icon", "span", dt=0.3, name="calendar", o={"top": "구제", "label": "98.9", "size": 46}, x=850, y=820, s=0.9, rot=0.06),
                  I("span", "span", dt=0.4, x=540, y=830, w=440, label="", dur=0.6),
                  I("text", "ym", s=f"{years}년 {months}개월", x=540, y=1060, size=130, color="#c4161c", enter="slam"),
                  I("sticker", "ym", dt=0.6, s="롱텀?", x=780, y=1230, size=76, rot=0.1),
              ]},
              hook=True, hook_cue="ym", mus="setup", cue={"span": "장기", "ym": f"{years}년"}, shake=[("ym", 0.6)]),
        pbeat(5.6, "천재들이 무너진 진짜 이유,| *A는 너무 큰 빚, B는 지나친 자신감*.| 댓글로 골라 주세요!",
              {"kind": "ab", "trans": "drop", "q": "천재들이 무너진 이유", "a": "너무 큰\n빚", "b": "지나친\n자신감",
               "foot": "댓글로 A, B 골라 주세요!"},
              mus="outro", react="point", cue={"a": "A는", "b": "B는", "foot": "댓글로"},
              sfx=[{"cue": "a", "type": "slap", "gain": 0.4}, {"cue": "b", "type": "slap", "gain": 0.4}]),
    ]
    yt_title = "노벨상 천재 2명의 펀드, 9개월 만에 자본 90% 날린 진짜 이유"
    desc = (
        "노벨경제학상 수상자 2명이 파트너였던 헤지펀드 LTCM(롱텀 캐피털 매니지먼트). 1998년 1월부터 9월까지 9개월 만에 "
        "자본의 90% 이상을 잃고, 월가 금융회사 14곳이 36억 2,500만 달러를 넣어 살려야 했습니다. 그런데 이 몰락에는 반전이 두 개 있습니다. "
        "노벨상 기록에 적힌 숄스의 소속이 바로 LTCM이었고, 일찍 돈을 돌려받고 쫓겨난 투자자들이 오히려 운이 좋았습니다.\n\n"
        "천재들이 무너진 진짜 이유, 너무 큰 빚 A vs 지나친 자신감 B? 댓글로 골라 주세요.\n\n"
        "자료 (확인한 숫자)\n"
        "- 1994년 2월 24일 거래 시작, 살로먼 브러더스 부회장 출신 존 메리웨더 설립 (미국 연준 역사 에세이 'Near Failure of LTCM', "
        "대통령 금융시장 실무단 보고서 1999.4)\n"
        "- 마이런 숄스·로버트 머튼: 1997년 10월 14일 노벨경제학상 발표, '파생상품 가치를 정하는 새 방법' (노벨재단 보도자료)\n"
        "- 수수료 뗀 수익률 1994년 20%(2월부터), 1995년 43%, 1996년 41%, 1997년 17% (연준 역사 에세이). "
        "1,000달러가 2,831달러가 된다는 계산은 이 수익률을 곱한 것\n"
        "- 1997년 말 레버리지 28대 1, 투자자에게 약 27억 달러를 돌려줘 자본 48억 달러로 줄이고 '자본을 줄여 레버리지를 키움' "
        "(대통령 금융시장 실무단 보고서 1999.4.28)\n"
        "- 1997년 말 파생상품 명목 금액 1조 달러 넘음 (미국 회계감사원 GGD-00-3, 1999.10)\n"
        "- 1998년 8월 17일 러시아 루블 절하·채무 지급 유예 (뉴욕 연준 맥도너 총재 하원 증언 1998.10.1)\n"
        "- 8월 21일 금요일 하루 약 5억 달러 손실, 자본 31억 달러로 (월스트리트저널 1998.11.16)\n"
        "- 모델은 하루 3,500만 달러 넘게 잃기 어렵다고 봄: 로저 로웬스타인 《When Genius Failed》(2000)에 나오는 숫자\n"
        "- 8월 한 달 손실 18억 달러(44%), 자본 7월 말 41억 → 8월 말 23억 달러 (대통령 금융시장 실무단 보고서, 월스트리트저널, 연준 역사 에세이)\n"
        "- 1998년 1~9월 자본 90% 넘게 잃음 (미국 회계감사원 GGD-00-67R, 2000.2.23). 그래프는 확인된 날짜의 값을 이은 것이고 "
        "9월 값은 '90% 넘게 잃음'에 따라 1월의 10% 선 아래로 표시함\n"
        "- 9월 23일 오전 11시 30분 버크셔 해서웨이·AIG·골드만삭스의 2억 5천만 달러 인수 제안, 12시 30분 만료로 무산 (회계감사원)\n"
        "- 14개 금융회사가 36억 2,500만 달러(11곳 각 약 3억 달러, 소시에테 제네랄 1억 2,500만, 파리바·리먼 각 1억 달러)로 지분 90% 인수, "
        "베어스턴스·크레디 아그리콜 불참, 1999년 12월 16일까지 전액 반환 (회계감사원)\n"
        "- 공적 자금은 한 푼도 쓰지 않음 (맥도너 총재 증언)\n"
        "- 베어스턴스 2008년 3월 연준 긴급 대출 (federalreserve.gov)\n"
        "- 숄스 수상 당시 소속 'Long Term Capital Management, Greenwich, CT' (노벨재단), 수상 강연 p.145 "
        "'There will be losses sustained as in many other business activities.' (노벨재단 강연 원문)\n"
        "- 파트너 16명 지분 16억 → 3천만 달러 (월스트리트저널 1998.11.16, 로웬스타인은 19억 달러가 사라졌다고 씀)\n"
        "- 그림은 모두 직접 그린 일러스트이며 실제 인물 사진이 아닙니다\n\n"
        "#LTCM #노벨상 #헤지펀드 #레버리지 #경제사 #투자 #쇼츠"
    )
    return {"key": "ltcm", "file": "KR_paper_08_ltcm", "yt_title": yt_title, "desc": desc,
            "title": ["노벨상 천재들의 펀드", "*9개월 만에 90%* 증발"],
            "images": {}, "geo": "assets/geo/world.json", "beats": beats, "mood": "paper",
            "voice": VOICE, "tempo": TEMPO, "style": "news"}


EPISODE = {"ltcm": ltcm}
