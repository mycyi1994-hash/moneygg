"""AI 골드러시 편 화면 (비트 번호 = _gr_script.S 순서). 좌표 = 패널(가운데 960, 440 · 1920×880, 아래 자막 띠).

2026-11-16 피드백 반영: 인물 캐릭터가 자주 나와 직접 말함(gr_char) · 원문 직독직해(gr_dual) · 롱테이크 2곳(50 돈의 길, 76~79 시스코 주가 선) ·
클로즈업(사진 확대·cam) · 모션그래픽(막대·선·흐름) · 글자 떨림 없음(에피소드 still).
판: 1848 = 지폐 판 장면 종류(책상·장부·사진·금고 …), 2026 = 은판(silicon)·전광판·금고.
"""
from __future__ import annotations

import csv
from pathlib import Path

from ._kit import I
from ._items import V

VIS: dict = {}
FULL = dict(x=960, y=440, w=2040, h=1180)
N = {"in": "none"}
GOLD, RED, LIGHT = "#e8c75a", "#b8352a", "#f3efe6"


def put(k, items, kw=None, **vk):
    vk.setdefault("drift", 0.06)
    VIS[k] = {"vis": V(items, **vk), "kw": kw or {}}


def txt(t, s, x, y, size=52, **kw):
    return I("text", t, s=s, x=x, y=y, size=size, font=kw.pop("font", "serif"), **kw)


def raw(src, **kw):
    """화면 가득 사진·옛 영상 (판화 아님, 제 색)."""
    a = {"clip": src} if src.startswith("gr_") and src in CLIPS else {"img": src}
    kw.setdefault("zoom", [1.04, 1.12])
    kw.setdefault("vig", 0.45)
    kw.setdefault("grainA", 0.07)
    return I("mint_raw", 0, **a, **{**FULL, **kw}, **N)


def pr(t, src, x, y, w, h, cap=None, rot=0.0, **kw):
    """흰 테 인화 사진 (그림 또는 옛 영상의 한 장면)."""
    a = {"clip": src} if src in CLIPS else {"img": src}
    return I("mint_print", t, **a, x=x, y=y, w=w, h=h, rot=rot, **({"cap": cap} if cap else {}), border=kw.pop("border", 14), bot=kw.pop("bot", 56 if cap else 14), **kw)


def ch(who, x, y=600, s=0.72, **kw):
    """말하는 캐릭터. talk/arm = [[시작, 끝]…] (cue 이름|초), say = {s, en, t, out, side, x, y}."""
    return I("gr_char", kw.pop("t", 0), who=who, x=x, y=y, s=s, **{**N, **kw})


def num(t, s, x, y, size=200, **kw):
    if kw.pop("plain", False):                                       # 어두운 바탕: 판화 숫자보다 금색 글자가 또렷함 (버핏 쇼츠에서 배움)
        return I("text", t, s=s, x=x, y=y, size=size * 0.8, font="serif", color=kw.pop("color", GOLD), enter=kw.pop("enter", "pop"), **kw)
    return I("nxana_num", t, s=s, x=x, y=y, size=size, dur=kw.pop("dur", 0.5), **{**N, **kw})


def dual(t, x, y, w, lines, head=None, size=46, **kw):
    return I("gr_dual", t, x=x, y=y, w=w, lines=lines, size=size, **({"head": head} if head else {}), **{**N, **kw})


def kin(t, s, x=960, y=440, size=120, **kw):
    from ._kit import kin as _k
    return _k(s, t, x=x, y=y, size=size, **kw)


CLIPS = {"gr_pan_wide", "gr_pan_close", "gr_pan_pan", "gr_pan_pick", "gr_nugget", "gr_line", "gr_camp", "gr_climb", "gr_jim", "gr_mkt_wide",
         "gr_mkt_cross", "gr_mkt_auto", "gr_sw_racks", "gr_sw_parts", "gr_sw_lab", "gr_sw_relay", "gr_sw_rack2", "gr_sh_dollar", "gr_sh_digits",
         "gr_sh_roll", "gr_msf_ext", "gr_msf_racks", "gr_msf_cables", "gr_msf_boards"}

# 시스코 월 종가 (야후 파이낸스, 분할 반영) 1995-01 ~ 2026-10 → 롱테이크 2
_CS = [r for r in csv.DictReader(open(Path(__file__).with_name("data") / "gr_csco_m.csv"))]
_CS = [r for r in _CS if "1995-01" <= r["month"] <= "2025-12"]
CS_PTS = [[i / (len(_CS) - 1), float(r["close"])] for i, r in enumerate(_CS)]
CS_I = {r["month"]: i for i, r in enumerate(_CS)}
assert abs(max(p[1] for p in CS_PTS[:80]) - 77.31) < 0.5          # 2000-03 월 종가
LOW = min(range(CS_I["2001-01"], CS_I["2003-12"]), key=lambda i: CS_PTS[i][1])
assert 0.85 < 1 - CS_PTS[LOW][1] / 80.06 < 0.9                   # '90% 가까이' (월 종가 기준 약 87%)


# ============================================================ 콜드 오픈
put(0, [
    I("ai_hbm3d", 0, x=600, y=420, w=900, h=820, mode="engrave", n=12, grow=[0.0, 2.5], gap=0.08, dist=7.8, **N),
    txt(0.05, "SK하이닉스 · 2026년 3분기", 1420, 130, size=48),
    num(0.3, "80%", 1420, 340, size=230, enter="big"),
    I("mint_stacks3d", "e", x=1420, y=660, w=540, h=180, bars=[[100, "매출", "100원", None, "silver"], [80, "영업이익", "80원", None, "silver"]], stagger=0.5, **N),
], {"cue": {"e": "남았습니다"}}, set="silicon")

put(1, [
    I("mint_card", 0, x=720, y=440, w=1120, h=520, lh=104, size=54, rot=-0.015, lines=[
        {"s": "SK하이닉스 · 단위 원 (K-IFRS)", "size": 38, "color": "#7a5a20"},
        {"s": "2026년 3분기 매출 104조 6,155억", "t": 0.3}, {"s": "2026년 3분기 영업이익 83조 3,338억", "t": "op", "color": "#c0392b"},
        {"s": "1년 전 영업이익 11조 3,834억", "t": "x", "size": 44}]),
    I("mint_mtag", "x", x=1530, y=430, w=420, h=230, rot=-0.07, s="7.3배", size=110, sub="1년 새 영업이익", subSize=34, enter="slap"),
], {"cue": {"x": "일곱", "op": "영업이익"}}, set="ledger")

put(2, [
    raw("gr_nasa_pleiades", grade="saturate(0.6) brightness(0.45) blur(2px)"),
    ch("altman", 520, 620, s=0.78, mood="worry", look=0.3, seed=2),
    txt(0.3, "오픈AI · 2026년 2분기", 1350, 200, size=46, color=LIGHT),
    num("loss", "−123억 달러", 1350, 400, size=150, color="#ff6b5a", plain=True),
    txt("loss", "영업손실 (보도)", 1350, 560, size=44, color=LIGHT),
], {"cue": {"loss": "123억"}}, set="vault")

