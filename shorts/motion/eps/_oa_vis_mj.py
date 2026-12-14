"""오픈AI 편 — 미주일기 화면 문법 (2026-11-10 사용자 지적 뒤 다시 그림). 레퍼런스 분석 docs/레퍼런스_미주일기_분석.md 4장.

규칙 (이 파일의 모든 비트)
- 바탕은 종이 한 장(#e1ddd3) 또는 어두운 판(인물·큰 낱말·장 표지). 코르크·칠판·책상·테이프 쪽지·스티커·도장 없음.
- 한 화면에 큰 덩어리 2개 안팎: 개념 그림(선 그림·인화 사진) 하나 + 낱말 하나(굵은 명조, 남색/버건디). 설명은 자막이 맡음.
- 이름표·날짜는 작은 손글씨(회색·남색), 출처는 오른쪽 아래 작게.
- 사진은 흰 테두리 인화(테이프 없음), 천천히 다가감. 좌우 두 칸은 비교(전 · 후)에만.
- 카메라는 서 있음(엔진 mijoo 모드). 2~3초마다 그림이 스스로 하나씩 움직임(그려짐·나타남·밑줄).
좌표: 패널 1920×880 기준(화면에서는 100px 아래, 자막은 화면 y 1003).
"""
from ._kit import I
from ._oa import GRAY, INK, NAVY, RED, YEL, V, num, phone, text
from ._oa_nx import cine, const, dicon, dpath, flow, gate, ground, hang, mline, morph, net, orb, plane, qmark, rain, space, trace
from ._oa_nx import phone as nphone, scale, tower

LINE = "#44413d"          # 선 그림 회색
PAPERW = "#ecebe6"        # 어두운 판 위 글(종이색)
SAT = "Contains modified Copernicus Sentinel data 2024–2026"
WH = "영상: The White House (2025.1.21)"
JUR = "Photo: Steve Jurvetson, CC BY 2.0"
SEN25 = "영상: 미국 상원 상무위원회 (2025.5.8)"
NAIP = "항공사진: USDA NAIP 2022 (퍼블릭 도메인)"
ORNL = "Photo: Oak Ridge National Laboratory, CC BY 2.0"
ILYA = {"zoom": [2.3, 2.4], "fx": 0.61, "fy": 0.64}      # 2014 스탠퍼드 패널 사진에서 수츠케버(오른쪽 둘째)


def word(t, s, x, y, size=110, color=NAVY, **kw):
    """핵심 낱말 하나: 굵은 명조, 왼쪽에서 오른쪽으로 써짐."""
    return I("text", t, s=s, x=x, y=y, size=size, font="serif", color=color, enter="wipe", w=int(size * 0.95 * len(s)) + 40, **kw)


def label(t, s, x, y, size=46, color=GRAY, **kw):
    """손글씨 이름표·날짜. 어두운 판에서는 1.2배 (레퍼런스는 글자 높이가 화면의 3.5~5%)."""
    return I("text", t, s=s, x=x, y=y, size=round(size * 1.2) if size < 56 else size, font="hand", color=color, **kw)


def prt(t, img, x, y, w, h, cap=None, rot=0.0, **kw):
    """인화 사진: 흰 테두리 + 그림자, 테이프 없음, 천천히 다가감."""
    return I("photo", t, img=img, x=x, y=y, w=w, h=h, rot=rot, tape=False, zoom=kw.pop("zoom", [1.0, 1.05]),
             **({"caption": cap} if cap else {}), **kw)


def line(t, pts, color=LINE, width=4, **kw):
    return I("line", t, pts=pts, color=color, width=width, **kw)


def src(t, s, **kw):
    return I("text", t, s=s, x=1830, y=860, size=24, font="sans", color=GRAY, align="right", depth=0, z=8, **kw)


VIS = {}


def put(k, items, kw=None, **vk):
    VIS[k] = {"vis": V(items, **vk), "kw": kw or {}}


LIGHT = "#f3efe6"          # 어두운 판 위 미색 글 (엔진이 종이색으로 오인하지 않는 색)
GOLDT = "#e8c75a"

# ===== 우주(오프닝·개념) · 실사(사건) · 선 그림(설명)을 섞음 — 2026-11-10 사용자 선택

