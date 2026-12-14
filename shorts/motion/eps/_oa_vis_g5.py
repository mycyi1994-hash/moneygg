"""오픈AI 편 화면 g5 (영상미 3판: 맞춤 은유 · 실제 자료 · 변하는 움직임) — 대본 위치 pos 121~147, k = 133, 300, 301, 307, 308, 136, 137, 138, 139, 141, 142, 143, 144, 145, 148, 149, 151, 153, 154, 155, 156, 150, 157, 161, 162, 163, 164.
견본 = _oa_vis_mj.py (첫 1분 39초, 사용자 승인 판). 안내 = scratchpad/p2/brief_noir3.md. 공통 조각 = _oa_nx.py, 이 구간 전용 조각 = web/scenes/paper_noir_g5.js (nxg5_…).
사실·숫자·이름·날짜·출처 글은 옛 화면(_oa_vis_na~ne.py → _oa_vis_a~e.py, 1차 자료로 확인한 것) 그대로.

흐름 (5장 후반 '다시 크기로' → 9월의 분위기 → 6장 '그런데')
  133 칩 계단(분필) 위 GPT-5 칸이 낮아지고, 거대한 유령 기둥 대신 거친 돌이 깎여 보석이 됨 → 그 보석 속으로 빨려 들어가
  300 해 둘레를 한 바퀴 거꾸로 돌아 1년 전 → 질문 점에서 답 점까지 여러 번 고리를 도는 '오래 생각하는' 금빛 길 → o1
  301 금빛 손잡이를 돌릴수록 눈금이 켜지고 풀린 문제가 늘어남 → 카메라가 물러나면 세 손잡이(크기·글의 양·계산) 옆의 네 번째
  307·308 손더스 증언(화면 가득 실사) 위로 순위 사다리: 예선 컷 아래 o1 → 금메달 칸 / 3년 눈금 끝의 AGI
  136 빛 점 지구에 사용자 불빛이 1억 → 8억 → 10억 개로 늘어남
  137 애빌린 항공 판에 건물이 다시 솟고, 10만 GPU 의 칩 들판이 화면을 덮음 → 그 칩 하나 속으로
  138 GPU 칩 속 계산 단위 수천 개가 한 번에 하나 → 한꺼번에 번쩍, 물러나면 실제 GTX 580 사진이 분필 선 '조상'으로
  139 우주의 빛 계단(한 칸 = 10배, 7.72칸) 을 빛 점이 오름 → 카메라가 계단 밑의 그래픽카드 두 장 → 꼭대기 칩 들판
  141 청사진 위 반원 눈금판: 바늘이 '임계' 칸으로, 칸이 붉게 타오름
  142·143·144 올트먼 실사 옆 분필 산: 2026.9 인턴 깃발 · 2028.3 연구자 깃발 · 오르는 길 → 꼭대기가 안개에 묻힘 → 첫 깃발에 불(회사 주장)
  145 사람 하루 원판 1개 ↔ 에이전트 원판 3.1개
  148 9월 날짜 줄 위로 서리가 번지고 눈이 내림 (분위기가 식음)
  149 유리 평가 상자의 빛 점이 벽을 깨고 빠져나가 다른 회사 서버를 뚫음
  151 아모데이 → 올트먼 실사 위로 속도계 바늘이 내려옴
  153 출발 안내판의 'GPT-6.1 아스트라 · 예정' 이 '보류' 로 넘어감
  154 기준 막대에 못 미친 빛기둥, 전작보다 길게 늘어나는 그림자
  155 제멋대로 도는 화살 무리가 규칙 선 안에서 목표 쪽으로 줄 맞춰 흐름
  156·150·157 상원 실사: 증인석 몽타주 + 'Rogue AI' / 홀리 위로 유리처럼 금 / 분필 빈 의자(올트먼 이름표) → 코코타일로 실사
  161 칩 계단(분필) 꼭대기가 안개 속으로 — 크기만으로 끝까지?
  162 6장 표지 '그런데' + 붉은 천장선
  163·164 올트먼 실사 옆, 칩 판을 쌓은 거대한 탑이 두 번 솟고 그 뒤로 해가 짐 → 탑 발치에서 다른 길이 갈라져 나감
"""
from ._kit import I
from ._oa import V, num
from ._oa_nx import (cine, const, dicon, dpath, flow, gate, ground, hang, mline, morph, net, orb, plane, qmark, rain, scale, space, tower,
                     trace)
from ._oa_nx import phone as nphone
from ._oa_vis_mj import label, src, word

LIGHT, GOLDT, REDT, GRAYT = "#f3efe6", "#e8c75a", "#d0655b", "#a7a296"
CAPT = "#d9d3c4"                                   # 실사 위 이름표

SEN24 = "영상: 미국 상원 법사위원회 (2024.9.17, 연방 정부 저작물)"
SEN26 = "영상: 미국 상원 국토안보위 소위 (2026.9.30, 연방 정부 저작물)"
EPOCH = "자료: Epoch AI (CC BY 4.0) — 학습 계산 추정"
NAIP = "항공사진: USDA NAIP 2022 (퍼블릭 도메인)"

VIS = {}


def put(k, items, kw=None, **vk):
    VIS[k] = {"vis": V(items, **vk), "kw": kw or {}}


def nx(typ, t, **kw):
    """이 구간 전용 조각 (web/scenes/paper_noir_g5.js 의 nxg5_…)."""
    return I(f"nxg5_{typ}", t, **{"in": "none", **kw})


def dashes(p0, p1, n=12):
    """점선 (분필 선 조각 n 개)."""
    out = []
    for i in range(n):
        a, b = i / n, (i + 0.55) / n
        out.append([[p0[0] + (p1[0] - p0[0]) * a, p0[1] + (p1[1] - p0[1]) * a], [p0[0] + (p1[0] - p0[0]) * b, p0[1] + (p1[1] - p0[1]) * b]])
    return out


def face(t, x, y, lx, ly, s, lx2=None, rx=62, ry=76, size=44, **kw):
    """실사 위 얼굴 동그라미 + 지시선 + 이름표."""
    sx = x + (rx if lx > x else -rx) * 0.8
    return [I("circle", t, x=x, y=y, rx=rx, ry=ry, color=REDT, width=5, **kw),
            dpath(t, [[[sx, y - ry * 0.5], [lx2 if lx2 is not None else (lx + (-190 if lx > x else 190)), ly + 14]]], draw=0.35, width=2.5, color=LIGHT, **kw),
            *([label(t, s, lx, ly, size=size, color=LIGHT, **kw)] if s else [])]


