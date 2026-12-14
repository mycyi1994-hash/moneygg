"""오픈AI 편 화면 — 담당 D: 비트 129~161 (5장 '더 큰 계단').

GPT-5 → 첫 균열(계산을 덜 씀) → 모델 행진 → GPT-6 아스트라·애빌린 10만 GPU → 연구 인턴 → 9월의 분위기 변화(보안 사고·
속도 조절·GPT-6.1 아스트라 출시 보류·상원 'Rogue AI' 청문회) → GPT-6 배포 → 전력망 계획 → '크기만으로?'. 키 = 비트의 고정 번호 k.
바탕: 129 장 표지·143·148~157 어두운 판, 나머지 종이. 음악: 129 wonder → 132 signal → 137 breakthrough → 142 signal → 148 winter(대본) → 158 signal(대본).
학습 계산 그래프 = 에포크 AI 'Notable AI Models'(CC BY) 추정치 (GPT-5·GPT-6 아스트라는 추정이라고 표시).
자가 피드백 규칙: 강조(동그라미·밑줄·도장)는 글자·얼굴 밖에 적게 · 보조 글 48px 이상 진한 색 · 단체 사진은 한 사람으로 잘라 씀 ·
올트먼 사진은 sen25_qa(131, 앞 4초) · altman_tc19(142) · altman_son(147) · st_sen25_altman 1번(151).
빨간 상자 강조는 30초에 1번 이하(129·137·143·155·161), 빨간 도장은 153 '보류'만.
"""

from __future__ import annotations

from ._kit import chapter
from ._oa import GRAY, INK, NAVY, RED, V, YEL, I, card, credit, date, full, icon, kin, lower, pic, scard, still, text, tv, win

CHALK = "#efece3"
_bk = "rgba(0,0,0,0.85)"

# 에포크 AI 학습 계산 추정 (FLOP) — 해(소수) · 값
GPT = {"GPT-1": (2018.42, 1.7578e19), "GPT-2": (2019.12, 1.92e21), "GPT-3": (2020.41, 3.14e23), "GPT-4": (2023.2, 2.1e25),
       "GPT-4.5": (2025.16, 3.8e26), "GPT-5": (2025.6, 6.6e25), "GPT-6 아스트라": (2026.67, 9.4e26)}
BOX = [370, 235, 1560, 725]
XR, YR = [2018.0, 2027.0], [1e19, 1e27]


def _px(x: float) -> float:
    return BOX[0] + (x - XR[0]) / (XR[1] - XR[0]) * (BOX[2] - BOX[0])


def _py(v: float) -> float:
    import math
    return BOX[3] - (math.log10(v) - 19) / 8 * (BOX[3] - BOX[1])


def gpt_chart(t, t2, names, *, draw_from=None, marks=(), **kw) -> dict:
    """GPT 학습 계산 로그 그래프 (3장과 같은 축: 해 2018~2027, 10¹⁹~10²⁷ FLOP). 제목은 chart_title() 로 따로 (48px)."""
    data = [list(GPT[n]) for n in names]
    it = I("chart", t, t2=t2, box=BOX, data=data, xr=XR, yr=YR, log=True, color=NAVY, width=7, ts=46,
           xt=[[2018, "2018"], [2020, "2020"], [2022, "2022"], [2024, "2024"], [2026, "2026"]],
           yt=[[1e19, "10¹⁹"], [1e21, "10²¹"], [1e23, "10²³"], [1e25, "10²⁵"], [1e27, "10²⁷"]],
           label="", marks=list(marks), **kw)
    if draw_from is not None:
        it["drawFrom"] = draw_from
    return it


def chart_title(t=0) -> dict:
    return text(t, "학습에 쓴 계산 (FLOP, 10배 눈금)", BOX[0] + 10, 205, size=48, font="hand", color=INK, align="left", **{"in": "none"})


def mk(name, label=None, t=None, color=NAVY, dx=0, dy=-50, size=48) -> dict:
    x, y = GPT[name]
    m = {"x": x, "y": y, "label": label if label is not None else name, "color": color, "dx": dx, "dy": dy, "size": size}
    if t is not None:
        m["t"] = t
    return m


def _base(rows, i: int) -> float:
    """scard 의 i 번째 줄 글자 기준선(카드 가운데 기준 y) — 밑줄을 글자 바로 아래에 두려고."""
    hs = [r[1] * 1.22 for r in rows]
    return -sum(hs) / 2 + sum(hs[:i]) + hs[i] * 0.78


def qrows(en, ko, src, ko_size=58) -> list:
    """인용 카드 줄: 영어(남색 44) · 한국어(검정, 여러 줄) · 출처(손글씨 48, 진하게)."""
    en = en if isinstance(en, (list, tuple)) else [en]
    ko = ko if isinstance(ko, (list, tuple)) else [ko]
    return [(e, 44, "serif", NAVY) for e in en] + [(k, ko_size, "serif", INK) for k in ko] + [(src, 48, "hand", INK)]


def qcard(t, rows, x, y, w, **kw) -> dict:
    return scard(t, x, y, w, round(sum(r[1] * 1.22 for r in rows) + 100), rows, **kw)


VIS: dict[int, dict] = {}

# ------------------------------------------------------------------ 129 장 표지 → GPT-5
_ch = chapter("5장", "더 큰 계단", "2025 ~ 2026", sub_cue=0.9)
for _it in _ch:                       # 장 표지는 '지금까지' 직전까지 3초 넘게 깨끗하게 → 0.35초 앞서 사라지고 GPT-5 가 쾅
    _it.update(out="now", odt=-0.35, odur=0.3)
VIS[129] = {"vis": V(_ch + [
    I("text", "now", s="GPT-5", x=960, y=380, size=230, color="#ffffff", **{"in": "slam"}),
    date("now", "2025.8.7", 1560, 230, dt=0.4),
    kin("지금까지 만든 / *가장 좋은 AI*", "best", x=960, y=620, size=84, color=CHALK),
    I("sweep", "intro", x=960, y=380, w=900, h=300),
    I("gleam", "intro", dt=0.6, x=960, y=380, r=360, n=7),
], dark=True, trans="page"), "kw": {"cue": {"now": "지금까지", "best": "가장", "intro": "소개했습니다."}, "mus": "wonder", "hook_cue": "now",
                                    "shake": [("now", 0.3)]}}

