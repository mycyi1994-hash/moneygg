"""엔비디아 편 홍보 쇼츠 1 (nv_s1) 화면 — '우라늄 공장 터의 집세 보증인'. 본편과 같은 문법(맞춤 은유 · 실제 자료 · 변하는 움직임).
세로 1080×1920, 화면 절대 좌표. 가운데 패널 x 0~1080 · y 430~1390 (가운데 540, 910). 위는 제목 2줄, 아래는 자막. 글은 x 60~1020 · y 470~1350.
본편 조각(nxnva_… · nxnvb_… · nxnvc_… · nxnvd_… · nxnve_… · nxh*_…)은 이름 그대로 불러 세로 좌표로 다시 놓음, 이 편 전용 = web/scenes/paper_noir_nvs1.js (nxnvs1_…).
VIS = {비트 번호(0부터): {"vis": …, "kw": {…}}}. 사실·숫자·날짜는 대본(_nv_shorts_script.py)과 사실표 그대로.
이 파일의 도우미(put · G · fixed · lb · lab · main_card …)는 _nv_svis_s2~s4.py 도 가져다 씀.
"""
import re

from ._kit import I
from ._oa import V, num
from ._oa_nx import cine, const, dpath, flow, qmark
from ._oa_svis import vcredit, vspace
from ._oa_vis_mj import prt, word
from ._nv_vis_a import D8K, H, _sub

LIGHT, GOLDT, REDT, GRAYT, CAPT = "#f3efe6", "#e8c75a", "#d0655b", "#a7a296", "#d9d3c4"
PL = "rgba(6,7,10,0.8)"                                    # 실사·문서 위 글 받침
DOCG = "sepia(0.32) brightness(0.62) contrast(1.12)"       # 공시 종이 (어두운 판에서 눈부시지 않게)
NAIPG = "saturate(0.72) brightness(0.7) contrast(1.15)"
NAIP = "항공사진: USDA NAIP 2023 (퍼블릭 도메인)"
SEC = "SEC EDGAR 공시 원문"
WH = "Official White House Photo by Joyce N. Boghosian (퍼블릭 도메인)"
MAIN1, MAIN2 = "젠슨 황의 '가속 컴퓨팅'에서 시작된", "엔비디아의 AI 전략, CUDA"

VIS = {}

# ---- cue 점검 (엔진은 모르는 cue 를 0초로 조용히 처리함 → 조각 속 낱말 이름까지 cue={…} 에 있는지 확인)
_SKIP = {"type", "s", "img", "clip", "font", "color", "align", "grade", "name", "caption", "in", "outIn", "lab", "la", "lb", "lg", "lr", "full",
         "title", "authors", "body", "site", "date", "kind", "venue", "abs", "aff", "plate", "fake_s", "mode", "fly", "suf", "pre", "unit",
         "en", "ko", "src", "words", "code", "board", "rl", "dl", "xl", "word", "id", "ref", "crew", "side", "fill_c", "hc", "rgb", "ls",
         "icon"}
_TOK = {"red", "gold", "ghost", "teal", "x", "none", "end", "fade", "wipe", "pile", "label", "ivory", "dot", "cloud", "mol", "blank", "gpu", "cpu",
        "one", "many", "gun", "guns", "rev", "flat"}
_ID = re.compile(r"[a-z][a-z0-9_]*")


def _strs(v):
    if isinstance(v, str):
        yield v
    elif isinstance(v, (list, tuple)):
        for x in v:
            yield from _strs(x)
    elif isinstance(v, dict):
        for k, x in v.items():
            if k not in _SKIP:
                yield from _strs(x)


