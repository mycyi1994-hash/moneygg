"""housing(4편) 화면 가운데 토막 — c6_cap … c4_8y (2:01~4:05, 3장과 정점). 설계 = docs/편/housing/06_샷표.md, 도우미 = _hp_items · _hp_parts*.

그림판(group): cap(유리창 막대) → stack(막대 앞에 집·현금) → wall(창 25개, 켜졌다 꺼짐) → sky(2022년 하늘 + 꺾은선) → kitchen(부엌 통장) → rent(중개소 격자) → sky(돌아옴) → 비탈 골목.
시각: 조각의 숫자 = 그 그림(샷)이 시작한 때부터. 낱말의 비트 안 시각은 06t_실제시각.md (목소리 다시 합성하면 '못박음' 이라 적은 숫자만 고칠 것).
"""
from __future__ import annotations

import csv

from . import _hp_items as H
from . import _hp_parts3 as P3
from ._hp_items import RED, WHITE, air, big, photo, put, shade, sky, street, when
from ._hp_parts import clicks, lit, order, win, win_more
from ._hp_parts2 import grid, pane
from ._kit import DATA, I

VIS: dict = {}


def say(t, s, x, y, size=52, **kw) -> dict:
    """글·단서는 종이처럼 튀어 들어오지 않고 옅게 떠오름 (진짜 영상 위에서 기울며 붙으면 스티커처럼 보임)."""
    return H.say(t, s, x, y, size, **{"enter": "fade", "dur": 0.3, **kw})


def note(t, s, x, y, size=38, **kw) -> dict:
    return H.note(t, s, x, y, size, **{"enter": "fade", "dur": 0.3, **kw})


# ---------------------------------------------------------------- 셈 (화면 숫자는 모두 여기서 맞는지 봄)
with open(DATA / "hp_reb_apt_sale_index.csv", encoding="utf-8") as _f:
    SEOUL = {r["month"]: float(r["index_2026_06_eq_100"]) for r in csv.DictReader(_f) if r["region"] == "서울"}
MON = [f"{y}{m:02d}" for y in range(2003, 2027) for m in range(1, 13) if f"{y}{m:02d}" in SEOUL]


def _back(top: str) -> tuple[str, int]:
    """꼭대기 달 → (그 값을 처음 되찾은 달, 걸린 달 수)."""
    i = MON.index(top)
    j = next(k for k in range(i + 6, len(MON)) if SEOUL[MON[k]] >= SEOUL[top] and min(SEOUL[m] for m in MON[i:k]) < SEOUL[top] * 0.95)
    return MON[j], j - i


TOP, LOW = "202201", "202304"
assert SEOUL[TOP] == max(SEOUL[m] for m in MON if m <= TOP) and SEOUL[LOW] == min(SEOUL[m] for m in MON if m > TOP)
END, N_BACK = _back(TOP)
assert END == "202510" and divmod(N_BACK, 12) == (3, 9)              # '3년 9개월'
assert _back("200809")[1] == 8 * 12 + 2                             # '8년 2개월'
assert round((SEOUL[LOW] / SEOUL[TOP] - 1) * 100) == -11            # 10억 → '-1억 1천만 원'
UP = (SEOUL["202512"] / SEOUL["202507"] - 1) * 100
assert 4 < UP < 4.5                                                 # '+4% 넘게'
assert 575 / 25 == 23 and round(3812 / 25) == 152                   # 2022년 10월 · 2024년 10월 서울 아파트 거래량 ÷ 25개 구 (F93·F117)

# ---------------------------------------------------------------- 정점 꺾은선 (c4_jan · c4_8y 가 한 틀, 샷표 3.2절)
GX0, GX1, GY0, GY1, VMAX, BASE = 300, 1700, 230, 640, 14, 80
SPAN = MON.index(END) - MON.index(TOP)


def _gx(m: str) -> float:
    return GX0 + (GX1 - GX0) * (MON.index(m) - MON.index(TOP)) / SPAN


def _gy(m: str) -> float:
    return GY1 - (GY1 - GY0) * (SEOUL[m] - BASE) / VMAX