# 0 — 오프닝(우주): 깊은 우주에서 금빛 숫자가 떠오르고, 아래로 빈 들판 → 건물 8동 실사가 어둠에서 드러남
put(0, [
    space(0, seed=7, drift=5),
    num(0, 667, 960, 150, size=118, color=GOLDT, suf="조 원", v0=0, roll=1.4),
    label("sg", "'스타게이트' · 4년 동안", 960, 235, size=46, color="#d0655b"),
    cine(0.6, 600, 560, 640, 400, img="s2_before", feather=0.16, grade="saturate(0.85) brightness(1.08) contrast(1.08)"),
    label(1.2, "2024.1 · 텍사스 애빌린", 600, 790, size=42, color="#bdb6a6"),
    cine(1.4, 1320, 560, 640, 400, img="s2_after", feather=0.16, grade="saturate(0.85) brightness(1.08) contrast(1.08)"),
    label(2.0, "2026.10 · 같은 자리", 1320, 790, size=42, color="#bdb6a6"),
    src(0, SAT),
], {"cue": {"sg": "스타게이트"}}, trans="black")

# 3 — 믿음(우주·추상): 빛나는 신경망 위에 그 믿음 한 줄
put(3, [
    space(0, seed=11, drift=4, a=0.8),
    net(0, x=960, y=420, w=1200, h=520, layers=(3, 6, 8, 6, 3), grow=2.2),
    label(0.4, "한 가지 믿음", 960, 150, size=56, color=LIGHT),
    word("big", "클수록 똑똑해진다", 960, 700, size=112, color="#ffffff"),
    I("underline", "big", dt=0.6, x=960, y=742, w=900, color=YEL, width=10),
], {"cue": {"big": "*클수록"}}, trans="dissolve")

# 4 — 그 믿음에 선을 긋는 사람(실사): 영화 같은 사진, 얼굴에 동그라미, 믿음 문장에 붉은 줄
put(4, [
    cine(0, 640, 430, 820, 620, img="sutskever", zoom=(2.2, 2.35), fx=0.61, fy=0.6, feather=0.2),
    I("circle", 0.8, x=625, y=445, rx=56, ry=68, color="#d0655b", width=5),
    label(1.0, "일리야 수츠케버 · 오픈AI 공동 창업자 (2014년 사진)", 640, 790, size=40, color="#bdb6a6"),
    word(0.4, "클수록 똑똑해진다", 1440, 400, size=70, color=LIGHT),
    dpath("cut", [[[1150, 400], [1730, 400]]], draw=0.6, width=6, color="#d0655b"),
    label("cut", "선을 긋다", 1440, 500, size=54, color="#d0655b"),
    src(0, JUR),
], {"cue": {"cut": "선을"}}, trans="dissolve")

# 5 — 규모의 시대 → 연구의 시대(선 그림): 분필빛 선이 그려지고 두 시대가 놓임
put(5, [
    dpath(0, [[[300, 470], [1620, 470]]], draw=1.2, width=3),
    word(0.3, "규모의 시대", 640, 400, size=74, color="#8e8a82"),
    dpath("res", [[[860, 470], [1080, 470]], [[1050, 450], [1080, 470], [1050, 490]]], draw=0.7, width=5, color="#d0655b"),
    word("res", "연구의 시대", 1290, 400, size=88, color=LIGHT),
    label("big", "다만, 아주 큰 컴퓨터와 함께", 1290, 560, size=50, color=GOLDT),
    dicon("big", "computer", 1290, 700, s=0.55, draw=1.0),
    label(0.3, "수츠케버 · 2025.11 인터뷰", 640, 560, size=42, color="#a7a296"),
], {"cue": {"res": "연구의", "big": "아주"}}, trans="dissolve")

# 6 — 질문(선 그림): 자판 하나 ↔ 원자로 한 기
put(6, [
    phone(0, chips=(("김치찌개", "nx"), ("치킨", "nx"), ("뭐야", "nx")), x=620, y=440, w=420, typeT="m"),
    label("guess", "다음 낱말 하나", 620, 790, size=48, color=LIGHT),
    dicon("nuc", "oa_s_tower", 1330, 440, s=1.0, draw=1.4),
    label("nuc", "대형 원자로 한 기 남짓의 전기", 1330, 790, size=48, color=LIGHT),
    I("text", "q", s="?", x=975, y=470, size=170, font="serif", color=GOLDT, enter="fade"),
], {"cue": {"m": "오늘", "guess": "다음에", "nx": "낱말", "hit": "맞히는", "nuc": "원자로", "q": "필요할까요?"}}, trans="dissolve")

# 7 — 크기 · 전기 · 믿음(선 그림): 세 선 그림이 차례로 그려짐
put(7, [
    dicon("a", "oa_chip", 520, 300, s=1.0, draw=0.8),
    word("a", "크기", 520, 520, size=110, color=LIGHT),
    dicon("b", "oa_bolt", 960, 300, s=1.15, draw=0.8),
    word("b", "전기", 960, 520, size=110, color=LIGHT),
    dicon("c", "oa_head", 1400, 300, s=0.95, draw=0.8),
    word("c", "믿음", 1400, 520, size=110, color=GOLDT),
], {"cue": {"a": "*크기*와", "b": "*전기*,", "c": "*믿음*에"}}, trans="dissolve")

