"""오픈AI 편 화면 h3 (대본 v2.1, 2026-11-11) — 4장 '돈과 닷새' · 5장 '더 큰 계단' (pos 59~109, k 53 ~ 161).
안내 = scratchpad/p2/brief_v2vis.md · 담당 목록 = scratchpad/p2/v2vis_h3.md. 공통 조각 = _oa_nx.py · 구간 조각 = paper_noir_g3·g4·g5.js (그대로 부름)
· 이 구간 전용 조각 = web/scenes/paper_noir_h3.js (nxh3_…). 사실·숫자·날짜는 자막·화면 메모·사실표(scratchpad/openai/facts.csv)와 같음.

흐름 (같은 자리에서 이어지는 모티프)
- 4장 표지 → 머스크(실사)가 분필 회의 탁자에서 빠져나감 → 소장 18쪽(실제 문서) '4,400만 달러' 형광펜 → 저금통 vs 해마다 10배 솟는 계산 곡선
- 닷새: 같은 자리(화면 위 띠)의 달력 다섯 칸이 95(빈 칸, 카메라가 다가가 있음) → 96(17 금 붉게, 카메라가 물러남) → 98 → 102·103(20 월 금빛)
  → 105(21 화 금빛 + '닷새' 괄호) → 109(긴 시간 줄 끝의 작은 달력) → 111(주춧돌 금 사이에서 터짐)으로 이어짐
- 실사: 2023 상원(올트먼 → 블루먼솔 개회, 겹쳐 바뀜) · 2024 토너·손더스 · 2026 홀리(한 장면, 번쩍임 없음) · 위성(NAIP) · 소장 3·18쪽
- 5장: 별자리 계단 → 칩 계단 '덜' → 보석 다듬기 → 스위치 → 손잡이 → 빛 계단 5,300만 배 → 눈금판 '임계' → 에이전트 → 산(안개) → 판돈 → 안개 속 직선
끊김 금지: 큰 그림·실사의 페이드인 0.3초 이상(대부분 0.6~0.9초), 번쩍임 없음(실사 seq 몽타주 안 씀), 전환은 dissolve·black·cut·zoom 만.
"""
import math
import re

from ._kit import I
from ._oa import V, num
from ._oa_nx import cine, const, dicon, dpath, flow, orb, plane, qmark, rain, space, trace
from ._oa_vis_g3 import G
from ._oa_vis_g4 import (_A0, _A1, _GPT, _H, _H5, _LINE, _MS, _NEXT, _OA, _RING, _ST, ALT, ALT_AT, BRO, BRO_AT, CEO, MSX, OA_SIGN, OAX, OAY, box,
                         circ, coin, coins, doc, gears, glass, hang2, hq, pmorph, route, slab, stair, still)
from ._oa_vis_g4 import _NIGHT as NIGHT
from ._oa_vis_g4 import clock as clock4
from ._oa_vis_g4 import face as medal
from ._oa_vis_g5 import _PATH, _RIDGE, dashes, nx
from ._oa_vis_mj import label, src, word

LIGHT, GOLDT, REDT, GRAYT = "#f3efe6", "#e8c75a", "#d0655b", "#a7a296"
CAPT = "#d9d3c4"                                   # 실사 위 이름표 (밝은 회색)
TEAL = "#7fb3c8"

ROBBIE = "Photo: Robbie Shade, CC BY 2.0"
COURT = "법원 기록: Musk v. Altman, N.D. Cal. 4:24-cv-04722 (공개 기록)"
SEN23 = "영상: 미국 상원 법사위원회 (2023.5.16)"
SEN24 = "영상: 미국 상원 법사위원회 (2024.9.17)"
SEN26 = "영상: 미국 상원 국토안보위 소위 (2026.9.30)"
TC = "Photo: Village Global (Flickr), CC BY 2.0"
JUR = "Photo: Steve Jurvetson, CC BY 2.0"
SIM = "Image: The Simulation #361, CC BY 3.0"
SWX = "Photo: SWinxy, CC BY 4.0"
LOC = "Photo: Carol M. Highsmith, Library of Congress (퍼블릭 도메인)"
EPOCH = "자료: Epoch AI (CC BY 4.0) — 학습 계산 추정"
NAIP = "항공사진: USDA NAIP 2022 (퍼블릭 도메인)"
GTX = "Photo: Fritzchens Fritz (GTX 580), CC0"

MUSK_F = {"fx": 0.552, "fy": 0.478}               # 2015 'AI와 존재적 위험' 토론 사진의 머스크 얼굴 (사진 안 비율)
ILYA = {"zoom": (2.8, 2.95), "fx": 0.597, "fy": 0.645}
ILYA_F = {"zoom": 11.0, "fx": 0.595, "fy": 0.62}

VIS = {}

# ---- 맞춤 조각의 cue 점검 (엔진은 t·out 만 검사하고, 조각 속 모르는 cue 는 0초로 처리함)
_SKIP = {"type", "s", "label", "img", "clip", "icon", "font", "color", "align", "grade", "ring", "name", "text", "sub", "caption", "tag", "tagTop",
         "zones", "in", "outIn", "items", "lines", "days", "rgb", "side", "color2", "col", "uq", "rq"}
_TOKENS = {"red", "gold", "pass", "ring", "ivory", "light", "solid", "empty", "ghost", "end", "none", "fade", "wipe", "pop", "fly", "poof"}
_ID = re.compile(r"[a-z][a-z0-9_]*")


def _strs(v):
    if isinstance(v, str):
        yield v
    elif isinstance(v, (list, tuple)):
        for x in v:
            yield from _strs(x)


def put(k, items, kw=None, **vk):
    kw = kw or {}
    cue = kw.get("cue") or {}
    for it in items:
        for key, v in it.items():
            if key in _SKIP:
                continue
            for s in _strs(v):
                if _ID.fullmatch(s) and s not in _TOKENS:
                    assert s in cue, f"h3 k={k}: 조각 {it.get('type')}.{key} 의 cue '{s}' 가 cue={{…}} 에 없음 ({sorted(cue)})"
    for c in kw.get("cam") or []:
        assert not isinstance(c[0], str) or c[0] in cue, f"h3 k={k}: cam cue '{c[0]}' 없음"
    assert kw.get("hook_cue") is None or kw["hook_cue"] in cue, f"h3 k={k}: hook_cue 없음"
    VIS[k] = {"vis": V(items, **vk), "kw": kw}


def H3(name, t=0, **kw):
    """이 구간 전용 조각 (web/scenes/paper_noir_h3.js 의 nxh3_<name>)."""
    return I("nxh3_" + name, t, **{"in": "none", **kw})


def fixed(it):
    it["depth"] = 0
    return it


# 닷새 달력 띠 (모든 닷새 장면에서 같은 자리: 화면 위 가운데)
CALX, CALY = 960, 88


def cal(t=0, marks=(), **kw):
    return H3("cal", t, x=CALX, y=CALY, marks=[list(m) for m in marks], **kw)


# ===================================================================================================== 4장 · 돈과 닷새
# 53 — 4장 표지(우주, '직선이'에 카플란 팀의 금빛 직선이 그어짐) → 2018.2: 머스크(실사) · 분필 회의 탁자 한 자리에 그의 얼굴 → '떠났습니다'에 자리를 빠져나감
_SEATS53 = [[-90, "solid"], [-35, "solid"], [35, "solid"], [90, "solid"], [145, "solid"], [215, "solid"]]
put(53, [
    space(0, seed=53, drift=4, a=0.9),
    label(0.1, "4장", 960, 250, size=64, color=GRAYT, out=3.2, odur=0.5),
    word(0.3, "돈과 닷새", 960, 380, size=124, color="#ffffff", out=3.2, odur=0.5),
    dpath("line", [[(560, 650), (1360, 540)]], draw=0.9, width=5, color=GOLDT, out=3.2, odur=0.5),
    *[I("text", "line", s="●", x=round(560 + 800 * u), y=round(650 - 110 * u), size=24, font="sans", color=GOLDT, dt=round(0.12 * i, 2), enter="fade",
        out=3.2, odur=0.5) for i, u in enumerate((0.0, 0.2, 0.4, 0.6, 0.8, 1.0))],
    label("line", "카플란 팀의 직선 · 2020", 960, 720, size=40, color=GRAYT, out=3.2, odur=0.5),
    cine("y18", 560, 450, 900, 820, img="musk", zoom=(1.85, 1.95), feather=0.18, fin=0.8, **MUSK_F),
    I("circle", "musk", x=560, y=450, rx=72, ry=90, color=REDT, width=5, out="left", odur=0.4),
    label("musk", "일론 머스크 · 2015년 사진", 560, 815, size=40, color=CAPT),
    word("y18", "2018.2", 1420, 140, size=96, color=GOLDT),
    H3("table", "board", x=1420, y=520, rx=250, ry=80, draw=0.9, seats=[[a, s, "left" if a == -35 else None] for a, s in _SEATS53]),
    label("board", "이사회", 1420, 528, size=48, color=LIGHT),
    medal("board", "musk", 1420 + round(320 * math.cos(math.radians(-35))), 520 + round(140 * math.sin(math.radians(-35))), r=50, zoom=11.0,
          to=[2000, 260], mv="left", md=1.3, bend=40, fade1=1.0, **MUSK_F),
    label("left", "이사회를 떠남", 1420, 760, size=56, color=REDT),
    src("y18", ROBBIE),
], {"cue": {"line": "직선이", "y18": "2018년", "musk": "머스크가", "board": "이사회를", "left": "떠났습니다."}, "hero": True}, trans="black")

# 432 — 소장 18쪽(실제 문서): '4,400만'에 그 문장에 금빛 형광펜 → '하지만'에 분필 그래프: 저금통(기부금 선) ↔ 해마다 10배로 솟아 선을 넘는 계산
put(432, [
    H3("page", 0, x=640, y=440, w=980, h=860, img="h3_court_p18", zoom=(1.08, 1.25), fx=0.53, fy=0.47, kb=5, fin=0.8,
       hl=[[0.165, 0.468, 0.905, 0.494, "m44", "gold", 0.9]], out="but", odur=0.6),
    label(0.3, "머스크 측 소장 18쪽 · 2024.8.5", 1480, 130, size=36, color=CAPT, out="but", odur=0.6),
    label("side", "머스크 측 주장", 1500, 240, size=48, color=REDT, out="but", odur=0.6),
    label("five", "처음 5년 동안 낸 돈", 1500, 320, size=46, color=LIGHT, out="but", odur=0.6),
    num("m44", 4400, 1500, 460, size=120, color=GOLDT, suf="만 달러+", v0=0, roll=0.9, out="but", odur=0.6),
    label("m44", "“more than $44 million”", 1500, 560, size=32, color=GRAYT, dt=0.6, out="but", odur=0.6),
    src(0, COURT, out="but"),
    H3("race", "but", x=640, y=740, w=980, h=600, yrs=4, lvl=0.16, ax=0.0, pig=0.3, comp="comp", cdur=3.0, gap="hard"),
    label("comp", "학습 계산 · 1년에 10배", 1300, 150, size=46, color=LIGHT),
    label("don", "기부금", 1500, 620, size=50, color=GOLDT),
    word("hard", "따라가기 어려웠다", 1080, 300, size=66, color=REDT),
], {"cue": {"side": "측은", "five": "5년", "m44": "4,400만", "but": "하지만", "comp": "계산이", "don": "기부금만으로", "hard": "어려웠습니다."}, "hero": True,
    "hook_cue": "m44"}, trans="dissolve")

# 54 — (청사진) 비영리 집 아래 관 → '계산과'·'인재에' 칩과 사람이 들어오는 새 그릇 '이익 상한 회사'(붉은 상한선) → '마이크로소프트가' 오른쪽 관으로 금빛이 쏟아짐
_HOUSE = [[[760, 300], [760, 190], [960, 100], [1160, 190], [1160, 300], [760, 300]]]
put(54, [
    dpath(0, _HOUSE, draw=0.8, width=4, color="#d6e2ec"),
    label(0.4, "비영리 오픈AI", 960, 262, size=44, color=LIGHT),
    word(0.1, "2019.3", 470, 180, size=86, color=GOLDT),
    dpath("oa", [[[960, 300], [960, 430]]], draw=0.5, width=4, color="#d6e2ec"),
    dicon("comp", "oa_chip", 420, 470, s=0.55, draw=0.5),
    label("comp", "계산", 420, 580, size=44, color=LIGHT),
    dicon("tal", "person", 610, 470, s=0.6, draw=0.5),
    label("tal", "인재", 610, 580, size=44, color=LIGHT),
    flow("fast", 470, 520, 760, 640, n=40, speed=0.6, bend=0.1),
    I("nxg2_vessel", "cap", x=960, y=780, w=380, h=330, cap=0.74, fill=0.4, fdur=1.2, draw=0.7, **{"in": "none"}),
    word("cap", "이익 상한 회사", 430, 720, size=66, color=REDT),
    label("cap", "상한", 1235, 552, size=44, color=REDT, dt=0.5),
    dpath("ms", [[[1920, 400], [1240, 400], [1240, 470], [1090, 470]]], draw=0.8, width=4, color="#d6e2ec"),
    label("ms", "마이크로소프트 · 2019.7", 1560, 330, size=42, color=LIGHT),
    flow("bil", 1700, 400, 1040, 560, n=80, speed=0.55, bend=0.05, w=26),
    num("bil", 10, 1560, 560, size=100, suf="억 달러", color=GOLDT, v0=0, roll=0.8),
    label("inv", "투자", 1560, 660, size=46, color=GRAYT),
], {"cue": {"oa": "오픈AI는", "comp": "계산과", "tal": "인재에", "fast": "빠르게", "cap": "*이익", "ms": "마이크로소프트가", "bil": "10억", "inv": "투자했습니다."}},
    bg="blueprint", trans="dissolve")

