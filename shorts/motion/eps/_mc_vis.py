"""시가총액 1위 편 화면 (비트 이름 = _mc_script.S 의 k). 좌표 = 패널(가운데 960, 440 · 1920×880, 아래 자막 띠). 1판 2026-12-16.

이 편의 판 (web/scenes/paper_mc.js): 장마다 장소 하나 — 오픈·끝 옛 증서 책상 / 1600년대 암스테르담 항구 / 1900 제철소 / 1950년대 공장 /
1987 도쿄 객장(밤 네온) / 2000 객장(초록 시세 화면) / 2026 보랏빛 남색(과거와 다른 색). 꿰는 소품 = 왕관(1위가 바뀔 때마다 새 이름표로 날아가 앉음)과 순위판.
진짜 자료 = 옛 영상 15구간(제철·유전·전화 교환원·GM 공장·IBM·1921 월가) + Puck 판화 2장 + 1922 거래소 사진 (_mc_assets).
정점 = 2000년 시스코 1위 → 거품 (n_cisco → n_bubble: 음악 정적 'stop' → 주가 선이 꺾이며 쾅 → 왕관 떨어짐).
숨 쉬는 곳 = a_apple 앞 6초: 1921 월가 영상 + 거리 소리 (루스벨트 1912 녹음은 archive.org 파일 서버가 막혀 못 받음).
살아 있는 인물(젠슨 황 등)은 캐릭터·말풍선 없음. 실제 한 말 말풍선 = 찰리 윌슨 1953 청문회 발언 하나.
"""
from __future__ import annotations

import math

from ._kit import I
from ._items import V
from ._mc_script import S
from ._mc_assets import HAVE

VIS: dict = {}
SHOT: dict = {}
N = {"in": "none"}
CEN = dict(x=960, y=440)
FULL = dict(x=960, y=440, w=2040, h=1180)
GOLD, RED, LIGHT, INK, CREAM, VIOLET, GREEN, AMBER, PINK = "#f2c14e", "#d8383a", "#f3efe6", "#2a211c", "#f6ecd0", "#d8ccff", "#5cff9c", "#ffb03a", "#ff6fae"
CAP = {kw["k"]: cap for cap, _, kw in S}
ERA: dict = {}
BOX = "rgba(10,8,6,0.74)"
PLACE = {"cert": "cert", "1600": "harbor", "1900": "mill", "1950": "plant", "1987": "tokyo", "2000": "floor", "now": "now"}
AIR = {"cert": ("gold", 0.0), "1600": ("dust", 0.6), "1900": ("dust", 0.0), "1950": ("dust", 0.7), "1987": ("data", 0.0), "2000": ("data", 0.0), "now": ("data", 0.5)}


def put(k: str, shot: str, era: str, items: list, kw: dict | None = None, bg: str | None = "auto", dim: float = 0.0, **vk) -> None:
    assert k in CAP, k
    kind = PLACE[era] if bg == "auto" else bg
    its = ([I("mc_bg", 0, kind=kind, dim=dim, **CEN, z=-3, **N)] if kind else []) + items
    vk.setdefault("dark", True)
    vk.setdefault("drift", 0.05)
    VIS[k] = {"vis": V(its, **vk), "kw": kw or {}}
    SHOT[k] = shot
    ERA[k] = era


def txt(t, s, x, y, size=52, **kw):
    kw.setdefault("raw", True)
    return I("text", t, s=s, x=x, y=y, size=size, font=kw.pop("font", "sans"), color=kw.pop("color", LIGHT), **kw)


def num(t, s, x, y, size=170, **kw):
    kw.setdefault("raw", True)
    return I("text", t, s=s, x=x, y=y, size=size, font="serif", color=kw.pop("color", GOLD), enter=kw.pop("enter", "pop"), **kw)


def film(clip, **kw):
    kw.setdefault("zoom", [1.02, 1.1])
    kw.setdefault("vig", 0.45)
    kw.setdefault("grainA", 0.08)
    kw.setdefault("grade", "grayscale(1) contrast(1.08) brightness(0.95)")
    return I("mint_raw", kw.pop("t", 0), clip=clip, **{**FULL, **kw}, **{"in": kw.pop("enter", "none")})


def photo(name, **kw):
    kw.setdefault("zoom", [1.04, 1.14])
    kw.setdefault("vig", 0.45)
    kw.setdefault("grainA", 0.07)
    kw.setdefault("grade", "contrast(1.05) saturate(0.9)")
    return I("mint_raw", kw.pop("t", 0), img=name, **{**FULL, **kw}, **N)


COLOR = "contrast(1.06) saturate(0.92)"


def plate(t, s, x, y, era, w=620, h=170, **kw):
    return I("mc_plate", t, s=s, x=x, y=y, era=era, w=w, h=h, enter=kw.pop("enter", "pop"), **kw)


def crown(t, hop, size=0.62, **kw):
    """hop = [[t, x, y(, 늦춤초)]…] 패널 좌표. 첫 점에서 출발해 다음 점으로 포물선."""
    on = [h for h in hop if 0 <= h[1] <= 1920 and -60 <= h[2] <= 940]   # 화면 밖 점에 두면 그리기에서 빠짐 → 화면 안 점에 둠
    x, y = (on or hop)[-1][1], (on or hop)[-1][2]
    return I("mc_crown", t, x=x, y=y, hop=hop, size=size, **{**N, **kw})


def fly_in(cue, x, y, size=0.62, frm=(-260, 140), dt=0.75, **kw):
    """왕관이 왼쪽(앞 1위 쪽)에서 날아와 (x, y) 에 앉음."""
    return crown(0, [[cue, frm[0], frm[1]], [cue, x, y, dt]], size, **kw)


def led(t, steps, x, y, h=140, **kw):
    return I("mc_led", t, x=x, y=y, steps=steps, h=h, **{**N, **kw})


def relay(t, names, steps, x, y, era, w=1600, **kw):
    return I("mc_relay", t, x=x, y=y, names=names, steps=steps, era=era, w=w, **{**N, **kw})


def stamp(t, s, x, y, size=70, rot=-0.08, **kw):
    return I("mint_rstamp", t, s=s, x=x, y=y, size=size, rot=rot, enter=kw.pop("enter", "slam"), **kw)