# 8 — 두 질문(우주): 깊은 우주 가운데 빛나는 핵, 그 위에 질문
put(8, [
    space(0, seed=19, drift=5),
    orb(0, x=960, y=470, r=110),
    word(0.2, "왜 땅과 전기에", 960, 210, size=74, color=LIGHT),
    word("won", "수백조 원을?", 960, 320, size=92, color=GOLDT),
    label("bel", "그리고 그 믿음은 정말 맞을까", 960, 760, size=52, color=LIGHT),
], {"cue": {"won": "수백조", "bel": "믿음은"}}, trans="dissolve")

# 10 — 1장 표지(우주, 2.6초) → 백악관(실사)
put(10, [
    space(0, seed=23, drift=4),
    label(0.1, "1장", 960, 330, size=64, color="#a7a296", out=2.6),
    word(0.3, "기가와트의 약속", 960, 470, size=120, color="#ffffff", out=2.6),
    cine(2.6, 960, 420, 1280, 720, img="st_wh_walkin", feather=0.2),
    label(3.2, "백악관 루스벨트룸 · 2025.1.21", 960, 810, size=42, color="#bdb6a6"),
    src(2.6, WH),
], {"cue": {}}, trans="black")

# 11 — 세 사람(실사 영상): 얼굴에 붉은 동그라미가 하나씩, 오른쪽에 이름
put(11, [
    cine(0, 960, 420, 1300, 733, clip="wh_group", zoom=(1.0, 1.0), feather=0.12),
    I("shade", 0, side="top", a=0.55, span=0.3),
    I("circle", "a", x=1433, y=237, rx=69, ry=83, color="#d0655b", width=5),
    dpath("a", [[[1600, 128], [1470, 160]]], draw=0.3, width=2.5, color=LIGHT),
    label("a", "샘 올트먼 · 오픈AI", 1660, 100, size=44, color=LIGHT),
    I("circle", "s", x=1149, y=249, rx=69, ry=83, color="#d0655b", width=5),
    dpath("s", [[[1100, 128], [1140, 162]]], draw=0.3, width=2.5, color=LIGHT),
    label("s", "손정의 · 소프트뱅크", 1080, 100, size=44, color=LIGHT),
    I("circle", "e", x=895, y=221, rx=69, ry=83, color="#d0655b", width=5),
    dpath("e", [[[620, 128], [858, 146]]], draw=0.4, width=2.5, color=LIGHT),
    label("e", "래리 엘리슨 · 오라클", 470, 100, size=44, color=LIGHT),
    src(0, WH),
], {"cue": {"a": "올트먼,", "s": "손정의", "e": "엘리슨입니다."}}, trans="cut")

# 12 — 5,000억 달러(선 그림 + 빛 흐름): 돈(소프트뱅크)에서 운영(오픈AI)으로 금빛 알갱이가 흐름
put(12, [
    num("usd", 5000, 960, 260, size=130, color=GOLDT, suf="억 달러", v0=0, roll=1.0),
    label(0.2, "4년 · 미국 AI 데이터센터", 960, 130, size=46, color="#a7a296"),
    word("m", "돈 — 소프트뱅크", 560, 560, size=62, color=LIGHT),
    flow("o", 780, 560, 1140, 560, n=60, speed=0.4, bend=0.12),
    word("o", "운영 — 오픈AI", 1360, 560, size=62, color="#d0655b"),
], {"cue": {"usd": "*5,000억", "m": "돈은", "o": "운영은"}}, trans="dissolve")

# 1 — 첫 기지 애빌린(실사): 2024년 초의 들판이 크게, 오른쪽에 낱말 하나
put(1, [
    cine(0, 640, 430, 900, 760, img="s2_before", zoom=(1.0, 1.1), feather=0.18, grade="saturate(0.85) brightness(1.08) contrast(1.08)"),
    word("tx", "텍사스 애빌린", 1430, 260, size=74, color=LIGHT),
    label("bush", "2024년 초 · 덤불과 흙길", 1430, 360, size=48, color="#a7a296"),
    num("gw", 1.2, 1430, 520, size=130, color=GOLDT, dec=1, suf="GW", v0=0, roll=0.8),
    label("eight", "건물 여덟 동", 1430, 640, size=54, color=LIGHT),
    src(0, SAT),
], {"cue": {"tx": "텍사스", "bush": "덤불과", "gw": "*1.2기가와트*,", "eight": "여덟"}}, trans="dissolve")