def put(i, items, kw=None, vis=None, **vk):
    """VIS[i] = 그림 + 설정. 조각 속 cue 이름이 cue={…} 에 다 있는지 확인 (없으면 멈춤)."""
    kw = kw or {}
    cue = kw.get("cue") or {}
    for it in items:
        for key, v in it.items():
            if key in _SKIP or key == "hl":
                continue
            for s in _strs(v):
                if _ID.fullmatch(s) and s not in _TOK:
                    assert s in cue, f"비트 {i}: 조각 {it.get('type')}.{key} 의 cue '{s}' 가 cue={{…}} 에 없음 ({sorted(cue)})"
        for row in it.get("hl") or []:
            c = row[1] if it.get("type") == "nxh2_paper" else row[4]
            assert not isinstance(c, str) or c in cue, f"비트 {i}: 형광펜 cue '{c}' 가 cue={{…}} 에 없음"
    for c in [kw.get("hook_cue")] + [r[0] for r in kw.get("cam") or []]:
        assert not isinstance(c, str) or c in cue, f"비트 {i}: hook_cue·cam '{c}' 가 cue={{…}} 에 없음"
    (vis if vis is not None else VIS)[i] = {"vis": V(items, **vk), "kw": kw}


def G(typ, t=0, **kw) -> dict:
    """본편·오픈AI 편 맞춤 조각 그대로 (이름 그대로, 스스로 움직임)."""
    return I(typ, t, **{"in": "none", **kw})


def S1(name, t=0, **kw) -> dict:
    """이 편 전용 조각 (web/scenes/paper_noir_nvs1.js 의 nxnvs1_<name>)."""
    return I("nxnvs1_" + name, t, **{"in": "none", **kw})


def fixed(it: dict) -> dict:
    """화면에 고정 (카메라가 다가가도 크기·자리 그대로)."""
    it["depth"] = 0
    return it


def lb(t, s, x, y, px=60, color=LIGHT, **kw) -> dict:
    """이름표 (글자 높이 px 그대로, 48px 이상)."""
    return I("text", t, s=s, x=x, y=y, size=px, font="hand", color=color, **kw)


def lab(t, s, x, y, px=60, color=LIGHT, **kw) -> dict:
    """사진·문서 위 이름표 (어두운 받침)."""
    return lb(t, s, x, y, px=px, color=color, plate=PL, **kw)


def doc(t, img, x, y, w, hl=(), **kw) -> dict:
    """공시 원문 조각 (인화한 문서처럼, 본편 nxh1_doc) + 형광펜 hl = [(u0, v0, u1, v1, cue)…]."""
    return G("nxh1_doc", t, img=img, x=x, y=y, w=w, fin=kw.pop("fin", 0.6), grade=kw.pop("grade", DOCG), hl=[list(h) for h in hl], **kw)


def paper(t, **kw) -> dict:
    """직접 조판한 인화지 (paper_noir_h2.js nxh2_paper) — 실제 문서의 문장만."""
    return G("nxh2_paper", t, **{"fin": 0.7, **kw})


def page(t, img, x, y, w, h, hl=(), **kw) -> dict:
    """실제 문서 한 쪽 인화 (paper_noir_h3.js nxh3_page) + 형광펜 hl [[u0,v0,u1,v1,cue,색,초]]."""
    return G("nxh3_page", t, img=img, x=x, y=y, w=w, h=h, hl=[list(r) for r in hl], **{"fin": 0.8, **kw})


def main_card(cue="main") -> list[dict]:
    """본편 안내 카드: 젠슨 황 인화 사진(중화민국 총통부 2023, CC BY 2.0) + 본편 제목 두 줄. 네 편 모두 같은 카드."""
    return [
        fixed(lb(cue, "본편", 540, 505, px=58, color=GOLDT)),
        prt(cue, "g2_jensen_2023", 540, 830, 620, 672, rot=-0.012, zoom=[1.0, 1.04], fin=0.5),
        fixed(lab(cue, MAIN1, 540, 1185, px=52, color=LIGHT, dt=0.2)),
        fixed(lab(cue, MAIN2, 540, 1270, px=62, color=GOLDT, dt=0.35)),
        fixed(vcredit(cue, "Photo: 總統府 (2023.11.9), CC BY 2.0")),
    ]


