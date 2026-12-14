"""오픈AI 편 화면 — 구간 E (k 162~220 + 300·301·302·311) 를 어두운 판(noir) · 미주일기 문법으로 다시 그림 (2026-11-10).

사용자 지시: '이 채널은 어둡고 신비로운 느낌, 특이점(밝은 종이 콜라주)과 달라야 함'. 엔진 look='noir' 가 바탕·색·자막·장식을 맡고,
이 파일은 한 화면 = 개념 그림 하나 + 낱말 하나 + 작은 손글씨 이름표 1~2개로 다시 짠다 (쪽지 카드·포스트잇·종이 인용 카드 없음).
사실·숫자·이름·날짜·출처 글은 옛 _oa_vis_e.py(1차 자료로 확인한 것)를 그대로 옮김. 이 파일이 옛 파일보다 우선.
"""

from __future__ import annotations

from ._kit import I
from ._oa import GRAY, INK, NAVY, RED, YEL, V, full, knobs, num, phone, stairs
from ._oa_assets import IMAGES
from ._oa_vis_mj import LINE, label, line, prt, src, word
from ._oa_nx import cine, dicon, dpath, flow, net, orb, space

IMAGES.setdefault("e_epoch_p1", "assets/img/oa_e_epoch_data_p1.jpg")   # 빌랄로보스 외, arXiv 2211.04325v2 첫 쪽 (CC BY 4.0)

SAT = "Contains modified Copernicus Sentinel data 2024–2026"
NASA = "NASA's Scientific Visualization Studio (SVS 5634)"
JUR = "Photo: Steve Jurvetson, CC BY 2.0"
DIM = "#b9b6ad"                                   # 어두운 판 위 흐린 보조 글
LIGHT = "#f3efe6"                                 # 어두운 판·영상 위 밝은 글 (엔진 noirCtx 가 종이색 #ecebe6 을 어둡게 바꾸므로 그 밖의 색)
LN = {"color": LINE, "fill": "rgba(0,0,0,0)"}     # 선 그림 아이콘 (엔진이 미색 선으로 바꿈)
DEC = {"xr": [0, 7], "yr": [0.3, 5], "log": True,
       "xt": [[0, "1"], [2, "100"], [4, "1만"], [6, "100만"]], "yt": [[0.5, "0.5"], [1, "1"], [2, "2"], [4, "4"]]}
ILYA_FACE = {"img": "sutskever", "zoom": [7.2, 7.6], "fx": 0.607, "fy": 0.6, "sat": 0.75}   # 2014 패널 넷째 자리 얼굴 확대
ERA = {"x": 960, "y": 680, "w": 1500, "years": [2012, 2028], "ticks": [2012, 2020, 2025], "size": 46}
CELLS = [["연구의 시대", 2012, 2020, NAVY], ["규모의 시대", 2020, 2025, RED], ["다시 연구", 2025, 2028, "#c9b26a"]]

GOLD, REDL, GRAYL, CAP = "#e8c75a", "#d0655b", "#a7a296", "#bdb6a6"   # 어두운 판 v2 글 색 (금색·낮은 빨강·회색·사진 아래 이름표)
SATG = "saturate(0.85) brightness(1.08) contrast(1.08)"              # 원래 어두운 위성 사진은 밝게
ILYA_CINE = {"img": "sutskever", "fx": 0.61, "fy": 0.6}               # 2014 스탠퍼드 패널 사진에서 수츠케버

VIS: dict[int, dict] = {}


def put(k: int, items: list, kw: dict | None = None, **vk) -> None:
    VIS[k] = {"vis": V(items, **vk), "kw": kw or {}}


def ico(t, name, x, y, s=1.0, **kw):
    """선 그림 아이콘 (채움 없음)."""
    return I("icon", t, name=name, x=x, y=y, s=s, o=dict(LN), **kw)


def print_clip(t, clip, x, y, w, h, **kw):
    """인화 사진 틀 속 영상 (테이프 없음)."""
    return I("footage", t, clip=clip, x=x, y=y, w=w, h=h, frame="photo", tint=0, clean=True, tape=False, **kw)


# ================================================================== 162 6장 표지 '그런데'
put(162, [
    space(0, seed=31, drift=4),
    label(0.1, "6장", 960, 250, size=60, color=GRAYL),
    word(0.3, "그런데", 960, 450, size=150, color=LIGHT),
    label("lim", "올트먼 자신도 말한 크기의 한계", 960, 610, size=52, color=REDL),
], {"cue": {"lim": "크기의"}}, trans="black")

# ================================================================== 163~164 2023 MIT '거대 모델의 시대는 끝나 간다'
put(163, [
    cine(0, 560, 420, 700, 740, img="altman22", zoom=(1.0, 1.1), fx=0.45, fy=0.32, feather=0.2),
    label(0.4, "샘 올트먼", 560, 800, size=44, color=CAP),
    label("mit", "2023.4 · 미국 MIT 행사", 1330, 200, size=50, color=GRAYL),
    word("giant", "거대한 모델의 시대는", 1330, 360, size=72, color=LIGHT),
    word("end", "끝나 가고 있다", 1330, 480, size=100, color=REDL),
    I("underline", "end", dt=0.6, x=1330, y=530, w=680, color=YEL, width=10),
    label("end", "“…giant, giant models” · 와이어드 2023.4.17", 1330, 610, size=38, color=GRAYL, dt=0.8),
], {"cue": {"mit": "MIT의", "giant": "거대한,", "end": "끝나"}, "hook_cue": "end", "hero": True}, group="e_mit", trans="dissolve")

put(164, [
    word("other", "다른 방법으로 더 좋게", 1330, 720, size=60, color=GOLD),
    label("model", "“We'll make them better in other ways.”", 1330, 800, size=34, color=GRAYL),
], {"cue": {"other": "다른", "model": "모델을"}}, group="e_mit")

# ================================================================== 165 2년이 채 안 돼 667조 원의 맨 앞
put(165, [
    cine(0, 620, 410, 900, 506, clip="wh_altman", zoom=(1.0, 1.0), feather=0.16),
    label(0.3, "2025.1.21 백악관 · 스타게이트 발표", 620, 720, size=42, color=CAP),
    label(0.2, "2년이 채 안 돼", 1500, 250, size=54, color=GRAYL),
    num("won", 667, 1500, 410, size=124, color=GOLD, suf="조 원", v0=0, roll=0.9),
    label("front", "스타게이트의 맨 앞", 1500, 540, size=52, color=LIGHT),
    src(0, "백악관 영상 (2025.1.21)"),
], {"cue": {"won": "667조", "front": "맨"}, "amb": ("room", 0.12)}, trans="dissolve")

# ================================================================== 166 말이 바뀐 걸까, 방법이 바뀐 걸까
put(166, [
    space(0, seed=37, drift=5, a=0.9),
    word("talk", "말이 바뀌었나", 600, 420, size=84, color=LIGHT),
    label("or", "아니면", 960, 420, size=50, color=GRAYL),
    word("how", "방법이 바뀌었나", 1330, 420, size=84, color=REDL),
    I("text", "how", s="?", x=960, y=630, size=160, font="serif", color=GOLD, enter="fade", dt=0.3),
], {"cue": {"talk": "말이", "or": "아니면", "how": "방법이"}, "hook": True, "hook_cue": "or"}, trans="dissolve")

