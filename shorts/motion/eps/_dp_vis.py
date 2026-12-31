"""대공황 편 화면 (비트 이름 = _dp_script.S 의 k). 좌표 = 패널(가운데 960, 440 · 1920×880, 아래 자막 띠). 1판 2026-12-23.

이 편의 판 (web/scenes/paper_dp.js): 1920년대 = 청사진(파란 모눈·흰 선·나무 뼈대) · 지금 한국 = 회색 하늘 공사장 + 안전 주황 · 대출 = 낮 식탁 · 끝 = 해 질 녘 골목.
꿰는 소품 = 줄자 시간표 (1929 → 1921 로 되감김, 폭락 순간 '착' 감겨 사라짐, 뒤에서 2005·1995 로 다시 꺼냄).
정점 = w_next → w_fish → 정적 2.6초 → w_fall 줄자가 감김 → w_quarter 1935년 실제 해설 → w_page·w_letter 진짜 지면.
한 화면 요소 3개 이하. 지어낸 말 없음: 피셔 말풍선 = 1929-09-05 보도된 말, 편지 = 상원 의사록 원문.
"""
from __future__ import annotations

from ._kit import I
from ._items import V
from ._dp_script import S

VIS: dict = {}
SHOT: dict = {}
ERA: dict = {}
N = {"in": "none"}
CEN = dict(x=960, y=440)
FULL = dict(x=960, y=440, w=2040, h=1180)
YEL, ORG, RED, LIGHT, INK, BLUE = "#ffd23f", "#ff8a2a", "#ff6a58", "#eef6ff", "#10202e", "#9fd0ff"
CAP = {kw["k"]: cap for cap, _, kw in S}
NAVY, WHITE = "rgba(8,28,54,0.86)", "rgba(255,255,255,0.88)"
FILMG = "grayscale(1) contrast(1.1) brightness(0.95)"
GRADE = {"blue": "blue", "now": "now", "old": None, "night": "night", "day": "day"}
AIR = {"blue": ("dust", 0.35), "now": ("dust", 0.25), "old": ("dust", 0.5), "night": ("dust", 0.4), "day": ("dust", 0.5)}


def put(k, shot, era, items, kw=None, bg=None, **vk):
    assert k in CAP, k
    its = ([I("dp_bg", 0, kind=bg, **CEN, z=-3, **N)] if bg else []) + items
    vk.setdefault("dark", True)
    vk.setdefault("drift", 0.05)
    VIS[k] = {"vis": V(its, **vk), "kw": kw or {}}
    SHOT[k], ERA[k] = shot, era


def txt(t, s, x, y, size=52, **kw):
    kw.setdefault("raw", True)
    return I("text", t, s=s, x=x, y=y, size=size, font=kw.pop("font", "sans"), color=kw.pop("color", LIGHT), depth=0, **kw)


def num(t, s, x, y, size=170, **kw):
    kw.setdefault("raw", True)
    return I("text", t, s=s, x=x, y=y, size=size, font="serif", color=kw.pop("color", YEL), enter=kw.pop("enter", "pop"), depth=0, **kw)


def film(clip, **kw):
    kw.setdefault("zoom", [1.02, 1.09])
    kw.setdefault("vig", 0.42)
    kw.setdefault("grainA", 0.07)
    kw.setdefault("grade", FILMG)
    return I("mint_raw", kw.pop("t", 0), clip=clip, **{**FULL, **kw}, **{"in": kw.pop("enter", "none")})


def photo(name, **kw):
    kw.setdefault("zoom", [1.02, 1.12])
    kw.setdefault("vig", 0.4)
    kw.setdefault("grainA", 0.06)
    kw.setdefault("grade", "grayscale(1) contrast(1.08)")
    return I("mint_raw", kw.pop("t", 0), img=name, **{**FULL, **kw}, **N)


def graph(clip, **kw):
    """1935년 영화 속 막대그래프: 4:3 전체가 보이게 왼쪽에, 확대 없이."""
    return film(clip, **{**dict(x=690, y=440, w=1160, h=870, zoom=[1.0, 1.0], vig=0.15, grade="grayscale(1) contrast(1.2) brightness(1.1)"), **kw})


def dual(t, en, hl, y=300, w=1500, head="", **kw):
    return I("gr_dual", t, x=960, y=y, w=w, lines=[{"en": en, "ko": "", "t": t, "hl": hl}], size=kw.pop("size", 58), paper=True, head=head, **{**N, **kw})


def ruler(yr, y=440, **kw):
    return I("dp_ruler", 0, x=960, y=y, yr=yr if isinstance(yr, list) else [[0, yr]], depth=0, **{**N, **kw})


def mk(yr, s, t=0, c=YEL, **kw):
    return {"yr": yr, "s": s, "t": t, "c": c, **kw}


