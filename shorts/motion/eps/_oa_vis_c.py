"""오픈AI 편 화면 C — 비트 85~128 (4장 '정점과 닷새': 챗GPT·첫 청문회·데브데이 → 2023년 11월의 닷새 → 영리 전환과 머스크 소송).

닷새(95~107): 위쪽 달력 다섯 칸(oa_c_cal, 한국 달력 색)이 하루씩 채워지고 아래쪽 주인공은 비트마다 바뀜(out='end').
달력이 85초 내내 같은 자리에 있지 않게 99·102·104 는 달력 없는 큰 사진 장면으로 끊고, 돌아올 때 달력을 다시 펼침(그룹 five → five2 → five3 → five4).
"""

from __future__ import annotations

from ._kit import I, chapter, kin
from ._oa import (GRAY, INK, NAVY, RED, WHITE, YEL, V, card, credit, date, full, icon, lower, pic, stairs, text,
                  tv, win)
from ._kit import scard
from ._oa_assets import IMAGES

# 오클랜드 연방 법원 청사(로널드 V. 델럼스 연방 청사 — 사건 4:24-cv-04722 의 '4' = 오클랜드 지원). 사진: Carol M. Highsmith,
# 미국 의회도서관 LCCN 2011632566 'No known restrictions on publication'(퍼블릭 도메인) — 설명란 크레딧은 메인이 넣음
IMAGES.setdefault("oakland_fed", "assets/img/oa_p_oakland_federal_bldg.jpg")


CAL = {"x": 960, "y": 262, "cw": 230, "ch": 190, "gap": 26}
NOV = [["11월", 17, "금"], ["11월", 18, "토"], ["11월", 19, "일"], ["11월", 20, "월"], ["11월", 21, "화 밤"]]
CH = "#e9e4d8"      # 어두운 판 위 분필색 글


def cal(t, show: dict, blank=False, **kw) -> dict:
    """달력 다섯 칸 (닷새, scenes/paper_openai_c.js oa_c_cal). show = {칸 번호: (붙는 시각, 노란 칸: False·True·시각)}.
    붙는 시각 -1 = 처음부터 붙어 있음(달력을 다시 펼칠 때), 없는 칸은 999 = 안 그림."""
    days = []
    for i, (m, d, wd) in enumerate(NOV):
        tm, hot = show.get(i, (999, False))
        days.append(["", "", "", tm, hot] if blank else [m, d, wd, tm, hot])
    return I("oa_c_cal", t, days=days, x=CAL["x"], y=CAL["y"], cw=CAL["cw"], ch=CAL["ch"], gap=CAL["gap"], **kw)


def dayx(i: int) -> float:
    w = 5 * (CAL["cw"] + CAL["gap"]) - CAL["gap"]
    return CAL["x"] - w / 2 + i * (CAL["cw"] + CAL["gap"]) + CAL["cw"] / 2


def qcard(t, rows, x=960, y=440, w=1240, **kw) -> dict:
    """여러 줄 인용 카드: rows = [(글, 크기, 글꼴, 색)…] (영어는 두 줄로 나눠 작아지지 않게)."""
    h = round(sum(r[1] * 1.22 for r in rows) + 90)
    return scard(t, x, y, w, h, rows, **kw)


def board2(t, seats, x=960, y=600, w=1000, **kw) -> dict:
    """긴 탁자 이사회 (scenes/paper_openai_c.js oa_c_board): seats = [[이름, 시각, 빨강 또는 그 시각]…]."""
    return I("oa_c_board", t, seats=[list(s) for s in seats], x=x, y=y, w=w, **kw)


ILYA = {"zoom": [3.5, 3.7], "fx": 0.61, "fy": 0.67}      # 2014 스탠퍼드 패널 사진에서 수츠케버(오른쪽 둘째)만
MIRA = {"zoom": [2.0, 2.1], "fx": 0.68, "fy": 0.22}      # 무라티 옆모습 — 얼굴만 (손이 안 걸리게)
ILYA_WIDE = {"zoom": [2.5, 2.6], "fx": 0.61, "fy": 0.70}   # 같은 사진, 의자에 앉은 모습까지 넓게 (C 구간 사진은 113 한 번)
ALT_A = {"zoom": [1.7, 1.8], "fx": 0.47, "fy": 0.36}     # st_sen23_altman2 (2023.5 청문회) 얼굴
ALT_B = {"zoom": [1.6, 1.7], "fx": 0.50, "fy": 0.33}     # st_sen23_altman (2023.5 청문회, 원고 읽는 모습) 얼굴


def END(it: dict) -> dict:
    it["out"] = "end"
    return it


VIS: dict[int, dict] = {}


def put(i: int, vis: dict, **kw) -> None:
    VIS[i] = {"vis": vis, "kw": kw}


# ---------------------------------------------------------------- 4장-1 정점
_ch = chapter("4장", "정점과 닷새")
for it in _ch:
    it["out"] = 2.4                     # 장 표지를 2.5초 가까이 (2차 평가: 표지가 너무 짧음) — 다음 그림은 표지가 사라진 뒤
