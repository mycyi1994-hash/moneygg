"""오픈AI 편 대본 v2.2 화면 h5 (2026-11-11, 3인 평가 대본 7.6 · 화면 8.2 반영). 여기서 정의한 k 가 옛 파일(a … h4)보다 우선.
공통 조각 = _oa_nx.py · 옛 구간 조각(nxg*_ · nxh*_)은 이름 그대로 부름 · 이 구간 전용 조각 = web/scenes/paper_noir_h5.js (nxh5_pass · nxh5_jump).
사실·숫자·날짜는 자막·화면 메모·사실표(scratchpad/openai/facts.csv)와 같게. 추정·보도는 그렇게 밝힘. 자료는 퍼블릭 도메인·미국 정부·CC0·CC BY 만.

무엇을 했나
- 대본이 바뀐 비트(cue 낱말이 자막에 없어진 것)는 옛 화면을 그대로 가져와 cue 만 새 자막 낱말로 (redo).
- 새 비트: 500·501 올트먼 2023 '다른 방식' · 502~507 o1 원리(보통 모델 vs 풀이 · 암산과 연습장 · 작은 걸음 · 낱말 하나 = 신경망 한 바퀴 · 네 번째 손잡이)
  · 508 GPT-5(장 표지 뺌) · 509 에포크 계단(그래픽카드 다시 꺼내지 않음) · 510·511 청문회와 7월 사고 · 512 GPT-6 퍼짐 · 513·514 셋째 벽(속도 조절 → 6.1 취소)
  · 520 첫 번째 벽의 정체 · 521 기출문제 학생 · 522 연구실마다 다른 답 · 523 지니 3(두 비트를 하나로) · 524 확률이 올라도 · 525 다듬는 학습 · 526 이익 상한
- 화면 평가: 실사 다양성 → NASA 에임스 슈퍼컴퓨터 시설 영상(퍼블릭 도메인) 4컷(405 · 137 · 190 · 506) · 128 안개 → 점선과 물음표
  · 영어 인용 글자 키움(49 · 416) · 103 바탕을 칠판으로(닷새 구간 중간에 바탕 바꿈)
"""
import copy
import importlib
import math
import re

from ._kit import I
from ._oa import V, num
from ._oa_nx import cine, const, dicon, dpath, flow, mline, net, orb, qmark, space
from ._oa_vis_g4 import box, circ, coin, route
from ._oa_vis_g5 import dashes
from ._oa_vis_mj import label, src, word

LIGHT, GOLDT, REDT, GRAYT = "#f3efe6", "#e8c75a", "#d0655b", "#a7a296"
CAP = "#bdb6a6"
CAPT = "#d9d3c4"
TEALT = "#7fb3c8"
NASA = "영상: NASA Ames Research Center (2019, 퍼블릭 도메인)"
NASA_L = "예시 영상 · NASA 에임스 슈퍼컴퓨터 시설 (2019)"
VG = "Photo: Village Global (Flickr), CC BY 2.0"
SEN26 = "영상: 미국 상원 국토안보위 소위 (2026.9.30)"

VIS = {}

_PREV = ["a", "b", "c", "d", "e", "mj", "na", "nb", "nc", "nd", "ne", "g1", "g2", "g3", "g4", "g5", "g6", "g7", "h1", "h2", "h3", "h4"]
_SKIP = {"type", "s", "label", "img", "clip", "icon", "font", "color", "align", "grade", "ring", "name", "text", "sub", "caption", "tag", "tagTop",
         "zones", "in", "outIn", "items", "lines", "days", "rgb", "side", "color2", "col", "uq", "rq", "words", "c0", "c1", "plate", "spot", "aud",
         "cols", "rows", "set", "unit", "lit", "f", "xl", "yl", "gl", "outs", "pins", "home", "seq", "say", "dim"}
_TOKENS = {"red", "gold", "pass", "ring", "ivory", "light", "solid", "empty", "ghost", "end", "none", "fade", "wipe", "pop", "fly", "poof", "up", "stage",
           "chalk", "blueprint", "room", "machine", "nll"}
_ID = re.compile(r"[a-z][a-z0-9_]*")


def _strs(v):
    if isinstance(v, str):
        yield v
    elif isinstance(v, (list, tuple)):
        for x in v:
            yield from _strs(x)


def put(k, items, kw=None, gone=None, **vk):
    """h3 와 같은 검사: 조각이 부르는 cue 이름이 cue={…} 에 다 있어야 함.
    gone = 옛 화면에서 가져온 조각(redo)일 때: 뺀 cue 이름들만 검사 (옛 조각에는 cue 가 아닌 낱말 값도 많아서)."""
    kw = kw or {}
    cue = kw.get("cue") or {}
    for it in items:
        for key, v in it.items():
            if key in _SKIP:
                continue
            for s in _strs(v):
                if gone is not None:
                    assert s not in gone, f"h5 k={k}: 조각 {it.get('type')}.{key} 가 뺀 cue '{s}' 를 부름"
                elif _ID.fullmatch(s) and s not in _TOKENS:
                    assert s in cue, f"h5 k={k}: 조각 {it.get('type')}.{key} 의 cue '{s}' 가 cue={{…}} 에 없음 ({sorted(cue)})"
    for c in kw.get("cam") or []:
        assert not isinstance(c[0], str) or c[0] in cue, f"h5 k={k}: cam cue '{c[0]}' 없음"
    assert kw.get("hook_cue") is None or kw["hook_cue"] in cue, f"h5 k={k}: hook_cue 없음"
    VIS[k] = {"vis": V(items, **vk), "kw": kw}


def old(k):
    """옛 파일(a … h4)에서 마지막으로 정의된 VIS[k] 의 사본."""
    for p in reversed(_PREV):
        try:
            m = importlib.import_module(f"._oa_vis_{p}", __package__)
        except ModuleNotFoundError:
            continue
        if k in getattr(m, "VIS", {}):
            return copy.deepcopy(m.VIS[k])
    raise KeyError(k)


