"""오픈AI 편 홍보 쇼츠 2 (oa_s2) 화면 — 영상미 3판 (본편과 같은 문법: 맞춤 은유 · 실제 자료 · 변하는 움직임).
세로 1080×1920, 화면 절대 좌표. 가운데 패널 x 0~1080 · y 430~1390 (가운데 540, 910). 위는 제목 2줄, 아래는 자막.
안내 = scratchpad/p2/brief_shorts3.md. 공통 조각 = _oa_nx.py, 본편 구간 조각 = web/scenes/paper_noir_g*.js (nxg*_…), 이 편 전용 = web/scenes/paper_noir_s2.js (nxs2_…).
VIS = {비트 번호(0부터): {"vis": …, "kw": {…}}}. 사실·숫자·출처 글은 _oa_svis.py 의 지금 화면 그대로.
"""
from ._kit import I
from ._oa import V, num
from ._oa_nx import (cine, const, dicon, dpath, flow, gate, ground, hang, mline, morph, net, orb, plane, qmark, rain, scale, space, tower,
                     trace)
from ._oa_nx import phone as nphone
from ._oa_svis import vcredit, vspace
from ._oa_vis_mj import label, prt, word
import math

LIGHT, GOLDT, REDT, GRAYT = "#f3efe6", "#e8c75a", "#d0655b", "#a7a296"

VIS = {}


def put(i, items, kw=None, **vk):
    VIS[i] = {"vis": V(items, **vk), "kw": kw or {}}



# =====================================================================================================
# 흐름 (본편 4장 '닷새'를 세로로, 2026-11-10 3차 평가 반영 대본): 770개의 빛 점이 편지로 날아가 서명(훅) → 해임: 실사 앞 흰 이름표가 넘어짐 →
# 청사진 이사회 여섯 자리 중 한 자리가 수츠케버 얼굴이 되고 그 아래 '믿음' 금실에 매달린 문(끝 비트에서 다시 부름) → 분필 닷새 칸 + 발표문
# 'not consistently candid', 발표문의 올트먼 사진이 빛을 잃음 → 밤 들판의 오픈AI 건물(빈 의자 창) · 임시 CEO 이름표 둘 · 마이크로소프트 건물이 솟고
# 올트먼 메달이 그리로 → 같은 들판, 직원들의 편지: 오픈AI 창의 금빛(서명)이 마이크로소프트 쪽으로 흘러가고 오픈AI 건물이 어두워짐(제목의 '이유') →
# 편지 속 수츠케버 이름 → 실사 '깊이 후회합니다' → 같은 들판, 메달이 빈 의자 창으로 → 분필 탁자(이사회 부름) · 돋보기 조사 · 금빛 봉인 →
# (우주) 수츠케버 메달이 '믿음' 실을 두고 떠나 청록 빛 SSI → 그 실의 매다는 점이 올트먼에게로 → 본편 카드
# 이름표·작은 글은 폰에서 읽히게 앞 판의 약 1.4배 (L 의 px = 화면 픽셀 크기).
# =====================================================================================================
VG = "Photo: Village Global (Flickr), CC BY 2.0"
JUR = "Photo: Steve Jurvetson, CC BY 2.0"
CAPT = "#d9d3c4"                                     # 실사 위 이름표
ALT = {"zoom": 2.6, "fx": 0.52, "fy": 0.41}         # altman22 얼굴 메달 (얼굴 = 사진의 0.52, 0.43)
ILYA_F = {"zoom": 9.0, "fx": 0.597, "fy": 0.615}    # 2014 스탠퍼드 패널 사진의 수츠케버 얼굴 메달

# 이 편 맞춤 조각에서 cue 이름을 받는 칸 (엔진은 t·out 만 검사하므로 스스로 검사)
_CUE1 = {"lit", "go", "mv", "up", "fall", "at", "six", "hl", "ceoOn", "gold", "rise", "seal", "ghost", "glow", "sink", "dim", "noon", "beam", "wide"}


