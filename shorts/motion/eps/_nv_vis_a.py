"""엔비디아 편 화면 담당 a — 콜드 오픈 · 1장 '5조 달러의 회사' · 2장 '쫓아내지 않는 식당' (41비트, 모두 새로 그림, 2026-11-11).
안내 = scratchpad/nvidia/brief_vis.md · 담당 목록 = scratchpad/nvidia/vis_a.md. 전용 조각 = web/scenes/paper_noir_nva.js (nxnva_…), 자료 = _nv_assets_a.py.
목표 (사용자 '영상미 풍부함 부족' · '렉 걸리는 끊김'): 첫 5~8분을 실물 자료(SEC 공시 원문, 미 에너지부 1952년 사진, NAIP 항공사진, 1999년 공모 설명서,
나스닥 시세로 그린 시가총액, 칩 사진)로 3분의 1 넘게 채우고, 개념 장면은 그 문장만의 은유가 비트 안에서 바뀌게. 큰 그림의 페이드인은 0.3초 이상.

바탕 돌리기: 우주(0) → 인화 사진(1) → 청사진(2) → 칠판(3) → 공시(4) → 항공사진(5) → 우주(6) | 우주→그래프(7) → 칠판(8) → 그래프(9·10) → 공시+막대(12)
  → 청사진(13) → 사람 점(204) → 원그래프(14) → 인물+인용(16) → 우주(17) → 번개(18) → 공시(19) → 칠판(20) → 청사진(21) → 판(22) → 우주(23)
  | 우주→식당(24·25) → 커피(26) → 칠판(27) → 공시+3D(28) → 청사진(29) → 빛(30) → 청사진(31) → 칠판+공시(32) → 칠판(33) → 우주(34) → 공시+원(35)
  → 청사진(36) → 공시+분할(199) → 칩 사진(37·205) → 칠판(38) → 우주(41)
"""
from ._kit import I
from ._oa import V, num
from ._oa_nx import cine, const, dicon, dpath, flow, orb, qmark, space, trace
from ._oa_vis_mj import label, prt, src, word

LIGHT, GOLDT, REDT, GRAYT = "#f3efe6", "#e8c75a", "#d0655b", "#a7a296"
PL = "rgba(6,7,10,0.78)"                                    # 실사 위 글 받침
DOCG = "sepia(0.32) brightness(0.66) contrast(1.12)"        # 공시 종이 (어두운 판에서 눈부시지 않게)
SEC = "SEC EDGAR 공시 원문"
MKT = "나스닥 공식 종가 × SEC 공시 주식 수"

VIS = {}


def put(k, items, kw=None, **vk):
    VIS[k] = {"vis": V(items, **vk), "kw": kw or {}}


def X(typ, t=0, **kw):
    """이 구간 전용 조각 (web/scenes/paper_noir_nva.js) 또는 오픈AI 편 조각 — 스스로 움직임."""
    return I(typ, t, **{"in": "none", **kw})


def lt(t, s, x, y, size=40, color=LIGHT, **kw):
    """왼쪽 맞춤 손글씨."""
    return I("text", t, s=s, x=x, y=y, size=round(size * 1.2) if size < 56 else size, font="hand", color=color, align="left", enter="fade", **kw)


def sans(t, s, x, y, size=44, color=LIGHT, **kw):
    """고딕 글 (영어 이름·원문 인용)."""
    return I("text", t, s=s, x=x, y=y, size=size, font="sans", color=color, weight=600, enter="fade", **kw)


def doc(t, img, x, y, w, hl=(), **kw):
    """공시 원문 조각 (인화한 문서처럼) + 형광펜 hl = [(u0, v0, u1, v1, cue)…]."""
    return X("nxh1_doc", t, img=img, x=x, y=y, w=w, fin=kw.pop("fin", 0.6), grade=kw.pop("grade", DOCG), hl=[list(h) for h in hl], **kw)


def H(r, cue):
    """형광펜 자리(u0, v0, u1, v1) 여러 줄 → [(…, cue)…]."""
    rs = r if isinstance(r[0], (list, tuple)) else [r]
    return [tuple(q) + (cue,) for q in rs]


# 형광펜 자리 (scratchpad/nv_a/docs/spec.out.json)
D8K = {"cap": [0.4193, 0.4536, 0.7348, 0.5038], "ins": [0.7791, 0.7135, 0.9615, 0.7637], "fail": [0.43, 0.7635, 0.8839, 0.8136],
       "short": [0.6227, 0.8134, 0.7326, 0.8636], "y2028": [0.205, 0.6034, 0.4462, 0.6536]}
DQ2R = {"rev": [0.109, 0.1488, 0.5971, 0.387], "dc": [0.109, 0.5893, 0.71, 0.8274]}
DQ2Q = {"infl": [0.0457, 0.0699, 0.3971, 0.1816], "rev": [0.1422, 0.1928, 0.3931, 0.3045]}
DEMP = {"emp": [0.3726, 0.4226, 0.6348, 0.6309], "rd": [[0.7685, 0.4226, 0.9615, 0.6309], [0.0385, 0.6369, 0.2487, 0.8452]]}
DCUS = {"a": [0.4321, 0.1582, 0.8593, 0.3796], "b": [0.0385, 0.3861, 0.5007, 0.6075]}
DOA = {"no": [[0.6147, 0.2049, 0.9615, 0.4917], [0.0385, 0.5, 0.4687, 0.7868]]}
DHF = {"px": [0.3134, 0.4092, 0.7085, 0.4947], "h1": [0.443, 0.7671, 0.5949, 0.8526]}
DCOV = {"px": [0.3793, 0.7176, 0.5477, 0.7348], "sym": [0.7358, 0.377, 0.7952, 0.3942], "ps": [0.4981, 0.9258, 0.5576, 0.943]}
DNV1 = {"std": [0.2407, 0.3673, 0.5279, 0.4156], "d3d": [0.518, 0.4735, 0.716, 0.5217], "red": [0.617, 0.5265, 0.8249, 0.5748],
        "nv2": [0.409, 0.6327, 0.6962, 0.681]}
DREV = {"y95": [0.5005, 0.7359, 0.5606, 0.7971], "hdr": [0.2859, 0.2641, 0.4147, 0.3254]}
DBIO = {"lsi": [0.3991, 0.5, 0.8348, 0.616], "lsi2": [0.0724, 0.6276, 0.2803, 0.7436]}

# 옛 포츠머스 공장 둘레 길 (NAIP 2400×1370 화소 → 화면: 1920×1080 cine, x = 0.8·ix, y = 0.8·(iy − 6) − 100)
_LOOP_IMG = [(1090, 226), (1250, 222), (1400, 224), (1455, 245), (1488, 290), (1495, 360), (1493, 450), (1488, 520), (1460, 575), (1430, 620),
             (1425, 700), (1425, 800), (1420, 880), (1395, 980), (1340, 1090), (1270, 1170), (1190, 1215), (1080, 1236), (970, 1240), (920, 1220),
             (900, 1170), (898, 1000), (898, 800), (900, 600), (905, 480), (925, 380), (970, 300), (1030, 250)]
