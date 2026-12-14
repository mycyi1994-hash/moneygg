"""오픈AI 편 화면 g6 (영상미 3판: 맞춤 은유 · 실제 자료 · 변하는 움직임) — 대본 위치 pos 148~174, k = 165, 166, 167, 168, 169, 171, 172, 173, 174, 175, 176, 177, 178, 179, 180, 311, 181, 182, 183, 184, 185, 186, 187, 188, 302, 189, 190.
견본 = _oa_vis_mj.py (첫 1분 39초, 사용자 승인 판). 안내 = scratchpad/p2/brief_noir3.md. 공통 조각 = _oa_nx.py, 이 구간 전용 조각 = web/scenes/paper_noir_g6.js (nxg6_…).
사실·숫자·이름·날짜·출처 글은 옛 화면(_oa_vis_na~ne.py → _oa_vis_a~e.py, 1차 자료로 확인한 것) 그대로.
"""
from ._kit import I
from ._oa import V, num
from ._oa_nx import (cine, const, dicon, dpath, flow, gate, ground, hang, mline, morph, net, orb, plane, qmark, rain, scale, space, tower,
                     trace)
from ._oa_nx import phone as nphone
from ._oa_vis_mj import label, src, word

LIGHT, GOLDT, REDT, GRAYT = "#f3efe6", "#e8c75a", "#d0655b", "#a7a296"

VIS = {}


def put(k, items, kw=None, **vk):
    VIS[k] = {"vis": V(items, **vk), "kw": kw or {}}



import math  # noqa: E402

from ._oa_vis_mj import prt   # noqa: E402  인화 사진 (논문 첫 쪽)

WH = "영상: The White House (2025.1.21)"
JUR = "Photo: Steve Jurvetson, CC BY 2.0"
ORNL = "Photo: Oak Ridge National Laboratory, CC BY 2.0"
SEN25 = "영상: 미국 상원 상무위원회 (2025.5.8)"
EPOCH = "에포크 AI (CC BY) — 추정"
NASA_BM = "NASA Earth Observatory (Black Marble 2012)"
HIGHS = "Photo: Carol M. Highsmith, Library of Congress (퍼블릭 도메인)"
HE = "Photo: Harris & Ewing, Library of Congress (1920, 퍼블릭 도메인)"
VILL = "Villalobos et al., arXiv 2211.04325 (CC BY 4.0)"
CAP = "#bdb6a6"                 # 실사 아래 이름표 (견본과 같은 색)
ILYA = {"img": "sutskever", "fx": 0.596, "fy": 0.626}   # 2014 스탠퍼드 패널 사진에서 수츠케버 얼굴 (원본 비율 좌표)


def N(t, kind, **kw):
    """이 구간 맞춤 조각 (paper_noir_g6.js 의 nxg6_<kind>)."""
    return I(f"nxg6_{kind}", t, **{"in": "none", **kw})


# ===================================================================================== 148 (k165) 2년이 채 안 돼 스타게이트의 맨 앞
# 백악관 연단의 올트먼(실사, 화면 가득) → '667조'에서 화면이 스타게이트 아치 모양으로 오므라들어 그를 문 안에 가둠 → '맨'에서 빛기둥 (문 부름 1/2)
put(165, [
    N(0, "archcine", x=960, y=440, w=1920, h=880, clip="wh_altman", zoom=(1.12, 1.2), kb=6, fx=0.68, fy=0.25, letterbox=True,
      at="won", dur=1.3, aw=560, ah=700, ax=390, ay=390, beam="front", grade="saturate(0.7) brightness(0.92) contrast(1.12)"),
    cine(0, -3000, -3000, 8, 8, clip="wh_altman", fin=99),     # 화면 밖: 영상 목록(ep['footage'])에 이 클립을 올리려는 자리표시
    label(0.3, "2025.1.21 · 백악관", 330, 110, size=42, color=LIGHT, out="won"),
    label("won", "스타게이트", 560, 250, size=48, color=GRAYT, dt=0.4),
    num("won", 667, 560, 420, size=124, color=GOLDT, suf="조 원", v0=0, roll=0.9),
    label("front", "맨 앞 · 샘 올트먼", 560, 560, size=52, color=LIGHT),
    src(0, WH),
], {"cue": {"won": "667조", "front": "맨"}, "amb": ("room", 0.12)}, trans="dissolve")

# ===================================================================================== 149 (k166) 말이 바뀌었나, 방법이 바뀌었나
# 아치 안으로 빨려 들어가면 밤 들판: 왼쪽엔 2023년의 말(분필 말풍선), 가운데 지평선에서 금빛 계산의 강 한 줄기가 모델 하나로 흘러듦
_BUB = [[[470 + 230 * math.cos(a / 40 * 6.283), 300 + 120 * math.sin(a / 40 * 6.283)] for a in range(41)],
        [[400, 412], [360, 480], [450, 418]]]
RIV0 = [[960, 472], [948, 540], [972, 610], [955, 680], [960, 735]]      # 강 본줄기 (지평선 → 모델)
put(166, [
    space(0, seed=37, drift=3, a=0.55, n=260),
    ground(0, hy=470, speed=0.05),
    dpath(0.1, _BUB, draw=0.8, width=3.5, color=LIGHT),
    label(0.3, "거대한 모델의 시대는", 470, 285, size=40, color=LIGHT),
    label(0.5, "끝나 가고 있다", 470, 345, size=46, color=REDT),
    label(0.6, "2023.4 · MIT", 600, 455, size=36, color=GRAYT),
    word("talk", "말이 바뀌었나", 470, 640, size=64, color=LIGHT),
    I("text", "or", s="?", x=960, y=300, size=170, font="serif", color=GOLDT, enter="fade"),
    N("how", "river", branches=[[RIV0, 0, 4, 34]], gdur=1.0, n=50),
    orb("how", 960, 748, r=40, dt=0.7),
    word("how", "방법이 바뀌었나", 1450, 640, size=64, color=GOLDT, dt=0.2),
], {"cue": {"talk": "말이", "or": "아니면", "how": "방법이"}, "hook": True, "hook_cue": "or"}, trans="zoom", zoomAt=[1350, 570])

