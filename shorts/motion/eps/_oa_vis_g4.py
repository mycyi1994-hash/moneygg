"""오픈AI 편 화면 g4 (영상미 3판: 맞춤 은유 · 실제 자료 · 변하는 움직임) — 대본 위치 pos 94~120, k = 100, 102, 103, 104, 105, 107, 108, 109, 110, 111, 112, 113, 114, 115, 116, 117, 118, 119, 120, 122, 124, 125, 126, 127, 128, 129, 132.
견본 = _oa_vis_mj.py (첫 1분 39초, 사용자 승인 판). 안내 = scratchpad/p2/brief_noir3.md. 공통 조각 = _oa_nx.py, 이 구간 전용 조각 = web/scenes/paper_noir_g4.js (nxg4_…).
사실·숫자·이름·날짜·출처 글은 옛 화면(_oa_vis_na~ne.py → _oa_vis_a~e.py, 1차 자료로 확인한 것) 그대로.

흐름 (한 줄로 이어지는 모티프)
- 닷새의 끝(100~105): 밤 들판의 오픈AI 건물(꼭대기 층 빈 의자 창) — 올트먼 메달이 밖에서 협상 → 더 큰 마이크로소프트 건물이 솟고
  두 메달이 그리로 날아감 → 그 건물 속 770개의 빛 점 중 700개 넘게 금빛이 되어 편지로 날아가 서명 → 편지 속 수츠케버 이름 → 같은 밤 풍경,
  메달이 돌아와 빈 의자 창에 금빛.
- 남은 것(108~113): 토너(실사 화면 가득) → 간판('아주아주 조심')을 뒤에서 미는 '이윤'·'시장의 압박' 톱니 → 땅 위 '소통' 아래 땅속,
  칩 탑과 금화 기둥이 '첫 약속' 주춧돌을 누르다 금이 감 → 수츠케버 사진이 분필 선으로 바뀌며 떠나고 SSI 한 줄기 빛 →
  '믿음' 실에 매달린 문(1장 모티프 부름)의 매다는 점이 수츠케버에게서 올트먼에게로 옮겨 감.
- 뼈대(114~118): 청사진 위 옛 구조 뼈대가 떨어져 나와 다시 짜임 → 길이 방향을 틂 → 금화가 26%·27% 쐐기로 쪼개짐 →
  정관이라는 둑 사이를 흐르는 금빛 강 → 2015년 약속의 곧은 선이 금화 둘레로 모양을 바꿈.
- 소송(119~127): 머스크(실사) 앞에서 기우는 금빛 흐름을 붉은 선이 막음 → 소장(실사 문서) '이타심 대 탐욕' → 오클랜드 법원(실사)
  → 배심원석 아홉 자리 + 두 시간 못 미쳐 멈춘 시계 → 모래가 다 내려간 모래시계 앞에 늦게 도착한 소장 카드, 끈으로 묶인 채 열리지 않은 '약속' 서류
  → 소장이 가라앉고 항소의 계단 → 달력 칸 속 작은 톱니 → 묶인 서류가 별빛 속에 떠 있음.
- 다음 계단(128~132): 칩 계단(칩 하나 = 학습 계산 10배, 1장 모티프 부름)과 점선 '다음 칸' → 5장 별자리 계단의 가장 밝은 별 GPT-5
  → 같은 계단에서 GPT-5 칸이 솟다가 GPT-4.5 높이에 못 미쳐 멈춤('덜').
"""
import math

from ._kit import I
from ._oa import V, num
from ._oa_nx import (cine, const, dicon, dpath, flow, gate, ground, hang, mline, morph, net, orb, plane, qmark, rain, scale, space, tower,
                     trace)
from ._oa_nx import phone as nphone
from ._oa_vis_mj import label, src, word

LIGHT, GOLDT, REDT, GRAYT = "#f3efe6", "#e8c75a", "#d0655b", "#a7a296"
CAPT = "#d9d3c4"                                   # 실사 위 이름표 (밝은 회색)
TEAL = "#7fb3c8"                                   # 선 전용 (글에는 안 씀)

VIS = {}

# 이 파일의 맞춤 조각에서 cue 이름을 받는 칸 (자막에 없는 cue 를 막음 — 엔진은 모르는 cue 를 0초로 처리함)
_CUE1 = {"lit", "ceoOn", "gold", "mv", "ghost", "glow", "sink", "go", "fast", "crack", "grow", "at", "sweep", "seal", "tie", "dim"}
_CUEL = {"scan": (0,), "next": (1,), "fig": (1, 2), "level": (1,), "run": (0, 1), "riseMark": (0,)}


def _cues_in(it: dict) -> list:
    out = []
    for k, v in it.items():
        if k in _CUE1 and isinstance(v, str):
            out.append(v)
        elif k == "rise":
            if isinstance(v, str):
                out.append(v)
            elif isinstance(v, (list, tuple)):
                out += [v[i] for i in (1, 2) if len(v) > i and isinstance(v[i], str)]
        elif k in _CUEL and isinstance(v, (list, tuple)):
            out += [v[i] for i in _CUEL[k] if len(v) > i and isinstance(v[i], str)]
        elif k == "gears":
            out += [g[6] for g in v if len(g) > 6 and isinstance(g[6], str)]
        elif k == "cols" and it.get("type") == "nxg4_stair":
            out += [c[2] for c in v if len(c) > 2 and isinstance(c[2], str)]
        elif k == "slices":
            out += [s[3] for s in v if len(s) > 3 and isinstance(s[3], str)]
    return out


def put(k, items, kw=None, **vk):
    cue = (kw or {}).get("cue") or {}
    for it in items:
        for c in _cues_in(it):
            assert c in cue, f"g4 k={k}: 조각 {it.get('type')} 의 cue '{c}' 가 cue={{…}} 에 없음"
    VIS[k] = {"vis": V(items, **vk), "kw": kw or {}}


# ---------------------------------------------------------------- 맞춤 조각 (JS: web/scenes/paper_noir_g4.js)
def _n(**kw):
    return {"in": "none", **kw}


def hq(t, x, y, **kw):
    """분필빛 사무실 건물 (x, y = 바닥 가운데)."""
    return I("nxg4_hq", t, x=x, y=y, **_n(**kw))


def face(t, img, x, y, r=100, **kw):
    """둥근(rect=[w,h] 면 네모) 인물 사진 메달. to=[x,y] + mv=cue 로 날아감."""
    return I("nxg4_face", t, img=img, x=x, y=y, r=r, **_n(**kw))


def letter(t, x, y, **kw):
    return I("nxg4_letter", t, x=x, y=y, **_n(**kw))


