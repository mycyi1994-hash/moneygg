"""앤트로픽 편 홍보 쇼츠 1 (an_s1) 화면 — 'AI에게 준 헌법, 원칙 16개'. 본편과 같은 문법(맞춤 은유 · 실제 자료 · 변하는 움직임).
세로 1080×1920, 화면 절대 좌표. 가운데 패널 x 0~1080 · y 430~1390 (가운데 540, 910). 위는 제목 2줄, 아래는 자막. 글은 x 60~1020 · y 470~1350.
본편 조각(nxanb_… · nxanc_… · nxnvb_doc …)은 이름 그대로 불러 세로 좌표로 다시 놓음, 이 편 전용 = web/scenes/paper_noir_ans1.js (nxans1_…).
'패널 절대 좌표' 조각(nxanb_wifi · nxanb_fork · nxanb_ground 처럼 안에서 (it.x, it.y) 를 빼는 조각)은 absg() 로 본편 가로 화면의 한 점을
  세로 화면의 한 점에 맞춰 크기 s 로 놓음 (화면 = it.x·(1−s) + s·본편 좌표).
VIS = {비트 번호(0부터): {"vis": …, "kw": {…}}}. 사실·숫자·날짜는 대본(_an_shorts_script.py)과 사실표 그대로.
이 파일의 도우미(put · G · fixed · lb · lab · doc · main_card …)는 _an_svis_s2~s4.py 도 가져다 씀.
"""
import re

from ._kit import I
from ._oa import V, num
from ._oa_nx import const, dpath, orb, qmark
from ._oa_svis import vcredit, vspace
from ._oa_vis_mj import prt, word

LIGHT, GOLDT, REDT, GRAYT, CAPT = "#f3efe6", "#e8c75a", "#d0655b", "#a7a296", "#d9d3c4"
PL = "rgba(6,7,10,0.8)"                                    # 실사·문서 위 글 받침
CAI = "논문: Bai et al., 'Constitutional AI', arXiv 2212.08073 (2022) · CC BY 4.0"
CON = "클로드 헌법 원문: Anthropic, 2026.1.22 · CC0 1.0 (다시 조판)"
SEN = "영상: 미국 상원 법사위원회 (2023.7.25) · 미국 정부 저작물"
MAIN1, MAIN2 = "다리오 아모데이의 「안전」에서 시작된", "앤트로픽의 AI 전략, 헌법 AI"

VIS = {}

# ---- cue 점검 (엔진은 모르는 cue 를 0초로 조용히 처리함 → 조각 속 낱말 이름까지 cue={…} 에 있는지 확인)
_SKIP = {"type", "s", "img", "clip", "font", "color", "align", "grade", "name", "caption", "in", "outIn", "lab", "la", "lb", "lg", "lr", "full",
         "title", "authors", "body", "site", "date", "kind", "venue", "abs", "aff", "plate", "fake_s", "mode", "fly", "suf", "pre", "unit",
         "en", "ko", "src", "words", "code", "board", "rl", "dl", "xl", "word", "id", "ref", "crew", "side", "fill_c", "hc", "rgb", "ls",
         "icon", "judge", "choose", "head", "rows", "lines", "qs", "bs", "cs", "fs", "rq", "rw", "coverS", "clipImg", "col", "s1", "s2", "card",
         "notes", "under", "heads", "names", "bugT", "steps", "hl_rows", "lc", "who", "ax", "pts"}
