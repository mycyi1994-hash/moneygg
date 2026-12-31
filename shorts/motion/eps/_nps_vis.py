"""국민연금 편 화면 (비트 이름 = _nps_script.S 의 k). 좌표 = 패널(가운데 960, 440 · 1920×880, 아래 자막 띠). 1판 2026-12-29.

이 편의 판 (web/scenes/paper_np.js): 통장 속지 · 연금 창구 · 기금 운용실(저수조) · 1990년대 안방 · 지금 방 · 1982년 미국 주택가·재무부 방.
꿰는 소품 = 통장(찍히는 줄) + 태어난 해 번호표 + 기금 저수조 (가득 → 헐어 씀 → 0원 → 미국 항아리 셋).
정점 = e_open 수표 → 정적 → e_nov 빈 항아리 '쾅' → 정적 → e_loan 옆 항아리에서 끌어옴 → e_june 175억.
한 화면 요소 3개 이하. 지어낸 말 없음: 어머니 말풍선 = 칼럼에 적힌 걱정, 레이건 = 1983-04-20 연설 원문.
"""
from __future__ import annotations

from ._kit import I
from ._items import V
from ._nps_script import S

VIS: dict = {}
SHOT: dict = {}
ERA: dict = {}
N = {"in": "none"}
CEN = dict(x=960, y=440)
FULL = dict(x=960, y=440, w=2040, h=1180)
YEL, TEAL, RED, LIGHT, INK, MINT, CORAL = "#ffd23f", "#0f7f78", "#c8361f", "#f2fbf9", "#15242b", "#7ee8d6", "#e4572e"
CAP = {kw["k"]: cap for cap, _, kw in S}
DARKP, WHITE, GOLDP, REDP = "rgba(5,26,31,0.88)", "rgba(255,253,243,0.93)", "rgba(255,210,63,0.96)", "rgba(190,48,24,0.94)"
FILMG = "grayscale(1) contrast(1.1) brightness(0.97)"
COLOR = "contrast(1.04) saturate(1.05)"
GRADE = {"now": "now", "vault": "vault", "warm": "warm", "us82": "us82", "night": "night", "old": None}
AIR = {"now": ("dust", 0.25), "vault": ("dust", 0.3), "warm": ("dust", 0.5), "us82": ("dust", 0.4), "night": ("dust", 0.35), "old": ("dust", 0.4)}


def put(k, shot, era, items, kw=None, bg=None, **vk):
    for _it in items:                                                  # 다음 글이 뜨기 전에 다 사라지게 (겹침 방지)
        if isinstance(_it.get("out"), str) and _it["out"] != "end":
            _it.setdefault("odt", -0.32)
    assert k in CAP, k
    its = ([I("np_bg", 0, kind=bg, **CEN, z=-3, **N)] if bg else []) + items
    vk.setdefault("dark", True)
    vk.setdefault("drift", 0.05)
    VIS[k] = {"vis": V(its, **vk), "kw": kw or {}}
    SHOT[k], ERA[k] = shot, era


def txt(t, s, x, y, size=56, **kw):
    kw.setdefault("raw", True)
    pl = kw.get("plate")
    col = INK if pl in (WHITE, GOLDP) else "#ffffff" if pl == REDP else LIGHT
    return I("text", t, s=s, x=x, y=y, size=size, font=kw.pop("font", "sans"), color=kw.pop("color", col), depth=0, **kw)


def num(t, s, x, y, size=170, **kw):
    kw.setdefault("raw", True)
    pl = kw.get("plate")
    col = INK if pl in (WHITE, GOLDP) else "#ffffff" if pl == REDP else YEL
    return I("text", t, s=s, x=x, y=y, size=size, font="serif", color=kw.pop("color", col), enter=kw.pop("enter", "pop"), depth=0, **kw)


def film(clip, **kw):
    kw.setdefault("zoom", [1.02, 1.09])
    kw.setdefault("vig", 0.4)
    kw.setdefault("grainA", 0.07)
    kw.setdefault("grade", COLOR if clip.startswith(("np_69", "np_n_", "np_rg", "np_82", "np_85")) else FILMG)
    return I("mint_raw", kw.pop("t", 0), clip=clip, **{**FULL, **kw}, **{"in": kw.pop("enter", "none")})


def ch(who, x, y=560, s=0.72, t=0.05, **kw):
    kw.setdefault("legs", 1)
    return I("gr_char", t, who=who, x=x, y=y, s=s, **{**N, **kw})


def piece(kind, t=0, x=960, y=440, **kw):
    return I(kind, t, x=x, y=y, **{**N, **kw})


def sfx(kind, c, gain=0.3):
    return {"type": kind, "cue": c, "gain": gain} if isinstance(c, str) else {"type": kind, "t": c, "gain": gain}


# ================================================================ 오픈
put("o_203", "중간(돈다발 둘)", "now", [
    piece("np_stack", 0, x=960, y=700, items=[{"s": "낸 돈", "v": 203, "lab": "203만 원", "t": 0.05, "d": 0.4, "size": 84}, {"s": "받은 돈", "v": 5400, "lab": "5,400만 원", "t": "r", "d": 1.3, "size": 96, "c": "#e6b93c"}], h=470, bw=330, gap=790, rows=22),
    num(0.0, "203만 원 냈더니", 760, 330, size=130, plate=DARKP, z=3, out="r"),
    num("x", "26배", 890, 400, size=220, color="#ffffff", plate=REDP, z=3, out="n"),
    num("n", "국민연금", 890, 400, size=150, plate=GOLDP, z=3),
], {"cue": {"r": "5,400만", "x": "스물여섯", "n": "국민연금입니다."}, "sfx": [sfx("n_print", 0.05, 0.4), sfx("n_coins", "r", 0.5), sfx("n_ding", "n", 0.4)], "amb": ("n_bank", 0.10)}, bg="desk")

put("o_who", "전경(1960년 서울 영상)", "old", [
    film("np_60_pick"),
    txt(0.3, "1960년 서울", 960, 110, size=54, plate=DARKP, z=3),
    num("n", "1928~1939년생", 960, 330, size=120, plate=DARKP, z=3),
    txt("p", "14만 8천여 명 평균", 960, 510, size=72, plate=GOLDP, z=3),
], {"cue": {"n": "1939년", "p": "14만"}, "amb": ("wind", 0.14), "sfx": [sfx("n_ding", 0.05, 0.3)]})

