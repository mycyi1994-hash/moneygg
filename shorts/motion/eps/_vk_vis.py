"""대통령 대 중앙은행 편 화면 (비트 이름 = _vk_script.S 의 k). 좌표 = 패널(가운데 960, 440 · 1920×880, 아래 자막 띠).

이 편의 판 (2026-12-08): 70년대 크림 종이·나무 벽판 거실·브라운관 TV·뒤집히는 숫자판·물가 계기판·릴 테이프·돈의 수도꼭지 (web/scenes/paper_vk.js).
샷 설계표 = SHOT (비트마다 샷 종류, 같은 종류가 잇달아 나오지 않게 아래에서 assert). 종류:
초근접(숫자판·계기판·물건) · 근접(캐릭터 크게) · 중간(인물+자료) · 전경 깊이(사진 2.5D) · 삽입(물건) · 분할 · 문서(직독직해) · TV(거실 TV) ·
지도 · 데이터(그래프·막대·셈) · 롱테이크(선 그래프) · 매치 컷(앞 장면과 같은 자리에서 바뀜) · 실사(옛 영상 가득) · 걷기.
살아 있는 인물(트럼프·워시)은 공식 사진 + 실제 공개 발언(직독직해)만 — 캐릭터·말풍선·생각 구름 없음.
"""
from __future__ import annotations

import math
import zlib

from pathlib import Path

from ._kit import I
from ._items import V
from ._vk_assets import FOOTAGE
from ._vk_script import S, _col

VIS: dict = {}
SHOT: dict = {}
N = {"in": "none"}
CEN = dict(x=960, y=440)
FULL = dict(x=960, y=440, w=2040, h=1180)
GOLD, RED, LIGHT, INK, ORANGE, BLUE = "#f2c14e", "#c8302a", "#f3efe6", "#2a211c", "#f08a2a", "#7fd6ff"
CAP = {kw["k"]: cap for cap, _, kw in S}
DARK = {"navy", "now", "board", "wood"}
_IMG = Path(__file__).resolve().parents[1] / "web" / "assets" / "img"
_AR: dict = {}


def ar(img: str) -> float:
    if img not in _AR:
        try:
            from PIL import Image
            with Image.open(_IMG / f"{img}.jpg") as im:
                _AR[img] = im.width / im.height
        except Exception:
            _AR[img] = 4 / 3
    return _AR[img]


# ---------------------------------------------------------------- 자료 (FRED 원자료 → 화면 숫자, 대본 _check 와 같은 표)
FF = _col("vk_ff_m.csv", None)
YOY = _col("vk_cpi_m.csv", "yoy_pct")
UE = _col("vk_unemploy_m.csv", None)
MORT = _col("vk_mort_w.csv", None)
RATE81 = MORT["1981-10-09"]
assert RATE81 == 18.63 and round(1e8 * RATE81 / 100 / 1e4) == 1863
KR_MORT = 4.98                                                      # 한국은행 2026.10 예금은행 주택담보대출 가중평균 (사실표 F27)
assert round(RATE81 / KR_MORT, 1) == 3.7
UE79, UE82 = UE["1979-08"], UE["1982-12"]
assert round(UE79 / 1000) == 6 and round(UE82 / 1000) == 12        # 사람 1명 = 100만 명
WAGE, CPIX = round(7.72 / 3.31, 2), round(94.4 / 37.9, 2)          # 1970-01 → 1982-01 시급·물가 (사실표 F120)
assert (round(WAGE, 1), round(CPIX, 1)) == (2.3, 2.5)


def months(a: str, b: str) -> list[str]:
    return sorted(m for m in FF if a <= m <= b)


def line_pts(series: dict, a: str, b: str):
    ms = [m for m in sorted(series) if a <= m <= b]
    return [[i / (len(ms) - 1), series[m]] for i, m in enumerate(ms)], {m: i for i, m in enumerate(ms)}


# ---------------------------------------------------------------- 조각 도우미
def put(k: str, shot: str, items: list, kw: dict | None = None, bg: str | None = "cream", **vk) -> None:
    assert k in CAP, k
    its = ([I("vk_bg", 0, kind=bg, **CEN, z=-3, **N)] if bg else []) + items
    if bg in DARK:
        vk.setdefault("dark", True)
    vk.setdefault("drift", 0.05)
    VIS[k] = {"vis": V(its, **vk), "kw": kw or {}}
    SHOT[k] = shot


def txt(t, s, x, y, size=52, **kw):
    """글자는 제 색(raw): 지폐 판의 잉크색 바꾸기를 끔 — 어두운 바탕의 밝은 글·금색 숫자가 그대로 보이게 (사진 위면 밝기에 맞는 띠)."""
    kw.setdefault("raw", True)
    return I("text", t, s=s, x=x, y=y, size=size, font=kw.pop("font", "sans"), **kw)


def num(t, s, x, y, size=200, **kw):
    kw.setdefault("raw", True)
    return I("text", t, s=s, x=x, y=y, size=size * 0.8, font="serif", color=kw.pop("color", GOLD), enter=kw.pop("enter", "pop"), **kw)


def src(name: str) -> dict:
    return {"clip": name} if name in FOOTAGE else {"img": name}


def raw(name, **kw):
    """화면 가득 사진·옛 영상 (제 색)."""
    kw.setdefault("zoom", [1.03, 1.1])
    kw.setdefault("vig", 0.45)
    kw.setdefault("grainA", 0.07)
    return I("mint_raw", kw.pop("t", 0), **src(name), **{**FULL, **kw}, **N)


def plate(name, a=0.28, grade="saturate(0.75) brightness(0.6) blur(3px)", **kw):
    """글·숫자 장면 뒤에 옅게 깐 실제 영상·사진 (늘 움직임)."""
    it = raw(name, grade=grade, vig=0.6, **kw)
    it["alpha"] = a
    it["z"] = -1
    it["media"] = False                                              # 옅은 바탕 판은 '사진 상자'가 아님 → 그 위 글자에 띠를 깔지 않음
    return it


def pr(t, name, x, y, w, h=None, cap=None, rot=0.0, **kw):
    """흰 테 인화 사진 (사진 또는 옛 영상 한 장면). h 를 빼면 사진 비율대로."""
    h = h or round(w / ar(name)) if name not in FOOTAGE else (h or round(w * 0.75))
    return I("mint_print", t, **src(name), x=x, y=y, w=w, h=h, rot=rot, **({"cap": cap} if cap else {}),
             border=kw.pop("border", 14), bot=kw.pop("bot", 56 if cap else 14), **kw)


def depth(img, layers, cam, focus=None, grade="sepia(0.25) contrast(1.06)", t=0, **kw):
    return I("gr_depth", t, img=img, layers=layers, cam=cam, **({"focus": focus} if focus else {}), grade=grade, **{**FULL, **N, **kw})


def ch(who, x, y=720, s=0.62, t=0.15, **kw):
    """70년대 인물 캐릭터 (paper_gr.gr_char + paper_vk 얼굴). bubbles=[say|think]."""
    return I("gr_char", t, who=who, x=x, y=y, s=s, **{**N, **kw})


def say(s, t=0.4, en=None, **kw):
    return {"s": s, "t": t, **({"en": en} if en else {}), **kw}


def think(s, t=0.4, **kw):
    return {"s": s, "t": t, "kind": "think", **kw}


def dual(t, x, y, w, lines, head=None, size=44, **kw):
    return I("gr_dual", t, x=x, y=y, w=w, lines=lines, size=size, **({"head": head} if head else {}), **{**N, **kw})


def L(en, ko, t=0.3, **kw):
    return {"en": en, "ko": ko, "t": t, **kw}


def flap(t, s, x, y, frm=None, go=None, cw=110, label=None, **kw):
    return I("vk_flap", t, s=s, x=x, y=y, **({"from": frm} if frm is not None else {}), **({"go": go} if go is not None else {}), cw=cw,
             **({"label": label} if label else {}), **{**N, **kw})


def gauge(t, x, y, to, frm=0.0, go=None, r=300, label=None, **kw):
    return I("vk_gauge", t, x=x, y=y, r=r, to=to, **({"from": frm} if frm else {}), **({"go": go} if go is not None else {}), max=kw.pop("max", 16),
             **({"label": label} if label else {}), **{**N, **kw})


def tv(t, x, y, w, name, **kw):
    return I("vk_tv", t, x=x, y=y, w=w, **src(name), **{**N, **kw})


def room(**kw):
    return I("vk_room", 0, **CEN, z=-2, **{**N, **kw})


def obj(t, kind, x, y, s=0.6, **kw):
    return I("vk_obj", t, kind=kind, x=x, y=y, s=s, **{**N, **kw})


def prop(t, kind, x, y, ps=2.6, **kw):
    return I("gr_prop", t, kind=kind, x=x, y=y, ps=ps, **{**N, **kw})


def stamp(t, s, x, y, size=70, rot=-0.08, **kw):
    return I("mint_rstamp", t, s=s, x=x, y=y, size=size, rot=rot, enter=kw.pop("enter", "slam"), **kw)


def lower(t, s, x, y, size=44, **kw):
    return I("vk_lower", t, s=s, x=x, y=y, size=size, **{**N, **kw})


def card(t, x, y, w, h, lines, **kw):
    return I("mint_card", t, x=x, y=y, w=w, h=h, lines=lines, lh=kw.pop("lh", 96), size=kw.pop("size", 52), rot=kw.pop("rot", -0.012), **kw)


def tag(t, s, x, y, w=420, h=200, sub=None, **kw):
    return I("mint_mtag", t, s=s, x=x, y=y, w=w, h=h, rot=kw.pop("rot", -0.06), size=kw.pop("size", 90), **({"sub": sub, "subSize": kw.pop("subSize", 34)} if sub else {}),
             enter=kw.pop("enter", "slap"), **kw)


