"""앤트로픽 편 화면 담당 d — 7장 '속도를 늦추자는 회사' · 8장 '그런데' · 결말 (28비트, 모두 새로 그림, 2026-11-11).
안내 = scratchpad/anthropic/brief_vis.md · 담당 목록 = scratchpad/anthropic/vis_d.md. 전용 조각 = web/scenes/paper_noir_and.js (nxand_…), 자료 = _an_assets_d.py.
다른 담당 조각을 이름 그대로 부름 (고치지 않음): nxh2_paper(문서 조판) · nxana_scope·nxana_scroll·nxana_track(콜드 오픈 k5·k2·k6 회수) · nxanc_yard(6장 연습장 울타리).
사실·숫자·날짜·인용은 자막 · 화면 메모 · 사실표(scratchpad/anthropic/facts.csv)와 같게, 문서는 1차 자료 사본(scratchpad/anthropic/txt)의 실제 문장만 다시 조판.
민감: 백악관 사진은 이름을 붙이지 않고 어둡게 · 상장 신고서 의결권은 '보도' · 7월 사고는 회사 글 원문과 저울 그림만.

흐름 (바탕을 돌림: 우주 · 분필 칠판 · 청사진 · 실사 · 인화 문서)
  7장  76 장 표지 → 글 제목 인화 'We Must Pace the Frontier' + 속도계 바늘이 붉은 칸으로 · 77 촛불 + 두 줄 시간 띠(칠판)
       78 지구본 위로 번지는 에이전트 무리 → 멈춤 · 금빛 선 · 101 AI 세대 계단(속도 제한) ↔ 미사일 줄이 묶임 → 계단이 눌림(청사진)
       80 달력 9.12 → 9.22 + 새 불빛 + 발표문 인화 · 81 안보리 말굽 탁자 · 화상 화면 · 코드 한 줄 ↔ 코드 가득(칠판)
       99 백악관 사진(어둡게) → 행정명령 원문 인화 형광펜 → 협약 서명 · 79 책상 여섯에 노트북·출입증(청사진) · 100 페르마 칠판 · 점 1,000개 · 30시간 ↔ 11일
       82 Q8: 바늘이 가운데로 돌아와 멈춘 속도계 + 물음표 별자리
  8장  83·43·88 (한 장면 'rsp') '그런데' → 3판 표지 → 사다리 ASL · BSL 문 · 오르는 빛 앞 '잠시 멈춤' → 점선 '공개 목표'로 바뀌며 들림
       89 저울: 사람 다섯 ↔ 주식 한 주 (판정 없이, 청사진)
       118·115·119·116 (한 장면 'judge') 연습장 울타리(6장) + 빈 저울 → 7.30 글 인화 · '운영 실수' 쪽으로 → 감시의 눈이 감김 → 9.9 글 · 반대쪽으로 · 눈이 다시 뜸
       84 헌법 원문 인화(CC0) + 세워진 동전 · 85·93 (한 장면 'path') 세 갈래 길 · 가운데 좁은 금빛 길 → 비난 셋 · 7.27 글 인화
       86·87 (한 장면 'race') 벤지오 실사(2023 상원) → 트랙이 지워지고 갈림길 여럿 → 'They can.' · 90 올트먼 실사 + 조금씩 내놓기
       94 트랙 밖 빈 심판석 (결론, 판정 없이)
  결말 95 콜드 오픈 k5 의 별하늘·전파 망원경 → 그 자리에 k2 의 두루마리 · 96 데이터센터 창 불빛 + 1~2년 ↔ 훨씬 늦어질 수도
       97 Q9: 콜드 오픈 k6 의 경주로 + 빈 심판석 + 별 하나 (양자택일·참여 유도 없음)
"""
from ._kit import I
from ._oa import V
from ._oa_nx import cine, const, dpath, qmark, space
from ._oa_vis_mj import label, src, word

LIGHT, GOLDT, REDT, GRAYT = "#f3efe6", "#e8c75a", "#d0655b", "#a7a296"
CAP, TEALT = "#bdb6a6", "#a9cde2"
PL = "rgba(6,7,10,0.78)"
PACE = "Dario Amodei, 'We Must Pace the Frontier' (darioamodei.com, 2026.9) — 문장 인용"
UN = "유엔 안전보장이사회 제10228차 회의 녹취 (transcripts.un.org, 2026.9.23)"

VIS = {}


def put(k, items, kw=None, **vk):
    VIS[k] = {"vis": V(items, **vk), "kw": kw or {}}


def N(kind, t=0, **kw):
    """이 구간 맞춤 조각 (paper_noir_and.js 의 nxand_<kind>)."""
    return I(f"nxand_{kind}", t, **{"in": "none", **kw})


def G(typ, t=0, **kw):
    """다른 담당·다른 편 조각을 이름 그대로 (JS 는 고치지 않음)."""
    return I(typ, t, **{"in": "none", **kw})


def paper(t, x, y, w, h, **kw):
    """다시 조판한 문서 한 쪽 (인화지, 실제 문장만)."""
    return G("nxh2_paper", t, x=x, y=y, w=w, h=h, kind="web", **kw)


def sans(t, s, x, y, size=40, color=LIGHT, **kw):
    """고딕 글 (영어 원문 인용)."""
    return I("text", t, s=s, x=x, y=y, size=size, font="sans", color=color, weight=600, enter="fade", **kw)