put("o_2005", "근접(2005년생)", "night", [
    ch("np_young", 480, 560, 0.76, moods=[[0, "calm"], ["z", "worry"]], look=0.5, arm=[["w", "f"]], seed=3),
    piece("np_ticket", 0, x=1330, y=430, yr=2005, sub="20년을 내면", t0=0.15, out="w"),
    num("w", "한 달 65만 원", 1330, 190, size=110, plate=GOLDP, out="z"),
    txt("w", "평균 월급 · 65세부터 · 지금 가치", 1330, 340, size=50, plate=WHITE, out="z"),
    piece("np_years", "f", x=1330, y=600, a=2066, b=2072, step=2, w=860, marks=[{"yr": 2070, "s": "2070년 첫 연금", "t": "f", "c": TEAL, "lv": 0}, {"yr": 2069, "s": "2069년 기금 바닥", "t": "z", "c": RED, "lv": 1.35, "size": 62}]),
], {"cue": {"w": "65만", "f": "첫", "z": "1년"}, "sfx": [sfx("n_ding", 0.1, 0.35), sfx("n_print", 0.2, 0.3), sfx("m_sub", "z", 0.45)]}, bg="room")

put("o_sp", "초근접(얼굴)", "night", [
    ch("np_young", 960, 640, 1.08, moods=[[0, "worry"]], look=0.1, talk=[[0.1, "t"]], arm=[[0.4, "t"]], seed=3, legs=0,
       say={"s": "차라리 S&P500이나 살게", "t": 0.4, "size": 60, "maxW": 1000}, out="c"),
    ch("np_young", 960, 640, 1.08, moods=[[0, "calm"]], look=-0.2, seed=3, legs=0, t="c"),
    txt("c", "이 말, 뒤에서 계산합니다", 960, 130, size=70, plate=GOLDP),
], {"cue": {"t": "요즘", "c": "이"}}, bg="room")

put("o_fund", "전경(저수조)", "vault", [
    piece("np_tank", 0, x=560, y=490, w=720, h=520, lvl=[[0, 0.15], [0.3, 0.86, 2.6]], inn=[[0, 1]], inv=[[0, 0], ["g", 1]], labs=["보험료", "투자 수익"]),
    txt(0.2, "국민연금 기금", 1390, 170, size=60, color=MINT),
    num("a", "1,664조 원", 1390, 330, size=140),
    num("g", "번 돈 1,166조 원", 1400, 570, size=96, plate=GOLDP),
], {"cue": {"a": "1,664조", "g": "투자로"}, "amb": ("n_vault", 0.18), "sfx": [sfx("n_coins", 0.3, 0.45), sfx("n_coin", "g", 0.4)]}, bg="vault")

put("o_q", "분할(세 장면 예고)", "vault", [
    piece("np_tank", 0, x=960, y=500, w=900, h=520, lvl=[[0, 0.86], [0.3, 0.12, 4.5]], flo=[[0, 1]], labs=["", "", "연금"]),
    txt(0.2, "이렇게 버는데 왜?", 960, 110, size=76, color=YEL, out="b"),
    film("np_60_wall", t="b", z=2, zoom=[1.05, 1.1]),
    num("b", "몇 년생이 얼마를?", 960, 440, size=110, plate=DARKP, z=3, out="c"),
    film("np_rg_wide", t="c", z=2),
    txt("b", "1960년 서울", 960, 100, size=48, plate=DARKP, z=3, out="c"),
    txt("c", "1983년 백악관", 960, 100, size=48, plate=DARKP, z=3, out="u"),
    txt("u", "1982년 4월 워싱턴", 960, 100, size=48, plate=DARKP, z=3),
    num("c", "기금이 비면?", 960, 440, size=130, plate=DARKP, z=3, out="u"),
    film("np_82_street", t="u", z=2),
    num("u", "1982년 미국", 960, 440, size=170, z=3, plate=DARKP),
], {"cue": {"b": "태어난", "c": "기금이", "u": "1982년"}, "amb": ("n_vault", 0.14), "sfx": [sfx("n_print", "b", 0.35), sfx("n_print", "c", 0.35), sfx("n_ding", "u", 0.4)]}, bg="vault")

# ================================================================ 1장 — 기금은 어디서 구르나
put("f_half", "중간(창구와 저수조)", "now", [
    ch("np_90", 330, 560, 0.70, moods=[[0, "worry"], ["h", "calm"]], look=0.5, arm=[[0.3, "h"]], seed=5, out="p"),
    piece("np_tank", 0, x=1130, y=480, w=680, h=470, lvl=[[0, 0.62], ["p", 0.72, 3], ["o", 0.66, 3]], inn=[[0, 0.3], ["i", 1]], flo=[[0, 0.3], ["o", 0.8]], labs=["들어옴 64조", "", "나감 50조"], inv=None, out="p"),
    film("np_85_floor", t="p", z=2),
    txt("p", "1985년 뉴욕 증권거래소", 960, 90, size=48, plate=DARKP, z=3),
    num("p", "남는 돈 = 투자", 960, 640, size=120, plate=GOLDP, z=3),
], {"cue": {"h": "반만", "i": "64조", "o": "50조", "p": "남는"}, "amb": ("n_bank", 0.16), "sfx": [sfx("n_coins", "i", 0.4), sfx("n_coin", "o", 0.4)]}, bg="bank")

put("f_1166", "근접(도넛)", "vault", [
    piece("np_pie", 0, x=580, y=440, r=290, items=[{"v": 54.5, "c": YEL, "t": "t"}, {"v": 45.5, "c": "#3f9b95", "t": 0.2}], mid=["들어온 돈", "2,140조"]),
    txt("t", "절반 넘게 투자로 번 돈", 1370, 200, size=66, plate=GOLDP),
    num("e", "연 8%", 1370, 450, size=190),
    txt("e", "1988~2025년 평균", 1370, 650, size=52, plate=DARKP),
], {"cue": {"t": "절반", "e": "평균"}, "amb": ("n_vault", 0.18), "sfx": [sfx("n_coins", "t", 0.4)]}, bg="vault")

