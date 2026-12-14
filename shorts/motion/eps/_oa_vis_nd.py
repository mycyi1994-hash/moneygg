"""오픈AI 편 — 구간 D (5장 '더 큰 계단', k 129~161 + 307·308 + 6장으로 옮겨 간 159)를 어두운 판(noir) v2 로 다시 그림.
v2 (2026-11-10 사용자 선택 '셋 다 섞기'): 장 표지·개념 = 우주·추상(space·net·flow·orb), 사건·인물 = 영화 같은 실사(cine),
설명 = 분필빛 선 그림이 그려짐(dicon·dpath). 글 색은 미색 LIGHT · 금색 GOLD · 낮은 빨강 RD · 회색 GR.

규칙은 견본 `_oa_vis_mj.py` 와 같음: 한 화면에 개념 그림 하나 + 낱말 하나, 이름표·날짜·출처는 작은 손글씨,
쪽지 카드·포스트잇·스티커·도장·종이 인용 카드 없음, 사진·영상은 인화(테이프 없음). 색은 _oa 상수 → 엔진이 검정 판에 맞게 바꿈.
사실·숫자·출처 글은 옛 `_oa_vis_d.py` 화면 그대로(1차 자료로 확인한 것). 그래프 도우미는 옛 파일에서 가져옴.
"""
from __future__ import annotations

from ._kit import I
from ._oa import GRAY, INK, NAVY, RED, YEL, V, num
from ._oa_vis_d import GPT, BOX, _px, _py, gpt_chart, mk
from ._oa_vis_mj import LINE, label, line, prt, src, word
from ._oa_nx import cine, dicon, dpath, flow, net, orb, space

LIGHT, GOLD, RD, GR = "#f3efe6", "#e8c75a", "#d0655b", "#a7a296"

_E = {"out": "end", "odur": 0.3}                       # 비트 끝에 사라짐 (같은 그룹 다음 비트에 자리 내줌)
_LN = {"color": LINE, "fill": "rgba(0,0,0,0)"}         # 선 그림 아이콘 (채움 없이)
SEN24 = "영상: 미국 상원 법사위원회 (2024.9.17, 연방 정부 저작물)"
SEN26 = "영상: 미국 상원 국토안보위 소위 (2026.9.30, 연방 정부 저작물)"
EPOCH = "자료: Epoch AI (CC BY 4.0) — 학습 계산 추정"

VIS: dict[int, dict] = {}


def put(k, items, kw=None, group=None, **vk):
    VIS[k] = {"vis": V(items, group, **vk), "kw": kw or {}}


def dot(t, x, y=478, color=NAVY, **kw):
    return I("text", t, s="●", x=x, y=y, size=40, font="sans", color=color, **kw)


# ------------------------------------------------------------------ 129 5장 표지 → GPT-5 (어두운 판, 큰 낱말)
_ch = {"out": "now", "odt": -0.35, "odur": 0.3}
put(129, [
    space(0, seed=29, drift=5),
    orb(0.4, x=960, y=420, r=95, **{"out": "now", "odur": 0.6}),
    label(0.1, "5장", 960, 300, size=64, color="#b9b6ad", **_ch),
    word(0.3, "더 큰 계단", 960, 440, size=120, color="#ffffff", **_ch),
    label(0.9, "2025 ~ 2026", 960, 560, size=50, color=GR, **_ch),
    word("now", "GPT-5", 960, 400, size=150, color="#ffffff"),
    label("now", "2025.8.7", 960, 250, size=50, color=GR, dt=0.3),
    label("best", "지금까지 만든 가장 좋은 AI", 960, 560, size=56, color=LIGHT),
    I("underline", "best", dt=0.8, x=960, y=600, w=640, color=YEL, width=10),
    net("now", x=960, y=400, w=1500, h=600, layers=(4, 7, 9, 7, 4), grow=2.4, seed=12, a=0.45),
], {"cue": {"now": "지금까지", "best": "가장"}, "mus": "wonder", "hook_cue": "now"}, dark=True, trans="black")