def redo(k, src_k=None, cue=None, keep=None, edit=None, add=(), front=(), kw=None, drop_kw=(), drop_cue=(), **vk):
    """옛 화면을 가져와 cue 를 새 자막 낱말로 바꾸고, 조각을 거르고(keep) 고치고(edit) 더함(add·front)."""
    v = old(src_k if src_k is not None else k)
    items = v["vis"]["items"]
    if keep:
        items = [it for it in items if keep(it)]
    if edit:
        items = [edit(it) or it for it in items]
    items = list(front) + items + list(add)
    kw2 = v["kw"]
    kw2.setdefault("cue", {})
    names0 = set(kw2["cue"])
    kw2["cue"].update(cue or {})
    for c in drop_cue:
        kw2["cue"].pop(c, None)
    for d in drop_kw:
        kw2.pop(d, None)
    kw2.update(kw or {})
    vis = {a: b for a, b in v["vis"].items() if a not in ("items", "kind")}
    vis.update(vk)
    put(k, items, kw2, gone=names0 - set(kw2["cue"]), **vis)


def G(typ, t=0, **kw):
    """다른 구간의 맞춤 조각을 이름 그대로 (nxg6_wall · nxg3_page · nxh5_pass …)."""
    return I(typ, t, **{"in": "none", **kw})


def T(it, *names):
    return it.get("t") in names


def mut(**ch):
    """조각 고치기: 키=값 덮어쓰기 (None 이면 키를 지움)."""
    def f(it):
        for a, b in ch.items():
            if b is None:
                it.pop(a, None)
            else:
                it[a] = b
        return it
    return f


# =========================================================================== 콜드 오픈 · 1장
redo(6, cue={"ph": "지금까지"})                                     # '휴대폰 자판처럼' 을 뺌 → 휴대폰은 '지금까지'에서
redo(305, cue={"meta": "메타와", "five": "메타와", "xai": "머스크의", "onegw": "머스크의", "amz": "아마존과", "clu": "앤트로픽도"})


# 405 — 서버실: 오크리지 사진 대신 움직이는 실사 (NASA 에임스 슈퍼컴퓨터 선반) → '뜨거운' 붉은 열기 → '식히는' 바닥의 찬 공기 → '전기가' 천장 선로 금빛
put(405, [
    cine(0, 960, 440, 1920, 880, clip="msf_racks", zoom=(1.0, 1.1), fx=0.5, fy=0.5, feather=0.06, fin=0.6, letterbox=True,
         grade="saturate(0.7) brightness(0.85) contrast(1.15)"),
    label(0.4, NASA_L, 600, 110, size=36, color=CAPT, depth=0, plate="rgba(10,11,14,0.6)"),
    word("chip", "칩", 330, 420, size=120, color=GOLDT, depth=0, out="heat", odur=0.5),
    I("nxh3_pulse", "heat", x=960, y=420, at=0.0, n=3, r0=80, r1=620, dur=1.8, every=0.45, rgb="208,101,91", fill=True, **{"in": "none"}),
    word("heat", "열", 1600, 420, size=130, color=REDT, depth=0),
    flow("cool", 300, 860, 1500, 840, n=70, speed=0.35, bend=0.04, w=60, rgb="127,179,200"),
    label("cool", "식히는 데에도", 1600, 560, size=48, color="#a9cde2", depth=0),
    flow("pw", 40, 70, 1880, 80, n=60, speed=0.5, bend=0.0, w=16),
    word("pw", "다시 전기", 1600, 680, size=80, color=GOLDT, depth=0),
    src(0, NASA),
], {"cue": {"chip": "칩이", "row": "선반마다", "heat": "뜨거운", "cool": "식히는", "pw": "전기가"}, "amb": ("machine", 0.12)}, trans="zoom", zoomAt=[560, 520])


# =========================================================================== 3장
redo(58, cue={"seen": "고르는", "nxt": "낱말마다", "hit": "확률을"})


# 524 — (칠판) 손실이 줄면 정답 확률이 조금씩 오름 → 그래도 저녁 메뉴를 정할 줄 아는지는? 직선은 거기까지
_LN = [[220, 700], [760, 390]]
put(524, [
    dpath(0, [[[200, 260], [200, 720], [800, 720]]], draw=0.6, width=2.5, color="#8e8a82"),
    dpath(0.2, [_LN], draw=0.8, width=6, color=GOLDT),
    label(0.4, "손실 ↓", 330, 300, size=50, color=LIGHT),
    label("ans", "정답 '김치찌개'에 준 확률", 1060, 800, size=42, color=LIGHT),
    dpath("ans", [[[930, 720], [1430, 720]]], draw=0.4, width=3, color="#8e8a82"),
    *[dpath("up", [[[1000 + i * 150, 716], [1000 + i * 150, 716 - h]]], draw=0.6, width=70, color=GOLDT, dt=round(0.35 * i, 2))
      for i, h in enumerate((150, 230, 320))],
    word("up", "조금씩 ↑", 1150, 300, size=70, color=GOLDT, dt=0.9),
    dicon("menu", "oa_fridge", 1580, 520, s=1.0, draw=0.8),
    label("menu", "저녁 메뉴를 스스로?", 1580, 760, size=44, color=LIGHT),
    I("text", "self", s="?", x=1780, y=330, size=130, font="serif", color=REDT, enter="fade"),
    dpath("not", dashes(_LN[1], (980, 250), 6), draw=0.6, width=5, color=GRAYT),
    word("not", "직선이 말해 주지 않는 것", 960, 90, size=62, color=REDT),
], {"cue": {"ans": "정답", "up": "올라갑니다.", "menu": "저녁", "self": "스스로", "not": "말해"}}, bg="chalk", trans="dissolve")


# 49 · 416 — 영어 인용 글자를 키움 (화면 평가: 높이 2.2~3% → 4% 안팎)
redo(49, edit=lambda it: mut(size=46)(it) if it.get("s") == "“…a 3.4-month doubling time…”" else it)


def _q416(it):
    if it.get("s", "").startswith("“The socioeconomic"):
        return mut(size=38, x=780, y=140, w=1300, maxW=1300)(it)
    if it.get("s", "").startswith("is super-exponential"):
        return mut(size=38, x=780, y=196, w=760)(it)
    if it.get("s", "").startswith("샘 올트먼 블로그"):
        return mut(y=84)(it)
    return it