def page(t, x, y, w, h, head, sub, lines, size=32, **kw):
    return I("gr_page", t, x=x, y=y, w=w, h=h, head=head, sub=sub, lines=lines, size=size, **{**N, **kw})


# 깊이 겹 (풍경 = 가로 띠, 아래일수록 가까움 · 초상 = 인물 타원)
BAND = [{"band": [0.30, 0.70], "d": 0.45}, {"band": [0.62, 1.05], "d": 0.95}]
AERIAL = [{"band": [0.25, 0.65], "d": 0.4}, {"band": [0.55, 1.05], "d": 0.9}]
ROOMD = [{"ell": [0.5, 0.55, 0.42, 0.5], "d": 0.85, "feather": 0.05}]
PORTRAIT = [{"ell": [0.5, 0.45, 0.34, 0.5], "d": 0.95, "feather": 0.03}]
HOUSE = "vk_doc_housing_construction1975"

# ================================================================ 콜드 오픈 (1981 → 2026)
OPEN_FLAP = dict(x=960, y=400, cw=200, label="1981년 10월 · 미국 30년 고정 집 대출 금리", labelSize=48, color="#ffb341", dur=1.6)
put("o_rate", "초근접(숫자판)", [
    plate(HOUSE, a=0.38, grade="saturate(0.8) brightness(0.55) blur(2px)"),
    flap(0, f"{RATE81:.1f}%", frm=" 0.0%", go=0.2, **OPEN_FLAP),
    txt(0.6, "연", 330, 400, size=90, color=LIGHT),
], {"sfx": [{"type": "v_flap", "at": 0.2, "dur": 1.6, "gain": 0.6}]}, bg="navy")

put("o_calc", "분할", [
    card(0.1, 640, 430, 940, 470, [{"s": "1억 원을 빌리면", "size": 62}, {"s": "1년 이자 1,863만 원", "t": "i", "color": RED, "size": 84, "font": "hahm"},
                                   {"s": "(1981년 10월 금리 18.6%)", "size": 44, "color": "#6b5a40"}], lh=120),
    I("gr_bars", 0.1, x=1440, y=560, w=640, h=380, light=True, vmax=20, bars=[
        {"v": RATE81, "label": "1981.10 미국", "val": "18.6%", "c": RED, "t": 0.2}, {"v": KR_MORT, "label": "2026.10 한국", "val": "4.98%", "t": "k"}], **N),
    tag("x", "약 3.7배", 1440, 250, w=380, h=150, size=70),
], {"cue": {"i": "이자만", "k": "한국", "x": "배"}}, bg="now")

put("o_start", "중간(인물+테이프)", [
    ch("nixon", 560, 760, s=0.7, t="p", mood="worry", look=0.4),
    I("vk_tape", 0.1, x=1330, y=440, w=700, play=[[0.3, 99]], label="백악관 녹음테이프", **N),
    stamp("y", "10년 전", 960, 210, size=70),
], {"cue": {"p": "대통령이", "y": "10년"}, "sfx": [{"type": "v_tape", "at": 0.3, "gain": 0.4}]}, bg="wood")

put("o_now", "전경 깊이", [
    depth("vk_fed_eccles_building", BAND, [[0, [-0.3, 0, 1.0]], [6, [0.3, -0.1, 1.1]]], grade="saturate(0.8) brightness(0.62) contrast(1.05)"),
    txt(0.2, "2026년 12월, 지금", 960, 200, size=80, color=LIGHT),
    lower(0.6, "미국 연방준비제도 (워싱턴)", 260, 760),
], bg="now")

put("o_post", "삽입(게시 글)", [
    pr(0.1, "vk_trump_official2025", 400, 420, 420, cap="트럼프 대통령 공식 사진"),
    I("vk_post", 0.2, x=1180, y=360, w=1120, size=50, head="2026.12.6 · 트럼프 대통령 SNS 글 (보도 인용)",
      lines=["U.S. INTEREST RATES ARE", "FAR TOO HIGH!", "THE FEDERAL RESERVE", "IS AT FAULT!"], hl=[1, 3], **N),
    txt("h", "금리가 너무 높다.", 1180, 700, size=58, color=GOLD),
    txt("f", "연준 탓이다.", 1180, 790, size=58, color=GOLD),
], {"cue": {"h": "높다", "f": "탓이다"}}, bg="now")

Q_ITEMS = lambda: [                                                  # noqa: E731 — 콜드 오픈 질문 = 5장 첫 비트에서 같은 자리로 회수 (매치 컷)
    txt(0.1, "대통령이 금리를 내리라고 하면,", 740, 210, size=62, color=LIGHT),
    txt("w", "내 월급과 대출은", 740, 330, size=86, color=GOLD),
    txt("q", "어떻게 될까요?", 740, 450, size=86, color=LIGHT),
    obj("w", "envelope", 520, 680, s=0.8, text="월급"),
    obj("d", "envelope", 960, 680, s=0.8, text="대출 서류", rot=0.06),
    ch("shopper", 1540, 830, s=1.0, mood="worry", look=-0.4),
]
put("o_q", "근접", Q_ITEMS(), {"cue": {"w": "월급과", "d": "대출은", "q": "어떻게"}}, bg="now")

put("o_plan", "TV", [
    room(lampX=1760),
    tv(0, 700, 400, 940, "vk_whpo_burns_nixon_podium1970", on=0.2, src=[["p", {"img": "vk_ford_win_speech1974"}], ["c", {"img": "vk_carter_energy_meeting1979"}],
                                                                    ["y", {"img": "vk_volcker_senate1983"}]], label={"s": "1970 → 1983", "t": "y"}),
    txt("p", "대통령 넷", 1520, 240, size=64, color=GOLD),
    txt("p", "닉슨 · 포드", 1520, 340, size=50, color=LIGHT),
    txt("p", "카터 · 레이건", 1520, 420, size=50, color=LIGHT),
    txt("c", "중앙은행 의장 둘", 1520, 560, size=58, color=GOLD),
    txt("c", "번스 · 볼커", 1520, 650, size=50, color=LIGHT),
], {"cue": {"p": "넷과", "c": "둘의", "y": "13년을"}}, bg="wood")

# ================================================================ 1장 닉슨과 번스
put("c1_1960", "중간(두 인물)", [
    ch("nixon", 560, 740, s=0.64, look=0.4),
    ch("burns", 1380, 740, s=0.64, t="e", look=-0.4, arm=[["w", 99]], move=[[0, 520], [1.3, 0]], bubbles=[think("10월, 선거 직전에/경기가 바닥을 친다", "w", side=-1)]),
    stamp(0.2, "1960. 3", 540, 200, size=64),                     # 번스 생각 구름(오른쪽 위)과 떨어지게
], {"cue": {"e": "경제학자가", "w": "꺼질"}})

put("c1_lost", "근접", [
    ch("nixon", 560, 830, s=1.0, moods=[["l", "worry"]], look=0.3, bubbles=[think("실업률만/아니었어도", "u")]),
    txt(0.2, "1960년 11월 대선", 1400, 250, size=56),
    txt(0.3, "케네디 vs 닉슨", 1400, 340, size=48, color="#5a4a36"),
    stamp("l", "근소한 차로 패배", 1400, 520, size=72, rot=-0.1),
], {"cue": {"l": "졌습니다", "u": "실업률이"}})

put("c1_prophet", "문서(직독직해)", [
    page(0.1, 430, 440, 520, 640, "SIX CRISES", "Richard M. Nixon · 1962",
         ["1. The Hiss Case", "2. The Fund", "3. The Heart Attack", "4. Caracas", "5. Khrushchev", {"s": "6. The Campaign of 1960", "b": True}], size=34, tl=0.15),
    dual(0.3, 1260, 430, 980, [L("Unfortunately . . . turned out to be a good prophet.", "불행히도 (그 경제학자는) 훌륭한 예언자였다.", 0.3)],
         head="닉슨 《여섯 번의 위기》(1962)"),
], {"cue": {"p": "예언자였다고"}})

put("c1_burns", "중간(캐릭터+인화)", [
    ch("burns", 470, 780, s=0.74, look=0.3, arm=[["k", 99]]),
    txt(0.1, "아서 번스", 1360, 175, size=78),
    pr(0.3, "vk_whpo_nixon_burns_oval1970", 1360, 455, 580, cap="닉슨과 번스 · 1970.1.31", rot=0.02),
    lower("k", "경기 순환 연구의 권위자", 900, 720, size=42),
    lower("c", "컬럼비아대 경제학 교수", 900, 795, size=42),
], {"cue": {"k": "오르내림을", "c": "컬럼비아대"}})

put("c1_east", "전경 깊이", [
    depth("vk_whpo_burns_oath1970", ROOMD, [[0, [-0.2, 0, 1.0]], [8, [0.25, -0.1, 1.12]]], grade="grayscale(1) contrast(1.12) brightness(0.92)"),
    lower(0.3, "1970. 1. 31 · 백악관 이스트룸", 240, 210),
    lower("c", "아서 번스 연준 의장 취임 선서", 240, 290, color=LIGHT),
], {"cue": {"c": "의장으로"}}, bg=None)

TAP = dict(x=620, y=580, w=0.95, label="연준 = 돈의 수도꼭지")             # 이름표(-440·s)가 글자 안전 구역(y 170+) 안에 들게
put("c1_fed", "비유(수도꼭지)", [
    I("vk_tap", 0, open=[[0, 0.35], ["d", 1.0], ["u", 0.12], ["f", 0.55]], **TAP, **N),
    pr(0.2, "vk_fed_eccles_entrance", 1400, 300, 620, cap="연준 본부 · 워싱턴", rot=0.02),
    txt("d", "금리 ↓  돈 빌리기 쉬움", 1400, 640, size=50, color="#2f6b3a"),
    txt("u", "금리 ↑  돈 빌리기 어려움", 1400, 740, size=50, color=RED),
], {"cue": {"d": "내리면", "u": "올리면", "f": "수도꼭지인"}})

