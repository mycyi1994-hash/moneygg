"""housing(4편) 막대·통장·공책·부엌 도우미 — 화면(_hp_vis_a·b·c)은 여기 함수만 부름. 그림 = web/scenes/paper_hp3.js.

비트마다 정해 둔 함수 하나 → 조각 하나. 그 비트(또는 컷)의 cue 는 CUES[함수 이름] 을, 소리는 SFX[함수 이름] 을 비트 kw 에 합침.
  from . import _hp_parts3 as P3
  put(VIS, "c6_move", [glass(…), P3.stack_move(), when(…), air()], {"cue": {**P3.CUES["stack_move"], …}, "sfx": P3.SFX["stack_move"] + […], "pic": -0.5}, group="stack")

  막대  stack_cap · stack_move · stack_cash · stack_copies · stack_first · stack_loan · stack_oksu   (밑그림 stack())
  통장  book_save(c2_pay 둘째 컷) · book_interest(c4_bill) · book_close(c4_why)                      (밑그림 book())
  공책  memo_gu(e_gu) · memo_mean(e_mean) · memo_ask(e_ask)                                         (밑그림 memo())
  부엌  kitchen()  — c4_bill·e_gu 에 한 번씩 (hold·이어감 비트엔 다시 넣지 않음: 같은 그림판에 그대로 남아 있음)

때를 적는 자리는 모두  cue 이름 | 초(그 그림이 시작한 때부터) | (cue 이름, 더 늦춤 초)  셋 다 됨.
cue 이름은 비트 kw["cue"] 에 있어야 함 — 없으면 엔진이 조용히 0초로 봄(조각 속은 _check_cues 가 안 봄) → 그래서 CUES 를 꼭 합칠 것.
이어지는 비트의 막대·통장·공책은 같은 slot 이라 뒤 조각이 앞 조각을 그대로 대신함(앞 조각의 끝 = 뒤 조각의 처음). 좌표는 모두 패널(가운데 960, 440).
"""
from __future__ import annotations

from ._hp_items import CAP, N
from ._kit import I