LOOP = [(round(0.8 * x, 1), round(0.8 * (y - 6) - 100, 1)) for x, y in _LOOP_IMG]


def _sub(cx, cy, w, h, z):
    """작은 cine(가운데 cx, cy · w×h · 확대 z, 초점 가운데)에 보이는 둘레 길 (NAIP 화소 → 화면)."""
    iw, ih, r = 2400, 1370, w / h
    sw, sh = (ih * r, ih) if iw / ih > r else (iw, iw / r)
    sw, sh = sw / z, sh / z
    sx, sy = iw / 2 - sw / 2, ih / 2 - sh / 2
    return [(round(cx - w / 2 + (x - sx) / sw * w, 1), round(cy - h / 2 + (y - sy) / sh * h, 1)) for x, y in _LOOP_IMG]


FACLOOP = _sub(1460, 430, 600, 640, 1.19)
NAIP = "항공사진: USDA NAIP 2023 (퍼블릭 도메인)"
NAIPG = "saturate(0.7) brightness(0.6) contrast(1.15)"

# ===================================================================================== 콜드 오픈 — Q1
# 0 — (우주) 큰 금빛 숫자 '1,050억 달러'가 바로 떠오르고, 뒤로 8-K 원문이 흐리게 깔림 · '상한'에서 숫자 위로 금빛 상한선이 그어지고 원문 'capped at $105 billion' 에 형광펜
put(0, [
    space(0, seed=41, drift=2, a=0.5, n=260),
    doc(0, "nva_doc_8k", 960, 580, 1500, rot=-0.025, fin=1.0, grade="sepia(0.4) brightness(0.3) contrast(1.0)", pool=[0.55, 0.47], poolR=0.85,
        hl=H(D8K["cap"], "lim"), alpha=0.7),
    I("shade", 0, side="top", a=0.55, span=0.55),
    num(0, 1050, 960, 330, size=176, color=GOLDT, suf="억 달러", dur=0.4),
    label(0.5, "≈ 140조 원 · 보증 상한", 960, 440, size=50, color=LIGHT, plate=PL),
    X("nxnva_ceil", "lim", x=960, y=150, w=760, lab="상한"),
    label("rent", "AI 공장의 임대료", 960, 770, size=44, color=GRAYT, plate=PL),
    src(0.3, "SEC 8-K · 2026.8.17"),
], {"cue": {"rent": "임대료를", "lim": "상한"}, "cam": [(0.0, 960, 420, 1.04), ("lim", 960, 380, 1.0, 2.2)]}, trans="black")

# 1 — (인화 사진) '세입자 · 오픈AI' 꼬리표가 매달려 내려오고 → '땅은'에서 1952년 착공 현장 사진, '우라늄을'에서 공정 건물 안 사진이 겹쳐 놓임, 카메라가 사진을 따라 훑음
put(1, [
    space(0, seed=43, drift=2, a=0.35, n=200),
    X("nxnva_tag", 0.1, x=960, y=-100, len=230, s="세입자 · 오픈AI", w=470, h=96, size=50, out="land", odur=0.5),
    prt("land", "nva_doe_c1", 640, 420, 820, 660, rot=-0.035, zoom=[1.0, 1.06]),
    prt("uran", "nva_doe_c2", 1300, 455, 860, 556, rot=0.03, zoom=[1.02, 1.08]),
    label("nuke", "1950년대 · 핵무기·핵잠수함용 우라늄 농축 공장", 960, 70, size=44, color=LIGHT, plate=PL, depth=0),
    sans("ohio", "Portsmouth Gaseous Diffusion Plant", 900, 765, size=48, color=GOLDT, plate=PL, depth=0),
    label("ohio", "오하이오 · 1952 착공 · 2001 농축 종료", 900, 828, size=42, color=LIGHT, plate=PL, depth=0, dt=0.3),
    src("land", "사진: 미국 에너지부 (Portsmouth Site, 1952~1953)"),
], {"cue": {"land": "땅은", "nuke": "핵무기와", "uran": "우라늄을", "ohio": "오하이오의"},
    "cam": [("land", 760, 430, 1.1, 1.6), ("uran", 1160, 450, 1.1, 1.8), ("ohio", 960, 470, 1.0, 1.4)]}, trans="dissolve")

# 2 — (청사진) 공정 건물 사진이 분필 선으로 바뀌며 물러나고 → 왼쪽 1990년대 그래픽카드(위에 작은 게임 화면) → '지금은' 오른쪽 큰 데이터센터, 둘 사이 빛 흐름 → 가운데 '가속 컴퓨팅'
put(2, [
    trace(0, 960, 430, 1240, 800, img="nva_doe_c2", at="0.2", dur=1.2, zoom=(1.0, 1.04), out="game", odur=0.8),
    X("nxnva_card90", "game", x=480, y=600, screen="game"),
    label("game", "30여 년 전 · 게임 화면을 그리는 칩", 480, 820, size=40, color=GRAYT),
    X("nxnva_dc", "now", x=1420, y=720, w=640, h=300, lit="acc"),
    label("now", "지금 · 데이터센터", 1420, 820, size=40, color=GRAYT),
    flow("now", 700, 560, 1100, 560, n=60, speed=0.4, bend=-0.12),
    word("acc", "가속 컴퓨팅", 960, 200, size=116, color=GOLDT),
], {"cue": {"game": "게임", "now": "지금은", "acc": "가속"}}, bg="blueprint", trans="dissolve")

# 3 — (칠판) 줄에 매달린 '무거운 계산' 덩어리 → '전용' 칩이 그려지고 → '한꺼번에' 작은 조각 수백 개로 쪼개져 칩의 계산 칸으로 동시에 쏟아짐 → 칸이 한꺼번에 켜짐 → 'CUDA' 가 칩에 새겨짐
put(3, [
    X("nxnva_quake", 0, x=960, y=575, chip=0.6, split="split", cuda="cuda", cw=460),
    label("chip", "전용 칩", 1330, 585, size=50, color=LIGHT),
    word("split", "한꺼번에", 1450, 250, size=92, color=GOLDT),
    label("sw", "칩에 일을 시키는 소프트웨어", 960, 830, size=44, color=GRAYT),
], {"cue": {"chip": "전용", "split": "한꺼번에", "sw": "소프트웨어가", "cuda": "CUDA"}, "hook_cue": "cuda"}, bg="chalk", trans="dissolve")

# 4 — (공시) 8-K 원문에 '파산' · '임대료 미납' · '부족분' 형광펜 → 오른쪽 임대료 그릇: 오픈AI 관이 끊기고 빈 칸(붉은 점선) → 엔비디아 금화가 채움 → 오픈AI → 엔비디아 '나중에 갚음'
put(4, [
    doc(0, "nva_doc_8k", 520, 450, 880, rot=-0.02, pool=[0.6, 0.78], poolR=0.9,
        hl=H(D8K["ins"], "ins") + H(D8K["fail"], "fail") + H(D8K["short"], "short")),
    label(0.2, "SEC 8-K · 2026.8.17", 520, 210, size=44, color=LIGHT),
    X("nxnva_fill", 0.3, x=1330, y=770, w=300, h=400, pipe=200, stop="ins", fill="fill", back="back"),
], {"cue": {"ins": "파산하거나", "fail": "내지", "short": "모자라는", "fill": "메우고", "back": "갚기로"}}, trans="dissolve")