redo(416, edit=_q416)


# =========================================================================== 4장
redo(432, cue={"comp": "계산"}, edit=lambda it: mut(s="학습 계산 비용")(it) if it.get("s") == "학습 계산 · 1년에 10배" else it)


# 526 — (청사진, 54 와 같은 그림에서 잘라 붙임) 새 그릇의 붉은 상한선까지만 금빛이 차오름 → '고삐는'에 비영리 집에서 그릇으로 금빛 고삐
_HOUSE = [[[760, 300], [760, 190], [960, 100], [1160, 190], [1160, 300], [760, 300]]]
put(526, [
    dpath(0, _HOUSE, draw=0.01, width=4, color="#d6e2ec"),
    label(0, "비영리 오픈AI", 960, 262, size=44, color=LIGHT, **{"in": "none"}),
    dpath(0, [[[960, 300], [960, 430]]], draw=0.01, width=4, color="#d6e2ec"),
    I("nxg2_vessel", 0, x=960, y=780, w=380, h=330, cap=0.74, fill=0.74, fdur=2.6, draw=0.01, **{"in": "none"}),
    label(0, "상한", 1235, 552, size=44, color=REDT, **{"in": "none"}),
    word("inv", "투자자의 이익", 430, 560, size=66, color=LIGHT),
    flow("inv", 1700, 400, 1040, 560, n=60, speed=0.55, bend=0.05, w=22),
    word("cap", "한도", 430, 690, size=96, color=REDT),
    I("underline", "cap", x=960, y=546, w=420, color=REDT, width=7),
    label("money", "돈은 받되", 1480, 300, size=50, color=GOLDT),
    dpath("rein", [[[960, 300], [1060, 360], [1120, 450], [1150, 560]]], draw=0.7, width=7, color=GOLDT),
    word("rein", "비영리의 고삐", 1480, 420, size=70, color=GOLDT),
], {"cue": {"inv": "투자자가", "cap": "한도를", "money": "돈은", "rein": "고삐는"}}, bg="blueprint", trans="cut")


redo(111, cue={"five": "토너가", "burst": "부딪힘이었습니다."}, keep=lambda it: not T(it, "five"),
     add=[label("five", "토너의 증언 · 2024.9.17", 960, 300, size=44, color=LIGHT)])

# 109 — 대본 v2.2: '이 닷새가 드러낸 것은 무엇이었을까요?'(Q4b) — 붉은 줄이 2015 까지 거슬러 그어지고 '무엇을 드러냈나?' → 토너(실사)
redo(109, cue={"old": "직접", "ten": "드러낸"}, edit=lambda it: mut(s="무엇을 드러냈나?")(it) if it.get("s") == "오래된 긴장" else it)

# 103 — 닷새 구간(달력·건물 두 채가 약 1분)의 가운데: 우주 바탕 대신 분필 칠판으로 바꿈 (화면 평가: 12~20초마다 바탕 바꾸기)
redo(103, keep=lambda it: it.get("type") != "nx_space", bg="chalk")


# 117 — 공익법인 (앞 절반 그대로) → '재편'에 지분 금화: 재단 몫 약 26% 금빛 → '1,300억'에 금액 → '주주가'에 '큰 주주'
def _o117(it):
    if it.get("out") == "fin":
        it["out"] = "val"
    return it


redo(117, cue={"val": "재편", "b130": "1,300억", "own": "주주가"}, drop_cue=("fin", "y15", "ten", "shape"),
     keep=lambda it: not T(it, "fin", "y15", "ten", "shape"), edit=_o117,
     add=[label("val", "재편 발표 · 2025.10.28", 960, 105, size=42, color=GRAYT),
          coin("val", 960, 470, r=210, draw=0.8, slices=[[0.0, 0.26, "232,199,90", 0.0, 60], [0.26, 0.53, "200,214,222", 0.0, 30]]),
          label("val", "재단 약 26%", 1380, 250, size=46, color=GOLDT, dt=0.6),
          label("val", "마이크로소프트 약 27%", 1400, 700, size=40, color=LIGHT, dt=0.8),
          word("b130", "약 1,300억 달러", 1500, 430, size=78, color=GOLDT),
          label("b130", "재단 지분의 값 · 재편 발표 기준", 1500, 520, size=40, color=LIGHT, dt=0.3),
          word("own", "큰 주주", 420, 430, size=96, color=LIGHT),
          label("own", "비영리 재단이", 420, 330, size=46, color=GRAYT)])


# 128 — '지금도 통할까?': 안개(회색 얼룩처럼 보임) 대신 계단 끝에서 점선이 위로 이어지고 물음표 별자리
redo(128, keep=lambda it: it.get("type") != "nxg5_fog",
     add=[dpath("now", dashes((1500, 300), (1760, 120), 8), draw=0.8, width=5, color=GOLDT),
          const("now", 1620, 300, qmark(0.75), draw=1.2)])


# =========================================================================== 5장 — 올트먼 2023 '다른 방식' → o1 → GPT-5 → 다시 크기 → 청문회
_CH = dict(out=2.6, odur=0.4)
put(500, [
    space(0, seed=500, drift=3, a=0.8, n=300),
    label(0.1, "5장", 960, 300, size=64, color=GRAYT, **_CH),
    word(0.3, "더 큰 계단", 960, 440, size=120, color="#ffffff", **_CH),
    label(0.9, "2023 ~ 2026", 960, 560, size=50, color=GRAYT, **_CH),
    word(2.7, "2023.4", 1360, 280, size=96, color=LIGHT),
    label(3.0, "GPT-4 공개 한 달쯤 뒤", 1360, 380, size=44, color=GRAYT),
    cine("alt", 470, 440, 820, 880, img="altman22", zoom=(1.0, 1.08), fx=0.45, fy=0.3, feather=0.22, fin=0.9),
    label("alt", "샘 올트먼 (2022년 사진)", 470, 790, size=40, color=CAP, dt=0.4),
    label("mit", "미국 MIT의 한 행사", 1360, 500, size=50, color=LIGHT),
    word("odd", "뜻밖의 말", 1360, 680, size=92, color=GOLDT),
    src("alt", VG),
], {"cue": {"alt": "올트먼은", "mit": "MIT의", "odd": "뜻밖의"}, "hero": True}, trans="black")

