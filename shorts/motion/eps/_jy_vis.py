"""정주영 편 화면 (비트 이름 = _jy_script.S 의 k). 좌표 = 패널(가운데 960, 440 · 1920×880, 아래 자막 띠). 초안 1판 2026-12-15.

이 편의 판 (web/scenes/paper_jy.js): 1930년대 쌀가게 판자벽·쌀가마 / 1968 고속도로 공사 / 1972 미포만 모래밭·바다 / 1976 사막 항만 /
공장 철골 / 판문점 하늘색 건물 / 2026 짙은 청록 바탕(과거 갈색·황토와 다른 색). 진짜 사진 = 1998-10-27 판문점 (국립기록원 RG 330).
정점 = 3장 조선소 (c3_sand → c3_silence 정적 → 뱃고동 → c3_after → c3_2025, 약 155~200초).
숨 쉬는 곳 = c4_jubail 앞 6초(사막 바람) · c5_sons 앞 6초(판문점 손 흔드는 사진 + 군중 소리).
살아 있는 인물(정몽구·이충구·강영락·한동국)은 말풍선·생각 구름 없음.
"""
from __future__ import annotations

from pathlib import Path

from ._kit import I
from ._items import V
from ._jy_script import S

VIS: dict = {}
SHOT: dict = {}
N = {"in": "none"}
CEN = dict(x=960, y=440)
FULL = dict(x=960, y=440, w=2040, h=1180)
GOLD, RED, LIGHT, INK, GREEN, CREAM, TEAL = "#f2c14e", "#c8302a", "#f3efe6", "#2a211c", "#1f6a3a", "#f6ecd0", "#7fe0cf"
CAP = {kw["k"]: cap for cap, _, kw in S}
DARK = {"press", "now"}
_IMG = Path(__file__).resolve().parents[1] / "web" / "assets" / "img"
ERA: dict = {}
BOX = "rgba(14,12,10,0.74)"


def put(k: str, shot: str, era: str, items: list, kw: dict | None = None, bg: str | None = "rice", **vk) -> None:
    assert k in CAP, k
    its = ([I("jy_bg", 0, kind=bg, **CEN, z=-3, **N)] if bg else []) + items
    if bg in DARK:
        vk.setdefault("dark", True)
    vk.setdefault("drift", 0.05)
    VIS[k] = {"vis": V(its, **vk), "kw": kw or {}}
    SHOT[k] = shot
    ERA[k] = era


def txt(t, s, x, y, size=52, **kw):
    kw.setdefault("raw", True)
    return I("text", t, s=s, x=x, y=y, size=size, font=kw.pop("font", "sans"), **kw)


def num(t, s, x, y, size=200, **kw):
    kw.setdefault("raw", True)
    return I("text", t, s=s, x=x, y=y, size=size * 0.8, font="serif", color=kw.pop("color", GOLD), enter=kw.pop("enter", "pop"), **kw)


def raw(name, **kw):
    kw.setdefault("zoom", [1.03, 1.12])
    kw.setdefault("vig", 0.45)
    kw.setdefault("grainA", 0.07)
    return I("mint_raw", kw.pop("t", 0), img=name, **{**FULL, **kw}, **N)


def pr(t, name, x, y, w, h=None, rot=0.0, **kw):
    return I("mint_print", t, img=name, x=x, y=y, w=w, h=h or round(w * 1012 / 1268), rot=rot, border=kw.pop("border", 14), bot=kw.pop("bot", 14), **kw)


def ch(who, x, y=600, s=0.56, t=0.15, **kw):
    if kw.pop("legs", True):                       # 다리까지 (허리에서 끊겨 공중에 떠 보이던 것, 2026-12-15 검수) — 머리 높이는 그대로, 발은 y≈940
        s, y = round(s * 0.8, 3), y - 140
        kw.setdefault("legs", 1)
    return I("gr_char", t, who=who, x=x, y=y, s=s, **{**N, **kw})


def stamp(t, s, x, y, size=70, rot=-0.08, **kw):
    return I("mint_rstamp", t, s=s, x=x, y=y, size=size, rot=rot, enter=kw.pop("enter", "slam"), **kw)


def tag(t, s, x, y, w=420, h=200, sub=None, **kw):
    return I("mint_mtag", t, s=s, x=x, y=y, w=w, h=h, rot=kw.pop("rot", -0.04), size=kw.pop("size", 80), **({"sub": sub, "subSize": kw.pop("subSize", 36)} if sub else {}),
             enter=kw.pop("enter", "slap"), **kw)


def sign(t, x, y, s, to=None, flip=None, w=1000, h=200, **kw):
    return I("wt_sign", t, x=x, y=y, s=s, **({"to": to} if to else {}), **({"flip": flip} if flip is not None else {}), w=w, h=h, **{**N, **kw})


def doc(t, x, y, w, lines, head=None, **kw):
    return I("wt_lease", t, x=x, y=y, w=w, lines=lines, **({"head": head} if head else {}), **{**N, **kw})


def counter(t, x, y, frm, to, go=None, w=900, **kw):
    return I("jy_counter", t, x=x, y=y, w=w, **{"from": frm}, to=to, **({"go": go} if go is not None else {}), **{**N, **kw})


def bars(t, x, y, w, h, items, light=True, **kw):
    return I("gr_bars", t, x=x, y=y, w=w, h=h, bars=items, light=light, **{**N, **kw})


