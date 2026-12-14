"""오픈AI 편 대본 v2.1 화면 h1 — 콜드 오픈 · 1장 '기가와트의 약속' (k = 0, 3, 1, 20, 6, 400, 10, 12, 2, 404, 14, 19, 405, 25, 433, 305, 401, 402).
안내 = scratchpad/p2/brief_v2vis.md · 담당 목록 = scratchpad/p2/v2vis_h1.md. 이 구간 전용 조각 = web/scenes/paper_noir_h1.js (nxh1_…), 새 자료 = _oa_assets_h1.py.
목표 (사용자 2026-11-11 '영상미의 풍부함이 부족'): 처음 3분을 실물 자료(위성 타임랩스·백악관·상원 영상·청문회 기록·NAIP 항공사진·서버실 사진)로 절반 가까이 채우고,
개념 장면은 그 문장만의 은유가 비트 안에서 바뀌게.

한 흐름 (바탕을 돌림: 우주 → 지도·위성 실사 → 청사진 → 칠판 → 백악관 실사 → 상원 실사 → 문서 → 항공사진 → 칠판 → 서버실 실사 → 지도 → 위성 → 지도 → 우주)
  0   금빛 문(스타게이트)에 하늘의 금빛이 쏟아짐 + '5,000억 달러 · 2025.1.21 발표'
  3   그 문이 '믿음' 실 한 가닥에 매달림 · '크기를'에서 작은 → 큰 신경망이 차례로 켜짐
  1   금빛 불씨가 미국 지도의 애빌린에 내려앉고 → 그곳으로 빨려 들어가 위성 실사(2024.1 들판) → '땅에'부터 타임랩스로 2026.10 여덟 동 (날짜가 영상과 맞춰 흐름)
  20  같은 위성 위 여덟 동 테두리가 금빛으로 켜지고 '1.2GW' → 오른쪽 어둠에 냉각탑(대형 원자로 한 기)이 그려지고 전기가 흘러듦
  6   (건물 안으로 빨려 듦, 청사진) 서버 선반 불빛이 '뜻밖에'에서 한 점의 커서로 모임 → 휴대폰 자판, 다음 낱말 추천 셋 → '치킨'
  400 (칠판) 저울: 왼쪽 '치킨' 쪽지 하나, 오른쪽에 냉각탑이 떨어져 크게 기욺 → 금빛 물음표
  10  1장 표지 → 백악관 입장 영상 → '옆에'에서 네 사람 넓은 화면, 이름이 하나씩
  12  손정의 영상 | 금빛 문(왼쪽 금화 기둥 = 돈, 오른쪽 서버 기둥 = 운영) | 올트먼 영상, 바닥엔 데이터센터 선
  2   상원 청문회장 → 올트먼 발언 영상 + 애빌린 위성 작은 사진 + 그가 한 말 한 줄
  404 같은 날 서면 증언(청문회 기록 11·12쪽)을 카메라가 훑고 'Infrastructure is destiny' 에 형광펜
  14  애빌린 항공사진이 눕고 여덟 동이 솟음 + 여덟 칸 중 여섯 칸 금빛 → 밤이 되며 가스 발전기·송전탑에서 전기가 들어옴
  19  (칠판) 줄자(넓이?) · 대수 세기 → 지우고 전력계 바늘 '기가와트'
  405 (건물 안으로) 서버실 통로 실사: 선반마다 불빛 → 붉은 열기 → 바닥에서 찬 공기 → 천장 선로로 금빛 전기
  25  미국 지도: 애빌린 → 새 부지로 불씨 · 오른쪽에 칩 회사 셋 → (밤 들판) 냉각탑 하나에서 물러나며 30기 '30GW · 1조 4천억 달러'
  433 애빌린 위성으로 돌아와 칩(금빛)이 쏟아지고 위에서 가격표 '약 312억 달러 · 에포크 AI 추정'
  305 같은 지도에 경쟁사 빛기둥 셋이 차례로 (오른쪽에 이름표)
  401 네 빛기둥에서 빛줄기가 오른쪽 한 점으로 모여 핵이 되고 '같은 계산'
  402 '클수록 똑똑해진다'가 작아지며 물러나고, 아래 시간 띠가 2026 → 2012 로 감김
"""
import math

from ._kit import I
from ._oa import V, num
from ._oa_nx import cine, dicon, dpath, flow, gate, ground, hang, plane, rain, space
from ._oa_nx import phone as nphone
from ._oa_vis_mj import label, src, word