# 5 — (항공사진) 2023년 옛 공장 터를 위에서 · '캠퍼스를'에서 둘레 길이 금빛으로 그려지고 · '20년' 아래 20칸 띠 · '차례로' 둘레 안 불빛이 아래부터 켜짐 · 'SB에너지 15억 달러'
put(5, [
    cine(0, 960, 440, 1920, 1080, img="nva_naip", zoom=(1.0, 1.0), feather=0.06, fin=0.8, grade="saturate(0.72) brightness(0.7) contrast(1.15)"),
    I("shade", 0, side="right", a=0.6, span=0.35),
    X("nxnva_site", 0, x=0, y=0, pts=LOOP, draw="camp", dur=2.2, lit=[["step", 1.0]], ldur=2.6, n=170,
      bar={"x0": 560, "x1": 1360, "y": 760, "at": "y20", "n": 20, "step": 0.06}),
    label("camp", "PORTS-파이크 캠퍼스", 1500, 140, size=50, color=GOLDT, plate=PL, depth=0),
    label("camp", "옛 포츠머스 공장 터 · 오하이오", 1500, 205, size=40, color=LIGHT, plate=PL, depth=0, dt=0.3),
    label("y20", "오픈AI · 20년 임대", 960, 690, size=44, color=LIGHT, plate=PL),
    lt("y28", "2028년부터", 300, 775, size=44, color=GOLDT, plate=PL),
    src(0, NAIP),
], {"cue": {"camp": "캠퍼스를", "y20": "20년", "y28": "2028년부터", "step": "차례로"},
    "hook_cue": "step", "cam": [(0.0, 960, 440, 1.0), ("camp", 960, 460, 1.06, 2.4)]}, trans="zoom", zoomAt=[960, 470])

# 6 — (우주) 왼쪽 분필 조이스틱·게임 패드(장난감) ⇢ 금빛 점선 ⇢ 오른쪽 옛 공장 터 항공사진이 분필 선으로 바뀜(AI 공장) · 가운데 물음표 별자리
put(6, [
    space(0, seed=53, drift=3, a=0.6),
    X("nxnva_toy", 0, x=470, y=420, glow="toy"),
    word("toy", "장난감", 470, 680, size=100, color=GOLDT),
    cine("fac", 1460, 430, 600, 640, img="nva_naip", zoom=(1.19, 1.19), feather=0.18, fin=0.9, grade=NAIPG),
    X("nxnva_site", "guar", x=0, y=0, pts=FACLOOP, draw=0.0, dur=1.2, lit=[[0.3, 1.0]], ldur=1.4, n=60, seed=29),
    label("fac", "AI 공장 · 옛 우라늄 공장 터", 1460, 790, size=42, color=GRAYT),
    dpath("fac", [[[790, 560], [880, 680], [1040, 700], [1160, 600]]], draw=1.0, width=3, color=GOLDT),
    const("how", 980, 470, qmark(1.25), draw=1.6),
    label("guar", "보증인", 1450, 120, size=60, color=GOLDT),
], {"cue": {"toy": "장난감을", "how": "어떻게", "fac": "공장의", "guar": "보증인이"}}, trans="dissolve")

# ===================================================================================== 1장 · 5조 달러의 회사 — Q2
_BOX = [260, 120, 1560, 700]
# 7 — 장 표지(우주) → 시가총액 선 그래프 1999~2026 (나스닥 종가 × 공시 주식 수)가 왼쪽부터 그려져 오른쪽 끝에서 솟음 → '5조'에서 점 '2025.10.29 · 5조 달러'
put(7, [
    space(0, seed=23, drift=3),
    label(0.1, "1장", 960, 330, size=64, color=GRAYT, out=2.3, odur=0.5),
    word(0.3, "5조 달러의 회사", 960, 470, size=120, color="#ffffff", out=2.3, odur=0.5),
    X("nxnva_mcap", 2.3, x=0, y=0, box=_BOX, r0=[1999, 2027], line=[[2025.8247, "mc", 2.4]], ylab=True, fin=0.7,
      marks=[[2025.8247, 5.0311, "2025.10.29 · 5조 달러", "five", "gold", -70, -40]], **{"from": 1999.06}),
    lt(2.5, "엔비디아 시가총액 (달러)", 260, 50, size=40, color=GRAYT),
    src(2.5, MKT),
], {"cue": {"mc": "시가총액은", "five": "5조"}, "hook_cue": "five"}, trans="black")

# 8 — (칠판) 주식 한 장(207달러) × 더미(약 243억 주) = 저울 위 회사 건물 + '회사의 몸값' 값표 → '불었습니다' 건물이 커지며 금빛, 위로 화살
put(8, [
    word(0.2, "시가총액", 960, 100, size=92, color=LIGHT),
    X("nxnva_worth", 0, x=930, y=430, sc=1.15, a="a", b="b", c="c", grow="grow", price="207달러", count="약 243억 주"),
    label("a", "2025.10.29 종가", 240, 572, size=36, color=GRAYT),
    label("c", "5조 달러 ≈ 6,711조 원", 1310, 800, size=42, color=GRAYT),
], {"cue": {"a": "주식", "b": "수를", "c": "몸값입니다", "grow": "불었습니다"}}, bg="chalk", trans="dissolve")

# 9 — (그래프) 같은 그래프가 2023~2026으로 다가가며 선이 이어져 꼭대기 '2026.10.6 · 5.77조 달러' 금빛 (6조 선 없음)
_Z = [2022.9, 2027.05]
put(9, [
    X("nxnva_mcap", 0, x=0, y=0, box=_BOX, r0=[1999, 2027], r1=_Z, zoom=0.2, zdur=1.5, line=[[2026.7616, 1.4, 2.2]], fin=0.01,
      marks=[[2025.8247, 5.0311, "", 0.0, "ivory"], [2026.7616, 5.7657, "2026.10.6 · 5.77조 달러", "peak", "gold", -70, -36]], **{"from": 2025.8247}),
    lt(0, "엔비디아 시가총액 (달러)", 260, 50, size=40, color=GRAYT),
    label("top", "종가 기준 가장 높은 값", 1080, 830, size=46, color=GOLDT),
    src(0, MKT),
], {"cue": {"peak": "5.77조", "top": "가장"}, "hook_cue": "peak"}, trans="dissolve")

