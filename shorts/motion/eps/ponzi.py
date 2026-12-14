"""실사 다큐 모드(cine) 시안 · 폰지 — 자기 이름이 사기가 된 남자 (가로 16:9, 시안 약 2분 반 = 콜드 오픈 + 제목 + 목차 + 1장 앞부분).

사용자 요청 (2026-10-20): 도파민경제학 '실화 사기' 롱폼 같은 방식으로, 더 높은 완성도로 15~20분 롱폼. → 먼저 시안.
그림체 cine (어두운 무대 · 화면 가득 사진 · 영화 색보정), 음악 noir (D단조 60bpm, 아주 작게), 개미 없음 (mascot False).

숫자·사실 근거 (조사 2026-10-20, scratchpad research.md 의 사실 번호 — 확인 못 한 숫자는 쓰지 않음):
  [대법원] Cunningham v. Brown, 265 U.S. 1 (1924.4.28 판결, 태프트 대법원장): 1919.12 밑천 150달러 · 서면 약속 90일에 100달러당 150달러,
    실제로는 45일 만에 전액 지급 · 8개월 동안 받은 현금 9,582,000달러 · 7월 1일 무렵 일주일에 약 100만 달러 ·
    "He was always insolvent, and became daily more so, the more his business succeeded." · "He made no investments of any kind …"
  [스미소니언] 'In Ponzi We Trust' (1998, 2021 갱신): 1903.11.15 S.S. 밴쿠버호 보스턴 도착 · '현금 2.50달러와 100만 달러의 희망'(뉴욕 타임스) ·
    카드 사기꾼에게 털림 · 뉴욕 식당·플로리다 간판 칠 · 7.24 보스턴 포스트 1면 제목 · 7.26 아침 줄 (폰지 자서전 회고 → '훗날 떠올렸다'로 말함)
  [EW 7/30] 〈The Evening World〉 1면: 본사는 '방 두 칸, 직원 열두 명' · 'WON'T REVEAL SECRET OF RICHES'
  [EW 8/12]·[부사이러스 8/12]·[트리뷴 8/13]: 1920.8.12(목) 자수·체포 (7.26 + 17일) · 〈오그던〉·〈워싱턴 타임스〉 8/11 전과 보도
  [사이드도어] 스미소니언 팟캐스트 (저코프 2005 참고): 1907 몬트리올 자로시 은행, 다른 은행 3%일 때 6%, 새 예금으로 이자 · [브래틀버러 8/11]
    캐나다 통신: 자로시 은행 1908년 파산, 자로시는 달아났다가 멕시코시티에서 송환
  오늘 돈: 미 노동통계국 CPI-U 1920 = 20.042 → 2025 = 321.943 (16.06배) · FRED 환율 2026-10-16 1,334.03원
  피한 말: '4만 명'(추정 → '수만 명') · '1,500만 달러를 벌었다'(어음 액면) · '쿠폰 61달러'(전기 작가 전언) · 배런의 '1억 6천만 장' · 출생지·나이
"""

from __future__ import annotations

from ..paper import pbeat
from ._kit import I, kin, title_card

WHITE, GRAY, DIM, RED, YEL = "#ffffff", "#c9ccd3", "#8b919c", "#e0383c", "#ffd84a"
P = "assets/img/pz_"
IMAGES = {k: P + v for k, v in {
    "portrait": "portrait_bain.jpg", "ew30": "ew0730_banner.jpg", "ew30c": "ew0730_16m.jpg", "ew30f": "ew0730_full.jpg",
    "ew12": "ew0812_banner.jpg", "ew12c": "ew0812_owes.jpg", "ew12f": "ew0812_full.jpg", "bucy": "bucyrus0812.jpg",
    "ogb": "ogden0811_banner.jpg", "ogpast": "ogden0811_past.jpg", "ogphoto": "ogden0811_photo.jpg",
    "wtjail": "wt0811_jail.jpg", "wtf": "wt0811_full.jpg", "ship": "franconia_boston_1911.jpg", "harbor": "boston_harbor_1906.jpg",
    "steer": "steerage_1907.jpg", "mtl": "montreal_stjames_1906.jpg"}.items()}

