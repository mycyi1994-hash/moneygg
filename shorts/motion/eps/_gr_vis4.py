"""AI 골드러시 3.1판 (2026-11-19 완성 영상 비트마다 0.35·0.85 시트로 최종 검수한 뒤 고친 것) — 3판(_gr_vis3) 위에 덧붙임.

검수에서 찾은 것 → 고친 것
- 생각 구름이 이름표·숫자를 덮음 (5·9·35·37·61·64·82·84·88): 구름의 둥근 덩어리가 상자 밖으로 나와 검사기가 못 봤음
  → paper_gr.js 겹침 상자를 실제 크기로 고치고, 비트마다 자리·나오는 때를 옮김. 꼬리표와 같은 말을 되풀이하던 구름(84·88)은 뺌.
- 시스코 선 그래프 (75~78·86): '세계 1위' 표시가 제목을, '이익의 97배' 가 눈금 $40 을 덮음 → 표시를 꼭짓점 오른쪽으로, 그래프를 왼쪽으로.
- 일기 지면(29)에 한 줄뿐 → 일기 세 줄을 다 찍고 지면을 줄임. 30 직독직해 판이 광부 얼굴을 덮음 → 판을 줄임.
- 막대가 cue 에 맞춰 늦게 떠서 빈 축만 보이던 곳 (31·47·57) → 첫 막대를 비트 시작에.
- 41 거의 새까만 화면(1달러 지폐 영상) → 1848 옛 영상에서 2026 데이터센터로 넘어가는 바탕.
- 화면 끝: 21 브래넌·82 리바이가 오른쪽 끝에 잘림, 43 '7천억+' 이 오른쪽 끝에 붙음 → 안쪽으로.
- 38 리바이스 광고가 청바지를 덮음 → 38 에선 뺌 (같은 광고가 82 에서 크게 나옴).
- 옛 영화 글자 카드(The Chilkoot Pass… / The Top of the Pass.)가 3·69 바탕에 보임 → _gr_assets 구간을 글자 카드 앞에서 끊음, 3 은 느리게 재생.
- 말풍선 꼬리가 얼굴을 가로지름 (12·46·55) → paper_gr.js 꼬리를 머리 위에서 멈춤.
"""
from __future__ import annotations

from ._gr_vis import FULL, VIS, I, N
from ._gr_vis2 import items


def find(k, typ, n=0, **match):
    hits = [it for it in items(k) if it.get("type") == typ and all(it.get(a) == b for a, b in match.items())]
    assert len(hits) > n, (k, typ, match, len(hits))
    return hits[n]


def bub(k, who):
    return find(k, "gr_char", who=who)["bubbles"]


# ---------------------------------------------------------------- 생각 구름 ↔ 글자
bub(5, "brannan")[0]["out"] = "h"                                          # '해피엔딩?' 이 뜰 때 생각은 사라짐
for k, title_y in ((9, 80), (35, 80)):                                     # 이름표는 위로, 인물은 조금 작게·아래로 → 구름이 이름 아래에
    find(k, "text").update(y=title_y)
    find(k, "gr_char").update(s=0.66, y=730)
find(37, "nxana_num").update(y=190)
find(37, "text").update(y=300)
find(37, "gr_char", who="levi").update(y=820)
bub(37, "levi")[0]["side"] = -1
find(61, "gr_bars").update(x=780, w=960)
find(61, "text").update(x=780)
find(61, "gr_char", who="worker").update(x=1760)
find(64, "mint_rstamp").update(x=1440, y=160)
bub(82, "levi")[0].update(t=0.4, out="n")                                 # '170년+' 이 뜨면 생각은 사라짐
find(82, "gr_char", who="levi").update(x=1650)
for who in ("brannan", "levi"):                                          # 꼬리표(손님: …)와 같은 말 → 구름 뺌
    find(84, "gr_char", who=who).pop("bubbles", None)
    find(88, "gr_char", who=who).pop("bubbles", None)

# ---------------------------------------------------------------- 시스코 선 그래프
for k in (74, 75, 76, 77, 78, 86):
    for it in items(k):
        if it.get("type") != "gr_line":
            continue
        it.update(x=950, w=1360)
        it["marks"] = [dict(m) for m in it["marks"]]
        for m in it["marks"]:
            if m["s"] == "이익의 97배":
                m.update(align="left", dx=80, dy=70)
            elif m["s"].startswith("세계 1위"):
                m.update(align="left", dx=50, dy=0)
    for it in items(k):
        if it.get("type") == "gr_char" and it.get("who") == "chambers":
            it["x"] = 1790
find(77, "gr_dual").update(x=1290, y=380)

# ---------------------------------------------------------------- 빈 지면·빈 축·빈 화면
find(29, "gr_page").update(h=560, lines=["Ten months since I left home,", "and have not made a dollar", "but am in debt for my board."], tl=0.7)
find(30, "gr_dual").update(x=830, w=1300)
b31 = find(31, "gr_bars")
b31.update(y=470, h=400)
b31["bars"][0]["t"] = 0.3
find(47, "gr_bars")["bars"][0]["t"] = 0.4
b57 = find(57, "gr_bars")
b57.update(y=490, h=420)
b57["bars"][0]["t"] = 0.4
find(57, "text").update(y=80)

VIS[41]["vis"]["items"][:] = [it for it in items(41) if not (it.get("type") == "mint_raw" and it.get("clip") == "gr_sh_dollar")]
items(41)[0:0] = [
    I("mint_raw", 0, clip="gr_climb", zoom=[1.0, 1.06], grade="sepia(0.55) brightness(0.5) blur(2px)", vig=0.6, out="n", odur=0.6, **{**FULL, **N}),
    I("mint_raw", "n", clip="gr_msf_racks", zoom=[1.0, 1.06], grade="saturate(0.7) brightness(0.45) blur(2px)", vig=0.6, **{**FULL, **N, "in": "fade"}),
]

# ---------------------------------------------------------------- 화면 끝·겹침
find(21, "gr_char", who="brannan").update(x=1640)
find(43, "gr_bars").update(x=720, w=1040)
find(43, "nxana_num").update(x=1500)
find(43, "text").update(x=1500)
VIS[38]["vis"]["items"][:] = [it for it in items(38) if it.get("type") != "mint_print"]   # 광고 인화는 82 에서 크게 나옴 → 여기선 빼서 청바지 삽입 샷만
find(3, "mint_raw").update(rate=0.62)                                      # 글자 카드 앞 3.6초 구간을 비트 길이(약 5.7초)에 맞게 느리게
