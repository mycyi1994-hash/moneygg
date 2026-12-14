"""오픈AI 편 화면 — 담당 E: 비트 162~220 (6장 '그런데' · 결말 · 다음 편 예고).

흐름: 올트먼 자신의 말(2023 MIT '거대 모델의 시대는 끝나 간다') ↔ 2년 뒤 667조 원 → 비용 1/10·계산 쓰는 곳 → 에포크 GPT-5/6 →
스케일링 직선의 근거 → 수츠케버(뉴립스 2024 '사전학습은 끝날 것'·'인터넷은 하나'·화석 연료·드와케시 2025 '연구의 시대'·일반화) →
벽 ② 전기(상원 2025 '지능의 비용 = 에너지의 비용'·NASA 밤 불빛·전력 막대) → 벽 ③ 크기의 그늘(보안 사고·속도 조절·아스트라 취소·
상원 2023) → 다른 길(SSI·르쿤 AMI 랩스·지니 3·하사비스) → 전부인가 일부인가 → 계단 → 애빌린 → 믿음의 대결 → 크기·전기·믿음 →
열린 질문 → 첫 화면(애빌린 2024.1 빈 들판 + 휴대폰 자판 커서) → 2026 위성 → 다음 편 엔비디아.
앞 장 그림 다시: 휴대폰 자판(173·189·219) · 손잡이 세 개(179·180) · 10배 계단(195·198·211) · 1장 전력 막대(194) ·
3장 로그 직선(170) · 10억 낱말 vs 수백 배(188) · 첫머리 크기·전기·믿음 카드(216) · 첫 화면 위성(218·219).
진짜 자료: 백악관 2025.1.21(wh_altman, 작은 TV) · 상원 2025(sen25_open) · 상원 2023 정지 화면 · NASA 밤 불빛 · Sentinel-2 타임랩스 ·
사진(올트먼 2022·2025, 수츠케버 2014, 르쿤 2026, 다우닝가 2023). 지니 3 는 구글 자료라 화면 인용 없이 글 카드 + 선 그림만.
음악: 162 winter(대본) → 171 wonder → 181 signal → 190 signal(전기) → 195 winter(그늘) → 199 breakthrough(다른 길) → 211 wonder(대본) →
217 stop(마지막 질문 직전 정적) → 218 wonder → 219 outro(대본).
새 그림 = web/scenes/paper_openai_e.js (oa_e_split·funnel·drum·ride·chain·shadow·box·world·frames·stones·pie).
"""

from __future__ import annotations

from ._kit import chapter
from ._oa import (GRAY, INK, NAVY, RED, WHITE, YEL, V, I, card, credit, date, full, icon, kin, knobs, lower, phone, pic, stairs,
                  still, tv)
from ._oa import scard as _scard0
from ._oa import text as _text0
from ._oa_assets import IMAGES

# 이 구간에서 새로 쓰는 실물 (메인이 _oa_assets._LOCAL 로 옮기면 지워도 됨)
IMAGES.setdefault("e_epoch_p1", "assets/img/oa_e_epoch_data_p1.jpg")   # 빌랄로보스 외, arXiv 2211.04325v2 첫 쪽 (CC BY 4.0)

DARK = "#3d3a35"      # 보조 글 색 (연한 회색 대신 진하게)


def _rows(rows):
    """카드 줄: 손글씨 48px 이상 · 다른 글꼴 40px 이상 · 회색은 진한 색으로."""
    out = []
    for s, sz, f, c in rows:
        sz = max(sz, 48) if f == "hand" else max(sz, 40)
        out.append((s, sz, f, DARK if c == GRAY else c))
    return out


def scard(t, x, y, w, h, rows, **kw):
    rows = _rows(rows)
    return _scard0(t, x, y, w, max(h, round(sum(r[1] * 1.22 for r in rows) + 40)), rows, **kw)


def text(t, s, x, y, size=64, font="serif", color=INK, **kw):
    return _text0(t, s, x, y, size=max(48, size), font=font, color=DARK if color == GRAY else color, **kw)

CHALK = "#efece3"
BRICK = "#a5523f"
SAT = "Contains modified Copernicus Sentinel data 2024–2026"
NASA = "NASA's Scientific Visualization Studio (SVS 5634)"
DEC = {"xr": [0, 7], "yr": [0.3, 5], "log": True,
       "xt": [[0, "1"], [2, "100"], [4, "1만"], [6, "100만"]], "yt": [[0.5, "0.5"], [1, "1"], [2, "2"], [4, "4"]]}
ILYA = {"zoom": [2.5, 2.62], "fx": 0.6, "fy": 0.63}            # 2014 스탠퍼드 패널 넷째 자리(회색 티셔츠) = 수츠케버
LECUN = {"zoom": [1.5, 1.6], "fx": 0.2, "fy": 0.48}            # 2026 비바테크: 왼쪽 안경 쓴 사람 = 르쿤


def qc(t, x, y, w, rows, pad=100, **kw):
    """인용 카드 + 줄마다 글자 바닥선 y (밑줄·형광펜 자리). rows = [(글, 크기, 글꼴, 색)…]."""
    rows = _rows(rows)
    hs = [r[1] * 1.22 for r in rows]
    acc, ys = -sum(hs) / 2, []
    for hh in hs:
        ys.append(round(y + acc + hh * 0.78))
        acc += hh
    return scard(t, x, y, w, round(sum(hs) + pad), rows, **kw), ys


def uline(t, x, y, s, size, color=RED, **kw):
    """글 s(크기 size) 아래 밑줄 — 폭은 글자 수로 어림."""
    return I("underline", t, x=x, y=y + 14, w=min(1100, round(len(s) * size * 0.9)), color=color, width=7, **kw)


def hl(t, x, y, s, size, **kw):
    """글 s 위 노란 형광펜 (바닥선 y 기준)."""
    return I("marker", t, x=x, y=y - round(size * 0.3), w=min(1100, round(len(s) * size * 0.92)), color=YEL, width=round(size * 0.8),
             ma=0.55, **kw)


def edge_out(it):
    """같은 group 다음 비트로 넘어가기 직전(비트 끝 0.3초)에 흐려지며 사라짐."""
    it["out"] = "end"
    return it


VIS: dict[int, dict] = {}


def put(i: int, items: list, kw: dict | None = None, **vkw) -> None:
    VIS[i] = {"vis": V(items, **vkw), "kw": kw or {}}


# ================================================================== 162 장 표지 '그런데' (비트 내내 깨끗하게) + 올트먼 자신도
put(162, chapter("6장", "그런데", "크기만으로 충분할까?") + [
    I("gleam", "lim", x=960, y=400, r=360, n=8, color=YEL),
    text("say", "올트먼 자신도 말한 크기의 한계", 960, 775, size=58, font="hand", color=CHALK, enter="wipe", w=900),
], {"cue": {"lim": "크기의", "say": "말한"}, "cam": [("lim", 960, 430, 1.07, 2.6)]}, dark=True, trans="burn")

# ================================================================== 163~164 2023 MIT '거대 모델의 시대는 끝나 간다'
_q1, _y1 = qc("said", 1290, 400, 900, [("“…giant, giant models”", 48, "serif", NAVY), ("거대한 모델의 시대는", 58, "serif", INK),
                                        ("끝나 가고 있다", 76, "serif", RED), ("와이어드 2023.4.17", 48, "hand", DARK)], depth=0)
put(163, [
    pic(0, "altman22", 500, 440, 520, 660, cap="샘 올트먼", rot=-0.02, zoom=[1.0, 1.16], fx=0.45, fy=0.32, kb=8, **{"in": "none"}),
    card(0.3, "2023년 4월", 1290, 330, w=520, h=150, size=80, font="hand", fill="#f6e27c", rot=-0.03, depth=0, out="said"),
    card("mit", "MIT 행사에서", 1290, 520, w=560, h=150, size=74, font="serif", color=NAVY, rot=0.02, depth=0, out="said"),
    _q1,
    hl("giant", 1290, _y1[1], "거대한 모델의 시대는", 58, depth=0),
    uline("end", 1290, _y1[2], "끝나 가고 있다", 76, depth=0),
], {"cue": {"mit": "MIT의", "said": "말했습니다.", "giant": "거대한,", "end": "끝나"}, "hook_cue": "end", "shake": [("end", 0.3)],
    "hero": True}, group="e_mit", trans="page")

_q2, _y2 = qc("other", 1290, 730, 900, [("“We'll make them better in other ways.”", 44, "serif", NAVY),
                                         ("다른 방법으로 더 좋게", 60, "serif", INK)], pad=70, depth=0, rot=0.01)
put(164, [
    _q2,
    hl("other", 1290, _y2[1], "다른 방법으로", 60, depth=0, dt=0.3),
    I("sweep", "model", x=1290, y=730, w=900, h=180, a=0.4, depth=0),
], {"cue": {"other": "다른", "model": "모델을"}}, group="e_mit")