def gears(t, gl, **kw):
    return I("nxg4_gears", t, x=0, y=0, gears=[list(g) for g in gl], **_n(**kw))


def slab(t, x, y, **kw):
    return I("nxg4_slab", t, x=x, y=y, **_n(**kw))


def coins(t, x, y, **kw):
    return I("nxg4_coins", t, x=x, y=y, **_n(**kw))


def pmorph(t, a, b, **kw):
    return I("nxg4_pmorph", t, x=0, y=0, a=[[list(p) for p in ps] for ps in a], b=[[list(p) for p in ps] for ps in b], **_n(**kw))


def coin(t, x, y, **kw):
    return I("nxg4_coin", t, x=x, y=y, **_n(**kw))


def glass(t, x, y, **kw):
    return I("nxg4_glass", t, x=x, y=y, **_n(**kw))


def clock(t, x, y, **kw):
    return I("nxg4_clock", t, x=x, y=y, **_n(**kw))


def stair(t, x, y, cols, **kw):
    return I("nxg4_stair", t, x=x, y=y, cols=[list(c) for c in cols], **_n(**kw))


def hang2(t, x, y, **kw):
    return I("nxg4_hang2", t, x=x, y=y, **_n(**kw))


def doc(t, x, y, **kw):
    return I("nxg4_doc", t, x=x, y=y, **_n(**kw))


def route(t, paths, **kw):
    return I("nxg4_route", t, x=0, y=0, paths=[[list(p) for p in ps] for ps in paths], **_n(**kw))


def still(t, s, x, y, size=46, color=LIGHT, font="hand", **kw):
    """이어지는 장면(cut)에서 이미 떠 있던 글: 등장 효과 없이."""
    return I("text", t, s=s, x=x, y=y, size=round(size * 1.2) if (font == "hand" and size < 56) else size, font=font, color=color, **_n(**kw))


def dots(t, xs, y, color=GOLDT, step=0.18, size=34):
    return [I("text", t, s="●", x=x, y=y, size=size, font="sans", color=color, dt=round(i * step, 2), enter="fade") for i, x in enumerate(xs)]


def circ(cx, cy, r, n=48, a0=-90):
    return [(round(cx + r * math.cos(math.radians(a0 + 360 * i / n)), 1), round(cy + r * math.sin(math.radians(a0 + 360 * i / n)), 1)) for i in range(n + 1)]


def box(cx, cy, w, h):
    return [(cx - w / 2, cy - h / 2), (cx + w / 2, cy - h / 2), (cx + w / 2, cy + h / 2), (cx - w / 2, cy + h / 2), (cx - w / 2, cy - h / 2)]


# ---------------------------------------------------------------- 자료 · 출처
SEN24 = "영상: 미국 상원 법사위원회 (2024.9.17)"
JUR = "Photo: Steve Jurvetson, CC BY 2.0"
TC = "Photo: Village Global (Flickr), CC BY 2.0"
SIM = "Image: The Simulation #361, CC BY 3.0"
COURT = "법원 기록: Musk v. Altman, N.D. Cal. 4:24-cv-04722 (공개 기록)"
LOC = "Photo: Carol M. Highsmith, Library of Congress (퍼블릭 도메인)"
EPOCH = "자료: Epoch AI (CC BY 4.0) — 학습 계산 추정"
ALT = {"zoom": 2.6, "fx": 0.52, "fy": 0.41}       # altman22 (Village Global 2022, CC BY 2.0) 얼굴 — 둥근 메달 (얼굴 = 사진의 0.52, 0.43; 쇼츠에서 화면으로 맞춘 값)
BRO = {"zoom": 1.45, "fx": 0.56, "fy": 0.4}        # brockman (2019) 얼굴
ILYA = {"zoom": (2.8, 2.95), "fx": 0.597, "fy": 0.645}   # 2014 스탠퍼드 패널 사진의 수츠케버 (얼굴 = 사진의 0.597, 0.613)
ILYA_W = {"zoom": (2.6, 2.7), "fx": 0.597, "fy": 0.60}    # 같은 사진, 세로로 긴 틀(104)
ILYA_F = {"zoom": 9.0, "fx": 0.597, "fy": 0.615}          # 같은 사진, 둥근 메달

# 닷새 풍경 (100 · 102 · 105 같은 자리): 밤 들판, 왼쪽 가운데 오픈AI 건물, 오른쪽에 (102부터) 마이크로소프트 건물
HY = 690
OAX, OAY = 820, 700                                # 오픈AI 건물 바닥 가운데
CEO = (820, 348)                                   # 꼭대기 층 빈 의자 창 가운데
MSX = 1480
_OA = dict(w=420, h=520, floors=4, cols=4, on=0.3, ceo=True, sign=True, seed=5)
OA_SIGN = (820, 262)                               # 간판 글 자리
_MS = dict(w=560, h=680, floors=8, cols=6, on=0.32, sign=True, seed=9)
_NIGHT = [space(0, seed=41, drift=2, a=0.5, n=220), ground(0, hy=HY, speed=0.03, a=0.55)]
ALT_AT = (300, 450)
BRO_AT = (520, 560)


# ===================================================================================================== 4장 닷새의 끝
# 100 — 주말, 회사 밖의 협상: 빈 의자 창이 있는 건물 · 밖의 올트먼 메달 · 점선 '돌아가는 길' 위로 빛이 오가며 협상
put(100, [
    *_NIGHT,
    hq(0, OAX, OAY, draw=1.0, lit=0.6, **_OA),
    word(0.6, "오픈AI", *OA_SIGN, size=60, color=LIGHT),
    label("wk", "11.18 (토) · 11.19 (일)", 400, 110, size=44, color=GRAYT),
    face("alt", "altman22", *ALT_AT, r=92, **ALT),
    label("alt", "샘 올트먼", ALT_AT[0], 590, size=42, color=LIGHT),
    route("back", [[(390, 430), (580, 380), (745, 352)]], draw=0.7, dash=True, color=GOLDT, width=3, arrow=True),
    flow("neg", 395, 440, 740, 350, n=34, speed=0.55, bend=0.12),
    flow("neg", 740, 362, 395, 455, n=26, speed=0.42, bend=-0.1, color="#efe8d8", seed=5),
    word("neg", "복귀 협상", 1450, 330, size=100, color=LIGHT),
    src(0, TC),
], {"cue": {"wk": "주말", "alt": "올트먼의", "back": "복귀를", "neg": "협상이"}, "amb": ("office", 0.1)}, trans="dissolve")

