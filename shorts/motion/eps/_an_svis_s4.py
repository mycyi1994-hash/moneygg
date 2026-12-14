"""앤트로픽 편 홍보 쇼츠 4 (an_s4) 화면 — '안전을 앞세운 AI 회사의 해적판 책 700만 부' (모순, 판결문 기준).
세로 1080×1920, 화면 절대 좌표 (패널 x 0~1080 · y 430~1390). 도우미는 _an_svis_s1.py, 본편 4장 조각(nxanb_piles · nxanb_blocks · nxanb_scan ·
nxanb_shelf · nxanb_balance · nxanb_ground · nxanb_light)을 세로로 다시 놓음, 이 편 전용 = web/scenes/paper_noir_ans4.js (nxans4_…).
판결문 = Bartz v. Anthropic, N.D. Cal. Dkt.231 (2025.6.23, 미국 법원 기록 · 퍼블릭 도메인) 쪽 그림(anb_bartz_p2 · p3 · p4 · p9) + 형광펜 (자리는 본편 _an_vis_b 와 같음).
'steal' 은 판사의 말이라 칠하지 않고 'slog' 만. 합의 금액·작품당 금액·자료 폐기는 보도 (화면에도 '보도').
"""
from ._kit import I
from ._oa import num
from ._oa_nx import const, dpath, qmark
from ._oa_svis import vcredit, vspace
from ._oa_vis_mj import word
from ._an_svis_s1 import CAPT, GOLDT, GRAYT, LIGHT, REDT, G, absg, doc, fixed, keep, lab, lb, main_card, outs
from ._an_svis_s1 import put as _put

VIS = {}
BARTZ = "판결문: Bartz v. Anthropic, N.D. Cal. Dkt.231 (2025.6.23) · 미국 법원 기록"


def put(i, items, kw=None, **vk):
    _put(i, items, kw, vis=VIS, **vk)


def S4(name, t=0, **kw) -> dict:
    """이 편 전용 조각 (web/scenes/paper_noir_ans4.js 의 nxans4_<name>)."""
    return I("nxans4_" + name, t, **{"in": "none", **kw})


# =====================================================================================================================
NOW = {"in": "none"}
# 0 — (훅) 0초 첫 프레임부터 금빛 '700만 부' + 칠판 바닥 위로 붉은 책 더미 셋이 곧바로 쌓임(0~1.5초) → '2021년부터'에 더미 아래 시기
#     → '판결문에'에 판결문 3쪽 한 구절만 크게 'pirated over seven million copies of books' 형광펜
put(0, [
    fixed(lb(0, "해적판으로 내려받은 책", 540, 482, px=50, color=CAPT, **NOW)),
    fixed(num(0, 700, 540, 650, size=140, color=GOLDT, suf="만 부", **NOW)),
    fixed(lb(0.2, "넘게", 880, 680, px=50, color=LIGHT)),
    G("nxanb_piles", 0, x=540, y=1040, w=900, draw=0, fin=0.01,
      piles=[[-290, 9, 0.0, "red"], [0, 14, 0.25, "red"], [290, 7, 0.5, "red"]]),
    fixed(lb("y21", "2021 초", 250, 1095, px=46, color=LIGHT)),
    fixed(lb("y21", "2021.6", 540, 1095, px=46, color=LIGHT, dt=0.2)),
    fixed(lb("y21", "2022.7", 830, 1095, px=46, color=LIGHT, dt=0.4)),
    doc("rul", "anb_bartz_p3", 540, 1225, 1000, 140, (0.415, 0.504, 2.55), fin=0.5, feather=0.1,
        hl=[[0.2437, 0.4956, 0.5819, 0.5124, "rul", "gold", 0.9]]),
    fixed(lab("site", "판결문 기준 · 해적판 사이트 세 곳", 540, 1330, px=48, color=REDT)),
    fixed(vcredit(0, BARTZ)),
], {"cue": {"rul": "판결문에", "y21": "2021년부터", "site": "사이트"}, "cam": [(0.0, 540, 910, 1.03, 0.05), ("rul", 540, 930, 1.0, 6.5)]}, bg="chalk", trans="cut")

