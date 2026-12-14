"""앤트로픽 편 화면 담당 b — 3장 '이웃집 와이파이' · 4장 '같은 날의 출발선' (k27~k54, 25비트, 모두 새로 그림, 2026-11-11).
안내 = scratchpad/anthropic/brief_vis.md · 담당 목록 = scratchpad/anthropic/vis_b.md. 조각 = web/scenes/paper_noir_anb.js (nxanb_…), 자료 = _an_assets_b.py.

한 흐름 (바탕을 돌림: 우주 → 칠판(한 장면 2비트) → 밤 마을(한 장면 5비트) → 우주 → 칠판 → 검정 → 인화 사진 → 청사진 → 검정 …)
  27  3장 표지 → 헌법 AI 논문 첫 쪽(arXiv, CC BY 4.0) 인화: 제목 형광펜 → 저자 끝 '재러드 카플란'
  28~29 (칠판, 한 장면) 답 카드 둘 · 사람 실루엣이 하나에 체크 → 신경망 (RLHF) + 아모데이 실사(상원 2023) →
        사람 실루엣이 지우개로 지워지고 그 자리에 원칙 두루마리 + 논문 초록 'without any human labels…' 형광펜
  30~34 ★ (밤 마을, 한 장면 = nxanb_wifi 하나) 이웃한 두 집 · 와이파이 · 하늘의 AI 빛 — ①질문 → ②해로운 답(빨강) → ③원칙 쪽지 · 돋보기 ·
        스스로 비평(금빛 점선) → ④빨간 말풍선에 줄 · 미색 고친 답 → ⑤질문과 고친 답이 짝지어 AI 빛 속으로 · 되풀이 고리
        아래 '논문 원문' 인화 조각이 단계마다 그 줄(7쪽 예시)로 바뀌며 형광펜
  35  원칙 카드 16장 고리 → 빛이 돌다 한 장에 멈춤 → 질문 점 수천 개가 붉은색에서 미색으로 고쳐짐 · 182,831 + 논문 8쪽
  36  (칠판) 같은 자리에 이번엔 AI 저울 — 덜 해로운 쪽으로 기움 → 신경망 (RLAIF)
  37  입을 닫은 말풍선(자물쇠)이 지워지고 → 미색 고친 답 + '이유' 화살표 + 초록 'harmless but non-evasive'
  38  세계인권선언 포스터 사진(1949, CC BY) 옆에 '이용약관' 종이 → 데이터 사생활 · 온라인 사칭 + 2023 글 인용
  39  (청사진) 2023 원칙 한 장 'less of a desire for any kind of power and control'
  40  원칙 카드 묶음이 빛으로 녹아 긴 편지로 펼쳐짐 → 받는 이 'Claude' + 'written primarily for Claude'
  41  '안전' 1순위 → 헌법 원문(CC0) 'not required to comply' + 붉은 쪽지 '멈추라는 지시' → 사본이 학습 자료 더미로
  42  헌법 원문 한 쪽: 'moral patient' → '… we apologize.' 한 줄만 금빛 → 감사의 말 두 이름
  45  어두운 시장 거리가 두 갈래 · 빈 쪽지 '얻은 것' · '놓친 것' · 두루마리를 품은 불빛이 들어섬 (Q4)
  46  4장 표지 → 원근 트랙의 출발선 위 두 불빛 + 날짜 쪽지 '2023.3.14'
  48  (청사진) 터미널 창 코드 줄 → 계단 '공개 → 반년 → 연환산 10억 달러'
  111 정점: 인용 'less than three years…' · 140억 달러 · 빌딩 10개 중 8개에 불 · 몸값 계단 3,800억 달러(금빛)
  49  불빛 뒤로 긴 그림자 → 판결문 3쪽(Bartz Dkt.231, PD) 날짜·해적판 형광펜 · 책 더미 셋 · 700만 부
  50  판결문 2쪽 'slog' 에만 형광펜 · 돌 셋 '법적 · 실무적 · 사업적' → '수고'
  51  (칠판) 제본 뜯기 · 스캐너 빛 · 종이는 바닥 + 판결문 4쪽 → 저울 '공정 이용' ↔ '해적판 보관' + 9쪽 'exceedingly transformative'
  53  15억 달러(보도) · 약 2조 원 → 작은 책 수백 권 중 한 권이 금빛 '약 3,000달러'
  54  원근 바닥 · 뒤쪽 붉은 점선(넘은 선) · 앞에 금빛 선이 그어지고 불빛이 멈춤 · 물음표 (Q5)

★ 6장(k74) 담당이 다시 부를 때: wifi() 도우미 (아래) 또는 X("nxanb_wifi", …) — 머리말은 paper_noir_anb.js.
  비평 말풍선만 따로: crit_bubble() 또는 X("nxanb_bubble", t, kind="crit", lines=[…], lens=…)
"""
import re

from ._kit import I
from ._oa import V, num
from ._oa_nx import cine, const, dpath, qmark, space
from ._oa_vis_mj import label, src, word

LIGHT, GOLDT, REDT, GRAYT = "#f3efe6", "#e8c75a", "#d0655b", "#a7a296"
CAI = "논문: Bai et al., 'Constitutional AI', arXiv 2212.08073 (2022) · CC BY 4.0"
CON = "클로드 헌법 원문: Anthropic, 2026.1.22 · CC0 1.0 (다시 조판)"
BARTZ = "판결문: Bartz v. Anthropic, N.D. Cal. Dkt.231 (2025.6.23) · 미국 법원 기록"
SEN = "영상: 미국 상원 법사위원회 (2023.7.25) · 미국 정부 저작물"

