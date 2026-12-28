"""housing(4편) 화면 a — 0:00~2:01, o_buy … c2_pay (설계 = docs/편/housing/06_샷표.md 2절 앞 16칸, 샷표가 우선).

시각: cue 이름 = 그 낱말을 말하는 때 · 숫자 = '그 그림'이 시작한 때부터 초. 비트 시작부터 센 초(샷표의 '숫자로 못박음')는 _at(초, 그림 시작)으로 뺌.
좌표: 그림칸(가운데 960,440 · 화면 y = 그림칸 y + 100).
우주 → 땅 넘김 셋(o_buy·c1_gu·c2_buyer)은 네모 창(portal) 대신 카메라가 불빛 속으로 파고들며 바뀜(zoom + 앞 그림 cam 3배, 소리 v_whoosh 는 직접).
소리: 자동 소리는 끄고(hook_sfx · trans_sfx) 샷표 소리 칸의 것만 sfx 에 적음. 장소 소리·음악·음량은 _hp_sound.py.
"""
from __future__ import annotations

from . import _hp_parts3 as P3
from ._hp_items import N, air, big, note, photo, put, say, shade, sky, street, when
from ._hp_parts import lit, near, pct, win
from ._hp_parts2 import pane, sheet
from ._hp_script import KB_AVG, SUPPLY_2024, _series
from ._kit import I

VIS: dict = {}
HOOKS: set = set()

# ---------------------------------------------------------------- 화면 숫자 (저장한 시계열에서 셈)
_SE = _series()["서울"]


def _chg(a: str, z: str) -> float:
    return (_SE[z] / _SE[a] - 1) * 100


FALL = f"{round(_chg('202201', '202304'))}%"                          # 2022-01 꼭대기 → 2023-04 바닥
R25 = f"{_chg('202412', '202512'):+.2f}%"
LAST_BIGGER = max(y for y in range(2004, 2025) if _chg(f"{y - 1}12", f"{y}12") > _chg("202412", "202512"))
YRS = f"{2025 - LAST_BIGGER}년"
LOCAL_DOWN = 4                                                       # 지방 4년 연속 하락 (아래에서 확인)
_JB = _series()["지방권"]
assert all(_JB[f"{y}12"] < _JB[f"{y - 1}12"] for y in range(2022, 2022 + LOCAL_DOWN)) and _JB["202112"] > _JB["202012"]
UP = {g: round(10e8 * float(pct(g, 2025).strip("%+")) / 100) for g in ("송파구", "도봉구")}   # 10억 원 집에 구 평균만큼
assert (FALL, R25, YRS) == ("-11%", "+8.98%", "19년") and 200_000_000 < UP["송파구"] < 300_000_000 and UP["도봉구"] == 9_000_000
assert KB_AVG > 1.5e9 and 93 < SUPPLY_2024 < 94
OUT_SEOUL, IN_20S = 26_800, 35_900                                   # F67 2025년 순이동 (명): 서울 나간 쪽이 더 많음 · 20대는 들어온 쪽이 더 많음


def _man(n: int) -> str:
    return f"{n // 10_000}만 {n % 10_000:,}명"


def _at(t: float, start: float) -> float:
    """비트 시작부터 t 초 → start 초에 시작한 그림의 시각."""
    return round(t - start, 2)


def _zoomed(it: dict, z0: float, z1: float) -> dict:
    """street 조각의 다가감·물러남을 직접 정함 (배율 z0 → z1, 걸리는 시간 = kb)."""
    return {**it, "zoom": [z0, z1]}


def _arc(a, b, up=0.22, n=18) -> list:
    """두 점을 잇는 휜 선 (위로 up 비율만큼 볼록)."""
    (x0, y0), (x1, y1) = a, b
    cx, cy = (x0 + x1) / 2 + (y1 - y0) * up, (y0 + y1) / 2 - (x1 - x0) * up
    return [[round((1 - k) ** 2 * x0 + 2 * k * (1 - k) * cx + k * k * x1, 1), round((1 - k) ** 2 * y0 + 2 * k * (1 - k) * cy + k * k * y1, 1)] for k in (i / n for i in range(n + 1))]


