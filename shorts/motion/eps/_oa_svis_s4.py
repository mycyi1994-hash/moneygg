"""오픈AI 편 홍보 쇼츠 4 (oa_s4) 화면 — 영상미 3판 (본편과 같은 문법: 맞춤 은유 · 실제 자료 · 변하는 움직임).
세로 1080×1920, 화면 절대 좌표. 가운데 패널 x 0~1080 · y 430~1390 (가운데 540, 910). 위는 제목 2줄, 아래는 자막.
안내 = scratchpad/p2/brief_shorts3.md. 공통 조각 = _oa_nx.py, 본편 구간 조각 = web/scenes/paper_noir_g*.js (nxg*_…), 이 편 전용 = web/scenes/paper_noir_s4.js (nxs4_…).
VIS = {비트 번호(0부터): {"vis": …, "kw": {…}}}. 사실·숫자·출처 글은 _oa_svis.py 의 지금 화면 그대로.
"""
from ._kit import I
from ._oa import V, num, text
from ._oa_nx import (cine, const, dicon, dpath, flow, gate, ground, hang, mline, morph, net, orb, plane, qmark, rain, scale, space, tower,
                     trace)
from ._oa_nx import phone as nphone
from ._oa_svis import vcredit, vspace
from ._oa_vis_mj import label, prt, word

LIGHT, GOLDT, REDT, GRAYT = "#f3efe6", "#e8c75a", "#d0655b", "#a7a296"

VIS = {}


def put(i, items, kw=None, **vk):
    VIS[i] = {"vis": V(items, **vk), "kw": kw or {}}



# =====================================================================================================
# 흐름 (2026-11-10 3차 평가 반영 대본): (어두운 들판) 칩 판이 0초부터 한 장씩 떨어져 쌓이며 거대한 탑이 자라고 '끝나'에 그 뒤로 해가 짐 →
# 백악관 실사가 '667조'에 스타게이트 아치로 오므라들어 그를 문 안에 세움 → 같은 날 백악관(세 사람) 위 5,000억 달러 → 실제 항공사진(애빌린)이
# 눕고 건물 여덟 동 → (청사진) 칩 기판에 계약이 하나씩 → '합계는'에 판이 어두워지며 냉각탑 30기 → 상원 실사 위 블로그 문장 + 로그 곡선 →
# (청사진) 칩 계단: 한 칸 = 자원 ×10 → (분필) 금화가 계단을 굴러 약 10분의 1씩, 쓰임의 불빛 언덕 → (그 불빛 속으로) 애빌린 들판에 GPU 불빛이
# 번지고 0초의 그 탑이 더 크게 다시 솟으며, 졌던 해가 그 뒤로 떠오름 (모순을 키움) → (밤) 2023년의 말풍선과 다시 선 탑 사이 물음표 하나 →
# 탑의 뿌리 속으로 → 본편 카드. 이름표·작은 글은 폰에서 읽히게 앞 판의 약 1.4배 (L 의 px = 화면 픽셀 크기).
# =====================================================================================================
import math  # noqa: E402

VG = "Photo: Village Global (Flickr), CC BY 2.0"
WH = "영상: The White House (2025.1.21)"
SEN25 = "영상: 미국 상원 상무위원회 (2025.5.8)"
NAIP = "항공사진: USDA NAIP 2022 (퍼블릭 도메인)"
SAM_BLOG = "샘 올트먼 블로그 '세 가지 관찰' (2025.2)"
CAPT = "#d9d3c4"
ALT = {"zoom": 2.6, "fx": 0.52, "fy": 0.41}         # altman22 얼굴 메달 (얼굴 = 사진의 0.52, 0.43)

_CUE1 = {"rise", "rise2", "set", "branch", "at", "beam", "rim", "lay", "pathT", "wide", "glow", "ghost", "mv", "strike", "flow", "grow", "dawn", "crown"}


