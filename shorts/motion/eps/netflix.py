"""10편 · 블록버스터와 넷플릭스 — "넷플릭스를 5천만 달러에 살 기회를 비웃은 회사" (그림체: 종이 콜라주).

숫자·사실 근거 (설명란에도 적음):
  2000년 블록버스터가 넷플릭스를 5천만 달러에 살 기회를 거절 — 위키백과 Blockbuster, 마크 랜돌프 《That Will Never Work》(2019),
    CNBC 2020.9.22 (헤이스팅스: 넷플릭스가 블록버스터의 온라인 사업이 되겠다), 전 넷플릭스 CFO 배리 매카시 2008 "laughed us out of their office"
  랜돌프: 안티오코가 "웃음을 참느라 애썼다" (Inc., 회고록) · 넷플릭스 시가총액 2,936억 8천만 달러 (2026.10.16 종가 기준, stockanalysis.com)
  블록버스터: 1985.10.19 댈러스 1호점 · 2004년 매장 9,094개·직원 84,300명 · 2004.8.11 온라인 대여 · 2005년 연체료 폐지 ·
    2006년 토털 액세스, 2006년 말 220만 명 · 2007년 7월 안티오코 퇴진 · 2010.9.23 파산 보호 신청(빚 약 9억 달러) ·
    2011.4.6 디시 네트워크가 3억 2천만 달러에 인수 · 오리건주 벤드 매장 하나만 남음 (위키백과)
  2000년 연체료 약 8억 달러 = 매출의 16% (NBC 뉴스 2010)
  넷플릭스: 2006년 말 가입자 600만 명, 2007년 1분기 5만 5천 명 감소, 2010년 2천만 명 (CNBC 2020)
  헤이스팅스 2009 "If it hadn't been for their debt, they could have killed us" · 안티오코 2011 HBR: 온라인 전략이 사실상 버려졌다 (CNBC 인용)
  '아폴로 13 연체료 40달러' 탄생 이야기: 랜돌프 "It never happened", "convenient fiction", 초기엔 넷플릭스도 연체료를 받음 (WBUR 2019, 회고록)
"""

from __future__ import annotations

from ..paper import pbeat
from ._kit import TEMPO, VOICE, I

INK, RED, GRAY = "#23365e", "#e0383c", "#7b7466"