# ================================================================== 167 세 가지 관찰 ② — 비용 12개월마다 1/10 → 더 많이 쓴다
put(167, [
    label(0, "샘 올트먼 블로그 '세 가지 관찰' · 2025.2", 960, 110, size=46, color=GRAY),
    word("cost", "12개월마다 1/10", 650, 260, size=84, color=RED),
    label(0.3, "② 같은 수준의 AI를 쓰는 비용", 650, 380, size=48, color=INK),
    line(0.3, [[300, 720], [1000, 720]], width=3),
    I("bar", 0.5, x=420, y=720, w=150, h=300, color=NAVY, val="1", vs=52),
    I("bar", "fall", x=660, y=720, w=150, h=30, color=NAVY, val="1/10", vs=52),
    I("bar", "fall", x=900, y=720, w=150, h=4, color=NAVY, val="1/100", vs=52, dt=0.5),
    label("cheap", "값이 싸지면", 1450, 260, size=56, color=INK),
    I("people", "many", x=1450, y=480, n=15, cols=5, gap=95, ps=0.5, step=0.12),
    label("many", "훨씬 더 많이 쓴다", 1450, 700, size=52, color=NAVY),
], {"cue": {"cost": "12개월마다", "fall": "떨어지고,", "cheap": "값이", "many": "많이"}}, trans="dissolve")

# ================================================================== 168 계산을 쓰는 곳이 넓어졌다 (가지 셋)
put(168, [
    space(0, seed=41, drift=4, a=0.8),
    orb(0, x=960, y=400, r=80),
    label(0.2, "계산", 960, 545, size=60, color=GOLD),
    flow("grow", 900, 370, 540, 230, n=34, speed=0.4, bend=-0.15),
    label("grow", "모델 하나 키우기", 480, 190, size=50, color=LIGHT),
    flow("many", 910, 450, 560, 640, n=34, speed=0.4, bend=0.15),
    label("many", "더 많은 사람이 더 많이 쓰기", 500, 690, size=50, color=LIGHT),
    flow("think", 1030, 400, 1340, 400, n=34, speed=0.4, bend=0.1),
    label("think", "답하기 전에 오래 생각하기 · o1", 1520, 400, size=48, color=LIGHT),
    word("where", "쓰는 곳이 넓어졌다", 1340, 760, size=60, color=REDL),
], {"cue": {"grow": "키우는", "many": "많은", "think": "답하기", "where": "넓어진"}}, trans="dissolve")

# ================================================================== 169 에포크: GPT-4.5 → GPT-5 덜 → GPT-6 아스트라 다시 가장 크게 (추정)
put(169, [
    line(0, [[300, 700], [1620, 700]], width=3),
    I("bar", 0.3, x=520, y=700, w=200, h=300, color=GRAY, label="GPT-4.5 · 2025.2", val="큰 계산", vs=44),
    I("bar", "g5", x=960, y=700, w=200, h=200, color=NAVY, label="GPT-5", val="덜 씀", vs=44),
    I("bar", "g6", x=1400, y=700, w=200, h=440, color=RED, label="GPT-6 아스트라", val="다시 가장 크게", vs=44),
    label("not", "다음 GPT-6는 그렇지 않을 것 — 에포크 예상 (2025.9.26)", 960, 150, size=44, color=GRAY, out="era"),
    label("real", "에포크 AI 추정", 1690, 330, size=44, color=GRAY),
    word("era", "거대한 모델의 시대는 아직", 960, 160, size=64, color=YEL),
    src(0, "에포크 AI (CC BY) — 추정"),
], {"cue": {"g5": "GPT-5가", "not": "그렇지", "real": "추정으로는", "g6": "아스트라가", "era": "거대한"}, "hook": True, "hook_cue": "g6"},
    trans="dissolve")

# ================================================================== 300 o1: 답하기 전에 더 오래 생각 (2024.9)
put(300, [
    space(0, seed=43, drift=4),
    net(0.2, x=700, y=440, w=760, h=420, layers=(2, 4, 5, 4, 1), grow=2.0, pulse=0.22),
    label(0.1, "1년 전의 조짐", 960, 110, size=52, color=GRAYL),
    label("ans", "답하기 전에 더 오래 생각", 700, 760, size=50, color=LIGHT),
    label("year", "2024.9 · 오픈AI", 1500, 260, size=50, color=GRAYL),
    word("o1", "o1", 1500, 430, size=170, color=GOLD),
    label("o1", "“spend more time thinking before they respond”", 1500, 580, size=34, color=GRAYL, dt=0.6),
], {"cue": {"long": "오래", "o1": "o1", "year": "2024년", "ans": "답하기"}, "hook": True, "hook_cue": "o1"}, trans="dissolve")

# ================================================================== 301 생각할수록 더 잘 푼다 → 네 번째 손잡이
put(301, [
    I("chart", 0, t2=1.8, box=[330, 230, 1330, 700], data=[[0, 1.0], [1, 1.9], [2, 2.9], [3, 3.8], [4, 4.8]], xr=[0, 4.3], yr=[0, 5.5],
      color=RED, width=8, label="개념 그림 — 생각하는 시간(10배 눈금)이 늘수록 정답이 늘어남", xt=[[0, "1"], [2, "100"], [4, "1만"]], yt=[],
      fill="rgba(208,101,91,0.10)", out="learn", **{"in": "none"}),
    label(0.2, "생각하는 시간 →", 830, 780, size=46, color=NAVY, out="learn"),
    word("hard", "더 잘 푼다", 1620, 360, size=80, color=RED, out="learn"),
    label("hard", "오픈AI o1 발표 · 2024.9.12", 1620, 470, size=42, color=GRAY, out="learn"),
    knobs("learn", x=760, y=420, s=1.1, gap=360, spin=0.5),
    label("learn", "학습할 때", 760, 180, size=54, color=NAVY),
    label("ans", "답할 때", 1560, 180, size=54, color=RED),
    I("icon", "ans", name="oa_knob", x=1560, y=376, s=1.43),
    label("ans", "생각하는 시간", 1560, 530, size=50, color=RED, dt=0.2),
    word("four", "네 번째 손잡이", 960, 740, size=72, color=YEL),
], {"cue": {"hard": "어려운", "learn": "학습할", "ans": "답할", "four": "네"}}, trans="dissolve")

# ================================================================== 171 실마리 = 처음부터 밀어붙인 사람
put(171, [
    cine(0, 1340, 430, 820, 620, zoom=(2.2, 2.35), feather=0.2, **ILYA_CINE),
    I("circle", "who", x=1325, y=445, rx=56, ry=68, color=REDL, width=5),
    label("who", "일리야 수츠케버 · 2014년 사진", 1340, 790, size=42, color=CAP),
    word(0.1, "처음부터 밀어붙인 사람", 600, 420, size=76, color=LIGHT),
    src(0, JUR),
], {"cue": {"first": "처음", "who": "사람에게서"}, "hook_cue": "first", "mus": "wonder", "hero": True}, trans="black")

