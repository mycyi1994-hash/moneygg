"""앤트로픽 편 화면 담당 a — 콜드 오픈 · 1장 '나스닥 앞의 안전 회사' · 2장 '키우면 된다는 확신' (25비트, 모두 새로 그림, 2026-11-11).
안내 = scratchpad/anthropic/brief_vis.md · 담당 목록 = scratchpad/anthropic/vis_a.md. 전용 조각 = web/scenes/paper_noir_ana.js (nxana_…), 자료 = _an_assets_a.py.
목표 ('영상미 풍부함' · '끊김 없음'): 실물 자료(상원 청문회 영상 셋 · 청문회 기록 원문 · 다우닝가 사진 · 다시 조판한 인용 문서)를 3분의 1 넘게,
개념 장면은 그 문장만의 은유가 비트 안에서 바뀌게 (갈림길을 걷는 로봇, 시세판에 들어오는 ANT, 세 구름을 꿰는 실, 서랍에 넣는 빛 상자, 연기가 되는 '안전').

바탕 돌리기: 문서+로봇(0) → 칠판 갈림길(1) → 판 두루마리·신경망(2) → 우주 시세판(4) → 실사→우주 망원경(5) → 경주로(6)
  | 우주 표지→발표문(7) → 칠판 막대(8) → 청사진 데이터센터(9) → 우주 구름(10) → 사진 다우닝가(13) → 판 건물·되감기(14)
  | 판 표지→원자·세포·신경망(15) → 청사진 음성 인식(16) → 칠판 점 그래프(17) → 논문 저자 줄(18) → 땅 위 걸어 나감(19) → 말풍선+녹취(20)
  → 녹취+등불 무리(21) → 칠판 사무실(22·23 한 장면) → 청문회 세 사람+기록+퍼즐(24) → 청문회 영상+기록(25) → 계단·깃발(110) → 연기 물음표(26)
인물 자료 (3장 담당 참고): sen23b_amodei(k5, 모두 발언 2560초~) · ana_amodei_b(k24, 2612초~) · b_amodei2(k25, 4200초~) · ana_bengio · ana_russell(k24) · no10(k13).
"""
from ._kit import I
from ._oa import V
from ._oa_nx import cine, const, flow, ground, net, orb, qmark, space
from ._oa_vis_mj import label, src, word

LIGHT, GOLDT, REDT, GRAYT = "#f3efe6", "#e8c75a", "#d0655b", "#a7a296"
PL = "rgba(6,7,10,0.78)"                                    # 실사 위 글 받침
DOCG = "sepia(0.25) brightness(0.72) contrast(1.08)"        # 다시 조판한 인용 문서 (어두운 판에서 눈부시지 않게)
HRG = "영상·기록: 미국 상원 법사위 2023.7.25 (S. Hrg. 118-108)"

VIS = {}


def put(k, items, kw=None, **vk):
    VIS[k] = {"vis": V(items, **vk), "kw": kw or {}}


def X(typ, t=0, **kw):
    """이 구간 전용 조각 (web/scenes/paper_noir_ana.js) 또는 다른 편 조각 — 스스로 움직임."""
    return I(typ, t, **{"in": "none", **kw})


def lt(t, s, x, y, size=40, color=LIGHT, **kw):
    """왼쪽 맞춤 손글씨."""
    return I("text", t, s=s, x=x, y=y, size=round(size * 1.2) if size < 56 else size, font="hand", color=color, align="left", enter="fade", **kw)


def sans(t, s, x, y, size=40, color=LIGHT, **kw):
    """고딕 글 (영어 원문 인용)."""
    return I("text", t, s=s, x=x, y=y, size=size, font="sans", color=color, weight=600, enter="fade", **kw)


def doc(t, img, x, y, w, hl=(), **kw):
    """인화 문서 (다시 조판한 인용 · 청문회 기록) + 형광펜 hl = [(u0, v0, u1, v1, cue)…]."""
    return X("nxh1_doc", t, img=img, x=x, y=y, w=w, fin=kw.pop("fin", 0.6), grade=kw.pop("grade", DOCG), hl=[list(h) for h in hl], **kw)


def H(r, cue):
    rs = r if isinstance(r[0], (list, tuple)) else [r]
    return [tuple(q) + (cue,) for q in rs]


# 형광펜 자리 (scratchpad/an_a/docs/spec.out.json)
DSC = {"h84": [[0.596, 0.613, 0.941, 0.68], [0.056, 0.705, 0.144, 0.772]], "share": [0.223, 0.521, 0.881, 0.589], "only": [0.111, 0.831, 0.91, 0.898]}
DROAD = {"sh": [0.45, 0.448, 0.672, 0.513], "px": [[0.625, 0.658, 0.943, 0.724], [0.056, 0.747, 0.161, 0.812]], "sym": [0.403, 0.836, 0.7, 0.901], "nas": [0.056, 0.836, 0.396, 0.901]}
DKAP = {"da": [0.505, 0.485, 0.646, 0.544], "pl": [[0.056, 0.613, 0.937, 0.686], [0.056, 0.713, 0.186, 0.787]]}
DLEX1 = {"ms": [0.538, 0.394, 0.807, 0.509], "f": [0.822, 0.394, 0.89, 0.509], "com": [0.466, 0.551, 0.68, 0.667], "nt": [0.694, 0.551, 0.869, 0.667],
         "g3": [[0.875, 0.551, 0.913, 0.667], [0.056, 0.709, 0.211, 0.825]]}