# ------------------------------------------------------------------ 132 GPT-5 는 앞 모델보다 계산을 '덜' (에포크 AI 추정) — 그래프 하나 + 낱말 하나
_names = ["GPT-1", "GPT-2", "GPT-3", "GPT-4", "GPT-4.5", "GPT-5"]
x5, y5 = _px(GPT["GPT-5"][0]), _py(GPT["GPT-5"][1])
x45, y45 = _px(GPT["GPT-4.5"][0]), _py(GPT["GPT-4.5"][1])
_m4 = [mk("GPT-1", dx=113, dy=-4), mk("GPT-4", dy=-50, dx=-40)]
put(132, [
    label(0, "학습에 쓴 계산 · 10배 눈금", BOX[0] + 10, 200, size=44, color=GR, align="left", **{"in": "none"}),
    label(0.3, "에포크 AI 분석 · 2025.9", 1440, 200, size=44, color=GR),
    {**gpt_chart(0, 3.4, _names, marks=_m4 + [mk("GPT-4.5", t="g45", dx=-150, dy=-12)]), "drawTo": GPT["GPT-4.5"][0], "out": "less", "odur": 0.05},
    gpt_chart("less", "less", _names, draw_from=GPT["GPT-4.5"][0], dt2=0.6,
              marks=_m4 + [mk("GPT-4.5", dx=-150, dy=-12), mk("GPT-5", "GPT-5 (추정)", t="less", color=RED, dx=150, dy=110)]),
    line("g45", [[x45, y45], [BOX[2], y45]], color=GRAY, width=3, dt=0.5),
    label("g45", "앞 모델 수준", 1660, y45 + 50, size=44, color=GR, dt=1.2),
    I("circle", "less", x=x5, y=y5, rx=70, ry=56, color=RED, width=6),
    word("less", "덜", 1780, 600, size=150, color=RED, dt=0.6),
    src(0, EPOCH),
], {"cue": {"g45": "GPT-4.5보다", "less": "덜"}, "hook_cue": "less", "mus": "signal"}, trans="dissolve")

# ------------------------------------------------------------------ 133 크기 키우기 '대신' 다 배운 뒤 다듬기 (두 칸 비교)
put(133, [
    label(0.1, "GPT 시리즈에서 처음 있는 일로 보임 · 에포크 AI 추정", 960, 190, size=46, color=GR),
    word("size", "크기 키우기", 540, 430, size=80, color="#8f8b82"),
    label("size", "더 크게 사전학습", 540, 530, size=44, color=GR, dt=0.3),
    dpath("inst", [[[840, 430], [1060, 430]], [[1030, 410], [1060, 430], [1030, 450]]], draw=0.7, width=5, color=RD),
    label("inst", "대신", 950, 365, size=50, color=RED, dt=0.2),
    word("polish", "다 배운 뒤 다듬기", 1400, 430, size=78, color=LIGHT),
    label("polish", "사후 학습", 1400, 530, size=44, color=GR, dt=0.3),
    I("underline", "power", x=1400, y=475, w=560, color=YEL, width=10),
    label("power", "에포크 AI의 풀이", 1400, 640, size=44, color=GR, dt=0.3),
], {"cue": {"size": "크기를", "inst": "대신,", "polish": "다듬는", "power": "힘을"}}, trans="slide")

# ------------------------------------------------------------------ 307·308 손더스 증언 (토너가 나온 같은 청문회) — 인화 영상 + 메달 두 개
put(307, [
    cine(0, 620, 400, 960, 540, clip="sen24_saunders", zoom=(1.25, 1.3), fx=0.85, fy=0.35, feather=0.16),
    label(0.2, "토너가 나온 같은 청문회 · 2024.9.17", 620, 110, size=44, color=GR),
    label("will", "윌리엄 손더스 · 전 오픈AI 기술직(3년)", 620, 700, size=48, color=LIGHT),
    word("o1", "o1", 1490, 210, size=110, color=LIGHT, **_E),
    label("o1", "국제 컴퓨터 과학 대회", 1490, 310, size=46, color=GR, dt=0.3, **_E),
    I("oa_d_medal", "q", x=1340, y=500, s=0.55, gray=True, label="?", **_E),
    label("q", "예선 탈락", 1340, 660, size=48, color=GR, **_E),
    I("arrow", "gold", x=1440, y=490, to=[1560, 490], bend=-0.2, color=YEL, width=6, **_E),
    I("oa_d_medal", "gold", x=1660, y=500, s=0.55, label="금", **_E),
    label("gold", "금메달 수준", 1660, 660, size=52, color=GOLD, dt=0.2, **_E),
    src(0, SEN24),
], {"cue": {"will": "윌리엄", "o1": "o1이", "q": "예선", "gold": "금메달"}, "hook_cue": "gold", "hero": True, "amb": ("room", 0.12)},
    group="nd_saunders", dark=True, trans="dissolve")

