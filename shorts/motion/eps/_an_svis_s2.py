"""앤트로픽 편 홍보 쇼츠 2 (an_s2) 화면 — '대통령과 맞선 AI 회사, 안 된다고 한 2가지' (정치·법, 담담하게).
세로 1080×1920, 화면 절대 좌표 (패널 x 0~1080 · y 430~1390). 도우미는 _an_svis_s1.py, 본편 5장 조각(nxanc_floor · nxanc_clock · nxanc_stamp ·
nxanc_gavel · nxanc_scale · nxanc_note · nxanc_net)을 세로로 다시 놓음, 이 편 전용 = web/scenes/paper_noir_ans2.js (nxans2_…).
법원 기록 = Anthropic PBC v. U.S. Department of War, N.D. Cal. Dkt.134 가처분 결정문(미국 정부 저작물) — 8쪽 · 2쪽은 대본이 인용하지 않은 정치인 게시물 ·
비방 인용을 흐리게 한 판(anc_pi_p8b · anc_pi_p2b)만 씀. 정치인 얼굴 사진 없음. 항소법원은 화면에도 '보도'.
"""
from ._kit import I
from ._oa import num
from ._oa_nx import const, dpath, qmark
from ._oa_svis import vcredit, vspace
from ._oa_vis_mj import word
from ._an_svis_s1 import CAPT, GOLDT, GRAYT, LIGHT, REDT, G, doc, fixed, lab, lb, main_card, outs, paper, quote
from ._an_svis_s1 import put as _put
from ._an_vis_c import HL

VIS = {}
COURT = "결정문: N.D. Cal. 3:26-cv-01996 Dkt.134 (2026.3.26) · 미국 법원 기록"


def put(i, items, kw=None, **vk):
    _put(i, items, kw, vis=VIS, **vk)


def S2(name, t=0, **kw) -> dict:
    """이 편 전용 조각 (web/scenes/paper_noir_ans2.js 의 nxans2_<name>)."""
    return I("nxans2_" + name, t, **{"in": "none", **kw})


def note(t, x, y, lines, w=420, h=None, **kw):
    """어두운 쪽지 (본편 nxanc_note): lines = [(글, 크기, 색[, 글꼴])]."""
    h = h or round(sum(l[1] * 1.25 for l in lines) + 56)
    return G("nxanc_note", t, x=x, y=y, w=w, h=h, lines=[list(l) for l in lines], **kw)


STMT = dict(kind="web", site="Statement from Dario Amodei  ·  Feb 26, 2026", top=44, bs=30, bars=0,
            body=["frontier AI systems are simply not reliable", "enough to power fully autonomous weapons.", "",
                  "we cannot in good conscience accede", "to their request."])

# =====================================================================================================================
NOW = {"in": "none"}
# 영어 문서는 한 구절만 크게(글자 높이 약 3% 이상) + 한국어 풀이 (2026-11-12 평가: 폰에서 못 읽던 영어 문서 쪽)
# 0 — (훅, 칠판) 0초 첫 프레임부터 금빛 '2가지' · 아래 원근 바닥에 붉은 선 두 줄이 그어지며 '대규모 국내 감시' · '완전 자율 무기'
put(0, [
    fixed(lb(0, "안 된다고 한 것", 540, 495, px=56, color=GRAYT, **NOW)),
    fixed(num(0, 2, 540, 640, size=170, color=GOLDT, suf="가지", **NOW)),
    G("nxanc_floor", 0, x=540, y=930, hy=-150, bot=400, W=560, dot=[0.4, -130, -95],
      lines=[[90, "대규모 국내 감시", "surv", "red", 58], [270, "완전 자율 무기", "auto", "red", 64]]),
    fixed(lb("surv", "미국인을 겨냥한", 540, 1340, px=48, color=CAPT, out="auto", odur=0.3)),
    fixed(lb("auto", "사람 없이 표적을 골라 공격", 540, 1340, px=48, color=CAPT)),
], {"cue": {"surv": "대규모", "auto": "완전"}, "cam": [(0.0, 540, 910, 1.0, 0.05), (0.1, 540, 930, 1.06, 6.5)]}, bg="chalk", trans="cut")