# 10 — (그래프) 꼭대기에서 선이 붉게 꺾여 내려옴 · '−29% · 5주' 붉은 화살 · '2026.11.10 · 4.07조 달러' (원인은 말하지 않음)
put(10, [
    X("nxnva_mcap", 0, x=0, y=0, box=_BOX, r0=_Z, fin=0.01, red=[2026.7616, 2026.8576, "nov", 1.4],
      marks=[[2025.8247, 5.0311, "", 0.0, "ivory"], [2026.7616, 5.7657, "2026.10.6 · 5.77조", 0.0, "gold", -70, -36],
             [2026.8575, 4.0702, "2026.11.10 · 4.07조 달러", "v", "red", -80, 120]],
      arrow=[2026.7616, 5.7657, 2026.8575, 4.0702, "−29% · 5주", "pct", 1180, 570], **{"from": 2026.7616}),
    lt(0, "엔비디아 시가총액 (달러)", 260, 50, size=40, color=GRAYT),
    src(0, MKT),
], {"cue": {"nov": "11월", "v": "4.07조", "pct": "29%"}}, trans="dissolve")

# 12 — (공시 + 막대) 실적 발표 원문 'Revenue of $96.2 billion, up 106%' 형광펜 · 막대 둘: 1년 전 석 달 467억 → 2026.5~7 962억 달러(금빛) · '두 배 넘게'
put(12, [
    doc(0, "nva_doc_q2rev", 960, 110, 1500, hl=H(DQ2R["rev"], "v"), pool=[0.4, 0.5], poolR=1.2),
    X("nxnva_bars", 0.2, x=1060, y=740, H=400, bw=240, gap=260, max=962, rh=60,
      bars=[["1년 전 석 달", 467, "467억", "q", "solid", "2025.5~7"], ["2026.5~7", 962, "962억 달러", "v", "gold", "석 달 매출"]],
      ratio=[0, 1, "", "dbl"]),
    label("dbl", "두 배 넘게 (+106%)", 680, 410, size=54, color=GOLDT),
    word("rev", "매출", 300, 300, size=96, color=LIGHT),
    src(0, "SEC 실적 발표 2026.8.26"),
], {"cue": {"rev": "매출입니다", "q": "석", "v": "962억", "dbl": "두"}, "hook_cue": "v", "mus": "signal"}, trans="dissolve")

# 13 — (청사진) 지폐 열 장 중 아홉 장 남짓이 오른쪽 데이터센터로 날아가 금빛이 되고, 한 장 남짓만 왼쪽 게임 패드 쪽에 남음 · 가운데 '92.5%'
put(13, [
    X("nxnva_bills", 0, x=960, y=440, go="dc", frac=0.925, left=[-560, 250], right=[560, 230]),
    word("nine", "92.5%", 960, 600, size=120, color=GOLDT),
    label("dc", "데이터센터 · 890억 달러", 1520, 790, size=46, color=GOLDT, depth=0),
    label("game", "게임 등 · 72억 달러", 400, 790, size=46, color=LIGHT, depth=0),
    label("v", "2026.5~7 석 달 매출 962억 달러", 960, 80, size=42, color=LIGHT, depth=0),
    label("dbl", "데이터센터 매출 · 1년 전의 두 배 넘게 (+117%)", 1440, 165, size=38, color=GOLDT, depth=0),
    src(0, "SEC 실적 발표 2026.8.26 (비율은 계산)"),
], {"cue": {"v": "890억", "dc": "데이터센터에서", "dbl": "두", "nine": "아홉", "game": "게임이", "bld": "거대한"},
    "cam": [("game", 860, 500, 1.08, 1.4), ("bld", 1060, 500, 1.08, 1.6)]}, bg="blueprint", trans="dissolve")

# 204 — (사람 점) 점 하나 = 100명, 420개가 가운데서 번져 화면을 채우고 · '셋'에서 왼쪽부터 310개가 금빛 (연구개발) · 위에 10-K 원문 형광펜
put(204, [
    doc(0, "nva_doc_10k_emp", 960, 95, 1240, hl=H(DEMP["emp"], "n") + H(DEMP["rd"], "rd"), pool=[0.5, 0.5], poolR=1.2),
    X("nxnva_people", 0.3, x=960, y=450, cols=35, rows=12, n=420, gold=310, sp=40, rd="three"),
    label("n", "약 4만 2천 명 · 점 하나 = 100명", 1140, 835, size=44, color=LIGHT),
    lt("rd", "연구개발 3만 1천 명", 200, 835, size=50, color=GOLDT),
    src(0, "SEC 10-K 2026.2.25"),
], {"cue": {"n": "4만", "three": "셋", "rd": "연구개발을"}, "hook_cue": "three"}, trans="dissolve")

# 14 — (원그래프) 직접 고객 한 곳 22% · 다른 한 곳 14% (이름 비공개 회색 사람) · 위에 10-K 원문 형광펜
put(14, [
    doc(0, "nva_doc_10k_cust", 960, 95, 1240, hl=H(DCUS["a"], "a") + H(DCUS["b"], "b"), pool=[0.5, 0.5], poolR=1.2),
    X("nxnva_pie", 0.2, x=700, y=480, r=220, th=86, slices=[[0.22, "gold", "a", "22%", 1.48], [0.14, "ivory", "b", "14%", 1.5]], center="매출"),
    dicon("a", "person", 1300, 340, s=0.55, draw=0.8, color="rgba(167,162,150,0.9)"),
    lt("a", "고객 A · 22%", 1400, 345, size=50, color=GOLDT),
    dicon("b", "person", 1300, 560, s=0.55, draw=0.8, color="rgba(167,162,150,0.9)"),
    lt("b", "고객 B · 14%", 1400, 565, size=50, color=LIGHT),
    label("b", "이름은 공시되지 않음", 1520, 720, size=40, color=GRAYT),
    label("few", "2025.2 ~ 2026.1", 700, 820, size=40, color=GRAYT),
    src(0, "SEC 10-K 2026.2.25"),
], {"cue": {"few": "많지", "a": "22%", "b": "14%"}}, trans="dissolve")

# 16 — (인물 + 인용) 젠슨 황 사진(총통부, CC BY)을 어둡게 왼쪽에 · 오른쪽 실적 발표 원문의 인용에 형광펜 'inflection point' → 'Now, compute is revenue' · '계산 능력 = 매출'
put(16, [
    cine(0, 520, 440, 900, 1080, img="g2_jensen_2023", zoom=(1.0, 1.06), fx=0.45, fy=0.25, feather=0.2, fin=0.8, grade="saturate(0.55) brightness(0.62) contrast(1.12)"),
    label("js", "젠슨 황 · 2026.8.26 실적 발표", 1340, 150, size=42, color=LIGHT),
    label("infl", "AI는 변곡점에 이르렀다", 1340, 300, size=50, color=LIGHT),
    sans("now", "“Now, compute is revenue.”", 1340, 470, size=58, color=LIGHT),
    I("underline", "now", x=1440, y=500, w=520, color=GOLDT, width=6),
    word("now", "계산 능력 = 매출", 1340, 650, size=92, color=GOLDT, dt=0.5),
    src(0, "Photo: 總統府 (CC BY 2.0) · SEC 실적 발표 2026.8.26"),
], {"cue": {"js": "젠슨", "infl": "변곡점에", "now": "이제"}, "hook_cue": "now", "hero": True}, trans="dissolve")

