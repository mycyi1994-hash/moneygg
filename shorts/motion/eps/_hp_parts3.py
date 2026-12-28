"""housing(4편) 막대·통장·공책·부엌 도우미 — 화면(_hp_vis_a·b·c)은 여기 함수만 부름. 그림 = web/scenes/paper_hp3.js.

비트마다 정해 둔 함수 하나 → 조각 하나. 그 비트(또는 컷)의 cue 는 CUES[함수 이름] 을, 소리는 SFX[함수 이름] 을 비트 kw 에 합침.
  from . import _hp_parts3 as P3
  put(VIS, "c6_move", [glass(…), P3.stack_move(), when(…), air()], {"cue": {**P3.CUES["stack_move"], …}, "sfx": P3.SFX["stack_move"] + […]}, group="stack")

  막대  stack_cap · stack_move · stack_cash · stack_copies · stack_first · stack_loan · stack_oksu   (밑그림 stack())
  통장  book_save(c2_pay 둘째 컷) · book_interest(c4_bill) · book_close(c4_why)                      (밑그림 book())
  공책  memo_gu(e_gu) · memo_mean(e_mean) · memo_ask(e_ask)                                         (밑그림 memo())
  부엌  kitchen()  — c4_bill·e_gu 에 한 번씩 (hold·이어감 비트엔 다시 넣지 않음: 같은 그림판에 그대로 남아 있음)

때를 적는 자리는 모두  cue 이름 | 초(그 그림이 시작한 때부터) | (cue 이름, 더 늦춤 초)  셋 다 됨.
cue 이름은 비트 kw["cue"] 에 있어야 함 — 없으면 엔진이 조용히 0초로 봄(조각 속은 _check_cues 가 안 봄) → 그래서 CUES 를 꼭 합칠 것.
이어지는 비트의 막대·통장·공책은 같은 slot 이라 뒤 조각이 앞 조각을 그대로 대신함(앞 조각의 끝 = 뒤 조각의 처음). 좌표는 모두 패널(가운데 960, 440).
"""
from __future__ import annotations

from ._hp_items import CAP, N, big, say, shade
from ._hp_script import LOAN, LTV, _cap, _loan
from ._kit import I

# ---------------------------------------------------------------- 셈 (손으로 적은 숫자 없음)
CAP6, CAP4 = 6, 4                                                    # 한도(억): 15억까지 / 15억 넘고 25억까지
PRICE, PRICE2, OWN = 15, 16, 10                                      # 예시 집값 둘 · 가진 집(억)
CASH, CASH2, CASH2_OLD, NEED = PRICE - CAP6, PRICE2 - CAP4, PRICE2 - CAP6, PRICE - OWN
assert (CASH, CASH2, CASH2_OLD, NEED) == (9, 12, 10, 5) and NEED <= CAP6
CAP4_FROM = LOAN["cap4"][:2]                                         # 15억 넘는 집 한도가 4억으로 줄어든 때
assert (CAP6, CAP4) == (_cap(PRICE), _cap(PRICE2)) and CAP4_FROM == (2025, 10)
YEAR_INTEREST = round(100_000_000 * (3.5 - 1.25) / 100)
MONTH_INTEREST = YEAR_INTEREST / 12
assert YEAR_INTEREST == 2_250_000 and MONTH_INTEREST == 187_500
SAVE = 300                                                           # 만 원/달
MONTHS = PRICE * 10_000 / SAVE
assert 40 < MONTHS / 12 < 42                                         # '40년 넘게' (15억 ÷ 300만 = 500달 = 41년 8개월)


def won(man: int) -> str:
    """만 원 단위 → '7억 2,300만'."""
    e, m = divmod(man, 10_000)
    return (f"{e}억" if e else "") + (" " if e and m else "") + (f"{m:,}만" if m else "")


# ---------------------------------------------------------------- 낱말(cue)과 소리
CUES = {                                                             # 이름: 자막 낱말 (비트 kw["cue"] 에 합침)
    "stack_cap": {"p_max": "최대", "p_six": "6억", "p_nine": "9억", "p_keep": "기억해"},
    "stack_move": {"p_own": "이미", "p_ten": "10억", "p_sell": "판", "p_five": "5억", "p_limit": "대출"},
    "stack_cash": {"p_area": "강남", "p_cash": "현금으로"},
    "stack_copies": {"p_area": "강남", "p_cash": "현금으로"},
    "stack_first": {"p_first": "첫", "p_none": "팔아서"},
    "stack_loan": {"p_four": "4억", "p_news": "보도에", "p_buy": "사려는"},
    "stack_oksu": {"p_opp": "반대입니다", "p_fell": "떨어졌으니", "p_move": "옮기려"},
    "book_save": {"p_month": "달에", "p_forty": "마흔"},
    "book_interest": {"p_rate": "기준금리가", "p_var": "변동금리로", "p_eok": "1억", "p_225": "225만", "p_dark": "그러는"},
    "book_close": {},
    "memo_gu": {"p_town": "동네", "p_loan": "대출", "p_left": "돈입니다", "p_molit": "국토교통부", "p_seoul": "서울과", "p_15": "15억", "p_4": "4억", "p_sell": "팔고", "p_40": "40%까지만"},
    "memo_mean": {"p_nine": "9억", "p_cashin": "팔", "p_less": "적을수록", "p_know": "오를지", "p_who": "누가", "p_you": "분에게는"},
    "memo_ask": {},
}
WHERE = {"stack_cap": "c6_cap", "stack_move": "c6_move", "stack_cash": "c6_cash", "stack_copies": "c6_cash", "stack_first": "c5_first", "stack_loan": "c5_loan",
         "stack_oksu": "c5_oksu", "book_save": "c2_pay", "book_interest": "c4_bill", "book_close": "c4_why", "memo_gu": "e_gu", "memo_mean": "e_mean", "memo_ask": "e_ask"}


def _words_ok() -> None:
    from ..paper import _kn, _plain
    for fn, cs in CUES.items():
        ws = [_kn(w) for w in _plain(CAP[WHERE[fn]]).split()]
        for name, w in cs.items():
            assert any(x.startswith(_kn(w)) for x in ws), f"{fn}: cue '{name}' 낱말 '{w}' 이 {WHERE[fn]} 자막에 없음"