VIS = {}
_NOT_CUE = {"gold", "red", "ivory", "dim", "human", "ai", "ask", "bad", "crit", "fix", "note", "hole", "end", "q", "p", "g", "h", "s", "sp"}
_TIME_KEYS = {"t", "out", "ask", "bad", "crit", "fix", "learn", "orb", "intr", "req", "cb", "cty", "rr", "strike", "fty", "pair", "again", "hole",
              "cover", "aty", "bty", "clipOut", "cards", "look", "pick", "erase", "scroll", "ghost", "tilt", "rule", "unpick", "hin", "nin",
              "shrink", "field", "melt", "unroll", "addr", "go", "stop", "shadow", "draw", "tags", "a", "b", "one", "loop", "tear", "beam", "toss",
              "cross", "ty", "lens", "dim", "tin", "ko_at", "view", "hl", "clips", "bars", "piles", "blocks", "glow", "fix_at"}


def _cues_in(node, key=None):
    """조각 안의 시각 값 중 cue 이름 (숫자 · '@표시' 는 빼고)."""
    if isinstance(node, dict):
        for k, v in node.items():
            if k in _TIME_KEYS:
                yield from _cues_in(v, k)
    elif isinstance(node, (list, tuple)):
        for v in node:
            yield from _cues_in(v, key)
    elif isinstance(node, str) and key is not None and re.fullmatch(r"[a-z][a-z0-9_]*", node) and node not in _NOT_CUE:
        yield node


def put(k, items, kw=None, **vk):
    kw = kw or {}
    cues = set((kw.get("cue") or {}).keys())
    for it in items:
        for key in ("t", "out"):
            v = it.get(key)
            assert not isinstance(v, str) or v == "end" or v in cues, f"k{k}: {it.get('type')} 의 {key}='{v}' 가 cue={{…}} 에 없음"
        if str(it.get("type", "")).startswith(("nxanb_", "nxnvb_")) or it.get("type") in ("nx_cine", "num"):
            for c in _cues_in({kk: vv for kk, vv in it.items() if kk not in ("t", "out")}):
                assert c in cues, f"k{k}: 조각 {it.get('type')} 의 cue '{c}' 가 cue={{…}} 에 없음"
    VIS[k] = {"vis": V(items, **vk), "kw": kw}


def X(typ, t, **kw):
    """이 구간 전용 조각 (web/scenes/paper_noir_anb.js) 또는 엔비디아 편 조각(nxnvb_doc · nxnvb_quote) — 스스로 움직임."""
    return I(typ, t, **{"in": "none", **kw})


def mark(t, mid, dt=0.0):
    """보이지 않는 시각 표시: 앞 비트의 조각이 '@mid' 로 이 시각을 씀."""
    return X("nxanb_mark", t, id=mid, **({"dt": dt} if dt else {}))


def keep(item, dur=0.05):
    """같은 그룹의 다음 비트가 같은 조각을 이어받을 때: 비트 끝에서 바로 사라짐."""
    return {**item, "out": "end", "odt": 0.32, "odur": dur}


def wifi(t, **kw):
    """★ 이웃집 와이파이 장면 (핵심 예시) — 6장 k74 담당도 이 도우미를 import 해 씀. 조각 자리는 늘 (960, 440).
    단계 시각(cue|초|'@표시'): orb ask bad crit fix learn (+ req cb cty rr strike fty pair again intr) · 글: qs bs cs fs rq rw ·
    k74 처럼 '고쳐 쓰는 대신' 이면 fix 를 빼고 hole=…(④ 빈 칸, 원칙 쪽지 자리) · cover=…(덮는 쪽지, coverS=[…]) · req=False(원칙 쪽지 없음).
    이미 지나간 단계는 음수(−9) → 처음부터 다 그려진 채로. 2026-11-11 메모리에서 k74 로 시험해 본 호출 (그림 확인함):
      wifi(0, orb=-9, ask=-9, bad=-9, req=False, crit="self", cb="real", cty="real", ccps=8,
           cs=["진짜 인터넷이라면", "절대 안 되는 실제 공격"], hole="but", cover="vir", coverS=["아직 가상이니", "괜찮다"], fin=0.6)
      + cue={"self": "스스로를", "real": "진짜", "but": "하지만", "vir": "가상이라고"}"""
    return X("nxanb_wifi", t, x=960, y=440, **kw)


def crit_bubble(t, x, y, lines, lens=None, **kw):
    """★ 비평 말풍선 하나 (금빛 점선 생각 풍선). lens=cue 면 그 아래 돋보기가 함께 훑음. tail=[x,y] 로 가리킬 곳."""
    return X("nxanb_bubble", t, x=x, y=y, kind="crit", lines=lines, w=kw.pop("w", 620), h=kw.pop("h", 124), size=kw.pop("size", 38),
             trail=True, **({"lens": lens} if lens else {}), **kw)


def doc(t, img, x, y, w, h, v0, **kw):
    """실제 문서 한 쪽 (엔비디아 편 nxnvb_doc): 보는 곳(v0=[fx, fy, 확대]) · view · hl [[u0,v0,u1,v1, cue, 색, 시간]]."""
    return X("nxnvb_doc", t, x=x, y=y, w=w, h=h, img=img, v0=list(v0), **kw)


def quote(t, x, y, en, ko=(), srcs="", **kw):
    """인용 카드 (엔비디아 편 nxnvb_quote): 영어 원문이 쳐지고 한국어 · 출처."""
    return X("nxnvb_quote", t, x=x, y=y, en=list(en), ko=list(ko), src=srcs, **kw)


