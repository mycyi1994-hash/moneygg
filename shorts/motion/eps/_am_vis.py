"""AI 중산층 편 화면 (비트 이름 = _am_script.S 의 k). 좌표 = 패널(가운데 960, 440 · 1920×880, 아래 자막 띠). 1판 2026-12-21.

설계표 = scratchpad/aimid/shots.md. 이 편의 판 (web/scenes/paper_am.js):
  꿰는 소품 = '소득 빌딩'(10층 = 소득 10칸, 층마다 불이 켜지고 꺼짐). 세트: 밤 도시(오픈·1장 앞) · 로비 계단(신입) · 1950~60년대 옛 영상·지면(반론·바닥) ·
  훈련 교실(대응) · 새벽 옥상(전망) · 밤 책상(끝). 2026 = 청록 형광, 1955~62 = 은염 흑백, 대응 = 오후 빛, 전망 = 새벽.
정점 = b_1955(앞 6초 숨: 옛 영상 + 타자실 소리) → b_page(보고서 7쪽 진짜 지면) → 정적 1.5초 → b_now 쾅(매치 컷: 2026 빌딩 가운데 층이 꺼짐).
살아 있는 인물(재시·브리뇰프슨·오터)은 캐릭터·말풍선 없음. 케네디 육성은 권리 확인 못 해 원문 카드 + 1962 공문서집 지면.
"""
from __future__ import annotations

from ._kit import I
from ._items import V
from ._am_script import S
from ._am_assets import HAVE

VIS: dict = {}
SHOT: dict = {}
N = {"in": "none"}
CEN = dict(x=960, y=440)
FULL = dict(x=960, y=440, w=2040, h=1180)
CY, WARM, RED, GREEN, LIGHT, INK = "#7ff3ff", "#ffe9b8", "#ff5a52", "#6ff0a8", "#eefbff", "#10181a"
CAP = {kw["k"]: cap for cap, _, kw in S}
ERA: dict = {}
BOX = "rgba(4,20,26,0.82)"
GRADE = {"now": "now", "old": None, "warm": "warm", "dawn": "dawn"}
AIR = {"now": ("data", 0.0), "old": ("dust", 0.6), "warm": ("dust", 0.8), "dawn": ("dust", 0.3)}
FILMG = "grayscale(1) contrast(1.1) brightness(0.92)"


def put(k: str, shot: str, era: str, items: list, kw: dict | None = None, bg: str | None = None, board=None, **vk) -> None:
    assert k in CAP, k
    its = ([I("am_bg", 0, kind=bg, board=board or [], **CEN, z=-3, **N)] if bg else []) + items
    vk.setdefault("dark", True)
    vk.setdefault("drift", 0.05)
    VIS[k] = {"vis": V(its, **vk), "kw": kw or {}}
    SHOT[k] = shot
    ERA[k] = era


def txt(t, s, x, y, size=52, **kw):
    kw.setdefault("raw", True)
    return I("text", t, s=s, x=x, y=y, size=size, font=kw.pop("font", "sans"), color=kw.pop("color", LIGHT), **kw)


def num(t, s, x, y, size=150, **kw):
    kw.setdefault("raw", True)
    return I("text", t, s=s, x=x, y=y, size=size, font="serif", color=kw.pop("color", WARM), enter=kw.pop("enter", "pop"), **kw)


def film(clip, **kw):
    kw.setdefault("zoom", [1.02, 1.1])
    kw.setdefault("vig", 0.45)
    kw.setdefault("grainA", 0.08)
    kw.setdefault("grade", FILMG)
    return I("mint_raw", kw.pop("t", 0), clip=clip, **{**FULL, **kw}, **{"in": kw.pop("enter", "none")})


def photo(name, **kw):
    kw.setdefault("zoom", [1.03, 1.12])
    kw.setdefault("vig", 0.4)
    kw.setdefault("grainA", 0.06)
    kw.setdefault("grade", "contrast(1.05)")
    return I("mint_raw", kw.pop("t", 0), img=name, **{**FULL, **kw}, **N)


def dual(t, en, hl, x=960, y=360, w=1500, head="", **kw):
    """원문 카드 한 줄 (영어 + 형광펜, 해석은 자막이 맡음)."""
    return I("gr_dual", t, x=x, y=y, w=w, lines=[{"en": en, "ko": "", "t": t, "hl": hl}], size=kw.pop("size", 58), paper=True, head=head, **{**N, **kw})


