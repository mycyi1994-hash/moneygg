"""오픈AI 편 화면 NC — 비트 85~128 (4장 '정점과 닷새'), 어두운 판 v2 — 세 가지 섞기 (2026-11-10 사용자 선택).

- 우주·추상(개념·질문): 85 장 표지 · 86 수많은 사람이 한꺼번에(빛 흐름이 핵으로) · 93 정점 · 95~98 닷새(옅은 우주 위 선 달력) ·
  108 이 닷새는 무엇을 · 111 더 오래된 긴장(양쪽 빛 흐름이 부딪힘) · 118 2015년의 약속 · 127 지켜졌을까
- 영화 같은 실사(사건·인물·문서): 88~92 2023 상원 · 99 브록먼·무라티 · 102 올트먼·브록먼 → MS · 109 토너 · 112 수츠케버 ·
  113 올트먼 · 119 머스크 · 120·122 소장 · 125 오클랜드 연방 법원
- 분필빛 선 그림(설명): 87 · 94 · 104 · 107 · 114~117 · 124 · 126 · 128 · 닷새 달력 칸
사실·숫자·이름·날짜·출처 글은 v1 그대로. hook_cue·amb·mus·hero 도 그대로 (훅 간격·환경음·음악이 바뀌지 않게).
"""
from __future__ import annotations

from ._kit import I
from ._oa import V, num
from ._oa_assets import IMAGES
from ._oa_nx import cine, dicon, dpath, flow, net, orb, space
from ._oa_vis_mj import label, src, word

IMAGES.setdefault("oakland_fed", "assets/img/oa_p_oakland_federal_bldg.jpg")

LIGHT, GOLD, REDN, GRAYN, DIM, BLUE = "#f3efe6", "#e8c75a", "#d0655b", "#a7a296", "#8e8a82", "#7fb3c8"
WHITE = "#ffffff"
LINEO = {"color": "#cfc9bb", "fill": "rgba(0,0,0,0)"}
SEN23 = "영상: 미국 상원 법사위원회 (2023.5.16)"
SEN24 = "영상: 미국 상원 법사위원회 (2024.9.17)"
JUR = "Photo: Steve Jurvetson, CC BY 2.0"
MIRA = {"zoom": (2.0, 2.1), "fx": 0.68, "fy": 0.22}         # 무라티 옆모습 — 얼굴만
ALT_B = {"zoom": (1.6, 1.7), "fx": 0.50, "fy": 0.33}        # st_sen23_altman (2023.5 청문회) 얼굴
ALT25 = {"zoom": (2.0, 2.08), "fx": 0.46, "fy": 0.2}        # altman25 (TED 2025) 얼굴
ILYA = {"zoom": (2.2, 2.35), "fx": 0.61, "fy": 0.6}         # 2014 스탠퍼드 패널 사진에서 수츠케버

# 닷새 달력: 분필빛 선으로 그려지는 다섯 칸 (토 = 파랑, 일 = 빨강 — 한국 달력 색)
CX = [960 + (i - 2) * 230 for i in range(5)]
CY = 300
DAYS = [("17", "금", LIGHT), ("18", "토", BLUE), ("19", "일", REDN), ("20", "월", LIGHT), ("21", "화 밤", LIGHT)]

VIS: dict[int, dict] = {}


def put(k, items, kw=None, **vk):
    VIS[k] = {"vis": V(items, **vk), "kw": kw or {}}


def END(it: dict) -> dict:
    it["out"] = "end"
    return it


def box(cx, cy, w, h):
    return [[cx - w / 2, cy - h / 2], [cx + w / 2, cy - h / 2], [cx + w / 2, cy + h / 2], [cx - w / 2, cy + h / 2], [cx - w / 2, cy - h / 2]]


def cal_box(t, i, now=False) -> list[dict]:
    """달력 한 칸: 처음엔 분필 선으로 그려짐, now = 이미 그려져 있음 (장면이 바뀌어 다시 펼칠 때)."""
    if now:
        return [I("rect", 0, x=CX[i], y=CY, w=200, h=170, color="#cfc9bb", width=3, **{"in": "none"})]
    return [dpath(t, [box(CX[i], CY, 200, 170)], draw=0.9, width=3, dt=i * 0.18)]


def cal_day(t, i, now=False) -> list[dict]:
    """칸 안 날짜 (명조 숫자 + 손글씨 요일)."""
    d, wd, col = DAYS[i]
    kw = {"in": "none"} if now else {}
    return [I("text", 0 if now else t, s=d, x=CX[i], y=CY + 5, size=82, font="serif", color=col, **kw),
            I("text", 0 if now else t, s=wd, x=CX[i], y=CY + 62, size=36, font="hand", color=GRAYN, **kw)]


def cal_hot(t, i, now=False) -> dict:
    """그날 = 금색 테두리."""
    return I("rect", 0 if now else t, x=CX[i], y=CY, w=212, h=182, color=GOLD, width=5, **({"in": "none"} if now else {}))


def cal_again(upto: int, hot=(0,)) -> list[dict]:
    """다시 펼치는 달력: 0..upto-1 칸은 날짜까지 처음부터, 나머지 칸은 빈 네모."""
    out = []
    for i in range(5):
        out += cal_box(0, i, now=True)
        if i < upto:
            out += cal_day(0, i, now=True)
    out += [cal_hot(0, i, now=True) for i in hot]
    return out


