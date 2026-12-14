"""엔비디아 편 홍보 쇼츠 4 (nv_s4) 화면 — '엔비디아 라벨을 떼고 SANDKYAN' (칩과 국경, 법무부 '혐의').
세로 1080×1920, 화면 절대 좌표 (패널 x 0~1080 · y 430~1390). 도우미는 _nv_svis_s1.py, 본편 8장 조각(nxnvd_world · nxnvd_crate · nxnvd_doors …)을
세로로 다시 놓음, 이 편 전용 = web/scenes/paper_noir_nvs4.js (nxnvs4_crowd · nxnvs4_crown). 문서는 SEC EDGAR 원문(8-K · 10-Q)과 법무부 보도자료(다시 조판).
사람 얼굴·이름 없음 (혐의 단계 인물) — 라벨 바꿔 달기는 분필 재연.
"""
from ._kit import I
from ._oa import num
from ._oa_nx import const, dicon, dpath, qmark
from ._oa_svis import vcredit, vspace
from ._oa_vis_mj import word
from ._nv_svis_s1 import (CAPT, GOLDT, GRAYT, LIGHT, REDT, G, end_card, fixed, outs, page, paper)
from ._nv_svis_s1 import lab2 as lab, lb2 as lb   # 2026-11-11: 이름표 66px 이상
from ._nv_svis_s1 import put as _put

VIS = {}
SEC = "SEC EDGAR 공시 원문"
DOJ = "미국 법무부 보도자료 (2025.12.8) · 문장을 다시 조판"
GEO = "지도: Natural Earth (퍼블릭 도메인)"
VPROJ = {"lon0": 68, "lat0": 40, "kx": 5.2}           # 세로 패널용 유라시아 (본편 8장 지도와 같은 투영, 폭만 줄임)
VBOX = [-25, -10, 160, 78]


def put(i, items, kw=None, **vk):
    _put(i, items, kw, vis=VIS, **vk)


def S4(name, t=0, **kw) -> dict:
    """이 편 전용 조각 (web/scenes/paper_noir_nvs4.js 의 nxnvs4_<name>)."""
    return I("nxnvs4_" + name, t, **{"in": "none", **kw})


def eurasia(t=0, x=540, y=900, draw=1.2, **kw) -> dict:
    return G("nxnvd_world", t, x=x, y=y, proj=VPROJ, box=VBOX, draw=draw, **kw)


def keep(item, dur=0.05):
    return {**item, "out": "end", "odt": 0.32, "odur": dur}


_FORE = dict(zoom=(1.0, 1.05), fx=0.5, fy=0.4, kb=7, feather=0.05)

# =====================================================================================================================
# 2026-11-11 평가 반영 대본 (9비트): 0초에 가장 센 그림(라벨을 바꿔 단 상자) · 2023.10 줄 뺌 · 압수·혐의 한 줄 · 10-Q 두 문장을 한 비트로 ·
# 끝 질문에서 밀수(라벨 바꾼 상자)를 회수 · 끝 그림 = 2025 AI 정상회의 실사 (네 편 끝 그림이 다름)
# 0 — (훅, 칠판 재연) 0초부터 창고 선반 앞 칩 상자: 'NVIDIA' 라벨이 들려 떨어지고 → 'SANDKYAN' 가짜 라벨이 탁 · 위에 큰 금빛 '1.6억 달러+' →
#     '혐의'에 붉은 '혐의 · 미국 법무부 발표'
put(0, [
    fixed(lb(0, "최소", 540, 540, px=66, color=GRAYT, **{"in": "none"})),
    fixed(num(0, 1.6, 540, 665, size=140, color=GOLDT, dec=1, suf="억 달러", **{"in": "none"})),
    G("nxnvd_crate", 0, x=470, y=1060, sc=0.66, peel=0.5, fake=1.3, ghost=99, fake_s="SANDKYAN", fin=0.05),
    lb("chip", "엔비디아 AI 칩 상자", 760, 1250, px=66, color=LIGHT),
    fixed(lab("alleg", "혐의 · 미국 법무부 발표 (재연)", 540, 1335, px=66, color=REDT)),
], {"cue": {"chip": "엔비디아", "sneak": "몰래", "alleg": "혐의.", "none": "미국"}}, bg="chalk", trans="cut")