put("c1_applause", "문서(직독직해)", [
    pr(0.1, "vk_whpo_burns_nixon_podium1970", 430, 390, 580, cap="번스 취임식의 닉슨 · 1970.1.31", rot=-0.03),
    dual(0.2, 1250, 420, 900, [L("You see, Dr. Burns, that is a standing vote of appreciation", "번스 박사, 이 기립 박수는", 0.2),
                                L("in advance for lower interest rates and more money.", "낮은 금리와 더 많은 돈에 대한 미리 드리는 감사 표시입니다.", "m")],
         head="닉슨 · 번스 의장 취임식 (1970.1.31)"),
], {"cue": {"m": "낮은"}, "sfx": [{"type": "v_applause", "at": 0.1, "dur": 2.6, "gain": 0.35}]})

put("c1_indep", "근접", [
    ch("nixon", 520, 830, s=1.0, look=0.3, talk=[["i", 99]], bubbles=[
        say("나는 그의 독립성을 존중합니다", "i", en="I respect his independence.", out="h"),
        say("…독립적으로, 내 견해를 따라야 한다는 결론을", "h", en="I hope that independently he will conclude that my views are the ones that should be followed.")]),
    ch("burns", 1560, 760, s=0.6, look=-0.5, moods=[["h", "worry"]]),
], {"cue": {"i": "존중합니다", "h": "다만"}})

put("c1_count", "문서(회고록)", [
    page(0.1, 420, 500, 520, 560, "WITNESS TO POWER", "John Ehrlichman · 1982",
         ["“I know there's the myth", "of the autonomous Fed . . .”"], size=38),
    ch("nixon", 1500, 790, s=0.66, look=-0.3, talk=[["a", 99]], bubbles=[say("아서, 경기 침체를 막아 줄 거라 믿네", "a", en="I'm counting on you, Arthur, to keep us out of a recession.", side=-1)]),
], {"cue": {"a": "아서"}})

put("c1_need", "데이터(달력)", [
    flap(0, "1972.11", 640, 330, cw=120, label="다음 대통령 선거"),
    txt("c", "필요한 건 싼 돈", 640, 600, size=74, color=RED),
    txt("l", "= 낮은 금리", 640, 710, size=64),
    ch("nixon", 1500, 760, s=0.64, look=-0.3, bubbles=[think("선거 전에/돈을 풀어야", 0.5)]),
], {"cue": {"c": "싼", "l": "낮은"}})

put("c1_tape", "삽입(테이프)", [
    I("vk_tape", 0.1, x=960, y=420, w=900, play=[["r", 99]], label="백악관 집무실 녹음 · 미 국립문서보관소", **N),
], {"cue": {"r": "녹음하는"}, "sfx": [{"type": "v_tape", "cue": "r", "gain": 0.5}]}, bg="wood")

put("c1_meet", "데이터(셈)", [
    pr(0.1, "vk_whpo_nixon_burns_ehrlichman1970", 420, 520, 500, cap="닉슨·번스 집무실 · 1970.12", rot=-0.04),
    I("vk_tally", 0.1, x=1080, y=260, n=34, go="s", dur=2.4, label="1971년 하반기 닉슨 ↔ 번스 만남", size=0.85, **N),
    ch("nixon", 1330, 800, s=0.56, look=0.5, t=0.3),
    ch("burns", 1680, 800, s=0.56, look=-0.5, t=0.5),
], {"cue": {"s": "세어"}})

put("c1_aug", "TV", [
    room(lampX=1760),
    tv(0, 740, 400, 940, "vk_whpo_tv_cameras_0815_1971", on=0.2, label={"s": "1971.8.15 일요일 밤 · 대통령 연설", "t": 0.5}),
    ch("driver", 1480, 790, s=0.58, look=-0.7, mood="worry"),
    ch("shopper", 1720, 810, s=0.52, look=-0.7, t=0.4),
], bg="wood")

put("c1_freeze", "문서(직독직해)", [
    dual(0.1, 960, 300, 1400, [L("I am today ordering a freeze on all prices and wages", "오늘 저는 모든 물가와 임금을 얼리라고 명령합니다", 0.1),
                               L("throughout the United States for a period of 90 days.", "미국 전역에서, 90일 동안.", "d")], head="닉슨 TV 연설 (1971.8.15)"),
    pr(0.4, "vk_whpo_campdavid_meeting1971", 560, 660, 480, cap="캠프 데이비드 회의 · 1971.8", rot=-0.03),
    stamp("g", "금 창구 닫힘", 1380, 650, size=78),
], {"cue": {"d": "90일", "g": "창구도"}})

put("c1_pay", "분할", [
    dual(0.1, 960, 230, 1420, [L("Your paychecks were higher, but you were no better off.", "여러분의 월급은 올랐지만, 살림은 나아지지 않았습니다.", "w")]),
    obj("w", "envelope", 520, 560, s=0.7, text="월급 ↑"),
    I("vk_tags", 0.2, x=1400, y=520, size=0.9, item="milk",
      tags=[{"s": "값 ↑", "t": "e"}, {"s": "값 ↑", "t": "m"}, {"s": "또 ↑", "t": "c"}], **N),
    txt("e", "=", 960, 560, size=120, color=RED),
], {"cue": {"w": "월급은", "e": "물가가", "m": "먹어", "c": "치웠으니까요"}})

put("c1_call", "삽입(전화)", [
    obj(0.1, "phone", 520, 470, s=0.85, ring=True, label="1971.12.10 오후"),
    ch("burns", 1400, 770, s=0.7, look=-0.4, talk=[["b", 99]], bubbles=[say("재할인율을 4.5%로 내렸습니다", "r", en="we lowered the discount rate… got it down to 4.5 percent.", side=-1)]),
], {"cue": {"b": "전화를", "r": "내렸다고요"}, "sfx": [{"type": "v_phone", "at": 0.1, "dur": 1.8, "gain": 0.4}]}, bg="wood")

TAPE_GOOD = 0.45                                                   # 실제 녹음이 비트 시작 0.45초 뒤에 나옴 (_vk_script tape.at)
put("c1_good", "롱테이크(실제 녹음)", [
    I("vk_tape", 0, x=450, y=420, w=600, play=[[0.3, 6.2]], label="1971.12.10 닉슨·번스 통화 (실제 녹음)", **N),
    dual(0.2, 1270, 400, 900, [L("…to further economic expansion.", "(번스) …경기를 더 키우려고요.", TAPE_GOOD + 0.3),
                               L("Good, good, good.", "(닉슨) 좋아, 좋아, 좋아.", TAPE_GOOD + 3.4),
                               L("I want more aggressive steps taken by that committee", "(번스) 위원회가 더 세게 나가길 바란다고", "s")]),
], {"cue": {"s": "신호를"}}, bg="wood")

put("c1_kick", "근접", [
    ch("nixon", 560, 840, s=1.05, look=0.3, talk=[[0.6, 7.2], ["z", 99]], bubbles=[
        say("자네가 이끌 수 있어", 0.9, en="You can lead 'em. You can lead 'em.", out=4.4), say("엉덩이를 좀 걷어차 주게", 4.6, en="Just kick 'em in the rump a little.")]),
    I("vk_tape", 0, x=1470, y=400, w=520, play=[[0.3, 7.4]], label="실제 녹음 · 1971.12.10", **N),
    stamp("z", "대통령 → 중앙은행 의장", 1470, 660, size=50),
], {"cue": {"z": "의장에게"}}, bg="wood")

put("c1_shultz", "문서(직독직해)", [
    flap(0, "12.24", 420, 300, cw=62, label="1971"),
    obj(0.2, "phone", 420, 620, s=0.5),
    dual(0.2, 1210, 430, 1020, [L("…as far as my influence on him, that's what I'm really asking.", "번스한테 내 영향력은 갈 데까지 간 건가?", "i"),
                                L("Next time I'll just bring him in.", "다음엔 그냥 불러들이겠네.", "n")], head="닉슨 ↔ 슐츠 통화 (1971.12.24, 녹음)"),
], {"cue": {"i": "영향력은", "n": "불러들이겠네"}})

put("c1_april", "중간(집무실)", [
    raw("vk_whpo_nixon_burns_oval1970", grade="grayscale(1) brightness(0.42) blur(3px)", zoom=[1.05, 1.1]),
    ch("nixon", 560, 760, s=0.72, look=0.4, talk=[["a", 99]], bubbles=[
        say("4월 이후엔 뭘 하든 상관없네", "a", en="I really don't care what you do in April,", out="b"), say("하지만 지금부터 4월까지는…", "b", en="but between now and April…")]),
    ch("burns", 1400, 760, s=0.72, look=-0.4, moods=[["b", "worry"]]),
    stamp("e", "11월 선거", 1400, 220, size=64),
], {"cue": {"a": "상관없네", "b": "하지만", "e": "선거가"}}, bg=None, dark=True)

_P, _IX = line_pts(FF, "1969-07", "1972-12")
put("c1_ff", "롱테이크(선 그래프)", [
    txt(0.1, "연준 기준금리 (월평균)", 960, 190, size=48),
    I("gr_line", 0.1, x=930, y=490, w=1400, h=500, pts=_P, vmax=10, draw=[[0.2, 0.15], ["d", 1.0]], zoom=[[0, 1.15], ["d", 1.0]],
      marks=[{"i": _IX["1970-01"], "s": f"{FF['1970-01']:.2f}%", "sub": "1970.1", "t": 0.4},
             {"i": _IX["1972-02"], "s": f"{FF['1972-02']:.1f}%", "sub": "1972.2", "t": "d", "c": RED}], **N),
], {"cue": {"d": "내려왔습니다"}})