# ---------------------------------------------------------------- 셈 (손으로 적은 숫자 없음)
CAP6, CAP4 = 6, 4                                                    # 한도(억): 15억까지 / 15억 넘고 25억까지
PRICE, PRICE2, OWN = 15, 16, 10                                      # 예시 집값 둘 · 가진 집(억)
CASH, CASH2, CASH2_OLD, NEED = PRICE - CAP6, PRICE2 - CAP4, PRICE2 - CAP6, PRICE - OWN
assert (CASH, CASH2, CASH2_OLD, NEED) == (9, 12, 10, 5) and NEED <= CAP6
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
    "stack_cash": {},
    "stack_copies": {"p_cash": "현금으로"},
    "stack_first": {"p_first": "첫"},
    "stack_loan": {"p_four": "4억", "p_news": "보도에", "p_buy": "사려는"},
    "stack_oksu": {"p_opp": "반대입니다", "p_fell": "떨어졌으니"},
    "book_save": {"p_month": "달에", "p_forty": "마흔"},
    "book_interest": {"p_rate": "기준금리가", "p_eok": "1억", "p_225": "225만", "p_dark": "그러는"},
    "book_close": {},
    "memo_gu": {"p_town": "동네", "p_loan": "대출", "p_left": "돈입니다", "p_molit": "국토교통부", "p_seoul": "서울과", "p_15": "15억", "p_over": "넘으면", "p_4": "4억", "p_sell": "팔고", "p_40": "40%까지만"},
    "memo_mean": {"p_nine": "9억", "p_less": "적을수록", "p_know": "오를지", "p_you": "분에게는"},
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
    "stack_cap": [{"cue": "p_six", "at": 0.42, "type": "m_stamp", "gain": 0.55}],
    "stack_move": [{"cue": "p_sell", "at": 0.1, "type": "m_slide", "gain": 0.34}, {"cue": "p_sell", "at": 0.96, "type": "m_place", "gain": 0.5}, {"cue": "p_limit", "at": 0.0, "type": "m_place", "gain": 0.3}],
    "stack_cash": [{"at": 0.3, "type": "m_slide", "gain": 0.3}, {"at": 1.25, "type": "m_sub", "gain": 0.3}],
    "stack_copies": [{"cue": "p_cash", "at": 0.55, "type": "m_place", "gain": 0.42}, {"cue": "p_cash", "at": 1.25, "type": "m_place", "gain": 0.36}],
    "stack_first": [],
    "stack_loan": [{"cue": "p_four", "at": 0.0, "type": "m_stamp", "gain": 0.65}, {"cue": "p_four", "at": 0.06, "type": "m_slide", "gain": 0.26}] +
                  [{"cue": "p_buy", "at": a, "type": "m_flip", "gain": g} for a, g in ((0.72, 0.3), (1.5, 0.26), (2.2, 0.22), (2.7, 0.2))],
    "stack_oksu": [{"cue": "p_opp", "at": 0.1, "type": "m_slide", "gain": 0.24}, {"cue": "p_opp", "at": 1.85, "type": "m_slide", "gain": 0.28}],
    "book_save": [{"cue": "p_month", "at": -0.15, "type": "m_type", "dur": 2.0, "gain": 0.22}, {"cue": "p_month", "at": 0.8, "type": "m_flip", "gain": 0.34}, {"cue": "p_month", "at": 1.7, "type": "m_flip", "gain": 0.3}],
    "book_interest": [{"cue": "p_eok", "at": -0.75, "type": "m_flip", "gain": 0.3}] + [{"cue": "p_eok", "at": 0.0, "type": "m_type", "dur": 2.3, "gain": 0.2}],
    "book_close": [{"at": 1.15, "type": "m_place", "gain": 0.34}],
    "memo_gu": [{"cue": c, "at": 0.02, "type": "m_pen", "gain": 0.3} for c in ("p_loan", "p_left", "p_molit", "p_seoul", "p_15", "p_over", "p_4")] + [{"cue": "p_40", "at": -0.68, "type": "m_pen", "gain": 0.3}] + [{"at": 0.5, "type": "m_pen", "gain": 0.3}],
    "memo_mean": [{"cue": c, "at": 0.02, "type": "m_pen", "gain": 0.3} for c in ("p_nine", "p_less", "p_you")],
    "memo_ask": [{"at": 0.45, "type": "m_pen", "gain": 0.3}],
}