def curve(t, a: str, b: str, draw: list, color: str, fill: str, **kw) -> dict:
    """서울 아파트 지수 a~b 달. 달과 달 사이를 잘게 나눠 펜 끝이 뚝뚝 끊기지 않음."""
    i, j, k = MON.index(a), MON.index(b), 14
    pts = []
    for m in range(i, j + 1):
        u, v = (m - MON.index(TOP)) / SPAN, SEOUL[MON[m]] - BASE
        if m > i:
            u0, v0 = pts[-1]
            pts += [[round(u0 + (u - u0) * q / k, 5), round(v0 + (v - v0) * q / k, 4)] for q in range(1, k)]
        pts.append([round(u, 5), round(v, 4)])
    return I("gr_line", t, pts=pts, vmax=VMAX, x=(GX0 + GX1) / 2, y=(GY0 + GY1) / 2, w=GX1 - GX0, h=GY1 - GY0, draw=draw, color=color, fill=fill,
             light=True, depth=0, **{"in": "none", **kw})


TIP = (round(_gx(LOW)), round(_gy(LOW)))
assert abs(TIP[0] - 767) <= 1 and abs(TIP[1] - 583) <= 1, TIP          # 불빛 하나 = 화면 속으로 들어가는 자리


def _axis(t, **kw) -> dict:
    return I("line", t, pts=[[GX0, GY1], [GX1, GY1]], color="rgba(235,240,248,0.5)", width=2, raw=True, depth=0, **{"in": "fade", **kw})




def pool(t, x, y, r=560, a=0.62, **kw) -> dict:
    """글 뒤 옅은 그늘 (둥글게 번짐). 글보다 앞 순서에."""
    return I("nxthumb_grad", t, x=x, y=y, w=r * 2.2, h=r * 1.12, dir="r", r=r, stops=[[0, f"rgba(4,7,13,{a})"], [0.55, f"rgba(4,7,13,{round(a * 0.68, 2)})"], [1, "rgba(4,7,13,0)"]],
             depth=0, dt=-0.3, dur=0.5, **{"in": "fade", **kw})


# ================================================================ 3장: 2025년, 대출을 묶어도
# c6_cap 숨(달리는 저녁 거리) → 유리창 막대 9억 → 초록불  · 유리창 rate 0.36 = 원본 3.0초까지만 (그 뒤엔 뒤집힌 편의점·햄버거·전화번호 간판이 크게 읽힘)
put(VIS, "c6_cap", [
    street("hp_b_tower_dusk", z=1.08, fx=0.5, fy=0.0, push=0), shade("left", 0.55, reach=0.42), when("2013 서울"), air()],
    {"cue": {"so": "그래서", **P3.CUES["stack_cap"], "but": "그런데", "four": "4%"}, "hook_cue": "so", "hook_sfx": False,
     "sfx": P3.SFX["stack_cap"],
     "shots": [
         {"at": "p_max", "group": "cap", "items": [pane("c6_cap", rate=0.36), P3.stack_cap(), note("p_nine", "한도까지 다 빌렸을 때", 1240, 640, 40), air()]},
         {"at": "but", "camera": "push", "items": [
             street("hp_c_night_avenue1", z=1.2, fx=0.4, fy=0.0, push=0), when("2013 서울"),
             big("four", "+4% 넘게", 240, 420, 190, align="left"), say("four", "2025년 7월 → 12월, 서울 평균", 250, 500, 48, align="left"), air()]},
     ]},
    trans="dissolve", trans_fixed=True, trans_sfx=False)

# c6_move 빈칸 9억에 '내 집'이 들어감
GLASS_MOVE = [("hp_a_wall_road", 0, 10), ("hp_b_tower_dusk", 2, 6, 1.5, 0.95, 0.0)]   # 둘째 구간은 가로수·건물 쪽으로 (가운데는 빈 하늘이 유리창 절반을 채움)
put(VIS, "c6_move", [pane("c6_move", seq=GLASS_MOVE), P3.stack_move(), note("p_five", "세금·수수료는 뺀 예시 계산", 1800, 745, 40, align="right", out=14.7, odur=0.3, outIn="fade"), air()],
    {"cue": {**P3.CUES["stack_move"]}, "sfx": P3.SFX["stack_move"], "pic": -0.5, "hook_sfx": False, "cam": [(9.0, 900, 470, 1.16, 6.0)]},
    group="stack", trans="cut", hardcut=True)