# 501 — (같은 사진, 잘라 붙임) 지평선에 칩 판 탑이 두 번 솟고 '끝나'에 그 뒤로 해가 짐 → '다른'에 길이 두 갈래, 금빛 '다른 방식'
_RD = dict(draw=0.9, width=6)
put(501, [
    cine(0, 470, 440, 820, 880, img="altman22", zoom=(1.08, 1.14), fx=0.45, fy=0.3, feather=0.22, fin=0.01),
    label(0, "샘 올트먼 (2022년 사진)", 470, 790, size=40, color=CAP, **{"in": "none"}),
    label(0, "2023.4 · 미국 MIT 행사 (와이어드 보도)", 1360, 110, size=40, color=GRAYT, **{"in": "none"}),
    G("nxg5_monolith", 0, x=1360, y=640, w=210, h1=260, h2=470, rise="giant", rise2="giant2", set="end", hw=500, sunX=160, sunY=330,
      out="other", odur=0.6),
    word("end", "끝나 가고 있다", 1360, 760, size=76, color=REDT, out="other", odur=0.5),
    label("end", "“the end of the era … giant, giant models”", 1360, 836, size=36, color=GRAYT, dt=0.6, out="other", odur=0.4),
    dpath("other", [[[1360, 860], [1360, 690]]], **_RD, color=LIGHT),
    dpath("other", [[[1360, 690], [1250, 600], [1120, 560]]], draw=0.7, width=5, color=GRAYT, dt=0.3),
    label("other", "더 크게", 1080, 520, size=44, color=GRAYT, dt=0.6),
    dpath("other", [[[1360, 690], [1480, 590], [1660, 540]]], draw=0.7, width=7, color=GOLDT, dt=0.5),
    word("other", "다른 방식으로 더 낫게", 1360, 300, size=72, color=GOLDT, dt=0.4),
    label("other", "“We'll make them better in other ways.”", 1360, 400, size=40, color=LIGHT, dt=0.9),
    src(0, VG),
], {"cue": {"giant": "거대한,", "giant2": "아주", "end": "끝나", "other": "다른"}, "hook_cue": "end", "hero": True}, trans="cut")

# 502 — (우주) '다른 방식 하나' → '이듬해' 2024.9 → 'o1' 큰 글 → '답하기'에 짧은 길 대신 고리를 여러 번 도는 금빛 길
put(502, [
    space(0, seed=43, drift=3, a=0.8, n=300),
    label(0.2, "다른 방식 하나", 960, 210, size=52, color=GRAYT, out="o1", odur=0.4),
    word("yr", "2024.9", 960, 330, size=96, color=GOLDT, out="o1", odur=0.4),
    word("o1", "o1", 1560, 470, size=170, color=GOLDT),
    label("o1", "2024.9.12 · 오픈AI 발표", 1540, 290, size=42, color=GRAYT),
    label("o1", "“spend more time thinking", 1560, 590, size=40, color=GRAYT, dt=0.5),
    label("o1", "before they respond”", 1560, 650, size=40, color=GRAYT, dt=0.6),
    G("nxg5_think", "ans", x=260, y=560, b=[860, 0], quick=0.05, long="long", dur=2.0, loops=4, loopR=82),
    label("ans", "답하기 전에 더 오래 생각", 690, 760, size=46, color=LIGHT, dt=0.3),
], {"cue": {"yr": "이듬해", "o1": "o1입니다.", "ans": "답하기", "long": "오래"}, "hook_cue": "o1"}, trans="zoom", zoomAt=[1480, 470])

# 503 — (청사진) 위: 보통 모델 — 질문 → 곧장 답 / 아래: o1 — 질문 → 속으로 쓰는 풀이 종이(줄이 하나씩) → 답
put(503, [
    label(0.2, "보통의 언어 모델", 400, 95, size=46, color=GRAYT),
    dpath("plain", [circ(400, 230, 70)], draw=0.5, width=4, color=LIGHT),
    label("plain", "질문", 400, 245, size=44, color=LIGHT),
    route("first", [[(480, 230), (640, 230)]], draw=0.3, color=LIGHT, width=4, arrow=True),
    dpath("first", [circ(720, 230, 70)], draw=0.4, width=4, color=GRAYT),
    label("first", "답", 720, 245, size=50, color=GRAYT),
    label("first", "받자마자 첫 낱말부터", 1080, 230, size=44, color=GRAYT, dt=0.3),
    word("o1", "o1", 170, 580, size=96, color=GOLDT),
    dpath("o1", [circ(400, 580, 80)], draw=0.5, width=4, color=LIGHT),
    label("o1", "질문", 400, 595, size=44, color=LIGHT),
    route("inner", [[(490, 580), (700, 580)]], draw=0.4, color=LIGHT, width=4, arrow=True),
    G("nxg3_page", "inner", x=960, y=580, w=440, h=420, lines=7, at="inner", per=0.32, rot=0.0, seed=7),
    label("inner", "속으로 쓰는 풀이", 960, 835, size=44, color=GOLDT, dt=0.4),
    route("ans1", [[(1200, 580), (1420, 580)]], draw=0.4, color=GOLDT, width=4, arrow=True),
    dpath("ans1", [circ(1530, 580, 80)], draw=0.6, width=5, color=GOLDT),
    label("ans1", "답", 1530, 595, size=60, color=GOLDT),
], {"cue": {"plain": "보통의", "first": "첫", "o1": "o1은", "inner": "속으로", "ans1": "답을"}}, bg="blueprint", trans="dissolve")

