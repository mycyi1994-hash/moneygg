"""housing(4편) 화면 셋째 토막 4:05~끝: 5장(강남이 내리고 노원이 올랐다)과 끝. 설계 = docs/편/housing/08_화면고침.md(우선) · 06_샷표.md, 도우미 = _hp_items · _hp_parts · _hp_parts2 · _hp_parts3.

  c5_gangnam  눈 내린 압구정(숨, 눈 치우는 분은 왼쪽 끝으로 빠짐) → 그 위 '강남구 -3%' → 상계동 전경으로 잘라 '노원구 +14%' (그림판 'sanggye')
  c5_rent     같은 상계동 사진을 붙듦: 앞 빌라 '전세·월세 ↑' → 뒤 아파트 '→ 차라리 산다' → 한국은행 한 줄
  c5_first    위성 사진 한 장면(서울 전체 48.2% → 노원으로 옮겨 가 65.5% → “생존 매수”) → 흐린 상계동 낮 위의 막대(그림판 'stall', c5_oksu 13.7초까지 한 장면)
  c5_loan     막대 둘 · 쪽지가 15억 쪽으로      c5_oksu   옮기려던 집이 덜컥 멈춤 → 밤 유리창의 전단 한 장이 떨어짐 → 따옴표 종이
  c5_tax      25개 구의 벽, 다섯이 꺼짐 → '그러다'에 벽을 고르게 어둡게 하고 주간 조사(서울 평균)로
  e_right     당산철교(숨) → '서울' 종이 → 0:13 의 그 열차가 다시 들어옴 → 논지 한 줄 + 벽에서 두 칸(2025 송파 · 2026 노원), '따라'에 둘 다 켜짐 → '내 집' 창
  e_gu·e_mean·e_ask  부엌 식탁의 공책 한 장면(그림판 'kitchen2') → 그 창으로 빠져나와 켜진 한 칸만 남은 벽 (그 칸에 이름표 '내 집')

시각: 조각·카메라의 숫자는 그 그림이 시작한 때부터, 낱말(cue)은 말을 따라감. pic 을 옮긴 비트는 표의 숫자에서 그만큼 뺌.
소리: 종이·숫자·딸깍만 여기(비트 sfx). 음악·음량·장소 소리는 _hp_sound.py.
"""
from __future__ import annotations

from . import _hp_items as H, _hp_parts3 as P3
from ._hp_items import GOLD, MINUS, N, WHITE, air, put, shade, sky, spot, street, when
from ._hp_parts import HOME, LEGEND25, downs, gu_year, home_box, lit, win
from ._hp_parts2 import pane, sheet
from ._hp_script import FIRST_HOME, WEEK_1130
from ._kit import I

VIS: dict = {}
HOOKS: set = {"c5_gangnam", "c5_rent", "c5_first", "c5_loan", "c5_oksu", "c5_tax", "e_right", "e_gu", "e_mean"}
QUIET = {"hook_sfx": False}                                          # 훅 첫머리의 저절로 붙는 쿵을 끔 (소리 칸에 없음)
FADE = {"trans": "dissolve", "trans_fixed": True, "trans_sfx": False}
CUT = {"trans": "cut", "hardcut": True}
WALL_X = 820                                                         # 끝의 벽 셋(c5_tax · e_right · e_ask)은 건물이 같은 자리: 왼쪽 240~800 이 글 자리


SOFTLY = {"enter": "fade", "dur": 0.3, "outIn": "fade"}              # 글·단서는 기울며 붙지 않고 옅게 떠올랐다 덩어리째 옅어짐 (b 토막과 같은 얼굴)


def say(t, s, x, y, size=52, **kw) -> dict:
    return H.say(t, s, x, y, size, **{**SOFTLY, **kw})


def note(t, s, x, y, size=40, **kw) -> dict:
    return H.note(t, s, x, y, size, **{**SOFTLY, "color": WHITE, **kw})


def big(t, s, x, y, size=200, **kw) -> dict:
    return H.big(t, s, x, y, size, **{"outIn": "fade", **kw})


def _pct(g: str) -> str:
    return f"{round(gu_year()[2026][g]):+d}%".replace("-", MINUS)


