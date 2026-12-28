"""housing(4편) 화면 a — 0:00~2:01, o_buy … c2_pay (설계 = docs/편/housing/08_화면고침.md 표가 먼저, 거기 없는 것은 06_샷표.md 2절).

시각: cue 이름 = 그 낱말을 말하는 때 · 숫자 = '그 그림'이 시작한 때부터 초.
좌표: 그림칸(가운데 960,440 · 화면 y = 그림칸 y + 100).
이어지는 장면: o_buy '그 집값이' ~ o_say 첫머리 = 아파트 숲 한 장면(11.45초 '주민등록'까지) → 승강장(hp_r_arrive 뒤쪽 5.6초, 굴 속 불빛 → '벌써'에 전동차) — 같은 구간을 끝(5:46, _hp_vis_c 의 e_right '다시 돌아왔')에서 한 번 더 씀 · c1_split ~ c1_gu '가장' = 남한 밤 사진 한 장면.
우주 → 땅 넘김(카메라가 불빛 속으로 파고들며 바뀜)은 c1_gu 한 곳뿐. 나머지는 그냥 자름.
위성 사진은 모두 북쪽이 위. hp_iss_seoul_day 는 원본 그대로 북쪽이 위(hp_iss62n 과 맞춰 재니 0.7도 차이).
소리: 자동 소리는 끄고(hook_sfx · trans_sfx) 필요한 것만 sfx 에 적음. 장소 소리·음악·음량은 _hp_sound.py.
"""
from __future__ import annotations

from . import _hp_parts3 as P3
from ._hp_items import CEN, MINUS, N, RED, air, apt_forest, big, note, note_key, photo, put, say, shade, sky, spot, street, when
from ._hp_parts import LEGEND, lit, near, pct, win
from ._hp_parts2 import pane, sheet
from ._hp_script import KB_AVG, SUPPLY_2024, _series
from ._kit import I
from ..assets import img_ratio

VIS: dict = {}
HOOKS: set = set()

# ---------------------------------------------------------------- 화면 숫자 (저장한 시계열에서 셈)
_SE = _series()["서울"]


def _chg(a: str, z: str) -> float:
    return (_SE[z] / _SE[a] - 1) * 100


FALL = f"{round(_chg('202201', '202304'))}%".replace("-", MINUS)                          # 2022-01 꼭대기 → 2023-04 바닥
R25 = f"{_chg('202412', '202512'):+.2f}%"
assert _SE["202304"] == min(v for m, v in _SE.items() if m >= "202201") and _SE[max(_SE)] > _SE["202201"]   # -11% 는 가장 낮았던 달의 값일 뿐, 지금은 산 값보다 높음 → 화면 글에 '한때' · 서울 전체 지수라 '평균'
LAST_BIGGER = max(y for y in range(2004, 2025) if _chg(f"{y - 1}12", f"{y}12") > _chg("202412", "202512"))
YRS = f"{2025 - LAST_BIGGER}년"
LOCAL_DOWN = 4                                                       # 지방 4년 연속 하락 (아래에서 확인)
_JB = _series()["지방권"]
assert all(_JB[f"{y}12"] < _JB[f"{y - 1}12"] for y in range(2022, 2022 + LOCAL_DOWN)) and _JB["202112"] > _JB["202012"]
UP = {g: round(10e8 * float(pct(g, 2025).strip("%+")) / 100) for g in ("송파구", "도봉구")}   # 10억 원 집에 구 평균만큼
assert (FALL, R25, YRS) == (f"{MINUS}11%", "+8.98%", "19년") and 200_000_000 < UP["송파구"] < 300_000_000 and UP["도봉구"] == 9_000_000
SHORT = int(SUPPLY_2024) + 1                                         # 100가구에 '94채도 안 됨' (93.9)
assert KB_AVG > 1.5e9 and SHORT == 94 and SUPPLY_2024 < SHORT
OUT_SEOUL, IN_20S = 26_800, 35_900                                   # F67 2025년 순이동 (명): 서울 나간 쪽이 더 많음 · 20대는 들어온 쪽이 더 많음


