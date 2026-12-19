"""오픈AI 편 — 구간 B(k 37~84 + 304·309, 2장 '믿음의 시작' + 3장 '크기의 법칙')를 어두운 판 v2(세 가지 섞기)로 다시 그림.

v2 (2026-11-10 사용자 선택 '셋 다 섞기'):
- 우주·추상(개념·장 표지): space · net · orb · flow  — 37·38·43·47·57·58·65·80·82·84 (+ 빛 흐름 39·48·70·83)
- 영화 같은 실사(인물·문서): cine — 37·41·42·45·49·53·62·76
- 분필빛 선 그림(설명): dicon · dpath (그려짐) + 그래프·기술 그림
사실·숫자·이름·출처 글·cue·음악(mus)·사람 표시(hero)는 v1(옛 _oa_vis_b.py 에서 옮긴 판) 그대로.
"""
from ._kit import I
from ._oa import V, knobs, num, phone
from ._nx import cine, dicon, dpath, flow, net, orb, space
from ._oa_vis_b import DEC, R2, R3, R4, cxy, loglin
from ._items import label, line, src, word
from ._oa_vis_mj import JUR

LIGHT, GOLD, REDL, GRAYL = "#f3efe6", "#e8c75a", "#d0655b", "#a7a296"   # 어두운 판 위 글 색 (미색·금색·낮은 빨강·회색)
CHALK = "#e9e2cf"                                                        # 분필빛 선
BAR = "#8fa6b8"                                                          # 막대 (차분한 푸른 회색)

VIS = {}


def put(k, items, kw=None, **vk):
    VIS[k] = {"vis": V(items, **vk), "kw": kw or {}}


def drect(t, cx, cy, w, h, color=CHALK, width=3, draw=1.0, **kw):
    """선 상자가 그려짐."""
    x0, y0, x1, y1 = cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2
    return dpath(t, [[[x0, y0], [x1, y0], [x1, y1], [x0, y1], [x0, y0]]], draw=draw, width=width, color=color, **kw)


def darrow(t, x0, y0, x1, y1, color=GRAYL, width=4, draw=0.7, head=22, **kw):
    """화살표가 그려짐 (몸통 + 머리)."""
    import math
    a = math.atan2(y1 - y0, x1 - x0)
    hx1, hy1 = x1 - head * math.cos(a - 0.45), y1 - head * math.sin(a - 0.45)
    hx2, hy2 = x1 - head * math.cos(a + 0.45), y1 - head * math.sin(a + 0.45)
    return dpath(t, [[[x0, y0], [x1, y1]], [[hx1, hy1], [x1, y1], [hx2, hy2]]], draw=draw, width=width, color=color, **kw)


# ==================================================================== 2장 · 믿음의 시작
# 37 — 장 표지(우주, 2.4초) → 2009년의 올트먼(실사) + '새 사장'
put(37, [
    space(0, seed=31, drift=4, out=2.4),
    label(0.1, "2장", 960, 330, size=64, color=GRAYL, out=2.4),
    word(0.3, "믿음의 시작", 960, 470, size=120, color="#ffffff", out=2.4),
    cine(2.4, 620, 420, 540, 640, img="altman09", zoom=(1.0, 1.07)),
    label(2.8, "2009년의 샘 올트먼", 620, 790, size=42, color=GRAYL),
    label("yc", "Y콤비네이터 · 폴 그레이엄", 1380, 300, size=50, color=GRAYL),
    word("pres", "새 사장, 샘 올트먼", 1380, 420, size=76, color=LIGHT),
    label("pres", "“Sam Altman for President” · 2014.2.21", 1380, 520, size=38, color=GRAYL, dt=0.5),
    src(2.4, "Photo: Phil Glockner, CC BY 2.0"),
], {"cue": {"yc": "Y콤비네이터를", "pres": "새"}}, trans="black")

# 38 — 사람처럼 생각하는 기계(AGI = 빛나는 핵, 우주) → 블로그: 인류 존속의 가장 큰 위협
put(38, [
    space(0, seed=38, drift=5),
    orb(0.2, x=520, y=330, r=85),
    label("man", "사람처럼 생각하는 기계", 520, 540, size=50, color=LIGHT),
    word("agi", "AGI", 520, 650, size=120, color=GOLD),
    label("agi", "범용 인공지능", 520, 745, size=44, color=GRAYL, dt=0.3),
    label("blog", "샘 올트먼 블로그 '기계 지능'", 1390, 230, size=46, color=GRAYL),
    word("blog", "인류 존속의", 1390, 350, size=70, color=LIGHT, dt=0.2),
    word("threat", "가장 큰 위협", 1390, 460, size=96, color=REDL),
    I("underline", "threat", dt=0.6, x=1390, y=510, w=600, color=GOLD, width=10),
    label("threat", "“probably the greatest threat to", 1390, 590, size=36, color=GRAYL, dt=0.9),
    label("threat", "the continued existence of humanity”", 1390, 640, size=36, color=GRAYL, dt=0.9),
], {"cue": {"man": "사람처럼", "agi": "*AGI*로", "blog": "블로그에는", "threat": "위협일"}}, trans="dissolve")

# 39 — 2015.12.11 문을 연 오픈AI: 분필빛 문이 그려지고, 열린 문에서 빛 알갱이가 흘러나옴
put(39, [
    word(0.1, "2015.12.11", 960, 200, size=90, color=LIGHT),
    label(0.3, "오픈AI 블로그 · Introducing OpenAI", 960, 290, size=46, color=GRAYL),
    drect(0.2, 760, 590, 220, 330, width=4, draw=1.0),
    dpath("open", [[[650, 425], [560, 465], [560, 715], [650, 755]]], draw=0.7, width=5, color=GOLD),
    flow("open", 770, 590, 1150, 590, n=50, speed=0.3, bend=0.06, w=60),
    label("chang", "창립 글은 이렇게 시작한다", 1430, 590, size=50, color=LIGHT),
], {"cue": {"open": "문을", "chang": "창립"}}, trans="slide")

# 40 — 창립 글: 비영리 · 재정적 이익에 얽매이지 않고 · 인류 전체에 이롭게 (글이 곧 실물)
put(40, [
    word(0.1, "비영리 연구 회사", 960, 220, size=84, color=LIGHT),
    word("fin", "재정적 이익에 얽매이지 않고,", 960, 410, size=68, color=LIGHT),
    I("underline", "fin", dt=0.9, x=960, y=455, w=900, color=GOLD, width=10),
    word("res", "인류 전체에 가장 이로운 방향으로", 960, 545, size=60, color=LIGHT),
    label("res", "“unconstrained by a need to generate financial return”", 960, 660, size=36, color=GRAYL, dt=0.6),
    label(0.4, "오픈AI 창립 글 · 2015.12.11", 960, 740, size=42, color=GRAYL),
], {"cue": {"fin": "재정적", "res": "인류"}}, trans="dissolve")