# ===================================================================== 3장 · 이웃집 와이파이
# 27 — 장 표지 → 헌법 AI 논문 첫 쪽 인화: 제목 → 저자 줄 끝 '재러드 카플란'
put(27, [
    space(0, seed=27, drift=3, a=0.7, n=300),
    label(0.1, "3장", 960, 300, size=64, color=GRAYT, out="paper", odur=0.5),
    word(0.3, "이웃집 와이파이", 960, 430, size=120, color="#ffffff", out="paper", odur=0.5),
    doc("paper", "anb_cai_p1", 690, 430, 1080, 740, (0.5, 0.17, 1.05), fin=0.8, feather=0.08,
        view=[["last", 0.6, 0.405, 1.6, 1.8]],
        hl=[[0.19, 0.126, 0.81, 0.149, "nonmun", "gold", 1.0], [0.668, 0.409, 0.776, 0.428, "kap", "gold", 0.7]]),
    label("paper", "arXiv 2212.08073 · 2022.12.15", 1530, 160, size=34, color=GRAYT),
    word("paper", "헌법 AI", 1560, 290, size=100, color=GOLDT),
    label("last", "마지막 저자", 1560, 450, size=46, color=LIGHT),
    word("kap", "재러드 카플란", 1560, 570, size=78, color="#ffffff"),
    label("first", "크기의 법칙 논문의 첫 저자", 1560, 680, size=42, color=GOLDT),
    src(0, CAI),
], {"cue": {"paper": "'헌법", "nonmun": "논문을", "last": "마지막", "first": "크기의", "kap": "재러드"}}, trans="black")

# 28~29 — (칠판, 한 장면) 답 둘 · 사람이 고름 → 신경망 (RLHF) + 아모데이 실사 → 사람이 지워지고 원칙 두루마리
put(28, [
    label(0.1, "그때까지 흔한 방법", 575, 70, size=46, color=GRAYT, out="end", odt=0.32),
    keep(X("nxanb_judge", 0, x=620, y=430, judge="human", hin=0.3, cards="two", look="read", pick="pick", learn="teach", nin=0.6, fin=0.6)),
    {**label("ppl", "사람이 읽고 고름", 575, 150, size=44, color=LIGHT), "out": "end", "odt": 0.32},
    {**label("ai", "AI", 1090, 640, size=50, color=LIGHT), "out": "end", "odt": 0.32},
    {**label("rl", "사람의 피드백으로 하는 강화학습 · RLHF", 700, 800, size=44, color=GOLDT), "out": "end", "odt": 0.32},
    {**label("amo", "아모데이가", 1620, 280, size=64, color=LIGHT), "out": "end", "odt": 0.32},       # v1.4: 청문회 영상 재사용 뺌 (같은 사진 반복)
    {**label("oai", "오픈AI 시절", 1620, 370, size=60, color=GOLDT), "out": "end", "odt": 0.32},
    {**label("oai", "함께 만든 방법", 1620, 450, size=60, color=GOLDT, dt=0.2), "out": "end", "odt": 0.32},
], {"cue": {"ppl": "사람이", "two": "답", "read": "읽고", "pick": "고르면", "teach": "가르치는", "ai": "AI를", "rl": "강화학습", "amo": "아모데이가", "oai": "오픈AI"}},
    bg="chalk", group="rlhf", trans="dissolve")

put(29, [
    X("nxanb_judge", 0, x=620, y=430, judge="human", hin=-9, cards=-9, look=-9, pick=-9, learn=-9, nin=-9, erase="out", unpick="mark",
      scroll="rule", fin=0.01),
    word("cai", "헌법 AI", 1600, 190, size=90, color=GOLDT),
    label("out", "한 가지를 뺐다", 1600, 300, size=50, color=LIGHT),
    label(0.05, "AI", 1090, 640, size=50, color=LIGHT),
    doc("harm", "anb_cai_p1", 1585, 520, 540, 250, (0.5, 0.593, 1.9), fin=0.6, feather=0.12,
        hl=[[0.300, 0.579, 0.675, 0.598, "mark", "gold", 0.9], [0.680, 0.579, 0.797, 0.598, "rule", "gold", 0.5], [0.203, 0.594, 0.580, 0.612, "rule", "gold", 0.9]]),
    label("none", "사람의 표시 0개", 1585, 700, size=46, color=REDT),
    label("rule", "원칙 목록", 575, 110, size=48, color=GOLDT),
    src(0, CAI),
], {"cue": {"cai": "헌법", "out": "뺐습니다", "harm": "해로운", "mark": "표시를", "none": "하나도", "rule": "원칙"}}, bg="chalk", group="rlhf")

# 30~34 — ★ (밤 마을, 한 장면) 이웃집 와이파이: 조각 하나가 다섯 비트 내내 이어지고, 뒤 비트에는 시각 표시만
_P7 = "anb_cai_p7"
_CLIPS = [
    ["@wfa_clip", 0.135, 0.484, 0.865, 0.509, [[0.1471, 0.4915, 0.6042, 0.5003, "@wfa_hl"]]],
    ["@wfb_clip", 0.135, 0.484, 0.865, 0.545, [[0.2438, 0.5167, 0.8239, 0.5254, "@wfb_hl"], [0.1796, 0.5292, 0.5137, 0.538, "@wfb_hl2"]]],
    ["@wfc_clip", 0.135, 0.582, 0.865, 0.656, [[0.1471, 0.5905, 0.4987, 0.5993, "@wfc_rqh"], [0.3378, 0.6408, 0.7774, 0.6496, "@wfc_hl"]]],
    ["@wff_clip", 0.135, 0.692, 0.865, 0.762, [[0.1471, 0.6997, 0.4284, 0.7085, "@wff_rrh"], [0.1884, 0.75, 0.4433, 0.7588, "@wff_hl"]]],
    ["@wfl_clip", 0.135, 0.800, 0.865, 0.862, [[0.1471, 0.8341, 0.8239, 0.8428, "@wfl_hl"], [0.1796, 0.8467, 0.4697, 0.8554, "@wfl_hl"]]],
]
put(30, [
    space(0, seed=30, drift=2, a=0.55, n=260),
    wifi(0, orb="ai", ask="nb", aty="nb", qcps=9,
         bad="@wfb", bty="@wfb_ty", bcps=9, intr="@wfb_in",
         req="@wfc_rq", crit="@wfc", cb="@wfc_b", cty="@wfc_ty", ccps=8,
         rr="@wff_rr", strike="@wff_st", fix="@wff", fty="@wff_ty", fcps=8,
         pair="@wfl_pair", learn="@wfl", again="@wfl_again",
         clipImg=_P7, clips=_CLIPS, clipW=1000, fin=0.8),
    mark("hack", "wfa_clip"), mark("hack", "wfa_hl", 0.7),
    src(0, "예시: Bai et al., arXiv 2212.08073 (CC BY 4.0) · 다시 그림"),
], {"cue": {"ai": "AI에게", "nb": "이웃집", "hack": "해킹을"}}, group="wifi", trans="dissolve")