# ================================================================ 콜드 오픈 (0:00~0:47)
put("o_cattle", "실사(행렬)", "98", [
    raw("jy_convoy98", zoom=[1.0, 1.1], fy=0.35, grade="contrast(1.08) saturate(0.9)"),
    txt(0.4, "1998 · 판문점", 520, 190, size=60, color=CREAM, box=BOX),
    num("n", "1,001마리", 1360, 640, size=170, plain=True, box=BOX),
], {"cue": {"n": "1,001마리였습니다."}, "sfx": [{"type": "j_moo", "t": 1.2, "gain": 0.5}, {"type": "j_moo", "cue": "n", "gain": 0.35}]}, bg=None)

put("o_kang", "근접(밤)", "98", [
    I("jy_convoy", 0.1, x=960, y=330, n=6, speed=60, s=0.7, **N),
    ch("kang", 420, 690, s=0.6, t=0.2, look=0.3, mood="idle", arm=[["g", 99]]),
    txt(0.3, "현대건설 서산 간척지 사업소장", 1300, 560, size=52, color=CREAM),
    txt(0.6, "강영락", 1300, 660, size=88, color=GOLD),
    tag("g", "기원제", 1500, 760, w=340, h=140, size=66, rot=0.04),
], {"cue": {"g": "기원제를"}}, bg="press")

put("o_70", "걷기(고향)", "30", [
    ch("ju", 260, 600, s=0.56, t=0.2, look=0.4, move=[[0.3, 0], [6.5, 760]], hold="paper"),
    txt(0.3, "강원도 통천", 1460, 200, size=60, color=INK),
    num("w", "70원", 1460, 420, size=190, color=RED, plain=True),
    txt("w", "아버지가 소를 판 돈", 1460, 600, size=52, color=INK),
    tag(0.2, "보도", 330, 220, w=200, h=110, size=50),
], {"cue": {"w": "70원을"}, "amb": ("wind", 0.1)}, bg="road")

put("o_now", "데이터(계기)", "now", [
    counter(0.2, 960, 290, 0, 7270000, go=0.3, w=1100, dur=3.2, label="2025년 현대차·기아가 판 차", labelSize=50, tail="727만 대", tailSize=54),
    I("jy_ship", 0.6, x=700, y=780, w=760, dur=4.0, **N),
    txt(0.6, "HD현대 조선소 세 곳", 1420, 600, size=52, color=LIGHT),
    num("s", "배 5,000척", 1420, 740, size=120, plain=True),
], {"cue": {"s": "5,000척에"}}, bg="now")

put("o_q", "초근접(얼굴)", "98", [
    raw("jy_face98", zoom=[1.08, 1.2], fx=0.42, fy=0.42, grade="contrast(1.06) saturate(0.85)"),
    txt(0.3, "가진 게 없던 농사꾼의 아들이", 1380, 200, size=54, color=CREAM, box=BOX),
    txt("q", "어떻게 재벌가를?", 1380, 680, size=84, color=GOLD, box=BOX),
], {"cue": {"q": "어떻게"}}, bg=None)

# ================================================================ 1장 쌀가게 (0:47~1:24)
put("c1_rice", "중간(가게)", "30", [
    sign(0, 960, 170, "복흥상회", w=760, h=170, bg="#2a211c", fg="#f2e2c0", font="serif"),
    I("jy_sacks", 0.2, x=1400, y=640, n=10, dur=3.5, s=0.75, **N),
    ch("ju", 520, 600, s=0.54, t=0.15, look=0.4, move=[[0.4, -100], [3.5, 150]], hold="paper"),
    txt("d", "쌀 배달", 1400, 300, size=60, color=CREAM, box=BOX),
], {"cue": {"d": "배달이었습니다."}, "amb": ("market", 0.1)}, bg="rice")

put("c1_take", "매치 컷(간판)", "30", [
    sign(0, 960, 170, "복흥상회", to="경일상회", flip="k", w=760, h=170, bg="#2a211c", fg="#f2e2c0", bg2="#b8261e", fg2="#f6ecd0", font="serif"),
    ch("owner", 1420, 600, s=0.54, t=0.1, look=-0.4, mood="idle", move=[["k", 0], [5.5, 120]]),
    ch("ju", 520, 600, s=0.54, t=0.1, look=0.4, mood="happy", moods=[[0, "idle"], ["k", "happy"]]),
    stamp(0.6, "4년쯤", 960, 420, size=76),
], {"cue": {"k": "경일상회라는"}, "sfx": [{"type": "m_stamp", "cue": "k", "gain": 0.4}]}, bg="rice")

put("c1_kr", "데이터(지금)", "now", [
    num(0.2, "22살", 520, 250, size=200, plain=True),
    ch("ju", 520, 640, s=0.56, t=0.1, look=0.3, mood="happy"),
    tag(0.2, "지금으로 치면", 1380, 230, w=520, h=140, size=56),
    txt("a", "아르바이트 하던 가게", 1380, 420, size=60, color=LIGHT),
    txt("a", "↓", 1380, 520, size=60, color=TEAL),
    txt("s", "그 가게 사장", 1380, 630, size=78, color=GOLD),
], {"cue": {"j": "지금으로", "a": "아르바이트하던", "s": "사장이"}}, bg="now")