# ---------------------------------------------------------------- 막대
SX, SX_L, SX_R, SX_P = 700, 540, 1340, 1400                          # 막대 하나일 때 · 둘일 때 왼·오른쪽 · 조각 자리 (가운데 x)
NAME15, NAME16 = f"{PRICE}억 원짜리 집", f"{PRICE2}억 집"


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
    notes=[[때, 막대, 모두 몇 장]…] · flow=[첫 때, 끝 때, 떠나는 막대, 가는 막대, 장수] · sill=False(창턱을 안 그림 — 유리창 조각이 그릴 때)."""
    for e in kw.get("at") or []:
        b = bars[e[1]]
        _fit(b["name"], b["total"], e[2])
    return I("hp_stack", t, x=0, y=0, bars=bars, slot=slot, slotCut=True, **{**N, **kw})


_LOAN6 = [f"대출 최대 {CAP6}억", CAP6, "loan", 44]
_CASH9 = [f"들고 올 돈|{CASH}억", CASH, "cash", 150]
_NEED5 = [f"빌릴 돈|{NEED}억", NEED, "loan", 150]
_HOME = [f"내 집 {OWN}억", OWN, "home", 84]


def stack_cap(t=0, *, x=SX, **kw) -> dict:
    """c6_cap 둘째 컷(at p_max, group 'cap'): 흰 뼈대 '15억 원짜리 집' → 대출 6억이 차고 '6억' 0.42초 뒤 뚜껑이 쾅 → '9억'에 금색 빈칸 → '기억해' 0.7초 앞부터 그 칸만 밝게.
    예: shots=[{"at": "p_max", "group": "cap", "items": [유리창, P3.stack_cap(), note(("…"), "한도까지 다 빌렸을 때", 1400, 700), air()]}]"""
    return stack(t, bars=[_bar(x, NAME15, PRICE, [], size=64)], names=[["p_nine", 0, NAME15, 48]],
                 at=[[0.05, 0, [[f"대출 최대 {CAP6}억", CAP6, "loan", 84]], 0.6], ["p_nine", 0, [_LOAN6, _CASH9], 0.55]],
                 lid=[[["p_six", 0.42], 0, CAP6]], focus=[[["p_keep", -0.7], "cash"]], **kw)


def stack_move(t=0, *, x=SX, px=SX_P, **kw) -> dict:
    """c6_move(비트 처음부터, group 'stack', 앞 'cap' 막대와 같은 자리): '이미'에 창턱 오른쪽에 집 한 동 → '10억'에 이름표 → '판'에 뚜껑이 열리고 집이 들려 빈칸 위로 미끄러져
    '판' +0.96초에 내려앉으며 대출을 6억에서 5억으로 누름 → '빌릴 돈 5억' → '대출'에 옆에서 '한도 6억' 눈금."""
    return stack(t, bars=[_bar(x, NAME15, PRICE, [_LOAN6, _CASH9], size=48, lid=CAP6)],
                 piece={"s": f"내 집 {OWN}억", "v": OWN, "x": px, "z": 84, "in": "p_own", "label": "p_ten", "slot": "p_sell", "over": CAP6},
                 lid=[[["p_sell", -0.45], 0, None]],
                 at=[[["p_sell", -0.05], 0, [_LOAN6, ["", CASH, "cash", 150]], 0.4], [["p_sell", 0.74], 0, [["", NEED, "loan", 72], _HOME], 0.22], [["p_sell", 1.0], 0, [_NEED5, _HOME], 0.45]],
                 marks=[["p_limit", 0, CAP6, f"한도 {CAP6}억", 56]], **kw)


def stack_cash(t=0, *, x=SX, **kw) -> dict:
    """c6_cash 첫머리(hold 로 이어감): 대출은 왼쪽·집은 오른쪽으로 빠지고 1.25초에 띠지 두른 현금 한 덩어리가 내려앉음."""
    return stack(t, bars=[_bar(x, NAME15, PRICE, [_NEED5, _HOME], size=48)], marks=[[-9, 0, CAP6, f"한도 {CAP6}억", 56, 0.1]],
                 at=[[0.25, 0, [["전부 현금", PRICE, "gold", 124]], 1.0]], **kw)


def stack_copies(t=0, *, xs=(350, 950, 1550), **kw) -> dict:
    """c6_cash 셋째 컷(at p_cash, resume 'stack', cam 은 (0, 960, 440, 1.0)): '전부 현금' 막대가 왼쪽에 서 있고 같은 막대가 하나(+0.55초), 또 하나(+1.25초) 내려앉음. 값 글 없음."""
    return stack(t, bars=[_bar(xs[0], "", PRICE, [["전부 현금", PRICE, "gold", 124]])], copies=[[["p_cash", 0.55], xs[1]], [["p_cash", 1.25], xs[2]]], **kw)


def stack_first(t=0, *, x=SX, label=2.2, **kw) -> dict:
    """c5_first 셋째 컷(at '첫', group 'stall'): '15억 집' 막대에 대출 6억과 뚜껑, 위는 흰 뼈대. label 초(말 '보탤' = 비트 16.3초 → 컷 시작부터 2.2초)에 집 조각이 있던 자리가 회색 점선 빈칸 '팔 집 없음'으로."""
    return stack(t, bars=[_bar(x, f"{PRICE}억 집", PRICE, [_LOAN6], size=60, lid=CAP6)], at=[[label, 0, [_LOAN6, ["팔 집 없음", CASH, "empty", 88]], 0.35]], **kw)


def stack_loan(t=0, *, start=SX, xl=SX_L, xr=SX_R, flow_end=14.4, old=True, **kw) -> dict:
    """c5_loan(hold): 막대가 왼쪽으로 비키고 오른쪽에 '16억 집'이 들어섬, 뚜껑은 둘 다 6억(왼쪽 9억·오른쪽 10억, 같은 크기) → '4억'에 오른쪽 뚜껑만 쾅, 빈칸이 12억으로 자람(주인공 150px)
    → '보도에'부터 쪽지 여섯 장씩 → '사려는'부터 flow_end 초까지 오른쪽 여섯 장이 모두 왼쪽으로(12 대 0).
    old=False 면 뚜껑이 내려오기 전 오른쪽 빈칸에 숫자(16-6=10억) 없이 '들고 올 돈'만."""
    c0 = [f"들고 올 돈|{CASH2_OLD}억" if old else "들고 올 돈", CASH2_OLD, "cash", 72 if old else 60]
    return stack(t, bars=[_bar(start, f"{PRICE}억 집", PRICE, [_LOAN6, ["팔 집 없음", CASH, "empty", 88]], size=60, lid=CAP6),
                          _bar(2360, NAME16, PRICE2, [_LOAN6, c0], size=60, lid=CAP6)],
                 move=[[0.35, 0, xl, 1.1], [0.5, 1, xr, 1.3]],
                 at=[[0.15, 0, [_LOAN6, [f"들고 올 돈|{CASH}억", CASH, "cash", 72]], 0.7],
                     [["p_four", -0.02], 1, [[f"대출 최대 {CAP4}억", CAP4, "loan", 44], [f"들고 올 돈|{CASH2}억", CASH2, "cash", 150]], 0.6]],
                 lid=[["p_four", 1, CAP4]], notes=[["p_news", 0, 6], ["p_news", 1, 6]], flow=["p_buy", flow_end, 1, 0, 6], **kw)


def stack_oksu(t=0, *, x=SX, xl=SX_L, xr=SX_R, px=1390, **kw) -> dict:
    """c5_oksu 첫 9.1초(hold): 왼쪽 막대가 물러가고 16억 막대가 가운데로 와 '반포동 집'(값 글 없음) · 오른쪽 유리에 테이프로 붙은 '옥수동 집' 한 동
    → '반대입니다'부터 두 번(+0, +1.75초) 당겨지지만 테이프만 늘어나고 되돌아감 → '떨어졌으니'에 막대가 조금 낮아지고 조각이 거의 닿을 듯 버팀."""
    return stack(t, bars=[_bar(xl, f"{PRICE}억 집", PRICE, [_LOAN6, [f"들고 올 돈|{CASH}억", CASH, "cash", 72]], size=60, lid=CAP6, notes=12),
                          _bar(xr, NAME16, PRICE2, [[f"대출 최대 {CAP4}억", CAP4, "loan", 44], [f"들고 올 돈|{CASH2}억", CASH2, "cash", 150]], size=60, lid=CAP4)],
                 move=[[0.05, 0, -760, 1.1], [0.15, 1, x, 1.2]], names=[[0.35, 1, "반포동 집", 64]],
                 at=[[0.1, 1, [["대출", CAP4, "loan", 52], ["들고 올 돈", CASH2, "cash", 64]], 0.7]],
                 piece={"s": "옥수동 집", "v": OWN, "x": px, "y": CAP4 + 0.9, "z": 72, "in": 0.75, "hang": True, "stuck": "p_opp", "near": "p_fell", "reach": 98, "bar": 1},
                 low=["p_fell", 1, 0.9], **kw)


# ---------------------------------------------------------------- 통장
def book(t=0, *, x=930, y=574, w=1230, h=560, pages: list, slot: str = "hpbook", **kw) -> dict:
    """hp_book 밑그림: 은행 이름·로고·날짜 숫자 없는 통장. (x, y) = 오른쪽 쪽의 가운데, 왼쪽 장은 화면 밖으로 이어짐.
    pages=[{t(넘어오는 때), tab('21년째'), rows:[[[글, 자리 0~1, 색, 맞춤]…]…], t0·t1(첫 줄·마지막 줄이 찍히는 때)}] — t0 가 없으면 every 초마다 한 줄
    n(한 칸에 몇 줄)·blocks(세로 칸 1|2)·pitch(줄 높이)·size(글 48)·cols([[머리글, 자리]…])·head·vl(세로줄 자리)
    total=[때, 작은 말, 큰 숫자, 크기, 그 위 44px 한 줄] 맨 아래 합계 · 쪽마다 foot=[때, [[글, 크기, 색]…]] 아래 빈 자리의 말(쪽과 함께 넘어감) · big=[때, 글, 크기] 쪽을 어둡게 덮고 주인공 숫자 · pages 안의 cols 는 그 쪽만의 머리글 · close=때(왼쪽 겉장이 넘어와 덮임, 1.05초)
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
                cols=[["맡기신 금액", 0.31], ["남은 금액", 0.645]], tabU=0.912, tabZ=66, big=["p_forty", "40년 넘게", 190, -40], bigX=-30, slot="hpbook0", **kw)