# 2 — 올트먼 상원 2025(실사 영상) + 인용 낱말
put(2, [
    cine(0, 660, 430, 1040, 600, clip="sen25_abilene", zoom=(1.0, 1.0), feather=0.16),
    label(0.6, "샘 올트먼 · 2025.5 미국 상원", 660, 790, size=44, color="#bdb6a6"),
    word("q", "세계에서 가장 큰", 1500, 380, size=62, color=LIGHT),
    word("q", "AI 훈련 시설", 1500, 470, size=76, color=GOLDT, dt=0.4),
    label("q", "“the biggest AI training facility”", 1500, 580, size=34, color="#a7a296", dt=0.8),
    src(0, SEN25),
], {"cue": {"q": "*세계에서"}}, trans="dissolve")

# 14 — 날짜 두 개(선 그림): 분필빛 선 위 두 눈금
put(14, [
    dpath(0, [[[300, 470], [1620, 470]]], draw=1.0, width=3),
    I("text", 0.4, s="●", x=560, y=478, size=36, font="sans", color=LIGHT),
    word("d1", "2024.5.31", 560, 400, size=66, color=LIGHT),
    label("d1", "땅 고르기 시작", 560, 560, size=50, color="#a7a296"),
    dpath("d2", [[[700, 470], [1220, 470]], [[1190, 450], [1220, 470], [1190, 490]]], draw=0.9, width=5, color="#d0655b"),
    I("text", "d2", s="●", x=1360, y=478, size=36, font="sans", color="#d0655b"),
    word("d2", "2025.9.26", 1360, 400, size=66, color=GOLDT),
    label("d2", "첫 건물 완전 가동", 1360, 560, size=50, color="#a7a296"),
    label("d2", "1년 4개월", 960, 640, size=46, color="#a7a296", dt=0.6),
], {"cue": {"d1": "2024년", "d2": "이듬해"}}, trans="dissolve")


# =====================================================================================================
# 2차(영상미 풍부함, 2026-11-10): 장면마다 그 이야기만을 위한 은유 그림 + 변하는 움직임. 아래가 위의 같은 k 를 덮어씀.
# =====================================================================================================

# 0 — 밤의 빈 들판, '스타게이트'에서 금빛 문이 그려지고, '쏟겠다고'에서 하늘의 금빛 알갱이가 문으로 쏟아짐
put(0, [
    space(0, seed=7, drift=3, a=0.7, n=300),
    ground(0, hy=560, speed=0.05),
    num(0, 667, 960, 130, size=110, color=GOLDT, suf="조 원", v0=0, roll=1.6),
    gate(0.3, 960, 650, w=300, h=430, draw=3.6, comet=True, racks=True),
    label("sg", "스타게이트", 960, 712, size=46, color="#bdb6a6", dt=0.3),
    rain("pour", 960, 600, w=320, top=470, n=160, speed=0.5),
    label("pour", "4년 동안", 1290, 420, size=46, color="#d0655b"),
], {"cue": {"sg": "스타게이트", "pour": "쏟겠다고"}}, trans="black")

# 3 — 그 돈은 실 한 가닥에 매달려 있다: 빛 덩어리가 실에 매달려 흔들리고, 실 꼭대기에 '믿음'
put(3, [
    space(0, seed=7, drift=3, a=0.6, n=300),
    ground(0, hy=560, speed=0.05, a=0.6),
    hang(0, 760, 40, length=360, r=100, body="gate"),
    label(0.3, "믿음", 760, 22, size=40, color=GOLDT),
    *[x for i, (y, s) in enumerate(((100, "2018 · GPT-1"), (160, "2019 · GPT-2"), (220, "2020 · GPT-3")))
      for x in (dpath("oa", [[[742, y], [778, y]]], draw=0.25, width=3, color=GOLDT, dt=i * 0.45),
                label("oa", s, 600, y + 12, size=36, color="#cfc6b2", dt=i * 0.45))],   # 오래 자라 온 믿음: 실에 해마다 눈금
    label(0.6, "667조 원", 760, 560, size=40, color="#bdb6a6"),
    word("big", "클수록", 1380, 330, size=96, color=LIGHT),
    word("big", "똑똑해진다", 1380, 450, size=96, color=GOLDT, dt=0.35),
    label("oa", "오픈AI 안에서 오래 자라 온 믿음", 1380, 560, size=40, color="#a7a296"),
], {"cue": {"big": "*클수록", "oa": "오픈AI"}}, trans="zoom", zoomAt=[960, 525])

