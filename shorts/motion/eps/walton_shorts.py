"""경제 롱폼 4편 '월튼 가문'의 쇼츠 3편 (세로 1080×1920, 약 1분) — 2026-12-14.

대본 = scratchpad/walton/shorts_scripts.md (워크플로: 주제마다 초안 2개 → 심사 병합) 에 사실 감사 결과를 반영해 고친 판.
숫자 근거 = 롱폼 사실표 scratchpad/walton/research.md (F01·F04~F09·F11~F13·F20~F28b·F30·F50~F53) · 계산은 아래 _check() 에서 assert.
쇼츠 규칙(CLAUDE.md 5절): 0초 가장 센 숫자 · 3초 안 첫 훅 · 20초마다 훅 · 55~65초 · 끝 = 댓글 A/B(구독 요청 없음) · 이모지 없음.
화면 = 세로 패널 1080×960 좌표 (가운데 540, 480) · 위 제목 2줄 · 아래 큰 자막. 롱폼의 편 전용 조각(wt_*)·캐릭터·사진을 그대로 씀.
살아 있는 인물(구학서, 서울의 46살 주부)에게는 말·생각을 붙이지 않음 (주부의 말은 간접 화법).
"""
from __future__ import annotations

from ..paper import pbeat
from ._kit import I
from ._items import V
from ._wt_script import KRW, WMT
from .walton import IMAGES

N = {"in": "none"}
CEN = dict(x=540, y=960)                 # 세로 지폐 판: 패널 = 화면 전체 (제목 y 250~348, 자막 y 1500)
DY = 445                                  # 조각 좌표(패널 0~960)를 화면 가운데로 내림
FULL = dict(x=540, y=515, w=1160, h=2040)
GOLD, RED, INK, GREEN, CREAM = "#f2c14e", "#c8302a", "#2a211c", "#1f6a3a", "#f6ecd0"
VOICE = "tc_68257f68bc6e3c161ab5078d"                 # 필재 + 스마트 이모션 (고정 음성)


def _check() -> None:
    assert f"{round(513.4e9 * KRW / 1e12, -1):.0f}" == "680"                            # F01 × F40
    assert round(1327.7 * 1295.76 / 893.09) == 1926                                   # F21 · F40: 1998년 오른 비율을 지금 환율에
    assert 8250 - 8120 == 130                                                         # F27 · F28
    assert 1962 - 1950 == 12 and 1970 - 1953 == 17                                    # F08 · F09 · F11 · F12
    assert 2000 + 2000 + 5000 + 5000 == 14000                                         # F52
    sh = 100 * 2 ** 11 * 3
    assert sh == 614_400 and 1_000e8 <= sh * WMT * KRW < 1_050e8                     # F11 · F40 · F41
    assert 250_000 / 72_000 > 3                                                       # F04


_check()


def txt(t, s, x, y, size=56, color=INK, **kw):
    kw.setdefault("raw", True)
    return I("text", t, s=s, x=x, y=y, size=size, font="sans", color=color, enter=kw.pop("enter", "pop"), **kw)


def num(t, s, x, y, size=170, color=GOLD, **kw):
    kw.setdefault("raw", True)
    return I("text", t, s=s, x=x, y=y, size=size * 0.8, font="serif", color=color, enter=kw.pop("enter", "big"), **kw)


def tag(t, s, x, y, w=420, h=150, size=56, **kw):
    return I("mint_mtag", t, s=s, x=x, y=y, w=w, h=h, rot=kw.pop("rot", -0.05), size=size, enter=kw.pop("enter", "slap"), **kw)


def stamp(t, s, x, y, size=60, rot=-0.08, **kw):
    return I("mint_rstamp", t, s=s, x=x, y=y, size=size, rot=rot, enter=kw.pop("enter", "slam"), **kw)


def ch(who, x, y, s=0.5, t=0.1, **kw):
    return I("gr_char", t, who=who, x=x, y=y, s=s, **{**N, **kw})


def sign(t, x, y, s, to=None, flip=None, w=900, h=180, **kw):
    return I("wt_sign", t, x=x, y=y, s=s, **({"to": to} if to else {}), **({"flip": flip} if flip is not None else {}), w=w, h=h, **{**N, **kw})