def tower(t=0, **kw):
    kw.setdefault("x", 960)
    kw.setdefault("y", 470)
    return I("am_tower", t, **{**N, **kw})


def ch(who, x, y=600, s=0.5, t=0.15, **kw):
    s, y = round(s * 0.8, 3), y - 140
    kw.setdefault("legs", 1)
    return I("gr_char", t, who=who, x=x, y=y, s=s, **{**N, **kw})


def sfx(kind, c, gain=0.3):
    return {"type": kind, "cue": c, "gain": gain} if isinstance(c, str) else {"type": kind, "t": c, "gain": gain}


ALL = [8] * 10                                                          # 층마다 창 8개


def lit(*rows):
    return [[t, list(r)] for t, r in rows]


# ================================================================ 오픈 — 밤의 소득 빌딩
put("o_youth", "전경(빌딩)", "now", [
    tower(0, lit=lit((0, ALL), ("a", [8, 8, 3, 3, 8, 8, 8, 8, 8, 8])), fh=62, w=700, x=820, y=460,
          ends=["소득 아래", "소득 위"],
          hi=[{"f": [1, 2, 3], "t": "a", "out": "b", "c": RED, "s": "청년 28만 5천 개 ↓", "side": "right"},
              {"f": [6, 7], "t": "b", "c": GREEN, "s": "50대 23만 개 ↑", "side": "right"}]),
], {"cue": {"a": "28만", "b": "50대"}, "amb": ("openoffice", 0.1), "sfx": [sfx("m_sub", "a", 0.4)]}, bg="night", group="tower")

put("o_bok", "중간(층 확대)", "now", [
    tower(0, lit=lit((0, [8, 8, 3, 3, 8, 8, 8, 8, 8, 8])), fh=62, w=700, x=820, y=460, zoom=[[0, 1.0, 5.5], ["a", 1.12, 3]],
          hi=[{"f": [2, 3], "t": "a", "out": "b", "c": RED, "s": "줄어든 자리의 94%", "side": "right"},
              {"f": [6, 7], "t": "b", "c": GREEN, "s": "17만 3천 개 ↑", "side": "right"}]),
], {"cue": {"a": "94%가", "b": "17만"}}, bg="night", group="tower")

put("o_q", "근접(질문)", "now", [
    tower(0, lit=lit((0, [8, 8, 3, 3, 8, 8, 8, 8, 8, 8]), ("q", [8, 7, 3, 2, 4, 4, 6, 8, 8, 8])), fh=62, w=820, x=600, y=470),
    txt(0.3, "중산층은 왜 얇아지나", 1400, 170, size=64, color=WARM, plate=BOX),
    txt("w", "1  왜 가운데가 비나", 1400, 380, size=54, color=LIGHT),
    txt("h", "2  어떻게 해야 하나", 1400, 500, size=54, color=LIGHT),
    txt("f", "3  앞으로 10년", 1400, 620, size=54, color=LIGHT),
], {"cue": {"q": "얇아지고", "w": "가운데가", "h": "어떻게", "f": "앞으로"}}, bg="night", trans="dissolve")

# ================================================================ 1장 — 월급 몫 (2026 책상)
put("w_bls", "삽입(봉투)", "now", [
    film("am_mill_1953", z=2, out="p"),
    I("am_env", 0, x=960, y=470, share=[[0, 100], ["s", 61]], labels=[[0, "100달러"], ["s", "60달러 넘게"]], **N),
    txt("p", "1947년부터 · 일한 사람 몫", 960, 140, size=54, color=CY, plate=BOX),
    txt("s", "전쟁 뒤 60~66%", 960, 790, size=56, color=WARM, plate=BOX),
], {"cue": {"p": "1947년부터", "s": "60%에서"}, "amb": ("openoffice", 0.08), "cam": [("p", 960, 440, 1.0), ("p", 960, 460, 1.07, 7.0)]},
    bg="desk", group="env")