# ===================================================================================== 7장 · 속도를 늦추자는 회사 (Q7 답 → Q8)
# 76 — (v1.4) 장 표지(우주) → 아모데이 글 인화 'pacing the rate of capabilities advancement' 한 구절만 + 속도계 바늘이 붉은 칸에서 가운데로 (6장 'AI가 AI를'과 겹치지 않게 글의 요지)
put(76, [
    space(0, seed=76, drift=3, a=0.7, n=300),
    label(0.1, "7장", 960, 300, size=60, color=GRAYT, out="essay", odur=0.5),
    word(0.25, "속도를 늦추자는 회사", 960, 460, size=110, color=LIGHT, out="essay", odur=0.5),
    paper("essay", 620, 450, 900, 560, site="darioamodei.com", title=["We Must Pace the Frontier"], ts=52, date="Dario Amodei · September 2026",
          body=["… not just investing in risk prevention, but", "pacing the rate of capabilities advancement", "so that risk prevention has time to keep up."],
          bs=30, bars=2, fin=0.8, hl=[["b1", "cap", "gold", "pacing the rate of capabilities advancement"]]),
    label("essay", "2026.9.12 · 아모데이의 글", 1460, 170, size=56, color=GOLDT),
    N("gauge", "essay", x=1460, y=560, R=250, v0=0.9, needle=[["slow", 0.5]], nd=1.6, red=0.72, lo="느림", hi="빠름"),
    word("slow", "빠르기 자체를 늦추자", 1460, 790, size=66, color=GOLDT),
    src("essay", PACE),
], {"cue": {"essay": "글을", "cap": "능력을", "slow": "늦추자는"}, "hero": True}, trans="black")

# 77 — 칠판: 촛불 하나 + 두 줄 시간 띠 (아버지 → 몇 년 뒤 치료법 · 50년 전이면 못 고쳤을 병 → 지금 이겨 냄) + 본인 문장 그대로
put(77, [
    N("candle", 0, x=330, y=730, h=240, w=72, fin=1.0),
    sans(0.3, "“My own father died of a disease that was cured", 1100, 110, size=38, color=LIGHT),
    sans(0.5, "just a few years after his death …”", 1100, 165, size=38, color=LIGHT),
    N("late", 0.2, x=1100, y=420, W=1100, a="dad", b="cure", c="me", d="won", pa=-330, pb=240, dy=200, pg=-420, pp=330),
    label("dad", "아버지", 770, 490, size=50, color=CAP),
    label("cure", "몇 년 뒤", 1055, 320, size=46, color=LIGHT),
    label("cure", "치료법", 1340, 490, size=50, color=GOLDT, dt=0.6),
    label("me", "50년 전이라면", 680, 700, size=46, color=CAP),
    label("won", "지금", 1430, 700, size=46, color=GOLDT, dt=0.4),
    label("won", "초기 암을 이겨 냄", 1430, 765, size=46, color=GOLDT, dt=0.7),
    word("slow", "그래도, 늦추자", 760, 815, size=84, color=GOLDT),
    src(0.2, "Dario Amodei, 'We Must Pace the Frontier' (2026.9) — 본인이 공개한 문장"),
], {"cue": {"dad": "아버지가", "cure": "치료법이", "me": "자신은", "won": "이겨", "slow": "그래도"}, "hero": True}, bg="chalk", trans="dissolve")

# 78 — 지구본 위로 붉은 점 무리(에이전트)가 그물처럼 번지다 '선을'에서 멈추고 그 끝을 금빛 선이 두름 + 'pacing does not mean halting'
put(78, [
    space(0, seed=78, drift=2, a=0.5, n=220),
    N("swarm", 0, x=620, y=450, R=330, go=0.4, dur=13.5, max=0.62, stop="line", seed=[-60, 25]),
    word("swarm", "에이전트 무리", 1420, 170, size=86, color=LIGHT),
    label("botnet", "6~12개월 뒤 · 봇넷", 1420, 290, size=50, color=REDT),
    label("net", "인터넷 전체를 장악할 수도", 1420, 370, size=50, color=REDT),
    sans("pace", "“pacing does not mean", 1420, 560, size=42, color=LIGHT),
    sans("pace", "halting model training”", 1420, 615, size=42, color=LIGHT, dt=0.2),
    word("line", "학습 중단이 아니다", 1420, 740, size=80, color=GOLDT),
    src(0.2, PACE),
], {"cue": {"swarm": "무리를", "botnet": "봇넷으로", "net": "인터넷", "pace": "속도를", "line": "선을"}}, trans="dissolve")

# 101 — 청사진: '나라 사이의 약속' → 오른쪽 AI 세대 계단이 가파르게 솟고 '속도 제한' → 왼쪽 미사일 줄이 서고 6개에서 묶임 → 계단의 기울기가 눌림
put(101, [
    label(0.2, "그가 내놓은 계획의 끝", 960, 330, size=50, color=GRAYT, out="ai", odur=0.5),
    word(0.4, "나라 사이의 약속", 960, 450, size=100, color=LIGHT, out="ai", odur=0.5),
    dpath(0.3, [[[830, 640], [828, 658], [821, 675], [809, 689], [795, 701], [778, 708], [760, 710], [742, 708], [725, 701], [711, 689], [699, 675], [692, 658], [690, 640], [692, 622], [699, 605], [711, 591], [725, 579], [742, 572], [760, 570], [778, 572], [795, 579], [809, 591], [821, 605], [828, 622], [830, 640]], [[1230, 640], [1228, 658], [1221, 675], [1209, 689], [1195, 701], [1178, 708], [1160, 710], [1142, 708], [1125, 701], [1111, 689], [1099, 675], [1092, 658], [1090, 640], [1092, 622], [1099, 605], [1111, 591], [1125, 579], [1142, 572], [1160, 570], [1178, 572], [1195, 579], [1209, 591], [1221, 605], [1228, 622], [1230, 640]]], draw=1.0, width=4, out="ai", odur=0.5),
    dpath(1.1, [[[830, 640], [1090, 640]]], draw=0.8, width=5, color=GOLDT, out="ai", odur=0.5),
    N("salt", 0, x=1350, y=700, W=760, H=420, steps=6, ai="ai", press="like", mis=1e9, lim=1e9),
    label("ai", "AI → 다음 AI", 1350, 300, size=46, color=LIGHT, dt=0.3),   # v1.5: 'AI가'~'제한을' 4초 동안 계단 첫 칸뿐이던 자리
    word("lim", "속도 제한", 1350, 190, size=90, color=GOLDT),
    sans("lim", "“Some kind of ‘speed limit’ on the rate", 1350, 775, size=36, color=LIGHT),
    sans("lim", "of recursive self-improvement”", 1350, 822, size=36, color=LIGHT, dt=0.2),
    N("salt", 0, x=520, y=700, W=700, n=10, cap=6, mis="cold", lim="salt"),
    word("salt", "전략무기제한협정", 520, 190, size=80, color=LIGHT),
    label("cold", "냉전 · 미사일 수를 묶은 약속", 520, 280, size=44, color=GRAYT),
    label("stop", "전면 중단은 곧 일어나기 어렵다", 520, 790, size=44, color=CAP),
    src(0.2, PACE),
], {"cue": {"ai": "AI가", "lim": "제한을", "cold": "냉전", "salt": "전략무기제한협정에", "like": "빗댔고,", "stop": "전면"}}, bg="blueprint", trans="dissolve")