put(85, V(_ch + [
    date(2.55, "2022.11.30", 1500, 230),
    icon(2.55, "computer", 960, 420, 1.8, o={"text": "ChatGPT", "size": 34}),
    I("speech", "talk", s="저녁 메뉴 추천해 줘", x=462, y=330, size=48, tail=[770, 400]),
    I("speech", "talk", dt=0.6, s="이런 건 어때요?", x=1450, y=540, size=54, fill="#dfe7f1", tail=[1160, 470]),
    I("text", "chat", s="챗GPT", x=960, y=800, size=130, font="serif", color=WHITE, enter="slam"),
], dark=True, trans="page"), cue={"talk": "대화하는", "chat": "챗GPT였습니다."}, hook_cue="chat", shake=[("chat", 0.3)], amb=("room", 0.12))

put(86, V([
    I("people", 0.1, n=40, k=0, cols=10, gap=74, ps=0.36, x=640, y=520, step=0.02),
    card(0.2, "공개 닷새 만에", 1420, 600, w=460, h=130, size=58),
    I("num", "mil", v=100, v0=0, suf="만 명", x=1420, y=420, size=170, color=RED, roll=1.0),
    I("speech", "talk", s="안녕하세요", x=460, y=220, size=50),
    I("speech", "talk", dt=0.5, s="고마워요!", x=840, y=215, size=50, fill="#dfe7f1"),
], trans="slide"), cue={"mil": "100만", "talk": "대화를"})

put(87, V([
    date(0.1, "2023.1", 1420, 255),
    card(0.3, "오픈AI", 1420, 400, w=460, h=160, size=76, font="sans", color=NAVY),
    qcard(0.2, [("마이크로소프트", 90, "serif", NAVY), ("협력 연장", 56, "hand", GRAY)], x=600, y=400, w=760),
    I("arrow", "ext", x=1000, y=400, to=[1180, 400], bend=-0.2, color=RED, width=9),
    icon("more", "bundle", 520, 660, 1.15),
    icon("more", "bundle", 720, 660, 1.15, dt=0.2),
    icon("more", "bundle", 920, 660, 1.15, dt=0.4),
    text("more", "수십억 달러", 1400, 690, size=90, font="hand", color=INK, out="ten"),
    I("num", "ten", v=100, v0=0, suf="억 달러", x=1400, y=700, size=110, color=RED, roll=1.0),
    text("bodo", "(보도에 따르면)", 1400, 805, size=50, font="hand", color=INK),
], trans="drop"), cue={"ext": "연장하며", "more": "수십억", "bodo": "보도에", "ten": "100억"})

put(88, V([
    full(0, "sen23_altman"),
    lower(0.5, "샘 올트먼", "오픈AI CEO · 2023년 5월 16일 미국 상원 법사위원회"),
    date("gpt4", "GPT-4 · 2023.3", 1540, 250),
    credit(0, "미국 상원 법사위원회 (2023.5.16)"),
], trans="zoom"), cue={"gpt4": "GPT-4가"}, hero=True, amb=("room", 0.14))

put(89, V([
    full(0, "sen23_open"),
    lower(0.4, "리처드 블루먼솔", "상원 법사위원회 소위원장 · 개회사"),
    I("line", "voice", pts=[[1180, 560], [1220, 500], [1260, 620], [1300, 470], [1340, 640], [1380, 520], [1420, 600], [1460, 540], [1500, 580]],
      color=YEL, width=9),
    I("sticker", "ai", s="AI가 복제한 목소리", x=1360, y=320, size=58),
    credit(0, "미국 상원 법사위원회 (2023.5.16)"),
], trans="dissolve"), cue={"voice": "목소리로", "ai": "AI가"}, hero=True, amb=("room", 0.14))

put(90, V([
    tv(0, "sen23_open", x=540, y=430, w=600, h=338, label="2023.5.16 개회사"),
    qcard(0.2, [("“written by ChatGPT”", 52, "serif", NAVY), ("원고도 챗GPT가 썼습니다", 62, "serif", INK),
                ("청문회 기록 S. Hrg. 118-037", 48, "hand", INK)], x=1330, y=440, w=860, depth=0),
    I("marker", "gpt", x=1330, y=452, w=660, color=YEL, width=36, depth=0),
], trans="slide"), cue={"gpt": "챗GPT가"}, amb=("room", 0.1))

put(91, V([
    full(0, "sen23_altman2"),
    I("shade", 0, side="right", a=0.62, span=0.5),
    text(0.3, "“it can go quite wrong”", 1400, 340, size=52, color="#dfe7f1", depth=0),
    text("wrong", "기술이 잘못되면", 1400, 520, size=76, color=WHITE, depth=0, enter="slam"),
    text("wrong", "*상당히* 잘못될 수 있다", 1400, 620, size=76, color=WHITE, depth=0, dt=0.25, enter="slam"),
    I("text", 0, s="미국 상원 법사위원회 (2023.5.16) · 기록 S. Hrg. 118-037", x=1800, y=192, size=28, font="sans", color="#c9c2b4",
      align="right", depth=0, z=8),
], trans="dissolve"), cue={"wrong": "잘못될"}, hook_cue="wrong", shake=[("wrong", 0.3)], hero=True, amb=("room", 0.12))