# 102 — 11.20(월) 일은 더 커졌다: 같은 자리에서 '커졌습니다'에 거대한 마이크로소프트 건물이 땅에서 솟고, 두 메달이 그리로 날아가 창이 금빛
put(102, [
    *_NIGHT,
    hq(0, OAX, OAY, draw=0.01, lit=-1.0, **_OA),
    still(0, "오픈AI", *OA_SIGN, size=60, font="serif"),
    still(0, "샘 올트먼", ALT_AT[0], 590, size=42, out="team"),
    label("d20", "11.20 (월)", 330, 110, size=52, color=GOLDT),
    hq("big", MSX, OAY, draw=0.01, lit=-1.0, rise="big", gold="join", **_MS),
    face(0, "altman22", *ALT_AT, r=92, fin=0.01, to=[MSX - 70, 520], mv="team", md=1.5, bend=170, s1=0.55, **ALT),
    word("msw", "마이크로소프트", MSX, 115, size=66, color=LIGHT),
    label("ms", "발표: 사티아 나델라 CEO", MSX, 790, size=40, color=GRAYT, out="join"),
    face("bro", "brockman", *BRO_AT, r=80, to=[MSX + 70, 540], mv="team", md=1.7, bend=140, s1=0.6, **BRO),
    label("bro", "그레그 브록먼", BRO_AT[0], 690, size=40, color=LIGHT, out="team"),
    label("join", "새 AI 연구팀 합류", MSX, 790, size=52, color=GOLDT),
    src(0, f"{TC} · {SIM}"),
], {"cue": {"d20": "20일,", "big": "커졌습니다.", "msw": "마이크로소프트의", "ms": "나델라가", "bro": "브록먼이", "team": "새", "join": "합류한다고"},
    "hook_cue": "join", "hero": True, "cam": [("big", 1010, 440, 0.94, 1.4)]}, trans="cut")

# 103 — 같은 날, 건물 속 770개의 빛 점 → 700명 넘게 금빛 → 편지로 날아가 서명 줄이 됨 (건물 창으로 빨려 들어가는 전환)
put(103, [
    space(0, seed=43, drift=2, a=0.45, n=180),
    letter(0, 700, 480, n=770, cols=35, gap=21, n1=710, lit="seven", ldur=1.3, go="quit", gdur=1.6, page=[1490, 480, 400, 540], rows=16),
    label(0.2, "11.20 (월) · 같은 날", 1490, 95, size=40, color=GRAYT),
    label("all", "직원 770명", 700, 780, size=48, color=LIGHT),
    word("seven", "700명 넘게", 700, 190, size=90, color=GOLDT),
    label("letter", "물러나지 않으면 → 마이크로소프트로", 1490, 180, size=42, color=LIGHT),
], {"cue": {"all": "770명", "seven": "700명이", "quit": "물러나지", "letter": "마이크로소프트로"}}, trans="zoom", zoomAt=[OAX, 540])

# 104 — 편지 속으로: 서명 줄 사이 '일리야 수츠케버'에 붉은 동그라미 → 카메라가 물러나며 그의 실제 사진 → '깊이 후회합니다'
put(104, [
    doc(0, 560, 440, w=620, h=780, lines=12, sig=True, skip=[5], draw=0.01, seed=21),
    label("ilya", "일리야 수츠케버", 560, 458, size=62, color=LIGHT),
    I("circle", "ilya", dt=0.35, x=560, y=438, rx=250, ry=52, color=REDT, width=5),
    cine("he", 1390, 440, 1000, 880, img="sutskever", feather=0.2, fin=0.8, **ILYA_W),
    I("shade", "he", side="bottom", a=0.6, span=0.2),
    label("he", "일리야 수츠케버 · 2014년 사진", 1390, 805, size=34, color=CAPT),
    word("regret", "깊이 후회합니다", 1390, 215, size=88, color=GOLDT),
    label("regret", "“I deeply regret my participation” · X, 2023.11.20", 1390, 300, size=32, color="#cfc6b2", dt=0.5),
    src("he", JUR),
], {"cue": {"ilya": "수츠케버의", "he": "그는", "regret": "후회한다며"}, "hero": True,
    "cam": [(0.0, 560, 440, 1.3, 0.05), ("he", 960, 440, 1.0, 1.3)]}, trans="zoom", zoomAt=[1490, 580])

# 105 — 11.21(화) 밤, 같은 풍경: 마이크로소프트 쪽 메달이 '돌아오기로'에 호를 그리며 돌아와 빈 의자 창에 금빛 · 닷새 눈금
put(105, [
    *_NIGHT,
    hq(0, OAX, OAY, draw=0.01, lit=-1.0, ceoOn="ann", **_OA),
    still(0, "오픈AI", *OA_SIGN, size=60, font="serif"),
    hq(0, MSX, OAY, draw=0.01, lit=-1.0, gold=-1.0, **_MS),
    still(0, "마이크로소프트", MSX, 115, size=66, font="serif"),
    face(0, "altman22", MSX - 70, 520, r=51, to=list(CEO), mv="back", md=1.5, bend=130, s1=0.9, fade1=1.0, **ALT),
    label("night", "11.21 (화) 밤", 330, 110, size=52, color=GOLDT),
    word("ceo", "올트먼 CEO 복귀", 330, 300, size=60, color=LIGHT),
    label("agree", "원칙적 합의 · 오픈AI 발표", 330, 380, size=40, color=GRAYT),
    dpath("five", [[(120, 770), (540, 770)]], draw=0.6, width=3, color="#cfc9bb"),
    *dots("five", [120, 225, 330, 435, 540], 782),
    label("five", "해임 닷새 만", 330, 720, size=50, color=GOLDT, dt=0.6),
], {"cue": {"night": "밤,", "ceo": "CEO로", "back": "돌아오기로", "agree": "원칙적으로", "ann": "발표했습니다.", "five": "닷새"}, "hook_cue": "five",
    "hero": True}, trans="dissolve")