# 85 — (우주) 첫 부분의 휴대폰이 이번엔 대화: 내 말 → 답이 낱말 하나씩, '세상에'에 휴대폰에서 금빛 고리가 퍼져 나감 → '챗GPT'
put(85, [
    space(0, seed=85, drift=4),
    orb(0.2, 700, 440, r=120, a=0.6),
    G("chat", 0.2, x=700, y=440, w=400, user="d", reply="talk", per=0.3, fs=34),
    word(0.3, "2022.11.30", 1390, 250, size=96, color=LIGHT),
    label("talk", "대화하는 모델 하나", 1390, 360, size=46, color=GRAYT),
    H3("pulse", "world", x=700, y=440, at=0.0, n=4, r0=240, r1=1100, dur=2.2, every=0.45),
    flow("world", 900, 420, 1880, 560, n=70, speed=0.45, bend=0.12, w=60),
    word("chat", "챗GPT", 1390, 560, size=150, color=GOLDT),
], {"cue": {"d": "2022년", "talk": "대화하는", "world": "세상에", "chat": "챗GPT였습니다."}, "hook_cue": "chat", "amb": ("room", 0.12)}, trans="dissolve")

# 86 — (NASA 밤 지구) 닷새 동안 말풍선 불빛이 번지고 '100만 명' → '이듬해'에 지구가 물러나고 청사진 관: 2019년 가는 관 아래 2023.1 굵은 관, '100억'(보도)
put(86, [
    cine(0, 960, 440, 1920, 880, clip="nasa_asia", zoom=(1.0, 1.08), feather=0.05, leak=False, grade="brightness(1.25) contrast(1.15) saturate(1.05)",
         out="jan", odur=0.9),
    G("sparks", 0, cx=960, cy=440, R=400, t0=0.2, t1="mil", n=340, days=[330, 220, 56], dStart=0.1, dEnd="mil", out="jan", odur=0.9),
    label(0.1, "공개 닷새 만에", 330, 320, size=46, color=LIGHT, out="jan", odur=0.6),
    num("mil", 100, 330, 440, size=118, color=GOLDT, suf="만 명", v0=0, roll=0.6, out="jan", odur=0.6),
    src(0, "영상: NASA Scientific Visualization Studio", out="jan"),
    G("pipe", "jan", ext="ms", more="more", ten="ten"),
    word("jan", "마이크로소프트", 330, 205, size=54, color=LIGHT),
    word("jan", "오픈AI", 1590, 205, size=54, color=LIGHT),
    label("jan", "2019.7 · 10억 달러", 960, 290, size=36, color=GRAYT),
    label("ms", "2023.1 · 협력을 늘림", 960, 675, size=44, color=LIGHT),
    label("more", "수십억 달러", 960, 470, size=48, color=LIGHT, out="ten", odur=0.3),
    num("ten", 100, 960, 470, size=96, color=GOLDT, suf="억 달러", v0=10, roll=0.8),
    label("bodo", "보도에 따르면", 960, 770, size=40, color=GRAYT),
], {"cue": {"mil": "100만", "jan": "이듬해", "ms": "마이크로소프트는", "more": "수십억", "bodo": "보도에", "ten": "100억"}}, trans="dissolve")

# 88 — 2023.5.16 상원(실사 화면 가득, 얼굴은 알맞은 크기): 올트먼 → '그날'에 겹쳐 블루먼솔 개회 → '목소리를' 금빛 소리 물결 → 'AI가' 붉은 각진 물결
put(88, [
    cine(0, 960, 440, 1920, 880, clip="sen23_altman", zoom=(1.0, 1.05), fx=0.5, fy=0.3, feather=0.08, letterbox=True, fin=0.8, out="that", odur=0.9),
    label(0.3, "2023.5.16 · 미국 상원 법사위원회", 480, 110, size=38, color=CAPT, out="that", odur=0.6),
    I("shade", "first", side="bottom", a=0.5, span=0.3, out="that", odur=0.6),
    label("alt", "샘 올트먼", 400, 770, size=44, color=LIGHT, out="that", odur=0.6),
    word("first", "첫 상원 청문회", 1500, 770, size=72, color=LIGHT, out="that", odur=0.6),
    cine("that", 960, 440, 1920, 880, clip="sen23_open", zoom=(1.0, 1.05), fx=0.5, fy=0.1, feather=0.08, letterbox=True, fin=0.9),
    label("chair", "리처드 블루먼솔 · 소위원장 · 개회사", 520, 110, size=38, color=CAPT),
    I("shade", "voice", side="bottom", a=0.6, span=0.38),
    G("wave", "voice", x=960, y=650, w=1500, A=58, on=0.0, ai="ai"),
    word("ai", "AI가 복제한 목소리", 960, 790, size=66, color=REDT),
    src(0, SEN23),
], {"cue": {"alt": "올트먼은", "first": "처음으로", "that": "그날", "chair": "위원장의", "voice": "목소리를", "ai": "AI가"}, "hero": True,
    "hook_cue": "first", "amb": ("room", 0.14)}, trans="dissolve")

# 91 — 올트먼(실사): '잘못될'에 인용 → '두려운'에 정지 화면이 분필 선 그림으로 바뀌고 물결이 이 분야 → 이 산업 → 세상(지구)으로 퍼져 붉게 번짐
put(91, [
    cine(0, 960, 440, 1920, 880, clip="sen23_altman2", zoom=(1.0, 1.08), fx=0.35, fy=0.2, kb=5, feather=0.08, letterbox=True, fin=0.6, out="fear", odur=0.8),
    I("shade", 0, side="left", a=0.62, span=0.45, out="fear", odur=0.6),
    label(0.3, "샘 올트먼 · 2023.5.16 상원", 410, 120, size=38, color=CAPT, out="fear", odur=0.6),
    label("wrong", "“if this technology goes wrong,", 470, 545, size=34, color=CAPT, out="fear", odur=0.6),
    label("wrong", "it can go quite wrong”", 470, 595, size=34, color=CAPT, dt=0.2, out="fear", odur=0.6),
    word("wrong", "상당히 잘못될 수 있다", 470, 695, size=64, color=REDT, out="fear", odur=0.6),
    trace("fear", 400, 430, 640, 600, img="st_sen23_altman2", at=0.7, dur=1.1, zoom=(1.35, 1.42), fx=0.47, fy=0.3),
    G("rings", "fear", ox=400, oy=330, rs=[[460, "field"], [620, "ind"], [880, "world"]], gx=1520, gy=430, gr=240, world="world", harm="harm"),
    label("fear", "가장 두려운 것은", 400, 100, size=44, color=GRAYT),
    label("field", "이 분야", 870, 560, size=46, color=LIGHT),
    label("ind", "이 산업", 1010, 650, size=46, color=LIGHT),
    label("world", "세상", 1520, 165, size=50, color=LIGHT),
    word("harm", "큰 해", 1520, 770, size=80, color=REDT),
    label("harm", "“significant harm to the world”", 1520, 95, size=30, color=GRAYT, dt=0.5),
    src(0, SEN23),
], {"cue": {"wrong": "잘못될", "fear": "두려운", "field": "분야와", "ind": "산업이", "world": "세상에", "harm": "해를"}, "hero": True,
    "amb": ("room", 0.12)}, trans="dissolve")

# 94 — (청사진) 데브데이 무대: 화면에 '주간 1억 명', 객석 불빛 → '세계가'에 무대가 물러나고 지금까지의 사건이 빛나는 계단, 사람이 꼭대기로 · 사방의 조명 · '높은'에 금빛
_ST94 = [[240, 720], [540, 612], [840, 504], [1140, 396], [1440, 288]]
_STL94 = ["2022.11.30 · 챗GPT", "닷새 · 100만 명", "2023.1 · 100억 달러", "2023.5.16 · 상원", "2023.11.6 · 주간 1억 명"]
put(94, [
    G("stage", 0, lit="dev", crowd=0.6, scr=[["OpenAI DevDay", "dev", "light", 70], ["주간 1억 명", "eok", "gold", 100]], phones="eok", out="world", odur=0.8),
    label(0.2, "2023.11.6 · 첫 개발자 행사", 960, 100, size=44, color=LIGHT, out="world", odur=0.6),
    G("steps", "world", steps=_ST94, sw=260, climb="ceo", top="top", beams=[[-120, 160, 0.1], [260, 980, 0.1], [2060, 940, "congress"]]),
    *[label("world", s, x + 130, y + 46, size=32, color=GRAYT if i < 4 else LIGHT, dt=round(0.35 + i * 0.28, 2)) for i, ((x, y), s) in enumerate(zip(_ST94, _STL94))],
    word("world", "세계가 주목하는 회사", 560, 170, size=56, color=LIGHT),
    word("congress", "의회가 묻는 CEO", 560, 270, size=56, color=LIGHT),
    word("top", "가장 높은 곳", 1240, 120, size=64, color=GOLDT),
], {"cue": {"dev": "개발자", "eok": "1억", "world": "세계가", "congress": "의회가", "ceo": "CEO.", "top": "높은"}, "hook_cue": "eok", "amb": ("cheer", 0.12)},
    bg="blueprint", drift=0, trans="dissolve")

# 95 — 어둠 속 빈 달력 다섯 칸 (카메라가 화면 위 띠에 다가가 있음): '모든'에 칸이 그려지고 '닷새'에 붉은 괄호
put(95, [
    space(0, seed=95, drift=2, a=0.6),
    label("d11", "11일 뒤", 960, 250, size=34, color=LIGHT, out="end"),
    cal("all", draw=1.0, five=["five", "red"]),
], {"cue": {"d11": "11일", "all": "모든", "five": "닷새"}, "hook_cue": "five", "cam": [(0.0, 960, 140, 2.0, 0.01)]}, drift=0, trans="black")

# 96 — 같은 달력(컷): 카메라가 물러나며 '17일'에 첫 칸이 붉게 · '정오'에 시계 · 올트먼(실사) 앞 'CEO' 이름표 · 이사회 발표문의 'not consistently candid' → '물러나게'에 이름표가 넘어지고 사진이 어두워짐
put(96, [
    space(0, seed=95, drift=2, a=0.6, fin=0.6),          # 컷 뒤 별이 천천히 (fin 0.01 이면 둘째 프레임에 툭 → 튐, 2026-11-11 끊김 검사)
    cal(0, pre=True, five=[-9, "red"], marks=[[0, "d17", "red"]]),
    label(1.4, "2023.11", 420, 92, size=40, color=GRAYT),
    G("clock", 1.2, x=290, y=420, r=120, noon="noon"),
    label("noon", "금요일 정오 무렵", 290, 600, size=40, color=LIGHT),
    cine(1.4, 790, 500, 520, 640, img="altman22", zoom=(1.55, 1.62), fx=0.53, fy=0.38, feather=0.16, fin=0.8),
    G("dim", 0, x0=530, y0=180, w=520, h=640, a=0.55, at="out", d=1.0),
    G("plate", 0, x=790, y=812, label="CEO · 샘 올트먼", fs=38, pw=400, up="alt", fall="out"),
    label("out", "CEO 해임", 790, 650, size=56, color=REDT, dt=0.5),
    label("board", "오픈AI 이사회 발표문 · 2023.11.17", 1450, 200, size=34, color=GRAYT),
    G("page", "board", x=1450, y=430, w=600, h=400, lines=6, at=-9, rot=0.02, seed=9, quote=[2, "not consistently candid", "candid"], qs=34, hl=[2, "candid"]),
    word("candid", "일관되게 솔직하지 않았다", 1450, 720, size=56, color=LIGHT),
    src(1.4, TC),
], {"cue": {"d17": "17일", "noon": "정오", "board": "이사회는", "alt": "올트먼이", "candid": "솔직하지", "out": "물러나게"}, "hero": True,
    "cam": [(0.0, 960, 140, 2.0, 0.01), (0.25, 960, 440, 1.0, 1.5)]}, trans="dissolve")   # 같은 달력끼리 컷이 두 프레임에 걸쳐 튀어 디졸브로 (2026-11-11)