def _cues_in(it: dict) -> list:
    out = [v for k, v in it.items() if k in _CUE1 and isinstance(v, str)]
    typ = it.get("type", "")
    if typ == "nx_plane":
        out += [b[5] for b in it.get("blocks", []) if isinstance(b[5], str)] + [b[6] for b in it.get("blocks", []) if isinstance(b[6], str)]
        out += [m[3] for m in it.get("marks", []) if isinstance(m[3], str)]
    if typ == "nxg1_board":
        for s in it.get("sockets", []):
            out += [c for c in (s[2:3] + s[4:5]) if isinstance(c, str)]
    if typ == "nxs4_steps":
        out += [s[5] for s in it.get("steps", []) if isinstance(s[5], str)]
    if typ == "nxg6_cheap":
        out += [c for c in it.get("drop", []) if isinstance(c, str)] + [c[0] for c in it.get("lights", []) if isinstance(c[0], str)]
    if typ == "nxg6_river":
        out += [b[1] for b in it.get("branches", []) if isinstance(b[1], str)]
    return out


def put(i, items, kw=None, **vk):
    cue = (kw or {}).get("cue") or {}
    for it in items:
        for c in _cues_in(it):
            assert c in cue, f"oa_s4 비트 {i}: 조각 {it.get('type')} 의 cue '{c}' 가 cue={{…}} 에 없음"
    for c in (kw or {}).get("cam") or []:
        assert not isinstance(c[0], str) or c[0] in cue, f"oa_s4 비트 {i}: cam cue '{c[0]}' 없음"
    hc = (kw or {}).get("hook_cue")
    assert hc is None or hc in cue, f"oa_s4 비트 {i}: hook_cue '{hc}' 없음"
    vk.setdefault("drift", 0.03)
    VIS[i] = {"vis": V(items, **vk), "kw": kw or {}}


def X(name, t=0, **kw) -> dict:
    """맞춤 조각 (본편 nxg1_·nxg3_·nxg4_·nxg6_ 또는 이 편 nxs4_)."""
    return I(name, t, **{"in": "none", **kw})


def L(t, s, x, y, px=62, color=GRAYT, **kw) -> dict:
    """손글씨 이름표 · 날짜. 2026-11-11 평가(이름표 높이 1.5% → 폰에서 작음): 66px 아래는 66px로 (화면 높이 2% 안팎), 넓은 글은 maxW 안에서 줄어듦."""
    return I("text", t, s=s, x=x, y=y, size=max(px, 66), font="hand", color=color, **{"maxW": 900, **kw})


def cr(t, s, light=False, **kw) -> dict:
    """출처 글 (패널 오른쪽 아래) — out 등 덧붙일 수 있게."""
    return {**vcredit(t, s, light=light), **kw}


def ground(t=0, hy=900, a=0.7, **kw) -> dict:
    return X("nxs4_ground", t, x=0, y=0, hy=hy, bot=1392, vx=540, speed=0.04, a=a, depth=0, **kw)


def lt(t, s, x, y, size=58, color=LIGHT, **kw) -> dict:
    """왼쪽 맞춤 명조 한 줄 (실사 아래 인용)."""
    return I("text", t, s=s, x=x, y=y, size=size, font="serif", color=color, align="left", enter="fade", **kw)


# 2026-11-11 평가 반영 대본 (9비트): 0 667조 원(0초 숫자) · 1 스타게이트 계획 · 2 계약 → 30GW (나열 없이) · 3 2023년의 말 · 4 블로그 로그 ·
# 5 한 칸 = ×10 (추락) · 6 값이 1/10 · 7 '그런데' 그날의 뒷문장 '다른 방식으로 더 좋게'(C16) · 8 끝 (아스트라 문장은 1편에만)
# 0 — (실사, 훅) 0초부터 백악관 연단의 올트먼(영상)이 스타게이트 아치 안에 서고 왼쪽에 큰 '667조 원' → '스타게이트'에 이름 → '맨'에서 빛기둥
#     (평가: 숫자 카운터가 왼쪽 끝에서 잘림 → 숫자를 안쪽으로 · 0초부터 다 보이게)
put(0, [
    X("nxg6_archcine", 0, x=540, y=900, w=1080, h=900, clip="wh_altman", zoom=(1.0, 1.04), kb=6, fx=0.72, fy=0.3,
      at=0.0, dur=0.9, aw=420, ah=870, ax=110, ay=440, beam="front", fin=0.05, grade="saturate(0.7) brightness(0.92) contrast(1.12)"),
    num(0, 667, 265, 820, size=150, color=GOLDT, depth=0, **{"in": "none"}),
    text(0, "조 원", 265, 935, size=84, font="serif", color=GOLDT, depth=0, **{"in": "none"}),
    L("yr", "2025.1.21", 265, 560, 70, LIGHT, stroke="rgba(0,0,0,0.7)"),
    L("yr", "백악관", 265, 645, 66, GRAYT, stroke="rgba(0,0,0,0.7)", dt=0.2),
    L("sg", "스타게이트", 265, 1070, 70, GOLDT),
    L("front", "맨 앞", 265, 1170, 76, LIGHT),
    L("front", "샘 올트먼", 265, 1255, 66, LIGHT, dt=0.3),
    cr(0, WH, light=True),
], {"cue": {"won": "667조", "front": "맨", "yr": "2025년", "sg": "스타게이트입니다."}, "hero": True}, trans="black")