# ---- 쇼츠 2~4편 (2026-11-11 3인 평가 반영): 이름표 높이 1.5% → 폰에서 작음 · 네 편 끝 화면이 모두 같은 사진 → 편마다 다른 끝 그림
LB_MIN = 66          # 손글씨 한글 높이 ≈ 글자 크기 × 0.58 → 66px ≈ 화면 높이 2% 안팎


def lb2(t, s, x, y, px=60, color=LIGHT, **kw) -> dict:
    """쇼츠 2~4편 이름표: 66px 아래는 66px로, 넓은 글은 maxW 900 안에서 줄어듦."""
    return lb(t, s, x, y, px=max(px, LB_MIN), color=color, **{"maxW": 900, **kw})


def lab2(t, s, x, y, px=60, color=LIGHT, **kw) -> dict:
    """쇼츠 2~4편 사진·문서 위 이름표 (어두운 받침)."""
    return lb2(t, s, x, y, px=px, color=color, plate=PL, **kw)


def end_card(cue, img, credit, zoom=(1.0, 1.04), **pk) -> list[dict]:
    """본편 안내 카드 (편마다 다른 인화 사진) + 본편 제목 두 줄 — 큰 이름표."""
    return [
        prt(cue, img, 540, 820, 640, 600, rot=-0.012, zoom=list(zoom), fin=0.5, **pk),
        fixed(lab2(cue, MAIN1, 540, 1200, px=66, color=LIGHT, dt=0.2)),
        fixed(lab2(cue, "본편 · " + MAIN2, 540, 1295, px=68, color=GOLDT, dt=0.35)),
        fixed(vcredit(cue, credit)),
    ]


def outs(items: list, cue: str, odur=0.45) -> list:
    """이 cue 에서 함께 사라짐 (끝 비트에서 본편 카드로 바뀔 때)."""
    return [{**it, "out": cue, "odur": odur} for it in items]


# 옛 포츠머스 공장 터 둘레 길 (NAIP 2023 사진 → 세로 패널의 cine(540, 960, 1080, 860) 위 화면 좌표, 본편 _nv_vis_a 의 둘레와 같은 자리)
LOOPV = _sub(540, 960, 1080, 860, 1.0)

# =====================================================================================================================
# 0 — (훅, 우주 + 공시) 0초에 금빛 '1,050억 달러'가 굴러 서고, 뒤로 8-K 원문이 인화지처럼 깔림 → '임대료를'에 아래 이름표
#     → '상한'에 숫자 위로 금빛 상한선이 그어지고 원문 'capped at $105 billion' 에 형광펜
put(0, [
    vspace(0, seed=41, drift=2, a=0.55, n=260),
    doc(0, "nva_doc_8k", 540, 1060, 1000, rot=-0.02, fin=0.8, grade="sepia(0.4) brightness(0.42) contrast(1.02)", pool=[0.55, 0.47], poolR=0.85,
        hl=H(D8K["cap"], "lim"), alpha=0.9),
    I("shade", 0, side="top", a=0.5, span=0.45),
    fixed(num(0, 1050, 540, 650, size=150, color=GOLDT, suf="억 달러", v0=0, roll=0.6)),
    G("nxnva_ceil", "lim", x=540, y=545, w=430, lab="상한"),
    fixed(lab("rent", "AI 공장의 임대료 · 보증", 540, 770, px=58, color=LIGHT)),
    fixed(vcredit(0, "SEC 8-K · 2026.8.17 · " + SEC)),
], {"cue": {"rent": "임대료를", "lim": "약속한"}, "cam": [(0.0, 540, 900, 1.06, 0.05), ("lim", 540, 880, 1.0, 1.6)]}, trans="cut")