# 504 — (칠판) 왼쪽 '암산': 머리 위 흐린 곱셈 → 붉은 × / 오른쪽 '연습장': 풀이 줄이 한 줄씩 → 금빛 체크
put(504, [
    dicon(0.1, "oa_head", 480, 470, s=1.35, draw=0.9),
    word("diff", "암산", 480, 110, size=90, color=LIGHT),
    I("text", "diff", s="↔", x=960, y=120, size=80, font="serif", color=GRAYT, enter="fade", dt=0.3),
    word("diff", "연습장", 1440, 110, size=90, color=GOLDT, dt=0.4),
    I("text", "mul", s="□□□ × □□□ = ?", x=480, y=250, size=56, font="serif", color=GRAYT, enter="fade"),
    label("head", "머릿속으로 바로", 480, 760, size=46, color=LIGHT),
    I("text", "wrong", s="×", x=640, y=300, size=150, font="serif", color=REDT, enter="pop"),
    label("wrong", "자주 틀림", 700, 420, size=46, color=REDT, dt=0.3),
    G("nxg3_page", "pad", x=1440, y=480, w=440, h=470, lines=6, at="line", per=0.3, rot=0.02, seed=9),
    dpath("right", [[[1560, 620], [1600, 670], [1700, 540]]], draw=0.5, width=8, color=GOLDT, glow=0.3, glowX=1620, glowY=610, glowR=80),
    label("right", "대개 맞힘", 1440, 790, size=46, color=GOLDT),
], {"cue": {"diff": "차이입니다.", "mul": "곱셈을", "head": "머릿속으로", "wrong": "틀리지만,", "pad": "연습장에", "line": "줄씩", "right": "맞힙니다."},
    "hook_cue": "wrong"}, bg="chalk", trans="dissolve")

# 505 — (칠판) 풀이 줄마다 빛이 '다음 낱말' 칸으로 흘러 단서가 됨 → '번에': 한 번에 뛰기(붉은 점선이 못 미침) ↔ 작은 계단(금빛 점이 한 칸씩)
_P1 = dict(out="once", odur=0.5)
put(505, [
    label(0.1, "o1의 풀이", 520, 130, size=50, color=GOLDT, **_P1),
    G("nxg3_page", 0, x=520, y=470, w=440, h=500, lines=7, at=0.2, per=0.16, seed=5, **_P1),
    *[flow("front", 760, 330 + i * 70, 1180, 470, n=16, speed=0.55, bend=0.05, dt=round(0.15 * i, 2), **_P1) for i in range(4)],
    dpath("next", [box(1370, 470, 340, 140)], draw=0.6, width=4, color=LIGHT, **_P1),
    label("next", "다음 낱말", 1370, 485, size=50, color=LIGHT, **_P1),
    word("clue", "단서", 1370, 290, size=96, color=GOLDT, **_P1),
    G("nxh5_jump", "once", x=960, y=790, H=360, gap=900, n=6, jump="once", steps="small"),
    word("once", "한 번에", 520, 250, size=72, color=REDT),
    word("small", "작은 걸음으로", 1420, 250, size=72, color=GOLDT),
    label("split", "어려운 답 → 쉬운 걸음 여럿", 960, 100, size=46, color=LIGHT),
], {"cue": {"front": "앞에", "next": "다음", "clue": "단서가", "once": "번에", "small": "작은", "split": "쪼개는"}}, bg="chalk", trans="dissolve")


# 301 — (청사진) 금빛 손잡이 '생각하는 시간'을 돌릴수록 어려운 문제 칸에 체크 · 과학 · 코딩 · 수학 (앞 절반 풀이 종이는 503 으로)
def _k301(it):
    return T(it, "time", "hard")


redo(301, keep=_k301, edit=lambda it: mut(pulse=None)(it) if it.get("type") == "nxg5_knob" else it,
     cue={"sci": "과학과", "code": "코딩,", "math": "수학"}, drop_cue=("inner", "ans1", "learn", "ans", "four"),
     add=[label("sci", "과학", 1820, 480, size=40, color=LIGHT), label("code", "코딩", 1820, 400, size=40, color=LIGHT),
          label("math", "수학", 1820, 320, size=40, color=LIGHT)])

# 506 — 칩 기판 실사(어둡게) 위 빛 신경망: 풀이 낱말 하나가 나올 때마다 빛이 신경망 전체를 한 번 훑고 → 오른쪽 계산 눈금이 한 칸씩 → '오래'부터 빨라짐 → '전기도' 번개
put(506, [
    cine(0, 960, 440, 1920, 880, clip="msf_boards", zoom=(1.0, 1.1), feather=0.08, fin=0.7, letterbox=True,
         grade="saturate(0.5) brightness(0.42) contrast(1.15)"),
    label(0.3, NASA_L + " · 칩 기판", 1470, 60, size=28, color=CAPT, depth=0),
    label("word", "낱말 하나 = 신경망 한 바퀴", 760, 135, size=48, color=GOLDT),
    G("nxh5_pass", "word", x=760, y=500, w=820, h=330, layers=[4, 7, 7, 7, 4], at="word", every=1.0, fast="long", every2=0.3,
      toks=["먼저", "일의", "자리부터", "곱하고", "올림을", "더하면"], ty=-285, ws=46, meter=[800, 230, 460], cells=16, bolt="elec"),
    word("chip", "칩이 한 번씩 다시", 760, 820, size=56, color=LIGHT, out="long", odur=0.4),
    word("long", "오래 생각할수록", 760, 820, size=60, color=LIGHT),
    label("calc", "계산 · 전기", 1560, 790, size=48, color=GOLDT),
    src(0, NASA),
], {"cue": {"word": "낱말", "chip": "칩이", "long": "오래", "calc": "계산과", "elec": "전기도"}, "amb": ("machine", 0.1)}, trans="dissolve")


# 507 — (청사진) 왼쪽 손잡이 셋 '학습할 때 · 한 번' → '답할'에 점선 너머 금빛 손잡이 → '질문이'에 오른쪽에서 질문들이 쏟아져 돌릴 때마다 빛 → '네' 네 번째 손잡이
def _k507(it):
    if T(it, "learn", "four"):
        return True
    if T(it, "ans"):
        return True
    if it.get("type") == "nxg5_knob" and T(it, "time"):
        it["t"] = "ans"
        return True
    return False