LIGHT, GOLDT, REDT, GRAYT = "#f3efe6", "#e8c75a", "#d0655b", "#a7a296"
PL = "rgba(6,7,10,0.78)"                                   # 실사 위 글 받침
SAT = "Contains modified Copernicus Sentinel data 2024–2026"
SATG = "saturate(0.85) brightness(0.92) contrast(1.1)"      # 위성 색 (k1 정지 → 영상 → k20 정지가 같은 색이어야 이음매가 안 보임)
WH = "영상: The White House (2025.1.21)"
WHG = "saturate(0.78) brightness(0.9) contrast(1.12)"
SEN25 = "영상: 미국 상원 상무위원회 (2025.5.8)"
ORNL = "Photo: Oak Ridge National Laboratory (Frontier), CC BY 2.0"
DOCG = "sepia(0.32) brightness(0.66) contrast(1.12)"     # 청문회 기록 종이 (어두운 판에서 눈부시지 않게)

VIS = {}


def put(k, items, kw=None, **vk):
    VIS[k] = {"vis": V(items, **vk), "kw": kw or {}}


def X(typ, t, **kw):
    """이 구간 전용 조각 (web/scenes/paper_noir_h1.js) — 스스로 움직임."""
    return I(typ, t, **{"in": "none", **kw})


def lt(t, s, x, y, size=40, color=LIGHT, font="hand", **kw):
    """왼쪽 맞춤 글 (지도 옆 이름표 등)."""
    sz = round(size * 1.2) if font == "hand" and size < 56 else size
    return I("text", t, s=s, x=x, y=y, size=sz, font=font, color=color, align="left", enter="fade", **kw)


def _merc(lon, lat, pr, ox, oy):
    m = lambda d: math.log(math.tan(math.pi / 4 + d * math.pi / 360))      # noqa: E731
    return round(ox + (lon - pr["lon0"]) * pr["kx"], 1), round(oy - (m(lat) - m(pr["lat0"])) * pr["kx"] * 180 / math.pi, 1)


# 애빌린 위성 타임랩스 틀 (1280×720 영상 → 화면 1920×880, 확대 1.2 · 오른쪽 위 기준 = 캠퍼스가 가운데, 영상에 박힌 날짜·출처 글은 화면 밖)
S2 = dict(fx=1.0, fy=0.13, feather=0.05, leak=False, grade=SATG)
Z_END = 1.231                       # k1 끝(영상 4.1초 재생) = 1.2 × 엔진의 느린 다가감 1.0257 → k20 정지 화면도 이 배율 (끊김 없이 이음)


def _s2(x, y, z=Z_END):
    """타임랩스 원본 화소 (x, y) → 화면 좌표 (확대 z, fx 1.0, fy 0.13)."""
    sw, sh = 1280 / z, 1280 / (1920 / 880) / z
    return round((x - (1280 - sw)) / sw * 1920, 1), round((y - (720 - sh) * 0.13) / sh * 880, 1)


# 2026.10 위성에서 본 여덟 동 (원본 화소 사각형): 위 2 · 가운데 4 · 왼쪽 2
_B8SRC = [(737, 117, 800, 217), (802, 117, 867, 217), (625, 270, 695, 375), (700, 270, 760, 375), (767, 270, 830, 375), (837, 270, 897, 375),
          (425, 307, 497, 410), (505, 307, 570, 410)]
BLD = [[*_s2(a, b), *_s2(c, d)] for a, b, c, d in _B8SRC]
CAMPUS = (round(sum(r[0] + r[2] for r in BLD) / 16), round(sum(r[1] + r[3] for r in BLD) / 16))     # 캠퍼스 가운데 (화면)


# ===================================================================== 0 — 콜드 오픈: 금빛 문(스타게이트)에 하늘의 금빛이 쏟아짐 (견본 2차 그대로 + 원래 발표 액수·날짜)
put(0, [
    space(0, seed=7, drift=3, a=0.7, n=300),
    ground(0, hy=560, speed=0.05),
    num(0, 667, 960, 130, size=110, color=GOLDT, suf="조 원", v0=0, roll=1.6),
    label(1.7, "5,000억 달러 · 2025.1.21 발표", 1500, 140, size=40, color=GRAYT),
    gate(0.3, 960, 650, w=300, h=430, draw=3.6, comet=True, racks=True),
    label("sg", "스타게이트", 960, 712, size=46, color="#bdb6a6", dt=0.3),
    rain("pour", 960, 600, w=320, top=470, n=160, speed=0.5),
    label("pour", "4년 동안", 1290, 420, size=46, color="#d0655b"),
], {"cue": {"sg": "스타게이트", "pour": "쏟겠다고"}}, trans="black")