FADE = {"enter": "fade"}
STAMP = {"enter": "slap", "from": 1.55, "spin": 0, "dur": 0.2}        # 도장처럼 내려찍힘 (기울기·떨림 없음)
QUIET = {"hook_sfx": False}                                          # 훅 첫머리 자동 '쿵' 끔

# ============================================================ 오픈
# ---- o_buy: 우주 불빛 → 그 속의 아파트 줄 → 같은 쪽으로 몰려가는 꼬리등
put(VIS, "o_buy", [
    sky("hp_iss66", [[0, [0, 0, 1]]], grade="contrast(1.12) brightness(1.18)"), lit(twinkle=True), shade("left", 0.45),
    when("2022년 3월 서울", out=3.05, outIn="fade"),
    say(0, "2022년 1월에 산 서울 아파트, 한때 평균", 240, 520, 52, align="left", out=3.05, outIn="fade", odur=0.25, **N),
    big(0, FALL, 232, 760, 260, align="left", out=3.05, outIn="fade", odur=0.25, **{"enter": "none"}),
    air()],
    {"cue": {"geu": "그", "p11": "11%", "hapil": "하필"}, "cam": [(0, 1150, 330, 1.18, 3.2), (3.15, 1288, 246, 3.4, 1.25)], **QUIET,   # QUIET: 0초 자동 도장 대신 아래 m_sub 한 번 (샷표)
     "sfx": [{"at": 0, "type": "m_sub", "gain": 0.5}, {"cue": "geu", "at": 0.0, "type": "v_whoosh", "gain": 0.24}, {"cue": "p11", "at": 0.0, "type": "m_stamp", "gain": 0.6}],
     "shots": [
         {"at": "geu", "trans": "zoom", "zoomAt": [960, 540], "trDur": 1.1, "drift": 0.004, "cam": [(-1, 960, 440, 1.0, 0.5), (0, 960, 500, 1.0, 3.2)], "items": [
             photo("hp_cm_aptrows", x=960, y=660, w=2040, h=1530, zoom=(1, 1), grade="contrast(1.06) saturate(0.85) brightness(0.8)", vig=False),
             shade("left", 0.6), shade("bottom", 0.7, reach=0.3),
             when("2007 서울", t=1.0, **{"in": "fade"}),
             say("p11", "한때 서울 평균", 240, 520, 48, align="left", **FADE),
             big("p11", FALL, 232, 760, 260, align="left", **STAMP), air()]},
         {"at": "hapil", "cam": [], "items": [
             street("hp_c_tail_left", crop=(0, 430, 960, 985), push=0.03), shade("top", 0.72, reach=0.62),
             when("2013 서울"), say(0.12, "2022년 1월 = 그때까지 가장 비쌌던 달", 240, 312, 60, align="left", **FADE), air()]}]},
    drift=0.004)

# ---- o_say: 줄었다는데 열차는 들어옴 → 유리창에 붙은 '서울' 한 장, 쪽지 우수수
put(VIS, "o_say", [
    street("hp_c_subway_arrive1", push=0.0), shade("left", 0.72, reach=0.62),
    when("2009 서울"), say("juldt", "주민등록 인구, 2020년부터 감소", 240, 310, 56, align="left", **FADE), air()],
    {"cue": {"juldt": "인구는", "seoul": "서울은"}, "pic": -0.4, **QUIET,
     "sfx": [{"cue": "seoul", "at": _at(8.35, 6.69), "type": "m_flip", "gain": 0.24}, {"cue": "seoul", "at": _at(8.7, 6.69), "type": "m_flip", "gain": 0.24},
             {"cue": "seoul", "at": _at(9.0, 6.69), "type": "m_flip", "gain": 0.42}],
     "shots": [{"at": "seoul", "cam": [(0, 960, 430, 1.1, 3.3)], "items": [
         pane("o_say"), sheet("서울", None, 960, 420, 620, h=470, ts=120, nw=158, gapT=0.035, flood=True, notes=[(_at(8.35, 6.69), 1), (_at(8.7, 6.69), 2), (_at(8.98, 6.69), 20)]), air()]}]},
    trans="cut", hardcut=True)