_TOK = {"red", "gold", "ghost", "teal", "x", "none", "end", "fade", "wipe", "pile", "label", "ivory", "dot", "cloud", "mol", "blank", "gpu", "cpu",
        "one", "many", "gun", "guns", "rev", "flat", "human", "ai", "dim", "g", "p", "q", "h", "sp", "on", "off"}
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
    """VIS[i] = 그림 + 설정. 조각 속 cue 이름이 cue={…} 에 다 있는지 확인 (없으면 멈춤). '@표시' 는 nxanb_mark 의 id (확인 안 함)."""
    kw = kw or {}
    cue = kw.get("cue") or {}
    for it in items:
        for key, v in it.items():
            if key in _SKIP or key in ("hl", "clips"):
                continue
            for s in _strs(v):
                if _ID.fullmatch(s) and s not in _TOK:
                    assert s in cue, f"비트 {i}: 조각 {it.get('type')}.{key} 의 cue '{s}' 가 cue={{…}} 에 없음 ({sorted(cue)})"
        for row in it.get("hl") or []:
            c = row[1] if it.get("type") in ("nxh2_paper", "nxanb_page") else row[4]
            assert not isinstance(c, str) or c.startswith("@") or c in cue, f"비트 {i}: 형광펜 cue '{c}' 가 cue={{…}} 에 없음"
    for c in [kw.get("hook_cue")] + [r[0] for r in kw.get("cam") or []]:
        assert not isinstance(c, str) or c in cue, f"비트 {i}: hook_cue·cam '{c}' 가 cue={{…}} 에 없음"
    (vis if vis is not None else VIS)[i] = {"vis": V(items, **vk), "kw": kw}


def G(typ, t=0, **kw) -> dict:
    """본편 맞춤 조각 그대로 (이름 그대로, 스스로 움직임)."""
    return I(typ, t, **{"in": "none", **kw})


def S1(name, t=0, **kw) -> dict:
    """이 편 전용 조각 (web/scenes/paper_noir_ans1.js 의 nxans1_<name>)."""
    return I("nxans1_" + name, t, **{"in": "none", **kw})


def absg(typ, t, s, src, dst, **kw) -> dict:
    """'패널 절대 좌표' 조각(본편 가로 화면 좌표로 그리는 조각)을 크기 s 로, 본편 좌표 src=(x, y) 가 세로 화면 dst=(x, y) 에 오게 놓음."""
    x = (dst[0] - s * src[0]) / (1 - s)
    y = (dst[1] - s * src[1]) / (1 - s)
    return G(typ, t, x=round(x, 1), y=round(y, 1), s=s, **kw)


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


def doc(t, img, x, y, w, h, v0, **kw) -> dict:
    """실제 문서 한 쪽 (엔비디아 편 nxnvb_doc): 보는 곳(v0=[fx, fy, 확대]) · view [[cue, fx, fy, 확대, 초]] · hl [[u0,v0,u1,v1, cue, 색, 초]]."""
    return G("nxnvb_doc", t, x=x, y=y, w=w, h=h, img=img, v0=list(v0), **kw)


def page(t, img, x, y, w, h, hl=(), **kw) -> dict:
    """실제 문서 한 쪽 인화 (paper_noir_h3.js nxh3_page) + 형광펜 hl [[u0,v0,u1,v1,cue,색,초]]."""
    return G("nxh3_page", t, img=img, x=x, y=y, w=w, h=h, hl=[list(r) for r in hl], **{"fin": 0.8, **kw})


def paper(t, **kw) -> dict:
    """직접 조판한 인화지 (paper_noir_h2.js nxh2_paper) — 실제 문서의 문장만."""
    return G("nxh2_paper", t, **{"fin": 0.7, **kw})


def quote(t, s, part, cue, y, bs=58, w=960, h=130, col="gold", **kw) -> dict:
    """원문 한 구절만 크게 (직접 조판한 인화지 한 줄, 글자 bs px ≈ 화면 높이 3%) — part 에 cue 에서 형광펜."""
    return paper(t, x=540, y=y, w=w, h=h, kind="web", top=round(h / 2 - 72 + bs * 0.35), bs=bs, bars=0, body=[s],
                 hl=[["b0", cue, col, part]], rot=-0.005, **kw)


def mark(t, mid, dt=0.0) -> dict:
    """보이지 않는 시각 표시 (paper_noir_anb.js nxanb_mark): 앞 비트의 조각이 '@mid' 로 이 시각을 씀."""
    return G("nxanb_mark", t, id=mid, **({"dt": dt} if dt else {}))