def lease(t, x, y, w, lines, **kw):
    return I("wt_lease", t, x=x, y=y, w=w, lines=lines, **{**N, **kw})


def raw(img, **kw):
    kw.setdefault("zoom", [1.03, 1.12])
    return I("mint_raw", kw.pop("t", 0), img=img, vig=kw.pop("vig", 0.45), grainA=0.07, **{**FULL, **kw}, **N)


def B(cap, items, kind="kraft", era="45", cue=None, **kw):
    """한 비트: 바탕 + 조각 + 공기층 + 시대 색."""
    for it in items:
        if isinstance(it.get("y"), (int, float)):
            it["y"] += DY
    its = ([I("wt_bg", 0, kind=kind, **CEN, cover=1.85, z=-3, **N)] if kind else []) + items
    its.append(I("gr_air", 0, **CEN, kind="dust" if era != "now" else "data", n=50, beam=0.5 if era in ("45", "70") else 0, seed=len(cap) % 97, cover=2.1, z=5, depth=0.5, **N))
    its.append(I("wt_grade", 0, **CEN, era=era, cover=2.1, z=9, depth=0, **N))
    if kind in ("press", None):                                    # 어두운 바탕·사진: 제목(잉크 글씨) 자리에 종이 띠
        its.append(I("wt_band", 0, x=540, y=300, w=1200, h=230, z=10, depth=0, **N))
    vis = V(its, drift=kw.pop("drift", 0.05))
    if not any(it.get("type") in ("mint_raw", "gr_depth") for it in items):
        vis["sway"] = 0.7                                          # 손에 든 카메라 흔들림 (멈춤 막기)
    return (cap, vis, {**({"cue": cue} if cue else {}), **kw})