# ================================================================== 172 뉴립스 2024: 사전학습은 틀림없이 끝날 것
put(172, [
    cine(0, 1580, 400, 520, 440, zoom=(2.6, 2.7), feather=0.22, **ILYA_CINE),
    label(0, "일리야 수츠케버", 1580, 660, size=44, color=CAP),
    word(0.1, "뉴립스 2024.12", 700, 360, size=96, color=LIGHT, out="ko"),
    label("stage", "세계 최대 AI 학회의 무대 · 2024.12.13", 700, 480, size=48, color=GRAYL, out="ko"),
    label("firm", "“…will unquestionably end.”", 700, 220, size=48, color=GRAYL),
    word("ko", "우리가 아는 사전학습은", 700, 450, size=70, color=LIGHT),
    word("sure", "틀림없이 끝날 것", 700, 580, size=104, color=REDL),
    I("underline", "sure", dt=0.6, x=700, y=630, w=780, color=YEL, width=10),
    src(0, JUR),
], {"cue": {"stage": "뉴립스의", "firm": "단호하게", "ko": "우리가", "sure": "틀림없이"}, "hero": True}, trans="dissolve")

# ================================================================== 173 사전학습 = 인터넷 글을 읽혀 다음 낱말 맞히기
put(173, [
    space(0, seed=47, drift=4, a=0.7),
    word(0.1, "사전학습", 1120, 140, size=90, color=GOLD),
    flow("web", 150, 440, 520, 440, n=70, speed=0.45, bend=0.0, w=170),
    label("web", "인터넷의 글", 270, 650, size=50, color=LIGHT),
    net(0.2, x=760, y=440, w=440, h=380, layers=(4, 6, 6, 3), grow=1.4),
    I("arrow", "guess", x=1010, y=440, to=[1200, 440], color=REDL, width=6),
    phone(0.4, text_s="오늘 저녁 메뉴는", chips=(("김치찌개", "guess"), ("치킨", "guess"), ("뭐야", "guess")), x=1440, y=430, w=330,
          typeT="next", size=34),
], {"cue": {"web": "인터넷의", "next": "다음", "guess": "맞히게"}}, trans="dissolve")

# ================================================================== 174 계산은 늘지만 데이터는 아니다 (개념 그림)
_box = [380, 230, 1380, 710]
put(174, [
    I("chart", 0, t2=1.6, box=_box, data=[[2012, 0.6], [2016, 2.2], [2020, 4.6], [2024, 7.4], [2028, 9.6]], xr=[2012, 2028], yr=[0, 10],
      color=RED, width=8, label="개념 그림 — 시간이 지날수록 늘어난 양", xt=[[2012, "2012"], [2020, "2020"], [2028, "2028"]], yt=[],
      fill="rgba(208,101,91,0.10)"),
    word("comp", "계산 ↑", 1620, 300, size=80, color=RED),
    I("chart", "data", t2=2.0, box=_box, data=[[2012, 0.6], [2016, 2.6], [2020, 4.7], [2024, 5.6], [2028, 5.9]], xr=[2012, 2028],
      yr=[0, 10], color=NAVY, width=8, xt=[], yt=[], fill="rgba(169,188,203,0.10)"),
    word("data", "데이터 →", 1620, 540, size=80, color=NAVY),
    label("not", "거의 제자리", 1620, 640, size=48, color=GRAY),
], {"cue": {"comp": "계산은", "data": "데이터는", "not": "않다는"}}, trans="dissolve")

# ================================================================== 175 인터넷은 하나뿐 (NASA 밤 불빛 지구)
put(175, [
    cine(0, 960, 430, 1760, 860, clip="nasa_asia", zoom=(1.5, 1.5), feather=0.12, grade="saturate(0.9) brightness(1.0) contrast(1.1)"),
    label(0.2, "수츠케버 · 뉴립스 2024.12", 960, 140, size=46, color=LIGHT, z=6),
    word("peak", "데이터의 정점", 960, 320, size=84, color=GOLD, z=6),
    word("one", "인터넷은 하나뿐이다", 960, 600, size=110, color=LIGHT, z=6),
    label("one", "“There's only one internet.”", 960, 720, size=42, color=DIM, dt=0.8, z=6),
    src(0, NASA),
], {"cue": {"peak": "정점에", "one": "인터넷은"}, "hook_cue": "one"}, trans="dissolve")

# ================================================================== 176 데이터 = AI 의 화석 연료
put(176, [
    I("oa_e_drum", 0, x=600, y=440, label="데이터", drain="use", ddur=2.6, **{"in": "none"}),
    word("fossil", "AI의 화석 연료", 1340, 380, size=96, color=RED),
    label("again", "한 번 다 쓰면 다시 만들기 어렵다", 1340, 520, size=50, color=INK),
], {"cue": {"fossil": "화석", "use": "쓰면", "again": "다시"}}, trans="dissolve")

# ================================================================== 177 약 1년 뒤 '데이터는 분명히 유한하다'
put(177, [
    space(0, seed=53, drift=3, a=0.8),
    flow(0.2, 300, 680, 1620, 680, n=20, speed=0.12, bend=0.04, w=50, color="#a9bccb"),
    label(0.1, "약 1년 뒤 · 2025.11 드와케시 팟캐스트", 960, 200, size=48, color=GRAYL),
    word("fin", "데이터는 분명히 유한하다", 960, 420, size=92, color=LIGHT),
    I("underline", "fin", dt=0.6, x=960, y=470, w=1040, color=REDL, width=8),
    label(0.3, "“The data is very clearly finite.” — 수츠케버", 960, 560, size=40, color=GRAYL),
], {"cue": {"fin": "유한하다고"}, "hook": True, "hook_cue": "fin"}, trans="dissolve")

# ================================================================== 178 에포크: 공개된 사람 글을 2026~2032 사이 다 씀 (논문 첫 쪽 실물)
put(178, [
    cine(0, 640, 410, 760, 640, img="e_epoch_p1", zoom=(1.0, 1.08), fx=0.5, fy=0.3, feather=0.1,
         grade="saturate(0.6) brightness(0.92) contrast(1.1)"),
    label(0.5, "빌랄로보스 외 · 에포크 AI (2024)", 640, 790, size=40, color=CAP),
    label(0.3, "에포크 AI 연구진 · 지금 추세라면", 1500, 220, size=46, color=GRAYL),
    label("text", "사람이 공개적으로 써 둔 글", 1500, 360, size=50, color=LIGHT),
    word("when", "2026~2032년", 1500, 500, size=96, color=REDL),
    label("when", "다 쓰게 된다", 1500, 620, size=54, color=LIGHT, dt=0.5),
    src(0, "Villalobos et al., arXiv 2211.04325 (CC BY 4.0)"),
], {"cue": {"text": "사람이", "when": "2026년에서"}}, trans="dissolve")

# ================================================================== 179~180 손잡이 셋 다시 → '글의 양'이 멈춤 → 벽 ①
put(179, [
    knobs(0, x=960, y=370, s=1.2),
    label("ch3", "3장 · 딥마인드 '친칠라' (2022)", 960, 120, size=48, color=GRAY),
    I("arrow", "text", x=960, y=165, to=[960, 235], color=RED, width=6),
    word("both", "크기 ↑ = 글도 ↑", 960, 800, size=72, color=YEL),
], {"cue": {"ch3": "3장에서", "text": "글도", "both": "함께"}}, trans="dissolve")