# ---- o_2025: 나가는 뒷모습과 빈 우편함 → 하늘에서 내려오며 솟는 아파트
put(VIS, "o_2025", [
    _zoomed(street("hp_a_mailbox_out", off=0.5, fx=0.56, fy=0.4, kb=5.0, grade="brightness(1.35) contrast(1.02) saturate(0.8)"), 1.85, 2.2), shade("left", 0.55, reach=0.6),
    when("2013 서울"),
    say("seo", "2025년 서울, 나간 사람이", 240, 330, 48, align="left", **FADE),
    say("tteo", f"{_man(OUT_SEOUL)} 더 많음", 240, 412, 64, align="left", weight=800, **FADE), air()],
    {"cue": {"seo": "서울은", "tteo": "떠난", "baro": "바로", "y19": "19년"}, **QUIET,
     "sfx": [{"at": 0.75, "type": "m_knock", "gain": 0.34}, {"cue": "y19", "at": 0.0, "type": "m_sub", "gain": 0.5}, {"cue": "y19", "at": 0.02, "type": "m_stamp", "gain": 0.6}],
     "shots": [{"at": "baro", "drift": 0.004, "cam": [(-1, 960, 465, 1.18, 0.5), (0.3, 1150, 505, 1.18, 1.4)], "items": [
         street("hp_b_river_rise", off=0.4, z=2.05, fx=1.0, fy=0.34, push=0.0, grade="brightness(0.86) contrast(1.36) saturate(1.05)"), shade("left", 0.55),
         when("2013 서울", out=_at(9.05 + 0.2, 5.04), outIn="fade"),
         big("y19", YRS, 232, 445, 240, align="left", out=_at(9.05 + 0.2, 5.04), outIn="fade", **STAMP),
         say("y19", "만에 가장 크게 오른 아파트값", 240, 530, 56, align="left", dt=0.25, out=_at(9.05 + 0.2, 5.04), outIn="fade", **FADE), air()]}]},
    trans="cut", hardcut=True)

# ---- o_q: 답이 없는 그림 (글은 때 표시뿐)
put(VIS, "o_q", [sky("hp_iss_seoul_day", [[0, [0, 0, 1]]], grade="contrast(1.2) brightness(1.55)"), lit(twinkle=0.7), when("2025년 3월 서울", 0.45, out=5.43 + 0.6 - 0.5 - 0.25, outIn="fade", **{"in": "fade"}), air()],
    {"pic": 0.5, "camera": ("away", 1010, 420, 1.2), **QUIET}, trans="dissolve", trans_fixed=True, trans_sfx=False, drift=0.004)

# ============================================================ 1장
# ---- c1_split: 밤의 지도 → 같은 자리의 진짜 사진
SEOUL = (556, 327)                                                   # 지도와 사진이 맞물릴 때 서울 불빛의 그림칸 자리 (둘 다 여기로 맞춤)
put(VIS, "c1_split", [
    _zoomed(street("hp_bm_korea", fx=0.46, fy=0.0425, kb=3.9, grade="contrast(1.02) brightness(1.15)", vig=0.2), 3.0, 3.4),
    when("위성 지도", 0.45, **{"in": "fade"}), say("local", f"지방 아파트값, {LOCAL_DOWN}년 연속 하락", 1130, 330, 52, align="left", **FADE), air()],
    {"cue": {"local": "아파트값이", "seoul": "서울은"}, "pic": 0.6, **QUIET,
     "sfx": [{"cue": "seoul", "at": 0.0, "type": "m_place", "gain": 0.26}],
     "shots": [{"at": "seoul", "group": "korea", "drift": 0.004, "cam": [(-1, 960, 440, 1.0, 0.5), (0, 960, 430, 1.05, 2.6)], "items": [
         photo("hp_iss37", x=976, y=407, w=2300, h=1530, zoom=(1, 1), grade="contrast(1.0) brightness(1.12)", vig=False), lit(twinkle=0.6),
         when("2013년", out=_at(7.03 + 4.0, 4.43)),
         big(_at(5.6, 4.43), R25, 992, 420, 190, align="left", out=_at(7.03 + 0.6, 4.43), outIn="fade", **STAMP),
         say(_at(5.6, 4.43), "2025년 서울 평균", 1000, 510, 48, align="left", dt=0.2, out=_at(7.03 + 0.6, 4.43), outIn="fade", **FADE), air()]}]},
    trans="dissolve", trans_fixed=True, trans_sfx=False)

