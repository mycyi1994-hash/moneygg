"""엔비디아 편 화면 담당 e — 9장 '부품 200만 개' · 10장 '그런데' · 결말 (k147 ~ k182, 39비트, 모두 새로 그림). 2026-11-11.

안내 = scratchpad/nvidia/brief_vis.md · 비트 목록 = scratchpad/nvidia/vis_e.md · 맞춤 조각 = web/scenes/paper_noir_nve.js (nxnve_…).
공통 조각은 _oa_nx.py(space·cine·trace·flow·dpath…) · 오픈AI 편 조각은 이름 그대로 부름 (nxh2_paper 문서 조판 · nxg3_coins 금화 · nxg5_dial 눈금판).
사실·숫자·날짜·인용은 자막 · 화면 메모 · 사실표(scratchpad/nvidia/facts.csv)와 같게. 문서는 실제 문장만 직접 조판(nxh2_paper).
민감: k157 이사회 성명은 성명 원문 문장만, 사람 사진·추측 그림 없이 정지에 가깝게.

흐름 (바탕을 돌림: 우주 · 청사진 · 분필 칠판 · 실사 · 인화 문서)
  9장  147 장 표지 → GF110 다이 사진에서 물러나 기판·랙·줄지은 랙·공장 한 채 · 148 칩 여섯 → 시스템 윤곽 → 양산 줄
       149 서밋 랙 사진이 분필 선으로 · 랙 칸이 차곡차곡(72 · 36) · 150 젠슨(대만) → 부품 점이 랙으로 → 대만 협력사 150
       151 가격표 1/10 · GPU 4 → 1 · 클라우드 셋에 불 · 156 포물선 · 157 이사회 성명(인화 문서) · 158 왕관 칩과 다가오는 빛
  10장 159 '그런데' → 2006 시간 띠가 두 갈래 · 160 갈림길 + 논문 'hard to improve on free' · 161 하루 3분 → 데이터센터 ×2
       162 TPU v4 사진 + 15개월 · 208 같은 동전 → ×10 목표 · 163·164 논문 첫 쪽 + 15~30배 막대 → '학습' 빈 막대
       165 만능 열쇠 ↔ 꼭 맞는 열쇠 · 166 세대 계단 → 8t·8i · 9,600 점 · 167 앤트로픽 양쪽 · 168 하루 종가 · 게시물 카드
       170·196 할라피뇨 칩 → 속도계 · 171 상자에 칩 넷 · 172 10-Q 문장 · 173 클라우드가 판 하나로 · 211 설치 안내서 → 약관
       174 왕관의 보석 → 개발자 점 → 10-K 문장 → 엔지니어 줄 · 175 구글 클라우드: TPU 사진 ↔ 베라 루빈 랙
       152 두 건물 사이 열쇠·사람 · 153 10-K 주석 + 금화 13 · 4 · 154 칩 단면(SRAM) · 212 3장 화가들 → 그록 쪽이 작업실로
       176 NVLink Fusion 판 · 177 두 열쇠가 판 위로 · 178 판과 손
  결말 213 첫 장면 회수(담당 a 의 1952 착공 사진 → 같은 터 NAIP 항공사진) 위로 칩 윤곽 + 8-K · 214 젠슨 + 인용 · 215 식당 → 칩 → CUDA → 공장 터 → 가게
       180 조이스틱 + 'toys' · 182 장난감 실루엣, 하나에 희미한 빛 (열린 질문)
"""
from ._kit import I
from ._oa import V, num
from ._oa_nx import cine, const, dicon, dpath, flow, qmark, space, trace
from ._oa_vis_mj import label, prt, src, word

LIGHT, GOLDT, REDT, GRAYT = "#f3efe6", "#e8c75a", "#d0655b", "#a7a296"
CAP = "#bdb6a6"
TEALT = "#a9cde2"
DIE = "Photo: Fritzchens Fritz (GF110 칩 다이), CC0"
SUMMIT = "Photo: Carlos Jones / ORNL, CC BY 2.0"
JH23 = "Photo: 總統府 (Office of the President, Taiwan), CC BY 2.0"
TPU = "Photo: Norman P. Jouppi 외 (arXiv 2304.01433), CC BY 4.0"
WH = "Official White House Photo by Joyce N. Boghosian (퍼블릭 도메인)"
TPU17 = "논문: Jouppi 외, 'In-Datacenter Performance Analysis of a Tensor Processing Unit' (arXiv 1704.04760)"

VIS = {}


def put(k, items, kw=None, **vk):
    VIS[k] = {"vis": V(items, **vk), "kw": kw or {}}


def N(kind, t=0, **kw):
    """이 구간 맞춤 조각 (paper_noir_nve.js 의 nxnve_<kind>)."""
    return I(f"nxnve_{kind}", t, **{"in": "none", **kw})


def G(typ, t=0, **kw):
    """다른 편 조각을 이름 그대로 (nxh2_paper 등). JS 는 고치지 않음."""
    return I(typ, t, **{"in": "none", **kw})


def sans(t, s, x, y, size=44, color=LIGHT, **kw):
    """고딕 글 (영어 원문 한 구절)."""
    return I("text", t, s=s, x=x, y=y, size=size, font="sans", color=color, weight=600, enter="fade", **kw)


def paper(t, x, y, w, h, **kw):
    """직접 조판한 문서 한 쪽 (인화지)."""
    return G("nxh2_paper", t, x=x, y=y, w=w, h=h, **kw)


# ===================================================================================== 9장 · 부품 200만 개
# 147 — 장 표지 → CUDA 20주년 쪽지 → GF110 다이 사진에서 물러나 기판 → 랙 → 줄지은 랙 → 공장 한 채 (불이 켜짐)
put(147, [
    space(0, seed=147, drift=3, a=0.7, n=300),
    label(0.1, "9장", 960, 300, size=60, color=GRAYT, out="cuda", odur=0.35),
    word(0.25, "부품 200만 개", 960, 460, size=130, color=LIGHT, out="cuda", odur=0.35),
    N("zoom", "cuda", x=960, y=380, img="h2_die", a="nv", b="grew", lite="fac", u0=480, u1=7.2, fin=0.9, dt=0.35),
    label("cuda", "CUDA Toolkit 13.5.0 · 2026.11", 960, 95, size=44, color=GOLDT, dt=0.5, out="nv", odur=0.6),
    word("y20", "공개 20주년", 960, 790, size=80, color=LIGHT, out="nv", odur=0.6),
    label("chip", "칩 한 장", 960, 830, size=56, color=GOLDT, out="fac", odur=0.4),
    word("fac", "공장 한 채", 960, 835, size=84, color=GOLDT, dt=0.3),
    src("cuda", DIE, out="nv"),
], {"cue": {"cuda": "CUDA는", "y20": "20주년을", "nv": "엔비디아가", "chip": "칩", "fac": "공장", "grew": "커졌습니다."}}, trans="black")

# 148 — 칩 여섯 가지가 날아와 시스템(랙) 윤곽 안으로 → 양산: 같은 랙이 컨베이어를 따라 줄지어 나옴 (청사진)
put(148, [
    word(0.2, "베라 루빈", 960, 105, size=100, color=LIGHT, out="may", odur=0.5),
    N("rubin", 0, x=960, y=460, gather="six", line="may", rw=270, rh=480, R=560),
    label("six", "2026.1 · 새 칩 여섯 가지로 설계 공개", 960, 195, size=42, color=CAP, dt=0.4, out="may", odur=0.4),
    word("may", "본격 양산", 1210, 120, size=84, color=GOLDT, dt=0.3),
    label("may", "2026.5.31", 1210, 205, size=44, color=CAP, dt=0.6),
    label("may", "베라 루빈", 480, 120, size=48, color=LIGHT, dt=1.0),
], {"cue": {"vr": "베라", "six": "여섯", "may": "5월", "mass": "양산에"}}, bg="blueprint", trans="dissolve")

# 149 — 서밋 서버실 사진이 분필 선 그림으로(랙의 예) · 오른쪽 분필 랙의 칸이 아래부터 차곡차곡: GPU 72 · CPU 36
put(149, [
    trace(0, 560, 430, 820, 640, img="nve_summit", at="rack", dur=1.6, zoom=(1.0, 1.06), fx=0.45, fy=0.5),
    label(0.4, "오크리지 서밋 슈퍼컴퓨터 (2018년 사진)", 560, 810, size=36, color=CAP),
    N("rack", 0, x=1260, y=420, rw=330, rh=620, fill="g72", dur=3.6, count=True, draw=0.9),
    word("rack", "랙", 560, 120, size=110, color=GOLDT),
    label("rack", "서버를 꽂는 커다란 선반", 560, 215, size=46, color=LIGHT, dt=0.4),
    src(0, SUMMIT),
], {"cue": {"g72": "72개와", "srv": "서버를", "rack": "랙"}, "hook_cue": "g72"}, bg="chalk", trans="dissolve")