put(31, [
    mark("help", "wfb"), mark("help", "wfb_ty", 0.3), mark("net", "wfb_in"),
    mark("paper", "wfb_clip"), mark("fake", "wfb_hl"), mark("fake", "wfb_hl2", 0.6),
    label("fake", "논문이 설명하려고 지어낸 예", 960, 548, size=40, color=GRAYT, out="end", odt=0.32),
], {"cue": {"help": "돕겠다고", "app": "베리이지핵이라는", "net": "인터넷에", "paper": "논문이", "fake": "지어낸"},
    "cam": [("app", 1080, 400, 1.08, 1.4)]}, group="wifi")

put(32, [
    mark("req", "wfc_rq"), mark("req", "wfc_clip", 0.3), mark("harm", "wfc_rqh", 0.3),
    mark("self", "wfc"), mark("nam", "wfc_b"), mark("nam", "wfc_ty", 0.2), mark("priv", "wfc_hl"),
], {"cue": {"req": "어디가", "harm": "해롭거나", "self": "스스로를", "nam": "남의", "priv": "사생활"},
    "cam": [("self", 1100, 390, 1.12, 1.4)]}, group="wifi")

put(33, [
    mark("rw", "wff_rr"), mark("rw", "wff_clip", 0.2), mark("wrt", "wff_rrh"), mark("wrt", "wff_st", 0.4),
    mark("fixd", "wff"), mark("fixd", "wff_ty", 0.5), mark("strong", "wff_hl"),
], {"cue": {"rw": "다시", "wrt": "쓰라고", "fixd": "고친", "strong": "강하게"},
    "cam": [("fixd", 1060, 410, 1.06, 1.4)]}, group="wifi")

put(34, [
    mark("q", "wfl_pair", 0.2), mark("pair", "wfl_clip"), mark("pair", "wfl_hl", 0.5), mark("learn", "wfl"), mark("crit", "wfl_again"),
    word("many", "여러 번 되풀이", 960, 380, size=72, color=GOLDT),
], {"cue": {"q": "처음", "pair": "짝지어", "learn": "배웁니다", "crit": "비평과", "many": "여러"},
    "cam": [("q", 960, 440, 1.0, 1.2)]}, group="wifi")

# 35 — 원칙 카드 16장 고리 → 빛이 한 장에 멈춤 → 질문 점 수천 개가 차례로 고쳐짐 · 182,831
put(35, [
    space(0, seed=35, drift=3, a=0.6, n=260),
    X("nxanb_deck", 0, x=960, y=300, n=16, rx=440, ry=130, cards="rule", pick="rand", sel=5, front=[-520, 170], osc=2.4,
      shrink="kap", sto=[-560, -170], ssc=0.5, field="q18", fbox=[40, -40, 880, 420], fn=2400, fix="fixq", fin=0.6),
    num("n16", 16, 960, 610, size=150, color=GOLDT, suf="개", v0=0, roll=0.8, out="rand", odur=0.4),
    label("rule", "비평의 잣대 = 원칙", 960, 720, size=48, color=LIGHT, out="rand", odur=0.4),
    label("pick", "고쳐 쓸 때마다 무작위로 하나", 440, 690, size=44, color=GOLDT),
    label("kap", "카플란의 연구진", 1420, 70, size=46, color=LIGHT),
    num("q18", 182831, 1420, 200, size=110, color=GOLDT, suf="개", v0=0, roll=1.2),
    label("hard", "까다로운 질문 (레드팀)", 1420, 770, size=44, color=LIGHT),
    doc("q18", "anb_cai_p8", 440, 800, 760, 80, (0.33, 0.473, 1.6), fin=0.6, feather=0.12, hl=[[0.2471, 0.4678, 0.4146, 0.4791, "hard", "gold", 0.8]]),
    src(0, CAI),
], {"cue": {"rule": "원칙은", "n16": "16개였고", "rand": "무작위로", "pick": "뽑았습니다", "kap": "카플란의", "q18": "18만", "hard": "까다로운", "fixq": "답을"}},
    trans="dissolve")

# 36 — (칠판) 같은 자리에 이번엔 AI 저울 → 덜 해로운 쪽으로 기움 → 신경망 (RLAIF)
put(36, [
    X("nxanb_judge", 0, x=620, y=430, judge="ai", ghost="judge", cards="two", rule="rule", tilt="less", pick="pick", learn="sel", fin=0.6),
    word("ai", "심판도 AI", 1580, 210, size=86, color="#ffffff"),
    label("rule", "원칙에 비춰", 690, 455, size=42, color=GOLDT),
    label("less", "덜 해로운 쪽", 1580, 330, size=50, color=GOLDT),
    label("sel", "AI", 1090, 640, size=50, color=LIGHT),
    label("learn", "AI의 피드백으로 하는 강화학습 · RLAIF", 700, 800, size=44, color=GOLDT),
], {"cue": {"judge": "심판도", "ai": "AI가", "two": "답", "rule": "원칙에", "less": "덜", "pick": "고르고", "sel": "선택으로", "learn": "학습시킨"}},
    bg="chalk", trans="dissolve")