# ------------------------------------------------------------------ 130 반발 → GPT-4o 복귀
VIS[130] = {"vis": V([
    scard(0, 560, 470, 560, 300, [("GPT-5", 110, "serif", NAVY), ("새 모델", 50, "hand", INK)], rot=-0.02, **{"in": "none"}),
    scard(0.2, 1360, 470, 560, 300, [("GPT-4o", 110, "serif", GRAY), ("이전 모델", 50, "hand", GRAY)], rot=0.02, alpha=0.6),
    I("speech", 1.3, s="예전 모델이 좋았는데…", x=520, y=210, size=48, tail=[560, 330]),
    I("speech", "back", s="돌려주세요", x=900, y=190, size=48, tail=[700, 320]),
    I("speech", "back", dt=0.9, s="4o 돌려줘!", x=1360, y=200, size=48, tail=[1360, 320]),
    I("arrow", "day", x=760, y=650, to=[1200, 650], bend=-0.35, color=RED, width=10),
    card("day", "하루 만에", 1100, 760, w=380, h=130, size=60, font="hand", color=RED, rot=-0.03, dt=0.2),
    scard("again", 1360, 470, 560, 300, [("GPT-4o", 110, "serif", NAVY), ("다시 쓸 수 있음", 52, "hand", RED)], rot=0.02),   # 흐린 카드 위에 또렷한 카드
    I("gleam", "again", dt=1.3, x=1360, y=470, r=260, n=6),
], trans="slide"), "kw": {"cue": {"back": "반발이", "day": "하루", "again": "GPT-4o를"}}}

# ------------------------------------------------------------------ 131 '완전히 망쳤다'
_q131 = qrows("\u201cwe totally screwed up\u201d", ["출시 과정에서 몇 가지를", "완전히 망쳤다"], "샘 올트먼 · 2025.8 (더버지 보도)")
VIS[131] = {"vis": V([
    win(0, "sen25_qa", 540, 420, 780, 440, label="샘 올트먼 (2025년 상원)", **{"in": "none"}),
    qcard(0.3, _q131, 1390, 430, 820, rot=0.015, depth=0),
    I("underline", "screw", x=1390, y=430 + _base(_q131, 2) + 12, w=400, color=RED, width=8, depth=0),
    credit(0, "영상: 미국 상원 상무위원회 (2025.5.8, 연방 정부 저작물)"),
], trans="drop"), "kw": {"cue": {"screw": "망쳤다고"}, "hero": True}}

# ------------------------------------------------------------------ 132 GPT-5 가 GPT-4.5 보다 계산을 덜 씀
_names = ["GPT-1", "GPT-2", "GPT-3", "GPT-4", "GPT-4.5", "GPT-5"]
x5, y5 = _px(GPT["GPT-5"][0]), _py(GPT["GPT-5"][1])
x45, y45 = _px(GPT["GPT-4.5"][0]), _py(GPT["GPT-4.5"][1])
_m4 = [mk("GPT-1", dx=113, dy=-4), mk("GPT-3", dy=-46), mk("GPT-4", dy=-50, dx=-40)]     # GPT-1 이름은 선 아래 오른쪽 (선이 안 지나감)
VIS[132] = {"vis": V([
    chart_title(0),
    {**gpt_chart(0, 3.4, _names, marks=_m4 + [mk("GPT-4.5", t="g45", dx=-150, dy=-12)]), "drawTo": GPT["GPT-4.5"][0], "out": "less", "odur": 0.05},
    gpt_chart("less", "less", _names, draw_from=GPT["GPT-4.5"][0], dt2=0.6,
              marks=_m4 + [mk("GPT-4.5", dx=-150, dy=-12), mk("GPT-5", "GPT-5 (추정)", t="less", color=RED, dx=150, dy=110)]),
    card(0.3, "에포크 AI 분석 · 2025.9", 640, 300, w=500, h=110, size=48, font="sans", color=NAVY, rot=-0.02),
    I("line", "g45", dt=0.5, pts=[[x45, y45], [BOX[2], y45]], color=GRAY, width=5),
    text("g45", "앞 모델 수준", 1660, y45 + 60, size=48, font="hand", color=INK, dt=1.2),
    text(4.0, "GPT-5 는?", 1480, 470, size=60, font="hand", color=RED, out="less"),
    I("circle", "less", x=x5, y=y5, rx=80, ry=62, color=RED, width=9),
    text("less", "앞 모델보다 적게", 1470, 520, size=60, font="hand", color=RED, dt=1.4),
    I("sweep", "less", dt=3.2, x=(BOX[0] + BOX[2]) / 2, y=(BOX[1] + BOX[3]) / 2, w=BOX[2] - BOX[0], h=BOX[3] - BOX[1]),
    credit(0, "자료: Epoch AI (CC BY 4.0) — 학습 계산 추정"),
], "gpt_chart", trans="zoom"), "kw": {"cue": {"g45": "GPT-4.5보다", "less": "덜"}, "hook_cue": "less", "shake": [("less", 0.3)], "mus": "signal",
                                       "sfx": [{"cue": "less", "type": "thud", "gain": 0.5}]}}

# ------------------------------------------------------------------ 133 새 화면: 처음 있는 일 → 크기 키우기 대신 → 다 배운 뒤 다듬기
VIS[133] = {"vis": V([
    kin("GPT 시리즈에서", 0.1, x=960, y=270, size=96, maxW=1200, out="size"),
    kin("~처음 있는 일~", "first", x=960, y=420, size=120, maxW=1200, out="size"),
    I("line", 1.7, pts=[[700, 590], [800, 540], [880, 630], [980, 550], [1080, 640], [1200, 560]], color=RED, width=10, out="size"),
    text(1.9, "(에포크 AI 추정)", 960, 730, size=52, font="hand", color=INK, out="size"),
    scard("size", 560, 430, 640, 300, [("크기 키우기", 76, "serif", GRAY), ("(더 크게 사전학습)", 50, "hand", INK)], rot=-0.02),
    I("arrow", "inst", x=895, y=430, to=[1035, 430], bend=0, color=RED, width=10),
    text("inst", "대신", 965, 350, size=56, font="hand", color=RED, dt=0.2),
    scard("polish", 1360, 430, 640, 300, [("다 배운 뒤 다듬기", 66, "serif", NAVY), ("(사후 학습)", 50, "hand", INK)], rot=0.02, fill="#f6e27c"),
    I("gleam", "power", x=1360, y=430, r=280, n=7),
    text("power", "에포크 AI의 풀이", 1360, 680, size=56, font="hand", color=RED, dt=0.3),
], trans="flash"), "kw": {"cue": {"first": "처음", "size": "크기를", "inst": "대신,", "polish": "다듬는", "power": "힘을"}}}