def _cues_in(it: dict) -> list:
    out = [v for k, v in it.items() if k in _CUE1 and isinstance(v, str)]
    if isinstance(it.get("scan"), list) and isinstance(it["scan"][0], str):
        out.append(it["scan"][0])
    v = it.get("hl")
    if isinstance(v, list) and v and isinstance(v[-1], str):
        out.append(v[-1])
    v = it.get("quote")
    if isinstance(v, list) and len(v) > 2 and isinstance(v[2], str):
        out.append(v[2])
    for row in (it.get("on") if it.get("type") == "nxs2_days" else None) or []:
        if isinstance(row, list) and len(row) > 1 and isinstance(row[1], str):
            out.append(row[1])
    return out


def put(i, items, kw=None, **vk):
    cue = (kw or {}).get("cue") or {}
    for it in items:
        for c in _cues_in(it):
            assert c in cue, f"oa_s2 비트 {i}: 조각 {it.get('type')} 의 cue '{c}' 가 cue={{…}} 에 없음"
    for c in (kw or {}).get("cam") or []:
        assert not isinstance(c[0], str) or c[0] in cue, f"oa_s2 비트 {i}: cam cue '{c[0]}' 없음"
    vk.setdefault("drift", 0.03)
    VIS[i] = {"vis": V(items, **vk), "kw": kw or {}}


def X(name, t=0, **kw) -> dict:
    """맞춤 조각 (nxg3_·nxg4_ 본편 조각 또는 nxs2_ 이 편 조각)."""
    return I(name, t, **{"in": "none", **kw})


def L(t, s, x, y, px=62, color=GRAYT, **kw) -> dict:
    """손글씨 이름표 · 날짜 (px = 화면 픽셀 크기). 2026-11-11 평가: 이름표 높이 1.5% → 폰에서 작음 → 66px 아래는 66px로
    (손글씨 한글 높이 ≈ 글자 크기의 0.58 → 화면 높이 2% 안팎), 넓은 글은 maxW 안에서 줄어듦."""
    return I("text", t, s=s, x=x, y=y, size=max(px, 66), font="hand", color=color, **{"maxW": 900, **kw})


def cr(t, s, light=False, **kw) -> dict:
    """출처 글 (패널 오른쪽 아래) — out 등 덧붙일 수 있게."""
    return {**vcredit(t, s, light=light), **kw}


def still(t, s, x, y, size=52, color=LIGHT, font="serif", **kw):
    """이어지는 장면에서 이미 떠 있던 글 (등장 효과 없이)."""
    return I("text", t, s=s, x=x, y=y, size=size, font=font, color=color, **{"in": "none", **kw})


def night(seed=41):
    """세로 밤 들판: 별 + 지평선 y 1150 아래 원근 땅."""
    return [vspace(0, seed=seed, drift=2, a=0.5, n=200), X("nxs2_ground", 0, x=0, y=0, hy=HY, bot=1392, vx=540, speed=0.04, a=0.7, depth=0)]


HY = 1150
OA = (300, HY)                                       # 오픈AI 건물 바닥 가운데
_OA = dict(w=360, h=480, floors=4, cols=4, on=0.3, ceo=True, sign=True, seed=5)
CEO_WIN = (300, 825)                                 # 꼭대기 층 빈 의자 창 가운데
OA_SIGN = (300, 742)
MS = (790, HY)
_MS = dict(w=400, h=620, floors=7, cols=5, on=0.32, sign=True, seed=9)
MS_SIGN = (790, 612)
MS_WIN = (790, 712)
HANG = (270, 735)                                    # 9·10: '믿음' 실을 매다는 점


# 0 — (우주) 직원 770명의 빛 점이 한 줄씩 생기며 '770명'부터 금빛으로 번지고 → '700명이' 숫자 → '편지에'에 빛 점이 날아가 서명 줄이 됨
put(0, [
    vspace(0, seed=43, drift=2, a=0.45, n=180),
    num(0, 770, 540, 548, size=90, color=LIGHT, pre="직원 ", suf="명", v0=0, roll=0.9, depth=0),
    X("nxg4_letter", 0, x=540, y=768, n=770, cols=35, gap=17, n1=710, lit="all", ldur=1.5, go="letter", gdur=1.0,
      page=[540, 1240, 580, 260], rows=10, seed=3),
    num("seven", 700, 540, 1048, size=112, color=GOLDT, suf="명 넘게", v0=0, roll=0.8, depth=0),
], {"cue": {"all": "770명", "seven": "700명이", "quit": "물러나라는", "letter": "편지에"}}, trans="black")

