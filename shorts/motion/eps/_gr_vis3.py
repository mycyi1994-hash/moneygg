"""AI 골드러시 3판 (2026-11-19 영상미 계획 https://claude.ai/artifact/CFdyUGEyyN3fPpjfZ3beUT) — 2판(_gr_vis2) 위에 덧붙임.

샷 설계 (비트 → 샷 종류): 같은 종류 연속 금지. 종류 = 전경 깊이(사진 2.5D) · 근접(캐릭터 크게) · 삽입(물건 확대) · 지도 · 매치 컷 · 걷기 · 문서 · 막대 ·
롱테이크. 시대 색(gr_grade: 1848 세피아·번짐·긁힘 / 2026 청록·빛 줄무늬)은 모든 비트에.
사진 깊이(gr_depth): 풍경은 가로 띠(아래 = 가까움), 초상은 인물 타원. 카메라가 그 사이를 지나가고 초점이 옮겨 감.
"""
from __future__ import annotations

from ._gr_vis import FULL, VIS, I, N, txt
from ._gr_vis2 import ERA_2026, add, char, items

SHOT: dict = {}


def depth(img, layers, cam, focus=None, grade="sepia(0.35) contrast(1.06)", t=0, **kw):
    return I("gr_depth", t, img=img, layers=layers, cam=cam, **({"focus": focus} if focus else {}), grade=grade, **{**FULL, **N, **kw})


def prop(t, kind, x, y, ps=2.6, **kw):
    return I("gr_prop", t, kind=kind, x=x, y=y, ps=ps, **{**N, **kw})


def replace(k, new_items, shot, **vk):
    VIS[k]["vis"]["items"][:] = new_items
    VIS[k]["vis"].update(vk)
    SHOT[k] = shot


# 띠 깊이 (풍경 사진: 아래일수록 가까움)
SF = [{"band": [0.30, 0.66], "d": 0.45}, {"band": [0.58, 1.05], "d": 0.95}]
CAMP = [{"band": [0.34, 0.70], "d": 0.5}, {"band": [0.64, 1.05], "d": 1.0}]
SHIPS = [{"band": [0.40, 1.05], "d": 0.85}]
MILL = [{"band": [0.50, 1.05], "d": 0.9}]
PORTRAIT = [{"ell": [0.5, 0.5, 0.36, 0.56], "d": 0.95, "feather": 0.03}]

# ---------------------------------------------------------------- 1848
# 7: 지도(캘리포니아 → 콜로마)로 들어가 → 제재소 스케치 깊이 (한 비트 안 컷)
CITIES = [{"lon": -122.42, "lat": 37.77, "name": "샌프란시스코", "big": True, "dx": -22, "dy": 30, "align": "right"},
          {"lon": -121.47, "lat": 38.58, "name": "서터 요새", "dx": 22, "dy": 30},
          {"lon": -120.89, "lat": 38.80, "name": "콜로마", "big": True, "dx": 24, "dy": -26, "sub": "1848.1.24 금 발견", "sdx": 0, "sdy": 40}]
replace(7, [
    I("mint_map", 0, x=960, y=420, w=1700, h=860, bounds=[-125.0, -117.0, 36.7, 39.9], route=[[-122.42, 37.77], [-121.9, 38.05], [-121.47, 38.58], [-120.89, 38.80]],
      rt=[0.3, 2.4], cities=CITIES, compass=[650, -300, 90], out="m", odur=0.5, **N),
    depth("gr_mill1849", MILL, [[0, [-0.4, 0, 1.0]], [9.6, [0.5, -0.2, 1.12]]], t="m", **{"in": "fade"}),
    I("mint_print", "m", img="gr_marshall_mill", x=1430, y=430, w=560, h=444, cap="서터 제재소 앞의 제임스 마셜 · 1850", rot=0.04, enter="drop", dt=0.6),
    txt(0.3, "1848. 1. 24", 420, 180, size=72),
], "지도 → 전경 깊이", set="map")
VIS[7]["kw"]["cue"] = {"m": "목수"}

# 11·12: 샌프란시스코 항구 깊이 + 브래넌이 왼쪽에서 걸어 들어옴 → 12 근접(크게) 외침
VIS[11]["vis"]["items"][0] = depth("gr_sf1851", SF, [[0, [-0.6, 0.1, 1.0]], [4.3, [-0.1, 0, 1.06]]], slot="bg", slotCut=True)
char(11, "brannan", move=[[0, -620], [1.4, 0]])
VIS[12]["vis"]["items"][0] = depth("gr_sf1851", SF, [[0, [-0.1, 0, 1.06]], [2.8, [0.2, -0.1, 1.14]]], cont=True, slot="bg")
char(12, "brannan", s=1.05, y=760)                                         # 근접: 외치는 얼굴을 크게
SHOT[11], SHOT[12] = "전경 깊이 + 걷기", "근접"

# 14: 버려진 배들 깊이 (초점이 먼 배 → 가까운 배)
VIS[14]["vis"]["items"][0] = depth("gr_ships", SHIPS, [[0, [0.4, 0, 1.0]], [5.1, [-0.4, -0.1, 1.1]]], focus=[[0, 0.3], [5.1, 0.85]])
VIS[14]["kw"].pop("cam", None)
SHOT[14] = "전경 깊이 + 초점 이동"

# 20: 삽 값 — 삽 확대 삽입 샷 + 꼬리표
items(20).insert(1, prop(0.1, "shovel", 1500, 470, ps=2.2, rot0=0.25))
for it_ in items(20):
    if it_.get("type") == "mint_mtag":
        it_["x"] = {520: 420, 1000: 820, 1480: 1180}.get(it_["x"], it_["x"])