# 17 — (우주) 두 빛 이름표(엔비디아 · 오픈AI) → '두' 회사 사이 굵은 금빛 선 → '대규모로' 아래 바닥에 서버 선반이 가운데부터 줄지어 깔림
put(17, [
    space(0, seed=31, drift=2, a=0.6),
    flow(0.3, 1760, 200, 480, 330, n=70, speed=0.32, bend=0.08, out="two", odur=0.8),
    flow(0.5, 1760, 520, 480, 360, n=50, speed=0.28, bend=-0.1, out="two", odur=0.8),
    *[orb(0.2 + i * 0.25, x, y, r=r, out="oa", odur=0.6) for i, (x, y, r) in enumerate([(1700, 170, 22), (1780, 330, 16), (1690, 520, 20), (1590, 610, 14)])],
    label(0.4, "계산 능력을 사려는 회사들", 1500, 110, size=44, color=GRAYT, out="two", odur=0.6),
    X("nxnva_link", 0, x=960, y=380, d=560, bT="oa", link="two", racks="big", pre=True),
    label("two", "2025.9.22 발표", 960, 130, size=50, color=GOLDT),
    label("big", "엔비디아 시스템을 대규모로", 960, 210, size=46, color=LIGHT),
], {"cue": {"oa": "오픈AI", "two": "두", "big": "대규모로"}}, trans="dissolve")

# 18 — (번개 + 금화) 번개 열 개가 차례로 켜짐 '10GW' → '깔리는'에서 번개 아래 금화 더미가 차례로 쌓임 → '최대 1,000억 달러 · 투자 의향'
put(18, [
    word("gw", "10GW", 960, 110, size=104, color=GOLDT),
    X("nxnva_bolts", 0, x=960, y=440, gw="gw", coin="coin", sp=150),
    label("elec", "데이터센터가 쓰는 전기의 크기", 960, 640, size=42, color=GRAYT, out="coin", odur=0.5),
    label("max", "최대 1,000억 달러", 960, 700, size=66, color=GOLDT),
    label("int", "투자 의향 (letter of intent)", 960, 780, size=42, color=LIGHT),
    src(0, "엔비디아 블로그 2025.9.22"),
], {"cue": {"gw": "10기가와트", "elec": "전기의", "coin": "깔리는", "max": "최대", "int": "뜻이"}, "hook_cue": "max"}, trans="dissolve")

# 19 — (공시) 같은 번개·금화가 흐린 점선(아직 약속)으로 남아 더 흐려지고 · 연차보고서 원문 'There is no assurance …' 형광펜 · '보장 없음'
put(19, [
    word("loi", "의향서", 960, 90, size=84, color=LIGHT),
    X("nxnva_bolts", 0, x=960, y=330, ghost=True, dim="ar", sp=150, sc=0.62, paper=True),
    label("ar", "엔비디아 연차보고서 (10-K) · 2026.2.25", 960, 520, size=42, color=LIGHT),
    doc("ar", "nva_doc_10k_oa", 960, 620, 1500, hl=H(DOA["no"], "no"), pool=[0.5, 0.5], poolR=1.3),
    word("no", "보장 없음", 960, 800, size=92, color=REDT),
], {"cue": {"loi": "의향서였기에", "ar": "연차보고서에", "no": "보장은"}}, trans="dissolve")

# 20 — (칠판) 흐린 점선 막대 '의향 최대 1,000억' 옆에 진한 금빛 막대 '300억 달러' · 점선 막대의 3분의 1 높이에 붉은 점선이 그어져 그 아래임을 보여 줌
put(20, [
    label(0.2, "2026.2.25 연차보고서 → 이틀 뒤 2026.2.27", 960, 90, size=44, color=GRAYT),
    X("nxnva_bars", 0, x=960, y=760, H=560, bw=260, gap=280, max=1000, vsize=60,
      bars=[["의향서 (2025.9)", 1000, "최대 1,000억", 0.2, "dash"], ["실제 투자 (2026.2)", 300, "300억 달러", "v", "gold", "오픈AI 발표 2026.2.27"]],
      third=[0, "3분의 1", "third"]),
], {"cue": {"v": "300억", "third": "3분의"}, "hook_cue": "v"}, bg="chalk", trans="dissolve")

# 21 — (청사진) 원근 광장: 둘레 노점 사이로 모델 상자들이 오감 → '허깅페이스를' 가운데 금빛 깃발 · '119억' · '열어' 네 문이 열리고 다른 색 칩들이 들어옴 · 8-K 원문
put(21, [
    X("nxnva_plaza", 0, x=960, y=600, rx=640, ry=185, flag="hf", open="open"),
    label("plaza", "AI 모델을 나누는 광장 · 엔비디아의 판 위로", 960, 840, size=44, color=GRAYT),
    word("hf", "허깅페이스", 520, 140, size=86, color=GOLDT, depth=0),
    label("v", "약 119억 달러 · 2026.9.2 인수 계약", 520, 235, size=40, color=LIGHT, depth=0),
    label("end", "규제 승인 전 · 2027년 상반기 마무리", 520, 295, size=38, color=GRAYT, depth=0),
    doc("v", "nva_doc_8k_hf", 1400, 170, 720, rot=0.02, hl=H(DHF["px"], "v") + H(DHF["h1"], "end")),
    label("other", "다른 칩 회사에도", 1560, 420, size=44, color=LIGHT),
], {"cue": {"plaza": "광장", "hf": "허깅페이스를", "v": "119억", "other": "다른", "open": "열어", "end": "2027년"},
    "cam": [(0.0, 960, 470, 1.04), ("open", 960, 440, 1.0, 1.6)]}, bg="blueprint", trans="dissolve")

# 22 — (어두운 판) 바닥 판 위에 칩 → 금화 → 공장이 차례로 놓이고, '칩만'에서 금빛 선으로 이어짐
put(22, [
    X("nxnva_trio", 0, x=960, y=560, w=1150, sc=1.3, a="a", b="b", c="c", all="all"),
    label("a", "칩을 팔고", 467, 740, size=50, color=LIGHT),
    label("b", "고객에게 투자하고", 960, 740, size=50, color=LIGHT),
    label("c", "임대료까지 보증", 1453, 740, size=50, color=GOLDT),
], {"cue": {"a": "칩을", "b": "투자하고", "c": "보증하는", "all": "칩만"}, "hook_cue": "all"}, trans="dissolve")

# 23 — (우주) 칩 하나만 남고, 아래 시간 띠가 2026 → 1993 으로 감김 · '무엇을 믿고?'
put(23, [
    space(0, seed=19, drift=3, a=0.6),
    X("nxnva_chip", 0, x=960, y=270, w=250, lab="", glow="chip", draw=0.8),
    X("nxh1_rewind", 0, x=960, y=440, s="", to=1993, at="yr", dur=2.6, sp=150, ry=180, **{"from": 2026}),
    label("q", "무엇을 믿고?", 960, 780, size=60, color=GOLDT),
], {"cue": {"chip": "칩", "yr": "1993년의", "q": "무엇을"}}, trans="dissolve")

