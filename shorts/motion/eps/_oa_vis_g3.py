"""오픈AI 편 화면 g3 (영상미 3판: 맞춤 은유 · 실제 자료 · 변하는 움직임) — 대본 위치 pos 67~93, k = 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99.
견본 = _oa_vis_mj.py (첫 1분 39초, 사용자 승인 판). 안내 = scratchpad/p2/brief_noir3.md. 공통 조각 = _oa_nx.py, 이 구간 전용 조각 = web/scenes/paper_noir_g3.js (nxg3_…).
사실·숫자·이름·날짜·출처 글은 옛 화면(_oa_vis_na~ne.py → _oa_vis_a~e.py, 1차 자료로 확인한 것) 그대로.

이 구간의 흐름 (구간 안에서 이어지는 모티프)
- 73·74 '계단처럼 쌓였다': 부피가 곧 파라미터 개수인 상자 (한 변 = 개수의 세제곱근) → 카메라가 물러나며 GPT-3 상자가 떨어짐
- 75 상자 속 알갱이 하나(GPT-1 의 학습 계산)에서 100만 알갱이 정육면체로 (88 에서 GPT-4 로 다시 부름)
- 79 땅 밑 '글의 지층' 에서 글자를 길어 올림 → g6 의 '데이터 = AI의 화석 연료'(펌프잭 · 글자 지층) 복선. 79·84 의 금빛 책갈피 끈 = '뒤에서 다시'
- 80 첫 장면의 '믿음 한 가닥' 을 부름: 덜 틀린다 ↔ 똑똑해진다 사이 골짜기에 걸린 금실, 거기에 불 켜진 문(스타게이트)이 매달림 (문 1번)
- 85 첫 부분의 휴대폰(다음 낱말)을 부름 → 대화하는 기계 / 86 닷새 만의 100만 명 ↔ 95 닷새 만의 뒤집힘
- 93 지금까지의 사건이 빛나는 계단이 되고 → 94 그 꼭대기의 무대(데브데이) → 95 무대가 통째로 뒤집혀 어둠 속으로
- 88~91 청문회 탁자의 흰 이름표 → 97 'CEO' 이름표가 넘어지고 → 99 '이사회 의장' 이름표가 넘어지고, '임시 CEO' 이름표가 무라티 앞에
"""
from ._kit import I
from ._oa import V, num
from ._oa_nx import (cine, const, dicon, dpath, flow, gate, ground, hang, mline, morph, net, orb, plane, qmark, rain, scale, space, tower,
                     trace)
from ._oa_nx import phone as nphone
from ._oa_vis_mj import label, src, word

LIGHT, GOLDT, REDT, GRAYT = "#f3efe6", "#e8c75a", "#d0655b", "#a7a296"
BLUET = "#7fb3c8"
SEN23 = "영상: 미국 상원 법사위원회 (2023.5.16)"

VIS = {}


def put(k, items, kw=None, **vk):
    VIS[k] = {"vis": V(items, **vk), "kw": kw or {}}


def G(name, t=0, **kw) -> dict:
    """이 구간 전용 조각 (web/scenes/paper_noir_g3.js 의 nxg3_<name>)."""
    return I("nxg3_" + name, t, **{"in": "none", **kw})


def fig(x, y, h, arm=0.0):
    """분필 사람 선 (발 = x, y · 키 h) — dpath 용."""
    import math
    r = h * 0.11
    head = [[round(x + r * math.cos(a / 10 * 6.283), 1), round(y - h + r + r * math.sin(a / 10 * 6.283), 1)] for a in range(11)]
    sy = y - h + 2.9 * r
    hand = (sy + h * 0.24) * (1 - arm) + (sy - h * 0.2) * arm
    return [head, [[x, y - h + 2 * r], [x, y - h * 0.42]], [[x, y - h * 0.42], [x - h * 0.13, y]], [[x, y - h * 0.42], [x + h * 0.13, y]],
            [[x, sy], [x - h * 0.18, hand]], [[x, sy], [x + h * 0.18, hand]]]


def fixed(it: dict) -> dict:
    """화면에 고정 (카메라가 다가가도 크기·자리 그대로)."""
    it["depth"] = 0
    return it


# ==================================================================================== 3장 끝 · 크기의 법칙이 낳은 것
# 73 — '계단처럼 쌓였다' (분필 칠판): 부피 = 파라미터 개수인 상자. 카메라는 바닥 가까이 다가가 있고, 계단 윤곽이 먼저 그려진 뒤
#      (점선 빈 상자 자리) GPT-1(1억 남짓) 작은 상자, GPT-2(15억) 상자가 떨어져 놓임. 셋째 계단은 화면 밖 위로 솟아 있음 (다음 비트에서 드러남)
_S1, _S2, _S3 = 40, 98.6, 482     # 한 변 = 40 × (개수 / 1억)^(1/3) : 1억 → 40, 15억 → 98.6, 1,750억 → 482
_X1, _X2, _X3, _FL = 220, 420, 1000, 800
_STAIR = [[120, _FL], [120, _FL], [_X1 - _S1 / 2, _FL], [_X1 - _S1 / 2, _FL - _S1], [_X2 - _S2 / 2, _FL - _S1], [_X2 - _S2 / 2, _FL - _S2],
          [_X3 - _S3 / 2, _FL - _S2], [_X3 - _S3 / 2, _FL - _S3], [_X3 + _S3 / 2, _FL - _S3]]