# 1 — (청사진) '약 140조 원' → '게임'에 1990년대 그래픽카드(위에 작은 게임 화면) → '지금은'에 오른쪽 데이터센터, 둘 사이 빛 흐름 → '가속'
put(1, [
    word(0, "약 140조 원", 540, 560, size=96, color=GOLDT, out="game", odur=0.4),
    lb(0.3, "1달러 = 1,334원", 540, 660, px=50, color=GRAYT, out="game", odur=0.4),
    G("nxnva_card90", "game", x=290, y=930, sc=0.95, screen="game"),
    lb("game", "게임 칩", 290, 1105, px=58, color=LIGHT, dt=0.3),
    G("nxnva_dc", "now", x=790, y=1030, w=420, h=280, n=6, lit="acc"),
    lb("now", "지금", 790, 1105, px=58, color=LIGHT),
    flow("now", 470, 900, 600, 880, n=40, speed=0.45, bend=-0.25),
    word("acc", "가속 컴퓨팅", 540, 1255, size=104, color=GOLDT),
], {"cue": {"game": "게임", "now": "지금", "acc": "가속"}}, bg="blueprint", trans="dissolve")

# 2 — (인화 사진) '세입자 · 오픈AI' 금빛 꼬리표가 매달려 내려옴 → '땅은'에 1952년 착공 현장 사진 → '우라늄을'에 공정 건물 사진이 겹쳐 놓임
#     → '오하이오의'에 이름표가 '오하이오 포츠머스 · 1952 착공 · 2001.5 농축 종료'로 바뀜 (미국 에너지부 사진, 미국 정부 저작물)
put(2, [
    vspace(0, seed=43, drift=2, a=0.4, n=200),
    G("nxnva_tag", 0.1, x=540, y=430, len=170, s="세입자 · 오픈AI", w=520, h=104, size=58, out="land", odur=0.5),
    prt("land", "nva_doe_c1", 520, 770, 760, 612, rot=-0.03, zoom=[1.0, 1.06]),
    prt("uran", "nva_doe_c2", 590, 1040, 720, 466, rot=0.03, zoom=[1.02, 1.08]),
    fixed(lab("nuke", "1950년대 · 핵무기·핵잠수함용 우라늄", 540, 1325, px=52, color=LIGHT, out="ohio", odur=0.3)),
    fixed(lab("ohio", "오하이오 포츠머스 · 1952 착공", 540, 1240, px=54, color=LIGHT)),
    fixed(lab("ohio", "2001.5 농축 종료", 540, 1325, px=54, color=GOLDT, dt=0.3)),
    fixed(vcredit("land", "사진: 미국 에너지부 (Portsmouth Site, 1952~1953)")),
], {"cue": {"land": "땅은", "nuke": "핵무기와", "uran": "우라늄을", "ohio": "오하이오의"},
    "cam": [("land", 520, 780, 1.08, 1.4), ("uran", 580, 1000, 1.08, 1.6), ("ohio", 540, 910, 1.0, 1.2)]}, trans="dissolve")

# 3 — (항공사진) 2023년 옛 공장 터를 위에서 · '이곳을'에 둘레 길이 금빛으로 그려지고 · '20년'에 위 20칸 띠 · '차례로'에 둘레 안 불빛이 아래부터 켜짐
put(3, [
    vspace(0, seed=45, drift=2, a=0.5, n=160),
    cine(0, 540, 960, 1080, 860, img="nva_naip", zoom=(1.0, 1.0), feather=0.06, fin=0.8, grade=NAIPG),
    G("nxnva_site", 0, x=0, y=0, pts=LOOPV, draw="here", dur=1.6, lit=[["step", 1.0]], ldur=2.0, n=150,
      bar={"x0": 150, "x1": 930, "y": 600, "at": "y20", "n": 20, "step": 0.05}),
    fixed(lab("y20", "오픈AI · 20년 임대", 540, 495, px=60, color=LIGHT)),
    fixed(lab("y28", "2028년부터 차례로", 540, 1320, px=60, color=GOLDT)),
    fixed(vcredit(0, NAIP)),
], {"cue": {"here": "이곳을", "y20": "20년", "y28": "2028년부터", "step": "차례로"}, "hook_cue": "step",
    "cam": [(0.0, 540, 960, 1.04, 0.05), ("here", 540, 990, 1.0, 2.6)]}, trans="dissolve")

