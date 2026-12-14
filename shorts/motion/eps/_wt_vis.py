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
from ._wt_script import KRW, POP, S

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
    assert k in CAP, k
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


BAND = [{"band": [0.30, 0.70], "d": 0.45}, {"band": [0.62, 1.05], "d": 0.95}]

# ================================================================ 콜드 오픈
# 0초: 가장 센 사실을 맨말로 — 샘이 짐 상자를 들고 'BEN FRANKLIN' 가게에서 걸어 나옴 (간판은 1980 네브래스카 같은 체인 가게 사진, 지명 표시 없음)
put("o_evict", "전경 깊이", "45", [
    depth("wt_benfranklin_sign1980", [{"band": [0.0, 0.42], "d": 0.35}, {"band": [0.4, 1.05], "d": 0.9}],
          [[0, [0.0, -0.1, 1.0]], [6, [0.15, 0.05, 1.12]]], grade="sepia(0.35) contrast(1.08) saturate(0.8)"),
    ch("sam", 900, 600, s=0.56, t=0.2, hold="paper", mood="worry", look=-0.3, move=[[0.4, 0], [3.6, -480]], flip=True),
    ch("holmes", 1520, 600, s=0.6, t="h", look=-0.5, arm=[["h", 99]]),
    txt("h", "집주인", 1520, 250, size=50, color=CREAM, box="rgba(20,12,6,0.72)"),
], {"cue": {"h": "집주인"}})

# 같은 간판 자리 — 주인 이름표만 뒤집힘 (매치 컷)
put("o_evict2", "매치 컷", "45", [
    sign(0, 960, 250, "BEN FRANKLIN", w=1150, h=230, bg="#c8302a", fg="#f6ecd0"),
    sign(0.2, 960, 470, "주인  샘 월튼", to="주인  집주인 아들", flip="g", w=760, h=130, bg="#f6ecd0", fg=INK, bg2="#2a211c", fg2="#f2c14e", font="sans"),
    ch("sam", 330, 640, s=0.5, t=0.1, look=0.4, mood="idle", moods=[["x", "worry"]]),
    ch("holmes", 1600, 640, s=0.54, t="x", look=-0.4, arm=[["x", 99]]),
    tag("r", "6개 주 1등", 760, 720, w=400, h=160, size=66),
    stamp("x", "연장 거절", 1180, 720, size=72),
], {"cue": {"r": "1등을", "x": "연장해", "g": "아들에게"}})

# 2026 흰 바탕 — 680조 원 → 한국 사람 1명당 약 1,300만 원
RANK = next(c for c, _, kw in S if kw["k"] == "o_rank")
assert "680조" in RANK and "1,300만" in RANK
put("o_rank", "초근접(숫자)", "now", [
    depth("wt_waltons_510_2020", BAND, [[0, [0.0, 0.0, 1.04]], [11, [0.05, -0.04, 1.2]]], grade="brightness(0.42) saturate(0.6) contrast(1.1)"),
    txt(0.1, "세계에서 돈이 제일 많은 가문", 960, 170, size=60, color="#f3efe6"),
    num(0.5, "680조 원", 960, 400, size=250, plain=True),
    I("gr_people", "m", x=960, y=640, n=11, gap=120, s=0.42, go=0, **N),
    txt("p", "한국 사람 1명당 약 1,300만 원", 960, 800, size=60, color="#ffd27a"),
], {"cue": {"p": "1,300만", "m": "재산은"}, "sfx": [{"type": "m_cash", "cue": "m", "gain": 0.5}]}, bg=None, dark=True)