put("f_port", "삽입(밤의 지구 영상)", "old", [
    film("np_n_europe", out="u"),
    film("np_n_us", t="u", z=0),
    film("np_n_korea", t="b", z=1),
    film("np_n_asia", t="c", z=2),
    txt(0.2, "1,664조 원, 어디에?", 960, 120, size=64, plate=DARKP, z=3),
    num("a", "해외 주식 36%", 960, 340, size=150, plate=DARKP, z=3, out="b"),
    num("b", "국내 주식 26%", 960, 340, size=150, plate=DARKP, z=3, out="c"),
    num("c", "채권 23%", 960, 310, size=120, plate=DARKP, z=3),
    num("d", "빌딩·도로 등 14%", 960, 500, size=120, plate=DARKP, z=3),
], {"cue": {"u": "보면", "a": "해외", "b": "국내", "c": "채권,", "d": "빌딩과"}, "amb": ("n_vault", 0.18), "sfx": [sfx("n_coin", "a", 0.4), sfx("n_coin", "b", 0.4), sfx("n_coin", "c", 0.35), sfx("n_coin", "d", 0.35)]})

put("f_apple", "중간(명세서)", "vault", [
    piece("np_slip", 0, x=560, y=430, w=840, rows=[["월급", "3,000,000"], ["국민연금", "-142,500"]], hot={"row": 1, "t": 0.6}),
    txt("a", "→ 애플 · 엔비디아", 1440, 260, size=72, color=YEL),
    num("n", "5,100만 주", 1440, 460, size=140),
    txt("n", "엔비디아, 2026년 9월 말", 1440, 610, size=50, plate=DARKP),
], {"cue": {"a": "애플과", "n": "5,100만"}, "amb": ("n_vault", 0.16), "sfx": [sfx("n_print", 0.1, 0.4), sfx("n_ding", "n", 0.4)]}, bg="vault")

put("f_100", "전경(1969년 거리, 사람들)", "vault", [
    film("np_69_street", z=5, out="w"),
    num(0.3, "문제는 사람 수", 960, 380, size=150, plate=DARKP, z=6, out="w"),
    txt(0.3, "1969년 서울", 960, 180, size=52, plate=DARKP, z=6, out="w"),
    piece("np_crowd", 0, x=960, y=480, old=[[0, 0], ["a", 29, 1.2], ["b", 150, 3.2]]),
    txt("w", "내는 사람 100명", 500, 110, size=60, color=YEL),
    txt("a", "받는 어르신 29명", 1370, 110, size=60, color=MINT, out="b"),
    num("b", "2070년 150명", 1370, 105, size=92, color="#ffffff", plate=REDP),
], {"cue": {"w": "지금은", "a": "29명을", "b": "2070년에는"}, "amb": ("n_vault", 0.12), "sfx": [sfx("m_sub", "b", 0.4)]}, bg="dark")

put("f_1p", "롱테이크(물이 빠지는 저수조)", "vault", [
    piece("np_tank", 0, x=600, y=330, w=820, h=400, lvl=[[0, 0.86], [0.6, 0.6, 3.5], ["a", 0.02, 3.2], ["c", 0.34, 1.6], ["d", 0.02, 3.4]], flo=[[0, 1]], labs=["", "", "연금"]),
    piece("np_years", 0, x=960, y=700, a=2026, b=2086, step=10, w=1560, cur=[[0, 2026], [0.6, 2040, 3.5], ["a", 2069, 3.2], ["d", 2082, 3]], marks=[
        {"yr": 2069, "s": "4.6% → 2069년", "t": "b", "c": RED, "dx": -150}, {"yr": 2082, "s": "5.6% → 2082년", "t": "d", "c": TEAL, "lv": 1.1, "dx": -120}]),
], {"cue": {"a": "예산정책처는", "b": "2069년에", "c": "1%포인트를", "d": "2082년입니다."}, "amb": ("n_vault", 0.18), "sfx": [sfx("n_coins", 0.6, 0.35), sfx("m_sub", "b", 0.4), sfx("n_coins", "c", 0.4)]}, bg="vault")

# ================================================================ 2장 — 1928~1950년생
put("a_mom", "중간(안방)", "warm", [
    ch("np_gran", 420, 560, 0.70, mood="calm", look=0.4, seed=7, out="x"),
    ch("np_gpa", 760, 560, 0.72, t="m", mood="happy", look=-0.4, seed=8, out="x"),
    piece("np_book", "y", x=1310, y=420, w=960, title="남편의 국민연금", rows=[{"a": "가입", "b": "1988년", "t": "y"}, {"a": "낸 기간", "b": "7년", "t": "s"}, {"a": "낸 돈 모두", "b": "500만 원 미만", "t": "p", "c": RED}]),
    ch("np_gran", 420, 560, 0.70, t="x", mood="sad", look=0.3, seed=7),
    txt(0.4, "83세 어머니", 1310, 420, size=72, plate=WHITE, out="y"),
], {"cue": {"m": "남편은", "y": "1988년에", "s": "7년을", "x": "세상을", "p": "500만"}, "amb": ("clock", 0.14), "sfx": [sfx("n_print", "y", 0.4), sfx("n_print", "s", 0.4), sfx("n_print", "p", 0.4)]}, bg="oldhome")

put("a_worry", "초근접(어머니)", "warm", [
    ch("np_gran", 560, 640, 1.05, moods=[[0, "calm"], ["w", "worry"]], look=0.35, seed=7, legs=0,
       say={"s": "후손들에게 부담이 될까 봐 걱정", "t": "w", "size": 54, "maxW": 760}),
    num("a", "약 1억 원", 1400, 440, size=140, plate=GOLDP),
    txt(0.4, "30년 가까이 유족연금", 1400, 620, size=56, plate=WHITE),
], {"cue": {"a": "1억", "w": "후손들에게"}, "amb": ("clock", 0.14), "sfx": [sfx("n_coins", "a", 0.35)]}, bg="oldhome")