# ------------------------------------------------------------------ 307·308 손더스 증언 (2024.9.17 상원 법사위 — 토너가 나온 같은 청문회)
_e = {"out": "end", "odur": 0.3}
VIS[307] = {"vis": V([                  # 청문회 영상을 화면 가득, 오른쪽에 메달 그림 (예선 탈락 → 금메달)
    full(0, "sen24_saunders", zoom=1.18, fx=0.92, fy=0.35),
    I("shade", 0, side="right", a=0.62, span=0.44),
    scard(0.2, 1460, 190, 700, 120, [("토너가 나온 같은 청문회 · 2024.9.17", 46, "hand", INK)], rot=-0.015, depth=0),
    lower("will", "윌리엄 손더스", "전 오픈AI 기술직(3년) · 미국 상원 법사위"),
    scard("o1", 1460, 370, 700, 130, [("o1 · 국제 컴퓨터 과학 대회", 52, "serif", NAVY)], rot=0.015, depth=0, **_e),
    I("oa_d_medal", "q", x=1250, y=640, s=0.62, gray=True, label="?", depth=0, **_e),
    text("q", "예선 탈락", 1250, 790, size=52, font="hand", color="#ffffff", stroke=_bk, depth=0, **_e),
    I("arrow", "gold", x=1370, y=620, to=[1530, 620], bend=-0.2, color=YEL, width=10, depth=0, **_e),
    I("oa_d_medal", "gold", x=1660, y=640, s=0.62, label="금", depth=0, **{"in": "slam"}, **_e),
    text("gold", "금메달 수준", 1660, 790, size=56, font="hand", color=YEL, stroke=_bk, depth=0, dt=0.2, **_e),
    credit(0, "영상: 미국 상원 법사위원회 (2024.9.17, 연방 정부 저작물)"),
], "d_saunders", dark=True, trans="dissolve"), "kw": {"cue": {"will": "윌리엄", "o1": "o1이", "q": "예선", "gold": "금메달"}, "hook_cue": "gold",
                                                   "shake": [("gold", 0.25)], "hero": True, "amb": ("room", 0.12)}}

_q308 = qrows("\u201cas little as three years\u201d", ["AGI가 짧으면", "3년 안에도 만들어질 수 있다"], "윌리엄 손더스 · 상원 증언")
VIS[308] = {"vis": V([                  # 같은 영상이 이어지고, 메달 자리에 인용 카드
    qcard(0.15, _q308, 1460, 560, 700, rot=-0.01, depth=0),
    I("underline", "three", x=1460, y=560 + _base(_q308, 2) + 12, w=420, color=RED, width=8, depth=0),
], "d_saunders", dark=True), "kw": {"cue": {"three": "3년"}, "hero": True}}

# ------------------------------------------------------------------ 134 모델 행진 (시간 띠 위 카드가 하나씩)
_line = I("line", 0, pts=[[260, 330], [1700, 330]], color=NAVY, width=8, **{"in": "none"})
VIS[134] = {"vis": V([
    _line,
    scard(0, 330, 330, 300, 160, [("GPT-5", 58, "serif", NAVY), ("2025.8", 48, "hand", INK)], rot=-0.02, **{"in": "none"}),
    *[scard(0.9, 620 + i * 255, 330 + (40 if i % 2 else -40), 230, 155, [(nm, 52, "serif", INK), (d, 48, "hand", INK)],
            rot=(-0.03 if i % 2 else 0.02), dt=round(i * 0.45, 2))
      for i, (nm, d) in enumerate([("5.1", "2025.11"), ("5.2", "2025.12"), ("5.4", "2026.3"), ("5.5", "2026.4"), ("5.6", "2026.7")])],
    text(0.3, "숨 가쁜 발표", 960, 170, size=64, font="hand", color=RED),
    date(0.5, "2025.11 ~ 2026.7", 620, 660),
    I("arrow", 1.2, x=480, y=520, to=[1500, 520], bend=0, color=RED, width=8),
    kin("~5.1 → 5.6~", "v51", x=1340, y=660, size=110, maxW=620),
    I("underline", "new", x=1130, y=470, w=1150, color=RED, width=8),
    I("sweep", "line", x=1130, y=330, w=1300, h=260),
], trans="slide"), "kw": {"cue": {"v51": "GPT-5.1에서", "new": "새", "line": "줄지어"}}}

# ------------------------------------------------------------------ 136 사용자 수
VIS[136] = {"vis": V([
    text(0, "챗GPT를 쓰는 사람", 640, 190, size=66, font="serif", color=INK, **{"in": "none"}),
    I("bar", 0, x=480, y=710, w=220, h=48, color="#9fb3c8", label="2023.11", val="1억", vs=60, ls=52, **{"in": "none"}),
    I("rect", 0.3, x=820, y=710 - 192, w=220, h=384, color=GRAY, width=5),            # 아직 빈 자리 (8억 막대가 채움)
    text(0.6, "?", 820, 560, size=130, font="hand", color=GRAY),
    I("bar", "eight", x=820, y=710, w=220, h=384, color=NAVY, label="2025.10", val="8억", vs=66, ls=52),
    scard(0.3, 1430, 300, 600, 200, [("주간 사용자", 60, "serif", NAVY), ("일주일에 한 번 이상 쓴 사람", 48, "hand", INK)], rot=0.02, depth=0),
    text("now2", "오픈AI 설명 (2026)", 1430, 720, size=50, font="hand", color=INK, depth=0),
    kin("~10억 명~ / 넘는 사용자", "ten", x=1430, y=540, size=100, maxW=700, depth=0),
    credit(0, "자료: 테크크런치(2023.11.6 · 2025.10.6) · 오픈AI 글(2026)"),
], trans="drop"), "kw": {"cue": {"eight": "8억", "now2": "이제", "ten": "10억"}, "hook_cue": "eight", "shake": [("eight", 0.25)]}}