def ch(who, x, y=600, s=0.56, t=0.15, **kw):
    s, y = round(s * 0.8, 3), y - 140
    kw.setdefault("legs", 1)
    return I("gr_char", t, who=who, x=x, y=y, s=s, **{**N, **kw})


def ding(c, gain=0.32, t=None):
    return {"type": "v_ding", "cue": c, "gain": gain} if t is None else {"type": "v_ding", "t": t, "gain": gain}


# ================================================================ 오픈 (0:00~0:30) — 옛 증서 책상
put("o_billion", "실사(강판)", "1900", [
    film("mc_steel_slab", grade="grayscale(1) sepia(0.35) contrast(1.12) brightness(0.92)"),
    txt(0.2, "1901 · 처음으로 10억 달러를 넘은 회사", 960, 200, size=54, color=CREAM, plate=BOX, out="b"),
    num(0.5, "10억 달러", 960, 640, out="b"),
    txt("b", "2025년 10월 · 엔비디아", 960, 200, size=54, color=CREAM, plate=BOX, out="x"),
    num("b", "5조 달러", 960, 640, out="x"),
    num("x", "3,500배", 960, 470, size=230, color=GOLD, plate=BOX),
], {"cue": {"b": "5조", "x": "3,500배입니다."}, "sfx": [{"type": "m_sub", "cue": "x", "gain": 0.6}], "amb": ("foundry", 0.12)}, bg=None)

put("o_mcap", "중간(이어달리기)", "cert", [
    relay(0, [{"s": "동인도회사"}, {"s": "스탠더드오일"}, {"s": "AT&T"}, {"s": "IBM"}, {"s": "시스코"}, {"s": "엔비디아"}],
          [[0.6, 0], [1.4, 1], [2.2, 2], [3.0, 3], [3.8, 4], [4.6, 5]], 960, 520, "cert", w=1760, pw=270, ph=120, size=44, out="m", outIn="fade"),
    txt(0.2, "세계에서 가장 비싼 회사", 960, 210, size=60, color=GOLD, out="m"),
    film("mc_nyse_toon", t="m", grade=COLOR, enter="fade"),
    txt("m", "주식 수 × 주가 = 시가총액", 960, 700, size=72, color=CREAM, plate=BOX),
], {"cue": {"m": "주식"}, "sfx": [ding(None, 0.2, 0.9), ding(None, 0.2, 2.5), ding(None, 0.2, 4.1)]})

twelve = CAP["o_twelve"]
assert "12개" in twelve
put("o_twelve", "데이터(왕관 12)", "cert", [
    txt(0.1, "지난 100년 · 미국 주식시장 1위", 960, 210, size=56, color=LIGHT),
    I("mc_crowns", 0, x=960, y=420, n=12, gap=140, cs=0.42, go=0.2, dur=2.6, **N),
    num(1.4, "12개", 960, 690, size=150),
], {"sfx": [{"type": "m_coins", "t": 0.4, "gain": 0.3}]})

put("o_q", "초근접(왕관)", "cert", [
    crown(0, [[0, 960, 640], [0, 960, 430, 1.2]], size=1.25),
    txt(0.2, "1위 자리는 누구에게서 누구에게로?", 960, 190, size=62, color=CREAM),
    txt("w", "지금 1위는 왜 그 자리에?", 960, 760, size=66, color=GOLD),
], {"cue": {"w": "지금"}})

# ================================================================ 1장 동인도회사 (0:30~1:07) — 1600년대 암스테르담 항구
put("v_ship", "전경(항구)", "1600", [
    I("mc_ship", 0, x=-300, y=640, ps=1.05, speed=95, **N),
    plate("y", "동인도회사", 1380, 330, "1600", w=640, h=180, sub="1602 · 네덜란드"),
    fly_in("v", 1380, 170),
], {"cue": {"y": "1602년", "v": "동인도회사가"}, "sfx": [ding("v")], "amb": ("dock", 0.16)})

share_items = ([photo("mc_voc1606", x=620, w=1060, h=1180, zoom=[1.08, 1.2], fx=0.5, fy=0.35, grade="sepia(0.2) contrast(1.05)")] if "mc_voc1606" in HAVE
               else [I("mc_cert", 0.1, x=520, y=440, w=760, h=540, head="AANDEEL", year="1606", rot=-0.03, enter="drop")])
put("v_share", "삽입(첫 주식)", "1600", share_items + [
    txt(0.4, "보통 사람에게 판 첫 주식", 1400, 260, size=54, color=CREAM, plate=BOX),
    num("n", "약 640만 길더", 1400, 560, size=120, plate=BOX),
], {"cue": {"n": "640만"}, "sfx": [{"type": "m_flip", "t": 0.3, "gain": 0.4}], "amb": ("dock", 0.12)}, dim=0.35)

myth = CAP["v_myth"]
assert "7조 9천억" in myth
put("v_myth", "근접(소문)", "1600", [
    txt(0.2, "인터넷에 도는 숫자", 960, 210, size=56, color=CREAM),
    num(0.5, "7조 9천억 달러?", 960, 440, size=170, color="#e8e2d6"),
    stamp("c", "계산 실수라는 반박", 960, 700, size=72, rot=-0.05),
], {"cue": {"c": "계산"}, "sfx": [{"type": "m_stamp", "cue": "c", "gain": 0.55}], "amb": ("dock", 0.08)}, dim=0.6)

put("v_peak", "전경(침몰)", "1600", [
    I("mc_ship", 0, x=560, y=650, ps=1.2, speed=6, sink="d", **N),
    crown(0, [[0, 560, 160]], size=0.5, fall="d"),
    num("p", "약 7,800만 길더", 1380, 380, size=120, out="d"),
    txt("p", "1720 · 가장 비쌌던 때", 1380, 560, size=52, color=CREAM, out="d"),
    stamp("d", "1799 해산", 1380, 460, size=96),
], {"cue": {"p": "7,800만", "d": "1799년"}, "sfx": [{"type": "m_stamp", "cue": "d", "gain": 0.5}], "amb": ("dock", 0.14)})