def ch(who, x, y=640, s=0.6, t=0.1, **kw):
    kw.setdefault("legs", 1)
    return I("gr_char", t, who=who, x=x, y=y, s=s, **{**N, **kw})


def piece(kind, t=0, x=960, y=440, **kw):
    return I(kind, t, x=x, y=y, **{**N, **kw})


def sfx(kind, c, gain=0.3):
    return {"type": kind, "cue": c, "gain": gain} if isinstance(c, str) else {"type": kind, "t": c, "gain": gain}


# ================================================================ 오픈
put("o_job", "중간(달력)", "now", [
    piece("dp_cal", 0, x=760, y=400, n=31, y0=2024, m0=5, t0=0.1, step=0.07),
    ch("dp_worker", 1500, 560, 0.62, mood="worry", look=-0.6, seed=4),
    film("dp_carpenter_1935", t="us", z=2),
    num("two", "2년 먼저", 960, 420, size=190, z=3),
], {"cue": {"us": "1929년", "two": "2년"}, "amb": ("dp_site", 0.16), "sfx": [sfx("d_hammer", 0.2, 0.3), sfx("m_sub", "two", 0.4)]}, bg="site")

put("o_film", "전경(1935 영화)", "old", [
    film("dp_brick_1935"),
    txt(0.3, "1935년 뉴스영화 〈더 나은 주택 소식〉", 960, 120, size=52, plate=NAVY),
], {"amb": ("dp_site", 0.12)})

put("o_mean", "삽입(그래프)", "now", [
    piece("dp_apt", "kr", x=560, y=735, vals=[[0, 0.35], ["kr", 1.0, 2.6], ["d", 0.53]], h=590, w=340, lab="2018년 → 지금"),
    piece("dp_apt", "imf", x=1360, y=735, vals=[[0, 1.0], ["imf", 1.0, 0.1], ["f", 0.60]], h=590, w=340, lab="외환위기 전후"),
    num("d", "-47%", 560, 330, size=150, color="#fff", plate="rgba(190,60,20,0.92)"),
    num("f", "-40%", 1360, 330, size=130, color="#fff", plate="rgba(50,66,78,0.9)"),
    I("dp_bg", 0, kind="dark", **CEN, z=1, out="kr", **N),
    graph("dp_graph_a", z=2, out="kr", zoom=[1.0, 0.88], kb=13),
    piece("dp_sub", 0.45, x=1590, y=430, z=3, out="kr", depth=0, ko=["대공황이 널리", "번지기도 전인", "1929년, 집 짓는", "돈이 20억 달러", "아래로 줄었다"], w=520),
], {"cue": {"kr": "한국도", "d": "47%", "imf": "외환위기", "f": "40%보다"}, "sfx": [sfx("v_tape", 0.1, 0.35), sfx("m_sub", "d", 0.4)]}, bg="site")

put("o_q", "근접(인물)", "now", [
    ch("dp_worker", 520, 520, 0.8, moods=[[0, "worry"]], look=0.5, seed=4, arm=[["w", "k"]]),
    txt(0.2, "한국에도 큰 위기가 올까?", 1270, 250, size=68, color=INK, plate=WHITE, out="l"),
    txt("w", "왜 집부터 꺾였나", 1270, 430, size=56, color=INK, plate="rgba(255,210,63,0.95)", out="l"),
    piece("dp_page", "l", img="dp_crec_letter", view=[[0, [0.49, 0.40, 1.04]], ["l", [0.49, 0.46, 1.10]]], dur=6, z=2,
          hl=[{"t": "h", "x0": 0.103, "x1": 0.62, "y": 0.548, "h": 0.036}]),
], {"cue": {"w": "왜", "k": "한국은", "l": "5년", "h": "편지도"}, "amb": ("dp_site", 0.12), "sfx": [sfx("rustle", "l", 0.4)]}, bg="site")

# ================================================================ 1장 — 줄자를 거꾸로
put("b_crash", "전경(줄자)", "blue", [
    ruler([[0, 1929.2], [0.1, 1930.1, 4], ["b", 1928.9]], marks=[mk(1929.81, "주식시장 폭락", 0.2, RED, lv=2, size=64, dark=True)], span=3),
    num(0.1, "1929년 10월", 960, 740, size=110, color=LIGHT, z=3),
], {"cue": {"z": "여기서부터", "b": "거슬러"}, "sfx": [sfx("d_zip", "b", 0.4)]}, bg="blue", group="rule")

put("b_auto", "중간(공장 앞)", "old", [
    film("dp_ford_cars"),
    num("n", "62만 대", 960, 400, size=190, z=3),
    txt("n", "1929년 4월, 한 달 생산", 960, 600, size=52, plate=NAVY, z=3),
], {"cue": {"n": "62만"}, "amb": ("traffic", 0.16)})