put(3, [
    raw("gr_line", zoom=[1.05, 1.15], grade="sepia(0.35) contrast(1.1) brightness(0.9)"),
    txt(0.2, "돈은", 960, 300, size=100, color=LIGHT),
    txt("t0", "삽을 파는 쪽으로", 960, 470, size=130, color=GOLD, enter="pop"),
    txt(0.2, "영화 〈황금광 시대〉 1925", 1600, 800, size=38, color=LIGHT),
], {"cue": {"t0": "삽을"}})

put(4, [
    pr(0, "gr_camp1850", 820, 430, 1100, 828, cap="캘리포니아 금광 캠프 · 1850", rot=-0.02, grade="sepia(0.5) contrast(1.05)"),
    I("mint_rstamp", "y", x=1500, y=300, rot=-0.1, s="178년 전", size=70, enter="slam"),
], {"cue": {"y": "178년"}}, set="desk")

put(5, [
    pr(0, "gr_brannan", 760, 430, 620, 760, rot=-0.03, grade="sepia(0.3) contrast(1.05)"),
    ch("brannan", 1460, 640, s=0.7, mood="smug", look=-0.4, moods=[["h", "worry"]], seed=4),
    I("mint_scrawl", "h", mode="text", s="해피엔딩?", x=1300, y=220, size=96),
], {"cue": {"h": "해피엔딩이"}}, set="desk")

put(6, [
    ch("miner", 420, 610, s=0.66, seed=8, look=0.3),
    ch("brannan", 960, 610, s=0.66, seed=4, mood="smug", t=0.4),
    ch("levi", 1500, 610, s=0.66, seed=6, look=-0.3, t=0.8),
    txt("q", "끝까지 웃는 사람은?", 960, 150, size=78),
], {"cue": {"q": "끝까지"}}, set="poster")

# ============================================================ 1848
put(7, [
    raw("gr_mill1849", zoom=[1.05, 1.16], fx=0.5, fy=0.55, grade="sepia(0.4)"),
    pr("m", "gr_marshall_mill", 1430, 420, 560, 444, cap="서터 제재소 앞의 제임스 마셜 · 1850", rot=0.04, enter="drop"),
    txt(0.3, "1848. 1. 24", 420, 180, size=72),
], {"cue": {"m": "목수"}})

put(8, [raw("gr_nugget", zoom=[1.0, 1.18], fx=0.5, fy=0.5, grade="sepia(0.45) contrast(1.15)"), kin(0.15, "_금_", x=1500, y=220, size=150)],
    {"cam": [(0.2, 960, 440, 1.12)]})

put(9, [
    pr(0, "gr_brannan", 560, 430, 640, 790, rot=-0.025, grade="sepia(0.3) contrast(1.05)"),
    ch("brannan", 1380, 640, s=0.76, seed=4, mood="smug", t="b", look=-0.3),
    txt("b", "샘 브래넌 (1819~1889)", 1380, 120, size=50),
], {"cue": {"b": "서터"}}, set="desk")

put(10, [
    pr(0, "gr_sf1851", 640, 360, 900, 667, cap="샌프란시스코 · 1851", rot=-0.03, grade="sepia(0.4)"),
    I("mint_card", "o", x=1420, y=560, w=620, h=330, lh=70, size=44, rot=0.03, lines=[
        {"s": "가게: 더 큰 곳으로", "t": "o"}, {"s": "삽 · 곡괭이 · 냄비", "t": "o2"}, {"s": "주문: 훨씬 많이", "color": RED, "t": "o3"}]),
], {"cue": {"o": "더", "o2": "물건을", "o3": "훨씬"}}, set="ledger")

put(11, [
    raw("gr_sf1851", zoom=[1.05, 1.14], grade="sepia(0.35) contrast(1.05)", slot="bg", slotCut=True),
    ch("brannan", 520, 640, s=0.8, seed=4, arm=[["g", 30]], look=0.3, mood="smug", slot="c1", slotCut=True),
], {"cue": {"g": "병을"}}, group="shout")

put(12, [
    raw("gr_sf1851", zoom=[1.14, 1.2], grade="sepia(0.35) contrast(1.05)", cont=True, slot="bg"),
    ch("brannan", 520, 640, s=0.8, seed=4, rise=False, slot="c1", talk=[[0.0, 3.6]], arm=[[0, 30]], look=0.3, mood="shock",
       say={"s": "금이다! 아메리칸강에서/나온 금이다!", "en": "Gold! Gold! Gold from the American River!", "t": 0.05, "side": 1}),
], {"shake": [(0.3, 0.25)]}, group="shout")

put(13, [
    raw("gr_sf1851", zoom=[1.0, 1.06], grade="sepia(0.45) brightness(0.55) blur(3px)"),
    I("gr_people", 0, x=960, y=470, n=4, go=3, gt="l", gap=260, s=1.0, **N),
    txt(0.2, "1848년 6월 · 샌프란시스코 남자", 960, 140, size=52, color=LIGHT),
    num("q", "4분의 3", 960, 780, size=110, color=GOLD),
], {"cue": {"l": "떠났습니다", "q": "4분의"}})

put(14, [raw("gr_ships", zoom=[1.02, 1.2], fx=0.4, fy=0.5, grade="sepia(0.35) contrast(1.08)"),
         txt(0.3, "예르바 부에나 만의 버려진 배들", 520, 150, size=46)],
    {"cue": {"cz": "배들이"}, "cam": [("cz", 700, 420, 1.1)]})

put(15, [
    I("gr_page", 0, x=760, y=440, w=820, h=760, rot=-0.02, head="THE CALIFORNIAN", sub="San Francisco · May 29, 1848", lines=[
        "The whole country ... resounds", "with the cry of 'gold, GOLD, GOLD!'", "while the field is left half planted,", "the house half built, and everything", "neglected but the manufacture", "of shovels and pickaxes."], **N),
    ch("miner", 1520, 660, s=0.6, seed=9, look=-0.4, t="p"),
    I("mint_rstamp", "s", x=760, y=700, rot=-0.12, s="휴간", size=90, enter="slam"),
], {"cue": {"p": "인쇄공까지", "s": "멈추며"}}, set="desk")

put(16, [
    dual(0.1, 960, 410, 1560, head="〈The Californian〉 1848년 5월 29일 (주립공원·힐텔 1897 인용)", size=42, lines=[
        {"en": "The whole country ... resounds with the cry of 'gold, GOLD, GOLD!'", "ko": "온 땅이 '금, 금, 금!' 하는 외침으로 울린다", "t": 0.1, "hl": [41, 66]},
        {"en": "everything neglected but the manufacture of shovels and pickaxes.", "ko": "삽과 곡괭이 만드는 일 말고는 모든 것이 내팽개쳐졌다", "t": "sp", "hl": [24, 66]}]),
], {"cue": {"sp": "삽과"}}, set="lighttable")

