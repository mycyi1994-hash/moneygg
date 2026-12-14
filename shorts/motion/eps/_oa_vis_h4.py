"""오픈AI 편 대본 v2.1 화면 h4 — 6장 '그런데'(반전, 75%)부터 결말까지 (k171 ~ k220). 2026-11-11.
견본 = _oa_vis_mj.py · 안내 = scratchpad/p2/brief_v2vis.md · 공통 조각 = _oa_nx.py · 이 구간 맞춤 조각 = web/scenes/paper_noir_h4.js (nxh4_…).
옛 화면(_oa_vis_g6.py · g7.py · g5.py)의 맞춤 조각(nxg6_ · nxg7_ · nxg5_ · nxg1_)은 이름 그대로 불러 씀 (JS 는 고치지 않음).
여기서 정의한 k 가 옛 파일보다 우선. 사실·숫자·날짜는 자막·화면 메모·사실표(scratchpad/openai/facts.csv)와 같게.

흐름 (바탕을 돌려 씀: 우주 · 분필 칠판 · 청사진 · 실사)
  171 장 표지 → 수츠케버 사진 위 빛 한 줄기, 믿던 직선이 꺾임 · 172 뉴립스 분필 무대: 2014년 발표 판이 다시 뜨고 → '틀림없이 끝날 것'
  173 글 → 신경망 → 다음 낱말 · 카플란 직선 → 계산(계속) vs 데이터(평평) · 175 밤 지구 '인터넷은 하나뿐' → 펌프잭 '화석 연료'
  180 손잡이 셋 중 '글의 양'이 멈춤 → 첫 번째 벽 · 418 합성 데이터: 기계가 쓴 책 더미와 되돌아가는 고리, 그 위 안개와 물음표
  181·183 시간 띠(연구 → 규모 → 다시 연구) → 천장의 문 너머 실제 '아주 큰 컴퓨터' · 412 미국 지도 핀 넷에 같은 낱말 '스케일링'
  187 골목 지도 위 자전거 · 188 사람 10억 낱말 vs 의회도서관 서고 3,000억 토큰 · 302 자판 ≠ 냉장고
  190 두 번째 벽 → 상원 실사 + '전자는 전자일 뿐' · 194 전기 100칸 → NASA 밤 불빛 위 발전기·송전탑 · 159 텍사스 송전선 사진 → 고른 물결
  195 크기의 그늘 → 맡은 범위(점선 상자)를 미는 모델 · 199 커질수록 버티기 어려움 → 세 벽 앞에서 갈라지는 길
  425 감긴 눈이 세상을 봄 → 공이 떨어지는 걸 여러 번 보는 아기 · 205 글이 땅이 되고(지니 3) → 디딤돌 · 426 '눈 덮인 산길' 입력 → 선 그림이 사진으로 → 걸어 들어감
  163 해 지는 거대 모델 탑 → 백악관 실사가 스타게이트 문으로 · 167 블로그 → 1/10 동전 계단 → 계산 상자 '학습 | 사용'
  429 애빌린 들판 위 두 셈법의 저울 · 217 들판의 불빛과 먼 작은 불빛들, 물음표 별자리 · 218·219 첫 장면의 위성 빈 들판 → 2026 위성
"""
from ._kit import I
from ._oa import V, num
from ._oa_nx import cine, const, dicon, dpath, flow, ground, mline, net, orb, plane, qmark, space, trace
from ._oa_nx import phone as nphone
from ._oa_vis_mj import label, src, word

LIGHT, GOLDT, REDT, GRAYT = "#f3efe6", "#e8c75a", "#d0655b", "#a7a296"
CAP = "#bdb6a6"                    # 사진·영상 아래 이름표
TEALT = "#a9cde2"
JUR = "Photo: Steve Jurvetson, CC BY 2.0"
ORNL = "Photo: Oak Ridge National Laboratory, CC BY 2.0"
SEN25 = "영상: 미국 상원 상무위원회 (2025.5.8) · 기록 S. Hrg. 119-143"
WH = "영상: The White House (2025.1.21)"
NASA_BM = "NASA Earth Observatory (Black Marble 2012)"
HIGHS = "Photo: Carol M. Highsmith, Library of Congress (퍼블릭 도메인)"
SAT = "Contains modified Copernicus Sentinel data 2024–2026"
NAIP = "항공사진: USDA NAIP 2022 (퍼블릭 도메인)"
ILYA = {"img": "sutskever", "fx": 0.596, "fy": 0.626}     # 2014 스탠퍼드 패널 사진에서 수츠케버 얼굴 (원본 비율 좌표)
SATG = "saturate(0.85) brightness(1.08) contrast(1.08)"

VIS = {}


def put(k, items, kw=None, **vk):
    VIS[k] = {"vis": V(items, **vk), "kw": kw or {}}


def N(kind, t=0, **kw):
    """이 구간 맞춤 조각 (paper_noir_h4.js 의 nxh4_<kind>)."""
    return I(f"nxh4_{kind}", t, **{"in": "none", **kw})


def G(typ, t=0, **kw):
    """다른 구간의 맞춤 조각을 이름 그대로 (nxg6_stage 등). JS 는 고치지 않음."""
    return I(typ, t, **{"in": "none", **kw})


def still(it):
    """잘라 붙인(cut) 같은 장면: 등장 효과 없이 처음부터 그대로."""
    return {**it, "in": "none"}


# ===================================================================================== 171 — 6장 표지 '그런데' → 수츠케버 (빛 한 줄기) · 믿던 직선이 꺾임
# (우주) '그런데'가 크게 → '직선을'에서 금빛 직선이 왼쪽에 그어지고 → '수츠케버는'에서 오른쪽에 그의 사진, 위에서 빛 한 줄기 → '다른'에서 직선 끝이 붉게 꺾임
_L0, _LM, _LE = (170, 800), (600, 470), (760, 347)
put(171, [
    space(0, seed=71, drift=3, a=0.7, n=320),
    label(0.1, "6장", 960, 250, size=60, color=GRAYT, out="who", odur=0.5),
    word(0.15, "그런데", 960, 420, size=150, color=LIGHT, out="who", odur=0.5),
    dpath("line", [[list(_L0), list(_LM)]], draw=1.0, width=6, color=GOLDT),
    mline("line", [list(_LM), list(_LE)], [list(_LM), list(_LE)], dur=0.1, dt=1.0, c0=GOLDT, c1=GOLDT, w0=6, w1=6, out="bend", odur=0.2),
    mline("bend", [list(_LM), list(_LE)], [list(_LM), [800, 505]], dur=1.1, c0=GOLDT, c1=REDT, w0=6, w1=6),
    label("line", "믿어 온 직선", 300, 560, size=40, color=GOLDT, dt=0.8, out="bend"),
    word("bend", "다른 답", 430, 330, size=84, color=REDT, dt=0.4),
    cine("who", 1340, 440, 980, 880, zoom=(2.2, 2.35), feather=0.2, fin=0.9, grade="saturate(0.55) brightness(0.8) contrast(1.15)", **ILYA),
    N("beam", "who", x=1350, y=860, h=900, w0=70, w1=560, dx=150, at=0.4, dur=1.6),
    label("who", "일리야 수츠케버 (2014년 사진)", 1340, 805, size=40, color=CAP, dt=0.8),
    src("who", JUR),
], {"cue": {"line": "직선을", "who": "수츠케버는", "bend": "다른"}, "hook_cue": "who", "hero": True}, trans="black")

# ===================================================================================== 172 — 뉴립스 2024.12: 2014년 발표 판이 다시 화면에 → '사전학습은 틀림없이 끝날 것'
# 분필 큰 강연장(관객 줄 · 큰 화면 · 연사에게 떨어지는 조명) → '다시'에서 카메라가 큰 화면으로 다가가고 2장(k406)의 그 분필 판이 그대로 떠오름
# (h2 의 nxh2_slide 를 done=True 로 다시 띄움: [큰 데이터] + [아주 큰 신경망] → [성공 · 보장]) → '우리가'에서 그 판이 지워지고 같은 화면에 그의 말
put(172, [
    G("nxg6_stage", 0, x=960, y=330, sw=1160, sh=560, stageY=330, podX=-700, spot="up", say="re", rows=2, aud="stage"),
    label(0.2, "2024.12 · 뉴립스", 960, 300, size=60, color=LIGHT, out="re"),
    label("stage", "세계 최대 AI 학회의 무대", 960, 385, size=40, color=GRAYT, out="re"),
    label("up", "일리야 수츠케버", 260, 712, size=38, color=CAP, dt=0.5, out="re"),
    G("nxh2_slide", "re", x=960, y=330, w=1100, h=600, done=True, sc=0.9, fin=0.8, out="ko", odur=0.6),
    word("ko", "우리가 아는 사전학습은", 960, 240, size=60, color=LIGHT),
    word("sure", "틀림없이 끝날 것", 960, 370, size=96, color=REDT),
    label("sure", "“Pre-training as we know it will unquestionably end.”", 960, 470, size=32, color=GRAYT, dt=0.6),
    label("ko", "2024.12.13 · 뉴립스", 1330, 100, size=36, color=GRAYT, dt=0.3),
], {"cue": {"stage": "뉴립스의", "up": "수츠케버는", "re": "다시", "ko": "우리가", "sure": "틀림없이"}, "hero": True,
    "cam": [(0.0, 960, 470, 0.94, 0.05), ("up", 900, 440, 1.0, 1.4), ("re", 960, 340, 1.1, 1.5)]}, trans="dissolve")