put("c1_close", "삽입(문 닫음)", "30", [
    I("jy_sacks", 0, x=1240, y=780, n=10, dur=0.1, s=0.8, **N),
    txt(0.3, "전쟁 중인 일본", 560, 160, size=60, color=CREAM, box=BOX),
    tag("n", "쌀 = 나라가 나눠 주는 물건", 1300, 240, w=760, h=150, size=54),
    stamp("c", "2년 만에 문 닫음", 1240, 470, size=90, rot=-0.1, enter="slap"),
    ch("ju", 420, 600, s=0.56, t=0.1, look=0.3, moods=[["c", "worry"]]),
], {"cue": {"c": "닫습니다.", "n": "나눠"}, "sfx": [{"type": "m_stamp", "cue": "c", "gain": 0.6}]}, bg="rice", drift=0.08)

put("c1_garage", "중간(공장)", "30", [
    ch("ju", 400, 600, s=0.56, t=0.1, look=0.4, arm=[["b", 99]]),
    sign(0.2, 1250, 200, "자동차 수리 공장", w=900, h=150, bg="#3a342e", fg="#f2e2c0", font="sans"),
    sign("b", 1250, 400, "건설", w=500, h=140, bg="#1f4fb3", fg="#ffffff", font="sans"),
    stamp("h", "현대건설", 1250, 640, size=96, rot=-0.05),
    txt(0.3, "1940", 400, 200, size=64, color=CREAM, box=BOX),
], {"cue": {"b": "건설", "h": "현대건설입니다."}, "sfx": [{"type": "j_hammer", "t": 0.8, "gain": 0.4}, {"type": "j_hammer", "t": 1.4, "gain": 0.3}], "amb": ("machine", 0.08)}, bg="factory")

# ================================================================ 2장 길 (1:24~2:04)
put("c2_thai", "롱(길)", "60", [
    I("jy_road", 0.2, x=960, y=520, w=1500, h=560, km=98, dur=5.5, **N),
    txt(0.3, "첫 해외 공사 · 태국 고속도로", 960, 180, size=60, color=INK, box="rgba(246,236,208,0.85)"),
    stamp("l", "손해", 1560, 420, size=100),
    tag(0.4, "보도", 330, 420, w=200, h=110, size=50),
], {"cue": {"l": "손해로"}, "amb": ("machine", 0.08)}, bg="road")

put("c2_trillion", "데이터(누적)", "now", [
    txt(0.2, "한국 건설사 해외 일감 누적", 960, 180, size=56, color=LIGHT),
    num(0.5, "1조 달러", 960, 340, size=180, plain=True),
    txt("p", "■", 450, 620, size=130, color=GOLD),
    txt(0.8, "■  ■  ■  ■  ■  ■", 1060, 620, size=130, color="#4d6a6e"),
    txt("p", "그중 7분의 1 = 현대건설", 1020, 790, size=56, color=GOLD),
], {"cue": {"p": "7분의"}, "sfx": [{"type": "m_cash", "cue": "p", "gain": 0.4}]}, bg="now")

put("c2_road", "따라가기(도로)", "60", [
    I("jy_road", 0.1, x=960, y=520, w=1500, h=560, go=0.5, km=38.6, dur=4.5, **N),
    ch("juhat", 300, 600, s=0.5, t=0.1, look=0.4, move=[[0.3, 0], [6.5, 260]]),
    txt(0.3, "경부고속도로 · 서울 양재 → 오산", 960, 180, size=58, color=INK, box="rgba(246,236,208,0.85)"),
], {"cue": {"k": "38.6km를"}, "amb": ("machine", 0.1)}, bg="road")

put("c2_cost", "근접(기록)", "70", [
    txt(0.2, "428km · 2년 5개월", 960, 180, size=72, color=LIGHT),
    I("jy_road", 0.2, x=600, y=600, w=900, h=480, dur=2.2, km=428, size=52, **N),
    num("d", "순직 77명", 1440, 520, size=160, color="#e8e2d6", plain=True, enter="fade"),
    txt("d", "공식 기록", 1440, 690, size=48, color="#bdb6aa"),
], {"cue": {"d": "순직한"}}, bg="press", drift=0.09)

put("c2_sea", "전경(바다)", "70", [
    ch("juhat", 520, 600, s=0.56, t=0.1, look=0.6, move=[[0.3, 0], [4.5, 380]]),
    txt(0.4, "다음은 바다", 1400, 220, size=72, color=INK, box="rgba(246,236,208,0.85)"),
    I("jy_ship", 1.0, x=1450, y=520, w=620, dur=2.5, **N),
], {"amb": ("sea", 0.14)}, bg="sand")

# ================================================================ 3장 조선소 — 정점 (2:04~3:37)
put("c3_london", "근접(빈손)", "70", [
    txt(0.2, "1971 · 영국 런던", 960, 190, size=66, color=LIGHT),
    ch("ju98", 500, 600, s=0.58, t=0.1, look=0.3, p={"hairC": "#2a2622", "brow": "#2a2622"}, hold="paper"),
    tag(0.5, "조선소", 1240, 400, w=420, h=140, size=60),
    stamp("n", "없음", 1640, 410, size=70, rot=-0.04),
    tag(1.0, "배 지은 경험", 1240, 640, w=460, h=140, size=56),
    stamp("e", "없음", 1660, 650, size=70, rot=-0.04, enter="slap"),
], {"cue": {"n": "조선소도,", "e": "배를"}, "amb": ("rain", 0.08)}, bg="press")

