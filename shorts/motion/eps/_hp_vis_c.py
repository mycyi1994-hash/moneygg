"""housing(4편) 화면 셋째 토막 4:05~끝: 5장(강남이 내리고 노원이 올랐다)과 끝. 설계 = docs/편/housing/06_샷표.md 2절, 도우미 = _hp_items · _hp_parts · _hp_parts2 · _hp_parts3.

  c5_gangnam  눈 내린 압구정(숨) → 유리창의 두 종이가 자리를 바꿈      c5_rent   상계동 한 장(그림판 'sanggye') → 돌계단
  c5_first    닫힌 대문 48.2% → 상계동 65.5% → 유리창 막대(그림판 'stall', c5_oksu 9.1초까지 한 장면)
  c5_loan     막대 둘 · 쪽지가 15억 쪽으로      c5_oksu   안 떨어지는 조각 → 다리 → 밤 유리창의 종이 한 장
  c5_tax      25개 구의 벽, 다섯이 꺼짐          e_right   당산철교(숨) → '서울' 종이 → 승강장 → 벽(2022·2025·2026) → 1층 창
  e_gu·e_mean·e_ask  부엌 41초 한 장면(그림판 'kitchen2') → 창 하나 → 벽 → 우주에서 본 서울

시각: 조각·카메라의 숫자는 그 그림이 시작한 때부터, 낱말(cue)은 말을 따라감. pic 을 옮긴 비트는 표의 숫자에서 그만큼 뺌.
소리: 넘김·종이·딸깍만 여기(비트 sfx). 음악·음량·장소 소리는 _hp_sound.py.
"""
from __future__ import annotations

from . import _hp_items as H, _hp_parts3 as P3
from ._hp_items import CEN, N, air, put, shade, sky, street, when
from ._hp_parts import HOME, gu_year, lit, win
from ._hp_parts2 import pane, sheet
from ._hp_script import FIRST_HOME
from ._kit import I

VIS: dict = {}
HOOKS: set = {"c5_gangnam", "c5_rent", "c5_first", "c5_loan", "c5_oksu", "c5_tax", "e_right", "e_gu", "e_mean"}
QUIET = {"hook_sfx": False}                                          # 훅 첫머리의 저절로 붙는 쿵을 끔 (소리 칸에 없음)
FADE = {"trans": "dissolve", "trans_fixed": True, "trans_sfx": False}
CUT = {"trans": "cut", "hardcut": True}


SOFTLY = {"enter": "fade", "dur": 0.3, "outIn": "fade"}              # 글·단서는 기울며 붙지 않고 옅게 떠올랐다 옅어짐 (b 토막과 같은 얼굴)


def say(t, s, x, y, size=52, **kw) -> dict:
    return H.say(t, s, x, y, size, **{**SOFTLY, **kw})


def note(t, s, x, y, size=38, **kw) -> dict:
    return H.note(t, s, x, y, size, **{**SOFTLY, **kw})


def big(t, s, x, y, size=200, **kw) -> dict:
    return H.big(t, s, x, y, size, **{"outIn": "fade", **kw})


def _pct(g: str) -> str:
    return f"{round(gu_year()[2026][g]):+d}%"


GANGNAM, NOWON = _pct("강남구"), _pct("노원구")
assert (GANGNAM, NOWON) == ("-3%", "+14%")
FIRST, FIRST_NW = f"{FIRST_HOME['서울']}%", f"{FIRST_HOME['노원구']}%"
REG = "1~11월 등기, 아파트·빌라·오피스텔"


def sfx(t: str, at=0.0, gain=0.3, cue=None, **kw) -> dict:
    return {"type": t, "at": at, "gain": gain, **({"cue": cue} if cue else {}), **kw}