put("c1_win", "지도", [
    I("vk_states", 0.1, x=760, y=480, cell=80, go="w", dur=2.0, label="1972년 11월 대선", **N),
    ch("nixon", 1600, 770, s=0.6, look=-0.3, moods=[["w", "smug"]], arm=[["e", 99]]),
    num("e", "49 / 50", 1600, 270, size=150, color=RED),
], {"cue": {"w": "대선에서", "e": "49곳을"}})

# ================================================================ 2장 청구서
put("c2_bill", "삽입(봉투)", [
    obj(0.05, "envelope", 960, 420, s=1.1, rot=-0.05, sway=0.06),
    obj("n", "envelope", 470, 650, s=0.5, rot=0.14),
    obj("n", "envelope", 1470, 300, s=0.55, rot=-0.16, dt=0.25),
    obj("n", "envelope", 1560, 690, s=0.45, rot=0.08, dt=0.5),
], {"cue": {"n": "날아들기"}, "sfx": [{"type": "v_whoosh", "cue": "n", "gain": 0.4}]})

put("c2_cpi73", "데이터(계기판)", [
    pr(0.1, "vk_cpi_price_agent1971", 470, 420, 600, cap="물가 조사원 · 1971.9", rot=-0.03),
    gauge(0, 1180, 640, YOY["1973-12"], frm=YOY["1972-12"], go="y", r=300, label="미국 물가 상승률 (1년 전 대비)"),
    txt("y", "1972년 말 → 1973년 말", 1180, 800, size=40, color="#5a4a36"),
], {"cue": {"y": "1년"}})
assert (round(YOY["1972-12"], 1), round(YOY["1973-12"], 1)) == (3.4, 8.7)

put("c2_ff73", "초근접(숫자판)", [
    plate("vk_fed_boardroom", a=0.35),
    flap(0, f"{FF['1973-08']:.1f}%", 960, 420, frm=f" {FF['1972-02']:.1f}%", go="x", cw=190, label="연준 기준금리 · 1972.2 → 1973.8", color="#ffb341"),
    tag("x", "3배+", 1590, 720, w=320, h=150, size=80),
], {"cue": {"x": "세"}, "sfx": [{"type": "v_flap", "cue": "x", "dur": 1.4, "gain": 0.55}]}, bg="board")

put("c2_oil", "지도", [
    I("mint_map", 0, x=960, y=420, w=1700, h=860, bounds=[-100.0, 62.0, 0.0, 70.0], route=[[50.0, 26.5], [33.0, 32.0], [5.0, 37.0], [-35.0, 38.0], [-74.0, 40.0]],
      rt=[0.4, 2.6], cities=[{"lon": -77.04, "lat": 38.9, "name": "미국", "big": True, "dx": -24, "dy": -26, "align": "right"},
                             {"lon": 46.7, "lat": 24.7, "name": "중동 산유국", "big": True, "dx": -24, "dy": 44, "align": "right"}], **N),
    pr(0.6, "vk_tanker", 880, 640, 380, cap="유조선 부두", rot=0.03),
    stamp("c", "수출 중단", 1180, 300, size=80),
], {"cue": {"c": "끊었습니다"}}, bg="cream")

put("c2_oilp", "실사+숫자판", [
    raw("vk_pumpjack", grade="sepia(0.3) saturate(0.9) brightness(0.7)", zoom=[1.02, 1.08]),
    flap(0, "$11.65", 960, 420, frm=" $2.90", go="m", cw=170, label="석유 1배럴 값 · 1973.10 → 1974.1", color="#ffb341", labelColor=LIGHT),
    tag("x", "약 4배", 1560, 720, w=320, h=150, size=76),
], {"cue": {"m": "만에", "x": "네"}, "sfx": [{"type": "v_flap", "cue": "m", "dur": 1.4, "gain": 0.55}]}, bg=None, dark=True)
assert round(11.65 / 2.9, 1) == 4.0

put("c2_lines", "전경 깊이", [
    depth("vk_doc_gasstation_dawn1973", AERIAL, [[0, [0.2, 0.1, 1.0]], [6, [-0.25, -0.1, 1.14]]], focus=[[0, 0.4], [5, 0.9]], grade="saturate(0.95) contrast(1.05)"),
    pr("l", "vk_doc_lastcar_sorry1973", 1500, 600, 460, cap="포틀랜드 · 1973", rot=0.05, enter="drop"),
    lower(0.3, "주유소 앞 차 줄 · 1973.12", 240, 210),
], {"cue": {"l": "줄을"}}, bg=None)

put("c2_odd", "분할", [
    pr(0.1, "vk_doc_oddeven_a1974", 560, 380, 740, cap="‘짝수 번호만’ 주유소 · 오리건", rot=-0.03),
    pr(0.4, "vk_doc_oddeven_newspaper1974", 1150, 430, 360, rot=0.04),
    tag("e", "짝수 날", 1610, 300, w=360, h=170, size=72, sub="번호판 짝수", rot=-0.05),
    tag("o", "홀수 날", 1610, 560, w=360, h=170, size=72, sub="번호판 홀수", rot=0.04),
], {"cue": {"e": "짝수인", "o": "홀수인"}})

put("c2_cpi74", "초근접(계기판)", [
    gauge(0, 960, 670, YOY["1974-12"], frm=YOY["1973-12"], go="o", r=390, dur=1.8, label="미국 물가 상승률 · 1974년 12월"),
], {"cue": {"o": "물가는"}, "sfx": [{"type": "v_hit", "cue": "o", "at": 1.8, "gain": 0.5}]}, bg="wood")

put("c2_ford", "중간(걷기)", [
    ch("nixon", 400, 760, s=0.6, mood="worry", move=[[0, 0], [2.4, 0], [3.9, -700]]),
    stamp(0.4, "1974. 8 닉슨 사임", 1330, 330, size=72, out="f", odur=0.2),                       # 포드가 나오기 전 오른쪽이 비지 않게
    ch("ford", 560, 770, s=0.7, t="f", look=0.3, move=[[0, 560], [1.3, 0]]),
    pr("f", "vk_ford_win_speech1974", 1330, 300, 640, cap="포드 대통령 의회 연설 · 1974.10.8", rot=0.02),
    dual("p", 1290, 680, 1000, [L("our inflation, our public enemy number one", "우리의 인플레이션, 공공의 적 1호", "p")]),
], {"cue": {"f": "포드", "p": "공공의"}})

put("c2_win", "초근접(물건)", [
    prop(0.2, "win", 960, 400, ps=3.4),
    txt("w", "Whip Inflation Now", 960, 760, size=58),
], {"cue": {"w": "글자는"}})

_BADGES = [(330, 410), (560, 440), (800, 400), (1030, 430), (1260, 405), (440, 590), (680, 610), (910, 580), (1140, 600), (1370, 585), (290, 720), (1360, 730)]   # 위 상자(y<320)·아래 글 줄(x 460~1260, y>730) 피함
put("c2_win2", "전경(쏟아짐)", [
    *[prop("m", "win", x, y, ps=1.0, rot0=(i % 5 - 2) * 0.12, dt=i * 0.12, shine=False) for i, (x, y) in enumerate(_BADGES)],
    dual(0.1, 880, 230, 1100, [L("Whip Inflation Now", "인플레이션을 지금 당장 때려잡자", 0.1)]),
    ch("ford", 1620, 780, s=0.62, mood="smug", look=-0.4, hold="win"),
    txt("g", "그린스펀 회고: 배지 “수백만 개” 주문", 860, 790, size=44, plate="rgba(244,237,220,0.95)", z=4),   # 쏟아지는 배지 위에서도 읽히게
], {"cue": {"g": "그린스펀의", "m": "수백만"}})

put("c2_win3", "매치 컷", [
    prop(0, "win", 960, 400, ps=3.4, out="s", odur=0.3),
    stamp("s", "중단", 960, 400, size=150, rot=-0.12),
    txt("s", "1975년 3월", 960, 640, size=64),
    ch("ford", 1620, 780, s=0.6, moods=[["s", "worry"]], look=-0.4),
], {"cue": {"s": "운동은"}})

put("c2_stag", "전경 깊이", [
    depth("vk_welfare_line1975", BAND, [[0, [0.3, 0, 1.0]], [7, [-0.3, -0.1, 1.12]]], focus=[[0, 0.9], [6, 0.45]], grade="grayscale(1) contrast(1.1) brightness(0.62)"),
    lower(0.2, "볼티모어 복지사무소 앞 줄 · 1975.1", 240, 210),
    num(0.3, f"{_col('vk_unrate_m.csv', None)['1975-05']:.0f}%", 1500, 360, size=230),
    txt(0.3, "실업률 · 1975년 5월", 1500, 520, size=46, color=LIGHT),
    txt("s", "물가 ↑ + 일자리 ↓", 760, 680, size=62, color=LIGHT),
    txt("t", "= 스태그플레이션", 760, 780, size=58, color=GOLD),
], {"cue": {"s": "오르는데", "t": "스태그플레이션이었습니다"}}, bg=None, dark=True)

# ================================================================ 3장 습관이 된 물가
put("c3_habit", "삽입(가격표)", [
    I("vk_tags", 0, x=700, y=450, size=1.25, item="milk",
      tags=[{"s": "1975", "t": 0.2}, {"s": "1976", "t": 0.6}, {"s": "1977", "t": 1.0}, {"s": "1978", "t": "r"}, {"s": "내년?", "t": "n", "color": ORANGE}], **N),
    ch("shopper", 1460, 780, s=0.7, mood="worry", look=-0.4, bubbles=[think("내년에도/또 오르겠지", "n")]),
], {"cue": {"r": "오르자", "n": "내년에도"}})