put("w_now", "중간(봉투 줄어듦)", "now", [
    I("am_env", 0, x=960, y=470, share=[[0, 61], ["a", 52.7]], labels=[[0, "60달러 넘게"], ["a", "52.7달러"]], rise=False, **N),
    txt("a", "2026년 3분기 · 1947년 이래 가장 낮음", 960, 140, size=54, color=RED, plate=BOX),
    txt("d", "53달러가 안 됨", 960, 790, size=60, color=WARM, plate=BOX),
], {"cue": {"a": "52.7%로,", "d": "100달러를"}, "sfx": [sfx("m_sub", "a", 0.5)]}, bg="desk", group="env")

# ================================================================ 1장 — 첫 계단 (로비)
STEPS = ["신입", "2~3년", "대리", "과장", "부장"]
put("w_rung", "전경(로비 계단)", "now", [
    I("am_stairs", 0, x=960, y=600, n=5, sh=90, labels=STEPS, **N),
    ch("am_young", 230, 680, s=0.42, look=0.4, move=[[0, -200], [1.6, 0]]),
    txt("s", "매달 350만~500만 명 · 월급 기록", 960, 120, size=54, color=CY, plate=BOX),
], {"cue": {"s": "350만에서"}, "amb": ("openoffice", 0.1), "cam": [(1.6, 900, 470, 1.1, 9.0)]}, bg="lobby", group="stairs")

put("w_19", "중간(빈 첫 칸)", "now", [
    I("am_stairs", 0, x=960, y=600, n=5, sh=90, labels=STEPS, gone=[["a", 0]], glow=[["b", 3]], rise=False, **N),
    ch("am_young", 230, 680, s=0.42, look=0.4, rise=False, moods=[["a", "worry"]]),
    ch("am_vet", 1437, 300, s=0.36, look=-0.3, t="b"),
    num("a", "19% 적음", 560, 160, size=120, color=RED, plate=BOX),
    txt("b", "경력자는 줄지 않음", 1420, 760, size=54, color=GREEN, plate=BOX),
], {"cue": {"a": "19%", "b": "경력자는"}, "sfx": [sfx("v_hit", "a", 0.4)]}, bg="lobby", group="stairs")

put("w_amzn", "실사(사무실)", "old", [
    film("am_drafting_1949", zoom=[1.04, 1.14]),
    txt(0.3, "2025년 6월 · 사내 편지", 960, 130, size=54, color=LIGHT, plate=BOX),
    num("a", "1만 4천", 620, 700, size=130, plate=BOX),
    num("b", "+1만 6천", 1300, 700, size=130, color=RED, plate=BOX),
], {"cue": {"a": "1만", "b": "올해"}, "amb": ("typingpool", 0.1)})

put("w_jassy", "초근접(원문)", "now", [
    dual(0.2, "\u201cNot right now at least.\u201d", [0, 27], y=520, head="보도: 아마존 실적 발표 (2025)", size=76),
], {"sfx": [sfx("v_tape", 0.2, 0.25)]}, bg="desk")

put("w_step", "전경(계단 다시)", "now", [
    I("am_stairs", 0, x=960, y=600, n=5, sh=90, labels=STEPS, gone=[[0, 0]], glow=[[0, 3]], **N),
    ch("am_young", 230, 680, s=0.42, look=0.5, mood="worry", move=[[0.5, 0], [1.6, 90], [2.4, 40]], arm=[[1.6, 3.0]]),
    ch("am_vet", 1437, 300, s=0.36, look=-0.3, hold="pencil", rise=False),
    txt("e", "맨 아래 칸이 없으면", 760, 150, size=58, color=WARM, plate=BOX),
], {"cue": {"e": "결국"}, "amb": ("openoffice", 0.1)}, bg="lobby", group="stairs")

# ================================================================ 1장 — 가운데 칸 (다시 빌딩)
put("w_cea", "중간(10칸)", "now", [
    tower(0, lit=lit((0, ALL)), fh=64, w=700, x=700, y=470, zoom=[[0, 1, 5.5], ["d", 1.1, 4]], ends=["1칸", "10칸"],
          hi=[{"f": [3, 4], "t": "d", "c": RED, "s": "AI 노출 최대", "side": "right"}]),
    txt(0.3, "백악관 경제자문위원회 2024", 1500, 130, size=50, color=CY, plate=BOX),
], {"cue": {"d": "셋째와"}, "amb": ("openoffice", 0.08)}, bg="night", group="tower2")