# ================================================================ 4장-1 정점
# 85 — 4장 표지(우주, 2.4초) → 2022.11.30 챗GPT: 컴퓨터 선 그림이 그려지고 대화 두 줄
put(85, [
    space(0, seed=41, drift=4),
    label(0.1, "4장", 960, 330, size=64, color=DIM, out=2.4),
    word(0.3, "정점과 닷새", 960, 470, size=120, color=WHITE, out=2.4),
    label(2.5, "2022.11.30", 960, 130, size=50, color=GRAYN),
    dicon(2.5, "computer", 960, 390, s=1.6, draw=1.2),
    label("talk", "“저녁 메뉴 추천해 줘”", 450, 300, size=46, color=GRAYN),
    label("talk", "“이런 건 어때요?”", 1480, 460, size=46, color=BLUE, dt=0.6),
    word("chat", "챗GPT", 960, 740, size=110, color=GOLD),
], {"cue": {"talk": "대화하는", "chat": "챗GPT였습니다."}, "hook_cue": "chat", "amb": ("room", 0.12)}, dark=True, trans="black")

# 86 — 닷새 만에 100만 명(우주·추상): 사방에서 빛 알갱이가 가운데 핵으로 모여듦 + 숫자 하나
put(86, [
    orb(0, x=700, y=440, r=90),
    flow(0.1, 120, 160, 640, 410, n=40, speed=0.32, bend=0.15, seed=3),
    flow(0.2, 140, 760, 650, 480, n=40, speed=0.28, bend=-0.18, seed=5),
    flow(0.3, 1200, 90, 760, 400, n=36, speed=0.30, bend=-0.2, seed=8),
    flow(0.4, 1240, 800, 760, 490, n=36, speed=0.26, bend=0.2, seed=11),
    label(0.3, "공개 닷새 만에", 1430, 250, size=50, color=GRAYN),
    num("mil", 100, 1430, 420, size=150, color=GOLD, suf="만 명", v0=0, roll=1.0),
    label("talk", "수많은 사람이 한꺼번에", 1430, 570, size=48, color=REDN),
], {"cue": {"mil": "100만", "talk": "수많은"}}, trans="dissolve")

# 87 — 2023.1 마이크로소프트 → 오픈AI(선 그림): 두 낱말 사이 화살표가 그려지고 금액
put(87, [
    label(0.2, "2023.1 · 협력 연장", 960, 170, size=48, color=GRAYN),
    word(0.1, "마이크로소프트", 560, 330, size=76, color=LIGHT),
    dpath("ext", [[[880, 330], [1110, 330]], [[1080, 310], [1110, 330], [1080, 350]]], draw=0.8, width=5, color=REDN),
    word(0.3, "오픈AI", 1360, 330, size=76, color=LIGHT),
    label("more", "수십억 달러", 960, 540, size=60, color=LIGHT, out="ten"),
    num("ten", 100, 960, 560, size=120, color=GOLD, suf="억 달러", v0=0, roll=1.0),
    label("bodo", "(보도에 따르면)", 960, 690, size=44, color=GRAYN),
], {"cue": {"ext": "연장하며", "more": "수십억", "bodo": "보도에", "ten": "100억"}}, trans="slide")

# 88 — GPT-4(3월) → 5월 16일 첫 상원 청문회(실사): 영화 같은 영상 + 낱말
put(88, [
    cine(0, 680, 420, 1100, 620, clip="sen23_altman", zoom=(1.0, 1.0), feather=0.16),
    label(0.4, "샘 올트먼 · 2023.5.16 미국 상원 법사위원회", 680, 790, size=40, color=GRAYN),
    label("gpt4", "GPT-4 · 2023.3", 1530, 300, size=50, color=BLUE),
    word("first", "첫 청문회", 1530, 430, size=84, color=LIGHT),
    src(0, SEN23),
], {"cue": {"gpt4": "GPT-4가", "first": "처음으로"}, "hero": True, "amb": ("room", 0.14)}, trans="dissolve")

# 89 — AI가 복제한 개회사 목소리(실사 + 선): 영상 옆으로 금빛 소리 물결이 그려짐
put(89, [
    cine(0, 640, 420, 1000, 562, clip="sen23_open", zoom=(1.0, 1.0), feather=0.16),
    label(0.4, "리처드 블루먼솔 · 소위원장 · 개회사", 640, 770, size=40, color=GRAYN),
    dpath("voice", [[[1240, 420], [1280, 360], [1320, 480], [1360, 330], [1400, 500], [1440, 380], [1480, 460], [1520, 400], [1560, 440]]],
          draw=1.0, width=5, color=GOLD),
    word("ai", "AI가 복제한 목소리", 1420, 600, size=62, color=REDN),
    src(0, SEN23),
], {"cue": {"voice": "목소리로", "ai": "AI가"}, "hero": True, "amb": ("room", 0.14)}, trans="dissolve")

# 90 — 원고도 챗GPT가: 같은 영상이 왼쪽으로 물러나고 영어 한 구절 + 낱말
put(90, [
    cine(0, 560, 420, 820, 461, clip="sen23_open", zoom=(1.0, 1.0), feather=0.18, fin=0.01),
    label(0.2, "“written by ChatGPT”", 1420, 320, size=40, color=GRAYN),
    word("gpt", "원고도 챗GPT가", 1420, 430, size=74, color=LIGHT),
    I("underline", "gpt", dt=0.5, x=1420, y=475, w=540, color=GOLD, width=8),
    label(0.4, "청문회 기록 S. Hrg. 118-037", 1420, 570, size=40, color=GRAYN),
    src(0, SEN23),
], {"cue": {"gpt": "챗GPT가"}, "amb": ("room", 0.1)}, trans="dissolve")