# ===================================================================================== 2장 · 쫓아내지 않는 식당 — Q3
# 24 — 장 표지(우주) → 분필 선 밤의 식당: 큰 창 밖 붉은 네온·별·가로등, 칸막이 자리, 매달린 등이 켜지고 '세' 엔지니어에서 탁자 위 커피잔 셋 + 김 (데니스 명판 사진은 AP라 쓰지 않음)
put(24, [
    space(0, seed=61, drift=2, a=0.45),
    label(0.1, "2장", 960, 330, size=64, color=GRAYT, out=2.3, odur=0.5),
    word(0.3, "쫓아내지 않는 식당", 960, 470, size=120, color="#ffffff", out=2.3, odur=0.5),
    X("nxnva_diner", 2.3, x=960, y=560, cups="three", neon=1.0, draw=2.0),
    label(3.0, "1993 · 실리콘밸리", 1290, 300, size=46, color=LIGHT, plate=PL, out="end", odur=0.4),
    label("coffee", "커피는 끝없이", 1290, 360, size=42, color=GOLDT, plate=PL, out="end", odur=0.4),
], {"cue": {"coffee": "커피를", "three": "세"}}, group="diner", trans="black")

# 25 — (같은 식당) 탁자로 다가가며 이름 카드 셋이 놓임 · 젠슨 카드 아래 '대만 출생' · 'LSI'에서 1999 공모 설명서의 이력 원문 형광펜 · '집도 근처'
put(25, [
    X("nxnva_ncard", "j", x=600, y=650, s="젠슨 황", w=250, h=110, rot=-0.05, gold=True),
    X("nxnva_ncard", "c", x=960, y=665, s="크리스 말라코스키", w=330, h=110, size=38),
    X("nxnva_ncard", "p", x=1320, y=650, s="커티스 프리엠", w=270, h=110, rot=0.05, size=40),
    label("tw", "대만 출생 · 어려서 미국으로", 600, 760, size=40, color=GOLDT),
    doc("lsi", "nva_doc_pros_bio", 1290, 250, 760, rot=0.02, hl=H(DBIO["lsi"], "lsi") + H(DBIO["lsi2"], "lsi")),
    label("lsi", "LSI 로직 (1985~1993) · 1999 공모 설명서", 1290, 365, size=40, color=LIGHT, plate=PL),
    label("home", "집도 이 식당 근처", 600, 815, size=40, color=LIGHT),
], {"cue": {"j": "젠슨", "c": "크리스", "p": "커티스", "tw": "대만에서", "lsi": "LSI", "home": "집도"},
    "cam": [("j", 960, 500, 1.1, 1.8)], "hero": True}, group="diner", trans="dissolve")

# 26 — (어두운 판) 큰 커피잔에 김 · '커피는'에서 주전자가 기울어 끝없이 따름 · 오른쪽 인용 'no one could chase you out' → '아무도 우리를 쫓아내지 않았다'
put(26, [
    X("nxnva_cup", 0, x=620, y=720, s2=2.3, pour="coffee"),
    I("text", 0.3, s="“…and no one could chase you out.”", x=1360, y=250, size=46, font="serif", color=LIGHT, maxW=860),
    I("underline", "chase", x=1460, y=268, w=560, color=GOLDT, width=6),
    word("none", "아무도 우리를", 1360, 450, size=84, color=LIGHT),
    word("chase", "쫓아내지 않았다", 1360, 570, size=84, color=GOLDT),
    label("much", "커피는 마음껏", 620, 820, size=44, color=GRAYT),
    label(0.5, "젠슨 황 · 엔비디아 블로그 2023.9.26", 1360, 720, size=38, color=GRAYT),
], {"cue": {"coffee": "커피는", "much": "마음껏", "none": "아무도", "chase": "쫓아내지"}, "hook_cue": "chase"}, trans="dissolve")

# 27 — (칠판) 15살의 포틀랜드 데니스: 위 작은 그림 셋(접시 닦기 · 테이블 치우기 · 서빙)이 차례로 · '커피잔을'에서 손 위로 커피잔이 탑처럼 쌓임 (맨 위 금빛)
put(27, [
    X("nxnva_store", 0, x=1470, y=620, w=460, h=250),
    X("nxnva_busboy", 0, x=960, y=440, a="a", b="b", c="c", cups="cups", n=7),
    label("a", "접시 닦기", 540, 240, size=44, color=LIGHT),
    label("b", "테이블 치우기", 960, 240, size=44, color=LIGHT),
    label("c", "서빙", 1380, 240, size=44, color=LIGHT),
    label("age", "열다섯 살 · 포틀랜드의 데니스", 1470, 690, size=46, color=GOLDT),
    label("cups", "“커피잔은 누구보다 많이”", 1470, 770, size=44, color=LIGHT),
], {"cue": {"age": "열다섯", "a": "접시를", "b": "테이블을", "c": "서빙을", "cups": "커피잔을"}}, bg="chalk", trans="dissolve")

# 28 — (공시 + 3D) 1999 공모 설명서 매출 표 머리 '(April 5, 1993)' 형광펜 · '1993.4.5' · 오른쪽에 금빛 3D 다면체가 돌며 '3D 그래픽'
put(28, [
    space(0, seed=67, drift=2, a=0.4),
    word("d", "1993.4.5", 600, 210, size=110, color=GOLDT),
    doc(0, "nva_doc_pros_rev", 600, 470, 1000, hl=H(DREV["hdr"], "d"), pool=[0.32, 0.35], poolR=0.9),
    label(0.3, "1999 공모 설명서 · 창업일", 600, 690, size=40, color=GRAYT),
    X("nxnva_ico", "goal", x=1440, y=380, r=170),
    label("game", "게임과 멀티미디어에", 1440, 640, size=46, color=LIGHT),
    word("g3d", "3D 그래픽", 1440, 750, size=90, color=GOLDT),
], {"cue": {"d": "4월", "goal": "목표는", "game": "게임과", "g3d": "3D"}, "hook_cue": "d"}, trans="dissolve")

# 29 — (청사진) 주전자 윤곽이 삼각형 그물로 쪼개지고 → '입체처럼' 칠해져 돌고 → '본사'에서 삼각형들이 날아가 본사 건물의 삼각 지붕이 됨
put(29, [
    X("nxnva_teapot", 0, x=760, y=430, r=190, wire=0.2, solid="solid", hq="hq", hqx=1300, hqy=600, hqw=720),
    word("tri", "삼각형", 760, 130, size=100, color=GOLDT),
    label("hq", "엔비디아 본사 · 각진 삼각형 건물", 1300, 820, size=44, color=LIGHT),
], {"cue": {"obj": "물체를", "tri": "삼각형", "solid": "입체처럼", "hq": "본사"}}, bg="blueprint", trans="dissolve")