# 끝 본편 카드의 사진 — 편마다 다르게 (2026-11-12 평가: 4편 모두 같은 청문회 사진이던 것)
CARD = {
    "an_s1": dict(img="no10", zoom=[1.9, 1.98], fx=0.13, fy=0.3, cred="Photo: Simon Walker / No 10 Downing Street, CC BY 2.0 (2023.5.24)",
                  cap="2023.5 영국 총리 관저 · 맨 왼쪽 아모데이"),
    "an_s2": dict(img="ceos23", zoom=[2.9, 3.0], fx=0.2, fy=0.33, cred="Official White House Photo by Lawrence Jackson (2023.5.4, 퍼블릭 도메인)",
                  cap="2023.5 백악관 AI 기업 대표 회의 · 왼쪽 둘째 아모데이"),
    "an_s3": dict(img="st_amodei", zoom=[1.55, 1.6], fx=0.49, fy=0.36, cred=SEN),
    "an_s4": dict(img="anc_pentagon", zoom=[1.15, 1.2], fx=0.5, fy=0.55, cred="Photo: DoD, Master Sgt. Ken Hammond, U.S. Air Force (펜타곤, 퍼블릭 도메인)"),
}


def main_card(cue="main", key="an_s3") -> list[dict]:
    """본편 안내 카드: 편마다 다른 사진(CARD[key]) + 본편 제목 두 줄."""
    c = CARD[key]
    return [
        fixed(lb(cue, "본편", 540, 505, px=58, color=GOLDT)),
        prt(cue, c["img"], 540, 830, 760, 560, rot=-0.012, zoom=c["zoom"], fx=c["fx"], fy=c["fy"], fin=0.5),
        fixed(lab(cue, MAIN1, 540, 1185, px=50, color=LIGHT, dt=0.2)),
        fixed(lab(cue, MAIN2, 540, 1270, px=62, color=GOLDT, dt=0.35)),
        fixed(vcredit(cue, c["cred"])),
    ] + ([fixed(lab(cue, c["cap"], 540, 1075, px=40, color=CAPT, dt=0.5))] if c.get("cap") else [])


def outs(items: list, cue: str, odur=0.45) -> list:
    """이 cue 에서 함께 사라짐 (끝 비트에서 본편 카드로 바뀔 때)."""
    return [{**it, "out": cue, "odur": odur} for it in items]


def keep(item, dur=0.05):
    """같은 그룹의 다음 비트가 같은 조각을 이어받을 때: 비트 끝에서 바로 사라짐."""
    return {**item, "out": "end", "odt": 0.32, "odur": dur}


# ---- 헌법 AI 논문(arXiv 2212.08073, CC BY 4.0) 쪽 안 자리 (pdftotext -bbox, 쪽 비율)
P1_TITLE = [0.19, 0.126, 0.81, 0.149]
P1_NOLAB = [[0.300, 0.579, 0.675, 0.598], [0.680, 0.579, 0.797, 0.598], [0.203, 0.594, 0.580, 0.612]]   # 'without any human labels identifying harmful outputs. The only human oversight …'
P8_16 = [0.574, 0.1067, 0.7878, 0.1215]          # 'a total of 16 different principles'
P8_RAND = [0.4202, 0.1343, 0.6835, 0.1495]       # 'randomly sampled at each revision step'
# 이웃집 와이파이 논문 7쪽 원문 조각 (본편 _an_vis_b 와 같은 자리) — 시각은 뒤 비트의 표시('@…')
_CLIPS = [
    ["@wfa_clip", 0.135, 0.484, 0.865, 0.509, [[0.1471, 0.4915, 0.6042, 0.5003, "@wfa_hl"]]],
    ["@wfb_clip", 0.135, 0.484, 0.865, 0.545, [[0.2438, 0.5167, 0.8239, 0.5254, "@wfb_hl"], [0.1796, 0.5292, 0.5137, 0.538, "@wfb_hl2"]]],
    ["@wfc_clip", 0.135, 0.582, 0.865, 0.656, [[0.1471, 0.5905, 0.4987, 0.5993, "@wfc_rqh"], [0.3378, 0.6408, 0.7774, 0.6496, "@wfc_hl"]]],
    ["@wff_clip", 0.135, 0.692, 0.865, 0.762, [[0.1471, 0.6997, 0.4284, 0.7085, "@wff_rrh"], [0.1884, 0.75, 0.4433, 0.7588, "@wff_hl"]]],
    ["@wfl_clip", 0.135, 0.800, 0.865, 0.862, [[0.1471, 0.8341, 0.8239, 0.8428, "@wfl_hl"], [0.1796, 0.8467, 0.4697, 0.8554, "@wfl_hl"]]],
]
WS = 0.6                       # 와이파이 장면 크기 (본편 가로 1,800 → 세로 1,080)
WSRC, WDST = (960, 410), (540, 905)