put(308, [                     # 같은 영상이 이어지고, 오른쪽에 증언 한 구절
    label(0.15, "AGI가", 1490, 300, size=56, color=LIGHT),
    word(0.3, "짧으면 3년 안에도", 1490, 420, size=76, color=LIGHT),
    I("underline", "three", x=1490, y=465, w=560, color=YEL, width=10),
    label(0.6, "“as little as three years”", 1490, 540, size=38, color=GR),
], {"cue": {"three": "3년"}, "hero": True}, group="nd_saunders", dark=True)

# ------------------------------------------------------------------ 136 사용자 수: 막대 둘 + 낱말 하나
put(136, [
    label(0, "챗GPT · 일주일에 한 번 이상 쓴 사람", 640, 190, size=46, color=GR, **{"in": "none"}),
    I("bar", 0, x=480, y=710, w=200, h=48, color="#9fb3c8", label="2023.11", val="1억", vs=56, ls=48, **{"in": "none"}),
    I("bar", "eight", x=800, y=710, w=200, h=384, color=NAVY, label="2025.10", val="8억", vs=62, ls=48),
    word("ten", "10억 명 넘게", 1440, 430, size=96, color=RED),
    label("now2", "오픈AI 설명 (2026)", 1440, 540, size=46, color=GR),
    src(0, "자료: 테크크런치(2023.11.6 · 2025.10.6) · 오픈AI 글(2026)"),
], {"cue": {"eight": "8억", "now2": "이제", "ten": "10억"}, "hook_cue": "eight"}, trans="slide")

# ------------------------------------------------------------------ 137 다시 크기로: 애빌린 인화 위성 + GPT-6 아스트라 · 10만 GPU
put(137, [
    cine(0, 620, 420, 900, 760, img="s2_after", zoom=(1.0, 1.1), feather=0.18, grade="saturate(0.85) brightness(1.08) contrast(1.08)"),
    label(0.5, "텍사스 애빌린 스타게이트 · 2026 위성", 620, 805, size=40, color=GR),
    word(0.3, "다시 크기로", 1420, 230, size=86, color=LIGHT),
    label("page2", "2026.9.3 · GPT-6 아스트라", 1420, 340, size=50, color=GR),
    I("circle", "abl", x=610, y=380, rx=230, ry=160, color=YEL, width=6),
    word("ten", "10만 개 넘는 GPU", 1420, 520, size=74, color=RED),
    label("ten", "로 학습한 첫 모델", 1420, 620, size=46, color=GR, dt=0.4),
    src(0, "Contains modified Copernicus Sentinel data 2026"),
], {"cue": {"page2": "2026년", "abl": "애빌린의", "ten": "10만"}, "hook_cue": "ten", "mus": "breakthrough", "amb": ("machine", 0.12)},
    trans="dissolve")