# 1 — (같은 날 백악관, 실사 16:9) 세 사람 위 '오픈AI와'·'소프트뱅크'에 붉은 동그라미 → '4년'에 숫자 '5,000억 달러' → '미국에'에 영상이 물러나고
#     실제 항공사진(애빌린, 첫 부지)이 원근으로 누운 뒤 '데이터센터를'에 건물 여덟 동이 솟아 창에 불 (평가: 전환의 검은 0.5초 → 겹쳐 바꿈, 영상은 바로)
_B8 = [(u, v, 70, 56, 62, "dc", True, False) for u, v in
       ((0.62, 0.32), (0.70, 0.32), (0.52, 0.465), (0.575, 0.465), (0.63, 0.465), (0.685, 0.465), (0.36, 0.50), (0.42, 0.50))]
_PL = dict(w=900, h=790, crop=(0.16, 0.10, 0.96, 0.80), hy=-470, ny=400, zf=2.3, wn=1750, grade="saturate(0.9) brightness(0.92) contrast(1.12)")
put(1, [
    cine(0, 540, 1000, 1080, 608, clip="wh_group", zoom=(1.0, 1.0), feather=0.06, fin=0.05, out="us", odur=0.7),
    L(0.0, "2025.1.21 · 백악관", 540, 545, 66, CAPT, out="yrs", **{"in": "none"}),
    I("circle", "oa", x=938, y=852, rx=46, ry=58, color=REDT, width=5, out="us"),
    L("oa", "샘 올트먼", 880, 960, 66, LIGHT, stroke="rgba(0,0,0,0.75)", out="us"),
    I("circle", "sb", x=716, y=858, rx=46, ry=58, color=REDT, width=5, out="us"),
    L("sb", "손정의", 650, 765, 66, LIGHT, stroke="rgba(0,0,0,0.75)", out="us"),
    plane("us", 540, 930, "naip22", lay=0.15, ldur=1.3, blocks=_B8, litStep=0.15, **_PL),
    L("yrs", "4년 · 미국 AI 데이터센터", 540, 545, 66, LIGHT),
    num("yrs", 5000, 540, 660, size=118, color=GOLDT, suf="억 달러", v0=0, roll=1.0, depth=0),
    L("dc", "첫 부지 · 텍사스 애빌린", 540, 1340, 66, LIGHT, stroke="rgba(0,0,0,0.75)", dt=0.5),
    cr(0, WH, light=True, out="us"),
    cr("us", NAIP),
], {"cue": {"oa": "오픈AI와", "sb": "소프트뱅크", "yrs": "4년", "us": "미국에", "dc": "데이터센터를"}, "hero": True}, trans="dissolve")