# 4 — 그 실에 선을 긋는 사람: 왼쪽 영화 같은 사진(수츠케버), 오른쪽 매달린 빛 — '선을'에서 붉은 선이 실을 긋고 덩어리가 떨림
put(4, [
    space(0, seed=7, drift=3, a=0.5, n=260),
    cine(0, 560, 430, 760, 600, img="sutskever", zoom=(2.2, 2.35), fx=0.61, fy=0.6, feather=0.22),
    I("circle", 0.8, x=545, y=445, rx=56, ry=68, color="#d0655b", width=5),
    label(1.0, "일리야 수츠케버 · 공동 창업자 (2014년 사진)", 560, 790, size=38, color="#bdb6a6"),
    hang(0, 1380, 40, length=420, r=70, cut="cut"),
    label(0.3, "클수록 똑똑해진다", 1380, 22, size=40, color=GOLDT),
    label("cut", "선을 긋다", 1560, 300, size=50, color="#d0655b"),
    src(0, JUR),
], {"cue": {"cut": "선을"}}, trans="dissolve")

# 5 — 길 위의 두 시대: 원근 들판의 길, 지나온 표지 '규모의 시대'(가깝고 흐림) → 지평선의 '연구의 시대'(빛남), 지평선에 큰 컴퓨터 실루엣
put(5, [
    space(0, seed=13, drift=3, a=0.6, n=280),
    ground(0, hy=430, speed=0.12),
    dpath(0.2, [[[960, 430], [700, 880]], [[960, 430], [1220, 880]]], draw=1.0, width=2, color="#8e8a82"),
    word(0.3, "규모의 시대", 440, 700, size=80, color="#6f6c66"),
    label(0.5, "2020~2025", 440, 790, size=38, color="#6f6c66"),
    dicon("big", "computer", 960, 330, s=0.9, draw=1.6, color="#bdb6a6"),
    word("res", "연구의 시대", 960, 175, size=84, color=GOLDT),
    label("big", "다만, 아주 큰 컴퓨터와 함께", 1450, 330, size=46, color=LIGHT),
    label(0.6, "수츠케버 · 2025.11 인터뷰", 1450, 790, size=38, color="#a7a296"),
], {"cue": {"res": "연구의", "big": "아주"}}, trans="dissolve")

# 6 — 크기의 대비: 작은 자판(다음 낱말 하나) ← 전선을 타고 흐르는 빛 ← 거대한 냉각탑(대형 원자로 한 기)
put(6, [
    nphone(0, 520, 430, chips=(("김치찌개", "nx"), ("치킨", "nx"), ("뭐야", "nx")), pick=(1, "hit"), typeT="m", w=400),
    label("guess", "다음 낱말 하나", 520, 800, size=44, color=LIGHT),
    dicon("nuc", "oa_s_tower", 1420, 400, s=1.35, draw=1.8, color="#cfc9bb"),
    flow("nuc", 1280, 520, 760, 470, n=70, speed=0.28, bend=-0.12, dt=1.2),
    label("nuc", "대형 원자로 한 기 남짓의 전기", 1420, 760, size=44, color=LIGHT, dt=0.6),
    I("text", "q", s="?", x=1010, y=300, size=150, font="serif", color=GOLDT, enter="fade"),
], {"cue": {"m": "오늘", "guess": "다음에", "nx": "낱말", "hit": "맞히는", "nuc": "원자로", "q": "필요할까요?"}}, trans="dissolve")

# 8 — 두 질문: 별이 하나씩 켜지며 물음표 별자리가 됨
put(8, [
    cine(0, 960, 440, 1920, 880, clip="nasa_us", zoom=(1.0, 2.0), fx=0.30, fy=0.24, feather=0.05, kb=6.6, leak=False,
         grade="brightness(1.35) contrast(1.2) saturate(1.1)"),
    I("shade", 0, side="left", a=0.55, span=0.45),
    word(0.2, "왜 땅과 전기에", 500, 330, size=74, color=LIGHT),
    word("won", "수백조 원을?", 500, 450, size=92, color=GOLDT),
    const("bel", 1440, 610, qmark(2.0), draw=1.8),
    label("bel", "그리고 그 믿음은 정말 맞을까", 500, 600, size=48, color=LIGHT),
    src(0, "영상: NASA Scientific Visualization Studio"),
], {"cue": {"won": "수백조", "bel": "믿음은"}}, trans="dissolve")

# 12 — 돈과 운영: 두 빛 점 사이 금빛 강, 위에 숫자 하나
put(12, [
    space(0, seed=29, drift=3, a=0.5, n=240),
    num("usd", 5000, 960, 230, size=124, color=GOLDT, suf="억 달러", v0=0, roll=1.0),
    label(0.2, "4년 · 미국 AI 데이터센터", 960, 110, size=44, color="#a7a296"),
    orb("m", 500, 560, r=40),
    label("m", "돈 — 소프트뱅크", 500, 680, size=50, color=LIGHT),
    flow("o", 560, 560, 1360, 560, n=90, speed=0.35, bend=0.08, w=22),
    orb("o", 1420, 560, r=40, color="#d0655b"),
    label("o", "운영 — 오픈AI", 1420, 680, size=50, color="#d0655b"),
], {"cue": {"usd": "*5,000억", "m": "돈은", "o": "운영은"}}, trans="dissolve")

