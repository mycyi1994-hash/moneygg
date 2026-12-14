"""오픈AI 편 화면 A (어두운 판 v2 — 우주·실사·선 그림 섞기) — 1장 k 17~36 + 303·305·310. 견본 = _oa_vis_mj.py, 도우미 = _oa_nx.py.

비트마다 종류를 먼저 정함:
- 우주·추상(개념·큰 질문): 25 약속의 합계 · 31 돈의 순환 · 32 왜 크기에
- 영화 같은 실사(사건·인물·장소): 21 애빌린 위성 · 303 하사비스·르쿤 · 33 올트먼 상원
- 분필빛 선 그림(설명): 17 여덟 동 · 19 기가와트 · 20 원자로 한 기 · 22·305·310 지도 · 23 칩 세 갈래 · 34·35 계단 · 36 연표
사실·숫자·출처 글은 옛 화면(_oa_vis_a.py, 1차 자료로 확인한 것) 그대로.
"""
from ._kit import I
from ._oa import V, bldg, num, stairs
from ._oa_nx import cine, dpath, flow, net, orb, space
from ._oa_vis_mj import label, src, word

SAT = "Contains modified Copernicus Sentinel data 2024–2026"
SATG = "saturate(0.85) brightness(1.08) contrast(1.08)"     # 원래 어두운 위성 사진은 조금 밝게
LIGHT, GOLD, REDT, GRAYT = "#f3efe6", "#e8c75a", "#d0655b", "#a7a296"
STEEL = "#a9bccb"                                           # 차가운 미색 (지도 핀 등 보조)

VIS = {}


def put(k, items, kw=None, **vk):
    VIS[k] = {"vis": V(items, **vk), "kw": kw or {}}


def dic(t, name, x, y, s=1.0, draw=1.2, **kw):
    """분필빛 선 그림 아이콘이 그려짐. 크기는 sc 로 넘김(엔진이 한 번만 키우도록)."""
    return I("nx_draw", t, icon=name, x=x, y=y, sc=s, draw=draw, **{"in": "none", **kw})


def usmap(pins, t0=0, **kw):
    """어두운 미국 지도 (Natural Earth, k=22·305 같은 투영). 땅은 판보다 살짝 밝게, 해안선은 옅은 미색."""
    return I("map", t0, proj={"lon0": -81.6, "lat0": 39.4, "kx": 18}, grid=False, land="#1b1d23", line="rgba(214,208,195,0.42)",
             sea="rgba(0,0,0,0)", hi=[{"iso": "USA", "color": "#262b36", "t": 0.1 if t0 != -1 else -1}], pins=pins, **kw)


# 17 — (선 그림) 여덟 동 가운데 여섯 동 (오라클) → 나머지 두 동 (에포크 추정)
put(17, [
    bldg(0, [[2, 0.2], [4, 0.7], [6, "six"], [8, "two", True]], x=960, y=320, label="애빌린 캠퍼스 8동", cw=120, sc=1.0),
    label("orc", "오라클 · 2026.9 실적 발표", 640, 530, size=44, color=GRAYT),
    word("six", "여섯 동", 640, 650, size=100, color=LIGHT),
    label("mw", "칩 전력 기준 75%", 640, 750, size=44, color=GRAYT),
    label("two", "나머지 두 동", 1320, 640, size=60, color=REDT),
    label("ep", "에포크 AI 추정 · 2026.11", 1320, 730, size=44, color=GRAYT),
    src(0, "오라클 FY27 1분기 실적 (2026.9.10) · Epoch AI (CC BY 4.0)"),
], {"cue": {"orc": "오라클은", "six": "*여섯", "mw": "넘겼고,", "two": "나머지", "ep": "에포크"}}, trans="dissolve")