# ================================================================ 5장
# ---- c5_gangnam: 눈 내린 압구정 7.4초(숨 5초) → 유리에 붙은 두 종이
put(VIS, "c5_gangnam", [
    I("gr_depth", 0, img="hp_apgujeong_hy", layers=[], grade="contrast(1.06) saturate(0.9)", **{**CEN, "w": 2040, "h": 1180, **N}),
    I("nxh4_snow", 0, x=960, y=440, w=2040, h=1180, n=160, speed=55, a=0.8, wind=10, seed=7, fin=0.01, depth=0, **N),
    when("2018 강남구 압구정"), air(n=30)],
    {**QUIET, "pic": 0.5, "hook_cue": "say0", "cue": {"say0": "그런데", "gn": "강남구가", "nw": "14%"},
     "cam": [(-1, 900, 470, 1.08, 0.5), (0, 1000, 430, 1.0, 7.4)],
     "sfx": [sfx("m_rip", -0.72, 0.3, "nw"), sfx("m_flip", 0.12, 0.34, "nw")],
     "shots": [{"at": "gn", "items": [
         pane("c5_gangnam"),
         sheet("2026년 1~11월", None, 1010, 436, 420, h=84, ts=44, seed=3),
         sheet("강남구", GANGNAM, 1010, 235, 900, row=True, ts=76, vs=130, seed=1, move=[("nw-0.75", 1010, 660)]),
         sheet("노원구", NOWON, 1010, 640, 900, row=True, ts=76, vs=130, seed=2, move=[("nw-0.75", 1010, 235)], big=("nw", 200)),
         air()]}]},
    **FADE)

# ---- c5_rent: 상계동 한 장, 앞 빌라에서 뒤 아파트로 초점만 옮김 → 돌계단
SY = 540                                                             # 사진 가운데 y (너비 2100 → 높이 1181, 카메라는 위아래 46px 안에서만)
put(VIS, "c5_rent", [
    I("mint_raw", 0, img="hp_cm_sanggye", x=960, y=SY, w=2100, h=1181, zoom=[1, 1], grade="contrast(1.05) saturate(0.95)", vig=0.4, grainA=0.05, **N),
    lit(soft=[(0, "뒤", 7), (4.5, "뒤", 0), (4.5, "앞", 7), (7.5, "앞", 0, 0.8)], band=[500, 575]),
    when("2021 노원구 상계동", out=8.2),
    say("rent", "세 들어 살기", 240, 700, 72, align="left", out="buy"),
    big("buy", "집을 사기", 1180, 212, 100, color="#ffffff", dt=0.25, out=8.2, enter="fade"),
    air()],
    {**QUIET, "pic": 0.5, "cue": {"rent": "세", "buy": "사는", "bok": "한국은행은"},
     "cam": [(-1, 960, SY + 46, 1.0, 0.5), (0, 960, SY - 46, 1.0, 7.0)],
     "shots": [{"at": "bok", "items": [
         street("hp_b_stone_stairs", off=0.75, rate=0.62, crop=(440, 100, 1920, 956), push=0.03),   # 빠르기·네모 = 뒤쪽 학교 표지판·현수막이 안 들어오게
         shade("left", 0.5), when("2013 서울"),
         say(0, "덜 비싼 동네가 더 오른 까닭", 240, 330, 60, align="left", **N),
         note(0, "한국은행 보고서 2026년 9월, 서울 전체", 240, 410, 40, align="left", **N), air()]}]},
    group="sanggye", **FADE)