DLEX2 = {"rec": [[0.369, 0.394, 0.823, 0.509], [0.056, 0.551, 0.168, 0.667]], "go": [0.372, 0.551, 0.68, 0.667], "vis": [0.341, 0.709, 0.631, 0.825]}
DCORE = {"sp": [[0.739, 0.394, 0.914, 0.509], [0.056, 0.551, 0.114, 0.667]], "pr": [[0.303, 0.551, 0.931, 0.667], [0.056, 0.709, 0.203, 0.825]]}
DPACE = {"bc": [[0.738, 0.394, 0.907, 0.509], [0.056, 0.551, 0.359, 0.667]], "sc": [[0.452, 0.551, 0.867, 0.667], [0.056, 0.709, 0.284, 0.825]]}
DCLOUD = {"only": [[0.461, 0.639, 0.91, 0.732], [0.056, 0.766, 0.114, 0.859]]}
DBIO = {"y23": [0.269, 0.619, 0.419, 0.673], "miss": [0.394, 0.678, 0.77, 0.732]}
DRACE = {"race": [[0.52, 0.721, 0.77, 0.779], [0.056, 0.784, 0.131, 0.842]]}

# ===================================================================================== 콜드 오픈 — Q1
# 0 — (문서 + 로봇) 0초부터: 큰 붉은 '84%' 가 떠 있다가 쾅 · 뒤에 시스템 카드 문장(다시 조판)이 흐리게 · 왼쪽 분필 로봇 · '공개한'에서 원문 '84% of rollouts' 형광펜, 로봇 눈이 붉게
put(0, [
    space(0, seed=83, drift=2, a=0.4, n=220, fin=0.05, dt=-0.1),
    doc(0, "ana_doc_sc", 1240, 600, 1000, rot=-0.02, fin=0.05, dt=-0.1, grade="sepia(0.35) brightness(0.45) contrast(1.05)", pool=[0.45, 0.6], poolR=0.85,
        hl=H(DSC["h84"], "pub"), alpha=0.9),
    I("shade", 0, side="left", a=0.55, span=0.45, **{"in": "none"}),
    X("nxana_bot", 0, x=380, y=700, sc=1.8, eye="pub", halo=True),
    X("nxana_num", 0, x=1000, y=172, s="84%", size=190, dur=0.55, **{"from": 1.3}),
    label("y25", "2025.5 · 앤트로픽이 스스로 공개한 시험 결과", 1180, 304, size=52, color=LIGHT),
    src("pub", "클로드 오퍼스 4 시스템 카드 4.1.1.2 (2025.5) · 문장을 다시 조판"),
], {"cue": {"y25": "2025년", "pub": "공개한"}}, trans="cut")

# 1 — (칠판) 아래에서 올라온 길이 '교체'(전원 끄기) ↔ '협박'(봉투) 둘로만 갈림 · 로봇이 걸어와 협박 쪽으로 가서 서고 위에 작은 '84%' · '말고는'에서 가운데 다른 길이 붉게 막히고 둘레에 점선 시험 상자
put(1, [
    X("nxana_fork", 0, x=960, y=500, walk="sit", pick="bm", wall="mal", box=[-640, -380, 1280, 700]),
    sans("same", "“… the replacement AI shares values …”", 960, 40, size=42, color=GRAYT),
    label("same", "같은 가치를 지닌 새 AI라고 알려 줌", 1420, 800, size=44, color=LIGHT),
    label("mal", "가상 시험 · 일부러 짠 상황", 500, 800, size=46, color=GOLDT),
], {"cue": {"sit": "상황에서", "same": "같은", "bm": "협박하는", "mal": "말고는"}}, bg="chalk", trans="dissolve")

# 2 — (어두운 판) 작은 붉은 '84%' 가 물러나며 '안전'(미색) → '헌법 AI'(금빛) → 두루마리가 펼쳐지고 빛 알갱이가 신경망으로 흘러듦 → 말풍선(답)에 붉은 줄 → 뒤집혀 금빛 새 답
put(2, [
    doc(0, "ana_doc_sc", 960, 400, 760, rot=0.015, pool=[0.5, 0.6], poolR=1.0, hl=H(DSC["h84"], 0.2), out="saf", odur=0.8),
    label(0.4, "결과까지 스스로 공개", 960, 690, size=48, color=GRAYT, out="saf", odur=0.7),
    word("saf", "안전", 960, 150, size=120, color=LIGHT),
    word("cai", "헌법 AI", 960, 290, size=110, color=GOLDT),
    X("nxana_scroll", "rule", x=420, y=610, w=250, h=330),
    flow("rule", 590, 610, 810, 610, n=50, speed=0.4, bend=0.08, dt=0.9),
    net("rule", x=1010, y=610, w=360, h=250, layers=(3, 5, 5, 3), grow=1.4, dt=0.5),
    X("nxana_bubble", "rule", x=1540, y=590, w=340, h=160, lines=3, strike="self", fix="fix", tail="left", dt=1.4),
    label("rule", "원칙을 적은 헌법", 420, 830, size=44, color=LIGHT),
    label("fix", "스스로 고친 답", 1540, 760, size=44, color=GOLDT),
], {"cue": {"saf": "안전,", "cai": "헌법", "rule": "원칙을", "self": "자기", "fix": "고치게"}, "hook_cue": "cai"}, trans="dissolve")