# 2 — (청사진) 칩 기판: 오라클(데이터센터 선반)과 칩 회사들의 소켓에 칩이 빠르게 내려앉고 가운데 오픈AI 고리로 금빛 선 →
#     '합계는'에 판이 어두워지고 원근 들판에 냉각탑 30기가 차례로 솟음 (30GW) — 평가: 회사 이름을 말로 늘어놓지 않음
put(2, [
    X("nxg1_board", 0, x=540, y=930, w=980, h=560, cs=128, draw=0.8, hub=[0, -110],
      sockets=[[-320, 110, "n", "chip"], [0, 110, "a", "chip"], [320, 110, "b", "chip"]], out="sum", odur=0.6),
    I("text", 0.4, s="오픈AI", x=540, y=832, size=34, font="serif", color=GOLDT, enter="fade", out="sum", odur=0.6),
    dicon("o", "oa_dc", 540, 655, s=0.85, draw=0.7, color="#d6e8f4", out="sum", odur=0.6),
    dpath("o", [[[540, 712], [540, 748]]], draw=0.4, width=5, color=GOLDT, dt=0.4, out="sum", odur=0.6),
    word("o", "오라클", 820, 676, size=64, color=LIGHT, out="sum", odur=0.6),
    word("n", "엔비디아", 220, 1190, size=58, color=LIGHT, out="sum", odur=0.6),
    word("a", "AMD", 540, 1190, size=58, color=LIGHT, out="sum", odur=0.6),
    word("b", "브로드컴", 860, 1190, size=58, color=LIGHT, out="sum", odur=0.6),
    word(0.1, "계약", 540, 548, size=86, color=LIGHT, out="sum", odur=0.6),
    X("nxg3_dim", 0, x=0, y=0, x0=0, y0=430, w=1080, h=962, a=0.82, at="sum", d=0.7),
    ground("sum", hy=980, a=0.8),
    X("nxg1_towers", "sum", x=0, y=0, n=30, at="g30", span=2.0, hy=980, vx=540, F=330, Hc=1.5, cols=6),
    L("sum", "올트먼이 밝힌 약속의 합계", 540, 545, 66, GRAYT),
    num("g30", 30, 540, 680, size=150, color=GOLDT, v0=1, roll=0.9, suf="GW", depth=0),
    cr(0, "오픈AI 발표 (2025.7~10)", out="sum"),
    cr("sum", "올트먼 X 게시물·라이브 (2025.10.28~29)"),
], {"cue": {"o": "오라클과", "n": "칩", "a": "회사들의", "b": "계약이", "sum": "합계는", "g30": "30기가와트"},
    "hook": True, "hook_cue": "g30"}, bg="blueprint", trans="dissolve")

# 3 — (어두운 들판) 칩 판이 한 장씩 떨어져 쌓이며 탑이 자람('거대한, 아주 거대한') → '끝나'에 탑 뒤로 해가 지고 붉은 '끝나 가고 있다'
put(3, [
    vspace(0, seed=31, drift=3, a=0.45, n=200),
    X("nxs4_tower", 0, x=540, y=1180, w=190, h=560, h0=170, grow=0, gdur=2.4, set="end", sunX=-290, sunY=360, hw=520),
    X("nxg4_face", 0, x=840, y=640, img="altman22", r=118, fin=0.3, **ALT),
    L(0.1, "샘 올트먼", 840, 825, 66, LIGHT),
    L("y23", "2023.4", 840, 900, 70, GOLDT),
    L("y23", "MIT 행사", 840, 970, 66, GOLDT, dt=0.2),
    L("g1", "거대한 모델의 시대", 400, 545, 70, LIGHT),
    dpath("end", [[[150, 525], [650, 519]]], draw=0.5, width=7, color=REDT),
    word("end", "끝나 가고 있다", 540, 1268, size=88, color=REDT),
    L("end", "“giant, giant models”", 540, 1340, 56, GRAYT, dt=0.7),
    cr(0, "와이어드 (2023.4.17) · " + VG),
], {"cue": {"y23": "2023년", "g1": "거대한,", "g2": "아주", "end": "*끝나", "said": "말했습니다."}, "hero": True}, trans="dissolve")

# 4 — (실사) 2025년 상원의 올트먼(영상, 패널 가득) → '블로그에는'에 아래가 어두워지며 블로그 문장이 한 줄씩, '로그와'에 금빛 + 로그 곡선
_LOG = [[692 + 300 * i / 24, round(1306 - 250 * math.log10(1 + 9 * i / 24), 1)] for i in range(25)]
put(4, [
    cine(0, 540, 910, 1080, 960, clip="b_altman25", zoom=(1.0, 1.06), fx=0.42, fy=0.4, feather=0.08),
    L(0.4, "샘 올트먼 · 2025.5 미국 상원", 540, 545, 66, CAPT, stroke="rgba(0,0,0,0.6)", out="blog"),
    I("shade", "blog", side="bottom", a=0.92, span=0.56, depth=0),
    L("blog", "블로그 '세 가지 관찰' · 2025.2", 540, 988, 66, LIGHT),
    lt("ai", "AI의 지능은", 70, 1090, size=60),
    lt("res", "쏟은 자원의", 70, 1172, size=60),
    lt("log", "로그와 대략 같다", 70, 1288, size=76, color=GOLDT),
    dpath("ai", [[[690, 1308], [690, 1030]], [[690, 1308], [1000, 1308]]], draw=0.6, width=3, color=LIGHT),
    L("ai", "지능", 640, 1052, 66, LIGHT, dt=0.4),
    L("ai", "자원", 940, 1356, 66, LIGHT, dt=0.4),
    dpath("log", [_LOG], draw=1.0, width=6, color=GOLDT),
    cr(0, SEN25, light=True, out="blog"),
    cr("blog", SAM_BLOG),
], {"cue": {"feb": "2월,", "blog": "블로그에는", "ai": "AI의", "intel": "지능이", "res": "자원의", "log": "*로그*와", "approx": "대략"}, "hero": True,
    "hook_cue": "log"}, trans="dissolve")