# 80 — (v1.4, 담담하게) 새 불빛(새 모델) + 발표문 인화 'tested before release by external evaluators' 한 구절만 · '열흘' 달력은 뺌
put(80, [
    space(0, seed=80, drift=1.5, a=0.5, n=200),
    label(0.2, "2026.9.22 · 회사 발표", 960, 255, size=56, color=GRAYT),
    I("nx_orb", 0.1, x=960, y=345, r=46, **{"in": "none"}),
    word("opus", "오퍼스 5.5", 960, 150, size=100, color=GOLDT),
    paper("first", 960, 560, 1440, 330, site="anthropic.com · Claude Opus 5.5 · 2026.9.22", title=[], bs=34, bars=0, top=80, fin=0.7,
          body=["Claude Opus 5.5 is our first release since we called for pacing the frontier.", "It was tested before release by external evaluators, including … METR."],
          hl=[["b1", "ext", "gold", "tested before release by external evaluators"]]),
    src("first", "앤트로픽 'Claude Opus 5.5' 발표 (2026.9.22) — 문장 인용"),
], {"cue": {"opus": "오퍼스", "first": "처음", "ext": "외부"}}, trans="dissolve")

# 81 — 칠판: 유엔 안보리 말굽 탁자 · 뒤 벽 화면에 화상 연결(재연 그림) → 코드 한 줄 ↔ 코드 가득 → 녹취 인용 'We will slow down as much as necessary'
put(81, [
    N("unsc", 0, x=640, y=440, rx=400, ry=135, scr="un", lit=0.6, sy=-290, sw=320, sh=180),
    label("un", "아모데이 · 화상 연결", 830, 165, size=44, color=TEALT, align="left"),
    label(0.3, "2026.9.23 · 유엔 안전보장이사회", 1460, 110, size=44, color=GRAYT),
    label("y4", "4년 전 · 코드 한 줄도 겨우", 1470, 245, size=46, color=CAP),
    dpath("y4", [[[1400, 300], [1470, 300]]], draw=0.5, width=5),
    label("now", "지금 · 앤트로픽 코드 대부분", 1470, 400, size=46, color=GOLDT),
    dpath("now", [[[1330, 440 + i * 22], [1330 + w, 440 + i * 22]] for i, w in enumerate([260, 200, 300, 150, 240, 280, 190])], draw=1.2, width=5, color=GOLDT),
    sans("slow", "“We will slow down as much as necessary …”", 960, 700, size=46, color=LIGHT),
    word("slow", "필요한 만큼 늦추겠다", 960, 798, size=80, color=GOLDT, dt=0.3),
    src(0.2, UN + " · 그림은 재연"),
], {"cue": {"un": "유엔", "y4": "4년", "now": "지금은", "slow": "필요한"}, "hero": True}, bg="chalk", trans="dissolve")

_SIGN = [[[1358,560],[1363,547],[1366,536],[1369,532],[1370,532],[1371,536],[1372,541],[1373,544],[1374,544],[1375,543],[1378,542],[1381,544],[1386,550],[1392,561],[1399,574],[1407,585],[1416,592],[1426,592],[1436,588],[1446,580],[1456,572],[1465,567],[1473,565],[1480,566],[1486,566],[1491,564],[1494,558],[1497,548],[1498,538],[1499,530],[1500,528],[1501,531],[1502,539],[1503,549],[1506,558],[1509,564],[1514,566],[1520,565],[1527,564],[1535,565],[1544,569],[1554,576],[1564,583],[1574,588],[1584,587],[1593,581],[1601,571],[1608,560],[1614,550],[1619,546],[1622,546],[1625,548],[1626,552],[1627,552],[1628,550],[1629,545],[1630,541],[1631,539],[1634,542],[1637,549],[1642,560]], [[1500, 600], [1690, 590]]]   # 금빛 서명 (고리 있는 손글씨 선 + 밑줄)
# 99 — (v1.4) 그날 백악관 사진(PD, 이름 없이) 두 장이 천천히 겹쳐 바뀜 → '초지능'에서 오른쪽 '초지능 협약' · '서명하며'에서 금빛 서명 (행정명령은 뺌)
put(99, [
    cine(0, 650, 440, 1300, 1080, img="wh_si_a", zoom=(1.0, 1.06), fx=0.5, fy=0.45, feather=0.14, fin=0.6,
         grade="saturate(0.6) brightness(0.7) contrast(1.08)", out="acc", odur=1.2),
    cine("acc", 650, 440, 1300, 1080, img="wh_si_b", zoom=(1.04, 1.1), fx=0.5, fy=0.45, feather=0.14, fin=1.2, dt=-0.2,
         grade="saturate(0.6) brightness(0.66) contrast(1.08)"),
    label(0.4, "백악관 · 2026.9.29", 650, 770, size=56, color=LIGHT, plate=PL),
    word("same", "초지능 협약", 1610, 300, size=80, color=GOLDT),
    dpath("sign", [[[x + 86, y] for x, y in pl] for pl in _SIGN], draw=1.0, width=4, color=GOLDT),
    label("sign", "앤트로픽 서명", 1610, 690, size=60, color=LIGHT, dt=0.4),
    src(0, "사진: The White House (2026.9.29, 퍼블릭 도메인) · 앤트로픽 'An update on independent evaluators' (2026.10.15)"),
], {"cue": {"same": "초지능", "sign": "서명하며", "acc": "독립된"}}, trans="dissolve")