# 98 — (청사진) 같은 달력 띠 + 이사회 여섯 자리: '수츠케버'에 한 자리가 실제 얼굴로 → '브록먼은' 아래 자리의 얼굴이 '떠났고'에 빠져나감 → 오른쪽 '임시 CEO' 미라 무라티
_BRO98 = (620, 720)
put(98, [
    cal(0, pre=True, five=[-9, "red"], marks=[[0, -9, "red"]]),
    G("board", 0, six="six", hl="ilya", hi=1, img="sutskever", R2=118, **ILYA_F),
    label("six", "이사회 6명", 960, 478, size=50, color=LIGHT),
    word("ilya", "일리야 수츠케버", 960, 578, size=64, color=GOLDT),
    medal("co", "brockman", *_BRO98, r=70, to=[-160, 820], mv="left", md=1.2, bend=60, fade1=1.0, **BRO),
    label("bro", "그레그 브록먼", 330, 580, size=42, color=LIGHT, out="left", odur=0.4),
    label("bro", "공동 창업자", 330, 632, size=36, color=GRAYT, out="left", odur=0.4),
    label("left", "회사를 떠남", 330, 700, size=46, color=REDT, out="mira", odur=0.4),
    medal("mira", "murati", 1720, 470, r=96, zoom=2.4, fx=0.66, fy=0.28),
    label("mira", "미라 무라티", 1700, 330, size=44, color=LIGHT),
    G("plate", 0, x=1720, y=700, label="임시 CEO", fs=44, pw=320, up="temp"),
    src(0, f"{JUR} · {SIM} · {SWX}"),
], {"cue": {"six": "여섯", "ilya": "수츠케버였습니다.", "co": "공동", "bro": "브록먼은", "left": "떠났고,", "mira": "무라티가", "temp": "임시"}, "hook_cue": "ilya",
    "hero": True}, bg="blueprint", trans="dissolve")

# 102 — 11.20(월): 밤 들판, 달력 띠의 18·19는 지나가고 20 금빛 → '마이크로소프트의'에 큰 건물이 솟고 · 두 사람 얼굴이 그리로 날아감 → '없던'에 길에 붉은 X
_MS2 = dict(_MS, h=560, floors=7)
MS_SIGN = (MSX, 222)
put(102, [
    *NIGHT,
    cal(0, pre=True, marks=[[0, -9, "red"], [1, "mon", "pass"], [2, "mon", "pass"], [3, "d20", "gold"], [3, "d20", "ring"]]),
    hq(0, OAX, OAY, draw=1.0, lit=0.6, **_OA),
    word(0.6, "오픈AI", *OA_SIGN, size=60, color=LIGHT),
    hq("msw", MSX, OAY, draw=0.01, lit=-1.0, rise="msw", gold="join", **_MS2),
    word("msw", "마이크로소프트", *MS_SIGN, size=58, color=LIGHT, dt=0.8),
    label("nad", "발표: 사티아 나델라 CEO", MSX, 790, size=40, color=GRAYT, out="join", odur=0.3),
    medal("alt", "altman22", *ALT_AT, r=92, to=[MSX - 70, 520], mv="team", md=1.5, bend=170, s1=0.55, **ALT),
    label("alt", "샘 올트먼", ALT_AT[0], 590, size=42, color=LIGHT, out="team", odur=0.4),
    medal("bro", "brockman", *BRO_AT, r=80, to=[MSX + 70, 540], mv="team", md=1.7, bend=140, s1=0.6, **BRO),
    label("bro", "그레그 브록먼", BRO_AT[0], 690, size=40, color=LIGHT, out="team", odur=0.4),
    route("team", [[(1050, 470), (1190, 470)]], draw=0.6, color=GOLDT, width=5, arrow=True),
    label("join", "새 AI 연구팀 합류", MSX, 790, size=52, color=GOLDT, out="undo", odur=0.3),
    dpath("undo", [[(1080, 430), (1160, 510)], [(1160, 430), (1080, 510)]], draw=0.5, width=8, color=REDT),
    label("undo", "이틀 뒤 없던 일로", 1120, 790, size=50, color=REDT),
    src(0, f"{TC} · {SIM}"),
], {"cue": {"mon": "월요일인", "d20": "20일,", "msw": "마이크로소프트의", "nad": "나델라는", "alt": "올트먼과", "bro": "브록먼이", "team": "새", "join": "합류한다고",
            "undo": "없던"}, "hero": True}, trans="dissolve")

# 103 — 같은 날: 달력 띠(20 금빛) + 770개의 빛 점 → 700명 넘게 금빛 → 편지로 날아가 서명 줄이 됨 (옛 화면 그대로, 띠만 더함)
put(103, [
    space(0, seed=43, drift=2, a=0.45, n=180),
    cal(0, pre=True, marks=[[0, -9, "red"], [1, -9, "pass"], [2, -9, "pass"], [3, -9, "gold"]]),
    I("nxg4_letter", 0, x=700, y=530, n=770, cols=35, gap=21, n1=710, lit="seven", ldur=1.3, go="quit", gdur=1.6, page=[1490, 510, 400, 540], rows=16,
      **{"in": "none"}),
    label("all", "직원 770명", 700, 815, size=48, color=LIGHT),
    word("seven", "700명 넘게", 700, 232, size=80, color=GOLDT),
    label("letter", "물러나지 않으면 → 마이크로소프트로", 1460, 210, size=36, color=LIGHT),
], {"cue": {"all": "770명", "seven": "700명이", "quit": "물러나지", "letter": "마이크로소프트로"}}, trans="zoom", zoomAt=[OAX, 540])

# 105 — 11.21(화) 밤, 같은 풍경: 달력 다섯째 칸 금빛 → 마이크로소프트 쪽 얼굴이 '돌아오기로'에 빈 의자 창으로 돌아옴 → '닷새'에 금빛 괄호 · 새 이사회
put(105, [
    *NIGHT,
    cal(0, pre=True, marks=[[0, -9, "red"], [1, -9, "pass"], [2, -9, "pass"], [3, -9, "gold"], [3, "night", "pass"], [4, "night", "gold"], [4, "night", "ring"]],
        five=["five", "gold"]),
    hq(0, OAX, OAY, draw=0.01, lit=-1.0, ceoOn="ann", **_OA),
    still(0, "오픈AI", *OA_SIGN, size=60, font="serif"),
    hq(0, MSX, OAY, draw=0.01, lit=-1.0, gold=-1.0, **_MS2),
    still(0, "마이크로소프트", *MS_SIGN, size=58, font="serif"),
    medal(0, "altman22", MSX - 70, 520, r=51, fin=0.6, to=list(CEO), mv="back", md=1.5, bend=130, s1=0.9, fade1=1.0, **ALT),
    word("ceo", "올트먼 CEO 복귀", 330, 330, size=60, color=LIGHT),
    label("agree", "원칙적 합의 · 오픈AI 발표", 340, 410, size=36, color=GRAYT),
    label("five", "해임 닷새 만", 330, 215, size=50, color=GOLDT),
    label("brett", "새 이사회 · 의장 브렛 테일러", 345, 520, size=34, color=LIGHT),
], {"cue": {"night": "밤,", "ceo": "CEO로", "back": "돌아오기로", "agree": "원칙적으로", "ann": "발표했습니다.", "five": "닷새", "brett": "브렛"},
    "hook_cue": "five", "hero": True}, trans="dissolve")

# 109 — 긴 시간 줄 끝의 작은 달력(닷새): '오래된'에 2015년까지 붉은 줄이 거슬러 그어짐 → '당시'에 토너(2024.9.17 상원, 실사 화면 가득, 알맞은 크기)
put(109, [
    H3("cal", 0, x=1440, y=330, cw=92, ch=74, gap=12, pre=True, marks=[[0, -9, "red"], [4, -9, "gold"]], out="dis", odur=0.6),
    label(0.2, "닷새 · 2023.11", 1440, 220, size=44, color=LIGHT, out="dis", odur=0.6),
    label(0.5, "해임의 직접 이유", 1440, 470, size=40, color=GRAYT, out="dis", odur=0.6),
    label(0.8, "“not consistently candid”", 1440, 530, size=34, color=GRAYT, out="dis", odur=0.6),
    dpath(0.4, [[(1180, 420), (180, 420)]], draw=1.6, width=2, color="#5f5b53", out="dis", odur=0.6),
    dpath("old", [[(1180, 420), (180, 420)]], draw=1.2, width=5, color=REDT, out="dis", odur=0.6),
    dpath("old", [[(x, 404), (x, 436)] for x in (240, 840)], draw=0.6, width=3, color=LIGHT, out="dis", odur=0.6),
    label("old", "2015 · 비영리로 출발", 330, 490, size=40, color=GRAYT, dt=0.9, out="dis", odur=0.6),
    label("old", "2019 · 이익 상한 회사", 840, 490, size=40, color=GRAYT, dt=0.6, out="dis", odur=0.6),
    word("ten", "오래된 긴장", 720, 300, size=88, color=REDT, out="dis", odur=0.6),
    cine("dis", 960, 440, 1920, 880, clip="sen24_toner", zoom=(1.0, 1.05), fx=0.5, fy=0.2, feather=0.06, letterbox=True, fin=0.9),
    label("dis", "2024.9.17 · 미국 상원 법사위원회", 430, 110, size=38, color=CAPT, dt=0.4),
    dpath("toner", [[(1010, 215), (1230, 165)]], draw=0.35, width=2.5, color=LIGHT),
    label("toner", "헬렌 토너 · 해임 당시 오픈AI 이사", 1470, 150, size=38, color=LIGHT),
    I("shade", "ai", side="bottom", a=0.62, span=0.42),
    label("ai", "AI 회사들의 말을", 960, 640, size=46, color=LIGHT),
    word("swap", "솔직하게 풀면?", 960, 752, size=84, color=GOLDT),
    I("underline", "pinch", x=960, y=795, w=600, color=REDT, width=7),
    src("dis", SEN24),
], {"cue": {"old": "오래된", "ten": "긴장을", "dis": "당시", "toner": "토너는", "ai": "AI", "swap": "솔직하게", "pinch": "꼬집었습니다."}, "hero": True,
    "amb": ("room", 0.14)}, trans="dissolve")

# 111 — (분필 칠판) 칩 계단(크기)과 금화 기둥(돈)이 '첫 약속' 주춧돌을 누르다 '부딪혀'에 금이 감 → '닷새는'에 금 사이에 작은 달력 → '터져'에 붉게 터짐
put(111, [
    *[dicon("size", "oa_chip", 360 + i * 105, 645 - j * 84, s=0.5, draw=0.2, dt=round((i * (i + 1) / 2 + j) * 0.07, 2)) for i in range(4) for j in range(i + 1)],
    label("size", "크기", 330, 470, size=60, color=LIGHT, dt=0.3),
    coins("money", 1290, 687, n=16, grow="money", gdur=1.3, rx=100, th=20),
    label("money", "돈", 1490, 420, size=64, color=GOLDT),
    slab(0.3, 960, 742, w=1180, h=110, text="2015 · 비영리라는 첫 약속", size=50, lit="np", crack="clash", cx=0),
    dpath("clash", [[(560, 330), (700, 560)], [(676, 548), (700, 560), (702, 534)]], draw=0.4, width=5, color=REDT),
    dpath("clash", [[(1360, 330), (1220, 560)], [(1244, 548), (1220, 560), (1218, 534)]], draw=0.4, width=5, color=REDT),
    word("clash", "부딪힘", 960, 190, size=96, color=REDT),
    H3("cal", "five", x=960, y=560, cw=70, ch=56, gap=8, draw=0.6, marks=[[0, 0.0, "red"], [4, 0.0, "gold"]]),
    label("five", "닷새 · 2023.11", 960, 470, size=40, color=LIGHT),
    H3("pulse", "burst", x=960, y=700, at=0.0, n=3, r0=60, r1=520, dur=1.6, every=0.3, rgb="208,101,91", fill=True),
], {"cue": {"size": "크기를", "money": "돈이", "np": "비영리라는", "clash": "부딪혀", "five": "닷새는", "burst": "터져"}}, bg="chalk", trans="dissolve")