# ===================================================================== 3 — 그 돈은 '믿음' 실 한 가닥에 매달려 있다 · '크기를'에서 작은 → 큰 신경망이 차례로 켜짐
put(3, [
    space(0, seed=7, drift=3, a=0.6, n=300),
    ground(0, hy=560, speed=0.05, a=0.6),
    hang(0, 620, 40, length=330, r=100, body="gate"),
    label(0.3, "믿음", 620, 22, size=40, color=GOLDT),
    label(0.6, "667조 원", 620, 560, size=40, color="#bdb6a6"),
    word("big", "클수록", 1340, 210, size=96, color=LIGHT),
    word("big", "똑똑해진다", 1340, 325, size=96, color=GOLDT, dt=0.35),
    X("nxh1_grow3", "size", x=1340, y=600, w=760, h=300, step=0.45),
    label("smart", "크게 → 더 똑똑하게", 1340, 800, size=40, color=GRAYT),
], {"cue": {"big": "클수록", "size": "크기를", "smart": "똑똑해진다는"}}, trans="zoom", zoomAt=[960, 525])

# ===================================================================== 1 — 금빛 불씨가 지도의 애빌린에 내려앉고, 그곳으로 빨려 들어가 위성 실사 → '땅에'부터 2년여의 타임랩스
_PJ1 = {"lon0": -97.5, "lat0": 37.5, "kx": 22}
put(1, [
    space(0, seed=19, drift=4, a=0.6, n=320),
    X("nxh1_dive", 0, x=960, y=440, proj=_PJ1, home=[-99.73, 32.45], draw=0.9, land=1.0, lab="텍사스 애빌린", labT="tx", dive="ab", ddur=0.95, zmax=9),
    cine("fld", 960, 440, 1920, 880, img="h1_s2first", dt=-0.3, fin=0.7, kb=4.2, zoom=(1.1, 1.2), **S2),
    cine("grow", 960, 440, 1920, 880, clip="s2_all", fin=0.3, rate=2.8, zoom=(1.2, 1.2), **S2),
    I("shade", "fld", side="bottom", a=0.55, span=0.3),
    X("nxh1_ym", "fld", x=1690, y=118, start="grow", rate=2.8, depth=0),
    label("bush", "2024년 초 · 덤불과 흙길뿐이던 들판", 520, 790, size=44, color=LIGHT, plate=PL, depth=0, out="yrs", odur=0.5),
    label("yrs", "2년여 만에", 760, 790, size=48, color=LIGHT, plate=PL, depth=0),
    label("eight", "건물 여덟 동", 1110, 790, size=48, color=GOLDT, plate=PL, depth=0),
    src("fld", SAT),
], {"cue": {"tx": "텍사스", "ab": "애빌린의", "fld": "들판입니다", "bush": "덤불과", "grow": "땅에", "yrs": "2년여", "eight": "여덟"}}, trans="dissolve")

# ===================================================================== 20 — 같은 위성(2026.10) 위 여덟 동이 금빛으로 켜지고 '1.2GW' → 오른쪽 어둠에 대형 원자로 냉각탑, 전기가 흘러듦
put(20, [
    cine(0, 960, 440, 1920, 880, img="h1_s2last", fin=0.4, zoom=(Z_END, Z_END), **S2),
    X("nxh1_ym", 0, x=1690, y=118, fixed=33, depth=0, out="nuc", odur=0.4),
    I("shade", "gw", side="all", a=0.42, span=1.0),
    X("nxh1_rects", "gw", x=0, y=0, rects=BLD, step=0.09, dur=0.55),
    label("gw", "애빌린 · 계획 전력", 330, 112, size=44, color=LIGHT, plate=PL, depth=0),
    num("gw", 1.2, 330, 230, size=124, color=GOLDT, dec=1, suf="GW", v0=0, roll=0.8, depth=0),
    I("shade", "nuc", side="right", a=0.88, span=0.42),
    X("nxh1_tower", "nuc", x=1600, y=690, w=300, h=420, draw=1.2, sa=0.55),
    flow("el", 1470, 560, 1240, 470, n=60, speed=0.45, bend=-0.18),
    label("nuc", "대형 원자로 한 기", 1600, 745, size=52, color=LIGHT, depth=0, dt=0.4),
    label("nuc", "평균 약 1GW · 미 에너지부", 1600, 800, size=34, color=GRAYT, depth=0, dt=0.7),
    label("nam", "≈ 대형 원자로 한 기 남짓", 330, 335, size=44, color=GOLDT, plate=PL, depth=0),
    src(0, SAT),
], {"cue": {"gw": "1.2기가와트", "nuc": "원자로", "el": "전기", "nam": "남짓입니다"}}, trans="dissolve")   # 끊김 검사: 컷이면 타임랩스 끝과 밝기·배율이 달라 0.1초 튐