def _man(n: int) -> str:
    return f"{n // 10_000}만 {n % 10_000:,}명"


def _hole(t, x, y, r0, r1, a, **kw) -> dict:
    """사진 위 어둠: (x, y) 둘레 r0 안은 그대로, r1 부터 바깥은 a 만큼 어둡게 (사진과 같이 움직임). 글보다 앞 순서에."""
    c = "rgba(3,5,10,{})".format
    return I("nxthumb_grad", t, dir="r", cx=x - 960, cy=y - 440, r=2000, stops=[[0, c(0)], [r0 / 2000, c(0)], [r1 / 2000, c(a)], [1, c(a)]], **{**CEN, "w": 3000, "h": 2000, **kw})


def _dark(a, **kw) -> dict:
    """화면 전체를 a 만큼 어둡게 (글이 떠 있는 동안만)."""
    return I("nxthumb_grad", 0, dir="h", stops=[[0, f"rgba(4,7,13,{a})"], [1, f"rgba(4,7,13,{a})"]], depth=0, **{**CEN, "w": 2040, "h": 1180, **N, **kw})


def _arc(a, b, up=0.22, n=18) -> list:
    """두 점을 잇는 휜 선 (위로 up 비율만큼 볼록)."""
    (x0, y0), (x1, y1) = a, b
    cx, cy = (x0 + x1) / 2 + (y1 - y0) * up, (y0 + y1) / 2 - (x1 - x0) * up
    return [[round((1 - k) ** 2 * x0 + 2 * k * (1 - k) * cx + k * k * x1, 1), round((1 - k) ** 2 * y0 + 2 * k * (1 - k) * cy + k * k * y1, 1)] for k in (i / n for i in range(n + 1))]


def _station(x, y, w) -> dict:
    """2025년 서울역 앞 사진 (화면 가득, 전경 그대로). 가게 간판을 지운 사본(_hp_assets.CLEAN) — '서울역' 간판은 그대로."""
    img = "hp_seoulstn_c"
    return photo(img, zoom=(1, 1), vig=False, x=x, y=y, w=w, h=round(w / img_ratio(img + ".jpg")), grade="contrast(1.04) brightness(1.04)")


def _press(s, cue, sizes, out=None, **kw) -> list:
    """떠 있던 글이 cue 에 한 프레임씩 커졌다 앉음 (옅어지는 순간 없이): sizes = 처음 크기, 가는 크기 …, 앉는 크기. out = 그 뒤 덩어리째 지우는 때."""
    cut, got = lambda j: {"out": cue, "odt": round(j / 30, 3), "cut": True, "outIn": "fade"}, []
    for j, size in enumerate(sizes):
        got.append(big(cue if j else 0, s, size=size, enter="none", **({"dt": round((j - 1) / 30, 3)} if j else {}), **(cut(j) if j < len(sizes) - 1 else {"out": out, **GONE} if out else {}), **kw))
    return got


FADE = {"enter": "fade"}
GONE = {"outIn": "fade", "odur": 0.2}                                # 지울 땐 덩어리째 0.2초에 옅어짐
STAMP = {"enter": "slap", "from": 1.55, "spin": 0, "dur": 0.2}        # 도장처럼 내려찍힘 (기울기·떨림 없음)
QUIET = {"hook_sfx": False}                                          # 훅 첫머리 자동 '쿵' 끔
CUT = {"trans": "cut", "hardcut": True}
SOFT = {"trans": "dissolve", "trans_fixed": True, "trans_sfx": False}

