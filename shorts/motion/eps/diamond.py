"""롱폼 2편 · 다이아몬드가 비쌌던 진짜 이유 (가로 16:9, 약 6분 반, 그림체: 종이 콜라주, 음악: calm).

풍성함 행동강령(CLAUDE.md) 첫 적용 편: 장면마다 주인공 하나(옛 사진·옛 신문·1950년 영화·지도·데이터)가 처음부터 크게,
말에 맞춰 2~3초마다 주석, 카메라는 늘 흐르고, 장소마다 환경음.

숫자·사실 근거 (조사 2026-10-19, 설명란 txt 에도 적음 — 확인 못 한 숫자는 쓰지 않음):
  Lynden Tribune 1920-10-28 보석상 광고 "The diamond price will never be lowered." (Chronicling America)
  Edahn Golan Diamond Research Q2 2026: 랩그로운 도매가 지수 2018년 7월 이후 −96%
  IDEX 연마 가격지수 2022년 3월 158.39 → 2025년 9월 88.13 (−44%)
  The Big Hole 공식: 1871~1914, 다이아 2,722kg, 흙 2,250만 톤, 1872년 광부 약 5만 명 · 드비어스 연표: 킴벌리 광산 1871년 7월, 설립 1888년 3월,
    1932년 대공황 때 모든 광산 폐쇄, 1939년 첫 미국 광고, 1947년 게러티 'A Diamond Is Forever', 2018년 라이트박스
  Williams 〈The Diamond Mines of South Africa〉(1902): 1889-07-18 수표 £5,338,650 (킴벌리 센트럴 청산인 앞)
  GIA 'Diamond History and Lore': 1900년 무렵 드비어스가 세계 원석 생산의 약 90% (추정) · 유레카(21.25캐럿, 15세 소년, 1860년대 후반)
  Milwaukee Leader 1921-09-20 사설 'DIAMONDS ARE NOT PRECIOUS' (가격을 지키려고 남아공 광산이 문을 닫음)
  Shor, Gems & Gemology 2005: 1993년 CSO 원석 시장 약 80%(금액), 1999년 말 재고 48억 달러
  Epstein, 'Have You Ever Tried to Sell a Diamond?' The Atlantic 1982.2: 1938년 9월 해리 오펜하이머·N.W. 에이어, 1938년 카르텔 다이아의 약 4분의 3이
    미국 약혼반지, 1919년 이후 판매량 50% 감소, 1941년 +55%, 신문 125곳, 고등학교 강연, '영원히' = 되팔지 말 것, 1950년대 말 '필수품',
    1939년 2,300만 → 1979년 21억 달러, 일본 1967년 5% 미만 → 1981년 약 60%, 평균 1캐럿(1939) → 0.28캐럿(1976),
    소매 마진 100~200%, 티파니 반지 10만 달러(1976 구입) 보석상 6곳 현금 제안 0곳(1978), 1.4캐럿 £2,595 → 1주 뒤 최고 £1,000
  NPR Here & Now 2013-07-26: 광고 원음 "How else could two months' salary last forever?" (1980년대)
  National Jeweler 2025-05-12 · GJEPC 2025-05-09: 라이트박스 캐럿당 800달러(2018), 2025년 5월 폐업 발표, 도매가 90% 하락(드비어스 주장),
    CEO 앨 쿡 "$299 in a supermarket"
  The Knot 2026 Real Weddings Study: 미국 약혼반지 랩그로운 61%(2025), 52%(2024), 46%(2023), 12%(2019)
  Anglo American 2025 실적(2026-02-20): 드비어스 EBITDA −5.11억 달러 · 2011년 오펜하이머 지분 40% 51억 달러 ·
    Miningmx/Bloomberg 2026-10: 85% 지분 약 10억 달러 매각 협상 보도(미확정)
  사진·영상: Williams 1902(퍼블릭 도메인) · 미국 의회도서관(이용 제한 없음: 1936 호프 다이아, 1942 보석상, 1943 결혼식, 1900 프리미어 광산) ·
    위키미디어(1902 드비어스 주식 증서 PD) · Chronicling America 신문 4장 · 프렐링거 아카이브 1950 코로넷 영화 2편(Public Domain)
"""

from __future__ import annotations

from ..paper import pbeat
from ._kit import CHALK, GOLD, GRAY, INK, RED, YEL, I, bars, card, chapter, film, kin

GREEN = "#3d7a4f"
# ---------------------------------------------------------------- 숫자 (조사 문서 그대로, 계산은 여기서)
BIG_KG, BIG_TONS_M, MINERS = 2722, 22.5, 50_000
BIG_CT = BIG_KG * 1000 / 0.2                           # 1캐럿 = 0.2g → 1,361만 캐럿
CHEQUE = 5_338_650
SHARE_1900, CSO_1993, STOCK_1999 = 90, 80, 48          # %, %, 억 달러
SALES_1939, SALES_1979 = 0.23, 21.0                    # 억 달러 (2,300만 · 21억)
TIMES = SALES_1979 / SALES_1939                         # 약 91배
JP_1967, JP_1981 = 5, 60
CT_1939, CT_1976 = 1.0, 0.28
LIGHTBOX, SUPER = 800, 299
LGD_DROP = 96
KNOT = [(2019, 12), (2023, 46), (2024, 52), (2025, 61)]
IDEX_PEAK, IDEX_NOW = 158.39, 88.13
IDEX_DROP = round((1 - IDEX_NOW / IDEX_PEAK) * 100)      # 44
EBITDA = 511                                            # 백만 달러 손실
STAKE11 = 51 / 40                                       # 2011년 지분 1% = 1.275억 달러
STAKE26 = 10 / 85                                       # 2026년 보도: 1% ≈ 0.118억 달러
STAKE_DROP = round((1 - STAKE26 / STAKE11) * 100)       # 91
BUY, SELL = 2595, 1000                                  # 파운드
WON = 1329.5                                            # 원/달러 (ECB 2026-10-19)
assert round(BIG_CT / 1e4) == 1361 and round(TIMES) == 91 and IDEX_DROP == 44 and STAKE_DROP == 91
assert round(LIGHTBOX * WON / 1e4) == 106 and JP_1981 // JP_1967 == 12 and round((1 - SELL / BUY) * 100) == 61

ASPECT = {"cable1920": 1.411, "notprecious": 0.994, "harris1956": 0.717, "raises1957": 0.522}
P = "assets/img/dia_"
IMAGES = {
    "cable1920": P + "news_1920_cablegram_price_never_lowered.jpg", "notprecious": P + "news_1921_diamonds_are_not_precious.jpg",
    "harris1956": P + "news_1956_harris_a_diamond_is_forever.jpg", "raises1957": P + "news_1957_debeers_raises_prices.jpg",
    "kopje": P + "kimberley_kopje_jul1871_engraving.jpg", "mine1874": P + "kimberley_mine_1874.jpg",
    "ropes": P + "kimberley_mine_1875_ropes.jpg", "nook": P + "kimberley_mine_nook_1874.jpg", "snow": P + "kimberley_mine_snow_1876.jpg",
    "cheque": P + "debeers_cheque_1889.jpg", "rhodes": P + "rhodes_oxford_student.jpg", "wash": P + "days_diamond_wash.jpg",
    "gravel": P + "sorting_gravel_for_diamonds.jpg", "sorters": P + "diamond_sorters_valuators.jpg", "cleave": P + "diamond_cleaving.jpg",
    "cert": P + "debeers_share_certificate_1902.jpg", "oppen": P + "oppenheimer_amsterdam_1945.jpg", "hope": P + "mclean_hope_diamond_1936.jpg",
    "window": P + "jewelry_window_fstreet_dc_1942.jpg", "toast": P + "wedding_toast_buffalo_1943.jpg",
    "bride": P + "bride_bridesmaids_buffalo_1943.jpg", "premier": P + "premier_diamond_mine_c1900.jpg",
    "excelsior": P + "excelsior_rough_diamond_1893.jpg",
}
FOOT = ["dia_embrace", "dia_checklist", "dia_roses", "dia_garden", "dia_dinner"]
SA = {"lon0": 24.5, "lat0": -29.2, "kx": 62}            # 남아프리카 지도 (킴벌리 근처가 가운데)