# ===================================================================== 6 — (건물 안으로, 청사진) 서버 선반의 불빛이 '뜻밖에'에서 한 점의 커서로 모임 → 휴대폰 자판: 다음 낱말 추천 셋 → '치킨'
put(6, [
    X("nxg1_hall", 0, x=960, y=760, w=1200, h=470, racks=10, draw=0.9, dim="odd", out="ph", odur=0.5),
    X("nxh1_gather", "odd", x=0, y=0, box=[390, 360, 1140, 380], to=[756, 318], n=130, dur=1.1, until="ph", cs=1.7),
    label("odd", "뜻밖에 단순", 960, 805, size=56, color=GOLDT, depth=0, dt=0.6, out="ph", plate=PL),
    nphone("ph", 900, 440, chips=(("김치찌개", "nx"), ("치킨", "nx"), ("뭐야", "nx")), pick=(1, "hit"), typeT="ph", w=400),
    word("nw", "다음 낱말 하나", 1500, 380, size=84, color=GOLDT),
    label("hit", "맞히기", 1500, 500, size=56, color=LIGHT),
], {"cue": {"in": "안에서", "odd": "뜻밖에", "ph": "휴대폰", "nx": "다음에", "nw": "낱말", "hit": "맞히는"},
    "cam": [(0.0, 960, 560, 1.0), ("in", 960, 600, 1.2, 2.0), ("ph", 960, 440, 1.0, 0.8)]},
    bg="blueprint", trans="zoom", zoomAt=[904, 537])

# ===================================================================== 400 — (칠판) 저울: 왼쪽 '치킨' 쪽지 하나 · 오른쪽에 냉각탑이 떨어져 크게 기욺 → 금빛 물음표
put(400, [
    X("nxh1_tilt", 0, x=960, y=300, bl=430, post=400, word="치킨", drop="el", q="q", la="낱말 하나", lb="원자로 한 기 남짓의 전기"),
], {"cue": {"el": "이만한", "q": "필요할까요"}, "cam": [("q", 960, 380, 1.07, 2.6)]}, bg="chalk", trans="dissolve")

# ===================================================================== 10 — 1장 표지 → 백악관 입장 영상 → '옆에'에서 네 사람이 선 넓은 화면, 이름이 하나씩 (발밑에)


def _name(t, nm, org, x, dt=0.0):
    return [label(t, nm, x, 768, size=48, color=LIGHT, depth=0, dt=dt), label(t, org, x, 826, size=36, color=GRAYT, depth=0, dt=dt + 0.15)]


put(10, [
    space(0, seed=23, drift=4),
    label(0.1, "1장", 960, 330, size=64, color="#a7a296", out=2.6),
    word(0.3, "기가와트의 약속", 960, 470, size=120, color="#ffffff", out=2.6),
    cine(2.6, 960, 440, 1920, 880, clip="wh_walkin", fin=0.6, zoom=(1.0, 1.05), fy=0.4, feather=0.06, letterbox=True, grade=WHG, out="side", odt=0.6, odur=0.5),
    cine("side", 960, 440, 1920, 880, clip="wh_group", fin=0.6, zoom=(1.0, 1.0), fy=0.4, feather=0.06, letterbox=True, grade=WHG),
    I("shade", 2.6, side="bottom", a=0.75, span=0.32),
    label("wh", "백악관 루스벨트룸 · 2025.1.21", 400, 110, size=40, color="#d9d3c4", depth=0),
    label("dt", "도널드 트럼프 대통령", 1000, 790, size=48, color=LIGHT, depth=0, out="side", odt=0.5),
    *_name("side", "도널드 트럼프", "대통령", 285, dt=0.7),
    *_name("al", "샘 올트먼", "오픈AI", 1650),
    *_name("son", "손정의", "소프트뱅크", 1250),
    *_name("el", "래리 엘리슨", "오라클", 885),
    src(2.6, WH),
], {"cue": {"wh": "백악관", "dt": "도널드", "side": "옆에", "al": "올트먼", "son": "손정의", "el": "엘리슨이"}}, trans="black")

# ===================================================================== 12 — 손정의 영상 | 금빛 문 두 기둥 (왼쪽 금화 = 돈, 오른쪽 서버 = 운영) | 올트먼 영상 · 바닥엔 데이터센터 선
_SKY = []
for x0, w, h in ((180, 120, 52), (320, 90, 78), (430, 150, 44), (600, 100, 64), (1230, 130, 60), (1380, 90, 86), (1490, 160, 48), (1670, 90, 70)):
    _SKY.append([[x0, 780], [x0, 780 - h], [x0 + w, 780 - h], [x0 + w, 780]])
    _SKY.append([[x0 + w * 0.2, 780 - h], [x0 + w * 0.2, 780 - h - 12], [x0 + w * 0.42, 780 - h - 12], [x0 + w * 0.42, 780 - h]])
