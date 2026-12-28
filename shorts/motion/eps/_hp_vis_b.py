"""housing(4편) 화면 가운데 토막 — c6_cap … c4_8y (2:01~4:04, 3장과 정점). 설계 = docs/편/housing/08_화면고침.md(우선) · 06_샷표.md, 도우미 = _hp_items · _hp_parts*.

그림판(group): 한강 밤(숨) · cap(막대 9억) → 우주에서 본 서울 '+4% 넘게' → stack(막대 앞에 집·현금, 2:47.6 까지 한 장면) → 한국은행(그 두 말 내내) → wall(창 25개, 다 켜진 채 시작 → 꺼짐 → 한 창으로 → 정적)
  → 아파트 숲(0:03 과 같은 구도, 회수) → sky(그 숲이 흐려진 어두운 판 + 꺾은선) → kitchen(부엌: 기준금리 → 통장, 통장이 덮이면 그냥 잘라) → rent('팝니다' 종이 벽: 30장 → 물러나 152장, 도장 23) → sky(돌아옴) → 저녁 아파트(8년 2개월, 옆으로 훑음).
시각: 조각의 숫자 = 그 그림(샷)이 시작한 때부터. 낱말에 맞추는 것은 모두 cue. '못박음'이라 적은 숫자만 목소리를 다시 합성하면 고칠 것 (낱말의 비트 안 시각은 06t_실제시각.md).
막대·통장 비트(c6_*)에는 cam 을 쓰지 않음 — 배율과 자리 옮김이 조각 안에 있음.
"""
from __future__ import annotations

import csv

from . import _hp_parts3 as P3
from ._hp_items import MINUS, RED, WHITE, air, apt_cam, apt_forest, big, note, photo, put, say as _say, shade, when
from ._hp_parts import LAST, cam_to, click_sfx, gu_year, lit, win, win_more
from ._hp_parts2 import backdrop, grid, pane
from ._kit import DATA, I

VIS: dict = {}


def say(t, s, x, y, size=52, **kw) -> dict:
    """글은 종이처럼 튀어 들어오지 않고 옅게 떠오름 (진짜 사진 위에서 기울며 붙으면 스티커처럼 보임)."""
    return _say(t, s, x, y, size, **{"enter": "fade", "dur": 0.25, **kw})


def hint(t, s, x, y, size=40, **kw) -> dict:
    """단서 (40px 이상). 뒤로 불빛이 지나가도 읽히게 어두운 테두리."""
    assert size >= 40, s
    return note(t, s, x, y, size, **{"enter": "fade", "dur": 0.25, "stroke": "rgba(5,7,12,0.85)", "sw": 0.13, "color": "#eef2f7", **kw})


def gone(at, d: float = 0.2, dt: float = 0.0) -> dict:
    """그때 덩어리째 0.2초에 옅어짐."""
    return {"out": at, "odt": dt, "odur": d, "outIn": "fade"}


# ---------------------------------------------------------------- 셈 (화면 숫자는 모두 여기서 맞는지 봄)
with open(DATA / "hp_reb_apt_sale_index.csv", encoding="utf-8") as _f:
    SEOUL = {r["month"]: float(r["index_2026_06_eq_100"]) for r in csv.DictReader(_f) if r["region"] == "서울"}
MON = [f"{y}{m:02d}" for y in range(2003, 2027) for m in range(1, 13) if f"{y}{m:02d}" in SEOUL]


def _back(top: str) -> tuple[str, int]:
    """꼭대기 달 → (그 값을 처음 되찾은 달, 걸린 달 수)."""
    i = MON.index(top)
    j = next(k for k in range(i + 6, len(MON)) if SEOUL[MON[k]] >= SEOUL[top] and min(SEOUL[m] for m in MON[i:k]) < SEOUL[top] * 0.95)
    return MON[j], j - i