put(17, [
    I("gr_page", 0, x=700, y=430, w=760, h=700, rot=0.025, head="CALIFORNIA STAR", sub="June 14, 1848", lines=[], **N),
    I("mint_rstamp", "c", x=700, y=560, rot=0.1, s="휴간", size=90, enter="slam"),
    txt(0.3, "6월 14일", 1450, 380, size=96),
    txt(0.6, "두 번째 신문도", 1450, 520, size=52),
], {"cue": {"c": "문을"}}, set="desk")

put(18, [
    I("gr_page", 0, x=620, y=440, w=780, h=780, rot=-0.02, head="MESSAGE OF THE PRESIDENT", sub="December 5, 1848", lines=[
        "...the accounts of the abundance", "of gold in that territory are", "of such an extraordinary character", "as would scarcely command belief..."], **N),
    ch("miner", 1500, 660, s=0.6, seed=12, look=-0.4, mood="idle", moods=[["c", "shock"]]),
    txt("c", "폴크 대통령 연두교서", 1500, 140, size=50),
], {"cue": {"c": "12월"}}, set="ledger")

put(19, [
    dual(0.1, 960, 400, 1640, head="폴크 대통령 연두교서 · 1848년 12월 5일", size=40, lines=[
        {"en": "This abundance of gold and the all-engrossing pursuit of it have already caused", "ko": "넘쳐나는 금과 모두가 빠져든 금 찾기가", "t": 0.1},
        {"en": "an unprecedented rise in the price of all the necessaries of life.", "ko": "모든 생필품 값을 전례 없이 끌어올렸다", "t": "p", "hl": [0, 66]}]),
], {"cue": {"p": "모든"}}, set="lighttable")

put(20, [
    raw("gr_pan_wide", zoom=[1.02, 1.08], grade="sepia(0.4) brightness(0.5) blur(2px)"),
    I("mint_mtag", 0.3, x=520, y=470, w=360, h=210, rot=-0.08, s="$1", size=110, sub="삽 하나 · 한 달 전", subSize=30, enter="slap"),
    I("mint_mtag", "t", x=1000, y=430, w=380, h=220, rot=0.05, s="$10", size=120, sub="금광에서", subSize=30, enter="slap"),
    I("mint_mtag", "f", x=1480, y=470, w=400, h=230, rot=-0.04, s="$50", size=130, sub="부른 사람도", subSize=30, color=RED, enter="slam"),
], {"cue": {"t": "10달러로", "f": "50달러를"}})

put(21, [
    pr(0, "gr_camp1850", 560, 400, 820, 617, rot=-0.04, grade="sepia(0.5)"),
    num("n", "$5,000", 1380, 330, size=190, plain=True),
    txt("n", "하루 매출 (많을 때)", 1380, 500, size=48),
    ch("brannan", 1380, 760, s=0.5, seed=4, mood="smug", t="n"),
], {"cue": {"n": "하루"}}, set="vault")

put(22, [
    I("mint_card", 0, x=760, y=440, w=1060, h=460, lh=90, size=50, rot=-0.015, lines=[
        {"s": "메이슨 대령 보고서 · 1848", "size": 38, "color": "#7a5a20", "t": 0.1},
        {"s": "브래넌 가게 (금광 근처)", "t": 0.4}, {"s": "5월 ~ 7월 초 매출", "t": 0.7}, {"s": "$36,000", "size": 90, "color": RED, "t": "n"}]),
    I("mint_pen", 0, x=1300, y=700, len=480, rot=-0.3),
], {"cue": {"n": "3만"}}, set="ledger")

put(23, [
    raw("gr_pan_close", zoom=[1.0, 1.08], grade="sepia(0.4) contrast(1.05)"),
    txt(0.1, "금은", 1350, 300, size=110, color=LIGHT),
    txt(0.4, "한 삽도 뜨지 않고", 1350, 470, size=96, color=GOLD),
])

put(24, [
    pr(0, "gr_four_miners", 520, 440, 520, 760, rot=-0.03, grade="sepia(0.2)"),
    I("mint_mtag", 0.3, x=1150, y=320, w=420, h=230, rot=-0.06, s="$10", size=110, sub="여자가 구운 빵", subSize=32, enter="slap"),
    I("mint_mtag", "w", x=1360, y=570, w=440, h=240, rot=0.04, s="$5,000", size=100, sub="브리그스의 수박 · 1851", subSize=30, enter="slap"),
], {"cue": {"w": "수박"}}, set="desk")

# ============================================================ 광부
put(25, [raw("gr_pan_close", zoom=[1.05, 1.15], grade="sepia(0.35) contrast(1.08)"), ch("miner", 1580, 660, s=0.6, seed=8, look=-0.5)])

put(26, [
    raw("gr_waytheygo", zoom=[1.0, 1.1], fx=0.5, fy=0.5, grade="sepia(0.2)"),
    num("a", "1만 4천", 520, 160, size=110),
    num("b", "→ 10만", 1340, 160, size=130, color=RED),
], {"cue": {"a": "1만", "b": "10만"}, "cam": [("b", 1000, 440, 1.08)]})

put(27, [
    pr(0, "gr_longtom", 620, 400, 840, 648, cap="롱 톰(금 거르는 홈통)과 광부들 · 1850년대", rot=-0.02),
    ch("miner", 1560, 640, s=0.62, seed=8, look=-0.3),
    I("mint_mtag", "c", x=1240, y=230, w=380, h=210, rot=-0.08, s="$25", size=110, sub="나무 상자 하나", subSize=30, enter="slap"),
    I("mint_mtag", "b", x=1240, y=520, w=360, h=200, rot=0.06, s="$16", size=100, sub="장화 한 켤레", subSize=30, enter="slap"),
], {"cue": {"c": "25달러", "b": "16달러를"}}, set="desk")

put(28, [
    I("mint_card", 0, x=760, y=440, w=980, h=460, lh=100, size=56, rot=-0.02, lines=[
        {"s": "피어스의 장부 · 1849", "size": 40, "color": "#7a5a20"}, {"s": "한 달 캔 금 → 동업자와 나눔", "t": 0.3},
        {"s": "한 사람 몫  $39.49", "t": "m", "color": "#c0392b", "size": 70}]),
    ch("miner", 1580, 650, s=0.6, seed=8, mood="worry"),
], {"cue": {"m": "한"}}, set="ledger")

put(29, [
    I("gr_page", 0, x=860, y=440, w=900, h=760, rot=-0.025, head="Diary of Hiram Pierce", sub="1849", lines=["", "Ten months since I left home,", "", ""], out="end", cut=True, **N),
    ch("miner", 1620, 660, s=0.6, seed=8, mood="worry", look=-0.4),
], {}, set="desk", group="diary")