put(92, V([
    win(0, "sen23_altman3", 590, 420, 820, 461, label="2023.5.16 질의응답"),
    qcard(0.3, [("“significant harm to the world”", 44, "serif", NAVY),
                ("가장 두려운 것은", 58, "serif", INK), ("세상에 큰 해를 끼치는 것", 58, "serif", INK)], x=1420, y=440, w=740, depth=0),
    I("underline", "harm", x=1420, y=538, w=540, color=RED, width=6, depth=0),
], trans="slide"), cue={"harm": "해를"}, hero=True, amb=("room", 0.1))

put(93, V([
    pic(0, "altman22", 470, 440, 420, 600, cap="2022년 11월의 올트먼", rot=-0.02),
    I("line", 0.2, pts=[[860, 790], [1060, 560], [1170, 640], [1350, 300], [1520, 600], [1620, 520], [1790, 790]], color=NAVY, width=8),
    icon("top", "flag", 1350, 250, 1.0, o={"cols": ["#284161"]}),
    text("top", "오픈AI · 2023", 1610, 245, size=48, font="hand", color=RED),
    card("world", "세계가 주목하는 회사", 1100, 750, w=500, h=115, size=50),
    card("congress", "의회가 묻는 CEO", 1570, 750, w=420, h=115, size=50),
    credit(0, "Photo: Village Global (Flickr), CC BY 2.0"),
], trans="drop"), cue={"world": "세계가", "congress": "의회가", "top": "높은"}, hero=True)

put(94, V([
    date(0.2, "2023.11.6", 360, 200),
    I("sticker", "first", s="첫 개발자 행사", x=360, y=330, size=56),
    qcard("devday", [("OpenAI DevDay", 80, "sans", NAVY), ("샌프란시스코 무대", 50, "hand", GRAY)], x=880, y=300, w=600),
    scard(0, 960, 590, 1260, 70, [("", 10, "sans", INK)], fill="#7a5f45", seed=11),
    I("people", 0.3, n=12, k=0, cols=12, gap=104, ps=0.42, x=960, y=750, step=0.03, fill="rgba(40,65,97,0.5)"),
    I("speech", "gpt", s="챗GPT", x=1500, y=225, size=52, tail=[1300, 300]),
    text("eok", "주간 *1억 명*", 1500, 460, size=110, color=RED, enter="slam"),
], trans="flash"), cue={"first": "첫", "devday": "데브데이", "gpt": "챗GPT를", "eok": "1억"}, hook_cue="eok",
    shake=[("eok", 0.3)], amb=("cheer", 0.12))

# ---------------------------------------------------------------- 4장-2 추락: 2023년 11월의 닷새 (그룹 five, 어두운 판)
put(95, V([
    cal(0.3, {i: (0.3 + i * 0.18, False) for i in range(5)}, blank=True),
    END(kin("모든 것이 *닷새* 만에", "five", x=960, y=620, size=130)),
], "five", dark=True, trans="black"), cue={"five": "닷새"}, hook_cue="five", shake=[("five", 0.3)])

put(96, V([
    cal(0.2, {0: (0.2, "day")}),
    END(I("clip", "fri", mast="OpenAI · 2023.11.17", head="이사회, CEO 교체 발표", w=760, h=360, x=860, y=620, seed=7)),
    END(text("noon", "금요일 정오", 1480, 560, size=76, font="hand", color=YEL, enter="slam")),
    END(text("short", "짧은 발표문", 1480, 720, size=60, font="hand", color=CH)),
], "five", dark=True), cue={"day": "17일", "fri": "금요일", "noon": "무렵,", "short": "짧은"})

put(97, V([
    END(qcard(0.2, [("“not consistently candid”", 52, "serif", NAVY), (" ", 58, "serif", INK), ("오픈AI 이사회 발표 · 2023.11.17", 48, "hand", GRAY)],
              x=960, y=615, w=1400)),
    END(text("comm", "이사회와의 소통에서 *일관되게 솔직하지 않았다*", 960, 637, size=58, color=INK)),
    END(I("marker", "candid", x=1250, y=626, w=670, color=YEL, width=38)),
    END(I("stamp", "out", s="해임", x=1580, y=790, r=90)),
], "five", dark=True), cue={"comm": "소통에서", "candid": "솔직하지", "out": "물러나게"})

put(98, V([
    END(board2(0.2, [["샘 올트먼", 0.2, False], ["그레그 브록먼", 0.35, False], ["일리야 수츠케버", 0.5, "ilya"], ["애덤 디앤젤로", 0.65, False],
                     ["타샤 매콜리", 0.8, False], ["헬렌 토너", 0.95, False]], x=760, y=578, w=1000, h=90, co=50, po=84, ns=48,
                    center="이사회 6명")),
    END(qcard("one", [("일리야 수츠케버", 60, "serif", INK), ("공동 창업자", 50, "hand", NAVY)], x=1520, y=600, w=480)),
], "five", dark=True), cue={"one": "가운데", "ilya": "일리야"}, hook_cue="ilya", shake=[("ilya", 0.3)])