put("w_kdi", "실사(자동 기계)", "old", [
    film("am_spin_1953", zoom=[1.02, 1.12]),
    txt(0.2, "문제는 비용", 960, 120, size=64, color=WARM, plate=BOX),
    txt("c", "KDI · 단순 노무는 기계로 바꿀 이유가 작음", 960, 760, size=54, color=LIGHT, plate=BOX),
], {"cue": {"c": "임금이"}, "amb": ("autoline", 0.1)})

put("w_bok", "근접(100명)", "now", [
    I("am_dots", 0, x=960, y=470, n=100, cols=20, ps=46, gap=78, paint=[{"t": "r", "a": 0, "b": 27, "c": RED}],
      tags=[{"t": "r", "s": "27명 · 대체되거나 소득이 줄 수 있음", "y": -250, "c": RED}], **N),
    txt("o", "사무직 대다수가 부정적 영향", 960, 790, size=54, color=WARM, plate=BOX),
], {"cue": {"r": "27%가", "o": "사무직"}}, bg="night")

put("w_kr", "분할(한국 통계)", "now", [
    I("am_dots", 0, x=560, y=430, n=10, cols=5, ps=110, gap=150, paint=[{"t": "a", "a": 0, "b": 4, "c": RED, "step": 0.15}],
      tags=[{"t": 0.3, "s": "가운데 3분위 10명", "y": -260, "c": CY}], **N),
    txt("a", "4명 가까이 · 1년 뒤 소득 줄어듦", 560, 720, size=50, color=RED, plate=BOX),
    num("b", "81.5%", 1420, 420, size=170),
    txt("b", "늘어난 순자산 중 상위 20%에게", 1420, 610, size=50, color=WARM, plate=BOX),
], {"cue": {"a": "4명", "b": "81.5%가"}, "sfx": [sfx("m_coins", "b", 0.3)]}, bg="night")

# ================================================================ 1장 — 반론: 1962 (진짜 지면)
put("w_jfk", "실사(기계)", "old", [
    film("am_punch_1956", zoom=[1.02, 1.1]),
    txt(0.3, "1962년 2월 14일 · 대통령 기자회견 기록", 960, 130, size=52, color=LIGHT, plate=BOX),
    num("n", "해마다 180만 명", 960, 640, size=110, plate=BOX),
], {"cue": {"n": "180만"}, "amb": ("pressconf", 0.12), "cam": [(0.0, 960, 440, 1.0), ("n", 960, 380, 1.12, 2.0)]})

put("w_answer", "원문 카드", "old", [
    photo("am_ppp1962_p195", zoom=[1.18, 1.22], fx=0.5, fy=0.35, grade="grayscale(1) contrast(1.15) brightness(0.45)"),
    dual(0, "\u201cI regard it as the major domestic challenge, really, of the sixties\u2026\u201d", [10, 41], y=360, head="케네디 · 1962-02-14 기자회견", size=60),
    txt("x", "대량 실업은 오지 않음", 960, 760, size=58, color=WARM, plate=BOX),
], {"cue": {"x": "대량"}, "amb": ("pressconf", 0.1)})

put("w_pew", "전경(빌딩 가운데가 빔)", "now", [
    film("am_detroit_1965", z=2, out="m"),
    tower(0, lit=lit((0, [8, 8, 8, 8, 8, 8, 8, 8, 8, 8]), ("m", [8, 8, 8, 6, 5, 5, 6, 8, 8, 8])), fh=62, w=760, x=760, y=470,
          hi=[{"f": [4, 5, 6], "t": "m", "c": CY, "s": "중간소득 61% → 51%", "side": "right"}]),
    txt(0.3, "미국 성인 · 1971 → 2023 (퓨 리서치)", 960, 110, size=50, color=LIGHT, plate=BOX),
], {"cue": {"m": "1971년"}, "amb": ("openoffice", 0.08)}, bg="night", group="pew", trans="dissolve")

put("w_split", "중간(세 띠)", "now", [
    I("am_bands", 0, x=1000, y=440, w=1000, vmax=65, vals=[[0, [11, 61, 27]], ["u", [19, 51, 27]], ["d", [19, 51, 30]]],
      names=["고소득층", "중간소득층", "저소득층"], **N),
], {"cue": {"u": "고소득층은", "d": "저소득층은"}}, bg="night", group="pew")