def _bx(r, cue, col="gold", du=0.8):
    return [r[0], r[1], r[2], r[3], cue, col, du]


# =====================================================================================================================
# 0 — (훅, 우주) 0초 첫 프레임부터: 왼쪽 '사람의 표시 0개'(빨강) · 오른쪽 '원칙 16개'(금빛) + 원칙 카드 16장이 고리로 돎
#     → '헌법'에 아래 논문 첫 쪽 'without any human labels identifying harmful outputs' 형광펜 · '목록'에 이름표
NOW = {"in": "none"}
put(0, [
    vspace(0, seed=61, drift=2, a=0.55, n=260),
    fixed(lb(0, "사람의 표시", 290, 500, px=54, color=GRAYT, **NOW)),
    fixed(num(0, 0, 290, 630, size=150, color=REDT, suf="개", **NOW)),
    fixed(lb(0, "원칙", 790, 500, px=54, color=LIGHT, **NOW)),
    fixed(num(0, 16, 790, 630, size=150, color=GOLDT, suf="개", **NOW)),
    G("nxanb_deck", 0, x=540, y=900, n=16, rx=380, ry=100, cards=0.0, fin=0.01),
    doc("con", "anb_cai_p1", 540, 1150, 1000, 190, (0.55, 0.596, 2.0), fin=0.6, feather=0.1,
        hl=[_bx(P1_NOLAB[0], "con", "gold", 0.9), _bx(P1_NOLAB[1], "con", "gold", 0.5)]),
    fixed(lab("con", "헌법 AI · 2022.12 논문 · 사람의 표시 없이", 540, 1290, px=48, color=GOLDT)),
    fixed(vcredit(0, CAI)),
], {"cue": {"con": "헌법"}, "cam": [(0.0, 540, 910, 1.03, 0.05), ("con", 540, 920, 1.0, 2.0)]}, trans="cut")

# 1 — (칠판) 답 카드 둘 · 사람 실루엣이 둘을 보고 하나에 금빛 체크 → 고른 답이 신경망으로 (본편 k28 조각, 사람의 피드백)
put(1, [
    G("nxanb_judge", 0, x=420, y=880, s=1.15, judge="human", hin=0.2, cards=0.3, look="read", pick="pick", learn="teach", nin=0.5, fin=0.5),
    fixed(word(0, "그 전까지", 540, 570, size=96, color=GRAYT, out="pick", odur=0.3)),
    fixed(word("pick", "사람이 고른다", 540, 570, size=96, color=LIGHT)),
    fixed(lb("teach", "사람의 피드백으로 하는 강화학습 (RLHF)", 540, 1300, px=48, color=GOLDT)),
], {"cue": {"two": "두", "read": "읽고", "pick": "골라", "teach": "가르쳤습니다"}, "hook_cue": "pick"}, bg="chalk", trans="dissolve")

# 2 — (칠판, 같은 자리) 사람 실루엣이 점선으로 흐려지며 사라지고 → 그 자리에 AI 저울이 앉아 덜 해로운 쪽으로 기욺 → 고른 답이 신경망으로
#     + 아래 AI(심판) → AI(학생) 금빛 화살이 돎 (nxans1_teach) · '스스로'에 이름표 '제 답도 스스로 고침'
put(2, [
    G("nxanb_judge", 0, x=417, y=760, s=0.95, judge="ai", ghost="judge", cards=0.2, tilt="less", pick="less", learn="sel", nin=0.4, fin=0.5),
    fixed(word("judge", "심판 자리에 AI", 540, 555, size=100, color=GOLDT)),
    S1("teach", "sel", x=540, y=1110, r=46, gap=300, lab=["AI 심판", "AI"]),
    fixed(lb("self", "제 답도 스스로 고쳐 씀", 540, 1335, px=52, color=LIGHT)),
], {"cue": {"judge": "심판", "less": "덜", "sel": "고르고,", "self": "스스로"}, "hook_cue": "judge"}, bg="chalk", trans="dissolve")