# 1 — (실물 문서 한 구절) 결정문 7쪽 한 줄을 크게: '5시까지'에 'by 5:00 p.m. on February 27, 2026' 형광펜 + '2월 27일 오후 5시까지'
#     → '모든'에 같은 줄 앞쪽 'all lawful uses' 로 옮겨 형광펜 + '‘모든 합법적 사용’' · 아래 분필 시계 바늘이 5시로
put(1, [
    fixed(lab(0, "법원 기록 · 가처분 결정문 7쪽", 540, 495, px=48, color=CAPT, **NOW)),
    doc(0, "anc_pi_p7", 540, 650, 1000, 170, (0.72, 0.534, 3.1), fin=0.4, feather=0.1, kb=0,
        view=[["all", 0.40, 0.534, 3.1, 0.9]], hl=HL("p7_5pm", "five") + HL("p7_all", "all")),
    fixed(word("five", "2월 27일 오후 5시까지", 540, 800, size=72, color=GOLDT, out="all", odur=0.3)),
    fixed(word("all", "‘모든 합법적 사용’에 동의하라", 540, 800, size=64, color=LIGHT)),
    G("nxanc_clock", 0.2, x=540, y=1080, r=115, go="five", gdur=1.3, mark=5, **{"from": [4, 15], "to": [5, 0]}),
    fixed(lb("d27", "2026.2.27 시한", 540, 1290, px=54, color=LIGHT)),
    fixed(vcredit(0, COURT + " 7쪽")),
], {"cue": {"d27": "2026년", "five": "5시까지", "all": "'모든"}, "hook_cue": "five"}, trans="dissolve")

# 2 — (실사) 아모데이 (2023.7.25 상원 법사위 영상, 미국 정부 저작물) → '자율'에 붉은 '완전 자율 무기에 대해' + 성명 한 구절 'simply not reliable enough'
#     '아직 믿을 만하지 않다' → '양심상'에 '두 가지를 빼라는 요구' + 'we cannot in good conscience accede' '양심상 받아들일 수 없다'
put(2, [
    I("nx_cine", 0, x=540, y=700, w=1080, h=540, clip="sen23b_amodei", zoom=[1.3, 1.36], fx=0.5, fy=0.3, feather=0.16, fin=0.6, **{"in": "none"}),
    fixed(word("safe", "안전", 540, 548, size=96, color=GOLDT, plate="rgba(6,7,10,0.6)")),
    fixed(lab(0.3, "다리오 아모데이 · 앤트로픽 CEO", 540, 925, px=48, color=LIGHT)),
    fixed(lb("auto", "완전 자율 무기에 대해", 540, 1020, px=54, color=REDT, out="cons", odur=0.3)),
    fixed(lb("cons", "두 가지를 빼라는 요구에", 540, 1020, px=54, color=LIGHT)),
    fixed(quote("rel", "“not reliable enough”", "not reliable enough", "rel", 1120, bs=60, out="cons", odur=0.3)),
    fixed(quote("cons", "“in good conscience”", "in good conscience", "cons", 1120, bs=60)),
    fixed(word("rel", "아직 믿을 만하지 않다", 540, 1268, size=68, color=LIGHT, out="cons", odur=0.3)),
    fixed(word("cons", "양심상 받아들일 수 없다", 540, 1268, size=68, color=GOLDT)),
    fixed(vcredit(0, "영상: 미국 상원 법사위원회 (2023.7.25) · 성명 2026.2.26 문장")),
], {"cue": {"safe": "안전을", "auto": "자율", "rel": "믿을", "cons": "양심상"}, "hero": True, "hook_cue": "cons",
    "cam": [(0.0, 540, 900, 1.0, 0.05), (0.1, 540, 880, 1.05, 8.0)]}, trans="dissolve")