# 107 — 석 달여 뒤(분필 칠판): 시간 선이 2024.3 까지 → 돋보기가 조사 서류를 훑고 금빛 봉인 → 두 사람 메달 → 금빛 길이 앞으로 이어짐
put(107, [
    route(0, [[(160, 640), (800, 640)]], draw=1.6, color="#cfc9bb", width=3),
    dpath(0.3, [[(x, 624), (x, 656)] for x in (160, 320, 480, 640, 800)], draw=1.2, width=3),
    label(0.1, "2023.11", 160, 710, size=40, color=GRAYT),
    label("y24", "2024.3", 800, 710, size=46, color=GOLDT),
    doc(0.4, 800, 330, w=350, h=450, lines=9, draw=0.6, scan=["y24", 1.9], seal="done"),
    label("inv", "외부 조사", 440, 300, size=60, color=LIGHT),
    label("done", "2024.3.8 · 오픈AI 발표", 800, 598, size=36, color=GRAYT),
    label("not", "안전·개발 속도·재무 때문이 아니라", 380, 420, size=38, color=GRAYT),
    word("trust", "신뢰가 무너진 데서", 380, 505, size=58, color=REDT),
    face("two", "altman22", 1270, 430, r=112, **ALT),
    label("two", "샘 올트먼", 1270, 600, size=40, color=LIGHT),
    face("bro", "brockman", 1560, 430, r=112, **BRO),
    label("bro", "그레그 브록먼", 1560, 600, size=40, color=LIGHT),
    route("lead", [[(800, 640), (1850, 640)]], draw=1.2, color=GOLDT, width=5, arrow=True),
    word("lead", "회사를 계속 이끎", 1415, 230, size=72, color=GOLDT),
    src("two", f"{TC} · {SIM}"),
], {"cue": {"y24": "2024년", "inv": "외부", "done": "마무리된", "not": "안전이나", "trust": "신뢰가", "two": "올트먼과", "bro": "브록먼은", "lead": "이끌게"}, "hero": True},
    bg="chalk", trans="dissolve")

# 108 — 질문(우주): 닷새가 다섯 개의 별로 이어짐
put(108, [
    space(0, seed=59, drift=4),
    const(0, 960, 300, [(-320, 0), (-160, 0), (0, 0), (160, 0), (320, 0)], draw=1.0),
    label(0.4, "2023.11.17 ~ 11.21", 960, 220, size=40, color=GRAYT),
    word(0.2, "이 닷새는 무엇을 남겼을까?", 960, 560, size=88, color=LIGHT),
], {"cue": {}, "cam": [(0.0, 960, 440, 1.0, 0.05), (0.3, 960, 420, 1.08, 2.4)]}, trans="dissolve")

# ===================================================================================================== 남은 것: 오래된 긴장
# 109 — 헬렌 토너(2024.9.17 상원 청문회, 실사 화면 가득): 다가가며 얼굴 원 + 이름표, 아래에 '솔직하게 풀면?'
put(109, [
    cine(0, 960, 440, 1920, 880, clip="sen24_toner", zoom=(1.0, 1.2), fx=0.5, fy=0.22, feather=0.06, letterbox=True, kb=8),
    label(0.4, "2024.9.17 · 미국 상원 법사위원회", 380, 110, size=38, color=CAPT),
    I("circle", "toner", x=958, y=332, rx=112, ry=142, color=REDT, width=5),
    dpath("toner", [[(1062, 262), (1230, 158)]], draw=0.35, width=2.5, color=LIGHT),
    label("toner", "헬렌 토너 · 해임 당시 오픈AI 이사", 1500, 140, size=40, color=LIGHT),
    I("shade", "ai", side="bottom", a=0.62, span=0.42),
    label("ai", "AI 회사들의 말을", 960, 640, size=46, color=LIGHT),
    word("swap", "솔직하게 풀면?", 960, 752, size=84, color=GOLDT),
    I("underline", "pinch", x=960, y=795, w=600, color=REDT, width=7),
    src(0, SEN24),
], {"cue": {"toner": "헬렌", "ai": "AI", "swap": "솔직하게", "pinch": "꼬집었습니다."}, "hero": True, "amb": ("room", 0.14)}, trans="dissolve")

# 110 — 간판과 톱니: 앞의 금빛 간판('걱정 마라' → '아주아주 조심하고 있다')을 뒤에서 '이윤'·'시장의 압박' 톱니가 막대로 움직임
_G1, _G2 = (800, 610, 180), (1123, 528, 130)
put(110, [
    label(0.1, "헬렌 토너가 비꼬아 바꿔 말한 AI 회사의 말", 960, 62, size=34, color=REDT),
    dpath(0, [box(960, 180, 1080, 190)], draw=0.7, width=4, color=GOLDT),
    word(0.05, "“걱정 마라.”", 960, 212, size=92, color=LIGHT, out="prom"),
    word("prom", "그러니 약속한다,", 960, 208, size=78, color=LIGHT, out="safe"),
    word("safe", "“아주아주 조심하고 있다.”", 960, 212, size=76, color=GOLDT),
    gears("dec", [(*_G1, 16, "이윤", GOLDT, "dec", 80), (*_G2, 12, ["시장의", "압박"], REDT, "comp", 46)], fast="comp", fx=3.2,
          rod=[_G1[0], 276], spin=0.55),
    label(0.2, "2024.9.17 미국 상원", 1590, 800, size=34, color=GRAYT),
], {"cue": {"dec": "결정을", "profit": "이윤과,", "comp": "경쟁사보다", "prom": "그러니", "safe": "아주아주"}, "hero": True, "amb": ("room", 0.1)},
    trans="dissolve")

# 111 — (분필 칠판) 땅 위 '소통' → 카메라가 땅속으로: 칩 탑(크기)과 금화 기둥(돈)이 '첫 약속' 주춧돌을 누르다 금이 감
put(111, [
    dpath(0, [[(120, 300), (1800, 300)]], draw=0.8, width=3, color="#cfc9bb"),
    label(0.1, "이사회가 밝힌 해임 이유", 960, 80, size=44, color=GRAYT, out="old"),
    word("reason", "소통", 960, 208, size=110, color=LIGHT, out="old"),
    label("reason", "“not consistently candid” · 2023.11.17", 960, 272, size=32, color=GRAYT, dt=0.4, out="old"),
    word("old", "더 오래된 긴장", 960, 190, size=90, color=REDT),
    slab("old", 960, 742, w=1180, h=110, text="2015 · 비영리라는 첫 약속", size=50, lit="np", crack="clash", cx=0, dt=1.3),   # 카메라가 다 물러난 뒤 나타남
    *[dicon("size", "oa_chip", 360 + i * 105, 645 - j * 84, s=0.5, draw=0.2, dt=round((i * (i + 1) / 2 + j) * 0.09, 2)) for i in range(4) for j in range(i + 1)],
    label("size", "크기", 330, 500, size=60, color=LIGHT, dt=0.3),
    coins("money", 1290, 687, n=16, grow="money", gdur=1.3, rx=100, th=20),
    label("money", "돈", 1490, 420, size=64, color=GOLDT),
], {"cue": {"reason": "이유는", "old": "오래된", "size": "크기를", "money": "돈이", "np": "비영리라는", "clash": "부딪혀"},
    "cam": [(0.0, 960, 300, 1.25, 0.05), ("old", 960, 440, 1.0, 1.6)]}, bg="chalk", trans="dissolve")