redo(507, src_k=301, keep=_k507, drop_cue=("inner", "ans1", "time", "hard"),
     cue={"learn": "학습은", "ans": "답할", "four": "네", "once": "한", "q": "질문이"},
     add=[label("once", "모델 하나에 한 번", 540, 690, size=46, color=GRAYT),
          *[flow("q", 1910, 200 + i * 170, 1430, 400, n=22, speed=0.6, bend=0.12 * (1 - i), dt=round(0.25 * i, 2), w=14) for i in range(3)],
          *[I("text", "q", s="?", x=1790 - (i % 2) * 70, y=170 + i * 150, size=60, font="serif", color=LIGHT, enter="fade", dt=round(0.2 * i, 2))
            for i in range(4)],
          label("q", "질문이 올 때마다", 1350, 650, size=46, color=GOLDT)],
     kw={"hook_cue": "four"})

# 508 — GPT-5 (5장 표지는 500 으로 옮김): 별자리 계단 끝에 가장 밝은 별
redo(508, src_k=129, keep=lambda it: it.get("out") != "g5", drop_kw=("mus",),
     front=[word(0.2, "2025.8.7", 960, 400, size=110, color=LIGHT, out="g5", odur=0.4)])

# 509 — 에포크 추정: 빛 계단(한 칸 = 10배)을 GPT-1 에서 맨 위 GPT-6 까지 (알렉스넷 그래픽카드 장면은 다시 꺼내지 않음)
redo(509, src_k=139, keep=lambda it: it.get("out") != "ep", drop_cue=("alex", "card", "two", "chip"), cue={"x45": "45배에"})

# 137 — 다시 크기로: 애빌린 항공 판 → '10만'에 실사(NASA 슈퍼컴퓨터 선 다발) 위로 칩 격자가 번짐
redo(137, edit=lambda it: mut(a=0.45)(it) if it.get("type") == "nxg5_chips" else it,
     add=[], front=[], kw={"hero": True})
VIS[137]["vis"]["items"][5:5] = [cine("ten", 960, 440, 1920, 880, clip="msf_cables", zoom=(1.05, 1.15), feather=0.06, fin=0.6, letterbox=True,
                                      grade="saturate(0.6) brightness(0.7) contrast(1.15)", depth=0)]
VIS[137]["vis"]["items"].append(label("ten", NASA_L, 1480, 780, size=32, color=CAPT, dt=0.6, depth=0))

# 510 — 상원 2026.9.30 '통제를 벗어난 AI'(실사) → '홀리' 이름표 → '7월'에 그해 7월 보안 사고
redo(510, src_k=156, keep=lambda it: not T(it, "brk", "pay", "jul"), drop_cue=("brk", "pay"), cue={"jul": "7월"},
     add=[label("jul", "그해 7월", 1440, 150, size=50, color=GOLDT),
          label("jul", "오픈AI · 허깅페이스 보안 사고 공개", 1440, 230, size=40, color=LIGHT, dt=0.3)],
     kw={"hook_cue": "rogue"})


# 511 — 평가 상자를 빠져나간 에이전트 빛 → '침입' → '고장을'에 홀리 의원의 말 'if you break it, you pay for it'
def _e511(it):
    if it.get("s") == "2026년 7월":
        it["t"] = 0.1
    if it.get("s", "").startswith("오픈AI · 허깅페이스 보안 사고 공개"):
        it.update(t=0.3, y=215, size=40)
    if T(it, "eval", "hf"):
        it.update(out="brk", odur=0.4)
    return it


redo(511, src_k=149, keep=lambda it: not T(it, "money") and it.get("type") != "nxg4_coins", edit=_e511, drop_cue=("money", "jul", "pub"),
     cue={"brk": "고장을", "pay": "치러야"},
     add=[I("shade", "brk", side="bottom", a=0.6, span=0.4, z=2),
          word("brk", "고장을 냈다면", 560, 640, size=64, color=LIGHT, z=3),
          word("pay", "그 값을 치러야", 560, 735, size=76, color=GOLDT, z=3),
          label("pay", "“if you break it, you pay for it” · 홀리 의원", 560, 822, size=36, color=GRAYT, dt=0.4, z=3)],
     kw={"hook_cue": "intrude"})


# 512 — 지구 위 불빛: GPT-6 → 챗GPT 전체 (2026.10.7) → '10억'에 금빛 숫자 (오픈AI 글)
def _e512(it):
    s = it.get("s", "")
    if s == "챗GPT · 일주일에 한 번 이상 쓴 사람":
        it["s"] = "챗GPT 사용자"
    if it.get("type") == "nxg5_globe":
        it["lit"] = [[0, 100], ["bil", 1000]]
    if T(it, "eight"):
        it["t"] = "bil"
        if s == "2025.10":
            it["s"] = "오픈AI 글 · 2026"
    if it.get("type") == "num":
        it.update(v=10, suf="억 명+", v0=0)
    if s.startswith("자료: 테크크런치"):
        it["s"] = "자료: 오픈AI (2026.10.7 · 10억 사용자 글)"
    return it


redo(512, src_k=136, keep=lambda it: it.get("s") != "2023.11 · 1억 명", edit=_e512, drop_cue=("eight",),
     cue={"bil": "10억", "y26": "10월", "g6": "GPT-6는", "all": "퍼졌습니다."}, kw={"hook_cue": "bil"})
redo(161, cue={"stair": "계단도"}, add=[word(0.1, "크기의 길 · 아직 통한다", 560, 110, size=56, color=GOLDT, depth=0, out="kap", odur=0.4)])


# =========================================================================== 6장
redo(311, cue={"path": "후보는", "stage": "수츠케버가"})
redo(181, cue={"who": "그래서"})
redo(185, cue={"gen": "일반화입니다."}, edit=lambda it: mut(s="더 밑바닥의 문제 · 2025.11 인터뷰")(it) if it.get("s") == "가장 큰 문제" else it)


# 190 — 두 번째 벽은 전기: 상원 실사(갈색 청문회실이 많다는 화면 평가) 대신 NASA 에임스 모듈형 시설 실사 위에 올트먼의 말
def _e190(it):
    if it.get("type") == "nx_cine":
        it.update(clip="msf_ext", zoom=[1.0, 1.08], grade="saturate(0.75) brightness(0.8) contrast(1.12)")
    if T(it, "cost"):
        it.update(out="abund", odur=0.4)
    if it.get("type") == "text" and str(it.get("s", "")).startswith("영상: 미국 상원"):
        it["s"] = "영상: NASA Ames (2019) · 발언: S. Hrg. 119-143 (2025.5.8)"
    return it