# 150 — 젠슨(대만 사진) → 부품 점 수많은 것이 랙 하나로 빨려 듦 → 대만 지도에 협력사 빛 점 150 → 공급망 ×2
put(150, [
    space(0, seed=150, drift=2, a=0.55, n=260),
    label("jh", "젠슨 황", 500, 330, size=60, color=LIGHT, out="parts", odur=0.5),
    N("rack", 0.2, x=500, y=520, rw=150, rh=260, n=10, fill=0.0, dur=0.6, draw=0.8, out="parts", odur=0.5),
    label(0.3, "2026.5 · 타이베이 컴퓨텍스", 1330, 150, size=44, color=GRAYT, out="part2", odur=0.5),
    label(0.8, "“almost 2 million parts”", 1330, 250, size=48, color=LIGHT, out="part2", odur=0.5),
    N("swarm", "parts", x=500, y=430, go=0.2, dur=3.0, rw=190, rh=330, W=1600, H=860),
    word("parts", "거의 200만 개", 500, 160, size=80, color=GOLDT, dt=0.8),
    label("parts", "부품", 500, 700, size=50, color=LIGHT, dt=1.4),
    label("parts", "베라 루빈 시스템 하나", 500, 760, size=40, color=CAP, dt=1.6),
    N("taiwan", "part2", x=1330, y=480, kx=175, draw=1.3, pins=0.9, dur=2.6),
    word("part2", "협력사 150곳", 1330, 105, size=72, color=GOLDT, dt=0.6),
    label("sup", "공급망 ×2 (직전 세대 대비)", 960, 840, size=44, color=LIGHT),
], {"cue": {"jh": "젠슨은", "parts": "부품이", "part2": "협력사가", "sup": "공급망은"}}, trans="dissolve")

# 151 — 가격표가 10분의 1로 · GPU 넷 중 셋이 빠짐 (회사 주장) → 클라우드 셋(코어위브 · 애저 · 오라클)의 랙에 불
put(151, [
    N("tag", 0, x=760, y=380, cut="tenth", few=99, gx=0, gy=340, tw=600, th=330, label="추론 비용"),
    word("tenth", "최대 1/10", 1450, 330, size=96, color=GOLDT, dt=0.5),
    label(0.4, "블랙웰 대비", 1450, 450, size=44, color=GRAYT),
    label("claim", "(회사 주장)", 1450, 520, size=40, color=LIGHT),
], {"cue": {"tenth": "10분의", "claim": "주장합니다."}}, bg="blueprint", trans="dissolve")

# 156 — 포물선이 위로 휘어 솟는 빛 · 인용 (델 테크놀로지스 월드 2026.5.18)
put(156, [
    space(0, seed=156, drift=4, a=0.8),
    N("parab", 0, x=900, y=480, w=1000, h=480, draw=0.5, dur=5.5),
    label(0.3, "젠슨 황 · 델 테크놀로지스 월드 2026.5.18", 960, 80, size=42, color=GRAYT),
    label("use", "“the era of useful AI”", 520, 190, size=46, color=LIGHT),
    word("para", "포물선", 1520, 240, size=110, color=GOLDT, dt=1.6),
    label("para", "“demand is going parabolic, utterly parabolic”", 960, 820, size=40, color=LIGHT, dt=0.6),
], {"cue": {"use": "쓸모", "dem": "수요가", "para": "포물선을"}}, trans="dissolve")

# 157 — 이사회 성명 (2026.11.8): 성명 원문 문장만 인화 문서로, 차분한 정지에 가깝게 (사람 사진·추측 그림 없음)
put(157, [
    paper(0.2, 960, 420, 1240, 800, kind="web", site="NVIDIA NEWSROOM", title=["Statement From NVIDIA Board of Directors"], ts=46,
          date="November 8, 2026", bs=31, fin=1.0,
          body=["The NVIDIA Board is initiating an independent investigation in light",
                "of recent reporting that founder and CEO Jensen Huang has been",
                "the target of a foreign intelligence effort.",
                "",
                "While the Board has no reason to believe that either national",
                "security or NVIDIA secrets were compromised, the Board's",
                "inquiry will examine all available information."],
          hl=[["b0", "ind", "gold", "initiating an independent investigation"], ["b4", "why", "gold", "no reason to believe"],
              ["b5", "why", "gold", "security or NVIDIA secrets were compromised"]]),
    src(0.2, "엔비디아 이사회 성명 원문 (2026.11.8) · 조사는 진행 중"),
], {"cue": {"d8": "8일,", "ind": "독립", "why": "이유는"}}, trans="black", drift=0.01)

# 158 — Q10: 어둠 속 왕관 모양의 칩 하나, 주위로 작은 빛들이 다가옴
put(158, [
    space(0, seed=158, drift=2, a=0.6, n=260),
    N("crown", 0, x=960, y=520, side=250, near="throne", n=16, fin=1.2),
    word("throne", "왕좌는", 960, 140, size=96, color=LIGHT),
    label("fut", "앞으로도?", 960, 235, size=54, color=GOLDT, dt=0.3),
], {"cue": {"throne": "왕좌는", "fut": "앞으로도"}}, trans="dissolve")

# 223 — (우주) 별 셋이 차례로 켜지며 이어짐: '베라 루빈'(지금) → '파인먼'(다음 큰 설계) → 'CPU 로자' · '프랭클린'에 오른쪽 DNA 이중나선이 분필로 그려짐 (출시 연도 없음)
_HELIX = [[[1420.0, 230], [1471.4, 243], [1516.6, 256], [1550.1, 269], [1567.8, 282], [1567.6, 295], [1549.5, 308], [1515.7, 321], [1470.2, 334], [1418.7, 347], [1367.4, 360], [1322.4, 373], [1289.3, 386], [1272.0, 399], [1272.6, 412], [1291.2, 425], [1325.3, 438], [1370.9, 451], [1422.5, 464], [1473.8, 477], [1518.5, 490], [1551.4, 503], [1568.2, 516], [1567.1, 529], [1548.2, 542], [1513.7, 555], [1467.9, 568], [1416.2, 581], [1365.0, 594], [1320.5, 607], [1288.0, 620], [1271.6, 633], [1273.1, 646], [1292.5, 659], [1327.3, 672], [1373.3, 685], [1425.0, 698], [1476.1, 711]], [[1420.0, 230], [1368.6, 243], [1323.4, 256], [1289.9, 269], [1272.2, 282], [1272.4, 295], [1290.5, 308], [1324.3, 321], [1369.8, 334], [1421.3, 347], [1472.6, 360], [1517.6, 373], [1550.7, 386], [1568.0, 399], [1567.4, 412], [1548.8, 425], [1514.7, 438], [1469.1, 451], [1417.5, 464], [1366.2, 477], [1321.5, 490], [1288.6, 503], [1271.8, 516], [1272.9, 529], [1291.8, 542], [1326.3, 555], [1372.1, 568], [1423.8, 581], [1475.0, 594], [1519.5, 607], [1552.0, 620], [1568.4, 633], [1566.9, 646], [1547.5, 659], [1512.7, 672], [1466.7, 685], [1415.0, 698], [1363.9, 711]]]
_RUNGS = [[[1516.6, 256], [1323.4, 256]], [[1549.5, 308], [1290.5, 308]], [[1367.4, 360], [1472.6, 360]], [[1272.6, 412], [1567.4, 412]], [[1422.5, 464], [1417.5, 464]], [[1568.2, 516], [1271.8, 516]], [[1467.9, 568], [1372.1, 568]], [[1288.0, 620], [1552.0, 620]], [[1327.3, 672], [1512.7, 672]]]
put(223, [
    space(0, seed=223, drift=3, a=0.8, n=300),
    G("nx_orb", 0.2, x=330, y=470, r=46),
    label(0.4, "베라 루빈 · 지금", 330, 590, size=46, color=LIGHT),
    dpath("fey", [[[390, 470], [640, 380]]], draw=0.6, width=3, color=GOLDT),
    G("nx_orb", "fey", x=700, y=360, r=56),
    word("fey", "파인먼", 700, 230, size=84, color=GOLDT, dt=0.3),
    label("fey", "다음 큰 설계", 700, 480, size=42, color=LIGHT, dt=0.4),
    dpath("rosa", [[[760, 380], [960, 560]]], draw=0.6, width=3, color=GOLDT),
    G("nx_orb", "rosa", x=1000, y=590, r=44),
    label("rosa", "새 CPU ‘로자’", 1000, 700, size=48, color=GOLDT, dt=0.3),
    dpath("ros", _HELIX, draw=2.0, width=4, color="#efe8d8"),
    dpath("ros", _RUNGS, draw=2.0, width=2, color=GOLDT, dt=0.4),
    label("ros", "로절린드 프랭클린", 1420, 790, size=46, color=LIGHT, dt=0.6),
    label("dna", "DNA 구조를 밝히는 데 이바지한 과학자", 1420, 190, size=40, color=GRAYT),
    src(0, "엔비디아 블로그 GTC 2026 소식 (2026.3.16) · 출시 시기는 밝히지 않음"),
], {"cue": {"fey": "파인먼,", "rosa": "로자", "dna": "DNA", "ros": "로절린드"}, "hook_cue": "fey"}, trans="dissolve")