_words_ok()
SFX = {                                                              # 그림이 부딪히는 순간에 맞춘 소리 (비트 kw["sfx"] 에 더함, 크기는 음악감독이 고침)
    "stack_cap": [{"cue": "p_six", "at": 0.42, "type": "m_stamp", "gain": 0.38}],
    "stack_move": [{"cue": "p_own", "at": 0.3, "type": "m_slide", "gain": 0.3}, {"cue": "p_sell", "at": 0.1, "type": "m_slide", "gain": 0.34}, {"cue": "p_sell", "at": 0.96, "type": "m_place", "gain": 0.5}, {"cue": "p_limit", "at": 0.7, "type": "m_place", "gain": 0.3}],
    "stack_cash": [{"at": 0.3, "type": "m_slide", "gain": 0.3}, {"at": 1.25, "type": "m_sub", "gain": 0.3}, {"cue": "p_cash", "at": 0.85, "type": "m_place", "gain": 0.28}, {"cue": "p_cash", "at": 1.45, "type": "m_place", "gain": 0.36}],
    "stack_copies": [{"cue": "p_cash", "at": 0.55, "type": "m_place", "gain": 0.42}, {"cue": "p_cash", "at": 1.25, "type": "m_place", "gain": 0.36}],
    "stack_first": [{"cue": "p_none", "at": 0.0, "type": "m_slide", "gain": 0.2}],
    "stack_loan": [{"cue": "p_four", "at": 0.0, "type": "m_stamp", "gain": 0.65}, {"cue": "p_four", "at": 0.06, "type": "m_slide", "gain": 0.26}, {"cue": "p_news", "at": -0.4, "type": "m_slide", "gain": 0.24}] +
                  [{"cue": "p_buy", "at": a, "type": "m_flip", "gain": g} for a, g in ((0.72, 0.3), (1.7, 0.26), (2.7, 0.22))],                # 건너간 쪽지 셋이 내려앉는 순간
    "stack_oksu": [{"at": 0.75, "type": "m_slide", "gain": 0.24}, {"cue": "p_move", "at": 0.1, "type": "m_slide", "gain": 0.3}],                     # '막상'에 종이가 붙는 소리는 _hp_vis_c (그림이 거기 있음)
    "book_save": [{"cue": "p_month", "at": -0.15, "type": "m_type", "dur": 2.0, "gain": 0.22}, {"cue": "p_month", "at": 0.8, "type": "m_flip", "gain": 0.34}, {"cue": "p_month", "at": 1.7, "type": "m_flip", "gain": 0.3}],
    "book_interest": [{"cue": "p_rate", "at": 0.0, "type": "m_place", "gain": 0.4}, {"cue": "p_var", "at": 0.05, "type": "m_slide", "gain": 0.28}] + [{"cue": "p_eok", "at": 0.0, "type": "m_type", "dur": 2.3, "gain": 0.2}],
    "book_close": [{"at": 0.64, "type": "m_place", "gain": 0.34}],
    "memo_gu": [{"at": 0.5, "type": "m_pen", "gain": 0.3}] + [{"cue": c, "at": a, "type": "m_pen", "gain": 0.3} for c, a in
                (("p_loan", 0.02), ("p_left", 0.02), ("p_molit", 0.02), ("p_seoul", 0.77), ("p_4", 0.02), ("p_sell", 0.02), ("p_sell", 0.67), ("p_sell", 1.22), ("p_40", 0.02))],
    "memo_mean": [{"cue": c, "at": a, "type": "m_pen", "gain": 0.3} for c, a in (("p_nine", 0.02), ("p_less", 0.02), ("p_you", 0.5), ("p_you", 1.6), ("p_you", 2.5))],
    "memo_ask": [{"at": 0.33, "type": "m_pen", "gain": 0.3}],
}

# ---------------------------------------------------------------- 막대
SX, SX_L, SX_R, SX_P = 700, 540, 1340, 1400                          # 막대 하나일 때 · 둘일 때 왼·오른쪽 · 조각 자리 (가운데 x)
NAME15 = f"{PRICE}억 원짜리 집"
UPTO, OVER = f"{PRICE}억까지", f"{PRICE}억 넘는 집"   # 막대 둘의 이름: 한도가 갈리는 줄이 15억이라는 것까지
FLOOR = 812                                                          # 막대가 서는 창턱의 화면 y (모든 막대 비트가 같음 — 비트가 바뀌어도 창턱이 안 튐)
ONE, TOWER, PAIR, DUO = 1.4, 1.3, 1.2, 1.15                          # 배율: 막대 하나 가운데 · 집을 얹은 탑 · 막대+집 · 막대 둘 (1억 = 32px × 배율, 막대 너비 520 × 배율)
MID, TOWER_X, LEFT, RIGHT = 960, 1040, 640, 1400                     # 막대 가운데의 화면 x: 하나 · 왼쪽에 선반을 둔 탑 · 막대+집의 왼·오른쪽
DUO_L, DUO_R = 480, 1360                                             # 막대 둘(15억·16억)의 화면 x


def _bar(x, name, total, parts, **kw) -> dict:
    """막대 하나. parts = [(글, 억, 종류, 글 크기)…] 아래부터. 종류 loan(대출 덩이)·cash(들고 올 돈: 금색 점선 빈칸)·home(가진 집 한 동)·gold(현금 덩이)·empty(회색 점선 빈칸)."""
    _fit(name, total, parts)
    return {"x": x, "name": name, "total": total, "parts": [list(p) for p in parts], **kw}


def _fit(name, total, parts) -> None:
    s = sum(p[1] for p in parts)
    assert s <= total + 1e-9, f"{name}: 칸을 더하면 {s}억 > {total}억"
    if any(p[2] in ("cash", "empty") for p in parts):
        assert abs(s - total) < 1e-9, f"{name}: 칸을 더하면 {s}억 ≠ 집값 {total}억"