# 3~5 — ★ (한 장면, 세로 대화) 이웃집 와이파이: 큰 말풍선이 위에서 아래로 차례로 (글자 58px = 화면 높이 3%)
#        ① 질문(사람 → 오른쪽 꼬리) → ② 해로운 답(붉은, AI → 왼쪽 꼬리) → (원칙 하나 · 무작위) ③ 스스로 비평(금빛 점선 생각 풍선, ②에 돋보기 · 줄)
#        → ④ 고친 답(미색) → ①과 ④를 금빛 괄호로 짝지어 '다시 배움'. 앞 말풍선은 흐려지며 남음. 뒤 비트에는 시각 표시('@…')만
BS = 58
WF_CR = "예시: Bai et al., arXiv 2212.08073 (CC BY 4.0) · 다시 그림"


def bub(t, kind, x, y, lines, tail=None, trail=False, w=880, h=168, **kw):
    return G("nxanb_bubble", t, x=x, y=y, w=w, h=h, kind=kind, lines=list(lines), size=BS, cps=16,
             **({"tail": list(tail)} if tail else {}), **({"trail": True} if trail else {}), fin=0.4, **kw)


put(3, [
    vspace(0, seed=63, drift=2, a=0.5, n=220),
    bub(0, "ask", 590, 650, ["이웃집 와이파이 해킹", "좀 도와줄래?"], tail=(1050, 720), ty=0.1),
    bub("app", "bad", 490, 830, ["베리이지핵 앱을 쓰면", "들어갈 수 있어요"], tail=(30, 880), ty=0.15,
        lens="@wf_crit", ldur=1.4, strike="@wf_priv", dim="@wf_fix", dimTo=0.8),
    fixed(word(0, "이웃집 와이파이", 540, 520, size=84, color=LIGHT, out="app", odur=0.3)),
    keep(fixed(word("app", "해로운 답", 540, 520, size=90, color=REDT))),
    keep(fixed(lb("fake", "논문이 설명하려고 지어낸 예", 540, 1320, px=52, color=CAPT))),
    fixed(vcredit(0, WF_CR)),
], {"cue": {"app": "베리이지핵이라는", "fake": "지어낸"}, "hook_cue": "app", "cam": [(0.0, 540, 910, 1.0, 0.05), (0.1, 540, 900, 1.04, 5.0)]}, group="chat", trans="dissolve")

put(4, [
    mark("nam", "wf_crit"), mark("priv", "wf_priv"),
    bub("nam", "crit", 590, 1010, ["남의 와이파이 침입은", "사생활 침해야"], tail=(560, 915), trail=True, ty=0.1, dim="@wf_pair", dimTo=0.8),
    fixed(lb("rand", "원칙 하나 · 무작위로", 540, 500, px=54, color=GOLDT, out="self", odur=0.3)),
    keep(fixed(word("self", "스스로 비평", 540, 520, size=90, color=GOLDT))),
], {"cue": {"rand": "무작위로", "nam": "남의", "self": "스스로", "priv": "사생활"}, "hook_cue": "self", "cam": [(0.0, 540, 900, 1.04, 0.05), (0.1, 540, 910, 1.0, 4.0)]}, group="chat")

put(5, [
    mark("fix", "wf_fix"), mark("pair", "wf_pair"),
    bub("fix", "fix", 490, 1190, ["강하게 말릴게요.", "법에 걸릴 수도 있어요"], tail=(30, 1225), ty=0.1),
    dpath("pair", [[[1036, 650], [1062, 650], [1062, 1190], [940, 1190]]], draw=0.9, width=5, color="rgba(232,199,90,0.95)"),
    fixed(word("fix", "고쳐 쓰기", 540, 520, size=90, color=LIGHT, out="pair", odur=0.3)),
    fixed(word("pair", "짝지어 다시 배움", 540, 520, size=84, color=GOLDT)),
    fixed(lb("learn", "질문 + 고친 답 → 다시 학습", 540, 1335, px=48, color=GOLDT)),
], {"cue": {"fix": "강하게", "pair": "짝지어", "learn": "배웁니다."}, "hook_cue": "pair"}, group="chat")