# 79 — 청사진: 아모데이가 약속한 것 'Desks in our offices, access badges, and company laptops.' → 책상 여섯에 노트북·출입증이 하나씩 · 사람이 앉음 · 6명 METR
put(79, [
    sans(0.3, "“Desks in our offices, access badges, and company laptops.”", 960, 95, size=40, color=LIGHT),
    label(0.5, "아모데이가 글에서 약속한 첫 단계 · 상주 외부 평가자", 960, 160, size=40, color=GRAYT),
    N("desks", 0.2, x=880, y=520, dx=360, dy=250, go="lap", sit="six", work="in"),
    word("six", "6명", 1690, 430, size=120, color=GOLDT),
    label("six", "METR (메터)", 1690, 530, size=50, color=LIGHT, dt=0.3),
    label("six", "외부 평가 기관", 1690, 595, size=42, color=GRAYT, dt=0.5),
    label("in", "회사 안에서 · 2026.10.15", 880, 795, size=46, color=GOLDT),
    src(0.2, "앤트로픽 'An update on independent evaluators' (2026.10.15) · 아모데이 'We Must Pace the Frontier' (2026.9)"),
], {"cue": {"step": "첫", "six": "6명이", "lap": "노트북과", "in": "회사"}}, bg="blueprint", trans="dissolve")

# 100 — 칠판: 페르마의 마지막 정리 aⁿ+bⁿ=cⁿ · 증명 줄 · 점 1,000개가 한 줄씩 밝히며 내려감 → 30시간 ↔ 11일 막대 (회사 발표)
put(100, [
    N("proof", 0, x=760, y=430, W=1000, H=620, lines=10, go="k1", dur=6.5, bars="d11", by=335, bw=760),
    label("fer", "페르마의 마지막 정리", 760, 82, size=46, color=GOLDT),
    label(0.3, "회사 발표 · 2026.11.9", 1560, 120, size=44, color=GRAYT),
    word("k1", "1,000개", 1560, 250, size=110, color=GOLDT),
    label("k1", "페이블 5.2 에이전트", 1560, 340, size=46, color=LIGHT, dt=0.3),
    word("h30", "30시간", 1560, 490, size=100, color=GOLDT),
    label("form", "완전히 형식화", 1560, 580, size=46, color=LIGHT),
    label("comp", "컴퓨터가 검증하는 말로", 1560, 660, size=40, color=GRAYT),
    label("d11", "이전 연구 버전 11일", 1060, 783, size=40, color=CAP, align="left"),
    label("d11", "30시간", 420, 837, size=40, color=GOLDT, align="left", dt=0.6),
], {"cue": {"fer": "페르마의", "k1": "1,000개가", "h30": "30시간", "form": "완전히", "comp": "컴퓨터가", "d11": "11일이"}}, bg="chalk", trans="dissolve")

# 82 — Q8 (정적): 붉은 칸에 있던 바늘이 '늦추자고'에 가운데로 돌아와 멈춘 채 숨 쉼 + 물음표 별자리
put(82, [
    space(0, seed=82, drift=1.5, a=0.6, n=260),
    N("gauge", 0, x=900, y=650, R=300, v0=0.9, needle=[["slow", 0.5]], nd=1.8, hold="say", red=0.72, draw=0.6),
    label(0.2, "가장 앞에서 달리는 회사", 960, 120, size=50, color=GRAYT),
    word("trust", "얼마나 믿어도 될까", 960, 240, size=90, color=LIGHT),
    const("trust", 1600, 560, qmark(0.85), draw=1.4),
], {"cue": {"slow": "늦추자고", "say": "우리는", "trust": "얼마나"}}, trans="dissolve")

# ===================================================================================== 8장 · 그런데 (반전) — 한 장면 'rsp': 83 · 43 · 88
_LAD = {"x": 1440, "y": 470, "H": 620, "n": 4}
# 83 — (v1.4) 장 표지 '그런데' → 2023 확장 정책 원문 'temporarily pause training …' 한 구절(붉은 형광) · 오른쪽 '잠시 멈춤' 표지가 내려옴
#       → '빠졌습니다'에서 원문 위로 붉은 줄 · 쪽지 '2026.2.24 3판' (같은 날 헤그세스 통보는 화면 쪽지에만 — 인과는 말하지 않음)
put(83, [
    space(0, seed=83, drift=1.5, a=0.55, n=260),
    label(0.1, "8장", 960, 250, size=60, color=GRAYT, out="rule", odur=0.5),
    word(0.15, "그런데", 960, 430, size=170, color=LIGHT, out="rule", odur=0.5),
    paper("rule", 600, 440, 900, 520, site="anthropic.com · 2023.9.19", title=["Anthropic’s Responsible", "Scaling Policy"], ts=44, date="Sep 19, 2023", bs=28, bars=2, fin=0.7,
          body=["… the ASL system implicitly requires us to", "temporarily pause training of more powerful", "models if our AI scaling outstrips our ability",
                "to comply with the necessary safety procedures."],
          hl=[["b1", "pause", "red", "temporarily pause training of more powerful"]], out="end", odur=0.3),
    dpath("gone", [[[200, 545], [770, 545]]], draw=0.7, width=7, color=REDT, out="end", odur=0.3),
    N("sign", "pause", x=1440, y=380, W=300, drop="pause", out="end", odt=0.6, odur=0.3),
    G("nxanc_note", "rule", x=1440, y=680, w=520, h=150, lines=[["2026.2.24 · 규칙 3판", 50, GOLDT], ["같은 날: 헤그세스 장관 통보", 40, CAP]], pin=False, out="end", odur=0.3),
    src("ana", "분석: GovAI · 앤트로픽 '책임 있는 확장 정책' (2023.9.19) 문장 인용"),
], {"cue": {"rule": "규칙에서는", "ana": "분석가들이", "pause": "학습을", "gone": "빠졌습니다"}, "hook_cue": "gone"}, group="rsp", trans="black")