# ---- c5_first: 닫힌 대문 → 상계동(돌아옴) → 유리창 막대 시작
put(VIS, "c5_first", [
    street("hp_b_gate_closed", off=1.0, rate=0.9, crop=(690, 110, 1920, 821), push=0.0, grade="contrast(1.18) saturate(0.95) brightness(1.14)"),
    shade("left", 0.42, reach=0.34), shade("right", 0.3, reach=0.6), when("2013 서울"),
    big("half", FIRST, 1420, 380, 210), say("half", "태어나 처음 집을 산 사람의 몫", 1420, 540, 50, dt=0.3),
    note(0, REG, 1420, 640, 40, color="#ffffff", **N), air()],
    {**QUIET, "pic": -0.4, "cue": {"half": "절반", "that": "그", "nw": "노원구가", "live": "생존", **P3.CUES["stack_first"]},
     "sfx": [sfx("m_place", 0.02, 0.36, "half"), *P3.SFX["stack_first"]],
     "shots": [
         {"at": "that", "resume": "sanggye", "cam": [(0, 960, SY + 46, 1.0, 5.6)], "items": [
             shade("left", 0.6, reach=0.62), when("2021 노원구 상계동"),
             big("nw", FIRST_NW, 240, 400, 190, align="left", out="live"), say("nw", "노원구", 240, 550, 56, align="left", dt=0.2, out="live"),
             say("live", "기사 말: 생존 매수", 240, 460, 100, align="left", dt=0.4, weight=900),
             note(0, REG, 240, 650, 40, color="#ffffff", align="left", **N)]},
         {"at": "p_first", "group": "stall", "items": [pane("c5_first"), P3.stack_first(), air()]}]},
    **CUT)

# ---- c5_loan: 막대 둘 (붙들기)
put(VIS, "c5_loan", [
    P3.stack_loan(),
    say("y25", "2025년\n10월부터", 942, 330, 44, depth=1, lh=56, out=7.2),
    note("p_four", "한도까지\n빌린 예시", 942, 590, 38, depth=1, lh=50, dt=0.5, out=11.1)],
    {**QUIET, "hold": True, "cue": {"y25": "2025년", **P3.CUES["stack_loan"]}, "sfx": P3.SFX["stack_loan"],
     "cam": [(5.0, 1040, 430, 1.08, 4.2), (9.3, 900, 440, 1.08, 5.5)]})

# ---- c5_oksu: 안 떨어지는 조각(붙들기) → 다리 → 밤 유리창
put(VIS, "c5_oksu", [
    P3.stack_oksu(),
    note(0.9, "보도 속 한 40대", 1680, 200, 40, align="right")],
    {**QUIET, "hold": True, "cue": {"ban": "반포동으로", "mak": "막상", "two": "두", "low": "낮춰도", "plan": "계획을", "now": "지금은", **P3.CUES["stack_oksu"]},
     "sfx": [*P3.SFX["stack_oksu"], sfx("m_pen", 0.0, 0.26, "two", dur=0.35), sfx("m_pen", 0.0, 0.26, "low", dur=0.35)],
     "cam": [(0, 980, 440, 1.14, 9.0)],
     "shots": [
         {"at": "ban", "items": [street("hp_b_river_view", rate=0.6, crop=(1130, 555, 1920, 1012), push=0.0), when("2013 한강"), air()]},
         {"at": "mak", "cam": [(0, 960, 425, 1.14, 6.5)], "items": [
             pane("c5_oksu"),
             sheet("팝니다", "부르는 값", 960, 420, 620, ts=80, vs=100, seed=6, strike=["two", "low"], tilt="plan", quiet=("now-0.5", None)),
             sheet("“지금은 집을 팔 수도, 살 수도 없다”", None, 900, 420, 1230, "now", h=262, ts=74, seed=4, stick="now", foot="보도 속 40대의 말", ty=-24, dim=0),
             air()]}]})

# ---- c5_tax: 25개 구의 벽 한 장면
put(VIS, "c5_tax", [
    win(2026, month=[("aug", "2026-08"), ("aug+0.8", "2026-09"), ("aug+1.6", "2026-10"), ("aug+2.4", "2026-11")], size=64,
        dim=[("seoul", 0.6)], quiet=[("seoul", None, "left", 0.3)]),
    say("tax", "기사들:\n정부 세금\n개편안 영향", 240, 440, 48, align="left", lh=70, out=12.0),
    big("seoul", "서울 평균도 내림세로", 240, 420, 96, color="#ffffff", align="left", enter="fade"),
    note("seoul", "주간 조사 · 2026년 11월 30일", 240, 520, 40, align="left", dt=0.3), air()],
    {**QUIET, "cue": {"aug": "8월부터", "tax": "세금을", "seoul": "서울"},
     "sfx": [sfx("m_click", d, 0.15, "aug", pitch=p) for d, p in ((0.03, 1.1), (0.21, 1.02), (0.86, 1.15), (2.46, 0.98), (2.66, 0.92))],
     "cam": [(-1, 1240, 520, 1.25, 0.5), (3.6, 960, 440, 1.0, 3.2), (7.0, 915, 440, 1.05, 11.0)]},
    **FADE)

