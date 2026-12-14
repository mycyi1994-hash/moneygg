"""오픈AI 편 홍보 쇼츠 1 (oa_s1) 화면 — 영상미 3판 (본편과 같은 문법: 맞춤 은유 · 실제 자료 · 변하는 움직임).
세로 1080×1920, 화면 절대 좌표. 가운데 패널 x 0~1080 · y 430~1390 (가운데 540, 910). 위는 제목 2줄, 아래는 자막.
안내 = scratchpad/p2/brief_shorts3.md. 공통 조각 = _oa_nx.py, 본편 구간 조각 = web/scenes/paper_noir_g*.js (nxg*_…), 이 편 전용 = web/scenes/paper_noir_s1.js (nxs1_…).
VIS = {비트 번호(0부터): {"vis": …, "kw": {…}}}. 사실·숫자·출처 글은 _oa_svis.py 의 지금 화면 그대로.
"""
from ._kit import I
from ._oa import V, num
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
    """이 편 전용 조각 (web/scenes/paper_noir_s1.js 의 nxs1_<name>)."""
    return I("nxs1_" + name, t, **{"in": "none", **kw})


def G(name, t=0, **kw) -> dict:
    """본편 구간 조각 그대로 (web/scenes/paper_noir_g*.js 의 nxg*_…)."""
    return I(name, t, **{"in": "none", **kw})


def fixed(it: dict) -> dict:
    """화면에 고정 (카메라가 다가가도 크기·자리 그대로)."""
    it["depth"] = 0
    return it


def lb(t, s, x, y, px=60, color=LIGHT, **kw):
    """이름표 (글자 높이 px 그대로 — 폰에서 읽히게 3차 평가 뒤 1.4배 안팎으로 키움)."""
    return I("text", t, s=s, x=x, y=y, size=px, font="hand", color=color, **kw)


def lab(t, s, x, y, px=60, color=LIGHT, **kw):
    """사진 위 이름표 (어두운 받침)."""
    return lb(t, s, x, y, px=px, color=color, plate="rgba(6,7,10,0.78)", **kw)


SAT = "Contains modified Copernicus Sentinel data 2024–2026"
SATG = "saturate(0.85) brightness(1.08) contrast(1.08)"
NAIP = "항공사진: USDA NAIP 2022 (퍼블릭 도메인) · 건물 = 2026년 자리"
SEN25 = "영상: 미국 상원 상무위원회 (2025.5.8)"
# 애빌린 2022 항공사진(naip22) 안 건물 여덟 동 자리 (원래 사진 좌표 u, v) — 본편(_oa_vis_mj.py 1·14번)과 같은 자리
_B8 = [(0.62, 0.32), (0.70, 0.32), (0.52, 0.465), (0.575, 0.465), (0.63, 0.465), (0.685, 0.465), (0.36, 0.50), (0.42, 0.50)]
_PL = dict(crop=(0.25, 0.18, 0.85, 0.70), hy=-700, ny=490, zf=2.3, wn=1500)
_PY = 930                          # 항공 판 조각 y (0번 · 3번 같은 자리)
_FAC = 1.57                       # 0번 비트 '건물' 낱말 시각 (목소리 고정, 2026-11-10 4차 대본으로 다시 합성)

# 미국 지도 (nxs1_us) 투영: 조각 위치 (540, 880) = 경도 -95.9 · 위도 37.6, 경도 1도 = 16px
_US = dict(kx=16, lon0=-95.9, lat0=37.6)


def _usxy(lon, lat, x0=540, y0=880):
    m = lambda d: math.log(math.tan(math.pi / 4 + d * math.pi / 360))   # noqa: E731
    R = _US["kx"] * 180 / math.pi
    return round(x0 + (lon - _US["lon0"]) * _US["kx"], 1), round(y0 - (m(lat) - m(_US["lat0"])) * R, 1)


_AX, _AY = _usxy(-99.73, 32.45)  # 애빌린