put(99, V([
    I("photo", 0.2, img="brockman", x=640, y=480, w=400, h=480, caption="그레그 브록먼", rot=-0.02, leave="fly", out="left", fly="left"),
    card(0.4, "이사회 의장", 1300, 330, w=420, h=130, size=60, font="sans", out="mira"),
    I("line", "pushed", pts=[[1100, 330], [1500, 330]], color=RED, width=10, out="mira"),
    END(card("left", "사임", 640, 470, w=240, h=130, size=72, font="serif", color=RED)),
    END(text("left", "그레그 브록먼", 640, 680, size=54, font="sans", color=CH, dt=0.3)),
    END(pic("mira", "murati", 1320, 510, 360, 420, cap="미라 무라티", **MIRA)),
    END(card("mira", "임시 CEO", 1320, 205, w=320, h=110, size=56, font="sans", color=RED, dt=0.3)),
    END(credit(0, "Image: The Simulation #361, CC BY 3.0 · Photo: SWinxy, CC BY 4.0")),
], dark=True, trans="slide"), cue={"pushed": "밀려난", "left": "떠났고,", "mira": "무라티가"}, hero=True)

put(100, V([
    cal(0, {0: (-1, True), 1: (0.3, False), 2: (0.8, False)}, enter="none"),
    END(card(0.4, "올트먼 쪽", 560, 620, w=400, h=130, size=62, font="sans")),
    END(card(0.6, "이사회", 1360, 620, w=360, h=130, size=62, font="sans")),
    END(I("arrow", "back", x=790, y=585, to=[1150, 585], bend=-0.3, color=RED, width=8)),
    END(I("arrow", "back", dt=0.3, x=1150, y=665, to=[790, 665], bend=-0.3, color=RED, width=8)),
    END(I("speech", "talk", s="복귀 협상", x=960, y=455, size=58, tail=[960, 565])),
    END(text(0.5, "주말 · 회사 밖", 960, 800, size=56, font="hand", color=CH)),
], "five2", dark=True, trans="flash"), cue={"back": "복귀를", "talk": "협상이"}, amb=("office", 0.1))

put(101, V([
    END(I("arrow", 0.2, x=dayx(2), y=372, to=[dayx(2), 470], color=YEL, width=7)),
    card(0.3, "새 임시 CEO는?", 960, 630, w=640, h=150, size=66, font="serif", out="twitch"),
    END(text("other", "올트먼이 아닌", 1560, 470, size=58, font="hand", color=YEL)),
    END(qcard("twitch", [("에멧 시어", 74, "serif", INK), ("트위치 공동 창업자", 46, "hand", GRAY), ("새 임시 CEO · 11.19", 50, "sans", RED)],
              x=960, y=630, w=700)),
    END(I("underline", "shear", x=960, y=628, w=320, color=RED, width=6)),
], "five2", dark=True), cue={"other": "다른", "twitch": "트위치를", "shear": "에멧"})

put(102, V([
    date(0.1, "11.20 (월)", 480, 190),
    pic(0.3, "st_sen23_altman", 480, 500, 320, 400, cap="샘 올트먼", rot=-0.03, **ALT_B),
    pic("d20", "brockman", 870, 520, 320, 400, cap="그레그 브록먼", rot=0.02),
    text("big", "일이 더 커지다", 1450, 560, size=84, color=CH, enter="slam", out="msw"),
    qcard("msw", [("마이크로소프트", 70, "serif", NAVY), ("새 AI 연구팀", 56, "hand", RED)], x=1450, y=540, w=560),
    card("ms", "발표: 사티아 나델라 CEO", 1450, 300, w=560, h=110, size=46, font="sans"),
    I("arrow", "altbro", x=1050, y=530, to=[1165, 540], color=RED, width=10),
    I("marker", "new", x=1450, y=612, w=340, color=YEL, width=34),
    text("join", "합류 발표", 1450, 745, size=60, font="hand", color=YEL),
    credit(0, "미국 상원 법사위원회 (2023.5.16) · Image: The Simulation #361, CC BY 3.0"),
], dark=True, trans="zoom"), cue={"d20": "20일,", "big": "커졌습니다.", "msw": "마이크로소프트의", "ms": "나델라가", "altbro": "올트먼과",
                              "new": "새", "join": "합류한다고"}, hook_cue="join", shake=[("join", 0.3)], hero=True)

put(103, V([
    cal(0, {0: (-1, True), 1: (-1, False), 2: (-1, False), 3: (0.2, 0.5)}, enter="none"),
    END(I("people", 0.2, n=77, k=71, cols=14, gap=60, ps=0.3, x=800, y=610, step=0.025, hl="seven", fill="rgba(233,228,216,0.45)")),
    END(text("all", "직원 770명", 1500, 430, size=64, color=CH)),
    END(text("seven", "*700명* 넘게", 1500, 560, size=100, color=WHITE, enter="slam")),
    END(icon("letter", "envelope", 1500, 690, 0.95)),
    END(text(0.4, "사람 1 = 직원 10명", 1500, 815, size=48, font="hand", color=CH)),
], "five3", dark=True, trans="drop"), cue={"all": "770명", "seven": "700명이", "letter": "편지에"})