put("b_jobs", "근접(기둥 둘)", "blue", [
    ruler([[0, 1929.3], [0.2, 1927.6], ["d", 1927.3, 6]], y=140, span=5, marks=[mk(1927.5, "건설 일자리 꼭대기", "d", YEL, up=False, lv=1, align="mid")]),
    piece("dp_bars", "d", x=960, y=745, items=[{"s": "1927년", "v": 1761, "lab": "176만", "c": YEL, "c2": "#f0b92e"}, {"s": "1929년", "v": 1497, "lab": "150만", "c": ORG, "c2": "#e6741c", "t": "e"}], h=300, bw=300, gap=520, stack=20),
    film("dp_carpenter_b", z=2, out="d", zoom=[1.0, 1.25], kb=6),
    txt(0.4, "건설 일자리가 가장 많던 해", 960, 420, size=62, color=YEL, plate=NAVY, z=3, out="d"),
    num("m", "-26만 개", 960, 600, size=100, color="#fff", plate="rgba(190,60,20,0.92)"),
], {"cue": {"d": "그", "e": "늘었는데,", "m": "26만"}, "sfx": [sfx("d_zip", 0.1, 0.35), sfx("place", "d", 0.4)]}, bg="blue", group="rule")

put("b_1925", "전경(집 줄)", "blue", [
    ruler([[0, 1927.6], [0.2, 1925.6]], y=140, span=5, marks=[mk(1925.5, "새로 짓는 집 꼭대기", 1.2, YEL, up=False, lv=1)]),
    piece("dp_row", 0, x=960, y=680, n=10, vals=[[0, 0], ["n", 10, 1.4], ["e", 8]], hs=128, gx=172),
    num("n", "93만 7천 채", 960, 500, size=96, out="e"),
    num("e", "3년 뒤 75만 채", 960, 500, size=96, color=ORG),
], {"cue": {"n": "93만", "e": "75만"}, "sfx": [sfx("d_zip", 0.1, 0.35), sfx("d_hammer", "n", 0.35)]}, bg="blue", group="rule")

put("b_coral", "롱테이크(분양 그림)", "old", [
    photo("dp_coral_sketch", fy=0.12, zoom=[1.22, 1.36], kb=11, grade="sepia(0.4) contrast(1.05)", vig=0.3),
    film("dp_lots_1919", z=1, out="c"),
    txt(0.2, "1919년 영화 속 장면", 960, 110, size=46, plate=NAVY, z=3, out="c"),
    num("n", "555만 달러", 960, 380, size=180, z=3, plate=NAVY),
    txt("h", "24시간", 960, 590, size=76, color=YEL, plate=NAVY, z=3),
], {"cue": {"c": "코럴게이블스에서는", "h": "24시간", "n": "555만"}, "amb": ("crowd", 0.10)})

put("b_miami", "중간(허리케인)", "old", [
    photo("dp_miami_1926", w=2040, h=1180, zoom=[1.05, 1.14], fx=0.5, fy=0.6),
    txt(0.2, "마이애미, 1926년 9월", 960, 110, size=52, plate=NAVY, z=3, out="n"),
    txt("n", "1927년, 인구에 비해 새로 지은 집", 960, 110, size=52, plate=NAVY, z=3),
    num("n", "평균의 절반", 960, 310, size=120, z=3, plate=NAVY),
], {"cue": {"n": "절반이었습니다."}, "amb": ("storm", 0.14)})

put("b_farm", "근접(농가)", "blue", [
    piece("dp_sacks", "d", x=960, y=560, vals=[[0, 0], ["d", 2]], max=2, ps=250),
    txt("w", "같은 빚을 갚으려면", 960, 150, size=60, plate=NAVY, z=3),
    num("d", "밀 두 배", 960, 280, size=110, color=YEL, plate=NAVY, z=3),
    film("dp_farm_1923", z=2, out="d"),
    num("p", "2달러 → 1달러", 960, 420, size=130, z=3, out="w", plate=NAVY),
], {"cue": {"p": "밀값이", "w": "빚내서", "d": "갚으려면,"}, "amb": ("wind", 0.12), "sfx": [sfx("d_thud", "d", 0.45)]}, bg="blue")