# 112 — 2024.5 수츠케버(실사)가 '떠났고'에 분필 선 그림으로 → 한 달 뒤 청록 빛 'SSI' → '이제'에 '믿음' 실에 매달린 빛이 그에게서 올트먼에게로 옮겨 감
put(112, [
    trace(0, 600, 430, 960, 760, img="sutskever", at="leave", dur=1.6, out="now", odur=0.7, **ILYA),
    I("circle", "ilya", x=594, y=377, rx=74, ry=92, color=REDT, width=5, out="now", odur=0.5),
    label(0.1, "2024.5", 600, 105, size=52, color=GOLDT, out="now", odur=0.5),
    label("leave", "오픈AI를 떠남", 600, 172, size=50, color=REDT, out="now", odur=0.5),
    label("ilya", "일리야 수츠케버 · 2014년 사진", 600, 800, size=36, color=CAPT, out="now", odur=0.5),
    route("month", [[(1110, 430), (1310, 430)]], draw=0.6, color=LIGHT, width=4, arrow=True, out="now", odur=0.5),
    label("month", "한 달 뒤 · 2024.6", 1210, 380, size=40, color=GRAYT, out="now", odur=0.5),
    dpath("safe", [[(1590, 520), (1590, 250)]], draw=1.0, width=6, color=TEAL, glow="ssi", glowX=1590, glowY=250, glowR=170, out="now", odur=0.5),
    label("safe", "안전한 초지능", 1590, 200, size=46, color=LIGHT, out="now", odur=0.5),
    word("ssi", "SSI", 1590, 690, size=150, color=GOLDT, out="now", odur=0.5),
    space("now", seed=7, drift=3, a=0.55, n=260, fin=1.0),
    medal("now", "sutskever", 470, 200, r=110, ghost="bel", zoom=9.0, fx=0.595, fy=0.62),
    label("now", "일리야 수츠케버", 470, 50, size=38, color=GRAYT),
    hang2("now", 470, 330, len=320, r=100, to=[1450, 330], mv="bel", md=1.6, fray=True),
    medal("now", "altman22", 1450, 200, r=110, glow="alt", **ALT),
    label("now", "샘 올트먼", 1450, 50, size=38, color=LIGHT),
    label("bel", "클수록 똑똑해진다는 믿음", 960, 170, size=56, color=GOLDT, out="alt", odur=0.4),
    word("alt", "이제 온전히 올트먼의 몫", 960, 170, size=72, color=GOLDT),
    src(0, f"{JUR} · {TC}"),
], {"cue": {"ilya": "수츠케버는", "leave": "떠났고", "month": "한", "safe": "안전한", "ssi": "SSI를", "now": "이제", "bel": "믿음은", "alt": "올트먼의"},
    "hook_cue": "ssi", "hero": True}, trans="dissolve")

# 115 — (청사진) 옛 구조의 뼈대가 '바꾸려'에 떨어져 나와 흩어짐 → 2024.12 '바꿔야 하는 이유' 서류에서 길이 뻗다가 2025.5 '방향을'에 붉게 꺾여 '비영리가 계속 통제'로
put(115, [
    pmorph(0, _A0, _A1, draw=1.0, at="change", dur=1.3, stagger=0.2, color=LIGHT, width=4, color2="#cfe0ea", dash2=True, width2=3, out="d1", odur=0.6),
    dpath(0, _A0[3:], draw=0.6, width=5, color=GOLDT, out="change", odur=0.3),
    still(0.3, "비영리 오픈AI", 960, 186, size=50, font="serif", out="change", odur=0.5),
    still(0.5, "이익 상한 회사 (2019)", 960, 416, size=46, font="serif", out="change", odur=0.5),
    still(0.7, "마이크로소프트 · 투자자", 960, 646, size=46, font="serif", out="change", odur=0.5),
    word("struct", "구조부터", 1650, 450, size=90, color=LIGHT, out="d1", odur=0.5),
    label("d1", "2024.12.27", 430, 120, size=46, color=GRAYT),
    doc("d1", 430, 360, w=270, h=340, lines=8, draw=0.8),
    word("reason", "구조를 바꿔야 하는 이유", 430, 620, size=48, color=LIGHT),
    route("reason", [[(580, 420), (820, 470), (1050, 550), (1200, 610)]], draw=2.2, dash=True, color=LIGHT, width=3),
    label("d2", "2025.5.5", 1470, 92, size=46, color=GRAYT),
    dpath("np", [box(1470, 205, 560, 120)], draw=0.6, width=4, color=LIGHT),
    word("np", "비영리가 계속 통제", 1470, 228, size=58, color=LIGHT),
    I("underline", "control", x=1470, y=290, w=520, color=GOLDT, width=8),
    route("turn", [[(1200, 610), (1290, 600), (1350, 520), (1390, 400), (1440, 300)]], draw=0.9, color=REDT, width=6, arrow=30),
    route("turn", [[(1200, 610), (1420, 700), (1600, 760)]], draw=0.5, dash=True, color="#9fb6c4", width=2.5, head=False),
    label("turn", "방향을 틀다", 1660, 560, size=54, color=REDT, dt=0.4),
], {"cue": {"struct": "구조부터", "change": "바꾸려", "d1": "2024년", "reason": "이유를", "d2": "2025년", "np": "비영리", "control": "통제하도록", "turn": "방향을"},
    "hero": True}, bg="blueprint", trans="dissolve")

# 117 — (분필 칠판) 공익법인: 금빛 강(돈)이 '정관'의 둑 사이로만 흐름 → '재정적'에 2015년 첫 문장, 그 아래 곧은 금빛 선이 '10년'에 금화 둘레(지분으로 나뉜 회사)로 휨
_UP = [(x, round(330 + 26 * math.sin(x / 260), 1)) for x in range(100, 1841, 58)]
_LO = [(x, round(570 + 26 * math.sin(x / 260 + 0.6), 1)) for x in range(100, 1841, 58)]
put(117, [
    word(0.1, "공익법인", 960, 150, size=96, color=LIGHT, out="fin", odur=0.6),
    flow("money", 60, 450, 1880, 452, n=280, speed=0.2, bend=0.0, w=160, out="fin", odur=0.6),
    label("money", "돈", 170, 470, size=56, color=GOLDT, out="fin", odur=0.6),
    dpath("char", [_UP, _LO], draw=1.0, width=4, color="#cfc9bb", out="fin", odur=0.6),
    dpath("char", [[(x, y - 22), (x + 34, y - 22)] for x, y in _UP[2:-1:3]], draw=1.0, width=2, color="#8e8a82", dt=0.3, out="fin", odur=0.6),
    label("char", "정관에 적은", 960, 650, size=44, color=GRAYT, out="fin", odur=0.6),
    label("public", "공공의 목적", 960, 268, size=56, color=LIGHT, out="fin", odur=0.6),
    dpath("keep", [_UP, _LO], draw=0.7, width=5, color=GOLDT, out="fin", odur=0.6),
    label("fin", "오픈AI 창립 글 · 2015.12.11", 960, 105, size=42, color=GRAYT),
    word("fin", "재정적 이익에 얽매이지 않고", 960, 255, size=74, color=LIGHT),
    label("fin", "“unconstrained by a need to generate financial return”", 960, 335, size=34, color=GRAYT, dt=0.4),
    pmorph("y15", [_LINE], [_RING], draw=1.0, at="ten", dur=1.8, stagger=0.25, color=GOLDT, width=5),
    dpath("shape", [[(960, 630), (round(960 + 175 * math.sin(math.radians(a)), 1), round(630 - 175 * math.cos(math.radians(a)), 1))] for a in (0, 97.2, 266.4)],
          draw=0.6, width=3, color=GOLDT),
    label("ten", "2015 → 2025", 1440, 655, size=56, color=GOLDT),
    label("shape", "10년 만에 바뀐 모양", 480, 655, size=44, color=REDT),
], {"cue": {"money": "돈을", "char": "정관에", "public": "공공의", "keep": "지켜야", "fin": "재정적", "y15": "2015년의", "ten": "10년", "shape": "모양이"}},
    bg="chalk", trans="dissolve")

# 120 — 머스크(실사): 금빛 흐름을 붉은 선이 막아섬 → '2월'에 분필 시간 줄(주 법원 → 넉 달 만에 취하 → 연방 법원) → '소장의'에 실제 소장 3쪽, 첫 문장에 형광펜
_N120 = [(420, "2024.2 · 주 법원"), (900, "2024.6 · 취하"), (1440, "2024.8 · 연방 법원")]
put(120, [
    cine(0, 960, 440, 1920, 880, img="musk", zoom=(1.22, 1.4), kb=4.5, feather=0.06, letterbox=True, fin=0.6, out="feb", odur=0.7, **MUSK_F),
    I("shade", 0, side="top", a=0.85, span=0.34, out="feb", odur=0.6),
    flow(0.2, 80, 110, 1170, 190, n=130, speed=0.42, bend=0.03, w=30, out="feb", odur=0.5),
    flow(0.2, 1190, 192, 1850, 250, n=70, speed=0.42, bend=0.03, w=30, out="stand", odur=0.3),
    dpath("stand", [[(1180, 70), (1180, 300)]], draw=0.4, width=9, color=REDT, out="feb", odur=0.5),
    label("suit", "소송", 1290, 170, size=56, color=REDT, dt=0.6, out="feb", odur=0.5),
    I("shade", "musk", side="bottom", a=0.85, span=0.3, out="feb", odur=0.6),
    label("musk", "일론 머스크 · 오픈AI 공동 의장 (2015~2018)", 960, 770, size=46, color=GOLDT, out="feb", odur=0.5),
    src(0, ROBBIE, out="feb"),
    dpath("feb", [[(260, 470), (1660, 470)]], draw=1.0, width=3, color="#cfc9bb", out="doc", odur=0.6),
    doc("feb", 420, 330, w=150, h=190, lines=5, draw=0.5, out="doc", odur=0.6),
    doc("back", 900, 330, w=150, h=190, lines=5, draw=0.5, dim=0.3, out="doc", odur=0.6),
    dpath("back", [[(840, 260), (960, 400)], [(960, 260), (840, 400)]], draw=0.4, width=7, color=REDT, dt=0.4, out="doc", odur=0.6),
    doc("aug", 1440, 330, w=150, h=190, lines=5, draw=0.5, seal="fed", out="doc", odur=0.6),
    *[label(c, s, x, 540, size=42, color=(GOLDT if i == 2 else LIGHT if i == 0 else REDT), out="doc", odur=0.6)
      for i, ((x, s), c) in enumerate(zip(_N120, ("feb", "back", "aug")))],
    label("back", "넉 달 만에", 660, 420, size=40, color=GRAYT, out="doc", odur=0.6),
    H3("page", "doc", x=700, y=440, w=1000, h=860, img="h3_court_p3", zoom=(1.06, 1.25), fx=0.53, fy=0.47, kb=4, fin=0.8,
       hl=[[0.79, 0.468, 0.885, 0.494, "tale", "gold", 0.4], [0.165, 0.498, 0.475, 0.524, "tale", "gold", 1.0]]),
    label("doc", "2024.8.5 · 연방 소장 첫 문장", 1545, 200, size=38, color=CAPT),
    word("tale", "이타심", 1400, 400, size=96, color=LIGHT),
    label("tale", "대", 1580, 395, size=52, color=GRAYT, dt=0.25),
    word("greed", "탐욕", 1725, 400, size=96, color=REDT),
    dpath("tale", [[(1250, 440), (1550, 440)]], draw=0.5, width=4, color="#cfc9bb"),
    dpath("greed", [[(1615, 440), (1835, 440)]], draw=0.5, width=4, color=REDT),
    label("kyo", "교과서적인 이야기", 1570, 540, size=52, color=GOLDT),
    src("doc", COURT),
], {"cue": {"stand": "맞선", "suit": "소송으로", "musk": "머스크였습니다.", "feb": "2월", "back": "거뒀다가,", "aug": "8월", "fed": "연방", "doc": "소장의",
            "tale": "이타심", "greed": "탐욕의", "kyo": "교과서적인"}, "hook_cue": "tale", "hero": True}, trans="dissolve")

# 409 — 오클랜드 연방 법원(실사)이 '손해배상으로'에 분필 선 그림으로 → 오른쪽 금화 더미가 솟고 '최대 1,340억 달러'(보도)
put(409, [
    trace(0, 560, 440, 920, 760, img="oakland_fed", at="dmg", dur=1.4, zoom=(1.0, 1.06)),
    label(0.3, "오클랜드 연방 법원 청사", 560, 800, size=40, color=CAPT),
    label("rep", "머스크 쪽 전문가 보고서", 1440, 150, size=44, color=LIGHT),
    label("dmg", "손해배상 요구", 1440, 230, size=48, color=GRAYT),
    coins("n", 1440, 770, n=11, grow="n", gdur=1.2, rx=120, th=20),
    num("n", 1340, 1440, 360, size=100, color=GOLDT, pre="최대 ", suf="억 달러", v0=0, roll=1.0),
    label("rep2", "보도 · 블룸버그 2026.1.17", 1440, 455, size=42, color=GRAYT),
    src(0, LOC),
], {"cue": {"rep": "보고서는", "dmg": "손해배상으로", "n": "1,340억", "rep2": "보도됐습니다."}}, trans="dissolve")