GANGNAM, NOWON = f"강남구 {_pct('강남구')}", f"노원구 {_pct('노원구')}"
assert (GANGNAM, NOWON) == (f"강남구 {MINUS}3%", "노원구 +14%")
MONTHS = "2026년 1~11월"
FIRST, FIRST_NW = f"{FIRST_HOME['서울']}%", f"{FIRST_HOME['노원구']}%"
assert (FIRST, FIRST_NW) == ("48.2%", "65.5%")
REG = "2026년 1~11월 등기\n아파트·빌라·오피스텔"
FALLING = [f"2026-{m:02d}" for m in (8, 9, 10, 11)]
assert all("강남구" in downs(m) for m in FALLING) and "강남구" not in downs("2026-07")          # '넉 달째 내림' = 8·9·10·11월
assert max(gu_year()[2025], key=gu_year()[2025].get) == "송파구" and gu_year()[2026]["노원구"] > 10 > gu_year()[2025]["노원구"]   # 논지 화면의 두 칸


# lit(page=…) = 조각 이름표: 엔진이 앞 비트의 lit 를 '이어지는 같은 그림'으로 보고 끝을 바꾸지 않게 비트마다 다르게 붙임


def sfx(t: str, at=0.0, gain=0.3, cue=None, **kw) -> dict:
    return {"type": t, "at": at, "gain": gain, **({"cue": cue} if cue else {}), **kw}


# ================================================================ 5장
# ---- c5_gangnam: 눈 내린 압구정(숨 5초) → 그대로 '강남구 -3%' → 상계동 '노원구 +14%' (같은 자리·같은 크기)
AX, AY, AW = 960, 440, 2880                                          # 압구정 사진(1920x1440)을 1.5배로: 왼쪽 끝에 눈 치우는 분을 걸고 시작해 오른쪽 아파트 쪽으로 옮김 (4:09 전에 화면 밖)
SY = 440                                                             # 상계동 사진 가운데 y (너비 2200 = 원본의 1.15배, 전경 그대로)
LATE = 0.25                                                         # '거꾸로' 뒤 이만큼 늦게 자름 ('강남구 −3%'를 2.4초 읽게)
RENT = 3.25 - LATE                                                          # 상계동 컷이 시작해서 c5_rent 비트가 시작할 때까지 (초점 옮기는 때를 c5_rent 기준으로 적으려고)
put(VIS, "c5_gangnam", [
    I("mint_raw", 0, img="hp_apgujeong_hy", x=AX, y=AY, w=AW, h=AW * 3 / 4, zoom=[1, 1], grade="contrast(1.06) saturate(0.9) brightness(0.95)", vig=0.3, grainA=0.05, **N),
    I("nxh4_snow", 0, x=960, y=440, w=2040, h=1180, n=160, speed=55, a=0.8, wind=10, seed=7, fin=0.01, depth=0, **N),
    shade("top", 0.55, "gn", 0.8, dt=-0.4, **{"in": "fade"}), when(2018, "압구정동", t=0.45),
    big("gn", GANGNAM, 960, 330, 180, color=WHITE), note("gn", MONTHS, 960, 432, 48, dt=0.05), air(n=30)],
    {**QUIET, "pic": 0.5, "hook_cue": "say0", "cue": {"say0": "그런데", "gn": "앞서", "turn": "거꾸로", "nw": "노원구는"},
     "cam": [(-1, 975, 395, 1.0, 0.5), (0, 1425, 260, 1.0, 5.0), (5.0, 1425, 180, 1.0, 5.0)],
     "sfx": [sfx("m_place", 0.02, 0.3, "gn"), sfx("m_place", 0.02, 0.38, "nw")],
     "shots": [{"at": "turn", "dt": LATE, "group": "sanggye", "cam": [(-1, 860, SY + 70, 1.0, 0.5), (0, 960, SY, 1.0, 9.0)], "items": [
         I("mint_raw", 0, img="hp_sanggye_c", x=960, y=SY, w=2200, h=2200 * 9 / 16, zoom=[1, 1], grade="contrast(1.06) saturate(0.95) brightness(0.8)", vig=0.4, grainA=0.05, **N),
         lit(soft=[(0, "뒤", 0), (RENT + 2.6, "뒤", 7, 0.8), (RENT + 5.5, "뒤", 0, 1.0), (0, "앞", 0), (RENT + 5.5, "앞", 7, 1.0), (RENT + 7.8, "앞", 0, 0.8)], band=[400, 475], page="sanggye"),
         shade("top", 0.62, 0, 0.7, out=RENT + 0.35, outIn="fade"), when(2021, "상계동"),
         big("nw", NOWON, 960, 330, 180, out=RENT + 0.35), note("nw", MONTHS, 960, 432, 48, dt=0.05, out=RENT + 0.35), air()]}]},
    **FADE)