# ================================================================ 2장 기름과 철 (1:07~2:11) — 1900 제철소
put("s_oil", "실사(유전)", "1900", [
    film("mc_oil_derrick", rate=0.7, grade="grayscale(1) sepia(0.3) contrast(1.1)"),
    plate("s", "스탠더드오일", 1360, 640, "1900", w=660, h=180, sub="록펠러"),
    fly_in("s", 1360, 480, frm=(-260, 300)),
], {"cue": {"s": "스탠더드오일입니다."}, "sfx": [ding("s")], "amb": ("machine", 0.1)}, bg=None)

put("s_top", "판화(문어)", "1900", [
    photo("mc_octopus1904", zoom=[1.04, 1.16], fx=0.3, fy=0.35, grade="contrast(1.05) saturate(0.95)"),
    crown(0.4, [[0, 420, -100], [0, 420, 150, 0.9]], size=0.6),
    txt(0.6, "1900 · 세계에서 가장 큰 회사", 1300, 780, size=56, color=CREAM, plate=BOX),
], {"sfx": [ding(None, 0.3, 1.3)], "amb": ("foundry", 0.08)}, bg=None)

put("s_steel", "실사(제철소)", "1900", [
    film("mc_steel_town", grade="grayscale(1) sepia(0.3) contrast(1.1)"),
    txt("m", "은행가 J.P. 모건 → 카네기의 제철회사", 960, 200, size=54, color=CREAM, plate=BOX),
    num("f", "약 5억 달러", 960, 620, size=150, plate=BOX),
], {"cue": {"m": "모건은", "f": "5억"}, "sfx": [{"type": "m_cash", "cue": "f", "gain": 0.35}], "amb": ("foundry", 0.12)}, bg=None)

_note_l = ([photo("mc_carnegie1913", x=500, w=1000, h=1180, zoom=[1.1, 1.22], fx=0.5, fy=0.3, grade="grayscale(1) sepia(0.2) contrast(1.05)")] if "mc_carnegie1913" in HAVE
           else [ch("mc_carnegie", 420, 640, s=0.5, t=0.1, look=0.5, arm=[[0.2, 1.4]], hold="paper")])
put("s_note", "근접(쪽지)", "1900", _note_l + [
    txt(0.2, "앤드루 카네기 · 쪽지에 적은 값", 1440, 210, size=48, color=CREAM, plate=BOX),
    I("mc_note", 0.3, x=1440, y=500, w=600, h=280, go=0.5, lines=[{"s": "$480,000,000", "size": 92, "t": 0.9, "dy": 80}], **N),
    txt("a", "모건은 그대로 받아들였다고 전해짐", 1440, 770, size=46, color=GOLD, plate=BOX),
], {"cue": {"a": "받아들였다고"}, "sfx": [{"type": "m_slide", "t": 0.5, "gain": 0.4}, {"type": "m_pen", "t": 0.9, "gain": 0.35}], "amb": ("foundry", 0.08)}, dim=0.3)

put("s_ussteel", "실사(쇳물)", "1900", [
    film("mc_steel_furnace", grade="grayscale(1) sepia(0.4) contrast(1.1)"),
    plate("u", "US스틸", 1380, 330, "1900", w=560, h=170, sub="1901"),
    fly_in("u", 1380, 175),
    num("c", "자본금 14억 달러", 1260, 650, size=120, plate=BOX),
], {"cue": {"u": "US스틸이", "c": "14억"}, "sfx": [ding("u")], "amb": ("foundry", 0.14)}, bg=None)

put("s_water", "판화(거품)", "1900", [
    photo("mc_bubble1901", x=560, w=1120, zoom=[1.25, 1.35], fx=0.35, fy=0.45),
    I("gr_bars", 0.3, x=1450, y=560, w=620, h=420, light=True, vmax=15,
      bars=[{"v": 14, "label": "적어 둔 값", "val": "", "c": "#b8924a", "t": 0.3}, {"v": 7, "label": "공장·땅", "val": "7억 달러 남짓", "c": GOLD, "t": "g"}], **N),
    txt("e", "나머지 절반 = 앞으로 벌 거라는 기대", 1450, 220, size=46, color=CREAM, plate=BOX),
], {"cue": {"g": "7억", "e": "기대였습니다."}, "amb": ("foundry", 0.08)})

court = CAP["s_court"]
assert "34개로" in court
put("s_court", "삽입(쪼개짐)", "1900", [
    txt(0.2, "1911.5.15 · 미국 대법원", 960, 190, size=56, color=CREAM),
    I("mc_shatter", 0.1, x=960, y=470, s="스탠더드오일", n=34, go="c", w=760, h=260, sw=1500, sh=380, size=84, **N),
    crown(0.1, [[0, 960, 280]], size=0.6, fall="c"),
    num("c", "34개", 960, 780, size=120, color=GOLD),
], {"cue": {"c": "34개로"}, "sfx": [{"type": "v_gavel", "cue": "c", "gain": 0.6}, {"type": "m_sub", "cue": "c", "gain": 0.45}], "amb": ("foundry", 0.1)})

if "mc_rockefeller" in HAVE:
    put("s_triple", "초상(록펠러)", "1900", [
        photo("mc_rockefeller", x=600, w=1200, h=1180, zoom=[1.08, 1.2], fx=0.5, fy=0.28, grade="grayscale(1) sepia(0.25) contrast(1.06)"),
        txt(0.2, "존 D. 록펠러", 1450, 220, size=54, color=CREAM, plate=BOX),
        num("t", "재산 × 3", 1450, 470, size=150, color=GOLD, plate=BOX),
        txt("x", "34개 가운데 가장 큰 조각 = 엑슨", 1450, 720, size=48, color=CREAM, plate=BOX),
    ], {"cue": {"t": "세", "x": "엑슨입니다."}, "sfx": [{"type": "m_coins", "cue": "t", "gain": 0.35}], "amb": ("foundry", 0.08)}, dim=0.45)
else:
    put("s_triple", "분할(조각)", "1900", [
        I("mc_shatter", 0, x=960, y=440, n=34, go=-3, rise=0.2, hi=20, hiLabel="엑슨", hiT="x", w=760, h=260, sw=1500, sh=460, **N),
        num("t", "록펠러 재산 × 3", 960, 190, size=120, color=GOLD),
    ], {"cue": {"t": "세", "x": "엑슨입니다."}, "sfx": [{"type": "m_coins", "cue": "t", "gain": 0.35}], "amb": ("foundry", 0.08)}, drift=0.08)