# 112 — 2024.5 수츠케버가 떠남: 큰 실사 사진이 '떠났습니다'에 분필 선 그림으로 바뀌고 → 한 달 뒤 → 한 줄기 청록 빛 'SSI'
put(112, [
    trace(0, 600, 430, 960, 760, img="sutskever", at="leave", dur=1.6, **ILYA),
    I("circle", "ilya", x=600, y=360, rx=74, ry=92, color=REDT, width=5),
    label(0.1, "2024.5", 600, 105, size=52, color=GOLDT),
    label("leave", "오픈AI를 떠남", 600, 172, size=50, color=REDT),
    label("ilya", "일리야 수츠케버 · 2014년 사진", 600, 800, size=36, color=CAPT),
    route("month", [[(1110, 430), (1310, 430)]], draw=0.6, color=LIGHT, width=4, arrow=True),
    label("month", "한 달 뒤 · 2024.6", 1210, 380, size=40, color=GRAYT),
    dpath("safe", [[(1590, 520), (1590, 250)]], draw=1.0, width=6, color=TEAL, glow="ssi", glowX=1590, glowY=250, glowR=170),
    label("safe", "안전한 초지능", 1590, 200, size=46, color=LIGHT),
    word("ssi", "SSI", 1590, 690, size=150, color=GOLDT),
    src(0, JUR),
], {"cue": {"ilya": "수츠케버는", "leave": "떠났습니다.", "month": "한", "safe": "안전한", "ssi": "SSI를"}, "hook_cue": "ssi"}, trans="dissolve")

# 113 — '믿음' 실에 매달린 문(1장 모티프 부름): 매다는 점이 분필 선으로 바랜 수츠케버에게서 올트먼에게로 옮겨 감
put(113, [
    space(0, seed=7, drift=3, a=0.55, n=260),
    face(0, "sutskever", 470, 200, r=125, glow="first", ghost="left", **ILYA_F),
    label(0.2, "일리야 수츠케버", 470, 50, size=38, color=GRAYT),
    hang2(0, 470, 340, len=320, r=100, to=[1450, 340], mv="bel", md=1.6, fray=True),
    label(0.3, "클수록 좋다는 믿음", 960, 150, size=56, color=GOLDT, out="alt"),
    face("then", "altman22", 1450, 200, r=125, glow="alt", **ALT),
    label("then", "샘 올트먼", 1450, 50, size=38, color=LIGHT),
    word("alt", "이제 올트먼의 몫", 960, 160, size=80, color=GOLDT),
    src(0, f"{JUR} · {TC}"),
], {"cue": {"first": "처음부터", "left": "떠난", "then": "그리고", "bel": "믿음은", "alt": "올트먼의"}, "hero": True}, trans="dissolve")

# ===================================================================================================== 뼈대를 다시 짜다
# 114 — (청사진) 옛 구조의 뼈대: 세 상자와 버팀대가 '다시'에 떨어져 나와 흩어짐
_B = [(960, 170, 560, 110), (960, 400, 560, 110), (960, 630, 560, 110)]
_A0 = [box(*b) for b in _B] + [[(960, 225), (960, 345)], [(960, 455), (960, 575)], [(720, 225), (860, 345)], [(1200, 225), (1060, 345)],
                               [(720, 455), (860, 575)], [(1200, 455), (1060, 575)]]
_OFF = [(-330, -40, -6), (110, 40, 5), (-250, 70, 4), (-60, -50, 0), (80, 40, 0), (-380, 0, 0), (250, -30, 0), (-400, 30, 0), (260, 40, 0)]


def _explode(ps, dx, dy, rot):
    cx, cy = sum(p[0] for p in ps) / len(ps), sum(p[1] for p in ps) / len(ps)
    a = math.radians(rot)
    return [(round(cx + dx + (x - cx) * math.cos(a) - (y - cy) * math.sin(a), 1), round(cy + dy + (x - cx) * math.sin(a) + (y - cy) * math.cos(a), 1)) for x, y in ps]


_A1 = [_explode(p, *o) for p, o in zip(_A0, _OFF)]
put(114, [
    pmorph(0, _A0, _A1, draw=1.0, at="again", dur=1.3, stagger=0.2, color=LIGHT, width=4, color2="#cfe0ea", dash2=True, width2=3),
    dpath("frame", _A0[3:], draw=0.6, width=5, color=GOLDT, out="again", odur=0.3),
    still(0.3, "비영리 오픈AI", 960, 186, size=50, font="serif", out="again", odur=0.5),
    still(0.5, "이익 상한 회사 (2019)", 960, 416, size=46, font="serif", out="again", odur=0.5),
    still(0.7, "마이크로소프트 · 투자자", 960, 646, size=46, font="serif", out="again", odur=0.5),
    word("again", "다시 짜기", 1650, 450, size=96, color=LIGHT),
], {"cue": {"back": "돌아온", "frame": "뼈대를", "again": "다시"}}, bg="blueprint", trans="dissolve")

# 115 — (청사진, 같은 자리) 2024.12 '바꿔야 하는 이유' 서류에서 길이 뻗어 나가다 → 2025.5 '방향을'에 붉은 길이 꺾여 '비영리가 계속 통제'로
put(115, [
    pmorph(0, _A1, _A1, draw=0.01, color="#6f8796", width=2, dash2=False, out="reason", odur=0.6),   # 흩어진 상자는 오래 떠 있지 않게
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
], {"cue": {"d1": "2024년", "reason": "이유를", "d2": "2025년", "np": "비영리", "control": "통제하도록", "turn": "방향을"}, "hook_cue": "turn"},
    bg="blueprint", trans="cut")

# 116 — 2025.10.28 재편: 금화 하나(공익법인 오픈AI 그룹)에서 26% 쐐기가 재단 쪽으로, 27% 쐐기가 마이크로소프트 쪽으로 떨어져 나감
put(116, [
    label("oct", "2025.10.28 · 재편 완료", 960, 80, size=46, color=GRAYT),
    coin(0.2, 960, 470, r=230, draw=1.0, slices=[[0.74, 1.0, "200,214,222", "p26", 150], [0.0, 0.27, "208,101,91", "p27", 150]]),
    word("pbc", "공익법인 오픈AI 그룹", 960, 805, size=58, color=LIGHT),
    label("np", "오픈AI 재단 (비영리)", 420, 230, size=46, color=LIGHT),
    num("p26", 26, 420, 350, size=100, color=LIGHT, v0=0, roll=0.8, pre="약 ", suf="%"),
    label("ms", "마이크로소프트", 1500, 230, size=46, color=LIGHT),
    num("p27", 27, 1500, 350, size=100, color=REDT, v0=0, roll=0.8, pre="약 ", suf="%"),
    label("rest", "나머지 약 47%", 1500, 640, size=44, color=GRAYT),
], {"cue": {"oct": "28일,", "np": "비영리", "pbc": "공익법인", "p26": "26%를,", "ms": "마이크로소프트가", "p27": "27%를", "rest": "갖는"}}, trans="dissolve")