# 124 — (분필 칠판) 2026.5.18: 배심원석 아홉 자리 · 두 시간 못 미쳐 멈춘 시계 → '기한이'에 모래가 다 내려간 모래시계 '기한 지남' → '비영리'에 붉은 끈으로 묶인 '약속' 서류, '판단 안 함'
_SEATS = [(530 + c * 190, 480 + r * 100) for r in range(3) for c in range(3)]
put(124, [
    label("d", "2026.5.18", 330, 110, size=52, color=GOLDT),
    dpath(0.3, [[(380, 400), (1060, 400), (1060, 740), (380, 740), (380, 400)], [(360, 400), (1080, 400)]], draw=0.9, width=4, out="np", odur=0.6),
    *[dpath("adv", [[(x - 28, y + 34), (x - 28, y - 8)] + [(round(x - 28 * math.cos(math.radians(a)), 1), round(y - 8 - 26 * math.sin(math.radians(a)), 1)) for a in range(20, 181, 20)]
                    + [(x + 28, y + 34)], [(x - 36, y + 14), (x + 36, y + 14)]], draw=0.5, width=3, color="#cfc9bb", dt=round(0.5 + i * 0.07, 2), out="np", odur=0.6)
      for i, (x, y) in enumerate(_SEATS)],
    *[I("text", "nine", s="●", x=x, y=y + 6, size=40, font="sans", color=GOLDT, dt=round(i * 0.06, 2), enter="fade", out="np", odur=0.6)
      for i, (x, y) in enumerate(_SEATS)],
    label("adv", "배심원 9명 · 권고 역할", 720, 800, size=44, color=GRAYT, out="np", odur=0.6),
    clock4("two", 1450, 470, r=170, sweep="two", sdur=1.0, end=1.8, mark=2, out="limit", odur=0.5),
    label("two", "2시간 미만", 1450, 720, size=52, color=REDT, dt=0.6, out="limit", odur=0.5),
    glass("limit", 1450, 440, h=420, w=240, left=0.0, run=[0.0, 0.1]),
    word("past", "기한 지남", 1450, 760, size=80, color=REDT),
    label("limit", "소송을 낼 수 있는 기한", 1450, 160, size=44, color=GRAYT),
    doc("np", 720, 450, w=300, h=380, lines=8, draw=0.7, tie="np", dim="not"),
    label("np", "비영리 약속을 어겼나?", 720, 190, size=50, color=LIGHT),
    label("not", "판단 안 함", 720, 720, size=56, color=GRAYT),
], {"cue": {"d": "2026년", "adv": "권고", "nine": "아홉", "two": "두", "limit": "기한이", "past": "지났다고", "np": "비영리", "not": "따지지"}, "hook_cue": "past",
    "amb": ("crowd", 0.08)}, bg="chalk", trans="dissolve")

# 125 — (청사진) 소장 1쪽(실사 문서)이 '기각했습니다'에 가라앉음 → '달력상의'에 같은 자리 달력 칸 속 작은 톱니 · 인용 → '항소하겠다고'에 금빛 계단 길
_CAL = [box(620, 450, 460, 500), [(390, 320), (850, 320)], [(500, 180), (500, 250)], [(740, 180), (740, 250)]] + \
       [[(395, y), (845, y)] for y in (420, 520, 620)] + [[(x, 325), (x, 695)] for x in (505, 620, 735)]
put(125, [
    medal(0, "court1", 620, 440, rect=[440, 570], zoom=1.0, fx=0.5, fy=0.5, fin=0.6, ring="#cfc9bb", sink="dis", sinkBy=120,
          grade="saturate(0.5) sepia(0.25) brightness(0.8) contrast(1.15)", out="cal", odur=0.6),
    label("judge", "판사 · 2026.5.18", 1360, 200, size=46, color=GRAYT, out="cal", odur=0.5),
    word("dis", "기각", 1360, 380, size=130, color=REDT, out="cal", odur=0.5),
    dpath("cal", _CAL, draw=1.0, width=3),
    dpath("cal", [p for cx, cy in [(c, r) for r in (372, 470) for c in (450, 562, 678, 790)] + [(450, 570), (562, 570)]
                  for p in ([(cx - 20, cy - 20), (cx + 20, cy + 20)], [(cx + 20, cy - 20), (cx - 20, cy + 20)])], draw=0.8, width=3, color="#9fb6c4"),
    gears("tech", [(678, 570, 30, 9, None, None, None)], spin=2.4),
    I("circle", "tech", dt=0.3, x=678, y=570, rx=62, ry=58, color=REDT, width=4),
    label("musk", "일론 머스크 · 평결 뒤", 1360, 200, size=44, color=GRAYT, dt=1.4),
    label("cal", "“a calendar technicality”", 1360, 330, size=40, color=GRAYT),
    word("cal", "달력상의 기술적인 문제", 1360, 440, size=64, color=LIGHT),
    I("underline", "tech", x=1460, y=485, w=320, color=GOLDT, width=8),
    route("appeal", [[(1060, 800), (1180, 800), (1180, 720), (1300, 720), (1300, 640), (1420, 640)]], draw=0.9, color=GOLDT, width=5, arrow=True),
    label("appeal", "항소 예고", 1640, 660, size=60, color=GOLDT),
    src(0, COURT),
], {"cue": {"judge": "판사는", "dis": "기각했습니다.", "musk": "머스크는", "cal": "달력상의", "tech": "기술적인", "appeal": "항소하겠다고"}, "hero": True},
    bg="blueprint", trans="dissolve")

# 128 — (분필 칠판) 지분으로 나뉜 금화(회사의 모양) → '지켜'에 칩 계단(칩 하나 = 학습 계산 10배)과 꼭대기 사람 → '지금'에 위쪽 칸이 안개 속으로
put(128, [
    coin(0.1, 270, 560, r=130, draw=0.6, slices=[[0.74, 1.0, "200,214,222", 0.0, 50], [0.0, 0.27, "208,101,91", 0.0, 50]]),
    label("shape", "회사의 모양", 270, 745, size=48, color=LIGHT),
    stair(0.4, 1150, 780, [(n, h, 0.0) for (n, _), h in zip(_GPT, _H)], cdt=0.18, rate=0.03, next=[_NEXT, "now", "?"], fig=[4, "road", "real"], **_ST),
    word("road", "크기의 길", 560, 160, size=86, color=GOLDT),
    nx("fog", "now", x=1350, y=170, w=1100, h=280, at=0.0, a=1.8, n=36, fin=1.2, speed=18),
    word("q", "지금도 통할까?", 560, 290, size=72, color=LIGHT),
    src("keep", EPOCH),
], {"cue": {"shape": "모양까지", "keep": "지켜", "road": "길.", "now": "지금", "real": "실제로", "q": "있을까요?"}}, bg="chalk", trans="dissolve")

# ===================================================================================================== 5장 · 더 큰 계단
# 132 — (분필 칠판) 같은 계단: GPT-5 칸이 솟다 GPT-4.5 높이에 못 미쳐 멈춤 '덜' → '크기'에 거대한 점선 기둥에 붉은 X → '다듬는'에 거친 돌이 보석으로
put(132, [
    stair(0, 1040, 760, [(n, h, 0.0) for (n, _), h in zip(_GPT, _H)], rate=0.0, next=[_NEXT, 0.0, None],
          rise=[_H5, "g5", "less", "GPT-5", REDT], level=[4, "g45"], riseMark=["less"], **_ST),
    label(0, "칩 하나 = 학습 계산 10배", 1040, 95, size=40, color=GRAYT, **{"in": "none"}),
    label(0.3, "에포크 AI 분석 · 2025.9", 400, 200, size=46, color=LIGHT),
    word("less", "덜", 1730, 430, size=150, color=REDT, dt=0.4, out="size", odur=0.5),
    label("less", "추정", 1730, 520, size=40, color=GRAYT, dt=0.7, out="size", odur=0.5),
    label("first", "GPT 계열에서 처음", 400, 300, size=46, color=REDT),
    dpath("size", [*dashes((1640, 700), (1640, 160), 12), *dashes((1640, 160), (1800, 160), 3), *dashes((1800, 160), (1800, 700), 12)],
          draw=0.7, width=3, color=GRAYT, out="polish", odur=0.5),
    label("size", "크기 키우기", 1720, 120, size=38, color=GRAYT, out="polish", odur=0.5),
    dpath("inst", [[(1610, 200), (1830, 660)], [(1830, 200), (1610, 660)]], draw=0.45, width=7, color=REDT, out="polish", odur=0.5),
    nx("polish", "polish", x=1700, y=390, r=115, at=0.0, dur=1.6, glint="power"),
    label("polish", "다 배운 뒤", 1700, 590, size=44, color=LIGHT),
    word("polish", "다듬기", 1700, 680, size=66, color=GOLDT, dt=0.3),
    label("power", "사후 학습 (풀이)", 1700, 770, size=34, color=GRAYT),
    src(0, EPOCH),
], {"cue": {"g5": "GPT-5는", "g45": "GPT-4.5보다", "less": "덜", "first": "처음", "size": "크기", "inst": "대신", "polish": "다듬는", "power": "힘을"},
    "hook_cue": "less"}, bg="chalk", trans="dissolve")

# 410 — GPT-4o 스위치: '내렸다가'에 꺼지고 '반발이'에 말풍선이 쏟아지고 '다시'에 켜짐 → 올트먼(실사) '망쳤다' 인용 → '점수로' 더 나은 모델 ≠ 원하는 모델
_BUB = [(-560, -210, 3.7), (560, -230, 3.95), (-640, 40, 4.2), (620, 60, 4.45), (-470, 250, 4.7), (500, 260, 4.95)]
put(410, [
    label("day1", "2025.8.7 · GPT-5 출시 첫날", 960, 100, size=44, color=GRAYT, out="alt", odur=0.5),
    H3("toggle", 0.2, x=960, y=450, w=380, label="GPT-4o", fs=72, off="down", on2="again",
       bubbles=[[dx, dy, "GPT-4o 돌려줘", tb, 38 if i % 2 == 0 else 34] for i, (dx, dy, tb) in enumerate(_BUB)], out="alt", odur=0.6),
    label("again", "하루 만에 다시", 960, 780, size=56, color=GOLDT, out="alt", odur=0.5),
    cine("alt", 520, 440, 820, 880, img="altman25", zoom=(1.6, 1.7), fx=0.47, fy=0.25, feather=0.22, fin=0.8, out="score", odur=0.7),
    label("alt", "샘 올트먼 · 2025.8 (보도)", 520, 800, size=40, color=CAPT, dt=0.3, out="score", odur=0.5),
    label("screw", "“we totally screwed up some things on the rollout”", 1340, 300, size=32, color=GRAYT, out="score", odur=0.5),
    word("screw", "출시에서 몇 가지를", 1340, 420, size=64, color=LIGHT, out="score", odur=0.5),
    word("screw", "완전히 망쳤다", 1340, 530, size=80, color=REDT, dt=0.3, out="score", odur=0.5),
    dicon("score", "chart", 520, 300, s=0.8, draw=0.8),
    word("score", "점수로 더 나은 모델", 1080, 300, size=70, color=LIGHT),
    word("want", "≠", 1080, 440, size=120, color=REDT),
    dicon("want", "person", 520, 600, s=0.8, draw=0.8),
    word("want", "사람들이 원하는 모델", 1080, 600, size=70, color=GOLDT, dt=0.3),
    src("alt", JUR),
], {"cue": {"day1": "첫날", "down": "내렸다가,", "again": "다시", "alt": "올트먼은", "screw": "망쳤다고", "score": "점수로", "want": "원하는"}, "hook_cue": "down",
    "hero": True}, trans="dissolve")

# 300 — (우주) 해 둘레를 한 바퀴 거꾸로 돌아 1년 전 → '손잡이를'에 금빛 손잡이가 돌기 시작 → '답하기'에 짧은 길 대신 여러 번 고리를 도는 금빛 길 → 'o1'
put(300, [
    space(0, seed=43, drift=3, a=0.8, n=300),
    nx("orbit", 0, x=960, y=470, r=360, ry=0.3, back="year1", dur=1.4, out="ans", odur=0.6),
    word(0.2, "2025.8", 960, 230, size=86, color=LIGHT, out="y24", odur=0.3),
    word("y24", "2024.9", 960, 230, size=86, color=GOLDT, out="ans", odur=0.4),
    label("year1", "1년 전", 960, 320, size=44, color=GRAYT, dt=0.3, out="ans", odur=0.4),
    nx("knob", "knob", x=330, y=520, r=96, gold=True, lit=True, spin="turn", rate=1.1, a0=-2.3, a1=2.3, out="ans", odur=0.5),
    label("knob", "다른 손잡이", 330, 680, size=46, color=GOLDT, out="ans", odur=0.4),
    nx("think", "ans", x=260, y=560, b=[860, 0], quick=0.05, long="long", dur=2.0, loops=4, loopR=82),
    label("ans", "답하기 전에 더 오래 생각", 690, 740, size=46, color=LIGHT, dt=0.3),
    label("o1", "2024.9.12 · 오픈AI 발표", 1540, 300, size=40, color=GRAYT),
    word("o1", "o1", 1560, 480, size=170, color=GOLDT),
    label("o1", "“spend more time thinking", 1560, 590, size=30, color=GRAYT, dt=0.5),
    label("o1", "before they respond”", 1560, 640, size=30, color=GRAYT, dt=0.6),
], {"cue": {"year1": "1년", "knob": "손잡이를", "turn": "돌리고", "y24": "2024년", "o1": "o1은", "ans": "답하기", "long": "오래"}, "hook_cue": "o1"},
    trans="zoom", zoomAt=[1480, 470])