# 1 — 같은 자리, 시간이 흐름: 2024년 초의 들판이 '여덟'에서 빛나는 훑기 선을 따라 2026년의 여덟 동으로 바뀜
put(1, [
    morph(0, 640, 430, 980, 760, img="s2_before", img2="s2_after", at="eight", dur=2.6),
    label(0.4, "애빌린 · 2024.1", 640, 790, size=40, color="#bdb6a6", out="eight"),
    label("eight", "애빌린 · 2026.10 (같은 자리)", 640, 790, size=40, color="#bdb6a6"),
    word("tx", "텍사스 애빌린", 1480, 250, size=72, color=LIGHT),
    label("bush", "2024년 초 · 덤불과 흙길", 1480, 350, size=46, color="#a7a296"),
    num("gw", 1.2, 1480, 500, size=124, color=GOLDT, dec=1, suf="GW", v0=0, roll=0.8),
    label("eight", "건물 여덟 동", 1480, 620, size=52, color=LIGHT),
    src(0, SAT),
], {"cue": {"tx": "텍사스", "bush": "덤불과", "gw": "*1.2기가와트*,", "eight": "여덟"}}, trans="dissolve")


# =====================================================================================================
# 3차 (독립 평가 6.0 → 8 목표): 바탕 돌리기(우주·칠판·청사진·화면 가득 실사), 글자 화면을 변하는 은유로,
# 원근 땅 + 입체 건물, 이어 붙이는 전환(붉은 선 → 지평선), 사진 → 분필 선 그림
# =====================================================================================================

# 4 — 수츠케버: 영화 같은 사진이 '지난해'에서 같은 모습의 분필 선 그림으로 바뀜, 오른쪽 매달린 빛을 붉은 선이 긋고
put(4, [
    space(0, seed=7, drift=3, a=0.4, n=200),
    trace(0, 560, 430, 760, 600, img="sutskever", at="last", dur=1.6, zoom=(2.2, 2.35), fx=0.61, fy=0.6),
    I("circle", 0.8, x=545, y=445, rx=56, ry=68, color="#d0655b", width=5),
    label(1.0, "일리야 수츠케버 · 공동 창업자 (2014년 사진)", 560, 790, size=38, color="#bdb6a6"),
    hang(0, 1380, 40, length=360, r=100, cut="cut", body="gate"),
    label(0.3, "클수록 똑똑해진다", 1380, 22, size=40, color=GOLDT),
    label("cut", "선을 긋다", 1600, 250, size=50, color="#d0655b"),
    src(0, JUR),
], {"cue": {"cut": "선을", "last": "지난해"}}, trans="dissolve")

# 5 — (분필 칠판) 앞 장면의 붉은 선이 내려와 바닥선이 되고, 칩이 탑처럼 쌓이다 '연구의'에서 멈춤 → 오른쪽에 전구와 실험 노트가 그려짐
_FIG = [  # 분필 사람 (칩 계단 맨 위 x=1040, 발 y≈400): 머리 · 몸 · 다리 · 천장으로 뻗은 팔
    [[1040 + 17 * __import__("math").cos(a / 8 * 6.283), 290 + 17 * __import__("math").sin(a / 8 * 6.283)] for a in range(9)],
    [[1040, 307], [1040, 360]], [[1040, 360], [1024, 398]], [[1040, 360], [1056, 398]],
    [[1040, 322], [1064, 284], [1072, 240]], [[1040, 322], [1016, 348]],
]
_ST = [1, 1, 2, 3, 4, 5, 5]   # 칩 더미 높이: 커지다가 마지막 둘은 붉은 천장(앞 장면의 선)에 막혀 멈춤
put(5, [
    mline(0, [[1230, 276], [1530, 216]], [[300, 236], [1120, 236]], dur=1.3, c1="#d0655b", w1=4),
    dpath(0.1, [[[300, 790], [1120, 790]]], draw=0.6, width=3, color="#a7a296"),
    *[dicon(round(0.35 + (sum(_ST[:i]) + j) * 0.075, 3), "oa_chip", 380 + i * 110, 742 - j * 78, s=0.4, draw=0.22) for i, n in enumerate(_ST) for j in range(n)],
    label(0.6, "규모의 시대 · 2020~2025", 710, 836, size=40, color="#a7a296"),
    label("stop", "멈춤", 330, 196, size=50, color="#d0655b"),
    dpath("stop", _FIG, draw=0.8, width=4, color=LIGHT),                              # 분필 사람이 칩 계단 꼭대기에 섬
    dpath("res", [[[1000, 236], [1000, 96], [1100, 96], [1100, 236]], [[1078, 170], [1086, 170]]], draw=0.8, width=5, color=GOLDT,
          glow="lit", glowX=1050, glowY=166, glowR=150),                               # 그 손이 천장에 문을 그리고, 문에서 빛이 쏟아짐
    word("res", "연구의 시대", 1500, 120, size=80, color=GOLDT),
    dpath("big", [[[300, 806], [1120, 806]]], draw=0.8, width=6, color=GOLDT),
    dpath("big", [[[1104, 170], [1200, 200], [1290, 270]]], draw=0.5, width=3, color=GOLDT),
    cine("big", 1560, 530, 480, 600, img="frontier", zoom=(1.0, 1.1), feather=0.12, fin=0.5),          # 문 너머: 실제 '아주 큰 컴퓨터' (오크리지 프런티어)
    label("big", "다만, 아주 큰 컴퓨터와 함께", 1560, 200, size=44, color=LIGHT),
    src("big", ORNL),
    label(0.6, "수츠케버 · 2025.11 인터뷰", 330, 120, size=36, color="#a7a296"),
], {"cue": {"stop": "지나갔고,", "res": "연구의", "lit": "돌아왔다는", "big": "아주"}}, bg="chalk", trans="dissolve")