put(180, [
    knobs(0, x=960, y=370, s=1.2, spin=0.5, stop=1, stopT="stop"),
    word("end", "읽을 책이 바닥나면", 740, 800, size=62, color=INK),
    word("wall", "벽 ① 바닥나는 글", 1440, 800, size=62, color=RED),
], {"cue": {"end": "바닥나면", "stop": "멈춰", "wall": "첫"}, "hook_cue": "stop"}, trans="dissolve")

# ================================================================== 311 벽을 넘을 후보 셋 (수츠케버가 뉴립스에서 조심스레 꼽음 — 추측으로)
put(311, [
    space(0, seed=59, drift=4, a=0.85),
    label("stage", "2024.12 · 뉴립스 무대 · 수츠케버", 960, 110, size=44, color=GRAYL),
    word(0.2, "벽을 넘을 후보", 960, 220, size=80, color=GOLD),
    orb("agent", x=480, y=410, r=44),
    label("agent", "① 스스로 일하는", 480, 540, size=44, color=GRAYL),
    word("agent", "에이전트", 480, 620, size=72, color=LIGHT),
    orb("syn", x=960, y=410, r=44),
    label("syn", "② 기계가 만든", 960, 540, size=44, color=GRAYL),
    word("syn", "합성 데이터", 960, 620, size=72, color=LIGHT),
    orb("inf", x=1440, y=410, r=44),
    label("inf", "③ 답할 때 더 쓰는", 1440, 540, size=44, color=GRAYL),
    word("inf", "계산", 1440, 620, size=72, color=REDL),
    label("inf", "= 네 번째 손잡이", 1440, 700, size=44, color=REDL, dt=0.4),
    label("care", "조심스레 꼽은 후보 ?", 960, 790, size=50, color=GRAYL),
], {"cue": {"stage": "수츠케버도", "agent": "스스로", "syn": "합성", "inf": "답할", "care": "조심스레"}}, trans="dissolve")

# ================================================================== 181~183 연구의 시대 → 규모의 시대 → 다시 연구 (큰 컴퓨터와 함께)
put(181, [
    cine(0, 1350, 320, 560, 420, zoom=(2.3, 2.4), feather=0.22, **ILYA_CINE),
    label(0.4, "일리야 수츠케버 · 2014년 사진", 1350, 560, size=42, color=CAP),
    label(0.2, "2025.11.25 · 드와케시 팟캐스트", 560, 200, size=48, color=GRAYL),
    word(0.4, "지난 시간을 나누면", 560, 380, size=80, color=LIGHT),
    I("oa_era", "split", cells=[], **ERA),
    src(0, JUR),
], {"cue": {"time": "지난", "split": "나눴습니다."}, "hero": True}, group="e_era", trans="dissolve")

put(182, [
    I("oa_era", 0, enter="none", cells=[c + [t] for c, t in zip(CELLS, [0.3, "scale", "back"])], **ERA),
], {"cue": {"res": "*연구의", "scale": "*규모의", "back": "다시"}}, group="e_era")

put(183, [
    I("oa_era", -1, enter="none", cells=[c + [-1] for c in CELLS], **ERA),
    word("big", "아주 큰 컴퓨터와 함께", 760, 260, size=80, color=GOLD),
    label("big", "“…just with big computers.”", 760, 360, size=40, color=GRAYL, dt=0.5),
    cine("big", 1560, 330, 460, 340, img="s2_after", feather=0.18, grade=SATG),
    label("big", "아주 큰 컴퓨터 · 애빌린", 1560, 530, size=40, color=CAP, dt=0.4),
    word("short", "크기 ≠ 전부", 760, 500, size=84, color=REDL),
    src("big", SAT),
], {"cue": {"big": "*아주", "short": "모자라다는"}, "hook_cue": "big"}, trans="dissolve")

# ================================================================== 184 '스케일링'은 낱말 하나지만, 할 일을 알려 주는 강력한 낱말
put(184, [
    space(0, seed=61, drift=4, a=0.8),
    label(0.1, "같은 인터뷰 · 2025.11.25", 600, 170, size=46, color=GRAYL),
    word("scal", "스케일링", 600, 400, size=140, color=LIGHT),
    label("one", "낱말 하나", 600, 540, size=54, color=GRAYL),
    net("ppl", x=1400, y=320, w=560, h=300, layers=(1, 4, 8), grow=1.2),
    label("tell", "무엇을 해야 할지 알려 줌", 1400, 530, size=50, color=LIGHT),
    word("pow", "아주 강력한 낱말", 1400, 650, size=72, color=REDL),
    label("pow", "“such a powerful word”", 1400, 750, size=40, color=GRAYL, dt=0.4),
], {"cue": {"said": "짚었습니다.", "scal": "스케일링은", "one": "하나일", "ppl": "사람들에게", "tell": "알려", "pow": "강력한"}},
    trans="dissolve")

# ================================================================== 185 가장 큰 문제 = 일반화 (모델 vs 사람)
put(185, [
    label(0.1, "가장 큰 문제", 960, 110, size=48, color=GRAYL),
    word("gen", "일반화", 960, 230, size=110, color=LIGHT),
    dicon(0.3, "oa_robot", 600, 500, s=1.3, draw=1.0),
    label(0.5, "모델", 600, 690, size=48, color=GRAYL),
    dicon("ppl", "oa_head", 1320, 500, s=1.2, draw=1.0),
    label("ppl", "사람", 1320, 690, size=48, color=LIGHT),
    word("bad", "사람보다 극적으로 못 한다", 960, 800, size=56, color=REDL),
], {"cue": {"gen": "일반화였습니다.", "ppl": "사람보다", "bad": "극적으로"}, "hook": True, "hook_cue": "bad"}, trans="dissolve")

# ================================================================== 186~187 자전거: 처음 보는 길 · 외운 길 대신 균형
_roads = [[[-720, 200], [-200, 200], [200, 60], [720, 60]], [[-200, 200], [150, 330], [720, 330]], [[200, 60], [480, -140], [720, -200]]]
_fresh = [[200, 60], [430, -50], [720, -50]]
put(186, [
    I("oa_e_ride", 0, x=960, y=500, roads=_roads, fresh=_fresh, freshT="new", go=0.3, dur=6.0, loop=True,
      path=[[-720, 200], [-200, 200], [200, 60], [430, -50], [720, -50]], bs=1.6, rw=60, **{"in": "none"}),
    word(0.2, "일반화", 560, 170, size=92, color=INK),
    label("new", "처음 보는 길", 1500, 512, size=50, color=RED),
], {"cue": {"new": "처음"}}, group="e_bike", trans="dissolve")

put(187, [
    label("memo", "외운 길", 560, 760, size=56, color=GRAY),
    line("memo", [[460, 760], [660, 760]], color=RED, width=6, dt=0.5),
    word("bal", "균형", 1300, 760, size=110, color=YEL),
], {"cue": {"memo": "외워서가", "bal": "균형을"}}, group="e_bike")