# 1 — (우주 + 조판 문서) 법무부 보도자료: '떼어'에 'removed Nvidia labels' 형광펜 · '샌드키얀이라는'에 '“SANDKYAN” – a fake company' 형광펜 + 붉은 '샌드키얀'
put(1, [
    vspace(0, seed=91, drift=2, a=0.5, n=220),
    paper(0, x=540, y=900, w=1000, h=600, kind="web", site="U.S. DEPARTMENT OF JUSTICE · Office of Public Affairs", date="December 8, 2025",
          title=["U.S. Authorities Shut Down Major", "China-Linked AI Tech Smuggling Network"], ts=36,
          body=["… removed Nvidia labels and re-labeled", "the GPUs with the name “SANDKYAN”", "– a fake company …", "",
                "A criminal complaint is merely an allegation."], bs=30, bars=0,
          hl=[["b0", "peel", "gold", "removed Nvidia labels"], ["b1", "sand", "gold", "“SANDKYAN”"], ["b2", "none", "gold", "a fake company"],
              ["b4", "none", "red", "merely an allegation."]], rot=0.008),
    fixed(lab(0.2, "창고에서 · 법무부에 따르면", 540, 545, px=66, color=LIGHT, out="sand", odur=0.3)),
    fixed(word("sand", "샌드키얀", 540, 560, size=100, color=REDT)),
    fixed(lab("none", "있지도 않은 회사", 540, 1300, px=70, color=LIGHT)),
    fixed(vcredit(0, DOJ)),
], {"cue": {"ware": "창고에서", "peel": "떼어", "sand": "*샌드키얀*이라는", "none": "있지도"}, "hook_cue": "sand",
    "cam": [(0.0, 540, 900, 1.04, 0.05), ("sand", 540, 920, 1.0, 2.0)]}, trans="dissolve")

# 2 — (칠판) 처음부터 칩 둘 'H100' · 'H200' → 'CUDA로'에 둘이 금빛으로 빛나고 가운데 'CUDA' → 'AI'에 아래 데이터센터 선반 그림 '데이터센터의 AI 칩'
put(2, [
    G("nxnva_chip", 0, x=310, y=650, w=210, h=210, lab="H100", glow="cuda"),
    G("nxnva_chip", 0.15, x=770, y=650, w=210, h=210, lab="H200", glow="cuda"),
    word("cuda", "CUDA", 540, 880, size=120, color=GOLDT),
    dicon(0.3, "oa_dc", 540, 1120, s=1.5, draw=0.8),
    lb("ai", "데이터센터의 AI 칩", 540, 1335, px=70, color=LIGHT),
], {"cue": {"cuda": "*CUDA*로", "ai": "AI"}, "hook_cue": "cuda"}, bg="chalk", trans="dissolve")

# 3 — (칠판) 압수한 상자 더미에 압수 띠 두 줄 → '혐의입니다'에 붉은 '혐의' 도장 + 법무부 문장
put(3, [
    G("nxnvd_crate", 0, x=525, y=1120, sc=0.6, mode="pile", n=12, at=0.0, seize="seize", shelves=False),
    fixed(lab("seize", "압수 · GPU와 현금 5천만 달러+", 540, 545, px=66, color=GOLDT)),
    fixed(word("alleg", "아직 혐의", 540, 760, size=100, color=REDT)),
    fixed(lab("alleg", "“merely an allegation” — 법무부", 540, 1335, px=66, color=CAPT)),
], {"cue": {"seize": "압수했지만,", "alleg": "아직은"}, "hook_cue": "alleg"}, bg="chalk", trans="dissolve")