# 7 — (분필 칠판) 저울 위에 크기 · 전기 · 믿음이 하나씩 올라감
put(7, [
    scale(0, 960, 290, a="a", b="b", c="c", crack="c", cdt=1.0, bl=380),
], {"cue": {"a": "*크기*와", "b": "*전기*,", "c": "*믿음*에"}}, bg="chalk", trans="dissolve")

# 6 — (청사진) 작은 자판 ← 전선을 타고 흐르는 빛 ← 거대한 냉각탑
put(6, [
    nphone(0, 470, 440, chips=(("김치찌개", "nx"), ("치킨", "nx"), ("뭐야", "nx")), pick=(1, "hit"), typeT="m", w=300, size=30),
    label("guess", "다음 낱말 하나", 790, 470, size=44, color=GOLDT, dt=0.8),
    tower("nuc", 1400, 800, w=440, h=620, draw=1.4, steam=0.6),
    flow("nuc", 1200, 720, 640, 600, n=90, speed=0.3, bend=-0.1, dt=1.0),
    label("nuc", "대형 원자로 한 기 남짓의 전기", 930, 780, size=44, color=LIGHT, dt=1.2),
    I("text", "q", s="?", x=960, y=280, size=150, font="serif", color=GOLDT, enter="fade"),
], {"cue": {"m": "오늘", "guess": "다음에", "nx": "낱말", "hit": "맞히는", "nuc": "원자로", "q": "필요할까요?"},
    "cam": [(0.0, 470, 440, 1.55, 0.05), ("nuc", 960, 440, 1.0, 1.5)]}, bg="blueprint", trans="dissolve")

# 10 — 1장 표지(우주) → 백악관을 화면 가득 영화 화면비로
put(10, [
    space(0, seed=23, drift=4),
    label(0.1, "1장", 960, 330, size=64, color="#a7a296", out=2.6),
    word(0.3, "기가와트의 약속", 960, 470, size=120, color="#ffffff", out=2.6),
    cine(2.6, 960, 440, 1920, 880, img="st_wh_walkin", feather=0.08, letterbox=True, zoom=(1.0, 1.16), fx=0.55, fy=0.4),
    label(3.2, "백악관 루스벨트룸 · 2025.1.21", 420, 120, size=40, color="#d9d3c4"),
    src(2.6, WH),
], {"cue": {}}, trans="black")

# 12 — 두 기둥이 서서 문이 됨: '돈은'에서 왼쪽 금빛 기둥(소프트뱅크, 금빛 알갱이가 오름), '운영은'에서 오른쪽 기둥(오픈AI), 둘이 서면 아치가 잇고 안쪽에 서버 불빛
put(12, [
    space(0, seed=31, drift=2, a=0.55, n=260),
    num("usd", 5000, 960, 120, size=110, color=GOLDT, suf="억 달러", v0=0, roll=1.0),
    label(0.2, "4년 · 미국 AI 데이터센터", 960, 215, size=44, color="#a7a296"),
    gate(0, 960, 770, w=440, h=470, left="m", right="o", coinFrom="usd", pillarL="coins", pillarR="rack", racks=True, color2="#efe8d8"),
    label("m", "돈 — 소프트뱅크", 455, 560, size=50, color=GOLDT),
    label("o", "운영 — 오픈AI", 1420, 560, size=50, color=LIGHT),
], {"cue": {"usd": "*5,000억", "m": "돈은", "o": "운영은"}}, trans="dissolve")