def stack(t=0, *, bars: list, slot: str = "hpstack", **kw) -> dict:
    """hp_stack 밑그림 (1억 = 32px, 막대 너비 520, 창턱 y 778, 막대 위 글 = 이름).
    bars=[{x, name, size(이름 크기 62), total(억), parts:[[글, 억, 종류, 크기]…], lid(처음부터 닫혀 있는 뚜껑 억), notes(처음 쪽지 장수)}]
      글에 '|' 를 넣으면 '작은 말|큰 숫자' ('들고 올 돈|9억'). cash·empty 의 높이 = 집값에서 남는 만큼(자동), loan 은 뚜껑보다 높아지지 못함(자동).
    at=[[때, 막대, 새 parts, 걸리는 초 0.6]…] 칸이 바뀜(같은 종류끼리 이어져 늘고 줄음, 없어지는 loan 은 왼쪽·home 은 오른쪽으로 빠짐, gold 는 위에서 내려앉음)
    lid=[[때, 막대, 억|None]…]  첫 번째 = 열려 있던 뚜껑이 닫힘 · 다음 = 그 억으로 쾅 내려옴 · None = 열려서 사라짐. '때' = 부딪히는 순간
    focus=[[때, 종류|None]…] 그 칸만 밝게 · names=[[때, 막대, 새 이름, 크기]…] · move=[[때, 막대, x, 초]…] · low=[때, 막대, 비율] 조금 낮아짐
    marks=[[때, 막대, 억, 글, 크기, 끝 때]…] 옆에서 들어와 닿는 한도 눈금 · copies=[[내려앉는 때, x]…] 첫 막대와 같은 막대(글 없음)
    piece={s, v(억), x, y(바닥 높이 억), z(글 크기), in, label(이름표 붙는 때), slot(빈칸으로 들어가는 때), hang(유리에 테이프로), stuck(테이프만 늘어남), near(거의 닿음), reach(px), bar}
    zoom=배율 | [처음 배율, [때, 배율, 초]…] (창턱을 바닥으로 커지고 작아짐) · floor=창턱의 화면 y (기본 778) — x 는 배율과 상관없이 언제나 화면 px, 글 크기는 배율을 곱한 값이 화면 px
    lid 의 억 자리에 "left" = 뚜껑이 왼쪽 기둥으로 넘어가 그 높이의 선반이 됨 (bars 의 left=True = 처음부터 넘어가 있음) · shelf=[때, 글, 크기, 길이] 선반 위 글
    gap=[때, 아래 억, 위 억, 글, 크기] 선반 밑 남은 높이를 노랗게 칠하고 그 아래 글 · over=[[때, 막대, 글, 크기, 색, 끝 때]…] 막대 이름 위 한 줄
    piece 에 from="right"(화면 밖 오른쪽에서 들어옴) · ghost=True(집이 있어야 할 회색 점선 빈자리) · out=때(사라짐) · go=[때, 가는 x, 바닥 높이 억] + snap=때(그때 테이프 둘이 붙으며 덜컥 멈춤)
    notes=[[때, 막대, 모두 몇 장]…] · flow=[첫 때, 끝 때, 떠나는 막대, 가는 막대, 장수] · notesOff=[[때, 막대, 초 0.3]…] 그 막대의 쪽지가 모두 옅어짐 · sill=False(창턱을 안 그림 — 유리창 조각이 그릴 때)."""
    for e in kw.get("at") or []:
        b = bars[e[1]]
        _fit(b["name"], b["total"], e[2])
    zs = kw.get("zoom")
    zmin = 1 if zs is None else min([zs] if isinstance(zs, (int, float)) else [zs[0], *(z[1] for z in zs[1:])])
    if zs is not None:                                               # 배율을 준 막대(이 편 새 판)는 글이 모두 60px 이상
        for p in [p for b in bars for p in b["parts"]] + [p for e in kw.get("at") or [] for p in e[2]]:
            assert not p[0] or min(p[3] * zmin, (p[4] if len(p) > 4 else 99) * zmin) >= 59.5, f"막대 글이 60px 보다 작음: {p}"
    return I("hp_stack", t, x=0, y=0, bars=bars, slot=slot, slotCut=True, **{**N, **kw})


_LOAN6 = [f"대출 최대 {CAP6}억", CAP6, "loan", 53]
_CASH9 = [f"들고 올 돈|{CASH}억", CASH, "cash", 138, 54]
_CASH9S = [f"들고 올 돈|{CASH}억", CASH, "cash", 84, 53]
_NEED5 = [f"빌릴 돈|{NEED}억", NEED, "loan", 130, 62.5]
_HOME = [f"내 집 {OWN}억", OWN, "home", 84]
_SHELF, _LEFT1 = [f"한도 {CAP6}억", 52, 240], [NEED, CAP6, f"{CAP6 - NEED}억 남음", 64]
AREA, MORE = "강남 같은 비싼 동네", "현금으로 산 비중이 늘었다"              # 돈더미가 셋이 될 때 MORE (F79 는 비중이 높아졌다는 것까지 — AREA 만 두면 '강남은 다 현금'으로 읽힘). 크기 62.5 = 양옆에 떨어지는 돈더미 사이(화면 x 645~1290)에 들어감, 화면에서 60px


def stack_cap(t=0, *, x=MID, zoom=ONE, floor=FLOOR, **kw) -> dict:
    """c6_cap 의 막대(group 'cap'): 화면 가운데 1.4배. 처음부터 금색 빈칸에 '나머지 ?' → '최대'에 대출 6억이 차고 '6억' 0.42초 뒤 뚜껑이 쾅 → '9억'에 빈칸 글이 '들고 올 돈 9억' → '기억해' 0.7초 앞부터 그 칸만 밝게.
    그림이 '그러면' 처럼 늦게 시작하면 대출과 뚜껑은 처음부터 다 된 채로 나옴(낱말 때를 따라감). 막대 바깥 빈자리 = 왼쪽 x 240~540 · 오른쪽 x 1430~1800.
    예: shots=[{"at": "p_max", "group": "cap", "items": [바탕, P3.stack_cap(), note("p_nine", "한도까지 다 빌렸을 때", 1610, 560, 40), air()]}]"""
    rest, blank = ["나머지|?", PRICE, "cash", 138, 54], ["", PRICE, "cash", 138, 54]   # '나머지 ?' 는 뚜껑이 다 닫힌 뒤에 (닫히는 뚜껑이 글 위를 지나가지 않게)
    return stack(t, bars=[_bar(x, NAME15, PRICE, [blank], size=50)], zoom=zoom, floor=floor,
                 at=[[["p_max", 0.05], 0, [_LOAN6, ["", CASH, *rest[2:]]], 0.6], [["p_six", 0.55], 0, [_LOAN6, [rest[0], CASH, *rest[2:]]], 0.3], ["p_nine", 0, [_LOAN6, _CASH9], 0.45]],
                 lid=[[["p_six", 0.42], 0, CAP6]], focus=[[["p_keep", -0.7], "cash"]], **kw)


def stack_move(t=0, *, floor=FLOOR, **kw) -> dict:
    """c6_move(비트 처음부터, group 'stack', 처음 = stack_cap 의 끝): '이미'에 막대가 왼쪽으로 비키고 오른쪽 화면 밖에서 집 한 동이 들어옴 → '10억'에 이름표 → '판' 앞에 뚜껑이 왼쪽 기둥으로 넘어가 선반이 되고
    집이 들려 빈칸으로 미끄러져 '판' +0.96초에 내려앉으며 대출을 6억에서 5억으로 누름 → 탑이 가운데로 오며 커짐, '빌릴 돈 5억' → '대출'에 선반 글 '한도 6억', 0.7초 뒤 5억과 6억 사이가 노랗게 차며 '1억 남음'.
    카메라(cam)는 쓰지 말 것 — 배율이 이 안에 있음. 끝 화면의 빈자리 = 오른쪽 x 1450~1800, 단서('세금·수수료는 뺀 예시 계산')는 note(…, 1625, 700, 40) 두 줄."""
    return stack(t, bars=[_bar(MID, NAME15, PRICE, [_LOAN6, _CASH9], size=50, lid=CAP6)], floor=floor,
                 zoom=[ONE, ["p_own", DUO, 1.1], [["p_sell", 1.15], TOWER, 1.2]], move=[["p_own", 0, LEFT, 1.1], [["p_sell", 1.15], 0, TOWER_X, 1.2]],
                 piece={"s": f"내 집 {OWN}억", "v": OWN, "x": RIGHT, "z": 84, "in": ["p_own", 0.3], "from": "right", "label": "p_ten", "slot": "p_sell", "over": CAP6},
                 lid=[[["p_sell", -0.5], 0, "left"]], shelf=["p_limit", *_SHELF], gap=[["p_limit", 0.7], *_LEFT1],
                 names=[[["p_sell", -0.85], 0, ""], [["p_sell", 0.7], 0, NAME15]],   # 막대 이름과 '9억'은 뚜껑이 열리기(-0.5) 전에 거둠 — 뚜껑·집이 글 위를 지나가지 않게
                 at=[[["p_sell", -0.75], 0, [_LOAN6, ["", CASH, "cash", 150]], 0.4], [["p_sell", 0.74], 0, [["", NEED, "loan", 72], _HOME], 0.22], [["p_sell", 1.0], 0, [_NEED5, _HOME], 0.45]], **kw)