put("a_three", "전경(1969년 서울 영상)", "old", [
    film("np_69_street"),
    txt(0.2, "1969년 서울", 960, 100, size=52, plate=DARKP, z=3),
    num("a", "월급의 3%", 960, 330, size=170, plate=DARKP, z=3, out="b"),
    num("b", "15년 대신 5년", 960, 330, size=140, plate=DARKP, z=3),
    txt("c", "5년만 내도 평생 연금", 960, 530, size=72, plate=GOLDP, z=3),
], {"cue": {"a": "3%였습니다.", "b": "15년을", "c": "5년만"}, "amb": ("traffic", 0.16)})

put("a_18", "롱테이크(1969년 타작 영상)", "old", [
    film("np_69_rice", zoom=[1.02, 1.14], kb=12),
    txt(0.2, "1969년 서울 근교", 960, 100, size=52, plate=DARKP, z=3),
    num("a", "25년 넘게 나눠서", 960, 330, size=110, plate=DARKP, z=3),
    num("b", "한 달 18만 원 미만", 960, 520, size=120, plate=GOLDP, z=3),
], {"cue": {"a": "25년", "b": "18만"}, "amb": ("wind", 0.14)})

put("b_50", "중간(번호표와 돈다발)", "warm", [
    film("np_69_cart", z=2, out="a"),
    num(0.3, "1950년생이 1위", 960, 330, size=140, plate=DARKP, z=3, out="a"),
    txt(0.6, "1969년, 이들이 열아홉 살이던 해", 960, 510, size=56, plate=GOLDP, z=3, out="a"),
    piece("np_ticket", 0, x=420, y=420, yr=1950, sub="지금까지 1위", t0="a"),
    piece("np_stack", 0, x=1290, y=700, items=[{"s": "낸 돈", "v": 1648, "lab": "1,648만 원", "t": "a", "d": 0.7, "size": 76}, {"s": "받은 돈", "v": 8636, "lab": "8,636만 원", "t": "b", "d": 1.4, "size": 84, "c": "#e6b93c"}], h=440, bw=280, gap=250, rows=20),
], {"cue": {"a": "1,648만", "b": "8,636만"}, "amb": ("clock", 0.10), "sfx": [sfx("n_ding", 0.05, 0.35), sfx("n_print", "a", 0.35), sfx("n_coins", "b", 0.45)]}, bg="oldhome")

put("b_rule", "삽입(약속이 깎임)", "old", [
    film("np_69_square", out="p"),
    num("n", "보험료 3% → 9%", 960, 330, size=130, plate=DARKP, z=3, out="p"),
    txt(0.2, "1969년 서울", 960, 100, size=52, plate=DARKP, z=3, out="p"),
    I("np_bg", "p", kind="oldhome", **CEN, z=0, **N),
    piece("np_bars", "p", x=960, y=700, z=1, items=[{"s": "1988년 약속", "v": 70, "lab": "70%", "t": "s", "c": TEAL}, {"s": "2026년부터", "v": 43, "lab": "43%", "t": "f", "c": CORAL, "lc": RED}], h=430, bw=300, gap=420, vmax=70, size=110),
    txt("p", "40년 내면 받는 비율", 960, 90, size=60, plate=WHITE, z=3),
], {"cue": {"n": "9%까지", "p": '"40년', "s": "70%를", "f": "43%가"}, "amb": ("traffic", 0.12), "sfx": [sfx("n_coins", "s", 0.35), sfx("m_sub", "f", 0.4)]})

# ================================================================ 3장 — 1970~2005년생
put("c_how", "전경(서울 야경 사진)", "old", [
    I("mint_raw", 0, img="np_seoul_a", **FULL, zoom=[1.0, 1.22], kb=12, vig=0.35, grainA=0.04, grade="contrast(1.05)", **N),
    num(0.2, "이제 우리 얘기", 960, 400, size=150, plate=DARKP, z=3, out="b"),
    piece("np_slip", "b", x=960, y=420, w=1080, z=3, title="이 계산의 조건", rows=[["버는 돈", "월 309만 원"], ["누구", "평균만큼 버는 직장인"], ["금액", "지금 월급 수준"]], hot={"row": 2, "t": "c"}),
], {"cue": {"b": "월급", "c": "지금"}, "amb": ("n_vault", 0.12), "sfx": [sfx("n_print", "b", 0.4)]})

put("c_164", "중간(세 세대)", "now", [
    piece("np_bars", 0, x=960, y=700, items=[{"s": "1970년생", "v": 164, "lab": "164만 원", "t": "a", "c": TEAL}, {"s": "1990년생", "v": 134, "lab": "134만 원", "t": "b", "c": "#e0a526"}, {"s": "2005년생", "v": 131, "lab": "131만 원", "t": "c", "c": CORAL}], h=430, bw=290, gap=230, vmax=164, size=88),
    txt(0.3, "스무 살부터 40년 냈을 때, 한 달", 960, 80, size=58, plate=WHITE, out="d"),
    num("d", "-30만 원", 960, 85, size=100, plate=REDP),
], {"cue": {"a": "164만", "b": "134만", "d": "30만", "c": "131만"}, "amb": ("n_bank", 0.10), "sfx": [sfx("n_coins", "a", 0.4), sfx("n_coins", "b", 0.4), sfx("n_coins", "c", 0.4)]}, bg="desk")

put("c_pay", "근접(명세서)", "now", [
    piece("np_slip", 0, x=510, y=430, w=800, title="2026년 월급 300만 원", rows=[["국민연금", "142,500원"], ["보험료율", "9.5%"]], hot={"row": 0, "t": "a"}, z=1),
    piece("np_slip", "b", x=1410, y=430, w=800, title="2033년 월급 300만 원", rows=[["국민연금", "195,000원"], ["보험료율", "13%"]], hot={"row": 0, "t": "c"}, z=2),
    num(0.2, "내는 돈이 오른다", 1430, 430, size=96, plate=DARKP, out="b"),
    num("c", "매달 +52,500원", 960, 745, size=80, plate=REDP, z=3),
], {"cue": {"a": "14만", "b": "13%가", "c": "19만"}, "amb": ("n_bank", 0.10), "sfx": [sfx("n_print", 0.1, 0.4), sfx("n_print", "b", 0.4)]}, bg="desk")