# 1 — 애빌린: 2024년 초의 위성 사진이 원근으로 눕혀져 땅이 되고('1.2기가와트'), '여덟'에서 그 위로 건물 8동이 솟아 창에 불이 켜짐
# 실제 2026년 사진에서 본 여덟 동 자리(원래 사진 좌표 u, v) — 2024년 초의 빈 땅 위에 그 자리대로 솟게
_B8 = [(u, v, 70, 56, 62, "eight", True, False) for u, v in
       ((0.62, 0.32), (0.70, 0.32), (0.52, 0.465), (0.575, 0.465), (0.63, 0.465), (0.685, 0.465), (0.36, 0.50), (0.42, 0.50))]
_PL = dict(crop=(0.16, 0.10, 0.96, 0.80), hy=-420, ny=400, zf=2.4, wn=2400)
put(1, [
    plane(0, 760, 440, "naip22", w=900, h=790, lay="1.0", ldur=2.4, blocks=_B8, litStep=0.22, grade="saturate(0.9) brightness(0.92) contrast(1.12)", **_PL),
    label(0.2, "애빌린 · 2022 항공사진", 760, 820, size=40, color="#bdb6a6", out=1.0),
    word("tx", "텍사스 애빌린", 1580, 130, size=66, color=LIGHT),
    label("bush", "덤불과 흙길뿐이던 들판", 1580, 215, size=44, color="#a7a296"),
    dpath("gw", [[[1920, 455], [1500, 448], [1090, 440]]], draw=0.9, width=2.5, color=GOLDT),     # 지평선 너머에서 전선이 들어옴
    flow("gw", 1920, 455, 1090, 440, n=70, speed=0.5, bend=0.03, dt=0.4),
    num("gw", 1.2, 1580, 345, size=110, color=GOLDT, dec=1, suf="GW", v0=0, roll=0.8),
    label("eight", "건물 여덟 동", 690, 262, size=50, color=LIGHT),
    src(0, NAIP),
], {"cue": {"tx": "텍사스", "bush": "덤불과", "gw": "*1.2기가와트*,", "eight": "여덟"}}, trans="zoom", zoomAt=[960, 635])

# 2 — 올트먼 상원 2025: 화면 가득 영화 화면비, 아래쪽에 인용
put(2, [
    cine(0, 960, 440, 1920, 880, clip="sen25_abilene", zoom=(1.0, 1.07), feather=0.08, letterbox=True),
    label(0.6, "샘 올트먼 · 2025.5 미국 상원", 330, 130, size=40, color="#d9d3c4", out="here"),
    src(0, SEN25, out="here"),
    cine("here", 960, 440, 1920, 880, clip="s2_all", zoom=(1.12, 1.22), feather=0.08, letterbox=True, fin=0.45, rate=1.7,
         grade="saturate(0.85) brightness(0.95) contrast(1.12)"),
    I("shade", "here", side="bottom", a=0.6, span=0.35),
    label("here", "애빌린 · 2024.1 → 2026.10 위성", 450, 130, size=40, color="#d9d3c4", dt=0.4),
    word("q", "“세계에서 가장 큰 AI 훈련 시설”", 960, 770, size=64, color=GOLDT, dt=0.3),
    src("here", SAT),
], {"cue": {"here": "이곳을", "q": "*세계에서"}}, trans="dissolve")

# 14 — (청사진) 눕혀진 2026년 애빌린 위로 금빛 점선 길: 땅 고르기(2024.5.31) → 첫 건물 완전 가동(2025.9.26)
put(14, [
    plane(0, 960, 380, "naip22", w=900, h=790, lay="0.0", ldur=0.01, crop=(0.25, 0.18, 0.85, 0.70), hy=-560, ny=440, zf=2.2, wn=2600,
          grade="saturate(0.9) brightness(0.85) contrast(1.12)", litStep=0.18,
          blocks=[(b[0], b[1], 93, 75, 83, "eight", False, True) for b in _B8]                       # '여덟'에 지을 자리 여덟 동이 점선으로
                 + [(b[0], b[1], 93, 75, 83, "six", "six", False) for b in _B8[2:8]],                # '여섯'에 그 가운데 여섯 동이 솟아 불이 켜짐
          path=[(0.40, 0.62), (0.45, 0.56), (0.49, 0.51), (0.52, 0.47)], pathT="yrs",
          marks=[(0.40, 0.62, "2024.5.31 땅 고르기", 0.3)]),
    label("yrs", "2년여", 1500, 130, size=64, color=GOLDT, depth=0),
    label("six", "2026.9 · 여섯 동 → 오픈AI", 1500, 215, size=40, color=LIGHT, dt=0.5, depth=0),
    src(0, NAIP),
], {"cue": {"yrs": "2년여,", "eight": "여덟", "six": "*여섯"}, "cam": [("six", 900, 380, 1.18, 3.0)]}, bg="blueprint", trans="dissolve")