# 91 — "상당히 잘못될 수 있다"(실사)
put(91, [
    cine(0, 620, 420, 1000, 562, clip="sen23_altman2", zoom=(1.0, 1.0), feather=0.16),
    label(0.3, "샘 올트먼 · 2023.5.16", 620, 770, size=40, color=GRAYN),
    label(0.3, "“it can go quite wrong”", 1460, 310, size=40, color=GRAYN),
    label(0.4, "이 기술이 잘못되면", 1460, 400, size=50, color=LIGHT),
    word("wrong", "상당히 잘못될 수 있다", 1460, 510, size=64, color=REDN),
    src(0, "미국 상원 법사위원회 (2023.5.16) · 기록 S. Hrg. 118-037"),
], {"cue": {"wrong": "잘못될"}, "hook_cue": "wrong", "hero": True, "amb": ("room", 0.12)}, trans="dissolve")

# 92 — 가장 두려운 것: 세상에 큰 해(실사)
put(92, [
    cine(0, 620, 420, 1000, 562, clip="sen23_altman3", zoom=(1.0, 1.0), feather=0.16),
    label(0.3, "2023.5.16 질의응답", 620, 770, size=40, color=GRAYN),
    label(0.3, "“significant harm to the world”", 1460, 300, size=38, color=GRAYN),
    label(0.4, "가장 두려운 것은", 1460, 390, size=50, color=LIGHT),
    word("harm", "세상에 큰 해", 1460, 500, size=86, color=REDN),
    src(0, SEN23),
], {"cue": {"harm": "해를"}, "hero": True, "amb": ("room", 0.1)}, trans="dissolve")

# 93 — 가장 높은 곳(우주 + 선): 별빛 아래 산등성이가 그려지고 꼭대기에 금빛
put(93, [
    space(0, seed=47, drift=3, a=0.75),
    dpath(0.1, [[[300, 700], [600, 500], [760, 570], [1000, 250], [1240, 540], [1400, 470], [1620, 700]]], draw=1.6, width=4),
    orb("top", x=1000, y=225, r=34),
    label("top", "오픈AI · 2023", 1000, 120, size=46, color=GOLD),
    label("world", "세계가 주목하는 회사", 520, 380, size=48, color=GRAYN),
    label("congress", "의회가 묻는 CEO", 1480, 380, size=48, color=GRAYN),
    word("top", "정점", 1000, 790, size=96, color=LIGHT),
], {"cue": {"world": "세계가", "congress": "의회가", "top": "높은"}}, trans="dissolve")

# 94 — 데브데이(2023.11.6, 선 그림): 무대 선이 그려지고 객석 사람들 + 주간 1억 명
put(94, [
    label(0.2, "2023.11.6 · 첫 개발자 행사", 960, 110, size=48, color=GRAYN),
    word("devday", "OpenAI DevDay", 960, 230, size=76, color=LIGHT),
    dpath(0.3, [[[460, 540], [1460, 540]]], draw=0.8, width=4),
    I("people", 0.4, n=12, k=0, cols=12, gap=84, ps=0.36, x=960, y=660, step=0.03, fill="rgba(233,228,216,0.30)"),
    word("eok", "주간 1억 명", 960, 420, size=96, color=GOLD),
], {"cue": {"devday": "데브데이", "eok": "1억"}, "hook_cue": "eok", "amb": ("cheer", 0.12)}, trans="slide")

# ================================================================ 4장-2 추락: 2023년 11월의 닷새 (옅은 우주 위 분필 달력 다섯 칸)
put(95, [
    space(0, seed=53, drift=2, a=0.55),
    *[b for i in range(5) for b in cal_box(0.3, i)],
    END(word("five", "모든 것이 닷새 만에", 960, 600, size=100, color=WHITE)),
    END(I("underline", "five", dt=0.6, x=960, y=645, w=880, color=GOLD, width=8)),
], {"cue": {"five": "닷새"}, "hook_cue": "five"}, group="five", dark=True, trans="black")

put(96, [
    *cal_day("day", 0), cal_hot("day", 0),
    END(word("short", "짧은 발표문", 960, 600, size=90, color=WHITE)),
    END(label("noon", "금요일 정오 무렵 · 오픈AI 이사회", 960, 710, size=48, color=GRAYN)),
], {"cue": {"day": "17일", "short": "짧은", "noon": "무렵,"}}, group="five", dark=True)

put(97, [
    END(label(0.2, "“not consistently candid”", 960, 510, size=42, color=GRAYN)),
    END(word("candid", "일관되게 솔직하지 않았다", 960, 610, size=80, color=WHITE)),
    END(I("underline", "candid", dt=0.8, x=960, y=655, w=960, color=GOLD, width=8)),
    END(label("out", "CEO 해임", 960, 750, size=56, color=REDN)),
], {"cue": {"candid": "솔직하지", "out": "물러나게"}}, group="five", dark=True)