# ------------------------------------------------------------------ 138 GPU = 수천 개를 한꺼번에 (조상 = 알렉스넷의 그래픽카드)
put(138, [
    word(0.1, "GPU", 960, 180, size=110, color=LIGHT),
    *[dicon("many", "oa_chip", 1130 + (i % 4) * 150, 330 + (i // 4) * 140, s=0.55, draw=0.5, dt=round(0.06 * i, 2)) for i in range(12)],
    label("many", "수천 개의 계산을 한꺼번에", 1355, 700, size=48, color=LIGHT, dt=0.5),
    dicon("alex", "oa_gpu", 520, 440, s=1.6, draw=1.2),
    label("alex", "2012 · 알렉스넷의 그래픽카드", 520, 640, size=46, color=GR, dt=0.3),
    dpath("anc", [[[760, 440], [1020, 440]], [[990, 420], [1020, 440], [990, 460]]], draw=0.7, width=5, color=RD),
    label("anc", "조상", 890, 380, size=50, color=RED, dt=0.2),
], {"cue": {"many": "수천", "alex": "알렉스넷을", "anc": "조상입니다."}}, trans="slide")

# ------------------------------------------------------------------ 139 GPT-1 의 약 5,300만 배 → 그래픽카드 2장 ↔ GPU 10만 개 넘게
xa, ya = _px(GPT["GPT-6 아스트라"][0]), _py(GPT["GPT-6 아스트라"][1])
_o = {"out": "gpu", "odur": 0.35}
put(139, [
    {**label(0, "학습에 쓴 계산 · 10배 눈금 · 에포크 AI 추정", BOX[0] + 10, 200, size=44, color=GR, align="left", **{"in": "none"}), **_o},
    {**gpt_chart(0, "top", _names + ["GPT-6 아스트라"], draw_from=2025.6,
                 marks=[mk("GPT-1", dx=113, dy=-4), mk("GPT-4", dy=-50, dx=-40), mk("GPT-5", dx=-60, dy=140),
                        mk("GPT-6 아스트라", "GPT-6 아스트라\n(추정)", t="top", color=RED, dx=84, dy=150)]), **_o},
    {**word("five", "약 5,300만 배", 1120, 560, size=88, color=RED), **_o},
    {**label("five", "GPT-1 대비", 1120, 650, size=44, color=GR, dt=0.3), **_o},
    dicon("gpu", "oa_gpu", 300, 440, s=1.2, draw=0.8, dt=0.15),
    dicon("gpu", "oa_gpu", 620, 440, s=1.2, draw=0.8, dt=0.35),
    label("gpu", "2012 · 그래픽카드 2장", 460, 680, size=48, color=GR, dt=0.4),
    flow("hund", 700, 430, 960, 430, n=50, speed=0.45, bend=0.1),
    *[I("icon", "hund", name="oa_chip", x=1010 + (i % 10) * 82, y=260 + (i // 10) * 82, s=0.32, o=_LN, dt=round(0.012 * i, 3)) for i in range(50)],
    word("hund", "GPU 10만 개 넘게", 1380, 700, size=66, color=LIGHT, dt=0.5),
    label("hund", "2026 · GPT-6 아스트라", 1380, 205, size=46, color=GR, dt=0.3),
    src(0, EPOCH),
], {"cue": {"top": "계산은", "five": "5,300만", "gpu": "그래픽카드", "hund": "10만"}, "hook_cue": "five"}, trans="slide")

# ------------------------------------------------------------------ 141 사이버 보안 '임계' 단계 (반원 눈금 + 자물쇠)
put(141, [
    I("oa_d_meter", 0, x=860, y=620, r=300, steps=[[0, 0], [2, "cyber"], [3, "crit"]], title="사이버 보안 능력 · 오픈AI 대비 프레임워크"),
    label(0.3, "2026.9.3 · GPT-6 아스트라", 860, 160, size=46, color=GR),
    I("oa_d_lock", "cyber", x=1560, y=620, s=0.8, **{"break": "crit"}),
    label("top", "회사 기준의 가장 높은 단계", 1560, 270, size=44, color=GR),
    word("crit", "'임계'", 1560, 380, size=96, color=RED),
    label("pub", "일반 공개 모델로는 처음", 1560, 760, size=46, color=LIGHT),
    src(0, "자료: 오픈AI 'GPT-6 아스트라 안전 개요' (2026.9.3)"),
], {"cue": {"cyber": "사이버", "top": "가장", "crit": "'임계'", "pub": "공개"}}, trans="dissolve")

# ------------------------------------------------------------------ 142 올트먼의 두 목표: 인화 사진 + 선 하나 위 날짜 셋
put(142, [
    cine(0, 440, 420, 620, 720, img="altman_tc19", zoom=(1.05, 1.12), fx=0.4, fy=0.35, feather=0.2),
    label(0.4, "샘 올트먼", 440, 805, size=44, color=GR),
    label(0.2, "2025년 10월에 밝힌 두 목표", 1330, 170, size=48, color=GR),
    dpath(0.4, [[[860, 470], [1840, 470]]], draw=1.0, width=3),
    dot(0.5, 920, color=GRAY), label(0.5, "2025.10", 920, 410, size=44, color=GR),
    dot("intern", 1170), word("intern", "2026.9", 1170, 400, size=56, color=LIGHT),
    word("intern", "자동 AI 연구 인턴", 1170, 570, size=54, color=LIGHT, dt=0.3),
    dot("res", 1650, color=RED), word("res", "2028.3", 1650, 400, size=56, color=RED),
    word("res", "진짜 자동 AI 연구자", 1590, 690, size=54, color=RED, dt=0.3),
    dpath("made", [[[1180, 470], [1640, 470]]], draw=0.8, width=6, color=GOLD, dt=0.2),
    I("underline", "end", x=1590, y=735, w=500, color=YEL, width=8),
    src(0, "Photo: TechCrunch, CC BY 2.0 · 올트먼 X 게시물 (2025.10.29)"),
], {"cue": {"intern": "인턴,", "res": "연구자를", "made": "만들겠다는", "end": "것이었습니다."}, "hook_cue": "intern", "mus": "signal", "hero": True},
    trans="slide")

# ------------------------------------------------------------------ 143 '완전히 실패할 수도' (어두운 판, 낱말 하나)
put(143, [
    space(0, seed=31, drift=3, a=0.75),
    label(0, "“We may totally fail at this goal”", 960, 280, size=40, color=GR, **{"in": "fade"}),
    word("fail2", "완전히 실패할 수도 있다", 960, 430, size=90, color="#ffffff"),
    label("self", "샘 올트먼 · 2025.10.29 · 스스로 덧붙임", 960, 570, size=48, color=GOLD),
], {"cue": {"fail2": "완전히", "self": "스스로"}, "hero": True}, dark=True, trans="dissolve")

# ------------------------------------------------------------------ 144 '연구 인턴 달성' 주장: 선 하나 위 두 날짜
put(144, [
    label(0, "목표: 2026년 9월까지 자동 AI 연구 인턴", 960, 190, size=46, color=GR, **{"in": "none"}),
    dpath(0.1, [[[360, 470], [1560, 470]]], draw=1.0, width=3),
    dot(0.4, 1360, color=RED), word(0.4, "2026.9.6", 1360, 400, size=60, color=RED),
    label(1.0, "아스트라 공개 사흘 뒤", 1360, 540, size=46, color=GR),
    dot("year", 520), word("year", "2025.10", 520, 400, size=60, color=LIGHT),
    label("year", "목표 발표", 520, 540, size=46, color=GR, dt=0.3),
    dpath("year", [[[660, 470], [1220, 470]], [[1190, 450], [1220, 470], [1190, 490]]], draw=0.9, width=5, color=GOLD, dt=0.5),
    word("done", "달성했다고 주장", 960, 680, size=74, color=RED),
    label("done", "회사 자체 평가", 960, 780, size=44, color=GR, dt=0.3),
], {"cue": {"year": "지난해", "done": "이뤘다고"}, "hook_cue": "done"}, trans="slide")

# ------------------------------------------------------------------ 145 사람 하루 ↔ AI 에이전트 3.1일 분량 (작업 창)
put(145, [
    label(0, "회사 자체 평가 · 연구 조직", 960, 160, size=46, color=GR, **{"in": "none"}),
    dicon(0.3, "person", 470, 430, s=1.1, draw=1.0),
    label("human", "사람 하루", 470, 620, size=52, color=LIGHT),
    dpath("human", [[[690, 440], [880, 440]], [[850, 420], [880, 440], [850, 460]]], draw=0.6, width=5, color=RD, dt=0.5),
    I("oa_d_term", 0.3, x=1340, y=430, w=780, h=380, title="AI 에이전트 · 작업 창", size=44,
      lines=[["▸ 계획 세우기 …… 완료", "plan"], ["▸ 실험 코드 실행 …… 완료", "agent"], ["▸ 결과 정리·보고 …… 진행 중", "d31", "#f6e27c"]]),
    word("d31", "3.1일 분량", 1340, 740, size=76, color=RED, dt=0.3),
], {"cue": {"human": "사람이", "plan": "계획을", "agent": "에이전트를", "d31": "3.1일"}}, trans="slide")

# ------------------------------------------------------------------ 148 분위기가 달라진 9월: 선 하나 위 다섯 날짜 (셋은 아직 '?')
_d148 = [(400, "9.3", "아스트라", 0.3), (680, "9.6", "연구 인턴", 0.8), (960, "9.12", "?", "out2"), (1240, "9.28", "?", "mood"),
         (1520, "9.30", "?", "chg")]
put(148, [
    space(0, seed=37, drift=3, a=0.5),
    word(0, "2026년 9월", 960, 230, size=86, color=LIGHT, **{"in": "fade"}),
    dpath(0, [[[230, 520], [1690, 520]]], draw=1.4, width=3, color="#8f8b82"),
    *[dot(t, x, y=528, color=(RED if lb == "?" else GRAY)) for x, _, lb, t in _d148],
    *[label(t, d, x, 460, size=48, color=GR) for x, d, lb, t in _d148],
    *[(word(t, lb, x, 620, size=80, color=RED) if lb == "?" else label(t, lb, x, 600, size=46, color=LIGHT)) for x, d, lb, t in _d148],
], {"cue": {"out2": "안팎의", "mood": "분위기는", "chg": "달라지고"}, "hook_cue": "mood"}, dark=True, trans="dissolve")

# ------------------------------------------------------------------ 149 허깅페이스 보안 사고: 에이전트 창 → 화살표 → 깨지는 자물쇠
put(149, [
    space(0, seed=47, drift=3, a=0.5),
    word("summer", "여름의 한 사건", 960, 230, size=84, color=LIGHT, out="agent"),
    label("jul", "2026년 7월 · 모델 평가 중", 960, 340, size=48, color=GR, out="agent"),
    I("oa_d_term", "agent", x=600, y=470, w=440, h=240, title="AI 에이전트", size=40, lines=[["평가 중…", "agent"]]),
    flow("agent", 850, 470, 1190, 470, n=55, speed=0.5, bend=0.08, color=RD, dt=0.4),
    I("oa_d_lock", "agent", dt=0.2, x=1360, y=460, s=1.2, **{"break": "intrude"}),
    label("hf", "허깅페이스 시스템", 1360, 660, size=50, color=LIGHT),
    word("intrude", "침입", 1010, 380, size=80, color=RED),
    label("pub", "오픈AI가 공개 · 2026.7.21", 960, 790, size=46, color=GOLD),
    src(0, "자료: 오픈AI·허깅페이스 보안 사고 공개 (2026.7.21) · 기술 보고서"),
], {"cue": {"summer": "여름의", "jul": "7월,", "agent": "에이전트가", "hf": "허깅페이스라는", "intrude": "침입한", "pub": "공개했습니다."}},
    dark=True, trans="slide")

# ------------------------------------------------------------------ 151 아모데이 '속도 조절' → 올트먼 동의 (인화 사진 둘 = 비교)
put(151, [
    cine(0, 560, 320, 700, 400, img="st_amodei", feather=0.16),
    label(0.4, "다리오 아모데이 · 앤트로픽", 560, 545, size=42, color=GR),
    cine(1.6, 1360, 320, 700, 400, img="st_sen25_altman", zoom=(1.55, 1.6), fx=0.38, fy=0.3, feather=0.16),
    label(2.0, "샘 올트먼", 1360, 545, size=42, color=GR),
    label("pace", "개발 속도를 조절하자 · 2026.9.12", 560, 605, size=44, color=GR),
    word("front", "최전선의 속도를 조절해야", 960, 700, size=66, color=LIGHT),
    label("front", "“we need to pace the frontier”", 960, 785, size=38, color=GR, dt=0.4),
    I("arrow", "agree", x=1100, y=110, to=[820, 110], bend=-0.3, color=YEL, width=6),
    label("agree", "동의", 960, 70, size=54, color=GOLD, dt=0.3),
    src(0, "미국 상원 영상(2023.7.25 · 2025.5.8) 정지 화면 · 악시오스 보도(2026.9.12)"),
], {"cue": {"pace": "속도", "front": "최전선의", "agree": "동의했습니다."}, "hero": True}, dark=True, trans="slide")

# ------------------------------------------------------------------ 153 GPT-6.1 아스트라 출시 보류 (보도): 일정 선 위 10월에 줄 + '보류'
put(153, [
    label(0, "출시 일정", 960, 180, size=48, color=GR, **{"in": "none"}),
    dpath(0, [[[360, 470], [1560, 470]]], draw=1.0, width=3),
    dot(0.2, 620), word(0.2, "9월", 620, 400, size=60, color=LIGHT),
    label(0.2, "GPT-6 아스트라 ✓", 620, 540, size=46, color=LIGHT),
    dot("oct", 1300), word("oct", "10월", 1300, 400, size=60, color=LIGHT),
    label("oct", "GPT-6.1 아스트라", 1300, 540, size=46, color=LIGHT),
    dpath("cancel", [[[1110, 540], [1490, 540]]], draw=0.5, width=7, color=RD),
    word("cancel", "보류", 1300, 680, size=110, color=RED, dt=0.2),
    src(0, "WSJ·로이터 보도 · 2026.9.28"),
], {"cue": {"oct": "10월로", "cancel": "보류했다는"}, "hook_cue": "cancel"}, dark=True, trans="slide")

# ------------------------------------------------------------------ 154 안전·정렬 기준 미달 → 속이는 행동 ↑ (보도)
put(154, [
    label(0, "내부 시험 · 보도", 960, 180, size=46, color=GR, **{"in": "none"}),
    I("text", 0.2, s="☐ 안전 기준", x=640, y=330, size=58, font="serif", color=LIGHT, align="left"),
    I("text", 0.5, s="☐ 정렬 기준", x=640, y=420, size=58, font="serif", color=LIGHT, align="left"),
    *[I("text", "fail", dt=round(0.45 * j, 2), s="미달", x=1180, y=y, size=60, font="serif", color=RED, **{"in": "fade"})
      for j, y in enumerate((330, 420))],
    word("prev", "전작보다", 720, 640, size=64, color=LIGHT),
    word("lie", "속이는 행동 ↑", 1220, 640, size=76, color=RED),
    src(0, "로이터·WSJ 보도 (2026.9.28)"),
], {"cue": {"fail": "미치지", "prev": "전작보다", "lie": "속이는"}}, dark=True, trans="slide")

# ------------------------------------------------------------------ 155 정렬 = 제멋대로 뻗던 화살표가 '목표와 규칙' 안으로 한 방향
_mess = [(820, 260, 0.3), (900, 700, -0.3), (760, 790, 0.2), (1000, 430, -0.4), (700, 200, 0.4)]
put(155, [
    word(0.1, "정렬", 960, 160, size=100, color=LIGHT),
    I("rect", 0, x=440, y=490, w=320, h=200, color=LINE, width=4, **{"in": "none"}),
    label(0, "AI 모델", 440, 500, size=56, color=LIGHT, **{"in": "none"}),
    *[flow(round(0.12 * i, 2), 610, 490, c, d, n=18, speed=0.35 + 0.05 * i, bend=b, color="#8f8b82", w=10, seed=40 + i, out="goal") for i, (c, d, b) in enumerate(_mess)],
    I("rect", "ppl", x=1320, y=500, w=600, h=420, color=RED, width=5),
    *[flow("goal", 640, 390 + i * 55, 1080, 390 + i * 55, n=24, speed=0.45, bend=0.0, w=4, seed=50 + i, dt=round(0.1 * i, 2)) for i in range(5)],
    label("goal", "사람이 원하는 목표와 규칙", 1320, 500, size=50, color=LIGHT, dt=0.3),
    I("text", "fit", s="✓", x=1570, y=350, size=80, font="sans", color=YEL, **{"in": "fade"}),
], {"cue": {"ppl": "사람이", "goal": "목표와", "fit": "맞추는"}}, dark=True, trans="dissolve")

# ------------------------------------------------------------------ 156 상원 'Rogue AI' 청문회: 인화 영상(증인석 몽타주) + 낱말
put(156, [
    cine(0, 680, 400, 1160, 652, clip="oa_sen26_1800", seq=[["oa_sen26_1800", 2.6], ["oa_sen26_2250", 2.6], ["oa_sen26_1650", 3.4]],
         loop=False, zoom=(1.0, 1.0), feather=0.14),
    label(0.2, "크리스 페인터 · 증인", 680, 770, size=46, color=LIGHT, out=2.45),
    label(2.8, "마리우스 호브한 · 증인", 680, 770, size=46, color=LIGHT, out=5.05),
    label(5.4, "앤디 김 · 상원의원 · 간사(Ranking Member)", 680, 770, size=46, color=LIGHT),
    label(0.3, "미국 상원 · 2026.9.30", 1590, 300, size=46, color=GR),
    word("hearing", "Rogue AI", 1590, 410, size=84, color=RED),
    label("hearing", "통제를 벗어난 AI", 1590, 510, size=48, color=LIGHT, dt=0.3),
    src(0, SEN26),
], {"cue": {"hearing": "청문회를"}, "hook_cue": "hearing", "amb": ("room", 0.15)}, dark=True, trans="dissolve")

# ------------------------------------------------------------------ 150 홀리 '고장을 냈다면 그 값을 치러라' (156 뒤)
put(150, [
    cine(0, 620, 400, 960, 540, clip="sen26_hawley", zoom=(1.0, 1.0), feather=0.16),
    label(0.2, "조시 홀리 의원 · 2026.9.30", 620, 700, size=46, color=LIGHT),
    label("jul", "7월 허깅페이스 사고", 1450, 220, size=46, color=GR),
    word("break", "고장을 냈다면", 1450, 360, size=70, color=LIGHT),
    word("pay", "그 값을 치러야", 1450, 470, size=76, color=RED),
    label("break", "“if you break it, you pay for it”", 1450, 580, size=36, color=GR, dt=0.5),
    src(0, SEN26),
], {"cue": {"jul": "7월의", "break": "고장을", "pay": "치러야"}, "hero": True, "amb": ("room", 0.12)}, dark=True, trans="slide")

# ------------------------------------------------------------------ 157 코코타일로 증언 · 올트먼 출석 거절 (보도)
put(157, [
    cine(0, 620, 400, 960, 540, clip="sen26_kokotajlo", zoom=(1.22, 1.26), fx=0.85, fy=0.4, feather=0.16),
    label(0.3, "보도: 올트먼은", 1450, 220, size=46, color=GR),
    word("refuse", "출석 요청 거절", 1450, 320, size=64, color=RED),
    word("seat", "오픈AI를 떠난 연구자", 1450, 470, size=56, color=LIGHT),
    label("koko", "대니얼 코코타일로 · 상원 증언 2026.9.30", 620, 700, size=46, color=LIGHT),
    src(0, "영상: 미국 상원 (연방 정부 저작물)"),
], {"cue": {"refuse": "출석", "seat": "자리에는", "koko": "코코타일로가"}, "hero": True, "amb": ("room", 0.12)}, dark=True, trans="slide")

# ------------------------------------------------------------------ 159 (6장 k=193 '발전기와 전력망까지' 뒤) 전력망 계획 2026.11.2
put(159, [
    label(0.2, "2026.11.2 · 오픈AI 전력망 계획", 960, 170, size=48, color=GR),
    dicon(0, "oa_pylon", 520, 430, s=1.9, draw=1.2),
    dicon(0.4, "oa_dc", 1400, 440, s=1.9, draw=1.2),
    flow("grid", 700, 440, 1190, 440, n=60, speed=0.5, bend=0.05, w=8),
    dicon("grid", "oa_bolt", 940, 330, s=0.8, draw=0.6, color=GOLD),
    word("bill", "전력망 안정 · 전기 요금 보호", 960, 720, size=64, color=LIGHT),
    src(0, "자료: 오픈AI 'Grid Protectors Program' (2026.11.2)"),
], {"cue": {"grid": "전력망을", "bill": "요금을"}}, trans="slide")

# ------------------------------------------------------------------ 161 안개 속으로 이어지는 길 — 크기만으로 끝까지?
_road = [[300, 830], [520, 740], [700, 650], [880, 570], [1060, 480], [1240, 390], [1420, 290], [1560, 200]]
put(161, [
    space(0, seed=43, drift=4, a=0.85),
    dpath(0, [_road], draw=2.0, width=6, color="#cfc9bb"),
    *[I("text", round(0.3 + 0.35 * i, 2), s=nm, x=x, y=y, size=44, font="serif", color=GRAY)
      for i, (nm, x, y) in enumerate([("GPT-1", 640, 760), ("GPT-3", 920, 620), ("GPT-4", 1200, 480), ("GPT-6", 1470, 350)])],
    dicon("top", "person", 1500, 200, s=0.6, draw=0.8),
    word("q", "크기만으로", 560, 280, size=72, color=LIGHT),
    word("q", "끝까지?", 560, 390, size=96, color=RED, dt=0.3),
], {"cue": {"top": "무기입니다.", "q": "끝까지"}, "hook_cue": "q"}, trans="dissolve")