put("c3_note", "초근접(지폐)", "70", [
    I("jy_note", 0.2, x=760, y=420, w=980, rot=-0.05, **N),
    txt(0.2, "회사 연혁에 따르면", 1500, 190, size=50, color=LIGHT),
    tag("c", "차관", 1450, 560, w=560, h=210, size=110, sub="나라 밖 은행에서 빌린 큰돈", subSize=36),
], {"cue": {"c": "차관으로"}, "sfx": [{"type": "m_flip", "t": 0.3, "gain": 0.4}]}, bg="press", cam=[[0, 1.0], [10, 1.05]])

put("c3_gov", "삽입(보증서)", "70", [
    doc(0.1, 760, 420, 1000, [
        {"s": "차관 보증", "t": 0.2},
        {"s": "회사가 못 갚으면", "t": 0.5},
        {"s": "정부가 대신 갚음", "t": 0.8, "hl": "g"},
    ], size=64, rot=-0.02),
    stamp("y", "1973 중화학공업", 1560, 650, size=64, rot=-0.06),
], {"cue": {"g": "정부", "y": "1973년"}, "sfx": [{"type": "m_stamp", "cue": "y", "gain": 0.5}]}, bg="now")

put("c3_sand", "전경(모래밭)", "70", [
    ch("juhat", 520, 600, s=0.56, t=0.1, look=0.3, hold="shovel", arm=[["s", 99]]),
    txt(0.2, "1972 · 울산 미포만", 1380, 150, size=60, color=INK, box="rgba(246,236,208,0.85)"),
    stamp("a", "56살", 1720, 420, size=80),
    I("jy_ship", "b", x=1360, y=720, w=820, dur=5.0, **N),
    txt("d", "도크 = 배를 짓는 거대한 웅덩이", 1160, 290, size=48, color=INK, box="rgba(246,236,208,0.92)"),
], {"cue": {"a": "쉰여섯", "s": "삽을", "d": "도크를", "b": "배도"}, "sfx": [{"type": "j_hammer", "t": 1.0, "gain": 0.3}], "amb": ("sea", 0.12)}, bg="sand", cam=[[0, 1.0], [10, 1.06]])

put("c3_silence", "정점(계기·뱃고동)", "70", [
    counter(0, 960, 250, 0, 827, go=0.3, w=700, dur=3.0, label="첫 삽부터", labelSize=54, labelColor=INK, tail="827일", tailSize=64, tailColor="#8a1f18"),
    I("jy_ship", "o", x=600, y=660, w=820, dur=0.6, kind="tanker", name="ATLANTIC BARON", **N),
    I("jy_ship", "o2", x=1300, y=800, w=700, dur=0.9, kind="tanker", name="ATLANTIC BARONESS", **N),
], {"cue": {"o": "애틀랜틱", "o2": "두"}, "sfx": [{"type": "j_horn", "cue": "o", "gain": 0.6}]}, bg="harbor", cam=[[0, 1.0], [9, 1.08]])

put("c3_after", "당기기(진수)", "70", [
    I("jy_crane", 0, x=960, y=240, w=1700, at=-0.3, **N),
    I("jy_ship", 0, x=760, y=720, w=820, dur=0.01, launch="m", slide=520, name="ATLANTIC BARON", **N),
    txt("m", "1974년 11월 · 주인에게", 1380, 330, size=54, color=INK, box="rgba(246,236,208,0.85)"),
    tag("n", "배 1척 / 나흘이 채 안 되게", 1380, 470, w=640, h=150, size=50),
], {"cue": {"m": "주인에게", "n": "나흘이"}, "sfx": [{"type": "j_horn", "cue": "m", "gain": 0.4}], "amb": ("harbor", 0.12)}, bg="sand", cam=[[0, 1.06], [9, 1.0]])

c25 = CAP["c3_2025"]
assert "21%" in c25 and "63%" in c25
put("c3_2025", "데이터(세계)", "now", [
    I("jy_crane", 0, x=960, y=200, w=1800, c="#9a2a22", at=-0.33, **N),
    txt(0.2, "2025 세계 배 주문 (클락슨)", 960, 200, size=54, color=LIGHT),
    bars(0.3, 1060, 600, 1000, 340, [{"v": 21, "label": "한국 2위", "val": "약 21%", "c": TEAL, "t": 0.3}, {"v": 63, "label": "중국 1위", "val": "약 63%", "c": RED, "t": 0.9}], vmax=66),
], {"cue": {"k": "21%를", "c": "1위"}, "amb": ("harbor", 0.1)}, bg="now")

put("c3_card", "문서(합의)", "now", [
    doc(0.1, 760, 400, 1080, [
        {"s": "미국 관세  25% → 15%", "t": 0.2},
        {"s": "조선 협력  1,500억 달러", "t": 0.5, "hl": "m"},
        {"s": "= 우리 돈 약 200조 원", "t": 0.8},
        {"s": "현대 · 한화 · 삼성 몫 포함", "t": 1.1},
    ], size=58, rot=-0.015),
    tag("r", "뒤에서 다시", 1540, 700, w=360, h=130, size=52),
], {"cue": {"m": "1,500억", "r": "뒤에서"}, "sfx": [{"type": "m_pen", "cue": "m", "gain": 0.4}]}, bg="now")

