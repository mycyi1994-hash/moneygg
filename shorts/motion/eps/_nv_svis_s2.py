"""엔비디아 편 홍보 쇼츠 2 (nv_s2) 화면 — '하루 −30.7%, 그래도 연구비를 늘린 회사' (2008, CUDA의 비용).
세로 1080×1920, 화면 절대 좌표 (패널 x 0~1080 · y 430~1390). 도우미는 _nv_svis_s1.py, 본편 4장 조각(nxnvb_…)을 세로로 다시 놓음,
이 편 전용 = web/scenes/paper_noir_nvs2.js (nxnvs2_…). 주가는 나스닥 공식 일별 종가(분할 반영, 본편 _nv_vis_b.PX), 문서는 SEC EDGAR 원문.
"""
from ._kit import I
from ._oa import num
from ._oa_svis import vcredit, vspace
from ._oa_vis_mj import word
from ._nv_svis_s1 import (CAPT, GOLDT, GRAYT, LIGHT, REDT, SEC, G, end_card, fixed, outs)
from ._nv_svis_s1 import lab2 as lab, lb2 as lb   # 2026-11-11: 이름표 66px 이상
from ._nv_svis_s1 import put as _put
from ._nv_vis_b import PX, _RD, _REV

VIS = {}
NASDAQ = "주가: 나스닥 공식 일별 종가 (분할 반영)"


def put(i, items, kw=None, **vk):
    _put(i, items, kw, vis=VIS, **vk)


def S2(name, t=0, **kw) -> dict:
    """이 편 전용 조각 (web/scenes/paper_noir_nvs2.js 의 nxnvs2_<name>)."""
    return I("nxnvs2_" + name, t, **{"in": "none", **kw})


def keep(item, dur=0.05):
    """같은 그룹의 다음 비트가 똑같은 조각을 이어받을 때: 비트 끝에서 바로 사라짐 (겹쳐 그려지지 않게)."""
    return {**item, "out": "end", "odt": 0.32, "odur": dur}


_PXV = dict(x=540, y=1060, w=900, h=420, pts=PX)
_BARS = dict(x=540, y=1235, sc=1.2, rev=[41.0, 34.2], rd=[6.92, 8.56], hmax=380, lab=["2007.2~2008.1", "2008.2~2009.1"], bw=150, gap=200,
             rl=["41억 달러", "34억 달러"], dl=["6.92억", "8.56억"])
DOCG2 = "sepia(0.3) saturate(0.5) brightness(0.6) contrast(1.15)"

# =====================================================================================================================
# 0 — (훅, 그래프) 0초에 붉은 '−30.7%'가 굴러 서고, 아래 2008년 5~8월 나스닥 종가 하루 막대가 그려지다 7월 3일 막대가 뚝 → 붉은 점 '7.3'
put(0, [
    vspace(0, seed=61, drift=2, a=0.45, n=200),
    fixed(num(0, 30.7, 540, 600, size=160, color=REDT, dec=1, pre="−", suf="%", v0=0, roll=0.6)),
    fixed(lb(0.4, "하루 만에", 540, 705, px=66, color=LIGHT)),
    G("nxnvb_price", 0, **_PXV, v0=[2008.40, 2008.62], draw=[0.1, 2008.5027, 1.0, 2008.40], bars=True, red=[[2008.5, 2008.5027, 0.9]],
      marks=[[2008.5027, "2008.7.3", "jul", "red", 0, 70, 66]], ticks=[[2008.4167, "6월"], [2008.5, "7월"], [2008.5833, "8월"]], fin=0.4),
    fixed(lab("fall", "엔비디아 주가 · 하루 막대", 540, 1335, px=66, color=GRAYT)),
    fixed(vcredit(0, NASDAQ)),
], {"cue": {"jul": "7월", "fall": "떨어진"}, "cam": [(0.0, 540, 930, 1.05, 0.05), ("jul", 540, 910, 1.0, 1.4)]}, trans="cut")

# 1 — (공시) 2008.7.2 8-K 한 쪽: 날짜 → '노트북용'에 Item 8.01 로 다가가 'weak die/packaging material set' · 고장 · 충당금 형광펜 + 아래 노트북 칩에 금이 감
put(1, [
    G("nxnvb_doc", 0, x=540, y=780, w=1000, h=640, img="nvb_8k0702", v0=[0.5, 0.15, 1.0], fin=0.7, grade=DOCG2,
      view=[["nb", 0.58, 0.63, 1.9, 1.6]],
      hl=[[0.6075, 0.2121, 0.6859, 0.225, "jul", "gold", 0.5], [0.6573, 0.6318, 0.8455, 0.6447, "weak", "gold"], [0.4064, 0.6439, 0.5578, 0.6568, "fail", "red"],
          [0.4673, 0.6197, 0.678, 0.6326, "set", "gold"]]),
    fixed(lab(0.3, "SEC 8-K · 2008.7.2", 540, 540, px=66, color=GRAYT)),
    G("nxnvb_laptop", "nb", x=290, y=1335, sc=0.62, crack="weak"),
    lb("fail", "높은 비율로 고장", 740, 1200, px=66, color=REDT),
    lb("set", "수리·교환 비용", 740, 1295, px=66, color=GOLDT),
    fixed(vcredit(0, SEC)),
], {"cue": {"jul": "전날", "nb": "노트북용", "weak": "약한", "fail": "고장", "set": "수리와"}}, trans="dissolve")