put("b_ans", "전경(줄자 전체)", "blue", [
    ruler([[0, 1920.6], [0.2, 1923.0, 8], ["h", 1925.7, 7]], span=9.6, w=1700, y=430, dur=2.4, marks=[
        mk(1921.0, "농촌", 0.4, RED, lv=1, dark=True, size=60),
        mk(1921.0, "조선소", "c", RED, up=False, lv=1, dark=True, size=60),
        mk(1925.5, "집", "f", YEL, lv=3, size=76),
        mk(1927.5, "건설 일자리", "f", LIGHT, lv=1, align="mid"),
        mk(1929.3, "자동차", "f", LIGHT, lv=2, align="left"),
        mk(1929.81, "주식 폭락", "s", RED, up=False, lv=1, dark=True, align="left")],
        link={"a": 1925.5, "b": 1929.7, "t": "y", "s": "4년", "dy": 60, "size": 90}),
    txt(0.2, "호황 전에 이미 무너진 곳", 960, 690, size=64, color=LIGHT, out="c"),
], {"cue": {"h": "찾아온", "c": "조선소도", "f": "가장", "s": "주식", "y": "4년"}, "sfx": [sfx("d_zip", "h", 0.35), sfx("d_hammer", "f", 0.35), sfx("m_sub", "y", 0.4)]}, bg="blue")

# ================================================================ 2장 — 왜 집부터
put("w_over", "롱테이크(주택가 하늘)", "old", [
    film("dp_oak_air", zoom=[1.0, 1.1]),
    txt("a", "1  일부 지역에 너무 많이 지었다", 960, 230, size=60, plate=NAVY, z=3),
    txt("r", "2  1925년부터 집세가 내렸다", 960, 370, size=60, plate=NAVY, z=3),
    txt("m", "3  돈이 주식시장으로 몰렸다", 960, 510, size=60, plate=NAVY, z=3),
], {"cue": {"a": "집을", "r": "집세가", "m": "주식시장으로"}, "amb": ("propeller", 0.10)})

put("w_wood", "근접(제재소)", "old", [
    film("dp_saw_log", out="t"),
    film("dp_saw_mill", t="t"),
    num("t", "목재의 3분의 1", 960, 420, size=130, z=3, plate=NAVY),
], {"cue": {"t": "3분의"}, "amb": ("mill", 0.18)})

put("w_bab", "중간(초상)", "night", [
    photo("dp_babson_1918", x=520, y=440, w=760, h=940, fy=0.25, zoom=[1.0, 1.08], vig=0.3),
    txt(0.3, "로저 뱁슨 · 1929년 9월 4일", 1390, 150, size=50, plate=NAVY),
    txt("g", "올해가 가장 좋은 해", 1390, 330, size=66, color=YEL, plate=NAVY),
    txt("w", "약한 곳: 건축 · 농산물 값", 1390, 510, size=60, color="#fff", plate="rgba(190,60,20,0.92)"),
], {"cue": {"g": "올해가", "w": "건축과"}, "amb": ("hall", 0.14)}, bg="hall")

put("w_four", "삽입(원문 카드)", "night", [
    photo("dp_babson_1918", w=2040, h=1180, fy=0.2, zoom=[1.05, 1.0], kb=8, vig=0.5),
    dual(0.2, "(1) The amount of money being borrowed for building", [4, 51], y=620, head="뱁슨이 지켜보라고 한 네 가지 중 첫째", size=60, z=3),
], {"amb": ("hall", 0.12), "sfx": [sfx("rustle", 0.1, 0.3)]})

put("w_stop", "전경(멈춘 공장)", "old", [
    txt(0.3, "물건 파는 사람 · 투기하는 사람", 960, 270, size=72, plate=NAVY, out="q"),
    txt("c", "회계 보는 사람 말을 듣지 않으면", 960, 440, size=72, color=YEL, plate=NAVY, out="q"),
    film("dp_gate_1940", t="q", z=2),
    txt("f", "공장이 문을 닫고", 960, 330, size=80, color=YEL, plate=NAVY, z=3),
    txt("j", "일자리를 잃는다", 960, 500, size=80, color="#fff", plate="rgba(190,60,20,0.92)", z=3),
], {"cue": {"c": "회계", "q": '"사는', "f": "공장이", "j": "일자리를"}, "amb": ("wind", 0.12)}, bg="hall", drift=0.14)

put("w_next", "초근접(눈)", "night", [
    photo("dp_babson_1918", w=2040, h=1180, fy=0.17, zoom=[1.0, 1.14], kb=11, vig=0.55),
    dual("q", "Sooner or later the stock market boom will collapse like the Florida boom.", [16, 73], y=650, w=1480, head="1929년 9월 5일", size=50, z=3),
], {"cue": {"q": '"언젠가는'}, "amb": ("hall", 0.12)})

put("w_fish", "중간(피셔)", "night", [
    ch("dp_fisher", 960, 560, 0.72, seed=6, look=0.2, talk=[["n", "e"]], arm=[["n", "e"]],
       say={"s": "폭락 같은 건 없을 겁니다", "en": "not anything in the nature of a crash", "t": "n", "size": 58, "maxW": 900}),
    txt(0.2, "예일대 어빙 피셔", 1530, 640, size=50, plate=NAVY),
], {"cue": {"n": "폭락은", "e": "했습니다."}, "amb": ("hall", 0.12)}, bg="hall")