# 117 — (분필 칠판) 공익법인: 금빛 강(돈)이 '정관에 적어 둔 공공의 목적'이라는 둑 사이로만 흐름
_UP = [(x, round(330 + 26 * math.sin(x / 260), 1)) for x in range(100, 1841, 58)]
_LO = [(x, round(570 + 26 * math.sin(x / 260 + 0.6), 1)) for x in range(100, 1841, 58)]
put(117, [
    word(0.1, "공익법인", 960, 150, size=96, color=LIGHT),
    flow("money", 60, 450, 1880, 452, n=280, speed=0.2, bend=0.0, w=160),
    label("money", "돈", 170, 470, size=56, color=GOLDT),
    dpath("char", [_UP, _LO], draw=1.0, width=4, color="#cfc9bb"),
    dpath("char", [[(x, y - 22), (x + 34, y - 22)] for x, y in _UP[2:-1:3]], draw=1.0, width=2, color="#8e8a82", dt=0.3),
    label("char", "정관에 적어 둔", 960, 650, size=44, color=GRAYT),
    label("public", "공공의 목적", 960, 268, size=56, color=LIGHT),
    dpath("keep", [_UP, _LO], draw=0.7, width=5, color=GOLDT),
], {"cue": {"money": "돈을", "char": "정관에", "public": "공공의", "keep": "지켜야"}}, bg="chalk", trans="dissolve")

# 118 — (우주) 2015년의 첫 문장: 그 아래 곧은 금빛 선이 '10년'에 휘어 금화 둘레(지분으로 나뉜 회사)로 모양을 바꿈
_LINE = [(round(360 + 1200 * i / 48, 1), 430) for i in range(49)]
_RING = circ(960, 630, 175, n=48)
put(118, [
    space(0, seed=61, drift=3, a=0.8),
    label(0.1, "오픈AI 창립 글 · 2015.12.11", 960, 105, size=42, color=GRAYT),
    word("fin", "재정적 이익에 얽매이지 않고", 960, 255, size=74, color=LIGHT),
    label("fin", "“unconstrained by a need to generate financial return”", 960, 335, size=34, color=GRAYT, dt=0.4),
    pmorph(0.3, [_LINE], [_RING], draw=1.0, at="ten", dur=1.8, stagger=0.25, color=GOLDT, width=5),
    dpath("shape", [[(960, 630), (round(960 + 175 * math.sin(math.radians(a)), 1), round(630 - 175 * math.cos(math.radians(a)), 1))] for a in (0, 97.2, 266.4)],
          draw=0.6, width=3, color=GOLDT),
    label("ten", "2015 → 2025", 1440, 655, size=56, color=GOLDT),
    label("shape", "10년 뒤, 모양이 바뀐 약속", 480, 655, size=44, color=REDT),
], {"cue": {"fin": "재정적", "ten": "10년", "shape": "모양을"}}, trans="dissolve")

# ===================================================================================================== 머스크 소송
# 119 — 일론 머스크(실사 화면 가득): 위쪽 금빛 흐름이 오른쪽(영리)으로 기울며 흐르다 '맞선'에 붉은 선이 막아섬 → 얼굴 원 + 이름표
put(119, [
    cine(0, 960, 440, 1920, 880, img="musk", zoom=(1.05, 1.55), fx=0.548, fy=0.47, feather=0.06, letterbox=True, kb=5.5),
    I("shade", 0, side="top", a=0.88, span=0.34),
    flow("lean", 80, 110, 1170, 190, n=130, speed=0.42, bend=0.03, w=30),
    flow("lean", 1190, 192, 1850, 250, n=70, speed=0.42, bend=0.03, w=30, out="stand"),
    label("lean", "영리 쪽으로", 1640, 120, size=44, color=GOLDT, out="stand"),
    dpath("stand", [[(1180, 70), (1180, 300)]], draw=0.4, width=9, color=REDT),
    label("suit", "소송", 1290, 170, size=56, color=REDT, dt=0.6),
    I("circle", "musk", x=960, y=426, rx=66, ry=82, color=REDT, width=5),
    I("shade", "musk", side="bottom", a=0.85, span=0.3),
    label("musk", "일론 머스크 · 오픈AI 공동 의장 (2015~2018)", 960, 762, size=46, color=GOLDT),
    label("musk", "2015년 'AI와 존재적 위험' 토론", 960, 815, size=30, color=CAPT, dt=0.3),
    src(0, "Photo: Robbie Shade, CC BY 2.0"),
], {"cue": {"lean": "기우는", "suit": "소송으로", "stand": "맞선", "musk": "일론"}, "hero": True}, trans="dissolve")

# 120 — 소장(실사 문서): 카메라가 'ELON MUSK v. SAMUEL ALTMAN' 쪽으로 다가가고, 오른쪽에 첫 문장 '이타심 대 탐욕'이 서로 맞섬
put(120, [
    cine(0, 700, 440, 1080, 860, img="court1", zoom=(1.2, 1.85), fx=0.2, fy=0.56, feather=0.12, kb=7, leak=False,
         grade="saturate(0.5) sepia(0.25) brightness(0.74) contrast(1.15)"),
    label("aug", "2024.8.5 · 연방 법원", 1580, 120, size=40, color=CAPT),
    label("aug", "캘리포니아 북부지구", 1580, 175, size=30, color=GRAYT, dt=0.2),
    label("first", "소장 첫 문장", 1560, 240, size=50, color=REDT),
    label("case", "“altruism versus greed”", 1560, 330, size=40, color=GRAYT),
    word("tale", "이타심", 1410, 460, size=96, color=LIGHT),
    label("tale", "대", 1560, 455, size=52, color=GRAYT, dt=0.25),
    word("tale", "탐욕", 1700, 460, size=96, color=REDT, dt=0.45),
    dpath("tale", [[(1260, 500), (1530, 500)]], draw=0.5, width=4, color="#cfc9bb"),
    dpath("tale", [[(1590, 500), (1800, 500)]], draw=0.5, width=4, color=REDT, dt=0.45),
    label("kyo", "교과서적인 이야기", 1560, 600, size=52, color=GOLDT),
    src(0, COURT),
], {"cue": {"aug": "8월,", "first": "첫", "case": "사건은", "tale": "이타심", "kyo": "교과서적인"}, "hook_cue": "tale", "hero": True}, trans="dissolve")

