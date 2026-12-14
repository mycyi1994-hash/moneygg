"""엔비디아 편 홍보 쇼츠 3 (nv_s3) 화면 — 'GPU 12개 = CPU 2,000개' (AI 빅뱅). 예시 하나(점 그림을 칠하는 화가 한 명 ↔ 붓 든 수백 명)로 끝까지.
세로 1080×1920, 화면 절대 좌표 (패널 x 0~1080 · y 430~1390). 도우미는 _nv_svis_s1.py, 본편 3장·5장 조각(nxnvb_ · nxnvc_ · nxnva_quake)을 세로로 다시 놓음,
이 편 전용 = web/scenes/paper_noir_nvs3.js (nxnvs3_twelve · nxnvs3_door).
"""
from ._kit import I
from ._oa_nx import cine, const, net, qmark
from ._oa_svis import vcredit, vspace
from ._oa_vis_mj import word
from ._nv_svis_s1 import (CAPT, GOLDT, GRAYT, LIGHT, PL, REDT, G, end_card, fixed, outs, paper)
from ._nv_svis_s1 import lab2 as lab, lb2 as lb   # 2026-11-11: 이름표 66px 이상
from ._nv_svis_s1 import put as _put
from ._nv_vis_c import ALEX, TENK

VIS = {}
MONA = "그림: 레오나르도 다빈치 〈모나리자〉 (퍼블릭 도메인) · 점 그림 재연"
FF = "Photo: Fritzchens Fritz (GTX 580), CC0"
ORNL = "Photo: Oak Ridge National Laboratory (Titan, 2012), CC BY 2.0"


def put(i, items, kw=None, **vk):
    _put(i, items, kw, vis=VIS, **vk)


def S3(name, t=0, **kw) -> dict:
    """이 편 전용 조각 (web/scenes/paper_noir_nvs3.js 의 nxnvs3_<name>)."""
    return I("nxnvs3_" + name, t, **{"in": "none", **kw})


def canvas(t, x, y, **kw) -> dict:
    """본편 핵심 예시: 모나리자 점 그림 (paper_noir_nvb.js nxnvb_canvas)."""
    return G("nxnvb_canvas", t, x=x, y=y, **{"img": "nvb_mona", **kw})


GRID = dict(cols=50, rows=40, cs=14)

# =====================================================================================================================
# 0 — (훅, 칠판) 0초부터 CPU 2,000칸 격자가 깔려 있고 → 저울 왼쪽 접시로 쏟아져 기욺 → '12개로'에 GPU 12개가 오른쪽 접시에 내려앉아 → '냈습니다'에 수평 ≈
put(0, [
    fixed(lb(0, "CPU 2,000개", 540, 540, px=70, color=LIGHT)),
    G("nxnvc_bal", 0, x=540, y=760, sc=0.82, piv=[0, 340], L=360, go=0.5, flyT=1.2, gpu="gpu", eq="eq", **GRID),
    lb("gpu", "GPU 12개", 820, 1225, px=70, color=GOLDT),
    lb("eq", "딥러닝 성능이 같음", 540, 1335, px=70, color=GOLDT),
], {"cue": {"gpu": "12개로", "eq": "엔비디아가"}}, bg="chalk", trans="cut")

# 2026-11-11 평가 반영 대본 (10비트): '가속 컴퓨팅' 정의·'문제는' 줄 뺌 · CPU 2,000개 = 서버 속 거대한 컴퓨터 무리 · 빅뱅을 '그런데'에 ·
# '다섯 번 안에 정답을 못 맞힌 비율' · 끝 질문 앞에서 GPU 12개를 다시 부름 · 끝 그림 = GTX 580 실사 (네 편 끝 그림이 다름)
# 1 — (우주) 흐릿한 유튜브 영상 프레임들이 신경망 입구로 흘러들고 → '고양이를'에 빛 알갱이가 고양이 얼굴로 →
#     '서버'에 아래로 서버 선반 줄이 화면 가득 늘어서며 CPU 불빛(거대한 컴퓨터 무리) → '거대한'에 금빛 '거대한 컴퓨터 무리'
put(1, [
    vspace(0, seed=77, drift=3, a=0.7),
    fixed(lb(0.1, "구글 브레인의 실험", 540, 545, px=66, color=LIGHT, out="srv", odur=0.3)),
    G("nxnvc_cat", 0, x=0, y=0, strip=0.1, form="cat", fdur=2.0, inp=[400, 680], cat=[690, 900, 150], fx0=40, n=260),
    net(0.3, x=450, y=690, w=260, h=230, layers=(4, 6, 6, 3), grow=1.2),
    word("nn", "신경망", 260, 900, size=90, color=GOLDT),
    G("nxnvc_cpus", "srv", x=540, y=1180, cols=46, rows=11, cs=19, fill=0.0, dur=1.0),
    fixed(lab("srv", "서버 속 CPU 2,000개", 540, 545, px=70, color=LIGHT)),
    fixed(word("big", "거대한 컴퓨터 무리", 540, 1335, size=72, color=GOLDT)),
], {"cue": {"cat": "고양이를", "nn": "*신경망*을", "srv": "서버", "big": "거대한"}, "hook_cue": "big"}, trans="dissolve")