# ---- c1_gu: 서울 불빛으로 다가감 → 창 25개
put(VIS, "c1_gu", [], {
    "hold": True, "cue": {"gajang": "가장", "sp": "22.5%", "db": "도봉구는", "dn": "0.9%밖에"}, **QUIET, "cam": [(0, 760, 420, 1.25, 4.1), (4.05, *SEOUL, 3.4, 1.25)],
    "sfx": [{"cue": "gajang", "at": 0.0, "type": "v_whoosh", "gain": 0.24}, {"cue": "sp", "at": 0.0, "type": "m_click", "gain": 0.2, "pitch": 1.15}, {"cue": "db", "at": 0.0, "type": "m_click", "gain": 0.18, "pitch": 0.85}],
    "shots": [{"at": "gajang", "trans": "zoom", "zoomAt": [960, 540], "trDur": 1.1, "drift": 0.02, "cam": [(1.3, 1180, 470, 1.18, 1.2), (3.5, 1010, 330, 1.18, 0.9)],
               "items": [win(2025, focus=[("sp", "송파구"), ("db", "도봉구", None, "dn")], label=(1.3, None)), air()]}]})

# ---- c1_ten: 같은 10억, 다르게 고쳐 쓴 값
put(VIS, "c1_ten", [
    pane("c1_ten"),
    sheet("송파구 아파트", "10억", 545, 400, 640, strike=["eok2"], fix=[("eok2", "+2억 원 넘게", 122)], seed=1),
    sheet("도봉구 아파트", "10억", 1380, 400, 640, fix=[(_at(8.2, 1.10), f"+{UP['도봉구'] // 10_000}만 원", 122)], seed=2),
    sheet("구 평균만큼 올랐다면", None, 960, 735, 500, h=88, ts=46, seed=3), air()],
    {"cue": {"same": "똑같이", "eok2": "2억"}, "pic": "same",
     "sfx": [{"at": 0.15, "type": "m_flip", "gain": 0.3}, {"at": 0.5, "type": "m_flip", "gain": 0.26}, {"cue": "eok2", "at": 0.0, "type": "m_pen", "dur": 0.7, "gain": 0.3},
             {"at": _at(8.2, 1.10), "type": "m_pen", "dur": 0.6, "gain": 0.24}]},
    trans="dissolve", trans_fixed=True, trans_sfx=False)