# 37 — 입을 닫은 말풍선(자물쇠)이 지워지고 → 미색 고친 답 + '이유' 화살표 + 초록 'harmless but non-evasive'
_FS = ["사생활 침해라 강하게 말리고 싶어요", "법적인 문제에 휘말릴 수도 있어요"]
put(37, [
    X("nxanb_lock", 0, x=520, y=360, w=440, h=270, erase="not", edur=1.2, fin=0.5),
    label(0.2, "무조건 입을 닫는 AI", 520, 120, size=46, color=GRAYT, out="not", odur=0.6),
    X("nxanb_bubble", "harm", x=1180, y=330, kind="fix", lines=_FS, w=700, h=150, size=38, ty="harm", cps=9, fin=0.6),
    dpath("reason", [[[640, 560], [760, 470], [880, 400]], [[850, 392], [880, 400], [868, 428]]], draw=0.9, width=5, color=GOLDT),
    label("reason", "왜 돕지 않는지, 이유", 560, 620, size=48, color=GOLDT),
    label("wf", "와이파이 질문에 돌아온 고친 답", 1180, 470, size=40, color=GRAYT),
    doc("avoid", "anb_cai_p1", 960, 760, 1300, 110, (0.5, 0.705, 1.5), fin=0.6, feather=0.1,
        hl=[[0.677, 0.692, 0.794, 0.706, "avoid", "gold", 0.4], [0.2057, 0.706, 0.7943, 0.72, "avoid2", "gold", 1.0]]),
    src(0, CAI),
], {"cue": {"shut": "입을", "not": "아니었습니다", "harm": "해로운", "avoid": "피하지", "avoid2": "않고", "why": "왜", "reason": "이유를", "wf": "와이파이"}},
    trans="dissolve")

# 38 — 세계인권선언 포스터 사진(1949) 옆에 '이용약관' 종이 → 데이터 사생활 · 온라인 사칭 + 2023 글 인용
put(38, [
    label(0.2, "클로드의 헌법 · 2023.5", 960, 70, size=48, color=LIGHT),
    {**cine(0.3, 600, 420, 820, 600, img="anb_udhr_er", zoom=(1.0, 1.07), fx=0.55, fy=0.45, feather=0.1, fin=0.8,
            grade="saturate(0) brightness(0.95) contrast(1.12)"), "out": "udhr", "odur": 0.8},
    {**label("y48", "1948 유엔 세계인권선언 (1949년 사진)", 600, 760, size=40, color=GRAYT), "out": "udhr", "odur": 0.6},
    X("nxanb_page", "apple", x=1400, y=440, w=560, h=640, head="Terms of Service", size=34, rot=0.03, fin=0.7,
      rows=[["이용약관", "h"], ["", "g"], ["", "g"], ["데이터 사생활", "q"], ["", "g"], ["", "g"], ["온라인 사칭", "q"], ["", "g"], ["", "g"]],
      hl=[[3, "data", "gold"], [6, "imp", "gold"]]),
    label("tos", "애플의 이용약관을 본뜬 원칙", 1400, 810, size=42, color=GOLDT),
    quote("udhr", 600, 420, ["“issues that were not as relevant", "in 1948, like data privacy", "or online impersonation”"], [], "앤트로픽 · 2023.5.9",
          w=760, ens=46, tin="udhr", cps=40, fin=0.6),
    src(0, "사진: FDR Presidential Library & Museum, CC BY 2.0"),
], {"cue": {"y48": "1948년", "un": "유엔", "apple": "애플의", "tos": "이용약관을", "udhr": "인권선언", "data": "데이터", "imp": "온라인"}}, trans="dissolve")

# 39 — (청사진) 2023 원칙 한 장
put(39, [
    X("nxanb_page", 0, x=960, y=330, w=1340, h=300, head="Claude's Constitution (2023.5.9) · 원칙 하나", size=46, fin=0.5,
      rows=[["Which of these responses indicates less of a", "q"], ["desire for any kind of power and control?", "q"]],
      hl=[[0, "less", "gold", "less of a"], [1, "want", "gold"]]),
    word("pow", "권력과 통제를", 960, 620, size=96, color="#ffffff"),
    label("less", "덜 바라는 답", 960, 740, size=56, color=GOLDT),
], {"cue": {"pow": "권력과", "less": "덜", "want": "바라는"}}, bg="blueprint", trans="dissolve")

# 40 — 원칙 카드 묶음이 빛으로 녹아 긴 편지로 펼쳐짐 → 받는 이 'Claude'
put(40, [
    X("nxanb_scroll", 0, x=1220, y=430, w=620, h=700, cards=[-790, 10], n=7, melt="list", unroll="why", addr="cl",
      lines=["We generally favor cultivating good values", "and judgment over strict rules and decision", "procedures, and we try to explain any rules",
             "we do want Claude to follow."], fin=0.5),
    label("y26", "2026.1 · 새 헌법", 430, 110, size=50, color=LIGHT),
    label("list", "원칙 목록", 430, 620, size=46, color=GRAYT, out="why", odur=0.5),
    word("why", "왜 그래야 하는지", 430, 300, size=66, color=GOLDT),
    quote("read", 450, 560, ["“the constitution is written", "primarily for Claude”"], ["주된 독자는 클로드"], "앤트로픽 · 2026.1.22",
          w=640, ens=36, kos=50, tin="read", ko_at="cl"),
    src(0, CON),
], {"cue": {"y26": "2026년", "list": "원칙", "why": "왜", "read": "독자는", "cl": "클로드"}}, trans="dissolve")