# ------------------------------------------------------------------ 137 GPT-6 아스트라 · 애빌린 10만 GPU
VIS[137] = {"vis": V([
    still(0, "s2_after", zoom=[1.0, 1.04], fx=0.45, fy=0.5),             # 10m 위성이라 확대는 조금만 (뭉개짐 방지)
    I("shade", 0, side="right", a=0.85, span=0.55),
    kin("다시 크기로", 0.3, x=1440, y=440, size=120, color="#ffffff", depth=0, maxW=640, stroke=_bk, out="page2"),
    date("page2", "2026.9.3", 1440, 210, depth=0),
    text("page2", "GPT-6 아스트라", 1440, 330, size=72, font="serif", color="#ffffff", depth=0, dt=0.3, stroke=_bk),
    I("underline", "astra", x=1440, y=372, w=440, color=YEL, width=8, depth=0),
    I("sweep", 4.3, x=700, y=440, w=1300, h=880),
    text("abl", "텍사스 애빌린 스타게이트", 1440, 770, size=52, font="hand", color="#ffffff", depth=0, stroke=_bk),
    I("circle", "abl", x=700, y=400, rx=300, ry=200, color=YEL, width=8),
    kin("*10만 개* 넘는 / GPU", "ten", x=1440, y=550, size=110, color="#ffffff", depth=0, maxW=700, stroke=_bk),
    I("sweep", 8.6, x=700, y=440, w=1300, h=880),
    I("gleam", 9.3, x=700, y=400, r=260, n=6),
    credit(0, "Contains modified Copernicus Sentinel data 2026"),
], trans="zoom"), "kw": {"cue": {"page2": "2026년", "astra": "아스트라는", "abl": "애빌린의", "ten": "10만"}, "hook_cue": "ten",
                         "shake": [("ten", 0.3)], "mus": "breakthrough", "amb": ("machine", 0.12)}}