# 5 — (청사진, 세로 전용, 추락) 위로 갈수록 넓어지는 칩 층: 칩 하나 위의 분필 사람 → '칸'에 위층으로 화살표 → '열'에 칩 열 개 층이 채워지고 뛰어오름 →
#     '뜻입니다'에 그 위 칩 100개 자리(점선) — 한 칸 오를 때마다 받침이 10배
put(5, [
    X("nxs4_ladder", 0, x=0, y=0, cx=540, fill=0.6, man=1.5,
      levels=[[1150, 1, 1, 76, 0.05, False], [960, 1, 10, 62, "ten", False], [650, 5, 20, 42, "mean", True]]),
    dpath(0.05, [[[70, 1250], [70, 640]], [[56, 662], [70, 640], [84, 662]]], draw=0.5, width=3.5, color="#cfe0ec"),
    *[dpath(t0, [[[58, y], [82, y]]], draw=0.2, width=3.5, color="#cfe0ec") for t0, y in ((0.3, 1150), ("ten", 960), ("mean", 650))],
    I("text", 0.2, s="똑똑함", x=96, y=1236, size=66, font="hand", color="#cfe0ec", align="left", enter="fade"),
    dpath("kan", [[[620, 1128], [620, 992]], [[604, 1012], [620, 992], [636, 1012]]], draw=0.4, width=5, color=LIGHT),
    L("kan", "한 칸", 735, 1070, 66, LIGHT, out="ten"),
    L(0.2, "×1", 680, 1180, 66, LIGHT),
    L("ten", "×10", 920, 952, 70, GOLDT, dt=0.4),
    L("mean", "×100", 890, 628, 70, GOLDT, dt=0.3),
    L(0.1, "똑똑함 한 칸 =", 300, 545, 66, LIGHT),
    word("ten", "자원 ×10", 760, 552, size=78, color=GOLDT),
], {"cue": {"smart": "똑똑함을", "kan": "칸", "ten": "열", "mean": "뜻입니다."}}, bg="blueprint", trans="dissolve")

# 6 — (분필 칠판) 같은 글의 ② 줄이 '비용이'에 금빛 → 금화가 '12개월마다'·'떨어지고'에 계단을 굴러 약 10분의 1씩 작아지고,
#     '값이'·'훨씬'에 아래 쓰임의 불빛 언덕이 넓게 자람
put(6, [
    L(0.1, "같은 글 · 2025.2", 690, 545, 66, GRAYT, out="cost"),
    L("cost", "같은 수준 AI를 쓰는 값", 640, 545, 66, LIGHT),
    dpath(0, [[[560, 586], [930, 586], [930, 886], [560, 886], [560, 586]]], draw=0.7, width=3.5, color=LIGHT, out="m12", odur=0.5),
    *[dpath(0.4 + j * 0.2, [[[640, 706 + j * 70], [900 - (j % 2) * 60, 706 + j * 70]]], draw=0.4, width=4, color="#cfc6b2", out="m12", odur=0.5) for j in range(3)],
    *[L(0.4 + j * 0.2, "①②③"[j], 600, 722 + j * 70, 50, GRAYT, out="m12", odur=0.5) for j in range(3)],
    dpath("cost", [[[635, 776], [905, 776]]], draw=0.5, width=8, color=GOLDT, out="m12", odur=0.5),
    L(0.2, "세 가지 관찰", 745, 642, 52, LIGHT, out="m12", odur=0.5),
    X("nxg6_cheap", 0, x=540, y=900, sx=-420, sy=-190, sw=290, sh=190, drop=["m12", "fall"], hill=[-70, 470, 460, 270],
      lights=[["cheap", 220], ["many", 520]]),
    L("m12", "12개월", 540, 782, 66, GRAYT),
    L("fall", "12개월", 830, 972, 66, GRAYT),
    word("m12", "12개월마다 약 1/10", 735, 652, size=56, color=GOLDT),
    L("many", "훨씬 더 많이", 290, 1052, 70, GOLDT),
    cr(0, SAM_BLOG),
], {"cue": {"same": "같은", "cost": "비용이", "m12": "12개월마다", "approx": "약", "fall": "떨어지고,", "cheap": "값이", "many": "훨씬"}},
    bg="chalk", trans="dissolve")