# ================================================================== 165 2년 뒤 스타게이트 맨 앞
put(165, [
    tv(0, "wh_altman", x=620, y=420, w=800, h=450, label="2025.1.21 백악관 · 스타게이트 발표", **{"in": "none"}),
    kin("*2년이 채 안 돼*", 0.2, x=1530, y=220, size=80, depth=0, maxW=620),
    I("num", "won", v=667, v0=0, roll=0.9, x=1530, y=430, size=130, color=RED, suf="조 원", depth=0),
    text("won", "5,000억 달러 · 4년", 1530, 540, size=50, font="hand", color=INK, depth=0, dt=0.5),
    card("front", "맨 앞에 선 올트먼", 1530, 690, w=480, h=120, size=54, font="serif", color=NAVY, rot=-0.02, depth=0),
    credit(0, "백악관 영상 (2025.1.21)"),
], {"cue": {"won": "667조", "front": "맨"}, "amb": ("room", 0.12)}, trans="slide")

# ================================================================== 166 말이 바뀐 걸까, 방법이 바뀐 걸까
put(166, [
    icon(0, "scale", 960, 520, 2.6, enter="pop"),
    card("talk", "말이 바뀌었다", 540, 400, w=460, h=140, size=60, font="serif", color=INK, rot=-0.03),
    card("how", "방법이 바뀌었다", 1380, 400, w=500, h=140, size=60, font="serif", color=RED, rot=0.03),
    text("or", "?", 960, 250, size=200, color=RED, enter="slam"),
], {"cue": {"talk": "말이", "or": "아니면", "how": "방법이"}, "hook": True, "hook_cue": "or", "shake": [("or", 0.3)]}, trans="drop")

# ================================================================== 167 세 가지 관찰 — 비용 12개월마다 1/10 (올트먼 사진)
_obs, _yo = qc("same", 700, 450, 1000, [("② 같은 수준의 AI를 쓰는 비용은", 58, "serif", INK), ("12개월마다 약 1/10", 84, "serif", RED)],
               pad=70, rot=0.01)
put(167, [
    scard(0, 700, 220, 1000, 130, [("Three Observations · 샘 올트먼 블로그 · 2025.2", 48, "serif", NAVY)], rot=-0.01, **{"in": "none"}),
    pic("blog", "altman_tc19", 1520, 390, 340, 420, cap="샘 올트먼", rot=0.02, out="cheap"),
    *[scard("obs", 450 + 250 * j, 470, 200, 150, [(n, 96, "serif", RED if j == 1 else DARK)], rot=(-0.04, 0.02, 0.04)[j], dt=0.25 * j,
            out="same") for j, n in enumerate(["①", "②", "③"])],
    text("cost", "12개월마다", 1520, 700, size=60, font="hand", color=RED, out="cheap"),
    _obs,
    I("marker", "cost", x=700, y=_yo[1] - 25, w=700, color=YEL, width=67, ma=0.55, dt=0.2),
    I("line", "fall", pts=[[300, 820], [1020, 820]], color=INK, width=4),
    I("bar", "fall", x=420, y=820, w=150, h=170, color=NAVY, val="1", vs=56),
    I("bar", "fall", x=660, y=820, w=150, h=17, color=NAVY, val="1/10", vs=56, dt=0.5),
    I("bar", "fall", x=900, y=820, w=150, h=4, color=NAVY, val="1/100", vs=56, dt=1.0),
    scard("cheap", 1520, 330, 560, 110, [("값이 싸지면 → 더 많이 쓴다", 50, "hand", RED)], rot=0.02, depth=0),
    I("people", "many", x=1520, y=590, n=15, cols=5, gap=105, ps=0.55, step=0.12),
    I("text", "blog", s="Photo: TechCrunch (2019), CC BY 2.0", x=1800, y=856, size=28, font="sans", color=GRAY, align="right", depth=0,
      z=8, out="cheap"),       # 출처는 사진과 함께 사라짐 (2차 평가: 사진이 빠진 뒤 출처만 남던 것)
], {"cue": {"blog": "블로그", "obs": "관찰을", "same": "같은", "cost": "12개월마다", "fall": "떨어지고,", "cheap": "값이", "many": "많이"}},
    group="e_obs", trans="page")

# ================================================================== 168 계산을 쓰는 곳: 학습 | 사용
put(168, [
    I("oa_e_split", 0, x=760, y=380, w=860, h=320, split="many", grow="much", gf=0.35,
      subs=["모델 하나 키우기", "더 많은 사람이 더 많이"], **{"in": "none"}),
    scard("think", 1600, 380, 420, 220, [("답하기 전에", 52, "serif", INK), ("오래 생각하기", 60, "serif", RED), ("o1 · 2024.9", 48, "hand", DARK)],
          rot=0.03, enter="slam"),
    icon("think", "hourglass", 1600, 190, 0.8, enter="pop", dt=0.2),
    kin("~계산을 쓰는 곳~이 / 넓어졌다", "where", x=960, y=730, size=66, maxW=1300),
    I("sweep", "maybe", x=1180, y=380, w=1300, h=360, a=0.4),
], {"cue": {"many": "많은", "much": "많이", "think": "답하기", "where": "계산을", "maybe": "넓어진"}}, trans="zoom")

# ================================================================== 169 에포크: GPT-5 는 덜, GPT-6 는 다시 가장 크게 (추정)
_ep, _ = qc(0, 960, 255, 1100, [("“…but GPT-6 probably won't”", 48, "serif", RED), ("에포크 AI 분석 · 2025.9.26", 48, "hand", DARK)],
            pad=60, **{"in": "none"})


def _gc(t, x, name, sub, col, **kw):
    return scard(t, x, 600, 420, 230, [(name, 58, "serif", INK), (sub, 48, "hand", col)], **kw)


put(169, [
    _ep,
    _gc(0.3, 420, "GPT-4.5", "2025.2 · 큰 계산", DARK, rot=-0.02),
    I("arrow", "g5", x=650, y=600, to=[730, 600], color=INK, width=6),
    _gc("g5", 960, "GPT-5", "계산을 덜 씀", NAVY, rot=0.01),
    I("arrow", "g6", x=1190, y=600, to=[1270, 600], color=INK, width=6),
    _gc("g6", 1500, "GPT-6 아스트라", "다시 가장 큰 계산", RED, rot=0.02),
    card("real", "에포크 AI 추정", 1500, 790, w=380, h=90, size=50, font="hand", color=DARK, rot=-0.02),
    I("gleam", "big", x=1500, y=600, r=260, n=8, color=YEL),
    text("not", "다음엔 다를 것 — 에포크 예상", 1500, 430, size=44, font="hand", color=NAVY, enter="wipe", w=600),
    text("era", "'거대한 모델의 시대'도 아직", 960, 200, size=58, font="hand", color=RED, enter="wipe", w=900),
    credit(0, "에포크 AI (CC BY) — 추정"),
], {"cue": {"g5": "GPT-5가", "g6": "GPT-6는", "real": "추정으로는", "big": "가장", "era": "거대한", "not": "그렇지"}, "hook": True, "hook_cue": "g6", "shake": [("g6", 0.3)],
    "sfx": [{"cue": "big", "type": "thud", "gain": 0.5}]}, trans="flash")

# ================================================================== 300 o1: 답하기 전에 더 오래 생각 (2024.9.12)
_o1, _ = qc("o1", 1330, 775, 900, [("“spend more time thinking before they respond”", 44, "serif", NAVY)], pad=50, depth=0)   # 풍선 아래로 (겹침 막기)
put(300, [
    scard(0.1, 430, 170, 640, 120, [("1년 전의 조짐", 72, "serif", RED)], rot=-0.02, depth=0, out="ans"),
    I("oa_e_think", 0.3, x=820, y=480, w=700, h=360, grow="long", tail=[-500, 170]),   # 큰 풍선을 처음부터 (작은 그림만 막기), 막대는 '오래'에서
    icon(0.3, "oa_robot", 290, 680, 2.0, enter="pop"),
    text("ans", "답하기 전에", 820, 430, size=60, font="hand", color=NAVY),
    date("year", "2024.9 · 오픈AI", 1420, 200, depth=0),
    scard("o1", 1420, 400, 420, 200, [("o1", 130, "serif", NAVY)], rot=-0.02, depth=0, enter="slam"),
    _o1,
], {"cue": {"long": "오래", "o1": "o1", "year": "2024년", "ans": "답하기"}, "hook": True, "hook_cue": "o1", "shake": [("o1", 0.3)]}, trans="slide")