# 4 — (지도) 분필 유라시아가 그려지고 '국경을'에 금빛 '국경' → 'A100과'에 칩 둘이 서쪽에서 날아가다 국경에서 막힘(붉은 ×) · '러시아로'에 중국·러시아 테두리가 붉게
#     → '허가가'에 8-K(2022.8.31) 원문 'new license requirement … A100 and forthcoming H100' 형광펜
put(4, [
    eurasia(0, draw=1.2, hi=[["CHN", "ru", "red", 0.16], ["RUS", "ru", "red", 0.12]],
            chips=[[-20, 56, 31, 56, "chips", 1.0, "A100", "x"], [-20, 36, 74, 37, "chips", 1.0, "H100", "x"]], cs=0.5),
    fixed(word("border", "국경", 540, 560, size=100, color=GOLDT)),
    page("perm", "nvd_doc_8k22", 540, 1220, 760, 300, zoom=(1.0, 1.04), fx=0.5, fy=0.3, kb=6, feather=0.06,
         hl=[[0.487, 0.213, 0.982, 0.263, "perm", "gold", 0.3], [0.018, 0.263, 0.982, 0.313, "perm", "gold", 0.4],
             [0.018, 0.313, 0.982, 0.363, "perm", "gold", 0.4], [0.018, 0.3625, 0.51, 0.4125, "perm", "gold", 0.3]]),
    fixed(lab("ru", "중국·러시아로 보내려면 허가", 540, 1030, px=66, color=REDT)),
    fixed(vcredit(0, GEO + " · SEC 8-K 2022.8.31")),
], {"cue": {"border": "*국경*을", "chips": "A100과", "ru": "러시아로", "perm": "허가가"}, "hook_cue": "ru"}, trans="dissolve")

# 5 — (공시 + 분필 길, 추락) 10-Q 문장(2025.4 H20 허가 · 45억 달러) 형광펜 + 아래 위로 좁아지는 분필 길 끝의 'H20' 칩 → '허가'에 붉은 × → '45억'
put(5, [
    page(0, "nvd_doc_10q_h20", 540, 560, 1000, 160, zoom=(1.0, 1.03), kb=6, feather=0.04,
         hl=[[0.319, 0.143, 0.592, 0.268, "lic", "gold", 0.7], [0.845, 0.4, 0.989, 0.525, "cost", "gold", 0.4], [0.011, 0.529, 0.112, 0.654, "cost", "gold", 0.3]]),
    dpath(0.2, [[(110, 1370), (430, 980), (505, 790)], [(970, 1370), (650, 980), (575, 790)]], draw=1.2, width=4, color="#cfc9bb"),
    dicon("h20", "oa_chip", 540, 740, s=0.42, draw=0.6),
    lb("low", "성능을 낮춘 중국용", 540, 875, px=66, color=LIGHT),
    lb("h20", "H20", 540, 950, px=70, color=GOLDT),
    dpath("lic", [(470, 670), (610, 810)], draw=0.5, width=8, color=REDT) if False else dpath("lic", [[(470, 670), (610, 810)], [(610, 670), (470, 810)]], draw=0.5, width=8, color=REDT),
    word("cost", "45억 달러", 540, 1150, size=100, color=REDT),
    lb("cost", "엔비디아가 떠안은 비용", 540, 1255, px=66, color=LIGHT, dt=0.3),
    fixed(vcredit(0, "엔비디아 10-Q (2026.8.26) · " + SEC)),
], {"cue": {"low": "성능을", "h20": "*H20*까지", "lic": "허가", "cost": "45억"}, "hook_cue": "cost"}, trans="dissolve")