# 41 — 공동 의장 올트먼·머스크(실사), 합쳐서 10억 달러 약속
put(41, [
    label(0, "공동 의장 — 올트먼 · 머스크", 600, 140, size=50, color=REDL),
    cine(0.2, 600, 450, 720, 540, img="musk", zoom=(3.3, 3.5), fx=0.555, fy=0.53, feather=0.18),
    label(0.6, "일론 머스크 · 2015.8 'AI 위험' 토론", 600, 760, size=40, color=GRAYL),
    num("bil", 10, 1400, 380, size=130, suf="억 달러", color=GOLD, v0=0, roll=0.8),
    label("bil", "합쳐서 약속", 1400, 480, size=50, color=GRAYL, dt=0.3),
    label("co", "머스크 · 올트먼 · 브록먼 · 호프먼 · 틸 등", 1400, 590, size=42, color=GRAYL),
    src(0.2, "Photo: Robbie Shade, CC BY 2.0"),
], {"cue": {"co": "머스크와", "bil": "10억"}}, trans="slide")

# 42 — 연구 책임 일리야 수츠케버 (2014 패널 사진 실사 + 동그라미)
put(42, [
    cine(0, 640, 430, 760, 560, img="sutskever", zoom=(1.0, 1.04), feather=0.15),
    I("circle", "ilya", x=716, y=505, rx=30, ry=38, color=REDL, width=5),
    label(0.4, "2014년 스탠퍼드 패널 · 당시 구글 브레인", 640, 780, size=40, color=GRAYL),
    label(0.3, "공동 창업자 · 연구 책임", 1460, 300, size=46, color=GRAYL),
    word("ilya", "일리야 수츠케버", 1460, 410, size=80, color=LIGHT),
    label("google", "당시 구글 브레인", 1460, 510, size=48, color=GRAYL),
    src(0, JUR),
], {"cue": {"ilya": "일리야", "google": "구글에"}}, trans="slide")

# 43 — 토론토 연구실의 세 사람 → 알렉스넷 (희미한 우주 위, 세 선이 한 낱말로 모여 그려짐)
put(43, [
    space(0, seed=43, drift=3, a=0.55),
    label(0.1, "토론토 대학교 연구실", 960, 170, size=50, color=GRAYL),
    I("text", "toronto", s="2012", x=960, y=250, size=44, font="serif", color=GOLD),
    I("circle", "hinton", x=480, y=320, rx=20, ry=20, color=CHALK, width=4),
    label("hinton", "제프리 힌턴 · 스승", 480, 400, size=46, color=LIGHT),
    I("circle", 0.2, x=960, y=320, rx=20, ry=20, color=CHALK, width=4),
    label(0.2, "일리야 수츠케버", 960, 400, size=46, color=LIGHT),
    I("circle", "alex", x=1440, y=320, rx=20, ry=20, color=CHALK, width=4),
    label("alex", "알렉스 크리제브스키 · 동료", 1440, 400, size=46, color=LIGHT),
    dpath("alexnet", [[[480, 440], [940, 590]], [[960, 440], [960, 590]], [[1440, 440], [980, 590]]], draw=0.9, width=3, color=CHALK),
    word("alexnet", "알렉스넷", 960, 680, size=110, color=GOLD, dt=0.5),
    label("alexnet", "2012 · 그보다 3년 전", 960, 770, size=44, color=GRAYL, dt=0.8),
], {"cue": {"toronto": "토론토", "hinton": "제프리", "alex": "알렉스", "alexnet": "알렉스넷을"}}, trans="dissolve")