put(12, [
    space(0, seed=31, drift=2, a=0.55, n=260),
    num(0.1, 5000, 960, 112, size=104, color=GOLDT, suf="억 달러", v0=0, roll=1.0),
    label(0.4, "4년 · 미국 AI 데이터센터", 960, 205, size=42, color="#a7a296"),
    dpath(0.5, _SKY[:8], draw=1.6, width=2.5, color="#bdb6a6"),
    dpath("dc", _SKY[8:] + [[[120, 780], [1800, 780]]], draw=1.4, width=2.5, color="#bdb6a6"),
    gate(0.4, 960, 780, w=420, h=440, draw=2.6, ghost=True, color="rgba(214,232,244,0.6)", width=3),
    rain(0.6, 960, 760, w=240, top=560, n=110, speed=0.45, out="m", odur=0.8),
    gate("m", 960, 780, w=420, h=440, left="m", right="o", coinFrom="m", pillarL="coins", pillarR="rack", racks=True, color2="#efe8d8"),
    cine("m", 420, 360, 500, 340, clip="wh_son", fin=0.5, zoom=(2.0, 2.06), fx=0.67, fy=0.12, feather=0.16, grade=WHG),
    label("m", "돈 — 소프트뱅크", 420, 585, size=52, color=GOLDT),
    label("m", "손정의 회장", 420, 645, size=36, color=GRAYT, dt=0.25),
    cine("o", 1500, 360, 500, 340, clip="wh_altman", fin=0.5, zoom=(2.0, 2.06), fx=0.84, fy=0.0, feather=0.16, grade=WHG),
    label("o", "운영 — 오픈AI", 1500, 585, size=52, color=LIGHT),
    label("o", "샘 올트먼", 1500, 645, size=36, color=GRAYT, dt=0.25),
    src("m", WH),
], {"cue": {"dc": "데이터센터를", "m": "돈은", "o": "운영은"}}, trans="dissolve")

# ===================================================================== 2 — 상원 청문회장 → 올트먼 발언 영상(실제 그 말을 한 대목) + 애빌린 위성 작은 사진 + 그가 한 말
put(2, [
    cine(0, 960, 440, 1920, 880, clip="sen25_room", fin=0.5, zoom=(1.0, 1.08), feather=0.06, letterbox=True, grade=WHG, out="al", odt=0.5, odur=0.5),
    label("sen", "미국 상원 상무위원회 · 2025.5.8", 420, 110, size=40, color="#d9d3c4", depth=0),
    cine("al", 960, 440, 1920, 880, clip="sen25_abilene", fin=0.5, zoom=(1.5, 1.56), fx=0.25, fy=0.21, feather=0.06, letterbox=True, grade=WHG),
    label("al", "샘 올트먼 · 오픈AI", 420, 175, size=46, color=LIGHT, depth=0, dt=0.4),
    cine("ab", 1500, 330, 560, 320, img="h1_s2last", fin=0.5, zoom=(Z_END, 1.3), fx=1.0, fy=0.13, feather=0.14, leak=False, grade=SATG),
    label("ab", "애빌린 · 2026.10 위성", 1500, 522, size=38, color=LIGHT, plate=PL),
    I("shade", "q", side="bottom", a=0.8, span=0.42),
    label("q", "“… what will be the largest AI training facility in the world.”", 960, 685, size=34, color="#d9d3c4", depth=0),
    word("q", "세계에서 가장 큰 AI 훈련 시설", 960, 778, size=66, color=GOLDT, depth=0, dt=0.25),
    src(0, SEN25),
], {"cue": {"sen": "상원에", "al": "올트먼은", "ab": "애빌린을", "q": "세계에서"}}, trans="dissolve")

# ===================================================================== 404 — 같은 날 서면 증언 (청문회 기록 S. Hrg. 119-143 11·12쪽): 카메라가 머리글에서 내려와 'Infrastructure is destiny' 에 형광펜
_P11 = dict(img="h1_hrg11", w=760, rot=-0.04)
_P12 = dict(img="h1_hrg12", w=820)
put(404, [
    X("nxh1_doc", 0, x=520, y=330, fin=0.6, pool=[0.5, 0.3], poolR=0.7, ul=[[0.23, 0.318, 0.762, 0.5]], grade=DOCG, **_P11),
    X("nxh1_doc", 0.25, x=1180, y=470, fin=0.6, pool=[0.37, 0.66], poolR=0.55, grade=DOCG,
      hl=[[0.0933, 0.650, 0.344, 0.672, "inf"], [0.3512, 0.650, 0.6376, 0.672, "more"]], **_P12),
    label(0.3, "S. Hrg. 119-143 · 올트먼 서면 증언 · 2025.5.8", 520, 110, size=40, color=LIGHT, plate=PL, depth=0),
    I("shade", "inf", side="bottom", a=0.92, span=0.4, depth=0),
    word("inf", "인프라가 운명이다", 960, 770, size=82, color=GOLDT, depth=0, dt=0.3, plate=PL),
    src(0, "청문회 기록: 미국 상원 상무위원회 S. Hrg. 119-143 (govinfo.gov)"),
], {"cue": {"doc": "문장이", "inf": "인프라가", "more": "그리고"},
    "cam": [(0.0, 560, 290, 1.45, 0.05), ("doc", 1060, 560, 2.0, 1.3)]}, trans="dissolve")