# 2 — (청사진) 처음부터 위에 GPU 칩 12개 줄과 젠슨 블로그(2016.1.12) 문장 · '브라이언'·'앤드루'에 이름 카드 → '팀이었습니다'에 형광펜
put(2, [
    S3("twelve", 0, x=540, y=525, sz=58, gap=16, at=0.0, step=0.06),
    lab("bc", "브라이언 카탄자로", 540, 670, px=70, color=LIGHT),
    lb("bc", "엔비디아 연구원", 540, 750, px=66, color=CAPT, dt=0.3),
    lab("ng", "앤드루 응", 540, 860, px=70, color=LIGHT),
    lb("ng", "스탠퍼드 교수 팀", 540, 940, px=66, color=CAPT, dt=0.3),
    paper(0.1, x=540, y=1185, w=1000, h=300, kind="web", site="NVIDIA BLOG · 2016.1.12 (젠슨 황)", title=[], bs=38, bars=0, top=70,
          body=["… 12 NVIDIA GPUs could deliver the", "deep-learning performance of 2,000 CPUs."],
          hl=[["b0", "team", "gold", "12 NVIDIA GPUs"], ["b1", "team", "gold", "2,000 CPUs."]], rot=-0.008),
    fixed(vcredit(0, "엔비디아 블로그 (2016.1.12) · 문장을 다시 조판")),
], {"cue": {"bc": "브라이언", "ng": "앤드루", "team": "팀이었습니다."}, "hook_cue": "bc"}, bg="blueprint", trans="dissolve")

# 3~4 — (칠판, 한 장면) 왼쪽 점 그림: 솜씨 좋은 화가 한 명이 한 점씩 + 아래 CPU 칩의 큰 일꾼 넷(코어)
#        → 오른쪽 점 그림: 붓을 든 작은 사람 수백 명이 '한꺼번에'에 한꺼번에 칠해 순식간에 완성 + 아래 GPU 칩의 작은 코어 수백 개
_CV = dict(cw=230, ch=343, cols=20, rows=30, empty=True)
put(3, [
    fixed(word("cpu", "CPU", 300, 545, size=92, color=GOLDT)),
    canvas(0.1, 330, 820, **_CV, crew="one", crewAt="painter", one="one", rate=6, id="nvs3L", fdx=95, fh=210, fin=0.6),
    {**canvas(0.5, 790, 820, **_CV, fin=0.8), "out": "end", "odt": 0.32, "odur": 0.05},
    {**lb(0.9, "?", 790, 820, px=120, color=GRAYT), "out": "end", "odt": 0.32, "odur": 0.3},
    lb("painter", "솜씨 좋은 화가 한 명", 330, 1045, px=66, color=LIGHT, maxW=560),
    {**G("nxnvb_chip", 0.3, x=540, y=1205, w=520, h=150, cols=4, rows=1, big=True, draw=0.0, lit="core", busy="one"), "out": "end", "odt": 0.32, "odur": 0.4},
    {**lb("core", "코어 = 계산하는 일꾼", 540, 1335, px=66, color=LIGHT), "out": "end", "odt": 0.32, "odur": 0.4},
], {"cue": {"cpu": "CPU는", "painter": "화가", "core": "*코어*", "one": "차례로"}}, bg="chalk", group="paint", trans="dissolve")