put("w_fall", "초근접(줄자가 감김)", "blue", [
    ruler([[0, 1929.0], [0.05, 1929.8]], dur=3.0, span=2.4, marks=[mk(1929.81, "10월", 0.1, RED, lv=1, dark=True, size=70)], snap="c"),
    num("c", "폭락", 960, 440, size=330, color="#ffffff", z=3),
], {"cue": {"c": "주식시장이"}, "sfx": [sfx("d_snap", "c", 2.8)]}, bg="dark", drift=0.02)

put("w_quarter", "삽입(1935 해설)", "old", [
    I("dp_bg", 0, kind="dark", **CEN, z=-2, **N),
    graph("dp_graph_b", out="n"),
    piece("dp_sub", 1.2, x=1590, y=430, out="n", depth=0, ko=["한 번 줄 때마다", "건축과 관련 업종에서", "수천 명이 더", "일자리를 잃었다"], w=560),
    film("dp_news_1933", t="n", z=2),
    num("q", "넷 중 하나", 960, 420, size=190, z=3),
], {"cue": {"n": "1933년에는", "q": "넷"}, "sfx": [sfx("v_tape", 0.9, 0.3)]})

put("w_page", "전경(의사록 지면)", "old", [
    piece("dp_page", 0, img="dp_crec_page", view=[[0, [0.5, 0.45, 1.0]], [0.6, [0.32, 0.66, 1.75]]], dur=5.5),
    txt(0.3, "미국 상원 의사록, 1932년", 960, 110, size=54, plate=NAVY, z=3),
], {"amb": ("clock", 0.10), "sfx": [sfx("rustle", 0.05, 0.45)]})

_L = dict(x0=0.103, x1=0.881, h=0.036)
put("w_letter", "초근접(편지)", "old", [
    piece("dp_page", 0, img="dp_crec_letter", view=[[0, [0.49, 0.42, 1.04]], ["m", [0.49, 0.50, 1.08]]], dur=8, hl=[
        {**_L, "t": "a", "y": 0.269}, {**_L, "t": "b", "y": 0.308}, {**_L, "t": "c", "y": 0.348}, {**_L, "t": "m", "y": 0.387},
        {**_L, "t": "k", "y": 0.507, "x1": 0.60}, {**_L, "t": "z", "y": 0.547, "x1": 0.30, "c": "rgba(255,120,90,0.75)"}, {**_L, "t": "w", "y": 0.547, "x0": 0.325, "x1": 0.66}]),
], {"cue": {"a": "5년을", "b": "옷까지", "c": "대출", "m": "만기가", "k": "1,000달러", "z": "잃게", "w": "어떻게"}, "amb": ("clock", 0.10)})

put("w_bank", "중간(부엌 식탁)", "night", [
    piece("dp_paper", 0, y=390, title="집 대출", rows=[["만기", "1년"], ["평소", "이자 내면 연장"], ["지금", "갚으세요"]], ring=[{"t": "y", "row": 0}, {"t": "p", "row": 2}], w=1000),
], {"cue": {"y": "1년인", "p": "갚으라고"}, "amb": ("clock", 0.10), "sfx": [sfx("rustle", 0.1, 0.35), sfx("m_sub", "p", 0.35)]}, bg="kitchen")

put("w_kr", "삽입(지금 서류)", "day", [
    piece("dp_paper", 0, y=390, title="은행 대출", rows=[["만기", "1년"], ["작년까지", "해마다 연장"]], w=1000, extra=150, stamp={"t": "s", "s": "올해는 갚으세요", "y": 175}),
], {"cue": {"s": "갑자기"}, "sfx": [sfx("m_stamp", "s", 0.5)]}, bg="home")

put("w_so", "전경(줄자)", "blue", [
    ruler([[0, 1927.0], [0.1, 1928.2, 9]], span=6, y=400, marks=[mk(1925.5, "집", 0.2, YEL, lv=2, size=76), mk(1929.81, "주식", 0.5, RED, lv=2, size=76, dark=True, align="left")]),
    txt("o", "먼저 꺾였다  ○", 960, 640, size=64, color=YEL),
    txt("x", "대공황의 원인이다  ?", 960, 750, size=60, color=BLUE),
], {"cue": {"x": "대공황이", "o": "먼저"}, "sfx": [sfx("d_zip", 0.05, 0.3)]}, bg="blue")