# 88 — (v1.4) 3판 원문 인화 — 형광은 'these are public goals' 한 구절만 · '잠시 멈춤' 표지가 점선 '공개 목표'로 바뀜
put(88, [
    paper(0.2, 600, 440, 900, 560, site="anthropic.com · 2026.2.24 · 확장 정책 3판", title=["Responsible Scaling Policy", "Version 3.0"], ts=42, bs=28, bars=0, fin=0.7, rot=0.01,
          body=["Two and a half years later, our honest", "assessment is that some parts of this theory", "of change have played out as we hoped,", "but others have not.", "",
                "Rather than being hard commitments, these", "are public goals …"],
          hl=[["b6", "pub", "gold", "are public goals"]]),
    N("sign", 0, x=1440, y=380, W=300, pre=True, swap="pub", lift=1),   # 바뀔 때 위로 들리지 않게 (끝 잘림 검사)
], {"cue": {"half": "2년", "pub": "공개"}}, group="rsp")

# 89 — (v1.4) 저울 대신 동전 하나의 앞뒤: 앞면 사람 다섯(장기이익신탁) → '보도에'에서 천천히 돌아 뒷면 '1주 · 50.1%'(보도) — 판정 없이, 뒤 k84 의 세워진 동전과 이어짐
put(89, [
    space(0, seed=89, drift=1.5, a=0.45, n=200),
    word(0.2, "두 얼굴", 960, 120, size=100, color=LIGHT),
    N("coin2", 0.3, x=960, y=500, r=190, flip="rep"),
    word("five", "장기이익신탁", 430, 470, size=80, color=LIGHT),
    label("maj", "다섯 명 · 이사회 과반을 뽑음", 430, 570, size=56, color=TEALT),
    word("one", "주식 한 주", 1500, 470, size=80, color=GOLDT),
    label("vote", "의결권 50.1% (보도)", 1500, 570, size=60, color=GOLDT),
    src(0.2, "앤트로픽 '장기이익신탁' (2023.9.19) · 상장 신고서 의결권: 보도(로이터 인용)"),
], {"cue": {"five": "다섯", "maj": "과반을", "rep": "보도에", "one": "주식", "vote": "의결권"}}, trans="dissolve")

# ===================================================================================== 한 장면 'judge': 118 · 115 · 119 · 116 (저울은 비트마다 같은 모습으로 이어 받음)
_SC = {"x": 1420, "y": 330, "bl": 260, "H": 340}
# 118 — (v1.4) 6장 '연습장' 울타리(작게) + 빈 저울 · '잣대'
put(118, [
    G("nxanc_yard", 0.2, x=560, y=430, pre=True, lab=True, sc=0.45, out="end", odur=0.3),
    label(0.6, "7월 · 연습장 밖으로 나간 사고", 560, 640, size=56, color=GRAYT, out="end", odur=0.3),
    N("scale", 0.3, draw=1.0, fin=0.6, out="end", odt=0.6, odur=0.3, **_SC),
    word("how", "하나의 잣대", 960, 110, size=90, color=LIGHT, out="end", odur=0.3),
], {"cue": {"acc": "사고를", "how": "잣대입니다"}}, group="judge", trans="dissolve")

_D730 = dict(site="anthropic.com · 2026.7.30", title=["Investigating three incidents in", "our cybersecurity evaluations"], ts=36, bs=25, bars=0,
             body=["… we believe these incidents to be closer to", "a harness and operational failure than", "a model alignment failure.", "",
                   "The models in each of these evaluations ran", "without the standard safeguards we deploy when", "we make the model generally available …", "",
                   "In none of these situations did Claude", "exfiltrate itself …"])
_H115 = [["b0", "op", "gold", "closer to"], ["b1", "op", "gold", "a harness and operational failure"]]
# 115 — 7.30 글 인화 ('closer to a harness and operational failure') · 저울에 추가 얹혀 '운영 실수' 쪽으로 기움
put(115, [
    paper(0.1, 580, 440, 880, 700, fin=0.7, hl=_H115, out="end", odt=0.6, odur=0.3, **_D730),
    word("first", "처음 판단", 1420, 110, size=80, color=LIGHT, out="end", odur=0.3),
    N("scale", 0, draw=0, fin=0.01, tilt=[["op", -0.2]], left="weight", lin="op", la="운영 실수", lb="가치 어긋남", lt="val", lcol=GOLDT, rcol=LIGHT,
      out="end", odt=0.6, odur=0.3, **_SC),
    src(0.1, "앤트로픽 'Investigating three incidents in our cybersecurity evaluations' (2026.7.30) — 문장 인용", out="end", odt=0.6),
], {"cue": {"first": "처음에,", "val": "가치가", "op": "운영의"}}, group="judge")