# 3 — (정적 뒤) 위 시계 3:47 · 5시까지 붉은 부채꼴 → '게시물로'에 결정문 8쪽에 실린 게시물 한 구절(다시 조판) → '이용약관을'에 'instead of our Constitution' 형광펜
#     + '우리 헌법 대신 이용약관?' → '사용'에 붉은 '연방 기관 사용 중단 지시'. 비방 문구는 옮기지 않음
put(3, [
    G("nxanc_clock", 0.1, x=250, y=600, r=118, go=0.4, gdur=1.4, mark=5, gap=True, **{"from": [3, 0], "to": [3, 47]}),
    fixed(word(0.3, "오후 3시 47분", 690, 575, size=80, color=LIGHT)),
    fixed(lb(0.7, "시한까지 1시간 13분", 690, 665, px=50, color=REDT)),
    fixed(lb("post", "대통령 게시물 · 결정문 8쪽 인용", 540, 790, px=48, color=CAPT)),
    fixed(quote("post", "“instead of our Constitution”", "instead of our Constitution", "tos", 900, bs=56)),
    fixed(word("tos", "우리 헌법 대신 이용약관?", 540, 1085, size=70, color=GOLDT)),
    fixed(lab("stop", "연방 기관에 사용 중단 지시", 540, 1230, px=56, color=REDT)),
    fixed(vcredit(0, COURT + " 8쪽 · 게시물 문장 다시 조판")),
], {"cue": {"post": "게시물로", "tos": "이용약관을", "stop": "사용"}, "hook_cue": "tos",
    "cam": [(0.0, 540, 910, 1.0, 0.05), ("post", 540, 930, 1.05, 6.5)]}, trans="dissolve")

# 4 — (추락, 칠판) 서류 '앤트로픽' 위로 도장 '공급망 위험'이 쾅 → 둘레 거래처 선이 끊김 → '결정문에'에 2쪽 한 줄을 크게 'never been applied to a domestic company' → '처음'
put(4, [
    G("nxanc_stamp", 0, x=540, y=800, card=[330, 380, "앤트로픽"], links=10, lr=260, at="risk", cut="risk", sw=420, sh=150,
      s1="공급망 위험", s2="SUPPLY-CHAIN RISK"),
    fixed(lb(0.1, "한 시간쯤 뒤", 540, 495, px=52, color=GRAYT)),
    doc("court", "anc_pi_p2b", 540, 1180, 1000, 150, (0.30, 0.231, 2.6), fin=0.4, feather=0.1, kb=0,
        hl=HL("p2_domestic", "us")),
    fixed(word("first", "미국 회사로는 처음", 540, 1310, size=70, color=GOLDT, plate="rgba(6,7,10,0.8)")),
    fixed(vcredit(0, COURT + " 2쪽")),
], {"cue": {"risk": "공급망", "court": "결정문에", "us": "미국", "first": "처음이었습니다"}, "hook_cue": "risk"}, bg="chalk", trans="dissolve")

# 5 — (실물 문서 한 구절) 결정문 2쪽 두 줄을 크게: '가처분을'에 법봉 → '기업'에 '“attempted corporate murder.”' → '주저앉힐'에 'would cripple Anthropic' 형광펜
put(5, [
    fixed(lab(0.1, "리타 린 판사 · 2026.3.26 가처분", 540, 505, px=52, color=LIGHT)),
    G("nxanc_gavel", 0.2, x=540, y=690, s=0.6, at="pi"),
    doc(0, "anc_pi_p2b", 540, 930, 1000, 220, (0.75, 0.398, 2.6), fin=0.5, feather=0.1, kb=0,
        hl=HL("p2_murder", "murder") + HL("p2_cripple", "crip")),
    fixed(lb("murder", "‘기업 살해 시도’ · 한 의견서의 표현", 540, 1115, px=50, color=CAPT)),
    fixed(word("crip", "회사를 주저앉힐 조치", 540, 1240, size=80, color=GOLDT, plate="rgba(6,7,10,0.8)")),
    fixed(vcredit(0, COURT + " 2쪽")),
], {"cue": {"pi": "가처분을", "murder": "'기업", "crip": "주저앉힐"}, "hook_cue": "crip",
    "cam": [(0.0, 540, 900, 1.0, 0.05), (0.1, 540, 920, 1.06, 7.5)]}, trans="dissolve")