put(4, [
    fixed(word("gpu", "GPU", 790, 545, size=92, color=GOLDT)),
    canvas(0, 790, 820, **_CV, crew="many", crewAt="brush", all="all", alld=0.7, box=[-125, 185, 125, 245], fin=0.01),
    lb("brush", "붓을 든 수백 명", 790, 1105, px=66, color=GOLDT, maxW=520),
    G("nxnvb_chip", "cores", x=540, y=1165, w=700, h=120, cols=40, rows=5, draw="cores", lit="cores", busy="all", margin=12),
    lb("all", "수천 가지 일을 한꺼번에", 540, 1338, px=66, color=GOLDT),
    fixed(vcredit(0, MONA + " · 엔비디아 설명(2009)")),
], {"cue": {"gpu": "GPU는", "brush": "붓을", "cores": "수백", "all": "한꺼번에"}, "hook_cue": "all"}, bg="chalk", group="paint")

# 5~6 — (한 장면) 금빛 액자 속 붓 수백 개가 빗장에 묶여 튕기다(추락) → 'CUDA로'에 가운데 금빛 CUDA · '열었습니다'에 액자 문이 열리고 붓이 아래로 날아감
#        → 6: '신경망'에 아래 신경망이 자라고 · '곱셈'에 '곱셈 수백만 개' · '꼭'에 금빛 '꼭 맞는 붓'
put(5, [
    canvas(0, 540, 860, cw=300, ch=447, cols=20, rows=30, fin=0.6, plate=False, dim=[0.0, 0.45]),
    G("nxnvb_frame", 0, x=540, y=860, w=320, h=470, n=320, lock=0.3, open="open", to=[540, 1230], spread=640, fin=0.5),
    G("nxnvb_doc", 0, x=540, y=545, w=1000, h=150, img="nvb_10k26", v0=[0.3, 0.262, 1.8], fin=0.6,
      hl=[[0.7321, 0.1994, 0.9146, 0.2467, "open", "gold", 0.7], [0.0854, 0.242, 0.4116, 0.2893, "open", "gold", 1.0]]),
    {**fixed(lab("tied", "그림에만 묶여 있던 붓", 540, 1250, px=70, color=REDT)), "out": "open", "odur": 0.3},
    word("cuda", "CUDA", 540, 880, size=140, color=GOLDT),
    lb("cuda", "2006", 540, 975, px=66, color=LIGHT, dt=0.3),
    fixed(vcredit(0, "엔비디아 2026 회계연도 10-K · SEC EDGAR")),
], {"cue": {"cuda": "*CUDA*로", "tied": "그림에만", "open": "열었습니다."}, "hook_cue": "open"}, group="brush", trans="dissolve")

put(6, [
    net("nn", x=540, y=1180, w=820, h=240, layers=(4, 7, 9, 7, 3), grow=1.0),
    lb("nn", "신경망 계산", 540, 1335, px=70, color=LIGHT, out="mul", odur=0.2),
    lb("mul", "곱셈 수백만 개 · 서로 안 기다림", 540, 1335, px=66, color=LIGHT, out="fit", odur=0.2),
    lab("fit", "꼭 맞는 붓", 540, 1335, px=76, color=GOLDT),
], {"cue": {"nn": "신경망", "mul": "곱셈", "brush": "수백", "fit": "꼭"}, "hook_cue": "fit"}, group="brush")