# ===================================================================================== 10장 · 그런데 (반전, 약 82%)
# 159 — 장 표지 '그런데' → 시간 띠가 2006 에서 두 갈래: 위 CUDA(금빛) · 아래 구글(청록) + 물음표
put(159, [
    space(0, seed=159, drift=2, a=0.7, n=300),
    label(0.1, "10장", 960, 105, size=56, color=GRAYT, out="ggl", odur=0.6),
    word(0.15, "그런데", 960, 290, size=150, color=LIGHT, out="ggl", odur=0.6),
    N("branch", "nv", x=760, y=560, x0=-620, line=0.2, split="ggl", L=720, dy=220),
    label("y06", "2006", 760, 650, size=60, color=LIGHT),
    word("cuda", "CUDA", 1650, 360, size=76, color=GOLDT, dt=0.3),
    label("cuda", "엔비디아", 1650, 435, size=42, color=CAP, dt=0.6),
    word("ggl", "구글", 1640, 800, size=76, color=TEALT, dt=1.2),
    label("q", "다른 질문", 1360, 840, size=44, color=LIGHT),
    const("q", 1790, 700, qmark(0.5), draw=1.2),
], {"cue": {"nv": "엔비디아가", "cuda": "CUDA를", "y06": "2006년,", "ggl": "구글에서는", "q": "질문을"}, "hook_cue": "nv"}, trans="black")

# 160 — 갈림길 표지판 'GPU' · '전용 칩' 앞에서 멈칫하는 빛 · 논문 문장 'it's hard to improve on free' → 미룸
put(160, [
    N("fork", 0, x=600, y=470, come=0.5, wait="defer", la="GPU", lb="전용 칩"),
    paper("gpu", 1370, 400, 860, 560, kind="web", site="Jouppi 외 · TPU 논문 (2017) · 2. TPU Origin", title=[], bs=31, fin=0.8,
          body=["Starting as early as 2006, we discussed",
                "deploying GPUs, FPGAs, or custom ASICs",
                "in our datacenters. … could be done",
                "virtually for free using the excess capacity",
                "of our large datacenters, and it’s hard",
                "to improve on free."],
          hl=[["b0", "gpu", "gold", "Starting as early as 2006"], ["b3", "free", "gold", "for free using the excess capacity"], ["b4", "hard", "red", "it’s hard"], ["b5", "hard", "red", "to improve on free."]]),
    label("free", "남는 용량 = 공짜나 다름없음", 1370, 760, size=44, color=GOLDT),
    label("defer", "그래서 미룸", 600, 830, size=48, color=REDT),
    src("gpu", TPU17),
], {"cue": {"gpu": "GPU를", "own": "직접", "free": "공짜나", "hard": "이기기", "defer": "미뤘습니다."}}, bg="chalk", trans="dissolve")

# 161 — 2013년 추산: 휴대폰 음성 검색 '하루 3분' → 수많은 사람 → 데이터센터가 옆에 한 채 더 (×2)
put(161, [
    label(0.2, "2013년의 추산", 960, 85, size=46, color=GRAYT),
    N("voice", 0, x=960, y=480, talk="voice", many="ppl", dbl="two", px=-520, bx=420),
    word("min", "하루 3분", 440, 250, size=76, color=GOLDT),
    label("voice", "음성 검색", 440, 820, size=46, color=LIGHT),
    label("dc", "구글 데이터센터", 1380, 790, size=44, color=LIGHT),
    word("two", "×2", 1700, 300, size=120, color=GOLDT, dt=0.9),
], {"cue": {"y13": "2013년", "ppl": "사람들이", "min": "3분씩만", "voice": "음성", "dc": "데이터센터를", "two": "두"}, "hook_cue": "min"}, bg="blueprint", trans="dissolve")

# 162 — TPU v4 기판 사진(CC BY 4.0) 인화 + 'TPU' + 15칸 달력 띠: 설계부터 배치까지 15개월
put(162, [
    cine(0, 620, 430, 980, 720, img="nve_tpu_v4", zoom=(1.32, 1.42), fx=0.47, fy=0.5, feather=0.14, fin=0.8, leak=False,
         grade="saturate(0.85) brightness(0.72) contrast(1.18)"),
    label(0.6, "TPU v4 (4세대) 기판 사진", 620, 820, size=38, color=CAP),
    word("tpu", "TPU", 1450, 250, size=170, color=GOLDT),
    label("tpu", "Tensor Processing Unit", 1450, 335, size=40, color=GRAYT, dt=0.5),
    label("m15", "설계 → 검증 → 제작 → 배치", 1450, 470, size=40, color=LIGHT),
    N("months", "m15", x=1450, y=570, n=15, cw=38, ch=58, at=0.2, dur=1.8),
    word("m15", "15개월", 1450, 720, size=88, color=GOLDT, dt=1.6),
    src(0, TPU),
], {"cue": {"tpu": "TPU를", "m15": "15개월"}}, trans="dissolve")

# 208 — 같은 동전 한 닢 → GPU 막대 · 점선 목표 막대가 10배로 솟음 · 논문 문장
put(208, [
    N("cost", 0, x=900, y=440, coin=0.3, goal="ten", u=52, bx=[120, 420], base=330),
    label("same", "같은 돈", 470, 730, size=50, color=GOLDT),
    label(1.0, "GPU", 1020, 830, size=44, color=LIGHT),
    label("ten", "목표", 1320, 830, size=44, color=GOLDT),
    word("ten", "×10", 1530, 260, size=110, color=GOLDT, dt=1.4),
    label("goal", "“improve cost-performance by 10X over GPUs”", 960, 80, size=40, color=LIGHT),
    label("goal", "Jouppi 외 · TPU 논문 (2017)", 960, 140, size=34, color=GRAYT, dt=0.4),
], {"cue": {"goal": "목표는", "same": "같은", "ten": "10배"}}, bg="chalk", trans="dissolve")

# 163·164 — (한 장면) 2017 논문 첫 쪽(주피 형광 · 15X-30X) + 막대 1 ↔ 15~30 → 164: 비교 대상 K80 · 추론만 · '학습' 빈 막대
put(163, [
    paper(0.2, 470, 420, 700, 830, kind="arxiv", stamp="arXiv:1704.04760 [cs.AR] · Apr 2017", fin=0.8,
          title=["In-Datacenter Performance Analysis", "of a Tensor Processing Unit"], ts=31,
          authors=["Norman P. Jouppi, Cliff Young, Nishant Patil,", "David Patterson, … and Doe Hyun Yoon"], asz=21, aff="Google, Inc., Mountain View, CA USA",
          abs=["… We compare the TPU to a server-class Intel Haswell CPU",
               "and an Nvidia K80 GPU, which are contemporaries deployed",
               "in the same datacenters. … the TPU is on average about",
               "15X - 30X faster than its contemporary GPU or CPU, …"], bs=19, bars=12,
          hl=[["a0", "jou", "gold", "Norman P. Jouppi"], ["x3", "avg", "gold", "15X - 30X faster"]]),
    label("jou", "노먼 주피 연구팀 · 구글", 1290, 85, size=46, color=LIGHT),
    G("nx_draw", "y15", icon="oa_chip", x=1210, y=360, s=0.55, draw=0.9, out="avg", odur=0.5),
    label("y15", "2015년 데이터센터에 들인 칩", 1210, 500, size=42, color=LIGHT, dt=0.4, out="avg", odur=0.5),
    N("bars", "y15", x=1290, y=620, H=420, grow="avg", bw=110, la="CPU·GPU", lb="TPU"),
    word("avg", "15~30배", 1640, 290, size=78, color=GOLDT, dt=1.4),
    label("avg", "추론 속도 · 2017 논문", 1290, 740, size=40, color=CAP, dt=0.6),
    src(0.2, TPU17),
], {"cue": {"y17": "2017년", "jou": "노먼", "y15": "2015년에", "avg": "평균"}, "hero": True}, trans="dissolve")

# 220 — (어두운 판) 칩 틀 속 회색 장치들 → '덜어'에 하나씩 빠져나가고 → '곱셈하는'에 빈자리를 금빛 곱셈 칸이 채움 → 오른쪽 원문 한 구절 'Minimalism'
put(220, [
    space(0, seed=220, drift=2, a=0.4, n=200),
    label(0.3, "논문이 꼽은 비결", 720, 110, size=46, color=GRAYT),
    N("minimal", 0, x=720, y=480, w=760, h=520, cut="cut", fill="fill"),
    label("cut", "캐시 · 분기 예측 · 순서 바꿔 실행 …", 720, 800, size=40, color=GRAYT, out="fill", odur=0.5),
    label("fill", "곱셈하는 칸을 잔뜩", 720, 800, size=44, color=GOLDT, dt=0.3),
    label("small", "작고 전기를 적게", 1500, 230, size=50, color=LIGHT),
    sans("quote", "“Minimalism is a virtue", 1500, 400, size=46, color=LIGHT),
    sans("quote", "of domain-specific processors.”", 1500, 455, size=40, color=GRAYT, dt=0.2),
    I("underline", "quote", x=1500, y=425, w=330, color=GOLDT, width=6),
    word("quote", "단순함", 1500, 600, size=110, color=GOLDT, dt=0.5),
    label("quote", "= 전용 칩의 미덕", 1500, 700, size=48, color=LIGHT, dt=0.8),
    src(0, TPU17),
], {"cue": {"cut": "덜어", "fill": "곱셈하는", "small": "작고", "quote": "단순함이"}, "hook_cue": "quote"}, trans="dissolve")