put("c3_loop", "분할(맞물림)", [
    ch("builder", 330, 770, s=0.6, look=0.4, hold="bill", bubbles=[think("내년 물가만큼/미리 올려 주세요", 0.4)]),
    ch("driver", 1520, 770, s=0.6, look=-0.4, t="g", bubbles=[think("미리/값을 올리자", "g")]),
    txt(0.4, "임금 ↑", 1000, 300, size=66, color=RED),
    txt("g", "→ 값 ↑", 1000, 420, size=66, color=RED),
    txt("h", "→ 또 임금 ↑ → 또 값 ↑", 1000, 560, size=46),
    txt("h", "물가가 습관이 됨", 1000, 680, size=60, color=ORANGE),
], {"cue": {"g": "가게는", "h": "습관이"}})

put("c3_78", "중간(퇴장)", [
    ch("burns", 560, 760, s=0.66, look=-0.3, mood="worry", move=[[0, 0], [1.0, 0], [3.0, -900]]),
    stamp(0.3, "1978 퇴임", 560, 220, size=60),
    gauge(0, 1300, 650, YOY["1978-12"], go="n", r=300, dur=2.6, label="미국 물가 상승률 · 1978년 12월"),
], {"cue": {"n": "잡히지"}}, bg="board")
assert round(YOY["1978-12"]) == 9

put("c3_carter", "TV", [
    room(lampX=1760),
    tv(0, 720, 400, 920, "vk_gasline_1979a", on=0.2, grade="grayscale(1) contrast(1.1)", label={"s": "1979년 여름 · 주유소 줄", "t": 0.5}),
    txt(0.2, "1979. 7. 15", 1520, 220, size=62, color=LIGHT),
    ch("carter", 1520, 790, s=0.66, t="c", look=-0.4),
], {"cue": {"c": "카터"}}, bg="wood")

put("c3_crisis", "문서(직독직해)", [
    ch("carter", 330, 790, s=0.56, look=0.3, talk=[[0.2, 99]], mood="worry"),
    dual(0.1, 1160, 420, 1220, [L("It is a crisis of confidence.", "이것은 자신감의 위기입니다.", 0.1),
                                L("…deeper than gasoline lines or energy shortages,", "…주유소 줄이나 에너지 부족보다 깊고,", "g"),
                                L("deeper even than inflation or recession.", "인플레이션이나 불황보다도 더 깊습니다.", "i")], head="카터 대통령 TV 연설 (1979.7.15)"),
], {"cue": {"g": "주유소", "i": "인플레이션보다"}})

put("c3_dollar", "실사(옛 영상)", [
    raw("vk_sheet_flip", grade="grayscale(1) contrast(1.1) brightness(0.5)", zoom=[1.03, 1.1]),
    dual(0.2, 960, 430, 1400, [L("“sound as a dollar”", "‘달러처럼 튼튼하다’", "d"),
                               L("…until 10 years of inflation began to shrink our dollar and our savings.", "…10년 인플레이션이 우리 달러와 저축을 쪼그라뜨리기 전까지는.", "s")],
         head="카터 대통령 (1979.7.15)"),
], {"cue": {"d": "달러처럼", "s": "쪼그라뜨리기"}}, bg=None, dark=True)

put("c3_nom", "중간(인물+문서)", [
    ch("carter", 540, 770, s=0.68, look=0.4, arm=[[0.5, 99]]),
    card(0.1, 1320, 430, 780, 420, [{"s": "1979. 7. 25", "size": 40, "color": "#6b5a40"}, {"s": "새 연준 의장 후보", "size": 58},
                                    {"s": "이름: ■■■ ■■■", "t": "n", "size": 62, "color": RED}]),
], {"cue": {"n": "후보를"}})

put("c3_lance", "근접", [
    pr(0.1, "vk_carter_inflation_brief1977", 560, 300, 600, cap="카터 정부 경제팀 · 1977", rot=-0.02),
    card(0.3, 600, 715, 860, 250, [{"s": "측근 버트 랜스의 경고 (보도)", "size": 46, "color": "#6b5a40"}, {"s": "재선을 연준에 저당 잡힌다", "t": "w", "size": 64, "color": RED, "font": "hahm"}], lh=92),
    ch("carter", 1460, 840, s=1.0, look=-0.3, moods=[["w", "worry"]]),
], {"cue": {"w": "저당"}})

put("c3_swear", "문서(직독직해)", [
    plate("vk_fed_eccles_entrance", a=0.32),
    lower(0.2, "1979. 8. 6 · 새 연준 의장 선서식", 240, 200),
    dual(0.2, 960, 470, 1420, [L("he made it clear to me, and I instantly agreed,", "그는 분명히 말했고, 나는 바로 동의했습니다.", "a"),
                               L("that … we would honor the independence … of the Federal Reserve System.", "…연준의 독립을 지키자고.", "i")], head="카터 대통령 (1979.8.6)"),
], {"cue": {"i": "독립을", "a": "동의했습니다"}})

# ================================================================ 4장 볼커
put("c4_volcker", "걷기+인화", [
    ch("volcker", 620, 800, s=0.84, look=0.2, move=[[0, 1100], [1.8, 0]]),
    pr(0.4, "vk_volcker_senate1983", 1490, 360, 440, cap="폴 볼커 · 1983", rot=0.03),
    txt(0.3, "폴 볼커", 1030, 560, size=80, color=LIGHT),
    txt("k", "6피트 7인치 ≈ 2m", 1030, 660, size=50, color=GOLD),
], {"cue": {"k": "2미터의"}}, bg="navy")
assert round(79 * 2.54) == 201                                      # 6피트 7인치 = 79인치 ≈ 201cm (부고 기사)

def _MAPXY(lon, lat, x=960, y=420, w=1700, h=860, bounds=(-100.0, 40.0, 21.5, 70.5)):
    """mint_map 과 같은 투영 (paper_mint_sets.js) → 화면 좌표: 이름표를 따로 놓을 때."""
    L0, L1, B0, B1 = bounds
    cl = math.cos((B0 + B1) / 2 * math.pi / 180)
    k = w / ((L1 - L0) * cl)
    return round(x - w / 2 + (lon - L0) * cl * k), round(y - h / 2 + (B1 - lat) * k)


put("c4_belgrade", "지도", [
    I("mint_map", 0, x=960, y=420, w=1700, h=860, bounds=[-100.0, 40.0, 21.5, 70.5], route=[[-77.04, 38.9], [-40.0, 47.0], [-5.0, 47.5], [20.46, 44.79]],
      rt=[0.3, 2.4], cities=[{"lon": -77.04, "lat": 38.9, "big": True}, {"lon": 20.46, "lat": 44.79, "big": True}], **N),
    *[txt(t, s_, x, y + dy, size=sz, color="#1f2a26", plate="rgba(244,237,220,0.92)")                     # 해안선·국경 위에서도 읽히게 띠를 깐 이름표
      for (x, y), t, s_, dy, sz in [(_MAPXY(-77.04, 38.9), 0.4, "워싱턴", 64, 46), (_MAPXY(20.46, 44.79), 2.5, "베오그라드", 64, 46),
                                    (_MAPXY(20.46, 44.79), 2.7, "1979.9.30 IMF 총회", 124, 36)]],
    ch("burns", 1730, 790, s=0.5, t="b", look=-0.3, hold="mic"),
], {"cue": {"b": "번스가"}}, bg="navy")

put("c4_anguish", "문서(직독직해)", [
    page(0.1, 310, 440, 380, 600, "THE ANGUISH OF CENTRAL BANKING", "Arthur F. Burns",
         ["Per Jacobsson Lecture", "Belgrade, Yugoslavia", "September 30, 1979"], size=30, align="center"),
    dual(0.2, 1200, 430, 1110, [L("In this paradox lies the anguish of central banking.", "이 모순에 중앙은행의 고뇌가 있다.", 0.2),
                                L("…had the power to abort the inflation at its incipient stage", "(연준은) 인플레이션을 시작 단계에서 끊을 힘이 있었다", "f"),
                                L("fifteen years ago … and it has the power to end it today.", "15년 전에도. 그리고 지금도 끝낼 힘이 있다.", "n")], size=42, head="번스 강연 (1979.9.30)"),
], {"cue": {"f": "15년", "n": "지금도"}}, bg="navy")

put("c4_why", "근접", [
    ch("burns", 560, 840, s=1.0, look=0.3, mood="worry", talk=[["c", 99]],
       bubbles=[say("연준도 시대의 정치 흐름에 휩쓸렸다", "c", en="…caught up in the philosophic and political currents…")]),
    txt(0.1, "왜 하지 않았을까?", 1380, 640, size=86, color=GOLD),
], {"cue": {"c": "휩쓸렸기"}}, bg="navy")

put("c4_return", "전경 깊이+걷기", [
    depth("vk_fed_eccles_1937", BAND, [[0, [0.3, 0, 1.0]], [6, [-0.2, -0.1, 1.1]]], grade="grayscale(1) contrast(1.1) brightness(0.7)"),
    ch("volcker", 1300, 800, s=0.7, look=-0.2, move=[[0, -1000], [2.2, 0]]),
    txt(0.3, "1979년 10월 초 · 워싱턴", 760, 200, size=56, color=LIGHT),
], bg=None, dark=True)

put("c4_oct6", "TV", [
    room(lampX=1760, wall="#5a4a3a"),
    tv(0, 720, 400, 920, "vk_fed_eccles_entrance", on=0.2, grade="grayscale(0.5) brightness(0.62) contrast(1.1)", label={"s": "속보 · 연준 의장 기자회견", "t": "k"}),
    txt(0.2, "1979. 10. 6", 1530, 220, size=64, color=LIGHT),
    txt(0.4, "토요일 저녁", 1530, 310, size=52, color=LIGHT),
    ch("volcker", 1530, 800, s=0.52, look=-0.3, t="k", hold="mic"),
], {"cue": {"k": "기자회견을"}}, bg="wood")