put(73, [
    dpath(0.1, [[[60, _FL], [1860, _FL]]], draw=0.9, width=3, color="#8e8a82"),
    dpath(0.2, [_STAIR[1:]], draw=1.8, width=3, color="#bdb6a6"),
    G("cube", 0, x=_X1, y=_FL, side=_S1, land=0.7, ghost=True, fall=0.6),
    G("cube", 0, x=_X2, y=_FL, side=_S2, land=1.1, ghost=True, fall=0.6),
    G("cube", 0, x=_X1, y=_FL, side=_S1, land="g1", drop=110),
    G("cube", 0, x=_X2, y=_FL, side=_S2, land="g2", drop=150),
    fixed(label(0.2, "'클수록 좋다'는 믿음의 결과", 640, 130, size=46, color=GRAYT, out="end")),
    fixed(word("stair", "계단처럼 쌓였다", 640, 230, size=72, color=LIGHT, out="end")),
    fixed(label("g1", "GPT-1 · 2018", 528, 545, size=40, color=GRAYT, out="end", dt=0.55)),
    fixed(word("g1", "1억 개 남짓", 528, 480, size=60, color=GOLDT, out="end", dt=0.55)),
    fixed(label("g2", "GPT-2 · 2019", 1060, 340, size=40, color=GRAYT, out="end", dt=0.55)),
    fixed(word("g2", "15억 개", 1060, 270, size=76, color=GOLDT, out="end", dt=0.55)),
], {"cue": {"stair": "계단처럼", "g1": "GPT-1의", "g2": "GPT-2는"}, "mus": "breakthrough",
    "cam": [(0.0, 400, 690, 2.4, 0.05)]}, group="g3cube", bg="chalk", drift=0, trans="dissolve")

# 74 — 카메라가 물러나며 GPT-3(1,750억) 상자가 떨어져 쾅 — 앞의 두 상자는 발밑의 점. '그때까지 비슷한 모델' 의 1/10 부피 점선 상자와 나란히
put(74, [
    G("cube", 0, x=_X3, y=_FL, side=_S3, land="big", drop=640, fall=0.45),
    label("big", "GPT-1", _X1, 730, size=30, color=GRAYT),
    label("big", "GPT-2", _X2, 672, size=30, color=GRAYT),
    label("big", "GPT-3 · 2020", 470, 300, size=44, color=GRAYT),
    num("big", 1750, 470, 410, size=104, color=GOLDT, suf="억 개", v0=15, roll=0.9),
    G("cube", 0, x=1645, y=_FL, side=round(_S3 / 10 ** (1 / 3), 1), land="prev", ghost=True, fall=0.9),
    label("prev", "그때까지의 비슷한 모델", 1660, 452, size=30, color=GRAYT),
    word("ten", "열 배", 1660, 360, size=80, color=LIGHT),
    dpath("ten", [[[1500, 560], [1270, 560]], [[1295, 540], [1270, 560], [1295, 580]]], draw=0.5, width=4, color=GOLDT),
], {"cue": {"g3": "GPT-3는", "big": "1,750억", "prev": "그때까지", "ten": "열"},
    "cam": [("g3", 960, 440, 1.0, 1.5)], "sfx": [{"cue": "big", "at": 0.45, "type": "thud", "gain": 0.5}]}, group="g3cube")

# 75 — (우주) GPT-3 상자 속 한 점으로 빨려 들어가면 알갱이 하나 = GPT-1 의 학습 계산. 물러나며 한 줄 100 → 한 면 1만 → 정육면체 100만
put(75, [
    space(0, seed=75, drift=3, a=0.7, n=320),
    G("mega", 0, x=1010, y=470, u=4.4, row=0.9, rdur=1.8, plane="epoch", pdur=1.5, cube=4.3, cdur=1.6, flash="mil", z0=40,
      lx=-900, ly=-110, ls=88),
    label(0.2, "GPT-1 학습 계산 = 1", 1010, 600, size=44, color=LIGHT, out=0.9),
    label(0.2, "학습에 쓴 계산", 260, 250, size=44, color=GRAYT),
    label("g4", "GPT-1 → GPT-4", 330, 450, size=44, color=LIGHT),
    label("epoch", "에포크 AI 추정", 260, 520, size=40, color=GRAYT),
    word("mil", "넘게", 260, 620, size=70, color=GOLDT),
    src(0, "데이터: Epoch AI (CC BY 4.0)"),
], {"cue": {"epoch": "에포크", "g4": "GPT-4까지", "mil": "100만"}}, trans="zoom", zoomAt=[1100, 660])

# 76 — GPT-4 한 번 학습에 1억 달러 넘게 (와이어드): 올트먼 영상(화면 가득) 위 오른쪽에 금화 기둥이 쌓여 오름
put(76, [
    cine(0, 960, 440, 1920, 880, clip="b_altman23", zoom=(1.0, 1.1), feather=0.08, letterbox=True, fx=0.42),
    I("shade", 0, side="right", a=0.62, span=0.42),
    label(0.3, "샘 올트먼 · 2023.5 상원", 380, 120, size=38, color="#d9d3c4"),
    label("gpt4", "GPT-4 한 번 학습", 1560, 130, size=42, color="#d9d3c4"),
    G("coins", 0, x=1560, y=800, cols=[[-140, 18], [0, 26], [140, 15]], cw=64, at="gpt4", each=0.034),
    num("cost", 1, 1560, 250, size=110, suf="억 달러+", color=GOLDT, v0=0),
    label("more", "“The process cost over $100 million.”", 1560, 318, size=30, color="#d9d3c4"),
    label("more", "와이어드 · 2023.4.17", 1560, 370, size=34, color="#d9d3c4", dt=0.3),
    src(0, "영상: 미국 상원 법사위 2023.5.16"),
], {"cue": {"gpt4": "GPT-4", "cost": "1억", "more": "들었습니다."}, "hero": True}, trans="dissolve")