# ================================================================ 4장 사막과 공장 (3:37~4:41)
put("c4_jubail", "전경(사막)", "70", [
    ch("juhat", 420, 600, s=0.56, t=0.1, look=0.4, arm=[["m", 99]]),
    txt(0.3, "1976 · 사우디아라비아 주베일 항만", 1180, 190, size=54, color=INK, box="rgba(246,236,208,0.85)"),
    counter(0.3, 1250, 520, 0, 900000000, go=0.8, w=1000, dur=3.0, unit="$", tail="넘게", tailSize=56, tailColor=RED),
], {"cue": {"m": "9억"}, "amb": ("wind", 0.16)}, bg="desert")

put("c4_worker", "근접(사람)", "70", [
    ch("han", 460, 600, s=0.6, t=0.1, look=0.3, mood="worry"),
    txt(0.2, "1982 신문 르포 · 쿠웨이트 현장", 1300, 190, size=50, color=INK, box="rgba(246,236,208,0.85)"),
    tag("c", "1년에 시내 딱 3번", 1300, 360, w=640, h=150, size=60),
    num("h", "하루 10시간", 1300, 560, size=110, color=RED, plain=True),
    txt("d", "40~60도", 1300, 720, size=72, color=INK, box="rgba(246,236,208,0.85)"),
], {"cue": {"c": "세", "h": "10시간,", "d": "40도에서"}, "amb": ("wind", 0.12)}, bg="desert")

put("c4_oil", "데이터(달러)", "70", [
    txt(0.2, "1981~84년", 960, 190, size=58, color=LIGHT),
    bars(0.3, 800, 540, 900, 420, [{"v": 3, "label": "원유 사는 데 쓴 돈", "val": "", "c": "#8a7a6a", "t": 0.3},
                                    {"v": 1.05, "label": "해외 건설로 번 달러", "val": "3분의 1 남짓", "c": GOLD, "t": 2.6}], vmax=3.2),
    ch("juhat", 1560, 620, s=0.5, t=0.2, look=-0.4, mood="worry", move=[[0.5, 120], [7.5, -60]]),
], {"amb": ("rain", 0.06)}, bg="press", drift=0.09, cam=[[0, 1.0], [8.5, 1.06]])

put("c4_ford", "매치 컷(간판)", "70", [
    sign(0.1, 960, 230, "포드 + 현대", to="현대 혼자", flip="j", w=1000, h=200, bg="#1f3f7a", fg="#ffffff", bg2="#b8261e", fg2="#ffffff", font="sans"),
    ch("juhat", 960, 720, s=0.5, t=0.2, look=0.0, moods=[["j", "happy"]]),
], {"cue": {"j": "직접"}, "sfx": [{"type": "m_flip", "cue": "j", "gain": 0.4}], "amb": ("machine", 0.1)}, bg="factory")

pony = CAP["c4_pony"]
assert "열 대 중 넷" in pony
put("c4_pony", "데이터(차 10대)", "70", [
    txt(0.2, "포니 · 1976", 960, 180, size=72, color=CREAM, box=BOX),
    I("jy_cars", 0.1, x=960, y=740, n=10, hi=4, go="f", gap=160, s=1.05, **N),
    txt("f", "국내 승용차 10대 중 4대 (보도)", 600, 570, size=50, color=GOLD, box=BOX),
    tag("m", "엔진·변속기 = 미쓰비시 기술", 1400, 570, w=720, h=120, size=46, rot=-0.02),
], {"cue": {"f": "열", "m": "미쓰비시"}}, bg="factory")

put("c4_lee", "근접(엔지니어)", "70", [
    ch("lee", 520, 600, s=0.58, t=0.1, look=0.3, hold="pencil"),
    txt(0.2, "포니를 만든 엔지니어 이충구", 1340, 220, size=54, color=CREAM, box=BOX),
    num("n", "10명 남짓", 1300, 790, size=140, plain=True),
    tag(0.3, "보도", 1720, 640, w=200, h=110, size=50),
], {"cue": {"n": "열"}}, bg="factory")

put("c4_engine", "삽입(엔진)", "70", [
    txt(0.1, "엔진 연구실", 960, 200, size=66, color=CREAM, box=BOX),
    ch("lee", 420, 600, s=0.56, t=0.1, look=0.4, hold="pencil", moods=[["y", "happy"]]),
    num("y", "1991", 1000, 780, size=180, plain=True),
    stamp("y", "첫 자체 엔진", 1520, 780, size=80, enter="slap"),
], {"cue": {"y": "1991년에"}, "sfx": [{"type": "j_hammer", "cue": "y", "gain": 0.4}], "amb": ("machine", 0.1)}, bg="factory")

# ================================================================ 5장 아들들 (4:41~6:02)
put("c5_sons", "실사(손 흔듦)", "98", [
    raw("jy_wave98", zoom=[1.0, 1.2], fx=0.4, grade="contrast(1.05) saturate(0.85)"),
    tag("k", "정몽구 → 현대·기아차", 1200, 150, w=560, h=130, size=48),
    tag("h", "정몽헌 → 그룹 전체", 1200, 330, w=540, h=130, size=48),
], {"cue": {"k": "정몽구를", "h": "정몽헌에게"}, "amb": ("crowd", 0.12)}, bg=None)