# 1 — (실물 문서) 판결문 2쪽: '아모데이가'에 그 줄로 다가감 → '수고'에 'slog' 에만 형광펜 · 금빛 '수고' · 돌 셋 '법적 · 실무적 · 사업적'
put(1, [
    doc(0, "anb_bartz_p2", 540, 760, 1000, 560, (0.5, 0.80, 1.4), fin=0.5, feather=0.08,
        view=[["amo", 0.6, 0.868, 2.4, 1.6]], hl=[[0.7238, 0.8592, 0.7702, 0.876, "slog", "gold", 0.6]]),
    fixed(lab(0.1, "책을 사는 대신 해적판을 택한 까닭", 540, 495, px=50, color=LIGHT, out="amo", odur=0.3)),
    fixed(lab("amo", "아모데이가 썼다는 낱말", 540, 495, px=52, color=LIGHT)),
    G("nxanb_blocks", "legal", x=540, y=1200, w=280, h=96, gap=20, row=True, blocks=[["법적", 0], ["실무적", 0.35], ["사업적", 0.7]]),
    fixed(word("slog", "‘수고’ · slog", 540, 1300, size=84, color=GOLDT)),
    fixed(vcredit(0, BARTZ + " 2쪽")),
], {"cue": {"amo": "아모데이가", "legal": "법적·실무적·사업적", "slog": "'수고'를"}, "hook_cue": "amo"}, trans="dissolve")

# 2 — (칠판) 위 금빛 '‘세상의 모든 책’' → '구글'에 '구글 북스 출신 책임자 · 2024' → 책이 줄지어 와서 제본이 뜯기고 스캐너 빛을 지나 · '종이는'에 종이는 바닥으로
put(2, [
    fixed(word(0, "‘세상의 모든 책’", 540, 530, size=90, color=GOLDT)),
    fixed(lb("g", "구글 북스 출신 책임자 · 2024", 540, 630, px=50, color=LIGHT, out="buy", odur=0.3)),
    fixed(lb("buy", "종이책 수백만 권을 사서", 540, 630, px=52, color=LIGHT)),
    G("nxanb_scan", 0, x=560, y=950, s=0.78, go=0.0, tear="tear", beam="scan", toss="toss", n=4, per=1.0),
    fixed(lb("tear", "제본을 뜯고 스캔", 300, 1210, px=54, color=GOLDT)),
    fixed(word("toss", "종이는 버림", 770, 1280, size=80, color=REDT)),
    fixed(vcredit(0, BARTZ + " 1·4쪽")),
], {"cue": {"g": "구글", "buy": "종이책", "tear": "제본을", "scan": "스캔한", "toss": "종이는"}, "hook_cue": "toss"}, bg="chalk", trans="dissolve")

# 3 — (추락, 칠판) 위 '작가들의 집단소송' → '판결에서'에 법봉 · 두 갈래 더미: 왼쪽 미색 '사들인 책' · 오른쪽 붉은 '해적판' → '따로'에 가운데 금이 그어져 나뉨
put(3, [
    fixed(word(0, "작가들의 집단소송", 540, 530, size=88, color=LIGHT)),
    G("nxanc_gavel", "jud", x=540, y=700, s=0.55, at="jud"),
    fixed(lb("jud", "2025.6 판결", 540, 790, px=54, color=GOLDT, dt=0.3)),
    G("nxanb_piles", 0, x=540, y=1180, w=880, draw=0, fin=0.3,
      piles=[[-230, 10, 0.2, "ivory"], [230, 14, 0.5, "red"]]),
    dpath("apart", [[[540, 860], [540, 1190]]], draw=0.7, width=4, color="rgba(232,199,90,0.9)"),
    fixed(lb("buy", "사들인 책", 310, 1250, px=56, color=LIGHT)),
    fixed(lb("pir", "해적판", 770, 1250, px=56, color=REDT)),
], {"cue": {"jud": "판결에서", "buy": "사들인", "pir": "해적판을", "apart": "따로"}, "hook_cue": "apart",
    "cam": [(0.0, 540, 930, 1.06, 0.05), (0.2, 540, 910, 1.0, 6.0)]}, bg="chalk", trans="dissolve")