put("c_self", "중간(두 사람)", "now", [
    ch("np_90", 380, 560, 0.66, mood="calm", look=0.4, seed=5),
    ch("np_young", 1560, 560, 0.66, t="b", mood="worry", look=-0.4, seed=3),
    piece("np_stack", 0, x=970, y=700, items=[{"s": "직장인", "v": 1, "lab": "절반", "t": 0.2, "d": 0.6}, {"s": "자영업·프리랜서", "v": 2, "lab": "두 배", "t": "b", "d": 1.0, "c": "#e6b93c"}], h=380, bw=230, gap=220, rows=14),
], {"cue": {"b": "자영업자와"}, "amb": ("n_bank", 0.16), "sfx": [sfx("n_coins", "b", 0.45)]}, bg="bank")

put("c_14", "전경(서울 야경과 자)", "old", [
    I("mint_raw", 0, img="np_seoul_b", **FULL, zoom=[1.18, 1.0], kb=11, fx=0.5, fy=0.5, vig=0.3, grainA=0.04, grade="contrast(1.02)", **N),
    piece("np_years", 0, x=960, y=600, z=3, a=0, b=40, step=10, w=1500, cur=[[0, 0], ["y", 38.9, 3.0]], marks=[{"yr": 40, "s": "40년 채운 사람 0명", "t": "z", "c": RED, "lv": 1.2, "dx": -200, "size": 66}, {"yr": 14, "s": "받는 사람 평균 14년 남짓", "t": "a", "c": TEAL, "lv": 0.3, "size": 62}]),
    txt(0.2, "연금 보험료를 낸 햇수", 960, 110, size=60, plate=DARKP, z=3),
], {"cue": {"z": "한", "y": "1988년에", "a": "14년"}, "amb": ("n_vault", 0.14), "sfx": [sfx("n_ding", "z", 0.4)]})

put("c_years", "근접(동전 기둥)", "now", [
    piece("np_bars", 0, x=620, y=700, items=[{"s": "20년", "v": 66, "lab": "66만 원", "t": "a", "c": "#e0a526"}, {"s": "30년", "v": 98, "lab": "98만 원", "t": "b", "c": TEAL}], h=430, bw=270, gap=170, vmax=98, size=84),
    txt(0.2, "1990년생, 한 달에", 620, 80, size=56, plate=WHITE),
    piece("np_ticket", 0, x=1500, y=410, yr=1990, sub="월급 309만 원", t0=0, out="k"),
    piece("np_ticket", "k", x=1500, y=410, yr=2013, sub="처음부터 13%", t0="k"),
], {"cue": {"a": "66만", "b": "98만", "k": "2013년생은"}, "amb": ("n_bank", 0.10), "sfx": [sfx("n_coins", "a", 0.4), sfx("n_coins", "b", 0.4), sfx("n_ding", "k", 0.35)]}, bg="desk")

# ================================================================ 댓글 반론
put("r_price", "중간(전화기 댓글)", "night", [
    piece("np_phone", 0, x=560, y=430, w=880, h=640, title="꼭 나오는 댓글 셋", rows=[{"s": "물가 오르면 휴지 조각?", "t": "a"}, {"s": "일찍 죽으면 손해?", "t": 99}, {"s": "S&P500이 낫다?", "t": 99}]),
    txt("b", "이미 지금 월급 수준", 1440, 260, size=66, plate=GOLDP),
    txt("c", "받는 동안 물가만큼 ↑", 1440, 420, size=66, plate=WHITE),
    piece("np_bars", "c", x=1440, y=740, items=[{"s": "", "v": v, "t": "c", "c": TEAL} for v in (10, 10.6, 11.2, 11.9, 12.6)], h=180, bw=90, gap=44),
], {"cue": {"a": '"그때', "b": "지금", "c": "물가가"}, "sfx": [sfx("n_ding", "a", 0.4)]}, bg="room", group="reply")

put("r_die", "전경(나이 자)", "night", [
    piece("np_years", 0, x=960, y=590, a=65, b=85, step=5, w=1500, cur=[[0, 65], ["a", 71, 1.8], ["b", 77, 1.8]], marks=[{"yr": 71, "s": "내 돈 회수 6년쯤", "t": "a", "c": TEAL, "lv": 0, "size": 62}, {"yr": 77, "s": "회사 돈까지 12년쯤", "t": "b", "c": CORAL, "lv": 1.2, "size": 62}]),
    txt(0.2, "일찍 죽으면 손해 아니냐", 960, 90, size=66, plate=GOLDP),
    txt("n", "1990년생, 20년 냈을 때 나이", 960, 215, size=52, plate=WHITE),
], {"cue": {"n": "20년을", "a": "6년쯤", "b": "12년쯤입니다."}, "sfx": [sfx("n_coins", "a", 0.4), sfx("n_coins", "b", 0.4)]}, bg="room", group="reply")

put("r_alone", "중간(두 경우)", "warm", [
    piece("np_slip", 0, x=960, y=420, w=1360, rh=150, title="세상을 떠나면", rows=[["배우자가 있으면", "매달 40~60%"], ["혼자 살면", "넉 달 치 한 번"]], hot={"row": 1, "t": "b"}, gap={"t": "z", "s": "없을 수도 있음", "dy": -50}),
], {"cue": {"b": "혼자", "z": "아예"}, "amb": ("clock", 0.12), "sfx": [sfx("n_print", 0.1, 0.35), sfx("m_sub", "b", 0.35)]}, bg="oldhome")

put("r_sp", "근접(두 기둥)", "night", [
    piece("np_bars", 0, x=960, y=690, items=[{"s": "국민연금", "v": 10, "lab": "", "t": "a", "c": TEAL}, {"s": "S&P500", "v": 10.9, "lab": "비슷~조금 앞섬", "t": "b", "c": "#e0a526"}], h=320, bw=330, gap=420, size=84),
    film("np_85_bell", z=2, out="p"),
    txt(0.3, "1985년 뉴욕 증권거래소", 960, 780, size=48, plate=DARKP, z=3, out="p"),
    txt(0.3, "그 돈으로 S&P500 사는 게 낫다?", 960, 90, size=66, plate=GOLDP, z=3),
    txt("p", "지난 100년 평균이 이어지면", 960, 205, size=52, plate=WHITE),
], {"cue": {"p": "지난", "a": "국민연금과", "b": "조금"}, "sfx": [sfx("n_coins", "a", 0.4), sfx("n_coins", "b", 0.4)]}, bg="room", group="sp")