put(98, [
    END(label(0.3, "이사회 6명", 960, 470, size=50, color=GRAYN)),
    END(I("people", 0.2, n=6, k=1, cols=6, gap=150, ps=0.5, x=960, y=600, step=0.08, hl="ilya", fill="rgba(233,228,216,0.35)")),
    END(word("ilya", "일리야 수츠케버 · 공동 창업자", 960, 770, size=60, color=REDN)),
], {"cue": {"ilya": "일리야"}, "hook_cue": "ilya"}, group="five", dark=True)

# 99 — 브록먼(사임) · 무라티(임시 CEO): 영화 같은 사진 두 장 (비교 두 칸)
put(99, [
    cine(0.2, 600, 430, 560, 640, img="brockman", zoom=(1.0, 1.06), feather=0.18),
    label(0.6, "그레그 브록먼", 600, 790, size=46, color=LIGHT),
    label("left", "의장에서 밀려난 뒤 사임", 600, 90, size=46, color=REDN),
    cine("mira", 1320, 430, 560, 640, img="murati", feather=0.18, **MIRA),
    label("mira", "미라 무라티", 1320, 790, size=46, color=LIGHT, dt=0.4),
    label("mira", "임시 CEO", 1320, 90, size=52, color=GOLD),
    src(0, "Image: The Simulation #361, CC BY 3.0 · Photo: SWinxy, CC BY 4.0"),
], {"cue": {"left": "떠났고,", "mira": "무라티가"}, "hero": True}, dark=True, trans="dissolve")

# 100 — 주말 · 복귀 협상 (달력 다시: 17 금색, 18·19 채워짐)
put(100, [
    *cal_again(1, hot=(0,)),
    *cal_day(0.3, 1), *cal_day(0.8, 2),
    END(word("back", "복귀 협상", 960, 600, size=96, color=WHITE)),
    END(label(0.5, "주말 · 회사 밖", 960, 710, size=48, color=GRAYN)),
], {"cue": {"back": "복귀를"}, "amb": ("office", 0.1)}, group="five2", dark=True, trans="dissolve")

# 102 — 11.20(월): 올트먼·브록먼(실사) → 마이크로소프트로 빛 알갱이가 흘러감
put(102, [
    label(0.1, "11.20 (월)", 620, 100, size=50, color=GOLD),
    cine(0.3, 440, 440, 380, 470, img="st_sen23_altman", feather=0.2, **ALT_B),
    label(0.6, "샘 올트먼", 440, 710, size=44, color=LIGHT),
    cine("d20", 820, 440, 380, 470, img="brockman", zoom=(1.0, 1.05), feather=0.2),
    label("d20", "그레그 브록먼", 820, 710, size=44, color=LIGHT, dt=0.3),
    flow("altbro", 1000, 440, 1250, 420, n=44, speed=0.38, bend=0.1),
    word("msw", "마이크로소프트", 1530, 400, size=74, color=LIGHT),
    label("join", "새 AI 연구팀 합류", 1530, 510, size=54, color=GOLD),
    label("ms", "발표: 사티아 나델라 CEO", 1530, 610, size=44, color=GRAYN),
    src(0, "미국 상원 법사위원회 (2023.5.16) · Image: The Simulation #361, CC BY 3.0"),
], {"cue": {"d20": "20일,", "msw": "마이크로소프트의", "ms": "나델라가", "altbro": "올트먼과", "join": "합류한다고"}, "hook_cue": "join",
    "hero": True}, dark=True, trans="dissolve")

# 103 — 같은 날: 직원 770명 중 700명 넘게 (달력 20 금색)
put(103, [
    *cal_again(3, hot=(0,)),
    *cal_day(0.2, 3), cal_hot(0.5, 3),
    END(I("people", 0.2, n=77, k=71, cols=14, gap=56, ps=0.28, x=720, y=640, step=0.02, hl="seven", fill="rgba(233,228,216,0.40)")),
    END(label("all", "직원 770명", 1520, 500, size=50, color=GRAYN)),
    END(word("seven", "700명 넘게", 1520, 610, size=90, color=WHITE)),
    END(label(0.4, "사람 1 = 직원 10명", 1520, 720, size=42, color=GRAYN)),
], {"cue": {"all": "770명", "seven": "700명이"}}, group="five3", dark=True, trans="dissolve")

# 104 — 명단 속 수츠케버 + "깊이 후회합니다"(선 그림): 명단 줄이 그려지고 이름에 동그라미
put(104, [
    label(0.1, "이사회 사퇴 요구 편지", 600, 180, size=48, color=GRAYN),
    dpath(0.2, [[[380, 270 + j * 70], [820, 270 + j * 70]] for j in range(3)], draw=0.9, width=3),
    word("ilya", "일리야 수츠케버", 600, 505, size=60, color=WHITE),
    I("circle", "ilya", x=600, y=488, rx=270, ry=50, color=REDN, width=5),
    dpath(0.3, [[[380, 580 + j * 70], [820, 580 + j * 70]] for j in range(2)], draw=0.7, width=3),
    label("he", "“I deeply regret my participation”", 1400, 360, size=38, color=GRAYN),
    word("regret", "깊이 후회합니다", 1400, 470, size=84, color=REDN),
    label("he", "수츠케버, X · 2023.11.20", 1400, 580, size=42, color=GRAYN, dt=0.3),
], {"cue": {"ilya": "수츠케버의", "he": "그는", "regret": "후회한다며"}, "hero": True}, dark=True, trans="dissolve")