def netflix() -> dict:
    offer, cap = 50_000_000, 293_680_000_000                      # 2000년 제안 · 2026.10.16 시가총액
    ratio = cap / offer
    assert round(ratio) == 5874 and round(ratio, -2) == 5900
    cap_eok = round(cap / 1e8)                                    # 2,937억 달러
    assert cap_eok == 2937
    stores, staff = 9_094, 84_300
    late, late_pct = 800_000_000, 16
    ta_subs, nf_subs, nf_drop, nf_2010 = 2_200_000, 6_000_000, 55_000, 20_000_000
    debt, dish = 900_000_000, 320_000_000
    assert (round(late / 1e8), round(debt / 1e8), dish // 10_000_000) == (8, 9, 32)
    ap13 = 40

    beats = [
        # ---- 훅
        pbeat(4.2, "2000년, 넷플릭스를| *5천만 달러*에 살 수 있었던 회사가 있습니다.",
              {"kind": "items", "items": [
                  I("text", 0, s="2000년, 이 회사를 살 수 있었다", x=540, y=590, size=52, font="hand", color=INK, enter="big", **{"from": 1.3}),
                  I("icon", 0, name="netflix_mailer", x=540, y=760, s=1.1, o={"label": "넷플릭스"}, enter="big", **{"from": 1.2}),
                  I("text", 0, s="5천만 달러", x=540, y=1060, size=150, color=RED, enter="big", **{"from": 2.2}),
                  I("underline", "price", x=540, y=1095, w=620),
                  I("sticker", "could", s="단돈!", x=880, y=930, size=72, rot=0.12),
              ]},
              hook=True, mus="hook", cue={"price": "5천만", "could": "있었던"}, shake=[(0.3, 1.0), ("price", 0.7)]),
        pbeat(4.0, f"지금 넷플릭스 몸값은 {cap_eok:,}억 달러,| 무려 *{round(ratio, -2):,.0f}배*입니다.",
              {"kind": "items", "trans": "zoom", "items": [
                  I("text", 0.1, s="넷플릭스 시가총액 (2026.10.16)", x=540, y=600, size=42, font="hand", color=GRAY),
                  I("num", "now", v=cap, v0=offer, roll=1.0, fmt="kr", suf=" 달러", x=540, y=760, size=110, color=INK, enter="slam"),
                  I("arrow", "now", dt=0.3, x=540, y=820, to=[540, 930], color=RED, bend=0.0),
                  I("num", "times", v=round(ratio, -2), pre="약 ", suf="배", x=540, y=1080, size=170, color=RED, enter="slam"),
              ]},
              hook=True, hook_cue="times", cue={"now": "몸값은", "times": "무려"}, quip=("times", "5,900배?!", 0.6), react="shock"),
        pbeat(4.6, "그 회사는 블록버스터.| 그런데 이 이야기엔 다들 모르는 *반전이 두 개* 있습니다.",
              {"kind": "items", "bg": "cork", "trans": "page", "items": [
                  I("icon", 0.1, name="netflix_store", x=540, y=720, s=1.2, o={"sign": "BLOCKBUSTER"}, enter="place", w=440, h=330),
                  I("card", "twist", x=300, y=1120, w=300, h=170, rot=-0.06, s="반전 1 ?", size=56, color=RED, seed=21),
                  I("card", "twist", dt=0.3, x=780, y=1120, w=300, h=170, rot=0.05, s="반전 2 ?", size=56, color=RED, seed=22),
                  I("yarn", "twist", dt=0.5, x=540, y=900, to=[300, 1050]),
                  I("yarn", "twist", dt=0.75, x=540, y=900, to=[780, 1050]),
              ]},
              hook=True, hook_cue="twist", cue={"twist": "반전이"}),
        # ---- 블록버스터 전성기 · 연체료
        pbeat(4.6, f"1985년 댈러스에서 시작한 비디오 대여점 블록버스터는| 2004년 매장 *{stores:,}개*까지 커졌죠.",
              {"kind": "items", "trans": "slide", "geo": True, "items": [
                  I("map", 0, proj={"lon0": -97, "lat0": 38, "kx": 11}, hi=[{"iso": "USA", "t": 0.2, "color": "#d9a53f"}],
                       pins=[{"lon": -96.8, "lat": 32.78, "t": "dallas", "label": "댈러스 1985"}], grid=False),
                  I("card", "peak", x=690, y=1120, w=470, h=230, rot=0.03, seed=31, text=[
                      {"s": "2004년 전성기", "y": -60, "size": 40, "font": "hand", "color": GRAY},
                      {"s": f"매장 {stores:,}개", "y": 10, "size": 62, "font": "serif", "color": RED},
                      {"s": f"직원 {staff:,}명", "y": 75, "size": 44, "font": "serif", "color": INK}]),
              ]},
              cue={"dallas": "댈러스에서", "peak": "2004년"}, cam=[("dallas", 560, 900, 1.25, 1.0)]),
        pbeat(4.8, f"돈줄 중 하나는 연체료.| 2000년 한 해 연체료만 *약 {round(late / 1e8)}억 달러*,| 매출의 {late_pct}%였죠.",
              {"kind": "items", "trans": "drop", "items": [
                  I("icon", 0.1, name="netflix_vhs", x=300, y=760, s=1.3, o={"label": "반납 늦음!"}, enter="drop"),
                  I("icon", 0.3, name="clock", x=300, y=1060, s=0.9, o={"speed": 3}),
                  I("num", "fee", v=round(late / 1e8), v0=0, roll=0.7, pre="약 ", suf="억 달러", x=740, y=760, size=96, color=RED, enter="slam"),
                  I("text", "fee", dt=0.3, s="2000년 연체료", x=740, y=640, size=44, font="hand", color=GRAY),
                  I("bar", "pct", x=640, y=1180, w=110, h=60, color=RED, val=f"{late_pct}%", label="연체료"),
                  I("bar", "pct", dt=0.2, x=840, y=1180, w=110, h=310, color="#c9b49a", val=f"{100 - late_pct}%", label="나머지"),
              ]},
              hook=True, hook_cue="fee", cue={"fee": "연체료만", "pct": "매출의"}, quip=("fee", "8억?!", 0.5)),
        # ---- 2000년 제안
        pbeat(5.4, "같은 해, 넷플릭스 창업자들이 블록버스터를 찾아갑니다.| 우리를 *5천만 달러*에 사서| 온라인 사업을 맡겨 달라고요.",
              {"kind": "items", "bg": "desk", "trans": "slide", "items": [
                  I("card", 0.2, x=540, y=830, w=760, h=470, rot=-0.02, lines=True, seed=41, enter="place", text=[]),
                  I("text", 0.5, s="제안서 · 2000년", x=540, y=680, size=42, font="serif", color=GRAY, enter="type", cps=14),
                  I("text", "deal", s="넷플릭스를 5천만 달러에", x=540, y=800, size=56, color=INK, enter="type", cps=10),
                  I("text", "online", s="→ 블록버스터의 온라인 사업으로", x=540, y=900, size=46, font="hand", color=RED),
                  I("icon", "deal", dt=0.4, name="netflix_mailer", x=300, y=1180, s=0.6, o={"label": "넷플릭스"}, enter="pop"),
              ]},
              cue={"deal": "5천만", "online": "온라인"}),
        pbeat(4.6, "공동창업자 랜돌프에 따르면, CEO 안티오코는| *웃음을 참느라* 애썼다고 합니다.",
              {"kind": "items", "trans": "slide", "items": [
                  I("icon", 0.1, name="person", x=470, y=1000, s=1.6, o={"tie": True}, enter="drop"),
                  I("text", 0.4, s="CEO 존 안티오코", x=470, y=1230, size=42, font="hand", color=INK),
                  I("speech", "laugh", s="(웃음 참는 중…)", x=470, y=690, tail=[470, 860], size=50),
                  I("note", "laugh", dt=0.4, x=800, y=780, w=300, h=260, rot=0.05, text=[
                      {"s": "랜돌프 회고록", "y": -50, "size": 38}, {"s": "“웃음을", "y": 20, "size": 52, "color": RED},
                      {"s": "참느라 애썼다”", "y": 80, "size": 52, "color": RED}]),
              ]},
              hook=True, hook_cue="laugh", cue={"laugh": "웃음을"}, quip=("laugh", "웃었다고?", 0.8)),
        pbeat(5.2, "결과는 거절.| 넷플릭스 재무책임자는 나중에| *사무실에서 비웃음만 사고 쫓겨났다*고 회상했죠.",
              {"kind": "items", "bg": "desk", "items": [
                  I("card", 0.05, x=540, y=830, w=760, h=470, rot=-0.02, lines=True, seed=41, text=[]),
                  I("text", 0.05, s="넷플릭스를 5천만 달러에", x=540, y=800, size=56, color=INK),
                  I("stamp", "no", s="거절", x=780, y=960, r=110, rot=-0.2),
                  I("text", "out", s="“laughed us out of their office”", x=540, y=1180, size=40, font="serif", color="#f1eee4", enter="type", cps=18),
              ]},
              cue={"no": "거절.", "out": "사무실에서"}, shake=[("no", 0.8)]),
        # ---- 반전 1: 탄생 신화
        pbeat(3.8, "첫 번째 반전.| 넷플릭스 탄생 이야기는 *지어낸 것*이었습니다.",
              {"kind": "items", "dark": True, "trans": "tear", "items": [
                  I("text", 0.15, s="반전 1", x=540, y=600, size=78, font="hand", color="#f1eee4"),
                  I("text", 0.35, s="넷플릭스 탄생 이야기는", x=540, y=780, size=80, enter="wipe", w=960),
                  I("text", "made", s="지어낸 것", x=540, y=930, size=110, color="#ffffff", enter="wipe", w=700),
                  I("circle", "made", dt=0.6, x=540, y=895, rx=260, ry=80, color="#ff6b6b", width=9),
              ]},
              hook=True, mus="drop", cue={"made": "지어낸"}, quip=("made", "뭐라고?", 0.8)),
        pbeat(4.8, f"창업자 헤이스팅스가 아폴로 13 비디오 연체료| *{ap13}달러*에 화가 나서 넷플릭스를 만들었다는 이야기.",
              {"kind": "items", "trans": "slide", "film": 0.5, "items": [
                  I("icon", 0.1, name="netflix_vhs", x=330, y=800, s=1.4, o={"label": "아폴로 13"}, enter="drop"),
                  I("tag", "fee", x=760, y=660, label=f"연체료 {ap13}달러", w=320, h=110, size=46),
                  I("icon", "angry", name="person", x=760, y=1080, s=1.2, enter="pop"),
                  I("sticker", "angry", dt=0.3, s="화나!", x=880, y=930, size=72, rot=0.1),
              ]},
              mus="setup", cue={"fee": f"{ap13}달러에", "angry": "화가"}),
        pbeat(5.6, "그런데 공동창업자 랜돌프는| *그런 일은 없었다*고 말합니다.| 설명하기 편한 지어낸 이야기라고요.",
              {"kind": "items", "trans": "crumple", "items": [
                  I("icon", 0.1, name="person", x=470, y=1020, s=1.4, enter="drop"),
                  I("text", 0.4, s="공동창업자 마크 랜돌프", x=480, y=1225, size=40, font="hand", color=INK),
                  I("speech", "never", s="그런 일은\n없었어요", x=430, y=700, tail=[460, 880], size=54),
                  I("card", "easy", x=800, y=780, w=360, h=230, rot=0.04, seed=51, text=[
                      {"s": "“설명하기 편한", "y": -20, "size": 46, "color": INK}, {"s": "지어낸 이야기”", "y": 45, "size": 46, "color": RED}]),
                  I("stamp", "easy", dt=0.8, s="신화", x=800, y=1050, r=96, rot=0.18),
              ]},
              hook=True, hook_cue="never", cue={"never": "그런", "easy": "설명하기"}),
        pbeat(3.6, "게다가 처음엔 넷플릭스도| *연체료를 받았습니다*.",
              {"kind": "items", "trans": "drop", "items": [
                  I("icon", 0.1, name="netflix_mailer", x=540, y=820, s=1.4, o={"label": "넷플릭스 초창기"}, enter="place", w=420, h=300),
                  I("sticker", "fee", s="연체료 있음!", x=560, y=1130, size=80, rot=-0.05),
              ]},
              cue={"fee": "연체료를"}, quip=("fee", "넷플릭스도?!", 0.4), react="happy"),
        # ---- 반전 2: 블록버스터는 거의 이겼다
        pbeat(3.8, "두 번째 반전.| 블록버스터는 넷플릭스를 *거의 이겼습니다*.",
              {"kind": "items", "dark": True, "trans": "tear", "items": [
                  I("text", 0.15, s="반전 2", x=540, y=600, size=78, font="hand", color="#f1eee4"),
                  I("text", 0.35, s="블록버스터는 넷플릭스를", x=540, y=780, size=78, enter="wipe", w=960),
                  I("text", "won", s="거의 이겼다", x=540, y=930, size=110, color="#ffffff", enter="wipe", w=760),
                  I("marker", "won", dt=0.6, x=540, y=960, w=620, color="#ff6b6b", width=10, ma=0.9),
              ]},
              hook=True, mus="stop", cue={"won": "거의"}),
        pbeat(6.0, "2004년 온라인 대여를 시작하고, 2005년엔 연체료까지 없앴죠.| 2006년엔 우편으로 받고 *매장에 반납*하는| 토털 액세스.",
              {"kind": "items", "trans": "slide", "items": [
                  I("card", 0.1, x=220, y=650, w=300, h=170, rot=-0.04, seed=61, text=[{"s": "2004", "y": -20, "size": 48, "font": "serif", "color": RED}, {"s": "온라인 대여", "y": 45, "size": 40}]),
                  I("card", "free", x=540, y=650, w=300, h=170, rot=0.03, seed=62, text=[{"s": "2005", "y": -20, "size": 48, "font": "serif", "color": RED}, {"s": "연체료 폐지", "y": 45, "size": 40}]),
                  I("card", "total", x=860, y=650, w=300, h=170, rot=-0.03, seed=63, text=[{"s": "2006", "y": -20, "size": 48, "font": "serif", "color": RED}, {"s": "토털 액세스", "y": 45, "size": 40}]),
                  I("icon", "total", dt=0.3, name="netflix_mailer", x=300, y=1050, s=0.8, o={"label": "우편으로"}, enter="pop"),
                  I("arrow", "store", x=460, y=1050, to=[620, 1050], color=RED, bend=0.15),
                  I("icon", "store", dt=0.2, name="netflix_store", x=790, y=1060, s=0.7, o={"sign": "매장 반납"}, enter="pop"),
              ]},
              mus="build1", cue={"free": "2005년엔", "total": "2006년엔", "store": "매장에"}),
        pbeat(6.4, f"2006년 말 블록버스터 온라인 가입자 {ta_subs // 10_000}만 명.| 2007년 1분기엔 넷플릭스 가입자가| 오히려 *{nf_drop // 10_000}만 {nf_drop % 10_000 // 1000}천 명 줄었습니다*.",
              {"kind": "items", "trans": "drop", "items": [
                  I("bar", 0.1, x=380, y=1120, w=140, h=int(420 * ta_subs / nf_subs), color="#2f4f8f", val=f"{ta_subs // 10_000}만", label="블록버스터 온라인"),
                  I("bar", 0.3, x=610, y=1120, w=140, h=420, color=RED, val=f"{nf_subs // 10_000}만", label="넷플릭스"),
                  I("text", 0.2, s="2006년 말 가입자", x=495, y=600, size=44, font="hand", color=GRAY),
                  I("icon", "drop", name="arrowDown", x=850, y=780, s=0.8, enter="drop"),
                  I("text", "drop", dt=0.3, s=f"-{nf_drop:,}명", x=850, y=970, size=58, color=RED, enter="slam"),
                  I("text", "drop", dt=0.5, s="넷플릭스 2007년 1분기", x=850, y=1030, size=32, font="hand", color=GRAY),
              ]},
              hook=True, hook_cue="drop", cue={"drop": "줄었습니다."}, quip=("drop", "역전?!", 0.6)),
        pbeat(4.6, "헤이스팅스도 나중에 인정했죠.| *빚만 없었다면 블록버스터가 우릴 죽였을 거라고*.",
              {"kind": "items", "trans": "slide", "items": [
                  I("icon", 0.1, name="person", x=390, y=1020, s=1.4, o={"tie": True}, enter="drop"),
                  I("text", 0.4, s="리드 헤이스팅스 (2009)", x=410, y=1225, size=40, font="hand", color=INK),
                  I("speech", "debt", s="빚만 없었으면\n우릴 죽였을 거예요", x=600, y=700, tail=[400, 880], size=48),
                  I("icon", "debt", dt=0.5, name="moneybag", x=800, y=1060, s=1.0, o={"sym": "빚"}, enter="drop"),
              ]},
              cue={"debt": "빚만"}, react="think"),
        pbeat(5.6, "그런데 2007년, 대주주 아이칸과 다투던 안티오코가 물러나고,| 그의 말로는 온라인 전략이 *사실상 버려졌죠*.",
              {"kind": "items", "trans": "page", "items": [
                  I("icon", 0.1, name="person", x=300, y=1000, s=1.3, o={"tie": True}, enter="drop", out="out", leave="fly", fly="left"),
                  I("text", 0.3, s="안티오코", x=300, y=1190, size=42, font="hand", color=INK, out="out"),
                  I("icon", 0.4, name="person", x=780, y=1000, s=1.3, o={"hat": True}, enter="drop"),
                  I("text", 0.6, s="칼 아이칸", x=780, y=1190, size=42, font="hand", color=INK),
                  I("sticker", "fight", s="다툼!", x=540, y=820, size=80),
                  I("card", "drop", x=520, y=640, w=560, h=150, rot=-0.02, seed=71, text=[{"s": "온라인 전략: 사실상 버려짐", "y": 14, "size": 44, "color": RED}]),
              ]},
              hook=True, hook_cue="drop", cue={"fight": "다투던", "out": "물러나고,", "drop": "사실상"}),
        pbeat(5.6, f"결국 2010년 9월 23일, 블록버스터는| 빚 약 {round(debt / 1e8)}억 달러를 안고| *파산 보호를 신청*합니다.",
              {"kind": "items", "trans": "burn", "burnAt": [0.5, 1.0], "items": [
                  I("icon", 0.1, name="netflix_store", x=540, y=820, s=1.3, o={"sign": "BLOCKBUSTER", "closed": True}, enter="drop"),
                  I("icon", 0.5, name="calendar", x=240, y=1120, s=0.9, o={"top": "2010", "label": "9.23", "size": 50}, enter="pop"),
                  I("text", "debt", s=f"빚 약 {round(debt / 1e8)}억 달러", x=760, y=1150, size=56, color=RED),
                  I("stamp", "bk", s="파산", x=760, y=640, r=110, rot=-0.15),
              ]},
              mus="tension", cue={"debt": "빚", "bk": "파산"}, shake=[("bk", 0.9)], react="sad"),
        pbeat(6.2, f"이듬해 위성방송 회사 디시가 {dish // 10_000_000 // 10}억 {dish // 10_000_000 % 10}천만 달러에 사 갔고,| 지금 남은 매장은| 오리건주 벤드의 *단 한 곳*입니다.",
              {"kind": "items", "trans": "slide", "items": [
                  I("tag", 0.2, x=300, y=560, label=f"{dish // 10_000_000 // 10}억 {dish // 10_000_000 % 10}천만 달러", w=320, h=110, size=44),
                  I("map", 0, proj={"lon0": -110, "lat0": 42, "kx": 14}, hi=[{"iso": "USA", "t": "one", "color": "#d9a53f"}],
                       pins=[{"lon": -121.31, "lat": 44.06, "t": "one", "label": "벤드 · 마지막 1곳", "dy": -52}], grid=False, z=-1),
                  I("sticker", "last", s="단 한 곳!", x=760, y=1150, size=80, rot=-0.06),
              ]},
              hook=True, hook_cue="last", cue={"one": "오리건주", "last": "단"}, quip=("last", "한 곳?!", 0.6)),
        pbeat(5.0, f"넷플릭스는 2010년 가입자 {nf_2010 // 10_000:,}만 명을 넘었고,| 지금은 *{cap_eok:,}억 달러* 회사가 됐죠.",
              {"kind": "items", "trans": "zoom", "items": [
                  I("icon", 0.1, name="rocket", x=300, y=950, s=1.3, enter="pop"),
                  I("text", 0.3, s=f"2010년 가입자 {nf_2010 // 10_000:,}만 명", x=700, y=700, size=52, color=INK),
                  I("num", "cap", v=cap, v0=offer, roll=1.0, fmt="kr", suf=" 달러", x=700, y=900, size=96, color=RED, enter="slam"),
                  I("text", "cap", dt=0.8, s="vs 2000년 제안가 5천만 달러", x=700, y=990, size=40, font="hand", color=GRAY),
              ]},
              mus="setup", cue={"cap": f"{cap_eok:,}억"}, react="proud"),
        pbeat(4.6, "블록버스터를 무너뜨린 건 넷플릭스 하나가 아니라,| *빚과 내부 다툼*이기도 했던 셈이죠.",
              {"kind": "items", "trans": "drop", "items": [
                  I("icon", 0.1, name="netflix_store", x=540, y=760, s=1.0, o={"sign": "BLOCKBUSTER", "closed": True}),
                  I("card", "debt", x=300, y=1120, w=300, h=150, rot=-0.05, seed=81, s="빚", size=64, color=RED),
                  I("card", "debt", dt=0.3, x=780, y=1120, w=300, h=150, rot=0.05, seed=82, s="내부 다툼", size=56, color=RED),
                  I("arrow", "debt", dt=0.5, x=300, y=1040, to=[460, 900], color=RED),
                  I("arrow", "debt", dt=0.6, x=780, y=1040, to=[620, 900], color=RED, bend=-0.25),
              ]},
              cue={"debt": "빚과"}),
        pbeat(5.2, "블록버스터가 그때 넷플릭스를 샀다면?| *A는 지금도 1등, B는 그래도 망했다*.| 댓글로 골라 주세요!",
              {"kind": "ab", "trans": "drop", "q": "그때 넷플릭스를 샀다면?", "a": "지금도\n1등", "b": "그래도\n망했다", "foot": "댓글로 A, B 골라 주세요!"},
              mus="outro", react="point", cue={"a": "A는", "b": "B는", "foot": "댓글로"}),
    ]
    yt_title = "넷플릭스를 5천만 달러에 살 기회를 비웃은 회사, 블록버스터의 반전 2가지"
    desc = (
        f"2000년, 비디오 대여점 블록버스터는 넷플릭스를 5천만 달러에 살 기회를 거절했습니다. 지금 넷플릭스 시가총액은 약 {cap_eok:,}억 달러, "
        f"그때 값의 약 {round(ratio, -2):,.0f}배입니다. 그런데 이 이야기엔 반전이 두 개 있습니다. "
        "넷플릭스의 유명한 '연체료 40달러' 탄생 이야기는 공동창업자가 '그런 일은 없었다'고 말한 이야기이고, "
        "블록버스터는 2007년 넷플릭스를 거의 따라잡았다가 빚과 내부 다툼 끝에 무너졌습니다.\n\n"
        "그때 넷플릭스를 샀다면, A 지금도 1등 vs B 그래도 망했다? 댓글로 골라 주세요.\n\n"
        "자료 (확인한 숫자)\n"
        "- 2000년 블록버스터가 넷플릭스를 5천만 달러에 살 기회를 거절 (위키백과 Blockbuster, 마크 랜돌프 회고록 《That Will Never Work》 2019, CNBC 2020.9.22)\n"
        "- '웃음을 참느라 애썼다'(안티오코)는 랜돌프의 회고, 'laughed us out of their office'는 전 넷플릭스 CFO 배리 매카시의 2008년 회고\n"
        f"- 넷플릭스 시가총액 2,936억 8천만 달러 (2026.10.16 종가 기준, stockanalysis.com) → 5천만 달러의 약 {ratio:,.0f}배\n"
        f"- 블록버스터 1호점 1985.10.19 댈러스, 2004년 전성기 매장 {stores:,}개·직원 {staff:,}명 (위키백과)\n"
        f"- 2000년 연체료 약 8억 달러 = 매출의 {late_pct}% (NBC 뉴스 2010)\n"
        "- 블록버스터 온라인 2004.8.11 시작, 2005년 연체료 폐지, 2006년 토털 액세스, 2006년 말 가입자 220만 명 (위키백과)\n"
        "- 넷플릭스 2006년 말 가입자 600만 명, 2007년 1분기 5만 5천 명 감소, 2010년 2천만 명 (CNBC 2020.9.22)\n"
        "- 헤이스팅스 2009: \"If it hadn't been for their debt, they could have killed us\", 안티오코 2011 하버드 비즈니스 리뷰 기고: 온라인 전략이 사실상 버려졌다 (CNBC 인용)\n"
        "- 안티오코 2007년 7월 퇴진 · 칼 아이칸과의 다툼 (위키백과, CNBC)\n"
        "- 2010.9.23 파산 보호 신청(빚 약 9억 달러), 2011.4.6 디시 네트워크가 3억 2천만 달러에 인수, 지금은 오리건주 벤드 매장만 남음 (위키백과)\n"
        "- '아폴로 13 연체료 40달러' 탄생 이야기: 랜돌프 \"It never happened\", \"convenient fiction\", 초기 넷플릭스도 연체료를 받음 (WBUR 2019.11.7, 회고록)\n"
        "- 그림은 직접 그린 그림이며 실제 회사 로고가 아닙니다\n\n"
        "#넷플릭스 #블록버스터 #경제사 #기업 #경제상식 #쇼츠"
    )
    return {"key": "netflix", "file": "KR_paper_10_netflix", "yt_title": yt_title, "desc": desc,
            "title": ["넷플릭스를 *5천만 달러*에", "살 수 있었던 회사"],
            "images": {}, "geo": "assets/geo/world.json", "beats": beats, "mood": "paper",
            "voice": VOICE, "tempo": TEMPO, "style": "collage"}


EPISODE = {"netflix": netflix}