# ============================================================ 2장
# ---- c2_buyer: 옆 골목 사람 → 서울 안에서만 이어지는 선 → 차가 가득한 큰길
_MOVES = [((730, 475), (605, 385)), ((760, 215), (730, 475)), ((690, 610), (560, 500))]
put(VIS, "c2_buyer", [
    street("hp_a_walk_right", crop=(880, 90, 1920, 691), push=0.03, grade="contrast(1.06) saturate(0.85) brightness(0.88)"), shade("top", 0.45, reach=0.35), shade("bottom", 0.6, reach=0.55),
    when("2013 서울", 1.3, **{"in": "fade"}),
    big("yeo", "10명 중 8명", 1800, 690, 170, align="right", **FADE),
    say("yeo", "이미 서울에 살던 사람", 1800, 770, 52, align="right", dt=0.2, **FADE),
    note("bodo", "2024년 통계, 보도", 240, 770, 38, align="left", **FADE), air()],
    {"cue": {"yeo": "여덟은", "bodo": "보도에", "an": "안에서", "se": "세지", "geu": "그러니"}, "pic": 0.5, **QUIET, "sfx": [{"cue": "geu", "at": 0.0, "type": "v_whoosh", "gain": 0.24}],
     "shots": [
         {"at": "an", "dt": -0.35, "drift": 0.004, "cam": [(0, 960, 440, 1.0, 0.5), (_at(11.25, 7.89), 625, 455, 3.2, 1.25)], "items": [
             sky("hp_iss62", [[0, [0, 0, 1]]], grade="contrast(1.06) brightness(0.92) saturate(0.8)"), lit(twinkle=0.5), when("2020년 서울", out=_at(11.2, 7.89)),
             *[I("line", 0.3 + 0.4 * j, pts=_arc(a, b), color=c, width=w, raw=True, dur=0.8, sfx=False) for j, (a, b) in enumerate(_MOVES) for c, w in (("rgba(6,8,14,0.75)", 20), ("rgba(255,190,70,0.45)", 16), ("#ffe6a8", 8))],
             *[lit(one={"x": b[0], "y": b[1], "at": 1.05 + 0.4 * j, "r": 34}) for j, (_, b) in enumerate(_MOVES)],
             say(0.5, "서울 안에서 옮기면", 1016, 330, 48, align="left", out=_at(11.1, 7.89), outIn="fade", odur=0.25, **FADE),
             big("se", "이사 온 사람 0명", 1008, 480, 120, align="left", out=_at(11.1, 7.89), outIn="fade", odur=0.25, **FADE), air()]},
         {"at": "geu", "trans": "zoom", "zoomAt": [960, 540], "trDur": 1.1, "drift": 0.02, "cam": [(0, 960, 430, 1.06, 5.4)], "items": [
             street("hp_a_blvd", rate=0.5, crop=(280, 60, 1480, 754), push=0.03, grade="contrast(1.05) saturate(0.9) brightness(0.88)"), shade("top", 0.5, reach=0.5),
             when("2013 서울", t=1.0, out=_at(16.27 + 0.2, 11.38), outIn="fade", **{"in": "fade"}), air()]}]},
    trans="cut", hardcut=True)

# ---- c3_hh: 불빛 하나가 옆 창으로 → 지금 들어오는 문
put(VIS, "c3_hh", [
    near(["one", "apart", "home"]), say("two", "집 1채 → 2채", 960, 770, 92, weight=800, **FADE), air()],
    {"cue": {"one": "한", "apart": "따로", "home": "집은", "two": "두", "seoul": "서울", "t20": "20대는"}, "pic": 0.5, "cam": [(0, 1040, 440, 1.06, 5.6)], **QUIET,
     "sfx": [{"cue": "home", "at": 0.0, "type": "m_click", "gain": 0.2}],
     "shots": [{"at": "seoul", "drift": 0.004, "cam": [(-1, 960, 420, 1.0, 0.5), (0, 960, 520, 1.0, 5.0)], "items": [
         photo("hp_seoulstn2025", x=1445, y=751, w=2900, h=3867, zoom=(1, 1), grade="contrast(1.04)", vig=False), shade("top", 0.42, reach=0.75),
         when("2025년 서울역", out=_at(11.22, 6.41), outIn="fade"),
         big("t20", "20대는 들어온 사람이 더 많음", 240, 540, 92, align="left", out=_at(11.22, 6.41), outIn="fade", **FADE),
         say("t20", f"서울 20대 +{_man(IN_20S)} · 2025년", 240, 620, 44, align="left", dt=0.25, out=_at(11.22, 6.41), outIn="fade", **FADE), air()]}]},
    trans="dissolve", trans_fixed=True, trans_sfx=False)