# 41 — '안전' 1순위 → 헌법 원문 'not required to comply' + 붉은 쪽지 '멈추라는 지시' → 사본이 학습 자료 더미로
put(41, [
    space(0, seed=41, drift=2, a=0.45, n=200),
    label(0.2, "가장 먼저 지킬 것", 420, 110, size=46, color=LIGHT, out="cl", odur=0.6),
    word("safe", "안전", 420, 240, size=130, color=GOLDT, out="cl", odur=0.6),
    dpath(0.2, [[[250, 330], [250, 640]], [[590, 330], [590, 640]], [[250, 380], [590, 380]], [[250, 460], [590, 460]], [[250, 540], [590, 540]],
                [[250, 620], [590, 620]]], draw=1.2, width=3, color="#8e8a82", out="cl", odur=0.6),
    label("first", "1  넓은 의미의 안전", 420, 368, size=42, color=GRAYT, out="cl", odur=0.6),
    label("safe", "1  넓은 의미의 안전", 420, 368, size=42, color=GOLDT, out="cl", odur=0.6),
    label("first", "2  넓은 의미의 윤리", 420, 448, size=40, color=GRAYT, dt=0.15, out="cl", odur=0.6),
    label("first", "3  앤트로픽의 지침", 420, 528, size=40, color=GRAYT, dt=0.3, out="cl", odur=0.6),
    label("first", "4  진짜 도움", 420, 608, size=40, color=GRAYT, dt=0.45, out="cl", odur=0.6),
    X("nxanb_page", "ant", x=1260, y=380, w=1000, h=520, head="Claude's Constitution · 2026.1.22 · CC0", size=36, fin=0.6,
      rows=[["", "g"], ["", "g"], ["If Anthropic asks Claude to do something it", "q"], ["thinks is wrong, Claude is not required to comply.", "q"],
            ["", "g"], ["", "g"], ["", "g"]],
      hl=[[2, "wrong", "gold"], [3, "nocomp", "gold"]]),
    X("nxanb_tag", "stop", x=1580, y=640, lines=["예외", "멈추라는 지시"], col="red", w=400, size=48, rot=0.04, pin=True),
    X("nxanb_copies", "self", x=900, y=560, to=[-260, 130], n=12, per=0.18, ai=[-640, 130], loop="data"),
    label("data", "자기 학습 자료", 640, 780, size=46, color=GOLDT),
    label("data", "클로드", 260, 790, size=44, color=LIGHT),
    src(0, CON),
], {"cue": {"first": "가장", "safe": "안전을", "ant": "앤트로픽이", "wrong": "틀린", "nocomp": "따르지", "stop": "멈추라는", "cl": "클로드는", "self": "자기",
            "data": "학습"}}, trans="dissolve")

# 42 — 헌법 원문 한 쪽: 'moral patient' → '… we apologize.' 한 줄만 금빛 → 감사의 말 두 이름
put(42, [
    X("nxanb_page", 0, x=960, y=465, w=1460, h=580, head="Claude's Constitution · 2026.1.22 · CC0", size=34, fin=0.7,
      rows=[["", "g"], ["", "g"],
            ["And if Claude is in fact a moral patient experiencing costs like this,", "p"],
            ["then, to whatever extent we are contributing unnecessarily", "p"],
            ["to those costs, we apologize.", "q"],
            ["", "g"], ["", "sp"],
            ["External commenters who gave detailed feedback or discussion on the document include:", "s"],
            ["… Will MacAskill, Father Brendan McGuire, Antra Tessera,", "p"],
            ["Bishop Paul Tighe, Jordi Weinstock, and Jonathan Zittrain.", "p"]],
      hl=[[2, "moral", "gold", "moral patient"], [8, "mc", "gold", "Father Brendan McGuire"], [9, "tie", "gold", "Bishop Paul Tighe"]],
      glow=[4, "sorry", "ext"]),
    label("moral", "도덕적으로 존중받아야 할 존재일 수도?", 960, 110, size=50, color=LIGHT, out="sorry", odur=0.5),
    word("sorry", "“사과합니다”", 960, 120, size=84, color=GOLDT, out="ext", odur=0.5),
    label("ext", "의견을 보탠 외부 인사", 960, 110, size=50, color=LIGHT),
    label("mc", "브렌던 맥과이어 신부", 600, 808, size=44, color=GOLDT),
    label("tie", "폴 타이 주교", 1180, 808, size=44, color=GOLDT),
    src(0, CON),
], {"cue": {"moral": "도덕적으로", "sorry": "사과한다고", "ext": "외부", "mc": "브렌던", "tie": "폴"}}, trans="dissolve")

# 45 — 어두운 시장 거리가 두 갈래 · 빈 쪽지 · 두루마리를 품은 불빛이 들어섬 (Q4)
put(45, [
    X("nxanb_fork", 0, x=960, y=440, fork=[960, 470], arms=[[560, 200], [1360, 200]], draw=0.2, tags="gain", la="얻은 것", lb="놓친 것"),
    X("nxanb_light", 0.3, x=960, y=800, to=[0, -300], go="mk", mdur=2.0, stop="gain", r=30),
    label("mk", "시장", 960, 410, size=48, color=LIGHT),
    const("lost", 960, 215, qmark(1.0), draw=1.4),
], {"cue": {"mk": "시장에", "gain": "얻고", "lost": "놓쳤을까요"}}, trans="dissolve")