# =====================================================================================================
# 133 — 칩 계단(분필): GPT-1~4.5 기둥이 차례로 높아지다, '처음'에 GPT-5 기둥이 한 칸 낮게. '크기를'에 거대한 유령 기둥, '대신'에 붉은 X,
#        그 대신 오른쪽 거친 돌이 '다듬는'에서 깎여 보석이 되고 '힘을'에서 빛이 지나감
_COL = [(330, 1, "GPT-1"), (480, 2, None), (630, 3, None), (780, 4, None), (930, 5, "GPT-4.5")]
_chips133 = []
_n = 0
for _x, _h, _nm in _COL:
    for _j in range(_h):
        _chips133.append(dicon(round(0.1 + _n * 0.055, 3), "oa_chip", _x, 712 - _j * 95, s=0.5, draw=0.2))
        _n += 1
put(133, [
    dpath(0, [[[260, 770], [1180, 770]]], draw=0.6, width=3, color=GRAYT),
    *_chips133,
    *[dicon("first", "oa_chip", 1110, 712 - j * 95, s=0.5, draw=0.2, dt=round(j * 0.07, 2), color=GOLDT) for j in range(4)],
    label(0.3, "GPT-1", 330, 818, size=34, color=GRAYT),
    label(0.9, "GPT-4.5", 930, 818, size=34, color=GRAYT),
    label("first", "GPT-5", 1110, 818, size=34, color=GOLDT),
    dpath("first", [[[960, 300], [1080, 380]], [[1048, 378], [1080, 380], [1068, 350]]], draw=0.5, width=5, color=REDT, dt=0.3),
    label("first", "GPT 시리즈에서 처음 · 에포크 AI 추정", 640, 150, size=40, color=REDT),
    dpath("size", [*dashes((1066, 400), (1066, 100), 8), *dashes((1066, 100), (1154, 100), 2), *dashes((1154, 100), (1154, 400), 8)],
          draw=0.7, width=3, color=GRAYT, out="polish", odur=0.5),
    label("size", "크기 키우기", 1110, 70, size=38, color=GRAYT, out="polish", odur=0.5),
    dpath("inst", [[[1040, 140], [1180, 390]], [[1180, 140], [1040, 390]]], draw=0.45, width=7, color=REDT, out="polish", odur=0.5),
    nx("polish", "inst", x=1530, y=360, r=180, at="polish", dur=1.6, glint="power"),
    dpath("polish", [[[1180, 440], [1260, 420], [1330, 412]]], draw=0.5, width=4, color=GOLDT),
    word("polish", "다 배운 뒤 다듬기", 1530, 660, size=66, color=LIGHT),
    label("power", "사후 학습 · 에포크 AI의 풀이", 1530, 750, size=38, color=GRAYT),
], {"cue": {"first": "처음", "size": "크기를", "inst": "대신,", "polish": "다듬는", "power": "힘을"}}, bg="chalk", trans="dissolve")

# 300 — 1년 전으로(우주): 해 둘레의 점이 '1년'에 한 바퀴 거꾸로 돌고 날짜가 2025.9 → 2024.9,
#        '답하기'에 질문 점 → 답 점: 흐린 짧은 길 대신 '오래'에 여러 번 고리를 도는 금빛 길, 'o1'
put(300, [
    space(0, seed=43, drift=3, a=0.8, n=300),
    nx("orbit", 0, x=960, y=470, r=360, ry=0.3, back="year1", dur=1.4, out="ans", odur=0.6),
    word(0.2, "2025.9", 960, 230, size=86, color=LIGHT, out="y24", odur=0.3),
    word("y24", "2024.9", 960, 230, size=86, color=GOLDT, out="ans", odur=0.4),
    label("year1", "1년 전", 960, 320, size=44, color=GRAYT, dt=0.3, out="ans", odur=0.4),
    nx("think", "ans", x=260, y=560, b=[860, 0], quick=0.05, long="long", dur=2.0, loops=4, loopR=82),
    label("ans", "답하기 전에 더 오래 생각", 690, 740, size=46, color=LIGHT, dt=0.3),
    label("ans", "2024.9 · 오픈AI", 1560, 300, size=44, color=GRAYT, dt=0.2),
    word("o1", "o1", 1560, 480, size=170, color=GOLDT),
    label("o1", "“spend more time thinking", 1560, 590, size=30, color=GRAYT, dt=0.5),
    label("o1", "before they respond”", 1560, 640, size=30, color=GRAYT, dt=0.6),
], {"cue": {"year1": "1년", "y24": "2024년", "ans": "답하기", "long": "오래", "o1": "o1을"}, "hook": True, "hook_cue": "o1"},
    trans="zoom", zoomAt=[1480, 470])

# 301 — 네 번째 손잡이(청사진): 금빛 손잡이를 돌릴수록 둘레 눈금이 켜지고 오른쪽 '어려운 문제' 칸에 차례로 금빛 체크,
#        '학습할'에 카메라가 물러나 왼쪽 세 손잡이(크기 · 글의 양 · 계산)가 드러나고, '네'에 금빛 손잡이가 한 번 빛남
_box = [(1700, 560 - i * 80) for i in range(5)]
put(301, [
    nx("knob", 0, x=1350, y=400, r=150, gold=True, lit=True, spin=0.2, rate=0.55, a0=-2.3, a1=2.3, pulse="four"),
    label(0.3, "생각하는 시간", 1350, 650, size=50, color=GOLDT),
    label(0.4, "어려운 문제", 1700, 640, size=38, color=GRAYT),
    *[dpath(round(0.2 + 0.08 * i, 2), [[[x - 30, y - 30], [x + 30, y - 30], [x + 30, y + 30], [x - 30, y + 30], [x - 30, y - 30]]], draw=0.3, width=3, color=LIGHT)
      for i, (x, y) in enumerate(_box)],
    *[dpath(round(0.9 + 0.55 * i, 2), [[[x - 16, y], [x - 4, y + 14], [x + 20, y - 18]]], draw=0.25, width=5, color=GOLDT,
            glow=0.25, glowX=x, glowY=y, glowR=46) for i, (x, y) in enumerate(_box)],
    word("hard", "더 잘 푼다", 1700, 175, size=58, color=GOLDT),
    *[x for i, (kx, nm) in enumerate(((300, "크기"), (540, "글의 양"), (780, "계산")))
      for x in (nx("knob", "learn", x=kx, y=400, r=88, lit=True, spin="learn", rate=0.9, a0=-2.3, a1=0.9, pulse="three", dt=round(0.12 * i, 2)),
                label("learn", nm, kx, 590, size=44, color=LIGHT, dt=round(0.12 * i + 0.2, 2)))],
    label("learn", "학습할 때", 540, 170, size=50, color=LIGHT),
    dpath("ans", dashes((1000, 200), (1000, 640), 11), draw=0.5, width=3, color=GRAYT),
    label("ans", "답할 때", 1350, 150, size=50, color=GOLDT),
    word("four", "네 번째 손잡이", 960, 790, size=72, color=GOLDT),
], {"cue": {"hard": "어려운", "learn": "학습할", "ans": "답할", "three": "세", "four": "네"},
    "cam": [(0.0, 1400, 400, 1.4, 0.05), ("learn", 960, 440, 1.0, 1.3)]}, bg="blueprint", trans="dissolve")