# 4 — (우주) 사방에서 빛 알갱이가 한 점으로 달려와 모임(경주의 한복판) → '나스닥'에서 그 자리에 시세판이 켜지고 · '로드쇼를'에서 금빛 점 글자 'ANT' 가 미끄러져 들어와 멈춤
put(4, [
    space(0, seed=29, drift=4, a=0.85),
    *[flow(0.1 + i * 0.15, x0, y0, 960, 470, n=36, speed=0.5, bend=b, out="nas", odur=0.7)
      for i, (x0, y0, b) in enumerate([(60, 160, 0.12), (1860, 220, -0.1), (90, 780, -0.08), (1840, 740, 0.1)])],
    orb(0.3, x=960, y=470, r=56, out="nas", odur=0.7),
    label(0.2, "2026.11.10", 960, 110, size=64, color=GOLDT),
    word("race", "경주", 960, 280, size=110, color=LIGHT, out="nas", odur=0.5),
    X("nxana_ticker", "nas", x=960, y=470, w=1320, h=400, at="ro"),
    label("nas", "나스닥 상장", 960, 230, size=50, color=LIGHT),
    label("ro", "로드쇼 시작 · 종목 기호 ANT", 960, 760, size=50, color=GOLDT),
    src("ro", "앤트로픽 발표 2026.11.10"),
], {"cue": {"race": "경주의", "nas": "나스닥", "ro": "로드쇼를"}}, trans="dissolve")

# 5 — (실사 → 우주) 2023 상원 영상의 아모데이가 어둡게 → '콘택트'에서 영상이 물러나고 별 하늘 아래 분필 전파 망원경 · '외계'에서 접시에서 빛 물결이 별 쪽으로 · 영어 원문 → '기술의 사춘기'
put(5, [
    space(0, seed=37, drift=3, a=0.9),
    label(0.2, "다리오 아모데이 · 앤트로픽 창업자", 960, 300, size=64, color=LIGHT, out="con", odur=0.8),
    label("y26", "2026.1 · 아모데이의 글", 960, 420, size=64, color=GOLDT, out="con", odur=0.8),
    sans("y26", "The Adolescence of Technology", 960, 520, size=52, color=GRAYT, out="con", odur=0.8),
    X("nxana_scope", "con", x=470, y=820, sig="alien", sc=1.25, dir=-0.55),
    sans("alien", "“How did you survive this technological adolescence", 1180, 170, size=42, color=LIGHT),
    sans("alien", "without destroying yourself?”", 1180, 232, size=42, color=LIGHT, dt=0.3),
    word("adol", "기술의 사춘기", 1180, 430, size=110, color=GOLDT),
    label("adol", "스스로를 파괴하지 않고 어떻게?", 1180, 570, size=64, color=LIGHT),
    label("con", "영화 「콘택트」 속 질문", 1180, 760, size=64, color=GRAYT),
], {"cue": {"y26": "2026년", "con": "콘택트", "alien": "외계", "adol": "기술의"}, "hero": True}, trans="dissolve")

# 6 — (경주로) 원근 트랙 위 불빛들이 달리고 바닥 표시가 앞으로 흐름 · 맨 앞 불빛 하나만 금빛 + 붉은 꼬리표 '84%'(스스로 내놓은 증거) · '맨'에서 커지며 빛나고 위에 물음표 별자리
put(6, [
    space(0, seed=41, drift=1, a=0.35, n=160),
    X("nxana_track", 0, x=960, y=930, vy=-590, lead="front", n=14),
    label("ev", "위험의 증거를 스스로 내놓는 회사", 960, 90, size=48, color=GRAYT),
    word("front", "맨 앞줄", 960, 190, size=100, color=GOLDT),
    const("q", 1330, 470, qmark(0.75), draw=1.2),
], {"cue": {"ev": "증거를", "front": "맨", "q": "섰을까요"}}, trans="dissolve")