# ===================================================================================== 173 — 사전학습 = 인터넷의 글로 다음 낱말 맞히기 · 카플란 직선 · 계산(계속) vs 데이터(평평)
# (우주) 글 조각이 신경망으로 빨려 들고 '다음'에서 낱말 하나가 금빛 → '카플란'에서 오른쪽 아래 작은 판에 그 직선
# → '문제는'에서 다 지워지고 두 선: '계산은' 금빛 선이 계속 오르고, '데이터는' 미색 선이 붉은 천장에 눌려 평평해짐
_O1 = dict(out="prob", odur=0.6)
_AX = [[[300, 180], [300, 760], [1560, 760]]]
put(173, [
    space(0, seed=47, drift=4, a=0.8),
    word(0.1, "사전학습", 960, 120, size=90, color=GOLDT, **_O1),
    G("nxg6_text", "web", x=850, y=470, src=[-780, -330, -260, 330], n=120, speed=0.24, **_O1),
    net(0.2, x=1060, y=470, w=420, h=360, layers=(4, 6, 6, 3), grow=1.4, **_O1),
    flow("next", 1280, 470, 1410, 470, n=24, speed=0.5, bend=0.0, w=10, **_O1),
    label("next", "오늘 저녁 메뉴는", 1610, 420, size=46, color=LIGHT, **_O1),
    word("guess", "김치찌개", 1610, 540, size=72, color=GOLDT, **_O1),
    dpath("kap", [[[1290, 650], [1290, 810], [1780, 810]]], draw=0.5, width=2, color="#8e8a82", **_O1),
    dpath("kap", [[[1310, 795], [1760, 665]]], draw=0.9, width=5, color=GOLDT, dt=0.3, **_O1),
    label("kap", "카플란 팀의 직선 (2020)", 1535, 625, size=36, color=GOLDT, dt=0.5, **_O1),
    # 두 선
    dpath("prob", _AX, draw=0.8, width=2.5, color="#8e8a82", dt=0.3),
    label("prob", "시간 →", 1480, 800, size=36, color=GRAYT, dt=0.6),
    dpath("comp", [[[320, 740], [700, 610], [1080, 420], [1500, 180]]], draw=1.2, width=7, color=GOLDT),
    word("comp", "계산", 1640, 200, size=70, color=GOLDT, dt=0.8),
    dpath("not", [[[300, 470], [1560, 470]]], draw=0.6, width=4, color=REDT),
    dpath("data", [[[320, 720], [640, 620], [900, 520], [1060, 488], [1260, 482], [1500, 482]]], draw=1.4, width=6, color=LIGHT),
    word("data", "데이터", 1660, 500, size=64, color=LIGHT, dt=1.0),
    label("not", "공개된 글의 양", 520, 430, size=40, color=REDT, dt=0.3),
], {"cue": {"web": "인터넷의", "next": "다음", "guess": "맞히게", "kap": "카플란", "prob": "문제는", "comp": "계산은", "data": "데이터는", "not": "그렇지"},
    "hook_cue": "comp"}, trans="zoom", zoomAt=[960, 330])

# ===================================================================================== 175 — 데이터의 정점 · 인터넷은 하나뿐 → AI의 화석 연료
# (우주 · NASA 밤 지구) 불빛에 바짝 다가간 데서 → '인터넷은'에서 물러나 지구 하나 → '화석'에서 왼쪽 글이 지워지고 텍사스 펌프잭 사진이 분필 선 그림으로 굳음
put(175, [
    space(0, seed=53, drift=2, a=0.9),
    cine(0, 1180, 440, 820, 820, img="g6_earth", zoom=(1.0, 1.0), feather=0.07, leak=False, grade="brightness(1.12) contrast(1.3) saturate(1.05)"),
    label(0.2, "수츠케버 · 뉴립스 2024.12", 960, 90, size=42, color=LIGHT, depth=0, z=6, out="one"),
    word("peak", "데이터의 정점", 960, 210, size=80, color=GOLDT, depth=0, z=6, out="one"),
    word("one", "인터넷은", 400, 380, size=96, color=LIGHT, dt=1.0, out="fossil", odur=0.5),
    word("one", "하나뿐이다", 400, 510, size=96, color=GOLDT, dt=1.3, out="fossil", odur=0.5),
    label("one", "“There's only one internet.”", 400, 610, size=38, color=GRAYT, dt=1.8, out="fossil", odur=0.5),
    trace("fossil", 420, 470, 700, 560, img="g6_pump", at=0.9, dur=1.3, zoom=(1.0, 1.06), fx=0.5, fy=0.42),
    word("fossil", "AI의 화석 연료", 420, 135, size=76, color=GOLDT, dt=0.4),
    label("fossil", "텍사스 러널스 카운티 · 2014년 사진", 420, 790, size=36, color=CAP, dt=0.6),
    src(0, NASA_BM, out="fossil"),
    src("fossil", HIGHS),
], {"cue": {"peak": "정점에", "one": "인터넷은", "fossil": "화석"}, "hook_cue": "one",
    "cam": [(0.0, 1308, 320, 2.7, 0.05), ("peak", 1290, 330, 2.3, 1.4), ("one", 960, 440, 1.0, 1.7)]}, trans="dissolve")

# ===================================================================================== 180 — 손잡이 셋 중 '글의 양'이 멈춤 → 직선 앞의 첫 번째 벽
# (분필 칠판) 손잡이 셋이 나타나 '크기를'에서 크기가 돌고 '글도'·'함께'에서 둘이 띠로 이어져 돎 → '바닥나면'에서 책장이 비고 '멈춥니다'에서 가운데가 붉게 걸림
# → '이것이'에서 손잡이가 사라지고 벽돌 벽이 솟음, '첫'에서 팻말 '첫 번째 벽', 위에 '글'
_KN = dict(x=960, y=390, gap=440, r=110)
_KO = dict(out="wall", odur=0.6)
put(180, [
    label(0.1, "친칠라 · 딥마인드 (2022)", 960, 70, size=44, color=GRAYT, **_KO),
    *[word(0.3 + i * 0.2, s, 520 + i * 440, 220, size=60, color=LIGHT, **_KO) for i, s in enumerate(("크기", "글의 양", "계산"))],
    G("nxg6_knobs", 0, fresh=True, spin=[[0, "size", 1.3, 1.2], [0, "both", 0.8, 1.4], [1, "both", 1.3, 1.4], [0, "stop", 0.7, 1.2], [2, "stop", 0.9, 1.3]],
      link="text", jam="stop", shelf="end", **_KN, **_KO),
    net(0.6, x=520, y=665, w=200, h=110, layers=(3, 4, 3), grow=0.9, **_KO),
    dicon(0.8, "oa_chip", 1400, 665, s=0.6, draw=0.6, **_KO),
    word("stop", "한계", 960, 790, size=70, color=REDT, dt=0.2, **_KO),
    G("nxg6_wall", "wall", x=960, y=800, w=1400, h=290, bw=104, bh=48, rise=0, rdur=1.0, sign=[560, 120, "first"]),
    word("first", "첫 번째 벽", 960, 655, size=80, color=REDT),
    word("wall", "글", 960, 330, size=120, color=GOLDT, dt=0.6),
    label("wall", "직선 앞", 960, 200, size=44, color=GRAYT, dt=0.9),
], {"cue": {"size": "크기를", "text": "글도", "both": "함께", "end": "바닥나면", "stop": "멈춥니다.", "wall": "이것이", "first": "첫"}, "hook_cue": "stop"},
    bg="chalk", trans="dissolve")

