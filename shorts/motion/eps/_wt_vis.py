"""월튼 편 화면 (비트 이름 = _wt_script.S 의 k). 좌표 = 패널(가운데 960, 440 · 1920×880, 아래 자막 띠).

이 편의 판 (2026-12-14, web/scenes/paper_wt.js): 1945 갈색 포장지·금전등록기·임대 계약서 / 1953 부엌 식탁 / 1972 트럭 차고·주식 증서 /
1998 한국 매장 형광등·높은 진열대 / 2006 기자회견 남색 휘장 / 2026 흰 바탕 연두 격자 + 영수증.
샷 설계표 = scratchpad/walton/shots.md, 같은 종류가 잇달아 나오지 않게 아래에서 assert.
살아 있는 인물(구학서)은 캐릭터·말풍선·생각 구름 없음 (장소·물건·숫자로만).
"""
from __future__ import annotations

from pathlib import Path

from ._kit import I
from ._oa import V
from ._wt_assets import FOOTAGE
from ._wt_script import KRW, POP, S, WMT

VIS: dict = {}
SHOT: dict = {}
N = {"in": "none"}
CEN = dict(x=960, y=440)
FULL = dict(x=960, y=440, w=2040, h=1180)
GOLD, RED, LIGHT, INK, GREEN, CREAM = "#f2c14e", "#c8302a", "#f3efe6", "#2a211c", "#1f6a3a", "#f6ecd0"
CAP = {kw["k"]: cap for cap, _, kw in S}
DARK = {"press"}
_IMG = Path(__file__).resolve().parents[1] / "web" / "assets" / "img"
_AR: dict = {}
ERA = {}                                     # 비트 → 시대 색 ('45' '70' 'kr' 'now')


def ar(img: str) -> float:
    if img not in _AR:
        try:
            from PIL import Image
            with Image.open(_IMG / f"{img}.jpg") as im:
                _AR[img] = im.width / im.height
        except Exception:
            _AR[img] = 4 / 3
    return _AR[img]


# ---------------------------------------------------------------- 조각 도우미
def put(k: str, shot: str, era: str, items: list, kw: dict | None = None, bg: str | None = "kraft", **vk) -> None:
    if k not in CAP:          # 5판(2026-12-15)에서 뺀 비트(o_korea·o_me·c3_carrefour·c4_kr·c4_kr2·c4_kr3): 그림은 남겨 두고 쓰지 않음
        return
    its = ([I("wt_bg", 0, kind=bg, **CEN, z=-3, **N)] if bg else []) + items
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


def src(name: str) -> dict:
    return {"clip": name} if name in FOOTAGE else {"img": name}


def raw(name, **kw):
    """화면 가득 사진·옛 영상 (제 색)."""
    kw.setdefault("zoom", [1.03, 1.12])
    kw.setdefault("vig", 0.45)
    kw.setdefault("grainA", 0.07)
    return I("mint_raw", kw.pop("t", 0), **src(name), **{**FULL, **kw}, **N)


def pr(t, name, x, y, w, h=None, cap=None, rot=0.0, **kw):
    h = h or (round(w / ar(name)) if name not in FOOTAGE else round(w * 0.75))
    return I("mint_print", t, **src(name), x=x, y=y, w=w, h=h, rot=rot, **({"cap": cap} if cap else {}),
             border=kw.pop("border", 14), bot=kw.pop("bot", 56 if cap else 14), **kw)


def depth(img, layers, cam, focus=None, grade="sepia(0.25) contrast(1.06)", t=0, **kw):
    return I("gr_depth", t, img=img, layers=layers, cam=cam, **({"focus": focus} if focus else {}), grade=grade, **{**FULL, **N, **kw})


def ch(who, x, y=720, s=0.62, t=0.15, **kw):
    return I("gr_char", t, who=who, x=x, y=y, s=s, **{**N, **kw})


def say(s, t=0.4, en=None, **kw):
    return {"s": s, "t": t, **({"en": en} if en else {}), **kw}


def think(s, t=0.4, **kw):
    return {"s": s, "t": t, "kind": "think", **kw}


def stamp(t, s, x, y, size=70, rot=-0.08, **kw):
    return I("mint_rstamp", t, s=s, x=x, y=y, size=size, rot=rot, enter=kw.pop("enter", "slam"), **kw)


def tag(t, s, x, y, w=420, h=200, sub=None, **kw):
    return I("mint_mtag", t, s=s, x=x, y=y, w=w, h=h, rot=kw.pop("rot", -0.06), size=kw.pop("size", 90), **({"sub": sub, "subSize": kw.pop("subSize", 34)} if sub else {}),
             enter=kw.pop("enter", "slap"), **kw)


def reg(t, x, y, frm, to, go=None, w=640, **kw):
    return I("wt_register", t, x=x, y=y, w=w, **{"from": frm}, to=to, **({"go": go} if go is not None else {}), **{**N, **kw})


def lease(t, x, y, w, lines, head=None, **kw):
    return I("wt_lease", t, x=x, y=y, w=w, lines=lines, **({"head": head} if head else {}), **{**N, **kw})


def cert(t, x, y, w, frm=100, to=None, go=None, **kw):
    return I("wt_cert", t, x=x, y=y, w=w, **{"from": frm}, **({"to": to} if to is not None else {}), **({"go": go} if go is not None else {}), **{**N, **kw})


def sign(t, x, y, s, to=None, flip=None, w=1100, h=220, **kw):
    return I("wt_sign", t, x=x, y=y, s=s, **({"to": to} if to else {}), **({"flip": flip} if flip is not None else {}), w=w, h=h, **{**N, **kw})


def dual(t, x, y, w, lines, head=None, size=44, **kw):
    return I("gr_dual", t, x=x, y=y, w=w, lines=lines, size=size, **({"head": head} if head else {}), **{**N, **kw})


def L(en, ko, t=0.3, hl=None, **kw):
    """hl = 형광펜 칠할 낱말 (en 속 글자 위치로 바꿈)."""
    if hl:
        i = en.index(hl)
        kw["hl"] = [i, i + len(hl)]
    return {"en": en, "ko": ko, "t": t, **kw}


BAND = [{"band": [0.30, 0.70], "d": 0.45}, {"band": [0.62, 1.05], "d": 0.95}]

