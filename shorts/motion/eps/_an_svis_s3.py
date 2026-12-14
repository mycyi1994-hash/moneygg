"""앤트로픽 편 홍보 쇼츠 3 (an_s3) 화면 — '출시 사흘 만에 꺼진 AI' (사건, 회사 발표·성명 기준).
세로 1080×1920, 화면 절대 좌표 (패널 x 0~1080 · y 430~1390). 도우미는 _an_svis_s1.py, 본편 6장 조각(nxanc_code · nxanc_night · nxanc_locks ·
nxanc_clock · nxanc_lights · nxanc_shield)을 세로로 다시 놓음, 이 편 전용 = web/scenes/paper_noir_ans3.js (nxans3_tally · nxans3_twin · nxans3_off).
앤트로픽 누리집 글(미토스 프리뷰 연구 글 · 2026.6.12 성명)은 그림을 쓰지 않고 짧은 문장만 다시 조판(nxh2_paper). 지도 = Natural Earth (퍼블릭 도메인) 를
세로 패널에 맞춰 다시 투영(본편 _an_vis_c 의 도시 목록 그대로, 불빛은 사용자를 나타낸 그림).
"""
import json
import math
import random

from ._kit import I
from ._oa import num
from ._oa_nx import dpath, orb, const, qmark
from ._oa_svis import vcredit, vspace
from ._oa_vis_mj import word
from ._an_svis_s1 import CAPT, GOLDT, GRAYT, LIGHT, REDT, G, fixed, keep, lab, lb, main_card, outs, paper, quote
from ._an_svis_s1 import put as _put
from ._an_vis_c import _CITIES, _GEO

VIS = {}
MYTH = "앤트로픽 「Claude Mythos Preview」 (2026.4.7, 회사 발표) 문장"
STMT = "앤트로픽 성명 (2026.6.12) 문장을 다시 조판"
GEO = "지도: Natural Earth (퍼블릭 도메인) · 불빛은 사용자를 나타낸 그림"
MAPCOL = "rgba(214,226,236,0.5)"
PLATE = "rgba(6,7,10,0.82)"


def put(i, items, kw=None, **vk):
    _put(i, items, kw, vis=VIS, **vk)


def S3(name, t=0, **kw) -> dict:
    """이 편 전용 조각 (web/scenes/paper_noir_ans3.js 의 nxans3_<name>)."""
    return I("nxans3_" + name, t, **{"in": "none", **kw})


# ---- 세로 패널용 분필 세계 지도 (본편 _an_vis_c 와 같은 방식, 폭 1,000 · 가운데 y 1,010)
_MAP = dict(x0=40, x1=1040, cy=1010, lon0=-170, lon1=180, lat0=-56, lat1=76)


def _proj(lo, la):
    m = _MAP
    s = (m["x1"] - m["x0"]) / (m["lon1"] - m["lon0"])
    return [round(m["x0"] + (lo - m["lon0"]) * s, 1), round(m["cy"] - (la - (m["lat0"] + m["lat1"]) / 2) * s, 1)]


def _world(minpx=3.5):
    m, out = _MAP, []
    try:
        data = json.loads(_GEO.read_text())["c"]
    except (OSError, ValueError, KeyError):
        return out

    def flush(run):
        if len(run) > 3:
            xs, ys = [p[0] for p in run], [p[1] for p in run]
            if max(xs) - min(xs) + max(ys) - min(ys) > 9:
                out.append(run)
    for f in data:
        for ring in f["r"]:
            run, last = [], None
            for lo, la in ring:
                if m["lon0"] <= lo <= m["lon1"] and m["lat0"] <= la <= m["lat1"]:
                    p = _proj(lo, la)
                    if last is None or math.hypot(p[0] - last[0], p[1] - last[1]) >= minpx:
                        run.append(p)
                        last = p
                else:
                    flush(run)
                    run, last = [], None
            flush(run)
    return out


def _lights(seed=73):
    r, out = random.Random(seed), []
    for lo, la in _CITIES:
        x, y = _proj(lo, la)
        out.append([x, y, round(2.6 + r.random() * 1.4, 1)])
        for _ in range(2):
            out.append([round(x + r.uniform(-10, 10), 1), round(y + r.uniform(-8, 8), 1), round(1.4 + r.random() * 1.0, 1)])
    return out