put("c4_measure", "매치 컷(수도꼭지)", [
    I("vk_tap", 0, open=[[0, 0.85], ["j", 0.12]], **TAP, **N),
    txt(0.3, "1979. 10. 6 발표", 1150, 200, size=50, color=LIGHT),
    txt("j", "돈의 양 ↓ 조인다", 1150, 330, size=62, color=LIGHT),
    txt("m", "금리 = 시장에 맡긴다", 1150, 460, size=56, color=GOLD),
    stamp("m", "금리 고삐 풀림", 1150, 650, size=62),
    ch("volcker", 1650, 800, s=0.56, look=-0.4, hold="mic"),
], {"cue": {"j": "조이겠다", "m": "시장이"}}, bg="navy")

put("c4_hard", "근접", [
    tv(0, 520, 400, 640, "vk_fed_eccles_eagle", on=0.1, grade="grayscale(0.4) brightness(0.7)", stand=False),
    ch("volcker", 1400, 850, s=1.0, look=-0.3, talk=[["h", 99]], bubbles=[say("힘든 조정이 기다리고 있을지 모릅니다", "h", en="some difficult adjustments may lie ahead", side=-1)]),
], {"cue": {"h": "힘든"}}, bg="navy")

_P, _IX = line_pts(FF, "1979-01", "1981-12")
put("c4_ff", "롱테이크(선 그래프)", [
    txt(0.1, "연준 기준금리 (월평균)", 960, 190, size=48, color=LIGHT),
    I("gr_line", 0.1, x=930, y=490, w=1400, h=520, pts=_P, vmax=20, light=True, draw=[[0.2, 0.2], ["o", 0.82], ["o", 0.82]], zoom=[[0, 1.15], ["o", 1.0]],
      marks=[{"i": _IX["1979-08"], "s": f"{FF['1979-08']:.1f}%", "sub": "1979.8", "t": 0.4},
             {"i": _IX["1981-06"], "s": f"{FF['1981-06']:.1f}%", "sub": "1981.6", "t": "o", "c": RED}], **N),
], {"cue": {"o": "올랐습니다"}}, bg="navy")

PRIME = _col("vk_prime_m.csv", None)
PRIME_PEAK = 21.5                                                   # 연준 H.15 (1980.12.22 발표) 프라임 금리 최고 21.5% — 사실표 F92 (월평균 표는 20.35%)
assert PRIME["1980-12"] < PRIME_PEAK and max(PRIME.values()) < PRIME_PEAK
put("c4_prime", "초근접(숫자 쾅)", [
    txt(0.1, "1980년 12월 · 프라임 금리", 960, 200, size=50, color=LIGHT),
    num("p", f"{PRIME_PEAK}%", 960, 500, size=300, color="#ff5a4a"),
    txt(0.4, "은행이 대기업에 빌려주는 금리", 960, 720, size=48, color=LIGHT),
], {"cue": {"p": "찍었습니다"}, "sfx": [{"type": "m_stamp", "cue": "p", "gain": 0.6}]}, bg="navy")

put("c4_mort", "매치 컷(첫 장면)", [
    plate(HOUSE, a=0.38, grade="saturate(0.8) brightness(0.55) blur(2px)"),
    flap(0, f"{RATE81:.1f}%", go=0.3, **OPEN_FLAP),
    stamp("c", "처음 그 숫자", 1500, 720, size=60),
], {"cue": {"c": "처음에"}, "sfx": [{"type": "v_flap", "at": 0.3, "dur": 1.6, "gain": 0.6}]}, bg="navy")

put("c4_letters", "전경(편지 더미)", [
    ch("shopper", 470, 790, s=0.66, mood="worry", look=0.4, bubbles=[think("몇 년을 모았는데…/집은 포기", 0.4)]),
    obj(0.5, "letters", 1250, 560, s=0.95),
    obj("p", "envelope", 1000, 260, s=0.4, rot=-0.2, dt=0.3),
    obj("p", "envelope", 1560, 300, s=0.38, rot=0.18, dt=0.55),
], {"cue": {"p": "편지가"}, "sfx": [{"type": "v_whoosh", "cue": "p", "gain": 0.35}]}, bg="wood")

put("c4_2x4", "삽입(각목)", [
    plate("vk_doc_new_housing_orange1975", a=0.3),
    prop(0.2, "lumber", 961, 322, ps=2.6, rot0=1.07, sway=0),
    I("mint_scrawl", "m", mode="text", s="To: Mr. Paul Volcker", x=770, y=482, size=66),
    ch("builder", 420, 790, s=0.66, mood="worry", look=0.4, hold="lumber"),
    txt("m", "글을 적어 우편으로", 1140, 760, size=50),
], {"cue": {"m": "우편으로"}})

put("c4_coffin", "분할", [
    obj(0.1, "coffin", 450, 360, s=0.95),
    txt(0.3, "팔지 못한 차 열쇠", 450, 730, size=52),
    ch("driver", 900, 800, s=0.6, mood="worry", look=-0.4),                                         # 관을 보낸 자동차 딜러 (트랙터 전까지 오른쪽이 비지 않게)
    obj("f", "tractor", 1460, 370, s=0.95),
    txt("f", "연준 앞 트랙터", 1460, 730, size=52),
], {"cue": {"f": "농민들은"}})

put("c4_gun", "전경 깊이(어두움)", [
    depth("vk_fed_eccles_closeup", BAND, [[0, [0.2, 0, 1.0]], [8, [-0.2, -0.15, 1.14]]], focus=[[0, 0.5], [7, 0.95]], grade="grayscale(1) contrast(1.2) brightness(0.45)"),
    txt(0.3, "1981년 12월 (보도)", 960, 200, size=54, color=LIGHT),
    lower("a", "연준 이사들을 ‘체포’하겠다던 남자 → 경비원에게 붙잡힘", 240, 760, size=40),
], {"cue": {"a": "체포하겠다고"}}, bg=None, dark=True)

put("c4_unemp", "전경(사람 줄)", [
    txt(0.1, "1979년 8월", 380, 280, size=46, color=LIGHT),
    txt(0.1, f"{UE79 / 10:,.0f}만 명", 380, 360, size=60, color=LIGHT),
    I("gr_people", 0.1, x=1160, y=330, n=round(UE79 / 1000), go=0, gap=115, s=0.7, **N),
    txt("n", "1982년 12월", 380, 600, size=46, color=GOLD),
    txt("n", f"{UE82 / 10:,.0f}만 명", 380, 680, size=60, color=GOLD),
    I("gr_people", "n", x=1160, y=650, n=round(UE82 / 1000), go=0, gap=115, s=0.7, **N),
    txt(0.4, "사람 1명 = 100만 명", 1500, 815, size=38, color=LIGHT),
], {"cue": {"n": "1,205만"}}, bg="navy")
assert f"{UE82 / 10:,.0f}" == "1,205"

UNR = _col("vk_unrate_m.csv", None)
put("c4_un", "데이터(막대)", [
    plate("vk_auto_line", a=0.3),
    txt(0.1, "실업률", 960, 190, size=52, color=LIGHT),
    I("gr_bars", 0.1, x=960, y=520, w=1200, h=440, light=True, vmax=26, bars=[
        {"v": UNR["1982-12"], "label": "미국 전체 (1982.12)", "val": f"{UNR['1982-12']}%", "t": 0.2},
        {"v": 22, "label": "주택 건설업", "val": "22%", "t": "h", "c": RED}, {"v": 24, "label": "자동차 산업", "val": "24%", "t": "a", "c": RED}], **N),
], {"cue": {"h": "주택", "a": "자동차"}}, bg="navy")

CARTER80 = {"GA": 12, "HI": 4, "MD": 10, "MN": 10, "RI": 4, "WV": 6}     # 미 국립문서보관소 1980 선거인단 기록 (카터 49표 = 6개 주 + D.C. 3표)
assert sum(CARTER80.values()) + 3 == 49 and 50 - len(CARTER80) == 44
put("c4_carter", "지도(되풀이)", [
    I("vk_states", 0.1, x=990, y=470, cell=66, go=0.3, dur=2.4, loser=sorted(CARTER80), label="1980년 11월 대선", **N),
    ch("carter", 300, 830, s=0.8, look=0.3, moods=[["l", "worry"]]),
    ch("reagan", 1650, 780, s=0.62, t="r", look=-0.4, mood="smug"),
    stamp("l", "1980 대선 패배", 330, 250, size=58),
], {"cue": {"r": "레이건에게", "l": "졌습니다"}}, bg="navy")

put("c4_cpi83", "초근접(계기판)", [
    gauge(0, 960, 670, YOY["1983-07"], frm=YOY["1980-03"], go="d", r=390, dur=2.4, label="미국 물가 상승률 · 1980.3 → 1983.7"),
], {"cue": {"d": "상승률은"}}, bg="navy")

put("c4_1984", "전경 깊이", [
    depth("vk_reagan_oval1981", ROOMD, [[0, [-0.2, 0, 1.0]], [7, [0.2, -0.1, 1.1]]], grade="grayscale(0.3) contrast(1.06) brightness(0.72)"),
    lower(0.2, "레이건 대통령 · 1981", 240, 200),
    lower("m", "볼커 회고록 《Keeping At It》(2018)", 240, 270, color=LIGHT),
], {"cue": {"m": "회고록에"}}, bg=None, dark=True)