# ===================================================================================== 418 — 합성 데이터: AI가 쓴 글로 다시 AI를 가르침 · 사람 책은 줄고 기계 책은 쌓이지만, 그 위는 안개
# (우주) 가운데 신경망 → '만든'에서 푸른 책이 날아가 오른쪽에 쌓이고 '가르치는'에서 그 책이 아래 호를 따라 신경망으로 되돌아감
# → '바닥나도'에서 왼쪽 사람 책 더미가 줄고 '늘릴'에서 기계 책이 더 빨리 쌓임 → '얼마나'에서 그 위가 안개, 물음표 별자리
put(418, [
    space(0, seed=88, drift=2, a=0.55, n=240),
    word(0.1, "합성 데이터", 960, 105, size=84, color=GOLDT),
    net(0.2, x=960, y=360, w=360, h=230, layers=(3, 5, 5, 3), grow=1.2),
    label(0.6, "AI", 960, 515, size=44, color=LIGHT),
    N("synth", 0, x=960, y=760, hx=-600, mx=560, nx=0, ny=-400, n0=11, nmax=14, loop="made", back="teach", drain="out", grow="more", fog="far"),
    label("made", "AI가 쓴 글", 1520, 820, size=46, color=TEALT, dt=0.6),
    label("human", "사람이 쓴 글", 360, 820, size=46, color=LIGHT),
    label("more", "공부거리를 늘린다는 기대", 1480, 205, size=40, color=TEALT, out="far", odur=0.5),
    const("far", 1520, 270, qmark(0.95), draw=1.4),
    label("far", "얼마나 멀리 갈지", 1240, 215, size=44, color=LIGHT, dt=0.8),
], {"cue": {"made": "만든", "teach": "가르치는", "human": "사람이", "out": "바닥나도", "more": "늘릴", "far": "얼마나"}}, trans="dissolve")

# ===================================================================================== 181·183 — 연구의 시대 → 규모의 시대 → 다시 연구의 시대, 아주 큰 컴퓨터와 함께
# (분필 칠판) 수츠케버 사진이 '지난'에서 분필 선 그림으로 바뀌고 아래에 시간 띠 → '나눴습니다'에서 붉게 잘려 셋
# → '연구의'에서 첫 칸 위로 전구들, '규모의'에서 둘째 칸 위로 칩 계단이 솟아 붉은 천장에 막힘
# → (183) '다시'에서 꼭대기 분필 사람이 천장에 문을 그려 빛이 쏟아짐 → '다만'에서 카메라가 문으로 다가가 → '아주'에서 문 너머 실제 '아주 큰 컴퓨터'(오크리지 프런티어)
_ERA = dict(x=210, y=700, w=1500, years=[["2012", 0], ["2020", 750], ["2025", 1219]], cutX=[750, 1219], ceilY=-480, slot="era")
_EO = dict(out="y12", odur=0.6)
put(181, [
    trace(0, 960, 330, 900, 520, img="sutskever", at="time", dur=1.4, zoom=(2.1, 2.2), fx=ILYA["fx"], fy=ILYA["fy"], out="res", odur=0.6),
    I("circle", 0.6, x=960, y=330, rx=66, ry=82, color=REDT, width=5, out="time"),
    label(0.2, "2025.11.25 · 인터뷰", 960, 60, size=40, color=GRAYT, **_EO),
    label("who", "일리야 수츠케버 · 2014년 사진", 960, 630, size=38, color=CAP, **_EO),
    G("nxg6_era", 0, line="time", cut="split", bulbs="res", chips="scale", **_ERA),
    word("res", "연구의 시대", 585, 300, size=64, color=GOLDT),
    word("scale", "규모의 시대", 1180, 150, size=60, color=LIGHT),
    src(0, JUR, **_EO),
], {"cue": {"who": "수츠케버는", "time": "지난", "split": "나눴습니다.", "y12": "2012년부터", "res": "연구의", "scale": "규모의"},
    "hero": True, "hook_cue": "res"}, group="h4_era", bg="chalk", trans="dissolve")

put(183, [
    G("nxg6_era", 0, pre=4, door="back", lit="lit", out="big", odur=0.7, **_ERA),
    word("back", "다시", 1640, 300, size=56, color=GOLDT, dt=0.5, out="big"),
    word("back", "연구의 시대", 1640, 380, size=56, color=GOLDT, dt=0.8, out="big"),
    cine("big", 960, 440, 1920, 880, img="frontier", zoom=(1.0, 1.25), kb=7, fx=0.5, fy=0.58, feather=0.06, letterbox=True, fin=0.7, depth=0,
         grade="saturate(0.6) brightness(0.95) contrast(1.15)"),
    I("shade", "big", side="bottom", a=0.85, span=0.36),
    label("big", "수츠케버 · 2025.11.25 인터뷰", 420, 115, size=40, color=LIGHT, depth=0, dt=0.4),
    word("big", "“아주 큰 컴퓨터와 함께”", 960, 735, size=74, color=GOLDT, depth=0, dt=0.5),
    label("big", "“…just with big computers.”", 960, 815, size=34, color="#d9d3c4", depth=0, dt=0.9),
    src("big", ORNL),
], {"cue": {"back": "다시", "lit": "돌아왔다고", "dama": "다만", "big": "아주"},
}, group="h4_era", bg="chalk")

# ===================================================================================== 184 — '스케일링'은 낱말 하나, 그러나 무엇을 해야 할지 알려 주는 강력한 낱말 (옛 g6 화면 + 낱말이 처음부터, 인용)
# (밤 들판) '스케일링이'에서 작은 분필 낱말 하나 → '사람들에게'에서 들판에 작은 불빛(사람)들이 서성이고 → '알려'에서 낱말이 금빛 등대가 되어 모두 그쪽으로 → '강력한'에서 커짐
put(184, [
    space(0, seed=61, drift=3, a=0.6, n=300),
    ground(0, hy=520, speed=0.04),
    label(0.2, "같은 인터뷰 · 2025.11.25", 960, 100, size=42, color=GRAYT),
    G("nxg6_beacon", 0, x=960, y=400, hy=520, s="스케일링", s0=60, s1=150, show="sc", ppl="said", tell="tell", pow="pow", n=230),
    label("one", "낱말 하나", 960, 480, size=40, color=GRAYT, out="tell"),
    label("one", "“‘Scaling’ is just one word, but it’s such a powerful word”", 960, 185, size=34, color=GRAYT, dt=0.4),
], {"cue": {"sc": "스케일링이", "said": "짚었습니다.", "scal": "스케일링은", "one": "하나일", "ppl": "사람들에게", "tell": "알려", "pow": "강력한"},
    "cam": [(0.0, 960, 250, 1.15, 0.05), ("scal", 960, 440, 1.0, 2.2)]}, trans="dissolve")

# ===================================================================================== 412 — 서로 겨루는 회사들이 같은 것을 짓게 만든 힘 = 같은 낱말
# (우주) 1장의 분필 미국 지도와 핀 넷(오픈AI · 메타 · xAI · 아마존/앤트로픽) → '낱말이었습니다'에서 핀마다 같은 금빛 '스케일링'
# → '가야'에서 핀마다 같은 방향(북동쪽)의 금빛 화살표
_US = {"lon0": -96.5, "lat0": 38.0, "kx": 22}
_MX = 700                                                   # 지도 자리 (가운데 경도 -96.5 = x 700)
_PINS = [((629, 580), "오픈AI", (629, 640), (600, 700)), ((808, 580), "메타", (808, 640), (880, 700)),
         ((842, 511), "xAI", (930, 505), (1070, 505)), ((920, 324), "아마존 · 앤트로픽", (1090, 330), (1090, 392))]