# 19 — (선 그림) 크기를 재는 단위: 넓이? 컴퓨터 대수? → 기가와트 = 쓰는 전기의 양
put(19, [
    dic(0.1, "oa_dc", 540, 400, s=1.7, draw=1.4),
    I("text", 0.4, s="?", x=820, y=300, size=140, font="serif", color=GOLD, enter="fade"),
    label("area", "넓이?", 1350, 230, size=60, color=GRAYT),
    label("pc", "컴퓨터 대수?", 1350, 330, size=60, color=GRAYT),
    dpath("gw", [[[1230, 228], [1470, 228]], [[1160, 328], [1540, 328]]], draw=0.6, width=5, color=REDT),
    dic("gw", "oa_bolt", 1130, 560, s=1.1, draw=0.9),
    word("gw", "기가와트", 1420, 560, size=110, color=LIGHT),
    I("underline", "el", x=1420, y=605, w=420, color=GOLD, width=10),
    label("el", "= 그곳이 쓰는 전기의 양", 1420, 690, size=52, color=LIGHT),
], {"cue": {"area": "넓이나", "pc": "컴퓨터", "gw": "*기가와트*,", "el": "전기의"}}, trans="dissolve")

# 20 — (선 그림) 1GW = 10억 W ≈ 대형 원자로 한 기 (냉각탑이 그려짐)
put(20, [
    word(0.2, "1GW", 560, 380, size=130, color=GOLD),
    label("w", "= 10억 와트", 560, 500, size=60, color=LIGHT),
    dpath("nuc", [[[800, 420], [1130, 420]], [[1100, 400], [1130, 420], [1100, 440]]], draw=0.7, width=5, color=REDT),
    dic("nuc", "oa_s_tower", 1400, 380, s=1.15, draw=1.4),
    word("nuc", "대형 원자로 한 기", 1400, 620, size=64, color=LIGHT),
    label("nuc", "평균 약 1GW · 미 에너지부", 1400, 710, size=44, color=GRAYT, dt=0.3),
], {"cue": {"w": "10억", "nuc": "원자로"}}, trans="dissolve")

# 21 — (실사) 전기는 어디에서? 2026 애빌린 위성이 크게 → 오른쪽에 가스 발전기 · 전력망이 그려짐
put(21, [
    cine(0, 600, 430, 860, 720, img="s2_after", zoom=(1.0, 1.08), feather=0.18, grade=SATG),
    label(0.6, "애빌린 · 2026.10 위성", 600, 800, size=42, color="#bdb6a6"),
    I("text", "q", s="?", x=1110, y=330, size=150, font="serif", color=GOLD, enter="fade"),
    dic("gas", "oa_turbine", 1500, 290, s=1.0, draw=1.0),
    label("gas", "현장 가스 발전기", 1500, 430, size=52, color=LIGHT),
    dic("grid", "oa_pylon", 1500, 560, s=0.8, draw=1.0),
    label("grid", "전력망", 1500, 720, size=52, color=LIGHT),
    src(0, SAT),
], {"cue": {"q": "어디에서", "gas": "가스", "grid": "전력망을"}}, trans="dissolve")

# 22 — (선 그림·지도) 애빌린은 시작일 뿐: +4.5GW (오라클), 새 부지 다섯 곳
put(22, [
    usmap([{"lon": -99.73, "lat": 32.45, "t": 0.6, "label": "애빌린", "dx": -60, "dy": -52, "size": 50, "color": GOLD},
           {"lon": -99.35, "lat": 32.73, "t": "s1", "label": "섀클퍼드", "dx": 115, "dy": -36, "size": 46, "color": STEEL},
           {"lon": -106.8, "lat": 32.35, "t": "s2", "label": "도나애나", "dx": -20, "dy": 58, "size": 46, "color": STEEL},
           {"lon": -96.98, "lat": 30.79, "t": "s3", "label": "밀럼", "dx": 75, "dy": 42, "size": 46, "color": STEEL},
           {"lon": -80.86, "lat": 41.17, "t": "s4", "label": "로즈타운", "dx": 40, "dy": 58, "size": 46, "color": STEEL}],
          labels=[{"s": "중서부 ?", "lon": -92.0, "lat": 44.5, "size": 56, "color": REDT, "t": "s5", "font": "hand"}]),
    label("fall", "2025 가을까지 · 오라클과", 1560, 240, size=46, color=GRAYT),
    num("g45", 4.5, 1560, 360, size=120, color=GOLD, v0=0, roll=1.0, dec=1, pre="+", suf="GW", depth=0),
    word("s1", "새 부지 5곳", 1560, 560, size=76, color=LIGHT, depth=0),
    src(0, "오픈AI 발표 (2025.7.22 · 2025.9.23) · 지도: Natural Earth"),
], {"cue": {"fall": "2025년", "g45": "4.5기가와트를", "s1": "새", "s2": "부지", "s3": "다섯", "s4": "곳을", "s5": "발표했습니다."}},
    trans="dissolve")