def diamond() -> dict:
    jp_n = 20
    beats = [
        # ================================================================ 훅 (0~30초): 1920년 '절대 안 내려간다' → −96% → 드비어스 매물
        pbeat(5, "1920년 미국의 한 보석상 신문 광고.| *다이아몬드 값은 절대 내려가지 않는다.*",
              {"kind": "items", "bg": "desk", "items": [
                  I("newsclip", 0, img="cable1920", x=560, y=450, w=900, enter="big", **{"from": 1.12}),
                  I("marker", "q", dt=0.1, x=735, y=388, w=330, width=30, ma=0.6),
                  I("marker", "q", dt=0.45, x=274, y=414, w=130, width=30, ma=0.6),
                  I("stamp", 0.35, s="1920", x=1000, y=170, r=92, rot=-0.15),
                  kin("다이아몬드 값은 / *절대* 내려가지 / [않는다]", 0.25, x=1480, y=450, size=96, maxW=660, step=0.14),
                  I("gleam", "q", dt=0.6, x=1480, y=280, r=180, n=5, size=1.1),
              ]}, hook=True, mus="hook", cue={"q": "다이아몬드"}, amb=("street", 0.12), prop="dia_gem",
              cam=[(0.0, 700, 430, 1.06, 0.1), ("q", 960, 440, 1.0, 1.4)]),
        pbeat(5, "그런데 지금, 실험실에서 키운 다이아몬드 도매가는| 2018년보다 *96%* 떨어졌습니다.",
              {"kind": "items", "trans": "flash", "items": [
                  I("icon", 0, name="dia_lab", x=470, y=430, s=2.1, enter="big", **{"from": 1.15}),
                  I("gleam", 0.2, x=470, y=390, r=200, n=5, color="#ffd6f0"),
                  card(0.2, 1260, 140, 760, 150, [("실험실 다이아몬드 도매가", 50, "hand", GRAY), ("2018년 7월 → 2026년", 42, "hand", GRAY)], rot=0.02),
                  *bars(0.4, 1000, 800, [(100, "2018.7", INK, "100"), (100 - LGD_DROP, "2026", RED, str(100 - LGD_DROP))], w=170, gap=130, hmax=500, step=0.5),
                  I("num", "n", v=LGD_DROP, v0=0, roll=0.9, pre="−", suf="%", x=1590, y=500, size=190, color=RED, enter="slam"),
              ]}, hook=True, hook_cue="n", cue={"lab": "실험실에서", "n": "96%"}, shake=[("n", 0.8)], quip=("n", "96%?!", 0.4),
              amb=("machine", 0.12), react="shock"),
        pbeat(5, f"천연 다이아몬드 값도 2022년 꼭대기보다 *{IDEX_DROP}%* 내려갔고,| 다이아몬드 왕국 *드비어스*는| 지금 팔려고 내놓은 상태죠.",
              {"kind": "items", "trans": "slide", "bg": "desk", "items": [
                  *bars(0.1, 1250, 760, [(IDEX_PEAK, "2022.3 꼭대기", INK), (IDEX_NOW, "2025.9", RED)], w=190, gap=120, hmax=430, fmt="{:.0f}"),
                  I("text", "n", s=f"−{IDEX_DROP}%", x=1720, y=260, size=120, color=RED, enter="slam", font="serif"),
                  I("photo", "db", img="cert", x=620, y=430, w=920, h=586, rot=-0.03, caption="드비어스 주식 증서 (1902)", enter="drop"),
                  I("stamp", "sell", s="매물", x=860, y=640, r=120, rot=-0.22),
              ]}, hook=True, hook_cue="n", cue={"n": f"{IDEX_DROP}%", "db": "다이아몬드", "sell": "팔려고"}, shake=[("sell", 0.6)]),
        pbeat(5, "그럼 다이아몬드는 원래 왜 그렇게 비쌌을까요?| 답은 *희귀해서가 아닙니다*.",
              {"kind": "items", "trans": "zoom", "items": [
                  I("icon", 0, name="dia_gem", x=560, y=430, s=2.6, enter="big", **{"from": 1.2}),
                  I("gleam", 0.1, x=560, y=400, r=260, n=7, size=1.3),
                  I("sweep", "why", x=560, y=430, w=700, h=560),
                  kin("왜 *비쌌을까*?", 0.2, x=1380, y=300, size=120, maxW=820),
                  kin("희귀해서? / ~아니다~", "ans", x=1380, y=600, size=110, maxW=820, step=0.3),
                  I("line", "ans", dt=0.5, pts=[[1190, 560], [1590, 520]], color=RED, width=12),
              ]}, cue={"why": "왜", "ans": "희귀해서가"}, react="think"),
        pbeat(5, "여기엔 150년 동안 숨겨 온 *비밀이 세 가지* 있습니다.| 마지막 비밀은 지금도 진행 중이죠.",
              {"kind": "items", "trans": "drop", "bg": "cork", "items": [
                  I("timeline", 0, x=960, y=470, w=1580, range=[1860, 2030], step=10, size=42,
                    ev=[[1871, "킴벌리\n다이아몬드", 0.2, -1], [1888, "드비어스\n탄생", 0.7, 1], [1947, "다이아몬드는\n영원히", "s1", -1],
                        [2018, "실험실\n다이아몬드", "s2", 1], [2026, "매물", "last", -1]]),
                  kin("숨은 비밀 *3가지*", 0.15, x=1150, y=140, size=96, maxW=900),
              ]}, hook=True, hook_cue="s1", cue={"s1": "비밀이", "s2": "세", "last": "마지막"}, react="point"),

        # ================================================================ 프롤로그: 킴벌리 (지도 → 옛 판화 → 거대한 구덩이)
        pbeat(5, "1860년대 후반, 남아프리카 오렌지강 근처에서| 열다섯 살 소년이 *반짝이는 돌*을 줍습니다.",
              {"kind": "items", "group": "map", "trans": "page", "items": [
                  I("map", 0, proj=SA, hi=[{"iso": "ZAF", "color": "#e9b44c", "t": 0.2}],
                    labels=[{"s": "남아프리카", "lon": 22.0, "lat": -31.8, "size": 64, "t": 0.4},
                            {"s": "오렌지강", "lon": 21.4, "lat": -28.4, "size": 44, "t": "river", "color": "#3a6ea5", "font": "hand"}],
                    pins=[{"lon": 24.08, "lat": -29.62, "t": "boy", "label": "호프타운"}]),
                  I("icon", "stone", name="dia_rough", x=1420, y=360, s=1.3, enter="slam", o={"seed": 3}),
                  card("stone", 1420, 600, 520, 170, [("'유레카' 21.25캐럿", 50, "serif", INK), ("열다섯 살 소년이 주운 돌", 40, "hand", GRAY)], dt=0.4, rot=0.02),
                  I("gleam", "stone", dt=0.3, x=1420, y=340, r=140, n=4),
              ]}, chap="프롤로그 · *1871년*, 킴벌리", cue={"river": "오렌지강", "boy": "열다섯", "stone": "반짝이는"},
              cam=[(0.0, 960, 440, 1.0), ("boy", 900, 470, 1.18, 1.2)], amb=("wind", 0.16), prop="dia_pick"),
        pbeat(5, "그리고 1871년 7월, 근처 언덕에서| 다이아몬드가 쏟아져 나옵니다.| 지금의 *킴벌리*죠.",
              {"kind": "items", "group": "map", "items": [
                  I("photo", "pour", img="kopje", x=1400, y=420, w=820, h=556, rot=0.03, caption="1871년 7월, 킴벌리 언덕 (판화)", enter="drop", out="end"),
                  I("pin", "kim", x=977, y=407, color=RED),
                  I("text", "kim", dt=0.15, s="킴벌리", x=977, y=360, size=64, color=RED, stroke="#f6f1e6"),
              ]}, cue={"pour": "쏟아져", "kim": "킴벌리죠."}, cam=[("pour", 1150, 440, 1.05, 1.0)]),
        pbeat(5, f"이듬해엔 약 *{MINERS // 10000}만 명*이 몰려들었고,| 언덕은 곧 *거대한 구덩이*가 됩니다.",
              {"kind": "items", "group": "mine", "trans": "zoom", "items": [
                  I("photo", 0, img="ropes", x=760, y=440, w=1340, h=840, rot=-0.01, frame="none", enter="none", zoom=[1.05, 1.22], pan=[[0.35, 0.4], [0.6, 0.55]], kb=9),
                  I("num", "n", v=MINERS // 10000, v0=0, roll=0.7, suf="만 명", x=1640, y=250, size=150, color=RED, enter="slam", stroke="#fbf8f1"),
                  I("text", "n", dt=0.3, s="1872년, 킴벌리", x=1640, y=360, size=50, font="hand", color=INK, stroke="#fbf8f1"),
                  I("tag", "hole", x=1620, y=620, label="거대한 구덩이", w=440, h=110, size=54),
              ]}, hook=True, hook_cue="n", cue={"n": f"{MINERS // 10000}만", "hole": "거대한"}, amb=("mine", 0.24), react="shock"),
        pbeat(5, f"사람 손으로 판 *빅 홀*.| 1914년까지 흙 2,250만 톤을 파서| 다이아몬드 *{BIG_KG:,}kg*을 캐냈습니다.",
              {"kind": "items", "group": "mine", "items": [
                  I("photo", 0.1, img="nook", x=1560, y=430, w=520, h=700, rot=0.03, caption="1874년, 빅 홀 바닥", enter="slap"),
                  card("tons", 760, 190, 600, 150, [("파낸 흙", 44, "hand", GRAY), ("2,250만 톤", 72, "serif", INK)], rot=-0.02),
                  I("num", "kg", v=BIG_KG, v0=0, roll=1.0, suf="kg", x=760, y=560, size=170, color=RED, enter="slam", stroke="#fbf8f1"),
                  I("text", "kg", dt=0.5, s=f"≈ {round(BIG_CT / 1e4):,}만 캐럿", x=760, y=690, size=60, font="hand", color=INK, stroke="#fbf8f1"),
              ]}, hook=True, hook_cue="kg", cue={"tons": "흙", "kg": f"{BIG_KG:,}kg을"}, shake=[("kg", 0.5)]),
        pbeat(5, "1870년 전까지 세계에서 나온 보석용 다이아몬드는| 한 해에 *몇 파운드*밖에 안 됐습니다.",
              {"kind": "items", "trans": "slide", "bg": "desk", "items": [
                  I("photo", 0, img="gravel", x=640, y=440, w=1000, h=732, rot=-0.02, caption="자갈에서 다이아몬드를 골라내는 작업대", enter="none"),
                  kin("1870년 이전 / 한 해 *몇 파운드*", 0.3, x=1480, y=380, size=100, maxW=720, step=0.2),
                  I("circle", "few", x=1530, y=420, rx=260, ry=80, width=9),
                  I("icon", "few", dt=0.4, name="scale", x=1480, y=700, s=1.0, enter="pop"),
              ]}, cue={"few": "몇"}, amb=("mine", 0.14), react="think"),
        pbeat(5, "그런데 킴벌리에선 하루에도 이만큼씩 쏟아졌죠.| 이대로라면 *값이 무너질* 판이었습니다.",
              {"kind": "items", "trans": "drop", "items": [
                  I("photo", 0, img="wash", x=960, y=300, w=1600, h=518, rot=0.01, caption="'하루치 다이아몬드' (A Day's Diamond Wash)", enter="none"),
                  I("dia_pile", "pour", x=820, y=690, w=900, h=260, n=34, step=0.04),
                  I("arrow", "fall", x=1560, y=560, to=[1560, 820], color=RED, width=16),
                  I("stamp", "fall", dt=0.3, s="값 폭락?", x=1360, y=700, r=110, rot=-0.15),
              ]}, hook=True, hook_cue="fall", cue={"pour": "이만큼씩", "fall": "값이"}, shake=[("fall", 0.6)], quip=("fall", "큰일이다!", 0.5),
              react="shock", amb=("mine", 0.12)),

        # ================================================================ 비밀 1: 희귀함은 수도꼭지
        pbeat(5, "첫 번째 비밀.| 다이아몬드의 희귀함은| *수도꼭지*였습니다.",
              {"kind": "items", "dark": True, "trans": "tear", "items": [
                  *chapter("비밀 1", "희귀함은 수도꼭지였다", "잠그면 귀해지고, 열면 흔해진다", sub_cue="tap"),
                  I("icon", "tap", dt=0.3, name="dia_vault", x=1680, y=640, s=0.8, enter="pop", o={"open": 1}),
              ]}, chap="비밀 1 · 희귀함은 *수도꼭지*", hook=True, mus="drop", cue={"tap": "수도꼭지였습니다."}, prop="dia_gem",
              sfx=[{"at": 0.05, "type": "chalk", "gain": 0.4}]),
        pbeat(5, "영국에서 온 청년 *세실 로즈*는| 이 광산들을 하나씩 사들입니다.",
              {"kind": "items", "group": "cork", "bg": "cork", "trans": "slide", "items": [
                  I("photo", 0, img="rhodes", x=470, y=430, w=430, h=652, rot=-0.03, caption="세실 로즈 (옥스퍼드 시절)", enter="none"),
                  I("photo", 0.6, img="mine1874", x=1120, y=270, w=600, h=381, rot=0.04, caption="킴벌리 광산", enter="slap"),
                  I("photo", "buy", img="snow", x=1560, y=560, w=600, h=398, rot=-0.03, caption="또 다른 광산", enter="slap"),
                  I("yarn", 1.0, x=600, y=250, to=[960, 200]),
                  I("yarn", "buy", dt=0.4, x=620, y=420, to=[1380, 480]),
              ]}, cue={"buy": "광산들을"}, amb=("room", 0.12)),
        pbeat(5, "1888년 3월, *드비어스*가 탄생합니다.| 이듬해엔 가장 큰 경쟁 광산을| *수표 한 장*으로 사들이죠.",
              {"kind": "items", "group": "cork", "items": [
                  I("tag", "db", x=1160, y=760, label="1888.3 드비어스 탄생", w=560, h=96, size=46),
                  I("photo", "chq", img="cheque", x=1050, y=430, w=1300, h=798, rot=-0.02, caption="1889년 7월 18일 수표", enter="drop"),
              ]}, cue={"db": "드비어스가", "chq": "수표"}, cam=[("chq", 1050, 430, 1.04, 0.8)]),
        pbeat(5, f"금액은 *{CHEQUE // 10000}만 {CHEQUE % 10000:,}파운드*.",
              {"kind": "items", "group": "cork", "items": [
                  I("circle", "amt", x=820, y=620, rx=330, ry=70, width=10),
                  I("num", "amt", dt=0.3, v=CHEQUE, v0=0, roll=1.1, pre="£", x=1350, y=170, size=120, color=RED, enter="slam", stroke="#fbf8f1"),
              ]}, hook=True, hook_cue="amt", cue={"amt": "금액은"}, shake=[("amt", 0.5)], quip=("amt", "수표 한 장에?!", 0.6),
              cam=[("amt", 900, 560, 1.25, 0.8)], react="shock"),
        pbeat(5, f"1900년 무렵 드비어스는| 세계 원석 생산의 *약 {SHARE_1900}%*를 쥔 것으로 추정됩니다.",
              {"kind": "items", "trans": "zoom", "items": [
                  I("mcd_pie", 0.1, x=640, y=430, r=300, parts=[{"v": SHARE_1900, "color": RED, "label": f"드비어스\n약 {SHARE_1900}%"},
                                                              {"v": 100 - SHARE_1900, "color": "#d9cfb8", "label": "나머지", "out": 60}],
                    start=-1.9, hl=0, hlAt="pct"),
                  I("photo", 0.4, img="sorters", x=1440, y=400, w=780, h=465, rot=0.03, caption="원석 분류·감정사들 (1900년 무렵)", enter="slap"),
                  I("gleam", "pct", x=640, y=320, r=200, n=5),
              ]}, hook=True, hook_cue="pct", cue={"pct": "약"}, react="proud"),
        pbeat(5, "그다음부턴 간단했습니다.| 캐낸 다이아몬드를| *한꺼번에 풀지 않는 것*.",
              {"kind": "items", "trans": "slide", "items": [
                  I("dia_valve", 0, x=960, y=420, w=1640, l1="광산", l2="금고", l3="시장", open=0.12, shop="보석 가게"),
                  kin("조금씩만 *흘려보내기*", 0.3, x=1060, y=110, size=92, maxW=1000),
              ]}, cue={"slow": "한꺼번에"}, amb=("machine", 0.08)),
        pbeat(5, "1921년 미국 신문 사설의 제목은 이랬습니다.| *다이아몬드는 귀하지 않다.*",
              {"kind": "items", "group": "np", "trans": "page", "bg": "desk", "items": [
                  I("newsclip", 0, img="notprecious", x=600, y=450, w=790, rot=-0.02, enter="none"),
                  I("marker", "title", x=591, y=140, w=570, width=44, ma=0.55),
                  I("tag", 0.4, x=1460, y=130, label="1921.9.20 · 미국 신문 사설", w=560, h=96, size=44),
                  kin("다이아몬드는 / *귀하지 않다*", "title", x=1460, y=360, size=100, maxW=760),
              ]}, hook=True, hook_cue="title", cue={"title": "다이아몬드는"}, react="think"),
        pbeat(5, "남아프리카 광산들이| *값을 지키려고 문을 닫았다*고요.",
              {"kind": "items", "group": "np", "items": [
                  I("circle", "close", x=615, y=207, rx=360, ry=46, width=9),
                  I("stamp", "close", dt=0.4, s="폐광", x=1460, y=640, r=120, rot=-0.18),
                  I("text", "close", dt=0.2, s="값을 지키려고", x=1460, y=520, size=64, font="hand", color=RED, stroke="#fbf8f1"),
              ]}, cue={"close": "값을"}, shake=[("close", 0.4)]),
        pbeat(5, "대공황이 닥친 1932년엔| 드비어스 광산이 *모두 문을 닫습니다*.",
              {"kind": "items", "trans": "crumple", "items": [
                  I("photo", 0, img="premier", x=820, y=440, w=1240, h=923, rot=-0.015, caption="노천 다이아몬드 광산 (1900년 무렵)", enter="none",
                    zoom=[1.02, 1.12], kb=8),
                  I("stamp", "shut", s="전부 폐쇄", x=1620, y=300, r=130, rot=-0.2),
                  kin("1932년", 0.3, x=1620, y=620, size=120, maxW=500),
              ]}, hook=True, hook_cue="shut", cue={"shut": "모두"}, shake=[("shut", 0.7)], amb=("wind", 0.2), react="sad"),
        pbeat(5, f"안 팔린 다이아몬드는 사들여서 쌓아 뒀죠.| 1999년 말, 쌓아 둔 재고만 *{STOCK_1999}억 달러*.",
              {"kind": "items", "trans": "drop", "items": [
                  I("icon", 0, name="dia_vault", x=600, y=440, s=1.9, enter="none", o={"open": 1}),
                  I("dia_pile", 0.2, x=600, y=470, w=420, h=360, n=40, step=0.05),
                  kin("안 팔린 다이아몬드 / → *금고*로", 0.3, x=1380, y=180, size=92, maxW=760),
                  I("num", "stock", v=STOCK_1999, v0=0, roll=0.9, suf="억 달러", x=1380, y=470, size=170, color=RED, enter="slam"),
                  I("text", "stock", dt=0.4, s="1999년 말 쌓아 둔 재고", x=1380, y=600, size=56, font="hand", color=GRAY),
              ]}, hook=True, hook_cue="stock", cue={"stock": f"{STOCK_1999}억"}, shake=[("stock", 0.5)], react="shock"),
        pbeat(5, f"1993년에도 드비어스는| 세계 원석 시장의 *약 {CSO_1993}%*를 쥐고 있었습니다.",
              {"kind": "items", "trans": "slide", "bg": "cork", "items": [
                  I("photo", 0, img="oppen", x=520, y=440, w=640, h=650, rot=-0.03, caption="어니스트 오펜하이머 (오른쪽, 1945)", enter="none"),
                  I("mcd_pie", 0.2, x=1350, y=420, r=270, parts=[{"v": CSO_1993, "color": RED, "label": f"드비어스\n약 {CSO_1993}%"},
                                                              {"v": 100 - CSO_1993, "color": "#d9cfb8", "label": "나머지", "out": 60}], start=-2.0, hl=0, hlAt="pct"),
              ]}, cue={"pct": "약"}),
        pbeat(5, "희귀해서 비싼 게 아니라,| *희귀해 보이게* 수도꼭지를 잠근 겁니다.",
              {"kind": "items", "trans": "flash", "items": [
                  I("icon", 0, name="dia_gem", x=520, y=430, s=2.4, enter="big"),
                  I("gleam", 0, x=520, y=400, r=240, n=7, size=1.2),
                  kin("희귀해서 ✗", 0.2, x=1340, y=300, size=110, maxW=800),
                  kin("희귀해 *보이게* ○", "look", x=1340, y=560, size=110, maxW=800),
              ]}, hook=True, hook_cue="look", cue={"look": "희귀해"}, react="proud"),

        # ================================================================ 비밀 2: 사랑은 광고 회사가 만들었다
        pbeat(5, "두 번째 비밀.| 다이아몬드를 *사랑의 증거*로 만든 건| 광고 회사였습니다.",
              {"kind": "items", "dark": True, "trans": "burn", "items": [
                  *chapter("비밀 2", "사랑은 광고 회사가 만들었다", "다이아몬드 = 사랑?", sub_cue="love"),
                  I("icon", "love", dt=0.3, name="dia_ring", x=1680, y=640, s=0.9, enter="pop"),
              ]}, chap="비밀 2 · 사랑은 *광고 회사*가", hook=True, mus="drop", cue={"love": "사랑의"}, prop="dia_ring"),
        pbeat(5, "1938년 9월, 드비어스 쪽 *해리 오펜하이머*가| 뉴욕에서 광고 회사 *N.W. 에이어*를 만납니다.",
              {"kind": "items", "trans": "zoom", "items": [
                  I("map", 0, proj={"lon0": -20.0, "lat0": 8.0, "kx": 9.5},
                    pins=[{"lon": 28.0, "lat": -26.2, "t": 0.2, "label": "남아프리카"}, {"lon": -74.0, "lat": 40.7, "t": "ny", "label": "뉴욕"}],
                    routes=[{"pts": [[28.0, -26.2], [10, 0], [-30, 25], [-74.0, 40.7]], "t": 0.4, "dur": 2.2, "color": RED, "icon": "mcd_plane", "is": 0.32}]),
                  card("ayer", 1500, 680, 560, 150, [("1938년 9월", 40, "hand", GRAY), ("광고 회사 N.W. 에이어", 52, "serif", INK)], rot=0.02),
              ]}, cue={"ny": "뉴욕에서", "ayer": "N.W."}, amb=("room", 0.1)),
        pbeat(5, "당시 미국의 다이아몬드 판매량은| 1919년 이후 *절반*으로 줄어 있었죠.",
              {"kind": "items", "trans": "slide", "items": [
                  I("photo", 0, img="window", x=640, y=440, w=1080, h=831, rot=-0.02, caption="미국 보석상 진열창 (1942)", enter="none"),
                  *bars(0.3, 1380, 760, [(100, "1919년", INK), (50, "1938년", RED)], w=170, gap=110, hmax=440),
                  I("text", "half", s="반토막", x=1630, y=220, size=110, color=RED, enter="slam"),
              ]}, cue={"half": "절반으로"}, amb=("street", 0.14), react="sad"),
        pbeat(5, "그래도 드비어스 다이아몬드의 *약 4분의 3*은| 미국에서 *약혼반지*로 팔리고 있었습니다.",
              {"kind": "items", "trans": "drop", "items": [
                  I("icon", 0, name="dia_ring", x=560, y=470, s=2.2, enter="big"),
                  I("gleam", 0.2, x=560, y=270, r=160, n=5),
                  I("mcd_pie", "q", x=1380, y=420, r=260, parts=[{"v": 75, "color": RED, "label": "약혼반지\n약 4분의 3"},
                                                                {"v": 25, "color": "#d9cfb8", "label": "나머지", "out": 60}], start=-1.6, hl=0, hlAt="ring"),
              ]}, hook=True, hook_cue="q", cue={"q": "약", "ring": "약혼반지로"}),
        pbeat(5, "에이어의 계획은 하나였습니다.| 다이아몬드를 *사랑의 증거*로 만드는 것.",
              {"kind": "items", "trans": "page", "bg": "desk", "items": [
                  film(0, [("dia_embrace", 2.6), ("dia_roses", 1.8), ("dia_garden", 2.8)], x=760, y=430, w=1120, h=780, frame="film",
                       label="1950년 교육 영화 속 연인들"),
                  kin("다이아몬드 / = *사랑*", 0.5, x=1600, y=420, size=110, maxW=540, step=0.3),
              ]}, cue={"love": "사랑의"}, amb=("room", 0.08), react="happy"),
        pbeat(5, "할리우드 스타들이 낀 다이아몬드 소식을| 신문 *125곳*에 꾸준히 보냈고,",
              {"kind": "items", "trans": "slide", "items": [
                  I("photo", 0, img="hope", x=480, y=440, w=560, h=705, rot=-0.03, caption="호프 다이아몬드를 단 사교계 인사 (1936)", enter="none"),
                  kin("스타 *다이아몬드* 소식", 0.3, x=1300, y=150, size=90, maxW=1150),
                  *[I("icon", 0.7, dt=0.3 * i, name="newspaper", x=1060 + (i % 3) * 230, y=360 if i < 3 else 600, s=0.85, enter="pop", small=True)
                    for i in range(6)],
                  I("num", "papers", dt=0.5, v=125, v0=0, roll=0.8, suf="곳", x=1600, y=760, size=130, color=RED, enter="slam"),
              ]}, hook=True, hook_cue="papers", cue={"papers": "125곳에"}, amb=("office", 0.1)),
        pbeat(5, "고등학교에도 강사를 보내| 수천 명의 학생에게| *다이아몬드 반지* 이야기를 들려줬죠.",
              {"kind": "items", "trans": "zoom", "items": [
                  film(0, "dia_checklist", x=720, y=430, w=1040, h=760, frame="tv", label="1950년 교육 영화"),
                  kin("학교에서도 / *다이아몬드*", 0.5, x=1620, y=420, size=92, maxW=520),
              ]}, cue={"ring": "다이아몬드"}, amb=("room", 0.1)),
        pbeat(5, "효과는 금방 나타났습니다.| 1941년 미국 판매는| 1938년보다 *55%* 늘었죠.",
              {"kind": "items", "trans": "slide", "items": [
                  film(0, "dia_dinner", x=560, y=420, w=860, h=640, frame="photo", label="1950년 데이트 (기록 영상)", rot=-0.03),
                  *bars(0.2, 1180, 780, [(100, "1938년", INK, "100"), (155, "1941년", RED, "155")], w=200, gap=140, hmax=520),
                  I("text", "up", s="+55%", x=1640, y=200, size=150, color=RED, enter="slam"),
              ]}, hook=True, hook_cue="up", cue={"up": "55%"}, react="happy", amb=("market", 0.1)),
        pbeat(5, "그리고 1947년, 에이어의 카피라이터| *프랜시스 게러티*가 한 줄을 씁니다.",
              {"kind": "items", "group": "copy", "trans": "drop", "bg": "desk", "items": [
                  I("card", 0, x=960, y=430, w=1380, h=600, rot=-0.01, seed=11, text=[]),
                  I("text", 0.1, s="1947년 · 카피라이터 프랜시스 게러티", x=960, y=230, size=50, font="hand", color=GRAY),
                  I("text", 0.4, s="A Diamond Is Forever", x=960, y=470, size=112, font="serif", color=INK, enter="type", cps=8),
                  I("circle", "who", x=960, y=226, rx=470, ry=48, width=7),
              ]}, cue={"who": "프랜시스"}, amb=("office", 0.16)),
        pbeat(5, "*A Diamond Is Forever.*| 다이아몬드는 영원히.",
              {"kind": "items", "group": "copy", "items": [
                  I("underline", 0.1, x=960, y=510, w=1100, color=RED, width=10),
                  kin("다이아몬드는 *영원히*", 0.5, x=960, y=680, size=100, maxW=1300),
                  I("gleam", 0.4, x=960, y=420, r=520, n=9, size=1.2),
                  I("sweep", 0.6, x=960, y=430, w=1380, h=600),
              ]}, hook=True, mus="drop", cue={}, react="happy"),
        pbeat(5, "이 문구는 1999년 광고 잡지 *애드버타이징 에이지*가 고른| *20세기 최고의 슬로건*이 됩니다.",
              {"kind": "items", "trans": "slide", "bg": "cork", "items": [
                  I("newsclip", 0, img="harris1956", x=560, y=440, w=560, rot=-0.03, enter="none"),
                  I("text", 0.3, s="1956년 신문 광고", x=560, y=860, size=40, font="hand", color=INK, stroke="#fbf8f1", small=True),
                  I("stamp", "best", s="20세기 최고", x=1400, y=360, r=150, rot=-0.15),
                  card(0.3, 1400, 650, 640, 170, [("애드버타이징 에이지 · 1999", 44, "hand", GRAY), ("세기의 슬로건", 70, "serif", RED)], rot=0.02),
              ]}, cue={"best": "20세기"}),
        pbeat(5, "1950년대 말 에이어 보고서엔 이런 문장이 나옵니다.| 새 세대에게 다이아몬드 반지는| *사실상 모두에게 필수품*이라고요.",
              {"kind": "items", "trans": "page", "items": [
                  I("photo", 0, img="toast", x=430, y=450, w=560, h=723, rot=-0.04, caption="결혼식 건배 (1943)", enter="none"),
                  I("photo", 0.3, img="bride", x=1060, y=400, w=720, h=555, rot=0.03, caption="신부와 들러리 (1943)", enter="slap"),
                  kin("다이아몬드 반지 = *필수품*", "must", x=1400, y=770, size=92, maxW=980),
              ]}, cue={"must": "사실상"}, amb=("bells", 0.12), react="point"),
        pbeat(5, f"미국 판매는 1939년 *2,300만 달러*에서| 1979년 *21억 달러*로.| 40년 만에 *약 {round(TIMES)}배*가 됩니다.",
              {"kind": "items", "trans": "zoom", "items": [
                  *bars(0.1, 520, 780, [(SALES_1939, "1939년", INK, "2,300만 달러"), (SALES_1979, "1979년", RED, "21억 달러")], w=240, gap=260, hmax=560, vs=50),
                  kin("1939 → 1979 / *40년*", 0.3, x=1540, y=200, size=96, maxW=640),
                  I("num", "x", v=round(TIMES), v0=1, roll=1.0, pre="약 ", suf="배", x=1540, y=520, size=180, color=RED, enter="slam"),
                  I("text", "x", dt=0.4, s="(물가 반영 전 금액)", x=1540, y=650, size=44, font="hand", color=GRAY),
              ]}, hook=True, hook_cue="x", cue={"x": "약"}, shake=[("x", 0.6)], react="shock"),
        pbeat(5, f"일본은 더 극적이었죠.| 1967년 다이아몬드 약혼반지를 받은 신부는| *{JP_1967}%도 안 됐는데*,",
              {"kind": "items", "group": "jp", "trans": "slide", "items": [
                  I("map", 0, proj={"lon0": 146.0, "lat0": 36.5, "kx": 48}, hi=[{"iso": "JPN", "color": "#e9b44c", "t": 0.2}],
                    labels=[{"s": "일본", "lon": 133.0, "lat": 37.5, "size": 80, "t": 0.3}]),
                  I("people", "y67", x=1380, y=440, n=jp_n, cols=5, gap=150, ps=0.5, k=1, hl="few", fill="rgba(35,54,94,0.18)", out="end", odur=0.05),
                  I("tag", "y67", x=1380, y=110, label="1967년 · 신부 20명 중", w=520, h=96, size=44),
              ]}, cue={"y67": "1967년", "few": f"{JP_1967}%도"}, amb=("bells", 0.12)),
        pbeat(5, f"1981년엔 *약 {JP_1981}%*가 됩니다.| 14년 만에 *{JP_1981 // JP_1967}배*죠.",
              {"kind": "items", "group": "jp", "items": [
                  I("people", 0, x=1380, y=440, n=jp_n, cols=5, gap=150, ps=0.5, k=jp_n * JP_1981 // 100, hl="y81", fill="rgba(35,54,94,0.18)", step=0.001),
                  I("tag", "y81", x=1380, y=800, label=f"1981년 · 약 {JP_1981}%", w=480, h=96, size=48),
                  I("text", "x", s=f"{JP_1981 // JP_1967}배", x=760, y=760, size=130, color=RED, enter="slam"),
              ]}, hook=True, hook_cue="y81", cue={"y81": "약", "x": "14년"}, react="shock", quip=("x", "12배?!", 0.4)),
        pbeat(5, f"그런데 반지 속 다이아몬드는 오히려 *작아졌습니다*.| 평균 1캐럿에서, 1976년엔 *{CT_1976}캐럿*으로요.",
              {"kind": "items", "trans": "drop", "items": [
                  I("icon", 0, name="dia_gem", x=620, y=420, s=2.2, enter="big"),
                  I("text", 0.2, s="1939년 · 평균 1캐럿", x=620, y=760, size=56, font="hand", color=INK),
                  I("icon", "small", name="dia_gem", x=1380, y=520, s=2.2 * CT_1976 ** 0.5, enter="slam", small=True),
                  I("text", "small", dt=0.2, s=f"1976년 · {CT_1976}캐럿", x=1380, y=760, size=56, font="hand", color=RED),
                  I("arrow", "small", dt=0.1, x=900, y=420, to=[1220, 480], color=RED, width=10),
                  kin("반지 속 다이아몬드 *크기*는?", 0.3, x=1180, y=150, size=90, maxW=1100),
              ]}, cue={"small": "다이아몬드는"}, react="think"),
        pbeat(5, "1980년대엔 이런 광고 문구까지 나옵니다.| *월급 두 달 치가 영원히 남는 방법,| 이것 말고 또 있을까요?*",
              {"kind": "items", "trans": "slide", "bg": "desk", "items": [
                  I("icon", 0, name="dia_box", x=520, y=470, s=2.2, enter="big"),
                  I("gleam", 0.2, x=520, y=360, r=160, n=5),
                  kin("월급 *두 달 치* / 영원히 남는 방법?", 0.3, x=1370, y=330, size=94, maxW=900),
                  *[I("icon", "two", dt=0.4 + 0.25 * i, name="calendar", x=1240 + i * 260, y=660, s=0.85, enter="pop", small=True) for i in range(2)],
              ]}, hook=True, hook_cue="two", cue={"two": "월급"}, react="shock"),

        # ================================================================ 비밀 3: '영원히'의 진짜 뜻
        pbeat(5, "세 번째 비밀.| *영원히*라는 말에는| 숨은 뜻이 있었습니다.",
              {"kind": "items", "dark": True, "trans": "page", "items": [
                  *chapter("비밀 3", "'영원히'의 진짜 뜻", "되팔지 마라", sub_cue="hid"),
                  I("icon", "hid", dt=0.3, name="dia_tag", x=1660, y=640, s=0.8, enter="pop", o={"label": "SOLD?"}),
              ]}, chap="비밀 3 · '영원히'의 *진짜 뜻*", hook=True, mus="drop", cue={"hid": "숨은"}, prop="dia_tag"),
        pbeat(5, "에이어의 계획서엔 이렇게 적혀 있었습니다.| 영원히, 즉 *절대 되팔면 안 된다*.",
              {"kind": "items", "trans": "drop", "bg": "desk", "items": [
                  I("card", 0, x=760, y=430, w=1100, h=620, rot=-0.02, seed=21, text=[
                      {"s": "N.W. 에이어 계획 (엡스타인 1982 인용)", "y": -210, "size": 40, "font": "hand", "color": GRAY},
                      {"s": "'영원히'", "y": -60, "size": 96, "font": "serif", "color": INK},
                      {"s": "= 절대 되팔지 말 것", "y": 110, "size": 84, "font": "serif", "color": RED}]),
                  I("stamp", "never", s="되팔기 금지", x=1560, y=520, r=150, rot=-0.18),
              ]}, hook=True, hook_cue="never", cue={"never": "절대"}, shake=[("never", 0.5)], amb=("office", 0.1), react="shock"),
        pbeat(5, "모두가 반지를 되팔기 시작하면| 중고 다이아몬드가 쏟아져| *수도꼭지는 소용이 없어지니까요*.",
              {"kind": "items", "trans": "slide", "items": [
                  I("icon", 0, name="dia_vault", x=520, y=430, s=1.7, enter="none", o={"open": 1}),
                  I("dia_pile", "flood", x=1300, y=520, w=1000, h=480, n=60, step=0.03),
                  kin("중고가 *쏟아지면*?", 0.2, x=1300, y=140, size=96, maxW=900),
              ]}, cue={"flood": "쏟아져"}, react="shock"),
        pbeat(5, "1982년 기자 *에드워드 제이 엡스타인*은| 이런 제목의 기사를 씁니다.| *다이아몬드를 팔아 본 적 있나요?*",
              {"kind": "items", "group": "sell", "trans": "page", "items": [
                  I("clip", 0, x=760, y=440, w=1100, h=760, rot=-0.02, mast="1982년 2월 · 미국 잡지 기사",
                    head="Have You Ever Tried\nto Sell a Diamond?", hs=86, sub="에드워드 제이 엡스타인", date="'다이아몬드를 팔아 본 적 있나요?'"),
                  kin("팔아 본 적 / *있나요*?", 0.6, x=1600, y=700, size=92, maxW=560),
              ]}, cue={"q": "다이아몬드를"}, amb=("office", 0.1), react="think"),
        pbeat(5, "1978년, 2년 전 *10만 달러*에 산 티파니 반지를| 보석상 여섯 곳에 팔아 보려 했더니,| *현금을 주겠다는 곳이 한 곳도 없었습니다*.",
              {"kind": "items", "trans": "zoom", "items": [
                  I("icon", 0, name="dia_ring", x=420, y=360, s=1.6, enter="big"),
                  I("num", 0.2, v=100000, v0=0, roll=0.8, pre="$", x=420, y=660, size=96, color=INK, enter="slam"),
                  *[I("icon", 0.6, dt=0.25 * i, name="dia_shop", x=980 + (i % 3) * 330, y=260 if i < 3 else 600, s=0.85, enter="pop", small=True,
                      o={"label": "JEWELER"}) for i in range(6)],
                  *[I("text", "zero", dt=0.12 * i, s="✕", x=980 + (i % 3) * 330, y=290 if i < 3 else 630, size=150, color=RED, enter="slam", small=True)
                    for i in range(6)],
                  I("stamp", "zero", dt=0.9, s="현금 0곳", x=1640, y=440, r=140, rot=-0.2),
              ]}, hook=True, hook_cue="zero", cue={"six": "여섯", "zero": "현금을"}, shake=[("zero", 0.5)], react="shock", amb=("market", 0.12)),
        pbeat(5, f"1.4캐럿을 *{BUY:,}파운드*에 사서| 일주일 뒤 팔아 보니,| 가장 높은 값이 *{SELL:,}파운드*였죠.",
              {"kind": "items", "trans": "slide", "bg": "desk", "items": [
                  I("icon", 0, name="dia_tag", x=580, y=300, s=2.0, enter="big", o={"label": f"£{BUY:,}", "size": 64, "lc": INK}),
                  I("text", 0.2, s="살 때", x=580, y=470, size=56, font="hand", color=CHALK),
                  I("icon", 0.8, name="calendar", x=1340, y=230, s=1.0, enter="pop"),
                  I("text", 1.0, s="일주일 뒤", x=1560, y=250, size=64, font="hand", color=CHALK),
                  I("icon", "sold", name="dia_tag", x=1340, y=540, s=2.0, enter="slam", o={"label": f"£{SELL:,}", "size": 64}),
                  I("text", "sold", dt=0.2, s="팔 때 최고 값", x=1340, y=710, size=56, font="hand", color=CHALK),
                  I("text", "sold", dt=0.6, s=f"−{round((1 - SELL / BUY) * 100)}%", x=1680, y=420, size=110, color=RED, enter="slam"),
              ]}, hook=True, hook_cue="sold", cue={"sold": "가장"}, shake=[("sold", 0.4)], react="sad"),
        pbeat(5, "보석상이 붙이는 웃돈은 보통 *100에서 200%*.| 사는 순간, 값의 상당 부분이| *연기처럼 사라지는* 셈입니다.",
              {"kind": "items", "trans": "flash", "items": [
                  I("icon", 0, name="dia_gem", x=640, y=440, s=2.4, enter="none", out="poof", leave="poof"),
                  kin("웃돈 / *100~200%*", 0.2, x=1400, y=330, size=120, maxW=760),
                  I("dust", "poof", x=640, y=440, power=2.0, n=60),
                  I("text", "poof", dt=0.3, s="펑!", x=640, y=440, size=160, color=RED, enter="slam"),
              ]}, cue={"poof": "연기처럼"}),

        # ================================================================ 반전: 드비어스가 판 무덤
        pbeat(5, "그런데 150년을 버틴 이 설계가| 지금 *무너지고* 있습니다.",
              {"kind": "items", "dark": True, "trans": "burn", "items": [
                  *chapter("반전", "드비어스가 판 무덤", "실험실에서 자란 다이아몬드", sub_cue="fall"),
              ]}, chap="반전 · 드비어스가 판 *무덤*", hook=True, mus="stop", cue={"fall": "무너지고"}, react="shock"),
        pbeat(5, "실험실에서 키운 *랩그로운 다이아몬드*.| 가짜가 아닙니다.| 성분도 구조도 같은 *진짜 다이아몬드*죠.",
              {"kind": "items", "trans": "zoom", "items": [
                  I("icon", 0, name="dia_lab", x=620, y=440, s=2.5, enter="big"),
                  I("gleam", "real", x=620, y=420, r=220, n=6, color="#ffd6f0"),
                  card("real", 1420, 420, 700, 300, [("천연 = 실험실", 80, "serif", INK), ("같은 탄소 결정", 56, "hand", RED)], rot=0.02),
                  I("icon", "real", dt=0.4, name="dia_gem", x=1420, y=170, s=0.9, enter="pop"),
              ]}, mus="build2", mus_extra=[("drop", "real")], cue={"real": "성분도"}, amb=("machine", 0.14), react="think", prop="dia_lab"),
        pbeat(5, f"2018년, 드비어스가 직접| 랩그로운 브랜드 *라이트박스*를 냅니다.| 값은 1캐럿에 *{LIGHTBOX}달러*.",
              {"kind": "items", "trans": "slide", "items": [
                  I("icon", 0, name="dia_lab", x=480, y=430, s=1.6, enter="none"),
                  kin("드비어스 / *라이트박스*", 0.2, x=1100, y=230, size=100, maxW=700),
                  I("icon", "price", name="dia_tag", x=1300, y=600, s=2.1, enter="slam", o={"label": f"${LIGHTBOX}", "size": 70}),
                  I("text", "price", dt=0.4, s=f"1캐럿 · 약 {round(LIGHTBOX * WON / 1e4)}만 원", x=1700, y=780, size=50, font="hand", color=INK),
              ]}, hook=True, hook_cue="price", cue={"price": "1캐럿에"}, amb=("machine", 0.1)),
        pbeat(5, "실험실 다이아몬드는 *싸구려*라는 걸| 스스로 보여 주려던 거죠.| 결혼반지용이 아니라고까지 했습니다.",
              {"kind": "items", "trans": "drop", "bg": "desk", "items": [
                  I("icon", 0, name="dia_ring", x=600, y=470, s=2.2, enter="big"),
                  I("icon", 0.3, name="dia_tag", x=1380, y=560, s=1.8, enter="slap", o={"label": f"${LIGHTBOX}", "size": 70}),
                  I("speech", "not", s="결혼용 아님!", x=1300, y=250, size=72, tail=[900, 380], shout=True),
                  I("stamp", "cheap", s="싸구려?", x=1600, y=660, r=120, rot=-0.15),
              ]}, cue={"cheap": "싸구려라는", "not": "결혼반지용이"}, react="think"),
        pbeat(5, f"결과는 정반대였습니다.| 랩그로운 도매가는| 2018년보다 *{LGD_DROP}%* 떨어졌죠.",
              {"kind": "items", "trans": "flash", "items": [
                  *bars(0.1, 520, 790, [(100, "2018년 7월", INK, "100"), (100 - LGD_DROP, "2026년", RED, str(100 - LGD_DROP))], w=260, gap=300, hmax=600),
                  I("icon", 0.3, name="dia_lab", x=1520, y=230, s=1.15, enter="pop"),
                  I("num", "n", v=LGD_DROP, v0=0, roll=0.9, pre="−", suf="%", x=1520, y=600, size=210, color=RED, enter="slam"),
                  I("text", "n", dt=0.4, s="랩그로운 도매가 지수", x=1520, y=730, size=52, font="hand", color=GRAY),
              ]}, hook=True, hook_cue="n", cue={"n": f"{LGD_DROP}%"}, shake=[("n", 0.7)], react="shock"),
        pbeat(5, f"드비어스 사장은 이렇게 말했습니다.| *이제는 슈퍼마켓에서 {SUPER}달러면 산다.*",
              {"kind": "items", "trans": "slide", "bg": "desk", "items": [
                  I("icon", 0, name="dia_shop", x=560, y=470, s=2.0, enter="big", o={"label": "SUPERMARKET"}),
                  I("icon", "p", name="dia_tag", x=1380, y=560, s=2.0, enter="slam", o={"label": f"${SUPER}", "size": 72}),
                  kin("슈퍼마켓에서 *$299*", 0.3, x=1380, y=230, size=90, maxW=820),
              ]}, cue={"p": f"{SUPER}달러면"}, amb=("market", 0.14), react="shock"),
        pbeat(5, "결국 2025년 5월, 드비어스는| 라이트박스를 *접겠다*고 발표합니다.",
              {"kind": "items", "trans": "crumple", "items": [
                  I("icon", 0, name="dia_lab", x=760, y=440, s=2.4, enter="none"),
                  I("stamp", "close", s="폐업 발표", x=1360, y=380, r=160, rot=-0.2),
                  I("text", "close", dt=0.4, s="2025년 5월", x=1360, y=640, size=80, color=INK, font="serif"),
              ]}, cue={"close": "접겠다고"}, shake=[("close", 0.5)]),
        pbeat(5, "그사이 미국 약혼반지의 *61%*가| 랩그로운이 됐습니다.| 2019년엔 12%였죠.",
              {"kind": "items", "trans": "zoom", "items": [
                  *bars(0.1, 470, 790, [(v, str(y), RED if y == 2025 else INK) for y, v in KNOT], w=200, gap=110, hmax=600, fmt="{}%"),
                  I("icon", "pct", name="dia_ring", x=1580, y=330, s=1.5, enter="pop"),
                  I("text", "pct", dt=0.3, s="10개 중 6개", x=1580, y=620, size=90, color=RED, enter="slam"),
                  I("text", 0.2, s="미국 약혼반지 중 랩그로운 비율 (The Knot)", x=900, y=100, size=44, font="hand", color=GRAY),
              ]}, hook=True, hook_cue="pct", cue={"pct": "61%가"}, react="shock", amb=("bells", 0.1)),
        pbeat(5, f"천연 다이아몬드 값도| 2022년 꼭대기보다 *{IDEX_DROP}%* 내려갔고,",
              {"kind": "items", "trans": "slide", "items": [
                  I("photo", 0, img="cleave", x=560, y=430, w=840, h=669, rot=-0.03, caption="다이아몬드 쪼개기 장인 (1902년 책)", enter="none"),
                  *bars(0.2, 1260, 780, [(IDEX_PEAK, "2022.3", INK), (IDEX_NOW, "2025.9", RED)], w=200, gap=130, hmax=520, fmt="{:.0f}"),
                  I("text", "n", s=f"−{IDEX_DROP}%", x=1620, y=220, size=130, color=RED, enter="slam"),
              ]}, cue={"n": f"{IDEX_DROP}%"}),
        pbeat(5, "드비어스는 지난해 영업에서만| *5억 1,100만 달러*를 잃었습니다.",
              {"kind": "items", "trans": "drop", "bg": "desk", "items": [
                  I("photo", 0, img="cert", x=620, y=440, w=900, h=574, rot=-0.03, caption="드비어스 주식 증서 (1902)", enter="none"),
                  I("num", "loss", v=EBITDA, v0=0, roll=0.9, pre="−", suf="", x=1440, y=380, size=200, color=RED, enter="slam"),
                  I("text", "loss", dt=0.3, s="백만 달러 (2025년 EBITDA)", x=1440, y=520, size=50, font="hand", color=CHALK),
              ]}, hook=True, hook_cue="loss", cue={"loss": "5억"}, react="sad"),
        pbeat(5, f"2011년엔 지분 40%가 *51억 달러*였던 회사.| 지금은 85%를 *약 10억 달러*에 넘기는 협상이| 보도되고 있습니다.",
              {"kind": "items", "group": "stake", "trans": "page", "items": [
                  I("text", 0.1, s="지분 1%의 값", x=760, y=130, size=56, font="hand", color=GRAY),
                  *bars(0.1, 480, 780, [(STAKE11, "2011년", INK, "1억 2,750만 달러"), (STAKE26, "2026년 보도", RED, "약 1,180만 달러")], w=240, gap=320,
                        hmax=560, vs=44),
                  card(0.3, 1570, 270, 600, 220, [("2011년 · 지분 40%", 44, "hand", GRAY), ("51억 달러", 84, "serif", INK)], rot=0.02),
                  card("now", 1570, 590, 600, 220, [("2026년 보도 · 지분 85%", 44, "hand", GRAY), ("약 10억 달러", 84, "serif", RED)], rot=-0.02),
              ]}, cue={"now": "85%를"}, amb=("ticker", 0.1)),
        pbeat(5, f"지분 1%의 값으로 치면| *{STAKE_DROP}%* 떨어진 셈이죠.",
              {"kind": "items", "group": "stake", "items": [
                  I("text", "n", s=f"−{STAKE_DROP}%", x=1020, y=260, size=170, color=RED, enter="slam"),
                  I("stamp", "n", dt=0.4, s="매물", x=1180, y=520, r=120, rot=-0.2),
              ]}, hook=True, hook_cue="n", cue={"n": f"{STAKE_DROP}%"}, shake=[("n", 0.7)], react="shock", quip=("n", "와…", 0.5)),

        # ================================================================ 정리 + 댓글
        pbeat(5, "1920년 *절대 안 내려간다*던 다이아몬드 값.| 그 값은 땅이 아니라| *설계*에서 나왔습니다.",
              {"kind": "items", "trans": "tear", "bg": "desk", "items": [
                  I("newsclip", 0, img="cable1920", x=620, y=440, w=980, rot=-0.025, enter="none"),
                  I("marker", 0.4, x=670, y=262, w=800, width=46, ma=0.55),
                  kin("땅이 아니라 / *설계*", "plan", x=1500, y=420, size=110, maxW=700),
              ]}, chap="정리", cue={"plan": "땅이"}, react="point"),
        pbeat(5, "공급을 잠그고, 사랑과 엮고,| 되팔지 못하게 만든 *150년짜리 설계*.| 그 설계가 지금 실험실 앞에서 흔들리고 있죠.",
              {"kind": "items", "trans": "slide", "items": [
                  kin("*150년*짜리 설계", 0.1, x=960, y=110, size=90, maxW=1000),
                  I("icon", 0.2, name="dia_vault", x=380, y=400, s=1.2, enter="pop", o={"open": 0}),
                  I("text", 0.4, s="① 공급 잠그기", x=380, y=700, size=52, font="hand", color=INK),
                  I("icon", 0.5, name="dia_ring", x=880, y=400, s=1.4, enter="pop"),
                  I("text", 0.7, s="② 사랑과 엮기", x=880, y=700, size=52, font="hand", color=INK),
                  I("icon", 0.8, name="dia_box", x=1380, y=420, s=1.4, enter="pop"),
                  I("text", 1.0, s="③ 되팔지 않기", x=1380, y=700, size=52, font="hand", color=INK),
                  I("circle", "lock", x=380, y=400, rx=230, ry=230, width=8),
                  I("circle", "love", x=880, y=400, rx=230, ry=230, width=8),
                  I("circle", "keep", x=1380, y=420, rx=230, ry=230, width=8),
                  I("icon", "lab", name="dia_lab", x=1670, y=470, s=0.85, enter="slam"),
              ]}, cue={"lock": "공급을", "love": "사랑과", "keep": "되팔지", "lab": "실험실"}, react="think"),
        pbeat(5, "A는 그래도 천연 다이아몬드.| B는 랩그로운이면 충분하다.| 댓글로 골라 주세요!",
              {"kind": "items", "trans": "drop", "bg": "cork", "items": [
                  card("a", 560, 440, 700, 560, [("A", 150, "serif", RED), ("그래도", 60, "hand", INK), ("천연 다이아몬드", 66, "serif", INK)], rot=-0.03, seed=31),
                  card("b", 1360, 440, 700, 560, [("B", 150, "serif", "#2f6db5"), ("이걸로", 60, "hand", INK), ("랩그로운", 66, "serif", INK)], rot=0.03, seed=33),
                  I("icon", "a", dt=0.3, name="dia_gem", x=560, y=120, s=0.7, enter="pop"),
                  I("icon", "b", dt=0.3, name="dia_lab", x=1360, y=120, s=0.55, enter="pop"),
                  I("text", "c", s="댓글로 A, B 골라 주세요!", x=960, y=820, size=60, color=RED, enter="slam"),
              ]}, mus="outro", cue={"a": "A는", "b": "B는", "c": "댓글로"}, react="point"),
    ]
    yt_title = "다이아몬드가 비쌌던 진짜 이유"
    desc = (
        "1920년 미국 신문 광고는 '다이아몬드 값은 절대 내려가지 않는다'고 장담했습니다. 그런데 지금 실험실 다이아몬드 도매가는 2018년보다 96% 떨어졌고, "
        "천연 다이아몬드 값도 2022년 꼭대기보다 44% 내려갔습니다. 다이아몬드 왕국 드비어스는 매물로 나와 있습니다.\n"
        "다이아몬드가 비쌌던 건 희귀해서가 아니었습니다. 공급을 잠근 수도꼭지, 사랑을 만든 광고, '영원히'에 숨은 뜻 — 150년짜리 설계의 비밀 3가지와 지금의 반전을 정리했습니다.\n\n"
        "A는 그래도 천연 다이아몬드, B는 랩그로운이면 충분하다. A vs B? 댓글로 골라 주세요.\n\n"
        "자료 (확인한 숫자, 기준일 2026년 10월 19일)\n"
        "- 1920년 10월 28일 Lynden Tribune(미국 워싱턴주) 보석상 광고 \"The diamond price will never be lowered.\" (미국 의회도서관 Chronicling America)\n"
        "- 랩그로운 다이아몬드 도매가 지수 2018년 7월 이후 -96% (Edahn Golan Diamond Research, 2026년 2분기 가격표, 2026년 7월)\n"
        "- 천연 다이아몬드 IDEX 연마 가격지수 2022년 3월 158.39 → 2025년 9월 88.13, 약 -44% (IDEX Online, 2025년 10월 5일)\n"
        "- 킴벌리 '빅 홀': 1871~1914년, 다이아몬드 2,722kg(약 1,361만 캐럿), 흙 2,250만 톤, 1872년 광부 약 5만 명 (The Big Hole 공식 사이트)\n"
        "- 첫 다이아몬드 '유레카' 21.25캐럿, 15세 소년이 1860년대 후반 오렌지강 근처에서 발견 (GIA)\n"
        "- 드비어스 연표: 킴벌리 광산 1871년 7월, 드비어스 설립 1888년 3월, 1932년 대공황 때 모든 광산 폐쇄, 1939년 첫 미국 광고, 1947년 'A Diamond Is Forever'(프랜시스 게러티), 2018년 라이트박스\n"
        "- 1889년 7월 18일 수표 533만 8,650파운드 (Gardner F. Williams, The Diamond Mines of South Africa, 1902)\n"
        "- 1900년 무렵 세계 원석 생산의 약 90%를 드비어스가 쥔 것으로 추정 (GIA, Diamond History and Lore)\n"
        "- 1921년 9월 20일 Milwaukee Leader 사설 'DIAMONDS ARE NOT PRECIOUS' (Chronicling America)\n"
        "- 1993년 드비어스 CSO 세계 원석 시장 약 80%(금액 기준), 1999년 말 재고 48억 달러 (Russell Shor, Gems & Gemology, 2005년 가을호)\n"
        "- 1938년 9월 해리 오펜하이머와 N.W. 에이어, 1938년 카르텔 다이아몬드의 약 4분의 3이 미국 약혼반지, 1919년 이후 판매량 50% 감소, 1941년 판매 +55%, "
        "신문 125곳에 스타 소식 제공, 고등학교 강연, '영원히' = 되팔지 말 것, 1950년대 말 '필수품' 보고서, 미국 판매 1939년 2,300만 달러 → 1979년 21억 달러(물가 반영 전), "
        "일본 다이아몬드 약혼반지 1967년 5% 미만 → 1981년 약 60%, 평균 크기 1캐럿(1939) → 0.28캐럿(1976), 소매 마진 100~200%, "
        "티파니 반지(10만 달러) 보석상 6곳 현금 제안 0곳(1978), 1.4캐럿 2,595파운드 → 일주일 뒤 최고 1,000파운드 "
        "(Edward Jay Epstein, \"Have You Ever Tried to Sell a Diamond?\", The Atlantic, 1982년 2월)\n"
        "- 1999년 애드버타이징 에이지 '20세기 최고의 슬로건' (NPR Here & Now, 2013년 7월 26일)\n"
        "- \"How else could two months' salary last forever?\" 1980년대 드비어스 광고 (NPR 2013 방송 속 광고 원음)\n"
        "- 라이트박스 2018년 캐럿당 800달러, 2025년 5월 폐업 발표, '도매가 90% 하락'(드비어스 주장), CEO 앨 쿡 '슈퍼마켓에서 299달러' "
        "(National Jeweler, 2025년 5월 12일 · GJEPC, 2025년 5월 9일). 실제 종료 완료 여부는 확인하지 못함\n"
        "- 미국 약혼반지 랩그로운 비율 2019년 12% → 2023년 46% → 2024년 52% → 2025년 61% (The Knot 2026 Real Weddings Study, 2026년 2월)\n"
        "- 드비어스 2025년 EBITDA -5.11억 달러 (Anglo American 2025년 실적, 2026년 2월 20일)\n"
        "- 2011년 앵글로아메리칸이 오펜하이머家 지분 40%를 51억 달러에 매입, 2026년 85% 지분을 약 10억 달러에 넘기는 협상 보도(확정 아님) "
        "(Miningmx 2026년 10월 14일, 블룸버그 인용). '지분 1%당 -91%'는 두 금액으로 계산한 값\n"
        "- 원화 환산 1달러 = 1,329.5원 (ECB 기준환율 2026년 10월 19일)\n"
        "- 옛 사진: Gardner F. Williams 1902(퍼블릭 도메인), 미국 의회도서관(이용 제한 없음: Harris & Ewing 1936, FSA/OWI 1942·1943, 1900년 무렵 광산), "
        "위키미디어 공용(1902 드비어스 주식 증서 PD, 1945 오펜하이머 사진 CC0 Nationaal Archief/ANEFO)\n"
        "- 옛 신문: 미국 의회도서관 Chronicling America (Lynden Tribune 1920, Milwaukee Leader 1921, Evening Star 1956·1957)\n"
        "- 옛 영상: Are You Ready for Marriage?(1950), How Do You Know It's Love?(1950) — 프렐링거 아카이브(archive.org), 퍼블릭 도메인\n"
        "- 지도: Natural Earth (퍼블릭 도메인). 음악·효과음은 코드로 직접 만듦\n\n"
        "#다이아몬드 #드비어스 #랩그로운다이아몬드 #경제사 #경제상식 #광고의힘"
    )
    return {"key": "diamond", "file": "KR_long_02_diamond", "yt_title": yt_title, "desc": desc, "title": ["", ""],
            "images": IMAGES, "geo": "assets/geo/world.json", "footage": FOOT, "beats": beats,
            "size": [1920, 1080], "page": 30, "hook_gap": 25, "crf": 20, "workers": 3, "style": "collage", "mood": "calm",
            "voice": "tc_68257f68bc6e3c161ab5078d", "tempo": 1.15, "edge_voice": "ko-KR-HyunsuMultilingualNeural", "edge_rate": "+15%"}


EPISODE = {"diamond": diamond}