put(412, [
    space(0, seed=61, drift=3, a=0.7, n=300),
    G("nxg1_usmap", 0, x=_MX, y=430, proj=_US, draw=1.4, home=[-99.73, 32.45], homeH=170,
      sites=[[-91.6, 32.45, "pins", "", 0, 0], [-90.05, 35.05, "pins", "", 0, 0], [-86.5, 41.7, "pins", "", 0, 0]]),
    *[label("pins" if i else 0.6, c, *cp, size=38, color=LIGHT, dt=0.2 + 0.15 * i) for i, (_p, c, cp, _w) in enumerate(_PINS)],
    *[word("word", "스케일링", *wp, size=44, color=GOLDT, dt=0.18 * i) for i, (_p, _c, _cp, wp) in enumerate(_PINS)],
    *[dpath("way", [[[p[0] + 14, p[1] - 30], [p[0] + 124, p[1] - 140]], [[p[0] + 96, p[1] - 140], [p[0] + 124, p[1] - 140], [p[0] + 124, p[1] - 112]]],
            draw=0.6, width=5, color=GOLDT, dt=0.12 * i) for i, (p, _c, _cp, _w) in enumerate(_PINS)],
    label(0.3, "서로 겨루는 회사들", 1600, 250, size=44, color=GRAYT),
    word("same", "같은 것을 짓다", 1600, 350, size=62, color=LIGHT),
    label("way", "가야 할 방향이 분명했다", 1600, 470, size=46, color=GOLDT, dt=0.3),
    src(0, "지도: Natural Earth (퍼블릭 도메인)"),
], {"cue": {"pins": "회사들이", "same": "같은", "word": "낱말이었습니다.", "way": "가야"}}, trans="dissolve")

# ===================================================================================== 187 — 일반화 = 처음 보는 상황에도 · 자전거와 골목 · 외운 길이 아니라 균형
# (청사진) 위에서 본 골목 지도: '배운'에서 한 번 배운 길(금빛) → '처음'에서 처음 보는 골목으로 → '골목에서도'에서 더 낯선 골목
# → '외워서가'에서 모든 길이 붉게 그어졌다 사라짐 → '균형을'에서 카메라가 다가가 자전거 위에 균형의 호
_ST6 = [[[150, 210], [520, 200], [900, 215], [1300, 190], [1780, 205]], [[150, 380], [600, 370], [1000, 385], [1400, 360], [1780, 375]],
        [[150, 540], [560, 545], [960, 530], [1380, 550], [1780, 535]], [[150, 710], [540, 705], [940, 720], [1330, 700], [1780, 710]],
        [[260, 140], [270, 800]], [[520, 140], [505, 800]], [[800, 140], [815, 800]], [[1080, 140], [1065, 800]], [[1360, 140], [1375, 800]],
        [[1640, 140], [1630, 800]], [[1065, 385], [1250, 460], [1376, 545]], [[505, 545], [650, 640], [815, 720]], [[1376, 370], [1500, 290], [1640, 205]]]
_RT6 = [[[[270, 708], [540, 705], [812, 718]], "learn", 1.2],
        [[[812, 718], [810, 540], [960, 530], [1067, 534], [1067, 385]], "new", 2.0],
        [[[1067, 385], [1250, 460], [1376, 545], [1376, 640], [1376, 702], [1480, 705]], "alley", 2.4]]
put(187, [
    G("nxg6_streets", 0, streets=_ST6, route=_RT6, memo="memo", bal="bal", br=210, slot="city"),
    word(0.2, "일반화", 960, 120, size=72, color=LIGHT, out="bal", odur=0.4),
    label("learn", "한 번 배운 길", 540, 770, size=42, color=GOLDT, dt=0.4, out="memo"),
    label("new", "처음 보는 골목", 960, 470, size=44, color=GOLDT, dt=0.8, out="memo"),
    dicon("bike", "oa_bike", 1600, 640, s=0.9, draw=0.9, color=GOLDT, out="bal"),
    label("bike", "자전거를 한 번 배우면", 1600, 790, size=40, color=LIGHT, dt=0.5, out="bal"),
    label("memo", "외운 길", 330, 470, size=50, color=REDT, out="bal"),
    word("bal", "균형", 1480, 370, size=100, color=GOLDT, dt=0.3),
], {"cue": {"learn": "배운", "new": "처음", "bike": "자전거를", "alley": "골목에서도", "memo": "외워서가", "bal": "균형을"},
    "cam": [("bal", 1300, 500, 1.15, 1.3)]}, bg="blueprint", trans="dissolve")

# ===================================================================================== 188 — 사람 평생 약 10억 낱말로도 처음 보는 문제를 풂 · GPT-3 3,000억 토큰을 읽고도 넘어짐
# 왼쪽: 분필 사람 머리 + 작은 책장, '풉니다'에서 머리 위 전구가 켜짐 · 오른쪽: '모델은'에서 1920년 의회도서관 서고 실사(끝없는 책)
# → '3,000억'에서 금빛 '3,000억 토큰' → '넘어지곤'에서 작은 분필 로봇이 조약돌에 걸려 넘어짐
_SHELF = [[[200, 640], [620, 640]], [[200, 540], [620, 540]], [[200, 540], [200, 640]], [[620, 540], [620, 640]]]
put(188, [
    label(0.1, "수츠케버 · 2023.3 엔비디아 대담", 410, 805, size=34, color=GRAYT),
    dicon(0, "oa_head", 410, 300, s=1.55, draw=1.0),
    dpath(0.4, _SHELF, draw=0.7, width=3, color=LIGHT),
    *[dpath(0.5 + i * 0.2, [[[226 + i * 46, 636], [226 + i * 46, 568 - (i % 3) * 8]]], draw=0.25, width=16, color="#cfc6b2") for i in range(9)],
    label("words", "사람 · 평생 약 10억 낱말", 410, 730, size=44, color=LIGHT),
    dicon("solve", "lightbulb", 545, 95, s=0.45, draw=0.5, glow="solve", glowR=120),
    label("solve", "처음 보는 문제도", 300, 92, size=40, color=GOLDT, dt=0.4),
    cine("model", 1290, 400, 1080, 780, img="g6_stacks", zoom=(1.0, 1.28), kb=6, fx=0.42, fy=0.5, feather=0.14, fin=0.6,
         grade="brightness(0.88) contrast(1.18) sepia(0.15)"),
    label("model", "1920 · 미국 의회도서관 서고", 1290, 70, size=38, color=CAP, dt=0.4),
    label("gpt", "GPT-3만 해도", 1300, 640, size=44, color=LIGHT),
    word("x", "3,000억 토큰", 1300, 770, size=90, color=GOLDT),
    G("nxg6_trip", "model", x=760, y=780, walk=0.4, fall="fall", dist=200, s=0.62),
    src("model", "Photo: Harris & Ewing, Library of Congress (1920, 퍼블릭 도메인)"),
], {"cue": {"words": "10억", "solve": "풉니다.", "model": "모델은", "gpt": "GPT-3만", "x": "3,000억", "fall": "넘어지곤"}, "hook_cue": "x"}, trans="dissolve")

# ===================================================================================== 302 — 다음 낱말 맞히기 ≠ 냉장고를 열어 보고 메뉴 정하기
# 왼쪽: 1장의 휴대폰 자판(부름) — 추천 낱말 '김치찌개'를 고름 · 오른쪽: '냉장고를'에서 분필 냉장고 → '열어'에서 문이 열리고 → '정하는'에서 냄비에 금빛 원 → '다른'에서 가운데 '≠ 다른 능력'
put(302, [
    nphone(0, 540, 440, chips=(("김치찌개", "nx"), ("치킨", "nx"), ("뭐야", "nx")), pick=(0, "guess"), typeT=0.05, w=350, size=30),
    G("nxg6_fridge", "fridge", x=1400, y=440, w=330, h=600, open="open", pick="pick"),
    I("text", "diff", s="≠", x=960, y=420, size=180, font="serif", color=GOLDT, enter="fade"),
    word("diff", "다른 능력", 960, 640, size=72, color=GOLDT, dt=0.3),
], {"cue": {"nx": "낱말을", "guess": "맞히는", "fridge": "냉장고를", "open": "열어", "pick": "정하는", "diff": "다른"}}, trans="dissolve")