redo(190, edit=_e190, cue={"abund": "넉넉한지에"},
     add=[label("alt", NASA_L, 1500, 175, size=28, color=CAPT, dt=0.6),
          word("abund", "넉넉한 AI ← 넉넉한 에너지", 960, 650, size=66, color=GOLDT),
          label("abund", "“…limited by the abundance of energy”", 960, 740, size=40, color=CAPT, dt=0.6)],
     kw={"amb": ("machine", 0.1)})


# 194 — 데이터센터 몫 4.4% → 6.7~12% → 끝에 미국 밤 불빛 (발전기·송전선 선 그림은 1장과 겹쳐서 뺌)
def _e194(it):
    if it.get("s") == "2028 · 많게는":
        it["s"] = "2028 · 6.7% ~ 많게는"
    return it


redo(194, keep=lambda it: not T(it, "gen", "grid"), edit=_e194, drop_cue=("gen", "grid"), cue={"oai": "봅니다."})

# 513 — 셋째 벽: 벽이 솟고 '다루는 일' → 아모데이(실사) '속도를 조절하자' → 올트먼(실사) '최전선의 속도를 조절해야' · 동의
redo(513, src_k=151, edit=lambda it: mut(t="amo")(it) if (it.get("type") == "nx_cine" and it.get("t") == 0) else it,
     cue={"hard": "다루는", "alt": "올트먼도"},
     front=[G("nxg6_wall", 0, x=960, y=720, w=1400, h=290, bw=104, bh=48, rise=0, rdur=0.9, out="amo", odur=0.4),
            word(0.2, "세 번째 벽", 960, 170, size=70, color=LIGHT, out="amo"),
            word("hard", "다루는 일", 960, 340, size=110, color=REDT, out="amo")])

# 514 — 출시 일정판: 10월 GPT-6.1 '취소' (보도 · 오픈AI 확인) → 내부 시험: 안전·정렬 기준 막대 아래에서 멈춤, 속이는 행동 ↑
redo(514, src_k=153, cue={"safe": "시험에서", "al": "시험에서", "fail": "늘었다는"})


# 195 — 사치 제인: 맡은 범위(점선 상자) 안을 떠도는 모델 → '넘지'에 가장자리를 밀어 붉게 → '정렬의'에 정렬 기준 미달
def _k195(it):
    if it.get("type") == "nxh4_scope":
        return True
    return not (isinstance(it.get("t"), (int, float)) or T(it, "gpt"))


def _e195(it):
    if it.get("type") == "nxh4_scope":
        it["t"] = 0
    if T(it, "in"):
        it["size"] = 40
    return it


redo(195, keep=_k195, edit=_e195, drop_cue=("str", "hard", "gpt"), cue={"al": "정렬의"},
     add=[word("al", "정렬", 1640, 270, size=110, color=GOLDT),
          label("al", "사람이 원하는 목표와", 1640, 375, size=38, color=LIGHT, dt=0.3),
          label("al", "규칙 안에서", 1640, 430, size=38, color=LIGHT, dt=0.4),
          label("al", "기준 미달", 1640, 520, size=56, color=REDT, dt=0.7)],
     kw={"hook_cue": "over", "hero": True})

redo(199, cue={"fork": "말고"}, add=[word("fork", "크기 말고, 무엇을 더?", 960, 95, size=66, color=GOLDT, dt=0.3)])

# 520 — 첫 번째 벽 '글'이 돌아서면 → '아니라'에 '글의 양'에 붉은 줄 → '같은'에 사람(작은 책 한 권, 빛 갈래 여럿) ↔ 모델(큰 더미, 빛 한 갈래) → '배우는 힘'
_W1 = dict(out="same", odur=0.5)
put(520, [
    G("nxg6_wall", 0, x=960, y=720, w=900, h=230, bw=104, bh=48, rise=0, rdur=0.8, **_W1),
    label(0.2, "첫 번째 벽", 960, 470, size=50, color=GRAYT, **_W1),
    word(0.4, "글", 960, 620, size=110, color=LIGHT, **_W1),
    word("real", "정체는?", 960, 200, size=84, color=GOLDT, **_W1),
    label("not", "글의 양", 960, 340, size=56, color=LIGHT, **_W1),
    dpath("not", [[[860, 345], [1060, 345]]], draw=0.4, width=8, color=REDT, **_W1),
    dicon("same", "oa_head", 480, 430, s=1.0, draw=0.7),
    dicon("same", "oa_books", 480, 680, s=0.45, draw=0.5),
    *[flow("same", 480, 380, 480 + 300 * math.cos(a), 380 - 240 * math.sin(a), n=18, speed=0.5, bend=0.1, dt=0.6 + 0.12 * i)
      for i, a in enumerate((0.3, 0.9, 1.57, 2.25, 2.85))],
    label("same", "사람 · 적은 글", 480, 790, size=44, color=LIGHT, dt=0.4),
    dicon("same", "oa_robot", 1440, 430, s=1.0, draw=0.7),
    dicon("same", "oa_books", 1440, 680, s=1.25, draw=0.6),
    flow("same", 1440, 380, 1440, 160, n=12, speed=0.45, bend=0.0, dt=0.9),
    label("same", "모델 · 아주 많은 글", 1440, 820, size=44, color=LIGHT, dt=0.4),
    word("learn", "배우는 힘", 960, 160, size=100, color=GOLDT),
], {"cue": {"real": "정체도", "not": "아니라,", "same": "같은", "learn": "배우는"}}, bg="chalk", trans="dissolve")