# ================================================================ 3장 전화·자동차·컴퓨터 (2:11~3:25) — 1950년대 공장
att = CAP["t_att"]
assert "40억 4,724만" in att
put("t_att", "실사(교환원)", "1950", [
    film("mc_phone_ops", grade="grayscale(1) brightness(0.9) contrast(1.1)"),
    plate("a", "AT&T", 1400, 320, "1950", w=520, h=170, sub="전화 회사"),
    fly_in("a", 1400, 165),
    num("n", "40억 4,724만 달러", 960, 680, size=120, plate=BOX),
], {"cue": {"a": "AT&T의", "n": "40억"}, "sfx": [{"type": "v_phone", "t": 0.2, "gain": 0.3}, ding("a")], "amb": ("switchboard", 0.14)}, bg=None)

put("t_crash", "사진(시세실)", "1950", [
    photo("mc_ticker1922", zoom=[1.06, 1.2], fx=0.3, fy=0.55, grade="grayscale(1) sepia(0.25) contrast(1.08)"),
    stamp("c", "1929 대폭락", 560, 250, size=80),
    plate("w", "AT&T", 1400, 640, "1950", w=520, h=170, sub="1950년 무렵까지 1위"),
    crown("w", [[0, 1400, 480]], size=0.55),
], {"cue": {"c": "대폭락이", "w": "1950년"}, "sfx": [{"type": "m_stamp", "cue": "c", "gain": 0.5}], "amb": ("exchange", 0.12)}, bg=None)

put("t_gm", "실사(공장 바퀴)", "1950", [
    film("mc_gm_wheel"),
    plate("g", "GM", 1420, 330, "1950", w=520, h=170, sub="제너럴모터스"),
    fly_in("g", 1420, 175),
    num("p", "한 해 이익 10억 달러", 960, 690, size=120, plate=BOX),
], {"cue": {"g": "제너럴모터스,", "p": "10억"}, "sfx": [ding("g")], "amb": ("machine", 0.14)}, bg=None)

put("t_wilson", "근접(청문회)", "1950", [
    ch("mc_wilson", 420, 660, s=0.56, t=0.1, look=0.4, talk=[["q", "f"]],
       say={"s": "나라에 좋은 것은 GM에도 좋고, 반대도 그렇다", "en": "what was good for our country was good for General Motors, and vice versa", "t": "q", "out": "f", "x": 760, "y": -150, "maxW": 760}),
    txt(0.2, "1953 · GM 사장 찰리 윌슨 · 국방장관 청문회", 1180, 190, size=46, color=INK, out="q"),
    I("wt_sign", "m", x=1240, y=710, w=1000, h=170, s="나라에 좋은 것 = GM에 좋은 것", to="GM에 좋은 것 = 나라에 좋은 것", flip="f",
      bg="#f2ead2", fg="#2a2a2a", bg2="#8a2a22", fg2="#ffffff", font="sans", **N),
], {"cue": {"q": "나라에", "m": "마찬가지라고", "f": "뒤집혀서"}, "sfx": [{"type": "m_flip", "cue": "f", "gain": 0.45}], "amb": ("hall", 0.1)})

put("t_ibm", "전경(IBM 건물)", "1950", [
    film("mc_ibm_bldg", grade=COLOR),
    plate("i", "IBM", 1420, 640, "1950", w=480, h=170, sub="컴퓨터"),
    fly_in("i", 1420, 485, frm=(-260, 400), dt=0.6),
], {"cue": {"i": "IBM이"}, "sfx": [ding("i")], "amb": ("street", 0.08)}, bg=None)

put("t_bet", "실사(컴퓨터실)", "1950", [
    film("mc_ibm_room", grade=COLOR),
    num("b", "50억 달러", 1340, 260, size=150, plate=BOX),
    txt("s", "그해 회사 매출보다 큰 돈", 1340, 440, size=52, color=CREAM, plate=BOX, out="g"),
    txt("g", "포춘: \"기업 역사상 가장 큰 도박\"", 960, 740, size=60, color=GOLD, plate=BOX),
], {"cue": {"b": "50억", "s": "매출보다", "g": "도박이라고"}, "sfx": [{"type": "m_cash", "cue": "b", "gain": 0.3}], "amb": ("office", 0.1)}, bg=None)

put("t_1980", "데이터(순위판)", "1950", [
    film("mc_ibm_women", grade="contrast(1.0) saturate(0.8) brightness(0.62)"),
    I("mc_rank", 0.1, x=960, y=450, w=1200, rh=140, show=3, title="1980 · 미국 시가총액 순위", bg="rgba(30,44,40,0.9)",
      rows=[{"n": 1, "s": "IBM", "v": "약 346억 달러", "icon": "computer"}, {"n": 2, "s": "AT&T", "icon": "tel"}, {"n": 3, "s": "엑슨", "icon": "barrel"}], hi=[[0.4, 0]], **N),
], {"amb": ("office", 0.08)}, bg=None)

put("t_breakup", "삽입(두 번째 해체)", "1950", [
    film("mc_phone_rows", grade="grayscale(1) brightness(0.5) contrast(1.2)"),
    I("mc_shatter", 0.1, x=960, y=420, s="AT&T", n=8, hi=0, hiLabel="장거리 전화", hiT="g", go="g", w=600, h=240, sw=1400, sh=200, color="#c8b8a0", size=90, **N),
    txt("g", "지역 전화 회사 7개를 떼어 냄", 960, 190, size=56, color=INK, plate="rgba(246,236,208,0.88)"),
    stamp("d", "정부가 1등을 쪼갠 두 번째", 960, 730, size=66),
], {"cue": {"g": "일곱", "d": "두"}, "sfx": [{"type": "v_gavel", "cue": "g", "gain": 0.5}, {"type": "m_stamp", "cue": "d", "gain": 0.5}], "amb": ("switchboard", 0.08)}, bg=None)

