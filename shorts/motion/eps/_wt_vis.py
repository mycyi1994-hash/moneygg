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
    txt(0.1, "세계에서 돈이 제일 많은 가문", 960, 170, size=60, color=INK),
    num(0.5, "680조 원", 960, 400, size=250, color=GREEN, plain=True),
    I("gr_people", "p", x=960, y=640, n=11, gap=120, s=0.42, go=0, **N),
    txt("p", "한국 사람 1명당 약 1,300만 원", 960, 800, size=60, color=RED),
], {"cue": {"p": "1,300만", "m": "재산은"}, "sfx": [{"type": "m_cash", "cue": "m", "gain": 0.5}]}, bg="now")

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
