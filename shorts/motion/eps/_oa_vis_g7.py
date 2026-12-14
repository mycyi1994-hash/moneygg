"""오픈AI 편 화면 g7 (영상미 3판: 맞춤 은유 · 실제 자료 · 변하는 움직임) — 대본 위치 pos 175~201, k = 191, 192, 193, 159, 194, 195, 196, 197, 198, 199, 200, 201, 202, 204, 205, 206, 207, 208, 209, 210, 211, 215, 216, 217, 218, 219, 220.
견본 = _oa_vis_mj.py (첫 1분 39초, 사용자 승인 판). 안내 = scratchpad/p2/brief_noir3.md. 공통 조각 = _oa_nx.py, 이 구간 전용 조각 = web/scenes/paper_noir_g7.js (nxg7_…).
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


N = {"in": "none"}                 # 맞춤 조각(nxg7_…)은 스스로 움직임
CAP = "#bdb6a6"                    # 사진·영상 위 이름표
SATG = "saturate(0.85) brightness(1.08) contrast(1.08)"
SAT = "Contains modified Copernicus Sentinel data 2024–2026"
NAIP = "항공사진: USDA NAIP 2022 (퍼블릭 도메인)"
_PL = dict(crop=(0.16, 0.10, 0.96, 0.80), hy=-420, ny=400, zf=2.4, wn=2400)        # 오프닝(1)과 같은 애빌린 원근 땅
_UV8 = ((0.62, 0.32), (0.70, 0.32), (0.52, 0.465), (0.575, 0.465), (0.63, 0.465), (0.685, 0.465), (0.36, 0.50), (0.42, 0.50))


def still(it):
    """잘라 붙인(cut) 같은 장면: 글이 등장 효과 없이 처음부터 그대로 있음."""
    return {**it, "in": "none"}


def at_img(iw, ih, w, h, z, fx, fy, u, v, cx, cy):
    """cine 사진 안 (u, v) 가 패널 어디에 오는지 (얼굴 동그라미 자리)."""
    ir, r = iw / ih, w / h
    sw, sh = (ih * r, ih) if ir > r else (iw, iw / r)
    sw, sh = sw / z, sh / z
    sx = min(max(fx * iw - sw / 2, 0), iw - sw)
    sy = min(max(fy * ih - sh / 2, 0), ih - sh)
    return round(cx - w / 2 + (u * iw - sx) / sw * w), round(cy - h / 2 + (v * ih - sy) / sh * h)


# =====================================================================================================
# pos 175 · k191 — 지능의 비용 → 에너지의 비용 (우주): 같은 전자 알갱이가 흐르는 바닥선으로 금빛 '지능의 비용' 곡선이 내려와 붙음
put(191, [
    space(0, seed=67, drift=3, a=0.8, n=300),
    I("nxg7_conv", 0, x=960, y=500, w=1300, h=440, c1="int", c2="conv", **N),
    word(0.1, "“전자는 전자일 뿐”", 960, 125, size=70, color=LIGHT),
    label(0.4, "샘 올트먼 · 2025.5.8 미국 상원", 960, 215, size=40, color=GRAYT),
    label("int", "지능의 비용", 470, 285, size=50, color=GOLDT),
    word("en", "에너지의 비용", 1376, 720, size=76, color=GOLDT),
    src(0, "미국 상원 상무위원회 기록 S. Hrg. 119-143 (2025.5.8)"),
], {"cue": {"int": "지능의", "en": "*에너지의", "conv": "수렴할"}, "hook_cue": "en"}, trans="dissolve")

# pos 176 · k192 — 지능의 양이 에너지의 양에 묶임: 빛나는 신경망 덩어리가 떠오르다 땅의 번개 고리에 매인 줄이 팽팽해지고, 에너지가 늘어야 같이 오름
put(192, [
    ground(0, hy=600, speed=0.06, a=0.7),
    I("nxg7_tether", 0, x=860, y=780, rise="amt", tie="tie", more="mean", L1=225, L2=330, la="지능", lb="에너지", ls=60, sc=1.45, **N),
], {"cue": {"amt": "에너지의", "tie": "묶이게", "mean": "뜻입니다."}}, trans="dissolve")

# pos 177 · k193 — 칩만이 아니라 발전기와 전력망까지 (청사진): 칩 하나에 바짝 다가간 카메라가 물러나며 발전기 · 송전탑 · 전선이 드러남
put(193, [
    dicon(0, "oa_chip", 1450, 440, s=1.6, draw=0.8),
    label("gen", "칩", 1450, 660, size=60, color=LIGHT, dt=1.0),
    dicon("gen", "oa_turbine", 360, 470, s=1.7, draw=1.0),
    label("gen", "발전기", 360, 660, size=60, color=LIGHT, dt=1.0),
    dicon("grid", "oa_pylon", 760, 450, s=1.6, draw=0.7),
    dicon("grid", "oa_pylon", 1080, 450, s=1.6, draw=0.7, dt=0.2),
    dpath("grid", [[[550, 440], [648, 358], [760, 374], [872, 358], [920, 372], [968, 358], [1080, 374], [1192, 358], [1322, 430]]], draw=1.0, width=3,
          color=GOLDT),
    flow("grid", 550, 440, 1322, 430, n=70, speed=0.5, bend=0.06, dt=0.6),
    label("grid", "전력망", 920, 250, size=60, color=GOLDT, dt=0.3),
], {"cue": {"gen": "발전기와", "grid": "전력망까지"}, "amb": ("machine", 0.08),
    "cam": [(0.0, 1450, 450, 2.0, 0.05), ("gen", 900, 450, 1.3, 0.9), ("grid", 920, 440, 1.0, 1.2)]}, bg="blueprint", trans="dissolve")

# pos 178 · k159 — 2026.11.2 전력망 계획 (분필 칠판): 떨리는 붉은 파형이 데이터센터를 지나며 고른 금빛 물결이 되고, 집 위 요금 고지서를 금빛 방패가 감쌈
put(159, [
    label(0.1, "2026.11.2 · 오픈AI 전력망 계획", 960, 110, size=48, color=GOLDT),
    I("nxg7_grid", 0, x=960, y=520, w=1560, st="calm", sh="bill", **N),
    label(0.4, "데이터센터", 790, 710, size=48, color=LIGHT),
    label("bill", "소비자의 전기 요금", 1570, 710, size=48, color=LIGHT),
    src(0, "자료: 오픈AI 'Grid Protectors Program' (2026.11.2)"),
], {"cue": {"calm": "안정시키고", "bill": "요금을"}}, bg="chalk", trans="dissolve")

# pos 179 · k194 — 미국 전기 100칸 중 데이터센터 몫 4.4칸 → 12칸, 그리고 그 불빛이 실제 미국의 밤 불빛(NASA)으로
put(194, [
    I("nxg7_share", 0, x=620, y=455, gap=46, a="y23", b="y28", out="grid", odur=0.8, **N),
    label(0.2, "미국 전체 전기", 620, 175, size=48, color=GRAYT, out="grid"),
    num("y23", 4.4, 1350, 420, size=150, color=GOLDT, dec=1, suf="%", v0=0, roll=1.2, out="y28"),
    label("y23", "데이터센터 몫 · 2023", 1350, 530, size=48, color=LIGHT, out="y28"),
    num("y28", 12, 1350, 420, size=170, color=REDT, suf="%", v0=4.4, roll=1.6, out="grid"),
    label("y28", "2028 · 많게는", 1350, 540, size=50, color=LIGHT, out="grid"),
    cine("grid", 960, 440, 1920, 880, clip="nasa_us", zoom=(1.6, 2.1), fx=0.30, fy=0.26, kb=5, feather=0.06, fin=1.2, letterbox=True, leak=False,
         grade="brightness(1.4) contrast(1.2) saturate(1.1)"),
    word("grid", "우리 모두의 전력망", 960, 170, size=80, color=LIGHT, dt=0.6),
    src(0, "자료: 미 에너지부·로렌스버클리연구소 보고서 (2024.12)", out="grid"),
    src("grid", "영상: NASA Scientific Visualization Studio"),
], {"cue": {"y23": "2023년", "y28": "2028년이면", "grow": "늘", "grid": "전력망과"},
    "cam": [("grow", 820, 455, 1.12, 1.6), ("grid", 960, 440, 1.0, 0.6)]}, trans="dissolve")

# pos 180 · k195 — 크기의 그늘: 낮은 빛 앞에 선 칩 탑의 그림자가 뒷벽에 거대하게 드리워 작은 사람을 덮고, '다루기도'에서 줄이 사람을 끌어당김
put(195, [
    I("nxg7_shadow", 0, x=880, y=790, grow="strong", tug="hard", n0=3, n1=7, cs=88, lx=-560, ly=-70, px=500, ph=150, sf=1.85, **N),
    label(0.1, "세 번째 벽", 470, 120, size=48, color=GRAYT),
    word("shade", "크기의 그늘", 470, 235, size=96, color=LIGHT),
], {"cue": {"shade": "그늘입니다.", "strong": "강해질수록", "hard": "다루기도"}, "hook_cue": "shade", "mus": "winter"}, trans="dissolve")

# pos 181 · k196 — 앞에서 본 두 장면 (분필 칠판): 튀어 열리는 자물쇠 · 안전 기준 막대 밑에서 멈춰 선 GPT-6.1
put(196, [
    I("nxg7_lock", 0, x=540, y=400, open="sec", **N),
    word("sec", "여름의 보안 사고", 540, 680, size=62, color=LIGHT),
    label("sec", "2026.7 · 허깅페이스", 540, 770, size=42, color=GRAYT, dt=0.3),
    I("nxg7_bar", 0, x=1380, y=470, bar="safe", rise="gpt", halt="hold", by=-190, bw=560, **N),
    label("safe", "안전 기준", 1380, 225, size=50, color=REDT),
    label("gpt", "아스트라", 1670, 370, size=50, color=LIGHT, dt=1.0),
    label("hold", "출시 보류 · 2026.9.28 보도", 1380, 770, size=46, color=REDT),
], {"cue": {"sec": "보안", "safe": "안전", "gpt": "GPT-6.1", "hold": "출시"}}, bg="chalk", trans="dissolve")

# pos 182 · k197 — 다시 떠오르는 말: 2023 청문회 장면이 기억처럼 분필 선으로 먼저 그려지고, '다시'에서 실제 영상이 그 위로 떠오름 + 금빛 인용
put(197, [
    I("nxg7_sketch", 0, x=960, y=440, img="st_sen23_altman2", w=1920, h=880, zoom=(1.0, 1.03), dur=2.4, cy=-80, out="re", odur=1.2, **N),
    label(0.5, "샘 올트먼 · 2023.5.16 미국 상원 법사위원회", 560, 110, size=40, color=LIGHT),
    cine("re", 960, 440, 1920, 880, clip="sen23_altman2", zoom=(1.0, 1.08), feather=0.08, letterbox=True, fin=1.4),
    I("shade", "re", side="bottom", a=0.65, span=0.38),
    label("go", "“it can go quite wrong”", 960, 650, size=44, color="#d9d3c4"),
    word("wrong", "“상당히 잘못될 수 있다”", 960, 760, size=70, color=GOLDT),
    src(0, "영상: 미국 상원 법사위원회 (2023.5.16) · 기록 S. Hrg. 118-037"),
], {"cue": {"re": "다시", "go": "기술이", "wrong": "상당히"}, "amb": ("room", 0.12)}, trans="dissolve")

# pos 183 · k198 — 크기 앞의 벽 세 개: 밤 들판 길 끝에 글 벽(벽돌이 모자람) · 전기 벽(불꽃 울타리) · 힘 벽(붉은 금)이 차례로 솟고, 크기의 빛이 그 앞에서 멈춤
_WALL = dict(x=960, y=640, ww=470, wh=380, gap=570)
put(198, [
    ground(0, hy=640, speed=0.06),
    I("nxg7_walls", 0, a="text", b="power", c="hard", ghost=True, **_WALL, **N),
    word(0.2, "크기 앞의 벽 세 개", 960, 760, size=72, color=LIGHT),
    word("text", "글", 390, 215, size=84, color=LIGHT),
    word("power", "전기", 960, 215, size=84, color=GOLDT),
    word("hard", "힘", 1530, 215, size=84, color=REDT),
], {"cue": {"text": "바닥나는", "power": "끝없이", "hard": "다루기"}, "hook_cue": "text"}, trans="dissolve")

# pos 184 · k199 — 같은 자리(잘라 붙임): 벽 앞에서 금빛 옆길이 갈라져 나가고, 사람들이 그 길로 걸어감
_FORK = [[1120, 900], [1200, 830], [1420, 790], [1660, 750], [1800, 700], [1870, 660], [1960, 645]]
put(199, [
    ground(0, hy=640, speed=0.06),
    I("nxg7_walls", 0, a=-3, b=-3, c=-3, **_WALL, **N),
    still(word(0, "글", 390, 215, size=84, color=LIGHT)),
    still(word(0, "전기", 960, 215, size=84, color=GOLDT)),
    still(word(0, "힘", 1530, 215, size=84, color=REDT)),
    dpath("ppl", [_FORK], draw=1.2, width=6, color=GOLDT),
    I("nxg7_walker", "ppl", x=0, y=0, t0=0.2, pts=_FORK, dur=3.2, n=3, gap=0.15, h0=170, h1=110, y0=900, y1=640, fade=True, **N),
    word("other", "다른 길", 760, 770, size=90, color=GOLDT),
], {"cue": {"ppl": "사람들은", "other": "다른"}, "mus": "breakthrough"}, trans="cut")

# pos 185 · k200 — 수츠케버의 SSI (분필 칠판, 오프닝의 칩 계단 · 붉은 천장 다시): 천장의 문이 빛나고, 분필 사람이 그 문을 지나 '크기 너머'로 올라감
_FIG = [[[1040 + 17 * __import__("math").cos(a / 8 * 6.283), 290 + 17 * __import__("math").sin(a / 8 * 6.283)] for a in range(9)],
        [[1040, 307], [1040, 360]], [[1040, 360], [1024, 398]], [[1040, 360], [1056, 398]],
        [[1040, 322], [1064, 284], [1072, 240]], [[1040, 322], [1016, 348]]]
_ST = [1, 1, 2, 3, 4, 5, 5]
put(200, [
    dpath(0, [[[300, 236], [1120, 236]]], draw=0.5, width=4, color=REDT),
    dpath(0.1, [[[300, 790], [1120, 790]]], draw=0.4, width=3, color=GRAYT),
    *[dicon(round(0.1 + (sum(_ST[:i]) + j) * 0.03, 3), "oa_chip", 380 + i * 110, 742 - j * 78, s=0.4, draw=0.15) for i, n in enumerate(_ST) for j in range(n)],
    dpath(0.7, _FIG, draw=0.5, width=4, color=LIGHT, out="up", odur=0.2),
    dpath("res", [[[1000, 236], [1000, 96], [1100, 96], [1100, 236]], [[1078, 170], [1086, 170]]], draw=0.8, width=5, color=GOLDT,
          glow="res", glowX=1050, glowY=166, glowR=170),
    I("nxg7_walker", "up", x=0, y=0, t0=0, pts=[[1040, 398], [1048, 300], [1052, 236], [1056, 120], [1060, 40]], dur=1.6, n=1, h0=110, h1=90, y0=400, y1=40, fade=True,
      color=LIGHT, **N),
    const("find", 1390, 210, qmark(0.75), draw=1.6),
    label(0.2, "일리야 수츠케버 · SSI (2024.6 창업)", 1450, 370, size=38, color=GRAYT),
    word("res", "'연구의 시대' 회사", 1500, 470, size=70, color=GOLDT),
    label("up", "크기 너머의 무언가", 1500, 580, size=50, color=LIGHT),
], {"cue": {"res": "'연구의", "up": "너머의", "find": "찾고"}}, bg="chalk", trans="dissolve")

# pos 186 · k201 — 르쿤 (실사 크게) + '키우기만 해서는 닿지 않는다': 오른쪽에 LLM 블록 탑이 자라도 별(사람 수준의 AI)은 멀어지고 붉은 틈이 남음
_LC = dict(img="lecun", zoom=(1.9, 2.0), fx=0.17, fy=0.40)
put(201, [
    cine(0, 700, 440, 1180, 880, feather=0.2, grade="saturate(0.3) brightness(0.62) contrast(1.22)", leak=False, **_LC),
    dpath(0.6, [[[430, 300], [330, 170]]], draw=0.3, width=2.5, color=LIGHT),
    label(0.7, "얀 르쿤 (2026 사진)", 330, 130, size=44, color=LIGHT),
    I("nxg7_reach", 0, x=1580, y=800, grow="grow", miss="reach", H=600, nmax=9, **N),
    label("grow", "LLM", 1790, 760, size=46, color=LIGHT),
    label("reach", "사람 수준의 AI", 1580, 110, size=50, color=GOLDT),
    src(0, "Photo: © European Union, 2026 — Nicolas Kovarik, CC BY 4.0"),
], {"cue": {"grow": "키우기만", "reach": "닿을"}, "hook_cue": "reach", "hero": True}, trans="dissolve")

# pos 187 · k202 — 세상을 보고 배우는 AI (우주): 감긴 눈이 뜨이면 눈동자 속 지구가 돌고, '월드'에서 그 지구가 커져 눈을 벗어남 → AMI 랩스
put(202, [
    space(0, seed=83, drift=3, a=0.8, n=320),
    label(0.1, "메타를 떠나", 960, 120, size=48, color=GRAYT, out="world"),
    I("nxg7_eye", 0, x=960, y=450, w=900, h=175, open="see", world="world", wx=-400, wy=-10, wr=270, **N),
    label("see", "세상을 보고 배우는 AI", 960, 760, size=50, color=LIGHT, out="world"),
    word("world", "월드 모델", 1330, 360, size=104, color=GOLDT, dt=0.5),
    word("ami", "AMI 랩스", 1330, 520, size=86, color=LIGHT),
    label("ami", "얀 르쿤 · 파리", 1330, 615, size=46, color=GRAYT, dt=0.3),
], {"cue": {"see": "세상을", "world": "월드", "ami": "AMI"}}, trans="dissolve")

# pos 188 · k204 — 2026.3 유럽 최대 초기 투자 (실사): 우주정거장에서 본 밤의 북서유럽 → 파리에 고리 → '10억'에서 밤의 파리로 잘라 붙이고 금빛 알갱이가 쏟아짐
EU = "사진: NASA (ISS028-E-024360 · iss072e789833) · 보도: 테크.eu (2026.3.10)"
put(204, [
    cine(0, 960, 440, 1920, 880, img="g7_eu_night", zoom=(1.15, 1.3), fx=0.433, fy=0.583, kb=8, feather=0.06, letterbox=True, leak=False,
         grade="brightness(1.15) contrast(1.12) saturate(0.95)", out="usd", odur=0.15),
    I("circle", "eu", x=957, y=440, rx=70, ry=70, color=GOLDT, width=4, out="usd", odur=0.15),
    label("eu", "파리", 1060, 420, size=50, color=LIGHT, out="usd", odur=0.15),
    label(0.2, "2026.3", 300, 120, size=56, color=LIGHT),
    word("big", "유럽에서 가장 큰 초기 투자", 960, 150, size=66, color=LIGHT, out="usd", odur=0.15),
    cine("usd", 960, 440, 1920, 880, img="g7_paris_night", zoom=(1.25, 1.45), fx=0.45, fy=0.45, kb=5, feather=0.06, letterbox=True, fin=0.15, leak=False,
         grade="brightness(1.45) contrast(1.25) saturate(0.85)"),
    rain("usd", 960, 470, w=420, top=520, n=180, speed=0.55),
    word("usd", "10억 3천만 달러", 960, 160, size=96, color=GOLDT, dt=0.2),
    label("usd", "AMI 랩스 · 파리", 960, 780, size=46, color=LIGHT, dt=0.5),
    src(0, EU),
], {"cue": {"eu": "유럽에서", "big": "가장", "usd": "10억"}}, trans="dissolve")

# pos 189 · k205 — 글로 배우는 대신 걸어 다닐 세계 (지니 3): 종이의 글줄이 일어나 선 그물 언덕 땅이 되고, 오솔길로 사람이 걸어 들어감
_TR = dict(x=960, y=470, hz=-245, nz=345)
put(205, [
    I("nxg7_terrain", 0, rise="walk0", path="walk0", walk="walk", wdur=7.5, **_TR, **N),
    label("text", "글", 270, 470, size=56, color=GRAYT, out="walk0"),
    word("genie", "지니 3", 960, 105, size=84, color=LIGHT),
    label("genie", "구글 딥마인드 · 2025.8.5", 960, 185, size=40, color=GRAYT, dt=0.3),
], {"cue": {"text": "글로", "walk0": "직접", "walk": "걸어", "genie": "지니"}, "hook_cue": "genie"}, trans="dissolve")

# pos 190 · k206 — 같은 땅(잘라 붙임): 글로 적은 대로('숲 사이 오솔길') 나무가 길 양쪽에 실시간으로 돋고, 카메라가 그 안으로 걸어 들어감
put(206, [
    I("nxg7_terrain", 0, rise=-5, path=-5, walk=0, w0=0.36, wdur=7.5, trees="real", **_TR, **N),
    I("text", 0.1, s="“숲 사이 오솔길”", x=960, y=130, size=64, font="hand", color=GOLDT, enter="type", cps=9, depth=0),
], {"cue": {"real": "실시간으로", "roam": "돌아다닐"}, "cam": [("roam", 960, 470, 1.4, 1.6)]}, trans="cut")

# pos 191 · k207 — AGI 로 가는 디딤돌 (우주 + 어두운 물): 첫 돌 위의 작은 세계(월드 모델)에서 돌이 차례로 켜지며 빛이 지평선의 AGI 로 건너뜀
put(207, [
    space(0, seed=89, drift=2, a=0.7, n=260),
    I("nxg7_stones", 0, x=960, y=470, step="step", agi="agi", hz=-235, K=520, sw=300, sx=300, **N),
    label(0.2, "“a key stepping stone on the path to AGI”", 960, 95, size=44, color=GRAYT),
    word("agi", "AGI", 1130, 255, size=70, color=GOLDT),
    label(0.6, "월드 모델", 1210, 735, size=50, color=LIGHT),
    src(0, "구글 딥마인드 블로그 (2025.8.5)"),
], {"cue": {"agi": "AGI로", "step": "디딤돌이라고"}}, trans="dissolve")

# pos 192 · k208 — 하사비스 (실사 화면 가득) + 실사 위: 스케일링 손잡이를 끝까지 밀고, 붉은 천장에 돌파구 둘이 뚫림
put(208, [
    cine(0, 960, 440, 1920, 880, img="no10", zoom=(1.7, 1.8), fx=0.33, fy=0.31, kb=7, feather=0.06, letterbox=True),
    I("shade", 0, side="right", a=0.85, span=0.48),
    I("circle", 0.6, x=735, y=402, rx=125, ry=150, color=REDT, width=5),
    dpath(0.8, [[[660, 262], [560, 160]]], draw=0.3, width=2.5, color=LIGHT),
    label(0.8, "데미스 하사비스 · 구글 딥마인드 CEO", 560, 125, size=42, color=LIGHT),
    label(1.0, "2023.5 영국 총리 관저", 300, 790, size=40, color=CAP),
    I("nxg7_gauge", 0, x=1600, y=760, max="max", brk="brk", h=360, cw=400, **N),
    label("max", "스케일링 최대로", 1600, 820 - 10, size=50, color=LIGHT),
    label("brk", "큰 돌파구 한두 개", 1600, 120, size=56, color=REDT, dt=0.3),
    src(0, "Photo: Simon Walker / No 10 Downing Street, CC BY 2.0 · 보도: 비즈니스 인사이더 (2025.12)"),
], {"cue": {"max": "스케일링은", "brk": "돌파구가"}, "hero": True}, trans="dissolve")

# pos 193 · k209 — 크기는 전부인가, 일부인가 (분필 칠판): 누구도 버리지 않는 금빛 조각 '크기' → 갈림 선 → 판을 다 채운 조각 / 네 조각 중 하나
put(209, [
    I("nxg7_puzzle", 0, x=960, y=420, split="cut", all="all", part="part", fw=540, fh=400, gx=390, **N),
    label("none", "누구도 크기를 버리자고 하지 않는다", 960, 120, size=50, color=LIGHT, out="cut"),
    word("all", "전부인가", 570, 730, size=90, color=LIGHT),
    word("part", "일부인가", 1350, 730, size=90, color=GOLDT),
], {"cue": {"none": "누구도", "cut": "갈리는", "all": "전부", "part": "일부"}, "hook_cue": "all"}, bg="chalk", trans="dissolve")

# pos 194 · k210 — 오픈AI도 다른 길 (청사진): 갈림길의 두 빛 → '진짜 자동 AI 연구자' → 빛이 나선으로 돌며 고리마다 연구 쪽지를 남기고 빨라져 붉은 벽을 뚫음
_F2A = [[380, 830], [380, 700], [380, 500]]
_F2B = [[380, 830], [380, 740], [480, 660], [660, 560], [760, 480]]
put(210, [
    I("nxg7_walls", 0, x=380, y=470, a=0.2, b=0.35, c=0.5, ww=110, wh=90, gap=130, **N),
    dpath(0, [_F2A], draw=0.6, width=6, color=GRAYT),
    dpath(0.2, [_F2B], draw=0.8, width=6, color=GOLDT),
    I("nxg7_walker", 0.3, x=0, y=0, t0=0, pts=_F2A, dur=2.4, h0=150, h1=95, y0=830, y1=480, stay=True, color=LIGHT, **N),
    I("nxg7_walker", 0.3, x=0, y=0, t0=0.2, pts=_F2B, dur=2.4, h0=150, h1=95, y0=830, y1=480, stay=True, color=GOLDT, **N),
    label(0.2, "오픈AI", 230, 660, size=48, color=LIGHT),
    label("goal", "2028.3 목표", 520, 190, size=50, color=GRAYT),
    word("auto", "진짜 자동 AI 연구자", 520, 300, size=64, color=GOLDT),
    I("nxg7_spiral", 0, x=1290, y=470, start="auto", fast="fast", wall="wall", brk="find", rx=240, ry=60, y0=270, wy=-300, ww=760, nl=3.4, **N),
    label("ai", "AI가 AI 연구를", 1660, 770, size=48, color=LIGHT),
    label("wall", "크기의 벽", 1530, 115, size=50, color=REDT),
], {"cue": {"goal": "2028년", "auto": "자동", "ai": "AI가", "wall": "벽을", "fast": "빨리", "find": "찾을"}}, bg="blueprint", trans="dissolve")

# pos 195 · k211 — 돈이 가는 곳 = 아직 크기: 칩 1 → 10 → (다시 10배) 100 자리가 금빛으로 차오름 → 그 10배가 돌아가는 애빌린(위성 타임랩스, 화면 가득)
put(211, [
    I("nxg7_blocks", 0, x=960, y=790, next="next", fill="next", cs=50, x1=-700, x2=-490, x3=140, **N),
    label(0.4, "×10", 365, 690, size=50, color=GRAYT),
    label("next", "×10", 630, 690, size=50, color=GRAYT),
    flow("big", 260, 110, 1100, 230, n=90, speed=0.45, bend=0.18, w=26),
    label("money", "돈이 가는 곳", 400, 150, size=50, color=GOLDT),
    word("next", "다시 10배", 1630, 300, size=78, color=REDT),
    cine("tex", 960, 440, 1920, 880, clip="s2_late", zoom=(1.0, 1.08), feather=0.08, letterbox=True, fin=1.0, grade=SATG),
    label("tex", "텍사스 애빌린 · 2025.9 → 2026.10 위성", 560, 120, size=42, color=LIGHT, dt=0.8),
    src("tex", SAT),
], {"cue": {"money": "돈이", "big": "크게", "next": "다음", "tex": "애빌린에서"}, "hook": True, "hook_cue": "next", "amb": ("wind", 0.12)},
    trans="dissolve")

# pos 196 · k215 — 그래픽카드 두 장 → 1.2GW 들판 → 1,868조 원의 약속: 카메라가 믿음의 금빛 실을 따라 오른쪽으로 흘러감 (분필 그래픽카드 · 애빌린 땅 · 스타게이트 문 다시)
_B8L = [(u, v, 70, 56, 62, -3, True, False) for u, v in _UV8]
put(215, [
    I("nxg7_sketch", 0, x=1060, y=330, img="gtx580", w=760, h=494, zoom=(1.0, 1.03), dur=1.2, boost=3, **N),
    I("nxg7_sketch", 0.35, x=880, y=520, img="gtx580", w=760, h=494, zoom=(1.0, 1.03), dur=1.2, boost=3, **N),
    label(0.4, "게임용 그래픽카드 두 장 · 2012", 960, 800, size=44, color=CAP, out="gw"),
    dpath(1.6, [[[1260, 520], [1700, 470], [2100, 440], [2400, 430]]], draw=1.4, width=4, color=GOLDT),
    plane(0, 2900, 440, "naip22", w=900, h=790, lay="0.0", ldur=0.01, blocks=_B8L, grade="saturate(0.9) brightness(0.92) contrast(1.12)", **_PL),
    num("gw", 1.2, 2900, 140, size=110, color=GOLDT, dec=1, suf="GW", v0=0, roll=0.8, dt=1.2, out="fall"),
    label("gw", "애빌린 · 2022 항공사진 위 건물 여덟 동", 2900, 800, size=40, color=CAP, dt=1.3, out="fall"),
    dpath("gw", [[[3380, 430], [3800, 460], [4300, 520], [4600, 600]]], draw=2.2, width=4, color=GOLDT, dt=0.8),
    gate("fall", 4800, 720, w=360, h=500, draw=2.2, comet=True, racks=True),
    num("won", 1868, 4800, 140, size=120, color=GOLDT, suf="조 원", v0=667, roll=1.2, dt=0.3),
    label("won", "2025년 가을의 약속", 4800, 800, size=50, color=LIGHT, dt=0.8),
    src(0, "Photo: Fritzchens Fritz (GTX 580), CC0", out="gw"),
    src("gw", NAIP, out="fall"),
], {"cue": {"gw": "1.2기가와트의", "fall": "가을에는", "won": "1,868조"},
    "cam": [("gw", 2900, 440, 1.0, 1.4), ("fall", 4800, 440, 1.0, 1.4)]}, trans="dissolve")

# pos 197 · k216 — 크기 · 전기 · 믿음 (분필 칠판, 오프닝의 저울 다시): 왼쪽 위 직선이 그려지고 그 끝에 값표, 저울에 칩·번개가 오르고 받침점 '믿음'이 빛나다 떨림
put(216, [
    dpath(0, [[[200, 90], [200, 330], [640, 330]]], draw=0.6, width=2.5, color=GRAYT),
    dpath("line", [[[220, 318], [600, 110]]], draw=0.8, width=6, color=GOLDT),
    label("line", "직선", 420, 380, size=50, color=GOLDT),
    dpath("price", [[[600, 110], [660, 150]], [[660, 120], [800, 120], [800, 200], [660, 200], [636, 160], [660, 120]]], draw=0.8, width=4, color=LIGHT),
    I("text", "price", s="값", x=735, y=180, size=50, font="serif", color=LIGHT, dt=0.6),
    scale(0, 1100, 300, a="size", b="elec", c="faith", crack="pay", cdt=0.4, bl=380),
], {"cue": {"size": "크기는", "line": "직선을", "elec": "전기는", "price": "값을", "faith": "믿음이", "pay": "치를지"}, "hook_cue": "size"},
    bg="chalk", trans="dissolve")

# pos 198 · k217 — 열린 질문 (우주 + 밤 들판, 참여 유도 없음): 지평선의 빛(사람 수준의 AI)으로 가는 두 길 — 불 켜진 건물 들판 / 아무도 모르는 물음표 별자리
put(217, [
    ground(0, hy=430, speed=0.05, a=0.8),
    orb(0, x=960, y=380, r=58),
    label(0.3, "사람 수준의 AI", 960, 255, size=56, color=LIGHT),
    dpath(0.2, [[[960, 860], [960, 470]]], draw=2.0, width=6, color=LIGHT),                        # 길은 하나 (양자택일 그림 없음, 3차 평가 반영)
    I("nxg7_bldgs", "a", x=700, y=640, lit=0.5, n=4, bw=110, bh=84, dep=30, **N),
    word("a", "다음 10배의 들판", 560, 770, size=60, color=LIGHT, dt=0.4),
    const("q", 1200, 560, qmark(1.25), draw=1.4),
], {"cue": {"a": "다음", "q": "정말"}, "mus": "stop", "hook_cue": "a", "cam": [(0.3, 960, 430, 1.08, 6.0)]}, trans="dissolve")

# pos 199 · k218 — 결말 = 첫머리 (오프닝 1과 같은 몸짓): 밤 들판 위에 애빌린 항공사진이 원근으로 누워 땅이 됨, '덤불과 흙길뿐'
put(218, [
    space(0, seed=7, drift=3, a=0.6, n=300),
    ground(0, hy=560, speed=0.05, a=0.6),
    plane(0, 760, 440, "naip22", w=900, h=790, lay="tx", ldur=2.4, grade="saturate(0.9) brightness(0.92) contrast(1.12)", **_PL),
    label(0.2, "애빌린 · 2022 항공사진", 760, 820, size=40, color=CAP, out="tx"),
    label(0.1, "2024.1", 1580, 120, size=56, color=GRAYT),
    word("tx", "텍사스 애빌린", 1580, 230, size=72, color=LIGHT),
    label("bush", "덤불과 흙길뿐이던 들판", 1580, 330, size=48, color=GRAYT),
    src(0, NAIP),
], {"cue": {"tx": "텍사스", "bush": "덤불과"}, "mus": "wonder", "amb": ("wind", 0.14)}, trans="black")

# pos 200 · k219 — 같은 들판(잘라 붙임): 하늘의 휴대폰이 '오늘 저녁 메뉴는'을 치고, 그 빛이 땅으로 흘러 건물 여덟 동이 솟아 불이 켜짐 → 다음 낱말 자리는 '?'
_B8R = [(u, v, 70, 56, 62, "land", True, False) for u, v in _UV8]
put(219, [
    space(0, seed=7, drift=3, a=0.6, n=300),
    ground(0, hy=560, speed=0.05, a=0.6),
    plane(0, 760, 440, "naip22", w=900, h=790, lay="0.0", ldur=0.01, blocks=_B8R, litStep=0.22, grade="saturate(0.9) brightness(0.92) contrast(1.12)", **_PL),
    nphone(0, 1560, 420, chips=(("?", "next"), ("?", "next"), ("?", "next")), typeT=0.1, w=300, size=30),
    flow("land", 1420, 470, 880, 330, n=70, speed=0.45, bend=-0.15, w=22),
    src(0, NAIP),
], {"cue": {"land": "바꿨습니다.", "next": "무엇을"}}, trans="cut")

# pos 201 · k220 — 다음 편 (그 들판의 건물 창 속으로 빨려 들어감): 이 모든 계산을 떠받치는 칩 — 칩 속 배선이 도시의 길처럼 가운데부터 불이 켜짐
put(220, [
    space(0, seed=83, drift=4, a=0.6),
    I("nxg7_die", 0, x=600, y=440, lit="chip", size=500, **N),
    label(0.1, "다음 편", 1360, 200, size=56, color=GRAYT),
    label(0.4, "젠슨 황의 가속 컴퓨팅에서 시작된", 1360, 340, size=50, color=LIGHT),
    word(0.9, "엔비디아의 AI 전략,", 1360, 470, size=80, color=GOLDT),
    word(1.3, "CUDA", 1360, 600, size=100, color=GOLDT),
    label("money", "오픈AI에 투자하고, 칩을 파는 회사", 1360, 730, size=40, color=GRAYT),
], {"cue": {"chip": "칩을", "money": "투자하고,"}}, trans="zoom", zoomAt=[830, 510])

_WANT = {191, 192, 193, 159, 194, 195, 196, 197, 198, 199, 200, 201, 202, 204, 205, 206, 207, 208, 209, 210, 211, 215, 216, 217, 218, 219, 220}
assert set(VIS) == _WANT, (sorted(_WANT - set(VIS)), sorted(set(VIS) - _WANT))