# 77 — (분필 칠판) 딥마인드가 셈법을 바로잡음: 모델 상자 옆 빈자리에 빨간 교정 표시(∧) → 상자가 두 배(부피)로 → '읽힐' 에서 그 자리에 책 더미가 놓여 두 배로, 둘을 잇는 금빛 쌍화살표
put(77, [
    dpath(0.1, [[[200, 740], [1720, 740]]], draw=0.8, width=3, color="#8e8a82"),
    G("cube", 0, x=580, y=740, side=230, side2=290, grow="size2", land=0.3, drop=0, fall=0.6, color="ivory"),
    label("dm", "딥마인드 · 친칠라 논문 2022.3", 960, 110, size=44, color=GRAYT),
    dpath("fix", [[[1240, 800], [1340, 752], [1440, 800]]], draw=0.5, width=7, color=REDT),
    dpath("fix", [[[1200, 360], [1200, 700]], [[1480, 360], [1480, 700]]], draw=0.6, width=3, color="#8e8a82"),
    label("fix", "셈법을 바로잡음", 960, 200, size=50, color=REDT),
    word("size2", "모델 크기 ×2", 580, 300, size=66, color=LIGHT),
    G("books", "text2", x=1340, y=740, n=4, n2=8, grow=0.7, bw=250, bh=40),
    word("text2", "읽을 글 ×2", 1340, 300, size=66, color=REDT),
    dpath("both", [[[910, 560], [1170, 560]], [[940, 535], [910, 560], [940, 585]], [[1140, 535], [1170, 560], [1140, 585]]], draw=0.6, width=5, color=GOLDT),
    label("both", "함께", 1040, 520, size=44, color=GOLDT),
], {"cue": {"dm": "딥마인드가", "fix": "바로잡았습니다.", "size2": "모델을", "text2": "읽힐", "both": "늘려야"}, "mus": "signal"},
    bg="chalk", trans="dissolve")

# 78 — 친칠라(작은 동물, 700억) vs 고퍼(네 배 큰 동물, 2,800억): 같은 계산(같은 번개), 친칠라 옆 책은 네 배로 쌓이고 → '이겼습니다' 에서 친칠라에 금빛, 고퍼는 흐려짐
put(78, [
    G("critter", 0.2, x=430, y=730, kind="chin", scl=1.45, draw=1.2, win="win"),
    G("books", 0.6, x=780, y=740, n=2, n2=8, grow="four", bw=170, bh=28, seed=8),
    G("critter", 0.8, x=1400, y=730, kind="goph", scl=2.1, draw=1.4, lose="win"),
    G("books", 1.2, x=1810, y=740, n=2, bw=150, bh=28, seed=3, dim="win"),
    label("chin", "친칠라", 430, 320, size=50, color=LIGHT),
    label("big", "고퍼 (네 배 큰 모델)", 1400, 350, size=46, color=GRAYT),
    dicon("same", "oa_bolt", 430, 200, s=0.38, draw=0.5, color=GOLDT),
    dicon("same", "oa_bolt", 1400, 230, s=0.38, draw=0.5, color=GOLDT, dt=0.2),
    dpath("same", [[[520, 200], [1310, 215]]], draw=0.8, width=2.5, color="#8e8a82", dt=0.3),
    label("same", "같은 계산", 920, 180, size=48, color=GOLDT),
    label("four", "글 ×4", 780, 400, size=48, color=REDT, dt=0.6),
    word("win", "이겼다", 930, 330, size=84, color=GOLDT),
], {"cue": {"chin": "친칠라는", "same": "같은", "four": "네", "big": "큰", "win": "이겼습니다."}}, trans="dissolve")

# 79 — 땅 밑 '글의 지층' (뒤의 '데이터 = 화석 연료' 장면의 복선): 관을 타고 글자가 올라가 모델 상자로 들어가고 관 끝 둘레의 글자는 비어 감,
#      '함께' 에 상자가 커지고, '뒤에서' 에 금빛 책갈피 끈이 지층에 꽂힘
put(79, [
    space(0, seed=79, drift=3, a=0.6, n=260),
    G("strata", 0, gy=380, x0=660, x1=1860, bot=800, px=1250, flow=0.4, grow="with"),
    label(0.2, "크기만이 아니라", 380, 330, size=46, color=GRAYT),
    word("text", "글의 양", 380, 450, size=100, color=GOLDT),
    label("with", "함께 늘려야", 380, 545, size=44, color=LIGHT),
    G("ribbon", 0, x=1690, y=372, at="later", len=240, bw=34),
    label("later", "뒤에서 다시", 1690, 330, size=46, color=GOLDT),
], {"cue": {"text": "글의", "with": "함께", "later": "뒤에서"}}, trans="dissolve")