# ===================================================================== 14 — 애빌린 항공사진이 눕고 '여덟'에 여덟 동이 솟음 · 여덟 칸 중 '여섯' 칸 금빛 → 밤, 창에 불 · 가스 발전기와 송전탑에서 전기
_B8 = [(0.62, 0.32), (0.70, 0.32), (0.52, 0.465), (0.575, 0.465), (0.63, 0.465), (0.685, 0.465), (0.36, 0.50), (0.42, 0.50)]
put(14, [
    plane(0, 960, 380, "naip22", w=900, h=790, lay="0.0", ldur=0.01, crop=(0.25, 0.18, 0.85, 0.70), hy=-560, ny=440, zf=2.2, wn=2600,
          grade="saturate(0.85) brightness(0.92) contrast(1.12)", litStep=0.1,
          blocks=[(u, v, 93, 75, 83, "eight", "elec", False) for u, v in _B8]),
    I("shade", 0, side="top", a=0.55, span=0.3),
    label("orc", "오라클 · 2026.9 실적 발표", 400, 112, size=40, color=LIGHT, plate=PL, depth=0),
    X("nxg1_cells", "eight", x=960, y=720, w=860, h=92, on=[[6, "six"]], step=0.2, depth=0, out="elec", odur=0.5),
    label("six", "여섯 동 → 오픈AI", 960, 612, size=60, color=GOLDT, plate=PL, depth=0, out="elec", odur=0.5),
    I("shade", "elec", side="all", a=0.5, span=1.0),
    dicon("gas", "oa_turbine", 320, 715, s=1.0, draw=0.9),
    flow("gas", 450, 700, 700, 600, n=60, speed=0.45, bend=0.1, dt=0.5),
    label("gas", "현장 가스 발전기", 320, 820, size=46, color=LIGHT, dt=0.3),
    X("nxg1_pylons", "grid", x=0, y=0, **{"from": [1860, 300]}, to=[1480, 700], n=6, hFar=60, hNear=300, step=0.16, end=[1180, 520]),
    label("grid", "전력망", 1700, 790, size=50, color=LIGHT, dt=0.6),
    src(0, "항공사진: USDA NAIP 2022 (퍼블릭 도메인) · 건물 = 2026년 자리 · 오라클 FY27 1분기 실적 (2026.9.10)"),
], {"cue": {"orc": "오라클에", "eight": "여덟", "six": "여섯", "elec": "전기는", "gas": "가스", "grid": "전력망에서"}}, trans="dissolve")

# ===================================================================== 19 — (칠판) 크기를 재는 단위: 줄자(넓이?) · 대수 세기 → 붉은 줄로 지우고 전선이 전력계로, 바늘이 튐 '기가와트' (g1 화면, cue 만 새 자막에)
put(19, [
    X("nxg1_hall", 0.1, x=560, y=640, w=640, h=280, racks=8, draw=1.0, ruler="area", count="pc", dim="not", plug="gw", to=[1150, 572]),
    X("nxg1_gauge", 0.3, x=1380, y=560, r=230, draw=1.0, swing="gw", to=0.62, unit="GW"),
    label("area", "넓이?", 560, 780, size=50, color=LIGHT, out="end"),
    label("pc", "컴퓨터 대수?", 560, 290, size=50, color=LIGHT, out="end"),
    dpath("not", [[[470, 765], [650, 765]]], draw=0.3, width=6, color=REDT, out="end"),
    dpath("not", [[[395, 275], [725, 275]]], draw=0.4, width=6, color=REDT, dt=0.15, out="end"),
    word("gw", "기가와트", 1380, 225, size=100, color=GOLDT),
    label("el", "= 그곳이 쓰는 전기의 양", 1380, 660, size=46, color=LIGHT, out="end"),
], {"cue": {"area": "넓이나", "pc": "컴퓨터", "not": "아니라", "gw": "기가와트", "el": "전기의"}}, bg="chalk", trans="dissolve")