# ================================================================ 콜드 오픈
# 0초: 가장 센 사실을 맨말로 — 샘이 짐 상자를 들고 'BEN FRANKLIN' 가게에서 걸어 나옴 (간판은 1980 네브래스카 같은 체인 가게 사진, 지명 표시 없음)
put("o_evict", "전경 깊이", "45", [
    depth("wt_benfranklin_sign1980", [{"band": [0.0, 0.42], "d": 0.35}, {"band": [0.4, 1.05], "d": 0.9}],
          [[0, [0.0, -0.1, 1.0]], [6, [0.05, 0.08, 1.06]]], grade="sepia(0.35) contrast(1.08) saturate(0.8)"),
    ch("sam", 900, 600, s=0.56, t=0.2, hold="paper", mood="worry", look=-0.3, move=[[0.4, 0], [3.6, -480]], flip=True),
    ch("holmes", 1520, 600, s=0.6, t="h", look=-0.5, arm=[["h", 99]]),
    txt("h", "집주인", 1520, 250, size=50, color=CREAM, box="rgba(20,12,6,0.72)"),
    txt(0.3, "같은 체인의 벤 프랭클린 가게", 420, 250, size=44, color=CREAM, box="rgba(20,12,6,0.72)"),
], {"cue": {"h": "집주인"}})

# 같은 간판 자리 — 주인 이름표만 뒤집힘 (매치 컷)
put("o_evict2", "매치 컷", "45", [
    sign(0, 960, 250, "BEN FRANKLIN", w=1150, h=230, bg="#c8302a", fg="#f6ecd0"),
    sign(0.2, 960, 470, "주인  샘 월튼", to="주인  집주인 아들", flip="g", w=760, h=130, bg="#f6ecd0", fg=INK, bg2="#2a211c", fg2="#f2c14e", font="sans"),
    ch("sam", 330, 600, s=0.5, t=0.1, look=0.4, mood="idle", moods=[["x", "worry"]]),
    ch("holmes", 1500, 600, s=0.5, t="x", look=-0.4, arm=[["x", 99]]),
    tag("r", "6개 주 가맹점 1등", 700, 730, w=520, h=160, size=58),
    stamp("x", "연장 거절", 1260, 640, size=72),
], {"cue": {"r": "1등을", "x": "연장해", "g": "자기"}})

# 2026 흰 바탕 — 680조 원 → 한국 사람 1명당 약 1,300만 원
RANK = next(c for c, _, kw in S if kw["k"] == "o_rank")
assert "680조" in RANK and "1,300만" in RANK
put("o_rank", "초근접(숫자)", "now", [
    depth("wt_waltons_510_2020", BAND, [[0, [0.0, 0.0, 1.04]], [11, [0.05, -0.04, 1.2]]], grade="brightness(0.42) saturate(0.6) contrast(1.1)"),
    txt(0.1, "세계에서 돈이 제일 많은 가문", 960, 170, size=60, color="#f3efe6"),
    num(0.5, "680조 원", 960, 400, size=250, plain=True),
    txt("p", "한국 사람 1명당 약 1,300만 원", 960, 800, size=60, color="#ffd27a"),
], {"cue": {"p": "1,300만", "m": "재산은"}, "sfx": [{"type": "m_cash", "cue": "m", "gain": 0.5}]}, bg=None, dark=True)