put(104, V([
    qcard(0.1, [("이사회 사퇴를 요구합니다", 56, "serif", INK), ("— 서명한 직원 700여 명 —", 48, "hand", GRAY),
                ("… 일리야 수츠케버 …", 56, "hand", NAVY)], x=620, y=520, w=780),
    I("circle", "ilya", x=620, y=590, rx=310, ry=38, color=RED, width=7),
    card(0.3, "일리야 수츠케버", 1410, 290, w=480, h=120, size=58, font="serif", color=NAVY),
    I("arrow", "he", x=935, y=610, to=[1030, 580], color=RED, width=8),
    qcard("he", [("“I deeply regret my participation”", 44, "serif", NAVY), ("이사회의 결정에 참여한 것을", 54, "serif", INK),
                 ("깊이 후회합니다", 54, "serif", INK), ("수츠케버, X · 2023.11.20", 48, "hand", GRAY)], x=1410, y=560, w=740),
    I("marker", "regret", x=1410, y=598, w=380, color=YEL, width=36),
], dark=True, trans="slide"), cue={"ilya": "수츠케버의", "he": "그는", "regret": "후회한다며"}, hero=True)

put(105, V([
    cal(0, {0: (-1, True), 1: (-1, False), 2: (-1, False), 3: (-1, False), 4: (0.1, "announce")}, enter="none"),
    END(text("night", "화요일 밤", dayx(4), 440, size=56, font="hand", color=YEL)),
    card("oa", "오픈AI 발표", 700, 540, w=460, h=130, size=60, font="sans", out="haeim"),
    text("ceo", "올트먼 CEO 복귀", 700, 720, size=66, color="#e9e4d8", out="haeim"),
    END(I("stamp", "back", s="복귀", x=1530, y=640, r=110, color="#3f7a4a")),
    text("agree", "원칙적 합의", 1150, 560, size=60, font="hand", color=YEL, out="haeim"),
    END(kin("해임 *닷새* 만의 복귀", "five", x=880, y=640, size=118)),
], "five4", dark=True, trans="page"), cue={"night": "밤,", "oa": "오픈AI는", "ceo": "CEO로", "back": "돌아오기로", "agree": "원칙적으로",
                            "announce": "발표했습니다.", "haeim": "해임", "five": "닷새"}, hook_cue="five", shake=[("five", 0.3)])

put(106, V([
    END(board2(0.2, [["브렛 테일러 (의장)", 0.3, True], ["래리 서머스", "summers", False], ["애덤 디앤젤로", "adam", False]], x=960, y=640,
               w=1100, top=3, ns=48, center="새 이사회")),
    END(text(0.8, "떠난 이사: 헬렌 토너 · 타샤 매콜리 · 일리야 수츠케버", 960, 800, size=48, font="sans", color=CH)),
], "five4", dark=True), cue={"summers": "래리", "adam": "애덤"})

put(107, V([
    date(0.1, "2024년 3월", 620, 230),
    qcard(0.2, [("외부 조사 마무리", 70, "serif", INK), ("2024.3.8 · 오픈AI 발표", 48, "hand", GRAY)], x=620, y=450, w=760),
    card(0.4, "샘 올트먼", 1400, 380, w=460, h=130, size=64, font="serif", color=NAVY),
    card(0.6, "그레그 브록먼", 1400, 540, w=460, h=130, size=64, font="serif", color=NAVY),
    I("arrow", "names", x=1010, y=450, to=[1160, 450], color=RED, width=8),
    text("lead", "회사를 계속 이끎", 1400, 700, size=64, font="hand", color=YEL),
], dark=True, trans="zoom"), cue={"names": "올트먼과", "lead": "이끌게"})

put(108, V([
    kin("이 닷새는 / 무엇을 남겼을까?", 0.2, x=960, y=270, size=110),
    board2(0.4, [["", 0.4 + i * 0.1, False] for i in range(6)], x=960, y=600, w=1000),
], dark=True, trans="dissolve"), cue={})

put(109, V([
    full(0, "sen24_toner"),
    lower(0.4, "헬렌 토너", "해임 당시 오픈AI 이사 · 2024.9.17 미국 상원 법사위원회", y=650),
    card("ai", "AI 회사들의 말을", 1460, 230, w=580, h=115, size=54, font="sans"),
    card("swap", "솔직하게 풀면?", 1460, 370, w=540, h=115, size=58, font="sans", color=RED),
    I("sticker", "pinch", s="꼬집는 말", x=1500, y=520, size=60),
    credit(0, "미국 상원 법사위원회 (2024.9.17)"),
], trans="zoom"), cue={"ai": "AI", "swap": "솔직하게", "pinch": "꼬집었습니다."}, hero=True, amb=("room", 0.14))

put(110, V([
    tv(0, "sen24_toner", x=400, y=450, w=520, h=293, label="헬렌 토너 · 2024.9.17"),
    card(0.2, "토너가 비꼬아 바꿔 말한 AI 회사의 말", 1290, 195, w=900, h=100, size=48, font="sans", color=RED),
    text(0.1, "“걱정 마라.", 1290, 300, size=66, color=INK),
    text("dec", "우리 결정을 움직이는 건", 1290, 385, size=56, color=INK),
    text("profit", "*이윤*과,", 1290, 465, size=56, color=INK),
    text("mkt", "경쟁사보다 빨리 가라는 *시장의 압박*이다.", 1290, 545, size=50, color=INK),
    text("prom", "그러니 약속한다,", 1290, 640, size=56, color=INK),
    text("safe", "아주아주 조심하고 있다.”", 1290, 725, size=66, color=RED, enter="slam"),
    text("safe", "“extra, extra safe”", 1290, 805, size=50, color=NAVY, dt=0.5),
    credit(0, "헬렌 토너 · 2024.9.17 미국 상원 법사위원회"),
], trans="slide"), cue={"dec": "결정을", "profit": "이윤과,", "mkt": "시장의", "prom": "그러니", "safe": "아주아주"}, hero=True,
    amb=("room", 0.1))