put(30, [
    dual(0.05, 900, 410, 1420, head="하이럼 피어스의 일기 · 1849 (PBS American Experience)", size=44, lines=[
        {"en": "Ten months since I left home,", "ko": "집을 떠난 지 열 달,", "t": 0.05},
        {"en": "and have not made a dollar", "ko": "1달러도 벌지 못했고", "t": "d", "hl": [8, 26]},
        {"en": "but am in debt for my board.", "ko": "하숙비 빚만 졌다", "t": "b"}]),
], {"cue": {"d": "1달러도", "b": "하숙비"}}, set="desk", group="diary")

put(31, [
    raw("gr_pan_pick", zoom=[1.0, 1.06], grade="sepia(0.4) brightness(0.45) blur(2px)"),
    I("gr_bars", 0, x=960, y=420, w=900, h=440, light=True, bars=[{"v": 20, "label": "1848", "val": "$20", "c": "gold", "t": "a"}, {"v": 6, "label": "1852", "val": "$6", "c": "red", "t": "b"}], **N),
    txt(0.2, "광부 한 명의 하루 벌이", 960, 120, size=50, color=LIGHT),
], {"cue": {"a": "1848년", "b": "1852년"}})

put(32, [
    I("gr_bars", 0, x=760, y=430, w=1100, h=480, bars=[{"v": 10, "label": "1849", "val": "$1천만"}, {"v": 41, "label": "1850", "val": "$4,100만"},
                                                       {"v": 75, "label": "1851", "val": "$7,500만"}, {"v": 81, "label": "1852", "val": "$8,100만", "c": "gold", "t": "n"}],
      t0=0.2, step=0.4, vsz=44, lsz=40, light=True, **N),
    txt(0.1, "캘리포니아에서 캔 금 (해마다)", 760, 90, size=46),
    I("mint_scrawl", "p", mode="text", s="→ 가게로", x=1500, y=500, size=100),
], {"cue": {"n": "8,100만", "p": "주머니에"}}, set="ledger")

put(33, [raw("gr_four_miners", zoom=[1.0, 1.08], fx=0.5, fy=0.4, grade="sepia(0.25) brightness(0.5) blur(3px)", slot="bg", slotCut=True),
         txt(0.2, "미국 인구조사국", 960, 300, size=90, color=LIGHT, out="end", cut=True)], group="census")

put(34, [
    raw("gr_four_miners", zoom=[1.08, 1.14], fx=0.5, fy=0.4, grade="sepia(0.25) brightness(0.5) blur(3px)", cont=True, slot="bg"),
    dual(0.05, 960, 440, 1500, head="U.S. Census Bureau · History", size=50, lines=[
        {"en": "The vast majority of people arriving in California", "ko": "캘리포니아에 온 사람 대부분은", "t": 0.05},
        {"en": "never \"struck it rich.\"", "ko": "대박을 터뜨리지 못했다", "t": "n", "hl": [0, 24]}]),
], {"cue": {"n": "대박을"}}, group="census")

# ============================================================ 리바이
put(35, [
    pr(0, "gr_levi", 560, 430, 600, 690, rot=-0.03, grade="sepia(0.3)"),
    ch("levi", 1420, 640, s=0.74, seed=6, look=-0.3, t=0.2),
    txt(0.3, "리바이 스트라우스 (1829~1902)", 1420, 120, size=48),
], {}, set="desk")

put(36, [raw("gr_mkt_wide", zoom=[1.02, 1.08], grade="sepia(0.35) contrast(1.05)"), ch("levi", 1600, 670, s=0.55, seed=6, look=-0.5),
         txt(0.3, "샌프란시스코 마켓 거리 · 1906", 520, 800, size=38, color=LIGHT)])

put(37, [
    I("gr_page", 0, x=700, y=440, w=820, h=790, rot=-0.02, head="UNITED STATES PATENT OFFICE", sub="No. 139,121 · May 20, 1873", lines=[
        "JACOB W. DAVIS, OF RENO, NEVADA,", "ASSIGNOR TO HIMSELF AND", "LEVI STRAUSS & COMPANY", "", "Improvement in Fastening", "Pocket-Openings"], **N),
    num("p", "139,121", 1450, 300, size=130),
    txt("p", "미국 특허", 1450, 440, size=50),
    ch("levi", 1460, 760, s=0.42, seed=6, mood="smug"),
], {"cue": {"p": "139,121호"}}, set="desk")

put(38, [
    dual(0.05, 740, 300, 1180, size=40, head="특허 139,121호 본문", lines=[
        {"en": "a metal rivet ... at each edge of the pocket-opening,", "ko": "주머니 모서리마다 금속 리벳을", "t": 0.05, "hl": [0, 14]},
        {"en": "to prevent the ripping of the seam", "ko": "솔기가 찢어지지 않게", "t": "r"}]),
    pr("j", "gr_levi_ad", 1520, 470, 520, 516, rot=0.05, enter="drop"),
], {"cue": {"r": "찢어지지", "j": "청바지의"}}, set="lighttable")

put(39, [
    I("mint_tape", 0, x=960, y=440, w=2140, rot=-0.02, s="1848 금 발견 ··· 1849 골드러시 ··· 1853 리바이 가게 ··· 1873 리벳 특허 ··· ", speed=60),
    num("y", "25년", 960, 220, size=170),
    txt("y", "1848 → 1873", 960, 640, size=60),
], {"cue": {"y": "25년"}}, set="poster")

put(40, [
    ch("miner", 420, 620, s=0.68, seed=8, t=0.0, mood="worry"),
    ch("brannan", 960, 620, s=0.68, seed=4, t=0.2, mood="smug"),
    ch("levi", 1500, 620, s=0.68, seed=6, t=0.4),
    I("mint_mtag", "a", x=420, y=110, w=320, h=130, s="금을 캔 광부", size=44, enter="pop"),
    I("mint_mtag", "b", x=960, y=110, w=320, h=130, s="삽을 판 상인", size=44, enter="pop"),
    I("mint_mtag", "c", x=1470, y=110, w=420, h=130, s="바지를 만든 상인", size=42, enter="pop"),
], {"cue": {"a": "금을", "b": "삽을", "c": "바지를"}}, set="poster")

put(41, [
    raw("gr_sh_dollar", zoom=[1.0, 1.06]),
    I("mint_board", 0, x=960, y=330, w=1100, h=360, rule=[-480, -100, 960], rows=[
        {"s": "1848", "x": -480, "y": -40, "size": 120, "color": "#ffb341"}, {"s": "→ 2026", "x": 0, "y": -40, "size": 120, "color": "#5cff7a", "t": "n"}]),
], {"cue": {"n": "지금의"}}, set="board")

# ============================================================ 2026 — 금을 캐는 쪽
put(42, [raw("gr_climb", zoom=[1.02, 1.1], grade="sepia(0.3) contrast(1.1)"),
         txt(0.2, "2022. 11 · 챗GPT", 400, 150, size=60, color=LIGHT),
         txt(0.3, "영화 〈황금광 시대〉 1925", 1620, 810, size=38, color=LIGHT)])