# ================================================================ 4장 도쿄 (3:25~4:20) — 1987 도쿄 객장 (밤)
put("j_ntt", "롱(객장)", "1987", [
    txt(0.3, "1987 · 처음으로 미국 밖으로", 960, 200, size=58, color="#ffe6f6"),
    plate("n", "NTT", 1200, 520, "1987", w=560, h=180, sub="일본 전화 회사"),
    fly_in("n", 1200, 360, frm=(-260, 200), dt=1.0),
], {"cue": {"n": "NTT의"}, "sfx": [ding("n")], "amb": ("trading", 0.14)})

put("j_price", "데이터(숫자판)", "1987", [
    led(0, [{"t": 0.2, "v": "1,197,000엔", "label": "정부가 정한 값"}, {"t": "a", "v": "1,600,000엔", "label": "시장에서 첫 값"},
            {"t": "b", "v": "3,180,000엔", "label": "두 달 뒤"}], 960, 470, h=150),
], {"cue": {"a": "160만", "b": "318만"}, "sfx": [{"type": "v_flap", "t": 0.2, "gain": 0.35}, {"type": "v_flap", "cue": "a", "gain": 0.35}, {"type": "v_flap", "cue": "b", "gain": 0.4}],
    "amb": ("trading", 0.12)}, dim=0.35)

peak = CAP["j_peak"]
assert "48조 6,700억" in peak and "37년" in peak
put("j_peak", "당기기(세계 1위)", "1987", [
    crown("w", [["w", 960, -80], ["w", 960, 190, 0.8]], size=0.6),
    led(0.1, [{"t": 0.2, "v": "48조 6,700억 엔", "label": "1987년 5월 · NTT"}], 960, 470, h=140, color=PINK, off="rgba(255,111,174,0.08)"),
    txt("r", "도요타가 넘을 때까지 37년 동안 일본 기록", 960, 760, size=52, color="#ffe6f6", plate=BOX),
], {"cue": {"w": "세계", "r": "37년"}, "sfx": [ding("w")], "amb": ("trading", 0.12)}, dim=0.3)

put("j_32", "데이터(칸 50)", "1987", [
    txt(0.2, "1989 · 세계에서 가장 비싼 회사 50개 (보도)", 960, 190, size=50, color="#ffe6f6"),
    I("mc_grid", 0.1, x=640, y=520, n=50, cols=10, hi=32, cell=78, go="j", dur=2.2, **N),
    num("j", "32개", 1450, 520, size=150, color=PINK),
], {"cue": {"j": "32개가"}, "amb": ("trading", 0.1)}, dim=0.45)

put("j_fall", "삽입(꺼짐)", "1987", [
    I("mc_line", 0, x=960, y=470, w=1200, h=440, color=PINK, edge="#6a2a4a", panelC="rgba(20,6,16,0.9)",
      pts=[[0, 0.3], [0.35, 0.75], [0.5, 0.92], [0.62, 0.6], [0.78, 0.35], [1.0, 0.18]], rev=[[0, 0.45], [2.6, 1.0]], **N),
    crown(0, [[0, 830, 180], ["u", 830, 180], ["u", 2150, 60, 0.9]], size=0.5),
    txt(0.2, "1990 · 일본 주가가 무너짐", 960, 790, size=54, color="#ffe6f6"),
], {"cue": {"u": "미국으로"}, "sfx": [{"type": "m_sub", "t": 0.9, "gain": 0.4}, {"type": "v_whoosh", "cue": "u", "gain": 0.35}], "amb": ("trading", 0.08)}, dim=0.5)

jn = CAP["j_now"]
assert "312엔" in jn and "172엔" in jn
put("j_now", "데이터(지금 값)", "1987", [
    txt(0.2, "주식이 여러 번 쪼개진 뒤 · 지금 주식 수로", 960, 200, size=50, color="#ffe6f6"),
    led(0, [{"t": "a", "v": "312엔", "label": "1987년 최고가"}, {"t": "b", "v": "172엔", "label": "2026년 9월"}], 960, 520, h=170),
], {"cue": {"a": "312엔,", "b": "172엔이었습니다."}, "sfx": [{"type": "v_flap", "cue": "a", "gain": 0.35}, {"type": "v_flap", "cue": "b", "gain": 0.35}], "amb": ("trading", 0.08)}, dim=0.4)

# ================================================================ 5장 인터넷과 기름 (4:20~5:30) — 2000 객장
put("n_ms", "중간(이름표 둘)", "2000", [
    txt(0.2, "1998년 9월 · 소프트웨어", 960, 200, size=58, color="#d8ffe6"),
    relay(0, [{"s": "GE"}, {"s": "마이크로소프트"}], [[0.3, 0], ["m", 1]], 960, 560, "2000", w=1300, pw=560, ph=160, size=64),
], {"cue": {"m": "마이크로소프트가"}, "sfx": [ding("m")], "amb": ("trading", 0.14)})

cis = CAP["n_cisco"]
assert "5,555억" in cis
put("n_cisco", "근접(시스코 1위)", "2000", [
    txt(0.2, "2000년 3월 27일", 960, 190, size=56, color="#d8ffe6"),
    relay(0, [{"s": "마이크로소프트"}, {"s": "시스코"}], [[0.2, 0], ["c", 1]], 960, 420, "2000", w=1300, pw=560, ph=150, size=60),
    led("v", [{"t": "v", "v": "5,555억 달러"}], 960, 700, h=120, color=GREEN, off="rgba(92,255,156,0.07)"),
], {"cue": {"c": "시스코가", "v": "5,555억"}, "sfx": [ding("c", 0.4)], "amb": ("trading", 0.16)})

# 정점: 주가 선 — 2000.3 꼭대기 → 85% 넘게 빠짐 → 25년 8개월 뒤 그날 값 회복
_PTS = [[0, 0.18], [0.04, 0.5], [0.09, 0.95], [0.13, 0.55], [0.2, 0.2], [0.25, 0.13], [0.4, 0.32], [0.52, 0.24], [0.68, 0.48], [0.82, 0.6], [0.92, 0.8], [1.0, 0.96]]
_W, _H = 1300, 500
_L = [0.0]
for (u0, v0), (u1, v1) in zip(_PTS, _PTS[1:]):
    _L.append(_L[-1] + math.hypot((u1 - u0) * _W, (v1 - v0) * _H))