def stack_cash(t=0, *, floor=FLOOR, copies=(370, 1550), area=AREA, more=MORE, **kw) -> dict:
    """c6_cash 를 한 장면으로(hold, 처음 = stack_move 의 끝, 2:39~2:47.6): 대출은 왼쪽·집은 오른쪽으로 빠지고 1.25초에 돈다발 열다섯 묶음(하나 = 1억)이 가운데 내려앉음 '전부 현금'
    → '강남'에 막대 위 글이 '강남 같은 비싼 동네'로 → '현금으로'에 물러나며 글이 '현금으로 산 비중이 늘었다'로 바뀌고 같은 돈더미가 왼쪽(+0.85초)·오른쪽(+1.45초)에 하나씩 더. copies=None 이면 끝까지 막대 하나.
    끼움 컷·stack_copies·cam 없이 이것 하나로 붙듦. cue 는 CUES['stack_cash']."""
    many = {} if copies is None else {"copies": [[["p_cash", 0.85 + 0.6 * i], x] for i, x in enumerate(copies)]}
    return stack(t, bars=[_bar(TOWER_X, NAME15, PRICE, [_NEED5, _HOME], size=50, lid=CAP6, left=True)], floor=floor, lid=[[0.1, 0, None]], shelf=[-9, *_SHELF], gap=[-9, *_LEFT1],
                 zoom=[TOWER] + ([] if copies is None else [["p_cash", 0.96, 0.95]]), move=[[0.3, 0, MID, 0.9]],
                 names=[["p_area", 0, area, 64]] + ([] if copies is None else [["p_cash", 0, more, 62.5]]),
                 at=[[0.25, 0, [["전부 현금", PRICE, "gold", 100]], 1.0]], **many, **kw)


def stack_copies(t=0, *, xs=(350, 950, 1550), **kw) -> dict:
    """c6_cash 셋째 컷(at p_cash, resume 'stack', cam 은 (0, 960, 440, 1.0)): '전부 현금' 막대가 왼쪽에 서 있고 같은 막대가 하나(+0.55초), 또 하나(+1.25초) 내려앉음. 값 글 없음."""
    return stack(t, bars=[_bar(xs[0], "", PRICE, [["전부 현금", PRICE, "gold", 124]])], copies=[[["p_cash", 0.55], xs[1]], [["p_cash", 1.25], xs[2]]], **kw)


_GHOST = {"s": "팔 집 없음", "v": OWN, "x": RIGHT, "z": 88, "ghost": True}
SHARE15 = 75.1                                                       # F95 2026-01-01~11-18 서울 60~85㎡ 매매 가운데 15억 이하 % (국토부 실거래가, 한국경제 집계)
NOTES, HALF = 12, 6                                                  # 노란 쪽지 모두 · 처음에 한쪽에 붙는 수
UNDER = round(NOTES * SHARE15 / 100)                                 # 끝에 15억까지 쪽에 있는 수: 9장 (나머지 3장은 오른쪽에 남음 — 12 대 0 이면 '15억 넘는 집은 아무도 안 삼'으로 읽힘)
assert (UNDER, NOTES - UNDER, UNDER - HALF) == (9, 3, 3)
NAME_L, NAME_R = f"{UPTO} (예: {PRICE}억)", f"{OVER} (예: {PRICE2}억)"   # 9억·12억은 예로 든 집값에서만 맞는 셈이라 '(예: …)'를 막대가 있는 동안 떼지 않음


# 첫 집 사는 사람의 막대: 금액 없이 (9억·15억을 적으면 '첫 집 사는 사람이 9억을 들고 15억짜리를 산다'로 읽힘. 금액은 다음 비트의 한도 이야기에서). 칸 높이는 c5_loan 에서 먼저 나오는 16억 막대와 같아 그대로 이어짐
_FIRST = dict(name="사려는 집", total=PRICE2, parts=[["대출", CAP6, "loan", 62], ["들고 올 돈", CASH2_OLD, "cash", 76]], size=64, lid=CAP6)


def stack_first(t=0, *, none="p_none", floor=FLOOR, **kw) -> dict:
    """c5_first 셋째 컷(at '첫', group 'stall'): 왼쪽에 '사려는 집' 막대 — '대출'(뚜껑 = 한도)과 금색 빈칸 '들고 올 돈'이 처음부터 다 차 있음, 금액 없음 → '팔아서'에 오른쪽, 3장에서 집이 들어오던 그 자리에 회색 점선 빈자리 '팔 집 없음'."""
    return stack(t, bars=[_bar(LEFT, **_FIRST)], zoom=PAIR, floor=floor, piece={**_GHOST, "in": none}, **kw)


def stack_loan(t=0, *, flow_end=14.4, old=True, when=f"{CAP4_FROM[0]}년 {CAP4_FROM[1]}월부터", floor=FLOOR, **kw) -> dict:
    """c5_loan(hold, 처음 = stack_first 의 끝): '팔 집 없음' 자리가 옅어지고 그 막대가 가운데로 오며 '15억 넘는 집 (예: 16억)'이 됨(대출 6억·들고 올 돈 10억), 이 막대 하나로 '4억'까지
    → '4억'에 뚜껑이 쾅 + 같은 순간 이름 위에 '2025년 10월부터' + 빈칸이 12억으로 자람(주인공) → '보도에' 앞에 이 막대는 오른쪽으로 비키고 왼쪽에서 '15억까지 (예: 15억)'이 들어옴 → 쪽지 여섯 장씩 → '사려는'에 때 글을 거두고(쪽지가 글 앞을 스치지 않게) flow_end 초까지 오른쪽 여섯 장 가운데 셋만 왼쪽으로(9 대 3 = 15억 이하 거래 75.1%).
    때(2025년 10월부터)를 화면에 따로 적지 말 것. old=False 면 뚜껑이 내려오기 전 오른쪽 빈칸에 숫자(16-6=10억) 없이 '들고 올 돈'만. 두 막대 사이 빈자리 = x 850~1010 (좁음, 글 넣지 말 것).
    (2026-12-28 처음 본 사람: 막대 둘과 숫자 여섯이 한꺼번에 뜨는 이 자리가 '가장 나가고 싶었던 곳' → 앞 막대가 그대로 가운데로 와 '15억 넘는 집' 하나만 말과 함께 바뀌고, 앞에서 본 '15억까지'는 '보도에' 앞에 왼쪽에서 들어옴.)"""
    c0 = [f"들고 올 돈|{CASH2_OLD}억" if old else "들고 올 돈", CASH2_OLD, "cash", 150 if old else 60, 54]
    return stack(t, names=[[0.35, 1, NAME_R, 56]], bars=[_bar(-760, NAME_L, PRICE, [_LOAN6, _CASH9S], size=56, lid=CAP6), _bar(LEFT, **_FIRST)],
                 zoom=[PAIR, [["p_news", -0.6], DUO, 1.0]], floor=floor, piece={**_GHOST, "in": -9, "out": 0.1}, move=[[0.35, 1, MID, 1.1], [["p_news", -0.6], 1, DUO_R, 1.0], [["p_news", -0.45], 0, DUO_L, 1.0]],
                 at=[[0.35, 1, [_LOAN6, c0], 0.9], [["p_four", -0.02], 1, [[f"대출 최대 {CAP4}억", CAP4, "loan", 53], [f"들고 올 돈|{CASH2}억", CASH2, "cash", 150, 54]], 0.6]],
                 lid=[["p_four", 1, CAP4]], over=[[1.6, 1, f"{when[:-2]} 직전", 58, "#cdd6e2", ["p_four", -0.24]], [["p_four", 0.02], 1, when, 58, None, "p_buy"]] if when else [], notes=[[["p_news", 0.75], 0, HALF], [["p_news", 0.6], 1, NOTES - HALF]], flow=["p_buy", flow_end, 1, 0, UNDER - HALF], **kw)