# 80 — (분필 칠판) 첫 장면의 '믿음 한 가닥' 을 부름: 직선이 보여 준 것은 '덜 틀린다' 까지 (왼쪽 벼랑) — 건너편 '똑똑해진다' 사이는 골짜기,
#      '믿음이고' 에서 금실이 골짜기를 건너고, '사업의 언어' 에서 그 실 가운데에 불 켜진 문이 매달리며 금화가 실을 타고 감 (문 1번째 부름)
put(80, [
    G("bridge", 0, line=0.3, right="smart", belief="belief", biz="biz"),
    label(0.4, "직선이 보여 준 것", 420, 140, size=40, color=GRAYT),
    word("less", "덜 틀린다", 430, 670, size=72, color=LIGHT),
    label("less", "손실 ↓", 430, 760, size=40, color=GRAYT),
    orb("smart", 1480, 420, r=46),
    word("smart", "똑똑해진다", 1490, 670, size=72, color=GOLDT),
    label("belief", "믿음", 960, 450, size=56, color=GOLDT),
    label("log", "올트먼의 로그 문장", 960, 140, size=44, color=GRAYT),
    word("biz", "사업의 언어", 960, 245, size=76, color=REDT),
], {"cue": {"less": "'덜", "smart": "똑똑해지는", "belief": "믿음이고,", "log": "로그", "biz": "사업의"}}, bg="chalk", trans="dissolve")

# 81 — (80 의 매달린 문 속으로 빨려 들어가며) 계산 능력 = 미래의 화폐: 분필 칩이 '미래의' 에서 금화로 찍혀 나와 돌고, '귀한' 에서 가장 높은 받침대 위 조명 속으로 (옆 받침대엔 금괴·기름)
put(81, [
    G("coin", 0, x=960, y=470, mint="cur", rare="rare", maybe="maybe", r=158),
    label(0.1, "샘 올트먼 · 렉스 프리드먼 팟캐스트 #419", 960, 110, size=38, color=GRAYT),
    label("comp", "계산 능력", 960, 720, size=48, color=LIGHT, out="cur"),
    word("cur", "미래의 화폐", 1530, 380, size=84, color=GOLDT),
    label("cur", "“the currency of the future”", 1530, 465, size=32, color=GRAYT, dt=0.4),
    word("rare", "가장 귀한 자원", 390, 380, size=70, color=LIGHT),
    label("maybe", "될지도 모른다", 390, 465, size=44, color=GRAYT),
    src(0, "렉스 프리드먼 팟캐스트 #419 (2024.3.18)"),
], {"cue": {"comp": "계산", "cur": "미래의", "rare": "귀한", "maybe": "될지도"}}, trans="zoom", zoomAt=[960, 783])

# 82 — (우주 + 원근 땅) 10배 눈금 그래프 판이 땅에 누워 있고 그 위 직선(재어 본 구간)이 지평선 쪽으로 뻗음. 앞으로 나아가면 판은 발밑으로 지나가고,
#      판 밖은 점선이 안개 속으로 — '어디까지' 에 소실점의 물음표
put(82, [
    space(0, seed=82, drift=5, a=0.9),
    ground(0, hy=400, vx=1180, speed=0.18, a=0.7),
    G("ray", 0, vx=1180, hy=400, X=-1.45, zf0=6, v=0.85),
    word(0.3, "아직 아무도 답하지 못한 질문", 620, 170, size=58, color=LIGHT),
    I("text", "where", s="?", x=1180, y=370, size=160, font="serif", color=GOLDT, enter="fade", dur=0.8),
    word("where", "이 직선은 어디까지?", 620, 280, size=66, color=GOLDT),
], {"cue": {"hid": "숨어", "where": "어디까지"}, "mus": "winter"}, trans="black")

# 83 — 사람 평생 약 10억 낱말 = 글자 탑 하나 (카메라가 다가가 있음, 왼쪽은 수츠케버 사진) → 'GPT-3가' 에서 물러나며 탑 300개가 물결처럼 솟음
_FX, _FY = 1380, 760                               # 사람 몫 탑 (맨 앞 오른쪽) 바닥
_FIG = fig(1455, 760, 112)
put(83, [
    G("field", 0, ox=_FX, oy=_FY, one=0.4, rise="g3"),
    dpath(0.3, _FIG, draw=0.8, width=3.2, color=LIGHT),
    fixed(cine(0, 540, 450, 900, 780, img="sutskever", zoom=(2.7, 2.95), fx=0.6, fy=0.66, feather=0.22, out="g3", odur=0.6)),
    fixed(label(0.4, "일리야 수츠케버", 540, 110, size=44, color=LIGHT, out="g3")),
    fixed(label("said", "수츠케버의 말", 1460, 220, size=38, color=GRAYT, out="g3")),
    fixed(word("bil", "사람 평생 약 10억 낱말", 1440, 330, size=56, color=GOLDT, out="g3")),
    label("tok", "GPT-3 · 3,000억 토큰", 640, 150, size=46, color=LIGHT),
    label("x300", "단순히 견주면", 1580, 180, size=40, color=GRAYT),
    word("x300", "300배", 1580, 300, size=120, color=GOLDT),
    label("x300", "사람 평생", 1520, 560, size=38, color=GOLDT, dt=0.3),
    src(0, "Photo: Steve Jurvetson, CC BY 2.0", out="g3"),
], {"cue": {"bil": "10억", "said": "말한", "g3": "GPT-3가", "tok": "3,000억", "x300": "300배입니다."}, "hero": True,
    "cam": [(0.0, 1180, 614, 2.2, 0.05), ("g3", 960, 440, 1.0, 1.6)]}, drift=0, trans="dissolve")