# ===================================================================== 405 — (건물 안으로) 서버실 통로 실사: 선반마다 불빛이 줄지어 → '뜨거운' 붉은 열기 → '식히는' 바닥에서 찬 공기 → '전기가' 천장 선로로 금빛
put(405, [
    X("nxh1_aisle", 0, x=960, y=440, w=1920, h=880, img="frontier", zoom=[1.0, 1.16], kb=10.5, fx=0.5, fy=0.5,
      leds="row", heat="heat", cool="cool", power="pw"),
    label(0.4, "예시 사진 · 오크리지 국립연구소 슈퍼컴퓨터 '프런티어'", 560, 110, size=36, color="#d9d3c4", plate=PL, depth=0),
    word("chip", "칩", 330, 420, size=120, color=GOLDT, depth=0, out="heat", odur=0.5),
    word("heat", "열", 1600, 420, size=130, color=REDT, depth=0),
    word("pw", "다시 전기", 1600, 590, size=80, color=GOLDT, depth=0),
    src(0, ORNL),
], {"cue": {"chip": "칩이", "row": "선반마다", "heat": "뜨거운", "cool": "식히는", "pw": "전기가"}}, trans="zoom", zoomAt=[560, 520])

# ===================================================================== 25 — 미국 지도: 애빌린 → 새 부지로 불씨 · 오른쪽에 칩 회사 셋 → (밤 들판) 냉각탑 하나에서 물러나며 30기 '30GW · 1조 4천억 달러'
_PJ = {"lon0": -96.0, "lat0": 38.0, "kx": 19}
_MAP = dict(x=700, y=470, proj=_PJ)
_SITES = [[-106.8, 32.35, "site"], [-96.98, 30.79, "site"], [-99.35, 32.73, "site"], [-80.86, 41.17, "site"]]   # 도나애나 · 밀럼 · 섀클퍼드 · 로즈타운 (2025.9.23 발표)


def _card(t, name, sub, y, **kw):
    return [dicon(t, "oa_chip", 1335, y + 22, s=0.3, draw=0.5, **kw),
            lt(t, name, 1395, y, size=56, font="serif", color=LIGHT, **kw), lt(t, sub, 1397, y + 56, size=32, color=GRAYT, dt=0.2, **kw)]


put(25, [
    space(0, seed=31, drift=2, a=0.6, n=260),
    X("nxh1_map", 0, draw=1.0, home=[-99.73, 32.45], homeT=0.2, sites=_SITES, sstep=0.22, out="y25", odur=0.5, **_MAP),
    label("first", "애빌린 · 첫 기지", 470, 700, size=44, color=GOLDT, out="y25", odur=0.5),
    label("site", "새 부지", 1000, 300, size=46, color="#bfe0ec", dt=0.8, out="y25", odur=0.5),
    *_card("nv", "엔비디아", "투자 의향서 · 2025.9", 250, out="y25", odur=0.5),
    *_card("amd", "AMD", "칩 계약 · 2025.10", 430, out="y25", odur=0.5),
    *_card("bc", "브로드컴", "칩 계약 · 2025.10", 610, out="y25", odur=0.5),
    ground("oct", hy=430, speed=0.03, a=0.7),
    X("nxg1_towers", "oct", x=0, y=0, n=30, at="g30", span=2.2, hy=430),
    label("alt", "올트먼이 밝힌 약속의 합계 · 2025.10 말", 520, 110, size=40, color=GRAYT, depth=0),
    num("g30", 30, 470, 270, size=150, color=GOLDT, v0=1, roll=2.0, suf="GW", depth=0),
    word("usd", "1조 4천억 달러", 1450, 210, size=74, color=LIGHT, depth=0),
    label("usd", "≈ 1,868조 원", 1450, 320, size=56, color=REDT, depth=0, dt=0.6),
    src(0, "오픈AI 발표 (2025.9~10) · 올트먼 X 게시물·라이브 (2025.10.28~29) · 지도: Natural Earth"),
], {"cue": {"first": "첫", "site": "부지를", "nv": "엔비디아와는", "amd": "AMD·브로드컴과는", "bc": "칩", "y25": "2025년", "oct": "10월",
            "alt": "올트먼이", "g30": "30기가와트", "usd": "1조"},
    "cam": [("oct", 1010, 650, 1.6, 0.05), ("alt", 1010, 630, 1.85, 2.0), ("g30", 960, 440, 1.0, 2.4)]}, trans="dissolve")