# 4 — (공시 + 그릇, 추락) 8-K 원문에 '파산' · '임대료 미납' · '부족분' 형광펜 → 아래 임대료 그릇: '파산'에 오픈AI 관이 끊기고 빈 칸(붉은 점선 '부족분')
#     → '메웁니다'에 엔비디아 금화가 떨어져 채움
put(4, [
    doc(0, "nva_doc_8k", 540, 660, 920, rot=-0.015, pool=[0.6, 0.78], poolR=0.9,
        hl=H(D8K["ins"], "ins") + H(D8K["fail"], "fail") + H(D8K["short"], "short")),
    G("nxnva_fill", 0.3, x=470, y=1335, sc=1.2, w=240, h=250, pipe=150, nxo=150, stop="ins", fill="fill", back=99, full="보장 임대료", lg="부족분"),
    fixed(vcredit(0, "SEC 8-K · 2026.8.17 · " + SEC)),
], {"cue": {"ins": "파산하거나", "fail": "못", "short": "모자라는", "fill": "메웁니다"}, "hook_cue": "fill"}, trans="dissolve")

# 5 — (칠판) 바닥 판 위에 '칩을'에 칩이 놓이고 → '집세까지'에 공장 건물이 놓임 → '떠안을'에 둘이 금빛 선으로 이어지고 위에 '보증인'
put(5, [
    G("nxnva_trio", 0, x=540, y=1010, w=860, a="chip", b=99, c="rent", all="hold"),
    lb("chip", "칩을 팔고", 253, 1135, px=56, color=LIGHT),
    lb("rent", "집세까지", 827, 1135, px=56, color=GOLDT),
    word("hold", "보증인", 540, 600, size=118, color=GOLDT),
    lb("hold", "고객의 집세를 떠안을 수도", 540, 715, px=52, color=LIGHT, dt=0.3),
], {"cue": {"chip": "칩을", "rent": "집세까지", "hold": "떠안을"}}, bg="chalk", trans="dissolve")

# 6 — ('그런데', 항공사진) 같은 터를 가까이 · '짝이'에 금빛 '짝이 되는 약속' → '몇'에 그 터 위로 칩 윤곽만 줄지어 들어섬(원근)
#     → '칩만'에 아래 '엔비디아 칩만 · 몇 가지 예외 빼고' + 8-K 원문 구절
put(6, [
    cine(0, 540, 910, 1080, 960, img="nva_naip", zoom=(1.45, 1.55), fx=0.48, fy=0.52, feather=0.06, fin=0.8, kb=8,
         grade="saturate(0.7) brightness(0.72) contrast(1.12)"),
    I("shade", 0, side="top", a=0.8, span=0.3),
    I("shade", 0, side="bottom", a=0.85, span=0.32),
    fixed(lab("pair", "짝이 되는 약속", 540, 520, px=70, color=GOLDT)),
    G("nxnve_lineup", "few", x=0, y=0, at=0.0, dur=2.4,
      rows=[[820, 230, 850, 34, 7], [900, 190, 890, 40, 8], [990, 150, 930, 48, 8], [1095, 110, 970, 56, 8]]),
    fixed(lab("only", "엔비디아 칩만 · 몇 가지 예외 빼고", 540, 1245, px=56, color=GOLDT)),
    fixed(lb("only", "“subject to limited exceptions” — 8-K", 540, 1325, px=48, color=CAPT, dt=0.4, plate=PL)),
    fixed(vcredit(0, NAIP + " · SEC 8-K 2026.8.17")),
], {"cue": {"pair": "짝이", "few": "몇", "only": "칩만"}, "hook_cue": "only", "cam": [(0.0, 540, 910, 1.0, 0.05), ("few", 540, 960, 1.05, 2.4)]}, trans="dissolve")