put(111, V([
    qcard(0.1, [("이사회가 밝힌 해임 이유", 52, "hand", GRAY), ("소통", 120, "serif", INK), ("“not consistently candid” · 2023.11.17", 44, "serif", NAVY)],
          x=960, y=430, w=900, out="toner"),
    pic("toner", "st_toner", 960, 500, 520, 340, cap="헬렌 토너 · 2024.9.17 상원", rot=-0.015, zoom=[1.3, 1.35], fx=0.5, fy=0.35, out="size"),
    text("old", "더 오래된 긴장", 960, 205, size=92, font="hand", color=RED, enter="slam"),
    card("size", "크기를 키울수록", 520, 430, w=520, h=125, size=58, font="sans"),
    I("arrow", "money", x=520, y=505, to=[520, 575], color=RED, width=9),
    text("money", "더 많은 돈", 520, 650, size=88, color=RED, enter="slam"),
    qcard("np", [("비영리 연구소", 66, "serif", NAVY), ("2015년의 첫 약속", 54, "hand", INK)], x=1400, y=520, w=600),
    I("line", "clash", pts=[[960, 360], [915, 440], [1000, 510], [925, 590], [990, 670], [945, 740]], color=RED, width=11),
    I("sticker", "clash", dt=0.2, s="부딪힘", x=960, y=800, size=60),
], trans="drop"), cue={"toner": "토너의", "old": "오래된", "size": "크기를", "money": "돈이", "np": "비영리라는", "clash": "부딪혀"},
    shake=[("clash", 0.25)])

put(112, V([
    qcard(0, [("오픈AI", 80, "serif", NAVY)], x=560, y=300, w=560),
    card(0.2, "일리야 수츠케버", 560, 520, w=480, h=120, size=58, font="serif", leave="fly", out="leave", fly="right"),
    date("leave", "2024.5 퇴사", 560, 640),
    card(0.3, "?", 1380, 470, w=460, h=460, size=240, font="serif", color=GRAY, out="leave"),
    card("leave", "새 회사?", 1380, 320, w=420, h=130, size=60, dt=0.5, out="ssi"),
    I("sticker", "month", s="한 달 뒤", x=960, y=470, size=56),
    card("leave", "일리야 수츠케버", 1380, 600, w=480, h=120, size=58, font="serif", dt=0.4),
    qcard("ssi", [("SSI", 84, "serif", RED), ("안전한 초지능 · 2024.6", 48, "hand", GRAY)], x=1380, y=300, w=560),
], trans="page"), cue={"leave": "떠났습니다.", "month": "한", "ssi": "SSI를"}, hook_cue="ssi", shake=[("ssi", 0.3)])

put(113, V([
    qcard(0.1, [("클수록 똑똑해진다", 70, "serif", INK), ("— 수츠케버의 믿음", 48, "hand", GRAY)], x=640, y=420, w=760),
    I("underline", "first", x=640, y=505, w=400, color=RED, width=6),
    qcard(0.3, [("일리야 수츠케버", 64, "serif", NAVY), ("2024.5 오픈AI를 떠남", 50, "hand", GRAY)], x=1480, y=430, w=560,
          leave="fly", out="left", fly="right"),
    I("arrow", "belief", x=1040, y=430, to=[1220, 430], color=RED, width=9),
    pic("left", "altman25", 1480, 450, 400, 480, cap="샘 올트먼 · 2025", rot=0.02, zoom=[2.0, 2.08], fx=0.46, fy=0.2, dt=0.3),
    I("marker", "altman", x=1480, y=712, w=300, color=YEL, width=34),
    credit("left", "Photo: Steve Jurvetson, CC BY 2.0"),
], trans="slide"), cue={"first": "처음부터", "left": "떠난", "belief": "믿음은", "altman": "올트먼의"}, hero=True)

# ---------------------------------------------------------------- 4장-3 영리 전환과 머스크 소송
put(114, V([
    card(0.1, "비영리 오픈AI", 960, 230, w=520, h=120, size=56, font="sans", color=NAVY),
    I("line", 0.4, pts=[[960, 292], [960, 400]], width=6),
    card(0.5, "이익 상한 회사 (2019)", 960, 460, w=560, h=120, size=52, font="sans"),
    I("line", 0.8, pts=[[960, 522], [960, 630]], width=6),
    card(0.9, "마이크로소프트 · 투자자", 960, 690, w=580, h=120, size=50, font="sans"),
    I("sticker", "again", s="다시 짜기", x=1480, y=460, size=64),
], trans="tear"), cue={"again": "다시"})