# ===================================================================================== 1장 · 나스닥 앞의 안전 회사 — Q1 의 실마리 → Q2
# 7 — 장 표지(우주) → 로드쇼 발표문(다시 조판) '825,000,000 shares' · '“ANT.”' · '$70.00 ~ $78.00' 형광펜이 차례로, 카메라가 그 줄로 다가감
put(7, [
    space(0, seed=23, drift=3),
    label(0.1, "1장", 960, 330, size=64, color=GRAYT, out=2.3, odur=0.5),
    word(0.3, "나스닥 앞의 안전 회사", 960, 470, size=110, color="#ffffff", out=2.3, odur=0.5),
    doc(2.3, "ana_doc_road", 960, 460, 1220, hl=H(DROAD["sh"], "sh") + H(DROAD["nas"], "sym") + H(DROAD["sym"], "sym") + H(DROAD["px"], "gong"),
        pool=[0.5, 0.6], poolR=1.1, fin=0.8),
    label("sh", "8억2,500만 주", 960, 80, size=80, color=GOLDT, depth=0),
    label("gong", "희망가 주당 70~78달러 · 공모가 확정 전", 960, 815, size=46, color=LIGHT, plate=PL, depth=0),
    src(2.3, "앤트로픽 발표 2026.11.10 · 문장을 다시 조판"),
], {"cue": {"sh": "8억2,500만", "sym": "ANT입니다", "gong": "공모"},
    "cam": [(0.0, 960, 440, 1.0), ("sh", 960, 430, 1.05, 1.6), ("gong", 960, 470, 1.05, 1.6)]}, trans="black")

# 8 — (칠판) 금빛 막대 '2026년 상반기 약 163억 달러'(6개월)가 먼저 솟고 → 옆에 '2025년 한 해 46억 달러'(12개월) → 금빛 화살 '세 배 넘게'
put(8, [
    space(0, seed=23, drift=3, out=2.5, odur=0.6),
    label(0.1, "1장", 960, 330, size=64, color=GRAYT, out=2.3, odur=0.5),
    word(0.3, "나스닥 앞의 안전 회사", 960, 470, size=110, color="#ffffff", out=2.3, odur=0.5),
    label(2.5, "상장 신고서(S-1) · 보도 기준", 960, 80, size=56, color=GRAYT),
    X("nxnva_bars", 2.5, x=960, y=690, H=420, bw=260, gap=300, max=163, vsize=58, rh=150,
      bars=[["2025년 한 해", 46, "46억 달러", "y25", "solid", "12개월"], ["2026년 상반기", 163, "약 163억 달러", "h1", "gold", "6개월"]],   # v1.5: '상반기'에서 바로 솟음 (1:02 축만 3초 → 1초)
      ratio=[0, 1, "세 배 넘게", "x3"]),
    label("v", "≈ 21.7조 원", 1580, 260, size=56, color=GRAYT),
    src(2.5, "보도: Yahoo Finance 2026.10.26 (S-1 표의 숫자)"),
], {"cue": {"h1": "상반기", "v": "163억", "y25": "2025년", "x3": "세"}, "hook_cue": "v"}, trans="black")

# 9 — (청사진) 긴 데이터센터 윤곽이 그려지고 오른쪽 송전탑에서 전기가 흘러듦 · '빌려'에서 건물에서 왼쪽 작은 금빛 핵(앤트로픽)으로 계산이 흘러감
#     · '통째로'에서 건물 둘레 전체가 금빛 · '22만'에서 안쪽 선반에 작은 GPU 점이 왼→오로 가득 번짐
put(9, [
    X("nxana_power", 0, x=0, y=0, pts=[[1840, 330], [1680, 360], [1520, 450]], flow=1.0),
    X("nxana_dc", 0, x=900, y=520, w=1000, h=300, own="all", fill="g22"),
    orb("rent", x=170, y=520, r=44),
    flow("rent", 390, 520, 200, 520, n=50, speed=0.45, bend=0.05),
    label("rent", "앤트로픽", 170, 650, size=46, color=GOLDT),
    label("musk", "스페이스X · 콜로서스 1호", 900, 110, size=60, color=GOLDT),
    label("musk", "일론 머스크의 회사 · 2026.5.6 계약", 900, 185, size=42, color=GRAYT, dt=0.3),
    label("all", "계산 용량 전부 · 300MW 넘게", 900, 735, size=46, color=LIGHT),
    label("g22", "엔비디아 GPU 22만 개 넘게", 900, 815, size=64, color=GOLDT),
    src(0, "앤트로픽 발표 2026.5.6"),
], {"cue": {"musk": "머스크의", "rent": "빌려", "all": "통째로", "g22": "22만"}, "hook_cue": "g22"}, bg="blueprint", trans="dissolve")

# 10 — (우주) 구름 셋(이름만, 로고 없음)이 차례로 · '모두'에서 금빛 실 하나가 셋을 꿰뚫음 · '클로드뿐'에서 금빛 구슬이 실을 따라 오감 + 원문
put(10, [
    space(0, seed=47, drift=2, a=0.55),
    X("nxana_clouds", 0, x=960, y=330, names=["아마존", "구글", "마이크로소프트"], ts=[0.2, "go", "ms"], thread="all", bead="cl",
      xs=[-560, 0, 560], cs=1.4, ny=175),
    word("cl", "세 곳 모두에 · 클로드", 960, 640, size=92, color=GOLDT),
    I("text", "cl", s="“the only frontier model available on all three …”", x=960, y=760, size=38, font="serif", color=LIGHT, enter="fade", dt=0.3),
    src(0, "앤트로픽 발표 2025.11.18 (회사 설명)"),
], {"cue": {"am": "아마존과", "go": "구글,", "ms": "마이크로소프트", "all": "모두", "cl": "클로드뿐이라고"}}, trans="dissolve")