put(43, [
    I("gr_bars", 0, x=780, y=440, w=1200, h=470, light=True, vmax=2200, bars=[
        {"v": 2200, "label": "아마존", "val": "2,200억", "c": "gold", "t": "m"}, {"v": 2000, "label": "알파벳", "val": "1,950~2,050억", "c": "gold"},
        {"v": 1700, "label": "MS", "val": "약 1,700억", "c": "gold"}, {"v": 1400, "label": "메타", "val": "1,350~1,450억", "c": "gold"}], t0="m", step=0.3, vsz=38, lsz=40, **N),
    num("n", "7천억+", 1630, 340, size=100, color=GOLD),
    txt("n", "달러 · 올해", 1630, 460, size=44),
], {"cue": {"m": "마이크로소프트", "n": "7천억"}}, set="silicon")

put(44, [
    I("gr_bars", 0, x=900, y=450, w=900, h=480, light=True, vmax=7300, bars=[{"v": 3640, "label": "작년 계획", "val": "3,640억", "c": "gray", "t": 0.2},
                                                                     {"v": 7300, "label": "올해", "val": "7천억+", "c": "gold", "t": "d"}], **N),
    I("mint_rstamp", "d", x=1560, y=260, rot=-0.1, s="×2", size=110, enter="slam"),
], {"cue": {"d": "두"}}, set="silicon")

put(45, [
    I("gr_page", 0, x=700, y=440, w=900, h=780, rot=-0.015, head="ALPHABET INC. · Q3 2026", sub="Form 8-K, Exhibit 99.1", lines=[
        "Net cash from operating activities", "Less: purchases of property", "      and equipment   (51,355)", "", "Free cash flow   $ (9,065)"], **N),
    I("mint_lens", "f", img=None, x=1480, y=400, r=220, enter="drop") if False else num("f", "−90억 달러", 1500, 420, size=100, color=RED),
    txt("f", "잉여현금흐름 · 3분기", 1500, 560, size=44),
], {"cue": {"f": "잉여현금흐름이"}}, set="desk")

put(46, [
    raw("gr_msf_racks", zoom=[1.0, 1.08], grade="saturate(0.6) brightness(0.45)"),
    ch("altman", 620, 630, s=0.8, seed=2, talk=[["a", "b"]], arm=[["a", "b"]], look=0.3,
       say={"s": "앞으로 8년, 약정은/약 1조 4천억 달러", "en": "commitments of about $1.4 trillion over the next 8 years", "t": "a"}),
], {"cue": {"a": "앞으로", "b": "밝혔습니다"}}, set="vault")

put(47, [
    I("gr_bars", 0, x=820, y=450, w=900, h=480, light=True, vmax=340, bars=[{"v": 130, "label": "번 돈", "val": "130억", "c": "green", "t": "e"},
                                                                    {"v": 340, "label": "쓴 돈", "val": "340억", "c": "red", "t": "s"}], **N),
    ch("altman", 1600, 650, s=0.6, seed=2, mood="worry", look=-0.4),
    txt(0.2, "오픈AI · 2025년 (보도, 달러)", 820, 110, size=46),
], {"cue": {"e": "130억", "s": "340억"}}, set="silicon")

put(48, [
    pr(0, "gr_waytheygo", 560, 420, 860, 592, cap="〈The way they go to California〉 1849", rot=-0.03),
    num("v", "$8,520억", 1420, 330, size=120, color=GOLD),
    txt("v", "오픈AI 기업가치 · 2026.3 (보도)", 1420, 480, size=40),
], {"cue": {"v": "8,520억"}}, set="desk")

put(49, [
    I("gr_flow", 0, x=960, y=440, stations=[{"kind": "phone", "x": 0, "label": "내 휴대폰", "t": 0.2, "lead": 1.0, "price": "구독료"}], speed=180, slot="flow", slotCut=True, **N),
], {}, set="silicon", group="flow")

put(50, [
    I("gr_flow", 0, x=960, y=440, cont=True, slot="flow", stations=[
        {"kind": "phone", "x": 0, "label": "내 휴대폰", "sub": "구독료", "t": 0.0},
        {"kind": "lab", "x": 1150, "label": "AI 회사", "t": "lab"},
        {"kind": "dc", "x": 2300, "label": "데이터센터", "t": "dc"},
        {"kind": "gpu", "x": 3450, "label": "엔비디아 GPU", "t": "gpu"},
        {"kind": "hbm", "x": 4600, "label": "HBM 메모리", "t": "hbm"},
        {"kind": "fab", "x": 5750, "label": "SK하이닉스", "sub": "경기도 이천", "t": "fab"}], speed=260, **N),
], {"cue": {"lab": "AI", "dc": "데이터센터는", "gpu": "그", "hbm": "HBM이라는", "fab": "경기도"}}, set="silicon", group="flow")

put(51, [
    pr(0, "gr_longtom", 560, 430, 820, 633, rot=-0.04, grade="sepia(0.35)"),
    I("ai_hbm3d", "c", x=1430, y=430, w=640, h=640, mode="engrave", n=12, grow=["c", 1.2], gap=0.08, dist=7.8, **N),
    txt(0.2, "1848의 삽", 560, 800, size=48), txt("c", "2026의 삽", 1430, 800, size=48),
], {"cue": {"c": "2026년엔"}}, set="silicon")

# ============================================================ 삽 가게 1호 엔비디아
put(52, [
    dual(0.05, 860, 330, 1300, head="NVIDIA 2027 회계연도 2분기 실적 · 2026.8.26", size=46, lines=[
        {"en": "Revenue of $96.2 billion, up 106% from a year ago", "ko": "매출 962억 달러, 1년 전보다 106% 늘어", "t": 0.1, "hl": [11, 23]}]),
    ch("jensen", 1620, 680, s=0.56, seed=5, mood="smug", look=-0.4),
    raw("gr_msf_boards", x=860, y=700, w=1300, h=300, zoom=[1.0, 1.05], grade="saturate(0.7) brightness(0.8)"),
], {}, set="silicon")

put(53, [
    I("mint_stacks3d", 0.2, x=700, y=560, w=620, h=220, bars=[[100, "매출", "100달러", None, "silver"], [62, "순이익", "62달러", None, "gold"]], stagger=0.6, **N),
    num("d", "92%", 1450, 300, size=190),
    txt("d", "매출 중 데이터센터", 1450, 450, size=44),
    txt(0.2, "엔비디아 · 2026년 5~7월", 700, 150, size=46),
], {"cue": {"d": "92%가"}}, set="silicon")

put(54, [
    raw("gr_msf_racks", zoom=[1.04, 1.12], grade="saturate(0.7) brightness(0.5)", slot="bg", slotCut=True),
    ch("jensen", 760, 630, s=0.82, seed=5, mood="smug", look=0.3, t=0.1, slot="c1", slotCut=True),
    txt(0.3, "젠슨 황 · 엔비디아 CEO", 1440, 180, size=50, color=LIGHT, out="end", cut=True),
], group="jensen")