# ===================================================================== 433 — 애빌린 위성으로 돌아와: '칩을'에 금빛 칩이 쏟아져 들어가고 '312억'에 위에서 가격표가 내려와 흔들림
put(433, [
    cine(0, 960, 440, 1920, 880, img="h1_s2last", fin=0.8, zoom=(Z_END, Z_END), fx=1.0, fy=0.13, feather=0.05, leak=False,
         grade="saturate(0.7) brightness(0.66) contrast(1.15)"),
    I("shade", 0, side="right", a=0.85, span=0.36),
    label(0.3, "에포크 AI 추정", 330, 112, size=44, color=LIGHT, plate=PL, depth=0),
    X("nxh1_rects", "ab", x=0, y=0, rects=BLD, step=0.05, dur=0.45, fill=False, lw=3),
    rain("chip", CAMPUS[0], CAMPUS[1] + 60, w=420, top=580, n=280, speed=0.6),
    X("nxh1_tag", "usd", x=1560, y=40, len=150, w=480, h=260,
      lines=[["약 312억 달러", 70, GOLDT, "serif"], ["≈ 41.6조 원", 44, LIGHT, "serif"], ["건설 + 칩 · 애빌린 한 곳", 34, GRAYT, "hand"]]),
    src(0, "위성: " + SAT + " (2026.10) · 추정: Epoch AI (CC BY 4.0)"),
], {"cue": {"ab": "애빌린", "chip": "칩을", "usd": "312억"}}, trans="dissolve")

# ===================================================================== 305 · 401 — 같은 지도 위 경쟁사 빛기둥 셋(오른쪽 이름표) → 네 빛기둥에서 빛줄기가 한 점으로 모여 '같은 계산'
_PINS = {"oa": (-99.73, 32.45), "meta": (-91.7, 32.45), "xai": (-90.05, 35.15), "amz": (-86.48, 41.67)}
_P = {k: _merc(*v, _PJ, 700, 470) for k, v in _PINS.items()}
_TEAL = "169,205,226"
put(305, [
    space(0, seed=43, drift=3, a=0.6, n=280),
    X("nxh1_map", 0, draw=0.9, home=[-99.73, 32.45], homeT=0.3, homeH=150, lineOut=15.6,
      pins=[[*_PINS["meta"], "meta", _TEAL, 1300, 622], [*_PINS["xai"], "xai", _TEAL, 1300, 442], [*_PINS["amz"], "amz", _TEAL, 1300, 262]], **_MAP),
    lt(0.3, "오픈AI · 애빌린", 180, 745, size=50, color=GOLDT, out="end"),
    lt(0.5, "1.2GW 계획", 182, 800, size=36, color=GRAYT, out="end"),
    lt("amz", "아마존 · 앤트로픽", 1320, 250, size=50, out="end"),
    lt("clu", "인디애나 칩 클러스터", 1322, 305, size=34, color=GRAYT, out="end"),
    lt("xai", "xAI · 콜로서스", 1320, 430, size=50, out="end"),
    lt("onegw", "멤피스 · 약 1GW (회사 발표)", 1322, 485, size=34, color=GRAYT, out="end"),
    lt("meta", "메타 · 하이페리온", 1320, 610, size=50, out="end"),
    lt("five", "루이지애나 · 최대 5GW 계획", 1322, 665, size=34, color=GRAYT, out="end"),
    src(0, "출처: 저커버그 게시물 2025.7.14 · SpaceX S-1 2026.5.20 · 아마존 2025.10.29 · 지도: Natural Earth"),
], {"cue": {"meta": "메타는", "five": "5기가와트까지", "xai": "xAI는", "onegw": "1기가와트를", "amz": "아마존이", "clu": "클러스터에서"}},
    group="h1_riv", trans="dissolve")

_TOP = [[_P["oa"][0], _P["oa"][1] - 150, "255,214,130"]] + [[_P[k][0], _P[k][1] - 150, _TEAL] for k in ("meta", "xai", "amz")]
put(401, [
    X("nxh1_conv", "same", x=0, y=0, src=_TOP, to=[1560, 400], dur=1.5, step=0.2, r=90),
    label("big", "클수록 똑똑해진다", 1560, 220, size=46, color=LIGHT),
    label("one", "한 회사의 고집", 1560, 640, size=44, color=GRAYT, out="calc", odur=0.4),
    dpath("not", [[[1400, 646], [1720, 646]]], draw=0.35, width=5, color=REDT, out="calc", odur=0.4),
    word("calc", "같은 계산", 1560, 600, size=96, color=GOLDT),
    label("ind", "업계가 함께 믿는", 1560, 710, size=44, color=LIGHT, dt=0.2),
], {"cue": {"same": "같은", "big": "클수록", "one": "고집이", "not": "아니라", "ind": "업계가", "calc": "계산이라는"}}, group="h1_riv")

# ===================================================================== 402 — '클수록 똑똑해진다'가 작아지며 물러나고, 아래 시간 띠가 2026 → 2012 로 감김 (Q2: 누가, 무엇을 보고?)
put(402, [
    space(0, seed=47, drift=-28, a=0.7, n=320),
    X("nxh1_rewind", 0, x=960, y=400, s="클수록 똑똑해진다", **{"from": 2026}, to=2012, at=0.25, dur=2.4, sp=170, ry=190),
    label("q", "누가, 무엇을 보고?", 960, 760, size=52, color=GOLDT),
], {"cue": {"q": "시작했을까요"}}, trans="dissolve")