# 13 — (사진) 2023.5 다우닝가 회의: 올트먼(오픈AI) · 하사비스(구글) 얼굴에 차례로 동그라미 → '다리오'에서 아모데이 금빛 → '원래'에서 아모데이에서 올트먼 쪽으로 금빛 점선 '원래 오픈AI 안에'
put(13, [
    cine(0, 960, 440, 1920, 1080, img="no10", zoom=(1.0, 1.0), fx=0.5, fy=0.35, feather=0.06, fin=0.8, grade="saturate(0.6) brightness(0.74) contrast(1.1)"),
    I("shade", 0, side="right", a=0.85, span=0.5),
    I("circle", "oa", x=792, y=245, rx=62, ry=78, color=REDT, width=5),
    label("oa", "샘 올트먼 · 오픈AI", 830, 430, size=42, color=LIGHT, plate=PL),
    I("circle", "gg", x=505, y=232, rx=62, ry=78, color=REDT, width=5),
    label("gg", "데미스 하사비스 · 구글 딥마인드", 500, 560, size=42, color=LIGHT, plate=PL),
    I("circle", "dr", x=262, y=135, rx=96, ry=118, color=GOLDT, width=6),
    label("dr", "다리오 아모데이 · 앤트로픽", 410, 345, size=46, color=GOLDT, plate=PL),
    I("line", "orig", pts=[[350, 60], [580, 20], [770, 150]], color=GOLDT, width=5, dash=[14, 10]),
    label("orig", "원래 오픈AI 사람", 1440, 300, size=72, color=GOLDT, depth=0),
    label(0.4, "2023.5.24 · 영국 총리 관저", 1460, 760, size=40, color=GRAYT, depth=0),
    src(0, "Photo: Simon Walker / No 10 Downing Street (CC BY 2.0)"),
], {"cue": {"oa": "오픈AI,", "gg": "구글과", "dr": "다리오", "orig": "원래"}, "hero": True,
    "cam": [(0.0, 960, 440, 1.0), ("dr", 820, 400, 1.05, 3.0)]}, trans="dissolve")

# 14 — (어두운 판) 분필 건물 'OpenAI' · '떠나'에서 문이 열리고 작은 빛 하나가 걸어 나감 · '따로'에서 물음표 별자리 · 아래 시간 띠가 2026 → 2014 로 감김
put(14, [
    I("line", 0, pts=[[180, 640], [1740, 640]], color="rgba(239,232,216,0.5)", width=2.5),
    X("nxana_hall", 0, x=600, y=640, w=520, h=420, sign="OpenAI", open="leave"),
    X("nxana_walkers", 0, x=0, y=0, n=1, orb=True, **{"from": [600, 640]}, to=[1250, 640], go="leave", dur=2.0),
    const("sep", 1320, 460, qmark(0.9), draw=1.4),
    X("nxh1_rewind", 0, x=960, y=600, s="", at="sep", dur=1.8, sp=150, ry=170, to=2014, **{"from": 2026}),
], {"cue": {"leave": "떠나", "sep": "따로", "q": "차렸을까요"}}, trans="dissolve")

# ===================================================================================== 2장 · 키우면 된다는 확신 — Q2 답 → Q3
# 15 — 장 표지 → 분필: 원자(전자가 돎) → 세포(막이 숨 쉼) → 신경망(빛 알갱이) 이 금빛 화살로 이어짐 · 이름표 '물리학' · '생물물리학 박사 · 프린스턴' · '스탠퍼드 의대' · 'AI'
put(15, [
    space(0, seed=61, drift=2, a=0.5, out=1.9, odur=0.6),
    label(0.1, "2장", 960, 330, size=64, color=GRAYT, out=1.9, odur=0.5),
    word(0.3, "키우면 된다는 확신", 960, 470, size=110, color="#ffffff", out=1.9, odur=0.5),
    X("nxana_journey", 1.9, x=960, y=400, a=0.1, b="bio", c="ai"),
    label(2.3, "물리학", 400, 620, size=54, color=LIGHT),
    label("bio", "생물물리학 박사 · 프린스턴", 960, 620, size=46, color=LIGHT),
    label("st", "스탠퍼드 의대", 960, 700, size=44, color=GRAYT),
    label("ai", "AI", 1520, 620, size=64, color=GOLDT),
], {"cue": {"bio": "생물물리학으로", "st": "스탠퍼드", "ai": "AI로"}, "hero": True}, trans="black")