FELL = 0.72                                                          # '강남 집값이 떨어졌으니'에 반포동 막대가 낮아지는 만큼 (폰에서도 보이게. 값은 기사에 없어 숫자 없이 '내림'만, 화면에 '막대 크기는 예시')


def stack_oksu(t=0, *, floor=FLOOR, hole="옥수동 집 팔아 낼 돈", stop=1190, **kw) -> dict:
    """c5_oksu 앞 10.9초를 한 장면으로(hold, 처음 = stack_loan 의 끝, 다리 컷 없음): 쪽지는 앞 장면 끝과 같은 9 대 3 으로 시작. 왼쪽 막대가 쪽지 아홉 장과 함께 물러가고 16억 막대의 쪽지 셋은 0.35초에 옅어지며, 그 막대가 왼쪽 가운데로 와 '반포동 집'(값 글 없음, 빈칸 글 '옥수동 집 판 돈') · 오른쪽에 '옥수동 집' 한 동이 들어와 섬
    → '떨어졌으니'에 반포동 막대가 눈에 띄게 낮아지고(FELL) 이름 위에 붉은 '내림 ↓' → '옮기려'에 집이 창턱을 따라 빈칸 쪽으로 미끄러지기 시작함(허공에 뜨지 않음). 다 가기 전에 다음 컷('막상' = 유리창의 '팝니다')으로 자름 — 안 팔리는 것은 그 종이가 보여 줌(옛 테이프 두 조각은 뺌).
    cam 은 아주 느린 것만."""
    return stack(t, bars=[_bar(DUO_L, NAME_L, PRICE, [_LOAN6, _CASH9S], size=56, lid=CAP6, notes=UNDER),
                          _bar(DUO_R, NAME_R, PRICE2, [[f"대출 최대 {CAP4}억", CAP4, "loan", 53], [f"들고 올 돈|{CASH2}억", CASH2, "cash", 150, 54]], size=56, lid=CAP4, notes=NOTES - UNDER)],
                 zoom=DUO, floor=floor, move=[[0.05, 0, -760, 1.1], [0.15, 1, 540, 1.2]], names=[[0.35, 1, "반포동 집", 62]], notesOff=[[0.05, 1, 0.35]],
                 at=[[0.1, 1, [["대출", CAP4, "loan", 56], [hole, CASH2, "cash", 56]], 0.7]],
                 piece={"s": "옥수동 집", "v": OWN, "x": 1440, "z": 76, "in": 0.7, "from": "right", "go": ["p_move", stop, 0, 2.6], "tapes": False, "bar": 1},
                 low=["p_fell", 1, FELL], over=[["p_fell", 1, "내림 ↓", 72, "#ff6b5e"]], **kw)


# ---------------------------------------------------------------- 통장
def book(t=0, *, x=930, y=574, w=1230, h=560, pages: list, slot: str = "hpbook", **kw) -> dict:
    """hp_book 밑그림: 은행 이름·로고·날짜 숫자 없는 통장. (x, y) = 오른쪽 쪽의 가운데, 왼쪽 장은 화면 밖으로 이어짐.
    pages=[{t(넘어오는 때), tab('21년째'), rows:[[[글, 자리 0~1, 색, 맞춤]…]…], t0·t1(첫 줄·마지막 줄이 찍히는 때)}] — t0 가 없으면 every 초마다 한 줄
    n(한 칸에 몇 줄)·blocks(세로 칸 1|2)·pitch(줄 높이)·size(글 48)·cols([[머리글, 자리]…])·head·vl(세로줄 자리)
    total=[때, 작은 말, 큰 숫자, 크기, 그 위 44px 한 줄] 맨 아래 합계 (작은 말이 None 이면 가운데 두 줄: 44px 한 줄 / 큰 붉은 글). 줄은 모두 통째로 찍힘(왼쪽부터 닦지 않음) · 쪽마다 foot=[때, [[글, 크기, 색]…]] 아래 빈 자리의 말(쪽과 함께 넘어감) · big=[때, 글, 크기] 쪽을 어둡게 덮고 주인공 숫자 · pages 안의 cols 는 그 쪽만의 머리글 · close=때(왼쪽 겉장이 넘어와 덮임, closeDur 1.05초) · pre=True(줄 이름은 처음부터 찍혀 있고 금액만 차례로, 왼쪽 장은 빈 줄)
    pre=[때, 때](그동안 이름이 한 줄씩 찍힘) · pre="join"(이름과 금액이 함께 한 줄씩)
    kf(눕힌 정도: 1 = 정면, 0.93 = 식탁 위) · bills=True(줄이 찍힐 때마다 지폐가 한 장씩 빠져나감) · desk=True(뒤에 짙은 책상)."""
    return I("hp_book", t, x=x, y=y, w=w, h=h, pages=pages, slot=slot, slotCut=True, **{**N, **kw})


def _save_rows(first_month: int, n: int = 9) -> list:
    return [[["저금", 0.085], [f"{SAVE}만 원", 0.43, None, "right"], [f"{won(SAVE * (first_month + i))} 원", 0.79, None, "right"]] for i in range(n)]