ITA, BOS, NYC, FLA = (12.5, 42.5), (-71.06, 42.36), (-74.0, 40.71), (-81.4, 28.5)
MTL, MEX = (-73.57, 45.50), (-99.13, 19.43)
# ---------------------------------------------------------------- 숫자 (대법원 판결문 · 노동통계국 · FRED 에서 계산)
CASH = 9_582_000                       # 8개월 동안 받은 현금 [대법원]
WEEK = 1_000_000                       # 7월 1일 무렵 일주일에 들어온 돈 [대법원]
CPI = 321.943 / 20.042                 # 1920 → 2025 물가 (CPI-U 연평균)
KRW = 1334.03                          # 2026-10-16 원/달러
WEEK_KRW = WEEK * CPI * KRW            # 매주 약 214억 원
CASH_KRW = CASH * CPI * KRW            # 약 2,053억 원
assert round(CPI, 2) == 16.06 and round(WEEK_KRW / 1e8) == 214 and round(CASH_KRW / 1e8) == 2053
assert (8 - 7) * 31 + 12 - 26 == 17    # 7월 26일 → 8월 12일


def news(img, t, x, y, w, ar, rot=0.0, **kw):
    """신문 오린 조각 (사진 틀 없이 종이 그대로). ar = 세로/가로."""
    return I("photo", t, img=img, x=x, y=y, w=w, h=round(w * ar), frame="none", rot=rot, kbz=False, **kw)