# 105 — 11월 21일 밤: 복귀 합의 (달력 다섯 칸 다 참, 21 금색)
put(105, [
    *cal_again(4, hot=(0, 3)),
    *cal_day("night", 4), cal_hot("announce", 4),
    END(word("ceo", "올트먼 CEO 복귀", 960, 590, size=90, color=WHITE)),
    END(label("agree", "원칙적 합의 · 오픈AI 발표", 960, 700, size=48, color=GRAYN)),
    END(label("five", "해임 닷새 만", 960, 790, size=58, color=GOLD)),
], {"cue": {"night": "밤,", "ceo": "CEO로", "agree": "원칙적으로", "announce": "발표했습니다.", "five": "닷새"}, "hook_cue": "five"},
    group="five4", dark=True, trans="dissolve")

# 107 — 2024.3 외부 조사 마무리 → 두 사람이 계속 이끎(선 그림): 서류 선 그림 + 낱말
put(107, [
    label(0.1, "2024년 3월", 960, 150, size=50, color=GRAYN),
    dpath(0.2, [[[400, 250], [600, 250], [650, 300], [650, 600], [400, 600], [400, 250]], [[600, 250], [600, 300], [650, 300]],
                [[440, 360], [610, 360]], [[440, 420], [610, 420]], [[440, 480], [610, 480]], [[440, 540], [560, 540]]], draw=1.4, width=3),
    word(0.2, "외부 조사 마무리", 1180, 330, size=80, color=LIGHT),
    label(0.3, "2024.3.8 · 오픈AI 발표", 1180, 430, size=44, color=GRAYN),
    word("names", "샘 올트먼 · 그레그 브록먼", 1180, 580, size=60, color=LIGHT),
    label("lead", "회사를 계속 이끎", 1180, 690, size=54, color=GOLD),
], {"cue": {"names": "올트먼과", "lead": "이끌게"}}, dark=True, trans="dissolve")

# 108 — 질문(우주): 이 닷새는 무엇을 남겼을까 — 빈 달력 다섯 칸이 별빛 속에 떠 있음
put(108, [
    space(0, seed=59, drift=4),
    *[I("rect", 0, x=CX[i], y=220, w=200, h=170, color="#8e8a82", width=2, **{"in": "none"}) for i in range(5)],
    word(0.2, "이 닷새는 무엇을 남겼을까?", 960, 520, size=88, color=WHITE),
], {"cue": {}}, dark=True, trans="dissolve")

# 109 — 헬렌 토너(2024.9.17 상원, 실사): 영화 같은 영상 + '솔직하게 풀면?'
put(109, [
    cine(0, 660, 420, 1060, 596, clip="sen24_toner", zoom=(1.0, 1.0), feather=0.16),
    label(0.4, "헬렌 토너 · 해임 당시 오픈AI 이사 · 2024.9.17 미국 상원", 660, 790, size=38, color=GRAYN),
    label("ai", "AI 회사들의 말을", 1520, 320, size=50, color=GRAYN),
    word("swap", "솔직하게 풀면?", 1520, 430, size=74, color=REDN),
    label("pinch", "— 꼬집는 말", 1520, 540, size=48, color=GOLD),
    src(0, SEN24),
], {"cue": {"ai": "AI", "swap": "솔직하게", "pinch": "꼬집었습니다."}, "hero": True, "amb": ("room", 0.14)}, trans="dissolve")

# 110 — 토너가 비꼬아 바꿔 말한 AI 회사의 말: 두 줄씩 바뀌는 인용 (종이 카드 없이)
put(110, [
    label(0.1, "토너가 비꼬아 바꿔 말한 AI 회사의 말", 960, 130, size=46, color=REDN),
    word(0.1, "“걱정 마라.", 960, 380, size=84, color=LIGHT, out="dec"),
    word("dec", "우리 결정을 움직이는 건", 960, 330, size=62, color=LIGHT, out="prom"),
    word("profit", "이윤과 시장의 압박", 960, 450, size=88, color=REDN, out="prom"),
    word("prom", "그러니 약속한다,", 960, 330, size=62, color=LIGHT),
    word("safe", "아주아주 조심하고 있다.”", 960, 450, size=86, color=GOLD),
    label("safe", "“extra, extra safe”", 960, 570, size=40, color=GRAYN, dt=0.5),
    label(0.2, "헬렌 토너 · 2024.9.17 미국 상원 법사위원회", 960, 760, size=40, color=GRAYN),
], {"cue": {"dec": "결정을", "profit": "이윤과,", "prom": "그러니", "safe": "아주아주"}, "hero": True, "amb": ("room", 0.1)},
    trans="dissolve")