# 6 — ('그런데', 칠판) 저울에 재판관 머리 셋: 하나는 오른쪽, 둘은 왼쪽 → '2대'에 2 : 1 로 기욺 + 쪽지 'D.C. 항소법원 · 2026.9.25 · 41 U.S.C. §4713' 붉은 '보도'
put(6, [
    note(0.2, 540, 560, [("DC 항소법원 · 2026.9.25", 46, LIGHT), ("41 U.S.C. §4713 · 법률 해설 보도", 36, CAPT, "sans")], w=820, h=150, tag="보도"),
    G("nxanc_scale", 0, x=540, y=820, bl=330, post=330, str=140, pan=130, mx=0.2,
      heads=[[1, "one"], [-1, "two"], [-1, "two"]], under=[[-1, "지정 유지", "keep", GOLDT], [1, "반대", "one", CAPT]]),
    fixed(word("two", "2 : 1", 540, 1300, size=100, color=LIGHT)),
], {"cue": {"rep": "보도에", "two": "2대", "one": "1로,", "keep": "그대로"}, "hook_cue": "two"}, bg="chalk", trans="dissolve")

# 7 — 위: 본안 판결(Dkt.251) 한 줄을 크게 'GRANTED' 형광펜 + 금빛 체크 '법정에서 이김' → 아래: '국방부'에 도장 자국 '공급망 위험'만 남음 + 붉은 '딱지는 남음'
put(7, [
    doc(0, "anc_final_p1", 540, 680, 1000, 170, (0.71, 0.565, 3.0), fin=0.4, feather=0.1, kb=0,
        hl=HL("fr_granted", "court")),
    S2("tick", "court", x=930, y=560, w=130),
    fixed(lab("court", "2026.8.27 본안 판결 · 앤트로픽 승소", 540, 860, px=52, color=GOLDT)),
    G("nxanc_stamp", "dod", x=540, y=1120, inkOnly=True, sw=440, sh=150, s1="공급망 위험", s2="SUPPLY-CHAIN RISK", links=0),
    fixed(lab("dod", "국방부 계약에서는 · 딱지가 남음", 540, 1320, px=56, color=REDT)),
    fixed(vcredit(0, "판결: N.D. Cal. Dkt.251 (2026.8.27) · 미국 법원 기록")),
], {"cue": {"court": "법정에서", "dod": "국방부", "tag": "딱지가"}, "hook_cue": "tag"}, trans="dissolve")

# 8 — (끝, 칠판) 분필 계단 막대 셋이 오르고 마지막 칸은 점선 + 물음표(값은 말하지 않음) '몸값' → '본편에서'에 본편 카드 (2023 백악관 회의, PD)
put(8, [
    *outs([
        fixed(lb(0, "정부와 싸우는 동안", 540, 500, px=56, color=LIGHT, **NOW)),
        fixed(word(0.1, "이 회사의 몸값", 540, 610, size=96, color=GOLDT)),
        dpath(0, [[[200, 1250], [200, 1130], [360, 1130], [360, 1250]], [[420, 1250], [420, 1040], [580, 1040], [580, 1250]],
                  [[120, 1250], [960, 1250]]], draw=0.8, width=4, color="rgba(239,232,216,0.85)"),
        dpath(0.6, [[[640, 1250], [640, 900], [800, 900], [800, 1250]]], draw=0.8, width=3, color="rgba(232,199,90,0.8)"),
        const("what", 720, 820, qmark(0.55), draw=1.2),
    ], "main"),
    *main_card("main", "an_s2"),
], {"cue": {"what": "어떻게", "main": "본편에서"}, "cam": [(0.0, 540, 930, 1.06, 0.05), (0.1, 540, 910, 1.0, 3.0)]}, bg="chalk", trans="dissolve")