# 1 — (실사) 올트먼 사진 앞에 흰 이름표 'CEO · 샘 올트먼'이 'CEO'에 올라오고 '해임한'에 넘어지며 사진이 어두워짐 → '사흘'
put(1, [
    cine(0, 540, 880, 1080, 900, img="altman22", zoom=(1.22, 1.3), fx=0.55, fy=0.36, feather=0.12),
    X("nxg3_dim", 0, x=0, y=0, x0=0, y0=430, w=1080, h=960, a=0.6, at="fire", d=1.0),
    X("nxg3_plate", 0, x=540, y=1338, label="CEO · 샘 올트먼", fs=58, pw=620, up="ceo", fall="fire"),
    word("fire", "해임", 540, 1150, size=150, color=REDT),
    L("three", "11.17 해임 → 11.20 편지", 540, 1318, 66, LIGHT),
    I("shade", 0, side="top", a=0.55, span=0.22, depth=0),
    L("board", "오픈AI 이사회", 540, 525, 66, CAPT),
    cr(0, VG, light=True),
], {"cue": {"board": "이사회가", "ceo": "CEO", "fire": "해임한", "three": "사흘"}, "hero": True, "hook_cue": "fire"}, trans="dissolve")

# 2 — (청사진) 세로 탁자 둘레에 여섯 자리 → '한'에 한 자리가 실제 얼굴(수츠케버)이 되어 가운데로 커지고 나머지는 흐려짐 →
#     '믿음을'에 그 얼굴 아래로 금실이 내려와 불 켜진 문이 매달림 (끝 비트의 '믿음' 실을 미리 깜) → '공동' · '일리야'
_SEATS6 = [[300, 720], [780, 720], [270, 960], [810, 960], [300, 1200], [780, 1200]]
put(2, [
    X("nxs2_board", 0, x=0, y=0, table=[540, 960, 150, 300], tdraw=0.6, seats=_SEATS6, R=60, six=0.3, step=0.12, tone="blue",
      hi=1, hl="one", to=[540, 735], R2=165, img="sutskever", zoom=10, fx=0.597, fy=0.612),
    L(0.2, "이사회 6명", 540, 528, 70, LIGHT, out="one"),
    X("nxg4_hang2", "mid", x=540, y=905, len=150, r=48),
    L("mid", "'클수록 좋다'는 믿음", 540, 528, 66, GOLDT),
    L("co", "공동 창업자", 540, 1238, 64, GRAYT),
    word("ilya", "일리야 수츠케버", 540, 1325, size=74, color=LIGHT),
    cr("one", JUR),
], {"cue": {"six": "여섯", "one": "한", "bel": "'클수록", "mid": "믿음을", "co": "공동", "ilya": "일리야"}, "hero": True}, bg="blueprint", trans="dissolve")

# 3 — (분필 칠판) 닷새 칸 다섯이 그려지고 '17일'에 첫 칸이 금빛 → 짧은 발표문이 저절로 쳐지고 'not consistently candid' 줄이 '일관되게'에 붉게,
#     발표문에 붙은 올트먼 사진이 같은 순간 빛을 잃음
_DAYS = [[17, "금"], [18, "토"], [19, "일"], [20, "월"], [21, "화"]]
put(3, [
    X("nxs2_days", 0, x=540, y=548, days=_DAYS, bw=168, bh=124, gap=22, ns=70, ws=44, on=[[0, "d17", "gold"]]),
    X("nxg3_page", 0.2, x=520, y=960, w=840, h=470, lines=5, at=0.5, per=0.32, rot=0.012, seed=9,
      quote=[1, "not consistently candid", "candid"], qs=56, hl=[1, "candid"]),
    X("nxg4_face", 0.6, x=905, y=765, img="altman22", r=78, ghost="candid", **ALT),
    L(0.4, "오픈AI 이사회 발표문", 500, 676, 62, GRAYT),
    word("candid", "일관되게 솔직하지 않았다", 540, 1292, size=70, color=LIGHT),
    I("underline", "ann", x=540, y=1336, w=800, color=GOLDT, width=8),
], {"cue": {"d17": "17일", "board": "이사회는", "candid": "일관되게", "ann": "발표했습니다."}, "hook_cue": "candid"}, bg="chalk", trans="dissolve")