# ---------------------------------------------------------------------------------------------------------------
# 3차 대본(2026-11-10): 0 훅 · 1 애빌린 · 2 올트먼 상원(사람·갈등을 앞으로) · 3 땅 고르기 → 첫 건물 가동 → 여섯 동 (한 화면)
#                       · 4 1.2GW · 5 4.4% → 12% + 질문 · 6 가스 발전기와 전력망 · 7 10만 GPU · 8 끝
# 0 — (훅) 빈 들판 항공사진이 0초에 원근으로 눕고, '건물'에서 그 땅 위로 여덟 동이 차례로 솟아 창에 불이 켜짐. 위에 '2년여' 숫자가 굴러감
put(0, [
    plane(0, 540, _PY, "naip22", w=1000, h=870, lay=0.0, ldur=1.2,
          blocks=[(u, v, 93, 75, 83, round(_FAC + 0.12 * i, 2), True, False) for i, (u, v) in enumerate(_B8)],
          litStep=0.12, grade="saturate(0.9) brightness(0.95) contrast(1.12)", **_PL),
    fixed(num(0, 2, 470, 625, size=200, color=GOLDT, suf="년여", v0=0, roll=0.7)),
    fixed(lab(0.3, "애빌린 · 2022 항공사진", 540, 738, px=58, color="#d9d3c4", out="fac", odur=0.3)),
    fixed(lab("fac", "건물 여덟 동 · 2026.10 자리", 540, 738, px=60, color=LIGHT, dt=0.4)),
    fixed(vcredit(0, NAIP)),
], {"cue": {"fac": "건물"}, "cam": [(0.0, 540, 910, 1.0, 0.05), (0.3, 548, 915, 1.22, 3.3)]}, trans="cut")

# 1 — (우주) 분필 미국 지도가 빛 머리를 따라 그려지고, 애빌린에 작은 빛의 문(스타게이트, 부름 1) → '기지'에 금빛 기둥과 물결
#     → '텍사스'에 카메라가 애빌린으로 다가감
put(1, [
    vspace(0, seed=13, drift=3, a=0.8),
    S("us", 0, x=540, y=880, draw=0.9, at="base", ring="base", homeH=260, **_US),
    gate(0.25, _AX, _AY - 8, w=58, h=86, draw=0.8, comet=False, racks=True),
    lb("sg", "스타게이트", _AX, _AY - 132, px=60, color=GOLDT, dt=0.5),
    word("tx", "텍사스 애빌린", _AX + 40, _AY + 98, size=80, color=LIGHT, plate="rgba(6,7,10,0.8)"),
    fixed(vcredit(0, "지도: Natural Earth")),
], {"cue": {"sg": "스타게이트의", "base": "기지,", "tx": "텍사스"}, "cam": [("tx", _AX + 20, _AY - 10, 1.45, 1.0)]}, trans="dissolve")

# 2 — (실사 화면 가득, 사람을 앞으로) 상원의 올트먼 얼굴에 붉은 원 · 이름 → '이곳이'에 애빌린 위성 타임랩스로 바뀌고 '가장'에 금빛 인용
put(2, [
    cine(0, 540, 910, 1080, 960, clip="sen25_abilene", zoom=(1.05, 1.16), fx=0.36, fy=0.32, feather=0.06),
    I("circle", 0.4, x=566, y=736, rx=128, ry=158, color=REDT, width=6, out="here"),   # 2026-11-12: 얼굴 반쪽에 걸치던 원 → 머리 전체를 둘러쌈
    lab(0.3, "샘 올트먼 · 오픈AI CEO", 540, 1215, px=66, out="here"),
    lab(0.6, "2025.5.8 · 미국 상원", 540, 1305, px=56, color=GOLDT, out="here"),
    cine("here", 540, 910, 1080, 960, clip="s2_all", zoom=(1.25, 1.32), fx=0.79, fy=0.05, feather=0.06, fin=0.45, rate=1.7, leak=False,
         grade="saturate(0.85) brightness(0.95) contrast(1.12)"),
    I("shade", "here", side="bottom", a=0.85, span=0.42),
    fixed(lab("here", "애빌린 · 2024.1 → 2026.10", 540, 522, px=56, color="#d9d3c4", dt=0.3)),
    word("big", "“세계에서 가장 큰", 540, 1165, size=76, color=GOLDT),
    word("big", "AI 훈련 시설”", 540, 1262, size=84, color=GOLDT, dt=0.45),
    lb("will", "“what will be the largest”", 540, 1338, px=46, color="#d9d3c4"),
    {**vcredit(0, SEN25, light=True), "out": "here"},
    vcredit("here", SAT, light=True),
], {"cue": {"here": "이곳이", "big": "가장", "will": "될"}, "hook_cue": "big"}, trans="dissolve")