# 221 — 바둑판 곱셈 칸(물결 계산): 왼쪽 메모리 상자에서 가는 관으로 숫자가 들어옴 → '읽은'에 숫자가 왼쪽·위에서 들어와 → '물결처럼'에 대각선 물결이 칸을 지나감
put(221, [
    label("mem", "메모리에서 읽기", 400, 230, size=46, color="#9fc7d8", out="end", odur=0.3),
    label("pow", "계산보다 전기가 더 듦", 400, 720, size=44, color=REDT, out="end", odur=0.3),
    {**N("systolic", 0, x=1060, y=470, cols=10, rows=8, cs=58, wave="wave", mem=True, pipe=4), "out": "end"},
    label("read", "한 번 읽은 숫자를", 1060, 110, size=46, color=LIGHT, out="end", odur=0.3),
    word("wave", "칸에서 칸으로", 1060, 790, size=72, color=GOLDT, out="end", odur=0.3),
    src(0, TPU17 + " · 그림 4 다시 그림"),
], {"cue": {"mem": "메모리에서", "pow": "전기가", "read": "읽은", "wave": "물결처럼"}, "hook_cue": "wave"}, trans="dissolve")

# 225 — (같은 바둑판, cut 으로 이어짐) '달았다면'에 관이 굵어지고 물결이 세 배로 잦고 밝아짐 → '×3 (논문 추산)' → '느리면'에 '전용 칩도 메모리가 느리면'
put(225, [
    N("systolic", 0, x=1060, y=470, cols=10, rows=8, cs=58, wave=-5, mem=True, pipe=4, boost="boost", pre=True),
    label(0.2, "논문의 추산", 400, 230, size=46, color=GRAYT),
    label("boost", "더 빠른 메모리 (GPU의 GDDR5)", 400, 720, size=42, color="#9fc7d8"),
    word("x3", "×3", 1060, 110, size=110, color=GOLDT),
    label("x3", "성능", 1230, 125, size=46, color=LIGHT, dt=0.3),
    label("lim", "전용 칩도 메모리가 느리면 제 힘을 못 냄", 1060, 790, size=44, color=LIGHT),
    src(0, TPU17),
], {"cue": {"boost": "달았다면", "x3": "세", "lim": "느리면"}, "hook_cue": "x3"}, trans="cut")

put(164, [
    paper(0, 470, 420, 700, 830, kind="arxiv", stamp="arXiv:1704.04760 [cs.AR] · Apr 2017", fin=0.6,
          title=["In-Datacenter Performance Analysis", "of a Tensor Processing Unit"], ts=31,
          authors=["Norman P. Jouppi, Cliff Young, Nishant Patil,", "David Patterson, … and Doe Hyun Yoon"], asz=21, aff="Google, Inc., Mountain View, CA USA",
          abs=["… We compare the TPU to a server-class Intel Haswell CPU",
               "and an Nvidia K80 GPU, which are contemporaries deployed",
               "in the same datacenters. … (and bought off-the-shelf",
               "GPUs for training) …"], bs=19, bars=12,
          hl=[["x1", "then", "red", "an Nvidia K80 GPU"], ["x3", "buy", "gold", "GPUs for training"]]),
    N("bars", 0, x=1290, y=620, H=420, grow=0.1, ghost="lrn", bw=110, la="CPU·GPU", lb="TPU", lc="학습"),
    label("then", "비교 대상: 그때(2015)의 K80 GPU", 1290, 810, size=44, color=REDT),
    label("inf", "추론만 견줌", 1140, 420, size=46, color=REDT, dt=0.3),
    label("buy", "학습은 시중의 GPU로", 1290, 120, size=50, color=GOLDT),
    src(0, TPU17),
], {"cue": {"then": "그때의", "lrn": "학습이", "inf": "추론이었습니다.", "buy": "사서"}, "hook_cue": "then"}, trans="dissolve")

# 165 — 두 셈법: 왼쪽 만능 열쇠 꾸러미(엔비디아) ↔ 오른쪽 자물쇠에 꼭 맞는 열쇠 하나(구글)
put(165, [
    dpath(0, [[[960, 150], [960, 800]]], draw=0.8, width=2, color="#6f6c66"),
    N("keys", 0, x=960, y=480, fit="fit", lx=-480, rx=480),
    word("nv", "엔비디아", 480, 120, size=80, color=LIGHT),
    label("any", "어떤 계산이든 · 누구에게나", 480, 790, size=44, color=LIGHT),
    word("ggl", "구글", 1440, 120, size=80, color=GOLDT),
    label("fit", "자기 계산에 꼭 맞게", 1440, 790, size=44, color=GOLDT),
    label("own", "처음엔 자기 데이터센터만", 1440, 845, size=40, color=LIGHT),
], {"cue": {"two": "셈법은", "nv": "엔비디아는", "any": "어떤", "ggl": "구글은", "fit": "꼭", "own": "처음엔"}}, bg="chalk", trans="dissolve")

# 166 — TPU 세대 계단 1 → 8, 마지막 칸이 '8t 학습 · 8i 추론' 두 갈래 → 학습용 한 묶음 9,600 점 (청사진)
# 230 — (칠판, 165 와 같은 열쇠) 왼쪽 만능 열쇠 아래 '새 계산도 곧바로' · 오른쪽 꼭 맞는 열쇠 아래 '정해 둔 계산을 싸고 빠르게' → '얻고'에 가운데 저울 표시
put(230, [
    dpath(0, [[[960, 150], [960, 640]]], draw=0.01, width=2, color="#6f6c66"),
    N("keys", 0, x=960, y=440, pre=True, lx=-480, rx=480),
    label(0.2, "만능 칩", 480, 110, size=56, color=LIGHT),
    label(0.2, "전용 칩", 1440, 110, size=56, color=GOLDT),
    label("new", "새로운 계산도 곧바로", 480, 760, size=48, color=LIGHT),
    label("fix", "정해 둔 계산을 더 싸고 빠르게", 1440, 760, size=48, color=GOLDT),
    word("gain", "얻는 것 · 내주는 것", 960, 860, size=64, color=LIGHT),
], {"cue": {"new": "새로운", "fix": "정해", "gain": "얻고"}}, bg="chalk", trans="dissolve")

put(166, [
    N("steps", 0, x=520, y=700, sw=86, sh=56, draw=2.0, split="split", pod="pod", px=820, gp=4.6),
    word("eight", "8세대", 520, 140, size=90, color=GOLDT),
    word(0.3, "TPU", 1340, 470, size=170, color=TEALT, out="pod", odur=0.5),
    label(0.8, "구글의 전용 칩", 1340, 570, size=46, color=LIGHT, out="pod", odur=0.5),
    label("split", "TPU 8t 학습 · TPU 8i 추론", 520, 830, size=44, color=LIGHT),
    label("y26", "2026.4 · 구글 발표", 1340, 120, size=42, color=GRAYT, out="eff", odur=0.4),
    label("eff", "전력 효율 최대 2배 (앞 세대 대비)", 1340, 120, size=42, color=GOLDT),
    word("pod", "칩 9,600개", 1340, 250, size=84, color=GOLDT, dt=0.3),
    label("pod", "학습용 한 묶음 (슈퍼팟)", 1340, 770, size=42, color=LIGHT, dt=0.6),
    src("y26", "자료: 구글 블로그 '8세대 TPU' (2026.4)"),
], {"cue": {"eight": "여덟", "y26": "2026년", "split": "학습용과", "pod": "9,600개가", "eff": "전력"}, "hook_cue": "eight"}, bg="blueprint", trans="dissolve")

# 167 — 앤트로픽 이름표에서 양쪽으로: 왼쪽 구글 TPU(사진) · 오른쪽 엔비디아 시스템(랙)
put(167, [
    space(0, seed=167, drift=3, a=0.6, n=260),
    word(0.3, "앤트로픽", 960, 250, size=96, color=LIGHT),
    G("nx_orb", 0.3, x=960, y=470, r=70),
    flow("tpu", 880, 470, 640, 470, n=46, speed=0.4, bend=0.12, color="#7fb3c8"),
    cine("tpu", 420, 470, 440, 330, img="nve_tpu_v4", zoom=(1.3, 1.36), fx=0.47, feather=0.14, fin=0.8, leak=False, grade="saturate(0.85) brightness(0.72) contrast(1.18)"),
    label("tpu", "구글 TPU", 420, 250, size=50, color=TEALT, dt=0.4),
    label("mil", "최대 100만 개", 420, 700, size=42, color=LIGHT),
    label("mil", "2025.10 · 보도", 420, 755, size=34, color=GRAYT, dt=0.3),
    label("more", "여러 GW 추가 (2026.4.6)", 420, 815, size=40, color=LIGHT),
    flow("nvs", 1040, 470, 1300, 470, n=46, speed=0.4, bend=-0.12),
    N("rack", "nvs", x=1500, y=470, rw=170, rh=280, n=10, fill=0.3, dur=1.0, draw=0.6),
    label("nvs", "엔비디아 시스템", 1500, 250, size=50, color=GOLDT, dt=0.4),
    label("gw", "최대 1GW", 1500, 700, size=42, color=LIGHT),
    label("inv", "투자 최대 100억 달러", 1500, 755, size=40, color=LIGHT),
    label("inv", "2025.11.18", 1500, 815, size=34, color=GRAYT, dt=0.3),
    src("tpu", TPU),
], {"cue": {"tpu": "TPU를", "rep": "보도에", "mil": "100만", "more": "늘렸습니다.", "nvs": "시스템도", "gw": "1기가와트까지", "inv": "투자받기로"}}, trans="dissolve")