_INT = [["이자", 0.2], [f"+{MONTH_INTEREST:,.0f}", 0.92, "#a8322a", "right"]]
_BK = dict(n=6, blocks=2, pitch=52, head=58, size=48, hz=36, cols=[["찾으신 금액", 0.68]], vl=[0.4])
_TOTAL = ["이자 한 해", f"+{YEAR_INTEREST // 10_000}만 원", 130, "변동금리로 1억 빌렸다면"]
BASE_RATE = [["기준금리 1.25% → 3.5%", 60], ["2022년 1월 → 2023년 1월", 44]]


def _old_rows() -> list:
    one = [["저금", 0.2], [f"{SAVE}만 원", 0.92, None, "right"]]
    return [one if i % 6 < 5 else [] for i in range(12)]             # 단마다 다섯 줄 — 여섯째 줄은 비워 아래 '기준금리' 글과 붙지 않게


def book_interest(t=0, **kw) -> dict:
    """c4_bill 식탁 위 통장(kitchen(dark="p_dark") 다음에 넣음): 처음엔 저금 줄이 찍힌 쪽 → '기준금리가'에 쪽 아래 빈 자리에 '기준금리 1.25% → 3.5%'(60px)와 때(44px) → '1억' 0.75초 앞에 쪽이 넘어가고 '1억'부터 '225만'까지 '이자 +187,500' 이 정확히 열두 줄,
    줄마다 옆의 지폐가 한 장씩 빠져나감 → '225만' +0.18초에 맨 아래 '변동금리로 1억 빌렸다면 / 이자 한 해 +225만 원' 130px.
    샷표의 글 셋(기준금리 줄·이자 한 해·변동금리로 1억)이 모두 이 안에 있음 — 화면에 따로 적지 말 것."""
    pages = [{"t": -9, "t0": -9, "t1": -8, "rows": _old_rows(), "cols": [["맡기신 금액", 0.68]], "foot": ["p_rate", BASE_RATE]}, {"t": ["p_eok", -0.75], "t0": "p_eok", "t1": "p_225", "rows": [_INT] * 12}]
    return book(t, pages=pages, total=[["p_225", 0.18], *_TOTAL], bills=True, dir=-1, **{**_BK, **kw})