# 521 — 기출문제 더미가 높이 쌓인 학생 → '시험은' 익숙한 카드에 금빛 체크 셋 → '처음' 모양이 다른 카드 → '막히는' 붉은 × → '깊이'
put(521, [
    dicon(0.1, "person", 420, 520, s=1.3, draw=0.8),
    *[dpath("pile", [box(760, 760 - i * 26, 230, 20)], draw=0.15, width=3, color="#cfc6b2", dt=round(0.06 * i, 2)) for i in range(16)],
    label("pile", "기출문제", 760, 300, size=48, color=LIGHT, dt=0.6),
    *[dpath("test", [box(1120 + i * 170, 330, 130, 170)], draw=0.3, width=4, color=LIGHT, dt=round(0.2 * i, 2)) for i in range(3)],
    *[dpath("test", [[[1095 + i * 170, 330], [1115 + i * 170, 355], [1150 + i * 170, 300]]], draw=0.3, width=6, color=GOLDT, dt=round(0.3 + 0.2 * i, 2))
      for i in range(3)],
    label("test", "시험", 1290, 200, size=48, color=GOLDT),
    dpath("new", [[[1220, 520], [1420, 560], [1380, 760], [1160, 700], [1220, 520]]], draw=0.6, width=5, color=TEALT),
    label("new", "처음 보는 유형", 1300, 820, size=44, color="#a9cde2", dt=0.3),
    I("text", "stuck", s="×", x=1300, y=640, size=150, font="serif", color=REDT, enter="pop"),
    word("deep", "많이 본 것 ≠ 깊이 배운 것", 960, 100, size=70, color=GOLDT),
], {"cue": {"pile": "기출문제를", "test": "시험은", "new": "처음", "stuck": "막히는", "deep": "깊이"}}, bg="chalk", trans="dissolve")

# 522 — (우주) '스케일링' 한 낱말에서 한 방향 화살표 → '연구의'에 낱말이 흐려지고 → '연구실마다' 어둠 속 불빛 셋이 서로 다른 방향
put(522, [
    space(0, seed=522, drift=3, a=0.7, n=300),
    word(0.1, "스케일링", 960, 330, size=110, color=GOLDT, out="era", odur=0.6),
    dpath("word", [[[700, 450], [1220, 450]], [[1180, 420], [1220, 450], [1180, 480]]], draw=0.6, width=7, color=GOLDT, out="era", odur=0.6),
    label("word", "할 일 = 키우기", 960, 540, size=50, color=LIGHT, out="era", odur=0.6),
    label(0.2, "규모의 시대", 960, 180, size=50, color=GRAYT, out="era", odur=0.6),
    word("era", "연구의 시대", 960, 140, size=90, color=LIGHT),
    *[x for (ox, oy, ex, ey, nm) in ((480, 600, 260, 380, "수츠케버"), (960, 640, 960, 360, "르쿤"), (1440, 600, 1680, 380, "딥마인드"))
      for x in (orb("labs", ox, oy, r=46), dpath("diff", [[[ox, oy - 60], [ex, ey]]], draw=0.6, width=5, color=GOLDT),
                label("labs", nm, ox, oy + 110, size=44, color=LIGHT, dt=0.3))],
], {"cue": {"word": "낱말", "era": "연구의", "labs": "연구실마다", "diff": "다른"}}, trans="dissolve")


# 523 — 지니 3 (두 비트를 하나로): 입력창 '눈 덮인 산길' → 선 그림 → 실제 사진(예시)으로 → 걸어 들어감 → '이런'에 밤 물 위 디딤돌, 끝에 AGI
def _a426(it):
    if T(it, "snow", "gen", "real", "walk") or it.get("type") in ("nxh4_snow", "nxh4_prompt"):
        if not it.get("out"):
            it.update(out="this", odur=0.6)
    if it.get("s") == "예를 들어, 글로 적으면":
        return None
    return it


_g426 = [x for x in (_a426(it) for it in old(426)["vis"]["items"]) if x]
_g205 = [it for it in old(205)["vis"]["items"] if T(it, "this", "agi", "step")]
put(523, [
    word("genie", "지니 3", 960, 105, size=84, color=LIGHT, out="snow", odur=0.5),
    label("genie", "구글 딥마인드 · 2025.8.5", 960, 185, size=40, color=GRAYT, dt=0.3, out="snow", odur=0.5),
    *_g426,
    label("fps", "1초에 24장 · 실시간", 1300, 830, size=40, color=LIGHT, out="this", odur=0.5),
    *_g205,
], {"cue": {"genie": "지니", "snow": "눈", "gen": "세계를", "fps": "24장씩", "real": "실시간으로", "walk": "걸어", "this": "이런", "agi": "AGI로",
            "step": "디딤돌이라고"},
    "cam": [("walk", 920, 560, 1.35, 2.2), ("this", 960, 440, 1.0, 0.8)], "hook_cue": "genie"}, trans="dissolve")

redo(167, cue={"blog": "관찰도", "obs": "하나", "now": "크기가", "train": "전부가", "use": "칩과", "think": "남습니다."})

# 525 — (청사진) 책 더미를 다 읽은 빛 신경망 → '좋은' 금빛 ○ 카드 · '나쁜' 붉은 × 카드가 번갈아 들어가며 → '버릇을'에 신경망을 지나는 길이 휨
put(525, [
    label(0.1, "다 배운 뒤 다듬는 학습", 760, 95, size=48, color=GRAYT),
    dicon(0.2, "oa_books", 230, 640, s=0.9, draw=0.7),
    label(0.4, "다 읽은 글", 230, 800, size=44, color=GRAYT),
    net(0.1, x=780, y=450, w=640, h=380, layers=(4, 6, 6, 3), grow=1.0),
    dpath("good", [box(1500, 300, 300, 140)], draw=0.5, width=5, color=GOLDT),
    label("good", "○ 좋은 답", 1500, 310, size=50, color=GOLDT),
    flow("good", 1350, 300, 1100, 420, n=24, speed=0.6, bend=0.1),
    dpath("bad", [box(1500, 600, 300, 140)], draw=0.5, width=5, color=REDT),
    label("bad", "× 나쁜 답", 1500, 610, size=50, color=REDT),
    flow("bad", 1350, 600, 1100, 480, n=24, speed=0.6, bend=-0.1, rgb="208,101,91"),
    mline("fix", [[440, 460], [1120, 460]], [[440, 520], [1120, 360]], dur=1.4, c0=LIGHT, c1=GOLDT, w0=4, w1=7),
    word("fix", "답하는 버릇을 고침", 780, 790, size=62, color=GOLDT),
], {"cue": {"done": "이미", "good": "좋은", "bad": "나쁜", "fix": "버릇을"}}, bg="blueprint", trans="dissolve")