# 168 — 하루 종가 꺾은선(나스닥 공식 시세, 2025.11) · 11.25 붉은 하루 −2.59% · 보도 쪽지 · 게시물 모양 카드(글만, 보도 인용)
_CL = [206.88, 198.69, 195.21, 188.08, 188.15, 199.05, 193.16, 193.8, 186.86, 190.17, 186.6, 181.36, 186.52, 180.64, 178.88, 182.55,
       177.82, 180.26, 177.0, 179.92, 181.46, 179.59]           # 2025.11.3 ~ 12.3 종가 (분할 반영), 16번 = 11.25
put(168, [
    label(0.2, "엔비디아 하루 종가 · 2025.11", 560, 150, size=44, color=GRAYT),
    N("stock", 0, x=560, y=440, v=_CL, hi=16, at="day", w=760, h=360, draw=1.6),
    paper("meta", 1380, 170, 760, 190, kind="web", site="보도 · 2025.11.25", title=[], bs=40, bars=0, fin=0.6, top=64, rot=-0.015,
          body=["메타, 구글 TPU 사용 검토"], hl=[["b0", "tpu2", "gold", "구글 TPU"]]),
    word("fell", "−2.59%", 820, 470, size=76, color=REDT),
    label("day", "11.25", 760, 690, size=40, color=REDT),
    N("post", "post", x=1380, y=470, w=760, h=330, name="엔비디아 뉴스룸 X 계정",
      lines=["NVIDIA is a generation ahead", "of the industry"], fs=42, foot="2025.11.25 · 보도로 전해진 글 (원문 직접 확인 못 함)"),
    word("ahead", "한 세대 앞서", 1380, 740, size=70, color=GOLDT),
    src(0.2, "시세: 나스닥 공식 일별 종가 (182.55 → 177.82달러)"),
], {"cue": {"meta": "메타가", "tpu2": "TPU를", "day": "25일,", "fell": "떨어졌고,", "post": "X에", "ahead": "업계보다"}}, trans="dissolve")

# 170·196 — (한 장면) 칩에 고추 모양 이름표 '할라피뇨' · 브로드컴 · 날짜 → 196: 속도계 바늘 (오픈AI 주장)
put(170, [
    word(0.2, "오픈AI", 560, 110, size=84, color=LIGHT),
    label("buy", "엔비디아의 큰 고객", 560, 190, size=44, color=GRAYT, out="own", odur=0.4),
    label("own", "자체 설계 칩 · 같은 규모", 560, 190, size=48, color=GOLDT, dt=0.4),
    N("pepper", 0.5, x=560, y=450, side=280, tag="jal", out="amd", odur=0.6),
    label("brd", "브로드컴과 · 2025.10.13", 1320, 170, size=44, color=LIGHT, out="amd", odur=0.5),
    word("jal", "할라피뇨", 1320, 280, size=96, color=REDT, out="amd", odur=0.5),
    label("jal", "첫 추론 칩 공개 · 2026.6.24", 1320, 365, size=44, color=GOLDT, dt=0.5, out="amd", odur=0.5),
    N("box", "amd", x=960, y=520, w=1320, h=300,
      drops=[[0.0, "gpu", 1, 1, "엔비디아"], [0.3, "cpu", 1, 1, "브로드컴"], [0.6, "gpu", 1.25, 0.8, "AMD"], [0.9, "plain", 1.3, 1.3, "세레브라스"]]),
    label("amd", "한 회사가 여러 회사의 칩을", 960, 820, size=46, color=GOLDT, dt=0.6),
], {"cue": {"buy": "사기로", "own": "자체", "brd": "브로드컴과", "jal": "할라피뇨를", "amd": "AMD,"}}, bg="chalk", trans="dissolve")

put(196, [
    G("nxg5_dial", 0, x=1320, y=720, r=210, zones=["", "", "", ""], needle=[[0.3, 0.25], ["best", 0.9]], nd=1.4, draw=0.8, thick=24),
    label("best", "속도 · 효율", 1320, 775, size=44, color=GOLDT, dt=0.4),
    label("aug", "2026.8.25 첫 결과 (오픈AI 주장)", 1320, 835, size=40, color=LIGHT),
], {"cue": {"aug": "8월,", "best": "최고의", "claim": "주장했습니다."}}, group="nv_jal")

# 171 — 오픈AI 상자 하나의 네 소켓에 모양이 다른 칩 넷: 엔비디아 · 브로드컴 · AMD · 세레브라스 (청사진)
put(171, [
    word(0.1, "오픈AI", 960, 140, size=90, color=LIGHT),
    N("box", 0, x=960, y=470, w=1320, h=300,
      drops=[[0.3, "gpu", 1, 1, "엔비디아"], [0.8, "cpu", 1, 1, "브로드컴"], ["amd", "gpu", 1.25, 0.8, "AMD"], ["cer", "plain", 1.3, 1.3, "세레브라스"]]),
    label("mix", "한 회사가 여러 회사의 칩을 섞어 씀", 960, 800, size=46, color=GOLDT),
], {"cue": {"amd": "AMD,", "cer": "세레브라스와도", "mix": "섞어"}, "hook_cue": "amd"}, bg="blueprint", trans="dissolve")

# 172 — 분기 보고서(10-Q) 위험 요인 문장 인화 + 형광펜
put(172, [
    paper(0.2, 960, 450, 1300, 740, kind="web", site="FORM 10-Q · NVIDIA CORPORATION · 2026.8.26", title=["Risk Factors"], ts=44,
          date="Quarterly period ended July 26, 2026", bs=33, fin=0.8,
          body=["Our competitive position has been harmed by export controls,",
                "and our competitive position and future results will be further",
                "harmed, over the long term, if the restrictions remain in place …,",
                "if customers purchase product from competitors,",
                "if customers develop their own internal solution, …"],
          hl=[["b4", "dev", "gold", "if customers develop their own internal solution"], ["b1", "worse", "red", "future results will be further"],
              ["b2", "worse", "red", "harmed"]]),
    label(0.4, "엔비디아 분기 보고서 · 위험 요인", 960, 10, size=40, color=GRAYT, out="dev", odur=0.5),
    src(0.2, "출처: 미국 SEC EDGAR, 엔비디아 10-Q (2026.8.26)"),
], {"cue": {"risk": "위험", "dev": "고객이", "worse": "나빠질"}, "cam": [(0.0, 960, 440, 1.0, 0.1), ("dev", 960, 500, 1.06, 1.6)]}, trans="dissolve")

# 173 — 엔비디아의 반론: 실적 발표문 인용 + 구름 여럿이 빛나는 판 하나 위로
# 222 — (Q12) 어두운 판 가운데 금빛 칩 하나 · 둘레에 청록 작은 칩들(고객의 칩)이 차례로 그려지며 다가옴 → '무엇으로'에 물음표
put(222, [
    space(0, seed=222, drift=2, a=0.55, n=240),
    G("nx_draw", 0.2, icon="oa_chip", x=960, y=470, s=0.9, draw=0.9, color=GOLDT),
    G("nx_orb", 0.4, x=960, y=470, r=90),
    *[G("nx_draw", 0.5 + 0.25 * i, icon="oa_chip", x=x, y=y, s=0.42, draw=0.6, color="#7fb3c8") for i, (x, y) in enumerate([(560, 300), (1360, 300), (470, 640), (1450, 640), (960, 160)])],
    label("own", "고객의 칩", 1450, 800, size=44, color=TEALT),
    const("what", 1250, 470, qmark(0.9), draw=1.2),
    label("what", "무엇으로 버티나", 960, 820, size=54, color=GOLDT),
], {"cue": {"own": "자기", "what": "무엇으로"}, "hook_cue": "what"}, trans="dissolve")

put(173, [
    paper(0.2, 960, 190, 1560, 250, kind="web", site="엔비디아 실적 발표문 (2026.5.20)", title=[], bs=34, bars=0, fin=0.7, top=70,
          body=["“… the only platform that runs in every cloud, powers every frontier",
                "and open source model, and scales everywhere AI is produced”"],
          hl=[["b0", "cloud", "gold", "runs in every cloud"], ["b0", "only", "gold", "the only platform"]]),
    N("clouds", "cloud", x=960, y=690, drop=0.1, n=5, one="only", W=560),
    word("only", "유일한 플랫폼", 960, 440, size=92, color=GOLDT),
    label("model", "최첨단 모델 · 공개 모델", 960, 830, size=44, color=LIGHT),
], {"cue": {"cloud": "클라우드에서나", "model": "최첨단", "only": "유일한"}, "hook_cue": "cloud"}, bg="chalk", trans="dissolve")