def book_close(t=0, *, at=0.12, **kw) -> dict:
    """c4_why 첫머리(hold): 앞 비트의 다 찍힌 통장이 at 초부터 1.05초 동안 덮임 (짙은 겉장, 은행 이름 없음)."""
    pages = [{"t": -9, "t0": -9, "t1": -8, "rows": [_INT] * 12}]
    return book(t, pages=pages, total=[-9, *_TOTAL], bills=True, dir=-1, close=at, **{**_BK, **kw})


# ---------------------------------------------------------------- 공책
MEMO = dict(x=930, y=640, w=1240, h=700)                             # 공책 가운데 (e_gu·e_mean·e_ask 같은 자리). 글 자리 x·y = 공책 가운데 기준
FORM = "내 동네 집값 - 대출 한도 = 들고 올 돈"
ASK = "내 동네 집값 - 대출 한도 = ?"
_X0 = -535


def memo(t=0, *, lines: list, slot: str = "hpmemo", **kw) -> dict:
    """hp_memo 밑그림: 공책 한 장(굵은 펜 글씨, NanumPen)·연필·계산기. lines=[{t, s, x, y(글 밑줄 자리), size, out(지우는 때), mark=[[첫 글자, 끝 글자]](노란 형광펜), align}…]
    한 줄을 여러 번에 나눠 쓰려면 steps=[[때, 몇 글자까지]…].
    box=[[때, 억, 초]…](억 = None 이면 지움, 1억 = bu 24px, 자리 boxAt=[왼쪽 x, 바닥 y, 너비]) · under=[[때, x, y, 길이, 끝 때]…] 빨간 밑줄 두 줄 · arrow=[[때, x0, y0, x1, y1, 끝 때]…]
    펜 글꼴은 고딕보다 좁고 작게 보여 표의 크기에 1.3배쯤을 줌 (76 → 104). calc=False·pencil=False 로 소품을 뺌."""
    for ln in lines:
        assert ln["size"] >= 44, f"공책 글은 44px 이상: {ln['s']}"
    return I("hp_memo", t, lines=lines, slot=slot, slotCut=True, **{**N, **MEMO, **kw})