# 7 — ('그런데') 우주: 10-K 문장(조판) 'Big Bang' 형광펜 + 뒤로 빛이 서서히 터짐 → '슈퍼컴퓨터가'에 타이탄 슈퍼컴퓨터 실사 '아니라' →
#     '게임용'에 GTX 580 실사 두 장이 위아래로 놓이고 금빛 '게임용 그래픽카드 두 장'
put(7, [
    vspace(0, seed=85, drift=3, a=0.8),
    G("nxnvc_bang", 0, x=540, y=900, at=0.2, R=700, n=260, out="super", odur=0.5),
    paper(0, x=540, y=820, w=1000, h=400, **{**TENK, "ts": 36, "bs": 30}, rot=-0.01, hl=[["b3", "bang", "gold", "“Big Bang” moment of AI."]],
          out="super", odur=0.4),
    fixed(word("bang", "AI의 빅뱅", 540, 1200, size=110, color=GOLDT, out="super", odur=0.3)),
    {**cine("super", 540, 860, 1080, 900, img="nvb_titan", zoom=(1.15, 1.25), fx=0.5, fy=0.5, feather=0.08, fin=0.5,
            grade="saturate(0.7) brightness(0.62) contrast(1.15)"), "out": "two", "odur": 0.5},
    {**fixed(lab("super", "슈퍼컴퓨터가 아니라", 540, 1250, px=70, color=REDT)), "out": "two", "odur": 0.3},
    cine("two", 540, 740, 900, 330, img="nvc_gtx580", zoom=(1.3, 1.36), fx=0.5, fy=0.5, feather=0.14, fin=0.6,
         grade="saturate(0.75) brightness(0.72) contrast(1.25)"),
    cine("two", 540, 1080, 900, 330, img="nvc_gtx580", zoom=(1.5, 1.56), fx=0.62, fy=0.5, feather=0.14, fin=0.6, dt=0.4,
         grade="saturate(0.75) brightness(0.72) contrast(1.25)"),
    fixed(word("two", "게임용 그래픽카드 두 장", 540, 1300, size=70, color=GOLDT)),
    {**fixed(vcredit(0, "엔비디아 2026 회계연도 10-K · 문장을 다시 조판")), "out": "super", "odur": 0.3},
    {**fixed(vcredit("super", ORNL, light=True)), "out": "two", "odur": 0.3},
    fixed(vcredit("two", FF, light=True)),
], {"cue": {"bang": "*AI의", "super": "슈퍼컴퓨터가", "two": "*게임용"}, "hook_cue": "two"}, trans="dissolve")

# 8 — (조판 논문 + 막대) 알렉스넷 논문 첫 쪽(세 이름) → '15.3%로'에 금빛 기둥 · '26.2%의'에 붉은 기둥 → '앞질렀습니다'에 왕관
put(8, [
    paper(0, x=540, y=640, w=1000, h=330, **{**ALEX, "ts": 34, "asz": 24}, bars=3, rot=-0.008,
          hl=[["a0", "alex", "gold", "Alex Krizhevsky      Ilya Sutskever      Geoffrey E. Hinton"]]),
    fixed(lb("alex", "알렉스넷 · 토론토 대학교 · 2012", 540, 875, px=66, color=LIGHT, out="five", odur=0.3)),
    G("nxnvc_bars", 0.3, x=540, y=1250, bars=[["알렉스넷", 15.3, "gold", "p153"], ["2위", 26.2, "red", "p262"]], max=30, H=280, bw=170, gap=380,
      win="ahead", cy=120),
    lb("five", "다섯 번 안에 못 맞힌 비율", 540, 875, px=66, color=CAPT),
    lb("p153", "15.3%", 350, 1070, px=70, color=GOLDT),
    lb("p262", "26.2%", 730, 965, px=70, color=REDT),
    fixed(vcredit(0, "논문: Krizhevsky 외 (NIPS 2012) 첫 쪽 다시 조판 · top-5 오류")),
], {"cue": {"alex": "*알렉스넷*은", "five": "다섯", "p153": "15.3%로", "p262": "26.2%의", "ahead": "앞질렀습니다."}, "hook_cue": "p153"}, trans="dissolve")

# 9 — (끝, 우주) 위에 GPU 12개 줄(첫 훅) · 아래 세운 그래픽카드 두 장 문짝이 '문'에 열리며 빛 → '무엇에'에 물음표 → '본편에서'에 GTX 580 실사 본편 카드
put(9, [
    vspace(0, seed=87, drift=3, a=0.7),
    *outs([
        S3("twelve", "gpu", x=540, y=560, sz=56, gap=16, at=0.0, step=0.05),
        lb("gpu", "GPU 12개 = CPU 2,000개", 540, 680, px=66, color=LIGHT, dt=0.4),
        S3("door", 0, x=540, y=1150, cw=130, ch=300, open="door", path="what", len=280),
        lb(0.2, "게임 카드 두 장", 300, 1330, px=66, color=GOLDT),
        const("what", 880, 900, qmark(0.75), draw=1.4),
    ], "main"),
    *end_card("main", "nvc_gtx580", FF, fx=0.5, fy=0.5, grade="saturate(0.8) brightness(0.85) contrast(1.15)", **{"in": "fade"}, dur=0.8),   # 0:57 사진이 0.3초에 찰싹(slap) 커졌다 줄던 튐 → 천천히 떠오름
], {"cue": {"gpu": "GPU", "door": "문", "what": "무엇에", "main": "본편에서"}}, trans="dissolve")