# 7 — ('그런데', 밤 들판) 3의 칩 판 탑과 2023년의 말풍선이 다시 → '뒷문장이'에 아래 둘째 말풍선이 그려지고 금빛 '다른 방식으로' + 원문 →
#     '크기'에 탑 쪽 길은 흐려지고 다른 쪽으로 금빛 길이 갈라져 나감 '다른 길'
put(7, [
    vspace(0, seed=37, drift=3, a=0.5, n=220),
    ground(0, hy=1230, a=0.6),
    X("nxs4_tower", 0, x=930, y=1250, w=90, h=160, pre=True, dawn=-9, sunX=10, sunY=120, hw=160, ground=False),
    X("nxs4_bubble", 0, x=470, y=620, rx=380, ry=118, tail=[-110, 160], draw=0.6),
    L(0.1, "거대한 모델의 시대는", 470, 590, 66, LIGHT),
    L(0.25, "끝나 가고 있다", 470, 662, 70, REDT),
    L(0.0, "2023.4 · MIT", 760, 800, 66, GRAYT),
    X("nxs4_bubble", "back", x=540, y=930, rx=420, ry=130, tail=[150, 170], draw=0.8, col="rgba(232,199,90,0.95)"),
    word("way", "다른 방식으로", 540, 920, size=80, color=GOLDT),
    L("way", "더 좋게 만들겠다", 540, 1000, 70, LIGHT, dt=0.4),
    L("back", "“We'll make them better in other ways.”", 520, 1085, 52, CAPT, dt=0.6, maxW=740),
    dpath("size", [[[540, 1390], [720, 1290], [900, 1262]]], draw=0.7, width=5, color="rgba(239,232,216,0.45)"),
    dpath("size", [[[540, 1390], [380, 1270], [160, 1250]]], draw=0.9, width=7, color=GOLDT, dt=0.3),
    L("size", "다른 길", 230, 1205, 74, GOLDT, dt=0.6),
    cr(0, "와이어드 (2023.4.17)"),
], {"cue": {"y23": "2023년", "back": "뒷문장이", "way": "*다른", "size": "크기"}, "hero": True, "hook_cue": "way"}, trans="dissolve")

# 8 — (밤 들판, 끝) 2023년의 말풍선과 다시 선 칩 판 탑 사이 '틀린'에 물음표 별자리 하나 → '뿌리부터'에 탑의 뿌리(땅) 속으로 다가감 → 본편 카드
put(8, [
    vspace(0, seed=37, drift=3, a=0.5, n=220),
    ground(0, hy=1200, a=0.6),
    X("nxs4_tower", 0, x=790, y=1200, w=170, h=410, pre=True, dawn=-9, sunX=150, sunY=330, hw=360, ground=False, out="main", odt=0.4),
    X("nxs4_bubble", 0, x=450, y=620, rx=390, ry=122, tail=[-120, 172], draw=0.8, out="root"),
    L(0.2, "거대한 모델의 시대는", 450, 590, 66, LIGHT, out="root"),
    L(0.35, "끝나 가고 있다", 450, 662, 70, REDT, out="root"),
    const("wrong", 300, 1130, qmark(1.6), draw=1.4, out="main", odt=0.4),
    word("wrong", "정말 틀린 걸까?", 540, 1322, size=70, color=GOLDT, out="root"),
    prt("main", "thumb_main", 540, 860, 920, 518, cap="본편 · 오픈AI 스타게이트", rot=-0.015, zoom=[1.0, 1.04], dt=0.3, depth=0),
    L("main", "그 셈법의 뿌리부터", 540, 1300, 74, REDT, dt=0.6, depth=0),
], {"cue": {"wrong": "틀린", "root": "뿌리부터", "main": "본편에서"},
    "cam": [("root", 790, 1180, 1.7, 0.55)]}, trans="dissolve")