# 30 — (어두운 판) 원근 바닥 위 공 하나 · 등에서 빛줄기가 점점 많아지고 공 뒤로 그림자 (현실을 재현하는 계산) → '풀' 에 빛줄기가 아래 칩으로 모임 · '꿈'
put(30, [
    X("nxnva_rays", 0, x=960, y=300, rays=0.6, chip="chip", n=170),
    sans("real", "“trying to reproduce reality”", 1460, 90, size=46, color=LIGHT),
    label("real", "현실을 재현하려 해서", 1460, 150, size=44, color=GRAYT, dt=0.3),
    word("cx", "복잡한 계산", 1460, 260, size=84, color=LIGHT),
    word("dream", "세 사람의 꿈", 1460, 560, size=84, color=GOLDT),
    label(0.4, "젠슨 황 · 2026.6 서울", 1460, 660, size=38, color=GRAYT),
], {"cue": {"real": "현실을", "cx": "복잡했다고", "chip": "풀", "dream": "꿈이었습니다"}, "hook_cue": "cx"}, trans="dissolve")

# 217 — (칠판) 왼쪽 컴퓨터(두뇌) 위에 무거운 짐 '어려운 계산' → '칩을'에 오른쪽 작은 칩이 그려지고 짐이 칩 쪽으로 옮겨 감(화살)
#        → '씨앗은'에 칩 위로 새싹이 자람 → '가속'에 금빛 낱말 '가속 컴퓨팅' (해석 한 줄)
_SEED = [[[1520, 700], [1520, 560]], [[1520, 640], [1462, 600], [1446, 552], [1488, 566], [1520, 616]],
         [[1520, 600], [1576, 548], [1604, 506], [1556, 516], [1520, 572]]]
put(217, [
    dicon(0, "computer", 520, 600, s=0.95, draw=1.0),
    label(0.4, "컴퓨터의 두뇌", 520, 810, size=46, color=GRAYT),
    dpath(0.2, [[[380, 300], [660, 300], [660, 400], [380, 400], [380, 300]]], draw=0.8, width=5, color="#efe8d8", out="chip", odur=0.6),
    label(0.5, "어려운 계산", 520, 352, size=50, color=LIGHT, out="chip", odur=0.6),
    dpath(0.9, [[[430, 410], [418, 450]], [[610, 410], [622, 450]]], draw=0.4, width=4, color=REDT, out="chip", odur=0.6),
    dpath("chip", [[[720, 600], [1060, 600]], [[1020, 570], [1060, 600], [1020, 630]]], draw=0.7, width=4, color=GOLDT),
    dicon("chip", "oa_chip", 1220, 600, s=0.8, draw=0.9),
    dpath("chip", [[[1080, 300], [1360, 300], [1360, 400], [1080, 400], [1080, 300]]], draw=0.8, width=5, color=GOLDT, dt=0.3),
    label("chip", "어려운 계산", 1220, 352, size=50, color=GOLDT, dt=0.5),
    label("chip", "그 일만 하는 칩", 1220, 810, size=46, color=LIGHT),
    dpath("seed", _SEED, draw=1.4, width=5, color="#9fd08a"),
    label("seed", "생각의 씨앗", 1620, 450, size=46, color=LIGHT),
    word("acc", "가속 컴퓨팅", 960, 140, size=100, color=GOLDT),
], {"cue": {"chip": "칩을", "seed": "씨앗은", "acc": "가속"}, "hook_cue": "acc"}, bg="chalk", trans="dissolve")

# 31 — (청사진) 칩 'NV1' 이 그려지고 · '표준이 없던' · '독자'에서 별 모양 꽂는 끝(혼자 다른 규격)이 금빛으로
put(31, [
    X("nxnva_plug", 0, x=700, y=430, mode="own", lab="NV1", at="own", empty="std", sx=760, media=0.5),
    label("nv1", "첫 칩 · 1995.5", 700, 640, size=52, color=LIGHT),
    label("std", "업계 표준 — 아직 없음", 1460, 250, size=48, color=GRAYT),
    word("own", "독자 규격", 1300, 700, size=92, color=GOLDT),
], {"cue": {"nv1": "NV1", "std": "표준이", "own": "독자"}, "mus": "winter"}, bg="blueprint", trans="dissolve")

# 32 — (칠판) 업계 표준 콘센트 셋(Direct3D · OpenGL) → NV1 의 별 모양 끝이 꽂히지 않고 튕김(붉은 X) → '급감'에서 1999 공모 설명서 원문으로 바뀌며 'significant reduction' · 'ceased development of the NV2' 형광펜
put(32, [
    X("nxnva_plug", 0, x=560, y=360, mode="miss", lab="NV1", sockets=3, st="ms", at="std", sx=700, out="drop", odur=0.6),
    label("ms", "업계 표준 · Direct3D · OpenGL", 1260, 690, size=46, color=LIGHT, out="drop", odur=0.6),
    doc("drop", "nva_doc_pros_nv1", 960, 400, 1180, hl=H(DNV1["d3d"], "drop") + H(DNV1["red"], "drop") + H(DNV1["nv2"], "nv2"), fin=0.7),
    label("drop", "1999 공모 설명서", 960, 120, size=44, color=LIGHT),
    word("fold", "NV2 개발 중단", 960, 760, size=84, color=REDT),
], {"cue": {"ms": "마이크로소프트", "std": "표준을", "drop": "급감했고", "nv2": "NV2도", "fold": "접어야"}, "hook_cue": "std"}, bg="chalk", trans="dissolve")

# 33 — (칠판) '세가 · 게임기 칩 계약' 서류가 '내려놓았고'에서 접혀 내려가고 · '파산을' 작은 회사 건물이 기울며 흔들리다 · '도움으로' 오른쪽 큰 금빛 손이 받쳐 바로 섬
put(33, [
    X("nxnva_prop", 0, x=930, y=400, sc=1.12, drop="drop", tilt="tilt", help="help", lc=""),
    label("sega", "세가와의 게임기 칩 계약", 420, 40, size=44, color=LIGHT),
    label("admit", "기술 선택이 틀렸다", 400, 760, size=48, color=REDT),
    label("tilt", "파산 직전", 1080, 770, size=48, color=REDT),
    label("help", "세가 경영진의 도움", 1480, 200, size=52, color=GOLDT),
], {"cue": {"sega": "세가와", "admit": "인정하고", "drop": "내려놓았고", "tilt": "파산을", "help": "도움으로"}}, bg="chalk", trans="dissolve")

# 34 — (우주) 졸업식 인용: 영어 원문 한 줄 → '실수를 마주하고' · '겸손하게' · '도움을 청한 것이' · '엔비디아를 살렸다' 가 차례로 · 오른쪽에 받쳐 세운 건물(33의 그림)이 금빛으로 남음
put(34, [
    space(0, seed=71, drift=2, a=0.55),
    label(0.2, "2023.5.27 · 국립대만대 졸업식", 760, 90, size=44, color=GRAYT),
    I("text", 0.4, s="“Confronting our mistake and, with humility, asking for help saved NVIDIA”", x=760, y=180, size=40, font="serif", color=LIGHT, maxW=1180),
    word("a", "실수를 마주하고", 760, 340, size=86, color=LIGHT),
    word("b", "겸손하게", 760, 470, size=86, color=LIGHT),
    word("c", "도움을 청한 것이", 760, 600, size=86, color=GOLDT),
    word("d", "엔비디아를 살렸다", 760, 730, size=86, color=GOLDT),
    X("nxnva_prop", 0, x=1290, y=360, final=True, nocon=True, sc=0.6, alpha=0.8),
], {"cue": {"ntu": "국립대만대", "a": "실수를", "b": "겸손하게", "c": "도움을", "d": "살렸다"}, "hook_cue": "d"}, trans="dissolve")