put("w_fair", "근접(저울)", "now", [
    I("am_scale", 0, x=960, y=360, l="AI", r="원래 있던 변화", tilt=[[0, 0.6], ["b", 0.1]], **N),
    txt(0.2, "다 AI 탓일까", 960, 110, size=60, color=WARM, plate=BOX),
    txt("n", "국회예산정책처 · 인과 단정 어려움", 960, 720, size=50, color=LIGHT, plate=BOX),
    txt("b", "한국은행 · 속도를 더한 요인", 960, 800, size=50, color=CY, plate=BOX),
], {"cue": {"n": "국회예산정책처는", "b": "한국은행도"}}, bg="desk")

# ================================================================ 바닥 — 1955 (정점)
put("b_1955", "실사(숨 → 표지)", "old", [
    film("am_can_1956", zoom=[1.02, 1.12]),
    photo("am_jec1955_cover", t="r", zoom=[1.0, 1.1], fx=0.5, fy=0.3, grade="grayscale(1) contrast(1.15)"),
    txt("r", "1955년 11월 · 미국 의회 소위원회 보고서", 960, 130, size=52, color=LIGHT, plate=BOX),
    txt("p", "소위원장 라이트 패트먼", 960, 780, size=54, color=WARM, plate=BOX),
], {"cue": {"r": "1955년", "p": "라이트"}, "amb": ("autoline", 0.14)}, trans="dissolve")

put("b_page", "초근접(7쪽 지면)", "old", [
    photo("am_jec1955_p7", zoom=[1.05, 1.2], fx=0.5, fy=0.45, grade="grayscale(1) contrast(1.2)"),
    txt(0.2, "보고서 7쪽", 300, 110, size=50, color=LIGHT, plate=BOX),
    txt("k", "영향을 크게 받지 않을 것", 960, 790, size=60, color=WARM, plate=BOX),
], {"cue": {"k": "자동화의"}, "cam": [(0.0, 960, 440, 1.0), (0.5, 960, 470, 1.15, 6.0)]})

put("b_now", "매치 컷(쾅)", "now", [
    tower(0, lit=lit((0, ALL), (0.2, [8, 8, 8, 2, 1, 1, 2, 8, 8, 8])), fh=62, w=760, x=760, y=470,
          hi=[{"f": [4, 5, 6], "t": 0.6, "c": RED, "s": "사무원 · 금융 · 판매", "side": "right"}]),
    txt("y", "70년 뒤 · AI 노출 1순위", 1460, 130, size=54, color=RED, plate=BOX),
], {"cue": {"y": "70년"}, "sfx": [sfx("m_sub", 0.0, 0.8), sfx("v_hit", 0.0, 0.5)], "amb": ("openoffice", 0.1)}, bg="night", trans="cut")

# ================================================================ 2장 — 그럼 어떻게 (훈련 교실, 오후 빛)
put("t_cure", "원문 카드(처방)", "old", [
    film("am_trade_1959", zoom=[1.02, 1.1]),
    dual("c", "\u201c\u2026assist in his retraining, or his relocation if necessary.\u201d", [10, 33], y=200, head="1955 소위원회 보고서 VIII절", size=58),
], {"cue": {"c": "산업과"}, "amb": ("classroom", 0.08)}, trans="dissolve")

put("t_gs", "중간(교실 칠판)", "warm", [
    film("am_jobcenter_1944", z=2, out="g"),
    ch("am_vet", 420, 620, s=0.44, look=0.3, mood="worry"),
    I("am_bands", 0, x=1180, y=520, w=640, vmax=100, names=["실직 안 함", "기술 때문에 실직"], cols=["#9fe0c0", "#ff8a7a"],
      vals=[[0, [0, 0]], ["g", [100, 90]]], lab=[{"t": "g", "s": "기준"}, {"t": "g", "s": "약 10%p 덜"}], **N),
    txt("g", "10년간 실질소득 약 10%p 덜 늘어남 (보도)", 1180, 760, size=46, color=WARM, plate=BOX),
], {"cue": {"g": "실질소득은"}, "amb": ("classroom", 0.1)}, bg="class", group="class",
    board=[{"t": 0.1, "s": "실직 뒤 10년", "size": 88}])