# 44 — 사진 속 사물을 맞히는 신경망 · 이미지넷 대회(1,000가지): 사물 선 그림이 차례로 그려짐
_OBJ = ["apple", "house", "ship", "globe", "clock", "pizza"]
put(44, [
    *[dicon(round(0.1 + 0.18 * j, 2), nm, 380 + (j % 3) * 230, 300 + (j // 3) * 230, s=0.62, draw=0.7, color=CHALK) for j, nm in enumerate(_OBJ)],
    label("nn", "사진 속 사물을 맞히는 신경망", 610, 720, size=48, color=GRAYL),
    label("inet", "이미지넷 대회 · 2012", 1420, 260, size=50, color=GRAYL),
    num("k1000", 1000, 1420, 420, size=130, v0=6, suf="가지", color=GOLD, roll=0.8),
    label("k1000", "사진을 가려내는 대회", 1420, 530, size=48, color=GRAYL, dt=0.3),
], {"cue": {"nn": "신경망입니다.", "inet": "2012년,", "k1000": "1,000가지로"}}, trans="slide")

# 304 — 상위 5개 오답률 15.3% vs 2위 26.2% (막대 둘)
put(304, [
    label(0, "후보 5개 안에 정답이 없던 비율", 690, 190, size=50, color=GRAYL),
    label("miss", "낮을수록 좋음", 690, 255, size=44, color=GRAYL),
    I("bar", 0.3, x=520, y=740, w=190, h=180, color=REDL, label="알렉스넷", val="15.3%", vs=64, ls=50, lw=300),
    I("bar", "e26", x=860, y=740, w=190, h=308, color=GRAYL, label="2위 팀", val="26.2%", vs=64, ls=50, lw=300),
    I("circle", "p153", x=520, y=525, rx=165, ry=78, color=GOLD, width=5),
    word("ahead", "크게 앞섬", 1440, 380, size=96, color=GOLD),
    label("deep", "딥러닝 시대를 연 연구", 1440, 500, size=54, color=LIGHT),
    label(0.5, "알렉스넷 논문 · NIPS 2012", 1440, 600, size=40, color=GRAYL),
], {"cue": {"miss": "놓친", "p153": "15.3%", "e26": "2위", "ahead": "앞질렀고,", "deep": "딥러닝"}}, trans="dissolve")

# 45 — 장비(실사): 게임용 그래픽카드 두 장, 닷새에서 엿새
put(45, [
    cine(0, 640, 430, 880, 580, img="gtx580", zoom=(1.0, 1.08), fx=0.45, fy=0.5, feather=0.18),
    label(0.5, "GeForce GTX 580 · 게임용 그래픽카드", 640, 780, size=40, color=GRAYL),
    label("gpu", "게임용 그래픽카드", 1440, 260, size=50, color=GRAYL),
    word("few", "두 장", 1440, 400, size=130, color=GOLD),
    word("days", "닷새에서 엿새", 1440, 560, size=66, color=LIGHT),
    label("days", "학습", 1440, 650, size=46, color=GRAYL, dt=0.4),
    src(0, "Photo: Fritzchens Fritz, CC0 · 알렉스넷 논문 (NIPS 2012)"),
], {"cue": {"gpu": "게임용", "few": "*두", "days": "닷새에서"}}, trans="slide")

# 46 — 논문 문장: 더 빠른 그래픽카드 + 더 큰 데이터 → 기다리기만 해도 (선 그림이 차례로 그려짐)
put(46, [
    label(0.1, "알렉스넷 논문 · NIPS 2012", 960, 160, size=44, color=GRAYL),
    dicon(0.3, "oa_gpu", 600, 320, s=0.8, draw=0.8, color=CHALK),
    I("text", 0.8, s="+", x=820, y=340, size=80, font="serif", color=GRAYL),
    dicon(1.0, "oa_books", 1020, 320, s=0.75, draw=0.8, color=CHALK),
    darrow("res46", 1190, 320, 1330, 320, color=GRAYL, width=4),
    dicon("res46", "chart", 1450, 320, s=0.9, draw=0.8, color=GOLD),
    label("fast", "더 빠른 그래픽카드", 600, 440, size=42, color=GRAYL),
    label("data", "더 큰 데이터", 1020, 440, size=42, color=GRAYL),
    word("con", "기다리기만 해도", 960, 560, size=88, color=LIGHT),
    I("underline", "con", dt=0.7, x=960, y=605, w=640, color=GOLD, width=10),
    label("res46", "결과는 더 좋아진다", 960, 680, size=52, color=REDL, dt=0.2),
    label("con", "“simply by waiting for faster GPUs and bigger datasets”", 960, 770, size=34, color=GRAYL, dt=0.5),
], {"cue": {"fast": "빠른", "data": "데이터를", "con": "기다리기만", "res46": "결과는"}}, trans="dissolve")

# 47 — 2023년 3월 엔비디아 대담: '클수록 좋다는 아주 강한 믿음' (우주: 오른쪽 신경망이 층마다 커지며 자람)
put(47, [
    space(0, seed=47, drift=4, a=0.85),
    net(0.3, x=1450, y=430, w=560, h=500, layers=(2, 4, 6, 8), grow=5.0),
    label(0.1, "엔비디아 GTC 대담 · 2023.3.22", 640, 190, size=46, color=GRAYL),
    word(0.2, "젠슨 황 ↔ 일리야 수츠케버", 640, 330, size=62, color=LIGHT, out="str", odur=0.3),
    word("str", "클수록 좋다는", 640, 320, size=74, color=LIGHT),
    word("str", "아주 강한 믿음", 640, 410, size=74, color=LIGHT, dt=0.3),
    label("str", "“bigger is better”", 640, 495, size=40, color=GRAYL, dt=0.6),
    label("goal", "오픈AI의 목표 가운데 하나", 640, 600, size=48, color=GRAYL),
    word("big", "규모를 키우는 것", 640, 700, size=84, color=GOLD),
], {"cue": {"str": "클수록", "goal": "목표", "big": "*규모를"}, "hero": True}, trans="dissolve")

# 48 — 젠슨 황: 10년 사이 계산 약 100만 배 (그래픽카드 → 데이터센터로 빛 알갱이가 흘러감)
put(48, [
    label(0, "그 자리에서 · 젠슨 황 (엔비디아 CEO)", 960, 170, size=46, color=GRAYL),
    dicon(0.2, "oa_gpu", 420, 560, s=0.9, draw=0.8, color=CHALK),
    label(0.4, "2012", 420, 690, size=46, color=GRAYL),
    flow(0.6, 560, 560, 1300, 560, n=80, speed=0.35, bend=-0.12, w=30),
    dicon(0.9, "oa_dc", 1480, 560, s=1.4, draw=1.0, color=CHALK),
    label("ten48", "10년 뒤", 1480, 690, size=46, color=GRAYL),
    num("mil", 100, 960, 370, size=160, v0=1, suf="만 배", color=GOLD, roll=1.0),
], {"cue": {"ten48": "10년", "mil": "*100만"}}, trans="slide")

# 49 — 'AI and Compute' (2018.5) · 다리오 아모데이(실사 영상)와 대니 에르난데스
put(49, [
    word(0.1, "AI and Compute", 580, 330, size=84, color=LIGHT),
    label(0.3, "오픈AI 블로그 · 2018.5.16", 580, 430, size=46, color=GRAYL),
    label("num49", "계산이 얼마나 빨리 커져 왔나 — 숫자로", 580, 520, size=44, color=REDL),
    cine(0.5, 1400, 360, 700, 394, clip="sen23b_amodei", zoom=(1.0, 1.0), feather=0.16),
    label("dario", "다리오 아모데이 · 영상은 2023 상원", 1400, 590, size=40, color=GRAYL),
    word("danny", "대니 에르난데스", 1400, 680, size=58, color=LIGHT),
    src(0.5, "영상: 미국 상원 법사위 2023.7.25"),
], {"cue": {"num49": "숫자로", "dario": "다리오", "danny": "대니"}, "mus": "signal", "hero": True}, trans="slide")

# 50 — 2012~2018 가장 큰 AI 학습 계산: 3.4개월마다 2배, 30만 배+
put(50, [
    I("chart", 0.2, t2="x30", box=[300, 200, 1280, 740], data=[[2012, 1], [2018, 300_000]], xr=[2012, 2018.2], yr=[1, 2_000_000],
      log=True, color=REDL, width=7, xt=[[2012, "2012"], [2014, "2014"], [2016, "2016"], [2018, "2018"]],
      yt=[[1, "1"], [100, "100"], [10_000, "1만"], [1_000_000, "100만"]], ts=40, label="가장 큰 AI 학습 계산 (2012 = 1)"),
    label(0.4, "3.4개월마다 2배", 1580, 330, size=52, color=GRAYL),
    word("x30", "30만 배", 1580, 470, size=110, color=GOLD),
    label("grew", "6년 동안", 1580, 570, size=46, color=GRAYL),
    src(0, "오픈AI 'AI and Compute' (2018) 분석을 다시 그림"),
], {"cue": {"x30": "*30만", "grew": "커졌다는"}}, group="aic", trans="dissolve")

# 51 — 무어의 법칙보다 훨씬 가파름 (같은 그래프에 회색 선)
put(51, [
    I("chart", 0.2, t2=2.0, box=[300, 200, 1280, 740], data=[[2012, 1], [2018, 8]], xr=[2012, 2018.2], yr=[1, 2_000_000],
      log=True, color=GRAYL, width=5),
    label(0.8, "무어의 법칙 (2년마다 2배)", 880, 640, size=48, color=GRAYL),
    word("steep", "훨씬 가파르다", 1580, 700, size=72, color=REDL),
], {"cue": {"steep": "가파른"}}, group="aic")

# 52 — 문제는 돈: 가파른 계산 비용 ↔ 평평한 비영리 약속
put(52, [
    word(0.1, "문제는 돈", 540, 330, size=100, color=LIGHT),
    label("prom", "비영리 연구소가 받은 약속만으로는", 540, 450, size=46, color=GRAYL),
    label("follow", "그 속도를 따라갈 수 없다", 540, 530, size=54, color=REDL),
    I("chart", 0.3, t2=2.6, box=[1080, 220, 1720, 660], data=[[0, 1], [6, 300_000]], xr=[0, 6.2], yr=[1, 2_000_000], log=True,
      color=REDL, width=7, pencil=False),
    label(0.6, "계산 비용", 1400, 740, size=50, color=REDL),
    line("prom", [[1080, 640], [1720, 625]], color=GRAYL, width=4, dash=[14, 10]),
    label("prom", "약속된 돈", 1640, 600, size=40, color=GRAYL, dt=0.3),
], {"cue": {"prom": "약속만으로는", "follow": "따라갈"}, "mus": "winter"}, trans="slide")

# 53 — 2018.2 머스크 이사회 떠남 · 머스크 측: 첫 5년 4,400만 달러+ (소장 실물)
put(53, [
    cine(0, 560, 430, 560, 700, img="court2", zoom=(1.0, 1.05), fx=0.5, fy=0.3, feather=0.14, grade="saturate(0.5) brightness(0.92) contrast(1.1)"),
    label(0.4, "머스크 v. 올트먼 소장 (2024.8)", 560, 805, size=40, color=GRAYL),
    label(0.3, "2018.2 · 일론 머스크", 1400, 220, size=50, color=GRAYL),
    word("left", "이사회를 떠남", 1400, 330, size=80, color=LIGHT),
    num("m44", 4400, 1400, 500, size=110, suf="만 달러+", color=GOLD, v0=0, roll=0.9),
    label("m44", "첫 5년 동안 낸 돈", 1400, 600, size=46, color=GRAYL, dt=0.2),
    label("side", "머스크 측 주장 · 2024 소장", 1400, 680, size=42, color=GRAYL),
    src(0, "법원 기록: Musk v. Altman, N.D. Cal. 2024.8.5"),
], {"cue": {"left": "떠났습니다.", "side": "측은", "m44": "4,400만"}}, trans="slide")

# 54 — 2019.3 비영리 오픈AI 아래 '이익 상한' 회사 (선 상자 둘이 그려짐)
put(54, [
    drect(0, 960, 220, 520, 120, width=3, draw=0.8),
    word(0, "비영리 오픈AI", 960, 225, size=60, color=LIGHT),
    label(0.3, "2019.3", 1340, 160, size=48, color=GOLD),
    darrow(0.6, 960, 290, 960, 400, color=GRAYL, width=4),
    drect(1.0, 960, 480, 620, 140, color=REDL, width=3, draw=0.9),
    word(1.0, "이익 상한 회사", 960, 488, size=76, color=REDL),
    label("cap", "투자자의 이익에 한도를 둔 회사", 960, 610, size=48, color=GRAYL),
], {"cue": {"cap": "*이익"}, "mus": "breakthrough"}, group="struct", trans="slide")

# 55 — 넉 달 뒤 마이크로소프트 10억 달러 (같은 그림 오른쪽, 금빛 흐름이 회사로)
put(55, [
    label(0.1, "마이크로소프트 · 2019.7.22", 1560, 330, size=46, color=GRAYL),
    flow(0.4, 1440, 420, 1290, 475, n=40, speed=0.4, bend=0.1, w=16),
    word("bil10", "10억 달러", 1580, 500, size=84, color=GOLD),
    label("inv", "투자 발표 · 오픈AI 블로그", 1580, 600, size=42, color=GRAYL),
], {"cue": {"bil10": "*10억", "inv": "투자했습니다."}}, group="struct")

# 56 — GPT-2 (2019.2.14) 파라미터 15억 개 · 단계적 공개 (계단 선이 그려짐)
put(56, [
    label(0, "GPT-2 · 2019.2.14", 540, 220, size=50, color=GRAYL),
    num("p15", 15, 540, 400, size=140, suf="억 개", color=GOLD, v0=1, roll=0.8),
    label("p15", "파라미터", 540, 500, size=48, color=GRAYL, dt=0.2),
    label("hold", "처음엔 전체 공개 보류", 540, 610, size=50, color=REDL),
    word("step", "단계적 공개", 1430, 240, size=74, color=REDL),
    dpath(0.4, [[[1100, 700], [1260, 700], [1260, 590], [1420, 590], [1420, 480], [1580, 480], [1580, 370], [1740, 370]]],
          draw=2.4, width=4, color=CHALK),
    *[label("step", s, x, y, size=40, color=LIGHT if j < 3 else GOLD, dt=round(0.3 * j + 0.2, 2))
      for j, (s, x, y) in enumerate([("1단계", 1180, 670), ("2단계", 1340, 560), ("3단계", 1500, 450), ("전체 공개", 1660, 340)])],
], {"cue": {"p15": "15억", "hold": "공개하지", "step": "단계적으로"}}, trans="slide")

# 57 — 왜 계산에 돈을 모았을까 → 2020.1 논문 '키우면 얼마나 좋아지나' (우주: 금빛 흐름이 한 곳으로 모임)
put(57, [
    space(0, seed=57, drift=5, a=0.8),
    flow(0.3, 260, 520, 1660, 520, n=90, speed=0.28, bend=0.04, w=50),
    word(0.2, "왜 계산에 돈을 모았을까", 960, 280, size=80, color=LIGHT),
    I("underline", "mon", x=1120, y=325, w=300, color=GOLD, width=8),
    label("good", "키우면 얼마나 좋아지나", 960, 410, size=54, color=GOLD),
    word("paper", "Scaling Laws for Neural Language Models", 960, 620, size=52, color=LIGHT),
    label("jan", "arXiv · 2020.1", 960, 710, size=44, color=GRAYL),
], {"cue": {"mon": "돈을", "good": "키우면", "jan": "2020년", "paper": "논문입니다."}, "mus": "signal"}, trans="dissolve")

# ==================================================================== 3장 · 크기의 법칙
# 58 — 장 표지(우주, 2.2초) → 휴대폰 자판 '다음 낱말 추천'
put(58, [
    space(0, seed=58, drift=4, out=2.2),
    label(0.1, "3장", 960, 330, size=64, color=GRAYL, out=2.2),
    word(0.3, "크기의 법칙", 960, 470, size=120, color="#ffffff", out=2.2),
    phone(2.2, x=700, y=440, w=380, typeT="typ", chips=[["김치찌개", "c1"], ["치킨", "c2"], ["뭐야", "rec"]]),
    word("typ", "오늘 저녁 메뉴는,", 1380, 330, size=70, color=LIGHT),
    label("rec", "다음 낱말 추천", 1380, 450, size=54, color=GOLD),
], {"cue": {"typ": "오늘", "c1": "다음", "c2": "몇", "rec": "추천합니다."}}, trans="black")

# 59 — 언어 모델 = 다음 낱말 맞히기
put(59, [
    phone(0, x=600, y=440, w=380, typeT=-9, chips=[["김치찌개", -1], ["치킨", -1], ["뭐야", -1]], pick=[0, "next"], enter="none"),
    word("lm", "언어 모델", 1330, 330, size=96, color=LIGHT),
    label("lm", "= 다음 낱말 맞히기", 1330, 430, size=56, color=GOLD, dt=0.4),
    label("seen", "지금까지 나온 글 → 다음 낱말", 1330, 560, size=46, color=GRAYL),
], {"cue": {"lm": "언어", "seen": "지금까지", "next": "다음에"}}, trans="slide")

# 60 — 손실: 자판이 준 확률(예시)과 정답
put(60, [
    word(0, "오늘 저녁 메뉴는 ___", 560, 200, size=58, color=LIGHT),
    *[I("bar", round(0.3 + 0.2 * j, 2), x=330 + 230 * j, y=650, w=150, h=h, color=BAR, label=lab, val=v, vs=52, ls=46, lw=220, small=True)
      for j, (lab, v, h) in enumerate([("김치찌개", "60%", 360), ("치킨", "30%", 180), ("뭐야", "10%", 60)])],
    label(0.9, "자판이 준 확률 (예시)", 560, 770, size=46, color=GRAYL),
    label("ans", "← 정답", 700, 470, size=50, color=REDL),
    word("loss", "손실", 1420, 300, size=130, color=REDL),
    label("wrong", "정답에 준 확률 ↓ → 손실 ↑", 1420, 450, size=50, color=GRAYL),
    label("low", "손실 ↓ = 잘 맞힘", 1420, 550, size=56, color=GOLD),
], {"cue": {"loss": "*손실*이라는", "ans": "정답", "wrong": "낮게", "low": "낮을수록"}}, trans="slide")

# 309 — 예: 정답 '김치찌개'에 50%를 준 자판 A ↔ 1%를 준 자판 B
put(309, [
    label(0, "정답이 '김치찌개'일 때", 960, 190, size=56, color=LIGHT, out="sure", odur=0.3),
    label(0.2, "자판 A", 560, 300, size=52, color=LIGHT),
    I("bar", "half", x=450, y=760, w=160, h=250, color=BAR, label="김치찌개 확률", val="50%", vs=58, ls=44, lw=280),
    I("bar", "smallA", x=680, y=760, w=160, h=60, color=REDL, label="손실", val="작다", vs=58, ls=44, lw=200),
    label("hund", "자판 B", 1360, 300, size=52, color=LIGHT),
    I("bar", "hund", x=1250, y=760, w=160, h=8, color=BAR, label="김치찌개 확률", val="1%", vs=58, ls=44, lw=280),
    I("bar", "bigB", x=1480, y=760, w=160, h=290, color=REDL, label="손실", val="크다", vs=58, ls=44, lw=200),
    dpath(0, [[[960, 280], [960, 800]]], draw=0.8, width=2, color=GRAYL),
    word("sure", "손실 ↓ = 더 자신 있게 맞힘", 960, 180, size=60, color=GOLD),
], {"cue": {"half": "절반쯤", "smallA": "작고,", "hund": "100분의", "bigB": "큽니다.", "sure": "줄었다는"}}, trans="dissolve")

# 61 — 2020.1 카플란과 동료 아홉 명 (사람 열 명 선 그림이 차례로 그려짐, 첫째가 카플란)
_PX = [510 + 100 * j for j in range(10)]
put(61, [
    word(0, "Scaling Laws for Neural Language Models", 960, 210, size=54, color=LIGHT),
    label(0.2, "arXiv 2001.08361 · 2020.1.23 · 오픈AI", 960, 300, size=42, color=GRAYL),
    *[dicon(round(0.3 + 0.08 * j, 2), "person", x, 500, s=0.42, draw=0.5, color=CHALK) for j, x in enumerate(_PX)],
    I("circle", "kaplan", x=_PX[0], y=495, rx=52, ry=70, color=GOLD, width=5),
    label("kaplan", "재러드 카플란", _PX[0], 620, size=42, color=GOLD),
    label("ten", "+ 동료 아홉 명", 1010, 620, size=46, color=GRAYL),
    word("meas", "손실을 쟀다", 960, 740, size=70, color=REDL),
    {**src(0, "arXiv 2001.08361 (카플란 외, 오픈AI)"), "slot": "cr"},
], {"cue": {"kaplan": "재러드", "ten": "아홉", "meas": "꼼꼼하게"}}, group="kaplan", trans="slide")

# 62 — 마지막 저자 다리오 아모데이 (실사 얼굴, 훗날 앤트로픽 창업)
put(62, [
    I("circle", "dario", x=_PX[-1], y=495, rx=52, ry=70, color=REDL, width=5),
    cine("dario", 1650, 560, 300, 230, img="ceos23", zoom=(7.6, 7.8), fx=0.19, fy=0.29, feather=0.12),
    label("dario", "마지막 저자", _PX[-1], 410, size=40, color=REDL),
    label("dario", "다리오 아모데이 · 2023.5", 1650, 710, size=36, color=GRAYL, dt=0.3),
    label("anth", "훗날 앤트로픽 창업", 1620, 790, size=44, color=REDL),
    {**src(0, "Official White House Photo by Lawrence Jackson"), "slot": "cr"},
], {"cue": {"dario": "다리오", "anth": "앤트로픽을"}, "hero": True}, group="kaplan")

# 63 — 세 손잡이: 크기 · 글의 양 · 계산
put(63, [
    label(0, "세 손잡이", 960, 160, size=56, color=GRAYL),
    knobs(0, x=960, y=410, spin="turn", sc=1.35),
], {"cue": {"turn": "돌린"}}, group="knobs", trans="slide")

# 64 — 사람으로 치면: 머리 크기 · 읽은 책 · 공부 시간
put(64, [
    label("head", "머리 크기", 393, 790, size=56, color=GOLD),
    label("book", "읽은 책", 960, 790, size=56, color=GOLD),
    label("time", "공부 시간", 1527, 790, size=56, color=GOLD),
], {"cue": {"head": "머리의", "book": "읽은", "time": "공부한"}}, group="knobs")

# 65 — 파라미터 = 학습하며 조정되는 숫자 (우주: 빛나는 신경망 위로 숫자가 바뀜)
put(65, [
    space(0, seed=65, drift=4, a=0.6),
    net(0, x=640, y=440, w=640, h=480, layers=(3, 4, 4, 3), grow=1.4, seed=6),
    *[I("text", "adj", s=s, x=x, y=y, size=40, font="sans", color=GOLD, dt=round(0.35 * j, 2))
      for j, (s, x, y) in enumerate([("0.42", 470, 300), ("-1.3", 690, 520), ("0.07", 470, 640)])],
    word("cnt", "파라미터", 1450, 360, size=100, color=LIGHT),
    label("adj", "학습하며 조금씩 조정되는 숫자", 1450, 470, size=46, color=GRAYL),
    label("link", "≈ 머릿속 연결의 수", 1450, 560, size=52, color=GOLD),
], {"cue": {"cnt": "*파라미터*의", "adj": "조금씩", "link": "연결의"}}, trans="dissolve")

# 66 — 토큰 = 글을 읽는 단위 (낱말 조각에 선 상자가 그려짐)
_TK = [("오늘", 560), ("저녁", 830), ("메뉴", 1100), ("는", 1370)]
put(66, [
    word(0, "오늘 저녁 메뉴는", 960, 230, size=80, color=LIGHT),
    *[drect("unit", x, 450, 220, 110, color=CHALK, width=3, draw=0.5, dt=round(0.3 * j, 2)) for j, (_, x) in enumerate(_TK)],
    *[I("text", "unit", s=s, x=x, y=470, size=58, font="serif", color=LIGHT, dt=round(0.3 * j + 0.2, 2)) for j, (s, x) in enumerate(_TK)],
    I("span", "unit2", x=965, y=620, w=1060, label="토큰 4개", size=50),
    word("tok", "토큰 = 글을 읽는 단위", 960, 750, size=72, color=GOLD),
], {"cue": {"tok": "*토큰*으로", "unit": "낱말이나", "unit2": "단위입니다."}}, trans="slide")

# 67 — 결과는 단순: 세 손잡이 어느 것을 키워도 손실은 정해진 곡선을 따라 꾸준히 ↓
_PL = [[x, 4.0 * x ** -0.5] for x in (1, 2, 4, 8, 15, 25, 40, 60, 80, 100)]
put(67, [
    word(0.3, "놀라울 만큼 단순", 1050, 140, size=66, color=LIGHT),
    I("chart", 0, t2=2.6, box=[700, 250, 1400, 720], data=_PL, xr=[1, 100], yr=[0, 4.3], color=REDL, width=7, fill="rgba(208,101,91,0.10)",
      xt=[[1, "1"], [50, "50"], [100, "100"]], yt=[[1, "1"], [2, "2"], [4, "4"]], ts=40, label="손실 ↓   →   계산 (보통 눈금)"),
    *[dicon("three", "oa_knob", 300, 300 + 180 * j, s=0.7, draw=0.6, dt=round(0.3 * j, 2), color=CHALK) for j in range(3)],
    *[label("three", s, 450, 315 + 180 * j, size=48, color=GRAYL, dt=round(0.3 * j + 0.1, 2)) for j, s in enumerate(["크기", "글", "계산"])],
    label("curve", "정해진 곡선", 1660, 420, size=52, color=REDL),
    label("steady", "꾸준히 ↓", 1660, 520, size=56, color=GOLD),
], {"cue": {"three": "세", "curve": "정해진", "steady": "꾸준히"}, "mus": "signal"}, trans="slide")

# 68 — 10배 간격 눈금으로 그리면 곧은 직선
_B68 = [360, 200, 1360, 720]
put(68, [
    I("chart", 0, t2=1.4, box=_B68, data=[[0, 4.0], [7, 0.4]], color=REDL, width=8, fill="rgba(208,101,91,0.14)",
      label="손실 ↓   →   계산 (10배 눈금)", **DEC),
    I("chart", 0, t2=0.6, box=[1500, 260, 1780, 480], data=_PL, xr=[1, 100], yr=[0, 4.3], color=GRAYL, width=4, pencil=False,
      label="보통 눈금", out="gok", odur=0.4),
    I("arrow", 0.7, x=1490, y=560, to=[1380, 520], color=GRAYL, width=4, out="gok", odur=0.4),
    label(0.2, "10배 간격 눈금", 860, 805, size=46, color=GRAYL),
    I("span", "tick", x=round((cxy(_B68, [0, 7], [0.3, 5], 0, 1)[0] + cxy(_B68, [0, 7], [0.3, 5], 1, 1)[0]) / 2),
      y=690, w=round(cxy(_B68, [0, 7], [0.3, 5], 1, 1)[0] - cxy(_B68, [0, 7], [0.3, 5], 0, 1)[0]), label="×10", size=44),
    I("span", "nun", x=round((cxy(_B68, [0, 7], [0.3, 5], 1, 1)[0] + cxy(_B68, [0, 7], [0.3, 5], 2, 1)[0]) / 2),
      y=690, w=round(cxy(_B68, [0, 7], [0.3, 5], 2, 1)[0] - cxy(_B68, [0, 7], [0.3, 5], 1, 1)[0]), label="×10", size=44),
    word("line", "곧은 직선", 1050, 300, size=90, color=GOLD, out="end"),
], {"cue": {"tick": "10배", "nun": "눈금으로", "gok": "곡선은", "line": "*곧은"}}, group="curve2", trans="dissolve")

# 69 — 스케일링 법칙: 일곱 자릿수, 1,000만 배 넘는 범위
put(69, [
    word("law", "스케일링 법칙", 1640, 250, size=70, color=GOLD),
    I("line", "range", pts=[cxy(_B68, [0, 7], [0.3, 5], 0, 4.0), cxy(_B68, [0, 7], [0.3, 5], 7, 0.4)], color=GOLD, width=26, alpha=0.4),
    I("span", "x7", x=860, y=650, w=1000, label="×1,000만 (일곱 자릿수)", size=48),
    num("tm", 1000, 1640, 450, size=90, v0=1, suf="만 배+", color=REDL),
    label("x7", "카플란 외 2020 초록", 1640, 560, size=40, color=GRAYL, dt=0.4),
], {"cue": {"law": "*스케일링", "range": "직선은", "x7": "일곱", "tm": "1,000만"}}, group="curve2")

# 70 — 큰 모델일수록 같은 글에서 더 많이 배움 (같은 책에서 빛 알갱이가: 작은 머리엔 조금, 큰 머리엔 많이)
put(70, [
    dicon(0, "oa_head", 480, 380, s=1.1, draw=0.8, color=CHALK),
    dicon(0.2, "oa_head", 1000, 360, s=1.8, draw=0.9, color=CHALK),
    label(0.3, "작은 모델", 480, 180, size=48, color=GRAYL),
    label("big", "큰 모델", 1000, 120, size=52, color=GOLD),
    dicon(0.3, "oa_books", 480, 720, s=0.6, draw=0.6, color=CHALK),
    dicon(0.3, "oa_books", 1000, 720, s=0.6, draw=0.6, color=CHALK),
    flow("same", 480, 670, 480, 470, n=10, speed=0.35, bend=0.0, w=30),
    flow("big", 1000, 670, 1000, 480, n=60, speed=0.35, bend=0.0, w=70),
    label("same", "같은 양의 글", 740, 800, size=46, color=GRAYL),
    word("more", "더 많이 배운다", 1560, 450, size=76, color=GOLD),
], {"cue": {"big": "큰", "same": "같은", "more": "많이"}}, trans="slide")

# 71 — 왜 중요했을까: 결과를 미리 안다 (직선을 앞으로 이어 그림)
_B71 = [360, 300, 1360, 760]
put(71, [
    word(0, "왜 중요했을까?", 960, 170, size=72, color=LIGHT),
    I("chart", 0.2, t2=2.2, box=_B71, data=[[0, 4.0], [4.5, loglin(0, 4.0, 7, 0.4, 4.5)]], color=GOLD, width=8, **{**DEC, "xt": [], "yt": []}),
    line("pred", [cxy(_B71, [0, 7], [0.3, 5], 4.5, loglin(0, 4.0, 7, 0.4, 4.5)), cxy(_B71, [0, 7], [0.3, 5], 7, 0.4)],
         color=GOLD, width=5, dash=[18, 14]),
    I("circle", "pred", x=cxy(_B71, [0, 7], [0.3, 5], 7, 0.4)[0], y=cxy(_B71, [0, 7], [0.3, 5], 7, 0.4)[1], rx=26, ry=26, color=GOLD, width=5, dt=0.5),
    word("pred", "미리 안다", 1600, 330, size=76, color=GOLD, dt=0.3),
    label("cost", "얼마를 쓰면 얼마나 좋아질지", 1600, 440, size=44, color=GRAYL),
    label("calc", "계산할 수 있다", 1600, 520, size=52, color=LIGHT),
], {"cue": {"pred": "*미리", "cost": "얼마를", "calc": "계산할"}}, trans="dissolve")

# 72 — GPT-4: 계산 1/1,000 작은 모델들로 성능 일부를 예측
_M = [{"x": x, "y": loglin(0, 4.0, 7, 0.5, x), "t": round(0.3 + 0.25 * j, 2)} for j, x in enumerate((0.5, 1.2, 1.9, 2.6, 3.3))]
put(72, [
    I("chart", 0, t2=1.6, box=[300, 200, 1250, 740], data=[[0, 4.0], [7, 0.5]], color=BAR, width=6, fill="rgba(169,188,203,0.10)",
      marks=[*_M, {"x": 7, "y": 0.5, "t": "gpt4b", "label": "GPT-4", "size": 50, "dy": -70, "dx": -40}], **DEC),
    label("gpt4a", "GPT-4 기술 보고서 · 2023.3", 1560, 250, size=44, color=GRAYL),
    word("k1", "1/1,000", 1560, 420, size=110, color=GOLD),
    label("k1", "계산으로 예측", 1560, 520, size=50, color=LIGHT, dt=0.2),
    label("k1", "“no more than 1/1,000th the compute”", 1560, 600, size=32, color=GRAYL, dt=0.5),
    label("exact", "예측 = 실제", 1000, 340, size=52, color=GOLD, dt=0.3),
], {"cue": {"gpt4a": "GPT-4를", "k1": "1,000분의", "gpt4b": "GPT-4의", "exact": "정확히"}}, trans="slide")

# 73 — '클수록 좋다'의 결과는 계단처럼: GPT-1 1억 남짓 → GPT-2 15억 (약 13배)
put(73, [
    label(0, "파라미터 수 (모델 크기)", 400, 140, size=46, color=GRAYL),
    line(0.3, [[400, 700], [720, 700], [720, 260], [1060, 260]], color=REDL, width=5, dash=[18, 12]),
    I("bar", "g1", x=560, y=740, w=220, h=40, color=BAR, label="GPT-1 · 2018", val="1억 개 남짓", vs=50, ls=44, lw=320, small=True),
    I("bar", "g2", x=900, y=740, w=220, h=480, color=BAR, label="GPT-2 · 2019", val="15억 개", vs=54, ls=44, lw=320, small=True),
    label(0.2, "'클수록 좋다'는 믿음의 결과", 1460, 260, size=46, color=GRAYL),
    word("stair", "계단처럼 쌓였다", 1460, 380, size=80, color=LIGHT),
    word("g2", "약 13배", 1460, 560, size=90, color=GOLD, dt=1.0),
], {"cue": {"stair": "계단처럼", "g1": "GPT-1의", "g2": "GPT-2는"}, "mus": "breakthrough"}, trans="slide")

# 74 — 2020 GPT-3 1,750억 개, 이전 비슷한 모델보다 열 배나 큰
put(74, [
    I("bar", 0, x=440, y=760, w=200, h=8, color=BAR, label="GPT-1", val="1억", vs=44, ls=44, lw=240, small=True, enter="none"),
    I("bar", 0, x=700, y=760, w=200, h=10, color=BAR, label="GPT-2", val="15억", vs=44, ls=44, lw=240, small=True, enter="none"),
    I("bar", 0.3, x=1000, y=760, w=240, h=520, color=REDL, label="GPT-3 · 2020", ls=44, lw=340, small=True),
    num("g3", 1750, 1500, 330, size=110, v0=15, suf="억 개", color=GOLD),
    label("prev", "이전 비슷한 모델보다", 1500, 480, size=46, color=GRAYL),
    word("ten", "열 배나 큰", 1500, 590, size=86, color=LIGHT),
], {"cue": {"g3": "GPT-3는", "prev": "그때까지", "ten": "열"}}, trans="dissolve")

# 75 — 학습 계산으로 보면 GPT-1 → GPT-4 100만 배 넘게 (에포크 AI 추정)
put(75, [
    I("chart", 0, t2=2.0, box=[320, 200, 1250, 740], data=[[2018.4, 1], [2019.1, R2], [2020.4, R3], [2023.2, R4]],
      xr=[2018, 2023.6], yr=[0.5, 5_000_000], log=True, color=REDL, width=7, fill="rgba(208,101,91,0.14)",
      xt=[[2018, "2018"], [2020, "2020"], [2023, "2023"]], yt=[[1, "1"], [100, "100"], [10_000, "1만"], [1_000_000, "100만"]], ts=40,
      label="학습에 쓴 계산 (GPT-1 = 1)",
      marks=[{"x": 2018.4, "y": 1, "label": "GPT-1", "dy": -60, "size": 44}, {"x": 2019.1, "y": R2, "label": "GPT-2", "dy": -60, "size": 44},
             {"x": 2020.4, "y": R3, "label": "GPT-3", "dy": -60, "size": 44}, {"x": 2023.2, "y": R4, "label": "GPT-4", "dy": 60, "size": 44}]),
    label(0.2, "학습에 쓴 계산으로 보면", 1540, 260, size=46, color=GRAYL),
    word("mil", "100만 배 넘게", 1540, 400, size=80, color=GOLD),
    label("epoch", "에포크 AI 추정 · GPT-1 → GPT-4", 1540, 510, size=42, color=GRAYL),
    src(0, "데이터: Epoch AI (CC BY 4.0)"),
], {"cue": {"epoch": "에포크", "mil": "*100만"}}, trans="dissolve")

# 76 — GPT-4 한 번 학습에 1억 달러 넘게 (와이어드) · 올트먼(실사 영상)
put(76, [
    cine(0, 580, 400, 780, 440, clip="b_altman23", zoom=(1.0, 1.0), feather=0.16),
    label(0.3, "샘 올트먼 · 2023.5 상원", 580, 650, size=42, color=GRAYL),
    label(0.2, "GPT-4 한 번 학습", 1420, 230, size=48, color=GRAYL),
    num("cost", 1, 1420, 360, size=130, suf="억 달러+", color=GOLD),
    label("more", "“The process cost over $100 million.”", 1420, 480, size=36, color=GRAYL),
    label("more", "와이어드 · 2023.4.17", 1420, 540, size=38, color=GRAYL, dt=0.3),
    src(0, "영상: 미국 상원 법사위 2023.5.16"),
], {"cue": {"cost": "1억", "more": "들었습니다."}, "hero": True}, trans="slide")

# 77 — 2022 딥마인드(친칠라): 크기 ×2 이면 글도 ×2 (저울 선 그림이 그려짐)
put(77, [
    label("dm", "딥마인드 · 친칠라 논문 2022.3", 960, 170, size=46, color=GRAYL),
    dicon(0.2, "scale", 960, 470, s=2.0, draw=1.2, color=CHALK),
    word("size2", "크기 ×2", 560, 640, size=72, color=LIGHT),
    word("text2", "글 ×2", 1360, 640, size=72, color=REDL),
    label("fix", "셈법을 바로잡음", 1560, 320, size=48, color=GOLD),
], {"cue": {"dm": "딥마인드가", "fix": "바로잡았습니다.", "size2": "모델을", "text2": "읽힐"}, "mus": "signal"}, trans="slide")

# 78 — 같은 계산: 친칠라 700억 + 글 ×4  vs  고퍼 2,800억 (크기 ×4) → 친칠라 승
put(78, [
    label(0, "같은 계산", 960, 160, size=52, color=GRAYL),
    I("underline", "same78", x=960, y=195, w=240, color=GOLD, width=6),
    dicon(0.2, "oa_head", 540, 380, s=1.1, draw=0.8, color=CHALK),
    label(0.4, "친칠라 · 700억", 540, 560, size=50, color=LIGHT),
    *[dicon("four", "oa_books", 390 + 100 * j, 700, s=0.45, draw=0.4, dt=round(0.15 * j, 2), color=CHALK) for j in range(4)],
    label("four", "글 ×4", 540, 800, size=46, color=REDL, dt=0.6),
    dicon(0.3, "oa_head", 1340, 360, s=1.8, draw=0.9, color=GRAYL),
    label(0.5, "고퍼 · 2,800억", 1340, 600, size=50, color=GRAYL),
    dicon(0.6, "oa_books", 1340, 720, s=0.45, draw=0.4, color=GRAYL),
    label("big78", "크기 ×4", 1640, 220, size=46, color=GRAYL),
    word("beat", "← 이겼다", 940, 420, size=64, color=GOLD),
], {"cue": {"same78": "같은", "big78": "2,800억", "four": "네", "beat": "고퍼를"}}, trans="dissolve")

# 79 — 크기만이 아니라 읽을 글의 양도 함께 (손잡이 하나에 동그라미) · 뒤에서 다시
put(79, [
    knobs(0, x=960, y=400, sc=1.3),
    I("circle", "text", x=960, y=440, rx=230, ry=280, color=GOLD, width=5),
    label("later", "기억해 두기 — 뒤에서 다시", 1560, 790, size=46, color=REDL),
], {"cue": {"text": "*글의", "later": "뒤에서"}}, trans="slide")

# 80 — 직선이 보여 준 것은 '덜 틀린다' · 덜 틀림 = 똑똑함? 여기서부터가 믿음 (우주: 믿음의 자리는 어둠 속 빛)
put(80, [
    space(0, seed=80, drift=4, a=0.75),
    I("chart", 0, t2=1.4, box=[240, 260, 700, 640], data=[[0, 4.0], [7, 0.4]], color=REDL, width=6, **{**DEC, "xt": [], "yt": []}),
    label("less", "덜 틀린다 (손실 ↓)", 470, 720, size=48, color=REDL),
    orb("belief", x=1300, y=450, r=46),
    word("smart", "덜 틀림 = 똑똑함 ?", 1300, 300, size=76, color=LIGHT),
    label("belief", "여기서부터가 믿음", 1300, 560, size=56, color=GOLD),
    label("log", "올트먼의 로그 문장", 1300, 650, size=46, color=GRAYL),
    word("biz", "사업의 언어", 1300, 740, size=72, color=REDL),
], {"cue": {"less": "'덜", "smart": "똑똑해지는", "belief": "믿음이고,", "log": "로그", "biz": "사업의"}}, trans="dissolve")

# 81 — 렉스 프리드먼 팟캐스트(2024.3): 계산 능력은 미래의 화폐, 가장 귀한 자원
put(81, [
    label(0, "렉스 프리드먼 팟캐스트 #419 · 2024.3.18", 960, 170, size=46, color=GRAYL),
    dicon(0.3, "person", 520, 440, s=1.3, draw=0.9, color=CHALK),
    label(0.4, "샘 올트먼 출연", 520, 640, size=46, color=GRAYL),
    word("cur", "미래의 화폐", 1240, 360, size=110, color=GOLD),
    label("cur", "“the currency of the future”", 1240, 470, size=38, color=GRAYL, dt=0.4),
    word("rare", "가장 귀한 자원", 1240, 610, size=70, color=REDL),
    label("maybe", "될지도 모른다", 1240, 710, size=46, color=GRAYL),
    src(0, "렉스 프리드먼 팟캐스트 #419 (2024.3.18)"),
], {"cue": {"cur": "*미래의", "rare": "귀한", "maybe": "될지도"}}, trans="slide")

# 82 — 아직 아무도 답하지 못한 질문: 이 직선은 어디까지? (우주 속으로 점선이 이어지고 물음표)
_B82 = [300, 220, 1300, 640]
_A82, _Z82 = cxy(_B82, [0, 7], [0.3, 5], 0, 4.0), cxy(_B82, [0, 7], [0.3, 5], 7, 0.5)
_E82 = [_Z82[0] + 300, round(_Z82[1] + 300 * (_Z82[1] - _A82[1]) / (_Z82[0] - _A82[0]), 1)]
put(82, [
    space(0, seed=82, drift=6),
    I("chart", 0, t2=1.6, box=_B82, data=[[0, 4.0], [7, 0.5]], color=GOLD, width=7, fill="rgba(225,200,112,0.10)", **{**DEC, "xt": [], "yt": []}),
    word(0.4, "아직 아무도 답하지 못한 질문", 1200, 260, size=60, color=LIGHT),
    line(1.6, [_Z82, _E82], color=GOLD, width=5, dash=[16, 14]),
    I("text", 2.2, s="?", x=1700, y=560, size=200, font="serif", color=GOLD, enter="fade"),
    word("where", "이 직선은 어디까지?", 1250, 770, size=66, color=GOLD),
], {"cue": {"where": "어디까지"}, "mus": "winter"}, trans="black")

# 83 — 사람 평생 약 10억 낱말 vs GPT-3 3,000억 토큰 (약 300배) — 책 더미 사이로 빛 알갱이
put(83, [
    label("said", "수츠케버의 말", 430, 180, size=48, color=GRAYL),
    dicon(0, "oa_head", 430, 410, s=1.2, draw=0.8, color=CHALK),
    dicon(0.3, "oa_books", 430, 620, s=0.5, draw=0.5, color=CHALK),
    label("bil83", "사람 평생 약 10억 낱말", 430, 740, size=48, color=LIGHT),
    *[dicon(round(0.3 + 0.12 * j, 2), "oa_books", 1270 + (j % 3) * 200, 640 - (j // 3) * 140, s=0.7, draw=0.4, color=CHALK) for j in range(9)],
    label("g3", "GPT-3 · 3,000억 토큰", 1470, 770, size=48, color=REDL),
    flow("x300", 650, 600, 1100, 540, n=70, speed=0.4, bend=0.1, w=40),
    word("x300", "300배", 870, 420, size=110, color=GOLD),
], {"cue": {"said": "말한", "bil83": "10억", "g3": "GPT-3가", "x300": "300배입니다."}}, trans="slide")

# 84 — 그렇게 읽고도 사람처럼 배우지 못함 (≠) · 끝에서 다시 (희미한 우주)
put(84, [
    space(0, seed=84, drift=3, a=0.5),
    dicon(0, "oa_head", 560, 400, s=1.6, draw=0.9, color=CHALK),
    dicon(0.2, "oa_books", 560, 660, s=0.5, draw=0.5, color=CHALK),
    I("text", "diff", s="≠", x=960, y=440, size=180, font="serif", color=REDL, enter="fade"),
    dicon(0, "oa_robot", 1360, 400, s=1.8, draw=1.0, color=CHALK),
    *[dicon(round(0.2 + 0.1 * j, 2), "oa_books", 1250 + (j % 3) * 110, 700 - (j // 3) * 70, s=0.4, draw=0.4, color=CHALK) for j in range(6)],
    label("learn", "사람처럼 배우지 못한다", 1360, 160, size=46, color=GRAYL),
    label("end", "이 차이는 끝에서 다시", 960, 790, size=50, color=GOLD),
], {"cue": {"learn": "배우지", "diff": "차이는", "end": "끝에서"}}, trans="dissolve")

assert sorted(VIS) == list(range(37, 85)) + [304, 309], sorted(set(range(37, 85)) - set(VIS))