# 111 — 해임 이유 '소통' → 더 오래된 긴장(추상): 양쪽에서 빛 알갱이가 흘러와 가운데서 부딪히고 금이 그려짐
put(111, [
    label(0.1, "이사회가 밝힌 해임 이유", 960, 220, size=50, color=GRAYN, out="toner"),
    word(0.2, "소통", 960, 380, size=120, color=LIGHT, out="toner"),
    label(0.3, "“not consistently candid” · 2023.11.17", 960, 500, size=40, color=GRAYN, out="toner"),
    word("old", "더 오래된 긴장", 960, 160, size=80, color=REDN),
    label("size", "크기를 키울수록", 480, 370, size=52, color=GRAYN),
    word("money", "더 많은 돈", 480, 490, size=88, color=GOLD),
    flow("money", 700, 480, 930, 480, n=50, speed=0.42, bend=0.08, seed=21),
    label("np", "2015년의 첫 약속", 1440, 370, size=52, color=GRAYN),
    word("np", "비영리", 1440, 490, size=100, color=LIGHT),
    flow("np", 1230, 480, 990, 480, n=50, speed=0.42, bend=-0.08, seed=29, color="#efe8d8"),
    dpath("clash", [[[960, 300], [915, 390], [1000, 470], [925, 550], [990, 630], [950, 700]]], draw=0.6, width=6, color=REDN),
], {"cue": {"toner": "토너의", "old": "오래된", "size": "크기를", "money": "돈이", "np": "비영리라는", "clash": "부딪혀"}}, trans="dissolve")

# 112 — 2024.5 수츠케버 떠남 → 한 달 뒤 SSI(실사 + 낱말)
put(112, [
    cine(0.1, 560, 420, 760, 600, img="sutskever", feather=0.2, **ILYA),
    I("circle", 0.8, x=545, y=468, rx=42, ry=52, color=REDN, width=5),
    label(0.3, "2024.5 · 일리야 수츠케버 (2014년 사진)", 560, 770, size=40, color=GRAYN),
    label("leave", "오픈AI를 떠남", 560, 90, size=52, color=REDN),
    dpath("month", [[[1000, 420], [1200, 420]], [[1172, 402], [1200, 420], [1172, 438]]], draw=0.6, width=4),
    label("month", "한 달 뒤", 1100, 360, size=46, color=GRAYN),
    word("ssi", "SSI", 1470, 420, size=150, color=GOLD),
    label("ssi", "안전한 초지능 · 2024.6", 1470, 560, size=48, color=GRAYN, dt=0.3),
    src(0, JUR),
], {"cue": {"leave": "떠났습니다.", "month": "한", "ssi": "SSI를"}, "hook_cue": "ssi"}, trans="dissolve")

# 113 — 그 믿음은 이제 올트먼의 몫: 낱말 + 영화 같은 올트먼 사진
put(113, [
    word(0.1, "클수록 똑똑해진다", 720, 260, size=80, color=LIGHT),
    I("underline", "first", x=720, y=305, w=660, color=GOLD, width=8),
    label("left", "수츠케버는 떠나고", 720, 430, size=52, color=GRAYN),
    dpath("altman", [[[1010, 430], [1170, 430]], [[1142, 412], [1170, 430], [1142, 448]]], draw=0.6, width=5, color=REDN),
    cine("altman", 1480, 420, 520, 640, img="altman25", feather=0.2, **ALT25),
    label("altman", "이제 올트먼의 몫", 1480, 790, size=52, color=GOLD, dt=0.4),
    src("altman", JUR),
], {"cue": {"first": "처음부터", "left": "떠난", "altman": "올트먼의"}, "hero": True}, trans="dissolve")

# ================================================================ 4장-3 영리 전환과 머스크 소송
# 114 — 뼈대를 다시 짜다(선 그림): 세 층을 잇는 선이 그려짐
put(114, [
    label(0.1, "비영리 오픈AI", 760, 210, size=56, color=LIGHT),
    dpath(0.4, [[[760, 250], [760, 340]]], draw=0.5, width=4),
    label(0.5, "이익 상한 회사 (2019)", 760, 390, size=52, color=LIGHT),
    dpath(0.8, [[[760, 430], [760, 520]]], draw=0.5, width=4),
    label(0.9, "마이크로소프트 · 투자자", 760, 570, size=50, color=GRAYN),
    dpath("again", [[[1180, 260], [1700, 260], [1700, 560], [1180, 560], [1180, 260]]], draw=1.0, width=3, color=REDN),
    word("again", "다시 짜기", 1440, 410, size=86, color=REDN),
], {"cue": {"again": "다시"}}, trans="slide")

# 115 — 2024.12 '바꿔야 하는 이유' → 2025.5 '비영리가 계속 통제'(선 그림): 휘어지는 화살표가 그려짐
put(115, [
    label("d1", "2024.12.27", 560, 280, size=50, color=GRAYN),
    word("reason", "구조를 바꿔야 하는 이유", 560, 390, size=56, color=LIGHT),
    label("d2", "2025.5.5", 1360, 280, size=50, color=GRAYN),
    word("np", "비영리가 계속 통제", 1360, 390, size=64, color=REDN),
    I("underline", "control", x=1360, y=430, w=520, color=GOLD, width=8),
    dpath("turn", [[[760, 520], [860, 590], [970, 610], [1080, 590], [1180, 520]], [[1150, 512], [1180, 520], [1172, 549]]], draw=1.0, width=5,
          color=REDN),
    label("turn", "방향을 틀다", 970, 680, size=54, color=REDN),
], {"cue": {"d1": "2024년", "reason": "이유를", "d2": "2025년", "np": "비영리", "control": "통제하도록", "turn": "방향을"}, "hook_cue": "turn"},
    trans="slide")