# ============================================================ 오픈
# ---- o_buy: -11% 가 0초부터 같은 자리에 (뒤 그림만 위성 → 아파트 숲) → '하필'에 같은 숲으로 더 다가가며(10%) '그때까지 가장 비쌌던 달'
BUY = "2022년 1월에 산 서울 아파트, 한때 평균"                          # 아래 숫자와 이어 읽힘: '한때 평균 -11%' (두 컷 같은 자리·같은 글). 글 끝이 왼쪽 그늘 밖으로 나가서 얇은 어두운 테두리
_TOP, _NUM = dict(x=240, y=490, size=64, align="left", stroke="rgba(5,7,12,0.85)", sw=0.12), dict(x=232, y=768, align="left")
put(VIS, "o_buy", [
    sky("hp_iss66n", [[0, [0, 0, 1]]], grade="contrast(1.12) brightness(1.15)"), lit(twinkle=True), shade("left", 0.72, reach=0.62),
    when(2022), say(0, BUY, **_TOP, **N), big(0, FALL, **_NUM, size=260, enter="none", color=RED), air()],
    {"cue": {"geu": "그", "p11": "11%", "hapil": "하필"}, "cam": [(-1, 960, 440, 1.0, 0.5), (0, 1040, 440, 1.1, 3.6)], **QUIET,
     "sfx": [{"at": 0, "type": "m_sub", "gain": 0.5}, {"cue": "p11", "at": 0.0, "type": "m_stamp", "gain": 0.6}],
     "shots": [
         {"at": "geu", "drift": 0.004, "cam": [(-1, 960, 440, 1.0, 0.5), (0, 960, 500, 1.0, 3.2), ("hapil", 1050, 480, 1.1, 4.8)], "items": [      # 카메라 끝 = o_say '주민등록'(11.45초)
             *apt_forest(), say(0, BUY, out="hapil", **GONE, **_TOP, **N),
             *_press(FALL, "p11", (260, 276, 296, 311, 307, 302, 299), out="hapil", color=RED, **_NUM),      # '11%'에 1.0 → 1.15배로 한 번 눌러 줌
             say("hapil", "2022년 1월 =", 240, 590, 84, align="left", dt=0.2, **FADE), big("hapil", "그때까지 가장 비쌌던 달", 236, 730, 124, align="left", color="#ffffff", dt=0.2, **FADE), air()]}]},
    drift=0.004)

# ---- o_say: 아파트 숲을 '주민등록' 앞까지 붙들고 → 승강장: 줄었다는데 열차가 들이닥침 → '서울' 종이에 쪽지 (쪽지가 붙기 전에 그 뜻부터)
put(VIS, "o_say", [],
    {"hold": True, "cue": {"jumin": "주민등록", "juldt": "인구는", "seoul": "서울은", "chat": "찾는"}, **QUIET,
     # '찾는' 18.80 · '사람이' 19.12 · '계속' 19.43: 비트 끝 1.5초 안이라 cue 로 적으면 cue_tail 이 셋을 같은 때로 당겨 쪽지 넉 장이 한꺼번에 붙음 → '찾는' 에서 잰 초로
     "sfx": [{"cue": "chat", "at": 0.0, "type": "m_flip", "gain": 0.24}, {"cue": "chat", "at": 0.35, "type": "m_flip", "gain": 0.24}, {"cue": "chat", "at": 0.7, "type": "m_flip", "gain": 0.34}],
     "shots": [
         {"at": "jumin", "drift": 0.004, "cam": [], "items": [
             street("hp_r_arrive", off=4.75, push=0.0), shade("top", 0.62, reach=0.4), when(2009),          # 구간 6.35초에 전동차 머리 = 13.05초 ('벌써')
             say("juldt", "전국 주민등록 인구, 2020년부터 감소", 1800, 200, 72, align="right", stroke="rgba(5,7,12,0.85)", sw=0.14, **FADE), air()]},
         {"at": "seoul", "cam": [(-1, 960, 430, 1.0, 0.5), (0, 960, 430, 1.1, 3.3)], "items": [
             pane("o_say"), sheet("서울", None, 960, 420, 620, h=470, ts=140, nw=150, notes=[("chat", 1), ("chat+0.35", 2), ("chat+0.7", 4), ("chat+0.95", 6)]),
             note_key(0.15), air()]}]})