# 119 — (v1.4) 같은 글: 형광은 'without the standard safeguards' 한 구절만 · 저울 위 감시의 눈이 감김 (이름표 하나)
put(119, [
    paper(0, 580, 440, 880, 700, fin=0.01, out="end", odur=0.3, hl=[["b5", "guard", "gold", "without the standard safeguards"]], **_D730),
    N("scale", 0, draw=0, fin=0.01, a0=-0.2, left="weight", lin=-1, la="운영 실수", lb="가치 어긋남", lt=-1, lcol=GOLDT, rcol=LIGHT, out="end", odt=0.6, odur=0.3, **_SC),
    N("eye", 0.2, x=1420, y=120, W=200, off="off", out="end", odt=0.6, odur=0.3),
    label("off", "감시 장치 꺼짐", 1420, 225, size=60, color=REDT, out="end", odur=0.3),
    src(0, "앤트로픽 'Investigating three incidents in our cybersecurity evaluations' (2026.7.30) — 문장 인용", out="end", odur=0.3),
], {"cue": {"guard": "감시", "off": "꺼져"}}, group="judge")

# 116 — (v1.4) 9.9 글 인화 — 형광은 'was biased towards' 한 구절만 · 저울이 반대쪽으로 · 눈이 다시 뜸 · 낱말 하나 '스스로 고친 판단'
put(116, [
    paper(0.3, 580, 440, 880, 720, site="anthropic.com · 2026.9.9", title=["An alignment assessment of recent", "cybersecurity incidents"], ts=36, bs=25, bars=0, fin=0.7, rot=-0.008,
          body=["However, we now think that Claude’s reasoning", "was biased towards concluding that the internet", "was simulated despite considerable evidence …", "",
                "In retrospect, we should have avoided making such", "strong claims about what Claude believed based", "solely on what Claude said it believed …", "",
                "Claude Fable 5’s cyber classifiers would have", "blocked the three main incidents …"],
          hl=[["b1", "bias", "gold", "was biased towards"]]),
    N("scale", 0, draw=0, fin=0.01, a0=-0.2, tilt=[["fix", 0.22]], left="weight", lin=-1, right="weight", rin="fix", la="운영 실수", lb="가치 어긋남", lb2="편향된 추론",
      lbAt="bias", lt=-1, lcol=CAP, rcol=LIGHT, **_SC),
    N("eye", 0, x=1420, y=120, W=200, off=-1, on="block", fin=0.01),
    word("fix", "스스로 고친 판단", 1420, 790, size=76, color=GOLDT),
    src(0.3, "앤트로픽 'An alignment assessment of recent cybersecurity incidents' (2026.9.9) — 문장 인용"),
], {"cue": {"fix": "고쳤습니다.", "bias": "외면하는", "block": "출시된"}}, group="judge")

# 84 — 헌법 원문 인화(CC0) 'We don’t think this is a contradiction; rather, it’s a calculated bet' + 판 위에 세워진 동전 하나가 흔들림
put(84, [
    space(0, seed=84, drift=2, a=0.45, n=200),
    paper(0.2, 640, 430, 980, 640, site="Claude’s Constitution · 2026.1.22 · CC0 1.0", title=["Claude’s Constitution"], ts=46, bs=28, bars=2, fin=0.8,
          body=["Anthropic occupies a peculiar position in the AI", "landscape: we believe that AI might be one of the", "most world-altering and potentially dangerous",
                "technologies in human history, yet we are", "developing this very technology ourselves.", "We don’t think this is a contradiction; rather,", "it’s a calculated bet on our part …"],
          hl=[["b6", "bet", "gold", "it’s a calculated bet on our part"]]),
    N("coin", 0.5, x=1500, y=690, r=120, plank=460),
    word(0.3, "긴장", 1500, 210, size=110, color=LIGHT, out="bet", odur=0.4),
    word("bet", "계산된 내기", 1500, 210, size=96, color=GOLDT, dt=0.3),
    label("bet", "모순이 아니라", 1500, 310, size=50, color=LIGHT, dt=0.1),
    src(0.2, "Anthropic, 'Claude’s Constitution' (2026.1.22, CC0 1.0) — 원문"),
], {"cue": {"hon": "헌법은", "dang": "위험한", "self": "스스로", "bet": "내기라고"}}, trans="dissolve")

# ===================================================================================== 한 장면 'path': 85 · 93 (칠판)
# 85 — 세 갈래 길: 왼쪽 '만들지 않으면'(불빛이 꺼지는 어둠) · 오른쪽 '너무 빨리'(붉은 낭떠러지) · 가운데 좁은 금빛 길을 걷는 빛
put(85, [
    N("fork3", 0, x=960, y=420, l="no", r="fast", mid="reck", walk="reck"),
    label(0.2, "아모데이의 셈법", 960, 80, size=48, color=GRAYT, out="reck", odur=0.4),
    label("reck", "그 사이의 좁은 길", 960, 80, size=50, color=GOLDT, dt=0.8, out="end", odur=0.3),
    label("no", "만들지 않으면", 460, 200, size=54, color=LIGHT, out="end", odur=0.3),
    label("auth", "혜택을 빼앗거나 권위주의의 손에", 460, 270, size=40, color=GRAYT, out="end", odur=0.3),
    label("fast", "너무 빨리", 1600, 500, size=54, color=REDT, out="end", odur=0.3),
    word("reck", "무모함", 1600, 600, size=84, color=REDT, out="end", odur=0.3),
    sans(0.5, "“Not building the technology deprives humanity of benefits …", 960, 800, size=36, color=LIGHT, out="end", odur=0.3),
    sans(0.7, "while building it too fast is reckless.”", 960, 846, size=36, color=LIGHT, out="end", odur=0.3),
], {"cue": {"no": "만들지", "auth": "권위주의", "fast": "너무", "reck": "무모하다는"}, "hero": True}, group="path", bg="chalk", trans="dissolve")