# ===================================================================================== 190 — 두 번째 벽은 전기 → 올트먼, 2025년 상원: '전자는 전자일 뿐' · 지능의 비용 → 에너지의 비용
# 분필 벽돌 벽이 다시 솟고 '전기입니다'에서 번개가 벽을 타고 갈라짐 → '올트먼은'에서 상원 청문회 실사가 화면 가득
# → '전자는'에서 아래쪽 인용 → '지능의'에서 '지능의 비용 → 에너지의 비용'
put(190, [
    G("nxg6_wall", 0, x=960, y=720, w=1400, h=290, bw=104, bh=48, rise=0, rdur=0.9, bolt="elec", out="alt", odur=0.4),
    word(0.2, "두 번째 벽", 960, 170, size=70, color=LIGHT, out="alt"),
    word("elec", "전기", 960, 330, size=130, color=GOLDT, out="alt"),
    cine("alt", 960, 440, 1920, 880, clip="sen25_open", zoom=(1.0, 1.1), feather=0.08, letterbox=True, fin=0.5),
    label("senate", "샘 올트먼 · 2025.5.8 미국 상원 상무위원회", 560, 110, size=40, color=LIGHT),
    I("shade", "e2", side="bottom", a=0.7, span=0.42),
    word("e2", "“전자는 전자일 뿐”", 960, 640, size=64, color=LIGHT, out="cost", odur=0.4),
    label("e2", "“an electron is an electron”", 960, 730, size=34, color="#d9d3c4", dt=0.5, out="cost", odur=0.4),
    word("cost", "지능의 비용 → 에너지의 비용", 960, 650, size=68, color=GOLDT),
    label("cost", "“…will converge to the cost of energy”", 960, 740, size=34, color="#d9d3c4", dt=0.8),
    src("alt", SEN25),
], {"cue": {"elec": "전기입니다.", "alt": "올트먼은", "senate": "상원에서", "e2": "전자는", "cost": "지능의"}, "mus": "signal", "hero": True,
    "amb": ("room", 0.12)}, trans="dissolve")

# ===================================================================================== 194 — 미국 전기 100칸 중 데이터센터 몫 4.4 → 많게는 12칸 → NASA 밤 불빛 위 발전기 · 송전탑
put(194, [
    G("nxg7_share", 0, x=620, y=455, gap=46, a="y23", b="y28", out="oai", odur=0.8),
    label(0.2, "미국 전체 전기", 620, 175, size=48, color=GRAYT, out="oai"),
    num("y23", 4.4, 1350, 420, size=150, color=GOLDT, dec=1, suf="%", v0=0, roll=1.2, out="y28"),
    label("y23", "데이터센터 몫 · 2023", 1350, 530, size=48, color=LIGHT, out="y28"),
    num("y28", 12, 1350, 420, size=170, color=REDT, suf="%", v0=4.4, roll=1.6, out="oai"),
    label("y28", "2028 · 많게는", 1350, 540, size=50, color=LIGHT, out="oai"),
    cine("oai", 960, 440, 1920, 880, clip="nasa_us", zoom=(1.6, 2.1), fx=0.30, fy=0.26, kb=5, feather=0.06, fin=1.0, letterbox=True, leak=False,
         grade="brightness(1.4) contrast(1.2) saturate(1.1)"),
    I("shade", "oai", side="bottom", a=0.55, span=0.4),
    label("oai", "미국의 밤 불빛 (NASA)", 400, 120, size=40, color=CAP, dt=0.6),
    G("nx_tower", "gen", x=400, y=730, w=230, h=330, draw=1.1, steam=0.5),
    label("gen", "발전기", 400, 800, size=50, color=LIGHT, dt=0.5),
    G("nxg1_pylons", "grid", x=0, y=0, **{"from": [1860, 430]}, to=[1250, 760], n=5, hFar=70, hNear=260, step=0.14, end=[1060, 600]),
    flow("grid", 1840, 360, 1240, 520, n=60, speed=0.45, bend=0.06, dt=0.5),
    label("grid", "전력망", 1520, 790, size=50, color=LIGHT, dt=0.6),
    src(0, "자료: 미 에너지부·로렌스버클리연구소 보고서 (2024.12)", out="oai"),
    src("oai", "영상: NASA Scientific Visualization Studio"),
], {"cue": {"y23": "2023년", "y28": "2028년이면", "grow": "늘", "oai": "오픈AI가", "gen": "발전기와", "grid": "전력망까지"},
    "cam": [("grow", 820, 455, 1.12, 1.6), ("oai", 960, 440, 1.0, 0.6)]}, trans="dissolve")

# ===================================================================================== 159 — 2026.11.2 전력망 계획: 텍사스 송전선(실사) → 떨리는 붉은 파형이 데이터센터를 지나며 고른 금빛 물결, 집의 요금 고지서를 방패가 감쌈
_TX = dict(img="h4_txpower", fx=0.45, fy=0.45, feather=0.08, letterbox=True, leak=False)
put(159, [
    cine(0, 960, 440, 1920, 880, zoom=(1.05, 1.16), kb=8, grade="saturate(0.55) brightness(0.62) contrast(1.2) sepia(0.2)", out="grid", odur=1.2, **_TX),
    cine("grid", 960, 440, 1920, 880, zoom=(1.12, 1.18), kb=8, alpha=0.32, fin=1.0, grade="saturate(0.3) brightness(0.45) contrast(1.2)", **_TX),
    label(0.3, "텍사스 스커리 카운티의 송전선 · 2014년 사진", 560, 110, size=40, color=CAP, out="grid"),
    label("grid", "2026.11.2 · 오픈AI 전력망 계획", 960, 110, size=48, color=GOLDT, dt=0.3),
    G("nxg7_grid", "grid", x=960, y=520, w=1560, st="calm", sh="bill"),
    label("grid", "데이터센터", 790, 710, size=48, color=LIGHT, dt=0.6),
    label("bill", "소비자의 전기 요금", 1570, 710, size=48, color=LIGHT),
    src(0, HIGHS + " · 자료: 오픈AI 'Grid Protectors Program' (2026.11.2)"),
], {"cue": {"grid": "전력망을", "calm": "안정시키고", "bill": "요금을"}, "amb": ("wind", 0.1)}, trans="dissolve")

# ===================================================================================== 195 — 세 번째 벽은 강해진 모델을 다루는 일 → GPT-6.1 출시 취소 · 맡은 범위와 권한 안에 머무는 기준
# 낮은 빛 앞의 칩 탑 그림자가 뒷벽에 거대하게 드리워 작은 사람을 덮고 '다루는'에서 줄이 사람을 끌어당김
# → 'GPT-6.1'에서 점선 상자(맡은 범위) 안을 떠도는 모델 → '범위와'에서 이름표 → '넘지'에서 모델이 가장자리를 밀어 붉게 휨
_SC = dict(x=960, y=450, w=700, h=360, r0=44, r1=150)
put(195, [
    G("nxg7_shadow", 0, x=880, y=790, grow="str", tug="hard", n0=3, n1=7, cs=88, lx=-560, ly=-70, px=500, ph=150, sf=1.85, out="gpt", odur=0.6),
    label(0.1, "세 번째 벽", 470, 120, size=48, color=GRAYT, out="gpt"),
    word(0.3, "다루는 일", 470, 235, size=96, color=LIGHT, out="gpt"),
    N("scope", "gpt", press="over", **_SC),
    word("gpt", "GPT-6.1 출시 취소", 960, 120, size=70, color=REDT, dt=0.3),
    label("gpt", "2026.9.28 보도 · 오픈AI 확인", 960, 200, size=36, color=GRAYT, dt=0.6),
    label("scope", "맡은 범위와 권한", 410, 330, size=44, color=LIGHT),
    label("safe", "사치 제인 · 오픈AI 안전 시스템 책임자", 960, 720, size=40, color=LIGHT),
    label("in", "“…staying within scope and authorisation”", 960, 790, size=34, color=GRAYT),
], {"cue": {"str": "강해진", "hard": "다루는", "gpt": "GPT-6.1", "safe": "안전", "scope": "범위와", "in": "머무는", "over": "넘지"}, "hook_cue": "gpt"},
    trans="dissolve")