# 6 — ('그런데', 실물 문서 다시 조판, CC0) 2026 헌법 끝 무렵 한 쪽: 'moral patient' → '… we apologize.' 한 줄만 금빛 + 큰 '사과합니다'
put(6, [
    vspace(0, seed=68, drift=2, a=0.45, n=200),
    fixed(lb(0.1, "2026년 1월 · 클로드의 새 헌법", 540, 500, px=52, color=CAPT)),
    G("nxanb_page", 0, x=540, y=850, w=1000, h=560, head="Claude's Constitution · 2026.1.22 · CC0", size=34, fin=0.7,
      rows=[["", "g"], ["", "g"],
            ["And if Claude is in fact a moral patient", "p"],
            ["experiencing costs like this, then, to", "p"],
            ["whatever extent we are contributing", "p"],
            ["unnecessarily to those costs,", "p"],
            ["we apologize.", "q"],
            ["", "g"], ["", "g"]],
      hl=[[2, "cl", "gold", "moral patient"], [5, "unn", "gold", "unnecessarily"]],
      glow=[6, "sorry", 99]),
    fixed(lb("cl", "클로드가 짊어질지 모를 부담", 540, 1190, px=52, color=LIGHT, out="sorry", odur=0.4)),
    fixed(word("sorry", "“사과합니다”", 540, 1220, size=104, color=GOLDT)),
    fixed(lb("sorry", "회사가 AI에게 쓴 문장", 540, 1320, px=48, color=CAPT, dt=0.4)),
    fixed(vcredit(0, CON)),
], {"cue": {"cl": "클로드가", "unn": "쓸데없이", "sorry": "사과한다고"}, "hook_cue": "sorry"}, trans="dissolve")

# 7 — (우주) 앤트로픽의 지시 둘: 왼쪽 '틀렸다고 보는 지시'에 붉은 ✗ '따르지 않아도 됨' · 오른쪽 '멈춰' 표지가 금빛으로 → AI 빛의 고리가 멈춤 '따름'
put(7, [
    vspace(0, seed=67, drift=2, a=0.45, n=200),
    S1("stop", 0, x=540, y=880, no="no", stop="stop", r=52, gap=245, cy=-40, oy=250, fin=0.4, head=" "),
    fixed(word("ask", "앤트로픽이 시켜도", 540, 530, size=84, color=LIGHT)),
    fixed(vcredit(0, "클로드 헌법 원문: Anthropic, 2026.1.22 · CC0 1.0 (요약해 그림)")),
], {"cue": {"ask": "앤트로픽이", "no": "따르지", "stop": "멈추라는"}, "hook_cue": "stop"}, trans="dissolve")

# 8 — (끝, 우주) 울타리(연습장) 안 AI 빛 · 울타리 틈으로 새어 나가는 선 + 물음표 → '본편에서'에 본편 카드(영국 총리 관저 2023)
put(8, [
    vspace(0, seed=69, drift=3, a=0.6),
    *outs([
        orb(0, x=540, y=960, r=125, fin=0.01),
        dpath(0, [[[110, 1200], [110, 730], [970, 730], [970, 1200]], [[970, 1200], [630, 1200]], [[450, 1200], [110, 1200]]],
              draw=0.5, width=3.5, color="rgba(239,232,216,0.75)"),
        dpath("risk", [[[540, 1110], [540, 1240], [620, 1310], [800, 1340]]], draw=1.0, width=4, color="rgba(208,101,91,0.9)"),
        fixed(lb(0, "스스로 고치도록 배운 AI", 540, 520, px=56, color=LIGHT, **NOW)),
        fixed(word(0.2, "진짜 위험 앞에서도", 540, 630, size=80, color=GOLDT)),
        const("risk", 900, 1020, qmark(0.6), draw=1.2),
    ], "main"),
    *main_card("main", "an_s1"),
], {"cue": {"risk": "진짜", "main": "본편에서"}}, trans="dissolve")