# ---- o_2025: 떠나는 전동차 + 2만 6,800명 → 강가에서 하늘로 올라가며 같은 자리·같은 크기로 '19년 만에 최대 상승'
_BIG, _SUB = dict(x=232, y=385, size=164, align="left"), dict(x=240, y=480, size=56, align="left")
put(VIS, "o_2025", [
    street("hp_r_leave", push=0.0, grade="contrast(1.05) saturate(0.9) brightness(0.86)"), shade("left", 0.6, reach=0.75), shade("bottom", 0.55, reach=0.6), when(2009),
    big("seo", _man(OUT_SEOUL), **_BIG, **FADE), say("seo", "2025년 서울, 떠난 사람이 온 사람보다 이만큼 많음", **_SUB, **FADE), air()],
    {"cue": {"seo": "서울은", "baro": "바로", "y19": "19년"}, **QUIET,
     "sfx": [{"cue": "seo", "at": 0.0, "type": "m_place", "gain": 0.3}, {"cue": "y19", "at": 0.0, "type": "m_stamp", "gain": 0.6}],
     "shots": [{"at": "baro", "drift": 0.004, "cam": [(-1, 960, 600, 1.0, 0.5), (0.1, 960, 512, 1.0, 3.8)], "items": [
         photo("hp_cm_lwt_seongsu", x=960, y=440, w=2200, h=1650, zoom=(1, 1), grade="brightness(0.86) contrast(1.5) saturate(0.85) brightness(0.92)", vig=False), shade("left", 0.72, reach=0.75),
         when(2020), big("y19", f"{YRS} 만에 최대 상승", **_BIG, **STAMP), say("y19", "2025년 서울 아파트값", **_SUB, **FADE), air()]}]},
    drift=0.004, **CUT)

# ---- o_q: 질문이 폰에서 바로 읽히게 — '인구 ↓ 집값 ↑' → '누가 샀을까?'
put(VIS, "o_q", [
    sky("hp_iss_seoul_day", [[0, [0, 0, 1]]], grade="contrast(1.2) brightness(1.7)"), lit(twinkle=0.7, dim=[[0, 0.3]]),
    big("ingu", "인구 ↓", 620, 500, 180, color="#ffffff", out="geu", odt=-0.15, **GONE, **FADE), big("ingu", "집값 ↑", 1300, 500, 180, out="geu", odt=-0.15, **GONE, **FADE),
    big("geu", "누가 샀을까?", 960, 505, 200, **{**STAMP, "from": 1.25}), air()],
    {"cue": {"ingu": "인구는", "geu": "집들은"}, "pic": 0.5, "cam": [(-1, 960, 440, 1.0, 0.5), (0, 1010, 470, 1.25, 5.4)], **QUIET}, drift=0.004, **CUT)

# ============================================================ 1장
# ---- c1_split: 남한 전체 → 수도권 밖이 어두워짐 → 수도권으로 다가감
CAPITAL = (795, 179)                                                 # hp_iss61n 에서 수도권 불빛 가운데 (그림칸)
put(VIS, "c1_split", [
    sky("hp_iss61n", [[0, [0, 0, 1]]], grade="contrast(1.08) brightness(1.95)"), lit(twinkle=0.6),
    _hole("local", *CAPITAL, 105, 190, 0.5, **FADE, dur=0.7), when(2020),
    say("local", f"지방, {LOCAL_DOWN}년 연속 하락", 1800, 650, 72, align="right", weight=800, out="seoul", **GONE, **FADE),
    big("p9", R25, 1800, 430, 190, align="right", **STAMP), say("p9", "2025년 서울 평균", 1800, 525, 60, align="right", **FADE), air()],
    {"cue": {"local": "아파트값이", "seoul": "서울은", "p9": "9%"}, "pic": 0.4, **QUIET, "cam": [(-1, 935, 470, 1.36, 0.5), (0, 945, 470, 1.42, 3.8), ("seoul", 940, 270, 1.9, 3.0)],
     "sfx": [{"cue": "p9", "at": 0.0, "type": "m_place", "gain": 0.3}]}, drift=0.004, **SOFT)