# 116 — 2025.10.28 재편: 지분 막대 셋 (재단 약 26% · 마이크로소프트 약 27% · 나머지)
put(116, [
    label("oct", "2025.10.28 · 재편 완료", 1380, 200, size=50, color=GRAYN),
    word("pbc", "공익법인 오픈AI 그룹", 1380, 330, size=66, color=LIGHT),
    I("bar", 0.4, x=460, y=700, w=150, h=26 * 9, color="#a9bccb", label="오픈AI 재단", val="약 26%", ls=40),
    I("bar", 0.7, x=700, y=700, w=150, h=27 * 9, color=REDN, label="마이크로소프트", val="약 27%", ls=40),
    I("bar", 1.0, x=940, y=700, w=150, h=47 * 9, color="#6f6c66", label="나머지", val="약 47%", ls=40),
    label("np", "비영리 재단 = 오픈AI 재단", 1380, 470, size=46, color=GRAYN),
    I("circle", "p26", x=460, y=560, rx=110, ry=170, color=GOLD, width=5),
    I("circle", "p27", x=700, y=560, rx=110, ry=170, color=GOLD, width=5),
], {"cue": {"oct": "28일,", "np": "비영리", "pbc": "공익법인", "p26": "26%를,", "ms": "마이크로소프트가", "p27": "27%를", "rest": "갖는"}}, trans="slide")

# 117 — 공익법인(선 그림): 저울이 그려짐 (돈 ↔ 공공의 목적)
put(117, [
    dicon(0.1, "scale", 960, 400, s=1.8, draw=1.4),
    label("money", "돈", 690, 200, size=64, color=GOLD),
    label("public", "공공의 목적", 1230, 200, size=58, color=LIGHT),
    word(0.3, "공익법인", 960, 720, size=100, color=LIGHT),
], {"cue": {"money": "돈을", "public": "공공의"}}, trans="dissolve")

# 118 — 2015년의 첫 문장(우주): 별빛 속에 남은 약속, 10년 뒤 바뀐 모양
put(118, [
    space(0, seed=61, drift=3, a=0.8),
    label(0.1, "“unconstrained by a need to generate financial return”", 960, 250, size=38, color=GRAYN),
    word(0.2, "재정적 이익에 얽매이지 않고", 960, 370, size=74, color=LIGHT),
    label(0.3, "오픈AI 창립 글 · 2015.12.11", 960, 470, size=44, color=GRAYN),
    label("ten", "2015 → 2025", 960, 620, size=66, color=GOLD),
    label("shape", "10년 뒤, 모양이 바뀐 약속", 960, 720, size=52, color=REDN),
], {"cue": {"ten": "10년", "shape": "모양을"}}, trans="dissolve")

# 119 — 일론 머스크(공동 의장 2015~2018, 실사): 영화 같은 사진 + 얼굴 동그라미
put(119, [
    cine(0.1, 960, 420, 1280, 720, img="musk", zoom=(1.0, 1.06), feather=0.18),
    I("circle", "musk", x=1020, y=395, rx=44, ry=56, color=REDN, width=5),
    label("musk", "일론 머스크 · 오픈AI 공동 의장 (2015~2018)", 960, 50, size=46, color=GOLD),
    label(0.5, "2015년 'AI와 존재적 위험' 토론", 960, 820, size=40, color=GRAYN),
    src(0, "Photo: Robbie Shade, CC BY 2.0"),
], {"cue": {"musk": "일론"}, "hero": True}, trans="dissolve")

# 120 — 소장 첫 문장 '이타심 대 탐욕'(실사 문서): 영화 같은 소장 + 낱말
put(120, [
    cine(0, 560, 430, 640, 760, img="court1", zoom=(1.1, 1.6), fx=0.36, fy=0.5, feather=0.12, kb=6,
         grade="saturate(0.7) brightness(0.92) contrast(1.1)"),
    label("aug", "2024.8.5 · 연방 법원 (캘리포니아 북부지구)", 1380, 200, size=40, color=GRAYN),
    label("first", "소장 첫 문장", 1380, 300, size=50, color=REDN),
    label("case", "“altruism versus greed”", 1380, 400, size=40, color=GRAYN),
    word("tale", "이타심 대 탐욕", 1380, 510, size=90, color=LIGHT),
    I("underline", "tale", dt=0.6, x=1380, y=555, w=580, color=GOLD, width=8),
    label("kyo", "교과서적인 이야기", 1380, 650, size=52, color=LIGHT),
    src(0, "법원 기록: Musk v. Altman, N.D. Cal. 4:24-cv-04722 (공개 기록)"),
], {"cue": {"aug": "8월,", "first": "첫", "case": "사건은", "tale": "이타심", "kyo": "교과서적인"}, "hook_cue": "tale", "hero": True},
    trans="dissolve")