put("t_train", "근접(훈련 받은 선)", "warm", [
    ch("am_vet", 420, 620, s=0.44, look=0.3, mood="idle", hold="pencil", rise=False),
    num("w", "+2%p", 1180, 360, size=140, color=GREEN, plate=BOX),
    txt("w", "3년 안에 훈련 · 10년 임금", 1180, 500, size=50, color=LIGHT, plate=BOX),
    num("u", "-10%p", 1180, 680, size=120, color=GREEN, plate=BOX),
    txt("u", "다시 실업자가 될 확률", 1180, 800, size=46, color=LIGHT, plate=BOX),
], {"cue": {"w": "2%포인트", "u": "다시"}, "amb": ("classroom", 0.1)}, bg="class", group="class",
    board=[{"t": -1, "s": "실직 뒤 10년", "size": 88}])

put("t_stan", "분할(대신 / 돕는)", "warm", [
    txt(0.2, "AI가 일을 대신하는 직업", 560, 330, size=50, color=RED, plate=BOX),
    I("am_stairs", 0, x=520, y=600, n=3, sw=200, sh=90, labels=["신입", "", ""], gone=[[0.6, 0]], **N),
    txt("h", "AI가 사람을 돕는 직업", 1360, 330, size=50, color=GREEN, plate=BOX),
    ch("am_vet", 1300, 640, s=0.4, look=0.4, t="h", hold="paper"),
    ch("am_young", 1560, 660, s=0.38, look=-0.4, t="h", flip=True),
    txt("k", "고용 그대로이거나 늘어남", 1400, 800, size=48, color=GREEN, plate=BOX),
], {"cue": {"h": "돕는", "k": "그대로거나"}, "amb": ("classroom", 0.08)}, bg="class",
    board=[{"t": 0.2, "s": "스탠퍼드 연구진 · 2025"}])

put("t_bok24", "근접(100명 둘로)", "warm", [
    I("am_dots", 0, x=960, y=470, n=100, cols=20, ps=46, gap=78,
      paint=[{"t": 0.3, "a": 0, "b": 24, "c": GREEN}, {"t": "r", "a": 73, "b": 100, "c": RED}],
      tags=[{"t": 0.5, "s": "24명 · AI 덕을 볼 수 있는 쪽", "y": -230, "c": GREEN}, {"t": "r", "s": "27명 · 대체 위험", "y": 250, "c": RED}], **N),
], {"cue": {"r": "27%와"}}, bg="class", board=[{"t": 0.1, "s": "한국은행 · 한국 근로자 100명"}])

put("t_use", "삽입(노트북)", "now", [
    I("am_laptop", 0, x=960, y=420, w=1150, h=560,
      bars=[{"s": "일에 AI를 쓰는 직장인", "v": 66.5, "val": "66.5%", "t": 0.2}, {"s": "핵심 업무까지", "v": 18, "val": "아직 얕음", "t": "c", "c": "#ffb38a"}], **N),
    txt("v", "다음 단계: 내 일에 맞게 쓰고 · 결과를 검증", 960, 800, size=48, color=WARM, plate=BOX, depth=0),
], {"cue": {"c": "핵심", "v": "검증하는"}, "amb": ("openoffice", 0.08), "cam": [(0.3, 960, 400, 1.08, 11.0)]}, bg="desk")

put("t_firm", "전경(교실 한 책상)", "warm", [
    ch("am_vet", 760, 640, s=0.44, look=0.4, hold="paper", talk=[[1.0, 3.0]], arm=[[1.0, 2.5]]),
    ch("am_young", 1160, 660, s=0.4, look=-0.4, flip=True, hold="pencil"),
    txt(0.3, "많은 회사가 한꺼번에 신입 일을 자동화하면", 960, 820, size=46, color=LIGHT, plate=BOX, out="p"),
    txt("p", "몇 년 뒤 숙련된 사람이 모자람", 960, 820, size=50, color=RED, plate=BOX, out="g"),
    txt("g", "채용 보조금 → 경력 형성 지원금", 960, 820, size=50, color=GREEN, plate=BOX),
], {"cue": {"p": "몇", "g": "그래서"}, "amb": ("classroom", 0.1)}, bg="class", group="class2",
    board=[{"t": 0.2, "s": "경력 사다리 다시 짓기"}, {"t": "g", "s": "청년의 AI + 경력자의 경험"}])