# 35 — (공시 + 원) 1999 공모 설명서 매출 표 '$1,182' 형광펜 → '118만 달러' · 오른쪽 원그래프 86% '한 고객'
put(35, [
    doc(0, "nva_doc_pros_rev", 640, 290, 1000, hl=H(DREV["y95"], "v"), pool=[0.55, 0.7], poolR=0.9),
    label("y95", "1995년 1년 매출 (천 달러)", 640, 500, size=42, color=GRAYT),
    word("v", "118만 달러", 640, 640, size=100, color=GOLDT),
    X("nxnva_pie", "p86", x=1440, y=420, r=200, th=80, slices=[[0.86, "gold", 0.1, ""]], center="86%", cs=96, cc="gold"),
    label("one", "그래픽카드 제조사 한 곳", 1440, 740, size=46, color=LIGHT),
    src(0, "SEC 1999 공모 설명서 (1999.1.21)"),
], {"cue": {"y95": "1995년의", "v": "118만", "p86": "86%가", "one": "고객에게서"}}, trans="dissolve")

# 36 — (청사진) 'RIVA 128' 칩의 표준 꽂는 끝이 콘센트에 맞게 꽂혀 빛이 흐름 → '매출은' 계단 막대 1995 · 1996 · 1997 (118만 → 391만 → 2,907만 달러) · '일곱 배 넘게'
put(36, [
    word(0.2, "회사를 살린 칩", 1250, 150, size=84, color=GOLDT, out="rev", odur=0.6),
    X("nxnva_plug", 0, x=560, y=330, mode="fit", lab="RIVA 128", sockets=1, at="std", sx=660, out="rev", odur=0.6),
    label("riva", "RIVA 128 · 1997.8", 560, 560, size=50, color=GOLDT, out="rev", odur=0.6),
    label("std", "업계 표준에 맞춤", 1220, 520, size=46, color=LIGHT, out="rev", odur=0.6),
    X("nxnva_bars", "rev", x=960, y=760, H=440, bw=210, gap=170, max=2907, vsize=50, rh=90,
      bars=[["1995", 118, "118만", 0.0, "solid"], ["1996", 391, "391만", 0.3, "solid"], ["1997", 2907, "2,907만 달러", 0.6, "gold"]],
      ratio=[1, 2, "", "x7"]),
    label("x7", "일곱 배 넘게", 860, 330, size=58, color=GOLDT),
], {"cue": {"riva": "리바", "std": "표준에", "rev": "매출은", "x7": "일곱"}, "hook_cue": "x7", "mus": "signal"}, bg="blueprint", trans="dissolve")

# 199 — (공시 + 분할) 1999 공모 설명서 표지 'PRICE $12 A SHARE' · '"NVDA"' 형광펜 · 오른쪽 금빛 주식 한 장이 여섯 번 쪼개져 480장 (2000 · 2001 · 2006 · 2007 · 2021 · 2024)
put(199, [
    doc(0, "nva_doc_pros_cover", 500, 440, 560, hl=H(DCOV["px"], "px") + H(DCOV["sym"], "nas"), pool=[0.5, 0.6], poolR=0.85),
    label(0.2, "1999.1.22 · 나스닥 상장", 500, 60, size=44, color=GOLDT),
    X("nxnva_split", 0.2, x=1330, y=420, w=640, h=360, at="split", step=0.5),
    label("six", "주식 분할 여섯 번", 1330, 120, size=46, color=LIGHT),
    src(0, "SEC 1999 공모 설명서 · 분할은 회사 공시"),
], {"cue": {"px": "12달러에", "nas": "나스닥에", "six": "여섯", "split": "분할을", "n480": "480주가"}, "hook_cue": "n480"}, trans="dissolve")

# 37 — (칩) 지포스 256 칩 — 사진을 못 받으면(위키미디어 429) 분필 칩: 'GeForce 256 · 1999.10' · '세계 최초의 GPU (회사 표현)'
put(37, [
    space(0, seed=73, drift=2, a=0.5),
    X("nxnva_die", 0, x=960, y=420, w=500, glow="gpu", draw=2.0),
    label("gf", "GeForce 256 · 1999.10", 960, 735, size=52, color=LIGHT),
    word("gpu", "세계 최초의 GPU", 960, 110, size=96, color=GOLDT),
    label("name", "(회사가 붙인 이름) · 칩 속 그림은 재연", 960, 810, size=42, color=GRAYT),
], {"cue": {"gf": "지포스", "gpu": "GPU라는", "name": "이름을"}, "hook_cue": "gpu"}, trans="dissolve")

# 205 — (칩 + 실루엣) 같은 칩 옆에 흐린 다른 칩 실루엣(이름 없이) · '당시 보도' · '이름을'에서 칩에 'GPU' 꼬리표가 매달림 · '발명?'
put(205, [
    X("nxnva_die", 0, x=620, y=430, w=330, draw=0.8),
    label(0.2, "GeForce 256", 620, 650, size=44, color=LIGHT),
    X("nxnva_ghost", "other", x=1320, y=430, w=300),
    label("rep", "당시 보도: 비슷한 칩, 거의 같은 때", 1320, 720, size=44, color=GRAYT),
    label("inv", "발명?", 960, 160, size=72, color=REDT),
    X("nxnva_tag", "name", x=620, y=40, len=110, s="GPU", w=200, h=90, size=54),
    label("name", "새 이름 붙이기", 620, 750, size=52, color=GOLDT),
], {"cue": {"other": "다른", "rep": "보도가", "inv": "발명이라기보다", "name": "이름을"}}, trans="dissolve")

# 38 — (칠판) 'GPU = 그래픽 처리 장치' · GPU 상자(작은 칸 여럿) → '두뇌인' CPU 상자(큰 칸 넷) 위의 '변환·조명' 짐(돌리기·빛) → '떼어' GPU 로 옮겨짐
put(38, [
    word(0.2, "GPU = 그래픽 처리 장치", 960, 100, size=84, color=GOLDT),
    X("nxnva_cg", 0, x=960, y=480, mode="move", gpuT=0.3, cpuT="cpu", bagIn="rot", bag="take", cpuSub="컴퓨터의 두뇌", gpuSub="화면 그리는 계산만"),
], {"cue": {"cpu": "두뇌인", "rot": "돌리고", "take": "떼어"}}, bg="chalk", trans="dissolve")

# 41 — (우주) CPU 상자와 GPU 상자가 나란히, 두 상자 위로 같은 짐이 하나씩 내려옴 → 가운데 물음표 별자리
put(41, [
    space(0, seed=79, drift=3, a=0.55),
    X("nxnva_cg", 0, x=960, y=500, mode="same", bag="same", bl="같은 계산"),
    const("q", 960, 520, qmark(0.8), draw=1.4),
], {"cue": {"same": "같은", "q": "무엇이"}}, trans="dissolve")