# 23 — (선 그림) 칩 회사들과 잇달아: 칩 하나에서 세 갈래가 그려짐
put(23, [
    dic(0.2, "oa_chip", 960, 300, s=1.3, draw=1.0),
    dpath("nv", [[[880, 380], [520, 540]]], draw=0.6, width=3),
    word("nv", "엔비디아", 480, 610, size=70, color=LIGHT),
    label("nv", "10GW 의향서 · 2025.9", 480, 700, size=44, color=GRAYT, dt=0.3),
    dpath("amd", [[[960, 400], [960, 540]]], draw=0.5, width=3),
    word("amd", "AMD", 960, 610, size=70, color=LIGHT),
    label("amd", "6GW · 2025.10", 960, 700, size=44, color=GRAYT, dt=0.3),
    dpath("bc", [[[1040, 380], [1400, 540]]], draw=0.6, width=3),
    word("bc", "브로드컴", 1440, 610, size=70, color=GOLD),
    label("design", "오픈AI가 설계한 칩 · 10GW", 1440, 700, size=44, color=REDT),
    src(0, "오픈AI 발표 (2025.9~10)"),
], {"cue": {"nv": "엔비디아와", "amd": "AMD,", "design": "설계한", "bc": "브로드컴입니다."}}, trans="dissolve")

# 25 — (우주) 약속의 합계: 깊은 우주에 빛나는 핵, 금빛 30GW · 1조 4천억 달러 ≈ 1,868조 원
put(25, [
    space(0, seed=31, drift=5),
    orb(0.2, x=960, y=500, r=120),
    label(0.2, "올트먼이 밝힌 약속의 합계 · 2025.10 말", 960, 110, size=48, color=GRAYT),
    num(0.5, 30, 960, 290, size=180, color=GOLD, v0=0, roll=2.0, suf="GW"),
    word("usd", "1조 4천억 달러", 960, 680, size=80, color=LIGHT),
    label("krw", "≈ 1,868조 원", 960, 775, size=58, color=REDT),
    src(0, "올트먼 X 게시물·라이브 (2025.10.28~29)"),
], {"cue": {"usd": "1조", "krw": "1,868조"}}, trans="black")

# 305 — (선 그림·지도) 경쟁자들도 같은 길: 어두운 지도 위 핀 (메타 하이페리온 · xAI 콜로서스)
_RIV_A = {"lon": -99.73, "lat": 32.45, "label": "오픈AI 애빌린", "dx": -90, "dy": -52, "size": 44, "color": GOLD}
_RIV_H = {"lon": -91.70, "lat": 32.40, "label": "하이페리온", "dx": 40, "dy": 64, "size": 44, "color": STEEL}
_RIV_C = {"lon": -90.05, "lat": 35.15, "label": "콜로서스", "dx": 90, "dy": -40, "size": 44, "color": STEEL}
_RIV_R = {"lon": -86.50, "lat": 41.70, "label": "레이니어", "dx": 20, "dy": -50, "size": 44, "color": STEEL}
_RIV_SRC = "출처: 저커버그 게시물 2025.7.14 · SpaceX S-1 2026.5.20 · 아마존 2025.10.29 · 지도 Natural Earth"
put(305, [
    usmap([{**_RIV_A, "t": 0.3}, {**_RIV_H, "t": "hyp"}, {**_RIV_C, "t": "mem"}]),
    label(0.2, "경쟁자들도 같은 길", 1540, 190, size=50, color=GRAYT),
    word("meta", "메타 · 하이페리온", 1540, 320, size=58, color=LIGHT, depth=0),
    label("five", "루이지애나 · 최대 5GW 계획", 1540, 400, size=44, color=GRAYT),
    word("xai", "xAI · 콜로서스", 1540, 530, size=58, color=LIGHT, depth=0),
    label("onegw", "멤피스 일대 · 약 1GW", 1540, 610, size=44, color=GRAYT),
    src(0, _RIV_SRC),
], {"cue": {"meta": "메타는", "hyp": "루이지애나에", "five": "5기가와트까지", "xai": "xAI는", "mem": "멤피스", "onegw": "1기가와트를"}},
    group="g_rivals", trans="dissolve")