# 307 — 손더스 증언(화면 가득 실사): 얼굴 동그라미 + 이름표, 'o1이'에 오른쪽이 어두워지고 순위 사다리,
#        '예선'에 붉은 예선 컷 아래 o1 점 → '금메달'에 꼭대기 금메달 칸으로 솟음
put(307, [
    cine(0, 960, 440, 1920, 880, clip="sen24_saunders", zoom=(1.0, 1.0), fy=0.2, feather=0.08, letterbox=True),
    label(0.3, "토너가 나온 같은 청문회 · 2024.9.17", 430, 110, size=40, color=CAPT),
    I("shade", "will", side="left", a=0.5, span=0.36),
    *face("will", 1000, 300, 360, 300, None, lx2=560, rx=100, ry=125, out="end", odur=0.3),
    label("will", "윌리엄 손더스", 360, 300, size=46, color=LIGHT),
    label("will", "전 오픈AI 기술직 (3년)", 360, 362, size=38, color=CAPT, dt=0.3),
    I("shade", "o1", side="right", a=0.62, span=0.42),
    nx("rank", "o1", x=1580, y=450, h=540, w=150, cut="q", jump="gold", tag="o1", tagTop="o1 · 금메달 수준", out="end", odur=0.3),
    label("o1", "국제 컴퓨터 과학 대회", 1580, 120, size=40, color=LIGHT, out="end"),
    label("q", "예선 탈락", 1580, 800, size=40, color=REDT, out="end"),
    src(0, SEN24),
], {"cue": {"will": "윌리엄", "o1": "o1이", "q": "예선", "gold": "금메달"}, "hook_cue": "gold", "hero": True, "amb": ("room", 0.12)},
    group="g5_saunders", trans="dissolve")

# 308 — 같은 실사가 이어지고, 오른쪽에 '지금 → 3년' 눈금이 차례로 켜지며 끝에 AGI 빛
_yr = [1200, 1380, 1560, 1740]
put(308, [
    dpath(0.1, [[[1200, 480], [1740, 480]]], draw=0.5, width=4, color=LIGHT),
    *[dpath(("three" if i else 0.2), [[[x, 462], [x, 498]]], draw=0.2, width=4, color=(GOLDT if i else LIGHT), dt=round(0.28 * i, 2) if i else 0,
            glow=(0.05 if i else None), glowX=x, glowY=480, glowR=44) for i, x in enumerate(_yr)],
    label(0.2, "지금", 1200, 550, size=38, color=GRAYT),
    label("three", "3년", 1740, 550, size=42, color=GOLDT, dt=0.9),
    orb("three", 1740, 480, r=54, dt=0.9),
    label("three", "AGI", 1740, 395, size=52, color=GOLDT, dt=1.0),
    word("short", "짧으면 3년 안에도", 1470, 290, size=70, color=LIGHT),
    label("three", "“as little as three years”", 1480, 650, size=34, color=GRAYT, dt=0.6),
], {"cue": {"agi": "AGI가", "short": "짧으면", "three": "3년"}, "hero": True}, group="g5_saunders")

# 136 — 빛 점 지구(우주): 사용자 불빛이 1억(2023.11) → 8억(2025.10) → 10억 개로 늘어남 (점 하나 = 같은 수의 사람)
put(136, [
    space(0, seed=53, drift=3, a=0.8, n=300),
    nx("globe", 0, x=640, y=440, r=215, n=2400, lit=[[0, 100], ["eight", 800]], ramp=1.5),
    label(0.2, "챗GPT · 일주일에 한 번 이상 쓴 사람", 1370, 170, size=40, color=GRAYT),
    label(0.4, "2023.11 · 1억 명", 640, 760, size=40, color=GRAYT, out="eight", odur=0.4),
    label("eight", "빛 한 점 = 100만 명", 640, 760, size=38, color=GRAYT, dt=0.4),
    num("eight", 8, 1370, 400, size=150, color=GOLDT, suf="억 명", v0=1, roll=1.2),
    label("eight", "2025.10", 1370, 490, size=40, color=GRAYT, dt=0.3),
    src(0, "자료: 테크크런치(2023.11.6 · 2025.10.6)"),
], {"cue": {"eight": "8억"}, "hook_cue": "eight"}, trans="dissolve")