def _form(t, out=None) -> dict:
    return {"t": t, "s": FORM, "x": _X0, "y": -218, "size": 104, **({"out": out} if out is not None else {})}


_RATE = [("집값의 40%까지", -522, 10, 176), ("규제지역 · 생애 첫 집 70%, 서민·실수요자 60%, 그 안에서 위 한도", -522, 94, 55), ("집을 안 팔고 더 사면 0%", -522, 150, 56)]


def _rate(t, out=None) -> list:
    o = {"out": out} if out is not None else {}
    big, n1, n2 = _RATE
    a = big[0].index("40%")
    return [{"t": t, "s": big[0], "x": big[1], "y": big[2], "size": big[3], "mark": [[a, a + 3]], **o},
            {"t": _late(t, 0.35), "s": n1[0], "x": n1[1], "y": n1[2], "size": n1[3], **o}, {"t": _late(t, 0.75), "s": n2[0], "x": n2[1], "y": n2[2], "size": n2[3], **o}]


def _late(t, d):
    return [t[0], t[1] + d] if isinstance(t, (list, tuple)) else [t, d] if isinstance(t, str) else t + d


def memo_gu(t=0, *, first=0.45, **kw) -> dict:
    """e_gu 전체(kitchen() 다음, group 'kitchen2'): 식 한 줄이 말을 따라 세 번에 써짐 — '내 동네 집값'(first 초, 화면 속으로 들어오자마자 → 빈 공책으로 멈춰 있지 않게) · '- 대출 한도'('대출') · '= 들고 올 돈'('돈입니다')
    → '국토교통부'에 집값 밑에 화살표와 '국토교통부 실거래가 공개시스템' → '서울과'에 오른쪽 빈 자리에 '수도권·규제지역 / 한도는 시가 기준' → '15억'·'넘으면'·'4억'에 한도 세 줄
    → '팔고' 0.95초 뒤 모두 지우고 '40%까지만' 0.7초 앞(말 '집값의')부터 그 자리에 '집값의 40%까지'(40% 에 노란 형광펜)와 예외 두 줄."""
    off = ["p_sell", 0.95]                                           # 지우는 데 0.4초 → '집값의 40%' 를 쓰기 직전까지 표를 읽을 수 있게 (-0.2 면 셋째 줄이 0.7초만 보였음)
    rows = [("p_15", "15억까지", f"{CAP6}억", 0), ("p_over", "25억까지", f"{CAP4}억", 1), (["p_4", 0.0], "그 위", "2억", 2)]
    n1, n2 = len("내 동네 집값"), len("내 동네 집값 - 대출 한도")
    assert FORM[:n1] == "내 동네 집값" and FORM[:n2].endswith("한도")
    lines = [{**_form(first), "steps": [[first, n1], ["p_loan", n2], [["p_left", -0.25], len(FORM)]]},
             {"t": "p_molit", "s": "국토교통부 실거래가 공개시스템", "x": -178, "y": -122, "size": 68, "out": off}]
    for c, a, b, i in rows:
        y = -26 + i * 90
        lines += [{"t": c, "s": a, "x": -522, "y": y, "size": 96, "out": off}, {"t": _late(c, 0.3), "s": b, "x": -120, "y": y, "size": 108, "out": off}]
    lines += [{"t": ["p_seoul", 0.2], "s": "수도권·규제지역", "x": 190, "y": -20, "size": 66, "out": off}, {"t": ["p_seoul", 0.65], "s": "한도는 시가 기준", "x": 190, "y": 50, "size": 66, "out": off}]
    return memo(t, lines=lines + _rate(["p_40", -0.7]), arrow=[["p_molit", -200, -138, -226, -196, off]], **kw)