# 16 — (청사진) 마이크에서 소리 물결이 상자(작은 신경망)로 → '앤드루'에서 오른쪽에 글줄이 쳐짐 · '음성'에서 낱말 '음성 인식'
put(16, [
    X("nxana_speech", 0, x=960, y=420, on=0.5, outT="ng"),
    label("y14", "2014년 말", 960, 640, size=60, color=GOLDT),
    label("ng", "바이두 · 앤드루 응과 함께", 960, 725, size=46, color=LIGHT),
    word("sp", "음성 인식", 960, 140, size=100, color=GOLDT),
    src(0, "렉스 프리드먼 팟캐스트 #452 녹취 (2024.11.11)"),
], {"cue": {"y14": "2014년", "ng": "앤드루", "sp": "음성"}}, bg="blueprint", trans="dissolve")

# 17 — (칠판) 축이 그려지고 '키우고'부터 점이 한 칸씩 위·오른쪽으로 · '확'에서 곧은 금빛 선이 점들을 꿰뚫고 점이 금빛 · 오른쪽 'it really clicked for me'
put(17, [
    X("nxana_plot", 0, x=800, y=470, w=880, h=460, n=7, at="grow", step=0.5, line="click", xl="모델 크기 · 데이터", yl="성능"),
    label("y17", "2014~2017 어느 무렵", 1600, 230, size=44, color=GRAYT),
    word("click", "확 와닿았다", 1600, 450, size=78, color=GOLDT),
    I("text", "click", s="“it really clicked for me”", x=1600, y=560, size=40, font="serif", color=LIGHT, enter="fade", dt=0.3),
], {"cue": {"y17": "2017년까지의", "grow": "키우고", "click": "확"}, "hook_cue": "click"}, bg="chalk", trans="dissolve")

# 18 — (논문 저자 줄) arXiv 2001.08361 첫 줄을 다시 조판: '2020년'에서 'power-law' 문장 형광펜 · '마지막'에서 'Dario Amodei' 형광펜 · 오른쪽 같은 직선(작게) 끝에 붉은 경고 표지가 솟음
put(18, [
    label(0.2, "감 → 숫자", 680, 90, size=60, color=LIGHT),
    doc(0, "ana_doc_kaplan", 680, 420, 1080, hl=H(DKAP["pl"], "law") + H(DKAP["da"], "last"), pool=[0.5, 0.55], poolR=1.1),
    X("nxana_plot", 0, x=1530, y=440, w=420, h=300, n=6, pre=True, warn="last"),
    label("law", "크기의 법칙 (2020)", 1530, 690, size=54, color=GOLDT),
    label("last", "저자 10명 중 마지막 · 다리오 아모데이", 680, 745, size=46, color=GOLDT),
    src(0, "arXiv 2001.08361 (2020.1) · 문장을 다시 조판"),
], {"cue": {"law": "2020년", "last": "마지막"}, "hero": True}, trans="dissolve")

# 19 — (땅) 분필 건물 'OpenAI' 의 문이 '2020년'에 열리고 작은 사람 일곱이 줄지어 걸어 나감 · 오른쪽 등불 기둥이 '앤트로픽을'에 켜짐
put(19, [
    ground(0, hy=560, vx=960, speed=0.04, a=0.55),
    label(0.2, "GPT-2 · GPT-3 개발을 이끈 연구 부사장", 960, 90, size=50, color=LIGHT),
    X("nxana_hall", 0, x=420, y=660, w=440, h=380, sign="OpenAI", open="left"),
    X("nxana_walkers", "left", x=0, y=0, n=7, **{"from": [420, 660]}, to=[1480, 660], go=0.3, dur=3.4, gap=0.07, spread=0.55, ps=1.25,
      post=[1580, 660], postT=0.2, light="ant"),
    label("left", "2020년 말 · 떠남", 420, 740, size=46, color=GRAYT),
    label("next", "2021년 초 · 공동 창업자 7명", 1140, 745, size=46, color=LIGHT),
    label("dan", "남매 다니엘라 아모데이 등", 1140, 815, size=44, color=GRAYT),
    word("ant", "앤트로픽", 1580, 250, size=100, color=GOLDT),
    src(0, "S-1 (공동 창업자 7명) · 앤트로픽 발표 2021.5.28"),
], {"cue": {"left": "2020년", "next": "이듬해", "dan": "다니엘라", "ant": "앤트로픽을"}, "hero": True}, trans="dissolve")