WORLD, LIGHTS = _world(), _lights()


def worldmap(t=0, draw=1.4, **kw):
    return dpath(t, WORLD, draw=draw, width=1.8, color=MAPCOL, **kw)


# =====================================================================================================================
NOW = {"in": "none"}
# 0 — (훅) 0초 첫 프레임부터 금빛 '181번' + 두 칸 격자가 다 켜져 있음: 왼쪽 '앞선 모델' 금빛 점 2개 · 오른쪽 '미토스' 금빛 점 181개
#     ('앞선'·'미토스'에 그 칸이 한 번 숨 쉼) + 아래 '같은 시험 · 수백 번 시도'
put(0, [
    vspace(0, seed=31, drift=2, a=0.5, n=220),
    fixed(num(0, 181, 540, 610, size=150, color=GOLDT, suf="번", **NOW)),
    S3("tally", 0, x=540, y=920, a="two", b="myth", n1=2, n2=181, cols=14, cell=22, fw=360, fh=330, now=True, lb="미토스"),
    fixed(lab("test", "같은 시험 · 수백 번 시도에서 · 작동하는 공격 코드", 540, 1300, px=46, color=LIGHT)),
    fixed(vcredit(0, MYTH)),
], {"cue": {"test": "시험", "two": "앞선", "myth": "미토스"}, "cam": [(0.0, 540, 910, 1.0, 0.05), (0.2, 540, 930, 1.07, 6.5)]}, trans="cut")

# 1 — (우주) 빛나는 AI '페이블 5' 둘레의 사용자 불빛 고리 → '사흘'에 붉은 '출시 사흘 만에' → '꺼졌습니다'에 고리를 따라 물결로 꺼지고 빛이 흐려짐
put(1, [
    vspace(0, seed=32, drift=2, a=0.5, n=200),
    fixed(lb(0, "그 뒤에 나온", 540, 495, px=52, color=GRAYT, **NOW)),
    fixed(word(0, "페이블 5", 540, 590, size=100, color=GOLDT)),
    S3("off", 0, x=540, y=930, off="off", r=78, rx=400, ry=150, n=70, fin=0.3),
    fixed(word("d3", "출시 사흘 만에", 540, 1210, size=80, color=REDT, plate=PLATE)),
    fixed(lb("off", "전 세계에서 꺼짐 · 2026.6.12", 540, 1310, px=54, color=LIGHT)),
], {"cue": {"d3": "사흘", "off": "꺼졌습니다."}, "hook_cue": "off"}, trans="dissolve")

# 2 — 위 붉은 '취약점 수천 개' → '보안을'에 '보안을 배운 적 없는 엔지니어' · 밤 창문(달이 지고 해가 뜸) · 책상 화면에 코드가 저절로 → '완성돼'에 금빛 체크
put(2, [
    G("nxanc_night", 0, x=546, y=850, s=0.8, sleep="sleep", morn="morn", done="done"),
    fixed(word(0, "미토스 프리뷰", 540, 515, size=80, color=GOLDT, plate=PLATE, out="sleep", odur=0.3)),   # 말의 주어와 같게 (2026-11-12 대본 평가)
    fixed(lb("sleep", "보안을 배운 적 없는 엔지니어", 540, 500, px=54, color=LIGHT)),
    fixed(lb("sleep", "자기 전에 맡기면", 300, 1130, px=52, color=CAPT)),
    fixed(lb("morn", "다음 날 아침", 780, 1130, px=54, color=GOLDT)),
    fixed(word("done", "작동하는 공격 코드", 540, 1240, size=80, color=GOLDT)),
    fixed(lb("wrote", "회사 발표 · 2026.4.7", 540, 1330, px=46, color=GRAYT)),
    fixed(vcredit(0, MYTH)),
], {"cue": {"sleep": "자기", "morn": "아침에", "done": "완성돼", "wrote": "회사는"}, "hook_cue": "done"}, trans="dissolve")