# ---- c5_rent: 같은 상계동 사진을 붙듦. 앞 빌라에서 뒤 아파트로 초점만 옮김 (초점 = 위 컷의 lit soft: 글·때 표시까지 흐려지지 않게 사진 바로 다음에 놓음)
put(VIS, "c5_rent", [
    say("rent", "전세·월세 ↑", 240, 700, 90, align="left", weight=900, out="bok", odt=-0.15),
    say("buy", "→ 차라리 산다", 1760, 232, 90, align="right", weight=900, color=GOLD, out="bok", odt=-0.15),
    shade("left", 0.85, "bok", 0.72, **{"in": "fade"}), say("bok", "세 들어 살던 사람이 사러 나섬", 240, 370, 72, align="left", weight=900, dt=0.1),
    note("bok", "한국은행 2026년 9월, 서울 전체", 240, 470, 40, align="left", dt=0.1)],
    {**QUIET, "hold": True, "cue": {"rent": "전세와", "buy": "아예", "bok": "한국은행은"},
     "cam": [(0.5, 1060, SY - 60, 1.0, 11.0)]})

# ---- c5_first: 위성 사진 한 장면(서울 전체 → 노원) → 흐린 상계동 낮 위의 막대
NX, NY = spot("hp_iss62n", "노원")
put(VIS, "c5_first", [
    sky("hp_iss62n", [[0, [0, 0, 1]]], grade="contrast(1.06) brightness(1.1)"),
    lit(twinkle=0.5, one={"x": NX, "y": NY, "at": "nw-0.2", "stick": True, "r": 36}, page="first"),
    shade("left", 0.8, 0, 0.68), when(2020),
    big("half", FIRST, 240, 330, 190, align="left", out="that", odt=-0.3), say("half", "서울, 첫 집 산 사람", 240, 480, 64, align="left", out="that", odt=-0.3),
    note("half", REG, 240, 590, 40, align="left", lh=54, out="that", odt=-0.3),
    big("nw", FIRST_NW, 240, 330, 190, align="left", out="talk", odt=-0.1), say("nw", "노원구, 첫 집 산 사람", 240, 480, 64, align="left", out="talk", odt=-0.1),
    big("live", "“생존 매수”", 240, 380, 150, align="left", dt=-0.2, enter="fade", out="p_first", odt=-0.2), note("live", "기사에 나온 말", 240, 500, 40, align="left", dt=-0.2, out="p_first", odt=-0.2), air()],
    {**QUIET, "pic": -0.15, "cue": {"half": "절반", "that": "그", "nw": "노원구가", "talk": "기사에는", "live": "생존", **P3.CUES["stack_first"]},
     "cam": [(-1, 960, 470, 1.0, 0.5), (0, 960, 470, 1.07, 7.6), ("that", 965, 215, 1.5, 2.2)],
     "sfx": [sfx("m_place", 0.02, 0.36, "half"), sfx("m_place", 0.02, 0.36, "nw"), *P3.SFX["stack_first"]],
     "shots": [{"at": "p_first", "group": "stall", "items": [pane("c5_first", lamp=0, calm=False, level=0.7), P3.stack_first(), air()]}]},
    **CUT)

# ---- c5_loan: 막대 둘 (붙들기, 카메라·곁글 없음)
put(VIS, "c5_loan", [P3.stack_loan(), H.note_key("p_news", 56, 480, dt=0.3, out="p_buy")], {**QUIET, "hold": True, "cue": P3.CUES["stack_loan"], "sfx": P3.SFX["stack_loan"]})