put(115, V([
    card(0.1, "비영리 오픈AI", 960, 230, w=760, h=130, size=62, font="sans", color=NAVY),
    I("line", 0.4, pts=[[1060, 292], [1380, 372]], width=6),
    I("line", "dec", pts=[[860, 292], [560, 372]], width=6),
    date("d1", "2024.12.27", 560, 430),
    card("reason", "구조를 바꿔야 하는 이유", 560, 580, w=600, h=120, size=50),
    date("d2", "2025.5.5", 1380, 430),
    card("np", "비영리가 계속 통제", 1380, 580, w=560, h=120, size=50, color=RED),
    I("marker", "control", x=1380, y=596, w=430, color=YEL, width=30),
    I("arrow", "turn", x=760, y=700, to=[1180, 700], bend=-0.35, color=RED, width=9),
    text("turn", "방향을 틀다", 970, 812, size=56, font="hand", color=RED),
], trans="drop"), cue={"d1": "2024년", "dec": "12월,", "reason": "이유를", "d2": "2025년", "np": "비영리", "control": "통제하도록",
                       "turn": "방향을"}, hook_cue="turn", shake=[("turn", 0.3)])

put(116, V([
    I("oa_c_pie", 0.2, slices=[["오픈AI 재단(비영리)", 26, NAVY, "np"], ["마이크로소프트", 27, RED, "ms"], ["나머지", 47, "#cfc6b4", "rest"]],
      r=260, x=630, y=470),
    date("oct", "2025.10.28", 1280, 220),
    text(0.3, "지분은?", 630, 500, size=90, color=GRAY, out="np"),
    text("done", "재편 완료", 1640, 240, size=56, font="hand", color=RED),
    card("re", "공익법인 오픈AI 그룹", 1420, 780, w=640, h=120, size=54, font="sans", color=NAVY),
    I("underline", "pbc", x=1420, y=815, w=520, color=RED, width=6),
    I("arrow", "grp", x=1110, y=760, to=[880, 650], bend=0.2, color=RED, width=8),
    I("marker", "p26", x=1110, y=420, w=210, color=YEL, width=40),
    I("marker", "p27", x=1110, y=550, w=210, color=YEL, width=40),
], trans="slide"), cue={"oct": "28일,", "re": "재편이", "done": "마무리됐습니다.", "np": "비영리", "pbc": "공익법인", "grp": "그룹의", "p26": "26%를,",
                        "ms": "마이크로소프트가", "p27": "27%를", "rest": "갖는"})

put(117, V([
    icon(0.1, "scale", 960, 470, 2.0),
    icon("money", "coin", 732, 300, 1.2),
    icon("public", "globe", 1188, 300, 1.2),
    text("money", "돈", 500, 300, size=72, font="hand", color=INK),
    text("public", "공공의 목적", 1460, 300, size=64, font="hand", color=NAVY),
    text(0.3, "*공익법인*", 960, 800, size=84, font="serif", color=INK, box=True),
], trans="zoom"), cue={"money": "돈을", "public": "공공의"})

put(118, V([
    qcard(0.1, [("“unconstrained by a need to generate financial return”", 44, "serif", NAVY),
                ("재정적 이익에 얽매이지 않고", 62, "serif", INK), ("오픈AI 창립 글 · 2015.12.11", 48, "hand", GRAY)], x=860, y=450, w=1180),
    date("ten", "2025", 1440, 270, rot=0.06),
    I("sticker", "shape", s="10년 뒤", x=1460, y=640, size=70),
], trans="page"), cue={"ten": "10년", "shape": "모양을"})

put(119, V([
    pic(0.1, "musk", 1060, 410, 880, 587, cap="2015년 'AI와 존재적 위험' 토론", rot=-0.01, zoom=[1.0, 1.6],
        pan=[[0.5, 0.5], [0.555, 0.48]], kb=3.6),
    card("musk", "일론 머스크", 1640, 200, w=300, h=110, size=54, font="sans", color=RED),
    I("arrow", "musk", dt=0.2, x=1560, y=262, to=[1100, 302], bend=0.12, color=RED, width=8),
    lower("musk", "일론 머스크", "오픈AI 공동 의장 (2015~2018)"),
    credit(0, "Photo: Robbie Shade, CC BY 2.0"),
], trans="dissolve"), cue={"musk": "일론"}, hero=True)

put(120, V([
    pic(0, "court1", 600, 460, 520, 672, rot=-0.015, zoom=[1.0, 1.7], pan=[[0.5, 0.35], [0.36, 0.56]], kb=5),
    date("aug", "2024.8.5", 1400, 215),
    card("court", "연방 법원 · 캘리포니아 북부지구", 1400, 335, w=640, h=110, size=44, font="sans"),
    text("first", "소장 첫 문장", 1400, 440, size=56, font="hand", color=RED, out="case"),
    qcard("case", [("“altruism versus greed”", 50, "serif", NAVY),
                   ("*이타심 대 탐욕*의", 62, "serif", INK), ("교과서적인 이야기", 62, "serif", INK), ("머스크 측 소장 · 2024.8.5", 48, "hand", GRAY)],
          x=1400, y=625, w=760, depth=0),
    I("marker", "tale", x=1375, y=598, w=470, color=YEL, width=40, depth=0),
    I("underline", "kyo", x=1400, y=700, w=470, color=RED, width=6, depth=0),
    credit(0, "법원 기록: Musk v. Altman, N.D. Cal. 4:24-cv-04722 (공개 기록)"),
], trans="flash"), cue={"aug": "8월,", "court": "법원에", "first": "첫", "case": "사건은", "tale": "이타심", "kyo": "교과서적인"},
    hook_cue="tale", shake=[("tale", 0.3)], hero=True)

