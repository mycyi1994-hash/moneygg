"""오픈AI 편 홍보 쇼츠 4편 화면 (세로 1080×1920). SVIS = {쇼츠 키: {비트 번호: {"vis": …, "kw": {…}}}}.

좌표는 화면 절대 좌표: 가운데 패널 x 0~1080 · y 430~1390 (가운데 540, 910). 위는 제목 2줄, 아래는 자막.
글자는 x 60~1020 · y 470~1350 안. 출처 글은 패널 오른쪽 아래(1050, 1378) 작게, 화면 고정.
대본(자막) 글자는 바꾸지 않음 — 목소리(수호 1.0)가 이미 합성돼 있음. cue 는 그 비트 자막에 있는 낱말만.
어두운 판 v2(look='noir', 2026-11-10 사용자 선택 '셋 다 섞기'): 0초·개념 = 우주·추상(space·net·flow·orb) ·
사건·인물 = 영화 같은 실사(cine: 눌러진 색·가장자리가 어둠으로 녹음) · 설명 = 분필빛 선 그림(dicon·dpath).
쪽지 카드·포스트잇·종이 인용 카드·스티커 없음. 글 색은 미색·금색·낮은 빨강·회색만.
"""

from __future__ import annotations

from ._kit import I, kin
from ._oa import GRAY, INK, NAVY, RED, WHITE, YEL, V, icon, knobs, num, stairs, text
from ._oa_vis_mj import LINE, label, prt, word
from ._oa_nx import cine, dicon, dpath, flow, net, orb, space

LINEO = {"color": LINE, "fill": "rgba(0,0,0,0)"}          # 선 그림 아이콘 (검정 판 위에선 미색 선)

CHALK, GREEN = "#efeadf", "#7fb3a0"
LIGHT, GOLD, RED2, GRAYL, BLUE = "#f3efe6", "#e8c75a", "#d0655b", "#a7a296", "#a9bccb"   # 어두운 판 글 색
SATG = "saturate(0.85) brightness(1.08) contrast(1.08)"     # 원래 어두운 위성 사진은 밝게
ILYC = {"zoom": (3.5, 3.7), "fx": 0.61, "fy": 0.67}          # cine 용 수츠케버 확대


def vspace(t=0, seed=7, **kw) -> dict:
    """세로 패널 깊은 우주 (맨 앞에, 화면 고정)."""
    return space(t, seed=seed, x=540, y=910, w=1300, h=1100, **kw)
SAT = "Contains modified Copernicus Sentinel data 2024–2026"
WH = "영상: The White House (2025.1.21)"
SEN25 = "영상: 미국 상원 상무위원회 (2025.5.8)"
JUR = "Photo: Steve Jurvetson, CC BY 2.0"
VG = "Photo: Village Global (Flickr), CC BY 2.0"
EPOCH = "자료: Epoch AI (CC BY 4.0)"
SAM_BLOG = "샘 올트먼 블로그 '세 가지 관찰' (2025.2)"
ILYA = {"zoom": [3.5, 3.7], "fx": 0.61, "fy": 0.67}      # 2014 스탠퍼드 패널 사진에서 수츠케버(오른쪽 둘째)만
NOV = [["11월", 17, "금"], ["11월", 18, "토"], ["11월", 19, "일"], ["11월", 20, "월"], ["11월", 21, "화 밤"]]


# ---------------------------------------------------------------- 세로 도우미
def vfull(t, clip, **kw) -> dict:
    """패널 가득 영상 (가로 영상의 가운데를 잘라 씀, fx 로 보일 곳)."""
    return I("footage", t, clip=clip, x=540, y=910, w=1080, h=960, frame="none", tint=0, clean=True, **{"in": "none", **kw})


def vwide(t, clip, y=734, **kw) -> dict:
    """패널 너비 가득 16:9 영상 (1080×608, 기본은 패널 위쪽)."""
    return I("footage", t, clip=clip, x=540, y=y, w=1080, h=608, frame="none", tint=0, clean=True, **{"in": "none", **kw})


def vstill(t, img, **kw) -> dict:
    return I("photo", t, img=img, x=540, y=910, w=1080, h=960, frame="none", **{"in": "none", **kw})


def vcredit(t, s, light=False) -> dict:
    extra = {"stroke": "rgba(0,0,0,0.7)"} if light else {}
    return I("text", t, s=s, x=1050, y=1378, size=24, font="sans", color=CHALK if light else GRAY, align="right", depth=0, z=9, **extra)


def vlower(t, name, sub=None, y=1330) -> dict:
    return I("lower", t, s=name, **({"sub": sub} if sub else {}), x=50, y=y, depth=0, size=54, ss=32)


def END(it: dict) -> dict:
    it["out"] = "end"
    return it


def week(t, show: dict) -> dict:
    """닷새 달력 (paper_openai_c.js oa_c_cal: 일요일 빨강·토요일 파랑·평일 검정, 강조 날 노란 칸).
    show = {칸 번호: (붙는 시각, 노란 칸: False·True·시각)} — 그 칸만 그 시각에 붙음."""
    days = []
    for i, (m, d, wd) in enumerate(NOV):
        tm, hot = show.get(i, (999, False))
        days.append([m, d, wd, tm, hot])
    return I("oa_s_daycal", t, days=days, x=540, y=590, cw=180, ch=196, gap=14)


def main_card(bel_cue=None) -> list[dict]:
    """본편 안내: 본편 썸네일을 카드로 (+ '본편' 스티커)."""
    cy = 820 if bel_cue else 880
    out = [prt(0, "thumb_main", 540, cy, 920, 518, cap="본편 · 오픈AI 스타게이트", rot=-0.015, zoom=[1.0, 1.04])]
    if bel_cue:
        out.append(text(bel_cue, "'클수록 똑똑해진다'는 믿음", 540, 1250, size=62, font="hand", color=RED2, enter="wipe", w=900))
    return out