# ================================================================== 301 생각할수록 더 잘 푼다 (개념 그림) → 세 손잡이 + 네 번째 손잡이 '생각하는 시간'
_box301 = [330, 230, 1330, 700]
put(301, [
    I("chart", 0, t2=1.8, box=_box301, data=[[0, 1.0], [1, 1.9], [2, 2.9], [3, 3.8], [4, 4.8]], xr=[0, 4.3], yr=[0, 5.5], color=RED, width=10,
      label="개념 그림 — 생각하는 시간(10배 눈금)이 늘수록 정답이 늘어남", xt=[[0, "1"], [2, "100"], [4, "1만"]], yt=[],
      fill="rgba(138,55,58,0.10)", out="learn", **{"in": "none"}),
    text(0.2, "생각하는 시간 →", 830, 780, size=50, font="hand", color=NAVY, out="learn"),
    scard(0.4, 1620, 300, 460, 170, [("어려운 문제", 58, "serif", INK), ("더 잘 푼다", 64, "serif", RED)], rot=0.03, out="learn"),
    scard("hard", 1620, 560, 460, 150, [("오픈AI o1 발표", 50, "serif", NAVY), ("2024.9.12", 48, "hand", DARK)], rot=-0.02, out="learn"),
    scard("learn", 760, 450, 900, 540, [(" ", 40, "serif", INK)], rot=-0.01, depth=0),     # 손잡이 뒤 큰 종이 판 (작은 그림만 막기)
    knobs("learn", x=760, y=420, s=1.1, gap=360, spin=0.5),
    text("learn", "학습할 때", 760, 180, size=58, font="hand", color=NAVY),
    text("ans", "답할 때", 1560, 180, size=58, font="hand", color=RED),
    icon("ans", "oa_knob", 1560, 376, 1.43, enter="slam"),
    text("ans", "생각하는 시간", 1560, 519, size=58, font="serif", color=RED, dt=0.2),
    icon("ans", "hourglass", 1560, 640, 0.9, enter="pop", dt=0.3),
    kin("*네 번째 손잡이*", "four", x=960, y=740, size=76),
], {"cue": {"hard": "어려운", "learn": "학습할", "ans": "답할", "four": "네"}}, trans="zoom")

# ================================================================== 171~172 믿음을 처음 세운 사람 → 뉴립스 2024 (인용 중심)
ILYA_FACE = {"img": "sutskever", "zoom": [7.2, 7.6], "fx": 0.607, "fy": 0.6, "sat": 0.75}   # 2014 패널 넷째 자리 얼굴 확대
put(171, [
    edge_out(kin("믿음을 / ~처음부터 밀어붙인~ / 사람", 0.1, step=0.25, x=760, y=380, size=110, color=WHITE)),
    I("sweep", "first", x=760, y=380, w=900, h=480, band=180, a=0.35),
    edge_out(I("oa_e_pic", "who", x=1560, y=430, w=360, h=360, round=True, kb=6, caption="", **ILYA_FACE, **{"in": "pop"})),
    edge_out(text("who", "일리야 수츠케버", 1560, 720, size=60, font="hand", color=YEL, dt=0.2)),
    edge_out(text("who", "2014년 사진", 1560, 790, size=48, font="sans", color=CHALK, dt=0.3)),
], {"cue": {"first": "처음", "who": "사람에게서"}, "hook_cue": "first", "shake": [("first", 0.3)], "mus": "wonder", "hero": True},
    group="e_ilya", dark=True, trans="tear")

_en, _ye = qc(0.3, 820, 400, 1240, [("“…will unquestionably end.”", 64, "serif", NAVY)], pad=70)
_ko, _yk = qc("ko", 820, 650, 1040, [("우리가 아는 사전학습은", 56, "serif", INK), ("틀림없이 끝날 것", 84, "serif", RED)], pad=60, rot=-0.01)
put(172, [
    date(0.1, "2024.12.13 · 뉴립스", 520, 200),
    scard("stage", 1250, 200, 600, 120, [("세계 최대 AI 학회의 무대", 48, "serif", NAVY)], rot=0.02, depth=0),
    I("oa_e_pic", 0, x=1620, y=470, w=260, h=260, round=True, kb=8, caption="", **ILYA_FACE, **{"in": "none"}),
    text(0, "일리야 수츠케버", 1620, 660, size=48, font="hand", color=YEL, enter="none"),
    _en,
    hl("firm", 820, _ye[0], "will unquestionably end", 60),
    _ko,
    uline("sure", 820, _yk[1], "틀림없이 끝날 것", 84),
], {"cue": {"stage": "뉴립스의", "firm": "단호하게", "ko": "우리가", "sure": "틀림없이"}, "hero": True}, group="e_ilya", dark=True)

# ================================================================== 173 사전학습 = 인터넷 글을 읽혀 다음 낱말 맞히기
put(173, [
    I("oa_e_funnel", 0, x=560, y=470, w=520, n=14, **{"in": "none"}),
    card("web", "인터넷의 글", 560, 790, w=380, h=110, size=54, font="serif", color=NAVY, rot=-0.02),
    kin("_사전학습_", 0.2, x=975, y=752, size=84),
    phone(0.4, text_s="오늘 저녁 메뉴는", chips=(("김치찌개", "guess"), ("치킨", "guess"), ("뭐야", "guess")), x=1400, y=450, w=330,
          typeT="next", size=34),
    I("arrow", "guess", x=700, y=690, to=[1180, 560], bend=-0.25, color=RED, width=7),
], {"cue": {"web": "인터넷의", "next": "다음", "guess": "맞히게"}}, trans="slide")

# ================================================================== 174 계산은 늘지만 데이터는 아니다 (개념 그림)
_box = [380, 230, 1380, 710]
put(174, [
    I("chart", 0, t2=1.6, box=_box, data=[[2012, 0.6], [2016, 2.2], [2020, 4.6], [2024, 7.4], [2028, 9.6]], xr=[2012, 2028], yr=[0, 10],
      color=RED, width=9, label="개념 그림 — 시간이 지날수록 늘어난 양", xt=[[2012, "2012"], [2020, "2020"], [2028, "2028"]], yt=[],
      fill="rgba(138,55,58,0.12)"),
    icon(0.3, "oa_gpu", 1600, 230, 0.9, enter="pop", depth=0),
    icon(0.6, "oa_books", 1600, 540, 0.9, enter="pop", depth=0),
    text("comp", "계산 ↑", 1600, 360, size=72, font="serif", color=RED, depth=0),
    I("chart", "data", t2=2.0, box=_box, data=[[2012, 0.6], [2016, 2.6], [2020, 4.7], [2024, 5.6], [2028, 5.9]], xr=[2012, 2028],
      yr=[0, 10], color=NAVY, width=9, xt=[], yt=[], fill="rgba(40,65,97,0.14)"),
    text("data", "데이터 →", 1600, 680, size=72, font="serif", color=NAVY, depth=0),
    scard("not", 1170, 560, 320, 100, [("거의 제자리", 52, "hand", NAVY)], rot=-0.03),
], {"cue": {"comp": "계산은", "data": "데이터는", "not": "않다는"}}, trans="page")

# ================================================================== 175 인터넷은 하나뿐 (NASA 밤 불빛 지구)
put(175, [
    full(0, "nasa_asia", zoom=1.5),
    I("shade", 0, side="all", a=0.15, depth=0),
    scard(0.2, 520, 210, 560, 110, [("수츠케버 · 뉴립스 2024.12", 50, "hand", INK)], fill="#f6e27c", rot=-0.03, depth=0),
    text("peak", "데이터의 정점", 520, 360, size=76, font="hand", color=YEL, rot=-0.04, depth=0),
    kin("*인터넷은* 하나뿐이다", "one", step=0.2, x=960, y=650, size=110, color=WHITE, depth=0),
    text("one", "“There's only one internet.”", 960, 760, size=52, font="serif", color=CHALK, dt=0.8, depth=0),
    credit(0, NASA),
], {"cue": {"peak": "정점에", "one": "인터넷은"}, "hook_cue": "one", "shake": [("one", 0.3)],
    "cam": [("peak", 960, 420, 1.06, 2.0)]}, dark=True, trans="zoom")

# ================================================================== 176~177 데이터 = AI 의 화석 연료 → 약 1년 뒤 '분명히 유한하다'
put(176, [
    I("oa_e_drum", 0, x=600, y=460, label="데이터", drain="use", ddur=2.6, **{"in": "none"}),
    edge_out(kin("AI의 / ~화석 연료~", "fossil", step=0.22, x=1360, y=340, size=104, depth=0)),
    edge_out(scard("again", 1360, 620, 640, 170, [("한 번 다 쓰면", 50, "serif", INK), ("다시 만들기 어렵다", 56, "serif", RED)], rot=-0.02,
                   depth=0)),
], {"cue": {"fossil": "화석", "use": "쓰면", "again": "다시"}, "amb": ("machine", 0.1)}, group="e_fossil", bg="desk", trans="slide")

_q4, _y4 = qc(0.3, 1340, 450, 820, [("“The data is very clearly finite.”", 46, "serif", NAVY), ("데이터는 분명히 유한하다", 58, "serif", INK),
                                     ("수츠케버", 48, "hand", DARK)], depth=0)
put(177, [
    scard(0.1, 1340, 220, 760, 110, [("약 1년 뒤 · 2025.11 드와케시 팟캐스트", 48, "hand", INK)], fill="#f6e27c", rot=-0.02, depth=0),
    _q4,
    uline("fin", 1340, _y4[1], "데이터는 분명히 유한하다", 58, depth=0),
    scard("again", 1640, 640, 240, 110, [("유한", 66, "serif", RED)], rot=-0.08, depth=0, enter="slam"),
], {"cue": {"fin": "유한하다고", "again": "강조했습니다."}, "hook": True, "hook_cue": "fin", "shake": [("fin", 0.3)]},
    group="e_fossil", bg="desk")