_F = [round(x / _L[-1], 4) for x in _L]
bub = CAP["n_bubble"]
assert "85%" in bub and "25년 8개월" in bub
put("n_bubble", "정점(꺾임)", "2000", [
    I("mc_line", 0, x=960, y=470, w=_W, h=_H, pts=_PTS, ref=0.95, rev=[[0, _F[2]], ["b", _F[2]], ["p", _F[5]], ["r", _F[5]], ["r2", 1.0]],
      marks=[{"i": 2, "s": "1위", "t": 0, "dx": 0, "dy": -60, "c": GOLD}, {"i": 5, "s": "−85% 넘게", "t": "p", "dx": 365, "dy": -245, "c": "#ff8a8a", "size": 120},
             {"i": 11, "s": "25년 8개월 뒤", "t": "r2", "dx": -190, "dy": -70, "size": 56}], **N),
    crown(0, [[0, 960 - _W / 2 + 0.09 * _W, 470 + _H / 2 - 0.95 * _H - 110]], size=0.42, fall="b"),
], {"cue": {"b": "꺼지자", "p": "85%", "r": "그날", "r2": "25년"}, "sfx": [{"type": "v_hit", "cue": "b", "gain": 0.7}, {"type": "m_sub", "cue": "b", "gain": 0.7}],
    "amb": ("trading", 0.06)})

ge = CAP["n_ge"]
assert "5,940억" in ge
put("n_ge", "중간(GE)", "2000", [
    plate("g", "GE", 960, 380, "2000", w=640, h=190, sub="전구·발전기 → 금융"),
    fly_in("g", 960, 210, frm=(-260, 120)),
    led("v", [{"t": "v", "v": "5,940억 달러"}], 960, 690, h=120, color=GREEN, off="rgba(92,255,156,0.07)"),
], {"cue": {"g": "GE가", "v": "5,940억"}, "sfx": [ding("g")], "amb": ("trading", 0.12)})

put("n_exxon", "근접(기름통)", "2000", [
    I("mc_icon", 0.1, x=560, y=470, kind="barrel", ps=2.2, **N),
    plate("x", "엑슨모빌", 1340, 560, "2000", w=600, h=180, sub="스탠더드오일에서 나온 회사"),
    fly_in("x", 1340, 390, frm=(-260, 300)),
], {"cue": {"x": "엑슨모빌이"}, "sfx": [ding("x")], "amb": ("trading", 0.1)})

pet = CAP["n_petro"]
assert "1조" in pet
put("n_petro", "중간(상장 첫날)", "2000", [
    plate("p", "페트로차이나", 960, 360, "2000", w=700, h=180, sub="중국 국영 석유 회사"),
    fly_in("p", 960, 195, frm=(-260, 120)),
    led("v", [{"t": "v", "v": "약 1조 달러", "label": "상장 첫날 · 엑슨의 두 배"}], 960, 700, h=120, color=GREEN, off="rgba(92,255,156,0.07)", labelSize=44),
], {"cue": {"p": "페트로차이나가", "v": "1조"}, "sfx": [ding("p")], "amb": ("trading", 0.12)})

put("n_petro2", "삽입(떨어진 왕관)", "2000", [
    txt(0.2, "주식 대부분 = 중국 정부", 960, 200, size=56, color="#d8ffe6"),
    plate(0, "페트로차이나", 960, 470, "2000", w=700, h=180, enter="none", dim="c"),
    crown(0, [[0, 960, 305]], size=0.62, fall="c"),
    stamp("o", "오래가지 못함", 960, 720, size=72),
], {"cue": {"c": "금융위기로", "o": "오래가지"}, "sfx": [{"type": "m_stamp", "cue": "o", "gain": 0.5}], "amb": ("trading", 0.08)})

dow = CAP["n_dow"]
assert "111년" in dow
put("n_dow", "롱(지수에서 빠짐)", "2000", [
    txt(0.2, "1907 → 2018 · 미국 다우 지수", 960, 200, size=56, color="#d8ffe6"),
    plate(0.1, "GE", 960, 470, "2000", w=520, h=170, out="o", outIn="fly", fly="down", odur=0.9),
    num("y", "111년", 960, 470, size=180, color=GREEN, plate=BOX),
], {"cue": {"o": "빠집니다.", "y": "111년"}, "sfx": [{"type": "v_whoosh", "cue": "o", "gain": 0.4}], "amb": ("trading", 0.08)})
VIS["n_dow"]["vis"]["items"][-1]["t"] = "o"                    # 이름표가 빠진 자리에 111년 (숫자 한 화면 1개)

# ================================================================ 숨 쉬는 곳 + 6장 폰·기름·AI (5:30~6:48) — 2026 보랏빛
put("a_apple", "실사(월가)→중간", "now", [
    film("mc_wall_flags", grade="grayscale(1) sepia(0.25) contrast(1.06)", out="a", outIn="fade", odur=0.6),
    I("mc_icon", "i", x=560, y=450, kind="phone", ps=2.0, **N),
    plate("a", "애플", 1340, 520, "now", w=520, h=170, sub="아이폰 4년 만"),
    fly_in("e", 1340, 360, frm=(-260, 200)),
], {"cue": {"a": "2011년", "e": "애플이", "i": "아이폰이"}, "sfx": [ding("e")], "amb": ("street", 0.14)})

a1 = CAP["a_1t"]
assert "1조" in a1
put("a_1t", "데이터(1조)", "now", [
    plate(0, "애플", 960, 260, "now", w=440, h=140, enter="none"),
    crown(0, [[0, 960, 130]], size=0.45),
    led("t", [{"t": "t", "v": "1조 달러", "tail": "민간 상장 회사 처음"}], 960, 540, h=150, color="#ffffff", off="rgba(255,255,255,0.07)", labelSize=50, tailColor=VIOLET),
], {"cue": {"t": "1조"}, "sfx": [{"type": "m_cash", "cue": "t", "gain": 0.35}], "amb": ("serverroom", 0.08)})

_AP = [{"s": "애플", "icon": "phone"}, {"s": "아람코", "icon": "barrel"}]
put("a_aramco", "중간(기름 1위)", "now", [
    relay(0, _AP, [[0.1, 0], ["r", 1]], 960, 420, "now", w=1200, pw=460, ph=150, size=64),
    led("v", [{"t": "v", "v": "1조 8,800억 달러", "label": "사우디 아람코 상장"}], 960, 720, h=120, color="#ffffff", off="rgba(255,255,255,0.07)", labelSize=44),
], {"cue": {"r": "아람코가", "v": "1조"}, "sfx": [ding("r")], "amb": ("serverroom", 0.08)})