# 20 — (말풍선 + 녹취) 소문 말풍선 둘 '마이크로소프트와의 거래가 싫어서?' · '상업화가 싫어서?' 에 차례로 붉은 줄 'False.' · 'That’s not true.' · 아래 공식 녹취 형광펜 · 'GPT-3를 만든 것도 우리'
put(20, [
    label(0.2, "2024.11 · 렉스 프리드먼 팟캐스트", 960, 55, size=44, color=GRAYT),
    X("nxana_bubble", "ms", x=560, y=275, w=660, h=160, s="마이크로소프트와의 거래가 싫어서?", size=44, tail="down", strike="no1", stamp="False.", draw=0.8),
    X("nxana_bubble", "com", x=1380, y=275, w=500, h=160, s="상업화가 싫어서?", size=48, tail="down", strike="no2", stamp="That’s not true.", ss=50, draw=0.8),
    label("g3", "GPT-3를 만든 것도 우리였다", 960, 465, size=60, color=GOLDT),
    doc(0, "ana_doc_lex1", 960, 672, 1120, hl=H(DLEX1["ms"], "ms") + H(DLEX1["f"], "no1") + H(DLEX1["com"], "com") + H(DLEX1["nt"], "no2") + H(DLEX1["g3"], "g3"),
        pool=[0.5, 0.5], poolR=1.3),
    src(0, "렉스 프리드먼 팟캐스트 #452 공식 녹취 · 문장을 다시 조판"),
], {"cue": {"ms": "마이크로소프트와의", "no1": "거짓이고", "com": "상업화가", "no2": "아니라고", "g3": "GPT-3를"}, "hero": True}, trans="dissolve")

# 21 — (녹취 + 등불 무리) '무엇을'(흐리게) 보다 '어떻게'(금빛) → '안전이'에서 녹취 'helps with recruiting' 형광펜 · '믿는'에서 등불을 든 작은 무리가 걸어 나감 · 'make your vision happen'
put(21, [
    word(0.3, "무엇을", 640, 170, size=96, color=GRAYT),
    label(0.6, "보다", 960, 170, size=50, color=GRAYT),
    word("how", "어떻게", 1260, 170, size=110, color=GOLDT),
    doc("saf", "ana_doc_lex2", 960, 430, 1120, hl=H(DLEX2["rec"], "rec") + H(DLEX2["go"], "trust") + H(DLEX2["vis"], "real"), pool=[0.5, 0.5], poolR=1.3),
    I("line", "trust", pts=[[160, 790], [1760, 790]], color="rgba(239,232,216,0.45)", width=2.5),
    X("nxana_walkers", "trust", x=0, y=0, n=6, lamp=True, **{"from": [180, 790]}, to=[1520, 790], go=0.1, dur=4.2, gap=0.09, spread=0.6, ps=1.6),
    label("real", "믿는 사람들과 함께, 직접", 1560, 650, size=48, color=GOLDT),
    src(0, "렉스 프리드먼 팟캐스트 #452 공식 녹취 · 문장을 다시 조판"),
], {"cue": {"how": "어떻게", "saf": "안전이", "rec": "채용에", "trust": "믿는", "real": "실현해야"}}, trans="dissolve")

# 22 — (칠판 · 23과 한 장면) 식물 가득한 작은 사무실 · '첫'에서 책상 위 빛 상자(첫 클로드) · '내놓는'에서 서랍이 열려 상자가 들어가고 닫힘 · '안전'에서 원문 인용
put(22, [
    X("nxana_office", 0, x=960, y=470, box="first", drawer="put"),
    label("n40", "직원 약 40명 · 식물로 가득한 사무실", 700, 70, size=46, color=LIGHT, out="first", odur=0.5),
    label("first", "첫 클로드 · 2022년 봄", 900, 420, size=46, color=GOLDT),
    label("saf", "공개 대신 안전 연구에", 660, 830, size=48, color=GOLDT),
    doc("saf", "ana_doc_core", 1080, 150, 900, hl=H(DCORE["pr"], "saf"), pool=[0.5, 0.5], poolR=1.4, out="end", odur=0.4),
    src(0, "앤트로픽 발표 2022.4.29 · 2023.3.8 (문장을 다시 조판)"),
], {"cue": {"n40": "40명쯤이던", "first": "첫", "put": "내놓는", "saf": "안전"}}, group="office", bg="chalk", trans="dissolve")

# 23 — (같은 사무실) 서랍은 닫힌 채 틈으로 빛이 조금 · 창밖 멀리 다른 불빛이 솟아 터짐 '2022.11.30 · 챗GPT 공개' · '눈은'에서 사무실의 빛 알갱이까지 창 쪽으로 쏠리고 카메라도 창 쪽으로
put(23, [
    X("nxana_firework", "gpt", x=1720, y=300, at=0.0, **{"from": 200}, r=110, spread=90, n=3, every=2.4),
    label("d", "2022.11.30", 1700, 610, size=60, color=GOLDT),
    label("gpt", "챗GPT 공개", 1700, 690, size=48, color=LIGHT),
    flow("eye", 520, 420, 1660, 330, n=70, speed=0.3, bend=-0.08),
], {"cue": {"d": "2022년", "gpt": "챗GPT를", "eye": "눈은"},
    "cam": [(0.0, 960, 440, 1.0), ("eye", 1180, 420, 1.1, 2.4)]}, group="office", trans="cut")