# ===================================================================================== 150 (k167) 비용은 12개월마다 1/10 → 값이 싸지면 훨씬 더 많이
# (분필 칠판) 블로그 글 한 장(세 가지 관찰)에서 ② 줄이 금빛 → 그 줄이 동전이 되어 계단을 굴러 내려가며 10분의 1씩 작아지고, 계단 아래로 쓰임의 불빛 언덕이 차오름
_PAGE = [[[210, 130], [590, 130], [590, 720], [210, 720], [210, 130]]]
_LINES = [[[[275, 290 + i * 150 + j * 34], [550 - (j % 2) * 70, 290 + i * 150 + j * 34]] for j in range(3)] for i in range(3)]
put(167, [
    dpath(0, _PAGE, draw=0.8, width=3.5, color=LIGHT),
    label(0.3, "세 가지 관찰", 400, 205, size=48, color=LIGHT),
    *[dpath(0.5 + i * 0.25, _LINES[i], draw=0.6, width=3, color="#cfc6b2") for i in range(3)],
    *[label(0.5 + i * 0.25, "①②③"[i], 232, 300 + i * 150, size=38, color=GRAYT) for i in range(3)],
    label("blog", "샘 올트먼 블로그 · 2025.2", 400, 698, size=36, color=GRAYT),
    dpath("obs", [[[240, 470], [565, 470]]], draw=0.5, width=7, color=GOLDT),
    mline("same", [[560, 440], [560, 440]], [[600, 440], [880, 200]], dur=0.8, c0=GOLDT, c1=GOLDT, w0=3, w1=3),
    N("same", "cheap", x=1200, y=440, sx=-420, sy=-170, sw=270, sh=170, drop=["d1", "d2"], hill=[-250, 390, 330, 330],
      lights=[["cheap", 170], ["many", 520]]),
    label("d1", "12개월", 975, 372, size=40, color=GRAYT),
    label("d2", "12개월", 1245, 542, size=40, color=GRAYT),
    word("d1", "12개월마다 1/10", 1460, 110, size=66, color=GOLDT),
], {"cue": {"blog": "블로그", "obs": "관찰을", "same": "같은", "d1": "12개월마다", "d2": "떨어지고,", "cheap": "값이", "many": "많이"},
    "cam": [(0.0, 560, 440, 1.3, 0.05), ("same", 960, 440, 1.0, 1.4)]}, bg="chalk", trans="dissolve")