# 4 — ('그런데', 칠판) 분필 저울: '학습시킨'에 왼쪽 '공정 이용' 금빛 체크 + 판결문 9쪽 'exceedingly transformative' 한 구절 → '해적판을'에 오른쪽 '공정 이용 아님' 붉은 ✗ 로 기욺
put(4, [
    G("nxanb_balance", 0, x=540, y=740, bl=320, la="공정 이용", lb="", a="fair", b="pir", tilt=1, fin=0.4),
    fixed(word(0, "판사가 본 것", 540, 530, size=84, color=LIGHT, out="pir", odur=0.3)),
    fixed(word("pir", "해적판 보관은 아님", 540, 530, size=84, color=REDT)),
    fixed(lb("train", "책으로 AI 학습", 300, 1010, px=52, color=GOLDT)),
    fixed(lb("pir", "해적판을 쌓아 둠", 780, 1010, px=52, color=REDT)),
    doc("train", "anb_bartz_p9", 540, 1200, 1000, 150, (0.54, 0.504, 2.3), fin=0.5, feather=0.1,
        hl=[[0.3586, 0.4956, 0.718, 0.5124, "fair", "gold", 0.8]], out="pir", odur=0.4),
    fixed(lab("fair", "‘매우 변형적’ · 판결문 9쪽", 540, 1320, px=48, color=GOLDT, out="pir", odur=0.3)),
    fixed(vcredit(0, BARTZ + " 9쪽")),
], {"cue": {"train": "학습시킨", "fair": "공정", "pir": "해적판을"}, "hook_cue": "pir",
    "cam": [(0.0, 540, 900, 1.05, 0.05), (0.1, 540, 920, 1.0, 6.0)]}, bg="chalk", trans="dissolve")

# 5 — (우주) 큰 금빛 '15억 달러'(보도) · 우리 돈 약 2조 원 → '작품'에 작은 책 수백 권 중 한 권이 금빛으로 커지며 '약 3,000달러' → '해적판'에 붉은 더미가 빛 알갱이로 흩어짐
put(5, [
    vspace(0, seed=44, drift=2, a=0.5, n=200),
    fixed(lb(0, "그 뒤 · 작가 집단소송 합의 (보도)", 540, 495, px=50, color=CAPT, **NOW)),
    fixed(num("b15", 15, 540, 615, size=140, color=GOLDT, suf="억 달러", v0=0, roll=0.8)),
    fixed(lb("won", "약 2조 원", 540, 720, px=58, color=LIGHT)),
    G("nxanb_shelf", 0.2, x=540, y=960, cols=26, rows=5, cw=30, ch=40, go=0.0, one="one", to=[0, -10], osc=4.0, out="del", odur=0.5),
    fixed(word("one", "작품당 약 3,000달러", 540, 1230, size=70, color=GOLDT, out="del", odur=0.3)),
    S4("erase", "del", x=540, y=1260, n=9, go=0.4, dur=1.6),
    fixed(lb("del", "해적판 자료는 지움", 540, 1330, px=54, color=REDT)),
    fixed(vcredit(0, "보도: Bloomberg Law (2026.7.20 최종 승인) · 환율 1달러 = 1,334원")),
], {"cue": {"b15": "15억", "won": "2조", "one": "작품", "del": "해적판"}, "hook_cue": "b15"}, trans="dissolve")

# 6 — (끝) 원근 밤 바닥 · 뒤쪽 붉은 점선(넘은 선) · 앞에 금빛 선이 그어지고 불빛이 멈춤 · 물음표 → '본편에서'에 본편 카드 (펜타곤)
put(6, [
    vspace(0, seed=48, drift=3, a=0.6),
    *outs([
        absg("nxanb_ground", 0, 0.75, (960, 520), (540, 980), hy=360, ly=640, cross=0.1, draw="drew", fin=0.01),
        G("nxanb_light", 0, x=540, y=920, to=[0, 90], go=0.2, mdur=2.8, stop="drew", r=28, fin=0.01),
        fixed(word(0, "책에선 선을 넘은 회사", 540, 530, size=76, color=LIGHT)),
        fixed(lb(0.3, "책에서 넘은 선", 800, 800, px=50, color=REDT)),
        fixed(lb("drew", "끝까지 넘지 않을 선", 540, 1180, px=56, color=GOLDT)),
        const("q", 900, 660, qmark(0.6), draw=1.2),
    ], "main"),
    *main_card("main", "an_s4"),
], {"cue": {"drew": "그은", "q": "무엇이었을까요?", "main": "본편에서"}}, trans="dissolve")