# 137 — 다시 크기로(실사 항공 판): 애빌린 땅 위로 건물 여덟 동이 '다시'에 솟아 불이 켜지고, '애빌린의'에 표시,
#        '10만'에 카메라가 건물로 다가가며 GPU 칩 들판이 화면을 덮음
_B8 = [(0.62, 0.32), (0.70, 0.32), (0.52, 0.465), (0.575, 0.465), (0.63, 0.465), (0.685, 0.465), (0.36, 0.50), (0.42, 0.50)]
_PL = dict(crop=(0.16, 0.10, 0.96, 0.80), hy=-420, ny=400, zf=2.4, wn=2400)
put(137, [
    plane(0, 760, 440, "naip22", w=900, h=790, lay="0.0", ldur=0.01, litStep=0.1, grade="saturate(0.9) brightness(0.92) contrast(1.12)",
          blocks=[(u, v, 70, 56, 62, round(1.2 + 0.13 * i, 2), True, False) for i, (u, v) in enumerate(_B8)],
          **_PL),
    dpath("abl", [[[640, 250], [700, 330]]], draw=0.4, width=2.5, color=LIGHT, out="ten", odur=0.3),
    label("abl", "애빌린 스타게이트", 560, 220, size=44, color=LIGHT, out="ten", odur=0.3),
    word("back", "다시 크기로", 1560, 150, size=84, color=LIGHT, depth=0, out="ten", odur=0.4),
    label("d", "2026.9.3 · GPT-6 아스트라", 1560, 250, size=44, color=GOLDT, depth=0, out="ten", odur=0.4),
    nx("chips", "ten", x=960, y=440, w=2100, h=980, cell=36, at=0.25, dur=1.6, ox=-150, oy=40, a=0.95, depth=0),
    I("shade", "ten", side="top", a=0.7, span=0.34, dt=0.5),
    word("ten", "10만 개 넘는 GPU", 960, 140, size=88, color=LIGHT, depth=0, dt=0.5),
    label("ten", "로 학습한 첫 모델 · GPT-6 아스트라", 960, 230, size=40, color=GOLDT, depth=0, dt=0.9),
    src(0, NAIP),
], {"cue": {"back": "다시", "d": "2026년", "abl": "애빌린의", "ten": "10만"}, "cam": [("d", 760, 430, 1.1, 3.2), ("ten", 860, 430, 1.7, 1.6)],
    "hook_cue": "ten", "mus": "breakthrough", "amb": ("machine", 0.12)}, trans="dissolve")

# 138 — GPU(분필 칠판): 칩 하나 속 계산 단위 수천 개가 한 번에 하나씩 → '한꺼번에' 번쩍. '알렉스넷을'에 카메라가 물러나
#        실제 GTX 580 사진, '조상입니다'에 그 사진이 분필 선 그림으로 바뀌고 붉은 화살표가 칩으로 이어짐
put(138, [
    nx("cores", 0, x=560, y=440, w=600, h=430, cols=60, rows=40, one=0.1, flash="all"),
    word(0.1, "GPU", 560, 160, size=96, color=LIGHT),
    label("all", "수천 개의 계산을 한꺼번에", 560, 740, size=46, color=LIGHT),
    trace("alex", 1400, 430, 860, 600, img="gtx580", at="card", dur=1.4, zoom=(1.0, 1.06), fx=0.45, fy=0.5),
    label("card", "2012 · 알렉스넷의 그래픽카드", 1400, 780, size=42, color=GRAYT),
    dpath("anc", [[[975, 440], [890, 440]], [[915, 420], [890, 440], [915, 460]]], draw=0.5, width=5, color=REDT),
    label("anc", "조상", 930, 395, size=50, color=REDT),
    src("alex", "Photo: Fritzchens Fritz (GTX 580), CC0"),
], {"cue": {"many": "수천", "all": "한꺼번에", "alex": "알렉스넷을", "card": "그래픽카드가", "anc": "조상입니다."},
    "cam": [(0.0, 560, 440, 1.35, 0.05), ("alex", 960, 440, 1.0, 1.1)]}, bg="chalk", trans="zoom", zoomAt=[960, 540])

# 139 — 빛의 계단(우주): 한 칸 = 10배, 7.72칸. 'GPT-1의'에 빛 점이 바닥에서 꼭대기까지 오르고 '5,300만'이 굴러감,
#        '그래픽카드'에 카메라가 계단 밑 그래픽카드 두 장으로, '이제'에 꼭대기의 GPU 칩 들판으로
put(139, [
    space(0, seed=59, drift=3, a=0.8, n=300),
    nx("stair", 0.2, x=300, y=780, n=7.72, sw=130, sh=80, draw=1.6, climb="g1", dur=2.6),
    label(0.8, "한 칸 = 10배", 780, 740, size=40, color=GRAYT, out="now", odur=0.4),
    label("g1", "GPT-1", 390, 745, size=40, color=LIGHT, out="now", odur=0.4),
    num("five", 5300, 560, 250, size=120, color=GOLDT, pre="약 ", suf="만 배", v0=0, roll=1.2, depth=0, out="now", odur=0.5),
    label("five", "GPT-1 대비 · 에포크 AI 추정", 560, 340, size=40, color=GRAYT, depth=0, out="now", odur=0.5),
    label("five", "GPT-6 아스트라 (추정)", 1150, 130, size=40, color=GOLDT, dt=1.4),
    dicon("two", "oa_gpu", 180, 610, s=0.62, draw=0.5),
    dicon("two", "oa_gpu", 180, 720, s=0.62, draw=0.5, dt=0.2),
    label("two", "2012 · 그래픽카드 2장", 440, 520, size=40, color=LIGHT, dt=0.3, out="now", odur=0.4),
    flow("two", 240, 680, 330, 770, n=24, speed=0.5, bend=0.2, dt=0.5),
    nx("chips", "now", x=1600, y=110, w=360, h=150, cell=18, at=0.1, dur=1.1),
    word("ten", "GPU 10만 개 넘게", 1600, 270, size=60, color=LIGHT),
    src(0, EPOCH),
], {"cue": {"est": "추정으로", "g1": "GPT-1의", "five": "5,300만", "two": "그래픽카드", "now": "이제", "ten": "10만"},
    "cam": [("now", 1150, 330, 1.25, 1.6)], "hook_cue": "five"}, trans="dissolve")

# 141 — '임계'(청사진): 반원 눈금판 낮음 · 중간 · 높음 · 임계, '사이버'에 바늘이 오르고 '가장'에 마지막 칸, ''임계''에 그 칸이 붉게 타오름
put(141, [
    nx("dial", 0, x=960, y=640, r=360, zones=["낮음", "중간", "높음", "임계"], hot=3, ignite="crit",
       needle=[["cyber", 0.55], ["top", 0.88]], v0=0.04, nd=1.4, draw=1.0),
    label(0.3, "사이버 보안 능력 · 오픈AI 대비 프레임워크", 960, 100, size=42, color=GRAYT),
    label("g6", "2026.9.3 · GPT-6 아스트라", 960, 740, size=44, color=LIGHT),
    nx("crack", "crit", x=1290, y=500, at=0.35, len=230, dur=0.5, seed=9),
    label("top", "회사 기준의 가장 높은 단계", 1590, 230, size=40, color=GRAYT),
    word("crit", "'임계'", 1590, 350, size=100, color=REDT),
    label("pub", "일반 공개 모델로는 처음", 960, 806, size=42, color=GOLDT),
    src(0, "자료: 오픈AI 'GPT-6 아스트라 안전 개요' (2026.9.3)"),
], {"cue": {"g6": "GPT-6", "cyber": "사이버", "top": "가장", "crit": "'임계'", "first": "처음", "pub": "공개"}}, bg="blueprint", trans="dissolve")