# ================================================================ 3장 — 맞은 때, 빗나간 때
put("t_08", "중간(줄자와 집)", "blue", [
    ruler([[0, 2008.8], [0.2, 2007.2], [2.0, 2006.9, 6], ["b", 2006.3, 6.5]], y=330, span=5, marks=[
        mk(2005.5, "새집 판매 꼭대기", "a", YEL, lv=1), mk(2007.92, "경기 침체 시작", "b", RED, lv=1, dark=True)],
        link={"a": 2005.5, "b": 2007.82, "t": "b", "s": "2년 5개월", "dy": 70, "size": 70}),
    txt(0.3, "2008년 금융위기 때 미국", 960, 720, size=64, out="b"),
    num("j", "집 짓는 일자리 -39만", 960, 720, size=92, color=ORG),
], {"cue": {"a": "2005년", "b": "2년", "j": "39만"}, "sfx": [sfx("d_zip", 0.05, 0.35), sfx("m_sub", "j", 0.35)]}, bg="blue")

put("t_miss", "전경(가게 줄)", "now", [
    piece("dp_row", 0, x=960, y=700, n=6, vals=[[0, 2], ["g", 6, 2.6]], hs=190, gx=270, out="v"),
    piece("dp_store", "v", x=960, y=790, n=4, sw=430, h=470, signs=["식당", "호텔", "카페", "주점"], shut=[[0, [0, 0, 0, 0]], ["c", [1, 0, 1, 0.0]]]),
    txt(0.2, "2001년 침체: 집 짓는 돈은 늘었다", 960, 130, size=60, color=INK, plate=WHITE, out="v"),
    txt("v", "2020년 4월: 식당·호텔 일자리", 960, 110, size=56, color=INK, plate=WHITE),
    num("h", "절반 가까이 사라짐", 960, 235, size=84, color="#fff", plate="rgba(190,60,20,0.92)"),
], {"cue": {"g": "2001년", "v": "2020년", "c": "식당과", "h": "절반"}, "amb": ("street", 0.12), "sfx": [sfx("d_shutter", "c", 0.5)]}, bg="street")

# ================================================================ 4장 — 한국
put("k_97", "롱테이크(공사장)", "now", [
    ruler([[0, 1997.6], [2.2, 1996.7]], y=560, span=4.4, marks=[mk(1995.9, "집 짓기 꼭대기", "e", YEL, lv=1), mk(1997.62, "경제 전체 꼭대기", "m", LIGHT, lv=2)],
          link={"a": 1995.9, "b": 1997.55, "t": "n", "s": "1년 9개월", "c": INK, "dy": 60, "size": 72}),
    txt("i", "한국, 외환위기 때", 960, 120, size=60, color=INK, plate=WHITE),
], {"cue": {"i": "외환위기", "m": "경제", "n": "1년", "e": "1995년"}, "amb": ("dp_site", 0.24), "sfx": [sfx("d_hammer", 0.7, 0.4), sfx("d_zip", 2.2, 0.35)]}, bg="site")

put("k_92", "중간(아파트 하나)", "now", [
    piece("dp_apt", 0, x=600, y=735, vals=[[0, 1.0], ["d", 0.84]], h=600, w=350, lab="1992년 반년 동안"),
    num("d", "-16%", 1290, 300, size=190, color=INK, plate=WHITE),
    txt("f", "외환위기는 5년 뒤", 1290, 520, size=62, color=INK, plate="rgba(255,210,63,0.95)"),
], {"cue": {"d": "16%", "f": "5년"}, "amb": ("dp_site", 0.16)}, bg="site", group="apt")

put("k_47", "근접(아파트 비교)", "now", [
    piece("dp_apt", 0, x=600, y=735, vals=[[0, 1.0]], h=600, w=350, lab="2018년"),
    piece("dp_apt", 0.2, x=1320, y=735, vals=[[0, 1.0], ["d", 0.53]], h=600, w=350, lab="2026년"),
    num("d", "-47%", 1320, 260, size=170, color="#fff", plate="rgba(190,60,20,0.92)"),
    txt("y", "유난히 많이 짓던 때", 600, 90, size=54, color=INK, plate="rgba(255,210,63,0.95)"),
], {"cue": {"d": "47%는", "y": "유난히"}, "amb": ("dp_site", 0.14)}, bg="site", group="apt")

put("k_jobs", "중간(노동자)", "now", [
    ch("dp_worker", 420, 540, 0.72, mood="worry", look=0.6, seed=4, move=[[0, -260], [1.4, 0]]),
    num(0.5, "5만 9천 명 ↓", 1200, 250, size=130, color="#fff", plate="rgba(190,60,20,0.92)", out="g"),
    txt(0.7, "11월 건설업, 1년 전보다", 1200, 430, size=54, color=INK, plate=WHITE, out="g"),
    piece("dp_bars", "g", x=1240, y=690, items=[{"s": "작년 성장률", "v": 1.0, "lab": "1%", "c": "#5b6670", "lc": INK}, {"s": "건설이 안 줄었다면", "v": 2.4, "lab": "2.4%", "c": ORG, "lc": "#b84a08", "t": "h"}], h=400, bw=250, gap=250, vmax=2.4, ink=INK),
], {"cue": {"g": "작년", "h": "2.4%였을"}, "amb": ("dp_site", 0.18)}, bg="site")