# 3 — (청사진 · 원근 항공 판, 한 장면) 땅 고르기 자리에서 금빛 점선 길이 나아가 '1년 4개월' → '첫'에 첫 건물이 솟고 '완전히'에 빛기둥
#     → '오라클은'에 카메라가 물러나며 나머지 일곱 동이 솟고, 아래 건물 여덟 칸 배터리에 '여섯'에 여섯 칸이 금빛으로 참
#     (어느 건물이 넘겨진 여섯 동인지는 1차 자료에 없음 → 사진 위가 아니라 따로 선 배터리로, 본편 nxg1_cells 와 같음)
put(3, [
    plane(0, 540, _PY - 40, "naip22", w=1000, h=870, lay=0.0, ldur=0.01, grade="saturate(0.85) brightness(0.8) contrast(1.15)", litStep=0.0,
          blocks=[(u, v, 93, 75, 83, "first" if i == 2 else f"orc", "on" if i == 2 else False, False) for i, (u, v) in enumerate(_B8)],
          path=[(0.45, 0.63), (0.47, 0.57), (0.50, 0.51), (0.52, 0.47)], pathT=0.2, pdur=1.9, **_PL),
    S("glow", 0, x=493, y=910, at="on", r=170, beam=380),
    fixed(word("yr", "1년 4개월", 540, 585, size=104, color=GOLDT, out="orc", odur=0.4)),
    fixed(lb("on", "첫 건물 · 완전 가동", 540, 685, px=62, color=LIGHT, out="orc", odur=0.4)),
    I("shade", "orc", side="bottom", a=0.9, span=0.36),
    fixed(G("nxg1_cells", "orc", x=540, y=1150, w=960, h=112, on=[[6, "six"]], step=0.18)),
    fixed(word("six", "여섯 동 → 오픈AI", 540, 1302, size=66, color=GOLDT)),
    fixed(lb("orc", "오라클", 540, 585, px=66, color=LIGHT, dt=0.4)),
    fixed(vcredit(0, "항공사진: USDA NAIP 2022 (퍼블릭 도메인) · 건물 = 2026년 자리 · 오라클 FY27 1분기 실적")),
], {"cue": {"yr": "1년", "first": "첫", "on": "완전히", "orc": "오라클은", "six": "여섯"},
    "cam": [("first", 515, 905, 1.18, 1.2), ("orc", 560, 960, 0.98, 1.4)], "hook_cue": "on"}, bg="blueprint", trans="dissolve")

# 4 — (분필 칠판) 전력계: '1.2기가와트'에 바늘이 튀어 오르고 숫자가 굴러감 → '원자로'에 카메라가 물러나며 냉각탑이 그려지고 김이 오름, 탑에서 계기로 빛이 흐름
put(4, [
    fixed(lb(0.1, "애빌린 계획 전력", 540, 525, px=60, color=GRAYT)),
    G("nxg1_gauge", 0.1, x=540, y=815, r=230, draw=0.9, swing="gw", to=0.62),
    num("gw", 1.2, 540, 930, size=140, color=GOLDT, dec=1, suf="GW", v0=0, roll=0.8),
    tower("re", 245, 1350, w=280, h=285, draw=1.1, steam=0.9),
    dpath("re", [[[245, 1062], [175, 960], [205, 870], [300, 812]]], draw=0.6, width=3, dt=0.8),
    flow("re", 245, 1062, 300, 812, n=26, speed=0.5, bend=-0.32, dt=1.2),
    word("re", "≈ 대형 원자로 한 기", 700, 1180, size=64, color=LIGHT, dt=0.3),
    lb("nam", "남짓", 700, 1280, px=66, color=GOLDT),
], {"cue": {"gw": "1.2기가와트", "re": "원자로", "nam": "남짓입니다."},
    "cam": [(0.0, 540, 790, 1.28, 0.05), ("re", 540, 910, 1.0, 1.3)], "hook_cue": "gw"}, bg="chalk", trans="dissolve")