# 3~4 — (청사진, 한 장면) 위 '안전' · 왼쪽 위 자물쇠 몇 개 '미토스 5 · 소수 보안 기관' → '모두에게'에 세계 지도 위 사용자 불빛이 서→동으로 켜짐 '페이블 5 · 모두에게'
#        → (4) 시계 5:00 → 5:21 · '외국'에 '외국 국적자 접근 차단 지시' → '거뒀습니다'에 불빛이 한꺼번에 꺼짐 '두 모델 · 모든 사용자에게서 내림'
put(3, [
    keep(fixed(word(0.1, "안전", 540, 548, size=96, color=GOLDT))),
    worldmap(0.2),
    keep(G("nxanc_lights", 0, x=0, y=0, pts=LIGHTS, start="off", launch="fab", wave=1.6)),   # 2026-11-12: 빈 지도 3초 → '페이블'부터 켜짐
    keep(fixed(lab("fab", "페이블 5 · 모두에게 · 2026.6.9", 540, 1280, px=54, color=GOLDT))),
    keep(fixed(vcredit(0, GEO))),
], {"cue": {"fab": "페이블", "all": "모두에게"}, "hook_cue": "all",
    "cam": [(0.0, 540, 910, 1.0, 0.05), (0.1, 540, 900, 1.06, 6.0)]}, bg="blueprint", group="map", trans="dissolve")

put(4, [
    G("nxanc_lights", 0, x=0, y=0, pts=LIGHTS, start="on", off="world", fin=0.01),
    G("nxanc_clock", "d612", x=210, y=640, r=105, go="t521", gdur=1.2, **{"from": [5, 0], "to": [5, 21]}),
    fixed(word("t521", "오후 5시 21분", 680, 610, size=84, color=LIGHT, plate=PLATE)),
    fixed(lb("t521", "2026.6.12 · 미 동부 시간", 680, 700, px=48, color=CAPT, dt=0.3)),
    fixed(lab("order", "국가 안보 · 외국 국적자 접근 차단 지시", 540, 1250, px=50, color=LIGHT, out="nat", odur=0.3)),
    fixed(lab("nat", "국적을 곧바로 가릴 수 없음", 540, 1250, px=54, color=CAPT, out="world", odur=0.3)),
    fixed(word("world", "모든 사용자에게서 내림", 540, 1260, size=72, color=REDT, plate=PLATE)),
    fixed(vcredit(0, "지도: Natural Earth (퍼블릭 도메인) · 앤트로픽 성명 2026.6.12")),
], {"cue": {"d612": "6월", "t521": "정부가", "order": "국가", "nat": "국적을", "world": "거뒀습니다."}, "hook_cue": "world",
    "cam": [(0.0, 540, 900, 1.06, 0.05), ("t521", 540, 940, 1.0, 6.0)]}, bg="blueprint", group="map")

# 5 — (우주) 위 '회사에 따르면' · 방패(안전장치)에 가는 금 하나가 감 '비켜 가는 방법' → '좁다고'에 성명 한 구절만 크게 'a narrow potential jailbreak' + '좁은 틈 하나'
put(5, [
    vspace(0, seed=35, drift=2, a=0.45, n=200),
    fixed(lb(0, "회사에 따르면 · 정부가 문제 삼은 것", 540, 500, px=50, color=CAPT, **NOW)),
    fixed(word(0.1, "안전장치를 비켜 가는 방법", 540, 600, size=70, color=LIGHT)),
    G("nxanc_shield", 0, x=540, y=880, s=0.8, crack="gap", crowd=99, n=0, cw=380, cy=300),
    quote(0.4, "“a narrow potential jailbreak”", "narrow", "nar", 1170, bs=56),
    fixed(word("nar", "좁은 틈 하나", 540, 1305, size=72, color=GOLDT)),
    fixed(vcredit(0, STMT)),
], {"cue": {"gap": "비켜", "nar": "좁다고"}, "hook_cue": "nar"}, trans="dissolve")