# ================================================================== 188 사람 10억 낱말 vs 모델 수백 배
put(188, [
    dicon(0, "oa_head", 480, 360, s=1.5, draw=1.2),
    label(0.2, "사람 · 평생 약 10억 낱말", 480, 600, size=50, color=LIGHT),
    label("solve", "처음 보는 문제를 푼다", 480, 680, size=46, color=GRAYL),
    dpath(0, [[[960, 200], [960, 720]]], draw=0.8, width=2),
    word("x", "수백 배", 1400, 380, size=130, color=REDL),
    label("x", "모델이 읽은 글 (GPT-3만 해도)", 1400, 520, size=48, color=GRAYL),
    label("fall", "그런데도 쉬운 일에서 넘어진다", 1400, 650, size=50, color=LIGHT),
], {"cue": {"solve": "풉니다.", "x": "수백", "fall": "넘어지곤"}, "hook_cue": "x"}, trans="dissolve")

# ================================================================== 302 3장의 직선 다시: '덜 틀린다' = '똑똑하다' ?
put(302, [
    I("chart", 0, t2=1.4, box=[250, 230, 1050, 690], data=[[0, 4.2], [1, 3.1], [2, 2.3], [3, 1.7], [4, 1.25], [5, 0.92], [6, 0.68]],
      color=NAVY, width=8, label="3장 · 카플란 외 2020 — 계산 ↑ → 손실 ↓ (10배 눈금)", fill="rgba(169,188,203,0.10)", **DEC,
      **{"in": "none"}),
    label(0.3, "손실 = 틀린 정도", 650, 790, size=46, color=NAVY),
    word("less", "덜 틀린다", 1470, 300, size=90, color=INK),
    label("ask", "수츠케버의 지적을 3장의 말로", 1470, 430, size=44, color=GRAY),
    word("smart", "= 똑똑하다 ?", 1470, 560, size=90, color=RED),
], {"cue": {"less": "'덜", "ask": "수츠케버의", "smart": "똑똑한"}, "hook_cue": "smart"}, trans="dissolve")

# ================================================================== 189 자판 ↔ 냉장고: 전혀 다른 일
put(189, [
    phone(0, text_s="오늘 저녁 메뉴는", chips=(("김치찌개", 0.9), ("치킨", 1.1), ("뭐야", 1.3)), x=560, y=410, w=320, typeT=0.1,
          pick=[0, "guess"], size=34, **{"in": "none"}),
    label(0.3, "다음 낱말 맞히기", 560, 760, size=48, color=LIGHT),
    dicon("fridge", "oa_fridge", 1360, 430, s=2.0, draw=1.2),
    label("fridge", "열어 보고 정하기", 1360, 760, size=48, color=REDL),
    I("text", "diff", s="≠", x=960, y=450, size=200, font="serif", color=GOLD, enter="fade"),
], {"cue": {"guess": "맞히는", "fridge": "냉장고를", "diff": "전혀"}}, trans="dissolve")

# ================================================================== 190 두 번째 벽 = 전기 (상원 2025 청문회장)
put(190, [
    cine(0, 640, 410, 1060, 596, clip="sen25_room", zoom=(1.0, 1.0), feather=0.16),
    label("senate", "샘 올트먼 증언 · 2025.5.8 미국 상원 상무위원회", 640, 760, size=42, color=CAP),
    label(0.2, "두 번째 벽", 1500, 300, size=56, color=GRAYL),
    word(0.3, "전기", 1500, 450, size=150, color=GOLD),
    src(0, "미국 상원 상무위원회 (2025.5.8)"),
], {"cue": {"senate": "상원에서"}, "mus": "signal", "hero": True, "amb": ("room", 0.12)}, trans="dissolve")

# ================================================================== 191 지능의 비용 → 에너지의 비용
put(191, [
    space(0, seed=67, drift=4, a=0.85),
    orb(0.2, x=960, y=640, r=70),
    label(0.1, "“…will converge to the cost of energy”", 960, 120, size=40, color=GRAYL),
    word(0.1, "전자는 전자일 뿐", 960, 230, size=66, color=LIGHT),
    label("int", "결국 지능의 비용은", 960, 340, size=56, color=LIGHT),
    word("en", "에너지의 비용으로", 960, 450, size=96, color=GOLD),
    label("en", "S. Hrg. 119-143 · 2025.5.8", 960, 800, size=40, color=GRAYL, dt=0.6),
], {"cue": {"int": "지능의", "en": "*에너지의"}, "hook_cue": "en"}, trans="dissolve")

# ================================================================== 192 지능의 양이 에너지의 양에 묶임
put(192, [
    space(0, seed=71, drift=3, a=0.6),
    dicon(0, "oa_bolt", 540, 420, s=2.0, draw=1.0),
    word(0.2, "에너지", 540, 720, size=76, color=GOLD),
    dicon(0, "oa_head", 1380, 420, s=1.9, draw=1.0),
    word(0.2, "지능", 1380, 720, size=76, color=LIGHT),
    flow("tie", 690, 420, 1220, 420, n=60, speed=0.4, bend=0.08, w=30),
    label("mean", "묶여 있다", 960, 560, size=54, color=GRAYL),
], {"cue": {"tie": "묶이게", "mean": "뜻입니다."}}, trans="dissolve")

# ================================================================== 193 칩만이 아니라 발전기·전력망까지 (NASA 밤 불빛)
put(193, [
    cine(0, 960, 430, 1800, 860, clip="nasa_us", zoom=(1.0, 1.0), feather=0.1, grade="saturate(0.9) brightness(1.0) contrast(1.1)"),
    label("grid", "2026.11 · 전력망 계획", 1560, 140, size=46, color=LIGHT, z=6),
    word("gen", "칩만이 아니라 발전기 · 전력망까지", 960, 720, size=64, color=LIGHT, z=6),
    src(0, NASA),
], {"cue": {"gen": "발전기와", "grid": "고민하는"}, "amb": ("machine", 0.08)}, trans="dissolve")

# ================================================================== 194 미 에너지부: 4.4% → 많게는 12%
put(194, [
    label(0, "미 에너지부·로렌스버클리연구소 보고서 · 2024.12", 820, 110, size=46, color=GRAY),
    label(0.2, "미국 전기 중 데이터센터 몫", 540, 290, size=48, color=INK),
    line(0, [[300, 720], [1340, 720]], width=3),
    I("bar", "y23", x=560, y=720, w=220, h=150, color=NAVY, label="2023", val="4.4%", vs=72),
    I("bar", "hi", x=1080, y=720, w=220, h=409, color=RED, label="2028 (많게는)", val="12%", vs=84),
    I("arrow", "y28", x=700, y=520, to=[930, 380], bend=-0.2, color=RED, width=6),
    I("icon", 0.4, name="oa_pylon", x=1590, y=500, s=1.4),
    label("grid", "우리 모두의 전력망", 1590, 270, size=50, color=RED),
    src(0, "미 에너지부·로렌스버클리연구소 (2024.12)"),
], {"cue": {"y23": "2023년", "y28": "2028년이면", "hi": "12%까지", "grid": "전력망과"}}, trans="dissolve")