# ---- c5_oksu: 옮기려던 집이 덜컥 멈춤(붙들기) → 밤 유리창의 전단 한 장
_OKSU = P3.stack_oksu()
_OKSU["piece"] = {**_OKSU["piece"], "label": 1.75}                   # 이름표는 집이 다 들어온 뒤에 붙임 (들어오는 동안 글자가 화면 끝에서 잘려 보이지 않게)
put(VIS, "c5_oksu", [_OKSU, note(1.75, "막대 크기는 예시", 1030, 250, 40, align="left")],   # 두 집의 값과 대출액은 기사에 없음 → 막대가 나란히 선 뒤 컷 끝까지
    {**QUIET, "hold": True, "cue": {"price": "값을", "two": "두", "low": "낮춰도", "plan": "계획을", "now": "지금은", **P3.CUES["stack_oksu"]},
     "sfx": [*P3.SFX["stack_oksu"], sfx("m_place", 0.02, 0.34, "two"), sfx("m_flip", 0.02, 0.3, "low"), sfx("m_rip", 0.0, 0.3, "plan"), sfx("m_flip", 0.05, 0.34, "now")],
     "shots": [{"at": "price", "dt": -0.15, "items": [
         pane("c5_oksu"),
         sheet("팝니다", sub="옥수동 아파트", x=960, y=385, w=680, h=490, ts=132, ss=66, seed=6, tag=[("two", "값 내림"), ("low", "한 번 더 내림")], fall="plan"),
         sheet("“지금은 집을 팔 수도, 살 수도 없다”", None, 900, 420, 1230, "now", h=262, ts=74, seed=4, stick="now", foot="보도 속 40대의 말", ty=-24, dim=0),
         air()]}]})

# ---- c5_tax: 25개 구의 벽 한 장면 (건물은 오른쪽, 글은 왼쪽)
STEP = 0.4                                                          # 네 달이 '넉 달'(aug+0.7~0.9) 안에 다 넘어감
WEEK = f"{WEEK_1130:+.2f}%".replace("-", MINUS)                      # F100 2026-11-30 주간 조사, 서울 아파트. 월간 지수(11월도 오름)와 다른 통계라 벽(월간)은 물리고 '주간 조사'라고 밝힘
assert WEEK == f"{MINUS}0.01%" and len(FALLING) == 4
put(VIS, "c5_tax", [
    win(2026, first_x=WALL_X, floor=0.5, size=64, xy=(240, 330), month=[(f"aug+{i * STEP:g}" if i else "aug", m) for i, m in enumerate(FALLING)],
        ring=[("gn", "rest", "강남구")], legend=(0.3, 4.2, LEGEND25), label=(None, "rest-0.1"), dim=[("rest", 0.32, 1.2)]),
    say("aug", "강남구 넉 달째 내림", 240, 460, 72, align="left", weight=900, dt=3 * STEP + 0.1, out="rest", odt=-0.1),
    say("tax", "비싼 집 세금 개편안 영향(기사)", 240, 550, 44, align="left", out="rest", odt=-0.1),
    say("nov", "2026년 11월 말, 주간 조사", 240, 250, 60, align="left"),
    big("seoul", "서울 평균도\n내림세", 240, 480, 124, color=WHITE, align="left", enter="fade", lh=146), say("seoul", f"전주보다 {WEEK}", 240, 705, 72, align="left", dt=0.25), air()],
    {**QUIET, "pic": 0.4, "cue": {"gn": "강남구", "aug": "8월부터", "tax": "기사들은", "rest": "그러다", "nov": "11월", "seoul": "서울"},
     "sfx": [sfx("m_click", d, 0.15, "aug", pitch=p) for d, p in ((0.03, 1.1), (0.21, 1.02), (STEP + 0.06, 1.15), (3 * STEP + 0.06, 0.98), (3 * STEP + 0.26, 0.92))],
     "cam": [(-1, 960, 440, 1.0, 0.5), (0, 960, 440, 1.03, 14.0)]},
    **FADE)

# ================================================================ 끝
WHY = "어느 동네가 오르나 → 그때 누가 살 수 있었나"                       # 논지 한 줄 ('걸로 보입니다'라서 단정하지 않고 두 물음을 이음)
THEN25, THEN26 = ("2025년 송파구 ↑", "집·현금 있던 사람"), ("2026년 노원구 ↑", "첫 집 사는 사람")   # 논지 두 줄: 어느 해 어디가 올랐나 / 누가 그 값을 낼 수 있었나


def _line(t, two, y, **kw) -> list:
    """논지 화면의 한 짝: 윗줄 64px 흰 글(해·구) + 아랫줄 80px 금색(누구). 첫 창 줄(x 820) 앞에 들어감."""
    return [say(t, two[0], 240, y, 64, align="left", **kw), say(t, two[1], 240, y + 100, 80, align="left", weight=900, color=GOLD, **kw)]