# 122 — 오클랜드 연방 법원(실사 화면 가득) → '5월'에 사진이 어둠으로 물러나고 분필 배심원석 아홉 자리 + 두 시간 못 미쳐 멈춘 시계
_SEATS = [(530 + c * 190, 480 + r * 100) for r in range(3) for c in range(3)]
put(122, [
    cine(0, 960, 440, 1920, 880, img="oakland_fed", zoom=(1.0, 1.15), feather=0.06, letterbox=True, kb=6, out="may", odur=0.8),
    I("shade", "apr", side="bottom", a=0.55, span=0.3, out="may"),
    label(0.4, "오클랜드 연방 법원 청사", 380, 110, size=38, color=CAPT, out="may"),
    label("apr", "2026.4 · 배심원 선정", 960, 780, size=52, color=LIGHT, out="may"),
    src(0, LOC, out="may"),
    label("may", "2026.5.18", 330, 110, size=50, color=GOLDT, dt=0.3),
    dpath("may", [[(380, 400), (1060, 400), (1060, 740), (380, 740), (380, 400)], [(360, 400), (1080, 400)]], draw=0.9, width=4, dt=0.3),
    *[dpath("may", [[(x - 28, y + 34), (x - 28, y - 8)] + [(round(x - 28 * math.cos(math.radians(a)), 1), round(y - 8 - 26 * math.sin(math.radians(a)), 1)) for a in range(20, 181, 20)]
                    + [(x + 28, y + 34)], [(x - 36, y + 14), (x + 36, y + 14)]], draw=0.5, width=3, color="#cfc9bb", dt=round(0.5 + i * 0.05, 2))
      for i, (x, y) in enumerate(_SEATS)],
    *[I("text", "nine", s="●", x=x, y=y + 6, size=40, font="sans", color=GOLDT, dt=round(i * 0.08, 2), enter="fade") for i, (x, y) in enumerate(_SEATS)],
    label("adv", "배심원 9명 · 권고 역할", 720, 800, size=44, color=GRAYT),
    clock("two", 1450, 470, r=170, sweep="two", sdur=1.1, end=1.8, mark=2),
    label("two", "2시간 미만", 1450, 720, size=52, color=REDT, dt=0.6),
    word("verdict", "평결", 1450, 200, size=96, color=REDT),
], {"cue": {"apr": "4월", "may": "5월", "adv": "권고", "nine": "아홉", "two": "두", "verdict": "결론을"}, "amb": ("crowd", 0.1)}, trans="dissolve")

# 124 — (분필 칠판) 너무 늦었다: 마지막 모래가 떨어진 모래시계 앞에 소장 카드(실제 1쪽)가 늦게 미끄러져 옴 → 끈으로 묶인 채 열리지 않는 '약속' 서류
put(124, [
    glass(0, 520, 420, h=440, w=250, left=0.07, run=[0.0, 0.9]),
    label(0.2, "소송을 낼 수 있는 기한 (3년)", 520, 130, size=44, color=GRAYT),
    word("late", "너무 늦었다", 520, 770, size=90, color=REDT),
    face("limit", "court1", 2060, 420, rect=[210, 272], zoom=1.0, fx=0.5, fy=0.5, fin=0.01, ring="#cfc9bb", to=[910, 420], mv="limit", md=0.9,
         trail=False, ghost="past", grade="saturate(0.5) sepia(0.25) brightness(0.78) contrast(1.15)"),
    label("past", "소장 2024.8 · 기한 지남", 910, 615, size=40, color=REDT),
    doc("np", 1500, 430, w=300, h=380, lines=8, draw=0.7, tie="np", dim="not"),
    label("np", "비영리 약속을 어겼는가", 1500, 180, size=44, color=LIGHT),
    label("not", "따지지 않음", 1500, 720, size=56, color=GRAYT),
    src("limit", COURT),
], {"cue": {"late": "너무", "limit": "기한이", "past": "지났다는", "np": "비영리", "not": "따지지"}, "hook_cue": "late", "mus": "winter"},
    bg="chalk", trans="dissolve")

# 125 — 기각 · 항소: 소장(실사)이 '기각했고'에 아래로 가라앉으며 어두워지고, '항소하겠다고'에 금빛 계단 길이 위로
put(125, [
    face(0, "court1", 700, 395, rect=[460, 600], zoom=1.0, fx=0.5, fy=0.5, fin=0.5, ring="#cfc9bb", sink="dismiss", sinkBy=120,
         grade="saturate(0.5) sepia(0.25) brightness(0.8) contrast(1.15)"),
    label(0.2, "2026.5.18", 1460, 140, size=48, color=GRAYT),
    label("accept", "판사: 평결을 받아들임", 1460, 260, size=48, color=LIGHT),
    word("dismiss", "기각", 1460, 440, size=130, color=REDT),
    route("appeal", [[(980, 690), (1080, 690), (1080, 590), (1180, 590), (1180, 490)]], draw=0.9, color=GOLDT, width=5, arrow=True),
    label("appeal", "머스크: 항소하겠다", 1460, 640, size=54, color=GOLDT),
    src(0, COURT),
], {"cue": {"accept": "받아들여", "dismiss": "기각했고,", "appeal": "항소하겠다고"}}, trans="dissolve")

# 126 — (청사진) '달력상의 기술적인 문제': 달력 한 칸 속 작은 톱니가 돎
_CAL = [box(620, 450, 460, 500), [(390, 320), (850, 320)], [(500, 180), (500, 250)], [(740, 180), (740, 250)]] + \
       [[(395, y), (845, y)] for y in (420, 520, 620)] + [[(x, 325), (x, 695)] for x in (505, 620, 735)]
put(126, [
    dpath(0.1, _CAL, draw=1.2, width=3),
    dpath("cal", [p for cx, cy in [(c, r) for r in (372, 470) for c in (450, 562, 678, 790)] + [(450, 570), (562, 570)]
                  for p in ([(cx - 20, cy - 20), (cx + 20, cy + 20)], [(cx + 20, cy - 20), (cx - 20, cy + 20)])], draw=0.9, width=3, color="#9fb6c4"),
    gears("tech", [(678, 570, 30, 9, None, None, None)], spin=2.4),
    I("circle", "tech", dt=0.3, x=678, y=570, rx=62, ry=58, color=REDT, width=4),
    label(0.3, "일론 머스크 · 평결 뒤", 620, 785, size=44, color=GRAYT),
    label("cal", "“a calendar technicality”", 1360, 330, size=40, color=GRAYT),
    word("cal", "달력상의 기술적인 문제", 1360, 440, size=66, color=LIGHT),
    I("underline", "tech", x=1465, y=485, w=320, color=GOLDT, width=8),
], {"cue": {"cal": "달력상의", "tech": "기술적인"}, "hero": True}, bg="blueprint", trans="dissolve")