# ================================================================ 3장 — 앞으로 10년 (새벽 옥상)
put("n_kdi", "중간(새벽 옥상)", "dawn", [
    tower(0, lit=lit((0, [8, 8, 8, 5, 4, 4, 5, 8, 8, 8])), fh=56, w=640, x=620, y=470),
    ch("am_young", 210, 700, s=0.36, look=0.5, mood="worry", rise=False, move=[[0, -120], [2.0, 0]]),
    txt(0.3, "KDI · 2026년 7월", 1420, 130, size=50, color=LIGHT, plate=BOX),
    num("a", "1.4%", 1220, 400, size=140, color=LIGHT, plate=BOX),
    num("b", "→ 8.1%", 1480, 600, size=140, color=WARM, plate=BOX),
    txt("b", "AI로 바꾸는 게 돈이 되는 일자리 · 10년 뒤", 1400, 790, size=44, color=LIGHT, plate=BOX),
], {"cue": {"a": "1.4%인데,", "b": "8.1%로"}, "hero": True}, bg="dawn", group="dawn", trans="dissolve")

put("n_256", "근접(압박 층)", "dawn", [
    tower(0, lit=lit((0, [8, 8, 8, 5, 4, 4, 5, 8, 8, 8]), ("a", [8, 8, 8, 4, 3, 3, 4, 7, 7, 8])), fh=56, w=640, x=620, y=470,
          hi=[{"f": [4, 5, 6, 7, 8], "t": "p", "c": "#ffb38a", "s": "전문가 · 사무 · 판매", "side": "right"}]),
    num("a", "한 해 약 25만 6천 개", 1380, 150, size=84, color=WARM, plate=BOX),
    txt("r", "AI 들인 회사 · 1인당 매출 약 +20%", 1380, 800, size=46, color=GREEN, plate=BOX),
], {"cue": {"a": "25만", "p": "압박은", "r": "직원"}}, bg="dawn", group="dawn")

put("n_rev", "삽입(반대 숫자)", "dawn", [
    I("am_bands", 0, x=1000, y=440, w=760, vmax=100, names=["비싼 일 임금 상승", "직종 사이 임금 격차"], cols=[WARM, CY],
      vals=[[0, [70, 70]], ["s", [52, 70]], ["g", [52, 62]]], lab=[{"t": "s", "s": "느려짐"}, {"t": "g", "s": "조금 줄거나 그대로"}], **N),
    txt(0.2, "반대로 읽을 숫자", 960, 120, size=56, color=WARM, plate=BOX),
], {"cue": {"s": "비싼", "g": "격차는"}}, bg="dawn")

put("n_mit", "전경(새 층)", "dawn", [
    tower(0, lit=lit((0, [8, 8, 8, 5, 4, 4, 5, 8, 8, 8])), fh=52, w=600, x=760, y=470,
          build=[{"t": "e", "side": "top", "n": 2, "s": "새 일 · 고임금 전문직"}, {"t": "e", "side": "annex", "s": "새 일 · 저임금 서비스"}]),
    film("am_operators_1950", z=2, out="x"),
    txt(0.3, "2018년 미국 일자리 약 60% = 1940년엔 없던 일", 960, 90, size=46, color=LIGHT, plate=BOX, z=3),
], {"cue": {"e": "양쪽", "x": "다만"}}, bg="dawn", group="dawn2")

put("n_autor", "원문 카드", "dawn", [
    dual(0.2, "\u201cAs old work has been erased in the middle, new work has grown on either side.\u201d", [33, 46], y=520, head="데이비드 오터 · MIT (2024)", size=54),
], {}, bg="dawn")

put("n_nabo", "중간(시차)", "dawn", [
    tower(0, lit=lit((0, [8, 8, 8, 5, 4, 4, 5, 8, 8, 8])), fh=56, w=640, x=620, y=470),
    I("am_clock", 0, x=1400, y=380, r=200, sweep=["s", "e"], to=150, **N),
    txt(0.3, "늘어난 몫이 누구에게 갈지 = 사회가 정하는 규칙", 960, 100, size=44, color=LIGHT, plate=BOX, out="s"),
    txt("s", "국회예산정책처 · 시차를 두고 나타날 수 있음", 1380, 690, size=44, color=WARM, plate=BOX),
], {"cue": {"s": "국회예산정책처는", "e": "시차를"}, "amb": ("clock", 0.06)}, bg="dawn")