# ---- c1_gu: 더 내려와 서울 → 불빛 속으로 파고듦 → 창 25개
put(VIS, "c1_gu", [
    sky("hp_iss_seoul_night_n", [[0, [0, 0, 1]]], grade="contrast(1.1) brightness(1.3)"), lit(twinkle=0.7), when(2025), air()], {
    "cue": {"gajang": "가장", "sp": "22.5%", "db": "도봉구는", "dn": "0.9%밖에"}, "pic": 0.4, **QUIET, "cam": [(-1, 960, 440, 1.0, 0.5), (0, 1000, 450, 1.16, 3.8), ("gajang", 1060, 480, 3.4, 1.25)],
    "sfx": [{"cue": "gajang", "at": 0.0, "type": "v_whoosh", "gain": 0.24}, {"cue": "sp", "at": 0.0, "type": "m_click", "gain": 0.2, "pitch": 1.15}, {"cue": "db", "at": 0.0, "type": "m_click", "gain": 0.18, "pitch": 0.85}],
    "shots": [{"at": "gajang", "trans": "zoom", "zoomAt": [960, 540], "trDur": 1.1, "drift": 0.02, "cam": [(1.3, 1180, 345, 1.18, 1.2), (3.5, 1010, 330, 1.18, 0.9)],
               "items": [win(2025, focus=[("sp", "송파구"), ("db", "도봉구", None, "dn")], label=(1.3, None), legend=(1.1, None, LEGEND)), air()]}]}, drift=0.004, **SOFT)

# ---- c1_ten: 같은 10억, 그 아래 다르게 더해 쓴 값 (값은 처음에 종이 한가운데 크게 → 손글씨가 오면 위로)
put(VIS, "c1_ten", [
    pane("c1_ten"),
    sheet("송파구 아파트", "10억", 545, 385, 640, vs=116, rise=1.4, fix=[("eok2", "+2억 원 넘게", 122)], seed=1),      # 10억에 줄을 긋지 않음: 둘 다 '10억 + 얼마'
    sheet("도봉구 아파트", "10억", 1380, 385, 640, vs=116, rise=1.4, fix=[("man9", f"+{UP['도봉구'] // 10_000}만 원", 122)], seed=2),
    sheet("구 평균만큼 올랐다면", None, 960, 706, 500, h=88, ts=46, seed=3), air()],
    {"cue": {"same": "똑같이", "eok2": "2억", "man9": "900만"}, "pic": "same",
     "sfx": [{"at": 0.15, "type": "m_flip", "gain": 0.3}, {"at": 0.5, "type": "m_flip", "gain": 0.26}, {"cue": "eok2", "at": 0.0, "type": "m_pen", "dur": 0.7, "gain": 0.3},
             {"cue": "man9", "at": 0.0, "type": "m_pen", "dur": 0.6, "gain": 0.24}], "cam": [(-1, 960, 440, 1.0, 0.5), (0, 960, 430, 1.04, 7.6)]}, **CUT)