put("r_must", "중간(통장)", "night", [
    piece("np_bars", 0, x=960, y=690, items=[{"s": "국민연금", "v": 10, "lab": "", "c": TEAL}, {"s": "S&P500", "v": 6.4, "lab": "뒤집힘", "c": CORAL, "t": "d", "lc": RED}], h=320, bw=330, gap=420, vmax=10.9, size=92, out="m"),
    txt(0.2, "은퇴 무렵 주가가 크게 떨어지면", 960, 130, size=62, plate=REDP, out="m"),
    piece("np_book", "m", x=960, y=420, w=1240, rh=112, title="국민연금 통장", rows=[{"a": "65세", "b": "입금", "t": "m"}, {"a": "75세", "b": "입금", "t": "m2"}, {"a": "85세", "b": "입금", "t": "n"}, {"a": "95세", "b": "입금", "t": "n2", "c": TEAL}], z=1, out="y"),
    piece("np_ticket", "y", x=960, y=440, w=900, h=520, yr="의무 가입", head="회사에 다니면", sub="안 내겠다고 못 고름", size=140, t0="y"),
], {"cue": {"d": "뒤집힙니다.", "m": "국민연금은", "m2": "몇", "n": "살까지", "n2": "매달", "y": "회사에"}, "sfx": [sfx("m_sub", "d", 0.4), sfx("n_print", "m", 0.35), sfx("n_print", "n", 0.35), sfx("n_ding", "y", 0.4)]}, bg="room", group="sp")

# ================================================================ 4장 — 1982년 미국 (정점)
put("e_ask", "전경(빈 저수조)", "vault", [
    piece("np_tank", 0, x=960, y=470, w=980, h=540, lvl=[[0, 0.5], [0.2, 0.0, 3.0]], flo=[[0, 1], ["z", 0]], labs=["", "", "연금"], z=0),
    num("z", "0원", 960, 440, size=260, color="#ffffff", plate=REDP, z=1, out="u"),
    film("np_82_yard", t="u", z=2),
    txt("u", "1982년 4월 백악관", 960, 100, size=48, plate=DARKP, z=3),
    num("u", "먼저 겪을 뻔한 나라", 960, 440, size=120, plate=DARKP, z=3),
], {"cue": {"z": "0원이", "u": "우리보다"}, "amb": ("n_vault", 0.12), "sfx": [sfx("n_coins", 0.2, 0.35), sfx("m_sub", "z", 0.45)]}, bg="dark")

put("e_open", "중간(우편함)", "us82", [
    piece("np_mailbox", 0, x=620, y=780, ms=1.25, t0=0.9, out="b"),
    ch("np_usold", 1390, 560, 0.72, mood="happy", look=-0.5, seed=9, move=[[0, 420], [2.2, 0]], out="b"),
    txt(0.4, "1982년 11월 3일", 960, 90, size=72, plate=GOLDP, out="b"),
    film("np_40_man", t="b", z=2),
    txt("b", "1940년 무렵 미국 정부 영화", 400, 100, size=48, plate=DARKP, z=3),
], {"cue": {"b": "노인들은"}, "amb": ("wind", 0.18), "sfx": [sfx("rustle", 1.2, 0.5)]}, bg="street82")

put("e_nov", "초근접(빈 항아리)", "us82", [
    film("np_40_desk", z=2, out="a"),
    txt(0.2, "1940년 무렵 미국 정부 영화", 960, 100, size=48, plate=DARKP, z=3, out="a"),
    txt(0.2, "이틀 뒤", 960, 250, size=80, plate=DARKP, z=3, out="a"),
    piece("np_jars", "a", x=960, y=700, W=520, w=560, h=500, jars=[{"s": "노령연금 기금", "lvl": [["a", 0.03]]}], z=0),
    num("a", "모자란다", 960, 400, size=240, color="#ffffff", plate=REDP, z=3, out="c"),
    piece("np_check", "c", x=960, y=430, n=16, z=1),
    txt("c", "수표는 이미 다 뿌려졌다", 960, 120, size=72, plate=REDP, z=3),
], {"cue": {"a": "잔액이", "c": "수표는"}, "amb": ("n_vault", 0.05), "sfx": [sfx("n_door", "a", 2.6), sfx("rustle", "c", 0.4)]}, bg="office82", drift=0.10)

_J1 = [{"s": "노령연금", "lvl": [[0, 0.03], ["f", 0.03], ["m", 0.30, 2.4]]}, {"s": "장애연금", "lvl": [[0, 0.62], ["m", 0.34, 2.4]]}]
put("e_loan", "중간(재무부 방)", "us82", [
    ch("np_sec", 330, 560, 0.72, moods=[[0, "worry"]], look=0.5, seed=11, arm=[["m", "k"]]),
    piece("np_jars", 0, x=1210, y=700, gx=560, w=360, h=420, jars=_J1, flow=[{"a": 1, "b": 0, "t": "m", "d": 3.4}]),
    num("m", "5억 8,100만 달러", 1210, 90, size=96, plate=GOLDP, out="s"),
    film("np_40_sign", t="s", z=2),
    txt("s", "1940년 무렵 미국 정부 영화", 960, 100, size=48, plate=DARKP, z=3),
    txt("s", "간신히 부도를 면함", 960, 600, size=80, plate=GOLDP, z=3),
], {"cue": {"f": "급히", "m": "5억", "s": "노인들이"}, "amb": ("rain", 0.16), "sfx": [sfx("n_coins", "m", 0.6)]}, bg="office82")

put("e_june", "전경(항아리 셋)", "us82", [
    piece("np_jars", 0, x=960, y=700, gx=560, w=350, h=400, jars=[{"s": "노령연금", "lvl": [[0, 0.30], [0.4, 0.03, 1.2], ["h", 0.36, 2.2]]}, {"s": "장애연금", "lvl": [[0, 0.34], ["h", 0.14, 2.2]]}, {"s": "노인 병원비", "lvl": [[0, 0.72], ["h", 0.42, 2.2]]}], flow=[{"a": 2, "b": 0, "t": "h", "d": 3.2}], out="n"),
    film("np_40_press", t="n", z=2),
    txt("n", "1940년 무렵 미국 정부 영화", 960, 100, size=48, plate=DARKP, z=3),
    num("n", "175억 달러", 960, 330, size=200, plate=DARKP, z=3),
    txt("j", "이듬해 6월까지만 버틸 돈", 960, 560, size=72, plate=REDP, z=3),
], {"cue": {"h": "병원비를", "n": "두", "j": "이듬해"}, "amb": ("rain", 0.14), "sfx": [sfx("n_coins", "h", 0.5), sfx("n_print", "n", 0.5)]}, bg="office82")