# 1998~2006 한국 매장 — 간판이 '월마트' → '이마트' 로 (16개)
put("o_korea", "중간", "kr", [
    sign(0, 960, 260, "월마트", to="이마트", flip="e", w=900, h=210, bg="#1f4fb3", fg="#ffffff", bg2="#f2c14e", fg2="#2a211c", font="sans"),
    txt("k", "한국", 960, 470, size=96, color=INK),
    *[sign(0.1 + i * 0.05, 330 + (i % 8) * 180, 640 + (i // 8) * 90, "월마트", to="이마트", flip="e", w=160, h=64, bg="#1f4fb3", fg="#ffffff",
           bg2="#f2c14e", fg2="#2a211c", font="sans") for i in range(16)],
    txt("s", "매장 16개 전부", 960, 820, size=56, color=INK),
    stamp("y", "8년", 1580, 470, size=80),
], {"cue": {"k": "한국입니다", "y": "8년을", "s": "16개를", "e": "이마트에"}}, bg="mart")

# 질문 — 1937 문 닫은 가게 금전등록기 (실제 사진) 옆에 질문
put("o_q", "분할", "45", [
    pr(0, "wt_closed_register1937", 520, 430, 760, rot=-0.02),
    txt(0.2, "가게를 뺏기고,", 1380, 250, size=62, color=INK),
    txt(0.6, "한국에서도 쫓겨난 집안이", 1380, 350, size=62, color=INK),
    txt("q", "어떻게", 1380, 500, size=96, color=RED),
    txt("q", "세계 1위 부자가 됐을까?", 1380, 620, size=72, color=INK),
], {"cue": {"q": "어떻게"}})

# 지금 한국: 상가 계약서 + 상속세
put("o_me", "삽입(서류)", "now", [
    lease(0, 640, 430, 1060, [
        {"s": "상가건물 임대차 계약서", "t": 0.1},
        {"s": "임대료  월 ___ 만 원", "t": 0.3},
        {"s": "계약 기간  ____년", "t": 0.5},
        {"s": "계약 갱신  (임차인 요구 시)", "t": 0.7, "hl": "c"},
    ], size=50),
    tag("s", "상속세·증여세", 1480, 360, w=560, h=190, size=64, sub="자식에게 물려줄 때", subSize=44),
    ch("kid", 1480, 660, s=0.5, t="s", look=-0.4),
], {"cue": {"c": "계약서와", "s": "상속세가"}}, bg="now")

# ================================================================ 1장 뉴포트 가게 (1945~1950)
put("c1_1945", "걷기", "45", [
    depth("wt_pittsboro_store1939", [{"band": [0.0, 0.5], "d": 0.3}, {"band": [0.45, 1.05], "d": 0.9}],
          [[0, [-0.3, 0.1, 1.0]], [12, [0.3, -0.05, 1.14]]], grade="sepia(0.4) contrast(1.08)"),
    ch("sam", 260, 600, s=0.56, t=0.2, look=0.4, move=[[0.2, 0], [4.5, 520]], mood="happy"),
    txt(0.3, "1945년", 1500, 210, size=72, color=CREAM, box="rgba(20,12,6,0.72)"),
    stamp("a", "27살", 1500, 360, size=70),
    I("mint_mtag", "k", s="장인에게 빌린 돈", x=1480, y=560, w=520, h=150, rot=0.05, size=52, enter="slap", **N),
    sign("f", 1300, 760, "BEN FRANKLIN", w=640, h=120, bg="#c8302a", fg="#f6ecd0"),
], {"cue": {"a": "스물일곱", "k": "장인에게", "f": "벤"}})

put("c1_cheap", "실사", "45", [
    raw("wt_truck1943", zoom=[1.0, 1.14], grade="sepia(0.3) contrast(1.1)"),
    txt("d", "도매상에서 직접", 520, 200, size=66, color=CREAM, box="rgba(20,12,6,0.72)"),
    txt("s", "남보다 싸게", 1420, 200, size=66, color=GOLD, box="rgba(20,12,6,0.72)"),
    txt("m", "마진 ↓  ×  더 많이 팔기", 960, 760, size=64, color=CREAM, box="rgba(20,12,6,0.78)"),
], {"cue": {"d": "도매상을", "s": "싸게", "m": "마진을"}, "sfx": [{"type": "m_amb", "cue": "d", "gain": 0.2}]})

SALES = next(c for c, _, kw in S if kw["k"] == "c1_sales")
assert "7만 2천" in SALES and "25만" in SALES and 250_000 / 72_000 > 3
put("c1_sales", "초근접(금전등록기)", "45", [
    reg(0, 960, 430, 72000, 250000, go="u", w=900, dur=2.2, label="1년 매출", labelSize=58, drawer="x"),
    tag("x", "세 배가 넘음", 1600, 250, w=420, h=160, size=62),
], {"cue": {"u": "5년째엔", "x": "배가"}, "sfx": [{"type": "m_cash", "cue": "x", "gain": 0.6}]})

LEASE = [{"s": "LEASE  —  NEWPORT, ARK.", "t": 0.1}, {"s": "Term: five (5) years", "t": 0.3}, {"s": "Rent: 5% of sales", "t": 0.5, "hl": "r"}]
put("c1_lease", "문서", "45", [
    lease(0, 960, 420, 1300, LEASE + [{"s": "Renewal: ________", "t": 0.7}], size=58),
], {"cue": {"r": "5%였고"}, "sfx": [{"type": "m_pen", "cue": "r", "gain": 0.4}]})

put("c1_clause", "초근접(빈 칸)", "45", [
    lease(0, 960, 300, 1700, [{k: v for k, v in d.items() if k != "hl"} for d in LEASE[1:]] + [{"s": "( 갱신 조항 없음 )", "t": 0.05, "empty": True}], size=76, circle="o", rot=0.0),
], {"cue": {"o": "없었습니다"}, "sfx": [{"type": "m_stamp", "cue": "o", "gain": 0.5}]}, drift=0.08)

put("c1_out", "중간", "45", [
    pr(0, "wt_woolworth1941", 420, 400, 560, rot=-0.03),
    ch("holmes", 1060, 640, s=0.6, t="j", look=0.3, arm=[["m", 99]], hold="paper"),
    stamp("y", "1950", 1650, 200, size=70),
    txt("j", "집주인 = 동네 백화점 주인", 1180, 200, size=52, color=INK),
    num("m", "$50,000", 1600, 470, size=150, color=GREEN, plain=True),
    txt("f", "\"공정한 값\" — 샘 월튼", 1600, 680, size=50, color=INK),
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
    tag("g", "계약갱신요구권", 960, 590, w=640, h=160, size=70, rot=-0.02),
    num("y", "10년", 1600, 640, size=170, color=GREEN, plain=True),
    ch("kid", 330, 640, s=0.5, t=0.4, look=0.4, mood="happy"),
], {"cue": {"l": "임대차보호법에는", "g": "계약갱신요구권", "y": "10년까지는"}}, bg="now")

put("c1_kr2", "데이터", "now", [
    I("gr_bars", 0.1, x=640, y=480, w=860, h=460, vmax=10.5, bars=[
        {"v": 5, "label": "샘 월튼 (1945~50)", "val": "5년", "c": RED, "t": 0.1}, {"v": 10, "label": "지금 한국이라면", "val": "10년", "c": GREEN, "t": 0.8}], **N),
    txt(0.2, "갱신 요구는 언제?", 1450, 240, size=58, color=INK),
    txt("q", "계약 끝나기", 1450, 380, size=56, color=INK),
    txt("q", "6개월 전 ~ 1개월 전", 1450, 470, size=70, color=RED),
    txt("p", "(월세 3달 치 넘게 밀리면 예외)", 1450, 620, size=46, color="#5a5a50"),
], {"cue": {"q": "6개월", "p": "석"}}, bg="now")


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

MUSN = {"o_evict": "lost", "o_rank": "now", "o_korea": "seoul", "o_q": "stop", "o_me": "now", "c1_1945": "store", "c1_clause": "stop", "c1_out": "lost",
        "c1_kr": "now", "c2_self": "road", "c2_sat": "now", "c3_1998": "seoul", "c3_count": "tense", "c3_sign": "stop", "c3_even": "tense",
        "c4_turn": "kitchen", "c4_kr": "now", "e_now": "now", "e_bush": "stop", "e_bob": "road", "e_answer": "answer", "e_q": "outro"}
AMB: dict = {"o_evict": ("street", 0.12), "o_korea": ("market", 0.12)}
HOOKS: set = {"c1_lost", "c2_town", "c4_kr3"}