# ================================================================ 1. 빈 들판이 2년 만에 (애빌린)
S1 = {
    0: {"vis": V([                                                          # 0초: 실사(위성) — 빈 들판 → 건물 8동이 어둠 속에서 겹쳐 떠오름
            cine(0, 540, 910, 1080, 960, img="s2_before", zoom=(1.0, 1.05), feather=0.08, grade=SATG, fin=0.01),
            cine("fac", 540, 910, 1080, 960, img="s2_after", zoom=(1.0, 1.04), feather=0.08, grade=SATG, fin=0.9),
            I("shade", 0, side="all", a=0.25, span=1.0, depth=0),
            text(0, "2024.1 빈 들판", 280, 525, size=54, font="hand", color=LIGHT, stroke="rgba(0,0,0,0.7)", depth=0, **{"in": "none"}, out="fac"),
            text("fac", "2026.10 건물 8동", 300, 525, size=54, font="hand", color=GOLD, stroke="rgba(0,0,0,0.7)", depth=0, out="end"),
            num(0, 2, 540, 860, size=300, color=LIGHT, suf="년여", stroke="rgba(0,0,0,0.6)", enter="big", depth=0, out="end"),
            text(0.4, "만에", 540, 1090, size=120, font="hand", color=GOLD, stroke="rgba(0,0,0,0.65)", depth=0, enter="fade", out="end"),
            vcredit(0, SAT, light=True),
        ], "s1sat", drift=0.04), "kw": {"cue": {"fac": "건물"}}},
    1: {"vis": V([
            I("circle", "base", x=555, y=905, rx=330, ry=235, color=RED2, width=6),
            word("sg", "스타게이트 첫 기지", 540, 540, size=74, color=LIGHT, stroke="rgba(0,0,0,0.75)", depth=0),
            I("pin", "tx", x=560, y=900),
            word("tx", "미국 텍사스 애빌린", 540, 1265, size=70, color=GOLD, stroke="rgba(0,0,0,0.75)", depth=0),
        ], "s1sat", drift=0.04), "kw": {"cue": {"sg": "스타게이트의", "base": "기지,", "tx": "텍사스"}, "cam": [("base", 555, 905, 1.06, 1.5)]}},
    2: {"vis": V([                                                          # 실사: 위성 타임랩스 앞부분
            cine(0, 540, 734, 1080, 608, clip="s2_early", zoom=(1.0, 1.0), feather=0.1, grade=SATG),
            label("d", "2024.5.31 · 땅 고르기 시작", 540, 1140, size=56, color=LIGHT),
            word("fall", "2024 가을 · 첫 두 동 뼈대", 540, 1270, size=64, color=RED2),
            I("circle", "bone", x=690, y=552, rx=125, ry=82, color=RED2, width=6),
            vcredit(0, SAT, light=True),
        ], dark=True, trans="dissolve"), "kw": {"cue": {"d": "2024년", "fall": "가을", "bone": "뼈대가"}}},
    3: {"vis": V([
            cine(0, 540, 734, 1080, 608, clip="s2_late", zoom=(1.0, 1.0), feather=0.1, grade=SATG),
            I("circle", "first", x=690, y=548, rx=130, ry=88, color=RED2, width=6),
            word("on", "1동 완전 가동", 540, 1140, size=88, color=GOLD),
            label(0.2, "2025.9.26", 540, 1240, size=54, color=LIGHT),
            label(0.6, "2026.10 → 건물 8동", 540, 1320, size=46, color=GRAYL),
            vcredit(0, SAT, light=True),
        ], dark=True, trans="dissolve"), "kw": {"cue": {"first": "첫", "on": "*완전히"}, "hook_cue": "on"}},
    4: {"vis": V([                                                          # 선 그림: 건물 8동이 차오름
            label(0.15, "애빌린 캠퍼스 8동", 540, 520, size=60, color=LIGHT),
            I("oa_bldg", 0.1, fill=[[2, 0.3], [6, "six"], [8, "two", True]], x=540, y=830, cw=96, ch=250),
            word("six", "6동 → 오픈AI", 290, 1160, size=58, color=LIGHT),
            label("six", "오라클 발표 2026.9.10", 290, 1260, size=42, color=GRAYL, dt=0.3),
            word("two", "7·8동 가동 (추정)", 790, 1160, size=52, color=RED2),
            label("two", "에포크 AI 2026.11", 790, 1260, size=42, color=GRAYL, dt=0.3),
            vcredit(0, "오라클 FY27 1분기 실적 발표 · 에포크 AI 추정"),
        ], trans="dissolve"), "kw": {"cue": {"six": "여섯", "two": "나머지"}}},
    5: {"vis": V([                                                          # 우주: 전기라는 개념 — 깊은 어둠 속 번개와 원자로가 그려짐
            vspace(0, seed=31, drift=4),
            dicon(0, "oa_bolt", 190, 700, s=1.5, draw=0.9),
            label(0.1, "애빌린 계획 전력", 650, 560, size=58, color=LIGHT),
            num(0.15, 1.2, 650, 760, size=210, color=GOLD, dec=1, v0=0, roll=1.1, suf="GW", depth=0),
            dicon("re", "oa_s_tower", 260, 1150, s=1.1, draw=1.2),
            text("re", "≈ 대형 원자로 1기", 680, 1170, size=76, font="hand", color=LIGHT, enter="wipe", w=640),
        ], dark=True, trans="black"), "kw": {"cue": {"gw": "*1.2기가와트*", "re": "원자로"}, "hook_cue": "gw"}},
    6: {"vis": V([                                                          # 선 그림: 막대
            text(0, "미국 전기 중 데이터센터 몫", 540, 545, size=58, font="serif", color=LIGHT, maxW=940, **{"in": "none"}),
            I("bar", 0.1, x=320, y=1195, w=230, h=194, color=BLUE, label="2023년", val="4.4%", vs=80, ls=52),
            I("circle", "y23", x=320, y=968, rx=110, ry=58, color=RED2, width=6),
            dicon(0.3, "oa_dc", 760, 820, s=1.1, draw=0.8, out="y28"), dicon(0.6, "oa_bolt", 760, 1050, s=1.3, draw=0.6, out="y28"),
            I("bar", "y28", x=760, y=1195, w=230, h=530, color="rgba(208,101,91,0.30)", label="2028년", val="최대 12%", vs=72, ls=52),
            I("bar", "y28", dt=0.35, x=760, y=1195, w=230, h=296, color=RED2, val="6.7%", vs=56, vc=LIGHT),
            dpath("up", [[[440, 950], [530, 830], [620, 720]], [[590, 735], [620, 720], [612, 752]]], draw=0.6, width=6, color=RED2),
            vcredit(0, "미 에너지부·로렌스버클리연구소 (2024.12)"),
        ], trans="dissolve"), "kw": {"cue": {"y23": "2023년", "y28": "2028년엔", "up": "늘"}}},
    7: {"vis": V([                                                          # 실사: 상원 2025 올트먼
            cine(0, 540, 910, 1080, 960, clip="sen25_abilene", zoom=(1.0, 1.0), fx=0.36, feather=0.1),
            I("shade", 0, side="top", a=0.6, span=0.35, depth=0),
            text(0.3, "“what will be the largest”", 540, 560, size=64, font="serif", color=LIGHT, depth=0, enter="fade"),
            I("underline", "will", x=400, y=590, w=400, color=GOLD, width=8, depth=0),
            text(0.4, "샘 올트먼 · 오픈AI CEO", 540, 1270, size=56, font="hand", color=LIGHT, stroke="rgba(0,0,0,0.75)", depth=0),
            text(0.5, "2025.5.8 미국 상원", 540, 1335, size=42, font="hand", color=GOLD, stroke="rgba(0,0,0,0.75)", depth=0),
            vcredit(0, SEN25, light=True),
        ], trans="dissolve", drift=0.04), "kw": {"cue": {"big": "가장", "will": "될"}, "hook_cue": "big"}},
    8: {"vis": V([                                                          # 우주: 10만 개 GPU = 깊은 어둠 속 빛나는 신경망
            vspace(0, seed=37, drift=5),
            net(0.2, x=540, y=820, w=900, h=440, layers=(4, 7, 9, 7, 4), grow=1.4, seed=8),
            label(0.1, "2026.9.3", 280, 550, size=56, color=GOLD),
            label(0.1, "애빌린에서 학습", 760, 550, size=54, color=LIGHT),
            num("g", 100000, 540, 1135, size=150, v0=0, roll=1.0, suf="+", color=GOLD, unit="GPU", us=52, uy=70, depth=0),
            word("m", "GPT-6 아스트라", 540, 1300, size=72, color=LIGHT),
        ], dark=True, trans="dissolve"), "kw": {"cue": {"g": "10만", "m": "GPT-6"}, "hook_cue": "g"}},
    9: {"vis": V([                                                          # 본편 카드
            prt(0, "thumb_main", 540, 770, 840, 472, cap="본편 · 오픈AI 스타게이트", rot=-0.015, zoom=[1.0, 1.04]),
            label("bel", "'클수록 똑똑해진다'", 540, 1160, size=62, color=RED2),
            word("q", "정말 맞을까?", 540, 1290, size=86, color=LIGHT),
        ], trans="dissolve"), "kw": {"cue": {"bel": "클수록", "q": "정말"}}},
}