# 301 — (청사진) 문제 → 속으로 쓰는 풀이 종이(줄이 하나씩 쳐짐) → 답 / '생각하는'에 금빛 손잡이를 돌릴수록 어려운 문제에 체크 →
#        '학습할'에 왼쪽 세 손잡이(크기·글의 양·계산) → '네'에 금빛 손잡이가 빛남 '네 번째 손잡이'
_box301 = [(1700, 560 - i * 80) for i in range(5)]
put(301, [
    dpath(0.2, [circ(380, 430, 90)], draw=0.6, width=4, color=LIGHT, out="time", odur=0.5),
    label(0.3, "문제", 380, 445, size=50, color=LIGHT, out="time", odur=0.5),
    route("inner", [[(480, 430), (680, 430)]], draw=0.4, color=LIGHT, width=4, arrow=True, out="time", odur=0.5),
    G("page", 0.2, x=960, y=430, w=500, h=560, lines=7, at="inner", per=0.24, rot=0.0, seed=7, out="time", odur=0.5),
    label(0.4, "속으로 쓰는 풀이", 960, 95, size=50, color=GOLDT, out="time", odur=0.5),
    route("ans1", [[(1240, 430), (1440, 430)]], draw=0.4, color=GOLDT, width=4, arrow=True, out="time", odur=0.5),
    dpath("ans1", [circ(1540, 430, 90)], draw=0.6, width=5, color=GOLDT, out="time", odur=0.5),
    label("ans1", "답", 1540, 445, size=60, color=GOLDT, out="time", odur=0.5),
    nx("knob", "time", x=1350, y=400, r=150, gold=True, lit=True, spin=0.2, rate=0.55, a0=-2.3, a1=2.3, pulse="four"),
    label("time", "생각하는 시간", 1350, 650, size=50, color=GOLDT, dt=0.3),
    label("hard", "어려운 문제", 1700, 640, size=38, color=GRAYT),
    *[dpath("hard", [[[x - 30, y - 30], [x + 30, y - 30], [x + 30, y + 30], [x - 30, y + 30], [x - 30, y - 30]]], draw=0.3, width=3, color=LIGHT, dt=round(0.08 * i, 2))
      for i, (x, y) in enumerate(_box301)],
    *[dpath("hard", [[[x - 16, y], [x - 4, y + 14], [x + 20, y - 18]]], draw=0.25, width=5, color=GOLDT, dt=round(0.4 + 0.3 * i, 2),
            glow=0.25, glowX=x, glowY=y, glowR=46) for i, (x, y) in enumerate(_box301)],
    word("hard", "더 잘 푼다", 1700, 175, size=58, color=GOLDT),
    *[x for i, (kx, nm) in enumerate(((300, "크기"), (540, "글의 양"), (780, "계산")))
      for x in (nx("knob", "learn", x=kx, y=400, r=88, lit=True, spin=0.0, rate=0.9, a0=-2.3, a1=0.9, dt=round(0.12 * i, 2)),
                label("learn", nm, kx, 590, size=44, color=LIGHT, dt=round(0.12 * i + 0.2, 2)))],
    label("learn", "학습할 때", 540, 170, size=50, color=LIGHT),
    dpath("ans", dashes((1000, 200), (1000, 640), 11), draw=0.5, width=3, color=GRAYT),
    label("ans", "답할 때", 1350, 150, size=50, color=GOLDT),
    word("four", "네 번째 손잡이", 960, 790, size=72, color=GOLDT),
], {"cue": {"inner": "속으로", "ans1": "답합니다.", "time": "생각하는", "hard": "어려운", "learn": "학습할", "ans": "답할", "four": "네"}}, bg="blueprint", trans="dissolve")

# 307 — 손더스 증언(2024.9.17 상원, 실사 화면 가득): 이름표 → 'o1이'에 오른쪽 순위 사다리, 예선 컷 아래에서 금메달 칸으로 → 'AGI가'에 '지금 → 3년' 눈금 끝 AGI 빛
_yr = [1200, 1380, 1560, 1740]
put(307, [
    cine(0, 960, 440, 1920, 880, clip="sen24_saunders", zoom=(1.0, 1.04), fx=0.5, fy=0.1, feather=0.08, letterbox=True, fin=0.8),
    label(0.3, "토너와 같은 청문회 · 2024.9.17", 450, 110, size=38, color=CAPT),
    I("shade", "will", side="left", a=0.5, span=0.36),
    dpath("will", [[(880, 190), (600, 280)]], draw=0.35, width=2.5, color=LIGHT),
    label("will", "윌리엄 손더스", 360, 300, size=46, color=LIGHT),
    label("will", "전 오픈AI 기술직 (3년)", 360, 362, size=38, color=CAPT, dt=0.3),
    I("shade", "o1", side="right", a=0.62, span=0.42),
    nx("rank", "o1", x=1580, y=450, h=540, w=150, cut="q", jump="gold", tag="o1", tagTop="o1 · 금메달 수준", out="agi", odur=0.4),
    label("o1", "국제 컴퓨터 과학 대회", 1580, 120, size=40, color=LIGHT, out="agi", odur=0.4),
    label("q", "예선 탈락", 1580, 800, size=40, color=REDT, out="agi", odur=0.4),
    dpath("agi", [[[1200, 480], [1740, 480]]], draw=0.5, width=4, color=LIGHT),
    *[dpath("agi", [[[x, 462], [x, 498]]], draw=0.2, width=4, color=(GOLDT if i else LIGHT), dt=round(0.3 * i, 2)) for i, x in enumerate(_yr)],
    label("agi", "지금", 1200, 550, size=38, color=GRAYT),
    label("three", "3년", 1740, 550, size=42, color=GOLDT),
    orb("three", 1740, 480, r=54),
    label("three", "AGI", 1740, 395, size=52, color=GOLDT, dt=0.2),
    word("short", "짧으면 3년 안에도", 1470, 290, size=70, color=LIGHT),
    label("three", "“as little as three years”", 1480, 650, size=34, color=GRAYT, dt=0.5),
    src(0, SEN24),
], {"cue": {"will": "윌리엄", "o1": "o1이", "q": "예선", "gold": "금메달", "agi": "AGI가", "short": "짧으면", "three": "안에도"}, "hook_cue": "gold", "hero": True,
    "amb": ("room", 0.12)}, trans="dissolve")

# 137 — 다시 크기로(실사 항공 판): 애빌린 땅 위로 건물 여덟 동이 솟아 불이 켜지고 → '10만'에 카메라가 다가가며 GPU 칩 들판이 화면을 덮음
_B8 = [(0.62, 0.32), (0.70, 0.32), (0.52, 0.465), (0.575, 0.465), (0.63, 0.465), (0.685, 0.465), (0.36, 0.50), (0.42, 0.50)]
_PL = dict(crop=(0.16, 0.10, 0.96, 0.80), hy=-420, ny=400, zf=2.4, wn=2400)
put(137, [
    plane(0, 760, 440, "naip22", w=900, h=790, lay="0.0", ldur=0.01, litStep=0.1, grade="saturate(0.9) brightness(0.92) contrast(1.12)",
          blocks=[(u, v, 70, 56, 62, round(1.2 + 0.13 * i, 2), True, False) for i, (u, v) in enumerate(_B8)], **_PL),
    dpath("astra", [[[640, 250], [700, 330]]], draw=0.4, width=2.5, color=LIGHT, out="ten", odur=0.3),
    label("astra", "애빌린 스타게이트 (텍사스)", 560, 215, size=44, color=LIGHT, out="ten", odur=0.3),
    word("back", "다시 크기로", 1560, 150, size=84, color=LIGHT, depth=0, out="ten", odur=0.4),
    label("d", "2026.9.3 · GPT-6 아스트라", 1530, 250, size=42, color=GOLDT, depth=0, out="ten", odur=0.4),
    nx("chips", "ten", x=960, y=440, w=2100, h=980, cell=36, at=0.25, dur=1.6, ox=-150, oy=40, a=0.95, depth=0),
    I("shade", "ten", side="top", a=0.7, span=0.34, dt=0.5),
    word("ten", "10만 개 넘는 GPU", 960, 140, size=88, color=LIGHT, depth=0, dt=0.5),
    label("ten", "로 학습한 첫 모델 · GPT-6 아스트라", 960, 230, size=40, color=GOLDT, depth=0, dt=0.9),
    src(0, NAIP),
], {"cue": {"back": "다시", "d": "2026년", "astra": "아스트라는", "ten": "10만"}, "cam": [("d", 760, 430, 1.1, 3.2), ("ten", 860, 430, 1.6, 1.6)],
    "hook_cue": "ten", "amb": ("machine", 0.12)}, trans="dissolve")

# 139 — (우주) 실제 GTX 580 사진이 '그래픽카드'에 분필 선 그림으로 → 두 장 → '칩입니다'에 칩 격자로 이어짐 →
#        '에포크'에 빛 계단(한 칸 = 10배, 7.72칸)을 빛 점이 오르고 '약 5,300만 배' → 'GPT-4와'에 위쪽 1.65칸에 금빛 괄호 '약 45배'
_SX, _SY, _SW, _SH = 300, 780, 130, 80
_Y4 = round(_SY - (7.72 - 1.65) * _SH)           # GPT-4 높이 (10^1.65 ≈ 45배 아래)
_YT = round(_SY - 7.72 * _SH)
put(139, [
    space(0, seed=59, drift=3, a=0.8, n=300),
    trace(0, 560, 430, 820, 540, img="gtx580", at="card", dur=1.2, zoom=(1.0, 1.04), fx=0.45, fy=0.5, out="ep", odur=0.6),
    label("alex", "2012 · 알렉스넷의 GeForce GTX 580", 560, 740, size=40, color=CAPT, out="ep", odur=0.6),
    dicon("two", "oa_gpu", 1060, 330, s=0.55, draw=0.5, out="ep", odur=0.6),
    dicon("two", "oa_gpu", 1060, 480, s=0.55, draw=0.5, dt=0.2, out="ep", odur=0.6),
    label("two", "두 장", 1060, 600, size=46, color=LIGHT, out="ep", odur=0.6),
    flow("chip", 1150, 410, 1350, 410, n=30, speed=0.6, bend=0.1, out="ep", odur=0.6),
    nx("chips", "chip", x=1600, y=420, w=480, h=460, cell=26, at=0.05, dur=1.0, out="ep", odur=0.6),
    label("chip", "이어진 칩 · GPU", 1600, 720, size=46, color=GOLDT, out="ep", odur=0.6),
    src(0, GTX, out="ep"),
    nx("stair", "ep", x=_SX, y=_SY, n=7.72, sw=_SW, sh=_SH, draw=1.6, climb="g1", dur=1.8),
    label("ep", "한 칸 = 학습 계산 10배", 780, 820, size=40, color=GRAYT, dt=0.6),
    label("g1", "GPT-1", 360, 745, size=40, color=LIGHT),
    label("five", "GPT-6 아스트라", 1460, 110, size=42, color=GOLDT, dt=0.4),
    num("five", 5300, 560, 250, size=120, color=GOLDT, pre="약 ", suf="만 배", v0=0, roll=1.0, out="g4", odur=0.4),
    label("five", "GPT-1 대비 · 에포크 AI 추정", 560, 345, size=40, color=GRAYT, out="g4", odur=0.4),
    dpath("g4", [dashes((1060, _Y4), (1600, _Y4), 14)[i] for i in range(14)], draw=0.6, width=3, color=LIGHT),
    label("g4", "GPT-4", 1700, _Y4 + 12, size=40, color=LIGHT),
    dpath("g4", [[(1580, _Y4), (1580, _YT)], [(1560, _Y4), (1600, _Y4)], [(1560, _YT), (1600, _YT)]], draw=0.6, width=5, color=GOLDT, dt=0.3),
    num("x45", 45, 560, 250, size=120, color=GOLDT, pre="약 ", suf="배", v0=0, roll=0.6),
    label("x45", "GPT-4 대비 · 추정", 560, 345, size=40, color=GRAYT),
    src("ep", EPOCH),
], {"cue": {"alex": "알렉스넷의", "card": "그래픽카드", "two": "두", "chip": "칩입니다.", "ep": "에포크", "g1": "GPT-1의", "five": "5,300만", "g4": "GPT-4와",
            "x45": "45배로"}, "hook_cue": "five"}, trans="dissolve")