put("e_sign", "초근접(실제 연설)", "us82", [
    film("np_rg_talk", zoom=[1.0, 1.04], kb=9, out="d"),
    piece("np_sub", 0.9, x=960, y=700, w=1480, z=4, out="d", ko=["불과 몇 달 전만 해도, 연금이 곧 바닥날 거라는", "걱정에는 그럴 만한 이유가 있었습니다"]),
    txt(0.2, "레이건의 실제 목소리", 380, 90, size=54, plate=DARKP, z=4, out="d"),
    film("np_rg_pen", t="d", z=1, zoom=[1.0, 1.05]),
    num("d", "1983년 4월 20일", 390, 120, size=72, plate=DARKP, z=3, out="q"),
    film("np_rg_wide", t="q", z=2),
    num("r", "“곧 바닥날 거라는 걱정”", 960, 660, size=96, plate=REDP, z=3),
    txt("q", "1983년 백악관", 960, 90, size=52, plate=DARKP, z=3),
], {"cue": {"d": "1983년", "q": '"불과', "r": "바닥날"}})

put("e_cost", "중간(새 규칙)", "us82", [
    film("np_rg_clap", z=5, out="l"),
    ch("np_usold", 360, 560, 0.72, moods=[[0, "calm"], ["a", "worry"]], look=0.5, seed=9),
    piece("np_slip", "l", x=1230, y=420, w=1080, rh=128, title="1983년 미국 새 연금법", rows=[["보험료", "앞당겨 올림"], ["다 받는 나이", "65 → 67세"], ["연금에", "세금"]], hot={"row": 1, "t": "a"}, out="s"),
    film("np_rg_crowd", t="s", z=2),
    txt("s", "1983년 백악관", 960, 100, size=48, plate=DARKP, z=3),
    txt("s", "지급은 멈추지 않음", 960, 450, size=72, plate=DARKP, z=3),
    num("z", "조건이 나빠짐", 960, 640, size=120, plate=REDP, z=3),
], {"cue": {"l": "법으로", "s": "지급은", "a": "67세로", "z": "조건이"}, "amb": ("wind", 0.14), "sfx": [sfx("n_print", "l", 0.4), sfx("m_stamp", "z", 0.5)]}, bg="street82")

# ================================================================ 5장 — 한국은
put("g_law", "근접(법 조문)", "now", [
    film("np_n_korea", z=1, zoom=[1.0, 1.12], out="l"),
    I("mint_raw", 0, img="np_seoul_a", **FULL, zoom=[1.0, 1.5], kb=12.5, vig=0.35, grainA=0.04, grade="contrast(1.1)", **N),
    num(0.2, "한국은?", 960, 420, size=200, plate=DARKP, z=3, out="l"),
    piece("np_slip", "l", x=960, y=400, w=1240, rh=170, z=3, title="국민연금법, 2026년부터", rows=[["나라가 연금 지급을 보장해야 한다", ""], ["모자란 돈은 어디서?", " "]], ts=66, hot={"row": 0, "t": "a"}, gap={"t": "b", "s": "안 적혀 있음", "dy": 112, "dx": 330, "w": 440}),
], {"cue": {"l": "국민연금법에,", "a": "보장해야", "b": "안"}, "amb": ("n_bank", 0.16), "sfx": [sfx("n_print", "l", 0.4), sfx("m_stamp", "b", 0.5)]}, bg="bank")

put("g_39", "전경(보험료 기둥)", "now", [
    piece("np_bars", 0, x=960, y=700, items=[{"s": "2026년", "v": 9.5, "lab": "9.5%", "t": 0.2, "c": TEAL}, {"s": "2033년", "v": 13, "lab": "13%", "t": 0.7, "c": "#e0a526"}, {"s": "2079년", "v": 39.2, "lab": "39.2%", "t": "a", "c": CORAL, "lc": RED, "size": 120}], h=440, bw=270, gap=240, vmax=39.2, size=88),
    txt(0.3, "기금 없이 그해 보험료로만 준다면", 860, 85, size=60, plate=WHITE, out="p"),
    txt("p", "계산일 뿐, 계획은 아님", 760, 85, size=66, plate=GOLDP),
], {"cue": {"a": "39.2%를", "p": "정부가"}, "amb": ("n_bank", 0.12), "sfx": [sfx("n_coins", "a", 0.55)]}, bg="bank")

put("g_rule", "중간(바뀔 수 있는 셋)", "night", [
    ch("np_young", 430, 560, 0.76, moods=[[0, "calm"], ["r", "worry"]], look=0.5, seed=3, arm=[["r", "h"]]),
    txt(0.4, "한 푼도 못 받는다?  가능성 낮음", 1280, 130, size=60, plate=GOLDP),
    txt("a", "보험료 13%보다 더", 1280, 330, size=72, plate=REDP),
    txt("b", "받는 나이 65세보다 뒤로", 1280, 490, size=72, plate=REDP),
    txt("c", "금액 깎임", 1280, 650, size=72, plate=REDP),
], {"cue": {"r": "규칙이", "a": "13%보다", "b": "나이가", "c": "금액이"}, "sfx": [sfx("n_coin", "a", 0.4), sfx("n_coin", "b", 0.4), sfx("n_coin", "c", 0.4)]}, bg="room")