put("a_back", "데이터(2조·3조)", "now", [
    relay(0, _AP, [[0, 1], ["w", 0]], 960, 400, "now", w=1200, pw=460, ph=150, size=64),
    led("a", [{"t": "a", "v": "2조 달러", "label": "2020년 8월"}, {"t": "b", "v": "3조 달러", "label": "2022년 1월 · 장중"}], 960, 720, h=120, color="#ffffff", off="rgba(255,255,255,0.07)", labelSize=44),
], {"cue": {"w": "1위를", "a": "2조", "b": "3조"}, "sfx": [ding("w")], "amb": ("serverroom", 0.08)})

put("a_oil", "삽입(마지막 기름)", "now", [
    relay(0, _AP, [[0, 0], ["r", 1]], 960, 400, "now", w=1200, pw=460, ph=150, size=64),
    stamp("l", "기름이 1위를 한 마지막", 960, 720, size=70),
], {"cue": {"r": "아람코가", "l": "기름으로"}, "sfx": [ding("r"), {"type": "m_stamp", "cue": "l", "gain": 0.5}], "amb": ("serverroom", 0.08)})

put("a_nvda", "근접(AI 칩)", "now", [
    I("mc_icon", 0.1, x=540, y=460, kind="chip", ps=2.3, **N),
    plate("n", "엔비디아", 1340, 520, "now", w=560, h=180, sub="2024.6.18 첫 세계 1위"),
    fly_in("n", 1340, 350, frm=(-260, 200)),
], {"cue": {"n": "엔비디아가"}, "sfx": [ding("n", 0.4)], "amb": ("serverroom", 0.12)})

put("a_5t", "데이터(4조·5조)", "now", [
    led(0, [{"t": 0.2, "v": "4조 달러", "label": "2025년 7월"}, {"t": "f", "v": "5조 달러", "label": "2025년 10월 · 세계 처음"}], 960, 480, h=170, color="#ffffff", off="rgba(255,255,255,0.07)"),
], {"cue": {"f": "10월에는"}, "sfx": [{"type": "v_flap", "t": 0.2, "gain": 0.3}, {"type": "v_flap", "cue": "f", "gain": 0.35}], "amb": ("serverroom", 0.08)})

put("a_2026", "중간(왕관 핑퐁)", "now", [
    txt(0.1, "2026년 · 1위가 여러 번 바뀜", 960, 790, size=56, color=VIOLET, plate=BOX),
    relay(0, [{"s": "애플", "icon": "phone"}, {"s": "엔비디아", "icon": "chip"}], [[0.1, 1], ["a", 0], ["b", 1], ["c", 0]], 960, 560, "now", w=1200, pw=460, ph=150, size=64),
], {"cue": {"a": "7월", "b": "10월", "c": "30일"}, "sfx": [ding("a", 0.25), ding("b", 0.25), ding("c", 0.3)], "amb": ("serverroom", 0.08)})

put("a_huang", "삽입(보도)", "now", [
    txt(0.2, "AI에 쏟는 돈이 너무 많다는 걱정 (보도)", 960, 220, size=54, color=VIOLET),
    I("mc_icon", 0.1, x=960, y=470, kind="chip", ps=1.6, alpha=0.6, **N),
    txt("h", "11월 12일 · 창업자 젠슨 황, 최고경영자에서 물러남", 960, 720, size=50, color=LIGHT, plate="rgba(20,14,44,0.8)"),
], {"cue": {"h": "11월"}, "amb": ("serverroom", 0.06)})

put("a_now", "데이터(순위판)", "now", [
    I("mc_rank", 0.05, x=960, y=450, w=1200, rh=125, show=4, title="2026년 12월 (보도)",
      rows=[{"n": 1, "s": "애플", "icon": "phone"}, {"n": 2, "s": "알파벳", "icon": "web"}, {"n": 3, "s": "마이크로소프트", "icon": "computer"}, {"n": 4, "s": "엔비디아", "icon": "chip"}],
      hi=[[0.2, 0], ["f", 3]], **N),
], {"cue": {"f": "4위로"}, "amb": ("serverroom", 0.06)})

# ================================================================ 끝 (6:48~7:57) — 옛 증서 책상으로
pat = CAP["e_pattern"]
_ITEMS = [("배,", "배", "ship"), ("기름,", "기름", "lamp"), ("철,", "철", "steel"), ("전화,", "전화", "tel"), ("자동차,", "자동차", "car"),
          ("컴퓨터,", "컴퓨터", "computer"), ("인터넷,", "인터넷", "web"), ("폰,", "폰", "phone"), ("AI", "AI 칩", "chip")]
for w, _, _ in _ITEMS:
    assert w in pat.replace("|", " ").split() or w == "AI", w
put("e_pattern", "롱(이어달리기)", "cert", [
    txt(0.2, "400년 동안 1위가 쥔 것", 960, 190, size=60, color=GOLD),
    relay(0, [{"s": s, "icon": ic} for _, s, ic in _ITEMS], [[f"p{i}", i] for i in range(9)], 960, 600, "cert", w=1680, pw=172, ph=110, size=44, reveal=True, cs=0.42),
], {"cue": {f"p{i}": w for i, (w, _, _) in enumerate(_ITEMS)}, "sfx": [ding(f"p{i}", 0.18) for i in range(0, 9, 2)]})

put("e_why", "분할(이유 넷)", "cert", [
    I("mc_reasons", 0, x=960, y=460, cw=600, ch=220, items=[{"s": "정부가 쪼갬", "icon": "gavel", "t": 0.2}, {"s": "거품이 꺼짐", "icon": "web", "t": 0.6},
                                                         {"s": "기름값이 내림", "icon": "barrel", "t": 1.0}, {"s": "새 물건이 나옴", "icon": "phone", "t": 1.4}], **N),
], {"sfx": [{"type": "m_place", "t": t, "gain": 0.3} for t in (0.2, 0.6, 1.0, 1.4)]})