put("c4_order", "문서(직독직해)", [
    ch("reagan", 300, 800, s=0.52, look=0.3),
    dual(0.1, 1060, 420, 1360, [L("The president, who was seated, didn't say a word.", "대통령은 앉은 채 한마디도 하지 않았다.", 0.1),
                                L("“The president is ordering you not to raise interest rates before the election.”", "“대통령께서 선거 전엔 금리를 올리지 말라고 명령하십니다.”", "o")],
         head="볼커 회고록 (2018)"),
], {"cue": {"o": "명령하십니다"}}, bg="navy")

put("c4_walk", "걷기", [
    ch("volcker", 560, 800, s=0.62, look=0.5, move=[[0, 0], [1.2, 0], [9.0, 1000]]),
    dual(0.1, 1000, 260, 1400, [L("I walked out without saying a word.", "나는 한마디도 없이 걸어 나왔다.", 0.1),
                                L("…the president was clearly overstepping his authority…", "…대통령이 분명히 권한을 넘어선 것이었다.", "w")]),
], {"cue": {"w": "월권이라고"}}, bg="navy")

# ================================================================ 5장 답
put("c5_back", "매치 컷(질문 회수)", Q_ITEMS(), {"cue": {"w": "월급과", "d": "대출은", "q": "어떻게"}}, bg="now")

put("c5_short", "TV", [
    room(lampX=1760),
    tv(0, 700, 400, 920, "vk_doc_lasvegas_shopping1972", on=0.2, label={"s": "1972년", "t": 0.4}),
    txt(0.2, "당장은 ↑", 1530, 230, size=66, color=GOLD),
    txt("i", "대출 이자 ↓", 1530, 340, size=52, color=LIGHT),
    ch("nixon", 1530, 800, s=0.55, t="n", mood="smug", look=-0.4),
], {"cue": {"i": "이자가", "n": "닉슨처럼요"}}, bg="wood")

put("c5_dollar", "삽입(줄어드는 지폐)", [
    ch("shopper", 380, 820, s=0.66, look=0.4, moods=[["b", "worry"]]),
    I("vk_bill", 0.1, x=1080, y=430, w=900, to=0.401, go="b", dur=1.6, label="1970년 초의 100달러", label2="1982년 초엔 40달러어치", **N),
], {"cue": {"b": "1982년"}})

put("c5_wage", "데이터(막대)", [
    txt(0.1, "1970년 → 1982년 (몇 배로 올랐나)", 900, 190, size=46),
    I("gr_bars", 0.1, x=900, y=520, w=900, h=440, vmax=2.7, bars=[
        {"v": WAGE, "label": "시급", "val": f"{WAGE:.1f}배", "t": 0.2}, {"v": CPIX, "label": "물가", "val": f"{CPIX:.1f}배", "t": "p", "c": RED}], **N),
    ch("builder", 1620, 790, s=0.58, look=-0.4, hold="bill", moods=[["p", "worry"]]),
], {"cue": {"p": "물가가"}})

put("c5_echo", "매치 컷(TV 회수)", [
    room(lampX=1760),
    tv(0, 740, 400, 940, "vk_whpo_tv_cameras_0815_1971", on=0.1, label={"s": "1971.8.15 · Your paychecks were higher…", "t": "t"}),
    txt(0.1, "물가를 뺀 시급 1973 → 1982", 1560, 200, size=42, color=LIGHT),
    num("m", "−13.4%", 1560, 360, size=170, color="#ff6a50"),
    txt("t", "월급은 올랐지만,", 1560, 560, size=46, color=LIGHT),
    txt("t", "살림은 나아지지 않았다", 1560, 640, size=46, color=GOLD),
], {"cue": {"m": "낮았습니다", "t": "TV에서"}}, bg="wood")

put("c5_paid", "초근접(숫자 셋)", [
    plate("vk_welfare_line1975", a=0.3),
    obj(0.05, "envelope", 960, 390, s=0.8, rot=-0.04, text="청구서", out="a", odur=0.25),            # 2장 청구서 봉투 → 숫자 셋이 나오면 빠짐
    txt(0.1, "청구서를 갚은 값", 960, 190, size=52, color=LIGHT),
    num("a", f"{FF['1981-06']:.0f}%", 420, 430, size=165), txt(0.3, "기준금리", 420, 600, size=48, color=LIGHT),
    num("b", f"{RATE81:.1f}%", 960, 430, size=165, color=ORANGE), txt(0.5, "집 대출", 960, 600, size=48, color=LIGHT),
    num("c", f"{UE82 / 10:,.0f}만", 1500, 430, size=150, color="#ff5a4a"), txt(0.7, "실업자", 1500, 600, size=48, color=LIGHT),
], {"cue": {"a": "기준금리", "b": "집", "c": "실업자였습니다"},
    "sfx": [{"type": "m_stamp", "cue": c, "gain": 0.5} for c in ("a", "b", "c")]}, bg="navy")

put("c5_study", "문서(직독직해)", [
    page(0.1, 350, 440, 520, 640, "Political Pressure on the Fed", "Thomas Drechsel · 2026",
         ["I find that political pressure", "to ease monetary policy", "(i) increases the price level", "strongly and persistently,", "(ii) does not lead to positive", "effects on real economic activity"], size=32, tl=0.2),
    dual(0.2, 1210, 430, 1060, [L("increasing political pressure by half as much as Nixon, for six months,", "닉슨의 절반만큼, 6개월 동안 압력을 넣으면", "h"),
                                L("raises the price level by about 7% over the following decade.", "이후 10년 동안 물가 수준이 약 7% 오른다.", "p")]),
], {"cue": {"h": "절반만큼", "p": "7%쯤"}})

put("c5_scale", "삽입(저울)", [
    I("vk_scale", 0.1, x=960, y=470, w=700, l="번스", r="볼커", lsub="미룬 고통", rsub="몇 배로 치름", go="v", tilt=0.28, size=52, **N),
    ch("burns", 260, 800, s=0.5, look=0.4, mood="worry"),
    ch("volcker", 1680, 800, s=0.55, look=-0.4),
], {"cue": {"v": "볼커가"}})

put("c5_mast", "근접", [
    ch("volcker", 520, 850, s=1.0, look=0.3),
    dual(0.1, 1260, 400, 1000, [L("We were ‘lashed to the mast’ in pursuit of price stability.", "우리는 물가 안정을 위해 ‘돛대에 몸을 묶었다’.", "m")], head="볼커 회고록 (2018)"),
], {"cue": {"m": "돛대에"}}, bg="navy")

# ================================================================ 지금 + 열린 끝
put("e_east", "매치 컷(1970 → 2026)", [
    pr(0, "vk_whpo_burns_oath1970", 960, 460, 640, 420, cap="1970.1.31 · 번스 의장 취임", out="w", odur=0.2),
    pr("w", "vk_fed_warsh_portrait2026", 960, 460, 640, 420, cap="케빈 워시 연준 의장 (연준 공식 사진)", fy=0.3, dt=0.2),
    txt(0.2, "같은 백악관 이스트룸", 960, 180, size=50, color=LIGHT),
    lower("w", "2026. 5. 22 · 워시 의장 선서", 1150, 790, size=42),
], {"cue": {"w": "케빈"}}, bg="now")

put("e_trump", "문서(직독직해)", [
    pr(0.1, "vk_trump_official2025", 400, 420, 420, cap="트럼프 대통령 공식 사진"),
    dual(0.1, 1240, 420, 1000, [L("Don't look at me.", "나를 보지 마세요.", "l"), L("Don't look at anybody.", "아무도 보지 말고,", "a"),
                                L("Just do your own thing, and do a great job.", "당신 일을 하세요. 잘 해내세요.", "d")], head="워시 의장 선서식 (2026.5.22)"),
], {"cue": {"l": "보지", "a": "아무도", "d": "당신"}}, bg="now")

put("e_hike", "초근접(숫자판)", [
    plate("vk_press_run", a=0.25),
    flap(0, "4.00%", 960, 350, frm="3.75%", go="u", cw=180, label="연준 기준금리 상단 · 2026.9.16", color=BLUE, labelColor=LIGHT),
    dual("h", 960, 690, 1360, [L("The plain fact is that inflation is too high and has been for too long.", "분명한 사실은, 물가가 너무 높고 너무 오래 높았다는 것입니다.", "h")]),
], {"cue": {"u": "올렸습니다", "h": "너무"}, "sfx": [{"type": "v_flap", "cue": "u", "dur": 1.2, "gain": 0.5}]}, bg="now")

put("e_warsh", "중간(인화+직독직해)", [
    pr(0.1, "vk_fed_warsh_portrait2026", 330, 420, 380, 480, cap="워시 의장 (연준 공식 사진)", fy=0.3),
    dual(0.2, 1180, 400, 1160, [L("the least well off are the ones", "가장 어려운 사람들이", "s"),
                                L("who have the most to gain from stable prices.", "물가 안정으로 가장 덕을 봅니다.", "s"),
                                L("they're living off their paycheck", "월급으로 살아가는 사람들입니다.", "p"),
                                L("that comes every couple of weeks.", "2주마다 들어오는 월급이요.", "p")], size=42, head="워시 의장 기자회견 (2026.9.16)"),
], {"cue": {"s": "물가", "p": "2주마다"}}, bg="now")

put("e_pce", "분할", [
    gauge(0, 470, 640, 3.8, go=0.2, r=260, label="미국 물가 (PCE) · 2026.10"),
    I("vk_post", 0.2, x=1290, y=360, w=1000, size=40, head="트럼프 대통령 SNS 글 (보도 인용)",
      lines=["THERE IS NO REAL INFLATION,", "THERE IS DEFLATION.", "WE DON'T NEED A LITTLE RATE CUT,", "WE NEED A GIANT ONE"], hl=[0, 3], **N),
    txt("n", "진짜 인플레이션은 없다", 1290, 700, size=48, color=GOLD),
    txt("g", "거대한 금리 인하가 필요하다", 1290, 790, size=48, color=GOLD),
], {"cue": {"n": "진짜", "g": "거대한"}}, bg="now")