# ===================================================================================== 151 (k168) 계산을 쓰는 곳이 넓어졌다
# 다시 그 밤 들판의 강: 본줄기(모델 하나) → '많은'에서 왼쪽 갈래가 휴대폰 무리로 → '답하기'에서 오른쪽 갈래가 모래시계로 → '넓어진'에서 강이 넓어지고 카메라가 물러남
RIV_L = [[955, 540], [900, 600], [760, 660], [560, 720], [430, 742]]
RIV_R = [[970, 610], [1060, 650], [1240, 690], [1420, 722], [1520, 740]]
put(168, [
    space(0, seed=37, drift=3, a=0.55, n=260),
    ground(0, hy=470, speed=0.05),
    N(0, "river", branches=[[RIV0, -2, 4, 34], [RIV_L, "many", 10, 30], [RIV_R, "think", 10, 30]], gdur=1.4, n=50, wide="where", wideX=1.7),
    orb(0, 960, 748, r=40),
    N("many", "phones", x=0, y=0, dt=0.9, s=1.15, step=0.1,
      pts=[[250 + (i % 4) * 62 + (i // 4 % 2) * 30, 640 + (i // 4) * 70 - (i % 4) * 10] for i in range(12)]),
    N("think", "hourglass", x=1620, y=680, h=180, flow=0.6, fdur=5, dt=1.0),
    label("think", "o1 · 2024.9", 1610, 830 - 40, size=38, color=GRAYT, dt=1.3),
    word("where", "쓰는 곳이 넓어졌다", 960, 220, size=78, color=GOLDT),
], {"cue": {"grow": "키우는", "many": "많은", "think": "답하기", "where": "넓어진"},
    "cam": [(0.0, 960, 600, 1.18, 0.05), ("many", 900, 560, 1.06, 1.6), ("where", 960, 470, 0.92, 1.8)]}, trans="dissolve")

# ===================================================================================== 152 (k169) 에포크: GPT-5 덜 → GPT-6 아스트라 다시 가장 크게 (추정)
# (청사진) 입체 계산 덩어리: GPT-4.5 → GPT-5 는 그 높이(점선)보다 낮게 → '그렇지'에서 점선 예상 덩어리 → '아스트라가'에서 금빛으로 채워져 가장 높이, 빛기둥
# → '거대한'에서 2023년의 말 '끝나 가고 있다'가 나타나고 '끝나지'에서 붉은 줄이 그어짐, '아직'
put(169, [
    N(0, "blocks", x=960, y=700, dep=110, bw=200, ref=[0, "less"],
      blocks=[[-520, 330, 0.2, "solid"], [-60, 210, "g5", "solid"], [420, 520, "not", "ghost"], [420, 560, "g6", "gold"]]),
    label(0.4, "GPT-4.5 · 2025.2", 440, 770, size=40, color=LIGHT),
    label("g5", "GPT-5 · 2025.8", 900, 770, size=40, color=LIGHT),
    label("not", "에포크 AI 예상 · 2025.9.26", 1440, 60, size=38, color=GRAYT),
    label("g6", "GPT-6 아스트라 · 2026.9", 1420, 770, size=40, color=GOLDT),
    label("real", "에포크 AI 추정", 1720, 420, size=38, color=GRAYT),
    label("era", "“끝나 가고 있다” · 2023.4", 560, 150, size=40, color=GRAYT),
    dpath("end", [[[300, 136], [830, 136]]], draw=0.5, width=6, color=REDT),
    word("end", "아직", 560, 270, size=96, color=GOLDT, dt=0.3),
    src(0, EPOCH),
], {"cue": {"g5": "GPT-5가", "less": "덜", "not": "그렇지", "real": "추정으로는", "g6": "아스트라가", "era": "거대한", "end": "끝나지"},
    "hook": True, "hook_cue": "g6", "cam": [(0.0, 760, 520, 1.12, 0.05), ("not", 960, 440, 1.0, 1.8)]}, bg="blueprint", trans="dissolve")

# ===================================================================================== 153 (k171) 실마리는 처음부터 밀어붙였던 사람에게서
# (검게 바뀜) 금빛 '믿음' 실 한 가닥이 어둠을 가로질러 그려지고 — 그 끝이 사진 속 한 사람에게 닿음 (실마리 = 실의 끝)
put(171, [
    trace(0.3, 1350, 430, 1000, 760, at=0.6, dur=1.2, zoom=(2.0, 2.15), **ILYA),   # 같은 사진 반복을 줄이려 분필 선 판으로
    N(0, "thread", pts=[[40, 210], [260, 330], [470, 250], [700, 380], [900, 330], [1120, 440], [1290, 430]], at=0.1, draw=2.1, bead="who"),
    I("circle", "who", x=1350, y=430, rx=74, ry=92, color=REDT, width=5),
    label("who", "일리야 수츠케버 · 2014년 사진", 1350, 800, size=42, color=CAP),
    word("first", "처음부터 밀어붙인 사람", 500, 640, size=58, color=LIGHT),
    src(0.3, JUR),
], {"cue": {"first": "처음", "who": "사람에게서"}, "hook_cue": "first", "mus": "wonder", "hero": True,
    "cam": [(0.0, 900, 440, 1.0, 0.05), ("who", 1000, 440, 1.06, 1.4)]}, trans="black")

# ===================================================================================== 154 (k172) 뉴립스 2024: 사전학습은 틀림없이 끝날 것
# 분필 큰 강연장: 관객 머리 줄 · 큰 화면 · '올라'에서 조명이 연사에게 떨어지고, '우리가'에서 큰 화면에 그 말이 뜸
put(172, [
    N(0, "stage", x=960, y=300, sw=1000, sh=400, stageY=260, podX=-380, spot="up", say="ko", rows=2, aud="who"),
    label(0.3, "2024.12 · 뉴립스", 960, 300, size=60, color=LIGHT, out="ko"),
    label("stage", "세계 최대 AI 학회", 960, 380, size=40, color=GRAYT, out="ko"),
    label("up", "일리야 수츠케버", 580, 612, size=38, color=CAP, dt=0.5),
    word("ko", "우리가 아는 사전학습은", 1040, 230, size=56, color=LIGHT),
    word("sure", "틀림없이 끝날 것", 1040, 360, size=82, color=REDT),
    label("sure", "“…will unquestionably end.”", 1040, 450, size=34, color=GRAYT, dt=0.6),
], {"cue": {"who": "수츠케버는", "stage": "뉴립스의", "up": "올라", "firm": "단호하게", "ko": "우리가", "sure": "틀림없이"}, "hero": True,
    "cam": [(0.0, 960, 470, 0.94, 0.05), ("up", 900, 440, 1.0, 1.4), ("ko", 1000, 330, 1.12, 1.6)]}, trans="dissolve")

# ===================================================================================== 155 (k173) 사전학습 = 인터넷의 글을 잔뜩 읽혀 다음 낱말 맞히기
# (우주) 큰 화면 속으로 들어가면: 사방에서 글 조각들이 흘러 신경망으로 빨려 들고, '다음'에서 오른쪽에 낱말 하나가 금빛으로 켜짐
put(173, [
    space(0, seed=47, drift=4, a=0.8),
    word(0.1, "사전학습", 960, 120, size=90, color=GOLDT),
    N("web", "text", x=850, y=470, src=[-780, -330, -260, 330], n=120, speed=0.24),
    net(0.2, x=1060, y=470, w=420, h=360, layers=(4, 6, 6, 3), grow=1.4),
    flow("next", 1280, 470, 1410, 470, n=24, speed=0.5, bend=0.0, w=10),
    label("next", "오늘 저녁 메뉴는", 1610, 420, size=46, color=LIGHT),
    word("guess", "김치찌개", 1610, 540, size=72, color=GOLDT),
], {"cue": {"web": "인터넷의", "next": "다음", "guess": "맞히게"}}, trans="zoom", zoomAt=[1040, 390])

# ===================================================================================== 156 (k174) 계산은 계속 늘지만, 데이터는 그렇지 않다
# (청사진) 왼쪽: 3장의 직선이 다시 그려짐 · 오른쪽: 유리관 둘 — 계산은 차오르다 넘쳐 관이 위로 늘어나고, 데이터는 뚜껑에 막혀 멈춤
_GRID = ([[[x, 180], [x, 690]] for x in (230, 400, 570, 740)] + [[[230, y], [880, y]] for y in (690, 520, 350, 180)])
put(174, [
    dpath(0, _GRID, draw=0.8, width=1.4, color="#6d8aa8"),
    label(0.3, "3장 · 스케일링 법칙 (10배 눈금)", 555, 120, size=38, color=GRAYT),
    dpath("line", [[[240, 210], [870, 650]]], draw=1.0, width=7, color=GOLDT),
    N(2.3, "tubes", x=0, y=700, tubes=[[1220, 130, 360, "grow", "comp", "232,199,90", None], [1600, 130, 360, "cap", "comp", "127,179,200", "data"]]),
    word("comp", "계산", 1220, 790, size=60, color=GOLDT),
    word("data", "데이터", 1600, 790, size=60, color=LIGHT),
], {"cue": {"line": "직선이", "comp": "계산은", "data": "데이터는", "not": "않다는"}}, bg="blueprint", trans="dissolve")

# ===================================================================================== 157 (k175) 데이터의 정점 · 인터넷은 하나뿐이다
# (우주 · NASA 밤 지구) 동아시아 불빛에 바짝 다가간 데서 시작 → '인터넷은'에서 카메라가 물러나 어둠 속 지구 하나가 다 보임
put(175, [
    space(0, seed=53, drift=2, a=0.9),
    cine(0, 1180, 440, 820, 820, img="g6_earth", zoom=(1.0, 1.0), feather=0.07, leak=False, grade="brightness(1.12) contrast(1.3) saturate(1.05)"),
    label(0.2, "수츠케버 · 뉴립스 2024.12", 960, 90, size=42, color=LIGHT, depth=0, z=6, out="one"),
    word("peak", "데이터의 정점", 960, 210, size=80, color=GOLDT, depth=0, z=6, out="one"),
    word("one", "인터넷은", 400, 380, size=96, color=LIGHT, dt=1.0),
    word("one", "하나뿐이다", 400, 510, size=96, color=GOLDT, dt=1.3),
    label("one", "“There's only one internet.”", 400, 610, size=38, color=GRAYT, dt=1.8),
    src(0, NASA_BM),
], {"cue": {"peak": "정점에", "one": "인터넷은"}, "hook_cue": "one",
    "cam": [(0.0, 1308, 320, 2.7, 0.05), ("peak", 1290, 330, 2.3, 1.4), ("one", 960, 440, 1.0, 1.7)]}, trans="dissolve")

# ===================================================================================== 158~159 (k176·177) 데이터 = AI의 화석 연료 · 분명히 유한하다
# 텍사스의 펌프잭 실사가 '화석'에서 분필 선 그림으로 굳고, 땅 밑엔 글자로 된 지층이 드러남 → '쓰면'에서 카메라가 땅 밑으로 내려가고
# 지층의 글자가 관으로 빨려 올라가 비어 감 → '다시'에서 빈 자리는 붉은 점선 (다시 차지 않음) → (159) 바닥에 붉은 선 '유한'
put(176, [
    trace(0, 960, 300, 1340, 600, img="g6_pump", at="fossil", dur=1.6, zoom=(1.0, 1.04), fx=0.5, fy=0.415),
    label(0.3, "텍사스 러널스 카운티 · 2014년 사진", 600, 120, size=36, color=LIGHT, out="use"),
    word("fossil", "AI의 화석 연료", 1380, 130, size=76, color=GOLDT, dt=0.4, depth=0, z=6, out="end"),
    N("fossil", "strata", x=290, y=560, w=1340, h=340, layers=6, wx=275, show=0.2, use="use", again="again", drain=3.6, umax=0.72),
    src(0, HIGHS),
], {"cue": {"fossil": "화석", "use": "쓰면", "again": "다시"}, "cam": [("use", 960, 640, 1.0, 1.6)]}, group="g6_oil", trans="dissolve")

put(177, [
    I("shade", 0, side="top", a=0.7, span=0.4),
    dpath("fin", [[[290, 1030], [1630, 1030]]], draw=0.9, width=7, color=REDT),
    label(0.2, "약 1년 뒤 · 2025.11 인터뷰", 960, 90, size=42, color=GRAYT, depth=0, z=6),
    word("fin", "데이터는 분명히 유한하다", 960, 215, size=78, color=LIGHT, depth=0, z=6),
    label("fin", "“The data is very clearly finite.”", 960, 300, size=36, color=GRAYT, dt=0.7, depth=0, z=6),
], {"cue": {"yr": "1년", "fin": "유한하다고"}, "hook": True, "hook_cue": "fin",
    "cam": [("yr", 960, 700, 1.08, 2.0)]}, group="g6_oil")

# ===================================================================================== 160 (k178) 에포크: 사람이 공개적으로 써 둔 글을 2026~2032년 사이에 다 씀
# (청사진) 논문 첫 쪽 실물이 인화 사진으로 → '사람이'에서 카메라가 그림 1로 다가가고 '글의 재고' 곡선을 금빛으로 덧그림 → '2026년에서'에서 붉은 구간 2026~2032
# 그림 1 좌표: 원본 1428×1045 에서 x축 2020 = 782px · 2034 = 1376px, 축 y = 657px → 인화 사진 (200, 64) ~ (1200, 796) 에 그대로 놓임
_X = lambda yr: round(200 + (782 + (yr - 2020) * 42.43) / 1428 * 1000, 1)     # noqa: E731  해 → 패널 x
_Y = lambda py: round(64 + py / 1045 * 732, 1)                                 # noqa: E731  원본 y → 패널 y
put(178, [
    prt(0.1, "e_epoch_p1", 700, 430, 1000, 732, zoom=[1.0, 1.0]),
    dpath("ep", [[[262, 100], [1140, 100]]], draw=0.9, width=5, color=GOLDT),           # 논문 제목 'Will we run out of data?' 밑줄
    label(0.6, "빌랄로보스 외", 1380, 300, size=42, color=LIGHT, out="text"),
    label(0.8, "에포크 AI · 2024", 1380, 370, size=40, color=GRAYT, out="text"),
    dpath("text", [[[_X(2020), _Y(398)], [_X(2027), _Y(374)], [_X(2034), _Y(363)]]], draw=1.0, width=5, color=GOLDT),
    dpath("when", [[[_X(2026), _Y(300)], [_X(2026), _Y(657)]], [[_X(2032), _Y(300)], [_X(2032), _Y(657)]]], draw=0.6, width=4, color=REDT),
    dpath("when", [[[_X(2026), _Y(672)], [_X(2026), _Y(684)], [_X(2032), _Y(684)], [_X(2032), _Y(672)]]], draw=0.6, width=4, color=REDT, dt=0.5),
    word("when", "2026~2032년", 960, 120, size=88, color=REDT, depth=0, z=6, dt=0.3, plate="rgba(10,11,14,0.92)"),
    src(0, VILL),
], {"cue": {"ep": "에포크", "now": "지금", "text": "사람이", "when": "2026년에서"},
    "cam": [(0.0, 760, 440, 1.0, 0.05), ("now", 820, 360, 1.15, 1.2), ("text", 1012, 395, 2.15, 1.6)]}, bg="blueprint", trans="dissolve")

# ===================================================================================== 161~162 (k179·180) 3장의 손잡이 셋 · 읽을 책이 바닥나면 하나가 멈춤 = 첫 번째 벽
# (분필 칠판) 손잡이 셋: '크기를'에서 크기가 돌고, '글도'에서 둘이 띠로 이어져 '함께' 돎 → (162) 책장이 비고 '멈춰'에서 글의 양 손잡이가 붉게 걸려 띠가 끊어지고, '첫'에서 벽돌 벽이 솟음
_KN = dict(x=960, y=390, gap=440, r=110, slot="knobs")
put(179, [
    label("ch3", "3장 · 딥마인드 '친칠라' (2022)", 960, 70, size=44, color=GRAYT, out="end", odt=0.3),
    *[word(0.3 + i * 0.2, s, 520 + i * 440, 220, size=60, color=LIGHT) for i, s in enumerate(("크기", "글의 양", "계산"))],
    N(0, "knobs", fresh=True, spin=[[0, "size", 1.3, 1.2], [0, "both", 0.8, 1.4], [1, "both", 1.3, 1.4]], link="text", shelf=99, **_KN),
    net(0.6, x=520, y=665, w=200, h=110, layers=(3, 4, 3), grow=0.9),
    dicon(0.8, "oa_chip", 1400, 665, s=0.6, draw=0.6),
], {"cue": {"ch3": "3장에서", "size": "크기를", "text": "글도", "both": "함께"}}, group="g6_knob", bg="chalk", trans="dissolve")

put(180, [
    N(0, "knobs", pre=[1.2, 0.4, -0.9], preLink=True, spin=[[0, "stop", 0.6, 1.0], [2, "stop", 0.9, 1.2]], jam="stop", shelf="end", **_KN),
    N("done", "wall", x=960, y=830, w=1560, h=240, bw=104, bh=48, rise=0, rdur=1.0, sign=[560, 120, 0.9]),
    word("wall", "첫 번째 벽", 960, 738, size=80, color=REDT),
], {"cue": {"end": "바닥나면", "stop": "멈춰", "done": "됩니다.", "wall": "첫"}, "hook_cue": "stop"}, group="g6_knob", bg="chalk")

# ===================================================================================== 163 (k311) 벽을 넘을 후보 셋 (조심스레)
# 밤 들판에 선 그 벽: 카메라가 물러나며 다 보이고, '스스로' · '합성' · '답할'에서 금빛 점선 길이 하나씩 벽을 넘어 후보에 닿음 → '조심스레'에서 길이 깜빡임
put(311, [
    space(0, seed=59, drift=3, a=0.6, n=280),
    ground(0, hy=430, speed=0.04),
    N(0, "wall", x=960, y=640, w=1320, h=220, bw=104, bh=48, pre=True,
      hops=[[-820, 130, -480, -360, 150, "agent"], [-300, 130, 0, -360, 150, "syn"], [200, 130, 480, -360, 150, "inf"]], care="care"),
    label("stage", "수츠케버 · 뉴립스 2024.12", 960, 760, size=40, color=GRAYT),
    dicon("agent", "oa_robot", 480, 225, s=0.62, draw=0.7, dt=0.9),
    word("agent", "에이전트", 480, 110, size=56, color=LIGHT, dt=1.1),
    dicon("syn", "factory", 960, 225, s=0.62, draw=0.7, dt=0.9),
    word("syn", "합성 데이터", 960, 110, size=56, color=LIGHT, dt=1.1),
    N("inf", "hourglass", x=1440, y=230, h=130, flow=0.4, fdur=4, dt=0.9),
    word("inf", "답할 때 계산", 1440, 110, size=56, color=GOLDT, dt=1.1),
    *[I("text", "care", s="?", x=x, y=250, size=64, font="serif", color=GOLDT, enter="fade", dt=0.2 * i) for i, x in enumerate((585, 1065, 1545))],
], {"cue": {"path": "넘을", "stage": "수츠케버도", "agent": "스스로", "syn": "합성", "inf": "답할", "care": "조심스레"},
    "cam": [(0.0, 960, 600, 1.3, 0.05), ("path", 960, 440, 1.0, 1.8)]}, trans="dissolve")

# ===================================================================================== 164~165 (k181·182) 지난 시간을 나누면: 연구의 시대 → 규모의 시대 → 다시 연구 (견본의 칩 계단 · 붉은 천장 · 문 부름)
# (분필 칠판) 수츠케버 사진이 '지난'에서 분필 선 그림으로 바뀌고 그 아래 시간 띠가 그려짐 → '나눴습니다'에서 붉게 잘려 셋
# → (165) 첫 칸 위로 전구들 · 둘째 칸 위로 칩 계단이 솟아 붉은 천장에 막힘 · '다시'에서 꼭대기 분필 사람이 천장에 문을 그려 빛이 쏟아짐
_ERA = dict(x=210, y=700, w=1500, years=[["2012", 0], ["2020", 750], ["2025", 1219]], cutX=[750, 1219], ceilY=-480, slot="era")
put(181, [
    trace(0, 960, 330, 900, 520, img="sutskever", at="time", dur=1.4, zoom=(2.1, 2.2), fx=ILYA["fx"], fy=ILYA["fy"], out="end", odt=0.3),
    I("circle", 0.6, x=960, y=330, rx=66, ry=82, color=REDT, width=5, out="time"),
    label(0.2, "2025.11.25 · 인터뷰", 960, 50, size=40, color=GRAYT, out="end", odt=0.3),
    label("who", "일리야 수츠케버 · 2014년 사진", 960, 630, size=38, color=CAP, out="end", odt=0.3),
    N(0, "era", line="time", cut="split", **_ERA),
    src(0, JUR, out="end", odt=0.3),
], {"cue": {"who": "수츠케버는", "time": "지난", "split": "나눴습니다."}, "hero": True}, group="g6_era", bg="chalk", trans="dissolve")

put(182, [
    N(0, "era", pre=2, bulbs=0.2, chips="scale0", door="back", **_ERA),
    word("res", "연구의 시대", 585, 300, size=64, color=GOLDT),
    word("scale", "규모의 시대", 1150, 150, size=60, color=LIGHT),
    word("back", "다시 연구", 1690, 150, size=56, color=GOLDT, dt=0.6),
], {"cue": {"res": "연구의", "scale0": "2020년부터", "scale": "규모의", "back": "다시"}}, group="g6_era", bg="chalk")

# ===================================================================================== 166 (k183) 아주 큰 컴퓨터와 함께 · 크기만으로는 모자라다
# 천장의 문 속으로 빨려 들어가면 문 너머 실제 '아주 큰 컴퓨터'(오크리지 프런티어 통로, 화면 가득) → '크기를'에서 양쪽 선반을 따라 금빛이 흐르고
# → '모자라다는'에서 통로 끝에 분필 문이 하나 더 그려짐 (크기 + 새 아이디어)
_VP = (960, 470)
put(183, [
    cine(0, 960, 440, 1920, 880, img="frontier", zoom=(1.0, 1.3), kb=8, fx=0.5, fy=0.58, feather=0.06, letterbox=True,
         grade="saturate(0.6) brightness(0.95) contrast(1.15)"),
    label(0.3, "수츠케버 · 2025.11.25 인터뷰", 420, 110, size=40, color=LIGHT),
    word("big", "“아주 큰 컴퓨터와 함께”", 1260, 140, size=70, color=GOLDT),
    flow("keep", 120, 800, _VP[0] - 30, _VP[1], n=50, speed=0.32, bend=-0.06, w=40),
    flow("keep", 1800, 800, _VP[0] + 30, _VP[1], n=50, speed=0.32, bend=0.06, w=40),
    dpath("short", [[[_VP[0] - 46, _VP[1] + 30], [_VP[0] - 46, _VP[1] - 84], [_VP[0] + 46, _VP[1] - 84], [_VP[0] + 46, _VP[1] + 30]]],
          draw=0.8, width=5, color=GOLDT, glow="short", glowR=190, glowX=_VP[0], glowY=_VP[1] - 26),
    word("short", "크기만으로는", 400, 470, size=64, color=LIGHT, dt=0.5),
    word("short", "모자라다", 400, 570, size=72, color=GOLDT, dt=0.8),
    src(0, ORNL),
], {"cue": {"big": "아주", "keep": "크기를", "short": "모자라다는"}, "hook_cue": "big"}, trans="zoom", zoomAt=[1434, 255])

# ===================================================================================== 167 (k184) '스케일링'은 낱말 하나, 그러나 할 일을 알려 주는 강력한 낱말
# (밤 들판) 카메라가 들판으로 내려앉고 '스케일링은'에서 작은 분필 낱말 하나 → '사람들에게'에서 들판에 작은 불빛(사람)들이 흩어져 서성이고
# → '알려'에서 낱말이 금빛 등대가 되어 빛을 돌리자 모두 그쪽으로 걸어감 → '강력한'에서 낱말이 커짐
put(184, [
    space(0, seed=61, drift=3, a=0.6, n=300),
    ground(0, hy=520, speed=0.04),
    label(0.2, "같은 인터뷰 · 2025.11.25", 960, 100, size=42, color=GRAYT),
    N(0, "beacon", x=960, y=400, hy=520, s="스케일링", s0=60, s1=150, show="said", ppl="ppl", tell="tell", pow="pow", n=230),
    label("one", "낱말 하나", 960, 480, size=40, color=GRAYT, out="tell"),
], {"cue": {"said": "짚었습니다.", "scal": "스케일링은", "one": "하나일", "ppl": "사람들에게", "tell": "알려", "pow": "강력한"},
    "cam": [(0.0, 960, 250, 1.15, 0.05), ("scal", 960, 440, 1.0, 2.2)]}, trans="dissolve")

# ===================================================================================== 168 (k185) 가장 큰 문제 = 일반화, 모델은 사람보다 극적으로 못 함
# (분필 칠판) 위 레인: 레일 위 로봇 수레 · 아래 레인: 자전거 탄 사람 → '극적으로'에서 수레는 레일이 끝난 자리에서 덜컥 멈추고, 자전거는 그 너머 어둠까지 감
put(185, [
    label(0.1, "가장 큰 문제", 960, 70, size=46, color=GRAYT),
    word("gen", "일반화", 960, 200, size=104, color=GOLDT),
    N(0, "rails", x=200, y=440, len=1540, railEnd=820, gapY=320, cart="model", stop="bad", bike="ppl", dur=3.6, vs=1.3),
    label("model", "모델", 110, 400, size=46, color=LIGHT),
    label("ppl", "사람", 110, 700, size=46, color=GOLDT),
], {"cue": {"gen": "일반화였습니다.", "model": "모델들은", "ppl": "사람보다", "bad": "극적으로"}, "hook": True, "hook_cue": "bad"},
    bg="chalk", trans="dissolve")

# ===================================================================================== 169~170 (k186·187) 일반화 = 처음 보는 상황에도 · 자전거와 골목 · 외운 길이 아니라 균형
# (청사진) 위에서 본 골목 지도: 한 번 배운 길(금빛) → '처음'에서 처음 보는 골목으로 꺾어 들어가 그 골목이 밝아짐
# → (170) '골목에서도'에서 더 낯선 골목들로 · '외워서가'에서 모든 길이 붉게 그어졌다 사라짐 · '균형을'에서 카메라가 다가가 자전거 위에 균형의 호
_ST6 = [[[150, 210], [520, 200], [900, 215], [1300, 190], [1780, 205]], [[150, 380], [600, 370], [1000, 385], [1400, 360], [1780, 375]],
        [[150, 540], [560, 545], [960, 530], [1380, 550], [1780, 535]], [[150, 710], [540, 705], [940, 720], [1330, 700], [1780, 710]],
        [[260, 140], [270, 800]], [[520, 140], [505, 800]], [[800, 140], [815, 800]], [[1080, 140], [1065, 800]], [[1360, 140], [1375, 800]],
        [[1640, 140], [1630, 800]], [[1065, 385], [1250, 460], [1376, 545]], [[505, 545], [650, 640], [815, 720]], [[1376, 370], [1500, 290], [1640, 205]]]
_RT6 = [[[[270, 708], [540, 705], [812, 718]], "learn", 1.4],
        [[[812, 718], [810, 540], [960, 530], [1067, 534], [1067, 385]], "new", 2.2],
        [[[1067, 385], [1250, 460], [1376, 545], [1376, 640], [1376, 702], [1480, 705]], "alley", 2.4]]
put(186, [
    N(0, "streets", streets=_ST6, route=_RT6[:2], slot="city"),
    word(0.2, "일반화", 960, 160, size=64, color=LIGHT),
    label("new", "처음 보는 골목", 960, 470, size=44, color=GOLDT, dt=0.8),
], {"cue": {"learn": "배운", "new": "처음"}}, group="g6_city", bg="blueprint", trans="dissolve")

put(187, [
    N(0, "streets", streets=_ST6, route=_RT6, pre=2, memo="memo", bal="bal", br=210, slot="city"),
    label("memo", "외운 길", 330, 470, size=50, color=REDT, out="bal"),
    word("bal", "균형", 1480, 370, size=100, color=GOLDT, dt=0.3),
], {"cue": {"alley": "골목에서도", "memo": "외워서가", "bal": "균형을"}, "cam": [("bal", 1300, 500, 1.15, 1.3)]}, group="g6_city", bg="blueprint")

# ===================================================================================== 171 (k188) 사람 10억 낱말 vs 모델 그 수백 배 — 그래도 넘어짐
# 왼쪽: 분필 사람 머리 + 작은 책장 하나, '풉니다'에서 머리 위 전구가 켜짐 · 오른쪽: '모델은'에서 1920년 의회도서관 서고 실사(끝없는 책)
# → '수백'에서 금빛 '수백 배' → '넘어지곤'에서 작은 분필 로봇이 조약돌에 걸려 넘어짐
_SHELF = [[[200, 640], [620, 640]], [[200, 540], [620, 540]], [[200, 540], [200, 640]], [[620, 540], [620, 640]]]
put(188, [
    dicon(0, "oa_head", 410, 300, s=1.55, draw=1.0),
    dpath(0.4, _SHELF, draw=0.7, width=3, color=LIGHT),
    *[dpath(0.5 + i * 0.2, [[[226 + i * 46, 636], [226 + i * 46, 568 - (i % 3) * 8]]], draw=0.25, width=16, color="#cfc6b2") for i in range(9)],
    label("words", "사람 · 평생 약 10억 낱말", 410, 730, size=44, color=LIGHT),
    dicon("solve", "lightbulb", 545, 95, s=0.45, draw=0.5, glow="solve", glowR=120),
    cine("model", 1290, 400, 1080, 780, img="g6_stacks", zoom=(1.0, 1.28), kb=6, fx=0.42, fy=0.5, feather=0.14,
         grade="brightness(0.88) contrast(1.18) sepia(0.15)"),
    label("model", "1920 · 미국 의회도서관 서고", 1290, 70, size=38, color=CAP, dt=0.4),
    word("x", "수백 배", 1300, 780, size=100, color=GOLDT),
    label("x", "GPT-3만 해도", 1300, 640, size=44, color=LIGHT, dt=0.3),
    N("model", "trip", x=760, y=760, walk=0.4, fall="fall", dist=200, s=0.62),
    src("model", HE),
], {"cue": {"words": "10억", "solve": "풉니다.", "model": "모델은", "x": "수백", "fall": "넘어지곤"}, "hook_cue": "x"}, trans="dissolve")

# ===================================================================================== 172 (k302) 3장의 직선 = '덜 틀린다' → 덜 틀리는 기계 = 똑똑한 기계?
# (분필 칠판) 10배 눈금 위로 3장의 직선(틀린 정도가 내려감) → '덜'에서 '덜 틀린다' → '수츠케버의'에서 직선 끝에서 금빛 알갱이가 빈 쪽으로 흘러가고
# → '똑똑한'에서 그 자리에 별들이 켜지며 물음표 별자리
_GRID2 = ([[[x, 170], [x, 690]] for x in (240, 420, 600, 780)] + [[[240, y], [900, y]] for y in (690, 517, 343, 170)])
put(302, [
    dpath(0, _GRID2, draw=0.8, width=1.4, color="#7d857d"),
    label(0.2, "3장 · 카플란 외 2020", 720, 110, size=40, color=GRAYT),
    label(0.3, "계산 →", 570, 760, size=40, color=GRAYT),
    dpath("line", [[[250, 200], [890, 640]]], draw=1.0, width=7, color=GOLDT),
    word("less", "덜 틀린다", 1380, 250, size=84, color=LIGHT),
    N("less", "sheets", sheets=[[320, 150, 4, 0], [490, 268, 3, 0.35], [655, 385, 2, 0.7], [822, 500, 1, 1.05]]),
    flow("ask", 895, 640, 1330, 640, n=40, speed=0.35, bend=0.1, w=18),
    word("smart", "= 똑똑하다 ?", 1380, 400, size=84, color=GOLDT),
    N("smart", "sheets", bulb=[1420, 650, 0]),
    const("smart", 1610, 640, qmark(0.75), draw=1.2),
], {"cue": {"line": "직선이", "less": "덜", "ask": "수츠케버의", "smart": "똑똑한"}, "hook_cue": "smart"}, bg="chalk", trans="dissolve")

# ===================================================================================== 173 (k189) 다시 자판으로: 다음 낱말 맞히기 ≠ 냉장고를 열어 보고 메뉴 정하기
# 왼쪽: 견본의 휴대폰 자판 (부름) — 글이 쳐지고 추천 낱말 '김치찌개'를 고름 · 오른쪽: '냉장고를'에서 분필 냉장고 → '열어'에서 문이 열리고 안쪽 불빛·재료
# → '정하는'에서 냄비에 금빛 원 → '전혀'에서 가운데 '≠'
put(189, [
    nphone(0, 540, 440, chips=(("김치찌개", "nx"), ("치킨", "nx"), ("뭐야", "nx")), pick=(0, "guess"), typeT="m", w=350, size=30),
    N("fridge", "fridge", x=1400, y=440, w=330, h=600, open="open", pick="pick"),
    I("text", "diff", s="≠", x=960, y=500, size=200, font="serif", color=GOLDT, enter="fade"),
], {"cue": {"m": "오늘", "nx": "다음에", "guess": "맞히는", "fridge": "냉장고를", "open": "열어", "pick": "정하는", "diff": "전혀"}}, trans="dissolve")

# ===================================================================================== 174 (k190) 두 번째 벽은 전기 → 올트먼, 2025년 상원
# 앞의 그 벽돌 벽이 다시 솟고 '전기입니다'에서 번개가 벽을 타고 갈라짐 → '올트먼은'에서 상원 청문회 실사가 화면 가득
put(190, [
    N(0, "wall", x=960, y=720, w=1400, h=290, bw=104, bh=48, rise=0, rdur=0.9, bolt="elec", out="alt", odur=0.4),
    word(0.2, "두 번째 벽", 960, 170, size=70, color=LIGHT, out="alt"),
    word("elec", "전기", 960, 330, size=130, color=GOLDT, out="alt"),
    cine("alt", 960, 440, 1920, 880, clip="sen25_open", zoom=(1.0, 1.08), feather=0.08, letterbox=True, fin=0.5),
    label("senate", "샘 올트먼 · 2025.5.8 미국 상원 상무위원회", 560, 110, size=40, color=LIGHT),
    src("alt", SEN25),
], {"cue": {"elec": "전기입니다.", "alt": "올트먼은", "senate": "상원에서"}, "mus": "signal", "hero": True, "amb": ("room", 0.12)}, trans="dissolve")