# 310 — 앤트로픽도: 같은 지도에 인디애나 핀 (앞 비트 글은 그대로)
put(310, [
    usmap([{**_RIV_A, "t": -1}, {**_RIV_H, "t": -1}, {**_RIV_C, "t": -1}, {**_RIV_R, "t": "ind"}], t0=-1, **{"in": "none"}),
    label(-1, "경쟁자들도 같은 길", 1540, 190, size=50, color=GRAYT, enter="none"),
    I("text", -1, s="메타 · 하이페리온", x=1540, y=320, size=58, font="serif", color=LIGHT, enter="none", depth=0),
    label(-1, "루이지애나 · 최대 5GW 계획", 1540, 400, size=44, color=GRAYT, enter="none"),
    I("text", -1, s="xAI · 콜로서스", x=1540, y=530, size=58, font="serif", color=LIGHT, enter="none", depth=0),
    label(-1, "멤피스 일대 · 약 1GW", 1540, 610, size=44, color=GRAYT, enter="none"),
    word("amz", "아마존 · 앤트로픽", 1540, 690, size=54, color=GOLD, depth=0),
    label("clu", "인디애나 '레이니어' · 칩 50만 개 가까이", 1540, 752, size=38, color=GRAYT, depth=0),
    src(-1, _RIV_SRC),
], {"cue": {"ind": "인디애나에", "amz": "아마존이", "clu": "클러스터에서"}}, group="g_rivals")

# 31 — (우주·추상) 일부 분석가들의 경계: 엔비디아 ⇄ 오픈AI, 빛 알갱이가 고리를 그리며 돎 (투자 → 칩 구매)
put(31, [
    space(0, seed=37, drift=4, a=0.85),
    label(0.1, "일부 분석가들의 경계", 960, 150, size=48, color=GRAYT),
    word(0, "엔비디아", 470, 450, size=86, color=LIGHT),
    word(0.3, "오픈AI", 1450, 450, size=86, color=LIGHT),
    flow("inv", 700, 380, 1220, 380, n=54, speed=0.42, bend=-0.3),
    label("inv", "투자", 960, 250, size=54, color=GOLD),
    flow("buy", 1220, 520, 700, 520, n=54, speed=0.42, bend=-0.3, color="#9fc0d4"),
    label("buy", "칩 구매", 960, 680, size=54, color="#9fc0d4"),
    label("loop", "순환?", 960, 455, size=70, color=REDT),
], {"cue": {"inv": "투자하고,", "buy": "칩을", "loop": "구조이기"}}, trans="dissolve")

# 303 — (실사) 다른 목소리: 하사비스 · 르쿤 (둥근 얼굴 + 이름) — '크기만으로는?'
put(303, [
    I("img", 0.1, img="no10", x=430, y=360, w=380, h=380, round=True, zoom=[5.0, 5.0], fx=0.266, fy=0.278, enter="fade"),
    word(0.5, "데미스 하사비스", 430, 610, size=54, color=LIGHT),
    label(0.7, "구글 딥마인드 CEO", 430, 690, size=44, color=GRAYT),
    I("img", 0.3, img="lecun", x=1490, y=360, w=380, h=380, round=True, zoom=[4.5, 4.5], fx=0.169, fy=0.388, enter="fade"),
    word("yann", "얀 르쿤", 1490, 610, size=54, color=LIGHT),
    label("yann", "메타를 떠나 AMI 랩스", 1490, 690, size=44, color=GRAYT, dt=0.2),
    word("only", "크기만으로는?", 960, 300, size=84, color=GOLD),
    label("path", "다른 길", 960, 420, size=56, color=LIGHT),
    label("later", "— 6장에서 다시", 960, 520, size=42, color=GRAYT),
    src(0, "Photo: Simon Walker / No 10 Downing Street, CC BY 2.0 · © European Union, 2026 — Nicolas Kovarik, CC BY 4.0"),
], {"cue": {"yann": "메타를", "only": "크기만으로는", "path": "다른", "later": "뒤에서"}, "hero": True}, trans="dissolve")

# 32 — (우주·추상) 왜 크기에 모든 것을? 깊은 우주에서 신경망이 점점 커짐
put(32, [
    space(0, seed=41, drift=5),
    net(0.2, x=960, y=560, w=1100, h=420, layers=(2, 4, 7, 10, 7, 4, 2), grow=2.4, seed=8),
    word(0.1, "왜 크기에 모든 것을", 960, 230, size=96, color=LIGHT),
    I("underline", 1.2, x=960, y=275, w=760, color=GOLD, width=10),
], trans="black")