# ============================================================ 2장
# ---- c2_buyer: 승강장의 뒷모습들 → 서울 안에서만 이어지는 선 → 달리는 전동차 창
_MOVES = [[spot("hp_iss62n", p) for p in pair] for pair in (("은평", "마곡"), ("구로", "용산"), ("송파", "옥수동"))]   # 서울 안에서 옮기는 보기 셋 (실제 통계 아님)
put(VIS, "c2_buyer", [
    street("hp_r_people", push=0.03, grade="contrast(1.06) saturate(0.85) brightness(0.9)"), shade("right", 0.62, reach=0.7), when(2009),
    big("yeo", "10명 중 8명", 1800, 480, 190, align="right", **FADE), say("yeo", "이미 서울에 살던 사람", 1800, 580, 64, align="right", **FADE),
    note("yeo", "2024년, 서울 아파트를 산 사람 (보도)", 1800, 660, 42, align="right", **FADE), air()],
    {"cue": {"yeo": "여덟은", "an": "안에서", "isa": "이사", "geu": "그러니", "sal": "사람은"}, "pic": 0.5, **QUIET,
     "shots": [
         {"at": "an", "dt": -0.35, "drift": 0.004, "cam": [(-1, 960, 440, 1.0, 0.5), (0, 960, 440, 1.06, 3.8)], "items": [
             sky("hp_iss62n", [[0, [0, 0, 1]]], grade="contrast(1.06) brightness(0.92) saturate(0.8)"), lit(twinkle=0.5), shade("top", 0.62, reach=0.5), shade("right", 0.45, reach=0.6), when(2020),
             *[I("line", 0.3 + 0.35 * j, pts=_arc(a, b), color=c, width=w, raw=True, dur=0.8, sfx=False) for j, (a, b) in enumerate(_MOVES) for c, w in (("rgba(6,8,14,0.75)", 20), ("rgba(255,190,70,0.45)", 16), ("#ffe6a8", 8))],
             *[lit(one={"x": b[0], "y": b[1], "at": 1.05 + 0.35 * j, "r": 34}) for j, (_, b) in enumerate(_MOVES)],
             say(0.5, "서울 안에서 옮기면", 1800, 260, 56, align="right", **FADE),
             big("isa", "‘이사 온 사람’으로 안 셈", 1800, 370, 92, align="right", **FADE), air()]},
         {"at": "geu", "dt": 0.35, "cam": [], "items": [                     # 0.35초 늦게 자름: '안 셈'이 2초 넘게 읽히도록
             street("hp_r_windows", crop=(800, 80, 1920, 728), push=0.03, grade="contrast(1.05) saturate(0.95) brightness(1.08)"), shade("bottom", 0.8, reach=0.55), when(2009),
             say("sal", "집을 살 사람은 서울 안에도 많았다", 960, 740, 100, weight=900, dt=-0.35, **FADE), air()]}]},
    **CUT)

# ---- c3_hh: 불빛 하나가 옆 창으로 (켜지는 순간 '집 1채 → 2채', 2초 넘게 읽히도록 다음 컷은 0.4초 늦게) → 지금 들어오는 문
put(VIS, "c3_hh", [
    near(["one", "apart", "home"]), say("home", "집 1채 → 2채", 960, 742, 96, weight=800, **FADE), air()],
    {"cue": {"one": "한", "apart": "따로", "home": "집은", "seoul": "서울", "t20": "20대는"}, "pic": 0.5, "cam": [(-1, 960, 400, 1.08, 0.5), (0, 1030, 385, 1.15, 5.6)], **QUIET,
     "sfx": [{"cue": "home", "at": 0.0, "type": "m_click", "gain": 0.2}],
     "shots": [{"at": "seoul", "dt": 0.4, "drift": 0.004, "cam": [(-1, 960, 560, 1.0, 0.5), (0, 960, 520, 1.0, 4.8)], "items": [
         _station(960, 700, 2040), shade("top", 0.4, reach=0.7),
         when(2025, "서울역"),
         big("t20", f"+{_man(IN_20S)}", 232, 245, 170, align="left", **FADE), say("t20", "2025년 서울에 들어온 20대 (나간 사람 빼고)", 240, 338, 50, align="left", **FADE), air()]}]}, **SOFT)

# ---- c3_94: 이렇게 많아 보이는데도 모자람
put(VIS, "c3_94", [
    photo("hp_seoul2012_c", x=960, y=480, w=1960, h=1462, zoom=(1, 1), grade="contrast(1.2) brightness(0.86)", vig=False), shade("left", 0.72, reach=0.75), when(2012),
    big("ingu", "인구 ↓", 240, 400, 130, align="left", color="#ffffff", out="bodo", **GONE, **FADE), big("gagu", "가구 ↑", 760, 400, 130, align="left", out="bodo", **GONE, **FADE),
    say("bodo", "100가구에 집", 240, 300, 72, align="left", **FADE), big("h100", f"{SHORT}채도 안 됨", 232, 490, 180, align="left", **FADE),
    note("h100", "2024년, 서울 (보도)", 240, 570, 42, align="left", **FADE), air()],
    {"cue": {"ingu": "인구가", "gagu": "가구", "bodo": "보도된", "h100": "100가구에"}, "cam": [(-1, 960, 520, 1.0, 0.5), (0, 960, 640, 1.0, 9.2)], **QUIET}, drift=0.004, **SOFT)