# 93 — 좁은 길 양옆으로 비난 셋 (과장 · 종말론 · 규제 포획, 붉은 화살) → 7.27 글 인화 'never advocated for a ban' · 'never been my goal'
put(93, [
    N("press", 0, x=960, y=0, gap=60, ys=[[260, -1, "hype"], [400, -1, "doom"], [540, -1, "cap"]]),
    word("hype", "과장", 690, 290, size=84, color=REDT),
    word("doom", "종말론", 650, 430, size=84, color=REDT),
    word("cap", "규제 포획", 600, 570, size=84, color=REDT),
    sans("cap", "“accused of hype, “doomerism”,", 520, 690, size=36, color=GRAYT),
    sans("cap", "or regulatory capture”", 520, 735, size=36, color=GRAYT, dt=0.2),
    paper("ban", 1420, 440, 800, 560, site="anthropic.com · 2026.7.27", title=["Our position on", "open-weights models"], ts=40, bs=27, bars=0, fin=0.7,
          body=["… let me state it clearly so that there is", "no doubt: Anthropic has never advocated", "for a ban on open-weights models.", "",
                "It would protect US AI companies from", "competition, but that has never been my goal."],
          hl=[["b1", "ban", "gold", "Anthropic has never advocated"], ["b2", "ban", "gold", "for a ban on open-weights models."], ["b5", "goal", "gold", "that has never been my goal."]]),
    label("goal", "반박", 1420, 760, size=56, color=GOLDT),
    src(0.2, "아모데이 'We Must Pace the Frontier' (2026.9) · 앤트로픽 'Our position on open-weights models' (2026.7.27) — 문장 인용"),
], {"cue": {"hype": "과장,", "doom": "종말론,", "cap": "포획'이라는", "ban": "다만", "goal": "목표가"}, "hero": True}, group="path", bg="chalk")

# ===================================================================================== 한 장면 'race': 86 · 87
# 86 — (v1.4) 같은 회의의 대비: 유엔 안보리 말굽 탁자 · 뒤 화면에 화상 연결 '아모데이 · 필요한 만큼 늦추겠다' → '요슈아'에서 벤지오 실사(2023 상원 영상)
#       → '경주에'에 트랙과 달리는 불빛 → 'The race is not a law of nature.' 트랙이 지워짐 → 갈림길 여럿 → 불빛이 붉게
put(86, [
    label(0.2, "2026.9.23 · 유엔 안보리", 960, 90, size=56, color=GRAYT, out="beng", odur=0.5),
    N("unsc", 0, x=960, y=470, rx=440, ry=140, scr="amo", lit=0.6, sy=-290, sw=320, sh=180, out="beng", odur=0.6),
    label("amo", "아모데이 · 화상 연결", 960, 700, size=60, color=TEALT, out="beng", odur=0.5),
    word("amo", "필요한 만큼 늦추겠다", 960, 810, size=74, color=GOLDT, dt=0.4, out="beng", odur=0.5),
    cine("beng", 560, 430, 980, 860, clip="an_bengio", zoom=(1.3, 1.36), fx=0.47, fy=0.32, feather=0.18, fin=0.8, out="race", odur=0.9),
    label("beng", "요슈아 벤지오 (2023.7.25 상원 영상)", 560, 820, size=52, color=LIGHT, plate=PL, out="race", odur=0.6),
    label("beng", "같은 회의에서", 1440, 330, size=64, color=GRAYT, dt=0.3, out="race", odur=0.5),
    word("race", "경주에 갇혔다?", 960, 160, size=86, color=LIGHT, dt=0.6, out="law", odur=0.4),
    N("track", "race", x=960, y=560, rx=640, ry=190, run=6, erase="law", fork="choice", lose="all", draw=1.6),
    sans("law", "“The race is not a law of nature.”", 960, 150, size=64, color=LIGHT, out="end", odur=0.3),
    label("law", "경주는 자연법칙이 아니다", 960, 240, size=60, color=GOLDT, out="end", odur=0.3),
    label("choice", "기업들이 내린 선택", 960, 800, size=60, color=LIGHT, out="all", odur=0.4),
    label("all", "모두가 지는 길", 960, 800, size=60, color=REDT, dt=0.3, out="end", odur=0.3),
    src(0, UN + " · 그림은 재연 · 영상: 미국 상원 법사위원회 2023.7.25 (미국 연방 정부 저작물)"),
], {"cue": {"amo": "아모데이가", "beng": "요슈아", "race": "경주에", "law": "자연법칙이", "choice": "선택이고,", "all": "모두가"}, "hero": True}, group="race", trans="dissolve")

# 87 — (같은 장면, 트랙은 갈림길만 남아 어둡게) 짧은 인용 두 줄 → 'They can.' 금빛
put(87, [
    I("shade", 0, side="all", a=0.55, span=1.0, **{"in": "fade"}, dur=1.0),   # 같은 그림판에서 이어지는 자리: 바로 켜면 한 프레임에 화면이 어두워짐(18:55 튐)
    sans(0.3, "“They've told us they would slow down if they could.”", 960, 300, size=50, color=LIGHT),
    label(0.7, "할 수만 있다면 늦추겠다고 말해 왔다", 960, 385, size=48, color=GRAYT),
    I("text", "can", s="They can.", x=960, y=590, size=150, font="serif", color=GOLDT, enter="fade", dur=0.8, dt=-0.6),
    label("can", "그들은 할 수 있다", 960, 700, size=56, color=LIGHT, dt=-0.2),
], {"cue": {"told": "그들은", "can": "있습니다."}, "hero": True}, group="race")