put("c5_split", "분할(갈라짐)", "98", [
    sign(0.1, 960, 200, "현대그룹", w=800, h=170, bg="#1f4fb3", fg="#ffffff", font="sans"),
    ch("mk", 460, 600, s=0.56, t=0.1, look=-0.5, mood="worry"),
    ch("mh", 1460, 600, s=0.56, t=0.1, look=0.5, mood="worry"),
    txt(0.3, "정몽구", 330, 230, size=46, color=CREAM, box=BOX),
    txt(0.3, "정몽헌", 1590, 230, size=46, color=CREAM, box=BOX),
    stamp("c", "자동차 분리", 960, 470, size=80),
    txt("b", "채권은행 요구", 960, 640, size=54, color=CREAM, box=BOX),
], {"cue": {"c": "자동차", "b": "은행들의"}}, bg="press")

put("c5_now", "데이터(순위)", "now", [
    txt(0.2, "2025 공정거래위원회 기준", 960, 180, size=54, color=LIGHT),
    tag(0.4, "현대차그룹 3위", 600, 360, w=600, h=170, size=66, rot=-0.03),
    tag(0.9, "HD현대 8위", 1320, 360, w=520, h=170, size=66, rot=0.03),
    tag(1.4, "현대그룹", 600, 640, w=420, h=130, size=56, rot=0.02, color="#3d5a5e"),
    tag(1.6, "현대백화점", 1320, 640, w=460, h=130, size=56, rot=-0.02, color="#3d5a5e"),
], {"cue": {"a": "3위,", "b": "8위입니다.", "c": "현대그룹과"}}, bg="now")

put("c5_hynix", "문서(맞바꾸기)", "98", [
    doc(0.1, 900, 400, 1200, [
        {"s": "현대전자  +  LG반도체 (빚까지)", "t": 0.3, "hl": "l"},
        {"s": "→ 그룹에서 떨어져 나옴", "t": 0.6},
        {"s": "→ 채권단 관리", "t": 0.9},
    ], size=58, rot=-0.015),
    tag("w", "외환위기 뒤", 1500, 720, w=420, h=140, size=56, rot=0.04),
], {"cue": {"l": "LG반도체와", "w": "외환위기"}}, bg="press")

c5h = CAP["c5_hynix2"]
assert "47조" in c5h
put("c5_hynix2", "데이터(계기)", "now", [
    txt(0, "SK하이닉스 · 2025 영업이익", 960, 190, size=60, color=LIGHT),
    I("gr_prop", 0, x=520, y=500, kind="chip", ps=2.0, **N),
    counter(0.05, 1300, 420, 0, 47, go="p", w=520, dur=1.6, tail="조 원 · 상장사 1위 (보도)", tailSize=50),
    txt(0.6, "현대전자 → 채권단 → SK", 1300, 780, size=52, color=TEAL),
], {"cue": {"p": "47조"}, "sfx": [{"type": "m_cash", "cue": "p", "gain": 0.4}]}, bg="now", drift=0.09)

put("c5_north", "삽입(특검)", "98", [
    ch("mh", 400, 600, s=0.66, t=0.1, look=0.4, mood="worry"),
    txt(0.2, "특별검사 발표 · 2000 정상회담 직전", 1140, 190, size=52, color=LIGHT),
    txt(0.5, "북한 사업 → 아들 정몽헌", 1140, 300, size=52, color=TEAL),
    num("m", "4억 5천만 달러", 1140, 480, size=130, plain=True),
    tag("t", "현대 계열사 세 곳이 나눠 냄", 1140, 700, w=740, h=140, size=50),
], {"cue": {"m": "4억", "t": "세"}}, bg="press", drift=0.09)

put("c5_kumgang", "전경(멈춤)", "98", [
    counter(0.2, 960, 300, 0, 1960000, w=1000, dur=2.0, label="금강산 관광객", labelSize=54, labelColor=INK, tail="약 196만 명", tailSize=56, tailColor=INK),
    stamp("s", "2008.7 멈춤", 700, 650, size=70),
    tag("y", "18년 넘게 손님 없음", 1340, 650, w=560, h=140, size=52),
], {"cue": {"s": "멈춘", "y": "18년"}, "amb": ("wind", 0.1)}, bg="dmz")

# ================================================================ 6장 지금 (6:02~7:34)
put("c6_repair", "중간(수리 조선소)", "70", [
    I("jy_ship", 0, x=760, y=700, w=900, dur=0.01, **N),
    ch("juhat", 1500, 600, s=0.5, t=0.1, look=-0.4, hold="shovel"),
    txt("y", "1975 · 현대미포조선 (수리 전문)", 960, 190, size=54, color=INK, box="rgba(246,236,208,0.85)"),
    counter(0.3, 960, 380, 0, 8200, go=1.0, w=600, dur=3.0, tail="척 · 30년 동안 고친 배", tailSize=50, tailColor=INK),
], {"cue": {"y": "이듬해,", "c": "8,200척입니다."}, "sfx": [{"type": "j_spark", "t": 1.0, "gain": 0.4}, {"type": "j_hammer", "t": 2.0, "gain": 0.3}], "amb": ("harbor", 0.12)}, bg="sand")