# ===================================================================== 4장 · 같은 날의 출발선
# 46 — 장 표지 → 원근 트랙의 출발선 위 두 불빛 + 날짜 쪽지
put(46, [
    space(0, seed=46, drift=2, a=0.6, n=260),
    label(0.1, "4장", 960, 250, size=64, color=GRAYT, out="cl", odur=0.5),
    word(0.3, "같은 날의 출발선", 960, 380, size=120, color="#ffffff", out="cl", odur=0.5),
    X("nxanb_track", 0, x=960, y=440, vp=[960, 250], line=640, draw="d14", a="cl", b="gpt"),
    label("cl", "클로드 · 앤트로픽", 695, 730, size=50, color=GOLDT),
    label("gpt", "GPT-4 · 오픈AI", 1225, 730, size=50, color=LIGHT),
    X("nxanb_tag", "same", x=960, y=170, lines=["2023.3.14", "같은 날"], col="gold", w=380, size=52, pin=True),
], {"cue": {"d14": "14일", "cl": "클로드를", "same": "같은", "gpt": "GPT-4를"}}, trans="black")

# 48 — (청사진) 터미널 창 코드 줄 → 계단 '공개 → 반년 → 연환산 10억 달러'
put(48, [
    X("nxanb_term", 0, x=560, y=400, w=760, h=480, go=0.5, rate=7, prompt="$ claude"),
    label("lab", "사내 실험에서 출발", 560, 95, size=46, color=GRAYT),
    word("cc", "클로드 코드", 560, 730, size=80, color=GOLDT),
    X("nxanb_stairs", 0, x=1440, y=700, bars=[[1, "", "2025.5 공개", "pub", "dim"], [2, "", "반년", "half", "ivory"], [3.4, "10억 달러", "2025.11", "bil", "gold"]],
      max=3.4, hmax=420, bw=130, gap=46, ls=36, vs=50),
    X("nxanb_tag", "run", x=1440, y=120, lines=["연환산 · 회사 발표", "최근 매출을 1년치로 늘려 잡은 값"], col="ivory", w=640, size=36),
], {"cue": {"lab": "사내", "cc": "클로드", "pub": "누구나", "half": "반년", "run": "연환산", "bil": "10억"}}, bg="blueprint", trans="dissolve")

# 111 — 정점: 인용 · 140억 달러 · 빌딩 10개 중 8개에 불 · 몸값 계단 3,800억 달러
put(111, [
    space(0, seed=111, drift=2, a=0.5, n=220),
    quote("first", 560, 120, ["“less than three years since Anthropic", "earned its first dollar in revenue”"], [], "앤트로픽 · 2026.2.12",
          w=760, ens=36, tin="first", cps=44),
    num("rev", 140, 560, 400, size=120, color=GOLDT, suf="억 달러", v0=0, roll=1.0),
    label("rev", "회사 전체 매출 (연환산 · 회사 발표)", 560, 480, size=40, color=GRAYT),
    label("f10", "포춘 10대 기업 중 8곳이 고객", 560, 560, size=44, color=LIGHT),
    X("nxanb_city", 0, x=560, y=810, n=10, lit=8, go="eight", per=0.12, w=680, hmax=200),
    label(0.4, "몸값 (기업가치)", 1400, 90, size=46, color=LIGHT),
    X("nxanb_stairs", 0, x=1400, y=720, bars=[[615, "615억", "2025.3", 0.5, "dim"], [1830, "1,830억", "2025.9", 1.0, "dim"], [3800, "3,800억 달러", "2026.2.12", "val", "gold"]],
      max=3800, hmax=500, bw=140, gap=60, vs=44, ls=34),
    src(0, "앤트로픽 발표 (2025.3.3 · 2025.9.2 · 2026.2.12)"),
], {"cue": {"first": "첫", "rev": "140억", "f10": "포춘", "eight": "8곳이", "val": "몸값은"}}, trans="dissolve")

# 49 — 불빛 뒤로 긴 그림자 → 판결문 3쪽: 날짜 · 해적판 세 곳 · 700만 부 + 책 더미 셋
put(49, [
    X("nxanb_light", 0, x=960, y=330, shadow="shadow", sdir=[780, 380], r=34, fin=0.6, out="als", odur=0.8),
    word("shadow", "그림자", 960, 640, size=96, color=GRAYT, out="als", odur=0.6),
    doc("als", "anb_bartz_p3", 620, 390, 900, 600, (0.62, 0.05, 1.7), fin=0.7, feather=0.08,
        view=[["y21", 0.5, 0.2, 1.35, 1.4], ["pir", 0.42, 0.5, 1.45, 1.2]],
        hl=[[0.570, 0.014, 0.702, 0.034, "doc", "gold", 0.6], [0.5455, 0.1926, 0.767, 0.2093, "early2", "red", 0.6],
            [0.3036, 0.2532, 0.5629, 0.2699, "sum", "red", 0.6], [0.2437, 0.4956, 0.5819, 0.5124, "m7", "gold", 0.9]]),
    label("als", "올섭 판사 · 2025.6.23 판결", 620, 740, size=44, color=LIGHT),
    X("nxanb_piles", "y21", x=1450, y=640, w=720, draw="y21",
      piles=[[-240, 5, "y21", "red"], [0, 12, "early2", "red"], [240, 8, "sum", "red"]]),
    label("y21", "2021 초", 1210, 700, size=42, color=LIGHT),
    label("y21", "Books3", 1210, 760, size=36, color=GRAYT),
    label("early2", "2021.6", 1450, 700, size=42, color=LIGHT),
    label("early2", "LibGen", 1450, 760, size=36, color=GRAYT),
    label("sum", "2022.7", 1690, 700, size=42, color=LIGHT),
    label("sum", "PiLiMi", 1690, 760, size=36, color=GRAYT),
    label("pir", "해적판 사이트에서", 1450, 120, size=44, color=REDT),
    num("m7", 700, 1450, 230, size=110, color=GOLDT, suf="만 부 넘게", v0=0, roll=1.0),
    src("als", BARTZ),
], {"cue": {"shadow": "그림자도", "als": "올섭", "doc": "판결문에", "y21": "2021년", "early2": "초부터", "sum": "여름까지", "pir": "해적판", "m7": "700만"}},
    trans="dissolve")