def ponzi() -> dict:
    beats = [
        # ---------------------------------------------------------------- 콜드 오픈: 1920년 7월 26일의 줄
        pbeat(5, "1920년 7월 26일 월요일 아침,| 미국 보스턴 스쿨 스트리트.",
              {"kind": "items", "group": "q", "drift": 0.04, "items": [
                  I("ponzi_queue", 0, x=960, y=440, dur=13.0),
                  I("text", 0.2, s="1920년 7월 26일 · 보스턴", x=1400, y=196, size=50, font="sans", weight=700, color=WHITE, enter="type", cps=16),
              ]}, hook=True, mus="hook", amb=("crowd", 0.2), cam=[(0.4, 960, 430, 1.08, 4.0)]),
        pbeat(8, "이 남자는 훗날 그날 아침을 이렇게 떠올렸습니다.| '네 줄로 선 줄이 시청 별관에서부터| 계단을 올라, 복도를 따라,| 내 사무실까지 이어졌다.'",
              {"kind": "items", "group": "q", "items": [
                  news("ogphoto", 0.1, 1640, 470, 300, 1948 / 851, rot=0.02, enter="fade", out="annex"),
                  I("text", "four", s="네 줄로", x=1250, y=330, size=50, font="sans", weight=700, color=YEL, enter="fade"),
                  I("rect", "office", x=1230, y=521, w=340, h=160),
              ]}, mus="setup", cue={"annex": "시청", "four": "네", "office": "사무실까지"},
              cam=[("annex", 820, 300, 1.2, 1.2), ("office", 1180, 500, 1.3, 1.0)]),
        pbeat(5, "사람들을 부른 건 단 하나의 약속.| 45일만 맡기면| 50%를 얹어 준다는 것이었습니다.",
              {"kind": "items", "trans": "dissolve", "items": [
                  I("still", 0, img="ew30f", x=960, y=440, enter="none", fit="cover", zoom=[1.15, 1.3], pan=[[0.5, 0.18], [0.5, 0.32]], kb=8),
                  I("shade", 0, side="all", a=0.66),
                  I("text", 0.1, s="단 하나의 약속", x=960, y=200, size=54, font="sans", weight=700, color=GRAY),
                  kin("*45일*만 / 맡기면", "d45", x=960, y=380, size=150),
                  kin("~+50%~", "p50", x=960, y=640, size=200),
              ]}, hook=True, hook_cue="d45", mus="build1", cue={"d45": "45일만", "p50": "50%를"}, shake=[("p50", 0.5)]),
        pbeat(5, "이틀 전, 보스턴 포스트 1면엔| 이런 제목이 실렸습니다.| '석 달 안에 돈을 두 배로.'",
              {"kind": "items", "trans": "dissolve", "items": [
                  I("clip", 0, x=640, y=450, w=920, h=600, rot=-0.02, enter="fade", mast="THE BOSTON POST", ms=40,
                    date="BOSTON, SATURDAY, JULY 24, 1920", head="DOUBLES THE MONEY\nWITHIN THREE MONTHS", hs=72,
                    sub="50 Per Cent Interest Paid in 45 Days by Ponzi"),
                  I("rect", "dbl", x=640, y=392, w=900, h=190),
                  I("text", 0.3, s="〈보스턴 포스트〉 1920년 7월 24일", x=1420, y=250, size=42, font="sans", weight=700, color=GRAY),
                  I("text", "dbl", s="“석 달 안에", x=1420, y=420, size=84, color=WHITE),
                  I("text", "dbl", dt=0.2, s="돈을 두 배로”", x=1420, y=530, size=84, color=WHITE),
                  I("text", 0.5, s="1면 제목을 다시 짠 화면", x=1420, y=690, size=36, font="sans", weight=500, color=DIM),
              ]}, cue={"dbl": "'석"}, cam=[("dbl", 900, 420, 1.05)]),
        pbeat(7, "방 두 칸짜리 사무실에 직원은 열두 명.| 그런데 그해 7월,| 이곳으로 들어온 돈은| 일주일에 약 100만 달러였습니다.",
              {"kind": "items", "trans": "dissolve", "items": [
                  news("ew30", 0, 960, 214, 1700, 340 / 5090, enter="fade"),
                  news("ew30c", 0.1, 560, 560, 640, 1160 / 1310, rot=-0.02, enter="fade"),
                  I("text", 0.3, s="방 2칸 · 직원 12명", x=1380, y=380, size=64, color=WHITE),
                  I("text", 0.5, s="〈이브닝 월드〉 1920년 7월 30일 1면", x=1380, y=455, size=36, font="sans", weight=500, color=DIM),
                  I("num", "mil", v=WEEK, v0=0, pre="$", x=1380, y=620, size=130, color=YEL, roll=1.0),
                  I("text", "mil", dt=0.3, s="일주일 동안 들어온 돈", x=1380, y=720, size=44, font="sans", weight=700, color=GRAY),
              ]}, cue={"mil": "100만"}),
        pbeat(4, "오늘 돈으로 치면,| 매주 200억 원이 넘습니다.",
              {"kind": "items", "trans": "dissolve", "items": [
                  I("text", 0.05, s="$1,000,000", x=960, y=230, size=110, color=WHITE),
                  I("text", 0.3, s="× 16.06  (1920 → 2025 미국 물가)", x=960, y=330, size=48, font="sans", weight=600, color=GRAY),
                  I("text", 0.55, s="× 1,334원  (2026년 10월 16일 환율)", x=960, y=400, size=48, font="sans", weight=600, color=GRAY),
                  I("rule", 0.8, x=960, y=455, w=900, width=4),
                  I("num", "won", v=round(WEEK_KRW, -8), v0=0, fmt="kr", pre="약 ", suf=" 원", x=960, y=610, size=170, color=YEL, roll=0.9),
                  I("text", "won", dt=0.6, s="매주", x=960, y=730, size=60, font="sans", weight=800, color=WHITE),
              ]}, hook=True, hook_cue="won", cue={"won": "200억"}, shake=[("won", 0.4)]),
        pbeat(6, "그의 이름은 찰스 폰지.| 오늘날 '폰지 사기'라는 말에| 이름을 남긴, 바로 그 사람입니다.",
              {"kind": "items", "trans": "dissolve", "items": [
                  I("still", 0, img="portrait", x=960, y=440, enter="none", fit="contain", cx=-430, zoom=[1, 1.06]),
                  I("text", 0.3, s="‘폰지 사기’", x=1400, y=340, size=110, color=WHITE),
                  I("text", 0.6, s="Ponzi scheme", x=1400, y=450, size=56, font="sans", weight=600, color=GRAY),
                  I("lower", "name", s="찰스 폰지", sub="이탈리아 출신 이민자 · 1920년 보스턴", x=1060, y=760),
                  I("rect", "word", x=1400, y=310, w=640, h=150),
              ]}, cue={"name": "찰스", "word": "사기'라는"}, mus="setup"),
        pbeat(4, "그런데 17일 뒤,| 미국 신문들의 1면이 일제히 바뀝니다.",
              {"kind": "items", "trans": "black", "items": [
                  I("text", 0.1, s="1920년 8월 12일", x=960, y=190, size=52, font="sans", weight=800, color=RED, enter="type", cps=14),
                  news("ew12", "d17", 960, 340, 1560, 830 / 5380, rot=-0.01, enter="pop"),
                  news("wtjail", "papers", 400, 600, 250, 1740 / 720, rot=-0.03, enter="pop"),
                  news("ogb", "papers", 900, 520, 1000, 377 / 3430, rot=0.015, enter="pop", dt=0.35),
                  news("ew12c", "all", 1460, 600, 600, 1100 / 1270, rot=0.03, enter="pop"),
              ]}, hook=True, hook_cue="d17", mus="tension", cue={"d17": "17일", "papers": "신문들의", "all": "일제히"},
              shake=[("d17", 0.5)], sfx=[{"cue": "d17", "type": "thud", "gain": 0.5}, {"cue": "papers", "type": "thud", "gain": 0.35},
                                          {"cue": "all", "type": "thud", "gain": 0.4}], cam=[("d17", 960, 460, 1.05, 2.5)]),
        pbeat(6, "그리고 4년 뒤, 미국 연방대법원은| 판결문에 이렇게 적습니다.| '그는 어떤 투자도 하지 않았다.'",
              {"kind": "items", "trans": "dissolve", "group": "court", "items": [
                  I("ponzi_opinion", 0, x=600, y=440, enter="fade", rot=-0.015, hl=[[6, "none"]]),
                  I("text", 0.3, s="미국 연방대법원 · 1924년 4월 28일", x=1420, y=220, size=42, font="sans", weight=700, color=GRAY),
                  I("text", "none", s="“그는 어떤 투자도", x=1420, y=420, size=78, color=WHITE, out="end"),
                  I("text", "none", dt=0.2, s="하지 않았다”", x=1420, y=520, size=78, color=WHITE, out="end"),
              ]}, hook=True, hook_cue="none", mus="stop", mus_cue="quote", mus_extra=[("drop", "none")],
              cue={"quote": "판결문에", "none": "'그는"}, cam=[("none", 900, 440, 1.04)]),
        pbeat(6, "'그는 언제나 파산 상태였고,| 사업이 잘될수록| 날마다 더 깊이 파산했다.'",
              {"kind": "items", "group": "court", "items": [
                  I("ponzi_opinion", 0, x=600, y=440, enter="none", rot=-0.015, hl=[[6, -9], [5, 0.1]]),   # 앞 비트 지면 위에 그대로 겹쳐 그림
                  kin("언제나 / 파산 상태", 0.1, x=1420, y=400, size=96, out="more"),
                  kin("사업이 잘될수록 / ~더 깊이~ 파산", "more", x=1420, y=470, size=92, maxW=820),
              ]}, cue={"more": "사업이"}),
        pbeat(8, "8개월 동안 사람들이 맡긴 현금 958만 달러,| 오늘 돈 약 2천억 원은 어디로 갔을까요?| 그리고 수만 명은 왜| 아무것도 의심하지 않았을까요?",
              {"kind": "items", "trans": "dissolve", "items": [
                  I("still", 0, img="ew12f", x=960, y=440, enter="none", fit="cover", zoom=[1.1, 1.25], pan=[[0.5, 0.1], [0.5, 0.2]], kb=9),
                  I("shade", 0, side="all", a=0.7),
                  I("num", 0.2, v=CASH, v0=0, pre="$", x=960, y=300, size=130, color=WHITE, roll=1.2),
                  I("num", "krw", v=round(CASH_KRW, -8), v0=0, fmt="kr", pre="≈ ", suf=" 원", x=960, y=430, size=90, color=YEL, roll=0.8),
                  kin("왜 아무도 / ~의심하지~ 않았나", "why", x=960, y=640, size=96),
              ]}, mus="tension", cue={"krw": "2천억", "why": "왜"}),
        # ---------------------------------------------------------------- 제목 · 목차
        pbeat(6, "오늘의 이야기는, 자기 이름이| 사기의 한 종류가 되어 버린 남자,| 찰스 폰지의 이야기입니다.",
              {"kind": "items", "trans": "black", "items": [
                  I("ponzi_coupon", 0, x=960, y=440, s=1.9, rot=-0.08, alpha=0.1, enter="fade", dur=1.0),
                  I("text", 0.1, s="실화 다큐 · 1920년 보스턴", x=960, y=230, size=46, font="sans", weight=700, color=RED, enter="fade", dur=0.6),
                  I("text", 0.3, s="폰지", x=960, y=500, size=240, color=WHITE, enter="wipe", w=900),
                  I("rule", 0.9, x=960, y=575, w=560, width=5),
                  I("text", 1.1, s="자기 이름이 사기가 된 남자", x=960, y=680, size=56, font="sans", weight=500, color=GRAY, enter="type", cps=14),
                  I("sweep", "name", x=960, y=440, w=1000, h=360, a=0.35),
              ]}, hook=True, hook_cue="name", mus="hook", cue={"name": "찰스"}),
        pbeat(4, "이야기는 여섯 장으로 나눠| 따라가 보겠습니다.",
              {"kind": "items", "trans": "dissolve", "items": [
                  I("text", 0.1, s="오늘의 이야기", x=960, y=190, size=46, font="sans", weight=700, color=GRAY, enter="fade"),
                  *[I("text", round(0.2 + 0.18 * i, 2), s=f"{i + 1:02d}", x=330 if i < 3 else 1050, y=330 + (i % 3) * 170, size=52, font="sans",
                      weight=800, color=RED, align="left", enter="fade") for i in range(6)],
                  *[I("text", round(0.25 + 0.18 * i, 2), s=name, x=430 if i < 3 else 1150, y=332 + (i % 3) * 170, size=64, color=WHITE,
                      align="left", enter="fade") for i, name in enumerate(["2달러 50센트", "작은 종이 한 장", "마법사의 여름",
                                                                              "줄의 방향이 바뀌다", "무너지는 2주", "그 뒤"])],
              ]}),
        # ---------------------------------------------------------------- 1장 · 2달러 50센트
        pbeat(3, "1장, 2달러 50센트.",
              {"kind": "items", "trans": "black", "items": title_card("1장", "2달러 50센트", "1903년 11월 15일 · 보스턴 항구", sub_cue=0.9)},
              chap="1장 · *2달러 50센트*", hook=True, mus="setup"),
        pbeat(7, "1903년 11월 15일,| 이탈리아에서 온 한 청년이| 증기선 밴쿠버호에서 내립니다.| 도착한 곳은 미국 보스턴.",
              {"kind": "items", "trans": "dissolve", "items": [
                  I("map", 0, proj={"lon0": -30.0, "lat0": 42.0, "kx": 15}, hi=[{"iso": "ITA", "color": "#b3121f", "t": 0.2},
                                                                                {"iso": "USA", "color": "#4a5a73", "t": "bos"}],
                    pins=[{"lon": ITA[0], "lat": ITA[1], "t": 0.3, "label": "이탈리아"},
                          {"lon": BOS[0], "lat": BOS[1], "t": "bos", "label": "보스턴"}],
                    routes=[{"pts": [list(ITA), [8, 38], [-6, 36], [-40, 40], list(BOS)], "t": "ship", "dur": 3.0}]),
                  I("text", 0.3, s="1903년 11월 15일", x=1380, y=200, size=56, font="sans", weight=800, color=WHITE),
                  I("text", 0.5, s="증기선 S.S. 밴쿠버호", x=1380, y=280, size=44, font="sans", weight=600, color=GRAY),
              ]}, cue={"ship": "증기선", "bos": "보스턴."}, amb=("sea", 0.12), cam=[("bos", 760, 420, 1.12, 1.6)]),
        pbeat(6, "주머니에 남은 돈은 *2달러 50센트*.| 배에서 카드 도박으로| 나머지를 다 잃었다고 했죠.",
              {"kind": "items", "trans": "dissolve", "items": [
                  I("footage", 0, x=960, y=440, w=1980, h=900, frame="none", tint=0.12, enter="none",
                    clip="edison1903_ship", seq=[["edison1903_ship", 2.6], ["edison1903_deck", 2.6], ["edison1903_first", 3.0]]),
                  I("shade", 0, side="right", a=0.78, span=0.62),
                  I("text", 0.3, s="주머니에 남은 돈", x=1450, y=270, size=50, font="sans", weight=700, color=GRAY),
                  I("num", "d250", v=2.5, v0=0, dec=2, pre="$", x=1450, y=460, size=220, color=WHITE, roll=0.9),
                  I("text", "card", s="배 위 카드 도박으로 다 잃음", x=1450, y=610, size=46, font="sans", weight=700, color=YEL),
                  I("text", 0.5, s="1903년 이민자 도착 장면 · 뉴욕 엘리스섬 (에디슨 영화사)", x=1270, y=800, size=36, font="sans", weight=500, color=DIM),
              ]}, hook=True, hook_cue="d250", cue={"d250": "2달러", "card": "카드"}, amb=("sea", 0.14)),
        pbeat(8, "훗날 그는 뉴욕 타임스에 이렇게 말합니다.| '나는 현금 2달러 50센트와| 100만 달러어치 희망을 안고 이 나라에 왔다.| 그 희망은 한 번도 나를 떠난 적이 없다.'",
              {"kind": "items", "trans": "dissolve", "items": [
                  I("still", 0, img="harbor", x=960, y=440, enter="none", fit="cover", zoom=[1.05, 1.15], pan=[[0.4, 0.45], [0.6, 0.45]], kb=8),
                  I("shade", 0, side="all", a=0.6),
                  I("text", 0.2, s="“", x=330, y=330, size=260, color=RED, enter="fade"),
                  I("text", 0.3, s="나는 현금 2달러 50센트와", x=960, y=330, size=68, color=WHITE, enter="fade"),
                  I("text", "q2", s="100만 달러어치 희망을 안고 이 나라에 왔다.", x=960, y=430, size=68, color=WHITE, enter="fade"),
                  I("text", "q3", s="그 희망은 한 번도 나를 떠난 적이 없다.", x=960, y=530, size=68, color=YEL, enter="fade"),
                  I("text", 0.4, s="— 찰스 폰지, 〈뉴욕 타임스〉 인터뷰", x=1250, y=650, size=40, font="sans", weight=600, color=GRAY),
                  I("text", 0.6, s="보스턴 항구 · 1906년", x=1560, y=790, size=36, font="sans", weight=500, color=DIM),
              ]}, cue={"q2": "100만", "q3": "희망은"}, amb=("sea", 0.12)),
        pbeat(7, "그 뒤 몇 해 동안| 그는 미국 동부를 떠돌았습니다.| 식당에서 접시를 치우고, 간판을 칠하며,| 이 일 저 일을 전전했죠.",
              {"kind": "items", "trans": "dissolve", "items": [
                  I("map", 0, proj={"lon0": -70.0, "lat0": 37.0, "kx": 30},
                    pins=[{"lon": BOS[0], "lat": BOS[1], "t": 0.2, "label": "보스턴"},
                          {"lon": NYC[0], "lat": NYC[1], "t": 0.3, "label": "뉴욕", "dx": -90, "dy": 10},
                          {"lon": FLA[0], "lat": FLA[1], "t": 0.4, "label": "플로리다"}],
                    routes=[{"pts": [list(BOS), list(NYC)], "t": "east", "dur": 1.2}, {"pts": [list(NYC), [-77, 34], list(FLA)], "t": "sign", "dur": 1.4}]),
                  I("text", 0.3, s="뉴욕 · 식당 종업원", x=1420, y=300, size=58, color=WHITE, enter="fade"),
                  I("text", 0.5, s="플로리다 · 간판 칠", x=1420, y=420, size=58, color=WHITE, enter="fade"),
                  I("text", 0.7, s="동부 해안 · 잡일", x=1420, y=540, size=58, color=WHITE, enter="fade"),
                  I("rect", "dish", x=1420, y=282, w=560, h=96),
                  I("rect", "sign", x=1420, y=402, w=560, h=96),
              ]}, cue={"east": "동부를", "dish": "식당에서", "sign": "간판을"}),
        pbeat(7, "1907년, 그는 캐나다 몬트리올로 건너갑니다.| 이탈리아 이민자를 상대하던 작은 은행,| 루이지 자로시의 은행에서 일하게 되죠.",
              {"kind": "items", "trans": "dissolve", "items": [
                  I("still", 0, img="mtl", x=960, y=440, enter="none", fit="contain", cx=-400, zoom=[1, 1.1]),
                  I("text", 0.2, s="1907년", x=1380, y=260, size=120, color=WHITE),
                  I("text", 0.4, s="캐나다 몬트리올", x=1380, y=370, size=56, font="sans", weight=700, color=GRAY),
                  I("lower", "bank", s="자로시 은행 (Banco Zarossi)", sub="몬트리올 · 이탈리아 이민자 상대", x=1000, y=720),
                  I("text", 0.6, s="몬트리올 생자크 거리 · 1906년", x=560, y=808, size=36, font="sans", weight=500, color=DIM),
              ]}, hook=True, hook_cue="mtl", cue={"mtl": "몬트리올로", "bank": "루이지"}, amb=("street", 0.14)),
        pbeat(5, "이 은행은 예금 이자로 *연 6%*를 줬습니다.| 다른 은행이 3%를 줄 때였죠.",
              {"kind": "items", "trans": "dissolve", "items": [
                  I("text", 0.1, s="예금 이자 (1년)", x=960, y=200, size=50, font="sans", weight=700, color=GRAY),
                  I("bar", 0.2, x=760, y=700, w=260, h=210, color="#5b6370", label="다른 은행", val="3%", vs=72, ls=48, lw=420),
                  I("bar", "six", x=1160, y=700, w=260, h=420, color=RED, label="자로시 은행", val="6%", vs=96, ls=48, lw=420),
                  I("text", "six", dt=0.6, s="두 배", x=1500, y=360, size=110, color=YEL, enter="pop"),
              ]}, cue={"six": "연"}),
        pbeat(5, "그런데 폰지는 곧 알게 됩니다.| 그 이자가 어디서 나오고 있었는지.",
              {"kind": "items", "trans": "dissolve", "group": "flow", "items": [
                  I("ponzi_flow", 0, x=960, y=420, s=1.05, b="자로시 은행", bs="이자 연 6%", la="예금", lb="이자"),
                  I("text", "where", s="?", x=1600, y=320, size=200, color=YEL, enter="pop", out="end"),
              ]}, mus="stop", mus_cue="where", cue={"where": "어디서"}),
        pbeat(7, "새로 들어온 예금이었습니다.| 나중에 온 사람의 돈으로| 먼저 온 사람에게 이자를 주고 있었던 거죠.",
              {"kind": "items", "group": "flow", "items": [
                  I("ponzi_flow", "old", x=960, y=420, s=1.05, only2=True, lb="이자"),
                  kin("*새 돈으로* 옛 이자를", "new", x=960, y=770, size=88, step=0.3),
              ]}, hook=True, hook_cue="new", mus="drop", mus_cue="new", cue={"new": "새로", "old": "먼저"}, shake=[("new", 0.4)]),
        pbeat(7, "1908년, 은행은 결국 무너졌고,| 자로시는 손님들의 돈을 챙겨 멕시코로 달아났다가| 붙잡혀 돌아왔습니다.",
              {"kind": "items", "trans": "dissolve", "items": [
                  I("map", 0, proj={"lon0": -86.0, "lat0": 33.0, "kx": 13},
                    pins=[{"lon": MTL[0], "lat": MTL[1], "t": 0.2, "label": "몬트리올"}, {"lon": MEX[0], "lat": MEX[1], "t": "mex", "label": "멕시코시티"}],
                    routes=[{"pts": [list(MTL), [-88, 36], list(MEX)], "t": "run", "dur": 2.0, "icon": "moneybag", "is": 0.4}]),
                  I("text", 0.3, s="1908년", x=1420, y=230, size=64, font="sans", weight=800, color=GRAY),
                  I("text", "fall", s="은행 파산", x=1420, y=340, size=96, color=RED, enter="pop"),
                  I("text", "run", s="주인은 손님 돈을 들고 도주", x=1420, y=450, size=50, font="sans", weight=700, color=WHITE, enter="fade"),
                  I("text", "back", s="→ 멕시코시티에서 송환", x=1420, y=530, size=50, font="sans", weight=700, color=YEL, enter="fade"),
              ]}, cue={"fall": "무너졌고,", "run": "챙겨", "mex": "멕시코로", "back": "붙잡혀"}, mus="build2", mus_cue="fall"),
        pbeat(5, "그리고 폰지는 이 장면을| 평생 잊지 않았습니다.",
              {"kind": "items", "trans": "dissolve", "items": [
                  I("still", 0, img="portrait", x=960, y=440, enter="none", fit="contain", cx=-380, zoom=[1, 1.16], kb=6),
                  I("text", 0.4, s="13년 뒤, 1920년 8월 신문", x=1360, y=220, size=46, font="sans", weight=700, color=GRAY),
                  news("ogpast", 0.7, 1360, 525, 320, 1391 / 874, rot=0.02, enter="fade"),
                  I("text", "never", dt=0.8, s="다음 장 · 작은 종이 한 장", x=1360, y=820, size=40, font="sans", weight=600, color=DIM, enter="fade"),
              ]}, mus="outro", cue={"never": "평생"}),
    ]
    yt_title = "자기 이름이 사기가 된 남자, 찰스 폰지 (시안)"
    desc = f"""[시안] 실사 다큐 모드 · 폰지 사기의 원조 찰스 폰지 (콜드 오픈 + 1장 앞부분)

자료 (확인한 숫자, 기준일 2026년 10월 20일)
- 8개월 동안 받은 현금 9,582,000달러, 7월 1일 무렵 일주일에 약 100만 달러, "그는 어떤 투자도 하지 않았다", "그는 언제나 파산 상태였고 사업이 잘될수록
  날마다 더 깊이 파산했다" (미국 연방대법원 Cunningham v. Brown, 265 U.S. 1, 1924년 4월 28일 판결)
- 오늘 돈 환산: 미 노동통계국 소비자물가지수(CPI-U) 1920 → 2025 {CPI:.2f}배, 2026년 10월 16일 환율 1달러 = 1,334.03원 (FRED)
  → 일주일 100만 달러 ≈ {WEEK_KRW / 1e8:,.0f}억 원, 현금 958만 달러 ≈ {CASH_KRW / 1e8:,.0f}억 원
- 1903년 11월 15일 S.S. 밴쿠버호로 보스턴 도착, "현금 2달러 50센트와 100만 달러어치 희망"(뉴욕 타임스 인터뷰), 7월 24일 보스턴 포스트 1면 제목,
  7월 26일 아침의 줄(폰지 자서전 회고) (스미소니언 매거진 'In Ponzi We Trust')
- 본사 '방 두 칸, 직원 열두 명' (〈The Evening World〉 1920년 7월 30일 1면), 8월 12일 자수·체포 (〈The Evening World〉·〈Bucyrus Evening Telegraph〉 8월 12일)
- 1907년 몬트리올 자로시 은행 이자 6%(다른 은행 3%), 새 예금으로 이자 지급 (스미소니언 팟캐스트 Sidedoor, 미첼 저코프 『Ponzi's Scheme』 참고) ·
  자로시 은행 1908년 파산, 자로시는 멕시코시티에서 송환 (캐나다 통신, 〈Brattleboro Daily Reformer〉 1920년 8월 11일)
- 신문: 미국 의회도서관 Chronicling America (95년 넘은 미국 신문 = 퍼블릭 도메인)
- 사진·영상: 미국 의회도서관 (이용 제한 없음) — 찰스 폰지 초상(바인 뉴스 서비스), 보스턴 항구 1906, 몬트리올 생자크 거리 1906,
  에디슨 영화사 〈Emigrants Landing at Ellis Island〉 1903 (뉴욕 엘리스섬 시대 화면)
- 지도·쿠폰·판결문·보스턴 포스트 지면·흐름도는 다시 짠 화면. 음악·효과음은 코드로 직접 만듦
"""
    return {"key": "ponzi", "file": "KR_cine_00_ponzi_pilot", "yt_title": yt_title, "desc": desc, "title": ["", ""],
            "images": IMAGES, "geo": "assets/geo/world.json", "beats": beats, "size": [1920, 1080], "page": 30, "hook_gap": 25,
            "footage": ["edison1903_ship", "edison1903_deck", "edison1903_first"],
            "crf": 22, "workers": 3, "style": "cine", "nine": False, "mood": "noir", "mascot": False,
            "voice": "tc_68257f68bc6e3c161ab5078d", "tempo": 1.1, "edge_voice": "ko-KR-HyunsuMultilingualNeural", "edge_rate": "+10%"}


EPISODE = {"ponzi": ponzi}