# 127 — (우주) 답하지 않은 질문: 끈으로 묶인 '약속' 서류가 별빛 속에 떠 있음 → '지켜졌을까?'
put(127, [
    space(0, seed=67, drift=4),
    orb(0, 960, 470, r=70),
    doc(0.1, 960, 470, w=250, h=320, lines=7, tie=True, draw=0.6),
    label("unans", "답하지 않은 질문", 960, 760, size=50, color=REDT, out="np"),
    word("np", "비영리로 시작한 약속", 960, 190, size=76, color=LIGHT),
    label("prom", "2015 → 2026", 960, 265, size=40, color=GRAYT),
    dpath("prom", [[(230, 470), (640, 470)]], draw=0.7, width=4, color=GOLDT),
    label("prom", "2015", 435, 540, size=44, color=GRAYT, dt=0.3),
    dpath("prom", [circ(1500, 470, 120)] + [[(1500, 470), (round(1500 + 120 * math.sin(math.radians(a)), 1), round(470 - 120 * math.cos(math.radians(a)), 1))] for a in (0, 97.2, 266.4)],
          draw=1.0, width=4, color=GOLDT, dt=0.3),
    label("prom", "2025", 1500, 650, size=44, color=GRAYT, dt=0.6),
    word("kept", "지켜졌을까?", 960, 780, size=96, color=GOLDT),
], {"cue": {"unans": "답하지", "np": "비영리로", "prom": "약속은", "kept": "지켜진"}}, trans="dissolve")

# ===================================================================================================== 다음 계단
# 128 — (분필 칠판, 1장 칩 계단 부름) 법정 다툼(묶인 서류)이 흐려지고, 칩 계단: 칩 하나 = 학습 계산 10배, 꼭대기 사람이 점선 '다음 칸'으로 한 발
_GPT = [("GPT-1", 1.7578e19), ("GPT-2", 1.92e21), ("GPT-3", 3.14e23), ("GPT-4", 2.1e25), ("GPT-4.5", 3.8e26)]      # 에포크 AI 추정 (_oa_vis_d.GPT 와 같음)
_H = [round(math.log10(v) - 18, 3) for _, v in _GPT]
_H5 = round(math.log10(6.6e25) - 18, 3)
_NEXT = round(_H[-1] + 1, 3)
_ST = dict(cw=140, gap=36, ch=56)
put(128, [
    doc(0, 300, 430, w=200, h=250, lines=6, tie=True, draw=0.5, dim="oa"),
    label(0.2, "법정 다툼", 300, 620, size=44, color=GRAYT, out="oa", odur=0.6),
    stair("oa", 1100, 760, [(n, h, "oa") for (n, _), h in zip(_GPT, _H)], cdt=0.12, rate=0.04, next=[_NEXT, "next", "×10"], fig=[4, "oa", "climb"], **_ST),
    label("oa", "칩 하나 = 학습 계산 10배", 1100, 95, size=40, color=GRAYT, dt=0.6),
    word("next", "다음 계단", 400, 230, size=86, color=LIGHT),
    src("oa", EPOCH),
], {"cue": {"oa": "오픈AI는", "next": "다음", "climb": "오르고"}, "cam": [(0.0, 560, 440, 1.2, 0.05), ("oa", 960, 440, 1.0, 1.2)]},
    bg="chalk", trans="dissolve")

# 129 — 5장 표지(우주) → 별자리 계단(GPT-1 … GPT-4.5) 끝에 가장 밝은 별 GPT-5 (2025.8.7)
_CH5 = {"out": "g5", "odt": -0.35, "odur": 0.3}
_SP = [(380, 700), (590, 620), (800, 540), (1010, 460), (1220, 380)]
put(129, [
    space(0, seed=29, drift=5),
    label(0.1, "5장", 960, 300, size=64, color=GRAYT, **_CH5),
    word(0.3, "더 큰 계단", 960, 440, size=120, color="#ffffff", **_CH5),
    label(0.9, "2025 ~ 2026", 960, 560, size=50, color=GRAYT, **_CH5),
    const("g5", 0, 0, _SP + [(1500, 290)], draw=1.4),
    *[label("g5", n, x, y + 62, size=32, color=GRAYT, dt=round(0.2 + i * 0.12, 2)) for i, ((n, _), (x, y)) in enumerate(zip(_GPT, _SP))],
    orb("now", 1500, 290, r=64),
    label("now", "GPT-5 · 2025.8.7", 1560, 175, size=48, color=LIGHT),
    word("best", "지금까지 만든 가장 좋은 AI", 700, 170, size=66, color=GOLDT),
    label("best", "오픈AI 소개", 700, 245, size=38, color=GRAYT, dt=0.4),
], {"cue": {"g5": "GPT-5를", "now": "지금까지", "best": "가장"}, "mus": "wonder", "hook_cue": "now"}, trans="black")

# 132 — (분필 칠판, 같은 계단) 에포크 AI 추정: GPT-5 칸이 점선 '다음 칸' 안에서 솟다가 GPT-4.5 높이(금빛 점선)에 못 미쳐 멈춤 → '덜'
put(132, [
    stair(0, 1040, 760, [(n, h, 0.0) for (n, _), h in zip(_GPT, _H)], rate=0.0, next=[_NEXT, 0.0, None],
          rise=[_H5, "g5", "less", "GPT-5", REDT], level=[4, "g45"], riseMark=["less"], **_ST),
    label(0, "칩 하나 = 학습 계산 10배", 1040, 95, size=40, color=GRAYT, **{"in": "none"}),
    label(0.3, "에포크 AI 분석 · 2025.9", 360, 200, size=46, color=LIGHT),
    word("less", "덜", 1730, 430, size=150, color=REDT, dt=0.4),
    label("less", "추정", 1730, 520, size=40, color=GRAYT, dt=0.7),
    src(0, EPOCH),
], {"cue": {"ep": "에포크", "g5": "GPT-5는", "g45": "GPT-4.5보다", "less": "덜"}, "hook_cue": "less", "mus": "signal"}, bg="chalk", trans="dissolve")