# 5 — (밤의 미국 위, 100칸) 미국 전기 100칸: '2023년'에 4.4칸이 금빛(숫자 4.4%) → '2028년엔'에 6.7칸까지 붉게 차고 12칸까지 붉은 점선(숫자가 12%로 바뀜)
#     → '늘'에 붉은 칸이 숨 쉬고 카메라가 물러남
put(5, [
    cine(-4.0, 540, 910, 1080, 960, clip="nasa_us", zoom=(1.75, 1.85), fx=0.40, fy=0.22, feather=0.08, leak=False, rate=0.6, fin=0.01,
         grade="brightness(1.5) contrast(1.25) saturate(1.1)"),
    S("share", 0.1, x=540, y=1010, cell=54, gap=8, a="y23", b="y28", up="up", fillA=0.4),
    fixed(lb(0.3, "미국 전체 전기 · 100칸", 540, 1342, px=50, color=GRAYT, plate="rgba(6,7,10,0.7)")),
    fixed(lb("y23", "2023년", 540, 500, px=62, color=LIGHT, out="y28", odur=0.3)),
    fixed(num("y23", 4.4, 540, 620, size=130, color=GOLDT, dec=1, suf="%", v0=0, roll=0.9, plate="rgba(6,7,10,0.75)", out="y28", odur=0.3)),
    fixed(lb("y28", "2028년 · 많게는", 540, 500, px=62, color=LIGHT, dt=0.2)),
    fixed(num("y28", 12, 540, 620, size=140, color=REDT, suf="%", v0=4.4, roll=1.2, plate="rgba(6,7,10,0.75)", dt=0.2)),
    fixed(vcredit(0, "미 에너지부·로렌스버클리연구소 (2024.12) · 영상: NASA SVS", light=True)),
], {"cue": {"y23": "2023년", "y28": "2028년엔", "up": "늘"},
    "cam": [("y23", 606, 1150, 1.35, 1.2), ("up", 540, 940, 1.0, 1.0)]}, trans="dissolve")

# 6 — (청사진) 애빌린 캠퍼스(분필 데이터센터) ← '가스'에 왼쪽 가스 발전기가 그려지고 빛이 흘러듦 ← '전력망을'에 먼 곳에서 송전탑 줄이 차례로 서고 전선으로 빛이 들어옴
#     → '함께'에 두 줄기가 함께 들어와 건물이 환해짐 (본편 g1 k21 과 같은 사실·그림)
put(6, [
    G("nxg1_hall", 0, x=560, y=1240, w=600, h=240, racks=6, draw=0.6),
    lb(0.15, "애빌린 캠퍼스", 560, 1325, px=54, color=GRAYT),
    dicon("gas", "oa_turbine", 270, 790, s=1.35, draw=0.6),
    lb("gas", "가스 발전기", 270, 935, px=62, color=LIGHT, dt=0.2),
    flow("gas", 330, 850, 340, 1110, n=44, speed=0.6, bend=-0.35, dt=0.4),
    G("nxg1_pylons", "grid", x=0, y=0, **{"from": [1030, 470]}, to=[905, 980], n=5, hFar=60, hNear=290, step=0.12, end=[860, 1120]),
    lb("grid", "전력망", 730, 560, px=66, color=LIGHT, dt=0.3),
    S("glow", "both", x=560, y=1120, r=240, beam=0),
], {"cue": {"gas": "가스", "grid": "전력망을", "both": "함께"}, "cam": [(0.0, 560, 960, 1.06, 0.05), ("grid", 560, 920, 1.0, 1.0)]},
    bg="blueprint", trans="dissolve")