# ================================================================ 2. 쫓겨난 CEO가 닷새 만에
S2 = {
    0: {"vis": V([                                                          # 0초: 실사 올트먼 + 큰 700+
            cine(0, 285, 640, 420, 400, img="altman22", fx=0.5, fy=0.3, zoom=(1.0, 1.06), feather=0.16, fin=0.01),
            label(0.1, "샘 올트먼 · 오픈AI CEO", 285, 870, size=40, color=GRAYL),
            num(0, 700, 775, 630, size=165, suf="+", color=GOLD, depth=0, **{"in": "none"}),
            text(0, "오픈AI 직원 770명 중", 775, 755, size=48, font="hand", color=LIGHT, **{"in": "none"}),
            I("people", 0.2, n=77, k=71, cols=11, gap=48, ps=0.26, x=540, y=1075, step=0.012, hl="seven"),
            text("seven", "*700명* 넘게 서명", 540, 1335, size=70, color=LIGHT, enter="fade"),
            vcredit(0, VG, light=True),
        ], dark=True), "kw": {"cue": {"seven": "700명이"}}},
    1: {"vis": V([                                                          # 실사: 해임
            label(0.1, "2023.11.17", 820, 570, size=56, color=GOLD),
            cine(0, 400, 860, 520, 640, img="altman22", fx=0.5, fy=0.3, zoom=(1.0, 1.08), feather=0.16),
            label(0.3, "샘 올트먼", 400, 1210, size=44, color=GRAYL),
            word("fire", "해임", 800, 830, size=120, color=RED2, z=3),
            label("three", "사흘 뒤 편지", 830, 1290, size=58, color=RED2),
            vcredit(0, VG),
        ], dark=True, trans="dissolve"), "kw": {"cue": {"fire": "해임한", "three": "사흘"}}},
    2: {"vis": V([                                                          # 선 그림: 이사회 여섯 자리 → 수츠케버(실사 얼굴)
            I("oa_s_dayboard", 0.1, seats=[["샘 올트먼", 0.2, False], ["그레그 브록먼", 0.35, False], ["일리야 수츠케버", 0.5, "ilya"],
                                        ["애덤 디앤젤로", 0.65, False], ["타샤 매콜리", 0.8, False], ["헬렌 토너", 0.95, False]],
              x=540, y=720, w=880, ns=38, center="이사회 6명"),
            I("circle", "ilya", x=833, y=607, rx=78, ry=74, color=RED2, width=6),
            cine("ilya", 330, 1145, 320, 320, img="sutskever", feather=0.18, **ILYC),
            label("co", "공동 창업자", 770, 1080, size=54, color=RED2),
            word("ilya", "일리야 수츠케버", 770, 1200, size=62, color=LIGHT, dt=0.2),
            label("ilya", "2014년 사진", 330, 1325, size=36, color=GRAYL, dt=0.3),
            vcredit("ilya", JUR),
        ], trans="dissolve"), "kw": {"cue": {"ilya": "일리야", "co": "공동"}}},
    3: {"vis": V([
            week(0.1, {0: ("d17", True)}),
            END(text(0.4, "“not consistently candid”", 540, 930, size=54, font="serif", color=BLUE)),
            END(word("candid", "일관되게 솔직하지 않았다", 540, 1040, size=70, color=LIGHT)),
            END(I("underline", "candid", dt=0.5, x=540, y=1080, w=760, color=GOLD, width=10)),
            END(label(0.4, "오픈AI 이사회 발표 · 2023.11.17", 540, 1150, size=40, color=GRAYL)),
        ], "s2five", dark=True, trans="black"), "kw": {"cue": {"d17": "2023년", "candid": "일관되게"}, "hook_cue": "candid"}},
    4: {"vis": V([
            week(0.1, {1: (0.1, False), 2: (0.4, False), 3: ("mon", True)}),
            END(label("two", "임시 CEO: 무라티 → 시어", 540, 880, size=58, color=LIGHT)),
            END(word("ms", "사티아 나델라", 540, 1060, size=80, color=LIGHT)),
            END(label("ms", "마이크로소프트 CEO", 540, 1140, size=44, color=GRAYL, dt=0.3)),
            END(label("take", "“새 AI 팀으로 데려간다”", 540, 1280, size=58, color=RED2)),
        ], "s2five", dark=True), "kw": {"cue": {"two": "두", "mon": "월요일에는", "ms": "나델라가", "take": "데려가겠다고"}}},
    5: {"vis": V([                                                          # 선 그림: 두 쪽을 오가는 협상
            END(word(0.05, "올트먼 쪽", 250, 1010, size=68, color=LIGHT)),
            END(word(0.15, "이사회", 830, 1010, size=68, color=LIGHT)),
            END(dpath(0.3, [[[440, 975], [545, 925], [650, 975]], [[625, 958], [650, 975], [623, 985]]], draw=0.6, width=6, color=RED2)),
            END(dpath(0.55, [[[650, 1050], [545, 1100], [440, 1050]], [[465, 1040], [440, 1050], [467, 1067]]], draw=0.6, width=6, color=RED2)),
            END(word("talk", "복귀 협상", 540, 820, size=96, color=GOLD)),
            END(text(0.5, "주말 · 회사 밖", 540, 1240, size=56, font="hand", color=LIGHT)),
        ], "s2five", dark=True), "kw": {"cue": {"talk": "협상은"}}},
    6: {"vis": V([
            END(word(0.1, "이사회는 물러나라", 540, 840, size=72, color=LIGHT)),
            END(label(0.1, "— 직원 700여 명 서명 —", 540, 920, size=42, color=GRAYL)),
            END(label(0.1, "… 일리야 수츠케버 …", 540, 995, size=56, color=BLUE)),
            END(I("circle", "ilya", x=540, y=990, rx=290, ry=46, color=RED2, width=6)),
            END(cine("ilya", 300, 1220, 260, 260, img="sutskever", feather=0.18, **ILYC)),
            END(label("regret", "“깊이 후회합니다”", 730, 1210, size=62, color=RED2)),
            END(vcredit("ilya", JUR, light=True)),
        ], "s2five", dark=True), "kw": {"cue": {"ilya": "수츠케버도", "regret": "후회"}, "hook_cue": "regret"}},
    7: {"vis": V([
            week(0.1, {4: (0.15, True)}),
            END(word("five", "닷새 만의 복귀", 540, 900, size=110, color=GOLD)),
            END(cine(0.3, 300, 1185, 270, 320, img="altman22", fx=0.5, fy=0.28, feather=0.18)),
            END(text("back", "CEO로 돌아옴", 740, 1200, size=64, font="hand", color=LIGHT, enter="wipe", w=460)),
            END(vcredit(0.3, VG, light=True)),
        ], "s2five", dark=True), "kw": {"cue": {"five": "닷새", "back": "돌아오기로"}}},
    8: {"vis": V([
            I("oa_s_dayboard", 0.1, seats=[["브렛 테일러 (의장)", 0.3, True], ["래리 서머스", 0.5, False], ["애덤 디앤젤로", 0.7, False]],
              x=540, y=790, w=930, top=3, ns=38, center="새 이사회"),
            label("rev", "2024.3.8 외부 조사 마무리", 540, 1040, size=56, color=GOLD),
            word("keep", "올트먼 CEO 유지", 540, 1220, size=80, color=LIGHT),
        ], trans="dissolve"), "kw": {"cue": {"rev": "외부", "keep": "계속"}, "hook_cue": "keep"}},
    9: {"vis": V([                                                          # 실사 얼굴 → 선 그림 화살표 → SSI
            label(0.05, "오픈AI", 290, 600, size=58, color=LIGHT),
            cine(0.05, 290, 905, 360, 400, img="sutskever", feather=0.18, **ILYC),
            dpath("go", [[[480, 905], [600, 905]], [[575, 885], [600, 905], [575, 925]]], draw=0.5, width=6, color=RED2),
            word(0.5, "SSI", 800, 880, size=140, color=GOLD),
            label(0.6, "새 회사 · 2024.6", 800, 985, size=46, color=GRAYL),
            label("left", "2024.5 퇴사", 290, 1185, size=54, color=GOLD),
            label("ssi", "Safe Superintelligence", 775, 1185, size=48, color=BLUE, dt=0.3),
            label("ssi", "안전한 초지능만을 목표로", 775, 1290, size=50, color=RED2, dt=0.5),
            vcredit(0, JUR),
        ], dark=True, trans="dissolve"), "kw": {"cue": {"go": "떠나", "ssi": "새", "left": "반년"}}},
    10: {"vis": V([
            label(0.1, "'클수록 똑똑해진다'", 540, 545, size=64, color=RED2, out="far"),
            cine(0, 300, 880, 420, 490, img="altman25", fx=0.46, fy=0.2, zoom=(1.6, 1.65), feather=0.16, out="far"),
            label(0.2, "샘 올트먼 · 2025", 300, 1150, size=40, color=GRAYL, out="far"),
            word("own", "이제 올트먼의 몫", 790, 820, size=64, color=GOLD, out="far"),
            label("own", "수츠케버는 떠남", 790, 920, size=48, color=GRAYL, dt=0.3, out="far"),
            vcredit(0, JUR),
            prt("far", "thumb_main", 540, 860, 920, 518, cap="본편 · 오픈AI 스타게이트", rot=-0.015, zoom=[1.0, 1.04]),
            label("far", "그 믿음은 어디까지 왔나", 540, 1250, size=62, color=RED2, dt=0.3),
        ], dark=True, trans="dissolve"), "kw": {"cue": {"own": "올트먼의", "far": "지금"}}},
}