# 2 — (칠판) 진열대의 그래픽카드 상자 격자 → '모든'부터 상자마다 차례로 금빛 'CUDA' 도장 (nxnvs2_cards) → '비싸고'에 '비싸고 오래 걸리는 투자'
put(2, [
    G("nxnvb_laptop", 0, x=250, y=1340, sc=0.5, crack=-9, out="all", odur=0.4),
    lb(0.2, "고장 = 노트북 칩", 700, 1290, px=66, color=REDT, out="all", odur=0.3),
    fixed(lb(0.1, "CUDA와는 상관없는 악재", 540, 545, px=70, color=REDT, out="all", odur=0.3)),
    fixed(lb("all", "2007 · 결정", 540, 545, px=66, color=GRAYT)),
    word("all", "모든 GPU에 CUDA", 540, 640, size=86, color=GOLDT),
    S2("cards", 0, x=540, y=950, cols=3, rows=3, bw=270, bh=120, gx=36, gy=44, stamp="all", step=0.2),
    lab("cost", "비싸고 오래 걸리는 투자", 540, 1240, px=70, color=GOLDT),
    lb("cost", "젠슨 황 회고 · 2023 졸업식 연설", 540, 1330, px=66, color=CAPT, dt=0.3),
], {"cue": {"bad": "CUDA와는", "all": "모든", "cost": "비싸고"}, "hook_cue": "all"}, bg="chalk", trans="dissolve")

# 3 — (그래프) 같은 종가가 2007~2009 로 물러나며 낭떠러지 · '금융'에 2007.10 고점 → '85%'에 붉은 구간 · '−85%' → '몸값은'에 바닥 '약 32억 달러'
put(3, [
    vspace(0, seed=63, drift=2, a=0.4, n=180),
    G("nxnvb_price", 0, x=540, y=1010, w=900, h=480, pts=PX, v0=[2008.40, 2008.62], view=["fin", 2007.0, 2009.5, 1.8],
      draw=["fin", 2009.5, 1.8, 2008.5027], bars=False, red=[[2007.7918, 2008.8852, "pct"]],
      marks=[[2007.7918, "2007.10 고점", "pct", "gold", 60, -44, 64], [2008.8852, "2008.11 바닥", "low", "red", 0, 74, 64]],
      ticks=[[2007.0, "2007"], [2008.0, "2008"], [2009.0, "2009"]], fin=0.5),
    fixed(lb(0.2, "세계 금융 위기", 540, 545, px=66, color=LIGHT)),
    fixed(word("pct", "−85%", 540, 660, size=130, color=REDT)),
    fixed(lab("cap", "바닥의 몸값 약 32억 달러", 540, 1330, px=66, color=LIGHT)),
    fixed(vcredit(0, NASDAQ + " · 시가총액 = 종가 × SEC 공시 주식 수")),
], {"cue": {"fin": "금융", "pct": "85%", "low": "빠졌고", "cap": "몸값은"}, "hook_cue": "pct"}, trans="dissolve")

# 4 — (칠판, 추락) 사람 아이콘 96명 중 일부가 붉게 흐려짐(약 360명 · 6.5%) → '임원'에 봉투 → '푼도'에 붉은 '0' + 8-K(2008.9.18) 원문 한 줄
put(4, [
    G("nxnvb_people", 0, x=540, y=740, cols=16, rows=6, gap=56, cutn=7, cut="out", env=[0, 420], zero="zero"),
    lab("out", "직원 약 360명", 540, 1010, px=70, color=REDT),
    lb("exec", "임원 성과급", 250, 1160, px=66, color=LIGHT),
    G("nxnvb_doc", "zero", x=540, y=1315, w=1000, h=120, img="nvb_8k0918", v0=[0.5, 0.755, 1.0], fin=0.5,
      hl=[[0.1879, 0.7279, 0.7337, 0.7817, "zero", "gold", 1.2]]),
    fixed(vcredit("zero", "SEC 8-K · 2008.9.18 · " + SEC)),
], {"cue": {"out": "내보냈고", "exec": "임원", "zero": "푼도"}}, bg="chalk", trans="dissolve")