put(55, [
    raw("gr_msf_racks", zoom=[1.12, 1.16], grade="saturate(0.7) brightness(0.5)", cont=True, slot="bg"),
    ch("jensen", 760, 630, s=0.82, seed=5, rise=False, slot="c1", talk=[[0.0, 2.6]], arm=[[0.0, 3.0]], mood="smug", look=0.3,
       say={"s": "더 많이 살수록,/더 많이 아낀다", "en": "The more you buy, the more you save", "t": 0.05}),
], group="jensen")

put(56, [
    dual(0.05, 800, 360, 1300, head="젠슨 황 · 실적 발표 2026.8.26", size=48, lines=[
        {"en": "AI has reached its inflection point.", "ko": "AI는 변곡점에 왔다", "t": 0.05},
        {"en": "Now, compute is revenue.", "ko": "이제, 연산이 곧 매출이다", "t": "c", "hl": [5, 24]}]),
    ch("jensen", 1640, 680, s=0.55, seed=5, talk=[["c", 9]], mood="smug", look=-0.4),
], {"cue": {"c": "이제"}}, set="silicon")

put(57, [
    I("gr_bars", 0, x=620, y=470, w=700, h=460, light=True, vmax=1200, bars=[{"v": 1200, "label": "순이익", "val": "1,200억 달러", "c": "gold", "t": "p"}], bw=280, **N),
    I("mint_board", 0, x=1380, y=420, w=820, h=420, rule=[-360, -60, 720], rows=[
        {"s": "NVDA 시가총액", "x": -360, "y": -120, "size": 46, "color": "#ffb341"},
        {"s": "$5,000,000,000,000", "x": -360, "y": 20, "size": 60, "color": "#5cff7a", "t": "m"},
        {"s": "2025.10.29 · 세계 처음", "x": -360, "y": 130, "size": 40, "t": "m"}]),
    txt(0.2, "2026 회계연도", 620, 120, size=46),
], {"cue": {"p": "1,200억", "m": "시가총액"}}, set="silicon")

# ============================================================ 삽 가게 2호 한국
put(58, [raw("gr_korea_night", zoom=[1.12, 1.25], fx=0.62, fy=0.7, grade="saturate(1.05) contrast(1.05)", vig=0.35),
         txt(0.4, "삽 가게 2호", 1450, 200, size=90, color=GOLD)], {"cue": {"cz": "한국에"}, "cam": [("cz", 1100, 500, 1.08)]})

put(59, [
    I("ai_hbm3d", 0, x=760, y=430, w=1000, h=860, mode="clean", n=12, grow=[0.2, "w"], gap=0.08, dist=7.8, **N),
    num("w", "12장", 1560, 340, size=170),
    txt(0.3, "HBM = D램을 쌓아 이은 메모리", 1500, 600, size=42),
], {"cue": {"w": "열두"}}, set="silicon")

put(60, [
    I("gr_flow", 0, x=960, y=440, stations=[{"kind": "gpu", "x": 0, "label": "블랙웰 B200", "sub": "HBM 8개", "t": 0.3, "lead": 0.8, "s": 1.25}], speed=0, road=1400, **N),
    num("e", "8", 1650, 330, size=220, color=GOLD),
], {"cue": {"e": "여덟", "cz": "블랙웰"}, "cam": [("cz", 960, 420, 1.1)]}, set="silicon")

put(61, [
    I("gr_bars", 0, x=900, y=450, w=1100, h=470, light=True, vmax=50, bars=[{"v": 50, "label": "SK하이닉스", "val": "50%", "c": "gold", "t": "s"},
                                                                     {"v": 33, "label": "삼성전자", "val": "33%", "c": "blue", "t": "m"}, {"v": 18, "label": "마이크론", "val": "18%", "c": "gray", "t": "m"}], **N),
    txt(0.2, "HBM 시장 점유율 · 2026년 2분기 (카운터포인트)", 900, 110, size=42),
], {"cue": {"s": "절반을", "m": "3분의"}}, set="silicon")

put(62, [
    I("mint_board", 0, x=960, y=380, w=1400, h=560, rule=[-620, -160, 1240], rows=[
        {"s": "2026. 5. 27", "x": -620, "y": -170, "size": 50, "color": "#ffb341"},
        {"s": "SK하이닉스 시가총액", "x": -620, "y": -40, "size": 60},
        {"s": "$1,000,000,000,000", "x": -620, "y": 110, "size": 88, "color": "#5cff7a", "t": "t"}]),
    I("mint_tape", 0, x=960, y=760, w=2140, rot=-0.02, s="SK하이닉스 ▲ ··· HBM ▲ ··· 삼성전자 ▲ ··· 마이크론 ▲ ··· SK하이닉스 ▲ ··· HBM ▲ ··· ", speed=90),
], {"cue": {"t": "1조"}}, set="board")

put(63, [
    I("ai_hbm3d", 0, x=560, y=430, w=800, h=760, mode="engrave", n=12, grow=[0.0, 0.1], gap=0.08, dist=7.8, **N),
    num(0.2, "80%", 1330, 400, size=230, color=GOLD, plain=True),
    I("mint_coins3d", 0, x=1400, y=720, w=700, h=300, n=160, r=1.8, zoom=1.0, grow=[0, 3.0], full=0.6, rain=[[0.0, 3.0, 4]], seed=7, **N),
], {}, set="vault")

put(64, [
    I("gr_bars", 0, x=760, y=460, w=900, h=470, light=True, vmax=107.4, bars=[{"v": 107.4, "label": "전체", "val": "107조 4천억", "c": "blue", "t": 0.3},
                                                                       {"v": 106.5, "label": "반도체", "val": "106조 5천억", "c": "gold", "t": "s"}], vsz=46, **N),
    txt(0.1, "삼성전자 · 2026년 3분기 영업이익", 760, 100, size=46),
    I("mint_rstamp", "s", x=1580, y=330, rot=-0.08, s="99%", size=110, enter="slam"),
], {"cue": {"s": "106조"}}, set="silicon")

put(65, [
    raw("gr_sw_racks", zoom=[1.0, 1.05], grade="sepia(0.2) brightness(0.4) blur(2px)"),
    I("gr_bars", 0, x=960, y=460, w=900, h=460, light=True, vmax=1152.8, bars=[{"v": 1152.8, "label": "10월 전체 수출", "val": "1,153억 달러", "c": "gray", "t": 0.2},
                                                                         {"v": 564.4, "label": "반도체", "val": "564억 달러", "c": "gold", "t": "s"}], **N),
    num("h", "49%", 1650, 260, size=140, color=GOLD),
], {"cue": {"s": "반도체가", "h": "절반"}})

put(66, [
    raw("gr_korea_night", zoom=[1.2, 1.3], fx=0.62, fy=0.7, grade="saturate(0.8) brightness(0.55)"),
    txt(0.2, "삽 장수는", 960, 320, size=100, color=LIGHT),
    txt("q", "끝까지 웃을 수 있을까", 960, 490, size=118, color=GOLD, enter="pop"),
], {"cue": {"q": "삽"}})