# ------------------------------------------------------------------ 138 GPU = 한꺼번에 계산하는 칩 (알렉스넷 그래픽카드의 후손)
VIS[138] = {"vis": V([
    icon(0, "oa_gpu", 520, 400, s=2.4, **{"in": "none"}),
    text("alex", "2012 알렉스넷의 그래픽카드", 520, 640, size=52, font="hand", color=INK),
    I("arrow", "alex", x=820, y=430, to=[1080, 430], color=RED, width=9, dt=0.3),
    *[icon("many", "oa_chip", 1130 + (i % 5) * 150, 260 + (i // 5) * 150, s=0.6, dt=round(0.04 * i, 2)) for i in range(15)],
    text("many", "수천 개를 한꺼번에", 1430, 720, size=60, font="serif", color=NAVY, dt=0.6),
    I("gleam", "anc", x=520, y=400, r=240, n=6),
], trans="page"), "kw": {"cue": {"many": "수천", "alex": "알렉스넷을", "anc": "조상입니다."}}}

# ------------------------------------------------------------------ 139 GPT-1 의 약 5,300만 배 → 그래픽카드 2장 ↔ GPU 10만 개 넘게
xa, ya = _px(GPT["GPT-6 아스트라"][0]), _py(GPT["GPT-6 아스트라"][1])
_o = {"out": "gpu", "odur": 0.35}
VIS[139] = {"vis": V([
    {**chart_title(0), **_o},
    {**gpt_chart(0, "top", _names + ["GPT-6 아스트라"], draw_from=2025.6,
                 marks=[mk("GPT-1", dx=113, dy=-4), mk("GPT-4", dy=-50, dx=-40), mk("GPT-4.5", dx=-150, dy=-12), mk("GPT-5", dx=-60, dy=140),
                        mk("GPT-6 아스트라", "GPT-6 아스트라\n(추정)", t="top", color=RED, dx=84, dy=150)]), **_o},
    card(0.4, "에포크 AI 추정", 640, 300, w=420, h=110, size=50, font="sans", color=NAVY, rot=-0.02, **_o),
    I("arrow", "five", x=620, y=700, to=[xa - 40, ya + 30], bend=0, color=RED, width=8, **_o),
    kin("약 ~5,300만 배~", "five", x=1150, y=540, size=96, maxW=760, **_o),
    # 그래픽카드 두 장 (2012 알렉스넷) ↔ GPU 10만 개 넘게 (2026 아스트라)
    icon("gpu", "oa_gpu", 400, 380, s=1.15, dt=0.15),
    icon("gpu", "oa_gpu", 520, 470, s=1.15, dt=0.35),
    text("gpu", "2012 · 그래픽카드 2장", 460, 700, size=56, font="hand", color=INK, dt=0.4),
    I("arrow", "hund", x=720, y=430, to=[940, 430], bend=0, color=RED, width=10),
    *[icon("hund", "oa_chip", 1010 + (i % 10) * 82, 260 + (i // 10) * 82, s=0.34, dt=round(0.012 * i, 3)) for i in range(50)],
    kin("GPU ~10만 개~ 넘게", "hund", x=1380, y=705, size=72, maxW=760, dt=0.5),
    text("hund", "2026 · GPT-6 아스트라", 1380, 205, size=52, font="hand", color=INK, dt=0.3),
    credit(0, "자료: Epoch AI (CC BY 4.0) — 학습 계산 추정"),
], "gpt_chart2", trans="slide"), "kw": {"cue": {"top": "계산은", "five": "5,300만", "gpu": "그래픽카드", "hund": "10만"}, "hook_cue": "five",
                                         "shake": [("five", 0.25)]}}

# ------------------------------------------------------------------ 141 사이버 보안 '임계' 단계
VIS[141] = {"vis": V([
    I("oa_d_meter", 0, x=960, y=600, r=320, steps=[[0, 0], [2, "cyber"], [3, "crit"]], title="사이버 보안 능력 · 오픈AI 대비 프레임워크"),
    date(0.3, "2026.9.3", 470, 250),
    I("oa_d_lock", "cyber", x=1600, y=600, s=0.9, **{"break": "crit"}),
    I("arrow", "top", x=1560, y=420, to=[1410, 440], bend=0.2, color=RED, width=7),
    text("top", "가장 높은 단계", 1610, 380, size=52, font="hand", color=RED, dt=0.2),
    text("crit", "처음 도달", 1450, 290, size=64, font="hand", color=RED),
    text("pub", "일반 공개 모델로는 처음", 1480, 765, size=52, font="hand", color=RED, depth=0),
    credit(0, "자료: 오픈AI 'GPT-6 아스트라 안전 개요' (2026.9.3)"),
], trans="flash"), "kw": {"cue": {"cyber": "사이버", "top": "가장", "crit": "'임계'", "pub": "공개"}}}

# ------------------------------------------------------------------ 142 올트먼의 두 목표 (사진은 올트먼만 보이게 잘라 씀)
_g1 = [("2026년 9월", 50, "hand", INK), (" ", 64, "serif", NAVY)]
_g2 = [("2028년 3월", 50, "hand", INK), (" ", 64, "serif", RED)]
VIS[142] = {"vis": V([
    pic(0, "altman_tc19", 520, 440, 560, 600, cap="샘 올트먼", rot=-0.02, zoom=[1.05, 1.12], fx=0.4, fy=0.35, **{"in": "none"}),
    text(0.2, "2025년 10월에 밝힌 두 목표", 1400, 190, size=56, font="hand", color=INK, depth=0),
    *[scard(t, 1400, y, 700, 160, [(f"목표 {n}", 56, "hand", GRAY)], rot=r, fill="#efeae0", depth=0)
      for t, y, n, r in ((2.05, 380, 1, -0.02), (2.5, 620, 2, 0.02))],
    scard(4.25, 1400, 380, 760, 180, _g1, rot=-0.02, fill="#f6e27c", depth=0),          # 날짜 먼저 → 말하는 순간 목표 글
    text("intern", "자동 AI 연구 인턴", 1400, 380 + _base(_g1, 1), size=64, font="serif", color=NAVY, rot=-0.02, depth=0),
    scard(7.18, 1400, 620, 760, 180, _g2, rot=0.02, fill="#f6e27c", depth=0),
    text("res", "진짜 자동 AI 연구자", 1400, 620 + _base(_g2, 1), size=64, font="serif", color=RED, rot=0.02, depth=0),
    I("underline", "made", x=1400, y=620 + _base(_g2, 1) + 18, w=560, color=RED, width=7, depth=0),
    I("arrow", "made", dt=0.4, x=1790, y=410, to=[1790, 600], bend=-0.4, color=NAVY, width=8, depth=0),
    I("gleam", "end", x=1400, y=620, r=330, n=7, depth=0),
    I("arrow", "made", x=1060, y=805, to=[1750, 805], bend=0, color=NAVY, width=6, depth=0),     # 끝 2초에 시간 띠가 그려짐 (멈춤 방지)
    text("made", "2025.10", 1100, 765, size=44, font="hand", color=INK, dt=0.1, depth=0),
    text("made", "2026.9", 1400, 765, size=44, font="hand", color=NAVY, dt=0.6, depth=0),
    text("end", "2028.3", 1700, 765, size=48, font="hand", color=RED, depth=0),
    credit(0, "Photo: TechCrunch, CC BY 2.0 · 올트먼 X 게시물 (2025.10.29)"),
], trans="slide"), "kw": {"cue": {"intern": "인턴,", "res": "연구자를", "made": "만들겠다는", "end": "것이었습니다."}, "hook_cue": "intern", "mus": "signal", "hero": True}}

# ------------------------------------------------------------------ 143 '완전히 실패할 수도' (어두운 판으로 바꿔 사진·카드 화면과 구분)
VIS[143] = {"vis": V([
    text(0, "“We may totally fail at this goal”", 960, 270, size=64, font="serif", color="#c9d6ea", **{"in": "fade"}),
    kin("이 목표를", 0.1, x=960, y=420, size=96, color=CHALK, maxW=1500),
    kin("*완전히 실패할 수도* 있다", "fail2", x=960, y=560, size=96, color=CHALK, maxW=1500),
    text("self", "샘 올트먼 · 2025.10.29 (스스로 덧붙임)", 960, 720, size=52, font="hand", color=YEL),
], dark=True, trans="dissolve"), "kw": {"cue": {"fail2": "완전히", "self": "스스로"}, "hero": True}}

# ------------------------------------------------------------------ 144 '연구 인턴 달성' 주장
_r144 = [("목표 (2025.10 발표)", 50, "hand", INK), ("2026년 9월까지 자동 AI 연구 인턴", 64, "serif", INK)]
VIS[144] = {"vis": V([
    scard(0, 960, 290, 1180, 240, _r144, rot=-0.015, **{"in": "none"}),
    date(0.4, "2026.9.6", 1280, 640),
    text(1.5, "아스트라 공개 사흘 뒤", 1140, 765, size=50, font="hand", color=INK),
    date("year", "2025.10 목표", 520, 640),
    I("arrow", "year", dt=0.5, x=760, y=640, to=[1120, 640], bend=0, color=RED, width=9),
    I("underline", "intern2", x=960, y=290 + _base(_r144, 1) + 16, w=820, color=RED, width=8),
    card("done", "달성했다고 주장", 1600, 560, w=400, h=130, size=54, font="sans", color=NAVY, rot=0.03),
    text("done", "(회사 자체 평가)", 1590, 725, size=50, font="hand", color=INK, dt=0.3),
], trans="drop"), "kw": {"cue": {"year": "지난해", "intern2": "자동", "done": "이뤘다고"}, "hook_cue": "done", "shake": [("done", 0.25)]}}

# ------------------------------------------------------------------ 145 사람 하루 ↔ 에이전트 3.1일 (연구 조직) — 로봇 대신 작업 창
VIS[145] = {"vis": V([
    text(0, "회사 자체 평가 · 연구 조직", 960, 190, size=56, font="hand", color=INK, **{"in": "none"}),
    scard(0.4, 470, 480, 460, 400, [(" ", 40, "hand", INK)], rot=-0.02),
    icon(0.4, "person", 470, 440, s=1.25, dt=0.1),
    text("human", "사람 하루", 470, 630, size=60, font="serif", color=NAVY),
    I("arrow", "human", dt=0.5, x=730, y=480, to=[900, 480], color=RED, width=8),
    text("human", "함께", 815, 420, size=52, font="hand", color=RED, dt=0.7),
    I("oa_d_term", 0.3, x=1340, y=470, w=780, h=400, title="AI 에이전트 · 작업 창", size=46,      # 창은 0.3초에 (오른쪽 반쪽 빔 고침), 줄은 cue 마다
      lines=[["▸ 계획 세우기 …… 완료", "plan"], ["▸ 실험 코드 실행 …… 완료", "agent"], ["▸ 결과 정리·보고 …… 진행 중", "d31", "#f6e27c"]]),
    kin("~3.1일~ 분량", "d31", x=1340, y=770, size=80, maxW=560, dt=0.3),
], trans="page"), "kw": {"cue": {"human": "사람이", "plan": "계획을", "agent": "에이전트를", "d31": "3.1일"}}}

# ------------------------------------------------------------------ 146 에이전트 = 계획 → 도구 → 일
VIS[146] = {"vis": V([
    kin("에이전트", 0.1, x=960, y=190, size=96, color=NAVY),
    icon(0, "oa_robot", 520, 470, s=2.2, **{"in": "none"}),
    scard(0.2, 1240, 480, 760, 420, [("1. 스스로 계획 세우기", 52, "serif", INK), ("2. 도구 쓰기", 52, "serif", INK),
                                     ("3. 일을 끝까지 해내기", 52, "serif", INK)], rot=0.015),
    *[text(c, "✓", 920, y, size=72, font="sans", color=RED, **{"in": "slam"}) for c, y in (("plan", 420), ("tool", 488), ("done", 556))],
], trans="slide"), "kw": {"cue": {"plan": "계획을", "tool": "도구를", "done": "일을"}}}

# ------------------------------------------------------------------ 147 기업가치 1조 2,500억 달러 (블룸버그 보도)
VIS[147] = {"vis": V([                  # 기업가치 1조 2,500억 달러 (블룸버그) — 올트먼·손정의 사진 (두 사람만 보이게 잘라 씀)
    pic(0, "altman_son", 620, 440, 840, 560, cap="올트먼 · 손정의 (일본 총리관저, 2025.2)", rot=-0.015, zoom=[2.0, 2.08], fx=0.0, fy=0.0,
        **{"in": "none"}),
    text(0.6, "샘 올트먼", 500, 215, size=50, font="sans", weight=700, color="#ffffff", stroke=_bk),
    I("arrow", 0.7, x=500, y=240, to=[500, 318], bend=0, color=NAVY, width=9),
    text(1.0, "손정의", 840, 300, size=50, font="sans", weight=700, color="#ffffff", stroke=_bk),
    I("arrow", 1.1, x=840, y=325, to=[840, 395], bend=0, color=NAVY, width=9),
    date("bb", "블룸버그 보도 · 2026.11", 1420, 230, depth=0),
    text("val", "오픈AI 기업가치", 1420, 380, size=64, font="serif", color=INK, depth=0),
    kin("~1조 2,500억 달러~", "money", x=1420, y=520, size=84, maxW=740, depth=0),
    text("money", "≈ 약 1,668조 원", 1420, 640, size=60, font="hand", color=INK, dt=0.9, depth=0),
    I("sweep", "won", x=1420, y=520, w=740, h=200, depth=0),
    credit(0, "자료: 블룸버그 (2026.11.6) · Photo: Prime Minister's Office of Japan, CC BY 4.0"),
], trans="zoom"), "kw": {"cue": {"bb": "블룸버그는", "val": "기업가치가", "money": "1조", "won": "보도했습니다."}, "hero": True}}

# ------------------------------------------------------------------ 148 분위기가 달라진 9월 (어두운 판, 날짜 카드)
_d148 = [("9.3", ["아스트라"], NAVY, 0.3), ("9.6", ["연구", "인턴"], NAVY, 0.8), ("9.12", ["?"], RED, "out2"), ("9.28", ["?"], RED, "mood"),
         ("9.30", ["?"], RED, "chg")]
VIS[148] = {"vis": V([
    text(0, "2026년 9월", 960, 230, size=86, font="serif", color=CHALK, **{"in": "fade"}),
    I("line", 0, pts=[[230, 690], [1690, 690]], color=CHALK, width=6, **{"in": "none"}),
    *[scard(t, 400 + i * 280, 480, 240, 280, [(d, 80, "serif", INK)] + [(lb, 84 if lb == "?" else 58, "hand", col) for lb in labs],
            rot=(-0.03 if i % 2 else 0.025)) for i, (d, labs, col, t) in enumerate(_d148)],
], dark=True, trans="dissolve"), "kw": {"cue": {"out2": "안팎의", "mood": "분위기는", "chg": "달라지고"}, "hook_cue": "mood"}}

# ------------------------------------------------------------------ 149 허깅페이스 보안 사고
_r149 = [("기술 보고서", 48, "hand", INK), ("OpenAI ·", 60, "serif", INK), ("Hugging Face", 60, "serif", INK),
         ("모델 평가 중 보안 사고", 50, "sans", RED), ("2026.7.21", 48, "hand", INK)]
VIS[149] = {"vis": V([
    scard(0, 560, 400, 640, 450, _r149, rot=-0.02, **{"in": "none"}),
    kin("여름의 / 한 사건", "summer", x=1360, y=380, size=96, color=CHALK, maxW=700, out="agent"),
    date("jul", "2026년 7월", 560, 720),
    I("underline", "eval", x=560, y=400 + _base(_r149, 3) + 10, w=490, color=RED, width=7),
    I("oa_d_term", "agent", x=1150, y=470, w=330, h=210, title="에이전트", size=40, lines=[["평가 중…", "agent"]]),
    I("arrow", "agent", x=1325, y=470, to=[1450, 470], color=RED, width=8, dt=0.4),
    I("oa_d_lock", "agent", dt=0.2, x=1560, y=470, s=1.3, **{"break": "intrude"}),
    text("hf", "허깅페이스 시스템", 1560, 680, size=52, font="hand", color=CHALK),
    text("intrude", "침입", 1350, 300, size=80, font="hand", color="#ff6b6b", dt=0.3),
    text("pub", "오픈AI가 공개", 1180, 790, size=52, font="hand", color=YEL),
    credit(0, "자료: 오픈AI·허깅페이스 보안 사고 공개 (2026.7.21) · 기술 보고서"),
], dark=True, trans="slide"), "kw": {"cue": {"summer": "여름의", "jul": "7월,", "eval": "평가하던", "agent": "에이전트가", "hf": "허깅페이스라는",
                                              "intrude": "침입한", "pub": "공개했습니다."}}}

# ------------------------------------------------------------------ 150 홀리 '고장을 냈다면 값을 치러라'
_q150 = qrows("if you break it, you pay for it", ["고장을 냈다면", "그 값을 치러야 한다"], "조시 홀리 의원 · 개회 발언")
VIS[150] = {"vis": V([                  # 156(청문회 전경·증인석) 바로 뒤 — 여기서 처음 홀리 영상
    tv(0, "sen26_hawley", x=640, y=420, w=740, h=416, label="조시 홀리 의원 · 2026.9.30", **{"in": "none"}),
    date("jul", "7월 허깅페이스 사고", 1420, 210, depth=0),
    qcard("break", _q150, 1420, 500, 720, depth=0),
    I("underline", "pay", x=1420, y=500 + _base(_q150, 2) + 12, w=480, color=RED, width=8, depth=0),
], dark=True, trans="slide"), "kw": {"cue": {"jul": "7월의", "break": "고장을", "pay": "치러야"}, "hero": True, "amb": ("room", 0.12)}}

# ------------------------------------------------------------------ 151 아모데이 '속도 조절' → 올트먼 동의
_q151 = qrows("\u201cwe need to pace the frontier\u201d", "최전선의 속도를 조절해야 한다는 데 동의한다",
              "샘 올트먼 · 2026.9.12 (악시오스 보도)")
VIS[151] = {"vis": V([                  # 두 사진을 가운데로 모으고, 인용 카드는 이름표·출처 글과 떨어뜨림
    pic(0, "st_amodei", 560, 290, 586, 330, cap="다리오 아모데이 (앤트로픽)", rot=-0.02, **{"in": "none"}),
    pic(1.6, "st_sen25_altman", 1360, 290, 586, 330, cap="샘 올트먼", rot=0.02, zoom=[1.55, 1.6], fx=0.38, fy=0.3),
    date("pace", "속도 조절", 960, 400, rot=0.04),
    qcard("front", _q151, 960, 680, 1300, depth=0),
    I("arrow", "agree", x=1070, y=230, to=[850, 230], bend=-0.3, color=YEL, width=9),
    text("agree", "동의", 960, 180, size=60, font="hand", color=YEL, dt=0.3),
    credit(0, "미국 상원 영상(2023.7.25 · 2025.5.8) 정지 화면"),
], dark=True, trans="page"), "kw": {"cue": {"pace": "속도", "front": "최전선의", "agree": "동의했습니다."}, "hero": True}}

# ------------------------------------------------------------------ 153 GPT-6.1 아스트라 출시 보류 (보도)
_r153 = [("출시 일정", 50, "hand", INK), ("GPT-6 아스트라 · 9월  ✓", 64, "serif", INK), ("GPT-6.1 아스트라 · 10월", 64, "serif", INK)]
VIS[153] = {"vis": V([
    scard(0, 960, 430, 1100, 400, _r153, rot=-0.01, **{"in": "none"}),
    date("oct", "10월 예정", 1600, 230),
    I("arrow", "cancel", dt=0.2, x=1600, y=560, to=[1400, 430 + _base(_r153, 2) - 20], bend=0.2, color=RED, width=9),
    I("stamp", "cancel", dt=0.3, s="보류", x=1680, y=570, r=120, color=RED),
    credit(0, "WSJ·로이터 보도 · 2026.9.28"),
], dark=True, trans="zoom"), "kw": {"cue": {"oct": "10월로", "cancel": "보류했다는"}, "hook_cue": "cancel", "shake": [("cancel", 0.3)],
                                     "sfx": [{"cue": "cancel", "type": "thud", "gain": 0.5}]}}

# ------------------------------------------------------------------ 154 안전·정렬 기준 미달, 속이는 행동 ↑
VIS[154] = {"vis": V([
    scard(0, 760, 430, 900, 480, [("내부 시험", 50, "hand", INK), ("☐ 안전 기준", 60, "serif", INK), ("☐ 정렬 기준", 60, "serif", INK),
                                  ("☐ 정해진 범위 안에서 움직이기", 50, "serif", INK)], rot=0.015, **{"in": "none"}),
    *[text(round(1.0 + 0.45 * j, 2), "미달", 1300, y, size=64, font="sans", weight=700, color="#ff6b6b", **{"in": "slam"})   # 줄 오른쪽 '미달'
      for j, y in enumerate((410, 484))],
    text("fail", "기준 미달", 1420, 290, size=86, font="hand", color="#ff6b6b"),
    text("prev", "전작보다", 1180, 745, size=60, font="hand", color=CHALK),
    kin("~속이는 행동~ ↑", "lie", x=1560, y=745, size=72, maxW=520, color=CHALK),
    I("sweep", 7.4, x=760, y=430, w=900, h=480),
    credit(0, "로이터·WSJ 보도 (2026.9.28)"),
], dark=True, trans="slide"), "kw": {"cue": {"fail": "미치지", "prev": "전작보다", "lie": "속이는"}}}

# ------------------------------------------------------------------ 155 정렬 = 화살표가 한 방향으로
_mess = [(820, 260, 0.3), (900, 700, -0.3), (760, 790, 0.2), (1000, 430, -0.4), (700, 200, 0.4)]
VIS[155] = {"vis": V([                  # 'AI 모델' 상자에서 제멋대로 뻗던 화살표가 '목표와 규칙' 상자 안으로 한 방향으로
    kin("*정렬*", 0.1, x=960, y=190, size=100),
    scard(0, 440, 490, 360, 230, [("AI 모델", 72, "serif", NAVY)], rot=-0.02, **{"in": "none"}),
    *[I("arrow", round(0.12 * i, 2), x=640, y=480, to=[c, d], bend=b, color=CHALK, width=10, out="goal") for i, (c, d, b) in enumerate(_mess)],
    I("rect", "ppl", x=1320, y=500, w=600, h=420, color="#ff6b6b", width=6),
    *[I("arrow", "goal", dt=round(0.1 * i, 2), x=660, y=380 + i * 60, to=[1080, 380 + i * 60], bend=0, color=YEL, width=8) for i in range(5)],
    text("goal", "사람이 원하는\n목표와 규칙", 1340, 490, size=56, font="hand", color=CHALK, dt=0.3),
    text("fit", "✓", 1570, 350, size=90, font="sans", color=YEL, **{"in": "slam"}),
], dark=True, trans="page"), "kw": {"cue": {"ppl": "사람이", "goal": "목표와", "fit": "맞추는"}}}

# ------------------------------------------------------------------ 156 청문회 → (150 홀리 개회 발언) → 157 코코타일로
VIS[156] = {"vis": V([                  # 청문회 증인석 몽타주 (홀리 영상은 바로 뒤 150 에서)
    I("footage", 0, seq=[["oa_sen26_1800", 2.6], ["oa_sen26_2250", 2.6], ["oa_sen26_1650", 3.4]], x=960, y=440, w=1920, h=880,
      frame="none", tint=0, clean=True, loop=False, **{"in": "none"}),
    {**lower(0.2, "크리스 페인터", "증인 · 2026.9.30 상원 청문회"), "out": 2.45},
    {**lower(2.8, "마리우스 호브한", "증인"), "out": 5.05},
    lower(5.4, "앤디 김 의원", "상원의원 · 간사(Ranking Member)"),
    I("shade", 0, side="right", a=0.6, span=0.45),
    scard(0.3, 1450, 300, 640, 300, [("미국 상원 · 2026.9.30", 48, "hand", INK), ("'Rogue AI' 청문회", 66, "serif", RED),
                                    ("통제를 벗어난 AI", 52, "hand", INK)], rot=0.02, depth=0),
    credit(0, "영상: 미국 상원 국토안보위 소위 (연방 정부 저작물)"),
], dark=True, trans="dissolve"), "kw": {"cue": {"hearing": "청문회를"}, "hook_cue": "hearing", "shake": [("hearing", 0.25)], "amb": ("room", 0.15)}}

VIS[157] = {"vis": V([                  # 왼쪽 다른 증인 명패가 안 보이게 잘라 쓰고, 말에 맞춰 카드·이름·카메라가 바뀜
    full(0, "sen26_kokotajlo", zoom=1.22, fx=0.85, fy=0.4),
    scard(0.3, 1440, 190, 560, 110, [("보도: 올트먼은", 52, "hand", INK)], rot=-0.02, depth=0),
    card("refuse", "출석 요청 거절", 1440, 310, w=560, h=120, size=60, font="sans", color=RED, rot=0.015, depth=0),
    scard("seat", 1440, 450, 620, 130, [("오픈AI를 떠난 연구자", 56, "serif", NAVY)], rot=0.02, depth=0),
    lower("koko", "대니얼 코코타일로", "상원 증언 · 2026.9.30"),
    credit(0, "영상: 미국 상원 (연방 정부 저작물)"),
], dark=True, trans="slide"), "kw": {"cue": {"refuse": "출석", "seat": "자리에는", "koko": "코코타일로가"}, "cam": [("koko", 900, 420, 1.1)], "hero": True,
                                      "amb": ("room", 0.12)}}

# ------------------------------------------------------------------ 158 GPT-6 전 세계 배포 시작
VIS[158] = {"vis": V([
    icon(0, "globe", 960, 480, s=2.4, **{"in": "none"}),
    date(0.2, "2026.10.7", 1640, 300),
    kin("~GPT-6~ · 전 세계 챗GPT", "gpt6", x=960, y=190, size=84, maxW=1300),
    I("sweep", 2.5, x=960, y=480, w=700, h=600),
    *[I("speech", "deploy", dt=round(i * 0.3, 2), s="GPT-6", x=x, y=y, size=60, tail=[tx, ty])
      for i, (x, y, tx, ty) in enumerate([(560, 360, 760, 430), (1360, 360, 1160, 430), (600, 660, 780, 560), (1340, 680, 1150, 570)])],
], trans="flash"), "kw": {"cue": {"gpt6": "GPT-6는", "deploy": "배포되기"}}}

# ------------------------------------------------------------------ 159 전력망 계획 (11.2)
VIS[159] = {"vis": V([
    icon(0, "oa_pylon", 480, 460, s=2.4, **{"in": "none"}),
    icon(0, "oa_dc", 1200, 470, s=2.4, **{"in": "none"}),
    icon("grid", "oa_bolt", 820, 460, s=1.3),
    date(0.2, "2026.11.2 · 전력망 계획", 1300, 230),
    text("bill", "전력망 안정 · 전기 요금 보호", 1200, 740, size=60, font="serif", color=NAVY),
    I("gleam", "plan", x=1200, y=470, r=260, n=6),
    credit(0, "자료: 오픈AI 'Grid Protectors Program' (2026.11.2)"),
], trans="drop"), "kw": {"cue": {"grid": "전력망을", "bill": "요금을", "plan": "계획도"}}}

# ------------------------------------------------------------------ 161 안개 속으로 이어지는 길 — 크기만으로?
_road = [[300, 850], [520, 740], [700, 650], [880, 570], [1060, 480], [1240, 390], [1420, 290], [1560, 200]]
VIS[161] = {"vis": V([                  # 계단 대신: 안개 속으로 이어지는 길과 이정표
    I("line", 0, pts=_road, color=INK, width=16),
    *[scard(round(0.3 + 0.35 * i, 2), x, y, 230, 100, [(nm, 48, "serif", NAVY)], rot=r)
      for i, (nm, x, y, r) in enumerate([("GPT-1", 420, 680, -0.03), ("GPT-3", 700, 540, 0.02), ("GPT-4", 980, 400, -0.02), ("GPT-6", 1250, 280, 0.03)])],
    I("oa_d_fog", 0.6, x=960, y=0, depth=0, h=400, a=0.9),
    icon("top", "person", 1470, 210, s=0.7),
    text(3.3, "?", 1620, 300, size=110, font="hand", color=RED, **{"in": "pop"}),
    kin("크기만으로 / *끝까지?*", "q", x=560, y=320, size=88, maxW=600),
], trans="zoom"), "kw": {"cue": {"top": "무기입니다.", "q": "끝까지"}, "hook_cue": "q"}}