# 4 — (밤 들판) 월요일: 꼭대기 층 빈 의자 창의 오픈AI 건물 · 밖의 올트먼 메달 → '마이크로소프트의'에 더 큰 건물이 땅에서 솟고
#     → '데려가겠다고'에 메달이 그 건물로 날아가 창이 금빛 (2026-11-11: 주말·임시 CEO 줄을 대본에서 뺌)
put(4, [
    *night(),
    X("nxg4_hq", 0, x=OA[0], y=OA[1], draw=1.0, lit=0.5, **_OA),
    word(0.5, "오픈AI", *OA_SIGN, size=52, color=LIGHT),
    L(0.1, "11.20 (월)", 300, 545, 76, GOLDT, out="end"),
    X("nxg4_face", 0.15, x=800, y=775, img="altman22", r=104, to=list(MS_WIN), mv="take", md=1.3, bend=120, s1=0.55, **ALT),
    L(0.3, "샘 올트먼", 800, 935, 66, LIGHT, out="ms"),
    X("nxg4_hq", "ms", x=MS[0], y=MS[1], draw=0.01, lit=-1.0, rise=0, gold="take", **_MS),
    word("ms", "마이크로소프트", *MS_SIGN, size=46, color=LIGHT, dt=0.6),
    L("nad", "사티아 나델라 CEO", 790, 1262, 66, GRAYT, out="end"),
    L("take", "새 AI 팀으로", 790, 1340, 70, GOLDT, dt=0.3, out="end"),
    cr(0, VG),
], {"cue": {"mon": "월요일에는", "ms": "마이크로소프트의", "nad": "나델라가", "take": "데려가겠다고"},
    "hero": True}, group="s2night", trans="dissolve")

# 5 — (같은 밤 들판, 추락 · 제목의 '이유') '이사회가'에 붉은 조건 → '열에'에 오픈AI 건물 창 열에 아홉이 금빛(서명) →
#     '나델라에게'에 금빛 불빛이 줄지어 마이크로소프트 건물로 흘러가고 오픈AI 건물이 어두워짐 → '이사회를'에 큰 글 '압박' + 아래 '이사회를 돌려세움'
put(5, [
    X("nxg4_hq", 0, x=OA[0], y=OA[1], draw=0.01, lit=-1.0, gold="nine", **_OA),
    still(0, "오픈AI", *OA_SIGN, size=52, color=LIGHT),
    L("if", "이사회가 버티면", 300, 545, 66, REDT, out="turn"),
    L("nine", "직원 열에 아홉", 300, 630, 70, GOLDT, out="turn"),
    *[flow("move", 330, y0, 760, y1, n=80, speed=0.42, bend=0.16 - 0.04 * j, dt=round(0.12 * j, 2), w=34, color=GOLDT if j % 2 == 0 else "#ffe2a0")
      for j, (y0, y1) in enumerate(((800, 720), (880, 800), (960, 890), (1040, 980), (1110, 1080)))],
    X("nxg3_dim", 0, x=0, y=0, x0=118, y0=668, w=364, h=484, a=0.62, at="move", d=1.1),
    word("turn", "압박", 540, 1215, size=120, color=GOLDT),
    L("turn", "이사회를 돌려세운 힘", 540, 1330, 74, LIGHT, dt=0.3),
    L("turn", "직원 편지 · 11.20", 300, 545, 66, GRAYT),
], {"cue": {"if": "이사회가", "nine": "열에", "move": "나델라에게", "turn": "이사회를"}, "hook_cue": "move"},
    group="s2night", trans="cut")