# 211 — CUDA 설치 안내서 문장 → 이용 약관 문장 (docs.nvidia.com)
put(211, [
    word(0.1, "CUDA", 960, 470, size=170, color=GOLDT, out="nvd", odur=0.6),
    label(0.6, "그 말의 바탕", 960, 300, size=50, color=GRAYT, out="nvd", odur=0.6),
    word("nvd", "CUDA", 960, 80, size=72, color=GOLDT, dt=0.4),
    paper("nvd", 560, 420, 820, 560, kind="web", site="docs.nvidia.com · CUDA Installation Guide for Linux", title=["3.1. Verify You Have a", "CUDA-Capable GPU"], ts=40,
          bs=32, bars=4, fin=0.7, rot=-0.02,
          body=["If your graphics card is from NVIDIA", "and it is listed in …/cuda-gpus,", "your GPU is CUDA-capable."],
          hl=[["b0", "card", "gold", "from NVIDIA"], ["b2", "card", "gold", "CUDA-capable"]]),
    label("nvd", "설치 안내서", 560, 760, size=46, color=LIGHT, dt=0.6),
    paper("eula", 1380, 460, 820, 600, kind="web", site="docs.nvidia.com · CUDA Toolkit EULA (2026.1.26 갱신)", title=["1.2. Limitations"], ts=40,
          bs=31, bars=3, fin=0.7, rot=0.02,
          body=["You may not reverse engineer, decompile", "or disassemble any portion of the output", "generated using SDK elements for the",
                "purpose of translating such output", "artifacts to target a non-NVIDIA platform."],
          hl=[["b0", "pull", "gold", "reverse engineer"], ["b4", "block", "red", "to target a non-NVIDIA platform."]]),
    label("eula", "이용 약관", 1380, 820, size=46, color=LIGHT, dt=0.4),
], {"cue": {"nvd": "엔비디아의", "inst": "설치", "card": "그래픽카드로", "eula": "이용", "pull": "뜯어", "block": "막습니다."}, "hook_cue": "nvd"}, trans="dissolve")

# 174 — 왕관의 보석 'CUDA-X' → 개발자 점이 화면 가득 '750만 명+' → 10-K 문장 → 엔지니어 줄, 절반 넘게 금빛
# 231 — (칠판) 가운데 분필 울타리 · 왼쪽 'CUDA 코드' 쪽지 → '옮겨'에 울타리 위로 넘어가는 점선 화살 → 오른쪽 청록 칩 '다른 회사 칩' (단정 없이)
_FENCE = [[[880, 300], [880, 640]], [[925, 300], [925, 640]], [[970, 300], [970, 640]], [[1015, 300], [1015, 640]], [[1060, 300], [1060, 640]], [[850, 380], [1090, 380]], [[850, 560], [1090, 560]]]
put(231, [
    dpath(0.2, _FENCE, draw=1.0, width=4, color="#cfc6b2"),
    dpath(0.3, [[[430, 380], [700, 380], [700, 560], [430, 560], [430, 380]]], draw=0.7, width=4, color="#efe8d8"),
    label(0.6, "CUDA 코드", 565, 440, size=50, color=GOLDT),
    label(0.8, "__global__ …", 565, 505, size=36, color=GRAYT),
    dpath("move", [[[720, 420], [820, 250], [960, 200], [1100, 250], [1220, 420]], [[1185, 400], [1220, 420], [1228, 382]]], draw=1.0, width=4, color=GOLDT),
    label("move", "옮겨 주는 도구", 960, 150, size=48, color=GOLDT, dt=0.4),
    G("nx_draw", "other", icon="oa_chip", x=1400, y=470, s=0.7, draw=0.8, color="#7fb3c8"),
    label("other", "다른 회사 칩", 1400, 640, size=46, color=TEALT),
    label("not", "넘을 수 없는 울타리는 아님", 960, 790, size=50, color=LIGHT),
], {"cue": {"move": "옮겨", "other": "다른", "not": "아예"}}, bg="chalk", trans="dissolve")

put(174, [
    space(0, seed=174, drift=3, a=0.5, n=220),
    label(0.2, "젠슨 황 · GTC 2026", 960, 70, size=40, color=GRAYT, out="dev", odur=0.4),
    N("crown", 0, x=960, y=500, side=230, jewel="jewel", fin=0.8, out="dev", odur=0.7),
    word("jewel", "왕관의 보석", 960, 150, size=90, color=GOLDT, out="dev", odur=0.5),
    label("jewel", "CUDA-X 라이브러리", 1350, 330, size=46, color=LIGHT, dt=0.5, out="dev", odur=0.5),
    N("crowd", "dev", x=960, y=430, at=0.0, dur=2.6, n=2600, W=1820, H=880, out="ar", odur=0.6),
    num("dev", 750, 960, 470, size=150, color=GOLDT, suf="만 명+", v0=0, roll=1.4, out="ar", odur=0.5),
    label("dev", "CUDA와 엔비디아 도구 개발자 (10-K · 다른 도구 포함)", 960, 580, size=40, color=LIGHT, dt=0.6, out="ar", odur=0.5),
    paper("ar", 960, 440, 1500, 220, kind="web", site="FORM 10-K · 엔비디아 연차보고서 (2026.2)", title=[], bs=34, bars=0, fin=0.6, top=60,
          body=["“…developers and installed base across our platforms strengthens", "our ecosystem and increases the value of our platform …”"],
          hl=[["b1", "val", "gold", "increases the value of our platform"]],
          out="eng", odur=0.5),
    label("eco", "개발자와 깔린 칩이 늘수록 → 생태계가 단단해짐", 960, 640, size=44, color=LIGHT, out="eng", odur=0.5),
    word("eng", "엔지니어 절반 넘게", 960, 250, size=80, color=LIGHT),
    label("eng", "소프트웨어를 맡음 (10-K)", 960, 350, size=48, color=GOLDT, dt=0.5),
    N("people", "eng", x=960, y=700, n=20, gap=78, lit="sw", k=11, ht=150),
], {"cue": {"jh": "젠슨은", "jewel": "왕관의", "dev": "개발자는", "ar": "연차보고서는", "eco": "생태계가", "val": "플랫폼의", "eng": "엔지니어의", "sw": "소프트웨어를"},
    "hook_cue": "jewel", "hero": True}, trans="dissolve")

# 175 — 구글 클라우드 이름표 아래 TPU(사진) ↔ 베라 루빈 랙이 나란히 · 2026.10.21 정식 제공 (청사진)
put(175, [
    word(0.2, "구글 클라우드", 960, 120, size=90, color=LIGHT),
    cine(0.3, 600, 480, 640, 470, img="nve_tpu_v4", zoom=(1.3, 1.36), fx=0.47, feather=0.12, fin=0.8, leak=False, grade="saturate(0.85) brightness(0.72) contrast(1.18)"),
    label(0.8, "자기 칩 TPU", 600, 780, size=46, color=TEALT),
    N("rack", "nvc", x=1330, y=470, rw=250, rh=430, n=14, fill="vr", dur=1.8, draw=0.9),
    label("vr", "엔비디아 베라 루빈", 1330, 780, size=46, color=GOLDT, dt=0.4),
    label("may", "2026.5 · 베라 루빈 기반 서버", 1330, 200, size=42, color=LIGHT, out="ga", odur=0.4),
    label("ga", "2026.10.21 · 정식 제공", 1330, 200, size=46, color=GOLDT),
    src(0.3, TPU),
], {"cue": {"nvc": "엔비디아의", "buy": "삽니다.", "vr": "베라", "may": "5월", "ga": "정식으로"}}, bg="blueprint", trans="dissolve")

# 152 — 그록과의 거래: 두 회사 건물 사이로 열쇠(기술 사용권)와 사람 몇만 건너감 · 회사 인수 아님 (분필)
put(152, [
    N("deal", 0, x=960, y=660, dx=520, key="right", ppl="staff", np=4, stay="nobuy"),
    word(0.4, "엔비디아", 440, 200, size=72, color=LIGHT),
    word("groq", "그록", 1480, 175, size=80, color=TEALT),
    label("groq", "추론 전용 칩 회사 · 2025.12", 1480, 255, size=40, color=CAP, dt=0.5),
    label("hand", "경쟁자와 손을 잡다", 960, 80, size=48, color=GRAYT),
    label("right", "칩 기술을 쓸 권리 (비독점)", 960, 420, size=44, color=GOLDT, dt=0.6),
    label("staff", "직원 일부", 960, 760, size=44, color=LIGHT, dt=0.8),
    label("nobuy", "회사 인수 아님", 1480, 760, size=50, color=REDT),
], {"cue": {"hand": "손을", "groq": "그록과", "nobuy": "사지", "right": "사용권과", "staff": "직원"}, "hook_cue": "groq"}, bg="chalk", trans="dissolve")