put("k_good", "전경(컨테이너)", "now", [
    piece("dp_bars", "x", x=960, y=700, items=[{"s": "작년 11월 수출", "v": 1, "c": "#3f7f9f", "c2": "#c9553d", "lab": ""}, {"s": "올해 11월 수출", "v": 2, "c": "#3f7f9f", "c2": "#d99a34", "lab": "두 배", "lc": INK, "t": "d"}], h=440, bw=420, gap=260, stack=6, ink=INK),
    txt(0.3, "한국 경제 전체 크기", 960, 230, size=66, color=INK, plate=WHITE, out="w"),
    num("a", "역대 가장 큼", 960, 440, size=170, color=INK, plate="rgba(255,210,63,0.95)", out="w"),
    piece("dp_bars", "w", x=960, y=700, items=[{"s": "1997년 말 외환", "v": 1, "lab": "", "c": "#5b6670"}, {"s": "지금 외환", "v": 22, "lab": "22배", "c": YEL, "lc": INK, "t": "f"}], h=300, bw=300, gap=300, vmax=22, ink=INK, out="x"),
], {"cue": {"a": "경제", "w": "나라가", "f": "1997년", "x": "11월", "d": "두"}, "amb": ("harbor", 0.12), "sfx": [sfx("d_thud", "x", 0.4), sfx("d_thud", "d", 0.4)]}, bg="site")

put("k_ten", "근접(사람 줄)", "now", [
    piece("dp_people", 0, x=1060, y=230, n=7, ps=150, gx=170),
    piece("dp_people", "e", x=1060, y=590, n=2, ps=150, gx=170, c="#4a8fd0", helmet=False),
    txt(0.2, "건설 10억 원", 260, 250, size=52, color=INK, plate=WHITE),
    txt("e", "전자 10억 원", 260, 610, size=52, color=INK, plate=WHITE),
], {"cue": {"e": "반도체를"}, "amb": ("dp_site", 0.14)}, bg="site")

# ================================================================ 5장 — 앞으로, 확인할 것
put("n_ok", "중간(두 아파트)", "now", [
    piece("dp_apt", 0, x=600, y=735, vals=[[0, 0.84]], h=540, w=340, lab="1992년 -16%"),
    piece("dp_apt", 0.2, x=1320, y=735, vals=[[0, 0.53]], h=540, w=340, lab="지금 -47%"),
    txt(0.3, "꼭 큰 위기가 오는 건 아니다", 960, 90, size=62, color=INK, plate="rgba(255,210,63,0.95)"),
], {"cue": {"w": "지금보다"}, "amb": ("dp_site", 0.12)}, bg="site")

put("n_local", "전경(집 네 채)", "now", [
    *[piece("dp_apt", 0.05 + i * 0.12, x=390 + i * 380, y=735, vals=[[0, 1.0]], h=400, w=250, floors=14, lab="지방" if i else "수도권", labt="l", mark="l" if i else None) for i in range(4)],
    txt("y", "내년 건설: 조금 나아질 전망", 960, 110, size=60, color=INK, plate=WHITE, out="n"),
    txt("j", "지방: 늦어질 수 있음", 960, 235, size=60, color="#fff", plate="rgba(190,60,20,0.92)", out="n"),
    num("n", "안 팔린 새집 6만 7천 채", 960, 130, size=88, color=INK, plate=WHITE),
    txt("l", "넷 중 셋이 지방", 960, 255, size=66, color="#fff", plate="rgba(190,60,20,0.92)"),
], {"cue": {"y": "내년에", "j": "지방은", "n": "안", "l": "넷"}, "amb": ("wind", 0.10)}, bg="site")

put("n_loan", "삽입(대출 계약서)", "day", [
    piece("dp_paper", 0, y=400, title="내 대출에서 볼 두 날짜", rows=[["만기", "언제 다 갚는 날인가"], ["금리 재산정일", "언제 이자가 바뀌나"]], w=1240,
          ring=[{"t": "a", "row": 0}, {"t": "b", "row": 1}]),
], {"cue": {"a": "만기와,", "b": "금리가"}, "amb": ("clock", 0.08), "sfx": [sfx("rustle", 0.05, 0.4)]}, bg="home", group="loan")