# 7 — (우주) 칩 한 장이 빛나고 → '10만'에 칩 들판이 물결처럼 퍼져 화면을 덮음 → 'GPT-6'에 그 빛이 가운데 한 점으로 모여 새 모델이 됨
put(7, [
    vspace(0, seed=37, drift=4, a=0.8),
    dicon(0.05, "oa_chip", 540, 900, s=1.35, draw=0.5, glow=0.5, glowR=230),
    G("nxg5_chips", "g", x=540, y=910, w=1080, h=960, cell=34, at=0.0, dur=1.5, a=0.9),
    I("shade", "m", side="all", a=0.55, span=1.0),
    *[flow("m", x0, y0, 540, 900, n=40, speed=0.55, bend=b) for x0, y0, b in ((60, 470, 0.2), (1020, 470, -0.2), (60, 1350, -0.2), (1020, 1350, 0.2))],
    orb("m", x=540, y=900, r=95),
    fixed(lab(0.3, "이곳 · 애빌린", 540, 540, px=60, color="#d9d3c4", out="g", odur=0.3)),
    fixed(num("g", 100000, 540, 620, size=136, v0=0, roll=1.0, suf="+", color=GOLDT, unit="GPU", us=62, uy=80, plate="rgba(6,7,10,0.8)")),
    fixed(word("m", "GPT-6 아스트라", 540, 1185, size=90, color=LIGHT, plate="rgba(6,7,10,0.8)")),
    fixed(lab("m", "2026.9.3 · 애빌린에서 학습", 540, 1290, px=56, color=GOLDT, dt=0.4)),
], {"cue": {"g": "10만", "m": "GPT-6"}, "hook_cue": "g", "cam": [(0.0, 540, 900, 1.25, 0.05), ("g", 540, 910, 1.0, 1.6)]}, trans="dissolve")

# 8 — ('그런데' 반전, hook) 빛나는 칩 들판 위 '이 믿음을'에 금빛 '클수록 똑똑해진다' → '공동'에 수츠케버 얼굴 메달(2014 사진)과 이름
#     → '지난해'에 '2025.11 인터뷰' → '규모의'에 붉은 선이 칩 들판을 비스듬히 긋고 '지나갔고'에 믿음 글에 붉은 줄 · 들판이 어두워짐
#     → '연구의'에 아래로 금빛 '연구의 시대' (s3 0·10번, 본편 첫 장면의 '선을 긋다'와 같은 몸짓)
put(8, [   # v2 (2026-11-11): 수츠케버 반전 대신 '기계가 하는 일' — 칩 들판이 걷히고 휴대폰 자판, 다음 낱말 추천 셋 → '치킨' (본편 k6 과 같은 그림)
    vspace(0, seed=41, drift=3, a=0.6),
    G("nxg5_chips", 0, x=540, y=910, w=1080, h=960, cell=34, at=0.0, dur=0.6, a=0.6, out="ph", odur=0.6),
    orb(0, x=540, y=880, r=80, out="ph", odur=0.5),
    word("odd", "뜻밖에 단순", 540, 620, size=84, color=GOLDT, plate="rgba(6,7,10,0.8)", out="ph", odur=0.4),
    nphone("ph", 540, 880, chips=(("김치찌개", "nx"), ("치킨", "nx"), ("뭐야", "nx")), pick=(1, "hit"), typeT="ph", w=460),
    word("nw", "다음 낱말 하나", 540, 1240, size=88, color=GOLDT, plate="rgba(6,7,10,0.8)"),
    lb("hit", "맞히기", 540, 1330, px=60),
], {"cue": {"odd": "뜻밖에", "ph": "휴대폰", "nx": "다음에", "nw": "낱말", "hit": "맞히는"}, "hook_cue": "nw"}, trans="dissolve")

# 9 — (밤 들판) 들판 위에 '믿음' 실 한 가닥에 매달린 빛의 문(스타게이트, 부름 2) → '클수록'에 그 믿음 → '정말'에 물음표 별자리 → '본편에서'에 본편 썸네일
put(9, [   # v2: 저울 — 왼쪽 '치킨' 쪽지 하나 · 오른쪽에 냉각탑이 떨어져 크게 기욺 → 물음표 (본편 k400 과 같은 그림) → 본편 썸네일
    vspace(0, seed=7, drift=3, a=0.6, out="main", odur=0.5),
    G("nxh1_tilt", 0, x=540, y=780, bl=300, post=360, word="치킨", drop="el", q="q", la="낱말 하나", lb="원자로 한 기의 전기", out="main", odur=0.5),
    word("q", "왜?", 540, 1230, size=110, color=GOLDT, out="main", odur=0.4),
    prt("main", "thumb_main", 540, 880, 940, 529, cap="본편 · 오픈AI 스타게이트", rot=-0.012, zoom=[1.0, 1.04]),
], {"cue": {"el": "원자로", "q": "필요할까요", "main": "본편에서"}}, trans="dissolve")