put("e_bok", "초근접(숫자판)", [
    flap(0, "3.25%", 960, 400, frm="3.00%", go="u", cw=190, label="한국은행 기준금리 · 2026.11", color=BLUE, labelColor=LIGHT),
    stamp("s", "올해 세 번째 인상", 1430, 720, size=58),
], {"cue": {"u": "올렸습니다", "s": "세"}, "sfx": [{"type": "v_flap", "cue": "u", "dur": 1.2, "gain": 0.5}]}, bg="now")

put("e_kloan", "중간(숫자+봉투)", [
    txt(0.1, "한국 은행 주택담보대출 평균 금리 · 2026.10", 760, 200, size=42, color=LIGHT),
    num(0.2, f"{KR_MORT:.2f}%", 760, 400, size=230),
    tag("h", "2012년 봄 이후", 760, 650, w=600, h=160, size=62, sub="가장 높음"),
    obj(0.3, "envelope", 1500, 470, s=0.7, text="대출"),
], {"cue": {"h": "높습니다"}}, bg="now")

put("e_calc", "삽입(계산 카드)", [
    card(0.1, 860, 430, 1100, 460, [{"s": "변동금리 대출 3억 원", "size": 56}, {"s": "금리 +0.25%포인트", "t": "r", "size": 56},
                                    {"s": f"1년 이자 +{300_000_000 * 25 // 10000 // 10000}만 원", "t": "y", "size": 80, "color": RED, "font": "hahm"}], lh=110),
    ch("builder", 1650, 790, s=0.55, look=-0.4, moods=[["y", "worry"]]),
], {"cue": {"r": "오를", "y": "늘어납니다"}}, bg="now")
assert 300_000_000 * 25 // 10000 // 10000 == 75

put("e_burns", "문서(직독직해)", [
    ch("burns", 420, 800, s=0.7, look=0.3, mood="worry"),
    dual(0.1, 1220, 420, 1080, [L("…their practical capacity for curbing an inflation", "…인플레이션을 억누를 (중앙은행의) 실제 힘은,", 0.1),
                                L("that is continually driven by political forces is very limited.", "정치가 계속 밀어붙이는 인플레이션 앞에서 아주 적다.", "l")],
         head="번스 〈중앙은행의 고뇌〉 (1979)"),
], {"cue": {"l": "아주"}}, bg="navy")

put("e_ask", "분할(두 인물)", [
    txt(0.2, "2026 연준 의장 케빈 워시", 960, 200, size=50, color=LIGHT),
    ch("burns", 470, 790, s=0.76, t="b", look=0.4),
    ch("volcker", 1450, 790, s=0.76, t="v", look=-0.4),
    pr(0.2, "vk_fed_warsh_portrait2026", 960, 480, 300, 380, fy=0.3),
    txt("v", "?", 1230, 380, size=200, color=GOLD),
], {"cue": {"b": "번스가", "v": "볼커가"}}, bg="now")

put("e_end", "매치 컷(첫 장면 회수)", [
    plate(HOUSE, a=0.38, grade="saturate(0.8) brightness(0.55) blur(2px)"),
    flap(0, f"{RATE81:.1f}%", go=0.2, **{**OPEN_FLAP, "label": "1981년 10월의 그 숫자"}),
    obj("d", "envelope", 1520, 690, s=0.5, text="대출 서류", rot=0.06),
    txt("y", "10년 뒤?", 420, 690, size=72, color=LIGHT),
], {"cue": {"d": "서류를", "y": "10년"}, "sfx": [{"type": "v_flap", "at": 0.2, "dur": 1.6, "gain": 0.6}]}, bg="navy")

# ================================================================ 모든 비트: 진짜 자료 판 · 공기층 · 시대 색
MEDIA = {"mint_raw", "mint_print", "gr_depth", "vk_tv", "mint_map"}
ERA_80 = {k for k in CAP if k.startswith("c4_")} | {"o_rate", "c5_paid", "c5_mast"}
ERA_NOW = {"o_calc", "o_now", "o_post", "o_q", "c5_back"} | {k for k in CAP if k.startswith("e_") and k != "e_end"}
OLD = ["vk_day_crowd", "vk_highway", "vk_commuters", "vk_street", "vk_carline", "vk_eltrain", "vk_meat_locker", "vk_day_traffic"]
MID = ["vk_capitol", "vk_steel", "vk_powerlines", "vk_employment", "vk_auto_line"]
NOW = ["vk_press_run", "vk_plates", "vk_sheet_flip"]
SMOKE = {"c1_1960", "c1_burns", "c1_april", "c1_call", "c3_78", "c4_volcker", "c4_why", "c4_hard", "c4_walk", "c5_mast", "c4_anguish", "e_burns"}
_n = {"o": 0, "m": 0, "n": 0}
for k in CAP:
    if k not in VIS:
        continue
    its = VIS[k]["vis"]["items"]
    if not any(it.get("type") in MEDIA for it in its):                 # 진짜 자료가 없던 장면 → 시대에 맞는 옛 영상을 옅게
        pool, key = (NOW, "n") if k in ERA_NOW else (MID, "m") if k in ERA_80 else (OLD, "o")
        its.insert(1, plate(pool[_n[key] % len(pool)], a=0.22))
        _n[key] += 1
    kind = "now" if k in ERA_NOW else "smoke" if k in SMOKE else "lamp"
    its.append(I("vk_air", 0, **CEN, kind=kind, n=60, seed=zlib.crc32(k.encode()) % 97, z=5, depth=0.5, **N))
    its.append(I("vk_grade", 0, **CEN, era="now" if k in ERA_NOW else "80" if k in ERA_80 else "70", z=9, depth=0, **N))

# ================================================================ 샷 설계표 검사: 같은 종류가 잇달아 나오지 않음
_KEYS = [kw["k"] for _, _, kw in S]
_kind = lambda s: s.split("(")[0].split("+")[0]                       # noqa: E731
for a, b in zip(_KEYS, _KEYS[1:]):
    if a in SHOT and b in SHOT:
        assert _kind(SHOT[a]) != _kind(SHOT[b]), ("같은 샷 종류가 잇달아 나옴", a, b, SHOT[a], SHOT[b])

# ================================================================ 음악 (mood seventies 구간 — 같은 분위기 3분 넘게 금지) · 장소 소리 · 강조
MUSN = {"o_rate": "oil", "o_now": "now", "o_plan": "soul", "c1_tape": "stop", "c1_meet": "funk", "c1_good": "stop", "c1_shultz": "funk", "c1_ff": "win",
        "c2_bill": "oil", "c2_cpi74": "stop", "c2_ford": "win", "c2_stag": "slump", "c3_carter": "pain", "c4_volcker": "volcker", "c4_letters": "pain",
        "c4_cpi83": "soul", "c4_1984": "oil", "c5_back": "answer", "e_east": "now", "e_ask": "stop", "e_end": "outro"}
AMB = {"o_plan": ("tvroom", 0.12), "c1_east": ("hall", 0.14), "c1_applause": ("hall", 0.16), "c1_aug": ("tvroom", 0.14), "c1_win": ("crowd", 0.1),
       "c2_lines": ("gasline", 0.16), "c2_odd": ("gasline", 0.12), "c2_oilp": ("traffic", 0.1), "c2_stag": ("crowd", 0.1), "c3_carter": ("tvroom", 0.14),
       "c3_swear": ("hall", 0.12), "c4_oct6": ("newsroom", 0.12), "c4_gun": ("hall", 0.1), "c4_unemp": ("crowd", 0.1), "c4_return": ("traffic", 0.1),
       "c5_short": ("tvroom", 0.12), "c5_echo": ("tvroom", 0.12), "e_east": ("hall", 0.12), "o_post": ("newsroom", 0.1)}
HOOKS = {"c1_tape", "c2_oil", "c4_volcker", "c4_measure", "c4_mort", "c5_paid", "e_east"}


# 완성 mp4 검사(0.25초 사이 평균 밝기 차 2.4 미만이 2초+ = '멈춤')에 잡힌 비트 (2026-12-08 1판, 렌더 전 검사는 통과):
# 공기층(먼지·흔들리는 빛줄기, 화면 가득 = 960·440) + 카메라 다가감 5% → 9%. 크림 바탕(c1_fed)은 먼지가 안 보이므로 카메라만.
STILL_FIX = ["o_rate", "o_calc", "o_post", "c1_fed", "c4_cpi83", "e_east", "e_calc", "e_end"]
for _i, _k in enumerate(STILL_FIX):
    _v = VIS[_k]["vis"]
    _v["drift"] = 0.09
    if _v.get("dark"):
        _v["items"].append(I("gr_air", 0, x=960, y=440, kind="dust", n=110, beam=0.9, seed=31 + _i, z=5, depth=0.5, **N))

# 2차 (끼워 넣은 뒤 mp4 검사에서 아직 1.4~2.3): 흰 테 사진만 있던 e_east 는 옅은 실제 영상(지폐 인쇄)을 깔고,
# 12초짜리 e_end 는 배경 사진만 더 크게 다가감(1.03→1.1 은 12초에 너무 느림 → 1.0→1.22). 글자 자리는 그대로.
VIS["e_east"]["vis"]["items"].insert(0, plate("vk_sheet_flip", a=0.22))
for _it in VIS["e_end"]["vis"]["items"]:
    if _it.get("type") == "mint_raw":
        _it["zoom"] = [1.0, 1.22]
VIS["e_end"]["vis"]["items"].insert(0, plate("vk_commuters", a=0.24))   # 사진 다가감은 끝으로 갈수록 느려짐 → 목소리가 끝난 뒤 4초도 움직이게 출근길 옛 영상을 밑에