# 84 — 같은 자리(컷): '기계는' 에서 탑 300개가 식어 흐려지고, '배우지' 에서 카메라가 사람 쪽으로 다가가며 사람 머리에만 불,
#      '차이는' 에 붉은 ≠, '끝에서' 에 금빛 책갈피 끈이 내려옴 (79 와 같은 표시 = '뒤에서 다시')
put(84, [
    G("field", 0, ox=_FX, oy=_FY, one=-9, rise=-9, dim="mach"),
    dpath(0, _FIG, draw=0.01, width=3.2, color=LIGHT, glow="learn", glowX=1455, glowY=760 - 112 + 12, glowR=110),
    fixed(word("learn", "사람처럼 배우지 못한다", 620, 170, size=60, color=LIGHT)),
    fixed(label("mach", "3,000억 토큰을 읽은 기계", 620, 250, size=40, color=GRAYT)),
    fixed(I("text", "diff", s="≠", x=870, y=600, size=170, font="serif", color=REDT, enter="fade", dur=0.5)),
    fixed(label("diff", "이 차이", 870, 680, size=46, color=REDT)),
    fixed(G("ribbon", 0, x=1490, y=0, at="end", len=300, bw=36)),
    fixed(label("end", "끝에서 다시", 1690, 250, size=44, color=GOLDT)),
], {"cue": {"mach": "기계는", "learn": "배우지", "diff": "차이는", "end": "끝에서"}, "cam": [("learn", 1290, 600, 1.6, 1.6)]}, trans="cut")

# ==================================================================================== 4장 · 정점과 닷새
# 85 — 4장 표지(우주, 2.4초) → 첫 부분의 그 휴대폰이 이번엔 대화를 함: 내 말이 쳐지고, 기계의 답이 낱말 하나씩 (새 낱말은 금빛) · '챗GPT'
put(85, [
    space(0, seed=41, drift=4),
    label(0.1, "4장", 960, 330, size=64, color=GRAYT, out=2.4),
    word(0.3, "정점과 닷새", 960, 470, size=120, color="#ffffff", out=2.4),
    G("chat", 2.65, x=700, y=440, w=420, user=0.15, reply=1.25, per=0.3, fs=34),
    label(2.6, "2022.11.30", 1390, 330, size=52, color=LIGHT),
    label("talk", "대화하는 모델", 1390, 600, size=46, color=GRAYT),
    word("chat", "챗GPT", 1390, 480, size=130, color=GOLDT),
], {"cue": {"talk": "대화하는", "chat": "챗GPT였습니다."}, "hook_cue": "chat", "amb": ("room", 0.12)}, dark=True, trans="black")

# 86 — (NASA 밤 지구) 공개 닷새 만에 100만 명: 닷새 점이 차는 동안 지구 위에 금빛 말풍선 불빛이 번져 나감 (점점 빠르게)
put(86, [
    cine(0, 960, 440, 1920, 880, clip="nasa_asia", zoom=(1.0, 1.08), feather=0.05, leak=False, grade="brightness(1.25) contrast(1.15) saturate(1.05)"),
    G("sparks", 0, cx=960, cy=440, R=400, t0=0.3, t1=6.4, n=340, days=[330, 220, 56], dStart=0.2, dEnd="mil"),
    label(0.2, "공개 닷새 만에", 330, 320, size=46, color=GRAYT),
    num("mil", 100, 330, 440, size=118, color=GOLDT, suf="만 명", v0=0, roll=0.9),
    label("talk", "수많은 사람이 한꺼번에", 330, 540, size=40, color=LIGHT),
    src(0, "영상: NASA Scientific Visualization Studio"),
], {"cue": {"mil": "100만", "talk": "수많은"}}, trans="dissolve")

# 87 — (청사진) 2019년의 가는 관(10억 달러) 아래로 2023.1 굵은 관이 이어 붙고(지름 √10배 = 넓이 10배), 금빛이 흘러 오픈AI 쪽 탱크가 차오름
put(87, [
    G("pipe", 0, ext="ext", more="more", ten="ten"),
    word(0.1, "마이크로소프트", 330, 205, size=54, color=LIGHT),
    word(0.2, "오픈AI", 1590, 205, size=54, color=LIGHT),
    label(0.4, "2019.7.22 · 10억 달러", 960, 300, size=34, color=GRAYT),
    label("ext", "2023.1 · 협력 연장", 960, 675, size=44, color=LIGHT),
    label("more", "수십억 달러", 960, 470, size=48, color=LIGHT, out="ten"),
    num("ten", 100, 960, 470, size=96, color=GOLDT, suf="억 달러", v0=10, roll=0.8),
    label("bodo", "(보도에 따르면)", 960, 770, size=38, color=GRAYT),
], {"cue": {"ext": "연장하며", "more": "수십억", "bodo": "보도에", "ten": "100억"}}, bg="blueprint", trans="dissolve")