# ================================================================== 195 세 번째 벽 = 크기의 그늘 (커다란 모델과 작은 사람들)
put(195, [
    space(0, seed=73, drift=3, a=0.7),
    orb(0, x=1360, y=430, r=120, color="#d0655b"),
    label(0.2, "모델", 1360, 760, size=46, color=GRAYL),
    I("people", 0.3, x=560, y=640, n=5, cols=5, gap=110, ps=0.6, step=0.1),
    label(0.1, "세 번째 벽", 760, 110, size=52, color=GRAYL),
    word("shade", "크기의 그늘", 760, 240, size=104, color=LIGHT),
    label("hard", "다루기도 어려워질 수 있다", 560, 790, size=52, color=REDL),
], {"cue": {"shade": "그늘입니다.", "hard": "다루기도"}, "hook_cue": "shade", "mus": "winter"}, trans="dissolve")

# ================================================================== 196 앞에서 본 두 장면 (보안 사고 · 아스트라 출시 보류)
put(196, [
    label(0.2, "앞에서 본 두 장면", 960, 140, size=52, color=GRAYL),
    dicon(0, "warn", 560, 370, s=1.1, draw=0.9),
    word(0.3, "여름의 보안 사고", 560, 560, size=64, color=LIGHT),
    label(0.4, "2026.7 · 허깅페이스", 560, 660, size=44, color=GRAYL),
    dicon("astra", "calendar", 1360, 370, s=1.1, draw=0.9),
    word("astra", "GPT-6.1 아스트라", 1360, 560, size=64, color=LIGHT),
    label("cancel", "출시 보류 · 2026.9.28 보도", 1360, 660, size=48, color=REDL),
], {"cue": {"astra": "GPT-6.1", "cancel": "출시"}}, trans="dissolve")

# ================================================================== 197 상원 2023 '잘못되면 상당히 잘못될 수 있다'
put(197, [
    cine(0, 600, 420, 860, 540, img="st_sen23_altman2", zoom=(1.25, 1.31), fx=0.65, fy=0.4, feather=0.16),
    label(0.4, "샘 올트먼 · 2023.5.16 미국 상원 법사위원회", 600, 740, size=42, color=CAP),
    label(0.3, "“it can go quite wrong”", 1450, 270, size=40, color=GRAYL),
    word(0.3, "이 기술이 잘못되면", 1450, 390, size=64, color=LIGHT),
    word("wrong", "상당히 잘못될 수 있다", 1450, 510, size=64, color=REDL),
    src(0, "미국 상원 법사위원회 (2023.5.16)"),
], {"cue": {"wrong": "상당히"}, "amb": ("room", 0.12)}, trans="dissolve")

# ================================================================== 198 크기 앞의 벽 세 개
put(198, [
    word(0.1, "크기 앞의 벽 세 개", 960, 140, size=80, color=LIGHT),
    dpath("text", [[[460, 300], [460, 600]]], draw=0.6, width=10, color=REDL),
    label("text", "① 바닥나는 글", 460, 670, size=54, color=LIGHT),
    dpath("power", [[[960, 300], [960, 600]]], draw=0.6, width=10, color=REDL),
    label("power", "② 끝없이 필요한 전기", 960, 670, size=54, color=LIGHT),
    dpath("hard", [[[1460, 300], [1460, 600]]], draw=0.6, width=10, color=REDL),
    label("hard", "③ 다루기 어려워질", 1460, 670, size=54, color=LIGHT),
    label("hard", "수 있는 힘", 1460, 740, size=54, color=LIGHT),
], {"cue": {"wall": "벽은", "text": "바닥나는", "power": "끝없이", "hard": "다루기"}, "hook_cue": "text"}, trans="dissolve")

# ================================================================== 199~200 갈림길 → 수츠케버 SSI (닫힌 상자)
put(199, [
    dpath(0, [[[960, 800], [960, 560]], [[960, 560], [560, 280]], [[960, 560], [1360, 280]]], draw=1.4, width=4),
    label(0.2, "더 크게", 560, 220, size=56, color=LIGHT),
    word("other", "다른 길", 1360, 210, size=84, color=REDL),
    label("short", "크기만으로는 모자라다", 520, 560, size=50, color=GRAYL, out="end"),
], {"cue": {"short": "모자라다고", "other": "다른"}, "mus": "breakthrough"}, group="e_fork", trans="dissolve")

put(200, [
    dpath(0.1, [[[1260, 460], [1460, 460], [1460, 660], [1260, 660], [1260, 460]]], draw=1.0, width=5, color=GOLD),
    word(0.6, "SSI", 1360, 585, size=80, color=LIGHT),
    I("text", "beyond", s="?", x=1530, y=430, size=90, font="serif", color=GOLD, enter="fade"),
    label(0.3, "수츠케버의 SSI · 2024.6 창업", 560, 620, size=48, color=LIGHT),
    word("known", "'연구의 시대' 회사", 560, 740, size=64, color=REDL),
], {"cue": {"known": "연구의", "beyond": "너머의"}}, group="e_fork")

# ================================================================== 201~202 르쿤: LLM 키우기만으로는 못 간다 → AMI 랩스
put(201, [
    cine(0, 520, 420, 600, 700, img="lecun", zoom=(1.4, 1.75), fx=0.21, fy=0.45, feather=0.18, grade="saturate(0.3) brightness(0.82) contrast(1.15)", leak=False),
    label(0.4, "얀 르쿤 (2026)", 520, 800, size=42, color=CAP),
    label(0.2, "“…by just scaling up LLMs”", 1340, 250, size=40, color=GRAYL),
    word("grow", "LLM을 키우기만 해서는", 1340, 390, size=64, color=LIGHT),
    word("reach", "사람 수준 AI에 못 닿는다", 1340, 510, size=64, color=REDL),
    label("said", "2025 팟캐스트 인터뷰", 1340, 630, size=44, color=GRAYL),
    src(0, "Photo: © European Union, 2026 — Nicolas Kovarik, CC BY 4.0"),
], {"cue": {"grow": "키우기만", "reach": "닿을", "said": "말해"}, "hook_cue": "reach", "hero": True}, trans="dissolve")

put(202, [
    label(0.1, "메타를 떠나", 560, 150, size=52, color=GRAYL),
    cine(0.2, 560, 430, 440, 440, img="lecun", zoom=(3.0, 3.2), fx=0.17, fy=0.36, feather=0.24, grade="saturate(0.3) brightness(0.82) contrast(1.15)", leak=False),
    label(0.5, "얀 르쿤", 560, 690, size=42, color=CAP),
    label("see", "세상을 보고 배우는 AI", 1350, 220, size=52, color=LIGHT),
    word("world", "월드 모델", 1350, 370, size=100, color=GOLD),
    word("ami", "AMI 랩스", 1350, 530, size=90, color=LIGHT),
    label("ami", "파리", 1350, 630, size=46, color=GRAYL, dt=0.3),
], {"cue": {"see": "세상을", "world": "월드", "ami": "AMI"}}, trans="dissolve")