# ---- c2_one: 다들 고르는 동네까지 겹침 → 전단 셋 가운데 한 장, 쪽지 열 장('열이면'), 더 불러도 팔림 (유리창 한 장면)
put(VIS, "c2_one", [
    pane("c2_one"), _dark(0.35, out="yeo", odt=-0.3, **GONE), big("go", "고르는 동네까지 겹침", 960, 470, 130, color="#ffffff", out="yeo", odt=-0.3, **GONE, **FADE),
    sheet("역 앞 아파트", sub="매매", x=340, y=375, w=470, ts=68, t="yeo", dt=0.12, stick="yeo+0.12", fall="hana+0.12", seed=1),
    sheet("학교 앞 아파트", sub="매매", x=1580, y=375, w=470, ts=68, t="yeo", dt=0.3, stick="yeo+0.3", fall="hana+0.3", seed=2),
    sheet([(0, "좋은 자리 아파트"), ("ttok", "똘똘한 한 채", 100)], sub="매매", x=960, y=375, w=680, ts=82, t="yeo", stick="yeo", seed=9,
          notes=[("jip", 2), ("jip+0.5", 4), ("yeol", 10)], most=10, rise=1.06, pen=("gap", "더 불러도 팔림 ↑")),
    note_key("jip"), air()],
    {"cue": {"go": "고르는", "yeo": "여러", "hana": "하나만", "ttok": "'똘똘한", "jip": "집은", "yeol": "열이면", "gap": "값을"}, "pic": 0.7, **QUIET,
     "cam": [(-1, 960, 440, 1.0, 0.5), (0, 960, 430, 1.05, 7.9), ("jip", 960, 420, 1.11, 6.9)],
     "sfx": [{"cue": "yeo", "at": 0.0, "type": "m_flip", "gain": 0.3}, {"cue": "yeo", "at": 0.2, "type": "m_flip", "gain": 0.24}, {"cue": "hana", "at": 0.12, "type": "m_flip", "gain": 0.34}, {"cue": "hana", "at": 0.3, "type": "m_flip", "gain": 0.26},
             {"cue": "jip", "at": 0.0, "type": "m_flip", "gain": 0.22}, {"cue": "jip", "at": 0.5, "type": "m_flip", "gain": 0.22}, {"cue": "yeol", "at": 0.0, "type": "m_flip", "gain": 0.34},
             {"cue": "gap", "at": 0.0, "type": "m_pen", "dur": 0.9, "gain": 0.28}]}, **SOFT)

# ---- c2_pay: 서울 전체의 평균 15억 ('서울 아파트 평균은'에 먼저 띄워 2.7초 읽힘. 어느 조사인지는 설명란에) → 통장
put(VIS, "c2_pay", [
    sky("hp_iss_seoul_night_n", [[0, [0, 0, 1]]], grade="contrast(1.1) brightness(1.25)"), lit(twinkle=0.7), shade("left", 0.72, reach=0.7), when(2025),
    big("avg", "15억 원 넘음", 232, 470, 190, align="left", **FADE), say("avg", "서울 아파트 평균 · 2025년 12월", 240, 562, 56, align="left", stroke="rgba(5,7,12,0.85)", sw=0.14, **FADE), air()],
    {"cue": {"bodo": "보도를", "avg": "서울", **P3.CUES["book_save"]}, "pic": "bodo", "cam": [(-1, 960, 440, 1.0, 0.5), (0, 1080, 460, 1.14, 5.2)], "sfx": P3.SFX["book_save"], **QUIET,
     "shots": [{"at": "p_month", "dt": -0.2, "cam": [(-1, 960, 440, 1.0, 0.5), (0, 960, 440, 1.07, 3.9)], "items": [P3.book_save(), air()]}]}, drift=0.004, **CUT)