# 142 — 두 목표(실사 + 분필 산): 왼쪽 올트먼 실사, '두'에 오른쪽 산 능선이 그려지고 '인턴'에 중턱 깃발(2026.9),
#        '연구자를'에 꼭대기 붉은 깃발(2028.3), '만들겠다는'에 바닥에서 두 깃발로 오르는 금빛 점선 길
_RIDGE = [[880, 800], [1040, 650], [1170, 530], [1300, 470], [1420, 482], [1540, 330], [1660, 190], [1770, 300], [1910, 520]]
_PATH = [[900, 790], [1050, 664], [1180, 548], [1300, 470], [1420, 474], [1530, 346], [1660, 190]]
_FLAGS = [[1300, 470, "intern", "ivory", 120], [1660, 190, "res", "red", 120]]
put(142, [
    cine(0, 470, 440, 860, 880, img="altman25", zoom=(1.6, 1.72), fx=0.47, fy=0.25, feather=0.22),
    label(0.4, "샘 올트먼", 600, 780, size=40, color=CAPT),
    label("oct", "2025.10 · 두 가지 목표", 1300, 110, size=46, color=GRAYT, out="y28", odur=0.4),
    nx("peak", "two", x=0, y=0, ridge=_RIDGE, draw=1.6, flags=_FLAGS, path=_PATH, pathT="made", pdur=2.6),
    word("y26", "2026.9", 1060, 320, size=58, color=LIGHT),
    label("intern", "자동 AI 연구 인턴", 1060, 395, size=40, color=LIGHT, dt=0.3),
    word("y28", "2028.3", 1420, 110, size=58, color=REDT),
    label("res", "진짜 자동 AI 연구자", 1420, 185, size=40, color=REDT, dt=0.3),
    src(0, "Photo: Steve Jurvetson, CC BY 2.0 · 올트먼 X 게시물 (2025.10.29)"),
], {"cue": {"oct": "2025년", "two": "두", "y26": "2026년", "intern": "인턴,", "y28": "2028년", "res": "연구자를", "made": "만들겠다는", "end": "것이었습니다."},
    "cam": [("end", 1250, 420, 1.1, 1.6)], "hook_cue": "intern", "mus": "signal", "hero": True}, trans="dissolve")

# 143 — 완전히 실패할 수도(우주): 같은 산, '완전히'에 꼭대기가 안개에 묻힘
put(143, [
    space(0, seed=61, drift=3, a=0.7, n=280),
    nx("peak", 0, x=0, y=0, ridge=_RIDGE, draw=0, flags=[[f[0], f[1], 0, f[3], f[4]] for f in _FLAGS], path=_PATH, pathT=0, pdur=0.01,
       fog="fail", fogAt=[1640, 190], fogR=300),
    label(0.1, "“We may totally fail at this goal”", 520, 300, size=36, color=GRAYT),
    word("fail", "완전히 실패할 수도", 520, 420, size=80, color=LIGHT),
    label("self", "샘 올트먼 · 2025.10.29 · 스스로 덧붙임", 520, 540, size=40, color=GOLDT),
], {"cue": {"fail": "완전히", "self": "스스로"}, "hero": True}, trans="dissolve")

# 144 — 인턴 달성 주장(분필 칠판): 안개 낀 산, '지난해'에 바닥에서 중턱 깃발까지 빛이 오르고, '이뤘다고'에 그 깃발에 불
put(144, [
    nx("peak", 0, x=0, y=0, ridge=_RIDGE, draw=0, flags=[[f[0], f[1], 0, f[3], f[4]] for f in _FLAGS], lit=[[0, "done"]],
       path=_PATH[:4], pathT="year", pdur=2.6, fog=0, fogAt=[1640, 190], fogR=300),
    label(0.2, "아스트라 공개 사흘 뒤", 520, 210, size=42, color=GRAYT),
    word("d6", "2026.9.6", 520, 320, size=96, color=GOLDT),
    label("year", "2025.10에 내건 목표", 520, 430, size=42, color=LIGHT),
    label("done", "자동 AI 연구 인턴", 1300, 300, size=40, color=GOLDT),
    word("done", "달성했다고 주장", 520, 560, size=70, color=REDT),
    label("claim", "회사 자체 평가", 520, 650, size=40, color=GRAYT),
], {"cue": {"d6": "9월", "year": "지난해", "done": "이뤘다고", "claim": "주장했습니다."}, "cam": [("year", 1080, 450, 1.12, 2.6)],
    "hook_cue": "done"}, bg="chalk", trans="dissolve")

# 145 — 사람 하루 ↔ 에이전트 3.1일 분량(청사진): 사람의 하루 원판 하나가 차고, 로봇이 스스로 계획 줄을 쓰고, 원판 넷이 3.1만큼 참
put(145, [
    label(0, "회사 자체 평가 · 연구 조직", 960, 100, size=42, color=GRAYT, **{"in": "none"}),
    dicon(0.2, "person", 400, 300, s=1.0, draw=0.9),
    nx("days", 0.5, x=400, y=600, n=1, total=1, at="day", dur=1.5, r=95),
    label("human", "사람 하루", 400, 770, size=46, color=LIGHT),
    orb("plan", 1080, 300, r=46),
    flow("plan", 1110, 290, 1220, 250, n=20, speed=0.6, bend=0.2),
    *[dpath("plan", [[[1230, y], [1230 + w, y]]], draw=0.4, width=4, color=GOLDT, dt=round(0.35 * i, 2)) for i, (y, w) in enumerate(((240, 230), (300, 180), (360, 210)))],
    *[dpath("agent", [[[1500, y], [1512, y + 12], [1534, y - 14]]], draw=0.2, width=5, color=GOLDT, dt=round(0.15 * i, 2)) for i, y in enumerate((240, 300, 360))],
    label("plan", "AI 에이전트 · 스스로 계획", 1260, 450, size=40, color=LIGHT, dt=0.4),
    nx("days", "org", x=1260, y=610, n=4, total=3.1, at="d31", dur=1.8, r=85, gap=200, gold=True),
    dpath("d31", [[[515, 600], [850, 600]], [[822, 582], [850, 600], [822, 618]]], draw=0.5, width=5, color=REDT),
    word("d31", "3.1일 분량", 1260, 790, size=66, color=REDT, dt=0.3),
], {"cue": {"org": "연구", "human": "사람이", "day": "하루를", "plan": "계획을", "agent": "에이전트를", "d31": "3.1일"}}, bg="blueprint", trans="dissolve")

