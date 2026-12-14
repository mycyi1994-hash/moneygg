"""오픈AI 편 홍보 쇼츠 3 (oa_s3) 화면 — 영상미 3판 (본편과 같은 문법: 맞춤 은유 · 실제 자료 · 변하는 움직임).
세로 1080×1920, 화면 절대 좌표. 가운데 패널 x 0~1080 · y 430~1390 (가운데 540, 910). 위는 제목 2줄, 아래는 자막.
안내 = scratchpad/p2/brief_shorts3.md. 공통 조각 = _oa_nx.py, 본편 구간 조각 = web/scenes/paper_noir_g*.js (nxg*_…), 이 편 전용 = web/scenes/paper_noir_s3.js (nxs3_…).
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



import math


def S(name, t=0, **kw) -> dict:
    """이 편 전용 조각 (web/scenes/paper_noir_s3.js 의 nxs3_<name>)."""
    return I("nxs3_" + name, t, **{"in": "none", **kw})


def G(name, t=0, **kw) -> dict:
    """본편 구간 조각 그대로 (web/scenes/paper_noir_g*.js 의 nxg*_…)."""
    return I(name, t, **{"in": "none", **kw})


def fixed(it: dict) -> dict:
    """화면에 고정 (카메라가 다가가도 크기·자리 그대로)."""
    it["depth"] = 0
    return it


def lb(t, s, x, y, px=60, color=LIGHT, **kw):
    """이름표. 2026-11-11 평가(이름표 높이 1.5% → 폰에서 작음): 66px 아래는 66px로 (손글씨 한글 높이 ≈ 글자 크기 0.58 → 화면 2% 안팎),
    넓은 글은 maxW 안에서 줄어듦."""
    return I("text", t, s=s, x=x, y=y, size=max(px, 66), font="hand", color=color, **{"maxW": 900, **kw})


def lab(t, s, x, y, px=60, color=LIGHT, **kw):
    """사진 위 이름표 (어두운 받침)."""
    return lb(t, s, x, y, px=px, color=color, plate="rgba(6,7,10,0.78)", **kw)


def fig(x, y, h, arm=0.0):
    """분필 사람 선 (발 = x, y · 키 h · arm 1 = 팔을 위로) — dpath 용."""
    r = h * 0.11
    head = [[round(x + r * math.cos(a / 10 * 6.283), 1), round(y - h + r + r * math.sin(a / 10 * 6.283), 1)] for a in range(11)]
    sy = y - h + 2.9 * r
    hand = (sy + h * 0.24) * (1 - arm) + (sy - h * 0.34) * arm
    return [head, [[x, y - h + 2 * r], [x, y - h * 0.42]], [[x, y - h * 0.42], [x - h * 0.13, y]], [[x, y - h * 0.42], [x + h * 0.13, y]],
            [[x, sy], [x - h * 0.18, sy + h * 0.24]], [[x, sy], [x + h * 0.16, hand]]]


EPOCH = "자료: Epoch AI (CC BY 4.0)"
JUR = "Photo: Steve Jurvetson, CC BY 2.0"
ORNL = "Photo: Oak Ridge National Laboratory, CC BY 2.0"
NONE = {"in": "none"}


def paper(t, x, y, w, h, **kw) -> dict:
    """직접 조판한 논문 첫 쪽 (본편 nxh2_paper — 실제 문서의 문장만)."""
    return G("nxh2_paper", t, x=x, y=y, w=w, h=h, **{"fin": 0.5, **kw})


# 실제 논문 첫 쪽 (본편 _oa_vis_h2 의 조판과 같은 글 + 초록 첫 문장)
KAP = dict(kind="arxiv", title=["Scaling Laws for Neural Language Models"], ts=34,
           authors=["Jared Kaplan    Sam McCandlish    Tom Henighan", "… (외 일곱 명)"], asz=22, aff="OpenAI",
           stamp="arXiv:2001.08361  ·  23 Jan 2020", ss=20,
           abs=["The loss scales as a power-law with model size,", "dataset size, and the amount of compute used for",
                "training, with some trends spanning more than", "seven orders of magnitude."], bs=24, bars=4)
GPT3 = dict(kind="arxiv", title=["Language Models are Few-Shot Learners"], ts=34,
            authors=["Tom B. Brown    Benjamin Mann    Nick Ryder    … (외)"], asz=22, aff="OpenAI",
            stamp="arXiv:2005.14165  ·  28 May 2020", ss=20,
            abs=["… we train GPT-3, an autoregressive language model", "with 175 billion parameters, 10x more than any",
                 "previous non-sparse language model …"], bs=24, bars=3)

# ---------------------------------------------------------------------------------------------------------------
# 2026-11-11 평가 반영 대본 (9비트): 0 훅 · 1 질문 · 2 크기(GPT-3 논문 실물) · 3 스케일링 법칙(카플란 논문 실물) · 4 덜 틀리는 직선 ·
# 5 카플란 셈 → 친칠라가 고침(추락) · 6 GPT-4 미리 맞힘 · 7 '그런데' 에포크 글 고갈 · 8 끝(공장 ↔ 글, 실사 두 장 → 본편)
# 0 — (훅 · 우주) 첫 장면부터 빛의 계단(한 칸 = 10배, 7.72칸 = 5,300만 배)과 '5,300만 배'가 다 보임 → 'GPT-1에서'에 빛 점이 바닥에서 꼭대기까지
_ST = dict(x=110, y=1310, n=7.72, sw=86, sh=64)
put(0, [
    vspace(0, seed=43, drift=4, a=0.85),
    G("nxg5_stair", 0.0, **_ST, draw=0.05, climb="g1", dur=2.4),
    lb(0, "학습에 쓴 계산", 335, 540, px=66, color=GRAYT, **NONE),
    num(0, 5300, 335, 650, size=120, color=GOLDT, suf="만 배", **NONE),
    lb(0, "에포크 AI 추정", 335, 738, px=66, color=LIGHT, **NONE),
    lb("g1", "GPT-1 · 2018", 270, 1240, px=66, color=LIGHT, out="end", odur=0.3),
    lb("g6", "GPT-6 아스트라 · 2026", 440, 830, px=66, color=GOLDT),
    dpath("g6", [[[740, 818], [800, 818]]], draw=0.4, width=2.5, color=GOLDT, dt=0.3),
    lb("learn", "한 칸 = 10배", 800, 1200, px=66, color=GRAYT, out="end", odur=0.3),
    vcredit(0, EPOCH, light=True),
], {"cue": {"ep": "에포크", "g1": "GPT-1에서", "g6": "GPT-6", "learn": "학습"}}, group="s3stair", trans="cut")

# 1 — (같은 계단, 질문) 계단 꼭대기 GPT-6 점이 빛나고 → '왜'에 그 위로 물음표 별자리 · 큰 글 '왜 이렇게까지?'
put(1, [                                         # 같은 그룹: 0의 우주·계단·숫자·이름표는 그대로 이어짐 (다시 적지 않음)
    const("why", 880, 640, qmark(0.75), draw=1.0),
    word("why", "왜 이렇게까지?", 540, 1290, size=88, color=LIGHT),
], {"cue": {"why": "왜", "grow": "키웠을까요?"}, "hook_cue": "why"}, group="s3stair")

# 2 — (실물 + 분필) 위에 GPT-3 논문 첫 쪽(조판) → 아래 바닥에 GPT-1 상자(1억 남짓)가 톡 → 'GPT-3가'에 큰 상자가 쾅 · '1,750억'에 논문 '175 billion parameters' 형광펜
_FL2 = 1330
put(2, [
    paper(0, 540, 700, 940, 470, **GPT3, rot=-0.01, hl=[["x1", "big", "gold", "175 billion parameters"]]),
    dpath(0.1, [[[40, _FL2], [1040, _FL2]]], draw=0.6, width=3, color="#8e8a82"),
    lb(0.3, "모델 크기 = 파라미터 수", 540, 1120, px=70, color=LIGHT, out="g1", odur=0.3),
    S("cube", 0, x=190, y=_FL2, side=round(300 / 1750 ** (1 / 3), 1), land=0.4, ghost=True, fall=0.5),
    S("cube", 0, x=190, y=_FL2, side=round(300 / 1750 ** (1 / 3), 1), land="a", drop=110),
    lb("g1", "GPT-1 · 2018", 260, 1060, px=66, color=GRAYT),
    word("a", "1억 개 남짓", 260, 1160, size=70, color=LIGHT),
    S("cube", 0, x=720, y=_FL2, side=300, land="big", drop=640, fall=0.45),
    lb("g3", "GPT-3 · 2020", 720, 990, px=66, color=GRAYT),
    num("big", 1750, 720, 1250, size=96, color=GOLDT, suf="억 개", v0=1, roll=0.8, depth=0),
    vcredit(0, "논문: Brown et al., arXiv 2005.14165 (2020) · 첫 쪽을 다시 조판"),
], {"cue": {"g1": "GPT-1이", "a": "1억", "g3": "GPT-3가", "big": "1,750억"}, "hook_cue": "big",
    "sfx": [{"cue": "big", "at": 0.45, "type": "thud", "gain": 0.5}]}, bg="chalk", trans="dissolve")

# 3 — (우주 + 실물) 카플란 논문 첫 쪽(조판)이 내려앉고 → '스케일링'에 'The loss scales as a power-law' 형광펜 + 아래 금빛 '스케일링 법칙'
put(3, [
    vspace(0, seed=51, drift=3, a=0.75),
    paper(0, 540, 760, 940, 560, **KAP, rot=0.008, hl=[["x0", "law", "gold", "The loss scales as a power-law"]]),
    lb("y", "오픈AI 연구진 · 2020", 540, 545, px=66, color=LIGHT),
    word("law", "스케일링 법칙", 540, 1205, size=104, color=GOLDT),
    lb("law", "‘신경 언어 모델의 스케일링 법칙’", 540, 1310, px=66, color="#cfc6b2", dt=0.4),
    vcredit(0, "카플란 외 (오픈AI, 2020) · arXiv 2001.08361 · 첫 쪽을 다시 조판", light=True),
], {"cue": {"y": "2020년", "law": "스케일링"}, "hook_cue": "law"}, trans="dissolve")

# 4 — (청사진) 손잡이 셋(크기 · 읽은 글 · 계산)에 차례로 불 → '키우는'에 셋이 함께 돎 → '덜'에 붉은 공(틀리는 정도) →
#     '10배'에 10배 눈금 축과 실험 점 → '직선이'에 곧은 선을 따라 공이 굴러 내려감
_LA, _LB = (170, 800), (910, 1240)
put(4, [
    S("knobs", 0, x=540, y=600, gap=300, r=82, on=["sz", "txt", "comp"], spin="up", sdur=1.4),
    lb("sz", "크기", 240, 738, px=66, color=LIGHT),
    lb("txt", "읽은 글", 540, 738, px=66, color=LIGHT),
    lb("comp", "계산", 840, 738, px=66, color=LIGHT),
    S("law", 0, x=540, y=1060, w=840, h=440, a=[_LA[0] - 540 + 10, _LA[1] - 1060 + 70], b=[_LB[0] - 540 - 10, _LB[1] - 1060 + 10],
      line="line", ball="err", roll="down", rdur=1.1, pre=0.5),
    S("dots", "line", x=540, y=1060, a=[_LA[0] - 540 + 10, _LA[1] - 1060 + 70], b=[_LB[0] - 540 - 10, _LB[1] - 1060 + 10], n=30, at=0.0, dur=1.0,
      fit=99, axes=False),
    lb("err", "다음 낱말을 틀리는 정도", 470, 830, px=66, color=REDT),
    lb("line", "10배 눈금", 800, 1322, px=66, color="#cfe0ec"),
], {"cue": {"sz": "크기든", "txt": "읽은", "comp": "계산이든", "up": "키우는", "err": "덜", "line": "10배", "down": "직선이"}, "hook_cue": "down"},
    bg="blueprint", trans="dissolve")

# 5 — (분필 칠판, 추락) '카플란'에 위 이름표 → '크기를'에 상자만 두 배로 커지고 책 더미는 그대로(붉게 기욺) →
#     '딥마인드는'에 '친칠라 · 2022' → '읽을'에 책 더미도 두 배 → '고쳤습니다'에 금빛 쌍화살표 '함께'
put(5, [
    lb(0.05, "카플란 팀 · 2020", 540, 545, px=66, color=GRAYT, out="dm", odur=0.3),
    lb("dm", "딥마인드 · 친칠라 논문 2022", 540, 545, px=66, color=GOLDT),
    dpath(0.05, [[[90, 1230], [990, 1230]]], draw=0.7, width=3, color="#8e8a82"),
    S("cube", 0, x=300, y=1230, side=200, side2=252, grow="size", land=0.15, drop=0, fall=0.5, color="ivory"),
    S("books", 0.3, x=790, y=1230, n=4, n2=8, grow="txt", bw=250, bh=40),
    word("size", "크기 ×2", 300, 1310, size=70, color=LIGHT),
    lb("size", "글은 그대로", 790, 1310, px=66, color=REDT, out="txt", odur=0.3),
    word("txt", "읽을 글 ×2", 790, 1310, size=70, color=GOLDT),
    dpath("fix", [[[520, 840], [665, 840]], [[545, 822], [520, 840], [545, 858]], [[640, 822], [665, 840], [640, 858]]], draw=0.6, width=5, color=GOLDT),
    lb("fix", "함께", 592, 785, px=70, color=GOLDT),
    vcredit(0, "카플란 외 arXiv 2001.08361 · 호프만 외 (딥마인드) arXiv 2203.15556"),
], {"cue": {"kap": "카플란", "size": "크기를", "dm": "딥마인드는", "txt": "읽을", "fix": "고쳤습니다."}, "hook_cue": "txt"}, bg="chalk", trans="dissolve")

# 6 — (어두운 판 · 안개) 과녁(GPT-4) → 'GPT-4는'에 작은 모델 점들이 찍혀 선이 그어지고 → '1,000분의'에 낱말
#     → '미리'에 그 선을 안개 속으로 점선으로 이어 과녁을 찍음 → '맞혔습니다'에 GPT-4 별이 과녁에 꽂힘
put(6, [
    S("pred", 0, x=540, y=960, a=[-380, -250], b=[330, 240], cut=0.36, ring=0.1, small=0.0, ext=3.2, hit="hit", n=7, aw=900, ah=590),
    lb(0.1, "GPT-4 기술 보고서 · 2023", 540, 545, px=66, color=GRAYT, depth=0, out="th", odur=0.3),
    lb("th", "GPT-4 · 2023", 830, 1305, px=66, color=GOLDT, dt=1.3),
    word("th", "계산 1/1,000", 540, 560, size=94, color=LIGHT, depth=0),
    lb("small", "작은 모델들", 310, 660, px=66, color="#9fc0d4"),
    word("hit", "적중", 680, 1075, size=104, color=GOLDT),
    vcredit(0, "GPT-4 기술 보고서 (오픈AI, 2023) · arXiv 2303.08774"),
], {"cue": {"g4": "GPT-4는", "th": "1,000분의", "small": "작은", "pre": "미리", "hit": "맞혔습니다."}, "hook_cue": "hit",
    "cam": [(0.0, 420, 860, 1.15, 0.05), ("th", 540, 910, 1.0, 1.3)]}, trans="dissolve")

# 7 — ('그런데', 실제 자료) 에포크 AI 논문: 위 제목 띠 + 그림 1(사람 글 총량 ↔ 학습 글 추세) → '사람이'에 1920년 의회도서관 서고 →
#     '2026년에서'에 아래로 시간 줄과 붉은 구간 → '다'에 서가의 빛이 그 구간으로 빨려 나가고 서고가 어두워짐
put(7, [
    prt(0.05, "e_epoch_p1", 540, 615, 960, 150, zoom=[1.0, 1.0], fx=0.5, fy=0.045, out="ppl", odur=0.5),
    prt(0.25, "e_epoch_p1", 540, 950, 900, 520, zoom=[1.95, 2.0], fx=0.745, fy=0.47, out="ppl", odur=0.5),
    lb(0.4, "빌랄로보스 외 · 에포크 AI (2024)", 540, 1290, px=66, color=LIGHT, out="ppl", odur=0.4),
    cine("ppl", 540, 910, 1080, 960, img="g6_stacks", zoom=(1.12, 1.22), fx=0.5, fy=0.45, feather=0.08, fin=0.6,
         grade="sepia(0.25) saturate(0.6) brightness(0.9) contrast(1.15)"),
    lab("ppl", "1920 · 미국 의회도서관 서고", 540, 545, px=66, color="#d9d3c4", dt=0.4),
    I("shade", "yr", side="bottom", a=0.92, span=0.36),
    dpath("yr", [[[100, 1240], [980, 1240]]], draw=0.6, width=3, color=LIGHT),
    dpath("yr", [[[330, 1240], [750, 1240]]], draw=0.6, width=10, color=REDT, dt=0.4),
    lb("yr", "2026", 330, 1310, px=70, color=GOLDT, dt=0.4),
    lb("yr", "2032", 750, 1310, px=70, color=REDT, dt=0.6),
    word("yr", "다 쓸 수도", 540, 1155, size=86, color=LIGHT, dt=0.5),
    I("shade", "use", side="all", a=0.6, span=1.0),
    *[flow("use", x0, y0, 540, 1235, n=40, speed=0.6, bend=b, dt=0.1 * j) for j, (x0, y0, b) in
      enumerate(((150, 720, 0.25), (300, 980, 0.15), (870, 760, -0.25), (760, 990, -0.15)))],
    {**vcredit(0, "에포크 AI · 빌랄로보스 외 (arXiv 2211.04325, CC BY 4.0)"), "out": "ppl"},
    vcredit("ppl", "Photo: Harris & Ewing, Library of Congress (1920) · 에포크 AI", light=True),
], {"cue": {"ep": "에포크", "ppl": "사람이", "yr": "2026년에서", "use": "다"}, "hook_cue": "yr"}, trans="dissolve")

# 8 — (끝, 실사 두 장) '공장을'에 왼쪽 위 슈퍼컴퓨터 실사(계산 = 지어 늘림) → '글은'에 오른쪽 아래 서고 실사(글 = 사람이 써 둔 만큼)가 붉게 흐려짐 →
#     '직선은'에 두 사진 사이로 금빛 직선이 그어지다 끝이 어둠으로 · '어디까지'에 물음표 → '본편에서'에 본편 썸네일 카드
put(8, [
    vspace(0, seed=61, drift=3, a=0.75, out="main", odur=0.5),
    # 2026-11-12: 직선은 사진·글 뒤로 (글을 가로지르지 않게)
    dpath("line", [[[90, 1290], [620, 560]]], draw=0.9, width=6, color=GOLDT, out="main", odur=0.5),
    dpath("line", [[[620, 560], [700, 450]]], draw=0.5, width=4, color="rgba(232,199,90,0.35)", dt=0.8, out="main", odur=0.5),
    prt("fac", "frontier", 330, 680, 500, 300, rot=-0.02, zoom=[1.0, 1.05], out="main", odur=0.5),
    lb("fac", "계산 = 공장을 지으면 늘어남", 540, 885, px=66, color=GOLDT, out="main", odur=0.5),
    prt("txt", "g6_stacks", 750, 1060, 520, 290, rot=0.02, zoom=[1.0, 1.05], grade="sepia(0.3) saturate(0.6) brightness(0.8)", out="main", odur=0.5),
    lb("txt", "글 = 사람이 써 둔 만큼", 540, 1262, px=66, color=REDT, out="main", odur=0.5),
    const("q", 900, 560, qmark(0.7), draw=1.0, out="main", odur=0.5),
    prt("main", "thumb_main", 540, 880, 940, 529, cap="본편 · 오픈AI 스타게이트", rot=-0.012, zoom=[1.0, 1.04]),
    lb("main", "이 직선은 어디까지?", 540, 1330, px=74, color=REDT, dt=0.8, depth=0),
    vcredit("fac", ORNL + " · Harris & Ewing, Library of Congress", light=True),
], {"cue": {"fac": "공장을", "txt": "글은", "line": "직선은", "q": "어디까지", "main": "본편에서"}, "hook_cue": "txt"}, trans="dissolve")