# ============================================================ 반전 — 브래넌의 끝
put(67, [
    pr(0, "gr_brannan", 600, 420, 640, 790, rot=-0.03, grade="sepia(0.3)"),
    ch("brannan", 1400, 640, s=0.76, seed=4, mood="smug", arm=[["r", 6]], look=-0.3),
    I("mint_rstamp", "r", x=1300, y=150, rot=-0.08, s="캘리포니아 최고 부자", size=50, enter="slam"),
], {"cue": {"r": "캘리포니아"}}, set="vault")

put(68, [raw("gr_camp1850", zoom=[1.1, 1.22], fx=0.4, fy=0.6, grade="sepia(0.45) contrast(1.05)"),
         txt(0.3, "금광 캠프 · 1850", 1500, 790, size=40, color=LIGHT)],
    {"cue": {"cz": "수력"}, "cam": [("cz", 960, 440, 1.1)]})

put(69, [
    I("mint_card", 0, x=660, y=440, w=980, h=520, lh=100, size=54, rot=-0.02, lines=[
        {"s": "브래넌의 사업 · 1860~1870", "size": 40, "color": "#7a5a20"}, {"s": "철도 — 기욺", "t": 0.3}, {"s": "온천 휴양지 — 기욺", "t": "r"},
        {"s": "1870 이혼 위자료를 현금으로", "t": "m", "color": "#c0392b"}]),
    ch("brannan", 1500, 650, s=0.7, seed=4, mood="smug", moods=[["c", "worry"]], look=-0.3),
    I("mint_rstamp", "c", x=640, y=700, rot=-0.12, s="붕괴", size=110, enter="slam"),
], {"cue": {"c": "제국은", "r": "철도와", "m": "1870년"}}, set="ledger")

put(70, [
    ch("brannan", 760, 640, s=0.78, seed=4, mood="worry", arm=[[0.4, 6]], look=0.4),
    I("mint_mtag", "p", x=1450, y=420, w=400, h=220, rot=-0.06, s="연필", size=110, sub="집집마다 · 1887", subSize=34, enter="slap"),
], {"cue": {"p": "연필을"}}, set="desk")

put(71, [
    raw("gr_brannan", zoom=[1.0, 1.08], fx=0.5, fy=0.35, grade="grayscale(1) brightness(0.5) contrast(1.1)"),
    txt("d", "1889. 5. 5", 960, 350, size=110, color=LIGHT),
    txt("m", "자식들에게 몇 달러씩", 960, 560, size=60, color=LIGHT),
], {"cue": {"d": "1889년", "m": "자식들에게"}}, set="vault")

# ============================================================ 시스코 (롱테이크 2: 75~79 같은 그룹, 선이 이어서 그려짐)
put(72, [raw("gr_sw_rack2", zoom=[1.0, 1.08], grade="sepia(0.25) contrast(1.05)"), num("y", "26년 전", 1500, 200, size=120, color=GOLD)], {"cue": {"y": "26년"}})

put(73, [
    raw("gr_sw_racks", zoom=[1.02, 1.12], grade="sepia(0.2) contrast(1.05)"),
    I("mint_mtag", "c", x=1500, y=300, w=440, h=220, rot=-0.06, s="시스코", size=100, sub="인터넷 장비 · 2000", subSize=32, enter="slap"),
    txt(0.3, "영화 〈Story Without End〉 1950", 400, 810, size=38, color=LIGHT),
], {"cue": {"c": "시스코였습니다"}})

LINE = dict(x=1000, y=440, w=1440, h=520, pts=CS_PTS, vmax=85, grid=[20, 40, 60, 80], xt=[[0.0, "1995"], [CS_I["2000-01"] / (len(CS_PTS) - 1), "2000"],
            [CS_I["2005-01"] / (len(CS_PTS) - 1), "2005"], [CS_I["2010-01"] / (len(CS_PTS) - 1), "2010"], [CS_I["2015-01"] / (len(CS_PTS) - 1), "2015"],
            [CS_I["2020-01"] / (len(CS_PTS) - 1), "2020"], [1.0, "2025"]], ref={"v": 80.06}, light=True)
P00 = CS_I["2000-03"] / (len(CS_PTS) - 1)
P01 = CS_I["2001-04"] / (len(CS_PTS) - 1)
P02 = LOW / (len(CS_PTS) - 1)
MARKS = [{"i": CS_I["1999-12"], "s": "이익의 97배", "t": "pe", "dy": 70, "align": "right", "dx": -30},
         {"i": CS_I["2000-03"], "s": "세계 1위 · 5,555억 달러", "sub": "2000.3.27", "t": "top", "dy": -90, "align": "left", "dx": 20},
         {"i": CS_I["2001-04"], "s": "8,500명 감원", "t": "cut", "dy": -60, "align": "left", "dx": 30},
         {"i": LOW, "s": "−87%", "sub": "2002", "t": "low", "dy": 10, "align": "left", "dx": 40, "c": RED},
         {"i": CS_I["2025-12"], "s": "25년 만에 다시", "sub": "2025.12", "t": "back", "dy": -100, "align": "right", "dx": -20}]

def mk(old: int, new: int) -> list:
    """앞 비트에서 이미 나온 표시(old 개)는 t=-5 (다시 튀어나오지 않게), 이번 비트에 새로 나올 것만 cue 로."""
    return [{**m, "t": -5} for m in MARKS[:old]] + MARKS[old:new]


put(74, [I("gr_line", 0, **LINE, slot="line", slotCut=True, draw=[[0, 0.02], [7.4, CS_I["1999-12"] / (len(CS_PTS) - 1)]], zoom=[[0, 0.96], [7.6, 1.0]], marks=mk(0, 1), **N),
         txt(0.2, "시스코 주가 (월 종가, 달러)", 960, 90, size=44, color=LIGHT, depth=0, slot="tt"),
         ch("chambers", 1640, 700, s=0.5, seed=4, slot="ch", slotCut=True, mood="smug", t=0.4, look=-0.4, depth=0)],
    {"cue": {"pe": "97배"}}, set="board", group="cisco")
put(75, [I("gr_line", 0, **LINE, slot="line", slotCut=True, cont=True, draw=[[0, CS_I["1999-12"] / (len(CS_PTS) - 1)], ["top", P00]], zoom=[[0, 1.0], [11.7, 1.05]], marks=mk(1, 2), **N),
         ch("chambers", 1640, 700, s=0.5, seed=4, slot="ch", slotCut=True, mood="smug", moods=[["top", "shock"]], rise=False, look=-0.4, depth=0)],
    {"cue": {"top": "세계에서"}}, set="board", group="cisco")
put(76, [I("gr_line", 0, **LINE, slot="line", slotCut=True, cont=True, draw=[[0, P00], ["cut", P01]], zoom=[[0, 1.05], [6.9, 1.08]], marks=mk(2, 3), **N),
         ch("chambers", 1640, 700, s=0.5, seed=4, slot="ch", slotCut=True, mood="smug", moods=[["cut", "shock"]], rise=False, look=-0.4, depth=0)],
    {"cue": {"cut": "8,500명을"}}, set="board", group="cisco")