# 6 — ('그런데') 위 '6월 9일 그날' · 방패 두른 빛(페이블 5) → '미토스'에 옆에 방패 없는 같은 빛(미토스 5)과 붉은 코드 빛(솜씨) · 아래 '미토스 5 · 소수 보안 기관'
#     → '같은'에 위 글이 '장치만 다를 뿐'으로 바뀌고 아래 금빛 '같은 모델' (2026-11-12 평가: 미토스 5는 여기서 처음)
put(6, [
    vspace(0, seed=36, drift=2, a=0.5, n=200),
    S3("twin", 0, x=540, y=880, core="myth", same="myth", r=70, gap=230),
    fixed(word(0.1, "6월 9일 그날", 540, 552, size=90, color=LIGHT, out="myth", odur=0.3)),
    fixed(word("myth", "미토스 5 · 소수 전문가용", 540, 552, size=70, color=LIGHT, out="same", odur=0.3)),
    fixed(word("same", "장치만 다를 뿐", 540, 552, size=96, color=LIGHT)),
    fixed(word("same", "같은 모델", 540, 1300, size=84, color=GOLDT)),
], {"cue": {"myth": "미토스", "same": "하나의"}, "hook_cue": "same"}, trans="dissolve")

# 7 — (청사진) 0초의 '181번' 격자가 다시 떠 있음 → '장치'에 아래 붉은 '장치 하나 너머' → '판단이'에 격자가 물러나고 위 금빛 '판단이 갈림' ·
#     두 갈래 '정부 · 접근 차단' / '회사 · 좁은 틈' · 세계 지도 → '켜졌습니다'에 불빛이 서→동 물결로 다시 켜짐 (2026-11-12: 빈 판 없앰 · 훅 회수)
put(7, [
    fixed(num(0, 181, 540, 610, size=130, color=GOLDT, suf="번", out="split", odur=0.4, **NOW)),
    S3("tally", 0, x=540, y=930, a=99, b=99, n1=2, n2=181, cols=14, cell=22, fw=360, fh=330, now=True, lb="미토스", out="split", odur=0.4),
    fixed(lb("beyond", "장치 하나 너머", 540, 1290, px=60, color=REDT, out="split", odur=0.3)),
    fixed(word("split", "판단이 갈림", 540, 548, size=100, color=GOLDT, dt=0.3)),
    dpath("split", [[[540, 615], [540, 650]], [[540, 650], [300, 690]], [[540, 650], [780, 690]]], draw=0.6, width=3, color="rgba(239,232,216,0.7)", dt=0.4),
    fixed(lb("split", "정부 · 접근 차단", 280, 735, px=52, color=REDT, dt=0.6)),
    fixed(lb("split", "회사 · 좁은 틈", 800, 735, px=52, color=LIGHT, dt=0.8)),
    worldmap("split", draw=1.0, dt=0.3),
    G("nxanc_lights", "split", x=0, y=0, pts=LIGHTS, start="off", on="on", wave=1.6, dt=0.3),
    fixed(lab("jul", "2026.7.1 · 다시 켜짐", 540, 1290, px=56, color=GOLDT)),
    fixed(vcredit(0, GEO)),
], {"cue": {"beyond": "장치", "split": "판단이", "jul": "7월", "on": "켜졌습니다."}, "hook_cue": "on",
    "cam": [(0.0, 540, 930, 1.05, 0.05), (0.1, 540, 910, 1.0, 5.0)]}, bg="blueprint", trans="dissolve")

# 8 — (끝, 우주) 빛나는 AI 핵을 가까이서 바라보는 작은 등불 + 물음표 → '본편에서'에 본편 카드 (2023 상원 청문회)
put(8, [
    vspace(0, seed=38, drift=3, a=0.6),
    *outs([
        S3("twin", 0, x=540, y=880, core=0, same=0, r=74, gap=220, fin=0.01),
        G("nxanb_light", 0, x=130, y=1090, to=[110, -50], go=0.3, mdur=2.2, r=26, fin=0.01),
        fixed(lb(0, "그 힘을 곁에서 본 회사", 540, 520, px=56, color=LIGHT, **NOW)),
        const("what", 900, 600, qmark(0.6), draw=1.4),
    ], "main"),
    *main_card("main", "an_s3"),
], {"cue": {"what": "무엇을", "main": "본편에서"}}, trans="dissolve")