# ============================================================ 1. 쫓겨난 가게 (본편 1장)
def _evict():
    S = [
        B("680조 원.| 세계 1위 부자 가문,| 월마트 월튼가의 재산입니다.", [
            I("gr_depth", 0, img="wt_waltons_510_2020", layers=[{"band": [0.3, 0.7], "d": 0.45}, {"band": [0.62, 1.05], "d": 0.95}],
              cam=[[0, [0.0, 0.0, 1.1]], [5, [0.05, -0.04, 1.25]]], grade="brightness(0.45) saturate(0.6)", **FULL, **N),
            num(0, "680조 원", 540, 330, size=200),
            txt(0.3, "세계 부자 가문 1위 · 월튼", 540, 520, size=58, color=CREAM, box="rgba(10,8,6,0.75)"),
        ], kind=None, era="now", hook=True, mus="now"),
        B("창업자는 첫 가게를| 집주인 아들에게 뺏겼습니다.", [
            raw("wt_benfranklin_sign1980", zoom=[1.0, 1.08], grade="sepia(0.35) contrast(1.08)"),
            sign(0.2, 540, 620, "주인: 샘 월튼", to="주인: 집주인 아들", flip="g", w=760, h=130, bg="#f6ecd0", fg=INK, bg2="#2a211c", fg2="#f2c14e", font="sans"),
        ], kind=None, era="45", hook=True, cue={"g": "집주인"}, mus="lost"),
        B("임대 계약서에| 연장 조항이 없었습니다.", [
            lease(0, 540, 460, 960, [{"s": "LEASE — NEWPORT, ARK.", "t": 0.05}, {"s": "Rent: 5% of sales", "t": 0.1}, {"s": "( 갱신 조항 없음 )", "t": 0.15, "empty": True}],
                  size=62, circle="o"),
        ], era="45", hook=True, cue={"o": "없었습니다"}, sfx=[{"type": "m_stamp", "cue": "o", "gain": 0.5}], drift=0.08, mus="stop"),
        B("샘 월튼은 1945년 스물일곱 살에| 장인에게 돈을 빌려 잡화점을 샀습니다.", [
            raw("wt_pittsboro_store1939", zoom=[1.02, 1.12], grade="sepia(0.4) contrast(1.08)"),
            ch("sam", 300, 640, s=0.5, t=0.2, look=0.4, mood="happy", move=[[0.2, 0], [4, 200]]),
            stamp("a", "1945 · 27살", 700, 200, size=64),
            tag("k", "장인에게 빌린 돈", 720, 420, w=480, h=140, size=50, rot=0.05),
        ], kind=None, era="45", cue={"a": "스물일곱", "k": "장인에게"}, mus="store"),
        B("7만 2천 달러이던 매출이| 5년째엔 25만 달러,| 6개 주 가맹점 가운데 1등이 됐습니다.", [
            I("wt_register", 0, x=540, y=330, w=640, **{"from": 72000}, to=250000, go="u", dur=2.0, label="1년 매출", labelSize=52, **N),
            tag("x", "6개 주 가맹점 1등", 540, 760, w=600, h=150, size=56, rot=-0.03),
        ], era="45", hook=True, cue={"u": "매출이", "x": "6개"}, sfx=[{"type": "m_cash", "cue": "x", "gain": 0.6}]),
        B("1950년, 집주인은 연장을 거절했고| 그 자리는 집주인 아들의 가게가 됐습니다.", [
            I("mint_print", 0, img="wt_woolworth1941", x=540, y=300, w=760, h=520, rot=-0.03, border=14, bot=14, **N),
            ch("holmes", 820, 700, s=0.5, t=0.2, look=-0.4, arm=[["x", 99]]),
            ch("sam", 260, 700, s=0.48, t=0.2, look=0.4, mood="worry", hold="paper"),
            stamp("x", "연장 거절", 540, 470, size=72),
        ], era="45", cue={"x": "거절했고"}),
        B("집주인은 가게의 물건과 진열대를| 약 5만 달러에 사 갔습니다.", [
            I("wt_receipt", 0.2, x=330, y=470, w=360, items=[{"shop": "물건 · 진열대", "amt": "$50,000", "t": 0.3}], **N),
            ch("holmes", 800, 640, s=0.55, t=0.1, look=-0.4, hold="paper"),
            stamp("m", "약 5만 달러", 740, 170, size=62),
        ], era="45", cue={"m": "5만"}, sfx=[{"type": "m_cash", "cue": "m", "gain": 0.5}]),
        B("샘 월튼은 자서전에| 사업 인생 최악의 순간이었고| 속이 뒤집히는 것 같았다고 적었습니다.", [
            raw("wt_closed_register1937", zoom=[1.14, 1.0], grade="grayscale(1) contrast(1.1) brightness(0.85)"),
            txt("w", "사업 인생 최악의 순간", 540, 560, size=68, color=GOLD, box="rgba(10,8,6,0.8)"),
            txt(0.2, "샘 월튼 자서전", 540, 700, size=46, color=CREAM, box="rgba(10,8,6,0.7)"),
        ], kind=None, era="45", cue={"w": "사업"}),
        B("지금 한국 상가임대차보호법이면| 세입자가 요구할 때| 월세 석 달 치 연체 같은 사유가 없는 한| 처음 계약을 포함해 10년까지는| 집주인이 거절하지 못합니다.", [
            sign(0, 540, 160, "BEN FRANKLIN", to="2026 한국 상가", flip=0.3, w=800, h=170, bg="#c8302a", fg="#f6ecd0", bg2="#1f6a3a", fg2="#ffffff", font="sans"),
            I("gr_bars", 0.3, x=540, y=560, w=760, h=380, vmax=10.5, bars=[
                {"v": 5, "label": "샘 월튼 (1945~50)", "val": "5년", "c": RED, "t": 0.3}, {"v": 10, "label": "지금 한국이라면", "val": "10년", "c": GREEN, "t": "y"}], **N),
            txt("r", "(월세 3달 치 밀리면 예외)", 540, 880, size=44, color="#5a5a50"),
        ], kind="now", era="now", hook=True, cue={"y": "10년까지는", "r": "석"}, mus="now", drift=0.09),
        B("그는 벤턴빌로 옮겨| 미국에서 세 번째 셀프서비스 잡화점을 열었고,| 12년 뒤 첫 월마트를 엽니다.", [
            raw("wt_rogers1938", zoom=[1.04, 1.14], grade="sepia(0.35) contrast(1.1)"),
            sign("w", 540, 880, "WAL-MART  1962", w=820, h=170, bg="#1f4fb3", fg="#ffffff", font="sans"),
            tag("v", "1950 셀프서비스 3호", 540, 60, w=560, h=140, size=52),
            stamp("w", "12년 뒤", 830, 200, size=70),
        ], kind=None, era="70", hook=True, cue={"v": "세", "w": "12년"}, sfx=[{"type": "w_horn", "cue": "w", "gain": 0.3}], mus="road"),
        B("그 가게를 지켰다면| 월마트가 나왔을까요?| A, 그래도 나왔다.| B, 쫓겨나서 나왔다.| 댓글로 골라 주세요.", [
            tag("a", "A 그래도 나왔다", 330, 300, w=480, h=170, size=56, rot=-0.04),
            tag("b", "B 쫓겨나서 나왔다", 730, 480, w=470, h=160, size=50, rot=0.04),
            num(0.1, "680조 원", 540, 160, size=110),
            ch("sam", 260, 700, s=0.5, t=0.1, look=0.4, mood="worry"),
            ch("holmes", 860, 700, s=0.5, t=0.1, look=-0.4),
        ], era="now", kind="now", cue={"a": "A,", "b": "B,"}, mus="outro", drift=0.09),
    ]
    desc = "\n".join([
        "월마트를 만든 샘 월튼은 1945년 첫 가게를 6개 주 가맹점 가운데 매출 1등으로 키웠지만, 임대 계약서에 갱신 조항이 없어 1950년 집주인 아들에게 가게를 넘겨야 했습니다.",
        "지금 한국 상가건물 임대차보호법이라면 처음 계약을 포함해 10년까지 갱신을 요구할 수 있습니다(월세 3기 연체 등 예외).",
        "",
        "A 그래도 나왔다 vs B 쫓겨나서 나왔다 — 댓글로 골라 주세요. 전체 이야기는 본편 '월마트 창업자는 첫 가게를 집주인 아들에게 뺏겼다'에서.",
        "",
        "[숫자 기준] 월튼 가문 재산 5,134억 달러(블룸버그 2025 세계 부자 가문, 2025-12-09 기준) × 2026-12-11 원/달러 1,327.7원 = 약 680조 원 · 매출 7만 2천 → 25만 달러(샘 월튼 자서전·월마트 박물관) · 물건·진열대 약 5만 달러(샘 월튼 자서전·HBS Working Knowledge) · 1950년 벤턴빌 셀프서비스 잡화점(월마트 박물관) · 상가건물 임대차보호법 제10조",
        "[자료] 사진: 미 의회도서관(No known restrictions) · 목소리: Typecast AI · 음악: 코드로 작곡",
        "",
        "#shorts #월마트 #월튼가문",
    ])
    return S, desc, "월마트 창업자가 첫 가게를 뺏긴 이유, 계약서 한 줄", ["680조 가문의 시작은", "*뺏긴 가게*"]