# ================================================================== 204 유럽 최대 초기 투자 10억 3천만 달러 (파리 지도)
put(204, [
    I("map", 0, proj={"lon0": 17.0, "lat0": 49.5, "kx": 30}, grid=False, land="#2a2c31",
      hi=[{"iso": "FRA", "color": "#45412f", "t": 0.1}],
      pins=[{"lon": 2.35, "lat": 48.86, "t": 0.5, "label": "파리 · AMI 랩스", "dx": 0, "dy": -60, "size": 50}]),
    label(0.2, "2026.3", 1420, 180, size=56, color=GRAY),
    label("eu", "유럽에서 가장 큰 초기 투자", 1420, 320, size=54, color=NAVY),
    word("usd", "10억 3천만 달러", 1420, 470, size=96, color=RED),
    label("krw", "르쿤의 월드 모델 회사", 1420, 610, size=48, color=GRAY),
    src(0, "테크.eu (2026.3.10) · 지도: Natural Earth"),
], {"cue": {"eu": "유럽에서", "usd": "10억", "krw": "모았습니다."}}, trans="dissolve")

# ================================================================== 205~206 지니 3: 글로 쓴 세계를 걸어 다님 (선 그림)
put(205, [
    dpath(0, [[[300, 640], [520, 470], [700, 560], [900, 360], [1120, 560], [1340, 640]], [[300, 640], [1340, 640]],
              [[640, 640], [760, 590], [860, 550], [940, 520]]], draw=2.2, width=3),
    label(0.2, "“숲 사이 오솔길”", 820, 200, size=50, color=GOLD),
    I("text", "walk", s="●", x=700, y=622, size=30, font="sans", color=GOLD, enter="fade"),
    word("genie", "지니 3", 1620, 320, size=96, color=LIGHT),
    label("genie", "구글 딥마인드 · 2025.8.5", 1620, 440, size=42, color=GRAYL, dt=0.3),
], {"cue": {"walk": "걸어", "genie": "지니"}, "hook_cue": "genie"}, group="e_genie", trans="dissolve")

put(206, [
    label(0.1, "글로 적은 대로", 1620, 570, size=48, color=GRAYL),
    word("fps", "실시간으로", 1620, 670, size=70, color=REDL),
    label("roam", "그 안을 걸어 다님", 820, 760, size=46, color=REDL),
], {"cue": {"fps": "실시간으로", "roam": "돌아다닐"}}, group="e_genie")

# ================================================================== 207 월드 모델 = AGI 로 가는 디딤돌
put(207, [
    label(0, "“a key stepping stone on the path to AGI”", 960, 130, size=40, color=GRAYL),
    word(0.1, "AGI로 가는 핵심 디딤돌", 960, 250, size=78, color=LIGHT),
    dpath(0.2, [[[340, 560], [560, 548], [780, 566], [1000, 550], [1220, 566], [1460, 552], [1580, 560]],
                [[340, 670], [560, 658], [780, 676], [1000, 660], [1220, 676], [1460, 662], [1580, 670]]], draw=1.4, width=2.5, color="#a9bccb"),
    I("circle", "step", x=480, y=614, rx=62, ry=22, color=LIGHT, width=3),
    I("circle", "step", dt=0.25, x=740, y=614, rx=62, ry=22, color=LIGHT, width=3),
    I("circle", "step", dt=0.5, x=1000, y=614, rx=62, ry=22, color=LIGHT, width=3),
    I("circle", "step", dt=0.75, x=1260, y=614, rx=62, ry=22, color=LIGHT, width=3),
    dpath("agi", [[[1460, 614], [1460, 470]], [[1460, 470], [1560, 495], [1460, 520]]], draw=0.8, width=4, color=GOLD),
    word("agi", "AGI", 1640, 500, size=64, color=GOLD),
    label(0.4, "월드 모델", 360, 760, size=46, color=LIGHT),
    src(0, "구글 딥마인드 블로그 (2025.8.5)"),
], {"cue": {"agi": "AGI로", "step": "디딤돌이라고"}}, trans="dissolve")

# ================================================================== 208 하사비스: 스케일링 최대로 + 돌파구 한두 개
put(208, [
    cine(0, 640, 430, 840, 560, img="no10", zoom=(1.1, 1.9), fx=0.26, fy=0.31, kb=2.0, feather=0.16),
    I("circle", 2.0, x=635, y=400, rx=110, ry=140, color=REDL, width=5),
    label(0.4, "2023.5 영국 총리 관저", 640, 760, size=40, color=CAP),
    label(2.2, "데미스 하사비스 · 구글 딥마인드 CEO", 1500, 200, size=46, color=GRAYL),
    word("max", "스케일링 → 최대로", 1500, 380, size=66, color=LIGHT),
    word("break", "+ 큰 돌파구 한두 개", 1500, 520, size=66, color=REDL),
    src(0, "Photo: Simon Walker / No 10 Downing Street, CC BY 2.0 · 보도: 비즈니스 인사이더 (2025.12)"),
], {"cue": {"max": "스케일링은", "break": "돌파구가"}, "hero": True}, trans="dissolve")

# ================================================================== 209 크기가 전부인가, 일부인가
put(209, [
    I("circle", 0, x=640, y=470, rx=250, ry=250, color=LIGHT, width=3),
    label(0.3, "전부", 640, 790, size=50, color=LIGHT),
    dpath("part", [[[640, 470], [640, 220]], [[640, 470], [867, 576]]], draw=0.8, width=5, color=REDL),
    label("part", "크기", 735, 360, size=56, color=GOLD),
    label("part", "새 아이디어?", 520, 600, size=46, color=GRAYL, dt=0.4),
    label("none", "누구도 크기를 버리자고 하지 않는다", 1390, 230, size=50, color=GRAYL),
    label("cut", "갈리는 것은", 1390, 380, size=54, color=LIGHT),
    word("all", "전부인가", 1390, 510, size=96, color=LIGHT),
    word("part", "일부인가", 1390, 650, size=96, color=REDL),
], {"cue": {"none": "누구도", "cut": "갈리는", "all": "*전부*인가,", "part": "*일부*인가입니다."}, "hook_cue": "all"}, trans="dissolve")

# ================================================================== 210 오픈AI 도 다른 길: 2028.3 진짜 자동 AI 연구자
put(210, [
    word(0.1, "오픈AI도 다른 길", 960, 130, size=74, color=LIGHT),
    label("goal", "2028.3 목표", 960, 230, size=48, color=GRAYL),
    word("auto", "진짜 자동 AI 연구자", 960, 330, size=64, color=GOLD),
    dicon(0.2, "computer", 520, 540, s=1.5, draw=1.0),
    label("ai", "AI가 AI 연구를", 520, 800, size=50, color=LIGHT),
    flow("self", 720, 540, 1130, 540, n=50, speed=0.45, bend=0.0, w=24),
    label("fast", "더 빨리", 920, 480, size=48, color=REDL),
    dicon("hope", "lightbulb", 1320, 530, s=1.2, draw=1.0),
    label("wall", "벽을 넘을 아이디어", 1320, 760, size=50, color=REDL),
], {"cue": {"goal": "2028년", "auto": "자동", "ai": "AI가", "self": "대신하면", "wall": "벽을", "fast": "빨리", "hope": "기대로"}},
    trans="dissolve")