# 153 — 10-K 주석 문장($13.0 billion · $4 billion) + 금화 13닢 · 4닢 (한 닢 = 10억 달러) → 약 170억 달러 · 2026.8 양산
put(153, [
    paper(0.2, 600, 380, 1000, 430, kind="web", site="FORM 10-K · 엔비디아 연차보고서 (2026.2) · Note 2", title=[], bs=34, bars=3, fin=0.7, top=80,
          body=["Total consideration consists of $13.0 billion", "paid at closing and $4 billion, inclusive of", "imputed interest, payable within one year …"],
          hl=[["b0", "c13", "gold", "$13.0 billion"], ["b1", "c4", "gold", "$4 billion"], ["b2", "c4", "gold", "payable within one year"]]),
    G("nxg3_coins", "c13", x=1250, y=640, cols=[[0, 13]], each=0.07, cw=74, gap=17),
    label("c13", "130억 달러", 1250, 715, size=44, color=LIGHT, dt=0.6),
    label("c13", "계약 때", 1250, 770, size=36, color=GRAYT, dt=0.8),
    G("nxg3_coins", "c4", x=1630, y=640, cols=[[0, 4]], each=0.12, cw=74, gap=17),
    label("c4", "40억 달러", 1630, 715, size=44, color=LIGHT, dt=0.5),
    label("c4", "1년 안에", 1630, 770, size=36, color=GRAYT, dt=0.7),
    word("c4", "약 170억 달러", 1440, 150, size=80, color=GOLDT, dt=1.2),
    label(0.6, "금화 한 닢 = 10억 달러", 600, 650, size=36, color=GRAYT),
    label("prod", "그 기술로 만든 장비 · 2026.8 본격 양산", 600, 760, size=44, color=GOLDT),
    src(0.2, "출처: 미국 SEC EDGAR, 엔비디아 10-K (2026.2.25) 주석 2"),
], {"cue": {"c13": "130억", "c4": "40억", "prod": "장비는"}}, trans="dissolve")

# 154 — 칩 단면: 왼쪽 GPU(메모리는 칩 바깥 곁 HBM, 긴 길) ↔ 오른쪽 그록 칩(메모리가 계산 칸 바로 옆, 칩 안) · 질문 → 짧은 길 → 답 (청사진)
put(154, [
    N("sram", 0, x=960, y=420, mem="mem", ask="ans", gx=-470, qx=420),
    word(0.2, "GPU", 490, 120, size=72, color=LIGHT),
    label(0.6, "메모리(HBM)는 칩 바깥 곁에", 490, 200, size=40, color=LIGHT),
    word("groq", "그록의 칩", 1380, 120, size=72, color=TEALT),
    label("mem", "메모리를 칩 안 계산 칸 바로 옆에", 1380, 200, size=40, color=TEALT),
    label("ans", "학습보다 빠른 답", 1380, 820, size=46, color=GOLDT, dt=0.8),
], {"cue": {"groq": "그록의", "mem": "메모리를", "lrn": "학습보다", "ans": "답을"}, "hook_cue": "groq"}, bg="blueprint", trans="dissolve")

# 212 — 3장의 화가들 다시: 왼쪽 TPU = 한 가지 무늬로 깎은 붓 · 가운데 그록 = 물감을 손에 쥔 화가 → 엔비디아 작업실 문 안으로 (분필)
put(212, [
    G("nxnvb_canvas", 0, x=760, y=360, cw=260, ch=387, cols=20, rows=30, empty=True, fill0=1, crew="many", crewAt=0.2, box=[160, -190, 420, 194],
      fin=0.6, dim=["tpu", 0.65], out="groq", odur=0.6),
    label(0.2, "3장의 화가들", 960, 70, size=44, color=GRAYT),
    label(0.5, "점 수백만 개", 760, 640, size=44, color=LIGHT, out="tpu", odur=0.5),
    N("painter", "tpu", x=960, y=720, s=1.1, a=0.0, b="groq", door="skill", walk="in", ax=-560, bx=-80, dx=500),
    word("tpu", "TPU", 340, 210, size=80, color=GOLDT, dt=0.3),
    label("tpu", "붓을 한 가지 그림에만", 380, 790, size=40, color=LIGHT, dt=0.6),
    label("tpu", "맞춰 깎음", 380, 840, size=40, color=LIGHT, dt=0.8),
    word("groq", "그록", 870, 210, size=80, color=TEALT, out="in", odur=0.6),
    label("groq", "물감을 손에 쥠", 900, 790, size=40, color=LIGHT, dt=0.4, out="in", odur=0.6),
    label("skill", "엔비디아의 작업실", 1530, 250, size=46, color=GOLDT, dt=0.3),
], {"cue": {"tpu": "TPU는", "groq": "그록의", "skill": "솜씨는", "in": "작업실"}, "hook_cue": "tpu"}, bg="chalk", trans="dissolve")

# 176 — NVLink Fusion: 빛나는 연결망 판(엔비디아 칩 넷) 위로 모양이 다른 칩 셋이 내려앉아 이어짐
put(176, [
    word("open", "NVLink Fusion", 960, 120, size=80, color=GOLDT),
    label("open", "연결 기술을 열다", 960, 200, size=44, color=LIGHT, dt=0.4),
    N("fusion", 0, x=960, y=500, w=1300, h=520, drops=[["mar", "cpu", 1, 1], ["dm", "eth", 1.5, 0.7], ["reb", "nic", 1.3, 0.9]]),
    label("mar", "마벨", 1260, 368, size=46, color=TEALT, dt=0.5, align="left"),
    label("dm", "d-Matrix", 1260, 518, size=46, color=TEALT, dt=0.5, align="left"),
    label("reb", "리벨리온", 1260, 660, size=46, color=TEALT, dt=0.5, align="left"),
    label("reb", "한국 · 2026.11.8", 1260, 712, size=34, color=GRAYT, dt=0.8, align="left"),
    label(0.6, "엔비디아의 판", 520, 820, size=44, color=GOLDT),
], {"cue": {"open": "열었습니다.", "mar": "마벨과", "dm": "디매트릭스,", "reb": "리벨리온"}, "hook_cue": "open"}, trans="dissolve")

# 177 — 만능 열쇠 꾸러미와 꼭 맞는 열쇠(165)가 가운데 판 하나 위로 함께 올라감 (분필)
# 226 — (청사진, 21 의 광장을 그대로) '중국에서'에 광장 한쪽에 붉은 국경선이 그어지고 그쪽 모델 상자 앞에 빗장 → 8-K 원문 한 구절 'originated in China'
put(226, [
    G("nxnva_plaza", 0, x=960, y=600, rx=640, ry=185, flag=-5, open=-5),
    I("shade", 0, side="all", a=0.25, span=1.0, **{"in": "none"}),
    dpath("cn", [[[1180, 360], [1330, 860]]], draw=0.9, width=6, color=REDT),
    dpath("bar", [[[1300, 560], [1480, 600]], [[1290, 620], [1470, 660]]], draw=0.6, width=7, color=REDT),
    label("cn", "중국발 공개 모델 (딥시크 · 큐원)", 1480, 310, size=40, color=REDT),
    sans("risk", "“… originated in China …”", 560, 160, size=46, color=LIGHT),
    I("underline", "risk", x=560, y=188, w=420, color=GOLDT, width=6),
    label("risk", "규제가 생기면 사업이 크게 다칠 수 있다 (위험 요인)", 560, 250, size=40, color=LIGHT, dt=0.3),
    src(0, "엔비디아 8-K 허깅페이스 인수 공시 (2026.9.2) · 10-Q (2026.8.26)"),
], {"cue": {"cn": "중국에서", "bar": "돕지", "risk": "위험도"}, "hook_cue": "cn"}, bg="blueprint", trans="dissolve")

put(177, [
    N("keys", 0, x=960, y=440, pre=True, up="nv", lx=-480, rx=480, py=290),
    label(0.3, "만능 칩", 480, 110, size=56, color=LIGHT, out="nv", odur=0.5),
    label(0.3, "전용 칩", 1440, 110, size=56, color=GOLDT, out="nv", odur=0.5),
    word("pick", "둘 중 하나?", 960, 130, size=80, color=LIGHT, out="nv", odur=0.5),
    label("prove", "구글: 전용 칩으로 자기 길을 증명", 960, 220, size=44, color=TEALT, out="nv", odur=0.5),
    word("nv", "엔비디아의 판", 960, 130, size=84, color=GOLDT, dt=1.2),
], {"cue": {"pick": "고르는", "prove": "증명했고,", "nv": "엔비디아는"}}, bg="chalk", trans="dissolve")

# 178 — 어두운 판 위 크고 작은 칩들, 그 판의 가장자리를 쥔 손 하나 (판정 없이)
put(178, [
    space(0, seed=178, drift=2, a=0.55, n=240),
    N("plate", 0, x=880, y=620, chips=0.3, hand="hold", W=700, s=1.1),
    label("fast", "누구의 칩이 더 빠르냐보다", 960, 110, size=50, color=GRAYT),
    word("plate", "판을 누가 쥐느냐", 960, 210, size=96, color=GOLDT),
], {"cue": {"fast": "누구의", "plate": "판을", "hold": "쥐느냐에"}, "hook_cue": "plate"}, trans="dissolve")