# 7 — (조판 문서 + 두 캠퍼스) 8-K 문장 'an additional 3.8 gigawatts … in its sole discretion' · 아래 같은 터의 두 캠퍼스(왼쪽 금빛 = 처음 몫)
#     → '더'에 첫 형광펜 · '선택권도'에 둘째 형광펜과 오른쪽 점선 캠퍼스가 그려져 금빛으로 (nxnvs1_gw)
put(7, [
    vspace(0, seed=47, drift=2, a=0.45, n=200),
    paper(0, x=540, y=690, w=1000, h=470, kind="web", site="FORM 8-K · NVIDIA (2026.8.17)", title=[], bs=38, bars=0, top=74,
          body=["NVIDIA also can provide credit", "support to secure approximately", "an additional 3.8 gigawatts at", "the Portsmouth Site, exercisable", "in its sole discretion."],
          hl=[["b2", "more", "gold", "an additional 3.8 gigawatts"], ["b4", "opt", "gold", "in its sole discretion."]], rot=-0.01),
    S1("gw", 0.2, x=540, y=1090, w=380, h=230, gap=80, opt="opt"),
    lb(0.6, "처음 약 4.25GW", 310, 1250, px=52, color=LIGHT),
    lb("opt", "더 약 3.8GW", 770, 1250, px=52, color=GOLDT, dt=0.5),
    lb("opt", "선택권 · 엔비디아 재량", 540, 1330, px=54, color=GOLDT, dt=0.2),
    fixed(vcredit(0, "SEC 8-K · 2026.8.17 · 문장을 다시 조판")),
], {"cue": {"more": "더", "opt": "선택권도"}, "hook_cue": "opt"}, trans="dissolve")

# 8 — (실사) 젠슨 황 사진(2025.4.30 백악관, 퍼블릭 도메인)에 천천히 다가감 + 이름 → '오래가는'에 금빛 '오래가는 기반' + 원문
put(8, [
    cine(0, 540, 880, 1080, 900, img="nve_jh_wh25", zoom=(1.95, 2.05), fx=0.49, fy=0.42, feather=0.1, fin=0.7),
    I("shade", 0, side="bottom", a=0.85, span=0.4),
    fixed(lab(0.3, "젠슨 황 · 엔비디아 CEO", 540, 1190, px=60, color=LIGHT, out="long", odur=0.3)),
    fixed(lab(0.5, "발표 2026.8.17 · 사진 2025.4.30", 540, 1280, px=50, color=GRAYT, out="long", odur=0.3)),
    fixed(word("long", "오래가는 기반", 540, 1185, size=100, color=GOLDT)),
    fixed(lb("long", "“long-lived infrastructure for NVIDIA compute”", 540, 1300, px=40, color=CAPT, dt=0.4, plate=PL)),
    fixed(vcredit(0, WH, light=True)),
], {"cue": {"jh": "젠슨", "long": "오래가는"}, "hook_cue": "long", "cam": [(0.0, 540, 900, 1.0, 0.05), ("long", 540, 860, 1.06, 2.0)]}, trans="dissolve")

# 9 — (끝, 우주) 위 분필 조이스틱(장난감) ⇢ 금빛 점선 ⇢ 아래 옛 공장 터 항공사진 · '어떻게'에 물음표 별자리 → '본편에서'에 본편 카드
put(9, [
    vspace(0, seed=53, drift=3, a=0.6),
    *outs([
        G("nxnva_toy", 0, x=560, y=640, sc=1.0, glow="toy"),
        lb("toy", "게임 칩", 540, 815, px=60, color=GOLDT),
        cine("fac", 540, 1125, 760, 400, img="nva_naip", zoom=(1.0, 1.04), feather=0.2, fin=0.8, grade="saturate(0.75) brightness(0.85) contrast(1.12)"),
        G("nxnve_lineup", "fac", x=0, y=0, at=0.3, dur=1.2, rows=[[1080, 300, 780, 30, 7], [1160, 270, 810, 36, 7]]),
        lb("fac", "AI 공장 터", 540, 1340, px=58, color=LIGHT),
        dpath("fac", [[[540, 850], [560, 890], [540, 930]]], draw=0.6, width=3, color=GOLDT),
        const("how", 905, 830, qmark(0.8), draw=1.4),
    ], "main"),
    *main_card("main"),
], {"cue": {"toy": "게임", "fac": "AI", "how": "어떻게", "main": "본편에서"}}, trans="dissolve")