put(121, V([
    I("num", 0.3, v=1340, v0=0, suf="억 달러", x=960, y=380, size=180, color=RED, roll=1.2),
    text("won", "≈ 179조 원", 960, 560, size=96, color=INK),
    card(0.6, "머스크 측 요구 · 2026.1 보도", 960, 720, w=680, h=115, size=50),
], trans="drop"), cue={"won": "179조"}, amb=("office", 0.08))

put(122, V([
    pic(0, "court2", 470, 440, 500, 647, rot=-0.015, zoom=[1.0, 1.22], pan=[[0.5, 0.42], [0.66, 0.47]], kb=9),
    text(0.5, "“DEMAND FOR JURY TRIAL”", 470, 800, size=46, font="serif", color=NAVY),
    date("apr", "2026.4 배심원 선정", 1380, 185, out="may"),
    I("people", "jury", n=9, k=0, cols=3, gap=112, ps=0.55, x=1330, y=440, step=0.07, fill="rgba(40,65,97,0.72)"),
    END(card("nine", "배심원 9명 · 권고 역할", 1330, 700, w=520, h=110, size=50, font="sans")),
    END(icon("two", "clock", 1715, 610, 0.7)),
    END(text("two", "2시간 미만", 1715, 715, size=50, font="hand", color=RED)),   # 오른쪽 끝 잘림 고침 (x 1760→1715)
    END(date("may", "2026.5.18", 1380, 185)),
    END(card("verdict", "평결", 1715, 440, w=220, h=110, size=62, font="serif", color=RED)),
    credit(0, "법원 기록: Musk v. Altman, N.D. Cal. (소장 2쪽, 공개 기록)"),
], "court", trans="slide"), cue={"apr": "4월", "jury": "배심원", "may": "5월", "nine": "아홉", "two": "두", "verdict": "결론을"},
    amb=("crowd", 0.1))

put(124, V([
    I("line", 0, pts=[[300, 520], [1300, 520]], color=NAVY, width=14),
    text(0, "소송을 낼 수 있는 기한 (3년)", 800, 470, size=48, font="hand", color=NAVY),
    kin("결론은 *너무 늦었다*", "late", x=960, y=230, size=110),
    I("pin", "limit", x=1560, y=520),
    text("limit", "소장 2024.8", 1560, 610, size=46, font="sans", color=INK),
    card("limit", "기한 지남", 1300, 700, w=330, h=120, size=62, font="serif", color=RED, dt=0.4),
], trans="flash"), cue={"late": "너무", "limit": "기한이"}, hook_cue="late", shake=[("late", 0.3)], mus="winter")

put(125, V([
    pic(0, "oakland_fed", 640, 455, 860, 664, cap="오클랜드 연방 법원 청사", rot=-0.012, zoom=[1.0, 1.12], kb=8),
    date(0.3, "2026.5.18", 1460, 205),
    card(0.4, "판사: 평결을 받아들임", 1460, 345, w=620, h=115, size=50, font="sans"),
    I("stamp", "dismiss", s="기각", x=1460, y=560, r=130),
    card("appeal", "머스크: 항소하겠다", 1460, 790, w=540, h=110, size=50, color=RED),
    credit(0, "Photo: Carol M. Highsmith, Library of Congress (퍼블릭 도메인)"),
], trans="drop"), cue={"dismiss": "기각했고,", "appeal": "항소하겠다고"})

put(126, V([
    icon(0.1, "calendar", 640, 440, 2.2),
    card(0.3, "일론 머스크", 640, 760, w=380, h=110, size=54, font="sans"),
    qcard("cal", [("달력상의 기술적인 문제", 62, "serif", INK), ("머스크, 평결 뒤", 48, "hand", GRAY)], x=1340, y=420, w=760, depth=0),
    I("marker", "tech", x=1434, y=400, w=280, color=YEL, width=36, depth=0),
    text("call", "“a calendar technicality”", 1340, 640, size=56, color=NAVY, depth=0),
], trans="slide"), cue={"cal": "달력상의", "tech": "기술적인", "call": "불렀습니다."}, hero=True)

put(127, V([
    I("people", 0, n=9, k=0, cols=9, gap=160, ps=0.62, x=960, y=520, step=0.03, fill="rgba(40,65,97,0.35)", out="np"),
    text("one", "?", 960, 300, size=210, font="serif", color=RED, enter="slam", out="np"),
    card("unans", "답하지 않음", 960, 720, w=380, h=115, size=56, font="serif", color=RED, out="np"),
    kin("비영리로 시작한 약속", "np", x=960, y=330, size=110),
    text("prom", "2015 → 2026", 960, 520, size=90, color=NAVY),
    text("kept", "지켜졌을까?", 960, 720, size=110, font="hand", color=RED, enter="slam"),
], trans="dissolve"), cue={"one": "한", "unans": "답하지", "np": "비영리로", "prom": "약속은", "kept": "지켜진"})

put(128, V([
    stairs(0, [["한 칸 위", "×10", 0], ["두 칸 위", "×100", 0.3], ["한 칸 더", "×1,000", "next"]], x=960, y=620, sw=360, sh=150,
           enter="none"),
], trans="zoom"), cue={"next": "다음"})