put("c6_navy", "롱(항구)", "now", [
    I("jy_crane", 0, x=960, y=220, w=1950, c="#9a2a22", at=-0.3, **N),
    I("jy_ship", 0, x=560, y=850, w=760, dur=0.01, kind="navy", **N),
    txt(0.3, "2025 · 미 해군 배 정비", 1300, 330, size=56, color=INK),
    tag("l", "미국 법: 외국 조선소는 미국 군함 못 지음", 1140, 490, w=1080, h=130, size=48, rot=-0.01),
    tag("h", "HD현대 · 1년 3개월 · 보급선 정비 4건 (보도)", 1220, 650, w=980, h=130, size=46, rot=0.02),
], {"cue": {"n": "해군", "l": "미국", "h": "4건"}, "amb": ("harbor", 0.12)}, bg="harbor")

car = CAP["c6_car"]
assert "41.9%" in car
put("c6_car", "데이터(손님 10명)", "now", [
    txt(0.2, "한국 자동차 수출액 중 미국", 960, 180, size=56, color=LIGHT),
    num("p", "41.9%", 960, 360, size=200, plain=True),
    I("jy_cars", 0.1, x=960, y=640, n=10, hi=4, go="g", gap=160, c=GOLD, **N),
    txt("g", "손님 10명 중 4명이 한 사람", 960, 800, size=50, color=TEAL),
], {"cue": {"p": "41.9%가", "g": "손님"}}, bg="now")

put("c6_tariff", "삽입(관세)", "now", [
    tag(0.1, "현대차 계산", 560, 230, w=440, h=140, size=56),
    num("t", "4조 1천억 원", 600, 460, size=140, color=RED, plain=True),
    txt("t", "관세로 줄어든 이익", 600, 640, size=52, color=LIGHT),
    bars(0.3, 1460, 470, 560, 380, [{"v": 1.0, "label": "EU 수출 전년", "val": "100", "c": "#5a7a7e", "t": 0.3}, {"v": 1.2, "label": "2025", "val": "120", "c": TEAL, "t": "e"}], vmax=1.3),
    stamp("a", "수출액 전체 역대 최대", 600, 790, size=60, enter="slap"),
], {"cue": {"t": "4조", "e": "EU로", "a": "수출액"}}, bg="now")

put("c6_mideast", "전경(사막·지금)", "now", [
    txt(0.2, "한국 건설사 해외 일감 중 중동", 960, 180, size=54, color=INK, box="rgba(246,236,208,0.85)"),
    bars(0.3, 960, 520, 1000, 420, [{"v": 100, "label": "2025 상반기", "val": "중동 수주", "c": "#8a7a6a", "t": 0.3},
                                     {"v": 22, "label": "2026 상반기 (보도)", "val": "77% 넘게 ↓", "c": RED, "t": 1.0}], vmax=110, light=False),
    tag(0.4, "2024: 절반 가까이", 1500, 280, w=400, h=120, size=46),
], {"cue": {"d": "77%"}, "amb": ("wind", 0.1)}, bg="desert")

ul = CAP["c6_ulsan"]
assert "8,880" in ul and "2,725" in ul
put("c6_ulsan", "데이터(사람)", "now", [
    txt(0.2, "울산 동구 조선업 30대 초반 (보도)", 960, 180, size=52, color=LIGHT),
    bars(0.3, 700, 520, 800, 420, [{"v": 8880, "label": "9년 전", "val": "약 8,880명", "c": "#5a7a7e", "t": 0.3},
                                    {"v": 2725, "label": "지금", "val": "2,725명", "c": RED, "t": "d"}], vmax=9500),
    tag("f", "등록 외국인 6% 남짓", 1400, 480, w=620, h=160, size=50, sub="동구 주민 · 2025.3", subSize=36),
], {"cue": {"d": "2,725명으로", "f": "외국인이"}, "amb": ("street", 0.1)}, bg="now")

# ================================================================ 끝 (7:34~8:34)
put("e_cattle", "실사(판문각)", "98", [
    raw("jy_jsa98", zoom=[1.04, 1.14], grade="contrast(1.06) saturate(0.9)"),
    num("n", "501마리", 1400, 240, size=140, plain=True, box=BOX),
    txt("k", "기원제 · 강영락", 560, 720, size=56, color=CREAM, box=BOX),
], {"cue": {"n": "501마리가", "k": "강영락이었습니다."}, "sfx": [{"type": "j_moo", "t": 0.8, "gain": 0.4}], "amb": ("crowd", 0.1)}, bg=None)

put("e_quote", "근접(말)", "98", [
    I("jy_convoy", 0, x=960, y=800, n=5, speed=90, s=0.9, gap=480, **N),
    txt(0.2, "보도에 따르면 · 판문점", 960, 180, size=50, color="#3a4a52"),
    I("wt_sign", "q", x=960, y=390, w=1240, h=260, s="", bg="#f6ecd0", **N),
    txt("q", "\"그 소 한 마리가 500마리가 되어", 960, 340, size=64, color=INK),
    txt("q", "지난 빚을 갚으러 간다\"", 960, 450, size=64, color=INK),
], {"cue": {"q": "그때"}}, bg="dmz")

