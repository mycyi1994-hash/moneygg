"""AI 골드러시 편 화면 2판 (2026-11-19 사용자 피드백): _gr_vis.VIS 위에 덧붙임.

피드백: "테두리 안이 비어 있다(상자만 먼저 뜨고 글은 나중·한 줄만 있는 큰 판)" · "캐릭터 가슴이 투명" · "말풍선이 하나도 없다 — TTS 없이도
말풍선으로 그들의 생각을 정리할 수 있잖아" · "영상미 2배 더 풍성하게" · "BGM·효과음 재탕".
- 인물마다 말풍선(실제 한 말 = 인쇄체 말풍선, 영어 원문 위) 또는 생각 구름(손글씨, 사실을 바탕으로 한 그 사람의 처지 정리).
  실존 현역 인물(올트먼·젠슨 황)은 실제 공개 발언만 말풍선으로, 지어낸 속마음은 넣지 않음.
- 손에 든 물건(hold): 삽·냄비·금 병·청바지·칩·연필·종이·금화.
- 모든 장면에 공기층 gr_air (1848 = 먼지·빛줄기·사금 반짝, 2026 = 빛 점) + 2026 막대·숫자 장면엔 옛/실제 영상 판을 옅게 깔기(plate).
- 상자·판·카드의 줄은 비트 시작부터 차례로 다 나옴(gold.fill_boxes) — 큰 판에 한 줄만 있던 것은 판을 줄임.
"""
from __future__ import annotations

from ._gr_vis import VIS, I, N, raw

ERA_2026 = set(range(0, 4)) | set(range(41, 67)) | set(range(72, 80)) | set(range(85, 90))


def items(k):
    return VIS[k]["vis"]["items"]


def add(k, *its):
    items(k).extend(its)


def char(k, who, n=0, **kw):
    """비트 k 의 who 캐릭터(n 번째)에 말풍선·물건 등을 붙임."""
    cs = [it for it in items(k) if it.get("type") == "gr_char" and it.get("who") == who]
    assert cs, (k, who)
    cs[n].update(kw)


def think(s, t=0.4, **kw):
    return {"s": s, "t": t, "kind": "think", **kw}


def say(s, t=0.4, en=None, **kw):
    return {"s": s, "t": t, **({"en": en} if en else {}), **kw}


def plate(clip, a=0.3, **kw):
    """2026 막대·숫자 장면 뒤에 옅게 깐 실제 영상 (바탕 무늬 위에 겹쳐 늘 움직임)."""
    it = raw(clip, grade="saturate(0.7) brightness(0.55) blur(3px)", vig=0.6, **kw)
    it["alpha"] = a
    it["z"] = -1
    return it


def ch2(who, x, y=640, s=0.5, **kw):
    return I("gr_char", kw.pop("t", 0.3), who=who, x=x, y=y, s=s, **{**N, **kw})


# ---------------------------------------------------------------- 콜드 오픈
char(2, "altman", bubbles=[think("번 돈보다/쓰는 돈이 더 많다", 0.6)])
items(4)[1].update(x=1380, y=140)
add(4, ch2("miner", 1560, 690, 0.52, seed=8, look=-0.4, hold="pan", bubbles=[think("여기서 금이/나온다며?", 0.8)]))
char(5, "brannan", hold="shovel", bubbles=[think("나는 금 대신/삽을 판다", 0.5, side=1)])
items(5)[2].update(x=1160, y=170)

# ---------------------------------------------------------------- 1848
char(9, "brannan", bubbles=[think("금이 나왔다고?/다들 삽이 필요하겠군", 0.6, side=-1)])
items(9)[2].update(y=80)
VIS[10]["vis"]["items"][0].update(x=560, w=760, h=563)
VIS[10]["vis"]["items"][1].update(x=1180, w=520)                       # 카드를 왼쪽으로 → 오른쪽에 브래넌
add(10, ch2("brannan", 1700, 700, 0.5, seed=4, hold="shovel", mood="smug", bubbles=[think("더 큰 가게,/더 많은 물건", 0.5)]))
char(11, "brannan", hold="bottle", holdUp=0.0)
char(12, "brannan", hold="bottle")
char(15, "miner", bubbles=[think("신문사까지/문을 닫았네", 0.5)])
char(18, "miner", bubbles=[think("대통령이/진짜라고 했대!", "c")])
items(18)[2].update(y=70)
char(21, "brannan", hold="shovel")
items(21)[-1].update(x=1720)                                           # 숫자 아래 → 오른쪽으로
add(22, ch2("brannan", 1600, 690, 0.52, seed=4, mood="smug", hold="coin", bubbles=[think("석 달 만에/3만 6천 달러", "n")]))
add(23, ch2("brannan", 400, 690, 0.52, seed=4, mood="smug", look=0.4, hold="shovel", bubbles=[think("나는/금광에 안 간다", 0.6)]))
char(25, "miner", hold="pan", bubbles=[think("금만 찾으면/부자가 되겠지", 0.4)])
for it_ in items(27):
    if it_.get("type") == "mint_mtag":
        it_["x"] = 1170