# c6_cash 전부 현금 → 강남구 → 같은 막대 셋 → 한국은행 → 창 스물다섯이 켜짐
put(VIS, "c6_cash", [P3.stack_cash()],
    {"hold": True, "hook_sfx": False, "cam": [(0, 880, 470, 1.09, 3.2)],
     "cue": {**P3.CUES["stack_copies"], "that": "그해", "bok": "한국은행", "home": "집이"},
     "sfx": P3.SFX["stack_cash"] + P3.SFX["stack_copies"],
     "shots": [
         {"at": "that", "items": [street("hp_a_towers_high", rate=0.62, crop=(845, 0, 1918, 620), push=0, grade="contrast(1.18) saturate(1.0) brightness(0.94)", grainA=0.02), shade("left", 0.5, reach=0.4), when("2013 강남구"), air()]},
         {"at": "p_cash", "resume": "stack", "items": [P3.stack_copies(xs=(950, 1550, 350))], "cam": [(0, 960, 440, 1.0, 0.5)]},
         {"at": "bok", "trans": "dissolve", "trans_fixed": True, "trans_sfx": False, "items": [
             photo("hp_cm_bok_museum", zoom=(1, 1), w=2949, h=2221, x=1284, y=447), shade("bottom", 0.7), when("2024년"),
             say(0.5, "전부터 쌓여 있던 돈", 960, 640, 76), note(0.5, "한국은행 블로그 2025년 12월", 960, 710, 40), air()],
          "cam": [(0, 960, 225, 1.05, 3.5)]},
         {"at": "home", "group": "wall", "items": [win(2025, on=("home", 2.5, "송파구"), floor=0.5), air()],
          "cam": [(-1, 1100, 440, 1.3, 0.5), (0, 960, 440, 1.0, 2.8)]},
     ]})

# ================================================================ 4장: 2022년 — 창이 하나씩 꺼지고, 어둠, 쾅
OFF = (4.5, 8.7, 2.0)                                               # 못박음: '통째로' 4.47 → '하나도' 8.69
_ck = clicks(*OFF)
assert len(_ck) == 25 and order(2022)[-1] == "서초구"
put(VIS, "c3_but", [
    win_more(year=[("y", 2022)], off=OFF, quiet=[(8.6, 10.2, "left", 0.5)]),
    big(OFF[1], "버틴 구 0곳", 240, 480, 150, align="left", color=WHITE, enter="fade", dur=0.25, out=10.2, odur=0.5, outIn="fade")],
    {"hold": True, "hook_sfx": False, "cue": {"y": "2022년에는"}, "cam": [(0, 926, 440, 1.05, 9.5)],     # 아주 천천히 다가감 (연도 글자는 제자리). 딸깍은 비트 음량 -9dB 가 같이 눌러 크게 적음
     "sfx": [{"at": t, "type": "m_click", "dur": 0.14, "gain": round(0.37 + 0.25 * i / 24, 3), "pitch": round(1.0 - 0.16 * i / 24, 3)} for i, t in enumerate(_ck)]})

# c4_jan 정적 3.5초 → 하늘 쾅 → 선이 내려가고 도시가 어두워짐 → 불빛 하나
SKY_T = 17.1 - 3.47 + 0.9                                                  # 이 하늘이 화면 속으로 넘어가는 때 (c4_bill pic 0.9), 글은 0.3초 앞에 모두 내림
GONE = dict(out=round(SKY_T - 0.3, 2), odur=0.25, outIn="fade")
HIT = -0.28                                                         # 악보 heart 의 쿵 = '맨' 0.28초 앞 (_hp_sound) — 그림도 같은 순간에
put(VIS, "c4_jan", [win_more(label=False, breeze="강남구", sweep=[(0.3, 3.4, 0.3)])],
    {"hold": True, "hook_sfx": False, "cue": {"first": "맨", "y": "2022년", "ten": "10억"}, "hook_cue": "first",
     "sfx": [{"cue": "first", "at": HIT, "type": "m_sub", "gain": 0.95}, {"at": 15.7, "type": "m_sub", "gain": 0.5}],
     "shots": [
         {"at": "first", "dt": HIT, "group": "sky", "cam": [(0, 1080, 390, 1.14, 13.5)], "items": [
             sky("hp_iss66", [[0, [0, 0, 1]]]),
             lit(twinkle=True, dim=[[6.0, .2], [7.4, .28], [8.6, .36], [9.8, .44], [11.1, .5], [12.1, .56]], one={"x": TIP[0], "y": TIP[1], "at": 11.4}),
             _axis(6.1), curve(6.4, TOP, LOW, [[6.5, 0], [11.1, 1]], RED, "rgba(255,107,94,0.13)"),
             when("2022년 3월 서울", **GONE),
             big("y", "2022년 1월", 240, 640, 100, align="left", color=WHITE, enter="fade", out=5.8, odur=0.4, outIn="fade"),
             note(6.4, "2022년 1월", 240, GY1 + 52, 38, align="left", **GONE), note(11.1, "2023년 4월", TIP[0], GY1 + 52, 38, **GONE),
             note(6.4, "세로축은 80부터", GX1, GY1 + 52, 36, align="right", **GONE),
             say("ten", "10억 원에 샀다면", 1300, 330, 60, **GONE), big(12.1, "-1억 1천만 원", 1300, 500, 160, **GONE),
             note(12.1, "서울 평균", 1300, 575, 42, **GONE), air()]},
     ]})