# ============================================================ 2. 한국에서 진 8년 (본편 3장)
def _korea():
    S = [
        B("이마트가 월마트 한국 매장 16개를| 산 값, 8,250억 원.", [
            num(0, "8,250억 원", 540, 260, size=190),
            *[sign(0.2 + i * 0.04, 190 + (i % 4) * 233, 520 + (i // 4) * 100, "월마트", to="이마트", flip="e", w=200, h=84, bg="#1f4fb3", fg="#ffffff",
                   bg2="#f2c14e", fg2=INK, font="sans") for i in range(16)],
        ], kind="press", era="kr", hook=True, cue={"e": "산"}, sfx=[{"type": "m_stamp", "cue": "e", "gain": 0.6}], mus="seoul"),
        B("세계 1위 부자 가문 회사가| 한국에선 8년 만에 짐을 쌌습니다.", [
            stamp(0.1, "세계 부자 가문 1위", 540, 170, size=62),
            num("y", "8년", 540, 520, size=220, color=RED),
            txt("y", "1998 → 2006", 540, 720, size=60),
        ], kind="mart", era="kr", hook=True, cue={"y": "8년"}, drift=0.09),
        B("들어온 때는 1998년 외환위기.| 1년 전 893원이던 달러가| 1,295원이 된 해였습니다.", [
            I("wt_register", 0, x=540, y=330, w=620, **{"from": 893}, to=1295, go="u", dur=1.8, label="1달러 =", labelSize=52, unit="₩", **N),
            stamp(0.2, "1998 IMF", 540, 780, size=70),
        ], kind="mart", era="kr", hook=True, cue={"u": "달러가"}, sfx=[{"type": "m_cash", "cue": "u", "gain": 0.4}]),
        B("지금 1,327원인 환율이| 1,926원까지 오른 셈입니다.", [
            I("wt_register", 0, x=540, y=390, w=600, **{"from": 1327}, to=1926, go=0.1, dur=1.4, label="2026 환율로 치면", labelSize=48, unit="₩", **N),
            txt(0.2, "같은 비율로 오르면", 540, 840, size=56, color=GREEN),
        ], kind="now", era="now", cue={"u": "1,926원까지"}, mus="now", drift=0.09),
        B("월마트는 매장 4곳과 부지 6곳을 사서 들어왔는데| 미국 신문 보도로는| 선반이 높아 손님이 사다리를 써야 했습니다.", [
            I("wt_shelf", 0, x=540, y=420, w=1060, h=900, ladder=True, **N),
            ch("mom", 380, 640, s=0.46, t=0.2, look=0.3, arm=[["p", 99]], mood="worry"),
            tag("h", "선반이 더 높았다", 720, 200, w=500, h=150, size=52, rot=0.05),
        ], kind="mart", era="kr", hook=True, cue={"h": "선반이", "p": "사다리를"}, mus="tense"),
        B("같은 기사 속 서울의 46살 주부는| 샴푸를 왜 상자째 사느냐고 물었습니다.", [
            ch("mom", 540, 700, s=0.85, t=0, look=0.2, hold="bottle", mood="worry"),
            tag(0.2, "서울 · 46살 주부", 540, 160, w=480, h=140, size=52),
            tag("w", "샴푸 · 상자째 묶음", 540, 280, w=520, h=150, size=52, rot=0.04),
        ], kind="mart", era="kr", cue={"w": "샴푸를"}),
        B("한국 할인점은 신선식품을 앞세웠고| 월마트가 2년 동안 늘린 매장은 2개.", [
            sign(0.1, 540, 220, "채소 · 고기 · 생선", w=760, h=160, bg="#c8602a", fg="#ffffff", font="sans"),
            sign(0.2, 540, 420, "월마트: 공산품", w=640, h=140, bg="#1f4fb3", fg="#ffffff", font="sans"),
            stamp("n", "2년 동안 +2개", 540, 660, size=86),
        ], kind="mart", era="kr", cue={"n": "2년"}, drift=0.09),
        B("2006년 5월 서울 조선호텔,| 신세계 구학서 사장이| 인수 계약을 발표합니다.", [
            sign(0.1, 540, 220, "신세계 기자회견", w=820, h=160, bg="#1b2340", fg="#f3efe6", font="sans"),
            txt(0.3, "2006.5  서울 조선호텔", 540, 400, size=56, color=CREAM),
            sign(0.2, 540, 600, "", w=300, h=140, bg="#3b2a1a", fg="#ffffff", font="sans"),
            I("gr_people", 0, x=540, y=780, n=5, gap=190, s=0.75, go=0, **N),
        ], kind="press", era="kr", hook=True, mus="stop", cam=[[0, 540, 960, 1.0], [6, 540, 1000, 1.07]]),
        B("월마트 쪽이 밝힌 넣은 돈은 8,120억 원.| 받은 돈과 차이는 130억 원이었습니다.", [
            txt(0.1, "받은 돈", 300, 200, size=50, color=CREAM), num(0.1, "8,250억", 300, 320, size=110),
            txt("i", "넣은 돈", 780, 200, size=50, color=CREAM), num("i", "8,120억", 760, 320, size=110, color="#e8e1d0"),
            num("z", f"차이 {8250 - 8120}억", 540, 620, size=130),
        ], kind="press", era="kr", hook=True, cue={"i": "넣은", "z": "차이는"}, mus="tense"),
        B("월마트가 밝힌 이유는| 5년 안에 한국에서 2~3위에 오르기 어렵다는 판단이었습니다.| 한 달 전엔 까르푸도 한국을 떠났습니다.", [
            sign(0.1, 540, 150, "WAL-MART KOREA", to="매장 16개 매각", flip="r", w=760, h=170, bg="#1f4fb3", fg="#ffffff", font="sans"),
            tag("r", "5년 안 2~3위 어려움", 540, 480, w=680, h=170, size=56, rot=-0.03),
            tag(0.3, "2006.4 까르푸 철수", 540, 780, w=560, h=140, size=50, rot=0.03),
        ], kind="mart", era="kr", hook=True, cue={"r": "5년"}, drift=0.09),
        B("장 볼 때 여러분은 어느 쪽인가요?| A 상자째 한 번에,| B 조금씩 자주.| 댓글로 알려 주세요.", [
            tag("a", "A 상자째 한 번에", 340, 300, w=440, h=160, size=50, rot=-0.04),
            tag("b", "B 조금씩 자주", 720, 480, w=440, h=160, size=50, rot=0.04),
            ch("mom", 540, 800, s=0.55, t=0.1, look=0.0, hold="bottle"),
        ], kind="now", era="now", cue={"a": "A", "b": "B"}, mus="outro", drift=0.09),
    ]
    desc = "\n".join([
        "1998년 외환위기 때 한국에 들어온 월마트는 8년 만인 2006년, 매장 16개를 신세계(이마트)에 8,250억 원에 넘기고 떠났습니다.",
        "보도에 따르면 선반이 높아 손님이 사다리를 써야 했고, 한국 할인점은 신선식품을 앞세웠습니다.",
        "",
        "A 상자째 한 번에 vs B 조금씩 자주 — 댓글로 알려 주세요. 전체 이야기는 본편 '월마트 창업자는 첫 가게를 집주인 아들에게 뺏겼다'에서.",
        "",
        "[숫자 기준] 환율 893원 → 1,295원: 미 연준 G.5 (1997·1998년 7월 월평균) · 1,926원 = 2026-12-11 환율 1,327.7원 × 1,295.76 / 893.09 · 매장 4곳 지분 과반 + 미개발 부지 6곳 약 1억 7,900만 달러(월마트 10-Q 1998) · 매각 8,250억 원·투자금 8,120억 원(2006년 보도) · 2년 동안 매장 +2개(경향신문 2000) · 철수 이유 '5년 안 2~3위 어려움'(월마트 발표, 국내 할인점 연구 논문 인용) · 까르푸 철수 2006년 4월(경향신문)",
        "[자료] 목소리: Typecast AI · 음악: 코드로 작곡 · 그림 장면은 기록을 바탕으로 다시 그린 것",
        "",
        "#shorts #월마트 #이마트",
    ])
    return S, desc, "월마트가 한국에서 8년 만에 짐 싼 이유, 이마트가 산 값 8,250억 원", ["월마트가 한국에서", "*8,250억*에 떠난 이유"]


# ============================================================ 3. 미리 물려주기 (본편 4장·끝)
def _gift():
    SH = 100 * 2 ** 11 * 3
    S = [
        B("1970년에 산 월마트 주식 100주가| 지금 약 1,000억 원입니다.", [
            num(0, f"약 {round(SH * WMT * KRW / 1e11)},000억 원", 540, 220, size=170),
            I("wt_cert", 0.2, x=540, y=560, w=860, **{"from": 100}, to=SH, go="n", head="WAL-MART STORES, INC.", sub="1970년 100주 → 주식 분할 뒤", **N),
        ], kind="press", era="now", hook=True, cue={"n": "지금"}, mus="now"),
        B("1970년 상장 때 값은| 1,650달러였습니다.", [
            I("wt_cert", 0, x=540, y=330, w=820, **{"from": 100}, head="WAL-MART STORES, INC.", sub="1970 상장", **N),
            num("p", "$1,650", 540, 820, size=150, color=GREEN),
        ], kind="kraft", era="70", hook=True, cue={"p": "1,650달러였습니다"}, sfx=[{"type": "m_stamp", "cue": "p", "gain": 0.5}]),
        B("샘 월튼은 그보다 17년 앞서| 가족 회사를 아이 넷에게 나눴습니다.", [
            num(0.1, "17년 앞서", 540, 200, size=150, color=RED),
            ch("sam53", 540, 640, s=0.6, t=0.2, look=0.0, hold="pencil"),
        ], kind="kitchen", era="45", hook=True, mus="kitchen"),
        B("1953년, 아이 넷에게 지분을 20%씩,| 부부 몫은 합쳐서 20%.| 맏아들은 여덟아홉 살이었습니다.", [
            *[ch("mom" if i == 3 else "kid", 210 + i * 220, 660, s=(0.3 if i == 3 else 0.32 + i * 0.03), t=0.2 + i * 0.12, look=-0.1, mood="happy") for i in range(4)],
            *[tag(0.3, "20%", 210 + i * 220, 380, w=190, h=110, size=46, rot=(-0.06 if i % 2 else 0.06)) for i in range(4)],
            tag("p", "부부 합쳐 20%", 540, 160, w=460, h=140, size=52),
        ], kind="kitchen", era="45", hook=True, cue={"p": "부부"}, sfx=[{"type": "m_rip", "cue": "p", "gain": 0.3}]),
        B("그는 자서전에, 워낙 오래전에 넘겨서| 큰 증여세나 상속세를 낼 필요가 없었다고 썼습니다.", [
            I("gr_dual", 0.2, x=540, y=380, w=800, lines=[{"en": "so long ago that we didn't have to pay", "ko": "워낙 오래전이라 낼 필요가 없었다", "t": 0.3,
                                                          "hl": [0, 12]}], head="SAM WALTON · MADE IN AMERICA", size=50, headSize=40, **N),
            ch("sam53", 540, 760, s=0.5, t=0.2, look=0.0, hold="paper"),
        ], kind="kraft", era="45"),
        B("자서전에는 재산을 물려줄 때 세금을 줄이는 가장 좋은 방법이| 값이 오르기 전에 넘기는 것이라고도 적었습니다.", [
            I("gr_dual", 0.2, x=540, y=300, w=800, lines=[{"en": "give your assets away before they appreciate", "ko": "값이 오르기 전에 넘겨라", "t": "g",
                                                          "hl": [22, 44]}], head="SAM WALTON · MADE IN AMERICA", size=50, headSize=40, **N),
            ch("sam53", 540, 760, s=0.55, t=0.1, look=0.0, hold="pencil"),
        ], kind="kitchen", era="45", cue={"g": "값이"}),
        B("한국은 30억 원을 넘는 상속 재산에| 최고 50% 세율이 붙습니다.", [
            num("f", "50%", 540, 330, size=230, color=RED),
            txt(0.1, "상속세 최고세율 (30억 원 넘는 부분)", 540, 560, size=50),
            ch("sam53", 540, 840, s=0.5, t=0.1, look=0.0, hold="paper"),
        ], kind="now", era="now", hook=True, cue={"f": "50%"}, mus="now", drift=0.09),
        B("한국은 부모에게 받는 돈이 10년에 5,000만 원까지,| 미성년자는 2,000만 원까지 세금이 없습니다.", [
            tag(0.2, "성인 10년 5,000만 원", 540, 260, w=760, h=170, size=58, rot=-0.03),
            tag("m", "미성년 10년 2,000만 원", 540, 520, w=760, h=170, size=58, rot=0.03),
            txt(0.1, "증여세 없이 받는 한도", 540, 90, size=52),
            ch("kid", 540, 800, s=0.5, t=0.2, look=0.0, mood="happy"),
        ], kind="now", era="now", cue={"m": "미성년자는"}, drift=0.09),
        B("태어나서, 10살에 2,000만 원씩.| 20살, 30살에 5,000만 원씩.| 30살까지 1억 4,000만 원입니다.", [
            I("gr_bars", 0.1, x=540, y=560, w=820, h=420, vmax=5500, bars=[
                {"v": 2000, "label": "0살", "val": "2천만", "c": RED, "t": 0.1}, {"v": 2000, "label": "10살", "val": "2천만", "c": RED, "t": 0.3},
                {"v": 5000, "label": "20살", "val": "5천만", "c": GREEN, "t": "c"}, {"v": 5000, "label": "30살", "val": "5천만", "c": GREEN, "t": "c"}], **N),
            num("s", "1억 4,000만 원", 540, 140, size=95, color=GREEN),
        ], kind="now", era="now", hook=True, cue={"c": "20살", "s": "1억"}, drift=0.09),
        B("증여세는 받은 날의 값으로 매깁니다.| 일찍 주식으로 넣어 두면| 그 뒤에 오른 만큼은 아이 재산입니다.", [
            lease(0.1, 540, 250, 860, [{"s": "주식 계좌 · 우리 아이", "t": 0.1}, {"s": "넣은 날: 0살", "t": 0.2}, {"s": "증여일 값으로 세금", "t": 0.3, "hl": "d"}], size=58),
            ch("kid", 300, 760, s=0.5, t=0.2, look=0.4, hold="coin", mood="happy"),
            tag("o", "오른 만큼 = 아이 것", 700, 680, w=440, h=150, size=46, rot=-0.04),
        ], kind="now", era="now", cue={"d": "받은", "o": "그"}, drift=0.09),
        B("A, 어릴 때 주식으로 넘긴다.| B, 다 큰 뒤에 한꺼번에 준다.| 댓글로 골라 주세요.", [
            tag("a", "A 어릴 때 주식으로", 360, 300, w=420, h=170, size=46, rot=-0.04),
            tag("b", "B 다 큰 뒤 한꺼번에", 720, 500, w=470, h=160, size=48, rot=0.04),
            ch("sam53", 330, 760, s=0.5, t=0.1, look=0.3),
            ch("kid", 760, 760, s=0.5, t=0.1, look=-0.3, mood="happy"),
            txt(0.1, f"약 {round(SH * WMT * KRW / 1e11)},000억 원", 540, 120, size=56, color=GREEN),
        ], kind="now", era="now", cue={"a": "A,", "b": "B,"}, mus="outro", drift=0.09),
    ]
    desc = "\n".join([
        "1970년 공모 때 월마트 주식 100주(1,650달러)는 주식 분할을 거쳐 지금 61만 4,400주, 약 1,000억 원어치입니다(배당 제외).",
        "샘 월튼은 그보다 17년 앞선 1953년, 가족 회사 지분 80%를 아이 넷에게 20%씩 미리 넘겼습니다.",
        "한국은 증여재산공제로 10년마다 성인 5,000만 원·미성년 2,000만 원까지 증여세가 없습니다.",
        "",
        "A 어릴 때 주식으로 vs B 다 큰 뒤 한꺼번에 — 댓글로 골라 주세요. 전체 이야기는 본편 '월마트 창업자는 첫 가게를 집주인 아들에게 뺏겼다'에서.",
        "",
        "[숫자 기준] 주식 분할 기록(stock.walmart.com: 2대1 11번·3대1 1번) · 2026-12-11 종가 124.17달러 × 원/달러 1,327.7원 · 1953 Walton Enterprises 지분(샘 월튼 자서전, Dallas News 인용) · 상속세 최고세율 50%(30억 원 초과, 2026-12 기준) · 상속세 및 증여세법 제53조(증여재산공제)·제60조(증여일 시가)",
        "[자료] 목소리: Typecast AI · 음악: 코드로 작곡 · 세금 판단은 세무 전문가와 상의하세요 · 투자 권유 아님",
        "",
        "#shorts #증여세 #월마트",
    ])
    return S, desc, "월마트 주식 100주가 1,000억 원, 월튼이 1953년에 미리 한 일", ["100주가 *1,000억*", "월튼이 미리 한 일"]


def _make(key, fn):
    def ep() -> dict:
        S, desc, yt, title = fn()
        beats = [pbeat(5, cap, vis, **kw) for cap, vis, kw in S]
        from ._mint_back import strip_src
        strip_src(beats)
        return {"key": key, "look": "mint", "file": f"ECON_04s_{key}", "yt_title": yt, "desc": desc, "title": title, "beats": beats,
                "images": IMAGES,
                "size": [1080, 1920], "style": "collage", "mood": "walton", "music_vary": True, "voice": VOICE, "tts_legacy": False, "tempo": 1.15, "breathe": (0.4, 0.6, 0.0),
                "mascot": False, "still": True, "hook_gap": 21, "outro": 1.2, "crf": 20, "tc_silence": 140, "jcut": 0.15,
                "mix": {"phone_db": 14.0, "min_lu": 13.0, "fx_lu": 10.0}, "nine": False, "qa": True, "r85": False, "workers": 2}
    return ep


EPISODE = {"walton_s1": _make("walton_s1", _evict), "walton_s2": _make("walton_s2", _korea), "walton_s3": _make("walton_s3", _gift)}