put(77, [I("gr_line", 0, **LINE, slot="line", slotCut=True, cont=True, draw=[[0, P01], [5.8, P01 + 0.012]], zoom=[[0, 1.08], [5.8, 1.11]], marks=mk(3, 3), **N),
         dual(0.05, 1290, 230, 820, size=30, head="시스코 보도자료 · 2001.4.16", lines=[
             {"en": "...the recent significant and unexpected drop in customer demand.", "ko": "고객 수요가 크게, 그리고 예상치 못하게 줄었다", "t": "q", "hl": [12, 47]}], depth=0, out="end", cut=True),
         ch("chambers", 1640, 700, s=0.5, seed=4, slot="ch", slotCut=True, mood="worry", rise=False, talk=[["q", 9]], look=-0.4, depth=0)],
    {"cue": {"q": "고객"}}, set="board", group="cisco")
put(78, [I("gr_line", 0, **LINE, slot="line", slotCut=True, cont=True, draw=[[0, P01 + 0.012], ["low", P02], ["back", 1.0]], zoom=[[0, 1.11], [8.4, 1.0]], marks=mk(3, 5), **N)],
    {"cue": {"low": "2002년까지", "back": "25년"}}, set="board", group="cisco")

put(79, [
    raw("gr_sw_lab", zoom=[1.0, 1.08], grade="sepia(0.3) brightness(0.55)"),
    txt("w", "꼭대기에서 산 사람은", 960, 320, size=90, color=LIGHT),
    txt("y", "25년", 960, 500, size=170, color="#ff6b5a", enter="pop"),
], {"cue": {"w": "꼭대기에서", "y": "25년을"}})

# ============================================================ 답 — 리바이
put(80, [pr(0, "gr_levi", 640, 430, 600, 690, rot=-0.025, grade="sepia(0.3)"), ch("levi", 1420, 640, s=0.74, seed=6, look=-0.3)], set="desk")

put(81, [raw("gr_mkt_cross", zoom=[1.02, 1.1], grade="sepia(0.35) contrast(1.05)"),
         txt(0.3, "샌프란시스코 · 1906", 400, 810, size=38, color=LIGHT)], {"cue": {"cz": "튼튼한"}, "cam": [("cz", 960, 480, 1.1)]})

put(82, [
    pr(0, "gr_levi_ad", 640, 430, 720, 714, rot=-0.03),
    num("y", "1853 →", 1420, 300, size=130),
    num("n", "170년+", 1420, 480, size=150, color=GOLD),
    ch("levi", 1420, 820, s=0.4, seed=6, mood="smug"),
], {"cue": {"y": "1853년부터", "n": "170년"}}, set="desk")

put(83, [
    ch("brannan", 360, 640, s=0.62, seed=4, mood="worry"),
    ch("levi", 1560, 640, s=0.62, seed=6, mood="smug"),
    txt(0.3, "골드러시가 끝난 뒤에도", 960, 200, size=70),
    txt("a", "그 물건을 살 사람이 있었는가", 960, 340, size=84, color=GOLD, enter="pop"),
], {"cue": {"a": "그"}}, set="poster")

put(84, [
    ch("brannan", 420, 620, s=0.66, seed=4, mood="worry", arm=[[0.2, 3]]),
    ch("miner", 760, 680, s=0.46, seed=8, t=0.4),
    ch("levi", 1260, 620, s=0.66, seed=6, mood="smug", arm=[["l", 9]], t="l"),
    I("gr_people", "l", x=1660, y=640, n=3, go=0, gap=120, s=0.55, **N),
    I("mint_mtag", 0.3, x=580, y=110, w=440, h=130, s="손님: 금 캐는 사람", size=40, enter="pop"),
    I("mint_mtag", "l", x=1420, y=110, w=460, h=130, s="손님: 일하는 모든 사람", size=40, enter="pop"),
], {"cue": {"l": "리바이의"}}, set="poster")

# ============================================================ 지금에 대 보기 + 열린 끝
put(85, [
    I("gr_page", 0, x=640, y=440, w=820, h=780, rot=-0.02, head="SK하이닉스 3분기 실적 발표", sub="2026.10.28", lines=["", "2030년까지 수요가 공급을", "웃도는 구조가 지속될 것", "", "14개 주요 고객과 장기공급계약", "(2027~28년 생산능력의 50% 이상)"], **N),
    num("y", "2030", 1460, 300, size=170, color=GOLD),
    txt("y", "까지 공급 부족 (회사 전망)", 1460, 450, size=40),
    I("mint_rstamp", "c", x=1460, y=640, rot=-0.08, s="고객 14곳 · 계약", size=50, enter="slam"),
], {"cue": {"y": "2030년까지", "c": "고객"}}, set="desk")

put(86, [I("gr_line", 0, **{**LINE, "light": False}, draw=[[0, P02]], zoom=[[0, 1.0]], marks=[{**m, "t": -5} for m in MARKS[1:4]], alpha=0.85, **N)], set="lighttable")

put(87, [
    raw("gr_pan_close", zoom=[1.0, 1.08], grade="sepia(0.4) brightness(0.45) blur(3px)"),
    I("mint_card", 0.2, x=560, y=430, w=760, h=380, lh=80, size=50, rot=-0.03, lines=[{"s": "질문 1", "size": 40, "color": "#7a5a20"}, {"s": "금을 캐는 쪽인가,", "t": "q1"}, {"s": "삽을 파는 쪽인가", "t": "q1"}]),
    I("mint_card", "q2", x=1380, y=470, w=820, h=420, lh=80, size=50, rot=0.03, lines=[{"s": "질문 2", "size": 40, "color": "#7a5a20"}, {"s": "골드러시가 끝나도", "t": "q2"}, {"s": "살 사람이 있는가", "color": RED, "t": "q3"}], enter="slap"),
], {"cue": {"q1": "이", "q2": "그리고", "q3": "이"}})

put(88, [
    ch("brannan", 420, 640, s=0.68, seed=4, mood="smug", look=0.3),
    ch("levi", 1500, 640, s=0.68, seed=6, look=-0.3, t="l"),
    I("mint_mtag", "b", x=420, y=110, w=360, h=130, s="브래넌?", size=60, enter="pop"),
    I("mint_mtag", "l", x=1500, y=110, w=360, h=130, s="리바이?", size=60, enter="pop"),
    txt(0.2, "엔비디아 · SK하이닉스", 960, 420, size=64),
], {"cue": {"b": "브래넌일까요", "l": "리바이일까요"}}, set="poster")

put(89, [
    I("gr_flow", 0, x=960, y=440, stations=[{"kind": "phone", "x": 0, "label": "구독료", "t": 0.0, "lead": 2.0}, {"kind": "fab", "x": 1150, "label": "SK하이닉스", "sub": "80%", "t": "g", "lead": 1.2}], speed=260, **N),
], {"cue": {"g": "흘러갑니다"}}, set="silicon")