# ================================================================ 3. GPT-1 → GPT-6 계산 5,300만 배
_Y0, _PX = 1250, 136           # 모델 크기 그래프: 1,000만(10^7) 이 바닥(y 1250), 10배마다 136px 위로


def _h(v: float) -> float:
    import math
    return round((math.log10(v) - 7) * _PX)


_STEP = [[265, _Y0 - _h(1.17e8)], [495, _Y0 - _h(1.17e8)], [495, _Y0 - _h(1.5e9)], [725, _Y0 - _h(1.5e9)],
         [725, _Y0 - _h(1.75e11)], [925, _Y0 - _h(1.75e11)]]

S3 = {
    0: {"vis": V([                                                          # 0초: 우주 — 작은 칩에서 큰 칩으로 빛 알갱이가 흐름, 금빛 숫자
            vspace(0, seed=43, drift=5),
            text(0, "학습에 쓴 계산", 540, 520, size=62, font="hand", color=LIGHT, **{"in": "none"}),
            num(0, 53000000, 540, 690, size=190, fmt="kr", suf=" 배", color=GOLD, enter="big", depth=0),
            text("ep", "에포크 AI 추정", 540, 820, size=48, font="hand", color=GRAYL),
            dicon(0.2, "oa_chip", 230, 1050, s=0.55, draw=0.5),
            text(0.4, "GPT-1 · 2018", 230, 1180, size=46, font="sans", color=LIGHT),
            flow(0.5, 330, 1050, 640, 1040, n=70, speed=0.45, bend=0.15),
            dicon(0.6, "oa_chip", 790, 1040, s=1.45, draw=0.8),
            text(1.0, "GPT-6 아스트라 · 2026", 790, 1260, size=46, font="sans", color=GOLD),
            I("circle", "g6", x=790, y=1040, rx=150, ry=150, color=RED2, width=6),
            vcredit(0, EPOCH, light=True),
        ], dark=True), "kw": {"cue": {"ep": "에포크", "g6": "GPT-6"}}},
    1: {"vis": V([                                                          # 선 그림: 그래프 축이 그려짐
            text(0.1, "모델 크기 (파라미터 수)", 540, 545, size=56, font="serif", color=LIGHT),
            END(label(0.3, "에포크 AI 추정", 760, 700, size=48, color=GOLD)),
            I("line", "st", pts=_STEP, color="rgba(169,188,203,0.5)", width=5, dash=[14, 12], dur=1.2),
            *[I("line", 0.1 + 0.08 * j, pts=[[200, _Y0 - _PX * (j + 1)], [1000, _Y0 - _PX * (j + 1)]], color="rgba(232,228,218,0.14)", width=3)
              for j in range(4)],
            *[text(0.2 + 0.08 * j, s, 215, _Y0 - _PX * (j + 1) - 14, size=40, font="hand", color=GRAYL, align="left")
              for j, s in enumerate(["1억", "10억", "100억", "1,000억"])],
            dpath(0, [[[200, 580], [200, _Y0], [1010, _Y0]]], draw=0.9, width=5, color=LIGHT),
            vcredit(0, EPOCH),
        ], "s3size", trans="dissolve"), "kw": {"cue": {"st": "계단처럼"}}},
    2: {"vis": V([
            I("bar", "g1", x=360, y=_Y0, w=190, h=_h(1.17e8), color=BLUE, label="GPT-1", val="1억 남짓", vs=50, ls=46, lw=230),
            END(cine(0.2, 855, 720, 250, 280, img="sutskever", feather=0.18, **ILYC)),
            END(label(0.3, "공동 창업자 수츠케버", 855, 885, size=36, color=GRAYL)),
            END(text(0.2, "Photo: Steve Jurvetson, CC BY 2.0", 1050, 1350, size=22, font="sans", color=GRAY, align="right", depth=0)),
            I("bar", "g2", x=590, y=_Y0, w=190, h=_h(1.5e9), color=BLUE, label="GPT-2", val="15억", vs=56, ls=46, lw=230),
        ], "s3size"), "kw": {"cue": {"g1": "GPT-1은", "g2": "GPT-2는"}}},
    3: {"vis": V([
            I("bar", "g3", x=830, y=_Y0, w=190, h=_h(1.75e11), color=RED2, label="GPT-3", val="1,750억", vs=64, ls=46, lw=230,
              dur=0.5, burst=True),
            I("line", "g3", dt=0.5, pts=_STEP, color=RED2, width=5, dash=[14, 10]),
            word("ten", "그때 비슷한 모델의 10배", 470, 770, size=50, color=RED2, z=2),
        ], "s3size"), "kw": {"cue": {"g3": "1,750억", "ten": "열"}, "hook_cue": "g3"}},
    4: {"vis": V([                                                          # 선 그림: 논문 첫머리가 그려진 틀 안에
            dpath(0.05, [[[130, 545], [950, 545], [950, 985], [130, 985], [130, 545]]], draw=0.9, width=3, color=LIGHT),
            text(0.1, "arXiv:2001.08361", 540, 610, size=34, font="sans", color=GRAYL),
            text(0.15, "Scaling Laws for", 540, 700, size=68, font="serif", color=LIGHT),
            text(0.2, "Neural Language Models", 540, 780, size=62, font="serif", color=LIGHT),
            text(0.3, "Jared Kaplan, Sam McCandlish, …", 540, 860, size=36, font="sans", color=GRAYL),
            label(0.4, "OpenAI · 2020", 540, 935, size=46, color=BLUE),
            word("law", "스케일링 법칙", 540, 1175, size=104, color=GOLD),
            vcredit(0, "카플란 외 (오픈AI, 2020) · arXiv 2001.08361"),
        ], trans="dissolve"), "kw": {"cue": {"law": "스케일링"}}},
    5: {"vis": V([
            END(knobs(0.1, x=540, y=615, s=0.75, spin="up")),
            I("oa_s_law", 0.2, x=540, y=1075, w=780, h=350, axes=True, line="line", solid=0.42, yl="오답", xl="크기·글·계산 (로그 눈금)"),
        ], "s3law", trans="dissolve"), "kw": {"cue": {"up": "늘리면", "line": "직선을"}}},
    6: {"vis": V([
            I("oa_s_law", 0, x=540, y=1075, w=780, h=350, dots="small", star="hit", dl="작은 모델들", sl="GPT-4"),
            word(0.15, "계산 1/1,000로", 540, 590, size=70, color=LIGHT),
            I("circle", 0.4, x=808, y=1162, rx=62, ry=62, color=RED2, width=6, out="hit"),
            text(0.5, "GPT-4는?", 800, 1080, size=58, font="hand", color=RED2, out="hit"),
            I("underline", "th", x=540, y=640, w=420, color=GOLD, width=7),
            text("hit", "적중!", 860, 740, size=84, font="hand", color=GOLD, enter="fade"),
        ], "s3law"), "kw": {"cue": {"th": "1,000분의", "small": "작은", "hit": "맞혔습니다"}, "hook_cue": "hit"}},
    7: {"vis": V([                                                          # 선 그림: 저울이 그려짐
            label(0.1, "친칠라 · 딥마인드 2022", 540, 530, size=54, color=LIGHT),
            dicon(0.2, "scale", 540, 860, s=2.2, draw=1.2),
            word("big", "모델 크기 ×2", 290, 1260, size=62, color=LIGHT),
            word("txt", "읽을 글 ×2", 790, 1260, size=62, color=RED2),
            vcredit(0, "호프만 외 (딥마인드, 2022) · arXiv 2203.15556"),
        ], trans="dissolve"), "kw": {"cue": {"big": "2022년", "txt": "읽을"}}},
    8: {"vis": V([                                                          # 우주: 사람이 써 둔 글이 바닥남
            vspace(0, seed=47, drift=4, a=0.85),
            I("oa_e_drum", 0.1, x=330, y=930, label="사람 글", drain="use", ddur=3.2, to=0.07),
            label(0.2, "에포크 AI 연구진", 770, 600, size=54, color=LIGHT),
            word("yr", "2026 ~ 2032", 770, 790, size=84, color=GOLD),
            text("use", "다 쓸 수도", 770, 960, size=74, font="hand", color=RED2, enter="wipe", w=420),
            vcredit(0, "에포크 AI · 빌랄로보스 외 (arXiv 2211.04325)"),
        ], dark=True, trans="dissolve"), "kw": {"cue": {"yr": "2026년에서", "use": "다"}, "hook": True, "hook_cue": "yr"}},
    9: {"vis": V([                                                          # 실사: 수츠케버
            cine(0, 540, 850, 640, 640, img="sutskever", feather=0.16, zoom=(3.2, 3.4), fx=0.61, fy=0.66),
            label(0.3, "일리야 수츠케버 · 2014년 사진", 540, 1200, size=44, color=GRAYL),
            label("y", "말한 때: 2025.11 인터뷰", 540, 1290, size=56, color=GOLD),
            vcredit(0, JUR),
        ], dark=True, trans="dissolve"), "kw": {"cue": {"y": "지난해"}}},
    10: {"vis": V([
            I("oa_era", 0.1, cells=[["연구", 2012, 2020, BLUE, 0.15], ["규모", 2020, 2025, RED2, "scale"], ["다시 연구", 2025, 2029, GREEN, "res"]],
              years=[2012, 2029], w=840, x=540, y=600, size=44),
            text(0.2, "“back to the age of research”", 540, 960, size=46, font="serif", color=BLUE),
            word("res", "다시 연구의 시대로", 540, 1060, size=80, color=LIGHT),
            I("underline", "res", dt=0.6, x=540, y=1100, w=640, color=GOLD, width=10),
            label(0.3, "다만 아주 큰 컴퓨터와 함께", 540, 1170, size=54, color=LIGHT),
            label(0.3, "수츠케버 · 2025.11.25 드와케시 팟캐스트", 540, 1245, size=36, color=GRAYL),
        ], dark=True, trans="black"), "kw": {"cue": {"scale": "규모의", "res": "연구의"}, "hook_cue": "res"}},
    11: {"vis": V([
            word(0.1, "크기만으로 충분할까?", 540, 560, size=76, color=LIGHT),
            dicon(0.3, "oa_dc", 330, 760, s=0.9, draw=0.7),
            text(0.4, "?", 540, 760, size=120, font="serif", color=GOLD, enter="fade"),
            dicon(0.5, "lightbulb", 750, 760, s=1.1, draw=0.7),
            prt("line", "thumb_main", 540, 900, 920, 518, cap="본편 · 오픈AI 스타게이트", rot=-0.015, zoom=[1.0, 1.04]),
            label("line", "이 직선 → 667조 원의 들판", 540, 1290, size=60, color=RED2, dt=0.3),
        ], trans="dissolve"), "kw": {"cue": {"line": "직선이"}}},
}