# 5~6 — (청사진, 한 장면) 매출 막대 41억 → 34억(−16%) · '순손실' → ('그런데') 반대 방향 연구개발비 막대 6.92억 → 8.56억 (+24%) 금빛
put(5, [
    fixed(lb(0.2, "매출", 540, 545, px=74, color=LIGHT, out="end", odt=0.32)),
    keep(G("nxnvb_bars", "rev", **_BARS, go="rev", loss="loss", fin=0.5)),
    fixed(vcredit(0, "엔비디아 2009 회계연도 10-K · 실적 발표(2009.2.10) · " + SEC)),
], {"cue": {"rev": "그해", "loss": "순손실을"}, "hook_cue": "loss"}, bg="blueprint", group="fin", trans="dissolve")

put(6, [
    G("nxnvb_bars", 0, **_BARS, go=-5, loss=-5, rdAt="rd", upAt="up", fin=0.01),
    fixed(word("rd", "연구개발비는 오히려", 540, 560, size=84, color=GOLDT)),
    S2("arrows", "up", x=540, y=960, w=950, h=300),
    fixed(vcredit(0, "엔비디아 2009 회계연도 10-K · " + SEC)),
], {"cue": {"rd": "연구개발비는", "up": "24%"}, "hook_cue": "up"}, bg="blueprint", group="fin")

# 7 — (공시) 2009.2.10 실적 발표문: 머리 → '혁신에서는'에 젠슨 인용으로 다가가 'one of our best years of innovation' · 'CUDA and Tesla' 형광펜
put(7, [
    G("nxnvb_doc", 0, x=540, y=770, w=1000, h=600, img="nvb_pr0210", v0=[0.5, 0.22, 1.0], fin=0.7, grade=DOCG2,
      view=[["best", 0.3, 0.85, 2.0, 1.4]],
      hl=[[0.1742, 0.8361, 0.4417, 0.8616, "best", "gold"], [0.0994, 0.8603, 0.3492, 0.8858, "cuda", "gold"]]),
    fixed(lab(0.3, "실적 발표 · 2009.2.10 · 젠슨 황", 540, 540, px=66, color=GRAYT)),
    word("best", "혁신에서는 가장 좋은 해", 540, 1170, size=78, color=GOLDT),
    lb("cuda", "CUDA · 테슬라(계산용 GPU)", 540, 1295, px=66, color=LIGHT),
    fixed(vcredit(0, SEC)),
], {"cue": {"best": "혁신에서는", "cuda": "CUDA와"}, "hook_cue": "best"}, trans="dissolve")

# 8 — (칠판) 닫힌 문 복도: 분필 사람이 GPU 를 들고 문마다 두드리고, 지나온 문에 붉은 가위표 → '아무도'에 '아무도 원하지 않았다' + 원문
put(8, [
    G("nxnvb_doors", 0, x=540, y=1150, n=3, gap=300, walk="mem", per=1.3),
    word("nobody", "아무도 원하지 않았다", 540, 575, size=84, color=GOLDT),
    lb("nobody", "“nobody wanted GPUs”", 540, 680, px=66, color=CAPT, dt=0.3),
    lab("dev", "파울리우스 미치케비치우스", 540, 1250, px=66, color=LIGHT),
    lab("dev", "초기 CUDA 개발자 · 2026 GTC", 540, 1335, px=66, color=GRAYT, dt=0.3),
    fixed(vcredit(0, "엔비디아 블로그 · GTC 2026 CUDA 20주년 패널")),
], {"cue": {"dev": "초기", "mem": "기억합니다", "nobody": "아무도"}, "hook_cue": "nobody"}, bg="chalk", trans="dissolve")

# 9 — (끝, 청사진) 매출 선은 33억~50억 띠 안에서 평평 · 연구개발비 선은 오름 (2009~2016, SEC XBRL) → '언제'에 끝에 깃발 · 물음표 → '본편에서'에 본편 카드
put(9, [
    *outs([
        G("nxnvb_lines", 0, x=540, y=930, w=820, h=420, rev=_REV, rd=_RD, ymax=58, go=0.0, rdAt=0.4, ext=99, flag="when", q="when",
          band=[33, 50, 0.6], xl=["2009", "2016"],
          labels=[[3, 50.1, "연매출 33억~50억", 0.8, "ivory", 0, -60, 64], [4, 13.31, "연구개발비", 1.0, "gold", 0, -40, 64]], fin=0.5),
        word(0.1, "그 고집", 540, 570, size=100, color=GOLDT),
        fixed(vcredit(0, "SEC XBRL (엔비디아 연차보고서) · 2008.2~2016.1")),
    ], "main"),
    *end_card("main", "nvd_jensen_gtcj", "Photo: Masaru Kamikura (GTC Japan 2016), CC BY 2.0", fx=0.5, fy=0.45),
], {"cue": {"will": "고집은", "when": "언제", "main": "본편에서"}}, bg="blueprint", trans="dissolve")