# ===================================================================================== 199 — 커질수록 기준을 지키기 어려워짐 → 세 벽 앞에서 길이 갈림
# 같은 상자(잘라 붙임): '커질수록' 모델이 커지며 상자를 밀고 '어려워질'에서 모든 변이 버티며 붉은 금
# → '세'에서 밤 들판에 벽 셋(글 · 전기 · 다루기)이 차례로 솟고 → '갈리기'에서 벽 앞 표지판에서 금빛 길이 여러 갈래로, 사람들이 그 길로
_WALL = dict(x=960, y=640, ww=470, wh=380, gap=570)
_FKL = [[960, 800], [820, 760], [705, 700], [675, 645]]                 # 글 벽과 전기 벽 사이 틈으로
_FKR = [[960, 800], [1100, 760], [1215, 700], [1245, 645]]               # 전기 벽과 다루기 벽 사이 틈으로
_FKO = [[960, 800], [1300, 792], [1650, 765], [1960, 735]]               # 벽을 돌아 오른쪽 밖으로
_FKW = [[960, 800], [620, 792], [280, 765], [-40, 735]]                  # 왼쪽 밖으로
put(199, [
    N("scope", 0, pre=True, grow="big", strain="hard", out="three", odur=0.5, **_SC),
    still(label(0, "맡은 범위와 권한", 410, 330, size=44, color=LIGHT, out="three")),
    word("big", "커질수록", 1560, 250, size=72, color=LIGHT, out="three"),
    ground("three", hy=640, speed=0.06),
    G("nxg7_walls", "three", a=0.0, b=0.25, c=0.5, **_WALL),
    word("three", "글", 390, 215, size=84, color=LIGHT, dt=0.2),
    word("three", "전기", 960, 215, size=84, color=GOLDT, dt=0.45),
    word("three", "다루기", 1530, 215, size=84, color=REDT, dt=0.7),
    dpath("fork", [[[960, 900], [960, 800]], _FKL, _FKR, _FKO, _FKW], draw=1.3, width=6, color=GOLDT),
    dpath("fork", [[[960, 860], [960, 690]], [[960, 700], [880, 700], [858, 714], [880, 728], [960, 728]], [[960, 738], [1040, 738], [1062, 752], [1040, 766], [960, 766]]],
          draw=0.6, width=4, color=LIGHT, dt=0.2),
    G("nxg7_walker", "fork", x=0, y=0, t0=0.4, pts=[[930, 900]] + _FKL, dur=2.4, n=1, h0=140, h1=70, y0=900, y1=645, fade=True),
    G("nxg7_walker", "fork", x=0, y=0, t0=0.6, pts=[[990, 900]] + _FKR, dur=2.4, n=1, h0=140, h1=70, y0=900, y1=645, fade=True),
    G("nxg7_walker", "fork", x=0, y=0, t0=0.8, pts=[[990, 900]] + _FKO, dur=2.4, n=1, h0=140, h1=110, y0=900, y1=735, fade=True),
], {"cue": {"big": "커질수록", "hard": "어려워질", "three": "세", "fork": "갈리기"}, "mus": "breakthrough", "hook_cue": "three"}, trans="cut")

# ===================================================================================== 201 — 르쿤: 키우기만 해서는 사람 수준의 AI에 닿을 수 없다 → 세상을 보고 배우는 월드 모델 회사 AMI 랩스 (옛 g7 화면 + AMI 랩스)
# 르쿤 사진(크게) + 오른쪽 LLM 블록 탑이 자라도 별(사람 수준의 AI)은 멀어지고 붉은 틈 → '세상을'에서 탑이 지워지고 눈 속 지구 · 'AMI'에서 회사 이름
_LC = dict(img="lecun", zoom=(1.9, 2.0), fx=0.17, fy=0.40)
put(201, [
    cine(0, 700, 440, 1180, 880, feather=0.2, grade="saturate(0.3) brightness(0.62) contrast(1.22)", leak=False, **_LC),
    dpath(0.6, [[[430, 300], [330, 170]]], draw=0.3, width=2.5, color=LIGHT),
    label(0.7, "얀 르쿤 (2026년 사진)", 330, 130, size=44, color=LIGHT),
    G("nxg7_reach", 0, x=1580, y=800, grow="grow", miss="reach", H=600, nmax=9, out="world", odur=0.6),
    label("grow", "LLM", 1790, 760, size=46, color=LIGHT, out="world"),
    label("reach", "사람 수준의 AI", 1580, 110, size=50, color=GOLDT, out="world"),
    G("nxg7_eye", "world", x=1580, y=610, w=440, h=96, open=0.1, world=99),
    label("world", "세상을 보고 배우는 AI", 1580, 760, size=40, color=LIGHT, dt=0.6),
    word("ami", "AMI 랩스", 1580, 300, size=90, color=GOLDT),
    label("ami", "월드 모델 · 파리", 1580, 400, size=44, color=GRAYT, dt=0.3),
    src(0, "Photo: © European Union, 2026 — Nicolas Kovarik, CC BY 4.0"),
], {"cue": {"grow": "키우기만", "reach": "닿을", "world": "세상을", "ami": "AMI"}, "hook_cue": "reach", "hero": True}, trans="dissolve")

# ===================================================================================== 425 — 월드 모델 = 세상이 움직이는 모습을 보고 배우는 AI · 아기와 떨어지는 공
# (우주) 왼쪽 글줄 종이가 '아니라'에서 흐려지고, '세상이'에서 오른쪽 감긴 눈이 뜨이면 눈동자 속 지구가 돎
# → '아기가'에서 분필 아기와 탁자 끝의 공 → '떨어지는'에서 공이 떨어지고 '여러'에서 몇 번 더(지난 낙하는 잔상) → '알게'에서 금빛 '떨어진다' 화살표, 아기 머리에 빛
_PG = [[[250, 250], [590, 250], [590, 640], [250, 640], [250, 250]]] + [[[285, 300 + i * 44], [555 - (i % 3) * 40, 300 + i * 44]] for i in range(8)]
_P1 = dict(out="baby", odur=0.6)
put(425, [
    space(0, seed=83, drift=3, a=0.8, n=320),
    word(0.1, "월드 모델", 960, 110, size=84, color=GOLDT, **_P1),
    dpath(0.2, _PG, draw=0.9, width=3, color=LIGHT, **_P1),
    label(0.5, "글", 420, 700, size=50, color=LIGHT, **_P1),
    I("shade", "not", side="left", a=0.55, span=0.4, **_P1),
    dpath("not", [[[230, 660], [610, 230]]], draw=0.5, width=5, color=REDT, **_P1),
    G("nxg7_eye", 0.2, x=1260, y=440, w=760, h=160, open="see", world=99, **_P1),
    label("see", "세상이 움직이는 모습", 1260, 700, size=48, color=LIGHT, dt=0.5, **_P1),
    N("ball", "baby", x=1180, y=770, top=430, bx=-560, s=1.05, drop="fall", n=4, per=0.6, know="know"),
    label("baby", "아기", 620, 830, size=44, color=CAP, dt=0.4),
    label("many", "여러 번", 1450, 300, size=50, color=LIGHT),
    word("know", "떨어진다", 1500, 520, size=88, color=GOLDT, dt=0.2),
], {"cue": {"not": "아니라", "see": "세상이", "baby": "아기가", "fall": "떨어지는", "many": "여러", "know": "알게"}, "hook_cue": "fall"}, trans="dissolve")

# ===================================================================================== 205 — 지니 3: 글로 적은 대로 걸어 다닐 세계를 실시간으로 → 월드 모델은 AGI로 가는 디딤돌
# 종이의 글줄이 '적은'에서 일어나 선 그물 언덕 땅이 되고 '걸어'에서 오솔길, '실시간으로' 빛이 걸어 들어감
# → '이런'에서 밤 물 위 디딤돌: 첫 돌 위의 작은 세계(월드 모델)에서 돌이 차례로 켜지며 지평선의 AGI 로
_TR = dict(x=960, y=470, hz=-245, nz=345)
_GO = dict(out="this", odur=0.7)
put(205, [
    G("nxg7_terrain", 0, rise="write", path="walk", walk="real", wdur=6.0, **_TR, **_GO),
    label("text", "글", 270, 470, size=56, color=GRAYT, out="write"),
    word("genie", "지니 3", 960, 105, size=84, color=LIGHT, **_GO),
    label("genie", "구글 딥마인드 · 2025.8.5", 960, 185, size=40, color=GRAYT, dt=0.3, **_GO),
    space("this", seed=89, drift=2, a=0.7, n=260),
    G("nxg7_stones", "this", x=960, y=470, step="step", agi="agi", hz=-235, K=520, sw=300, sx=300),
    label("this", "“a key stepping stone on the path to AGI”", 960, 95, size=44, color=GRAYT, dt=0.4),
    word("agi", "AGI", 1130, 255, size=70, color=GOLDT),
    label("this", "월드 모델", 1210, 735, size=50, color=LIGHT, dt=0.6),
    word("step", "핵심 디딤돌", 560, 230, size=64, color=GOLDT, dt=0.3),
    src("this", "구글 딥마인드 블로그 (2025.8.5)"),
], {"cue": {"text": "글로", "write": "적은", "walk": "걸어", "real": "실시간으로", "genie": "지니", "this": "이런", "agi": "AGI로", "step": "디딤돌이라고"},
    "hook_cue": "genie"}, trans="dissolve")