def book_save(t=0, *, flips=(0.95, 1.85), **kw) -> dict:
    """c2_pay 둘째 컷(at ('p_month', -0.2) = dt -0.2): 통장 한 쪽이 화면 가득, '300만 원' 줄이 빠르게 찍히고 두 번 넘어가며 1년째 → 21년째 → 41년째(남은 금액은 달수 × 300만 셈) → '마흔'에 '40년 넘게'.
    예: shots=[{"at": "p_month", "dt": -0.2, "items": [P3.book_save(), air()]}]"""
    ys = (1, 21, 41)
    pages = [{"t": 0 if i == 0 else flips[i - 1], "tab": f"{y}년째", "rows": _save_rows((y - 1) * 12 + 1)} for i, y in enumerate(ys)]
    assert SAVE * ((ys[-1] - 1) * 12 + 9) < PRICE * 10_000          # 마흔한 해째에도 아직 15억에 못 미침
    return book(t, x=990, y=452, w=1560, h=1140, pages=pages, every=0.08, n=9, pitch=88, head=92, size=54, hz=42, kf=1, desk=True, vl=[0.165, 0.46, 0.825],
                cols=[["맡기신 금액", 0.31], ["남은 금액", 0.645]], tabU=0.912, tabZ=66, big=["p_forty", "40년 넘게", 190, -40], bigX=-30, slot="hpbook0", **{"bigDim": 0.88, **kw})   # bigDim = 큰 글이 뜰 때 통장을 어둡게 하는 만큼 (0.70 이면 뒤 숫자 줄이 글과 다툼)


# 줄 = '한 달 187,500원'. '이자 +187,500' 은 통장에 들어온 돈으로 읽혀서(2026-12-28 완성본 검수) 머리글을 '더 낸 대출이자'로, 합계는 '한 해 225만 원 더 냄'으로 — 빼기표를 쓰면 이자가 줄어든 것으로도 읽혀 쓰지 않음
_INT = [["한 달", 0.075, None, "left"], [f"{MONTH_INTEREST:,.0f}원", 0.925, "#a8322a", "right"]]
_BK = dict(y=565, h=460, n=4, blocks=3, pitch=54, head=60, size=46, hz=44, cols=[["더 낸 대출이자", 0.5]], vl=[], pre=True)
_TOTAL = [None, f"한 해 {YEAR_INTEREST // 10_000}만 원 더 냄", 92, "대출금리가 기준금리만큼 올랐다면, 1억 빌린 사람은"]   # 조건을 같이 적음: 2022년에 실제로 다 낸 돈이 아니라 대본의 셈
assert MONTH_INTEREST == int(MONTH_INTEREST) and len([_INT] * 12) * MONTH_INTEREST == YEAR_INTEREST
RATE_FROM, RATE_TO = 1.25, 3.5                                       # 한국은행 기준금리 2022년 1월 · 2023년 1월 (대본 F76 과 같은 값)
assert YEAR_INTEREST == round(1e8 * (RATE_TO - RATE_FROM) / 100)
RATE, RATE_WHEN = f"{RATE_FROM:g}% → {RATE_TO:g}%", "기준금리, 2022년 1월 → 2023년 1월"


BILL_CAM = [(-1, 960, 262, 1.5, 0.5), (0, 960, 250, 1.58, 5.8), ("p_var", 960, 440, 1.0, 1.0), (7.0, 960, 486, 1.075, 7.3)]   # c4_bill: 밤 창 위에 기준금리(1.5배부터라 왼쪽 주전자·오른쪽 냉장고가 화면 끝에 걸리지 않음) → '변동금리로'에 통장으로 내려와 비트 끝까지 한결같이 다가감


def rate_title(t="p_rate", out="p_var", *, x=960, y=262, size=150) -> list:
    """c4_bill 밤 창 위 큰 글: '1.25% → 3.5%'(150px) + 그 아래 '기준금리, 2022년 1월 → 2023년 1월'(56px) + 뒤 그늘. 카메라에 안 움직임(depth 0). BILL_CAM 과 짝 — 이 배율이라야 전등·시계와 안 겹침. book_interest 다음에 펼쳐 넣음."""
    o = {} if out is None else {"out": out, "odt": -0.1} if isinstance(out, str) else {"out": out}
    return [shade("top", 0.8, 0, 0.6, **o), big(t, RATE, x, y, size, depth=0, **o), say(t, RATE_WHEN, x, y + 88, 56, depth=0, **o)]


def book_interest(t="p_var", **kw) -> dict:
    """c4_bill 식탁 위 통장(kitchen(dark="p_dark") 다음): '변동금리로'에 카메라가 내려오며 식탁에 놓임, 이자 쪽 하나(저금 줄·쪽 넘김 없음). 머리글 '더 낸 대출이자', '1억'부터 '225만'까지 '한 달 187,500원' 이 정확히 열두 번 통째로 찍히고
    줄마다 옆의 지폐가 한 장씩 빠져나감 → '225만' +0.18초에 맨 아래 '대출금리가 기준금리만큼 올랐다면, 1억 빌린 사람은 / 한 해 225만 원 더 냄' 92px. 통장은 y 335 아래에만 있음.
    (이름만 먼저 찍어 두면 금액 칸이 6초 비어 보여서, 이름과 금액을 함께 찍음.) 찻잔은 화면 왼쪽 끝에 손잡이만 걸려서 이 비트에서는 뺌(mug=False).
    예: [P3.kitchen(dark="p_dark", mug=False), P3.book_interest(), *P3.rate_title(), air()], cam=P3.BILL_CAM, trans="cut" """
    pages = [{"t": -9, "t0": "p_eok", "t1": "p_225", "rows": [_INT] * 12}]
    return book(t, pages=pages, total=[["p_225", 0.18], *_TOTAL], bills=True, dir=-1, **{**_BK, "pre": "join", "in": "fade", "dur": 0.3, **kw})


def book_close(t=0, *, at=0.1, dur=0.6, **kw) -> dict:
    """c4_why 첫머리(hold): 앞 비트의 다 찍힌 통장이 at 초부터 dur(0.6)초 만에 덮임 (짙은 겉장, 은행 이름 없음). 0.7초면 다 닫혀 있으니 바로 다음 컷으로."""
    pages = [{"t": -9, "t0": -9, "t1": -8, "rows": [_INT] * 12}]
    return book(t, pages=pages, total=[-9, *_TOTAL], bills=True, dir=-1, close=at, closeDur=dur, **{**_BK, **kw})


# ---------------------------------------------------------------- 공책
MEMO = dict(x=930, y=640, w=1240, h=700)                             # 공책 가운데 (e_gu·e_mean·e_ask 같은 자리). 글 자리 x·y = 공책 가운데 기준
FORM = "내 동네 집값 - 대출 한도 = 들고 올 돈"
ASK = "내 동네 집값 - 대출 한도 = ?"
_X0, RED_PEN = -535, "#c8372c"
_HEAD = FORM.index("들고")
assert ASK[:_HEAD] == FORM[:_HEAD]