_BOXAT = [-522, 142, 540]


def memo_mean(t=0, **kw) -> dict:
    """e_mean(hold): '9억' 0.45초 앞에 40% 글을 지움 → '9억'에 노란 칸이 아래에서 9억만큼 자람 + '9억 넘게'·'팔 집이나 큰 현금' → '적을수록'에 칸이 작아지고 '첫 집 구하는 사람도'
    → '오를지'에 다 지움(식만 남고 카메라가 물러남) → '분에게는' 0.7초 앞부터 '내 집 사려는 사람이 / 들고 올 돈', 식의 '들고 올 돈'에 빨간 밑줄."""
    you = ["p_you", -0.55]
    lines = [_form(-9), *_rate(-9, ["p_nine", -0.45]),              # 예외 두 줄을 읽을 3초를 줌
             {"t": ["p_nine", 0.25], "s": f"{CASH}억 넘게", "x": 76, "y": 34, "size": 180, "mark": [[0, 2]], "out": ["p_less", -0.1]},
             {"t": ["p_nine", 0.95], "s": "팔 집이나 큰 현금", "x": 78, "y": 124, "size": 88, "out": ["p_less", 0.0]},
             {"t": ["p_less", 0.45], "s": "첫 집 구하는 사람도", "x": 78, "y": 136, "size": 88, "out": ["p_know", -0.05]},
             {"t": you, "s": "내 집 사려는 사람이", "x": -522, "y": -20, "size": 128}, {"t": _late(you, 0.75), "s": "들고 올 돈", "x": -522, "y": 112, "size": 156, "mark": [[0, 6]]}]
    return memo(t, lines=lines, box=[["p_nine", CASH, 1.0], ["p_less", 2.6, 1.1], [["p_know", -0.1], None]], boxAt=_BOXAT, bu=30, under=[[_late(you, 1.5), 300, -188, 240]], **kw)


def memo_ask(t=0, *, out=3.9, **kw) -> dict:
    """e_ask 첫머리(hold): 앞 글을 0.4초까지 지우고 가운데에 '내 동네 집값 - 대출 한도 = ?' 를 크게, out 초에 지움."""
    lines = [_form(-9, 0.02), {"t": -9, "s": "내 집 사려는 사람이", "x": -522, "y": -20, "size": 128, "out": 0.05}, {"t": -9, "s": "들고 올 돈", "x": -522, "y": 112, "size": 156, "mark": [[0, 6]], "out": 0.1},
             {"t": 0.42, "s": ASK, "x": -522, "y": -30, "size": 122, "dur": 0.9, **({"out": out} if out is not None else {})}]
    return memo(t, lines=lines, under=[[-9, 300, -188, 240, 0.05]], **kw)


# ---------------------------------------------------------------- 부엌
def kitchen(t=0, *, dark=None, **kw) -> dict:
    """사람 없는 밤 부엌 (화면 전체, x 960·y 440 고정): 매단 등·벽시계(초침 똑딱)·얇은 커튼·식어 가는 찻잔·창밖 = 밤 한강 진짜 사진(물결·불빛·강변길 차가 움직임), 아래 절반은 나무 식탁.
    창 유리 상자를 X.screen 으로 남김 → 다음 그림 trans='portal' 이면 창밖으로. c4_bill·e_gu 에 똑같이 한 번씩 부름(값을 바꾸지 말 것).
    dark=때 → 그때부터 1.2초에 걸쳐 창밖 도시 불빛만 한 단계 어두워짐 (c4_bill: kitchen(dark="p_dark")). dim=[[때, 진하기 0~1]…] 로 직접 적을 수도 있음."""
    if dark is not None:
        kw["dim"] = [[dark, 0.45]]
    return I("hp_kitchen", t, x=960, y=440, w=2040, h=1180, img="hp_cm_hangang_night", **{**N, **kw})