# 6 — 편지 속으로 (오픈AI 건물로 빨려 들어감): 서명 줄 사이 '일리야 수츠케버'에 붉은 동그라미 → '깊이'에 실사가 화면 가득 → '후회한다며' 금빛 인용
put(6, [
    X("nxg4_doc", 0, x=540, y=760, w=640, h=560, lines=12, sig=True, skip=[5], draw=0.01, seed=21, out="dec", odur=0.6),
    L("ilya", "일리야 수츠케버", 540, 780, 70, LIGHT, out="dec", odur=0.6),
    I("circle", "ilya", dt=0.35, x=540, y=754, rx=280, ry=56, color=REDT, width=5, out="dec", odur=0.6),
    L(0.1, "같은 편지 · 2023.11.20", 540, 545, 66, GRAYT, out="dec"),
    cine("dec", 540, 910, 1080, 960, img="sutskever", zoom=(2.6, 2.75), fx=0.597, fy=0.66, feather=0.1, fin=0.7),
    I("shade", "dec", side="bottom", a=0.75, span=0.36, depth=0),
    L("dec", "일리야 수츠케버 · 2014년 사진", 540, 545, 66, CAPT),
    word("regret", "깊이 후회합니다", 540, 1238, size=96, color=GOLDT),
    L("regret", "“I deeply regret my participation”", 540, 1325, 52, "#cfc6b2", dt=0.5),
    cr("dec", JUR + " · 인용: 수츠케버 X (2023.11.20)", light=True),
], {"cue": {"ilya": "수츠케버마저", "dec": "깊이", "regret": "후회한다며", "letter": "편지에"}, "hero": True, "hook_cue": "regret",
    "cam": [(0.0, 540, 760, 1.18, 0.05), ("dec", 540, 910, 1.0, 1.0)]}, trans="zoom", zoomAt=[300, 960])

# 7 — (같은 밤 들판) 11.21 밤: '닷새'에 땅 위 다섯 점이 금빛 → '돌아오기로'에 마이크로소프트 창의 메달이 호를 그리며 빈 의자 창으로, 창이 금빛
put(7, [
    *night(),
    X("nxg4_hq", 0, x=OA[0], y=OA[1], draw=0.01, lit=-1.0, ceoOn=4.0, **_OA),
    still(0, "오픈AI", *OA_SIGN, size=52),
    X("nxg4_hq", 0, x=MS[0], y=MS[1], draw=0.01, lit=-1.0, gold=-1.0, **_MS),
    still(0, "마이크로소프트", *MS_SIGN, size=46),
    X("nxg4_face", 0, x=MS_WIN[0], y=MS_WIN[1], img="altman22", r=51, to=list(CEO_WIN), mv="ceo", md=1.0, bend=150, s1=1.25, fade1=0.85, fin=0.01, **ALT),
    L("d21", "11.21 (화) 밤", 300, 545, 74, GOLDT),
    word("back", "CEO 복귀", 300, 640, size=74, color=LIGHT),
    *[I("text", "five", s="●", x=x, y=1292, size=36, font="sans", color=GOLDT, dt=round(i * 0.16, 2), enter="fade") for i, x in enumerate((340, 440, 540, 640, 740))],
    dpath("five", [[[300, 1282], [780, 1282]]], draw=0.6, width=3, color="#cfc9bb"),
    L("five", "해임 닷새 만", 540, 1228, 74, GOLDT, dt=0.6),
    cr(0, VG),
], {"cue": {"d21": "21일", "night": "밤,", "five": "닷새", "ceo": "CEO로", "back": "돌아오기로"}, "hero": True, "hook_cue": "back"}, trans="dissolve")

# 8 — (분필 칠판, 2의 이사회 탁자를 부름) '석'에 돋보기가 탁자를 훑고 '외부'에 이름표 → '직접'에 금빛 봉인 →
#     '이유는'에 탁자와 머리 쪽 올트먼 메달 사이 금빛 줄 → '무너진'에 그 줄이 붉게 끊어짐 → '신뢰였습니다'에 큰 붉은 '신뢰' (2026-11-12 대본 평가: 외부 조사 결론으로 공정하게)
_T8 = [540, 1000, 112, 230]
_OLD6 = [[300, 820], [780, 820], [285, 1000], [795, 1000], [300, 1180], [780, 1180]]
put(8, [
    X("nxs2_board", 0, x=0, y=0, table=_T8, seats=_OLD6, R=44, pre=True, tone="chalk"),
    X("nxs2_lens", "mon3", x=0, y=0, path=[[450, 840], [640, 940], [450, 1060], [630, 1150]], at=0.0, dur=1.3, R=56),   # 2026-11-12: 체크 봉인은 '통과'처럼 읽혀 뺌
    L("ext", "외부 조사", 230, 560, 66, LIGHT),
    L("ext", "2024.3", 230, 640, 56, GOLDT, dt=0.3),
    X("nxg4_face", 0.2, x=540, y=610, img="altman22", r=74, **ALT),
    L(0.4, "샘 올트먼", 830, 570, 54, LIGHT),
    dpath("tie", [[[540, 690], [540, 768]]], draw=0.5, width=7, color=GOLDT, out="broke", odur=0.4),
    dpath("broke", [[[540, 690], [552, 716], [528, 730]], [[548, 744], [530, 756], [540, 768]]], draw=0.35, width=7, color=REDT),
    word("broke", "신뢰", 830, 690, size=110, color=REDT, dt=0.3),   # 말보다 조금 먼저 떠 1.5초 이상 보이게
    cr(0, VG),
], {"cue": {"mon3": "석", "ext": "외부", "why": "직접", "tie": "이유는", "broke": "무너진", "trust": "신뢰였습니다."}, "hero": True, "hook_cue": "trust"},
    bg="chalk", trans="dissolve")