put("e_answer", "분할(답)", "98", [
    raw("jy_face98b", zoom=[1.1, 1.0], fx=0.35, fy=0.4, w=1100, x=550, grade="contrast(1.05) saturate(0.8) brightness(0.85)"),
    tag("a", "쌀가게: 넘겨받음", 1460, 190, w=600, h=120, size=50, rot=-0.02),
    tag("b", "조선소: 남의 돈 + 나라 보증", 1440, 340, w=700, h=120, size=48, rot=0.02),
    tag("c", "큰 일을 먼저 맡음", 1460, 490, w=600, h=120, size=50, rot=-0.02),
    tag("d", "아들들에게 나눠 맡김", 1460, 640, w=620, h=120, size=50, rot=0.02),
    txt("p", "숫자를 키운 건 일한 사람들", 1440, 790, size=46, color=GOLD, box=BOX),
], {"cue": {"a": "쌀가게는", "b": "조선소는", "c": "먼저", "d": "나눠", "p": "사람들이었습니다."}}, bg=None)

put("e_lesson", "문서(관세 한 줄)", "now", [
    num(0.2, "41.9% → 미국", 960, 230, size=120, plain=True),
    doc(0.3, 760, 480, 620, [{"s": "관세 한 줄", "t": 0.1, "hl": "l"}], size=70, rot=-0.02),
    num("w", "= 4조 원", 1480, 480, size=120, color=RED, plain=True),
    I("jy_cars", 0.4, x=960, y=760, n=10, hi=4, go=0.6, gap=150, c=GOLD, **N),
], {"cue": {"l": "관세", "w": "현대차"}}, bg="now")

cnt = CAP["e_count"]
assert "약 120대" in cnt
put("e_count", "데이터(계기)", "now", [
    txt(0.2, "이 영상을 보는 동안", 960, 200, size=58, color=LIGHT),
    I("jy_road", 0, x=960, y=760, w=1700, h=240, dur=0.01, **N),
    counter(0.4, 960, 400, 0, 120, w=600, dur=4.5, tail="대 · 현대차와 기아가 판 차", tailSize=50),
], {"sfx": [{"type": "m_cash", "t": 5.0, "gain": 0.3}]}, bg="now", drift=0.09)

put("e_q", "전경(회수)", "now", [
    raw("jy_pavilion98", zoom=[1.12, 1.0], grade="contrast(1.05) brightness(0.62) saturate(0.7)"),
    txt(0.3, "지금 내 수입에서", 960, 230, size=64, color=CREAM, box=BOX),
    txt("g", "가장 큰 한 곳의 비중은", 960, 400, size=72, color=CREAM, box=BOX),
    num("q", "몇 %?", 960, 600, size=170, plain=True, box=BOX),
], {"cue": {"g": "가장", "q": "몇"}, "amb": ("wind", 0.08)}, bg=None)

# ================================================================ 숫자만 있는 비트: 멈춤 막기 · 손에 든 카메라 흔들림
_PHOTO = ("mint_raw", "mint_rawoff", "gr_depth")
for _k, _v in VIS.items():
    if not any(it.get("type") in _PHOTO for it in _v["vis"]["items"]):
        _ex = max([abs(it.get("x", 960) - 960) + (it.get("w") or 0) / 2 for it in _v["vis"]["items"]
                   if it.get("type") not in ("jy_bg", "gr_air", "jy_grade", "jy_crane", "jy_convoy")] or [0])
        _v["vis"]["sway"] = 1.6 if _ex < 780 else 0
VIS["e_answer"]["vis"]["sway"] = 0.8   # 반쪽 사진 + 꼬리표 18초: 다가감 끝 멈춤 막기

# ================================================================ 시대 색 · 공기층 (모든 비트)
for k, v in VIS.items():
    its = v["vis"]["items"]
    e = ERA[k]
    its.append(I("gr_air", 0, **CEN, kind="dust" if e != "now" else "data", n=60, beam=0.6 if e in ("30", "60", "70") else 0, seed=hash(k) % 97, z=5, depth=0.5, **N))
    its.append(I("jy_grade", 0, **CEN, era=e, z=9, depth=0, **N))

# ================================================================ 샷 검사: 같은 종류가 잇달아 나오지 않음
_KEYS = [kw["k"] for _, _, kw in S]
assert set(_KEYS) == set(VIS), set(_KEYS) ^ set(VIS)
_kind = lambda s: s.split("(")[0]                                       # noqa: E731
for a, b in zip(_KEYS, _KEYS[1:]):
    assert _kind(SHOT[a]) != _kind(SHOT[b]), ("같은 샷 종류가 잇달아 나옴", a, b, SHOT[a], SHOT[b])

MUSN = {"o_cattle": "field", "o_q": "stop", "c1_rice": "rice", "c2_thai": "march", "c2_sea": "stop", "c3_london": "yard", "c3_silence": "stop",
        "c3_after": "yard", "c3_2025": "now", "c4_jubail": "desert", "c4_ford": "march", "c5_sons": "field", "c5_split": "split", "c5_hynix2": "now",
        "c5_north": "split", "c6_repair": "now", "e_cattle": "field", "e_answer": "answer", "e_q": "outro"}
AMB: dict = {k: v["kw"].pop("amb") for k, v in VIS.items() if "amb" in v["kw"]}
HOOKS: set = {"c1_take", "c2_trillion", "c3_note", "c4_pony", "c6_car", "e_cattle", "e_count"}