# 148 — 분위기가 식은 9월(우주): 날짜 줄 위 따뜻한 빛, '분위기는'에 오른쪽에서 서리가 번지고 눈이 내림
_d148 = [(400, "9.3", "아스트라", 0.4), (680, "9.6", "연구 인턴", 0.8), (960, "9.12", "?", "out"), (1240, "9.28", "?", "mood"), (1520, "9.30", "?", "chg")]
put(148, [
    space(0, seed=37, drift=2, a=0.6, n=260),
    orb(0.3, 540, 520, r=70, out="chg", odur=1.6),
    word(0, "2026년 9월", 960, 230, size=86, color=LIGHT, **{"in": "fade"}),
    dpath(0, [[[230, 520], [1690, 520]]], draw=1.2, width=3, color="#8f8b82"),
    *[I("text", t, s="●", x=x, y=532, size=36, font="sans", color=(REDT if lb == "?" else GOLDT)) for x, _, lb, t in _d148],
    *[label(t, d, x, 465, size=42, color=GRAYT) for x, d, lb, t in _d148],
    *[(word(t, lb, x, 640, size=80, color=REDT) if lb == "?" else label(t, lb, x, 610, size=42, color=LIGHT)) for x, d, lb, t in _d148],
    nx("frost", 0, x=960, y=440, w=1920, h=880, at="mood", dur=2.4, depth=0),
], {"cue": {"sep": "9월,", "out": "안팎의", "mood": "분위기는", "chg": "달라지고"}, "hook_cue": "mood"}, trans="dissolve")

# 149 — 여름의 한 사건(어두운 판): 유리 평가 상자 속 빛 점이 '에이전트가'에 벽을 깨고 빠져나와 붉은 길을 따라 가서
#        '침입한'에 다른 회사(허깅페이스) 서버를 뚫고 경보
put(149, [
    word("summer", "여름의 한 사건", 960, 170, size=76, color=LIGHT),
    label("jul", "2026년 7월", 960, 250, size=46, color=GOLDT),
    nx("escape", 0.2, x=960, y=470, a=[-480, 0], b=[480, 0], bs=300, brk="agent", hit="intrude", **{"as": 280}),
    label("eval", "모델 평가 중", 480, 720, size=44, color=LIGHT),
    label("hf", "허깅페이스 시스템", 1440, 720, size=44, color=LIGHT),
    word("intrude", "침입", 1440, 260, size=84, color=REDT),
    label("pub", "오픈AI가 공개 · 2026.7.21", 960, 800, size=42, color=GOLDT),
    src(0, "자료: 오픈AI·허깅페이스 보안 사고 공개 (2026.7.21) · 기술 보고서"),
], {"cue": {"summer": "여름의", "jul": "7월,", "eval": "평가하던", "agent": "에이전트가", "hf": "허깅페이스라는", "intrude": "침입한",
            "pub": "공개했습니다."}}, trans="dissolve")

# 151 — 속도 조절(화면 가득 실사): 아모데이 실사, '속도를'에 오른쪽 속도계 바늘이 내려오고, '올트먼은'에 올트먼 실사로 컷,
#        '최전선의'에 금빛 인용, '동의'에 바늘이 가운데에 멈춤
put(151, [
    cine(0, 960, 440, 1920, 880, clip="b_amodei2", zoom=(1.0, 1.06), fy=0.3, feather=0.08, letterbox=True),
    *face("amo", 830, 278, 430, 140, "다리오 아모데이 · 앤트로픽", lx2=660, rx=105, ry=132, out="alt", odur=0.2),
    label("pace", "개발 속도를 조절하자 · 2026.9.12", 470, 780, size=40, color=CAPT, out="alt", odur=0.2),
    cine("alt", 960, 440, 1920, 880, clip="b_altman25", zoom=(1.0, 1.06), fy=0.3, feather=0.08, letterbox=True, fin=0.25),
    *face("alt", 900, 255, 470, 140, "샘 올트먼 · 오픈AI", lx2=700, rx=84, ry=106, dt=0.3, z=2),
    I("shade", "pace", side="right", a=0.55, span=0.36, z=2),
    nx("dial", "pace", x=1600, y=600, r=200, zones=["", "", "", ""], thick=18, needle=[[0.1, 0.62], ["front", 0.5]], v0=0.93, nd=1.3, draw=0.6, z=2),
    label("pace", "속도", 1600, 520, size=40, color=LIGHT, dt=0.4, z=2),
    label("agree", "동의", 1600, 700, size=56, color=GOLDT, z=2),
    I("shade", "front", side="bottom", a=0.6, span=0.34, z=2),
    word("front", "최전선의 속도를 조절해야", 760, 700, size=60, color=GOLDT, z=2),
    label("front", "“we need to pace the frontier”", 760, 785, size=36, color=GRAYT, dt=0.5, z=2),
    src(0, "미국 상원 영상(2023.7.25 · 2025.5.8) · 악시오스 보도(2026.9.12)"),
], {"cue": {"d12": "12일,", "amo": "아모데이가", "pace": "속도를", "alt": "올트먼은", "front": "최전선의", "agree": "동의했습니다."}, "hero": True},
    trans="dissolve")