def _first_back(m0: str) -> str:
    """m0 달에 산 값 아래로 내려갔다가 처음 되찾은 달."""
    i = MON.index(m0)
    k = next(j for j in range(i + 1, len(MON)) if SEOUL[MON[j]] < SEOUL[m0])
    return next(m for m in MON[k:] if SEOUL[m] >= SEOUL[m0])


def _month(m: str) -> str:
    return f"{m[:4]}년 {int(m[4:])}월"


TOP, LOW = "202201", "202304"
assert SEOUL[TOP] == max(SEOUL[m] for m in MON if m <= TOP) and SEOUL[LOW] == min(SEOUL[m] for m in MON if m > TOP)
END, N_BACK = _back(TOP)
assert END == "202510" and divmod(N_BACK, 12) == (3, 9)              # '3년 9개월'
assert _back("200809")[1] == 8 * 12 + 2                             # '8년 2개월' (2008년 9월 꼭대기에 산 사람만: 다음 달에 샀으면 훨씬 빨리 되찾음 → 화면 글에 '꼭대기에')
assert SEOUL["200809"] == max(SEOUL[m] for m in MON if m <= "200812") and _first_back("200810") < _back("200809")[0]
AGE = (30, 30 + _back("200809")[1] // 12)                            # 대본 '서른에 샀다면 서른여덟'
assert AGE == (30, 38)
BUY = 10                                                            # 대본의 예시 '10억 원'
LEFT = round(BUY * SEOUL[LOW] / SEOUL[TOP], 1)                       # 가장 낮은 달에 남은 값 (억)
assert LEFT == 8.9 and round((SEOUL[LOW] / SEOUL[TOP] - 1) * 100) == -11 and round(BUY - LEFT, 1) == 1.1   # '8억 9천' · '-1억 1천만 원'
UP = (SEOUL["202512"] / SEOUL["202507"] - 1) * 100
assert 4 < UP < 4.5                                                 # '+4% 넘게'
SOLD_N, SOLD_24 = 575 / 25, 3812 // 25                              # 서울 아파트 거래량 ÷ 25개 구: 2022년 10월(역대 최저, F93) · 2024년 10월(같은 기사, F117 — '평소'라고 쓰지 말 것: 기사는 이때도 저조하다고 함)
assert (SOLD_N, SOLD_24) == (23, 152)

# ---------------------------------------------------------------- 정점 꺾은선 (c4_jan · c4_8y 가 한 틀). 바닥 축선·색칠·'세로축' 글 없음 (값이 0 이 된 것처럼 보임)
GX0, GX1, GY0, GY1, VMAX, BASE = 330, 1690, 240, 620, 14, 80
SPAN = MON.index(END) - MON.index(TOP)
CLEAR = "rgba(0,0,0,0)"
FAT = 3                                                             # 작게 지어 3배로 그림 = 선이 12px 로 굵어짐 (폰에서도 주인공으로 보이게)


def _pt(m: str) -> tuple[int, int]:
    """그달 값이 놓이는 그림칸 자리."""
    return round(GX0 + (GX1 - GX0) * (MON.index(m) - MON.index(TOP)) / SPAN), round(GY1 - (GY1 - GY0) * (SEOUL[m] - BASE) / VMAX)


def curve(t, a: str, b: str, draw: list, color: str, **kw) -> dict:
    """서울 아파트 지수 a~b 달. 달과 달 사이를 잘게 나눠 펜 끝이 뚝뚝 끊기지 않음."""
    i, j, k = MON.index(a), MON.index(b), 14
    pts = []
    for m in range(i, j + 1):
        u, v = (m - MON.index(TOP)) / SPAN, SEOUL[MON[m]] - BASE
        if m > i:
            u0, v0 = pts[-1]
            pts += [[round(u0 + (u - u0) * q / k, 5), round(v0 + (v - v0) * q / k, 4)] for q in range(1, k)]
        pts.append([round(u, 5), round(v, 4)])
    return I("gr_line", t, pts=pts, vmax=VMAX, x=(GX0 + GX1) / 2, y=(GY0 + GY1) / 2, w=(GX1 - GX0) / FAT, h=(GY1 - GY0) / FAT, zoom=[[0, FAT]], follow=0, draw=draw, color=color, fill=CLEAR,
             light=True, depth=0, **{"in": "none", **kw})


P_TOP, P_LOW, P_END = _pt(TOP), _pt(LOW), _pt(END)


def pool(t, x, y, r=560, a=0.62, **kw) -> dict:
    """글 뒤 옅은 그늘 (둥글게 번짐, 네모로 잘린 자국이 안 보이게 원 전체를 그림). 글보다 앞 순서에."""
    return I("nxthumb_grad", t, x=x, y=y, w=r * 2.1, h=r * 2.1, dir="r", r=r, stops=[[0, f"rgba(4,7,13,{a})"], [0.55, f"rgba(4,7,13,{round(a * 0.68, 2)})"], [1, "rgba(4,7,13,0)"]],
             depth=0, dt=-0.3, dur=0.5, **{"in": "fade", **kw})


_EDGE = dict(stroke="rgba(5,7,12,0.85)", sw=0.1)                    # 밝고 어두운 곳이 섞인 사진 위 글의 어두운 테두리


# ================================================================ 3장: 2025년, 대출을 묶어도
# c6_cap 숨(한강 밤) → 막대 9억 → 우주에서 본 한밤의 한국(2013): 환하게 타는 서울 옆 빈 어둠에 '+4% 넘게'. 이 편에서 한 번만 나오는 사진 (예전엔 2:02 의 한강 밤으로 돌아가 같은 그림이 되풀이됨)
# 교체칸: 2:01.8 해 질 녘 한강 영상(20초)이 오면 아래 RIVER 한 줄만 street("구간", push=0) 로 바꾸고 when() 의 해를 고침
RIVER = photo("hp_cm_hangang_night", zoom=(1.1, 1.24), fx=0.1, fy=0.25, kb=22, grade="brightness(1.8) contrast(1.16) saturate(1.1)", grainA=0.02)
put(VIS, "c6_cap", [
    RIVER, lit(twinkle=True), when(2017),
    say("june", "2025년 6월 말부터", 240, 250, 72, align="left", **gone("p_max", 0.01)),
    big("june", "대출 최대 6억", 236, 385, 130, align="left", enter="fade", dur=0.25, **gone("p_max", 0.01)), air()],
    {"cue": {"so": "그래서", "june": "그해", **P3.CUES["stack_cap"], "but": "그런데", "year": "연말까지"}, "hook_cue": "so", "hook_sfx": False,
     "sfx": P3.SFX["stack_cap"],
     "shots": [
         {"at": "p_max", "group": "cap", "items": [pane("c6_cap", gap=250, handle=0), P3.stack_cap(), say("p_nine", "한도까지\n다 빌렸을 때", 1620, 590, 52, lh=68, weight=800), air()]},
         {"at": "but", "trans": "dissolve", "trans_fixed": True, "trans_sfx": False, "drift": 0.004, "cam": [(-1, 1090, 440, 1.0, 0.5), (0, 950, 440, 1.0, 6.2)], "items": [
             photo("hp_iss37", x=1070, y=560, w=2400, h=1596, zoom=(1, 1), grade="contrast(1.02) brightness(1.5)", vig=False, grainA=0.05), lit(twinkle=0.8), shade("right", 0.3, reach=0.6), when(2013),
             big("year", "+4% 넘게", 1790, 380, 200, align="right"), say("year", "2025년 7월 → 12월, 서울 평균", 1780, 470, 56, align="right"), air()]},
     ]},
    trans="dissolve", trans_fixed=True, trans_sfx=False)

# c6_move 빈칸 9억에 '내 집'이 들어감 (배율·자리는 stack_move 안에)
put(VIS, "c6_move", [pane("c6_move"), P3.stack_move(), hint("p_five", "세금·수수료는\n뺀 예시 계산", 1622, 690, 48, lh=62, **gone(14.2)), air()],
    {"cue": {**P3.CUES["stack_move"]}, "sfx": P3.SFX["stack_move"], "hook_sfx": False},
    group="stack", trans="cut", hardcut=True)

# c6_cash 현금 막대 한 장면(2:47.6 까지) → 한국은행: 연구진이 든 까닭 둘을 같은 자리에 차례로 받침 (두 말이 다 한국은행의 말이라 화면도 내내 한국은행. 켜진 창 벽은 '집이 모자란다'는 뜻으로 읽히지 않아 다음 비트로 보냄)
put(VIS, "c6_cash", [P3.stack_cash()],
    {"hold": True, "hook_sfx": False, "cue": {**P3.CUES["stack_cash"], "bok": "한국은행", "old": "전부터", "home": "집이"}, "sfx": P3.SFX["stack_cash"],
     "shots": [
         {"at": "bok", "trans": "dissolve", "trans_fixed": True, "trans_sfx": False, "items": [
             photo("hp_bok_c", zoom=(1, 1), w=2949, h=2221, x=1284, y=447, grade="contrast(1.08) brightness(0.94) saturate(0.9)"), shade("top", 0.8, reach=0.42), shade("bottom", 0.85, reach=0.65), when(2024),
             say("old", "전부터 쌓여 있던 돈", 960, 700, 88, **_EDGE, **gone("home", 0.15, -0.05)), say("home", "집이 모자랄 거라는 걱정", 960, 700, 88, dt=0.1, **_EDGE), hint("old", "한국은행 블로그 2025년 12월", 960, 768, 42), air()],
          "cam": [(-1, 905, 236, 1.0, 0.5), (0, 1015, 214, 1.07, 7.4)]},         # 건물 위 '한국은행' 간판이 처음부터 다 보이는 높이에서 옆으로
     ]})

# ================================================================ 4장: 2022년 — 창이 하나씩 꺼지고, 마지막 한 창, 어둠, 쾅
OFF, MARK, DARK = (2.2, 5.8, 0.62), [("song", "송파구"), ("gang", "강남구")], (8.98, LAST)   # 못박음: '찾는 사람이 많다는' 2.11 부터 하나씩, '통째로' 4.47 에 우르르 → '송파도' 5.96 앞 · '없었습니다' 8.98 (cue 로 적으면 비트 끝 규칙 cue_tail 이 0.7초 당겨 말보다 먼저 꺼짐)
TURN = 2.05                                                         # 큰 '2022년'이 내려가고 작은 연도 글자로 바뀌는 때 (바로 창이 꺼지기 시작 — 다 켜진 벽 위에 '2022년'이 오래 있으면 그해 다 올랐다고 읽힘)
assert min(gu_year()[2025].values()) > 0                            # 2025년에는 25개 구가 모두 오름 → 첫 화면은 창이 다 켜져 있음
put(VIS, "c3_but", [win([[0, 2025], ["y", 2022]], floor=0.5, off=OFF, mark=MARK, last=DARK, label=(TURN, 7.0), legend=[(TURN + 0.1, 6.95, "불 꺼진 창 = 값이 내린 구", 52)],
                             tag=[("song", 7.15, "송파구"), ("gang", 7.15, "강남구")]),
                    pool(0, 960, 400, r=520, a=0.8, **gone(TURN)), big(0, "2025년", 960, 470, 220, color=WHITE, enter="none", out="y", cut=True), big("y", "2022년", 960, 470, 220, color=WHITE, enter="none", **gone(TURN)), air()],   # 다 켜진 벽 = 2025년 → 같은 자리에서 해만 2022년으로 바뀜
    {"hook_sfx": False, "cue": {"y": "2022년에는", "song": "송파도", "gang": "강남도"},
     "cam": [(0, 960, 440, 1.05, 4.4), cam_to(LAST, 2.0, 7.2, 1.9)], "sfx": click_sfx(OFF, mark=MARK, last=DARK)},   # 딸깍은 비트 음량 -9dB 가 같이 눌러 크게 적음
    group="wall", trans="cut", hardcut=True)

# c4_jan 빈 정적 1.1초 → '버틴 구 0곳' → 그냥 자름 + 쾅: 0:03 의 아파트 숲 → 그 숲이 흐려진 어두운 판 위에 꺾은선
HIT = -0.28                                                         # 악보 heart 의 쿵 = '맨' 0.28초 앞 (_hp_sound) — 그림도 같은 순간에
BILL = 1.02                                                         # 다음 비트(부엌) 그림이 늦게 넘어오는 초 = '−1억 1천만 원'을 3:22 까지 붙듦
OUT = round(7.45 + BILL, 2)                                         # 못박음: 그 넘김 순간 = '서울'(9.75-0.1) 컷에서 잰 초. 이때 지워야 c4_8y 가 이 판으로 돌아올 때 안 남음
DAY = 56                                                            # 꺾은선에 적는 달(月) 글자 크기
put(VIS, "c4_jan", [win_more(label=False, breeze="강남구", sweep=[(0.3, 3.4, 0.3)]),
                    pool(1.1, 960, 440, r=640, a=0.7), big(1.1, "버틴 구 0곳", 960, 510, 230, color=WHITE, enter="fade", dur=0.15)],
    {"hold": True, "hook_sfx": False, "cam": [(0, 960, 440, 1.0, 1.1)],
     "cue": {"first": "맨", "seoul": "서울", "ten": "10억", "low": "이듬해", "lost": "1억"}, "hook_cue": "first",
     "sfx": [{"cue": "first", "at": HIT, "type": "m_sub", "gain": 0.95}, {"cue": "lost", "at": 0.0, "type": "m_sub", "gain": 0.5}],
     "shots": [
         {"at": "first", "dt": HIT, "items": [
             *apt_forest(),                                          # 0:03 (_hp_vis_a 의 o_buy)과 똑같은 구도·그늘 = 회수
             big(0, "2022년 1월에 산 사람", 236, 760, 110, align="left", color=WHITE, enter="none"), air()],
          "drift": 0.004, "cam": apt_cam(6.7, 0, 0.8)},
         {"at": "seoul", "dt": -0.1, "group": "sky", "cam": [(0, 1010, 420, 1.08, 9.0)], "items": [
             backdrop("aptrows", level=0.72, flow=0.9, soft=0.24),     # flow 0.9 = 이 판이 쓰이는 두 동안(0~8.5초 · 35~44초)에 흐름이 돌아서지 않는 빠르기. 간판 글자는 못 읽게 흐린 바탕이라 때 표시 없음 (다른 비트의 흐린 판과 같음)
             lit(dim=[[0, .14], [1.4, .18], [2.6, .22], [3.8, .26], [5.0, .3]]),
             curve(0, TOP, LOW, [[0.5, 0], [4.9, 1]], RED),
             hint(0.3, _month(TOP), P_TOP[0] - 90, P_TOP[1] - 100, DAY, align="left"), hint("low", _month(LOW), P_LOW[0], P_LOW[1] + 132, DAY),
             I("line", "ten", pts=[[P_TOP[0] + 40, P_TOP[1]], [GX1, P_TOP[1]]], dash=[5, 16], width=5, color="rgba(233,238,245,0.7)", x=0, y=0, depth=0, **{"in": "none"}),   # 산 값(10억) 높이 — 선이 여기로 돌아와야 되찾은 것
             say("ten", f"{BUY}억", P_TOP[0] - 90, P_TOP[1] - 34, 60, align="left"), say("low", "8억 9천", P_LOW[0], P_LOW[1] + 66, 60),
             big("lost", f"{MINUS}1억 1천만 원", 1255, 456, 190, color=RED, **gone(OUT, 0.01)), say("lost", "10억에 샀다면, 서울 평균", 1255, 544, 52, **_EDGE, **gone(OUT, 0.01)), air()]},
     ]})

# c4_bill 부엌 식탁의 이자 통장 (그냥 자름, 앞 숫자를 2초 넘게 읽게 BILL 초 늦게)
put(VIS, "c4_bill", [P3.kitchen(dark="p_dark", mug=False), P3.book_interest(), *P3.rate_title(), air()],
    {"cue": {**P3.CUES["book_interest"]}, "sfx": P3.SFX["book_interest"], "pic": BILL, "hook_sfx": False, "cam": P3.BILL_CAM},
    group="kitchen", trans="cut", hardcut=True)

# c4_why 통장이 덮이면 '팝니다' 종이 벽(30장 크기) → '보도에'에 물러나며 모두 152장(2024년 10월 한 구에서 팔린 수)이 드러나고 가운데 '2022년 10월'(말하는 해) + 아래에 벽이 무엇인지 끝까지 → 23장에만 도장, '스물세'에 같은 자리 글이 금색 '23채'로 바뀜.
# (2026-12-28 두 번째 확인: '152채꼴'을 크게 먼저 띄우면 '그해 10월'이라는 말과 겹쳐 그해 값이 152채로 들림 → 큰 글은 말하는 해, 152 는 벽 설명으로만.)
# (세 번째 확인: '152채꼴'만으로는 '매물 152채 가운데 23채'로 읽힘 → '2년 뒤 10월에 팔린'까지, 23채에도 '팔림'까지 적음.)
# 30장 가운데 23장에 찍으면 '거의 다 팔렸다'로 읽혀서(처음 본 사람 지적) 견줄 수를 벽 크기로 보여 줌. 152가 무슨 수인지 안 적으면 '매물 152건 가운데 23건'으로 읽힘(사실 검수) → 도장이 찍히기 전에 밝힘
TXT = [545, 180, 1375, 685]                                         # '152채꼴'·'23채' 자리 (이 안에는 도장을 안 찍고, 종이를 옅게)
assert 2024 - int("2022") == 2                                      # '2년 뒤 10월' = SOLD_24 의 달
ALL0 = 0.6                                                          # '보도에' 뒤 이만큼 있다가 '2022년 10월' (벽이 거의 다 물러난 뒤 — 큰 종이가 글 밑을 지나가지 않게)
SOLD0, SOLD = 0.85, 2.05                                            # '10월'(7.49)부터: '서울' 8.3 에 찍기 시작 → '스물세' 9.55 에 멈추며 숫자 (도장만 먼저 1.5초 넘게 있지 않게)
put(VIS, "c4_why", [P3.book_close()],
    {"hold": True, "hook_sfx": False, "cue": {"news": "보도에", "oct": "10월", "n23": "스물세", "most": "역대"},
     "sfx": P3.SFX["book_close"] + [{"cue": "news", "at": 0.15, "type": "m_slide", "gain": 0.2}]
     + [{"cue": "oct", "at": round(SOLD0 + (SOLD - SOLD0) * i / 22 + 0.05, 3), "type": "m_tap", "dur": 0.12, "gain": 0.2, "pitch": round(0.92 + 0.05 * (i % 3), 2)} for i in range(23)],
     "shots": [
         {"at": 0.85, "trans": "cut", "hardcut": True, "trans_sfx": False, "group": "rent", "cam": [(0, 960, 440, 1.015, 5.0), ("n23", 960, 440, 1.025, 4.2)], "items": [
             pane("c4_why", gap=None),
             grid("팝니다", y=368, w=1700, ts=85, dz=94, sold=(f"oct+{SOLD0}", f"oct+{SOLD}", 23), quiet=(f"news+{ALL0 - 0.25:g}", TXT, 0.12), wall={"cols": 14, "rows": 11, "n": SOLD_24, "at": "news", "d": 1.0, "z": 0.43, "box": TXT}),
             big("news", "2022년 10월", 960, 440, 136, color=WHITE, enter="fade", dur=0.2, dt=ALL0, **gone("n23", 0.15, -0.15)), say("news", "서울, 구 하나에 팔린 아파트", 960, 552, 64, dt=ALL0, **gone("n23", 0.15, -0.15)),
             big("n23", f"{SOLD_N:.0f}채", 960, 440, 300), say("n23", "2022년 10월, 구 하나에 팔림", 960, 552, 60), hint("news", f"종이 전부 = 2년 뒤 10월에 팔린 {SOLD_24}채", 960, 640, 50, dt=ALL0), air()]},
     ]})

# c4_8y 다시 꺾은선 판: 비워 둔 오른쪽 3분의 2를 선이 올라감 → 저녁 아파트 8년 2개월 (전경 그대로 왼쪽으로 훑음)
OLD = gone("old", 0.3)                                               # 녹아드는 순간 함께 내림 (두 글은 자리가 달라 겹치지 않음)
put(VIS, "c4_8y", [
    lit(dim=[[0.3, .28], [2.7, .25], [4.0, .22], [5.3, .19], [6.9, .17]]),
    pool("y3", 1400, 695, r=560, a=0.5, **OLD), curve(1.0, LOW, END, [[1.4, 0], [6.6, 1]], WHITE), hint(6.4, _month(END), P_END[0] + 60, P_END[1] - 62, DAY, align="right", **OLD),
    big("y3", "3년 9개월", 1400, 700, 176, **OLD), say("y3", "산 값을 되찾기까지, 서울 평균 (이자 빼고)", 1400, 770, 48, **OLD)],
    {"cue": {"y3": "3년", "old": "2008년", "y8": "8년", "s30": "서른에"}, "pic": 0.1, "hook_sfx": False, "cam": [(0, 960, 440, 1.0, 9.3)],
     "shots": [
         # 교체칸: 3:57.8 구름이 흐르는 낮 서울 영상(13초)이 오면 아래 photo 한 줄만 street("구간", push=0) 로 바꾸고 when() 의 해를 고침
         {"at": "old", "trans": "dissolve", "trans_fixed": True, "trans_sfx": False, "drift": 0.004, "cam": [(-1, 1170, 296, 1.0, 0.5), (0, 840, 296, 1.0, 8.1)], "items": [
             photo("hp_seoul2012_c", x=1010, y=440, w=2300, h=1715, zoom=(1, 1), grade="brightness(0.74) contrast(1.85) saturate(0.72) brightness(1.05)", vig=False),
             I("nxthumb_grad", 0, x=820, y=850, w=420, h=420, dir="r", r=210, stops=[[0, "rgba(4,6,10,0.95)"], [0.45, "rgba(4,6,10,0.85)"], [1, "rgba(4,6,10,0)"]], **{"in": "none"}), shade("bottom", 0.9, reach=0.2),   # 공원에 선 사람은 나무 그늘 속으로 ('산 사람'으로 보이지 않게)
             shade("top", 0.2, reach=0.6), when(2012),
             say(0.3, "2008년 가을 꼭대기에 산 사람, 산 값 되찾기까지", 960, 250, 60),
             big("y8", "8년 2개월", 960, 470, 210), say("y8", "서울 평균 (이자 빼고)", 960, 558, 48, dt=0.6, stroke="rgba(5,7,12,0.85)", sw=0.13), big("s30", f"{AGE[0]}살 → {AGE[1]}살", 960, 694, 110, color=WHITE, dt=-0.3), air()]},
     ]},
    resume="sky")

HOOKS: set = set()