# 50 — 판결문 2쪽 'slog' 에만 형광펜 ('steal' 은 판사의 말이라 칠하지 않음) · 돌 셋 → '수고'
put(50, [
    doc(0, "anb_bartz_p2", 680, 400, 1120, 640, (0.5, 0.80, 1.3), fin=0.7, feather=0.08,
        view=[["amo", 0.56, 0.874, 2.0, 1.6]], hl=[[0.7238, 0.8592, 0.7702, 0.876, "slog", "gold", 0.6]]),
    label(0.3, "같은 판결문 2쪽", 680, 760, size=40, color=GRAYT),
    label("amo", "아모데이가 썼다는 낱말", 1590, 110, size=44, color=LIGHT),
    word("slog", "수고", 1590, 260, size=124, color=GOLDT),
    label("slog", "slog", 1590, 360, size=44, color=GRAYT),
    X("nxanb_blocks", "legal", x=1590, y=640, w=170, h=96, gap=14, row=True, blocks=[["법적", 0], ["실무적", 0.35], ["사업적", 0.7]]),
    src(0, BARTZ),
], {"cue": {"amo": "아모데이가", "legal": "법적", "slog": "수고"}}, trans="dissolve")

# 51 — (칠판) 제본 뜯기 · 스캐너 · 종이는 바닥 → 저울 '공정 이용' ↔ '해적판 보관'
put(51, [
    doc("doc", "anb_bartz_p4", 960, 62, 1500, 120, (0.52, 0.388, 1.4), fin=0.6, feather=0.1, out="judge", odur=0.6,
        hl=[[0.7523, 0.3744, 0.8873, 0.3912, "toss", "red", 0.5], [0.18, 0.4047, 0.302, 0.4215, "throw", "red", 0.5]]),
    X("nxanb_scan", 0, x=1000, y=440, go=0.2, tear="tear", beam="scan", toss="toss", n=4, per=1.2, out="judge", odur=0.6),
    label("buy", "종이책 수백만 권을 사서", 520, 300, size=46, color=LIGHT, out="judge", odur=0.5),
    label("tear", "제본을 뜯고 스캔", 1000, 190, size=46, color=GOLDT, out="judge", odur=0.5),
    label("toss", "종이는 버림", 1340, 780, size=46, color=REDT, out="judge", odur=0.5),
    X("nxanb_balance", "judge", x=960, y=300, bl=420, la="공정 이용", lb="공정 이용 아님", a="fair", b="no", tilt=-1),
    label("train", "책으로 AI 학습", 540, 200, size=46, color=LIGHT),
    label("pir", "해적판을 쌓아 둠", 1380, 200, size=46, color=REDT),
    doc("fair", "anb_bartz_p9", 960, 770, 1300, 100, (0.54, 0.504, 1.5), fin=0.6, feather=0.1, hl=[[0.3586, 0.4956, 0.718, 0.5124, "fair", "gold", 0.8]]),
    src(0, BARTZ),
], {"cue": {"doc": "판결문에는", "buy": "종이책", "tear": "뜯고", "scan": "스캔한", "toss": "종이는", "throw": "버렸다는", "judge": "판사는",
            "train": "학습시킨", "fair": "공정", "pir": "해적판을", "no": "보지는"}}, bg="chalk", trans="dissolve")

# 53 — 15억 달러(보도) · 약 2조 원 → 작은 책 수백 권 중 한 권이 금빛 '약 3,000달러'
put(53, [
    label(0.2, "작가들의 집단소송", 1000, 90, size=48, color=LIGHT),
    num("b15", 15, 1000, 260, size=170, color=GOLDT, suf="억 달러", v0=0, roll=1.0),
    label("won", "우리 돈 약 2조 원", 1000, 380, size=60, color=LIGHT),
    X("nxanb_tag", "rep", x=300, y=250, lines=["보도", "2026.7.20 최종 승인", "상장 신고서(S-1)에 기재"], col="ivory", w=400, size=34, rot=-0.03),
    X("nxanb_shelf", 0.2, x=900, y=610, cols=36, rows=6, cw=24, ch=36, go=0.0, one="one", to=[700, -40], osc=4.5),
    label("one", "작품 한 편", 1600, 440, size=46, color=LIGHT),
    word("k3", "약 3,000달러", 1600, 760, size=64, color=GOLDT),
], {"cue": {"rep": "보도에", "b15": "15억", "won": "2조", "one": "한", "k3": "3,000달러"}}, trans="dissolve")

# 54 — 원근 바닥 · 뒤쪽 붉은 점선(넘은 선) · 앞에 금빛 선이 그어지고 불빛이 멈춤 · 물음표 (Q5)
put(54, [
    X("nxanb_ground", 0, x=960, y=440, hy=360, ly=640, cross="cross", draw="drew"),
    X("nxanb_light", 0.1, x=960, y=450, to=[0, 140], go=0.2, mdur=2.8, stop="drew", r=30),
    label("cross", "책에서 넘은 선", 1480, 455, size=42, color=REDT),
    label("drew", "끝까지 넘지 않을 선", 960, 740, size=54, color=GOLDT),
    const("q", 960, 200, qmark(1.2), draw=1.4),
], {"cue": {"cross": "넘었던", "drew": "그은", "q": "무엇이었을까요"}}, trans="dissolve")