# 88 — 3월 GPT-4 (75 의 100만 알갱이 상자가 다시) → '5월' 컷: 청문회 탁자의 흰 이름표 → '처음으로' 컷: 자리에 앉은 올트먼 (화면 가득)
put(88, [
    G("mega", 0, x=1010, y=470, u=4.4, row=-9, plane=-9, cube=-9, flash=0.3, out="may", odur=0.2),
    word("gpt4", "GPT-4 · 2023.3", 1010, 110, size=60, color=GOLDT, out="may", odur=0.2),
    cine("may", 960, 440, 1920, 880, clip="sen23_altman", zoom=(2.5, 2.7), fx=0.82, fy=1.0, feather=0.08, letterbox=True, fin=0.08, out="first",
         odur=0.1),
    label("may", "2023.5.16", 420, 130, size=48, color="#d9d3c4", out="first", odur=0.1),
    cine("first", 960, 440, 1920, 880, clip="sen23_altman", zoom=(1.12, 1.0), fx=0.5, fy=0.4, feather=0.08, letterbox=True, fin=0.08, kb=3),
    label("first", "샘 올트먼 · 2023.5.16 미국 상원 법사위원회", 560, 120, size=38, color="#d9d3c4"),
    word("sen", "첫 청문회", 1560, 760, size=72, color=LIGHT),
    I("shade", "first", side="bottom", a=0.5, span=0.3),
    src("may", SEN23),
], {"cue": {"gpt4": "GPT-4가", "may": "5월", "first": "처음으로", "sen": "상원"}, "hero": True, "amb": ("room", 0.14)}, trans="dissolve")

# 89 — 블루먼솔 개회사(화면 가득): '목소리로' 에서 금빛 소리 물결이 흐르고, 'AI가' 에서 물결이 각진 붉은 디지털 물결로 바뀜
put(89, [
    cine(0, 960, 440, 1920, 880, clip="sen23_open", zoom=(1.0, 1.1), feather=0.08, letterbox=True),
    I("shade", 0, side="bottom", a=0.6, span=0.38),
    label("rich", "리처드 블루먼솔 · 소위원장 · 개회사", 480, 120, size=38, color="#d9d3c4"),
    G("wave", 0, x=960, y=690, w=1500, A=62, on="voice", ai="ai"),
    word("ai", "AI가 복제한 목소리", 960, 560, size=66, color=REDT),
    src(0, SEN23),
], {"cue": {"rich": "리처드", "voice": "목소리로", "ai": "AI가"}, "hero": True, "amb": ("room", 0.14)}, trans="cut")

# 90 — (분필 칠판) 원고도 챗GPT가: 종이 한 장의 글줄이 금빛 커서(85 의 그 커서)로 저절로 쳐짐
put(90, [
    G("page", 0, x=1260, y=440, w=500, h=660, lines=11, at=0.15, per=0.2, rot=0.03),
    label(0.1, "“written by ChatGPT”", 560, 330, size=40, color=GRAYT),
    word("gpt", "원고도 챗GPT가", 560, 440, size=76, color=LIGHT),
    I("underline", "gpt", dt=0.5, x=560, y=485, w=540, color=GOLDT, width=8),
    label(0.3, "청문회 기록 S. Hrg. 118-037", 560, 570, size=36, color=GRAYT),
], {"cue": {"gpt": "챗GPT가"}, "amb": ("room", 0.1)}, bg="chalk", trans="dissolve")

# 91 — 올트먼(화면 가득, 얼굴로 다가감): '잘못될' 에서 인용, '분명히' 에서 금빛 밑줄
put(91, [
    cine(0, 960, 440, 1920, 880, clip="sen23_altman2", zoom=(1.0, 1.32), fx=0.3, fy=0.18, kb=7.5, feather=0.08, letterbox=True),
    I("shade", 0, side="left", a=0.62, span=0.45),
    label(0.3, "샘 올트먼 · 2023.5.16", 360, 120, size=38, color="#d9d3c4"),
    label("wrong", "“it can go quite wrong”", 470, 600, size=40, color="#d9d3c4"),
    word("wrong", "상당히 잘못될 수 있다", 470, 695, size=64, color=REDT),
    I("underline", "clear", x=470, y=730, w=660, color=GOLDT, width=8),
    src(0, "미국 상원 법사위원회 (2023.5.16) · 기록 S. Hrg. 118-037"),
], {"cue": {"wrong": "잘못될", "clear": "분명히"}, "hook_cue": "wrong", "hero": True, "amb": ("room", 0.12)}, trans="dissolve")

# 92 — (분필 칠판) 사진이 '두려운' 에서 분필 선 그림으로 → 그에게서 물결이 퍼짐: 우리 → 이 분야 → 이 산업 → 세상(지구)에 닿아 붉게 번짐
put(92, [
    trace(0, 400, 430, 640, 600, img="st_sen23_altman2", at="fear", dur=1.1, zoom=(1.35, 1.42), fx=0.47, fy=0.3),
    G("rings", 0, ox=400, oy=330, rs=[[300, "us"], [460, "field"], [620, "ind"], [880, "world"]], gx=1520, gy=430, gr=240, world="world", harm="harm"),
    label(0.2, "가장 두려운 것은", 400, 100, size=44, color=GRAYT),
    label("us", "우리", 720, 470, size=46, color=LIGHT),
    label("field", "이 분야", 870, 560, size=46, color=LIGHT),
    label("ind", "이 산업", 1010, 650, size=46, color=LIGHT),
    label("world", "세상", 1520, 165, size=50, color=LIGHT),
    word("harm", "큰 해", 1520, 770, size=80, color=REDT),
    label("harm", "“significant harm to the world”", 1520, 95, size=30, color=GRAYT, dt=0.5),
    src(0, SEN23),
], {"cue": {"fear": "두려운", "us": "우리,", "field": "분야와", "ind": "산업이", "world": "세상에", "harm": "해를"}, "hero": True, "amb": ("room", 0.1)},
    bg="chalk", trans="dissolve")