# 6 — ('그런데', 칠판) 국경의 문 두 짝: '허가했지만'에 왼쪽(미국) 문이 열리고 상자가 넘어오다 → '막았습니다'에 오른쪽(중국) 문이 닫힘 · 재고가 쌓임
put(6, [
    fixed(word("shut", "반대쪽 문", 540, 560, size=96, color=REDT)),
    G("nxnvd_doors", 0, x=540, y=1175, sc=0.85, open="us", shut="cn", stock="cn", n=9),
    lb("us", "미국 수출 허가", 300, 705, px=66, color=LIGHT),
    lb("cn", "중국 정부", 840, 705, px=66, color=REDT),
    lb("cn", "구매를 막음", 840, 780, px=66, color=REDT, dt=0.2),
    lb("cn", "팔지 못한 H20 재고", 540, 1320, px=66, color=GOLDT, dt=0.6),
], {"cue": {"shut": "닫혔습니다.", "us": "허가했지만,", "cn": "막았습니다."}, "hook_cue": "cn"}, bg="chalk", trans="dissolve")

# 7 — (공시 한 장) 10-Q(2026.8.26) 원문 인화: '사실상'에 'effectively foreclosed' 형광펜 · 큰 '사실상 배제'
#     → '경쟁사들이'에 둘째 형광펜(붉게) · 아래 이름 없는 다른 칩 둘레로 사람 점이 모여 무리가 커짐 (nxnvs4_crowd)
put(7, [
    page(0, "nvd_doc_10q_fore", 540, 790, 1000, 360,
         hl=[[0.147, 0.195, 0.841, 0.251, "fore", "gold", 1.0], [0.29, 0.253, 0.859, 0.309, "comp", "red", 1.0]], **_FORE),
    fixed(lab(0.3, "엔비디아 분기 보고서 · 2026.8.26", 540, 545, px=66, color=GRAYT)),
    {**fixed(lb("cn", "중국 데이터센터 시장에서", 540, 1080, px=66, color=LIGHT)), "out": "comp", "odur": 0.3},
    {**fixed(word("fore", "사실상 배제", 540, 1220, size=110, color=REDT)), "out": "comp", "odur": 0.3},
    S4("crowd", "comp", x=600, y=1180, n=220, at=0.2, dur=2.2, cw=110, R=190, nv=[-380, 0]),
    lb("comp", "엔비디아", 220, 1300, px=66, color=GOLDT),
    lb("grow", "경쟁사의 개발자·고객", 640, 1350, px=66, color=LIGHT, maxW=700),
    fixed(vcredit(0, SEC)),
], {"cue": {"cn": "중국", "fore": "*사실상", "comp": "경쟁사들이", "grow": "모았다고"}, "hook_cue": "fore"}, trans="dissolve")

# 8 — (끝, 지도) 흐린 유라시아 · '라벨을'에 0초의 SANDKYAN 상자가 국경선 위에 작게 → '국경이'에 국경이 붉게 · 가운데 왕관 칩 →
#     '왕좌는'에 왕관이 기울고 둘레에서 다른 칩 빛들이 다가옴 + 물음표 → '본편에서'에 2025 AI 정상회의 실사 본편 카드
put(8, [
    vspace(0, seed=97, drift=3, a=0.6),
    *outs([
        eurasia(0, draw=0, hi=[["CHN", "border", "red", 0.1]], fade=0.0, fadeTo=0.35),
        G("nxnvd_crate", "box", x=820, y=1210, sc=0.36, peel=-9, fake=-9, ghost=99, fake_s="SANDKYAN", shelves=False),
        S4("crown", 0.2, x=500, y=880, cw=170, q="crown", n=7),
        const("crown", 860, 640, qmark(0.7), draw=1.4),
        fixed(lb("border", "국경이 칩을 가르는 지금", 460, 1330, px=66, color=LIGHT, maxW=760)),
    ], "main"),
    *end_card("main", "nvd_wh_summit", "Official White House Photo (2025.7.23 AI 정상회의, 퍼블릭 도메인)", fx=0.58, fy=0.4, zoom=(1.25, 1.3)),
], {"cue": {"box": "라벨을", "border": "국경이", "crown": "왕좌는", "main": "본편에서"}}, trans="dissolve")