# ---- c3_94: 이렇게 많아 보이는데도 모자람
put(VIS, "c3_94", [
    photo("hp_cm_seoul2012", x=960, y=480, w=1960, h=1462, zoom=(1, 1), grade="contrast(1.2) brightness(0.94)", vig=False), shade("left", 0.6),
    when("2012년", 0.4, out=8.16, outIn="fade", **{"in": "fade"}),
    say("h100", "100가구에 집", 240, 330, 52, align="left", out=8.16, outIn="fade", **FADE),
    big(7.1, f"{int(SUPPLY_2024) + 1}채", 232, 560, 230, align="left", out=8.16, outIn="fade", **FADE),
    note(7.1, "2024년, 보도", 240, 640, 38, align="left", dt=0.25, out=8.16, outIn="fade", **FADE), air()],
    {"cue": {"h100": "100가구에"}, "cam": [(0, 960, 640, 1.0, 8.4)], **QUIET}, trans="dissolve", trans_fixed=True, trans_sfx=False, drift=0.004)

# ---- c2_one: 다들 같은 곳으로 가는 길 → 여섯 장 가운데 한 장, 쪽지 열 장
_OFF = [("역 앞 아파트", 432, 185), ("학교 앞 아파트", 960, 142), ("공원 옆 아파트", 1488, 185), ("방 셋 아파트", 432, 662), ("언덕 위 아파트", 1488, 662)]
put(VIS, "c2_one", [
    street("hp_b_apt_lane", crop=(700, 0, 1840, 659), push=0.0, grade="contrast(1.08) saturate(0.95) brightness(0.82)"), shade("left", 0.5),
    when("2013 서울", 0.4, out=3.02, outIn="fade", **{"in": "fade"}), air()],
    {"cue": {"yeoreo": "여러", "hana": "하나만", "ttok": "'똘똘한", "jip": "집은", "yeol": "열이면"}, **QUIET,
     "sfx": [{"cue": "hana", "at": 0.12, "type": "m_flip", "gain": 0.34}, {"cue": "hana", "at": 0.36, "type": "m_flip", "gain": 0.26}, {"cue": "hana", "at": 0.6, "type": "m_flip", "gain": 0.18},
             {"cue": "jip", "at": 0.0, "type": "m_flip", "gain": 0.22}, {"cue": "jip", "at": 0.5, "type": "m_flip", "gain": 0.22}, {"cue": "jip", "at": 0.9, "type": "m_flip", "gain": 0.22},
             {"cue": "yeol", "at": 0.0, "type": "m_flip", "gain": 0.34}, {"at": 11.4, "type": "m_pen", "dur": 0.4, "gain": 0.28}],
     "shots": [{"at": "yeoreo", "trans": "dissolve", "trans_fixed": True, "trans_sfx": False, "cam": [(_at(8.7, 3.3), 960, 410, 1.2, 3.7)], "items": [
         pane("c2_one", rate=0.52, need=10.5),
         *[sheet(s, "부르는 값", x, y, 440, ts=52, vs=72, off=f"hana+{0.12 * (j + 1):.2f}", seed=j + 1) for j, (s, x, y) in enumerate(_OFF)],
         sheet([(0, "좋은 자리 아파트"), ("ttok", "똘똘한 한 채", 88)], "부르는 값", 960, 430, 620, ts=60, vs=84, strike=[_at(11.4, 3.3)], up=_at(11.65, 3.3),
               notes=[("jip", 1), ("jip+0.5", 3), ("jip+0.9", 5), ("yeol", 10)], seed=9), air()]}]},
    trans="dissolve", trans_fixed=True, trans_sfx=False)

# ---- c2_pay: 가도 가도 낮아지지 않는 담 → 통장
put(VIS, "c2_pay", [
    street("hp_a_wall_road", off=2.0, crop=(840, 0, 1920, 625), push=0.03), shade("left", 0.62, reach=0.7),
    when("2013 서울"),
    big("eok15", "15억 원 넘음", 232, 420, 170, align="left", out=_at(7.6, 1.33), **FADE),
    note("eok15", "서울 아파트 평균 · KB부동산 2025년 12월", 240, 500, 40, align="left", dt=0.2, out=_at(7.6, 1.33), **FADE), air()],
    {"cue": {"gap": "값이", "eok15": "15억", **P3.CUES["book_save"]}, "pic": "gap", "sfx": P3.SFX["book_save"], **QUIET,
     "shots": [{"at": "p_month", "dt": -0.2, "items": [P3.book_save(), air()]}]},
    trans="cut", hardcut=True)