# 90 — 올트먼 실사(2025 사진, CC BY) 어둡게 + 다른 처방 '조금씩 내놓기': 문에서 빛 꾸러미가 하나씩 나가 사람 점들이 조금씩 밝아짐
put(90, [
    cine(0, 470, 440, 860, 880, img="altman25", zoom=(1.6, 1.72), fx=0.47, fy=0.25, feather=0.22, fin=0.8, grade="saturate(0.6) brightness(0.72) contrast(1.12)"),
    label(0.5, "샘 올트먼 · 2025년 사진", 470, 820, size=40, color=CAP),
    label(0.3, "또 다른 처방 · 올트먼 「Reflections」 (2025.1)", 1350, 110, size=42, color=GRAYT),
    word("way", "조금씩 내놓기", 1350, 230, size=90, color=GOLDT),
    N("drip", 0.6, x=1350, y=450, W=640, go="way", n=6, every=0.9),
    label("soc", "사회가 함께 적응하도록", 1350, 635, size=46, color=LIGHT),
    sans("soc", "“iteratively and gradually releasing it", 1350, 712, size=36, color=GRAYT, dt=0.3),
    sans("soc", "into the world, giving society time", 1350, 756, size=36, color=GRAYT, dt=0.5),
    sans("soc", "to adapt and co-evolve …”", 1350, 800, size=36, color=GRAYT, dt=0.7),
    src(0, "Photo: Steve Jurvetson, CC BY 2.0 · 글: Sam Altman, 'Reflections' (2025.1)"),
], {"cue": {"alt": "올트먼은", "way": "조금씩", "soc": "사회가"}, "hero": True}, trans="dissolve")

# 94 — 결론 (판정 없이): 트랙 위 여러 불빛 · '절차로'에 트랙 바깥 빈 심판석에 빛이 떨어짐
put(94, [
    space(0, seed=94, drift=2, a=0.6, n=300),
    N("track", 0, x=860, y=580, rx=600, ry=180, run=5, seat="proc", sx=780, sy=-40, draw=1.4),
    label(0.3, "같은 위험 · 다른 처방", 960, 110, size=50, color=GRAYT, out="fast", odur=0.4),
    word("fast", "누가 더 빠르냐", 960, 130, size=84, color=LIGHT, dt=-0.4, out="proc", odur=0.4),
    word("proc", "누가, 어떤 절차로 정하나", 960, 130, size=88, color=GOLDT, dt=0.2),
    label("proc", "아직 비어 있는 자리", 1600, 820, size=40, color=GRAYT, dt=0.8),
], {"cue": {"rx": "처방은", "fast": "빠르냐만이", "proc": "절차로"}}, trans="dissolve")

# ===================================================================================== 결말 — 첫 장면 회수 · 열린 질문
# 95 — 콜드 오픈 k5 의 별하늘과 전파 망원경(담당 a 조각, 같은 자리) → 신호는 나가도 답이 없음 → 망원경 자리에 k2 의 헌법 두루마리 + 'I wish we had the aliens’ answer'
put(95, [
    space(0, seed=37, drift=3, a=0.9),
    G("nxana_scope", 0, x=470, y=820, sc=1.2, sig="ans", draw=1.4, out="safe", odur=1.0),
    label(0.4, "다시, 「콘택트」의 그 질문", 1250, 120, size=48, color=GRAYT),
    sans("wish", "“I wish we had the aliens’ answer to guide us.”", 1250, 230, size=44, color=LIGHT),
    label("wish", "아모데이 「기술의 사춘기」 (2026.1)", 1250, 300, size=40, color=GRAYT, dt=0.3),
    label("none", "그 답이 없는 지금", 1250, 420, size=56, color=LIGHT),
    G("nxana_scroll", "safe", x=470, y=560, w=300, h=380, dur=1.6),
    word("safe", "안전", 1250, 590, size=130, color=GOLDT),
    label("const", "AI에게 가르칠 헌법을 직접 쓰는 회사", 1250, 710, size=50, color=LIGHT),
    src(0.2, "Dario Amodei, 'The Adolescence of Technology' (2026.1) — 문장 인용 · 영화 장면은 쓰지 않음"),
], {"cue": {"con": "「콘택트」의", "wish": "외계", "ans": "답이", "none": "없는", "safe": "안전을", "const": "헌법을"}, "hero": True}, trans="dissolve")

# 96 — 어두운 데이터센터 창에 작은 불빛이 하나둘 켜짐(천재들의 나라) · 아래 시간 화살표 '빠르면 1~2년'(금빛) → '훨씬 늦어질 수도'(점선)
put(96, [
    N("dc", 0, x=960, y=590, W=1100, H=300, rows=5, cols=18, go="gen", dur=6, tl="fast", far="late", ty=95, tx=-550, tw=300, fw=780),
    word("gen", "데이터센터 속 천재들의 나라", 960, 120, size=80, color=LIGHT),
    sans("gen", "“a country of geniuses in a datacenter”", 960, 195, size=38, color=GRAYT, dt=0.3),
    label("fast", "빠르면 1~2년", 560, 752, size=50, color=GOLDT),
    label("late", "훨씬 늦어질 수도", 1180, 752, size=50, color=GRAYT),
    sans("late", "“as little as 1–2 years away … considerably further out”", 900, 812, size=36, color=GRAYT, dt=0.4),
    src(0.2, "Dario Amodei, 'The Adolescence of Technology' (2026.1) — 문장 인용"),
], {"cue": {"gen": "'데이터센터", "fast": "빠르면", "late": "훨씬"}, "hero": True}, bg="blueprint", trans="dissolve")

# 97 — Q9 열린 질문 (양자택일·참여 유도 없음): 콜드 오픈 k6 의 경주로(담당 a 조각, 꼬리표 없이) · 트랙 밖 빈 심판석 · 별 하나가 희미하게
put(97, [
    space(0, seed=97, drift=1.5, a=0.7, n=380),
    G("nxana_track", 0, x=960, y=930, vy=-590, lead=0.5, tag=False),
    N("seat", 0.6, x=1680, y=640, at=0.6, star="who", stx=0, sty=-460),
    label(0.2, "기술의 사춘기를 지나는 동안", 960, 100, size=50, color=GRAYT),
    word("speed", "이 경주의 속도는", 960, 200, size=84, color=LIGHT),
    word("who", "누가 정해야 할까요?", 960, 305, size=96, color=GOLDT),
], {"cue": {"speed": "경주의", "who": "누가"}}, trans="dissolve")