# 93 — (우주) 지금까지의 사건이 빛나는 계단이 되고 한 사람이 뛰어 오름 · '세계가' '의회가' 에서 사방의 조명이 꼭대기로 · '높은' 에서 금빛
_ST = [[240, 720], [540, 612], [840, 504], [1140, 396], [1440, 288]]
_STL = ["2022.11.30 · 챗GPT", "닷새 · 100만 명", "2023.1 · 100억 달러", "2023.3 · GPT-4", "2023.5.16 · 상원"]
put(93, [
    space(0, seed=93, drift=4, a=0.85),
    G("steps", 0, steps=_ST, sw=260, climb="ceo", top="top", beams=[[-120, 160, "world"], [260, 980, "world"], [2060, 940, "congress"]]),
    *[label(round(0.35 + i * 0.28, 2), s, x + 130, y + 46, size=32, color=GRAYT if i < 4 else LIGHT) for i, ((x, y), s) in enumerate(zip(_ST, _STL))],
    word("world", "세계가 주목하는 회사", 560, 170, size=56, color=LIGHT),
    word("congress", "의회가 묻는 CEO", 560, 270, size=56, color=LIGHT),
    word("top", "가장 높은 곳", 1240, 120, size=64, color=GOLDT),
], {"cue": {"world": "세계가", "congress": "의회가", "ceo": "CEO.", "top": "높은"}, "cam": [("top", 960, 400, 1.06, 1.5)]}, trans="dissolve")

# 94 — (93 꼭대기의 사람 속으로 빨려 들어가며 · 청사진) 데브데이 무대: 무대·화면이 그려지고 객석이 차고, '무대에서' 조명 속 한 사람, '1억' 에서 화면에 주간 1억 명 + 객석의 불빛
put(94, [
    G("stage", 0, lit="stage", crowd=0.6, scr=[["OpenAI DevDay", "dev", "light", 70], ["주간 1억 명", "eok", "gold", 100]], phones="eok"),
    label(0.2, "2023.11.6 · 첫 개발자 행사", 960, 100, size=44, color=LIGHT),
    label("alt", "샘 올트먼", 1130, 500, size=40, color=LIGHT),
], {"cue": {"dev": "데브데이", "stage": "무대에서", "alt": "올트먼은", "eok": "1억"}, "hook_cue": "eok", "amb": ("cheer", 0.12)},
    bg="blueprint", drift=0, trans="zoom", zoomAt=[1645, 331])

# 95 — 같은 무대(컷): '11일' 에 화면이 붉게 바뀌고, '닷새' 에 붉은 다섯 줄, '뒤집혔습니다' 에서 무대가 통째로 뒤집혀 어둠 속으로 떨어짐
put(95, [
    G("stage", 0, pre=True, scr=[["주간 1억 명", -9, "gold", 100], ["11일 뒤", "d11", "red", 100]], tally="five", flip="flip"),
], {"cue": {"d11": "11일", "five": "닷새", "flip": "뒤집혔습니다."}, "hook_cue": "five",
    "sfx": [{"cue": "flip", "type": "whoosh", "dur": 0.8, "gain": 0.4}]}, bg="blueprint", drift=0, trans="cut")

# 96 — (분필 칠판) 닷새 달력 다섯 칸이 그려지고 '17일' 금색, '정오' 에 분필 시계 바늘이 12시에 멈춤, '짧은' 에서 짧은 발표문이 저절로 쳐짐
_CX, _CY = [960 + (i - 2) * 230 for i in range(5)], 200
_DAYS = [("17", "금", LIGHT), ("18", "토", BLUET), ("19", "일", REDT), ("20", "월", LIGHT), ("21", "화 밤", LIGHT)]


def _box(cx, cy, w=200, h=150):
    return [[cx - w / 2, cy - h / 2], [cx + w / 2, cy - h / 2], [cx + w / 2, cy + h / 2], [cx - w / 2, cy + h / 2], [cx - w / 2, cy - h / 2]]


put(96, [
    *[dpath(0.2, [_box(_CX[i], _CY)], draw=0.8, width=3, dt=i * 0.15) for i in range(5)],
    I("text", "day", s="17", x=_CX[0], y=_CY + 18, size=78, font="serif", color=LIGHT),
    I("text", "day", s="금", x=_CX[0], y=_CY + 62, size=34, font="hand", color=GRAYT),
    I("rect", "day", x=_CX[0], y=_CY, w=212, h=162, color=GOLDT, width=5),
    label(0.4, "2023.11", _CX[0] - 150, _CY - 105, size=36, color=GRAYT),
    G("clock", 0.3, x=580, y=580, r=175, noon="noon"),
    label("noon", "금요일 정오 무렵", 580, 805, size=42, color=LIGHT),
    G("page", "short", x=1300, y=590, w=460, h=330, lines=3, at=0.1, per=0.3, rot=0.02, seed=4),
    label("board", "오픈AI 이사회", 1300, 385, size=42, color=GRAYT),
    word("short", "짧은 발표문", 1300, 810, size=60, color=LIGHT),
], {"cue": {"day": "17일", "noon": "정오", "board": "이사회는", "short": "짧은"}, "mus": "winter"}, bg="chalk", dark=True, trans="black")