# 122 — 배심원 9명 · 두 시간이 채 안 돼: 소장 2쪽(실사) + 사람 9 + 시계가 그려짐
put(122, [
    cine(0, 440, 420, 560, 720, img="court2", zoom=(1.0, 1.22), fx=0.66, fy=0.47, feather=0.12, kb=9,
         grade="saturate(0.7) brightness(0.92) contrast(1.1)"),
    label(0.5, "“DEMAND FOR JURY TRIAL”", 440, 810, size=36, color=GRAYN),
    label("apr", "2026.4 배심원 선정", 1180, 140, size=46, color=GRAYN, out="may"),
    label("may", "2026.5.18", 1180, 140, size=48, color=GOLD),
    I("people", "jury", n=9, k=0, cols=3, gap=110, ps=0.5, x=1140, y=410, step=0.07, fill="rgba(233,228,216,0.35)"),
    label("nine", "배심원 9명 · 권고 역할", 1140, 640, size=44, color=GRAYN),
    dicon("two", "clock", 1570, 400, s=0.7, draw=0.9),
    label("two", "2시간 미만", 1570, 520, size=48, color=REDN),
    word("verdict", "평결", 1570, 660, size=80, color=REDN),
    src(0, "법원 기록: Musk v. Altman, N.D. Cal. (소장 2쪽, 공개 기록)"),
], {"cue": {"apr": "4월", "jury": "배심원", "may": "5월", "nine": "아홉", "two": "두", "verdict": "결론을"}, "amb": ("crowd", 0.1)},
    trans="dissolve")

# 124 — 너무 늦었다(선 그림): 기한 선이 그려지고 그 너머에 소장
put(124, [
    word("late", "너무 늦었다", 960, 220, size=110, color=REDN),
    dpath(0, [[[300, 520], [1300, 520]]], draw=1.0, width=6, color="#a9bccb"),
    label(0, "소송을 낼 수 있는 기한 (3년)", 800, 470, size=46, color="#a9bccb"),
    I("pin", "limit", x=1560, y=520),
    label("limit", "소장 2024.8", 1560, 600, size=44, color=LIGHT),
    label("limit", "기한 지남", 1300, 680, size=58, color=REDN, dt=0.4),
], {"cue": {"late": "너무", "limit": "기한이"}, "hook_cue": "late", "mus": "winter"}, trans="dissolve")

# 125 — 기각 · 항소: 오클랜드 연방 법원 청사(실사) + 낱말
put(125, [
    cine(0, 620, 420, 900, 696, img="oakland_fed", zoom=(1.0, 1.12), feather=0.16, kb=8),
    label(0.5, "오클랜드 연방 법원 청사", 620, 800, size=40, color=GRAYN),
    label(0.3, "2026.5.18", 1500, 210, size=48, color=GRAYN),
    label(0.4, "판사: 평결을 받아들임", 1500, 310, size=50, color=LIGHT),
    word("dismiss", "기각", 1500, 460, size=120, color=REDN),
    label("appeal", "머스크: 항소하겠다", 1500, 610, size=52, color=GOLD),
    src(0, "Photo: Carol M. Highsmith, Library of Congress (퍼블릭 도메인)"),
], {"cue": {"dismiss": "기각했고,", "appeal": "항소하겠다고"}}, trans="dissolve")

# 126 — '달력상의 기술적인 문제'(선 그림): 달력이 그려짐 + 낱말
put(126, [
    dpath(0.1, [[[440, 260], [760, 260], [760, 630], [440, 630], [440, 260]], [[440, 340], [760, 340]], [[520, 225], [520, 290]], [[680, 225], [680, 290]],
                [[455, 410], [745, 410]], [[455, 480], [745, 480]], [[455, 550], [745, 550]], [[527, 340], [527, 620]], [[600, 340], [600, 620]], [[672, 340], [672, 620]]], draw=1.4, width=3),
    I("circle", "tech", x=636, y=515, rx=34, ry=30, color="#d0655b", width=4),
    label(0.3, "일론 머스크 · 평결 뒤", 600, 700, size=46, color=GRAYN),
    label("cal", "“a calendar technicality”", 1340, 330, size=40, color=GRAYN),
    word("cal", "달력상의 기술적인 문제", 1340, 440, size=66, color=LIGHT),
    I("underline", "tech", x=1460, y=485, w=320, color=GOLD, width=8),
], {"cue": {"cal": "달력상의", "tech": "기술적인"}, "hero": True}, trans="dissolve")

# 127 — 답하지 않은 질문 → 비영리로 시작한 약속은 지켜졌을까(우주)
put(127, [
    space(0, seed=67, drift=4),
    I("people", 0, n=9, k=0, cols=9, gap=150, ps=0.55, x=960, y=500, step=0.03, fill="rgba(233,228,216,0.25)", out="np"),
    I("text", "one", s="?", x=960, y=290, size=180, font="serif", color=REDN, enter="fade", out="np"),
    label("unans", "답하지 않음", 960, 720, size=56, color=REDN, out="np"),
    word("np", "비영리로 시작한 약속", 960, 320, size=90, color=LIGHT),
    label("prom", "2015 → 2026", 960, 460, size=60, color=GRAYN),
    word("kept", "지켜졌을까?", 960, 620, size=110, color=GOLD),
], {"cue": {"one": "한", "unans": "답하지", "np": "비영리로", "prom": "약속은", "kept": "지켜진"}}, dark=True, trans="dissolve")

# 128 — 다음 계단(선 그림): 계단이 그려지고 ×10 · ×100 · ×1,000
put(128, [
    dpath(0, [[[320, 740], [320, 610], [640, 610], [640, 470], [960, 470], [960, 330], [1280, 330]]], draw=1.6, width=5),
    label(0.4, "×10", 480, 570, size=60, color=LIGHT),
    label(0.8, "×100", 800, 430, size=60, color=LIGHT),
    label("next", "×1,000", 1120, 290, size=64, color=GOLD),
    word("next", "다음 계단", 1560, 330, size=80, color=LIGHT),
], {"cue": {"next": "다음"}}, trans="dissolve")