# ================================================================ 4. '거대 모델 시대는 끝' → 2년 뒤 667조 원
S4 = {
    0: {"vis": V([                                                          # 0초: 실사 올트먼 + 가장 센 모순 인용
            cine(0, 300, 760, 420, 480, img="altman22", fx=0.5, fy=0.3, zoom=(1.0, 1.06), feather=0.16, fin=0.01),
            label(0.1, "샘 올트먼 · 2022", 300, 1035, size=38, color=GRAYL),
            text(0, "“giant, giant", 790, 640, size=64, font="serif", color=BLUE, **{"in": "none"}),
            text(0, "models”", 790, 720, size=64, font="serif", color=BLUE, **{"in": "none"}),
            label("d", "2023.4 · MIT 행사", 790, 900, size=54, color=GOLD),
            text(0, "거대한, 아주 거대한 모델의 시대는", 540, 1185, size=54, font="serif", color=LIGHT, **{"in": "none"}),
            text(0, "끝나 가고 있다", 540, 1290, size=96, font="serif", color=RED2, **{"in": "none"}),
            vcredit(0, "와이어드 (2023.4.17) · " + VG),
        ], dark=True, trans="cut"), "kw": {"cue": {"end": "*끝나", "d": "2023년"}}},
    1: {"vis": V([                                                          # 실사: 백악관
            END(text(0.1, "2년도 안 돼", 540, 520, size=62, font="hand", color=LIGHT)),
            END(num("big", 667, 540, 665, size=165, suf="조 원", color=GOLD, depth=0)),
            cine(0, 540, 1065, 900, 506, clip="wh_altman", zoom=(1.0, 1.0), feather=0.14),
            label(0.2, "2025.1.21 백악관", 540, 1345, size=44, color=GRAYL),
            vcredit(0, WH, light=True),
        ], "s4wh", dark=True, trans="dissolve"), "kw": {"cue": {"big": "667조"}, "hook_cue": "big"}},
    2: {"vis": V([                                                          # 우주: 돈이 빛으로 흘러 데이터센터로
            vspace(0, seed=53, drift=4, a=0.8),
            label("sb", "오픈AI · 소프트뱅크 등", 540, 530, size=54, color=LIGHT),
            text("amt", "4년 동안", 540, 625, size=48, font="hand", color=LIGHT),
            num("amt", 5000, 540, 755, size=120, v0=0, roll=0.9, suf="억 달러", color=GOLD, depth=0),
            flow("dc", 540, 830, 860, 860, n=50, speed=0.4, bend=0.2),
            dicon("dc", "oa_dc", 890, 900, s=0.85, draw=0.8),
            text("dc", "AI 데이터센터", 890, 1015, size=46, font="hand", color=GOLD, dt=0.2),
        ], "s4wh", dark=True), "kw": {"cue": {"sb": "소프트뱅크", "amt": "4년", "dc": "데이터센터를"}}},
    3: {"vis": V([                                                          # 선 그림: 계약 넷 → 합계
            dicon(0.3, "oa_chip", 360, 1120, s=1.2, draw=0.7, out="sum"), dicon(0.5, "oa_bolt", 720, 1120, s=1.5, draw=0.7, out="sum"),
            word("o", "오라클", 290, 600, size=78, color=LIGHT),
            word("n", "엔비디아", 790, 600, size=78, color=LIGHT),
            word("a", "AMD", 290, 790, size=78, color=LIGHT),
            word("b", "브로드컴", 790, 790, size=78, color=LIGHT),
            dpath("sum", [[[540, 880], [540, 990]], [[515, 965], [540, 990], [565, 965]]], draw=0.5, width=6, color=RED2),
            label("sum", "약속 합계", 540, 1080, size=50, color=GRAYL),
            word("sum", "30GW · 1조 4천억 달러", 540, 1190, size=78, color=GOLD, dt=0.2),
            vcredit(0, "올트먼 X 게시물·라이브 (2025.10.28~29)"),
        ], trans="dissolve"), "kw": {"cue": {"o": "오라클과", "n": "엔비디아", "a": "AMD", "b": "브로드컴과의", "sum": "30기가와트"},
                                  "hook": True, "hook_cue": "sum"}},
    4: {"vis": V([                                                          # 선 그림: 로그 곡선이 그려짐
            text(0.1, "blog.samaltman.com", 540, 560, size=34, font="sans", color=GRAYL),
            text(0.15, "Three Observations", 540, 650, size=78, font="serif", color=LIGHT),
            label(0.25, "세 가지 관찰 · 2025.2", 540, 735, size=50, color=BLUE),
            dpath(0.3, [[[200, 840], [200, 1150], [900, 1150]]], draw=0.7, width=5, color=LIGHT),
            text(0.4, "지능", 250, 870, size=44, font="hand", color=GRAYL, align="left"),
            text(0.4, "쏟은 자원", 900, 1205, size=44, font="hand", color=GRAYL, align="right"),
            dpath(0.6, [[[200, 1150], [207, 1113], [217, 1082], [234, 1053], [268, 1020], [322, 991], [404, 964], [506, 943], [622, 926], [744, 912], [880, 900]]],
                  draw=1.6, width=7, color=GOLD),
            word("log", "지능 ≈ 로그(자원)", 540, 1288, size=76, color=GOLD),
            vcredit(0, SAM_BLOG),
        ], trans="dissolve"), "kw": {"cue": {"log": "로그"}, "hook_cue": "log"}},
    5: {"vis": V([
            text(0.1, "똑똑함 한 칸 = 자원 ×10", 540, 550, size=60, font="serif", color=LIGHT),
            stairs(0.1, [["1칸", "×1", 0.15], ["2칸", "×10", 0.6], ["3칸", "×100", 1.05]], x=540, y=1110, sw=300, sh=165),
            text("ten", "×10", 250, 830, size=130, font="serif", color=GOLD, enter="fade"),
        ], trans="dissolve"), "kw": {"cue": {"ten": "열"}}},
    6: {"vis": V([
            text(0.1, "같은 수준 AI를 쓰는 값", 540, 548, size=56, font="serif", color=LIGHT),
            word(0.2, "1", 230, 640, size=96, color=LIGHT),
            word(0.6, "1/10", 540, 640, size=82, color=LIGHT),
            word(1.0, "1/100", 850, 640, size=70, color=LIGHT),
            dpath(0.8, [[[330, 760], [390, 790], [450, 760]]], draw=0.4, width=6, color=RED2),
            dpath(1.2, [[[640, 760], [700, 790], [760, 760]]], draw=0.4, width=6, color=RED2),
            label(0.8, "÷10", 385, 840, size=52, color=RED2),
            label(1.2, "÷10", 695, 840, size=52, color=RED2),
            text("m12", "12개월마다", 540, 910, size=60, font="hand", color=GOLD, enter="wipe", w=420),
            I("people", 1.4, n=24, k=24, cols=8, gap=96, ps=0.4, x=540, y=1100, step=0.17, hl="more"),
            text("more", "훨씬 더 많이", 540, 1345, size=58, font="hand", color=LIGHT, dt=0.3),
            vcredit(0, SAM_BLOG),
        ], trans="dissolve"), "kw": {"cue": {"m12": "12개월마다", "more": "많이"}}},
    7: {"vis": V([
            text(0.1, "올트먼의 셈법", 540, 560, size=66, font="serif", color=LIGHT),
            I("oa_e_split", 0.1, x=540, y=850, w=900, h=300, split="grow1", grow="use", labels=["계산", "학습", "사용"], s=0.7),
            text("grow1", "모델 키우기", 290, 1070, size=54, font="hand", color=BLUE, dt=0.3),
            dicon("grow1", "oa_chip", 290, 1200, s=0.7, draw=0.6),
            text("use", "더 많은 사람이 쓰기", 720, 1070, size=54, font="hand", color=RED2, dt=0.4),
            I("people", "use", dt=0.5, n=10, k=0, cols=5, gap=82, ps=0.34, x=720, y=1230, step=0.05),
        ], trans="dissolve"), "kw": {"cue": {"grow1": "키우는", "use": "많은"}, "hook_cue": "use"}},
    8: {"vis": V([                                                          # 실사 올트먼 → 본편 카드
            cine(0, 540, 960, 560, 400, img="altman25", fx=0.46, fy=0.2, zoom=(1.5, 1.55), feather=0.16, out="main"),
            text(0, "말이 바뀐 걸까,", 540, 530, size=66, font="serif", color=LIGHT, enter="none"),
            text("where", "계산을 쓰는 곳이 바뀐 걸까?", 540, 625, size=60, font="serif", color=RED2, enter="wipe", w=900),
            dicon("root", "oa_gpu", 330, 1240, s=0.8, draw=0.5, out="main"),
            dicon("root", "oa_gpu", 750, 1240, s=0.8, draw=0.5, out="main"),
            text("root", "2012 · 그래픽카드 두 장", 540, 1240, size=44, font="hand", color=BLUE, dt=0.3, out="main"),
            prt("main", "thumb_main", 540, 1000, 820, 461, cap="본편 · 오픈AI 스타게이트", rot=-0.015),
            vcredit(0, JUR),
        ], dark=True, trans="dissolve"), "kw": {"cue": {"where": "계산을", "root": "뿌리부터", "main": "본편에서"}}},
}

SVIS = {"oa_s1": S1, "oa_s2": S2, "oa_s3": S3, "oa_s4": S4}
for _sh in SVIS.values():                 # 쇼츠 패널은 작음 → 카메라 흐름 3% (사진·영상 가득 비트는 6% 그대로 적어 둠)
    for _b in _sh.values():
        _b["vis"].setdefault("drift", 0.03)