char(27, "miner", hold="shovel", bubbles=[think("상자 25달러,/장화 16달러…", "c")])
char(28, "miner", bubbles=[think("한 달 캐서/39달러…", "m")])
char(29, "miner", hold="paper", holdUp=0.3)
add(31, ch2("miner", 1660, 690, 0.5, seed=8, mood="worry", look=-0.4, hold="pan", bubbles=[think("하루 6달러라니", "b")]))
VIS[32]["vis"]["items"][:] = [it for it in items(32) if it.get("type") != "mint_scrawl"]
add(32, ch2("brannan", 1640, 690, 0.5, seed=4, mood="smug", look=-0.4, hold="coin", bubbles=[think("그 금은 결국/가게로 온다", "p")]))

# ---------------------------------------------------------------- 리바이
char(35, "levi", bubbles=[think("광부들에겐/튼튼한 천이 필요해", 0.6)])
char(36, "levi", bubbles=[think("천과 잡화를/팔자", 0.5)])
char(37, "levi", hold="jeans", bubbles=[think("주머니가/자꾸 찢어진다고?", 0.6)])
char(37, "levi", x=1700, y=780)
items(37)[1].update(y=230)
items(37)[2].update(y=350)
for who, s_ in (("miner", "금!"), ("brannan", "삽!"), ("levi", "바지!")):
    char(40, who, s=0.6, y=670, bubbles=[think(s_, {"miner": "a", "brannan": "b", "levi": "c"}[who], size=80)],
         hold={"miner": "pan", "brannan": "shovel", "levi": "jeans"}[who])

items(17)[0].update(h=330, y=400)                                     # 글 없는 신문 지면은 머리만 (빈 종이 판 줄임)
items(17)[1].update(y=470)

# 41: 한 줄짜리 큰 전광판 → 판을 줄이고 줄을 가운데로, 금 긋던 선 뺌
b41 = items(41)[1]
b41.update(h=230, rule=None, rows=[{"s": "1848", "x": -440, "y": 34, "size": 120, "color": "#ffb341"},
                                    {"s": "→ 2026", "x": 20, "y": 34, "size": 120, "color": "#5cff7a"}])

# ---------------------------------------------------------------- 2026
for k, clip in ((43, "gr_msf_ext"), (44, "gr_msf_cables"), (47, "gr_msf_racks"), (53, "gr_msf_boards"), (57, "gr_sh_roll"),
                (61, "gr_msf_boards"), (64, "gr_sh_digits"), (59, "gr_msf_cables")):
    items(k).insert(0, plate(clip, 0.32))
char(46, "altman", hold=None)
items(47)[1].update(x=700)
char(47, "altman", x=1680, bubbles=[say("올해 말 연 매출 환산/200억 달러를 넘길 것", "e", en="above $20 billion in annualized revenue run rate")])
add(49, ch2("worker", 1600, 690, 0.55, seed=3, look=-0.5, out="end", cut=True, bubbles=[think("내 구독료는/어디로 갈까?", 0.6)]))
char(52, "jensen", hold="chip")
char(54, "jensen", hold="chip")
char(55, "jensen", hold="chip")
add(61, ch2("worker", 1720, 700, 0.48, seed=3, look=-0.4, bubbles=[think("HBM 절반은/한국에서", "s")]))
items(64)[-1].update(x=1480, y=190) if items(64)[-1].get("type") == "mint_rstamp" else None
add(64, ch2("worker", 1720, 700, 0.48, seed=6, look=-0.4, bubbles=[think("반도체가/거의 다", "s")]))

# ---------------------------------------------------------------- 반전·답
char(67, "brannan", hold="coin")
char(69, "brannan", bubbles=[think("현금이…/없다", "c")])
char(70, "brannan", hold="pencil", bubbles=[think("연필 사세요…", "p")])
char(80, "levi", hold="jeans", bubbles=[think("금광이 끝나면?", 0.5)])
char(82, "levi", hold="jeans", x=1720, bubbles=[think("광부가 아니어도/바지는 필요하지", "n")])
items(82)[1].update(y=210)
items(82)[2].update(y=380)
char(84, "brannan", bubbles=[think("금 캐는/사람만", 0.4)])
char(84, "levi", hold="jeans", bubbles=[think("일하는/모든 사람", "l")])
char(88, "brannan", bubbles=[think("?", "b", size=80)])
char(88, "levi", bubbles=[think("?", "l", size=80)])

# ---------------------------------------------------------------- 공기층 (모든 장면)
DARK_1848 = {8, 23, 25, 31, 33, 34, 68, 71}
for k in VIS:
    if k in ERA_2026:
        add(k, I("gr_air", 0, x=960, y=440, kind="data", n=70, seed=k, z=5, depth=0.5, **N))
    else:
        add(k, I("gr_air", 0, x=960, y=440, kind="gold" if k in (8, 12, 21, 23, 25) else "dust", n=80 if k in DARK_1848 else 55, beam=0.8 if k not in DARK_1848 else False,
                 seed=k, z=5, depth=0.5, **N))
add(63, I("gr_air", 0, x=960, y=440, kind="coins", n=10, seed=63, z=4, **N))

# 시스코 롱테이크 (74~78 같은 그룹): 어두운 전광판 바탕이라 멈춰 보이던 것 → 1950 교환기 영상을 옅게 깔아 그룹 끝까지 흐름
items(74).insert(0, plate("gr_sw_rack2", 0.22))