kor = CAP["e_korea"]
assert "26년째" in kor
put("e_korea", "중간(한국 1위)", "cert", [
    plate(0.1, "삼성전자", 960, 380, "cert", w=640, h=190, sub="한국 1위 · 2000년 11월부터"),
    crown(0.1, [[0, 960, -80], [0, 960, 210, 0.8]], size=0.6),
    num("y", "26년째", 960, 700, size=150),
], {"cue": {"y": "26년째"}, "sfx": [ding(None, 0.3, 0.9)], "amb": ("clock", 0.05)})

rk = CAP["e_rank"]
assert "4조 8천억" in rk and "3조" in rk
put("e_rank", "데이터(지금 순위)", "cert", [
    I("mc_rank", 0.05, x=960, y=410, w=1200, rh=118, show=4, title="12월 중순 (집계 사이트)",
      rows=[{"n": 1, "s": "애플", "icon": "phone", "bar": 1.0}, {"n": 2, "s": "알파벳", "icon": "web", "bar": 0.68},
            {"n": 3, "s": "마이크로소프트", "icon": "computer", "bar": 0.66}, {"n": 4, "s": "엔비디아", "icon": "chip", "bar": 0.63}], hi=[[0.2, 0], ["t", -1]], **N),
    txt("a", "1위 애플 약 4조 8천억 달러", 960, 800, size=52, color=GOLD, out="t"),
    txt("t", "2~4위 · 3조 달러 안팎", 960, 800, size=52, color=VIOLET),
], {"cue": {"a": "4조", "t": "3조"}})

put("e_spacex", "삽입(10위 안 다른 산업)", "cert", [
    I("mc_rank", 0.05, x=960, y=330, w=1200, rh=115, show=3, title="10위 안의 다른 산업", crown=False,
      rows=[{"n": "·", "s": "스페이스X · 로켓·위성 인터넷", "icon": "rocket", "size": 48}, {"n": "·", "s": "TSMC · 남의 칩을 대신 만듦", "icon": "chip", "size": 48},
            {"n": "·", "s": "아람코 · 기름", "icon": "barrel", "size": 48}], hi=[["s", 0]], **N),
    num("v", "상장 첫날 약 2조 달러대", 960, 770, size=120),
], {"cue": {"s": "스페이스X는", "v": "2조"}, "sfx": [{"type": "v_whoosh", "cue": "s", "gain": 0.3}]})

put("e_tsmc", "근접(칩·기름)", "cert", [
    I("mc_rank", 0, x=960, y=330, w=1200, rh=115, show=3, title="10위 안의 다른 산업", crown=False, pre=5,
      rows=[{"n": "·", "s": "스페이스X · 로켓·위성 인터넷", "icon": "rocket", "size": 48}, {"n": "·", "s": "TSMC · 남의 칩을 대신 만듦", "icon": "chip", "size": 48},
            {"n": "·", "s": "아람코 · 기름", "icon": "barrel", "size": 48}], hi=[[0, 1], ["o", 2]], **N),
], {"cue": {"o": "기름을"}})

put("e_think", "초근접(빈 자리)", "cert", [
    plate(0.1, "?", 960, 520, "cert", w=420, h=180, size=110),
    crown(0, [[0, 960, 200], [0, 960, 330, 1.2]], size=0.8),
    txt(0.3, "10년 뒤 가장 많이 돈을 낼 물건은?", 960, 760, size=58, color=CREAM),
], {"amb": ("clock", 0.06)})

put("e_q", "실사(첫 장면 회수)", "cert", [
    film("mc_steel_slab", zoom=[1.1, 1.18], grade="grayscale(1) sepia(0.35) contrast(1.1) brightness(0.55)"),
    crown(0, [[0, 960, 360]], size=0.9),
    txt(0.3, "앞으로 1위를 만들 새로운 산업은?", 960, 640, size=64, color=CREAM, plate=BOX),
    txt("w", "그때 1위 기업은 어디일까요?", 960, 780, size=64, color=GOLD, plate=BOX),
], {"cue": {"w": "그때"}, "amb": ("foundry", 0.06)}, bg=None)

# ================================================================ 사진·영상 없는 비트: 멈춤 막기 (손에 든 카메라 흔들림)
_PHOTO = ("mint_raw", "gr_depth")
for _k, _v in VIS.items():
    if not any(it.get("type") in _PHOTO for it in _v["vis"]["items"]):
        _v["vis"]["sway"] = 1.2

# ================================================================ 도쿄·2000 객장: 시세판 벽 위 글자는 어두운 띠를 깔아 읽히게
for _k, _v in VIS.items():
    if ERA[_k] in ("1987", "2000"):
        for _it in _v["vis"]["items"]:
            if _it.get("type") == "text" and not _it.get("plate"):
                _it["plate"] = BOX

# ================================================================ 시대 색 · 공기층 (모든 비트)
for k, v in VIS.items():
    its = v["vis"]["items"]
    e = ERA[k]
    kind, beam = AIR[e]
    its.append(I("gr_air", 0, **CEN, kind=kind, n=60, beam=beam, seed=sum(map(ord, k)) % 97, z=5, depth=0.5, **N))
    its.append(I("mc_grade", 0, **CEN, era=e, z=9, depth=0, **N))

# ================================================================ 샷 검사: 같은 종류가 잇달아 나오지 않음
_KEYS = [kw["k"] for _, _, kw in S]
assert set(_KEYS) == set(VIS), set(_KEYS) ^ set(VIS)
_kind = lambda s: s.split("(")[0]                                       # noqa: E731
for a, b in zip(_KEYS, _KEYS[1:]):
    assert _kind(SHOT[a]) != _kind(SHOT[b]), ("같은 샷 종류가 잇달아 나옴", a, b, SHOT[a], SHOT[b])

# 음악 구간 (mcmusic: voc, oil, phone, tokyo, net, now, end, stop)
MUSN = {"o_billion": "now", "o_q": "stop", "v_ship": "voc", "s_oil": "oil", "t_att": "phone", "j_ntt": "tokyo", "n_ms": "net",
        "n_bubble": "stop", "n_ge": "net", "a_apple": "now", "e_pattern": "end"}
AMB: dict = {k: v["kw"].pop("amb") for k, v in VIS.items() if "amb" in v["kw"]}
HOOKS: set = set()