# ================================================================ 끝
# ---- e_right: 당산철교(숨) → '서울' 종이 → 승강장 → 세 해의 벽
put(VIS, "e_right", [
    I("mint_raw", 0, img="hp_dangsan_night", x=960, y=647, w=1960, h=1306, zoom=[1, 1], grade="none", vig=0.35, grainA=0.05, **N),
    lit(on_pass={"y": 868, "x0": 0, "x1": 1920, "at": 0.4, "dur": 3.0}), when("2020 당산철교", 0.5), air()],
    {**QUIET, "hook_cue": "pop", "cue": {"pop": "인구가", "once": "한때", "but": "하지만", "any": "어느", "then": "그때그때"},
     "cam": [(-1, 960, 720, 1.0, 0.5), (0, 960, 750, 1.0, 3.7)],
     "sfx": [sfx("m_click", 0.04, 0.14, "any", pitch=1.15), sfx("m_click", 0.04, 0.14, "then", pitch=0.9), sfx("m_click", 5.1, 0.13, "but", pitch=1.0)],
     "shots": [
         {"at": "pop", "camera": "push", "items": [pane("e_right"), sheet("서울", None, 1040, 420, 560, ts=88, notes=[(0, 12)], seed=1), air()]},
         {"at": "once", "items": [street("hp_c_subway_late", crop=(500, 60, 1920, 881), push=0.03), when("2009 서울"), air()]},
         {"at": "but", "group": "wall3", "items": [
             win([[0, 2022], ["any", 2025], ["then", 2026]], size=64, label=(None, 5.1), lit=[(5.1, HOME, 1.0, 0.4)]), air()]}]},
    **FADE)

# ---- e_gu · e_mean · e_ask: 부엌 식탁 한 장면 → 창 하나 → 벽 → 하늘
put(VIS, "e_gu", [P3.kitchen(), P3.memo_gu(), air()],
    {**QUIET, "cue": {**P3.CUES["memo_gu"]}, "sfx": P3.SFX["memo_gu"], "cam": [(1.5, 930, 540, 1.3, 4.0), (6.0, 935, 556, 1.37, 14.5)]},
    group="kitchen2", trans="portal")

put(VIS, "e_mean", [P3.memo_mean()],
    {**QUIET, "hold": True, "cue": {**P3.CUES["memo_mean"]}, "sfx": P3.SFX["memo_mean"],
     "cam": [(1.0, 930, 540, 1.3, 7.4), (8.7, 960, 440, 1.0, 2.8), (12.3, 930, 540, 1.3, 2.0)]})

put(VIS, "e_ask", [P3.memo_ask()],
    {**QUIET, "hold": True, "cue": {"left": "얼마가"}, "sfx": P3.SFX["memo_ask"], "cam": [(0, 960, 440, 1.0, 4.0)],
     "shots": [
         {"at": "left", "trans": "unportal", "group": "wall4", "items": [
             win(2026, label=False, dim=[(0, 0.4)], lit=[(0, HOME, 0.75), (1.4, HOME, 1.25, 0.6)]), air()]},
         {"at": "left", "dt": 2.1, "trans": "unportal", "portal": [880, 529, 1060, 611], "trans_sfx": False,
          "cam": [(-1, 960, 440, 1.12, 0.5), (0, 960, 440, 1.0, 4.9)], "items": [
             sky("hp_iss_seoul_night", None), lit(one={"x": 970, "y": 470, "at": 0, "stick": True, "r": 34}, twinkle=0.6),
             when("2025년 4월 서울", 1.4), say(1.4, P3.ASK, 960, 700, 92, weight=800), air()]}]})