# ================================================================ 6장 — 확인할 세 가지
_ROWS = lambda a, b, c: [{"s": "몇 달을 냈나", "sub": "120개월부터 매달 연금", "t": a}, {"s": "나중에 채울 수 있나", "sub": "최대 119개월", "t": b}, {"s": "언제부터 받나", "sub": "1969년생부터 65세", "t": c}]
put("h_one", "근접(전화기)", "now", [
    piece("np_phone", 0, x=560, y=430, w=880, h=660, title="국민연금공단 앱", rows=_ROWS("a", 99, 99)),
    num("m", "120개월", 1440, 200, size=130, plate=GOLDP),
    txt("c", "2026년~ 첫째 아이 +12개월", 1440, 430, size=54, plate=WHITE),
    txt("d", "2027년~ 제대 병사 복무 전체", 1440, 580, size=54, plate=WHITE),
], {"cue": {"a": "내가", "m": "120개월을", "c": "낳은", "d": "2027년부터"}, "amb": ("n_bank", 0.10), "sfx": [sfx("n_ding", "a", 0.4), sfx("n_coin", "m", 0.4)]}, bg="desk", group="phone")

put("h_two", "중간(빈 달 채우기)", "now", [
    piece("np_phone", 0, x=560, y=430, w=880, h=660, title="국민연금공단 앱", rows=_ROWS(-9, "a", 99)),
    num(0.2, "빈 달 채우기", 1440, 330, size=110, plate=DARKP, out="b"),
    num("b", "119개월", 1440, 330, size=150, plate=GOLDP),
    txt("b", "쉬었던 기간을 나중에 채움", 1440, 530, size=56, plate=WHITE),
], {"cue": {"a": "채워", "b": "119개월까지"}, "amb": ("n_bank", 0.10), "sfx": [sfx("n_ding", "a", 0.4), sfx("n_coins", "b", 0.4)]}, bg="desk", group="phone")

put("h_three", "전경(받는 나이)", "now", [
    piece("np_phone", 0, x=560, y=430, w=880, h=660, title="국민연금공단 앱", rows=_ROWS(-9, -9, "a")),
    piece("np_bars", 0.2, x=1400, y=700, items=[{"s": "60세", "v": 70, "lab": "-30%", "t": "b", "c": CORAL, "lc": RED}, {"s": "65세", "v": 100, "lab": "100%", "t": "s", "c": TEAL}, {"s": "70세", "v": 136, "lab": "+36%", "t": "c", "c": "#e0a526"}], h=430, bw=150, gap=95, vmax=136, lsz=54, ls=42),
], {"cue": {"a": "언제부터", "s": "65세가", "b": "30%가", "c": "36%가"}, "amb": ("n_bank", 0.10), "sfx": [sfx("n_ding", "a", 0.4), sfx("n_coin", "b", 0.4), sfx("n_coins", "c", 0.4)]}, bg="desk", group="phone")

# ================================================================ 끝
put("z_mom", "근접(어머니와 통장)", "warm", [
    ch("np_gran", 480, 580, 0.84, mood="calm", look=0.4, seed=7),
    piece("np_book", 0, x=1330, y=420, w=940, title="유족연금", rows=[{"a": "낸 기간", "b": "7년", "t": "a"}, {"a": "매달", "b": "40만 원 남짓", "t": "b", "c": RED}]),
], {"cue": {"a": "7년", "b": "40만"}, "amb": ("clock", 0.16), "sfx": [sfx("n_print", "a", 0.4), sfx("n_print", "b", 0.4)]}, bg="oldhome")

put("z_q", "롱테이크(두 사람)", "now", [
    ch("np_young", 390, 560, 0.76, mood="calm", look=0.5, seed=3, talk=[["a", "b"]], arm=[["a", "b"]]),
    ch("np_90", 1530, 560, 0.76, mood="calm", look=-0.5, seed=5, talk=[["b", "c"]], arm=[["b", "c"]]),
    txt("a", "A  직접 투자하고 싶다", 500, 110, size=62, plate=GOLDP),
    txt("b", "B  평생 나오는 연금이 낫다", 1330, 110, size=62, plate=WHITE),
    num("c", "몇 년생이세요?", 960, 440, size=100, plate=REDP, z=3),
], {"cue": {"a": '"국민연금', "b": '"그래도', "c": "몇"}, "amb": ("n_bank", 0.18), "sfx": [sfx("n_ding", "a", 0.4), sfx("n_ding", "b", 0.4)]}, bg="bank")

# ================================================================ 끝 처리 (8편과 같은 틀)
_PHOTO = ("mint_raw", "gr_depth")
for _k, _v in VIS.items():
    if not any(it.get("type") in _PHOTO for it in _v["vis"]["items"]):
        _v["vis"]["sway"] = 1.0
for k, v in VIS.items():
    its = v["vis"]["items"]
    kind, beam = AIR[ERA[k]]
    its.append(I("gr_air", 0, **CEN, kind=kind, n=60, beam=beam, seed=sum(map(ord, k)) % 97, z=5, depth=0.5, **N))
    if GRADE[ERA[k]]:
        its.append(I("np_grade", 0, **CEN, era=GRADE[ERA[k]], z=9, depth=0, **N))
_REDRAW = {"np_bg", "np_years", "np_bars", "np_phone", "np_slip", "np_book", "gr_char", "gr_air", "np_grade", "mint_raw"}
for k, v in VIS.items():
    if v["vis"].get("group"):
        for it in v["vis"]["items"]:
            it["slot"] = "g_" + v["vis"]["group"]
            if it.get("type") in _REDRAW:
                it["slotCut"] = True

_KEYS = [kw["k"] for _, _, kw in S]
assert set(_KEYS) == set(VIS), set(_KEYS) ^ set(VIS)
for a, b in zip(_KEYS, _KEYS[1:]):
    assert SHOT[a].split("(")[0] != SHOT[b].split("(")[0], ("같은 샷 종류가 잇달아 나옴", a, b, SHOT[a], SHOT[b])

# 음악 구간 (npmusic: open, fund, old, mine, reply, us82, korea, check, end, stop)
MUSN = {"o_203": "open", "f_half": "fund", "a_mom": "old", "c_how": "mine", "r_price": "reply", "e_ask": "stop", "e_open": "us82", "e_nov": "stop", "e_loan": "us82", "e_sign": "stop", "e_cost": "us82",
        "g_law": "korea", "h_one": "check", "z_mom": "end"}
AMB: dict = {k: v["kw"].pop("amb") for k, v in VIS.items() if "amb" in v["kw"]}
HOOKS: set = {"e_cost", "g_39", "h_two", "h_three"}