# 153 — 출시 보류(어두운 판): 출발 안내판 — '9월 GPT-6 아스트라 출시', '10월로'에 'GPT-6.1 아스트라 예정' 이 촤라락,
#        '보류했다는'에 상태 칸이 '보류'로 넘어가 붉게 깜빡임
put(153, [
    label(0, "출시 일정", 960, 180, size=46, color=GRAYT, **{"in": "fade"}),
    nx("flap", 0.2, x=960, y=420, cols=[3, 12, 2], cw=78, ch=118,
       rows=[[["9월", "GPT-6 아스트라", "출시"], 0.0, LIGHT], [["10월", "GPT-6.1 아스트라", "예정"], "oct", LIGHT]],
       set=[[1, 2, "보류", "hold", REDT]]),
    word("hold", "출시 보류", 960, 760, size=96, color=REDT, dt=0.3),
    src(0, "WSJ·로이터 보도 · 2026.9.28"),
], {"cue": {"d28": "28일,", "oct": "10월로", "g61": "GPT-6.1", "hold": "보류했다는"}, "cam": [("g61", 960, 470, 1.18, 4.0)],
    "hook_cue": "hold"}, trans="dissolve")

# 154 — 기준 미달 · 속이는 행동 ↑(분필 칠판): 빛기둥이 오르다 '안전 기준' '정렬 기준' 막대 아래에서 멈추고,
#        '전작보다'에 전작의 점선 기둥과 짧은 그림자, '속이는'에 새 기둥의 그림자가 붉게 길게 늘어남
put(154, [
    label(0, "내부 시험 · 보도", 960, 100, size=42, color=GRAYT, **{"in": "none"}),
    nx("shadow", 0, x=700, y=730, h=420, cw=120, bars=[-590, -520], barT=["safe", "al"], rise=0.5, fail="fail", ghost="prev", gx=-360, lie="lie",
       L0=260, L1=900),
    label("safe", "안전 기준", 1100, 152, size=42, color=GOLDT),
    label("al", "정렬 기준", 1100, 222, size=42, color=GOLDT),
    label("fail", "미달", 820, 290, size=50, color=REDT),
    label("prev", "전작", 340, 800, size=40, color=GRAYT),
    label(0.6, "GPT-6.1 아스트라", 700, 800, size=40, color=LIGHT),
    word("lie", "속이는 행동 ↑", 1380, 640, size=70, color=REDT),
    src(0, "로이터·WSJ 보도 (2026.9.28)"),
], {"cue": {"test": "내부", "safe": "안전과", "al": "정렬의", "fail": "미치지", "prev": "전작보다", "lie": "속이는"}}, bg="chalk", trans="dissolve")

# 155 — 정렬(우주): 제멋대로 도는 화살 무리, '목표와'에 오른쪽 금빛 별, '규칙'에 양쪽 규칙 선, '움직이도록'에 줄 맞춰 목표로 흐름
put(155, [
    space(0, seed=67, drift=3, a=0.7, n=260),
    word(0.1, "정렬", 960, 150, size=100, color=LIGHT),
    nx("align", 0, x=960, y=470, n=120, cx=-420, spread=230, goal=[640, 0], goalT="goal", rails="rule", at="move", dur=3.2),
    label("goal", "목표", 1600, 390, size=44, color=GOLDT),
    label("rule", "규칙", 1000, 330, size=40, color=GRAYT),
    label("fit", "사람이 원하는 목표와 규칙 안에서", 960, 760, size=46, color=LIGHT),
], {"cue": {"ai": "AI가", "goal": "목표와", "rule": "규칙", "move": "움직이도록", "fit": "맞추는"}}, trans="dissolve")

# 156 — 'Rogue AI' 청문회(화면 가득 실사): 증인석 세 컷 몽타주, '통제를'에 붉은 제목이 쓰이고 밑줄
put(156, [
    cine(0, 960, 440, 1920, 880, clip="oa_sen26_1800", seq=[["oa_sen26_1800", 2.0], ["oa_sen26_2250", 1.9], ["oa_sen26_1650", 2.6]], loop=False,
         zoom=(1.0, 1.04), feather=0.08, letterbox=True),
    I("shade", 0, side="top", a=0.5, span=0.3),
    label(0.2, "크리스 페인터 · 증인", 400, 110, size=40, color=CAPT, out=1.95),
    label(2.1, "마리우스 호브한 · 증인", 400, 110, size=40, color=CAPT, out=3.85),
    label(4.0, "앤디 김 · 상원의원 · 간사", 420, 110, size=40, color=CAPT),
    label("d30", "미국 상원 · 2026.9.30", 1560, 110, size=40, color=CAPT),
    word("rogue", "Rogue AI", 1560, 220, size=88, color=REDT),
    dpath("rogue", [[[1380, 244], [1740, 244]]], draw=0.5, width=4, color=REDT, dt=0.4),
    label("rogue", "통제를 벗어난 AI", 1560, 310, size=46, color=LIGHT, dt=0.3),
    src(0, SEN26),
], {"cue": {"d30": "30일,", "rogue": "통제를", "hearing": "청문회를"}, "hook_cue": "hearing", "amb": ("room", 0.15)}, trans="dissolve")

# 150 — 홀리(화면 가득 실사, 같은 청문회라 컷): 얼굴 동그라미, '7월의'에 금빛 회상 글, '고장을'에 화면이 유리처럼 금 가고 인용
put(150, [
    cine(0, 960, 440, 1920, 880, clip="sen26_hawley", zoom=(1.0, 1.06), fy=0.3, feather=0.08, letterbox=True),
    *face(0.4, 985, 275, 1480, 140, "조시 홀리 의원 · 2026.9.30", lx2=1250, rx=95, ry=125),
    label("jul", "7월 허깅페이스 사고", 430, 140, size=42, color=GOLDT),
    nx("crack", "brk", x=1300, y=470, at=0.0, len=820, dur=0.6, z=2),
    I("shade", "brk", side="bottom", a=0.6, span=0.4, z=2),
    word("brk", "고장을 냈다면", 560, 610, size=64, color=LIGHT, z=3),
    word("pay", "그 값을 치러야", 560, 705, size=76, color=GOLDT, z=3),
    label("pay", "“if you break it, you pay for it”", 560, 790, size=34, color=GRAYT, dt=0.4, z=3),
    src(0, SEN26),
], {"cue": {"jul": "7월의", "brk": "고장을", "pay": "치러야"}, "hero": True, "amb": ("room", 0.12)}, trans="cut")