# ================================================================== 178 에포크: 공개된 사람 글을 2026~2032 사이 다 씀 (개념 그림)
put(178, [      # 실물: 에포크 AI 논문 첫 쪽 (arXiv 2211.04325v2, CC BY 4.0)
    pic(0, "e_epoch_p1", 640, 420, 820, 600, cap="빌랄로보스 외 · 에포크 AI (2024)", rot=-0.015, zoom=[1.0, 1.08], fx=0.5, fy=0.3, kb=9,
        **{"in": "none"}),
    scard(0.3, 1500, 220, 520, 150, [("에포크 AI 연구진", 56, "serif", NAVY), ("지금 추세라면", 50, "hand", INK)], rot=0.03, depth=0),
    icon("text", "oa_books", 1500, 450, 1.0, enter="pop", depth=0, o={"n": 7}),
    text("text", "사람이 공개적으로 써 둔 글", 1500, 600, size=50, font="hand", color=NAVY, depth=0),
    kin("*2026~2032년*", "when", x=1500, y=720, size=84, depth=0, maxW=640),
    text("when", "다 쓰게 된다", 1500, 820, size=54, font="serif", color=RED, dt=0.5, depth=0),
    credit(0, "Villalobos et al., arXiv 2211.04325 (CC BY 4.0)"),
], {"cue": {"text": "사람이", "when": "2026년에서"}}, trans="page")

# ================================================================== 179~180 손잡이 셋 다시 → '글의 양'이 멈춤
put(179, [
    knobs(0, x=960, y=400, s=1.3),
    date("ch3", "3장 · 딥마인드 '친칠라'", 1520, 200, rot=0.02, depth=0),
    I("arrow", "text", x=960, y=175, to=[960, 255], color=RED, width=8),
    kin("크기 ↑ = _글도_ ↑", "both", x=960, y=772, size=66),
], {"cue": {"ch3": "3장에서", "text": "글도", "both": "함께"}}, trans="drop")

put(180, [
    knobs(0, x=960, y=400, s=1.3, spin=0.5, stop=1, stopT="stop"),
    kin("읽을 책이 ~바닥~", "end", x=760, y=772, size=66),
    scard("wall", 1540, 745, 520, 130, [("벽 ① 바닥나는 글", 58, "serif", WHITE)], fill=BRICK, rot=-0.02, enter="drop"),
], {"cue": {"end": "바닥나면", "stop": "멈춰", "wall": "첫"}, "hook_cue": "stop", "shake": [("stop", 0.3)],
    "sfx": [{"cue": "stop", "type": "clang", "gain": 0.5}, {"cue": "wall", "type": "thud", "gain": 0.4}]}, trans="zoom")

# ================================================================== 311 벽을 넘을 후보 (수츠케버가 뉴립스에서 조심스레 꼽은 셋 — 추측으로 말함)
put(311, [
    scard(0, 380, 770, 520, 130, [("벽 ① 바닥나는 글", 58, "serif", WHITE)], fill=BRICK, rot=-0.02, **{"in": "none"}),
    kin("벽을 넘을 / _후보_", 0.2, x=370, y=330, size=92),
    date("stage", "2024.12 · 뉴립스 무대", 380, 560, rot=-0.02),
    *[scard(round(0.4 + 0.2 * j, 1), x, 450, 360, 300, [("?", 110, "serif", DARK)], rot=r, out=o)       # 오른쪽 반쪽 빔 막기
      for j, (x, r, o) in enumerate(((860, -0.03, "agent"), (1240, 0.02, "syn"), (1620, -0.02, "inf")))],
    scard("agent", 860, 450, 360, 300, [("①", 64, "serif", NAVY), ("스스로 일하는", 50, "serif", INK), ("에이전트", 64, "serif", NAVY)],
          rot=-0.03, enter="drop"),
    scard("syn", 1240, 450, 360, 300, [("②", 64, "serif", NAVY), ("기계가 만든", 50, "serif", INK), ("합성 데이터", 62, "serif", NAVY)],
          rot=0.02, enter="drop"),
    scard("inf", 1620, 450, 360, 300, [("③", 64, "serif", RED), ("답할 때 더 쓰는", 50, "serif", INK), ("계산", 66, "serif", RED)],
          rot=-0.02, enter="drop"),
    icon("inf", "oa_knob", 1620, 230, 0.9, enter="pop", dt=0.2),
    text("inf", "= 네 번째 손잡이", 1620, 660, size=48, font="hand", color=RED, dt=0.4),
    text("care", "조심스레 꼽은 후보 ?", 1240, 790, size=56, font="hand", color=DARK, enter="wipe", w=620),
], {"cue": {"stage": "수츠케버도", "agent": "스스로", "syn": "합성", "inf": "답할", "care": "조심스레"}}, bg="desk", trans="slide")

# ================================================================== 181~183 연구의 시대 → 규모의 시대 → 다시 연구 (큰 컴퓨터와 함께)
ERA = {"x": 960, "y": 680, "w": 1500, "years": [2012, 2028], "ticks": [2012, 2020, 2025], "size": 46}
CELLS = [["연구의 시대", 2012, 2020, NAVY], ["규모의 시대", 2020, 2025, RED], ["다시 연구", 2025, 2028, "#4f6e4a"]]
put(181, [
    I("oa_e_pic", 0, x=1300, y=300, w=330, h=330, round=True, kb=7, caption="", **ILYA_FACE, **{"in": "pop"}),
    card(0.4, "일리야 수츠케버", 1300, 540, w=420, h=84, size=52, font="serif", color=INK),
    text(0.5, "2014년 사진", 1640, 300, size=48, font="hand", color=DARK, rot=0.04),
    date(0.2, "2025.11.25 · 드와케시 팟캐스트", 560, 220),
    kin("지난 시간을 / _나누면_", 0.4, x=560, y=440, size=96, out="split"),
    I("oa_era", "split", cells=[], **ERA),
    credit(0, "Photo: Steve Jurvetson, CC BY 2.0"),
], {"cue": {"time": "지난", "split": "나눴습니다."}, "hero": True}, group="e_era", trans="page")

put(182, [
    I("oa_era", 0, enter="none", cells=[c + [t] for c, t in zip(CELLS, [0.3, "scale", "back"])], **ERA),
    icon("res", "lightbulb", 585, 515, 1.0, enter="pop"),
    icon("scale", "oa_dc", 880, 560, 0.8, enter="pop"),
    I("gleam", "back", x=1569, y=670, r=130, n=6, color=YEL),
], {"cue": {"res": "*연구의", "scale": "*규모의", "back": "다시"}}, group="e_era")

_q5, _y5 = qc(0, 860, 270, 1000, [("“…just with big computers.”", 48, "serif", NAVY), ("아주 큰 컴퓨터와 함께", 62, "serif", RED)], pad=70,
              **{"in": "none"})
put(183, [
    I("oa_era", -1, enter="none", cells=[c + [-1] for c in CELLS], **ERA),
    _q5,
    hl("big", 860, _y5[1], "아주 큰 컴퓨터와 함께", 62),
    pic("big", "s2_after", 1580, 330, 360, 300, cap="아주 큰 컴퓨터 · 애빌린", rot=0.03),
    I("gleam", "keep", x=1580, y=330, r=180, n=6, color=YEL),
    kin("크기 ≠ *전부*", "short", x=860, y=500, size=88),
    credit("big", SAT),
], {"cue": {"big": "*아주", "keep": "버리자는", "short": "모자라다는"}, "hook_cue": "big", "shake": [("big", 0.3)]}, trans="zoom")

# ================================================================== 184 '스케일링'은 낱말 하나지만, 할 일을 알려 주는 강력한 낱말
_q6, _ = qc("said", 1360, 300, 820, [("“such a powerful word”", 52, "serif", NAVY), ("수츠케버 · 2025.11.25", 48, "hand", DARK)], pad=60, depth=0)
put(184, [
    date(0.1, "같은 인터뷰 · 2025.11.25", 560, 200, rot=-0.02),
    I("sweep", "said", x=560, y=200, w=640, h=110, a=0.4),
    kin("~스케일링~", "scal", x=560, y=380, size=140),
    scard("one", 560, 530, 320, 110, [("낱말 하나", 60, "hand", INK)], rot=-0.04, enter="slam"),
    I("gleam", "one", x=560, y=380, r=280, n=7, color=YEL),
    _q6,
    I("arrow", "ppl", x=780, y=600, to=[1090, 640], bend=-0.2, color=RED, width=7),
    I("people", "ppl", x=1360, y=640, n=8, cols=8, gap=80, ps=0.6, step=0.08),
    text("tell", "무엇을 해야 할지 알려 줌", 1360, 780, size=50, font="hand", color=NAVY, dt=0.5),
    scard("pow", 560, 700, 520, 130, [("아주 강력한 낱말", 66, "serif", RED)], rot=-0.03, enter="slam"),
], {"cue": {"said": "짚었습니다.", "scal": "스케일링은", "one": "하나일", "ppl": "사람들에게", "tell": "알려", "pow": "강력한"}}, trans="flash")