# 141 — (청사진) 반원 눈금판: '사이버'에 바늘이 오르고 '가장'에 마지막 칸, ''임계''에 붉게 타오름 → '사흘'에 목표 쪽지 '자동 AI 연구 인턴' · '이뤘다고'에 금빛 체크 (회사 주장)
put(141, [
    nx("dial", 0, x=960, y=640, r=360, zones=["낮음", "중간", "높음", "임계"], hot=3, ignite="crit", needle=[["cyber", 0.55], ["top", 0.88]], v0=0.04, nd=1.4,
       draw=1.0, out="three", odur=0.6),
    label(0.3, "사이버 보안 능력 · 오픈AI 대비 프레임워크", 960, 100, size=42, color=GRAYT, out="three", odur=0.5),
    label("astra", "GPT-6 아스트라 · 2026.9.3", 960, 740, size=44, color=LIGHT, out="three", odur=0.5),
    nx("crack", "crit", x=1290, y=500, at=0.35, len=230, dur=0.5, seed=9, out="three", odur=0.5),
    label("top", "회사 기준의 가장 높은 단계", 1570, 230, size=38, color=GRAYT, out="three", odur=0.5),
    word("crit", "'임계'", 1590, 350, size=100, color=REDT, out="three", odur=0.5),
    label("pub", "일반 공개 모델로는 처음", 960, 806, size=42, color=GOLDT, out="three", odur=0.5),
    label("three", "사흘 뒤 · 2026.9.6", 960, 150, size=46, color=GRAYT),
    dpath("three", [box(960, 400, 860, 300)], draw=0.8, width=4, color=LIGHT),
    label("three", "목표", 620, 300, size=44, color=GRAYT, dt=0.4),
    word("intern", "자동 AI 연구 인턴", 960, 400, size=84, color=LIGHT),
    dpath("done", [[(1300, 600), (1360, 660), (1480, 500)]], draw=0.5, width=12, color=GOLDT, glow=0.4, glowX=1380, glowY=590, glowR=150),
    word("done", "이뤘다", 960, 640, size=72, color=GOLDT),
    label("claim", "회사 주장", 960, 740, size=46, color=REDT),
    src(0, "자료: 오픈AI 'GPT-6 아스트라 안전 개요'(2026.9.3) · 연구 가속 글(2026.9.6)"),
], {"cue": {"astra": "아스트라가", "cyber": "사이버", "top": "가장", "crit": "'임계'", "pub": "공개", "three": "사흘", "intern": "인턴이라는", "done": "이뤘다고",
            "claim": "주장했습니다."}}, bg="blueprint", trans="dissolve")

# 423 — (분필 칠판) 에이전트: 사람이 하나하나 시키지 않아도 → 로봇이 '계획을'에 할 일 목록을 스스로 쓰고 '도구를'에 돋보기·코드 창을 차례로 → '끝까지' 체크
put(423, [
    word(0.1, "에이전트", 960, 110, size=96, color=LIGHT),
    dicon(0.3, "person", 260, 470, s=0.9, draw=0.8),
    label("one", "하나하나 시키지 않아도", 330, 700, size=38, color=GRAYT),
    *[dpath("one", [[(360, y), (520, y)], [(500, y - 14), (520, y), (500, y + 14)]], draw=0.3, width=3, color=GRAYT, dt=round(0.15 * i, 2), out="self", odur=0.5)
      for i, y in enumerate((400, 470, 540))],
    dpath("self", [[(340, 380), (540, 560)], [(540, 380), (340, 560)]], draw=0.4, width=6, color=REDT),
    H3("agent", 0.2, x=820, y=760, plan="plan", tool="tool", done="end", items=["자료 찾기", "코드 짜기", "시험하기"], lx=330, ly=-470),
    label("self", "스스로", 820, 300, size=56, color=GOLDT),
], {"cue": {"one": "하나하나", "self": "스스로", "plan": "계획을", "tool": "도구를", "end": "끝까지"}}, bg="chalk", trans="dissolve")

# 145 — (청사진) 사람 하루 원판 1개 ↔ 에이전트 원판이 3.1개만큼 참 (회사 자체 평가)
put(145, [
    label("self", "회사 자체 평가 · 연구 조직", 960, 100, size=42, color=GRAYT),
    dicon(0.2, "person", 400, 300, s=1.0, draw=0.9),
    nx("days", 0.5, x=400, y=600, n=1, total=1, at="day", dur=1.5, r=95),
    label("human", "사람 하루", 400, 770, size=46, color=LIGHT),
    dicon("agent", "oa_robot", 1260, 300, s=0.9, draw=0.8),
    label("agent", "AI 에이전트", 1260, 450, size=42, color=LIGHT, dt=0.3),
    nx("days", "agent", x=1260, y=610, n=4, total=3.1, at="d31", dur=1.8, r=85, gap=200, gold=True),
    dpath("d31", [[[515, 600], [850, 600]], [[822, 582], [850, 600], [822, 618]]], draw=0.5, width=5, color=REDT),
    word("d31", "3.1일 분량", 1260, 790, size=66, color=REDT, dt=0.3),
], {"cue": {"self": "자체", "human": "사람이", "day": "하루를", "agent": "에이전트를", "d31": "3.1일"}}, bg="blueprint", trans="dissolve")

# 142 — 올트먼(실사) 옆 분필 산: 중턱 깃발 2026.9 인턴 · 꼭대기 붉은 깃발 2028.3 연구자 · 오르는 금빛 길 → '완전히'에 꼭대기가 안개에 묻힘 + 그가 덧붙인 말
_FLAGS = [[1300, 470, "intern", "ivory", 120], [1660, 190, "res", "red", 120]]
put(142, [
    cine(0, 470, 440, 860, 880, img="altman25", zoom=(1.6, 1.72), fx=0.47, fy=0.25, feather=0.22, fin=0.6),
    label(0.4, "샘 올트먼 · 2025년 사진", 470, 800, size=40, color=CAPT),
    label("oct", "2025.10 · 올트먼이 밝힌 두 목표", 1300, 110, size=44, color=GRAYT, out="y28", odur=0.4),
    nx("peak", 0, x=0, y=0, ridge=_RIDGE, draw=1.6, flags=_FLAGS, path=_PATH, pathT="made", pdur=2.6, fog="fail", fogAt=[1640, 190], fogR=300),
    word("intern", "2026.9", 1060, 320, size=58, color=LIGHT),
    label("intern", "자동 AI 연구 인턴", 1060, 395, size=40, color=LIGHT, dt=0.3),
    word("y28", "2028.3", 1420, 110, size=58, color=REDT),
    label("res", "진짜 자동 AI 연구자", 1420, 185, size=40, color=REDT, dt=0.3),
    I("shade", "fail", side="bottom", a=0.6, span=0.36),
    label("fail", "“We may totally fail at this goal”", 1330, 640, size=34, color=GRAYT),
    word("fail", "둘 다 완전히 실패할 수도", 1330, 730, size=62, color=LIGHT),
    label("self", "스스로 덧붙임 · X 게시물 2025.10.29", 1330, 820, size=36, color=GOLDT),
    src(0, JUR),
], {"cue": {"intern": "인턴", "oct": "2025년", "y28": "2028년", "res": "연구자를", "made": "만들겠다는", "fail": "완전히", "self": "스스로"}, "hook_cue": "intern",
    "hero": True}, trans="dissolve")

# 136 — 빛 점 지구(우주): 사용자 불빛이 1억 → 8억 → '전체로'에 지구에서 금빛 고리가 퍼짐 (GPT-6 → 챗GPT 전체)
put(136, [
    space(0, seed=53, drift=3, a=0.8, n=300),
    nx("globe", 0, x=640, y=440, r=215, n=2400, lit=[[0, 100], ["eight", 800]], ramp=1.5),
    label(0.2, "챗GPT · 일주일에 한 번 이상 쓴 사람", 1370, 170, size=40, color=GRAYT),
    label(0.4, "2023.11 · 1억 명", 640, 760, size=40, color=GRAYT, out="eight", odur=0.4),
    label("eight", "빛 한 점 = 100만 명", 640, 760, size=38, color=GRAYT, dt=0.4),
    num("eight", 8, 1370, 330, size=150, color=GOLDT, suf="억 명", v0=1, roll=1.2),
    label("eight", "2025.10", 1370, 420, size=40, color=GRAYT, dt=0.3),
    H3("pulse", "all", x=640, y=440, at=0.0, n=4, r0=215, r1=760, dur=2.0, every=0.4),
    label("y26", "2026.10.7", 1370, 590, size=44, color=GRAYT),
    word("g6", "GPT-6 → 챗GPT 전체", 1370, 680, size=64, color=LIGHT),
    src(0, "자료: 테크크런치(2023.11.6 · 2025.10.6) · 오픈AI(2026.10.7)"),
], {"cue": {"eight": "8억", "y26": "2026년", "g6": "GPT-6가", "all": "전체로"}, "hook_cue": "eight"}, trans="dissolve")

# 148 — (분필 칠판) 밝게 빛나던 칩 계단 → '다만'에 화면이 식고 '판돈도'에 옆에 금화 더미가 솟고 서리가 번짐
put(148, [
    stair(0, 820, 760, [(n, h, 0.0) for (n, _), h in zip(_GPT, _H)], rate=0.0, **_ST),
    orb("works", 1172, 250, r=80),
    word("road", "크기의 길", 520, 170, size=80, color=GOLDT, out="but", odur=0.5),
    I("nxg3_dim", "but", x=0, y=0, x0=0, y0=0, w=1920, h=880, a=0.45, at=0.0, d=1.6, **{"in": "none"}),
    coins("stake", 1620, 760, n=22, grow="stake", gdur=2.2, rx=120, th=20),
    word("stake", "판돈", 1620, 200, size=96, color=GOLDT),
    label("grow", "함께 커짐", 1620, 300, size=46, color=REDT),
    nx("frost", 0, x=960, y=440, w=1920, h=880, at="grow", dur=2.4, depth=0),
], {"cue": {"road": "길은", "works": "통하고", "but": "다만", "stake": "판돈도", "grow": "커지고"}, "hook_cue": "stake"}, bg="chalk", trans="dissolve")

# 411 — 투자사 이름표(소프트뱅크 · 엔비디아 · 아마존 · 그 밖)가 금빛 덩어리로 날아와 막대 하나로 쌓임 (높이 = 투자액) → '모두' 1,220억 달러
put(411, [
    label(0.2, "2026년 봄 · 새 투자", 620, 100, size=46, color=GRAYT),
    rain(0.2, 620, 200, w=320, top=420, n=90, speed=0.5, out="all", odur=0.8),
    word(0.4, "새 투자", 1380, 400, size=110, color=LIGHT, out="all", odur=0.4),
    H3("stack", 0.3, x=620, y=790, bw=220, H=600,
       segs=[["소프트뱅크", 30, "sb", "232,199,90", -480, -560], ["엔비디아", 30, "nv", "214,182,96", -480, -420],
             ["아마존", 50, "amz", "240,214,140", -480, -280], ["그 밖", 12, "etc", "167,162,150", -480, -140]], total="all"),
    num("n", 1220, 1380, 400, size=140, color=GOLDT, suf="억 달러", v0=0, roll=1.0),
    label("ann", "2026.3.31 · 오픈AI 발표", 1380, 520, size=44, color=GRAYT),
    label("all", "막대 높이 = 투자액", 1380, 640, size=40, color=GRAYT),
], {"cue": {"sb": "소프트뱅크와", "nv": "엔비디아,", "amz": "아마존", "etc": "등에서", "all": "모두", "n": "1,220억", "ann": "발표했습니다."}}, trans="dissolve")

# 421 — (우주) 분필 오픈AI 건물에 가격표가 내려와 매달림 '1조 2,500억 달러'(보도) → '첫'에 금빛 알갱이가 건물로 흘러듦 '첫 110억 달러'
put(421, [
    space(0, seed=21, drift=3, a=0.7, n=260),
    hq(0, 640, 780, draw=1.0, lit=0.35, w=420, h=520, floors=4, cols=4, on=0.3, sign=True, seed=5),
    word(0.6, "오픈AI", 640, 342, size=60, color=LIGHT),
    label(0.2, "2026.11.6", 1380, 110, size=48, color=GRAYT),
    H3("tag", "val", x=1380, y=150, w=760, h=240, len=60, at=0.0, lines=[["회사 가치", 44, "#a7a296"], ["1조 2,500억 달러", 84, "#e8c75a"]]),
    flow("first", 1700, 760, 860, 640, n=60, speed=0.5, bend=-0.08, w=40),
    label("b110", "새 투자의 첫 110억 달러", 1380, 620, size=50, color=LIGHT),
    label("bb", "블룸버그 보도", 1380, 720, size=44, color=GRAYT),
], {"cue": {"val": "가치를", "first": "첫", "b110": "110억", "bb": "블룸버그가"}, "hook_cue": "val"}, trans="dissolve")