# ===================================================================================== 426 — 예: '눈 덮인 산길'이라고 적으면 → 그 산길이 생겨나고 → 걸어 들어감
# 어두운 입력창에 '눈 덮인 산길'이 쳐짐 → '화면에'에서 가운데부터 분필 선 그림이 번지듯 생겨나고 → '생겨나고'에서 그 선 그림이 실제 사진으로 채워지며 눈이 내림
# → '걸어'에서 분필 사람이 길 안으로 걸어 들어가고 카메라가 길 끝(소실점)으로 다가감  (예시 사진 — 지니 3 화면 아님을 밝힘)
_SR = dict(img="h4_snowroad", fx=0.47, fy=0.62)
put(426, [
    N("snow", 0, x=960, y=440, w=1920, h=880, n=110, speed=40, a=0.35, fin=1.5, out="gen", odur=1.0),
    N("prompt", 0, x=960, y=330, w=760, h=116, text="눈 덮인 산길", typeT="snow", cps=6, size=54, out="real", odur=0.8),
    label(0.2, "예를 들어, 글로 적으면", 960, 220, size=44, color=GRAYT, out="gen"),
    G("nxg7_sketch", "gen", x=960, y=440, w=1920, h=880, zoom=(1.0, 1.04), dur=1.2, **_SR),
    cine("real", 960, 440, 1920, 880, zoom=(1.02, 1.12), kb=6, feather=0.06, fin=1.1, leak=False, grade="saturate(0.55) brightness(0.9) contrast(1.12)", **_SR),
    N("snow", "real", x=960, y=440, w=1920, h=880, n=170, speed=70, a=0.85, fin=1.2),
    I("shade", "real", side="top", a=0.45, span=0.3),
    label("real", "“눈 덮인 산길”", 960, 110, size=50, color=LIGHT, dt=0.6, depth=0, out="walk", odur=0.6),
    G("nxg7_walker", "walk", x=0, y=0, t0=0, pts=[[1010, 880], [960, 720], [915, 600]], dur=2.6, n=1, h0=190, h1=60, y0=880, y1=600, fade=True, color=LIGHT),
    label("real", "예시 · 실제 사진 (캘리포니아 매머드 레이크스, 2012)", 520, 120, size=32, color=LIGHT, dt=1.2, depth=0, plate="rgba(10,11,14,0.65)"),
    src("real", HIGHS),
], {"cue": {"snow": "눈", "gen": "화면에", "real": "생겨나고,", "walk": "걸어"}, "cam": [("walk", 920, 560, 1.35, 2.2)]}, trans="dissolve")

# ===================================================================================== 163 — 올트먼도 2023년엔 '거대한 모델의 시대는 끝나 간다' → 2년이 채 안 돼 스타게이트의 맨 앞
# 왼쪽 올트먼 실사 · 오른쪽 지평선: '거대한,' '아주'에서 칩 판 탑이 두 번 솟고 '끝나'에서 그 뒤로 해가 짐
# → '그리고'에서 백악관 실사(2025.1.21)가 화면 가득 → '맨'에서 화면이 스타게이트 문 모양으로 오므라들고 빛기둥
_M1 = dict(out="two", odur=0.6)
put(163, [
    cine(0, 470, 440, 820, 880, img="altman22", zoom=(1.0, 1.08), fx=0.45, fy=0.3, feather=0.22, **_M1),
    label(0.4, "샘 올트먼 (2022년 사진)", 470, 790, size=40, color=CAP, **_M1),
    label("mit", "2023.4 · 미국 MIT 행사", 1360, 110, size=46, color=GRAYT, **_M1),
    G("nxg5_monolith", "mit", x=1360, y=640, w=210, h1=260, h2=470, rise="giant", rise2="giant2", set="end", hw=500, sunX=160, sunY=330, **_M1),
    word("end", "끝나 가고 있다", 1360, 760, size=76, color=REDT, **_M1),
    label("end", "“…giant, giant models” · 와이어드 2023.4.17", 1360, 826, size=30, color=GRAYT, dt=0.6, **_M1),
    src(0, "Photo: Village Global (Flickr), CC BY 2.0", **_M1),
    G("nxg6_archcine", "two", x=960, y=440, w=1920, h=880, clip="wh_altman", zoom=(1.12, 1.2), kb=6, fx=0.68, fy=0.25, letterbox=True, fin=0.7,
      at="front", dur=1.3, aw=560, ah=700, ax=390, ay=390, beam="front", grade="saturate(0.7) brightness(0.92) contrast(1.12)"),
    label("two", "2025.1.21 · 백악관", 330, 110, size=42, color=LIGHT, dt=0.5, out="front"),
    label("yrs", "2년이 채 안 돼", 560, 300, size=50, color=GRAYT, out="front", odur=0.4),
    word("front", "스타게이트의 맨 앞", 560, 380, size=70, color=GOLDT, dt=0.4),
    label("front", "샘 올트먼", 560, 480, size=48, color=LIGHT, dt=0.8),
    src("two", WH),
], {"cue": {"mit": "MIT의", "giant": "거대한,", "giant2": "아주", "end": "끝나", "two": "그리고", "yrs": "2년이", "front": "맨"}, "hook_cue": "end", "hero": True},
    trans="dissolve")