put("n_rate", "근접(이자)", "day", [
    piece("dp_bars", 0, x=620, y=690, items=[{"s": "1년 전", "v": 3.98, "lab": "3.98%", "c": "#6f8fa8", "lc": INK}, {"s": "지금", "v": 4.98, "lab": "4.98%", "c": ORG, "lc": "#b84a08", "t": "r"}], h=380, bw=230, gap=150, vmax=4.98, ink=INK),
    txt("m", "평균 대출 1억 6천만 원", 1400, 230, size=54, color=INK, plate=WHITE),
    num("i", "1년에 +160만 원", 1400, 420, size=88, color="#fff", plate="rgba(190,60,20,0.92)"),
], {"cue": {"r": "4.98%가", "m": "1억", "i": "160만"}, "amb": ("clock", 0.08), "sfx": [sfx("m_coins", "i", 0.35)]}, bg="home", group="loan")

put("n_back", "초근접(편지 다시)", "old", [
    piece("dp_page", 0, img="dp_crec_letter", view=[[0, [0.49, 0.40, 1.08]], [0.3, [0.49, 0.42, 1.12]]], dur=5, hl=[{**_L, "t": 0.3, "y": 0.387}]),
], {"sfx": [sfx("rustle", 0.02, 0.35)]})

put("n_emp", "중간(두 숫자)", "now", [
    piece("dp_cal", 0, x=560, y=390, n=31, y0=2024, m0=5, done=True, cols=8, tw=92, th=100),
    txt("b", "건설업 31개월째 ↓", 1370, 220, size=62, color="#fff", plate="rgba(190,60,20,0.92)"),
    txt("a", "전체 취업자", 1370, 420, size=58, color=INK, plate=WHITE),
    num("n", "+9만 명", 1370, 570, size=130, color=INK, plate="rgba(255,210,63,0.95)"),
], {"cue": {"a": "전체", "b": "건설업은", "n": "9만"}, "amb": ("dp_site", 0.12)}, bg="site")

put("n_lag", "전경(사람 줄 어두워짐)", "now", [
    piece("dp_people", 0, x=960, y=330, n=10, ps=150, gx=160, step=0.05, dark=[{"t": "s", "i": [0]}, {"t": "o", "i": [1, 2, 3]}]),
    txt("o", "건설 → 다른 업종", 960, 640, size=66, color=INK, plate=WHITE, out="l"),
    txt("l", "2007년 12월 침체 시작 → 2008년 전체 일자리 감소", 960, 640, size=54, color=INK, plate="rgba(255,210,63,0.95)"),
    txt("z", "늦게 움직이는 숫자", 960, 765, size=56, color=INK, plate=WHITE),
], {"cue": {"s": "내리", "o": "다른", "l": "2008년", "z": "늦게"}, "amb": ("dp_site", 0.10)}, bg="site")

# ================================================================ 끝 — 동네 골목
put("e_q", "롱테이크(골목)", "night", [
    piece("dp_store", 0, x=960, y=800, n=4, sw=430, h=500, signs=["분식", "세탁소", "옷 가게", "꽃집"], shut=[[0, [0, 0, 0, 0]], [0.8, [0, 0, 1, 0]]], rent=[2]),
    txt("q", "우리 동네에서 가장 먼저 문 닫은 가게는?", 960, 130, size=68, color=YEL, plate=NAVY),
], {"cue": {"q": "동네에서"}, "amb": ("street", 0.16), "sfx": [sfx("d_shutter", 0.8, 0.6)]}, bg="street")

# ================================================================ 끝 처리 (7편과 같은 틀): 멈춤 막기 · 공기층 · 시대 색 · 같은 그룹 넘김
_PHOTO = ("mint_raw", "gr_depth", "dp_page")
for _k, _v in VIS.items():
    if not any(it.get("type") in _PHOTO for it in _v["vis"]["items"]):
        _v["vis"]["sway"] = 1.0
for k, v in VIS.items():
    its = v["vis"]["items"]
    kind, beam = AIR[ERA[k]]
    its.append(I("gr_air", 0, **CEN, kind=kind, n=60, beam=beam, seed=sum(map(ord, k)) % 97, z=5, depth=0.5, **N))
    if GRADE[ERA[k]]:
        fo = next((it.get("out") for it in its if it.get("type") == "mint_raw" and it.get("clip") and it.get("out")), 0)
        its.append(I("dp_grade", fo, **CEN, era=GRADE[ERA[k]], z=9, depth=0, **N))
_REDRAW = {"dp_bg", "dp_ruler", "dp_row", "dp_apt", "dp_bars", "dp_paper", "gr_char", "gr_air", "dp_grade", "mint_raw"}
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

# 음악 구간 (dpmusic: job, back, why, letter, test, korea, next, end, stop)
MUSN = {"o_job": "job", "o_mean": "stop", "o_q": "job", "b_crash": "back", "w_over": "why", "w_fall": "stop", "w_page": "letter", "w_kr": "stop", "t_08": "test",
        "k_97": "korea", "n_ok": "next", "e_q": "end"}
AMB: dict = {k: v["kw"].pop("amb") for k, v in VIS.items() if "amb" in v["kw"]}
HOOKS: set = set()