# c4_bill 불빛 하나 속 부엌
put(VIS, "c4_bill", [P3.kitchen(dark="p_dark"), P3.book_interest(), air()],
    {"cue": {**P3.CUES["book_interest"]}, "sfx": P3.SFX["book_interest"], "pic": 0.9, "hook_sfx": False, "cam": [(1.3, 900, 520, 1.1, 9.5)]},
    group="kitchen", trans="portal", portal=[TIP[0] - 109, TIP[1] + 50, TIP[0] + 109, TIP[1] + 150])

# c4_why 통장을 덮고 창밖으로 → 23장에서 멈추는 딱지
SOLD = 2.05                                                         # '10월' 7.49 → '스물세' 9.55
put(VIS, "c4_why", [P3.book_close()],
    {"hold": True, "hook_sfx": False, "cam": [(0, 960, 300, 1.24, 3.1)], "cue": {"loan": "대출", "money": "돈", "oct": "10월", "n23": "스물세", "ever": "역대"},
     "sfx": P3.SFX["book_close"] + [{"cue": "money", "at": 0, "type": "m_stamp", "gain": 0.26}]
     + [{"cue": "oct", "at": round(SOLD * i / 22, 3), "type": "m_click", "dur": 0.12, "gain": 0.2, "pitch": round(0.92 + 0.05 * (i % 3), 2)} for i in range(23)],
     "shots": [
         {"at": "loan", "trans": "portal", "trans_sfx": False, "group": "rent", "cam": [(0, 960, 440, 1.06, 10.0)], "items": [
             pane("c4_why"), grid("팝니다", 10, 6, sold=("oct", f"oct+{SOLD}", 23), quiet=("n23-0.5", [1000, 0, 1920, 880]), split=5),
             pool("n23", 1420, 500, r=470, a=0.6), big("n23", "23채", 1420, 440, 240), note("n23", "2022년 10월 · 575건 ÷ 25개 구", 1420, 530, 42),
             note("ever", "2024년 10월에는 152채꼴", 1420, 640, 42, color=WHITE), air()]},
     ]})

# c4_8y 다시 하늘: 비워 둔 오른쪽 3분의 2를 선이 올라감 → 비탈 골목 8년 2개월
OLD = dict(out="old", odt=-0.35, odur=0.3, outIn="fade")                # 녹아들기 전에 앞 글을 내림 (두 글이 겹쳐 보이지 않게)
put(VIS, "c4_8y", [
    lit(dim=[[2.0, .46], [3.3, .38], [4.6, .3], [5.9, .22], [7.5, .12]]), pool("y3", 990, 335, **OLD),
    curve(1.5, LOW, END, [[1.9, 0], [7.4, 1]], WHITE, "rgba(233,240,250,0.13)"),
    when("2022년 3월 서울", **OLD),
    note(0, "2022년 1월", 240, GY1 + 52, 38, align="left", enter="none", **OLD), note(0, "2023년 4월", TIP[0], GY1 + 52, 38, enter="none", **OLD),
    note(7.2, "2025년 10월", GX1, GY1 + 52, 38, **OLD),
    say("y3", "산 값을 되찾기까지, 서울 평균 (이자 빼고)", 990, 232, 46, **OLD), big("y3", "3년 9개월", 980, 402, 168, **OLD)],
    {"cue": {"y3": "3년", "old": "2008년", "y8": "8년", "s30": "서른에"}, "pic": -0.4, "hook_sfx": False, "cam": [(0, 960, 440, 1.0, 9.3)],
     "shots": [
         {"at": "old", "trans": "dissolve", "trans_fixed": True, "trans_sfx": False, "items": [
             street("hp_b_hill_alley", z=1.03, fx=0.5, fy=0.5, push=0, grade="contrast(1.06) saturate(0.78) brightness(0.74)"), shade("top", 0.55, reach=0.45),
             say(0.45, "2013년 = 2008년 가을에 산 사람이 아직 기다리던 해", 960, 235, 52),
             big("y8", "8년 2개월", 960, 520, 230, out="s30", odt=-0.25, odur=0.2, outIn="fade"),
             big("s30", "30살 → 38살", 960, 500, 150), air()]},
     ]},
    resume="sky")

HOOKS: set = set()