# ================================================================ 끝 — 첫 빌딩의 한 책상
put("e_time", "근접(책상 시계)", "now", [
    I("am_clock", 0, x=700, y=420, r=250, sweep=["t", "h"], to=220, label="3시간 40분", **N),
    txt(0.3, "청년 일자리 28만 5천 개가 빠진 4년", 1420, 200, size=46, color=LIGHT, plate=BOX),
    num("p", "9.2%", 1420, 440, size=150, color=CY, plate=BOX),
    txt("p", "AI를 쓰는 직장인 · 일하는 시간 줄어듦", 1420, 620, size=44, color=LIGHT, plate=BOX),
], {"cue": {"p": "9.2%", "t": "주", "h": "3시간"}, "amb": ("openoffice", 0.08)}, bg="desk", group="end", trans="dissolve")

put("e_q", "초근접(질문)", "now", [
    I("am_clock", 0, x=700, y=420, r=250, sweep=[0, 0.01], to=220, rise=False, **N),
    photo("am_jec1955_p7", t="r", x=1420, y=380, w=560, h=720, zoom=[1.0, 1.04], fx=0.5, fy=0.45, grade="grayscale(1) contrast(1.15)", vig=0.2),
    txt("q", "지난주 AI가 줄여 준 시간, 어디에 쓰셨나요?", 960, 800, size=56, color=WARM, plate=BOX),
], {"cue": {"r": "1955년", "q": "지난주에"}, "amb": ("clock", 0.06), "cam": [("r", 1180, 400, 1.16, 10.0), ("q", 960, 470, 1.22, 7.0)]},
    bg="desk", group="end")

# ================================================================ 사진·영상 없는 비트: 멈춤 막기 (손에 든 카메라 흔들림)
_PHOTO = ("mint_raw", "gr_depth")
for _k, _v in VIS.items():
    if not any(it.get("type") in _PHOTO for it in _v["vis"]["items"]):
        _v["vis"]["sway"] = 1.0

# ================================================================ 시대 색 · 공기층 (모든 비트)
for k, v in VIS.items():
    its = v["vis"]["items"]
    kind, beam = AIR[ERA[k]]
    its.append(I("gr_air", 0, **CEN, kind=kind, n=60, beam=beam, seed=sum(map(ord, k)) % 97, z=5, depth=0.5, **N))
    if GRADE[ERA[k]]:                                                   # 옛 영상이 먼저 나오는 비트: 시대 색은 영상이 걷힌 뒤부터 (흑백 영상을 물들이지 않음)
        fo = next((it.get("out") for it in its if it.get("type") == "mint_raw" and it.get("clip") and it.get("out")), 0)
        its.append(I("am_grade", fo, **CEN, era=GRADE[ERA[k]], z=9, depth=0, **N))

# ================================================================ 같은 그룹: 뒤 비트가 오면 앞 비트 조각은 비킴
# (paper_kinds V.items 는 그룹의 앞 비트 조각을 계속 그림 → 다시 그리는 판·인물은 바로 넘기고(slotCut), 글은 0.3초에 사라짐)
_REDRAW = {"am_bg", "am_tower", "am_stairs", "am_env", "am_dots", "am_bands", "am_clock", "gr_char", "gr_air", "am_grade", "mint_raw"}
for k, v in VIS.items():
    if v["vis"].get("group"):
        for it in v["vis"]["items"]:
            it["slot"] = "g_" + v["vis"]["group"]
            if it.get("type") in _REDRAW:
                it["slotCut"] = True

# ================================================================ 샷 검사: 같은 종류가 잇달아 나오지 않음
_KEYS = [kw["k"] for _, _, kw in S]
assert set(_KEYS) == set(VIS), set(_KEYS) ^ set(VIS)
_kind = lambda s: s.split("(")[0]                                       # noqa: E731
for a, b in zip(_KEYS, _KEYS[1:]):
    assert _kind(SHOT[a]) != _kind(SHOT[b]), ("같은 샷 종류가 잇달아 나옴", a, b, SHOT[a], SHOT[b])

# 음악 구간 (ammusic: data, rung, office, hope, next, end, stop)
MUSN = {"o_youth": "data", "w_rung": "rung", "w_jfk": "office", "b_1955": "stop", "b_now": "rung", "t_cure": "hope", "n_kdi": "next", "e_time": "end"}
AMB: dict = {k: v["kw"].pop("amb") for k, v in VIS.items() if "amb" in v["kw"]}
HOOKS: set = set()