# 149 — 커진 것은 돈만이 아니었다(금화 더미가 식음) → 2026.7: 유리 평가 상자 속 빛 점이 '에이전트가'에 벽을 깨고 나와 '침입한'에 다른 회사 서버를 뚫음 → 공개
put(149, [
    coins(0.1, 960, 660, n=14, grow=0.2, gdur=0.9, rx=120, th=22, out="jul", odur=0.6),
    word("money", "돈만이 아니었다", 960, 180, size=76, color=LIGHT, out="jul", odur=0.5),
    label("jul", "2026년 7월", 960, 150, size=52, color=GOLDT),
    nx("escape", "eval", x=960, y=470, a=[-480, 0], b=[480, 0], bs=300, brk="agent", hit="intrude", **{"as": 280}),
    label("eval", "모델 평가 중", 480, 720, size=44, color=LIGHT),
    label("hf", "허깅페이스 시스템", 1440, 720, size=44, color=LIGHT),
    word("intrude", "침입", 1440, 260, size=84, color=REDT),
    label("pub", "오픈AI · 허깅페이스 보안 사고 공개 · 2026.7.21", 960, 810, size=42, color=GOLDT),
    src(0, "자료: 오픈AI·허깅페이스 보안 사고 공개 (2026.7.21)"),
], {"cue": {"money": "돈만이", "jul": "7월", "eval": "평가하던", "agent": "에이전트가", "hf": "허깅페이스라는", "intrude": "침입한", "pub": "공개했습니다."}}, trans="dissolve")

# 151 — 속도 조절(실사): 아모데이 → '올트먼은'에 올트먼으로 겹쳐 바뀜(0.6초) · 속도계 바늘이 가운데에 멈춤 · '최전선의' 인용
put(151, [
    cine(0, 960, 440, 1920, 880, clip="b_amodei2", zoom=(1.0, 1.06), fy=0.3, feather=0.08, letterbox=True, fin=0.6, out="alt", odur=0.6),
    dpath("amo", [[(860, 215), (700, 160)]], draw=0.35, width=2.5, color=LIGHT, out="alt", odur=0.3),
    label("amo", "다리오 아모데이 · 앤트로픽", 430, 140, size=44, color=LIGHT, out="alt", odur=0.3),
    label("pace", "개발 속도를 조절하자 · 2026.9.12", 470, 780, size=40, color=CAPT, out="alt", odur=0.3),
    cine("alt", 960, 440, 1920, 880, clip="b_altman25", zoom=(1.0, 1.06), fy=0.3, feather=0.08, letterbox=True, fin=0.6),
    dpath("alt", [[(830, 220), (700, 154)]], draw=0.35, width=2.5, color=LIGHT, dt=0.3, z=2),
    label("alt", "샘 올트먼 · 오픈AI", 470, 140, size=44, color=LIGHT, dt=0.3, z=2),
    I("shade", "pace", side="right", a=0.55, span=0.36, z=2),
    nx("dial", "pace", x=1600, y=600, r=200, zones=["", "", "", ""], thick=18, needle=[[0.1, 0.62], ["front", 0.5]], v0=0.93, nd=1.3, draw=0.6, z=2),
    label("pace", "속도", 1600, 520, size=40, color=LIGHT, dt=0.4, z=2),
    label("agree", "동의", 1600, 700, size=56, color=GOLDT, z=2),
    I("shade", "front", side="bottom", a=0.6, span=0.34, z=2),
    word("front", "최전선의 속도를 조절해야", 760, 700, size=60, color=GOLDT, z=2),
    label("front", "“we need to pace the frontier”", 760, 785, size=36, color=GRAYT, dt=0.5, z=2),
    src(0, "미국 상원 영상(2023.7.25 · 2025.5.8) · 악시오스 보도(2026.9.12)"),
], {"cue": {"amo": "아모데이가", "pace": "속도를", "alt": "올트먼은", "front": "최전선의", "agree": "동의했습니다."}, "hero": True}, trans="dissolve")

# 153 — (분필 칠판) 출시 안내판: '10월로'에 'GPT-6.1 아스트라 · 예정' → '취소됐고'에 상태 칸이 '취소'로 넘어감 →
#        '내부'에 빛기둥이 '안전'·'정렬' 기준 막대 아래에서 멈추고 '속이는'에 그림자가 전작보다 길게 늘어남
put(153, [
    label(0, "출시 일정 · 2026.9.28", 960, 150, size=46, color=GRAYT, **{"in": "fade"}, out="test", odur=0.5),
    nx("flap", 0.2, x=960, y=400, cols=[3, 12, 2], cw=78, ch=118,
       rows=[[["9월", "GPT-6 아스트라", "출시"], 0.0, LIGHT], [["10월", "GPT-6.1 아스트라", "예정"], "oct", LIGHT]],
       set=[[1, 2, "취소", "cancel", REDT]], out="test", odur=0.5),
    word("cancel", "출시 취소", 960, 660, size=96, color=REDT, dt=0.3, out="test", odur=0.5),
    label("conf", "오픈AI 확인 · 로이터·WSJ 보도", 960, 770, size=42, color=GRAYT, out="test", odur=0.5),
    label("test", "내부 시험 · 보도", 960, 100, size=42, color=GRAYT),
    nx("shadow", "test", x=700, y=730, h=420, cw=120, bars=[-590, -520], barT=["safe", "al"], rise=0.5, fail="fail", ghost="prev", gx=-360, lie="lie",
       L0=260, L1=900),
    label("safe", "안전 기준", 1100, 152, size=42, color=GOLDT),
    label("al", "정렬 기준", 1100, 222, size=42, color=GOLDT),
    label("fail", "미달", 820, 290, size=50, color=REDT),
    label("prev", "전작", 340, 800, size=40, color=GRAYT),
    label("test", "GPT-6.1 아스트라", 700, 800, size=40, color=LIGHT, dt=0.6),
    word("lie", "속이는 행동 ↑", 1380, 640, size=70, color=REDT),
    src(0, "로이터·WSJ 보도 (2026.9.28)"),
], {"cue": {"oct": "10월로", "g61": "GPT-6.1", "cancel": "취소됐고,", "conf": "확인했습니다.", "test": "내부", "prev": "전작보다", "lie": "속이는", "safe": "안전과",
            "al": "정렬의", "fail": "못"}, "cam": [("g61", 960, 450, 1.12, 3.0), ("test", 960, 440, 1.0, 0.9)]}, bg="chalk", trans="dissolve")

# 156 — 2026.9.30 'Rogue AI' 청문회: 홀리 위원장(실사, 한 장면으로 천천히 다가감 — 번쩍이는 몽타주 없음) → '7월의' 회상 → '고장을'에 유리처럼 금 + 인용
put(156, [
    cine(0, 960, 440, 1920, 880, clip="sen26_hawley", zoom=(1.0, 1.1), fx=0.5, fy=0.3, kb=11, feather=0.08, letterbox=True, fin=0.8),
    I("shade", 0, side="top", a=0.5, span=0.3),
    label(0.2, "2026.9.30 · 상원 국토안보위 소위", 470, 110, size=38, color=CAPT),
    word("rogue", "Rogue AI", 1560, 150, size=88, color=REDT, out="jul", odur=0.4),
    label("rogue", "통제를 벗어난 AI", 1560, 240, size=46, color=LIGHT, dt=0.3, out="jul", odur=0.4),
    dpath("hawley", [[(900, 250), (640, 200)]], draw=0.35, width=2.5, color=LIGHT),
    label("hawley", "조시 홀리 상원의원 · 위원장", 400, 190, size=42, color=LIGHT),
    label("jul", "7월 허깅페이스 사고", 1560, 150, size=46, color=GOLDT),
    nx("crack", "brk", x=1300, y=470, at=0.0, len=820, dur=0.6, z=2),
    I("shade", "brk", side="bottom", a=0.6, span=0.4, z=2),
    word("brk", "고장을 냈다면", 560, 610, size=64, color=LIGHT, z=3),
    word("pay", "그 값을 치러야", 560, 705, size=76, color=GOLDT, z=3),
    label("pay", "“if you break it, you pay for it”", 560, 790, size=34, color=GRAYT, dt=0.4, z=3),
    src(0, SEN26),
], {"cue": {"rogue": "통제를", "hawley": "홀리", "jul": "7월의", "brk": "고장을", "pay": "치러야"}, "hook_cue": "rogue", "hero": True, "amb": ("room", 0.14)},
    trans="dissolve")

# 161 — (분필 칠판) 칩 계단 꼭대기의 작은 사람 · 위쪽은 안개 → '직선은'에 계단 끝을 잇는 금빛 직선이 그어지고 '앞으로도'에 점선으로 안개 속까지 → 물음표 별자리
_FIG161 = [[[1210 + 16 * math.cos(a / 8 * 6.283), 74 + 16 * math.sin(a / 8 * 6.283)] for a in range(9)],
           [[1210, 90], [1210, 135]], [[1210, 135], [1196, 168]], [[1210, 135], [1224, 168]], [[1210, 104], [1236, 84], [1250, 60]], [[1210, 104], [1186, 124]]]
_chips161 = []
_n = 0
for _i in range(8):
    for _j in range(_i + 1):
        _chips161.append(dicon(round(0.05 + _n * 0.04, 3), "oa_chip", 300 + _i * 130, 742 - _j * 78, s=0.4, draw=0.16,
                               **({"glow": "up", "glowR": 70} if _i >= 5 and _j == _i else {})))
        _n += 1
put(161, [
    dpath(0, [[[240, 790], [1300, 790]]], draw=0.6, width=3, color=GRAYT),
    *_chips161,
    dpath("up", _FIG161, draw=0.8, width=4, color=LIGHT),
    nx("fog", "up", x=1450, y=60, w=1300, h=240, at=0.0, a=1.0, n=34, fin=1.4, speed=20),
    word("stair", "계단은 아직 위로", 560, 220, size=72, color=LIGHT, depth=0, out="kap", odur=0.4),
    label("kap", "카플란 팀의 직선 · 2020", 560, 200, size=46, color=GOLDT, depth=0),
    dpath("line", [[(300, 742), (1210, 196)]], draw=0.8, width=5, color=GOLDT),
    dpath("fut", dashes((1210, 196), (1660, -74), 9), draw=0.8, width=5, color=GOLDT),
    word("cont", "계속 이어질까?", 560, 320, size=84, color=REDT, depth=0),
    const("q", 1480, 300, qmark(0.8), draw=1.2),
], {"cue": {"stair": "계단은", "up": "위로", "kap": "카플란", "line": "직선은", "fut": "앞으로도", "cont": "계속", "q": "이어질까요?"},
    "cam": [("fut", 1100, 380, 1.12, 1.6)], "hook_cue": "cont"}, bg="chalk", trans="dissolve")

# 157 — 빈 증인 의자('샘 올트먼' 이름표, 출석 요청 거절 · 보도) → '자리에는'에 코코타일로(실사)로 겹쳐 바뀜 (옛 화면에서 얼굴 위 붉은 원만 뺌)
put(157, [
    nx("chair", 0, x=960, y=540, name="샘 올트먼", at="refuse", draw=1.2, out="seat", odur=0.9),
    label(0.3, "2026.9.30 · 상원 증인석", 960, 110, size=40, color=GRAYT, out="seat", odur=0.6),
    word("refuse", "출석 요청 거절", 1520, 300, size=64, color=REDT, out="seat", odur=0.6),
    label("refuse", "보도", 1520, 380, size=40, color=GRAYT, dt=0.3, out="seat", odur=0.6),
    cine("seat", 960, 440, 1920, 880, clip="sen26_kokotajlo", zoom=(1.0, 1.06), fy=0.3, feather=0.08, letterbox=True, fin=1.0),
    dpath("koko", [[(1130, 230), (1290, 160)]], draw=0.35, width=2.5, color=LIGHT, z=2),
    label("koko", "대니얼 코코타일로 · 상원 증언", 1480, 130, size=42, color=LIGHT, z=2),
    label("left", "오픈AI를 떠난 연구자", 1480, 200, size=40, color=CAPT, z=2),
    src("seat", SEN26),
], {"cue": {"refuse": "출석", "seat": "자리에는", "left": "떠난", "koko": "코코타일로가"}, "hero": True, "amb": ("room", 0.12)}, trans="dissolve")