# ================================================================== 211 돈이 가는 곳 = 아직 크기 → 다시 10배 → 텍사스 애빌린 (위성 타임랩스)
put(211, [
    stairs(0, [["1칸", "×10", 0], ["2칸", "×100", 0.2], ["3칸", "×1,000", "next"]], x=880, y=640, s=1.35, enter="none"),
    label(0.3, "1장의 10배 계단", 560, 180, size=50, color=GRAYL),
    label("money", "돈이 가는 곳 — 아직 크기", 1500, 230, size=50, color=LIGHT),
    word("next", "다시 10배", 1500, 360, size=100, color=REDL),
    cine("tex", 960, 430, 1800, 860, clip="s2_late", zoom=(1.0, 1.0), feather=0.08, grade=SATG, z=4),
    label("tex", "텍사스 애빌린 · 2025.9 → 2026.10", 1380, 130, size=48, color=LIGHT, dt=0.8, z=6),
    src("tex", SAT),
], {"cue": {"money": "돈이", "next": "다음", "tex": "애빌린에서"}, "hook": True, "hook_cue": "next", "amb": ("wind", 0.12)},
    trans="dissolve")

# ================================================================== 215 그래픽카드 두 장 → 1.2GW 들판 → 2025 가을 1,868조 원
put(215, [
    dicon(0.1, "oa_gpu", 420, 330, s=1.0, draw=0.7),
    dicon(0.3, "oa_gpu", 420, 490, s=1.0, draw=0.7),
    label(0.2, "그래픽카드 두 장 · 2012", 450, 660, size=46, color=LIGHT),
    I("arrow", "gw", x=640, y=430, to=[720, 430], color=REDL, width=6),
    cine("gw", 940, 420, 420, 360, img="s2_after", feather=0.16, grade=SATG),
    label("gw", "1.2GW 들판", 940, 640, size=42, color=CAP, dt=0.4),
    I("arrow", "won", x=1170, y=430, to=[1250, 430], color=REDL, width=6),
    num("won", 1868, 1540, 440, size=118, color=GOLD, suf="조 원", v0=0, roll=0.9),
    label("won", "2025년 가을의 약속", 1540, 560, size=50, color=LIGHT, dt=0.6),
], {"cue": {"gw": "1.2기가와트의", "won": "1,868조"}}, trans="dissolve")

# ================================================================== 216 크기 · 전기 · 믿음 (첫머리 낱말 셋 다시)
put(216, [
    dicon("size", "oa_chip", 480, 290, s=1.0, draw=0.8),
    word("size", "크기", 480, 500, size=110, color=LIGHT),
    label("line", "직선을 만들고", 480, 620, size=46, color=GRAYL),
    dicon("elec", "oa_bolt", 960, 290, s=1.15, draw=0.8),
    word("elec", "전기", 960, 500, size=110, color=LIGHT),
    label("price", "값을 정하고", 960, 620, size=46, color=GRAYL),
    label("big", "'클수록 똑똑해진다'", 1440, 150, size=46, color=REDL),
    dicon("faith", "oa_head", 1440, 290, s=0.95, draw=0.8),
    word("faith", "믿음", 1440, 500, size=110, color=GOLD),
    I("underline", "faith", dt=0.4, x=1440, y=545, w=250, color=YEL, width=12),
    label("pay", "계속 치를지 정한다", 1440, 620, size=46, color=REDL),
], {"cue": {"size": "크기는", "line": "직선을", "elec": "전기는", "price": "값을", "big": "'클수록", "faith": "믿음이", "pay": "치를지"},
    "hook_cue": "size"}, trans="dissolve")

# ================================================================== 217 열린 질문 (참여 유도·A/B 선택지 없음)
put(217, [
    space(0, seed=79, drift=4, a=0.9),
    word(0, "사람 수준의 AI에 먼저 닿는 쪽은", 960, 180, size=70, color=LIGHT),
    orb(0.3, x=960, y=430, r=46),
    I("text", 0.4, s="?", x=960, y=450, size=110, font="serif", color="#ffffff", enter="fade"),
    dicon("a", "oa_dc", 560, 430, s=1.0, draw=0.9),
    word("a", "다음 10배의 들판", 560, 620, size=64, color=LIGHT),
    label("or", "아니면", 960, 620, size=50, color=GRAYL),
    dicon("b", "lightbulb", 1360, 430, s=1.1, draw=0.9),
    word("b", "새 아이디어", 1360, 620, size=72, color=GOLD),
    label("b", "아직 아무도 모르는", 1360, 720, size=44, color=GRAYL, dt=0.3),
], {"cue": {"first": "먼저", "a": "다음", "or": "아니면", "b": "새"}, "mus": "stop", "hook_cue": "a"}, trans="dissolve")

# ================================================================== 218~219 첫 화면으로: 2024.1 빈 들판 → 자판 커서 → 2026 위성
put(218, [
    cine(0, 960, 430, 1900, 870, clip="s2_all", zoom=(1.0, 1.0), feather=0.08, grade=SATG, rate=0.05),
    label(0.4, "2024.1 · 텍사스 애빌린", 1450, 150, size=50, color=LIGHT, out="end", z=6),
    word("bush", "덤불과 흙길뿐", 1450, 290, size=76, color=LIGHT, out="end", z=6),
    src(0, SAT),
], {"cue": {"bush": "덤불과"}, "mus": "wonder", "amb": ("wind", 0.14)}, group="e_end", trans="dissolve")

put(219, [
    phone(0, text_s="오늘 저녁 메뉴는", chips=(), x=960, y=440, w=300, typeT=0.1, size=32, z=6, **{"in": "pop"}),
    cine("land", 960, 430, 1900, 870, clip="s2_all", zoom=(1.0, 1.0), feather=0.08, grade=SATG, rate=3.0, z=2),
    label("land", "2026.10 · 건물 8동", 1450, 150, size=50, color=LIGHT, dt=2.6, z=7, plate="rgba(0,0,0,0.55)"),
    word("unknown", "다음은?", 1480, 600, size=120, color=GOLD, z=7, plate="rgba(0,0,0,0.6)"),
    src(0, SAT),
], {"cue": {"land": "바꿨습니다.", "unknown": "모릅니다."}}, group="e_end")

# ================================================================== 220 다음 편 예고
put(220, [
    space(0, seed=83, drift=5),
    label(0, "다음 편", 960, 190, size=60, color=GRAYL),
    label(0.3, "젠슨 황의 가속 컴퓨팅에서 시작된", 960, 330, size=56, color=LIGHT),
    word(0.8, "엔비디아의 AI 전략, CUDA", 960, 460, size=90, color=GOLD),
    dicon("chip", "oa_chip", 960, 660, s=1.2, draw=1.0),
], {"cue": {"chip": "칩,"}}, trans="black")

_WANT = sorted((set(range(162, 221)) - {170, 203, 212, 213, 214}) | {300, 301, 302, 311})
assert sorted(VIS) == _WANT, (sorted(set(_WANT) - set(VIS)), sorted(set(VIS) - set(_WANT)))