# 9 — ('그런데', 분필 칠판 · 본편 111과 같은 은유) 위 붉은 '닷새의 뿌리' → ''클수록'에 칩이 계단처럼 쌓이고(크기) → '큰돈을'에 금화 기둥이 쌓여 →
#     '비영리라는'에 아래 주춧돌 '2015 · 비영리라는 첫 약속'이 금빛 → '부딪혀'에 칩과 금화가 누르던 주춧돌에 붉은 금
put(9, [
    dpath(0, [[(60, 1150), (1020, 1150)]], draw=0.7, width=3, color="#cfc9bb"),
    word(0.05, "더 오래된 긴장", 540, 560, size=96, color=REDT, out="bel", odur=0.3),
    L("bel", "'클수록 좋다'는 믿음", 540, 560, 74, GOLDT),
    X("nxg4_slab", 0.1, x=540, y=1240, w=940, h=118, text="2015 · 비영리라는 첫 약속", size=54, lit="np", crack="clash", cx=0),
    X("nxg4_hang2", 0.2, x=540, y=640, len=200, r=70),
    *[dicon("bel", "oa_chip", 150 + i * 95, 1100 - j * 78, s=0.46, draw=0.2, dt=round((i * (i + 1) / 2 + j) * 0.08, 2)) for i in range(4) for j in range(i + 1)],
    L("bel", "크기", 250, 760, 70, LIGHT, dt=0.4),
    X("nxg4_coins", "money", x=840, y=1130, n=14, grow="money", gdur=1.2, rx=105, th=22),
    L("money", "큰돈", 840, 760, 78, GOLDT),
], {"cue": {"bel": "'클수록", "money": "큰돈이", "np": "비영리라는", "clash": "부딪혀"}, "hook_cue": "clash"}, bg="chalk", trans="dissolve")

# 10 — (우주, 끝) 금이 간 주춧돌과 금화 사이, 위에 올트먼 메달이 빛나며 내려앉음 → '골랐을까요'에 물음표 별자리 → '본편에서'에 본편 카드
put(10, [
    vspace(0, seed=7, drift=3, a=0.55, n=240),
    X("nxg4_slab", 0, x=540, y=1240, w=940, h=118, text="2015 · 비영리라는 첫 약속", size=54, lit=-1, crack=-1, cx=0, draw=0.01, out="main", odur=0.5),
    X("nxg4_coins", 0, x=860, y=1130, n=14, grow=-9, rx=95, th=20, out="main", odur=0.5),
    X("nxg4_face", 0.1, x=430, y=780, img="altman22", r=130, glow="back", out="main", odt=0.3, **ALT),
    L(0.3, "돌아온 올트먼", 430, 960, 74, LIGHT, out="main"),
    const("pick", 810, 760, qmark(0.85), draw=1.3, out="main", odt=0.3),
    word("pick", "무엇을 골랐을까", 540, 560, size=78, color=GOLDT, out="main"),
    prt("main", "thumb_main", 540, 860, 920, 518, cap="본편 · 오픈AI 스타게이트", rot=-0.015, zoom=[1.0, 1.04], dt=0.3, depth=0),
    L("main", "믿음과 약속 사이의 선택", 540, 1262, 74, REDT, dt=0.8, depth=0),
    I("underline", "main", x=540, y=1300, w=760, color=GOLDT, width=7, depth=0, dt=1.4),
    cr(0, VG, out="main"),
], {"cue": {"back": "돌아온", "pick": "골랐을까요?", "main": "본편에서"}}, trans="dissolve")