def memo(t=0, *, lines: list, slot: str = "hpmemo", **kw) -> dict:
    """hp_memo 밑그림: 공책 한 장(굵은 펜 글씨, NanumPen)·몽당연필·계산기. lines=[{t, s, x, y(글 밑줄 자리), size, out(지우는 때 — 덩어리째 0.2초에 옅어짐), mark=[[첫 글자, 끝 글자, 때?]](노란 형광펜), align, sw(굵기)}…]
    한 줄을 여러 번에 나눠 쓰려면 steps=[[때, 몇 글자까지]…] · 뒤쪽 글만 바꾸려면 swap=[때, 몇 글자까지 그대로, 새 글, 색] · 자리를 옮기려면 to=[때, x, y, size, 초].
    bar={t, x, y(바닥), w, loan:[높이, 글, 크기], cash:[글, 크기], hs:[[때, 위 칸 높이, 초]…], out} 손그림 막대 · under=[[때, x, y, 길이, 끝 때]…] 빨간 밑줄 두 줄 · arrow=[[때, x0, y0, x1, y1, 끝 때]…]
    box=[[때, 억, 초]…] 는 옛 노란 네모(이제 안 씀). 펜 글꼴은 고딕보다 좁고 작게 보여 표의 크기에 1.3배쯤을 줌. calc=False·pencil=False 로 소품을 뺌, pencil=[x, y, 돌림, 길이]."""
    for ln in lines:
        assert ln["size"] >= 60, f"공책 글은 60px 이상: {ln['s']}"
    return I("hp_memo", t, lines=lines, slot=slot, slotCut=True, **{**N, "sw": 0.05, **MEMO, **kw})


def _form(t, out=None, **kw) -> dict:
    return {"t": t, "s": FORM, "x": _X0, "y": -218, "size": 104, **({"out": out} if out is not None else {}), **kw}


def _late(t, d):
    return [t[0], t[1] + d] if isinstance(t, (list, tuple)) else [t, d] if isinstance(t, str) else t + d


# 끝까지 남는 네 줄 (식 아래): 한도 한 줄은 통째로 한 번에 나타나 자리를 지킴 — 다시 쓰거나 작게 줄이지 않음(2026-12-28 완성본 검수). 노란 형광펜 = 대출 한도와 그 값들, 빨간 밑줄 = 견줄 것
ROWS = [(f"{PRICE}억까지", CAP6), (f"{LOAN['steps'][1][0]}억까지", CAP4), ("그 위", LOAN["steps"][2][1])]
assert [c for _, c in ROWS] == [c for _, c in LOAN["steps"]]
_CAPX, _CAPY, CAPZ = (_X0 + 165, -30, 341), -112, 84                   # 한도 셋의 왼쪽 끝 x · y · 크기. 맨 앞에 AREA_CAP (어디 한도인지 — 없으면 지방 사람도 이 숫자로 셈함)
AREA_CAP = "수도권"                                                    # F89·F94 수도권·규제지역 한도
RATE40 = f"그중 서울은 집 없거나 팔고 옮기면 {LTV['그 밖']}%까지"         # 40% 가 누구 이야기인지 (집을 두고 더 사면 0% 라 빼놓고 적으면 틀림)
WHO = f"생애 첫 집이면 집값의 {LTV['생애 첫 집']}%까지"                        # 두 줄이 같은 꼴·같은 크기 — 한 줄에 두 조건을 붙이면 어느 % 에 붙는 말인지 헷갈림 (2026-12-28 두 번째 확인)
LESS = "→ 위 금액과 견줘 적은 쪽"                                          # '둘 중 적은 쪽'은 40%와 70% 가운데로 읽혔음 → 무엇과 견주는지 적음
assert LTV["안 팔고 더 삼"] == 0
assert LTV["그 밖"] == 40 and LTV["생애 첫 집"] == 70 and _loan(10, "그 밖") == 4 < _cap(10) == _loan(PRICE, "생애 첫 집")   # '적은 쪽': 10억 집은 40%(4억)가, 15억 첫 집은 한도(6억)가 더 적음


def _caps(t=None, out=None) -> list:
    """한도 한 줄: '15억까지 6억 / 25억까지 4억 / 그 위 2억'. t = 통째로 나타나는 때(None = 앞 비트에서 이미 서 있음), 값에 말을 따라 형광펜."""
    o = {"out": out} if out is not None else {}
    ls = [{"t": -9 if t is None else t, "whole": True, "s": AREA_CAP, "x": _X0, "y": _CAPY, "size": CAPZ, "color": RED_PEN, **o}]
    for (a, cap), x, on in zip(ROWS, _CAPX, (["p_15", 0.7], ["p_4", 0.0], ["p_4", 0.45])):
        s = f"{a} {cap}억"
        ls.append({"t": -9 if t is None else t, "whole": True, "s": s, "x": x, "y": _CAPY, "size": CAPZ, "mark": [[len(s) - 2, len(s), *([] if t is None else [on])]], **o})
    return ls


def _rate(t=None, out=None) -> list:
    """그 아래 세 줄: RATE40(크게, 형광펜은 '40%' 말에) · WHO · LESS. t = 첫 줄을 쓰기 시작하는 (cue, 늦춤) — 1.7초 안에 다 섬(말보다 조금 먼저, 다음 비트 '9억' 앞까지 4초 읽게)."""
    o, k = {"out": out} if out is not None else {}, RATE40.index("40%")
    at = lambda d: -9 if t is None else _late(t, d)                   # noqa: E731
    return [{"t": at(0), "dur": 0.6, "s": RATE40, "x": _X0, "y": -4, "size": 84, "mark": [[k, k + 3, *([] if t is None else ["p_40"])]], **o},
            {"t": at(0.65), "dur": 0.45, "s": WHO, "x": _X0, "y": 86, "size": 84, **o}, {"t": at(1.2), "dur": 0.45, "s": LESS, "x": _X0, "y": 179, "size": 104, **o}]


_LESSLINE = [66, 198, 204]                                             # LESS 의 '적은 쪽' 아래 빨간 밑줄 (x, y, 길이)


def memo_gu(t=0, *, first=0.45, **kw) -> dict:
    """e_gu 전체(kitchen() 다음, group 'kitchen2'): 식 한 줄이 말을 따라 세 번에 써짐 — '내 동네 집값'(first 초) · '- 대출 한도'('대출') · '= 들고 올 돈'('돈입니다')
    → '국토교통부'에 '집값은 →' 자리에 크게 '국토교통부 / 실거래가 공개시스템', 이 글은 한도가 나오기 전에 지움 → '서울과'에 식의 '대출 한도'에 형광펜, 이어서 한도 한 줄이 통째로(값마다 말에 맞춰 형광펜)
    → '팔고'에 그 아래 '서울은 집값의 40%까지' / '집 없거나 팔고 옮길 때, 생애 첫 집은 70%' / '→ 위 금액과 견줘 적은 쪽'. 네 줄은 다시 쓰지 않고 e_mean '9억' 앞까지 남음. 나머지 단서(서민 60%·추가 매수 0%·규제지역)는 설명란."""
    gone = ["p_seoul", -0.12]
    n1, n2 = len("내 동네 집값"), len("내 동네 집값 - 대출 한도")
    assert FORM[:n1] == "내 동네 집값" and FORM[:n2].endswith("한도")
    k = FORM.index("대출")
    lines = [{**_form(first), "steps": [[first, n1], ["p_loan", n2], [["p_left", -0.25], len(FORM)]], "mark": [[k, n2, ["p_seoul", 0.35]]]},
             {"t": ["p_molit", -0.1], "s": "국토교통부", "x": -330, "y": 6, "size": 150, "out": gone}, {"t": ["p_molit", 0.65], "s": "실거래가 공개시스템", "x": -330, "y": 141, "size": 140, "out": gone}]
    return memo(t, lines=lines + _caps(["p_seoul", 0.75]) + _rate("p_sell"), arrow=[["p_molit", -244, -112, -228, -182, gone]], under=[[["p_sell", 1.75], *_LESSLINE]], **kw)