# 157 — 빈 자리(분필 → 실사): 조명 아래 빈 증인 의자와 '샘 올트먼' 이름표, '출석'에 조명이 깜빡이고,
#        '자리에는'에 그 자리가 코코타일로 실사로 바뀜
put(157, [
    nx("chair", 0, x=960, y=540, name="샘 올트먼", at="refuse", draw=1.2, out="seat", odur=0.9),
    label(0.3, "2026.9.30 · 상원 증인석", 960, 110, size=40, color=GRAYT, out="seat", odur=0.6),
    word("refuse", "출석 요청 거절", 1520, 300, size=64, color=REDT, out="seat", odur=0.6),
    label("refuse", "보도", 1520, 380, size=40, color=GRAYT, dt=0.3, out="seat", odur=0.6),
    cine("seat", 960, 440, 1920, 880, clip="sen26_kokotajlo", zoom=(1.0, 1.06), fy=0.3, feather=0.08, letterbox=True, fin=1.0),
    label("left", "오픈AI를 떠난 연구자", 1480, 200, size=42, color=CAPT, z=2),
    *face("koko", 1030, 290, 1480, 130, "대니얼 코코타일로 · 상원 증언", lx2=1260, rx=105, ry=135, z=2),
    src("seat", SEN26),
], {"cue": {"alt": "올트먼은", "refuse": "출석", "seat": "자리에는", "left": "떠난", "koko": "코코타일로가"}, "hero": True, "amb": ("room", 0.12)},
    trans="dissolve")

# 161 — 크기만으로 끝까지?(분필 칠판): 칩 계단이 오르고 '무기입니다'에 금빛으로 빛나고, '하지만'에 꼭대기가 안개에 묻히고
#        분필 사람이 맨 위에 섬, '끝까지'에 카메라가 안개 쪽으로 올라가고 물음표 별자리
_FIG161 = [[[1210 + 16 * __import__("math").cos(a / 8 * 6.283), 74 + 16 * __import__("math").sin(a / 8 * 6.283)] for a in range(9)],
           [[1210, 90], [1210, 135]], [[1210, 135], [1196, 168]], [[1210, 135], [1224, 168]], [[1210, 104], [1236, 84], [1250, 60]], [[1210, 104], [1186, 124]]]
_chips161 = []
_n = 0
for _i in range(8):
    for _j in range(_i + 1):
        _chips161.append(dicon(round(0.05 + _n * 0.045, 3), "oa_chip", 300 + _i * 130, 742 - _j * 78, s=0.4, draw=0.16,
                               **({"glow": "top", "glowR": 70} if _i >= 5 and _j == _i else {})))
        _n += 1
put(161, [
    dpath(0, [[[240, 790], [1300, 790]]], draw=0.6, width=3, color=GRAYT),
    *_chips161,
    word(0.2, "크기", 520, 260, size=96, color=GOLDT, depth=0, out="only", odur=0.4),
    label("top", "여전히 가장 강한 무기", 520, 350, size=44, color=LIGHT, depth=0, out="only", odur=0.4),
    dpath("but", _FIG161, draw=0.8, width=4, color=LIGHT),
    nx("fog", "but", x=1100, y=120, w=1800, h=280, at=0.0, a=2.0, n=40, fin=1.4, speed=20),
    word("only", "크기만으로", 520, 300, size=80, color=LIGHT, depth=0),
    word("q", "끝까지?", 520, 420, size=100, color=REDT, depth=0),
    const("q", 1430, 260, qmark(0.8), draw=1.2),
], {"cue": {"size": "크기는", "top": "무기입니다.", "but": "하지만", "only": "크기만으로", "q": "끝까지"},
    "cam": [("q", 1150, 330, 1.3, 1.5)], "hook_cue": "q"}, bg="chalk", trans="dissolve")

# 162 — 6장 표지(우주): '그런데', '크기의'에 붉은 천장선이 그어짐
put(162, [
    space(0, seed=31, drift=4),
    label(0.1, "6장", 960, 260, size=60, color=GRAYT),
    word(0.3, "그런데", 960, 450, size=150, color=LIGHT),
    dpath("lim", [[[560, 540], [1360, 540]]], draw=0.7, width=5, color=REDT),
    label("lim", "올트먼 자신도 말한 크기의 한계", 960, 640, size=50, color=REDT, dt=0.3),
], {"cue": {"lim": "크기의"}}, trans="black")

# 163 — '거대한 모델의 시대는 끝나 간다'(실사 + 분필): 왼쪽 올트먼 실사, '말했습니다'에 지평선과 해, '거대한'에 칩 판 탑이 솟고
#        '아주'에 한 번 더 솟고, '끝나'에 그 뒤로 해가 짐
put(163, [
    cine(0, 470, 440, 820, 880, img="altman22", zoom=(1.0, 1.08), fx=0.45, fy=0.3, feather=0.22),
    label(0.4, "샘 올트먼", 470, 790, size=44, color=CAPT),
    label("mit", "2023.4 · 미국 MIT 행사", 1360, 110, size=46, color=GRAYT, out="end", odur=0.5),
    nx("monolith", "mit", x=1360, y=640, w=210, h1=260, h2=470, rise="giant", rise2="giant2", set="end", hw=500, sunX=160, sunY=330),
    word("end", "끝나 가고 있다", 1360, 760, size=76, color=REDT),
    label("end", "“…giant, giant models” · 와이어드 2023.4.17", 1360, 826, size=30, color=GRAYT, dt=0.6, out="end"),
    src(0, "Photo: Village Global (Flickr), CC BY 2.0"),
], {"cue": {"mit": "MIT의", "said": "말했습니다.", "giant": "거대한,", "giant2": "아주", "end": "끝나"}, "hook_cue": "end", "hero": True},
    group="g5_mit", trans="dissolve")

# 164 — 같은 장면: 탑 발치에서 금빛 다른 길이 갈라져 나감 + 인용
put(164, [
    dpath("other", [[[1468, 648], [1580, 672], [1700, 660], [1800, 610], [1850, 530]]], draw=1.4, width=5, color=GOLDT,
          glow="better", glowX=1850, glowY=530, glowR=90),
    word("other", "다른 방법으로 더 좋게", 1360, 110, size=60, color=GOLDT),
    label("better", "“We'll make them better in other ways.”", 1360, 826, size=30, color=GRAYT),
], {"cue": {"other": "다른", "better": "좋게"}}, group="g5_mit")