# 1998~2006 한국 매장 — 간판이 '월마트' → '이마트' 로 (16개)
put("o_korea", "중간", "kr", [
    sign(0, 960, 260, "월마트", to="이마트", flip="e", w=900, h=210, bg="#1f4fb3", fg="#ffffff", bg2="#f2c14e", fg2="#2a211c", font="sans"),
    txt("k", "한국", 960, 470, size=96, color=INK),
    *[sign(0.1 + i * 0.05, 240 + (i % 8) * 206, 610 + (i // 8) * 100, "월마트", to="이마트", flip="e", w=200, h=84, bg="#1f4fb3", fg="#ffffff",
           bg2="#f2c14e", fg2="#2a211c", font="sans") for i in range(16)],
    txt("s", "매장 16개 전부", 960, 800, size=56, color=INK),
    stamp("y", "8년", 1580, 470, size=80),
], {"cue": {"k": "한국입니다", "y": "8년을", "s": "매장", "e": "16개를"}}, bg="mart")

# 질문 — 1937 문 닫은 가게 금전등록기 (실제 사진) 옆에 질문
put("o_q", "분할", "45", [
    pr(0, "wt_mainstreet_night1939", 520, 430, 760, rot=-0.02),
    txt(0.2, "첫 가게를 뺏긴", 1380, 250, size=62, color=INK),
    txt(0.6, "사람의 집안이", 1380, 350, size=62, color=INK),
    txt("q", "어떻게", 1380, 500, size=96, color=RED),
    txt("q", "세계 1위 부자가 됐을까?", 1380, 620, size=72, color=INK),
], {"cue": {"q": "어떻게"}})

# 지금 한국: 상가 계약서 + 상속세
put("o_me", "삽입(서류)", "now", [
    lease(0, 680, 430, 940, [
        {"s": "상가건물 임대차 계약서", "t": 0.1},
        {"s": "계약 갱신 요구권", "t": 0.3, "hl": "c"},
        {"s": "최대 10년 (법 제10조)", "t": 0.5},
    ], size=64),
    tag("s", "상속세·증여세", 1440, 360, w=520, h=190, size=64, sub="자식에게 물려줄 때", subSize=44),
    ch("kid", 1440, 620, s=0.5, t="s", look=-0.4, hold="paper"),
], {"cue": {"c": "계약서와", "s": "상속세가"}}, bg="now")

# ================================================================ 1장 뉴포트 가게 (1945~1950)
put("c1_1945", "걷기", "45", [
    depth("wt_pittsboro_store1939", [{"band": [0.0, 0.5], "d": 0.3}, {"band": [0.45, 1.05], "d": 0.9}],
          [[0, [-0.3, 0.1, 1.0]], [12, [0.3, -0.05, 1.14]]], grade="sepia(0.4) contrast(1.08)"),
    ch("sam", 260, 560, s=0.56, t=0.2, look=0.4, move=[[0.2, 0], [4.5, 520]], mood="happy"),
    txt(0.3, "1945년", 1440, 140, size=72, color=CREAM, box="rgba(20,12,6,0.72)"),
    stamp("a", "27살", 1680, 150, size=70),
    I("mint_mtag", "k", s="장인에게 빌린 돈", x=1480, y=300, w=520, h=150, rot=0.05, size=52, enter="slap", **N),
    sign("f", 1500, 450, "BEN FRANKLIN", w=640, h=120, bg="#c8302a", fg="#f6ecd0"),
], {"cue": {"a": "스물일곱", "k": "장인에게", "f": "벤"}})

put("c1_cheap", "실사", "45", [
    raw("wt_truck1943", zoom=[1.0, 1.08], grade="sepia(0.3) contrast(1.1)"),
    txt("d", "도매상에서 직접", 520, 200, size=66, color=CREAM, box="rgba(20,12,6,0.72)"),
    txt("s", "남보다 싸게", 1180, 110, size=66, color=GOLD, box="rgba(20,12,6,0.72)"),
    txt("m", "마진 ↓  ×  더 많이 팔기", 960, 760, size=64, color=CREAM, box="rgba(20,12,6,0.78)"),
], {"cue": {"d": "도매상을", "s": "싸게", "m": "마진을"}, "sfx": [{"type": "m_amb", "cue": "d", "gain": 0.2}]})

SALES = next(c for c, _, kw in S if kw["k"] == "c1_sales")
assert "7만 2천" in SALES and "25만" in SALES and 250_000 / 72_000 > 3
put("c1_sales", "초근접(금전등록기)", "45", [
    reg(0, 960, 360, 72000, 250000, go="u", w=700, dur=2.2, label="1년 매출", labelSize=58, drawer="x"),
    tag("x", "세 배가 넘음", 1520, 200, w=420, h=160, size=62),
], {"cue": {"u": "5년째엔", "x": "배가"}, "sfx": [{"type": "m_cash", "cue": "x", "gain": 0.6}]})

LEASE = [{"s": "LEASE  —  NEWPORT, ARK.", "t": 0.1}, {"s": "Term: five (5) years", "t": 0.3}, {"s": "Rent: 5% of sales", "t": 0.5, "hl": "r"}]
put("c1_lease", "문서", "45", [
    lease(0, 960, 440, 1600, LEASE + [{"s": "Renewal: ________", "t": 0.7}], size=72),
], {"cue": {"r": "5%였고"}, "sfx": [{"type": "m_pen", "cue": "r", "gain": 0.4}]})

put("c1_clause", "초근접(빈 칸)", "45", [
    lease(0, 960, 430, 1700, [{k: v for k, v in d.items() if k != "hl"} for d in LEASE[1:]] + [{"s": "( 갱신 조항 없음 )", "t": 0.05, "empty": True}], size=76, circle="o", rot=0.0),
], {"cue": {"o": "없었습니다"}, "sfx": [{"type": "m_stamp", "cue": "o", "gain": 0.5}]}, drift=0.08)

put("c1_out", "중간", "45", [
    pr(0, "wt_woolworth1941", 420, 400, 560, rot=-0.03),
    ch("holmes", 1000, 600, s=0.54, t="j", look=0.3, arm=[["m", 99]], hold="paper"),
    stamp("y", "1950", 1650, 200, size=70),
    txt("j", "집주인 = 동네 백화점 주인", 1180, 200, size=52, color=INK),
    num("m", "$50,000", 1600, 430, size=130, color=GREEN, plain=True),
    txt("f", "\"공정한 값\" — 샘 월튼", 1600, 640, size=56, color=INK),
], {"cue": {"y": "1950년", "j": "백화점", "m": "5만", "f": "공정했다고"}, "sfx": [{"type": "m_coins", "cue": "m", "gain": 0.4}]})

put("c1_lost", "실사", "45", [
    raw("wt_closed_register1937", zoom=[1.16, 1.0], grade="grayscale(1) contrast(1.1) brightness(0.9)"),
    txt("a", "집주인 아들의 가게", 960, 200, size=62, color=CREAM, box="rgba(10,8,6,0.75)"),
    txt("w", "\"사업 인생 최악의 순간\"", 960, 600, size=78, color=GOLD, box="rgba(10,8,6,0.8)"),
    stamp("s", "32살", 1560, 760, size=70),
], {"cue": {"a": "아들의", "w": "최악의", "s": "서른두"}})

put("c1_kr", "매치 컷", "now", [
    sign(0, 960, 250, "BEN FRANKLIN", to="2026 한국 상가", flip=0.3, w=1150, h=230, bg="#c8302a", fg="#f6ecd0", bg2="#1f6a3a", fg2="#ffffff", font="sans"),
    txt("l", "상가건물 임대차보호법", 960, 450, size=60, color=INK),
    tag(0.3, "계약갱신요구권", 960, 590, w=640, h=160, size=70, rot=-0.02),
    num("y", "10년", 1600, 640, size=170, color=GREEN, plain=True),
    ch("kid", 330, 640, s=0.5, t=0.4, look=0.4, mood="happy"),
], {"cue": {"l": "임대차보호법에는", "y": "10년까지는"}}, bg="now")

put("c1_kr2", "데이터", "now", [
    I("gr_bars", 0.1, x=640, y=480, w=860, h=460, vmax=10.5, bars=[
        {"v": 5, "label": "샘 월튼 (1945~50)", "val": "5년", "c": RED, "t": 0.1}, {"v": 10, "label": "지금 한국이라면", "val": "10년", "c": GREEN, "t": 0.8}], **N),
    txt(0.2, "같은 자리에서", 1450, 260, size=58, color=INK),
    num("f", "+5년", 1450, 440, size=170, color=GREEN, plain=True),
    txt(0.8, "(월세 3달 치 밀리면 예외)", 1450, 640, size=46, color="#5a5a50"),
], {"cue": {"f": "5년을"}}, bg="now")


# ================================================================ 2장 벤턴빌 → 월마트 (1950~1987)
# 숨 쉬는 곳: 셀프 매장 — 손님(엄마)이 바구니를 들고 진열대를 따라 걸음, 샘은 뒤에서 지켜봄
put("c2_self", "롱", "45", [
    I("wt_shelf", 0, x=960, y=420, w=1900, h=820, **N),
    ch("mom", 1700, 620, s=0.56, t=0.1, look=-0.4, hold="paper", move=[[0.3, 0], [9, -700]], mood="happy"),
    ch("sam", 260, 620, s=0.5, t=0.4, look=0.5, mood="smug"),
    tag(0.3, "1950 벤턴빌", 960, 150, w=440, h=140, size=60, rot=-0.03),
    tag("j", "점원이 꺼내 주던 가게", 560, 330, w=560, h=150, size=50, rot=0.04),
    tag("b", "손님이 직접 고른다", 1360, 330, w=560, h=150, size=54, rot=-0.04),
], {"cue": {"j": "점원이", "b": "손님이"}, "pre": 6, "amb": ("market", 0.14)})

put("c2_town", "실사", "70", [
    raw("wt_rogers1938", zoom=[1.04, 1.16], grade="sepia(0.35) contrast(1.1)"),
    txt(0.2, "1962  첫 월마트가 선 마을, 로저스", 960, 170, size=64, color=CREAM, box="rgba(20,12,6,0.75)"),
    stamp("a", "44살", 1620, 170, size=70),
    tag("c", "큰 할인점 → 큰 도시", 540, 600, w=620, h=160, size=56, rot=-0.04),
    tag("s", "월마트 → 작은 마을", 1380, 600, w=620, h=160, size=56, rot=0.04),
    txt("l", "다른 큰 할인점이 없는 마을", 960, 790, size=56, color=GOLD, box="rgba(20,12,6,0.8)"),
], {"cue": {"a": "마흔네", "c": "도시로", "s": "작은", "l": "다른"}})

put("c2_truck", "롱(돌기)", "70", [
    I("wt_radius", 0, x=960, y=530, r=360, go=0.2, t1="g", dots=30, label="트럭으로 하루", labelSize=56, **N),
    tag("w", "창고에서 하루", 380, 330, w=500, h=170, size=70, rot=-0.05),
    tag("m", "나르는 돈 ↓", 1540, 330, w=460, h=170, size=70, rot=0.05),
    ch("sam", 1560, 640, s=0.5, t=0.3, look=-0.5, hold="pencil"),
], {"cue": {"w": "물건", "g": "가게를", "m": "나르는"}, "sfx": [{"type": "w_horn", "cue": "g", "gain": 0.4}]})

IPO = next(c for c, _, kw in S if kw["k"] == "c2_ipo")
assert "16달러 50센트" in IPO
put("c2_ipo", "근접(증서)", "70", [
    cert(0, 700, 440, 1000, frm=1, unit=" SHARE", head="WAL-MART STORES, INC.", sub="1970 상장"),
    txt("p", "공모가 (한 주)", 1530, 300, size=58, color=INK),
    num("p", "$16.50", 1530, 470, size=170, color=GREEN, plain=True),
    stamp(0.3, "주식시장 상장", 1530, 680, size=64),
], {"cue": {"p": "공모가는"}, "sfx": [{"type": "m_stamp", "cue": "p", "gain": 0.4}]})

put("c2_share", "중간(문서)", "70", [
    lease(0, 560, 420, 860, [{"s": "PROFIT SHARING", "t": 0.1}, {"s": "대상: 직원 전체", "t": 0.3}, {"s": "이익 일부 → 적립", "t": 0.5, "hl": "i"},
                              {"s": "상당 부분 → 월마트 주식", "t": 0.7, "hl": "j"}], size=54, rot=-0.02),
    lease(0.3, 1420, 440, 700, [{"s": "직원 계좌", "t": 0.3}, {"s": "이름: 직원 한 명", "t": 0.5}, {"s": "→ 월마트 주식", "t": 0.7, "hl": "j"}], size=60, rot=0.03),
], {"cue": {"i": "이익의", "j": "주식으로"}, "sfx": [{"type": "m_coins", "cue": "j", "gain": 0.45}]})

put("c2_bob", "전경(차고)", "70", [
    *[ch("bob", 330 + (i % 10) * 140 + (i // 10) * 70, 470 - (1 - i // 10) * 150, s=0.24 if i < 10 else 0.27, t=0.1 + i * 0.04, look=-0.3 + (i % 3) * 0.2, flip=bool(i % 2)) for i in range(20)],
    ch("bob", 1180, 600, s=0.6, t="b", look=-0.4, mood="happy"),
    ch("sam", 520, 600, s=0.56, t="s", look=0.5, arm=[["s", 99]]),
    txt(0.2, "1972  트럭 차고", 960, 140, size=62, color=CREAM, box="rgba(20,12,6,0.72)"),
    tag("b", "트럭 기사 밥 클라크", 1560, 330, w=520, h=150, size=50, rot=0.04),
    stamp("s", "기사 20명", 380, 260, size=64),
], {"cue": {"b": "밥", "s": "스무"}}, bg="garage")

put("c2_promise", "근접(얼굴)", "70", [
    ch("sam", 560, 700, s=0.8, t=0, look=0.3, arm=[[0.3, 99]]),
    tag(0.3, "밥 클라크의 기억", 560, 200, w=520, h=150, size=54, rot=-0.04),
    ch("bob", 1500, 720, s=0.72, t=0, look=-0.4, moods=[["q", "happy"]]),
    num("m", "$100,000", 1460, 170, size=140, plain=True),
    tag("q", "지켜졌을까?", 1460, 360, w=460, h=150, size=64, rot=0.04),
], {"cue": {"m": "10만", "q": "지켜졌을까요"}}, bg="garage")

SAT = next(c for c, _, kw in S if kw["k"] == "c2_sat")
assert "2,400만 달러" in SAT and "보도에 따르면" in SAT
put("c2_sat", "당기기(하늘)", "70", [
    I("wt_sat", 0, x=960, y=470, go="c", n=8, w=1500, **N),
    txt(0.2, "1987  민간 위성 통신망 미국 최대", 960, 80, size=58, color=CREAM),
    txt("c", "계산대 기록 → 위성 → 본사·창고", 960, 560, size=52, color=GOLD, box="rgba(10,20,50,0.8)"),
    tag("d", "$24,000,000", 1420, 290, w=560, h=170, size=58, rot=0.05),
    txt("d", "(보도에 따르면)", 1420, 410, size=46, color=CREAM),
], {"cue": {"c": "계산대", "d": "보도에"}}, bg="press", cam=[[0, 1.08], [6, 1.0]])

put("c2_now", "매치 컷", "now", [
    sign(0, 600, 200, "2026 편의점", w=760, h=150, bg="#1f6a3a", fg="#ffffff", font="sans"),
    I("wt_receipt", "u", x=600, y=580, w=300, items=[{"shop": "우유", "amt": "삑", "t": "u"}], **N),
    txt(0.2, "같은 일을 40년 전에", 1440, 200, size=60, color=INK),
    tag(0.4, "1987 위성망", 1440, 480, w=480, h=160, size=62, rot=0.04),
    txt("f", "팔린 기록 → 주문·흥정", 1440, 790, size=54, color=GREEN),
], {"cue": {"u": "우유를", "f": "공장과"}, "sfx": [{"type": "w_beep", "cue": "u", "gain": 0.5}]}, bg="now")


# ================================================================ 3장 한국 (1998~2006)
FX = next(c for c, _, kw in S if kw["k"] == "c3_1998")
assert "893원" in FX and "1,295원" in FX and 1 - 893 / 1295 > 0.30          # 달러로 보면 30% 넘게 싸짐
put("c3_1998", "중간(숫자판·도장·꼬리표)", "kr", [
    reg(0, 640, 360, 893, 1295, go="u", w=700, dur=2.0, label="1달러 =", labelSize=56, unit="₩"),
    stamp(0.2, "1998 IMF", 1500, 200, size=76),
    tag("c", "한국 회사 값 30%↓", 1420, 540, w=560, h=170, size=60, rot=0.04, sub="달러를 가진 회사 눈에"),
], {"cue": {"u": "1,295원이", "c": "30%"}, "sfx": [{"type": "m_cash", "cue": "u", "gain": 0.4}]}, bg="mart")

put("c3_buy", "원문", "kr", [
    dual(0.2, 960, 360, 1700, [L("a majority interest in four units", "매장 4곳 지분 과반", 0.2, hl="four units"),
                               L("as well as six undeveloped sites", "+ 미개발 부지 6곳", "s", hl="six undeveloped sites"),
                               L("for approximately $179 million", "약 1억 7,900만 달러", "m", hl="$179 million")],
         head="WAL-MART 10-Q · 1998", size=66),
    stamp("k", "한국마크로", 960, 720, size=76),
], {"cue": {"k": "한국마크로라는", "m": "약", "s": "아직"}, "sfx": [{"type": "m_flip", "cue": "k", "gain": 0.3}]})

put("c3_shelf", "올려다보기", "kr", [
    I("wt_shelf", 0, x=960, y=380, w=1900, h=900, ladder=True, **N),
    ch("mom", 760, 580, s=0.5, t=0.2, look=0.2, arm=[["p", 99]], mood="worry"),
    tag("h", "선반이 더 높았다", 1460, 260, w=560, h=250, size=50, rot=0.05, sub="미국 신문 보도"),
], {"cue": {"h": "선반이", "p": "팔을"}}, bg="mart")

put("c3_mom", "근접(얼굴)", "kr", [
    ch("mom", 700, 700, s=0.8, t=0, look=0.3, hold="bottle", mood="worry",
       say=say("샴푸를 왜 상자째 사요?", t="w", en="Why would you buy a box of shampoo bottles?")),
    tag(0.3, "서울 · 46살 주부", 400, 260, w=500, h=150, size=54, rot=0.04),
], {"cue": {"w": "샴푸를"}}, bg="mart")

put("c3_food", "분할", "kr", [
    sign(0.2, 480, 560, "가전 · 생활용품", w=640, h=150, bg="#3a5f8a", fg="#ffffff", font="sans"),
    sign("k", 1380, 560, "채소 · 고기 · 생선", w=680, h=150, bg="#c8602a", fg="#ffffff", font="sans"),
    tag(0.2, "월마트: 공산품", 480, 300, w=560, h=160, size=60, rot=-0.04),
    tag("k", "한국 할인점: 신선식품", 1380, 300, w=640, h=160, size=56, rot=0.04),
    txt("j", "작은 포장", 1380, 740, size=56, color=INK),
], {"cue": {"j": "작은", "f": "월마트는", "k": "할인점들은"}}, bg="mart")

CNT = next(c for c, _, kw in S if kw["k"] == "c3_count")
assert "2개" in CNT and "7,287억" in CNT and "99억" in CNT
put("c3_count", "몰아치기", "kr", [
    stamp(0.1, "2년 동안 매장 +2", 480, 240, size=80, rot=-0.06),
    *[sign(0.3 + i * 0.2, 230 + i * 170, 580, "마트", w=160, h=84, bg="#1f4fb3" if i < 4 else "#f2c14e", fg="#ffffff" if i < 4 else INK, font="sans") for i in range(6)],
    num(0.5, "7,287억 원", 1180, 430, size=170, color=INK, plain=True),
    txt(0.5, "2005 매출", 1180, 300, size=52, color=INK),
    num("l", "−99억", 1480, 680, size=170, color=RED, plain=True),
    txt("l", "적자 (보도)", 1480, 530, size=52, color=RED),
], {"cue": {"s": "2005년엔", "l": "적자"}, "sfx": [{"type": "m_stamp", "cue": "s", "gain": 0.4}, {"type": "m_stamp", "cue": "l", "gain": 0.6}]})

put("c3_carrefour", "삽입(간판)", "kr", [
    sign(0, 960, 360, "CARREFOUR", to="이랜드", flip="e", w=1200, h=240, bg="#1f4fb3", fg="#ffffff", bg2="#c8302a", fg2="#ffffff", font="sans"),
    *[sign(0.3 + i * 0.1, 260 + i * 280, 790, "CARREFOUR", to="이랜드", flip="e", w=250, h=84, bg="#1f4fb3", fg="#ffffff", bg2="#c8302a", fg2="#ffffff", font="sans") for i in range(6)],
    txt(0.3, "프랑스 까르푸도 철수", 960, 620, size=60, color=INK),
    txt("e", "한국 매장은 이랜드에 매각", 960, 690, size=46, color=RED),
], {"cue": {"e": "이랜드에"}}, bg="mart")

put("c3_hotel", "전경(기자회견)", "kr", [
    sign(0.2, 960, 300, "신세계 기자회견", w=1100, h=200, bg="#1b2340", fg="#f3efe6", font="sans"),
    txt(0.3, "2006.5.22  서울 조선호텔", 700, 500, size=62, color=CREAM),
    sign(0.2, 960, 640, "", w=360, h=160, bg="#3b2a1a", fg="#ffffff", font="sans"),
    I("gr_people", 0, x=960, y=760, n=9, gap=190, s=0.8, go=0, **N),
    tag("g", "신세계 구학서 사장", 1460, 500, w=560, h=150, size=54, rot=-0.03),
], {"cue": {"g": "구학서"}, "sfx": [{"type": "m_amb", "cue": "g", "gain": 0.25}]}, bg="press")

put("c3_sign", "중간", "kr", [
    sign(0, 960, 300, "신세계 기자회견", to="월마트 코리아 인수", flip="m", w=1100, h=200, bg="#1b2340", fg="#f3efe6", bg2="#f2c14e", fg2="#2a211c", font="sans"),
    txt("m", "통째로", 960, 540, size=110, color=GOLD),
    sign(0, 960, 640, "", w=360, h=160, bg="#3b2a1a", fg="#ffffff", font="sans"),
    I("gr_people", 0, x=960, y=760, n=9, gap=190, s=0.8, go=0, **N),
], {"cue": {"m": "통째로"}}, bg="press", cam=[[0, 1.0], [6, 1.06]])

PRICE = next(c for c, _, kw in S if kw["k"] == "c3_price")
assert "8,250억" in PRICE and "16개" in PRICE
put("c3_price", "당기기(쾅)", "kr", [
    num(0.25, "8,250억 원", 960, 360, size=260, plain=True),
    *[sign("n", 240 + (i % 8) * 206, 620 + (i // 8) * 100, "월마트", w=200, h=84, bg="#1f4fb3", fg="#ffffff", font="sans") for i in range(16)],
], {"cue": {"n": "매장"}, "sfx": [{"type": "m_stamp", "cue": "n", "gain": 0.7}]}, bg="press", cam=[[0, 1.0], [5, 1.06]])

EVEN = next(c for c, _, kw in S if kw["k"] == "c3_even")
assert "8,120억" in EVEN
put("c3_even", "근접(숫자 둘)", "kr", [
    txt(0.1, "받은 돈", 560, 200, size=56, color=CREAM),
    num(0.1, "8,250억", 560, 330, size=150, plain=True),
    txt("i", "넣은 돈", 1360, 200, size=56, color=CREAM),
    num("i", "8,120억", 1360, 330, size=150, color="#e8e1d0", plain=True),
    txt("z", f"차이 {8250 - 8120}억 = 거의 0", 960, 500, size=64, color=GOLD),
    tag("r", "5년 안에 업계 2~3위 어려움", 960, 660, w=880, h=200, size=48, rot=-0.02, sub="월마트가 밝힌 철수 이유"),
], {"cue": {"i": "8,120억", "z": "남는", "r": "5년"}}, bg="press")

put("c3_signs", "매치 컷", "kr", [
    sign(0, 960, 280, "WAL*MART", to="이마트", flip="e", w=1300, h=260, bg="#1f4fb3", fg="#ffffff", bg2="#f2c14e", fg2="#2a211c", font="sans"),
    I("gr_people", 0.2, x=640, y=640, n=5, gap=190, s=0.7, go=0, **N),
    tag("s", "직원 전부 → 신세계", 1500, 620, w=560, h=150, size=54, rot=0.04),
], {"cue": {"s": "신세계로", "e": "이마트로"}, "sfx": [{"type": "m_knock", "cue": "e", "gain": 0.4}]}, bg="mart")

DE = next(c for c, _, kw in S if kw["k"] == "c3_germany")
assert "85개" in DE and "10억 달러" in DE
put("c3_germany", "전경(철수)", "kr", [
    I("gr_people", 0.2, x=640, y=700, n=6, gap=200, s=0.65, go=0, **N),
    stamp(0.2, "2006.7  독일", 420, 220, size=70),
    num("g", "85개", 1450, 300, size=170, color=INK, plain=True),
    txt("g", "독일 매장 전부 매각", 1450, 460, size=56, color=INK),
    tag("l", "손실 약 $10억", 1450, 680, w=520, h=160, size=62, rot=0.04),
], {"cue": {"g": "독일", "l": "손실은"}})

# ================================================================ 4장 1953 부엌 식탁 → 2026 한국 세법
# 숨 쉬는 곳: 말 앞 6초, 부엌 장소 소리만 — 식탁 위 빈 서류, 샘이 연필을 듦
put("c4_turn", "다가가기(부엌)", "45", [
    lease(0, 1180, 400, 1000, [{"s": "WALTON ENTERPRISES", "t": 0.2}, {"s": "1953", "t": 0.5}, {"s": "가족 회사", "t": 0.8}], size=60, rot=-0.03),
    ch("sam53", 360, 640, s=0.6, t=0.1, look=0.5, hold="pencil", mood="idle"),
    stamp("w", "두 나라에서 지고도 세계 1위", 1180, 790, size=56, rot=-0.02),
], {"cue": {"w": "이"}, "pre": 6, "amb": ("kitchen", 0.14)}, bg="kitchen", cam=[[0, 1.0], [10, 1.08]])

put("c4_1953", "내려다보기", "45", [
    *[ch("mom" if i == 0 else "kid", 760 + i * 230, 650 + (12 if i == 0 else 0), s=(0.3 if i == 0 else 0.34 + i * 0.03), t=0.2 + i * 0.15, look=-0.2 + i * 0.1, mood="happy")
      for i in range(4)],                                             # 막내 앨리스(딸)는 머리 모양이 다른 인물로 — 넷이 쌍둥이처럼 보였음
    *[tag("k", "20%", 760 + i * 230, 360, w=200, h=110, size=50, rot=(-0.06 if i % 2 else 0.06)) for i in range(4)],
    ch("sam53", 230, 640, s=0.52, t=0.1, look=0.4),
    tag("p", "부부 합쳐 20%", 420, 280, w=440, h=140, size=52, rot=-0.04),
    txt("a", "맏아들: 여덟아홉 살", 1220, 170, size=56, color=INK),
], {"cue": {"k": "지분", "p": "부부", "a": "맏아들은"}, "sfx": [{"type": "m_rip", "cue": "k", "gain": 0.35}]}, bg="kitchen")

put("c4_example", "데이터", "now", [
    I("gr_bars", 0.1, x=640, y=500, w=760, h=520, vmax=100, bars=[
        {"v": 0.8, "label": "넘긴 날", "val": "8천만", "c": RED, "t": 0.2}, {"v": 80, "label": "나중", "val": "80억", "c": GREEN, "t": 0.4}], **N),
    txt(0.1, "가게 값 1억 → 100억, 아이 몫 80%", 960, 120, size=56, color=INK),
    stamp(0.1, "예시", 330, 130, size=60),
    tag("g", "세금은 8천만 원에만", 420, 590, w=440, h=140, size=46, rot=0.04),
    tag("r", "오른 부분 = 아이 것", 1440, 340, w=560, h=160, size=54, rot=-0.04),
], {"cue": {"g": "세금은", "r": "오른"}}, bg="now")

put("c4_quote", "원문", "45", [
    dual(0.2, 960, 330, 1580, [L("give your assets away before they appreciate", "재산이 오르기 전에 넘겨줘라", "b", hl="before they appreciate")],
         head="SAM WALTON · MADE IN AMERICA (1992)", size=66, headSize=48),
    ch("sam", 1600, 760, s=0.5, t=0.2, look=-0.5, hold="paper"),
], {"cue": {"b": "상속세를"}, "sfx": [{"type": "m_flip", "cue": "b", "gain": 0.3}]})

put("c4_kr", "매치 컷(고지서)", "now", [
    lease(0, 700, 420, 1000, [{"s": "상속세·증여세 고지서", "t": 0.1}, {"s": "과세표준 30억 원 초과분", "t": 0.1, "hl": "o"}, {"s": "세율 50%", "t": 0.3, "hl": "r"}], size=56, rot=0.02),
    num("r", "50%", 1530, 330, size=220, color=RED, plain=True),
    stamp("v", "2024 40% 인하안 부결", 1380, 640, size=52, rot=-0.06),
], {"cue": {"r": "50%입니다", "o": "30억", "v": "부결됐습니다"}, "sfx": [{"type": "m_stamp", "cue": "v", "gain": 0.6}]}, bg="now")

put("c4_kr2", "삽입(공제 칸)", "now", [
    txt(0.1, "증여세 없이 받는 한도", 1500, 220, size=56, color=INK),
    tag(0.3, "성인 자녀 10년 5,000만 원", 640, 300, w=820, h=180, size=60, rot=-0.03),
    tag("m", "미성년 10년 2,000만 원", 640, 560, w=820, h=180, size=60, rot=0.03),
    txt("d", "세금 = 받은 날의 값", 1500, 430, size=64, color=GREEN),
], {"cue": {"m": "미성년자는", "d": "세금은"}, "sfx": [{"type": "m_coin", "cue": "m", "gain": 0.4}]}, bg="now")

KR3 = [2000, 2000, 5000, 5000]
assert sum(KR3) == 14000
put("c4_kr3", "롱(선)", "now", [
    I("gr_line", 0.1, x=960, y=480, w=1160, h=520, vmax=15000, pts=[[0, 0], [0.01, 2000], [0.33, 2000], [0.34, 4000], [0.66, 4000], [0.67, 9000], [0.99, 9000], [1, 14000]],
      draw=[[0.2, 0.02], ["b", 0.34], ["c", 0.67], ["d", 1.0]],
      marks=[{"i": 1, "s": "0살 2,000만", "t": 0.2}, {"i": 3, "s": "10살 +2,000만", "t": "b"}, {"i": 5, "s": "20살 +5,000만", "t": "c"}, {"i": 7, "s": "30살 +5,000만", "t": "d"}], **N),
    ch("kid", 330, 700, s=0.42, t=0.2, look=0.5, mood="happy", move=[[0.2, 0], ["d", 950]]),
    txt(0.1, "10년마다 나눠 주기", 1620, 790, size=56, color=INK),
    num("s", "1억 4,000만 원", 560, 180, size=110, color=GREEN, plain=True),
    txt("s", "증여세 0원", 560, 330, size=56, color=INK),
], {"cue": {"b": "10년", "c": "성인이", "d": "또", "s": "1억"}}, bg="now")

put("c4_kr4", "다가가기(아이 방)", "now", [
    ch("kid", 420, 640, s=0.6, t=0.1, look=0.4, hold="coin", mood="happy"),
    lease(0.2, 1280, 290, 820, [{"s": "주식 계좌", "t": 0.2}, {"s": "이름: 우리 아이", "t": 0.4}, {"s": "넣은 날: 0살", "t": 0.6, "hl": "j"}], size=56, rot=0.03),
    I("gr_bars", "o", x=1280, y=660, w=640, h=200, vmax=5, bars=[{"v": 1, "label": "넣은 날", "val": "", "c": RED, "t": "o"}, {"v": 3.5, "label": "나중", "val": "", "c": GREEN, "t": "o"}], **N),
    tag("o", "오른 만큼 = 아이 것", 1500, 505, w=420, h=130, size=44, rot=-0.03),
    tag("m", "미성년 10년 2,000만 원까지 0원", 520, 220, w=640, h=140, size=46, rot=-0.02),
], {"cue": {"j": "주식으로", "o": "오른", "m": "미성년"}}, bg="now", cam=[[0, 1.0], [8, 1.06]])

# ================================================================ 끝
put("e_now", "당기기(숫자)", "now", [
    num(0.2, "약 35억 주", 960, 260, size=170, color=INK, plain=True),
    txt(0.3, "가문의 회사·신탁이 가진 월마트 주식", 960, 120, size=54, color=INK),
    num("p", "44%", 960, 640, size=240, color=GREEN, plain=True),
    txt("p", "회사 전체의", 960, 430, size=56, color=INK),
], {"cue": {"p": "회사"}}, bg="now", cam=[[0, 1.06], [6, 1.0]])

BUSH = "His success is our success, America's success."
put("e_bush", "원문(실제 말)", "70", [
    dual(0.3, 960, 330, 1500, [L(BUSH, "그의 성공은 우리의 성공, 미국의 성공", "q", hl="America's success")], head="1992.3.17  벤턴빌 · 부시 대통령 연설", size=62, headSize=46),
    tag("m", "대통령 자유 훈장", 960, 560, w=560, h=150, size=58, rot=-0.03),
    stamp("d", "19일 뒤", 1560, 760, size=80, rot=-0.05),
], {"cue": {"m": "샘", "q": "그의", "d": "19일"}, "pre": 4}, bg="press")

BOB = 707_000
assert round(BOB / 100_000) == 7
put("e_bob", "매치 컷(차고)", "70", [
    ch("bob", 520, 600, s=0.6, t=0.1, look=0.4, mood="happy", moods=[["s", "shock"]]),
    reg(0, 1300, 380, 100000, BOB, go="s", w=680, dur=2.2, label="이익 공유 계좌 · 1990년대 초", labelSize=48),
    tag("x", "약속의 7배", 1540, 660, w=380, h=150, size=58, rot=0.05),
], {"cue": {"s": "70만", "x": "일곱"}, "sfx": [{"type": "m_cash", "cue": "s", "gain": 0.5}, {"type": "w_horn", "cue": "x", "gain": 0.25}]}, bg="garage")

put("e_regret", "근접(생각)", "70", [
    ch("sam", 420, 640, s=0.7, t=0, look=0.3, mood="worry"),
    tag(0.2, "가장 크게 후회한 일", 480, 200, w=600, h=150, size=56, rot=-0.04),
    lease(0.2, 1400, 420, 760, [{"s": "1970 상장: 관리자만", "t": 0.3, "hl": "m"}, {"s": "1971~: 직원 전체", "t": 0.5, "hl": "g"}], size=50, rot=0.03),
], {"cue": {"m": "처음", "g": "주식으로"}})

put("e_answer", "분할", "now", [
    pr(0.1, "wt_waltons_510_2020", 560, 430, 700, rot=-0.03),
    txt(0.2, "세계 1위가 된 이유", 1360, 140, size=62, color=INK),
    tag("a", "1. 팔리는 것을 먼저 알았다", 1340, 330, w=760, h=160, size=56, rot=-0.02),
    tag("b", "2. 작을 때 아이에게 넘겼다", 1340, 600, w=760, h=160, size=56, rot=0.02),
], {"cue": {"a": "무엇이", "b": "가게가"}}, bg="now")

SH = 100 * 2**11 * 3
put("e_ipo", "근접(증서)", "70", [
    cert(0, 700, 430, 1000, frm=100, to=SH, go="n", head="WAL-MART STORES, INC.", sub="1970 · 100주 · $1,650"),
    num("k", f"약 {round(SH * WMT * KRW / 1e11)},000억 원", 1520, 330, size=120, plain=True),
    txt("k", "지금 값 (배당 빼고)", 1520, 480, size=52, color=CREAM),
], {"cue": {"n": "분할을", "k": "우리"}, "sfx": [{"type": "m_cash", "cue": "k", "gain": 0.5}]}, bg="press")

put("e_q", "전경 깊이(회수)", "now", [
    depth("wt_benfranklin_sign1980", [{"band": [0.0, 0.42], "d": 0.35}, {"band": [0.4, 1.05], "d": 0.9}],
          [[0, [0.15, 0.05, 1.12]], [14, [0.0, -0.05, 1.0]]], grade="sepia(0.2) brightness(0.7)"),
    I("wt_receipt", 0.3, x=960, y=420, w=330, items=[{"shop": "마트 결제", "amt": "장보기", "t": 0.3}, {"shop": "주유소 결제", "amt": "기름", "t": "g"},
                                                       {"shop": "통신 요금", "amt": "휴대폰", "t": "h"}], **N),
    txt("q", "그 회사 주식, 몇 주?", 960, 150, size=72, color=GOLD, box="rgba(20,12,6,0.8)"),
], {"cue": {"g": "기름을", "h": "휴대폰", "q": "몇"}, "sfx": [{"type": "w_beep", "cue": "g", "gain": 0.3}, {"type": "m_cash", "cue": "q", "gain": 0.45}]}, bg=None)

for _k in ("c4_example", "c4_kr", "c4_kr2", "c4_kr3", "e_answer", "e_now", "c1_kr2", "c2_sat", "c2_now"):        # 숫자만 있는 비트: 멈춤 막기 (7절)
    if _k in VIS:
        VIS[_k]["vis"]["drift"] = 0.09

# ================================================================ 손에 든 카메라 흔들림 (완성 mp4 '멈춤' 24곳, 2026-12-14): 화면 가득 사진·옛 영상이 없는 비트
_PHOTO = ("mint_raw", "mint_rawoff", "gr_depth")
for _k, _v in VIS.items():
    if not any(it.get("type") in _PHOTO for it in _v["vis"]["items"]):
        _ex = max([abs(it.get("x", 960) - 960) + (it.get("w") or 0) / 2 for it in _v["vis"]["items"] if it.get("type") not in ("wt_bg", "gr_air", "wt_grade")] or [0])
        _v["vis"]["sway"] = 1.6 if _ex < 780 else 0   # 화면 끝 가까이 글자가 있으면 덜 흔듦
VIS["e_q"]["vis"]["sway"] = 0.8   # 끝 장면: 사진 위 영수증, 다가감 끝에 멈춤(4차 완성본 523초) → 약하게 흔듦

# ================================================================ 시대 색 · 공기층 (모든 비트)
for k, v in VIS.items():
    its = v["vis"]["items"]
    e = ERA[k]
    its.append(I("gr_air", 0, **CEN, kind="dust" if e != "now" else "data", n=60, beam=0.6 if e in ("45", "70") else 0, seed=hash(k) % 97, z=5, depth=0.5, **N))
    its.append(I("wt_grade", 0, **CEN, era=e, z=9, depth=0, **N))

# ================================================================ 샷 검사: 같은 종류가 잇달아 나오지 않음
_KEYS = [kw["k"] for _, _, kw in S]
_kind = lambda s: s.split("(")[0].split("+")[0]                       # noqa: E731
for a, b in zip(_KEYS, _KEYS[1:]):
    if a in SHOT and b in SHOT:
        assert _kind(SHOT[a]) != _kind(SHOT[b]), ("같은 샷 종류가 잇달아 나옴", a, b, SHOT[a], SHOT[b])

# 5판(2026-12-15) 순서: 오프닝 → 뉴포트·권리법 → 1950~1992(1953 거실 = kitchen, 1962 = road) → 한국 → 답
MUSN = {"o_evict": "lost", "o_rank": "now", "o_q": "stop", "c1_1945": "store", "c1_clause": "stop", "c1_out": "lost",
        "c1_kr": "now", "c2_self": "road", "c4_1953": "kitchen", "c4_kr4": "now", "c2_town": "road", "c2_sat": "now", "e_bush": "stop", "e_bob": "road",
        "c3_1998": "seoul", "c3_count": "tense", "c3_sign": "stop", "c3_even": "tense", "c4_turn": "stop", "e_now": "now", "e_answer": "answer", "e_q": "outro"}
AMB: dict = {"o_evict": ("street", 0.12), "c3_shelf": ("market", 0.12)}
HOOKS: set = {"c1_lost", "c2_town", "c3_1998"}