# ================================================================== 185 가장 큰 문제 = 일반화
_q7, _y7 = qc(0, 960, 290, 1320, [("“generalize dramatically worse than people”", 46, "serif", NAVY),
                                   ("사람보다 일반화를 극적으로 못 한다", 56, "serif", RED)], pad=80, **{"in": "none"})
put(185, [
    _q7,
    icon(0.3, "oa_robot", 600, 630, 1.5, enter="pop"),
    text(0.5, "모델", 600, 815, size=50, font="hand", color=DARK),
    icon("ppl", "oa_head", 1320, 610, 1.3, enter="pop"),
    text("ppl", "사람", 1320, 815, size=50, font="hand", color=NAVY),
    kin("~일반화~", "gen", x=960, y=630, size=104),
    uline("bad", 960, _y7[1], "사람보다 일반화를 극적으로 못 한다", 56),
], {"cue": {"gen": "일반화였습니다.", "ppl": "사람보다", "bad": "극적으로"}, "hook": True, "hook_cue": "bad",
    "shake": [("bad", 0.3)]}, trans="page")

# ================================================================== 186~187 자전거: 처음 보는 길 · 외운 길 대신 균형
_roads = [[[-720, 200], [-200, 200], [200, 60], [720, 60]], [[-200, 200], [150, 330], [720, 330]], [[200, 60], [480, -140], [720, -200]]]
_fresh = [[200, 60], [430, -50], [720, -50]]
put(186, [
    I("oa_e_ride", 0, x=960, y=500, roads=_roads, fresh=_fresh, freshT="new", go=0.3, dur=6.0, loop=True,
      path=[[-720, 200], [-200, 200], [200, 60], [430, -50], [720, -50]], bs=1.6, rw=60, **{"in": "none"}),
    kin("~일반화~", 0.2, x=560, y=210, size=96),
    text("new", "처음 보는 길", 1500, 512, size=50, font="hand", color=RED),
], {"cue": {"new": "처음"}, "amb": ("birds", 0.1)}, group="e_bike", trans="slide")

put(187, [
    I("gleam", "alley", x=1640, y=450, r=120, n=6, color=YEL),
    card("memo", "외운 길", 560, 755, w=340, h=110, size=56, font="serif", color=DARK, rot=-0.02),
    I("line", "memo", pts=[[410, 755], [710, 755]], color=RED, width=10, dt=0.5),
    kin("~균형~", "bal", x=1300, y=755, size=100),
], {"cue": {"alley": "골목에서도", "memo": "외워서가", "bal": "균형을"}}, group="e_bike")