# 33 — (실사) 올트먼 블로그 '세 가지 관찰': 지능 ≈ 자원의 로그 (같은 문장 상원 증언) — 상원 정지 화면이 크게
put(33, [
    cine("alt", 560, 430, 900, 560, img="st_sen25_altman", zoom=(1.0, 1.08), feather=0.18),
    label("alt", "같은 문장을 상원 증언에도 · 2025.5.8", 560, 760, size=40, color="#bdb6a6", dt=0.5),
    label("yr", "샘 올트먼 블로그 · 2025.2 '세 가지 관찰'", 1440, 180, size=44, color=GRAYT),
    label("sent", "“…roughly equals the log…”", 1440, 270, size=40, color=GRAYT),
    I("text", "intel", s="AI 모델의 지능은", x=1440, y=380, size=60, font="serif", color=LIGHT),
    I("text", "intel", s="학습·실행에 쓴 자원의", x=1440, y=470, size=60, font="serif", color=LIGHT, dt=0.4),
    word("log", "로그와 대략 같다", 1440, 590, size=76, color=GOLD),
    I("underline", "log", dt=0.7, x=1440, y=632, w=560, color=GOLD, width=10),
    src(0, "영상: 미국 상원 상무위원회 (2025.5.8)"),
], {"cue": {"alt": "올트먼이", "yr": "2025년", "sent": "문장에", "intel": "지능은", "log": "로그와"}}, trans="dissolve")

# 34 — (선 그림) 로그 = 계단: 똑똑함 한 칸 = 자원 ×10
put(34, [
    stairs(0, [["지금", "1", 0.2], ["한 칸 위", "×10", "kan"], ["두 칸 위", "×100", 99]], x=760, y=620, sc=1.35, out="end"),
    label("easy", "로그를 쉽게 말하면", 1500, 200, size=48, color=GRAYT, out="end"),
    word("stair", "계단", 1500, 320, size=110, color=LIGHT, out="end"),
    label("smart", "똑똑함 한 칸 =", 1500, 470, size=56, color=LIGHT, out="end"),
    word("ten", "자원 ×10", 1500, 580, size=96, color=GOLD, out="end"),
], {"cue": {"easy": "이렇게", "stair": "바꿀", "smart": "똑똑함을", "kan": "한", "ten": "*10배*로"}}, group="g_stairs", trans="dissolve")

# 35 — (선 그림) 한 칸 더 = 다시 ×10 → 다음 자릿수의 칩과 전기 (선 그림이 그려짐)
put(35, [
    stairs(0, [["지금", "1", 0], ["한 칸 위", "×10", 0], ["두 칸 위", "×100", "again"]], x=760, y=620, sc=1.35, enter="none"),
    label("again", "다시 ×10", 1620, 260, size=60, color=REDT),
    dic("chip", "oa_chip", 1520, 470, s=0.9, draw=0.8),
    dic("chip", "oa_bolt", 1720, 470, s=0.9, draw=0.8, dt=0.2),
    label("chip", "다음 자릿수의 칩과 전기", 1640, 640, size=48, color=LIGHT, dt=0.4),
], {"cue": {"again": "다시", "chip": "칩과"}}, group="g_stairs")

# 36 — (선 그림) 이 셈법의 시작: 2026 → 약 11년 전 2015, 작은 연구소 (선이 거꾸로 그려짐)
put(36, [
    dpath(0, [[[300, 470], [1620, 470]]], draw=1.0, width=3),
    word(0.2, "2026", 1480, 380, size=96, color=LIGHT),
    dpath("yr", [[[1360, 520], [960, 560], [560, 520]], [[590, 500], [560, 520], [590, 545]]], draw=0.9, width=5, color=REDT),
    word("yr", "2015", 440, 380, size=96, color=GOLD),
    label("yr", "약 11년 전", 960, 610, size=50, color=GRAYT, dt=0.4),
    label("vow", "이익에 얽매이지 않겠다며", 960, 690, size=50, color=LIGHT),
    word("lab", "작은 연구소", 960, 790, size=80, color=REDT),
], {"cue": {"yr": "11년", "vow": "이익에", "lab": "작은"}}, trans="dissolve")