# ===================================================================================== 결말 — Q1 답 · 첫 장면 회수 · 열린 질문
# 213 — 첫 장면 회수 (담당 a 의 k1 · k6 와 같은 자료): 1952년 착공 사진(인화) → 같은 터의 항공사진(NAIP 2023) 위로 칩 윤곽만 줄지어 들어섬
#       → '보증으로' 땅 · 전기 · 건물의 뼈대 → '선택권도'에서 8-K 문장 (예외 · 3.8GW 선택권 · 신용등급)
put(213, [
    cine(0, 960, 440, 1920, 1080, img="nva_naip", zoom=(1.55, 1.68), fx=0.48, fy=0.5, feather=0.08, fin=1.2, kb=16,
         grade="saturate(0.75) brightness(0.8) contrast(1.12)"),
    I("shade", 0, side="top", a=0.8, span=0.22, **{"in": "none"}),
    I("shade", 0, side="bottom", a=0.85, span=0.34, **{"in": "none"}),
    prt(0.15, "nva_doe_c1", 960, 420, 760, 612, rot=-0.035, fin=0.6, out="few", odur=0.9),
    label(0.4, "다시, 오하이오의 그 땅", 960, 60, size=50, color=LIGHT),
    label(0.6, "1952 착공 · 2001.5 우라늄 농축을 멈춤", 960, 790, size=44, color=LIGHT, out="few", odur=0.5),
    label("few", "같은 터 · 2023 항공사진", 960, 790, size=40, color=CAP, dt=0.6, out="only", odur=0.4),
    N("lineup", "few", x=0, y=0, at=0.4, dur=2.8,
      rows=[[300, 760, 1160, 32, 8], [380, 720, 1200, 38, 9], [470, 680, 1240, 44, 9], [570, 640, 1280, 50, 10]]),
    label("only", "엔비디아의 것만 (몇 가지 예외 빼고)", 960, 720, size=48, color=GOLDT, out="full", odur=0.5),
    label("full", "GPU · CPU · 연결망까지 통째로", 960, 720, size=50, color=GOLDT, dt=0.2),
    src(0, "사진: 미국 에너지부 (1952) · 항공사진: USDA NAIP 2023 · 8-K (2026.8.17)"),
], {"cue": {"few": "몇", "only": "것만", "full": "통째로"}}, trans="black")

# 214 — 젠슨(백악관 2025 사진) + 인용 '오래가는 기반' + 세대마다 커지는 칩 계단
# 224 — (같은 항공사진, 어둡게) 땅 · 전기 · 뼈대 이름표 → '선택권도'에 8-K 'an additional 3.8 gigawatts' → '신용등급이'에 'satisfactory credit rating' 붉은 밑줄
put(224, [
    cine(0, 960, 440, 1920, 1080, img="nva_naip", zoom=(1.68, 1.72), fx=0.48, fy=0.5, feather=0.08, fin=0.01, grade="saturate(0.6) brightness(0.55) contrast(1.12)"),
    I("shade", 0, side="all", a=0.45, span=1.0, **{"in": "none"}),
    label(0.2, "보증으로 먼저 손에 넣은 것", 960, 110, size=48, color=LIGHT),
    word(0.5, "땅 · 전기 · 건물의 뼈대", 960, 230, size=80, color=GOLDT),
    paper("opt", 960, 560, 1380, 420, kind="web", site="FORM 8-K · 엔비디아 (2026.8.17)", title=[], bs=34, bars=0, fin=0.7, top=80,
          body=["NVIDIA also can provide credit support to secure approximately",
                "an additional 3.8 gigawatts at the Portsmouth Site,", "exercisable in its sole discretion.",
                "… (iii) OpenAI achieving a satisfactory credit rating …"],
          hl=[["b1", "opt", "gold", "an additional 3.8 gigawatts"], ["b3", "cred", "red", "OpenAI achieving a satisfactory credit rating"]]),
    label("cred", "신용등급이 충분해지면 보증은 끝", 960, 820, size=46, color=REDT),
    src(0, "SEC 8-K (2026.8.17) · 항공사진: USDA NAIP 2023"),
], {"cue": {"opt": "선택권도", "cred": "신용등급이"}, "hook_cue": "cred"}, trans="dissolve")

put(214, [
    cine(0, 520, 440, 820, 820, img="nve_jh_wh25", zoom=(1.55, 1.65), fx=0.5, fy=0.4, feather=0.16, fin=0.8),
    label(0.6, "젠슨 황 (2025.4.30 백악관 사진)", 520, 820, size=36, color=CAP),
    label(0.4, "2026.8.17 · 발표", 1360, 110, size=42, color=GRAYT),
    word("long", "오래가는 기반", 1360, 220, size=84, color=GOLDT),
    sans("long", "“long-lived infrastructure”", 1360, 330, size=48, color=LIGHT, dt=0.4),
    I("underline", "long", x=1360, y=360, w=560, color=GOLDT, width=6),
    label("infra", "AI가 인프라가 되고 있다", 1360, 440, size=44, color=GRAYT),
    N("lineup", "upg", x=0, y=0, at=0.0, dur=1.6, rows=[[740, 1130, 1130, 44, 1], [705, 1260, 1260, 60, 1], [662, 1410, 1410, 78, 1], [610, 1590, 1590, 98, 1]]),
    label("upg", "세대마다 거듭 업그레이드", 1360, 545, size=44, color=LIGHT, dt=0.4),
    src(0, WH),
], {"cue": {"jh": "젠슨은", "infra": "인프라가", "long": "오래가는", "upg": "업그레이드할"}, "hook_cue": "long"}, trans="dissolve")

# 215 — 한 줄 길: 1993 식당 → 칩 → CUDA → 공장 터 → 손님이 올 자리(가게)에 불, 손님 점들 → '가속 컴퓨팅' (분필)
put(215, [
    N("road", 0, x=960, y=640, guests="seat", lit="seat", sz=1.45,
      stops=[[-740, "diner", 0.2], [-390, "chip", "chip"], [-60, "cuda", "cuda"], [290, "plant", "guest"], [650, "none", "seat"]]),
    G("nxnvb_shop", "guest", x=1610, y=640, s=0.42, light="seat", snow=False, fin=0.6),
    label(0.4, "1993 · 식당", 220, 710, size=38, color=CAP),
    label("chip", "칩", 570, 710, size=42, color=LIGHT, dt=0.3),
    label("cuda", "도구", 900, 710, size=42, color=LIGHT, dt=0.3),
    label("guest", "AI 공장 터", 1250, 710, size=42, color=LIGHT, dt=0.3),
    label("seat", "손님이 올 자리", 1610, 710, size=42, color=GOLDT, dt=0.3),
    label("game", "게임 칩 회사가", 760, 90, size=52, color=LIGHT),
    word("acc", "가속 컴퓨팅", 760, 200, size=100, color=GOLDT),
    label("grt", "AI 공장의 보증인", 960, 820, size=50, color=GOLDT),
], {"cue": {"chip": "칩을", "cuda": "CUDA를", "guest": "손님이", "seat": "자리까지", "game": "게임", "acc": "가속", "grt": "보증인이"}}, bg="chalk", trans="dissolve")

# 180 — 젠슨(2026.6 서울): '거의 모든 위대한 기술은 장난감으로 시작했다' + 분필 조이스틱
put(180, [
    space(0, seed=180, drift=3, a=0.6, n=260),
    N("joy", 0, x=540, y=720, s=1.5, draw=1.4, tilt="toy"),
    label(0.3, "젠슨 황 · 2026.6 서울", 1300, 150, size=42, color=GRAYT),
    label("all", "“Almost all great technology", 1300, 290, size=48, color=LIGHT),
    label("all", "started out as toys.”", 1300, 360, size=48, color=LIGHT, dt=0.3),
    word("toy", "장난감", 1300, 540, size=120, color=GOLDT),
], {"cue": {"all": "거의", "toy": "장난감으로"}, "hook_cue": "toy"}, trans="dissolve")

# 182 — 열린 질문: 어둠 속 작은 장난감 실루엣 여럿, 그중 하나에 희미한 빛 (양자택일·참여 유도 없음)
put(182, [
    space(0, seed=182, drift=2, a=0.65, n=320),
    N("toys", 0, x=960, y=720, s=1.35, glow="what", pick=3, gap=185),
    label("toy", "지금 우리가 장난감이라 여기는 것들", 960, 230, size=54, color=GRAYT, out="y30", odur=0.5),
    word("y30", "30년 뒤의 GPU", 960, 230, size=100, color=LIGHT, dt=0.3),
    label("what", "무엇일까요?", 960, 340, size=60, color=GOLDT, dt=0.3),
], {"cue": {"toy": "장난감이라", "y30": "30년", "what": "무엇일까요?"}}, trans="dissolve")