# 97 — 발표문의 한 줄: 'not consistently candid' 가 붉게 칠해지고 → 'CEO에서' 올트먼 앞에 흰 이름표가 올라왔다가 '물러나게' 에서 넘어지고 사진이 어두워짐
put(97, [
    cine(0, 560, 420, 640, 760, img="altman22", zoom=(1.3, 1.38), fx=0.55, fy=0.42, feather=0.16),
    G("dim", 0, x0=240, y0=40, w=640, h=760, a=0.55, at="out", d=1.0),
    label(0.3, "샘 올트먼 · 2022년 11월 사진", 560, 70, size=32, color=GRAYT),
    G("page", 0, x=1370, y=360, w=560, h=470, lines=7, at=-9, rot=0.02, seed=9, quote=[3, "not consistently candid", "candid"], qs=34,
      hl=[3, "candid"]),
    label(0.2, "오픈AI 이사회 발표문 · 2023.11.17", 1370, 75, size=34, color=GRAYT),
    word("candid", "일관되게 솔직하지 않았다", 1370, 700, size=62, color=LIGHT),
    G("plate", 0, x=560, y=790, label="CEO · 샘 올트먼", fs=40, pw=420, up="ceo", fall="out"),
    label("out", "CEO 해임", 560, 640, size=56, color=REDT, dt=0.5),
    src(0, "Photo: Village Global (Flickr), CC BY 2.0"),
], {"cue": {"candid": "솔직하지", "ceo": "CEO에서", "out": "물러나게"}}, dark=True, trans="dissolve")

# 98 — (청사진) 이사회 자리 배치도: 여섯 자리가 하나씩 → '공동' 에서 한 자리가 실제 얼굴(수츠케버)로 커지고 나머지는 흐려짐
put(98, [
    G("board", 0, six="six", hl="co", hi=1, img="sutskever", zoom=11, fx=0.6, fy=0.605, R2=128),
    label(0.2, "이사회 6명", 960, 95, size=44, color=LIGHT),
    word("ilya", "일리야 수츠케버 · 공동 창업자", 960, 545, size=56, color=REDT),
    src("co", "Photo: Steve Jurvetson, CC BY 2.0"),
], {"cue": {"six": "여섯", "co": "공동", "ilya": "일리야"}, "hook_cue": "ilya"}, bg="blueprint", dark=True, trans="dissolve")

# 99 — 브록먼: '의장' 에 '이사회 의장' 이름표가 올라오고 '밀려난' 에 넘어짐 → '떠났고' 에 사진이 왼쪽으로 빠지고 빈 의자 →
#      무라티: '임시' 에 '임시 CEO' 이름표 (97 의 그 이름표가 새 사람 앞에)
_CHAIR = [[[520, 250], [520, 740]], [[520, 500], [720, 500], [720, 740]], [[490, 250], [560, 250]], [[520, 330], [560, 330]], [[520, 410], [560, 410]]]
put(99, [
    cine(0.2, 600, 400, 600, 700, img="brockman", zoom=(1.0, 1.06), feather=0.18, out="left", odur=0.9, leave="fly"),
    label(0.6, "그레그 브록먼 · 공동 창업자", 600, 90, size=40, color=LIGHT, out="left"),
    G("plate", 0, x=600, y=790, label="이사회 의장", fs=40, pw=380, up="chair", fall="push"),
    label("push", "의장에서 밀려난 뒤 사임", 600, 650, size=44, color=REDT, out="left"),
    dpath("left", _CHAIR, draw=1.0, width=5, color="#bdb6a6", dt=0.5),
    cine("mira", 1320, 400, 600, 700, img="murati", feather=0.18, zoom=(2.0, 2.1), fx=0.68, fy=0.22),
    label("mira", "미라 무라티", 1320, 90, size=40, color=LIGHT),
    G("plate", 0, x=1320, y=790, label="임시 CEO", fs=46, pw=360, up="temp"),
    src(0, "Image: The Simulation #361, CC BY 3.0 · Photo: SWinxy, CC BY 4.0"),
], {"cue": {"chair": "의장", "push": "밀려난", "left": "떠났고,", "mira": "무라티가", "temp": "임시"}, "hero": True}, dark=True, trans="dissolve")


# ---- 스스로 점검: nxg3_ 조각의 cue 값(문자)이 그 비트의 cue 에 있는지 (엔진은 t·out 만 검사하므로)
_CUE_PARAMS = {"land", "grow", "dim", "row", "plane", "cube", "flash", "at", "mint", "rare", "maybe", "line", "right", "belief", "biz", "flow", "mark",
               "rise", "one", "user", "reply", "t0", "t1", "dStart", "dEnd", "ext", "more", "ten", "on", "ai", "world", "harm", "climb", "top",
               "lit", "crowd", "phones", "tally", "flip", "noon", "up", "fall", "six", "hl", "win", "lose", "glow"}


def _selfcheck():
    for k, v in VIS.items():
        cues = set((v["kw"].get("cue") or {}).keys())
        for it in v["vis"]["items"]:
            for key, val in it.items():
                vals = []
                if key in _CUE_PARAMS and isinstance(val, str):
                    vals = [val]
                elif key in ("scr", "rs"):
                    vals = [r[1] for r in val if isinstance(r[1], str)]
                elif key == "beams":
                    vals = [r[2] for r in val if isinstance(r[2], str)]
                elif key in ("quote", "hl") and isinstance(val, list) and isinstance(val[-1], str):
                    vals = [val[-1]]
                for c in vals:
                    assert c in cues, f"g3 k={k}: {it['type']}.{key} = '{c}' 가 cue 에 없음 ({sorted(cues)})"
        for c in (v["kw"].get("cam") or []):
            assert not isinstance(c[0], str) or c[0] in cues, f"g3 k={k}: cam cue '{c[0]}' 없음"
        hc = v["kw"].get("hook_cue")
        assert hc is None or hc in cues, f"g3 k={k}: hook_cue '{hc}' 없음"


_selfcheck()