# ================================================================== 188 10억 낱말 vs 수백 배 (3장 그림 다시)
put(188, [
    icon(0, "oa_head", 480, 380, 1.6, enter="none"),
    icon(0, "oa_books", 480, 640, 0.6, enter="none"),
    text(0.2, "사람 평생 약 10억 낱말", 480, 790, size=48, font="hand", color=NAVY),
    I("gleam", "solve", x=480, y=360, r=170, n=7, color=YEL),
    *[icon(round(0.2 + 0.08 * j, 2), "oa_books", 1250 + (j % 3) * 210, 680 - (j // 3) * 150, 0.9) for j in range(9)],
    kin("*수백 배*", "x", x=960, y=200, size=120),
    text("x", "모델이 읽은 글", 1460, 800, size=50, font="serif", color=RED, dt=0.4),
    icon("fall", "oa_robot", 880, 600, 1.2, rot=-1.1, enter="drop"),
], {"cue": {"solve": "풉니다.", "x": "수백", "fall": "넘어지곤"}, "hook_cue": "x", "shake": [("x", 0.3)],
    "sfx": [{"cue": "fall", "type": "thud", "gain": 0.45}]}, trans="zoom")

# ================================================================== 302 3장의 직선 다시: '덜 틀린다' = '똑똑하다' ?
put(302, [
    I("chart", 0, t2=1.4, box=[250, 230, 1050, 690], data=[[0, 4.2], [1, 3.1], [2, 2.3], [3, 1.7], [4, 1.25], [5, 0.92], [6, 0.68]],
      color=NAVY, width=10, label="3장 · 카플란 외 2020 — 계산 ↑ → 손실 ↓ (10배 눈금)", fill="rgba(40,65,97,0.10)", **DEC,
      **{"in": "none"}),
    text(0.3, "손실 = 틀린 정도", 650, 790, size=50, font="hand", color=NAVY),
    scard("less", 1470, 260, 560, 150, [("덜 틀린다", 76, "serif", NAVY)], rot=-0.02, enter="slam"),
    text("less", "직선이 보여 준 것", 1470, 390, size=48, font="hand", color=NAVY, dt=0.3),
    text("ask", "수츠케버의 지적을 3장의 말로", 1470, 500, size=48, font="hand", color=RED),
    I("arrow", "ask", x=1470, y=430, to=[1470, 560], color=RED, width=7),
    scard("smart", 1470, 660, 560, 150, [("= 똑똑하다 ?", 76, "serif", RED)], rot=0.02, enter="slam"),
], {"cue": {"less": "'덜", "ask": "수츠케버의", "smart": "똑똑한"}, "hook_cue": "smart", "shake": [("smart", 0.3)]}, trans="page")

# ================================================================== 189 자판 ↔ 냉장고: 전혀 다른 일
put(189, [
    phone(0, text_s="오늘 저녁 메뉴는", chips=(("김치찌개", 0.9), ("치킨", 1.1), ("뭐야", 1.3)), x=560, y=410, w=320, typeT=0.1,
          pick=[0, "guess"], size=34, **{"in": "none"}),
    text(0.3, "다음 낱말 맞히기", 560, 795, size=48, font="hand", color=NAVY),
    kin("다시 _자판으로_", 0.2, x=1330, y=230, size=80, depth=0, out="fridge"),
    I("arrow", 0.6, x=1110, y=260, to=[790, 330], bend=0.2, color=RED, width=7, out="fridge"),
    icon("fridge", "oa_fridge", 1330, 470, 2.3, enter="pop"),
    icon("menu", "apple", 1640, 330, 0.8, enter="pop"),
    icon("menu", "bread", 1640, 560, 0.8, enter="pop", dt=0.2),
    text("fridge", "열어 보고 정하기", 1330, 795, size=48, font="hand", color=RED, dt=0.3),
    text("diff", "≠", 945, 450, size=220, color=RED, enter="slam"),
], {"cue": {"guess": "맞히는", "fridge": "냉장고를", "menu": "메뉴를", "diff": "전혀"}}, trans="drop")

# ================================================================== 190 두 번째 벽 = 전기 (상원 2025 청문회장 전경)
put(190, [
    full(0, "sen25_room"),
    card(0.3, "두 번째 벽 · 전기", 1500, 200, w=560, h=130, size=62, font="serif", color=RED, depth=0),
    icon(0.6, "oa_bolt", 1720, 360, 0.9, enter="pop", depth=0),
    lower("senate", "샘 올트먼 증언", "2025.5.8 미국 상원 상무위원회 청문회"),
    credit(0, "미국 상원 상무위원회 (2025.5.8)"),
], {"cue": {"senate": "상원에서"}, "mus": "signal", "hero": True, "amb": ("room", 0.12)}, trans="flash")

# ================================================================== 191 지능의 비용 → 에너지의 비용
_q8, _y8 = qc(0, 960, 360, 1360, [("“…will converge to the cost of energy”", 48, "serif", NAVY),
                                   ("결국 지능의 비용은", 52, "serif", INK), ("에너지의 비용으로 수렴", 72, "serif", RED),
                                   ("S. Hrg. 119-143 · 2025.5.8", 48, "hand", DARK)], **{"in": "none"})
put(191, [
    _q8,
    kin("전자는 전자일 뿐", 0.1, x=960, y=720, size=74),
    hl("en", 960, _y8[2], "에너지의 비용으로 수렴", 72),
    icon("en", "oa_bolt", 1720, 640, 1.0, enter="pop"),
], {"cue": {"en": "*에너지의"}, "hook_cue": "en", "shake": [("en", 0.3)]}, trans="page")

# ================================================================== 192 지능의 양이 에너지의 양에 묶임
put(192, [
    icon(0, "oa_head", 1380, 440, 2.2, enter="none"),
    text(0.2, "지능", 1380, 760, size=76, font="serif", color=NAVY),
    icon(0.3, "oa_bolt", 540, 440, 2.4, enter="pop"),
    text(0.5, "에너지", 540, 760, size=76, font="serif", color=RED),
    kin("지능의 양 = ~에너지의 양~", "en", x=960, y=200, size=72),
    I("oa_e_chain", "tie", x=680, y=440, to=[520, 0], n=9, dur=0.9),
    text("mean", "묶여 있다", 960, 640, size=60, font="hand", color=NAVY),
], {"cue": {"en": "에너지의", "tie": "묶이게", "mean": "뜻입니다."}, "sfx": [{"cue": "tie", "type": "clang", "gain": 0.35}]},
    trans="slide")

# ================================================================== 193 칩만이 아니라 발전기·전력망까지 (NASA 밤 불빛)
put(193, [
    full(0, "nasa_us"),
    scard("gen", 960, 760, 1200, 130, [("칩만이 아니라 → 발전기 · 전력망까지", 58, "serif", INK)], depth=0, rot=-0.01),
    date("grid", "2026.11 · 전력망 계획", 1520, 210, depth=0),
    credit(0, NASA),
], {"cue": {"gen": "발전기와", "grid": "고민하는"}, "amb": ("machine", 0.08)}, trans="dissolve")

# ================================================================== 194 1장 전력 막대 다시 4.4% → 6.7~12%
put(194, [
    scard(0, 820, 150, 900, 120, [("미 에너지부 보고서 · 2024.12", 56, "serif", NAVY)], rot=-0.01, **{"in": "none"}),
    I("line", 0, pts=[[300, 720], [1340, 720]], color=INK, width=5, enter="none"),
    text(0.2, "미국 전기 중 데이터센터 몫", 540, 300, size=52, font="hand", color=INK),   # 12% 막대 값 글자와 겹치지 않게 왼쪽으로
    I("bar", "y23", x=560, y=720, w=220, h=150, color=NAVY, label="2023", val="4.4%", vs=72),
    icon(0.4, "oa_pylon", 1590, 500, 1.5, enter="pop"),
    I("bar", "hi", x=1080, y=720, w=220, h=409, color=RED, label="2028 (많게는)", val="12%", vs=84),
    I("arrow", "y28", x=700, y=520, to=[930, 380], bend=-0.2, color=RED, width=7),
    text("grid", "우리 모두의 전력망", 1590, 270, size=54, font="hand", color=RED, depth=0),
    I("arrow", "link", x=1320, y=420, to=[1490, 470], color=RED, width=7),
    credit(0, "미 에너지부·로렌스버클리연구소 (2024.12)"),
], {"cue": {"y23": "2023년", "y28": "2028년이면", "hi": "12%까지", "grid": "전력망과", "link": "이어져"}}, trans="page")

# ================================================================== 195 세 번째 벽 = 크기의 그늘 (커다란 모델 그림자가 사람들 위로)
put(195, [
    icon(0, "oa_robot", 1200, 470, 3.4, enter="none"),
    I("people", 0.3, x=560, y=690, n=5, cols=5, gap=110, ps=0.6, step=0.1),
    I("oa_e_shadow", "shade", x=900, y=430, w=1700, h=820, grow="shade", gdur=2.4, a=0.62, z=3),
    kin("크기의 *그늘*", "shade", x=760, y=200, size=100, color=WHITE, z=5),
    I("gleam", "strong", x=1200, y=380, r=220, n=8, color=YEL, z=4),
    scard("hard", 600, 790, 700, 110, [("다루기도 어려워질 수 있다", 56, "serif", RED)], rot=-0.02, z=5),
], {"cue": {"shade": "그늘입니다.", "strong": "강해질수록", "hard": "다루기도"}, "hook_cue": "shade", "shake": [("shade", 0.3)],
    "mus": "winter"}, trans="flash")

# ================================================================== 196 5장 쪽지 셋 (보안 사고 · 속도 조절 · 아스트라 취소)
put(196, [
    icon(0, "warn", 480, 250, 1.1, enter="pop"),
    scard(0, 480, 470, 440, 260, [("여름의 보안 사고", 52, "serif", INK), ("2026.7 허깅페이스", 40, "hand", GRAY)], rot=-0.03),
    text(0.2, "앞에서 본 두 장면", 960, 250, size=56, font="hand", color=NAVY),
    icon("astra", "calendar", 1440, 250, 1.1, enter="pop"),
    scard("astra", 1440, 470, 440, 260, [("GPT-6.1 아스트라", 50, "serif", RED), ("안전 기준 미달", 40, "hand", INK),
                                         ("2026.9.28 보도", 36, "hand", GRAY)], rot=-0.02),
    scard("cancel", 1520, 690, 300, 110, [("출시 보류", 60, "serif", RED)], rot=-0.08, enter="slam"),
], {"cue": {"astra": "GPT-6.1", "cancel": "출시"}, "sfx": [{"cue": "cancel", "type": "thud", "gain": 0.45}]},
    bg="cork", trans="slide")

# ================================================================== 197 상원 2023 '잘못되면 상당히 잘못될 수 있다' (인용은 종이 카드에)
_q11, _y11 = qc(0.3, 1440, 390, 720, [("“it can go quite wrong”", 48, "serif", NAVY),
                                       ("이 기술이 잘못되면", 58, "serif", INK), ("상당히 잘못될 수 있다", 64, "serif", RED)], depth=0, rot=0.01)
put(197, [
    still(0, "st_sen23_altman2", zoom=[1.25, 1.31], fx=0.65, fy=0.4),
    _q11,
    uline("wrong", 1440, _y11[2], "상당히 잘못될 수 있다", 64, depth=0),
    lower(0.4, "샘 올트먼", "2023.5.16 미국 상원 법사위원회"),
    credit(0, "미국 상원 법사위원회 (2023.5.16)"),
], {"cue": {"wrong": "상당히"}, "amb": ("room", 0.12)}, trans="dissolve")

# ================================================================== 198 벽 세 장: 글 · 전기 · 다루기
put(198, [
    icon(0, "rocket", 520, 560, 1.8, rot=1.57, enter="none"),
    text(0.3, "크기", 520, 790, size=60, font="serif", color=NAVY),
    kin("크기 앞의 ~벽 세 개~", 0.1, x=960, y=200, size=84),
    I("line", "wall", pts=[[950, 330], [1550, 330], [1550, 780], [950, 780], [950, 330]], color=RED, width=6, dash=[20, 14], out="text"),
    text("three", "?", 1250, 610, size=180, color=RED, enter="slam", out="text"),
    scard("text", 1250, 700, 600, 140, [("① 바닥나는 글", 62, "serif", WHITE)], fill=BRICK, rot=0.01, enter="drop"),
    scard("power", 1250, 555, 600, 140, [("② 끝없이 필요한 전기", 58, "serif", WHITE)], fill=BRICK, rot=-0.01, enter="drop"),
    scard("hard", 1250, 410, 600, 140, [("③ 다루기 어려워질", 50, "serif", WHITE), ("수 있는 힘", 50, "serif", WHITE)], fill=BRICK, rot=0.015, enter="drop"),
], {"cue": {"wall": "벽은", "three": "세", "text": "바닥나는", "power": "끝없이", "hard": "다루기"}, "hook_cue": "text",
    "shake": [("text", 0.3)]}, trans="drop")

# ================================================================== 199~200 갈림길 → 수츠케버 SSI (닫힌 상자)
_road = "#ddd5c4"
put(199, [
    I("line", 0, pts=[[960, 900], [960, 600]], color=_road, width=110, enter="none"),
    I("line", 0, pts=[[960, 600], [600, 380], [300, 300]], color=_road, width=90, enter="none"),
    I("line", 0, pts=[[960, 600], [1320, 380], [1640, 300]], color=_road, width=90, enter="none"),
    I("line", 0, pts=[[960, 840], [960, 250]], color="#7a5a3a", width=24, enter="none"),
    card(0.2, "← 더 크게", 760, 300, w=420, h=130, size=66, font="serif", color=NAVY, rot=-0.04),
    card("other", "다른 길 →", 1160, 400, w=420, h=130, size=66, font="serif", color=RED, rot=0.04),
    edge_out(kin("크기만으로는 / ~모자라다~", "short", x=470, y=640, size=64)),
    edge_out(I("people", "walk", x=1480, y=700, n=5, cols=5, gap=95, ps=0.5, step=0.12)),
], {"cue": {"short": "모자라다고", "other": "다른", "walk": "걷고"}, "mus": "breakthrough", "amb": ("wind", 0.1)},
    group="e_fork", trans="page")

put(200, [
    I("oa_e_box", 0.1, x=1400, y=650, label="SSI", q="beyond", **{"in": "drop"}),
    scard(0.3, 540, 620, 520, 170, [("수츠케버의 SSI", 58, "serif", INK), ("2024.6 창업", 42, "hand", GRAY)], rot=-0.02),
    text("known", "'연구의 시대' 회사", 540, 800, size=56, font="hand", color=RED),
], {"cue": {"known": "연구의", "beyond": "너머의"}}, group="e_fork")

# ================================================================== 201~203 르쿤: LLM 키우기만으로는 못 간다 → AMI 랩스
_q9e, _ = qc(0.2, 1340, 270, 820, [("“…by just scaling up LLMs”", 50, "serif", NAVY)], pad=60, depth=0)
_q9k, _y9 = qc("grow", 1340, 520, 760, [("LLM을 키우기만 해서는", 54, "serif", INK), ("사람 수준 AI에 못 닿는다", 64, "serif", RED)], pad=60,
               depth=0, rot=-0.01)
put(201, [
    I("oa_e_pic", 0, img="lecun", x=520, y=420, w=600, h=700, caption="얀 르쿤 (2026)", rot=-0.02, zoom=[1.4, 1.85],
      pan=[[0.24, 0.5], [0.19, 0.42]], kb=7.8, sat=0.4, **{"in": "none"}),
    _q9e,
    _q9k,
    uline("reach", 1340, _y9[1], "사람 수준 AI에 못 닿는다", 64, depth=0),
    scard("said", 1340, 730, 520, 100, [("2025 팟캐스트 인터뷰", 48, "hand", DARK)], rot=0.03, depth=0),
], {"cue": {"grow": "키우기만", "reach": "닿을", "said": "말해"}, "hook_cue": "reach", "shake": [("reach", 0.3)], "hero": True},
    trans="slide")

put(202, [
    scard(0.1, 560, 210, 520, 120, [("메타를 떠나 →", 64, "serif", DARK)], rot=-0.03),
    I("oa_e_pic", 0.2, img="lecun", x=560, y=500, w=380, h=380, round=True, caption="얀 르쿤", zoom=[3.0, 3.2], fx=0.17, fy=0.36, sat=0.4,
      **{"in": "pop"}),
    icon("see", "globe", 1000, 230, 0.8, enter="pop", depth=0),
    text("see", "세상을 보고 배우는 AI", 1420, 230, size=56, font="serif", color=RED, depth=0),
    kin("*월드 모델*", "world", x=1350, y=360, size=90, depth=0),
    scard("ami", 1350, 540, 700, 190, [("AMI 랩스", 92, "serif", NAVY), ("파리", 50, "hand", INK)], rot=-0.02, depth=0),
    I("underline", "ami", x=1350, y=665, w=560, color=RED, width=8, depth=0, dt=0.4),
    I("sweep", 4.9, x=1350, y=540, w=720, h=210, a=0.5, depth=0),
], {"cue": {"see": "세상을", "world": "월드", "ami": "AMI"}}, group="e_ami", trans="page")

# ================================================================== 204 유럽 최대 시드 10억 3천만 달러 (파리 지도 + 금액 — 돈주머니 대신)
put(204, [
    I("map", 0, proj={"lon0": 17.0, "lat0": 49.5, "kx": 30}, grid=False, land="#e6e0d2",
      hi=[{"iso": "FRA", "color": "#efdcae", "t": 0.1}],
      pins=[{"lon": 2.35, "lat": 48.86, "t": 0.5, "label": "파리 · AMI 랩스", "dx": 0, "dy": -60, "size": 52}]),
    date(0.2, "2026.3", 1420, 180, rot=-0.02, depth=0),
    scard("eu", 1420, 360, 760, 150, [("유럽에서 가장 큰", 58, "serif", NAVY), ("초기 투자", 58, "serif", NAVY)], rot=0.01, depth=0),
    text("usd", "10억 3천만 달러", 1420, 560, size=110, color=RED, enter="slam", depth=0, maxW=860),
    scard("krw", 1420, 720, 520, 110, [("르쿤의 월드 모델 회사", 50, "hand", INK)], rot=-0.02, depth=0),
    credit(0, "테크.eu (2026.3.10) · 지도: Natural Earth"),
], {"cue": {"eu": "유럽에서", "usd": "10억", "krw": "모았습니다."}, "sfx": [{"cue": "usd", "type": "roll", "gain": 0.4}]}, trans="dissolve")

# ================================================================== 205~206 지니 3: 글로 쓴 세계를 걸어 다님 (선 그림)
put(205, [
    I("oa_e_world", 0, x=840, y=520, w=1000, h=520, gen=0.2, gdur=2.0, walk="walk", prompt="숲 사이 오솔길", **{"in": "none"}),
    edge_out(scard("genie", 1610, 330, 360, 250, [("지니 3", 72, "serif", NAVY), ("구글 딥마인드", 40, "hand", INK),
                                                    ("2025.8.5", 40, "hand", GRAY)], rot=0.03, depth=0)),
], {"cue": {"walk": "걸어", "genie": "지니"}, "hook_cue": "genie", "shake": [("genie", 0.3)]},
    group="e_genie", trans="page")

put(206, [
    scard(0.1, 1600, 290, 400, 200, [("글로 적은 대로", 52, "hand", INK), ("실시간으로", 64, "serif", RED)], rot=0.02, depth=0),
    I("oa_e_frames", "fps", x=1550, y=620, cols=6, cw=50, ch=36, fps=12),
    text("roam", "그 안을 걸어 다님", 840, 806, size=48, font="hand", color=RED, depth=0),
], {"cue": {"fps": "실시간으로", "roam": "돌아다닐"}}, group="e_genie")

# ================================================================== 207 월드 모델 = AGI 로 가는 디딤돌
_q10, _ = qc(0, 960, 250, 1300, [("“a key stepping stone on the path to AGI”", 46, "serif", NAVY),
                                  ("월드 모델은 AGI로 가는 핵심 디딤돌", 54, "serif", INK)], pad=70, **{"in": "none"})
put(207, [
    _q10,
    I("oa_e_stones", 0.2, x=960, y=600, n=5, w=1200, flagT="agi", hop="step", hdur=0.6),
    text(0.4, "월드 모델", 360, 790, size=50, font="hand", color=NAVY),
    credit(0, "구글 딥마인드 블로그 (2025.8.5)"),
], {"cue": {"agi": "AGI로", "step": "디딤돌이라고"}, "amb": ("sea", 0.1)}, trans="zoom")

# ================================================================== 208 하사비스: 스케일링 최대로 + 돌파구 한두 개 (하사비스에 화살표, 나머지 어둡게)
put(208, [
    pic(0, "no10", 640, 430, 840, 560, cap="2023.5 영국 총리 관저", rot=-0.02, zoom=[1.1, 1.9], pan=[[0.42, 0.4], [0.26, 0.31]], kb=2.0,
        **{"in": "none"}),
    I("spot", 2.0, x=635, y=400, rx=120, ry=150, a=0.55, dur=0.6),
    card(2.2, "데미스 하사비스", 640, 650, w=420, h=100, size=52, font="serif", color=INK, rot=0.02),
    I("arrow", 2.5, x=615, y=598, to=[630, 482], color=RED, width=8),
    scard(0.2, 1500, 230, 520, 150, [("구글 딥마인드", 54, "serif", INK), ("CEO", 48, "hand", DARK)], rot=0.02, depth=0),
    card("max", "스케일링 → 최대로", 1500, 450, w=520, h=130, size=54, font="serif", color=NAVY, rot=-0.02, depth=0),
    card("break", "+ 큰 돌파구 한두 개", 1500, 640, w=520, h=130, size=54, font="serif", color=RED, rot=0.02, depth=0),
    credit(0, "Photo: Simon Walker / No 10 Downing Street, CC BY 2.0 · 보도: 비즈니스 인사이더 (2025.12)"),
], {"cue": {"max": "스케일링은", "break": "돌파구가"}, "hero": True}, trans="slide")

# ================================================================== 209 크기가 전부인가, 일부인가 (핵심 문장 크게)
put(209, [
    I("oa_e_pie", 0, x=640, y=520, r=250, whole="전부", part="크기", rest="새 아이디어?", split="part", frac=0.32, **{"in": "none"}),
    kin("누구도 크기를 / _버리자고 하지 않는다_", "none", step=0.2, x=1390, y=260, size=64, depth=0, maxW=820),
    I("gleam", "keep", x=640, y=520, r=260, n=8, color=YEL),
    I("line", "cut", pts=[[429, 386], [640, 520], [851, 386]], color=RED, width=6, dash=[18, 14], out="part"),
    text("cut", "갈리는 것은", 1390, 470, size=60, font="hand", color=DARK, depth=0),
    kin("*전부인가* / ~일부인가~", "all", step=0.5, x=1390, y=630, size=92, depth=0),
], {"cue": {"none": "누구도", "keep": "않는다는", "cut": "갈리는", "all": "*전부*인가,", "part": "*일부*인가입니다."},
    "hook_cue": "all", "shake": [("all", 0.3)]}, trans="drop")

# ================================================================== 210 오픈AI 도 다른 길: 2028.3 자동 AI 연구자
put(210, [
    kin("오픈AI도 / ~다른 길~", 0.1, x=1490, y=250, size=76, depth=0),
    icon(0.1, "computer", 450, 420, 1.75, enter="pop"),
    I("note", 0.2, x=930, y=470, w=510, h=440, rot=0.02, text=[{"s": "연구 노트", "y": -160, "size": 44, "color": DARK}], size=44),
    *[text("ai", s, 930, 420 + 85 * j, size=58, font="hand", color=INK, enter="wipe", w=440, dt=1.0 * j)
      for j, s in enumerate(["아이디어", "→ 실험", "→ 다음 아이디어"])],
    date("goal", "2028.3", 1470, 430, depth=0),
    scard("aim", 1720, 430, 150, 90, [("목표", 50, "serif", RED)], rot=0.06, depth=0, enter="slam"),
    card("auto", "진짜 자동 AI 연구자", 1490, 555, w=540, h=120, size=54, font="serif", color=NAVY, rot=-0.02, depth=0),
    kin("AI가 _AI 연구를_", "ai", x=450, y=770, size=58, depth=0),
    I("arrow", "self", x=600, y=330, to=[700, 330], bend=-0.3, color=RED, width=7),
    I("gleam", "self", x=930, y=470, r=230, n=7, color=YEL),
    kin("벽을 넘을 / _아이디어_", "wall", x=1490, y=730, size=60, maxW=640, depth=0),
    card("fast", "더 빨리", 1130, 760, w=260, h=90, size=56, font="hand", color=RED, rot=-0.04),
    icon("hope", "lightbulb", 1200, 150, 1.1, enter="slam", z=4),     # 컴퓨터·노트와 겹치지 않게 오른쪽 위로
    I("gleam", "hope", x=1200, y=135, r=120, n=7, color=YEL, z=4),
], {"cue": {"goal": "2028년", "auto": "자동", "aim": "목표는", "ai": "AI가", "self": "대신하면", "wall": "벽을", "fast": "빨리", "hope": "기대로"}}, trans="slide")

# ================================================================== 211 돈이 가는 곳 = 아직 크기 → 다시 10배 → 텍사스 들판 (위성 타임랩스)
put(211, [
    stairs(0, [["1칸", "×10", 0], ["2칸", "×100", 0.2], ["3칸", "×1,000", "next"]], x=880, y=640, s=1.35, enter="none"),
    card(0.3, "1장의 10배 계단", 560, 230, w=460, h=120, size=58, font="hand", color=NAVY, rot=-0.03),
    scard(0.2, 1560, 560, 520, 230, [("약속의 합계", 52, "hand", INK), ("약 30기가와트", 66, "serif", NAVY), ("1조 4천억 달러", 60, "serif", RED)],
          rot=0.02, out="next"),
    text("money", "돈이 가는 곳", 1560, 760, size=56, font="hand", color=NAVY, out="next"),
    I("arrow", "bet", x=1450, y=520, to=[1290, 430], bend=0.2, color=RED, width=8, out="next"),
    kin("다시 ~10배~", "next", x=1560, y=330, size=96, depth=0),
    full("tex", "s2_late", **{"in": "fade", "dur": 1.0, "z": 4}),
    card("tex", "텍사스 애빌린 · 2025.9 → 2026.10", 1380, 200, w=720, h=110, size=50, font="sans", depth=0, dt=0.8, z=6),
    credit("tex", SAT),
], {"cue": {"money": "돈이", "bet": "걸고", "next": "다음", "tex": "애빌린에서"}, "hook": True, "hook_cue": "next",
    "shake": [("next", 0.3)], "amb": ("wind", 0.12)}, trans="dissolve")

# ================================================================== 215 그래픽카드 두 장 → 1.2GW → 2025년 가을 1,868조 원
put(215, [
    *[icon(round(0.1 * j, 1), "oa_gpu", 400, 360 + j * 150, 1.0, enter="pop") for j in range(2)],
    text(0.2, "그래픽카드 두 장 · 2012", 450, 700, size=48, font="hand", color=NAVY),
    date(0.4, "2012 → 2025 가을", 1500, 230, depth=0),
    I("arrow", "gw", x=620, y=450, to=[690, 450], color=RED, width=8),
    pic("gw", "s2_after", 910, 430, 400, 340, cap="1.2GW 들판", rot=0.02),
    I("arrow", "won", x=1140, y=450, to=[1215, 450], color=RED, width=8),
    I("num", "won", v=1868, v0=0, roll=0.9, x=1500, y=470, size=124, color=RED, suf="조 원"),
    text("won", "의 약속", 1500, 590, size=58, font="hand", color=INK, dt=0.6),
], {"cue": {"gw": "1.2기가와트의", "won": "1,868조"}, "sfx": [{"cue": "won", "type": "roll", "gain": 0.4}]}, trans="zoom")

# ================================================================== 216 크기 · 전기 · 믿음 (첫머리 카드 다시)
put(216, [
    icon(0, "oa_chip", 480, 300, 1.5, enter="pop"), card("size", "크기", 480, 540, w=360, h=170, size=96, font="serif"),
    text("line", "직선을 만들고", 480, 720, size=50, font="hand", color=NAVY),
    icon(0.15, "oa_bolt", 960, 300, 1.7, enter="pop"), card("elec", "전기", 960, 540, w=360, h=170, size=96, font="serif"),
    text("price", "값을 정하고", 960, 720, size=50, font="hand", color=NAVY),
    icon(0.3, "oa_head", 1440, 300, 1.4, enter="pop"),
    card("faith", "믿음", 1440, 540, w=360, h=170, size=96, font="serif", color=RED),
    text("big", "'클수록 똑똑해진다'", 1440, 430, size=50, font="hand", color=RED, depth=0),
    text("pay", "계속 치를지 정한다", 1440, 720, size=50, font="hand", color=RED),
], {"cue": {"size": "크기는", "line": "직선을", "elec": "전기는", "price": "값을", "big": "'클수록", "faith": "믿음이", "pay": "치를지"},
    "hook_cue": "size", "shake": [("size", 0.3)]}, trans="drop")

# ================================================================== 217 열린 질문 (참여 유도·A/B 선택지 없음 — 2026-11-10 사용자 지시)
put(217, [
    kin("사람 수준의 AI에 / *먼저 닿는* 쪽은?", 0, step=0.2, x=960, y=230, size=68, maxW=1500),   # 첫 2초 빈 화면(멈춤) 막기
    I("gleam", "first", x=960, y=270, r=260, n=7, color=YEL),
    scard(0, 520, 590, 700, 360, [("?", 110, "serif", DARK)], rot=-0.02, out="a"),     # 빈 자리(멈춤 막기) → 큐에서 진짜 카드로
    scard(0.2, 1400, 590, 700, 360, [("?", 110, "serif", DARK)], rot=0.02, out="b"),
    scard("a", 520, 590, 700, 360, [("다음 10배의", 60, "serif", INK), ("들판", 96, "serif", NAVY)], rot=-0.02, enter="drop"),
    icon("a", "oa_dc", 780, 470, 0.6, enter="pop", dt=0.3),
    text("or", "아니면", 960, 600, size=56, font="hand", color=GRAY),
    scard("b", 1400, 590, 700, 360, [("아직 아무도 모르는", 54, "serif", INK), ("새 아이디어", 90, "serif", RED)], rot=0.02, enter="drop"),
    icon("b", "lightbulb", 1660, 480, 0.75, enter="pop", dt=0.3),
    text("b", "?", 960, 830, size=120, font="serif", color=RED, enter="slam", dt=0.6),
], {"cue": {"first": "먼저", "a": "다음", "or": "아니면", "b": "새"}, "mus": "stop", "hook_cue": "a", "shake": [("a", 0.3)]}, trans="flash")

# ================================================================== 218~219 첫 화면으로: 2024.1 빈 들판 → 자판 커서 → 2026 위성
put(218, [
    full(0, "s2_all", rate=0.05, **{"in": "fade", "dur": 0.8}),
    edge_out(card(0.4, "2024.1 · 텍사스 애빌린", 1450, 200, w=600, h=120, size=56, font="sans", depth=0)),
    edge_out(card("bush", "덤불과 흙길뿐", 1450, 350, w=440, h=120, size=60, font="hand", color=INK, rot=0.03, depth=0)),
    credit(0, SAT),
], {"cue": {"bush": "덤불과"}, "mus": "wonder", "amb": ("wind", 0.14)}, group="e_end", trans="dissolve")

put(219, [
    card(0, "2024.1 · 텍사스 애빌린", 1450, 200, w=600, h=120, size=56, font="sans", depth=0, enter="none", out="land"),
    phone(0, text_s="오늘 저녁 메뉴는", chips=(), x=960, y=440, w=300, typeT=0.1, size=32, z=6, **{"in": "pop"}),
    full("land", "s2_all", rate=3.0, **{"in": "fade", "dur": 1.0, "z": 2}),
    card("land", "2026.10 · 건물 8동", 1450, 200, w=560, h=120, size=56, font="sans", depth=0, dt=2.6, z=7),
    text("unknown", "다음은?", 1480, 600, size=130, font="serif", color=YEL, plate="rgba(0,0,0,0.6)", depth=0, z=7),
    credit(0, SAT),
], {"cue": {"land": "바꿨습니다.", "unknown": "모릅니다."}, "cam": [("unknown", 960, 440, 1.04)]}, group="e_end")

# ================================================================== 220 다음 편 예고 (어두운 판)
put(220, [
    text(0, "다음 편", 960, 200, size=76, font="hand", color=CHALK, enter="none"),
    text(0.3, "젠슨 황의 가속 컴퓨팅에서 시작된", 960, 370, size=64, font="serif", color=WHITE),
    text(0.8, "엔비디아의 AI 전략, CUDA", 960, 500, size=96, font="serif", color=YEL, enter="wipe", w=1400),
    icon("chip", "oa_chip", 960, 690, 1.4, enter="pop"),
    I("gleam", "chip", x=960, y=690, r=170, n=7, color=YEL),
], {"cue": {"chip": "칩,"}}, dark=True, trans="slide")

_WANT = sorted((set(range(162, 221)) - {170, 203, 212, 213, 214}) | {300, 301, 302, 311})   # 170·203·214 는 대본에서 지움 (2차 평가)
assert sorted(VIS) == _WANT, (sorted(set(_WANT) - set(VIS)), sorted(set(VIS) - set(_WANT)))