_BAR = {"x": -520, "y": 164, "w": 380, "loan": [100, "대출", 96], "cash": ["들고 올 돈", 104]}
HIGH, LOW = 214, 88                                                  # 위 칸 높이(공책 px): 9억 넘게 / 적을 때


def _mine(t1, t2, t3, **o) -> list:
    """끝 세 줄: 이미 집이 있는 사람에게 같은 식이 뜻하는 것 ('내 집 사려는 사람'은 '내 집 마련'으로 잘못 읽혀 '내 집을 살 사람'으로)."""
    return [{"t": t1, "s": "집이 있다면", "x": _X0, "y": -108, "size": 92, **o}, {"t": t2, "s": "내 집을 살 사람이", "x": _X0, "y": 2, "size": 124, **o}, {"t": t3, "s": "들고 올 돈", "x": _X0, "y": 140, "size": 150, "mark": [[0, 6]], **o}]


def memo_mean(t=0, **kw) -> dict:
    """e_mean(hold): '9억' 0.4초 앞에 한도 글을 지움 → 손그림 막대가 섬: 아래 푸른 칸 '대출', 위 노란 점선 칸 '들고 올 돈'이 높게 + '9억 넘게 / → 팔 집이나 큰 현금' → '적을수록'에 같은 칸이 줄고 '적을수록 / → 첫 집 구하는 사람도 / 살 수 있음'
    → '오를지'부터 '집이' 앞까지는 다른 그림(화면 가득 사진 + 큰 글, _hp_vis_c 의 샷)이 가림. 그동안 글을 갈아 끼워, resume 으로 돌아오면 '집이 있다면'이 이미 서 있고 '내 집을 살 사람이 / 들고 올 돈', 식의 '들고 올 돈'에 빨간 밑줄."""
    gone, less, hid = ["p_nine", -0.4], ["p_less", -0.12], ["p_know", 0.6]
    lines = [_form(-9, mark=[[FORM.index("대출"), FORM.index("대출") + 5]]), *_caps(out=gone), *_rate(out=gone),
             {"t": ["p_nine", 0.3], "s": f"{CASH}억 넘게", "x": -60, "y": -58, "size": 162, "mark": [[0, 2]], "out": less},
             {"t": ["p_cashin", -0.35], "whole": True, "s": "→ 팔 집이나", "x": -60, "y": 58, "size": 114, "out": less}, {"t": ["p_cashin", -0.1], "whole": True, "s": "큰 현금", "x": 56, "y": 158, "size": 114, "out": less},
             {"t": ["p_less", 0.12], "s": "적을수록", "x": -60, "y": -58, "size": 162, "out": hid},
             {"t": ["p_less", 0.45], "whole": True, "s": "→ 첫 집 구하는", "x": -60, "y": 58, "size": 114, "out": hid}, {"t": ["p_less", 0.7], "whole": True, "s": "사람도 살 수 있음", "x": 26, "y": 156, "size": 104, "out": hid},
             *_mine(["p_know", 1.0], ["p_you", 0.5], ["p_you", 1.6])]
    return memo(t, lines=lines, bar={**_BAR, "t": ["p_nine", -0.15], "hs": [["p_nine", HIGH, 0.7], ["p_less", LOW, 0.8]], "out": hid}, under=[[-9, *_LESSLINE, gone], [["p_you", 2.5], 300, -188, 240]], **kw)


ASK_HINT = (f"서울 {PRICE}억까지는 {CAP6}억과 집값의 {LTV['그 밖']}% 중 적은 쪽", f"생애 첫 집은 {LTV['그 밖']}% 대신 {LTV['생애 첫 집']}%, 지방은 다름")       # 말에는 없는 두 조건: 빼면 8억 집을 8-6=2억으로 셈함(실제로는 40%·70% 가 먼저 걸림), 지방 사람은 답을 못 함 (F94·F114)


def memo_ask(t=0, *, out=None, **kw) -> dict:
    """e_ask 첫머리(hold): 아래 글과 밑줄이 0.2초에 옅어지고, 식 한 줄이 가운데로 내려오며 커짐, '들고 올 돈'이 빨간 '?' 로 바뀜. 끝까지 지우지 않음(창으로 빠져나가는 동안에도 남음). out=초 를 주면 그때 지움."""
    end = {"out": out} if out is not None else {}
    lines = [{**_form(-9, mark=[[FORM.index("대출"), FORM.index("대출") + 5]]), "to": [0.12, _X0, -42, 122, 0.8], "swap": [0.08, _HEAD, "?", RED_PEN], **end},
             *_mine(-9, -9, -9, out=0.02),
             *[{"t": 1.0 + 0.25 * i, "whole": True, "s": s, "x": _X0, "y": 60 + 88 * i, "size": 80, **end} for i, s in enumerate(ASK_HINT)]]
    return memo(t, lines=lines, under=[[-9, 300, -188, 240, 0.02]], **kw)


# ---------------------------------------------------------------- 부엌
def kitchen(t=0, *, dark=None, **kw) -> dict:
    """사람 없는 밤 부엌 (화면 전체, x 960·y 440 고정): 매단 등·벽시계(초침 똑딱)·얇은 커튼·식어 가는 찻잔·창밖 = 밤 한강 진짜 사진(물결·불빛·강변길 차가 움직임), 아래 절반은 나무 식탁.
    창 유리 상자를 X.screen 으로 남김 → 다음 그림 trans='portal' 이면 창밖으로. c4_bill·e_gu 에 똑같이 한 번씩 부름(값을 바꾸지 말 것).
    dark=때 → 그때부터 1.2초에 걸쳐 창밖 도시 불빛만 한 단계 어두워짐 (c4_bill: kitchen(dark="p_dark")). dim=[[때, 진하기 0~1]…] 로 직접 적을 수도 있음."""
    if dark is not None:
        kw["dim"] = [[dark, 0.45]]
    return I("hp_kitchen", t, x=960, y=440, w=2040, h=1180, img="hp_cm_hangang_night", **{**N, **kw})