SHOT[20] = "삽입(삽)"

# 23: 근접 — 브래넌 크게, 손에 삽
for it_ in items(23):
    if it_.get("type") == "gr_char":
        it_.update(s=0.95, y=800, x=430)
SHOT[23] = "근접"

# 29·30: 일기 — 광부 근접(크게, 걱정), 30 은 같은 그룹이라 그대로 이어짐
char(29, "miner", s=0.85, y=820, x=1680)
SHOT[29] = "문서 + 근접"

# 36: 리바이가 1906 거리를 걸어 들어옴
char(36, "levi", move=[[0, 420], [2.6, 0]])
SHOT[36] = "실사 + 걷기"

# 38: 리벳 박은 바지 삽입 샷
items(38).append(prop(0.3, "jeans", 1530, 520, ps=1.6, rot0=0.08))
for it_ in items(38):
    if it_.get("type") == "mint_print":
        it_.update(x=1560, y=300, w=360, h=357, rot=-0.06)
SHOT[38] = "문서 + 삽입(청바지)"

# 51: 매치 컷 — 같은 자리에서 1848 삽이 2026 칩으로
replace(51, [
    I("mint_raw", 0, img="gr_longtom", grade="sepia(0.5) brightness(0.5) blur(4px)", zoom=[1.05, 1.1], vig=0.6, out="c", odur=0.4, **{**FULL, **N}),
    prop(0, "shovel", 960, 470, ps=2.6, rot0=0.12, out="c", odur=0.35),
    txt(0.2, "1848의 삽", 400, 440, size=80, out="c", odur=0.3),
    I("mint_raw", "c", clip="gr_msf_boards", grade="saturate(0.7) brightness(0.5) blur(3px)", zoom=[1.0, 1.06], vig=0.6, **{**FULL, **N, "in": "fade"}),
    prop("c", "chip", 960, 470, ps=2.6, rot0=0.12),
    txt("c", "2026의 삽", 1520, 440, size=80, color="#7fd6ff"),
], "매치 컷", set="silicon")

# 55: 젠슨 황 근접 (말풍선)
char(55, "jensen", s=1.0, y=760)
SHOT[55] = "근접"

# 68: 금광 캠프 깊이 (회사 채굴 시대로 넘어감)
VIS[68]["vis"]["items"][0] = depth("gr_camp1850", CAMP, [[0, [0.5, 0.1, 1.0]], [7.7, [-0.5, -0.1, 1.14]]], focus=[[0, 0.95], [7.7, 0.4]],
                                   grade="sepia(0.5) contrast(1.08)")
VIS[68]["kw"].pop("cam", None)
SHOT[68] = "전경 깊이 + 초점 이동"

# 70: 연필 묶음 삽입 + 브래넌이 집집마다 걸음
items(70).append(prop(0.2, "pencil", 1180, 520, ps=1.4, rot0=-0.2))
char(70, "brannan", move=[[0, -260], [2.5, 0]])
for it_ in items(70):
    if it_.get("type") == "mint_mtag":
        it_.update(x=1560, y=300)
SHOT[70] = "걷기 + 삽입(연필)"

# 71: 브래넌 초상 깊이 (인물 떼어 냄), 흑백
VIS[71]["vis"]["items"][0] = depth("gr_brannan", PORTRAIT, [[0, [0, 0, 1.0]], [8.0, [0, -0.2, 1.12]]], focus=[[0, 0.95], [6, 0.95]],
                                   grade="grayscale(1) brightness(0.5) contrast(1.1)")
SHOT[71] = "초상 깊이"

# 4·9·35·67·80: 초상·인화 사진은 그대로(책상 위 인화 = '문서' 샷), 4 는 전경 깊이로
VIS[4]["vis"]["items"][0] = depth("gr_camp1850", CAMP, [[0, [-0.4, 0, 1.0]], [7.0, [0.4, -0.1, 1.1]]])
SHOT[4] = "전경 깊이"
VIS[4]["vis"].pop("set", None)

# ---------------------------------------------------------------- 진짜 자료가 없던 장면: 실제 영상 판을 옅게 (1848 = 옛 영상, 2026 = 데이터센터)
OLD = ["gr_pan_wide", "gr_mkt_wide", "gr_camp", "gr_line", "gr_pan_close", "gr_mkt_auto"]
NEW = ["gr_msf_racks", "gr_msf_ext", "gr_msf_cables", "gr_sh_roll"]
MEDIA = {"mint_raw", "mint_print", "gr_depth", "footage", "mint_rawoff", "mint_lens"}


def has_media(k):
    return any(it.get("type") in MEDIA or (it.get("type") == "gr_flow") for it in items(k))


from ._gr_vis2 import plate  # noqa: E402

n_old = n_new = 0
for k in sorted(VIS):
    if has_media(k):
        continue
    if k in ERA_2026:
        items(k).insert(0, plate(NEW[n_new % len(NEW)], 0.26))
        n_new += 1
    else:
        p_ = plate(OLD[n_old % len(OLD)], 0.24)
        p_["grade"] = "sepia(0.6) brightness(0.55) blur(3px)"
        items(k).insert(0, p_)
        n_old += 1

# ---------------------------------------------------------------- 시대 색 (모든 비트, 맨 위·화면 고정)
for k in VIS:
    add(k, I("gr_grade", 0, x=960, y=440, era="s" if k in ERA_2026 else "w", z=9, depth=0, **N))