# ===================================================================================== 167 — 블로그의 실마리: 같은 수준의 AI 비용은 12개월마다 1/10 → 싸지면 훨씬 더 많이 → 계산은 쓰고 생각하는 데에도
# (분필 칠판) 블로그 글 한 장(세 가지 관찰)에서 ② 줄이 금빛 → 그 줄이 동전이 되어 계단을 굴러 내려가며 10분의 1씩 작아지고, 계단 아래로 쓰임의 불빛 언덕
# → '이제'에서 다 지워지고 '계산' 상자 → '키우는'에서 가운데 칸막이 '학습 | 사용' → '쓰고'에서 칸막이가 왼쪽으로 밀려 '사용' 칸이 커지고 휴대폰들 · '생각하는'에서 모래시계
_PAGE = [[[210, 130], [590, 130], [590, 720], [210, 720], [210, 130]]]
_LINES = [[[[275, 290 + i * 150 + j * 34], [550 - (j % 2) * 70, 290 + i * 150 + j * 34]] for j in range(3)] for i in range(3)]
_C1 = dict(out="now", odur=0.6)
_BX = [[[440, 250], [1480, 250], [1480, 700], [440, 700], [440, 250]]]
put(167, [
    dpath(0, _PAGE, draw=0.8, width=3.5, color=LIGHT, **_C1),
    label(0.3, "세 가지 관찰", 400, 205, size=48, color=LIGHT, **_C1),
    *[dpath(0.5 + i * 0.25, _LINES[i], draw=0.6, width=3, color="#cfc6b2", **_C1) for i in range(3)],
    *[label(0.5 + i * 0.25, "①②③"[i], 232, 300 + i * 150, size=38, color=GRAYT, **_C1) for i in range(3)],
    label("blog", "샘 올트먼 블로그 · 2025.2", 400, 698, size=36, color=GRAYT, **_C1),
    dpath("obs", [[[240, 470], [565, 470]]], draw=0.5, width=7, color=GOLDT, **_C1),
    mline("same", [[560, 440], [560, 440]], [[600, 440], [880, 200]], dur=0.8, c0=GOLDT, c1=GOLDT, w0=3, w1=3, **_C1),
    G("nxg6_cheap", "same", x=1200, y=440, sx=-420, sy=-170, sw=270, sh=170, drop=["d1", "d2"], hill=[-250, 390, 330, 330],
      lights=[["cheap", 170], ["many", 520]], **_C1),
    label("d1", "12개월", 975, 372, size=40, color=GRAYT, **_C1),
    label("d2", "12개월", 1245, 542, size=40, color=GRAYT, **_C1),
    word("d1", "12개월마다 약 1/10", 1440, 110, size=62, color=GOLDT, **_C1),
    word("many", "훨씬 더 많이", 1480, 220, size=56, color=LIGHT, dt=0.3, **_C1),
    # 계산 상자: 학습 | 사용
    dpath("now", _BX, draw=1.0, width=4, color=LIGHT, dt=0.4),
    word("now", "계산", 960, 175, size=74, color=GOLDT, dt=0.5),
    dpath("train", [[[960, 250], [960, 700]]], draw=0.5, width=5, color=GOLDT, out="use", odur=0.1),
    mline("use", [[960, 250], [960, 700]], [[700, 250], [700, 700]], dur=1.2, c0=GOLDT, c1=GOLDT, w0=5, w1=5),
    net("train", x=570, y=450, w=170, h=130, layers=(2, 4, 3), grow=0.9),
    label("train", "학습", 570, 620, size=50, color=LIGHT, dt=0.4),
    label("train", "키우는 데", 1210, 470, size=44, color=GRAYT, dt=0.4, out="use", odur=0.3),
    G("nxg6_phones", "use", x=0, y=0, dt=0.6, s=1.0, step=0.08, pts=[[790 + (i % 4) * 78, 340 + (i // 4) * 110] for i in range(8)]),
    G("nxg6_hourglass", "think", x=1320, y=470, h=200, flow=0.4, fdur=4),
    label("use", "사용 · 생각", 1090, 630, size=52, color=GOLDT, dt=0.8),
], {"cue": {"blog": "블로그에", "obs": "실마리가", "same": "같은", "d1": "12개월마다", "d2": "떨어지고,", "cheap": "값이", "many": "많이",
            "now": "이제", "train": "키우는", "use": "쓰고", "think": "생각하는"},
    "cam": [(0.0, 560, 440, 1.3, 0.05), ("same", 960, 440, 1.0, 1.4)]}, bg="chalk", trans="dissolve")

# ===================================================================================== 429 — 두 셈법의 저울, 받침은 애빌린 들판
# (우주 + 애빌린 항공사진이 원근으로 누운 땅, 건물 여덟 동에 불) 그 들판에서 솟은 저울 기둥
# → '계단을'에서 왼쪽 접시에 계단과 금빛 가치가 올라 기울고 → '수츠케버의'에서 오른쪽 접시에 균형 잡은 자전거(일반화)가 올라 반대로 기울고
# → '들판'에서 받침이 빛나고 '시험받고'에서 결론 없이 흔들림
_PL = dict(crop=(0.16, 0.10, 0.96, 0.80), hy=-420, ny=400, zf=2.4, wn=2400)
_UV8 = ((0.62, 0.32), (0.70, 0.32), (0.52, 0.465), (0.575, 0.465), (0.63, 0.465), (0.685, 0.465), (0.36, 0.50), (0.42, 0.50))
put(429, [
    space(0, seed=97, drift=2, a=0.6, n=260),
    plane(0, 960, 700, "naip22", w=900, h=790, lay="0.0", ldur=0.01, blocks=[(u, v, 70, 56, 62, 0.3, True, False) for u, v in _UV8], litStep=0.15,
          grade="saturate(0.85) brightness(0.8) contrast(1.15)", **_PL),
    N("scale", 0, x=960, y=200, bl=440, post=430, a="stair", b="sut", c="test", la="계단 → 가치", lb="일반화"),
    label("stair", "올트먼의 셈법", 520, 90, size=46, color=GOLDT),
    label("sut", "수츠케버의 지적", 1400, 90, size=46, color=LIGHT),
    label("short", "계단만으로는 모자람", 1400, 520, size=40, color=REDT, dt=0.2),
    label("field", "애빌린 · 같은 들판", 1560, 640, size=46, color=GOLDT),
    src(0, NAIP + " · 건물 = 2026년 자리"),
], {"cue": {"stair": "계단을", "sut": "수츠케버의", "short": "모자랍니다.", "field": "들판", "test": "시험받고"}, "hook_cue": "sut"}, trans="dissolve")

# ===================================================================================== 217 — 열린 질문 (참여 유도 없음): 들판의 불빛과 먼 작은 불빛들, 물음표 별자리
# (우주 + 밤 들판) 가까운 왼쪽에 불 켜진 애빌린 건물과 그 옆에 쌓이는 칩 계단 → '사람처럼'에서 지평선 여기저기 작은 불빛(AMI 랩스 · 구글 딥마인드 · SSI)
# → '누가'에서 하늘에 물음표 별자리
_CH = [1, 2, 3]
put(217, [
    space(0, seed=7, drift=3, a=0.7, n=320),
    ground(0, hy=470, speed=0.04, a=0.8),
    G("nxg7_bldgs", 0, x=470, y=720, lit=0.2, n=4, bw=120, bh=90, dep=32),
    label(0.3, "애빌린", 470, 800, size=44, color=CAP),
    *[dicon("stack", "oa_chip", 790 + i * 70, 690 - j * 62, s=0.3, draw=0.2, dt=round(0.08 * (sum(_CH[:i]) + j), 2))
      for i, n in enumerate(_CH) for j in range(n)],
    label("stack", "다음 계단", 860, 470, size=40, color=GOLDT, dt=0.6),
    orb("ppl", 1180, 455, r=24),
    label("ppl", "AMI 랩스", 1180, 410, size=36, color=LIGHT, dt=0.2),
    orb("ppl", 1470, 478, r=20, dt=0.35),
    label("ppl", "구글 딥마인드", 1470, 532, size=36, color=LIGHT, dt=0.55),
    orb("ppl", 1720, 450, r=18, dt=0.7),
    label("ppl", "SSI", 1720, 405, size=36, color=LIGHT, dt=0.9),
    const("who", 960, 290, qmark(1.15), draw=1.2),
], {"cue": {"stack": "쌓는", "ppl": "사람처럼", "who": "누가"}, "mus": "stop", "cam": [(0.3, 960, 430, 1.06, 5.0)]}, trans="dissolve")

# ===================================================================================== 218 — 결말 = 첫 장면: 콜드 오픈(h1 k1)의 위성 타임랩스 첫 장(2024.1 빈 들판)과 같은 틀 · 같은 날짜 자리
# h1 의 정지 화면(oa_h1_s2tl_first = 타임랩스 첫 장)과 틀(S2: fx 1.0 · fy 0.13 · 확대 1.1~1.2)을 그대로 씀 → 처음 본 그 화면으로 돌아옴
PL = "rgba(6,7,10,0.78)"                                   # 실사 위 글 받침 (h1 과 같음)
_S2 = dict(fx=1.0, fy=0.13, feather=0.05, leak=False, grade=SATG)
put(218, [
    cine(0, 960, 440, 1920, 880, img="h1_s2first", zoom=(1.2, 1.23), kb=6, fin=1.0, **_S2),
    I("shade", 0, side="bottom", a=0.55, span=0.3),
    label(0.3, "2024.1", 1690, 118, size=60, color=LIGHT, plate=PL, depth=0),
    label(0.6, "텍사스 애빌린", 520, 790, size=44, color=LIGHT, plate=PL, depth=0),
    src(0, SAT),
], {"cue": {"none": "건물"}, "hook_cue": "none", "mus": "wonder", "amb": ("wind", 0.14)}, trans="black")

# ===================================================================================== 219 — 같은 들판(잘라 붙임): 빈 들판 위에 자판의 글 칸 · 깜빡이는 커서 → '전기를'에서 전기가 흘러들고
# → '끌어들이고'에서 타임랩스 마지막 장(2026.10, 여덟 동)으로 천천히 디졸브 → '다음에'에서 글 칸 아래 추천 칸 셋이 모두 '?'
put(219, [
    cine(0, 960, 440, 1920, 880, img="h1_s2first", zoom=(1.23, 1.27), kb=12, fin=0.05, **_S2),
    cine("pull", 960, 440, 1920, 880, img="h1_s2last", zoom=(1.24, 1.27), kb=10, fin=2.6, **_S2),
    still(I("shade", 0, side="bottom", a=0.55, span=0.3)),
    still(label(0, "2024.1", 1690, 118, size=60, color=LIGHT, plate=PL, depth=0, out="pull", odur=1.2)),
    still(label(0, "텍사스 애빌린", 520, 790, size=44, color=LIGHT, plate=PL, depth=0, out="nuc", odur=0.4)),
    label("pull", "2026.10", 1690, 118, size=60, color=LIGHT, plate=PL, depth=0, dt=1.6),
    N("prompt", 0.2, x=470, y=330, w=600, h=100, text="오늘 저녁 메뉴는", typeT=0.3, cps=8, size=46, cw=130, chips=[["?", "next"], ["?", "next"], ["?", "next"]]),
    flow("elec", 1920, 300, 1250, 470, n=80, speed=0.42, bend=0.08, w=26),
    label("nuc", "1.2GW · 대형 원자로 한 기 남짓", 520, 790, size=42, color=GOLDT, dt=0.3, plate=PL, depth=0),
    src(0, SAT),
], {"cue": {"nuc": "원자로", "elec": "전기를", "pull": "끌어들이고", "next": "다음에"}, "amb": ("wind", 0.12)}, trans="cut")

_WANT = {171, 172, 173, 175, 180, 418, 181, 183, 184, 412, 187, 188, 302, 190, 194, 159, 195, 199, 201, 425, 205, 426, 163, 167, 429, 217, 218, 219}
assert set(VIS) == _WANT, (sorted(_WANT - set(VIS)), sorted(set(VIS) - _WANT))