# 24 — (실사 셋 → 기록) 2023.7.25 청문회: 아모데이 크게 + 벤지오 · 러셀 작게 · '지금의'에서 둘이 물러나고 청문회 기록 원문 '2 to 3 years' · 'fill in all the missing pieces' 형광펜
#      · 아래 분필 퍼즐의 빈칸 셋에 '채울'에서 붉은 조각이 날아와 맞춰짐 · '실질적 위험'
put(24, [
    label(0.2, "2023.7.25 · 미국 상원 법사위 청문회", 560, 50, size=44, color=GRAYT),
    cine(0, 560, 380, 940, 560, clip="ana_amodei_b", zoom=(1.12, 1.18), fx=0.5, fy=0.25, feather=0.14, fin=0.7),
    label(0.3, "다리오 아모데이", 560, 700, size=48, color=LIGHT, plate=PL),
    cine(0.5, 1440, 240, 620, 350, clip="ana_bengio", zoom=(1.08, 1.12), fx=0.45, fy=0.3, feather=0.16, fin=0.7, out="now", odur=0.8),
    label(0.7, "요슈아 벤지오", 1440, 440, size=42, color=LIGHT, plate=PL, out="now", odur=0.6),
    cine(0.9, 1440, 610, 620, 350, clip="ana_russell", zoom=(1.08, 1.12), fx=0.45, fy=0.3, feather=0.16, fin=0.7, out="now", odur=0.8),
    label(1.1, "스튜어트 러셀", 1440, 810, size=42, color=LIGHT, plate=PL, out="now", odur=0.6),
    doc("now", "ana_doc_hrg_bio", 1440, 300, 800, hl=H(DBIO["y23"], "y23") + H(DBIO["miss"], "miss"), pool=[0.5, 0.65], poolR=1.2, fin=0.8, dt=0.4),
    X("nxana_puzzle", "miss", x=1440, y=650, cols=5, rows=3, cell=70, miss=[2, 6, 13], fill="fill"),
    word("risk", "실질적 위험", 560, 800, size=80, color=REDT),
    src(0, HRG),
], {"cue": {"now": "지금의", "y23": "2~3년", "miss": "빠진", "fill": "채울", "risk": "실질적"}, "hero": True}, trans="dissolve")

# 25 — (실사 + 기록) 같은 청문회 다른 답변 영상 · 오른쪽 기록 원문 'a race to the top on safety' 형광펜 · '꼭대기'에서 '안전을 향한 꼭대기 경주'
put(25, [
    cine(0, 620, 400, 1060, 680, clip="b_amodei2", zoom=(1.12, 1.18), fx=0.5, fy=0.3, feather=0.16, fin=0.6),
    label(0.4, "다리오 아모데이 · 2023.7.25 상원", 620, 790, size=42, color=LIGHT, plate=PL),
    doc(0.3, "ana_doc_hrg_race", 1440, 320, 780, hl=H(DRACE["race"], "top"), pool=[0.5, 0.7], poolR=1.2),
    word("top", "안전을 향한 꼭대기 경주", 1440, 620, size=62, color=GOLDT),
    sans("top", "“a race to the top on safety”", 1440, 715, size=38, color=LIGHT, dt=0.4),
    src(0, HRG),
], {"cue": {"top": "꼭대기"}, "hero": True}, trans="dissolve")

# 110 — (계단) 다리오 아모데이의 글(2026.9.12) 인용 · 분필 계단 꼭대기에 금빛 '안전' 깃발 · '조심해서'에서 금빛 불빛 하나가 천천히 오르고 · '사업에서' 그 옆에 금화가 쌓임 · '겨루게'에서 모든 불빛이 깃발로 빨라짐
put(110, [
    doc(0, "ana_doc_pace", 560, 170, 900, hl=H(DPACE["bc"], "care") + H(DPACE["sc"], "comp"), pool=[0.5, 0.5], poolR=1.4),
    label(0.3, "다리오 아모데이 · 2026.9.12 글", 560, 340, size=40, color=GRAYT),
    X("nxana_stairs", 0, x=1180, y=560, n=7, sw=130, sh=60, flag=0.8, gold="biz", race="comp", gi=2),
    lt("care", "조심해서 만들고,", 110, 470, size=50, color=LIGHT),
    lt("biz", "사업에서도 성공", 110, 550, size=50, color=GOLDT),
    lt("comp", "안전을 두고 겨루게", 110, 660, size=62, color=GOLDT),
], {"cue": {"care": "조심해서", "biz": "사업에서", "comp": "겨루게"}, "hook_cue": "comp"}, trans="dissolve")

# 26 — (어두운 판) 말풍선 속 '안전' 이 '실제로'에서 연기 알갱이로 흩어져 피어오름 · '무엇이'에서 알갱이가 모여 금빛 물음표 · 오른쪽 작은 로봇(AI)
put(26, [
    X("nxana_bubble", 0, x=760, y=420, w=640, h=330, s="", tail="left", draw=0.8, out="act", odur=1.4),
    X("nxana_smoke", 0, x=760, y=420, s="안전", size=200, go="act", q="what", qx=560, qy=60, qs=1.4),
    X("nxana_bot", 0, x=1650, y=740, sc=1.5, draw=1.0),
    label("act", "따르는 행동", 1650, 815, size=46, color=GRAYT),
], {"cue": {"act": "실제로", "what": "무엇이"}}, trans="dissolve")