# ---- e_right: 당산철교(숨) → '서울' 종이 → 승강장 → 논지: 벽에서 두 칸만
put(VIS, "e_right", [
    I("mint_raw", 0, img="hp_dangsan_night", x=960, y=694, w=2100, h=1400, zoom=[1, 1], grade="contrast(1.05) brightness(1.28) saturate(0.5)", vig=0.2, grainA=0.05, **N),
    lit(twinkle=0.7, on_pass={"y": 931, "x0": 0, "x1": 1920, "at": 0.4, "dur": 3.0}, page="bridge"), when(2020), air()],
    {**QUIET, "pic": 0.2, "hook_cue": "pop", "cue": {"pop": "인구가", "once": "한때", "but": "하지만", "then": "오르는지는", "all": "따라"},
     "cam": [(-1, 960, 810, 1.0, 0.5), (0, 960, 850, 1.0, 3.7)],                 # 사진 아래 끝이 화면 밖에 남는 데까지만 (더 내리면 밑에 판 무늬가 드러남)
     "sfx": [sfx("m_click", -0.12, 0.14, "but", pitch=1.15), sfx("m_click", 0.04, 0.14, "then", pitch=0.9), sfx("m_click", 0.04, 0.12, "all", pitch=1.05)],
     "shots": [
         {"at": "pop", "camera": "push", "items": [pane("e_right"), sheet("서울", None, 1040, 420, 560, ts=110, notes=[(0, 6)], seed=1), air()]},
         {"at": "once", "items": [street("hp_r_arrive", off=3.95, push=0.03), when(2009, size=36), air()]},
         {"at": "but", "dt": -0.42, "group": "wall3", "cam": [(-1, 960, 440, 1.0, 0.5), (0, 951, 440, 1.06, 6.8)], "items": [
             win([[0, 2025], ["then", 2026]], label=False, first_x=WALL_X, solo=[(0, "송파구"), ("then", "노원구"), ("all", ["송파구", "노원구"]), (6.1, HOME)]),
             say(0, WHY, 1020, 92, 80, weight=900, enter="none", out=6.0), *_line(-1, THEN25, 300, out=6.0), *_line("then", THEN26, 640, out=6.0), air()]}]},   # 창으로 들어가기 직전에 글을 거둠 (커지는 글자가 화면을 스치지 않게)
    **FADE)

# ---- e_gu · e_mean · e_ask: 부엌 식탁의 공책 한 장면 → 창으로 한 번만 빠져나와 켜진 한 칸
put(VIS, "e_gu", [P3.kitchen(), P3.memo_gu(), air()],
    {**QUIET, "pic": 0.3, "cue": P3.CUES["memo_gu"], "sfx": P3.SFX["memo_gu"], "cam": [(1.2, 930, 552, 1.3, 4.0)]},
    group="kitchen2", trans="portal")

put(VIS, "e_mean", [P3.memo_mean()], {**QUIET, "hold": True, "cue": P3.CUES["memo_mean"], "sfx": P3.SFX["memo_mean"]})

SUM = P3.ASK.replace(" - ", "|- ").replace(" = ", "|= ").split("|")
assert SUM == ["내 동네 집값", "- 대출 한도", "= ?"]
_HB = home_box(first_x=WALL_X)                                       # 켜진 창의 화면 상자 → 이름표는 바로 아래 가운데
ASK_X, ASK_Y = round((_HB[0] + _HB[2]) / 2), _HB[3] - 100 + 62
put(VIS, "e_ask", [P3.memo_ask()],
    {**QUIET, "hold": True, "cue": {"left": "얼마가"}, "sfx": P3.SFX["memo_ask"], "cam": [(0.2, 930, 556, 1.4, 4.4)],
     "shots": [{"at": "left", "dt": 0.25, "trans": "unportal", "group": "wall4", "items": [
         win(2022, label=False, first_x=WALL_X, lit=[(0, HOME, 1.1)], sweep=[(3.0, 3.4)]),
         say(1.0, HOME, ASK_X, ASK_Y, 60),                             # 켜진 한 칸은 25개 구의 창이 아니라 '내 집' (이름표가 없으면 '버틴 구 0곳'과 어긋나 보임)
         *[say(1.2 + 0.12 * i, s, 240, (300, 440, 600)[i], (96, 96, 140)[i], align="left", weight=900, color=GOLD if i == 2 else WHITE) for i, s in enumerate(SUM)], air()]}]})
