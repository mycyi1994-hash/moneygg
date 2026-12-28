"""housing(4편) 화면 도우미 — 세 토막(_hp_vis_a·b·c)이 같은 얼굴로 나오게 여기 것만 씀. 좌표 = 패널(가운데 960, 440 · 1920×880, 아래 자막 띠).

  street(구간, off=, rate=, crop=(x0,y0,x1,y1))  화면 가득 진짜 영상 (crop = 원본 1920×1080 에서 쓸 네모)
  sky(사진, cam=[[t,[x,y,z]]…])                  우주 사진 화면 가득 (겹 없음)
  photo(사진, …)                                 지상 사진 화면 가득 (전경 그대로) · smudge(사진, 자리들, …) 그 위 상호만 흐리게 · apt_forest() 2007 아파트 숲 한 벌
  shade('left')                                  글 뒤 넓은 그늘 (밝은 영상 위)
  when(2009) · when(2018, '압구정동')            때 표시: '2009년 촬영' · '2018년 압구정동'. 오른쪽 위 구석 같은 자리(오른쪽 끝 1800)·38px·밝기 60%쯤 (모든 비트 공통)
  spot('hp_iss62n', '노원')                     북쪽이 위인 위성 사진(sky 로 깐 것)에서 지명의 그림칸 자리 (_hp_assets)
  big(숫자) · say(글) · note(단서)               숫자 120px+ · 글 44px+ · 단서 36px+  (모두 depth=0, 어두운 그림 위 흰 글 + 그림자, 종이 띠 없음)
  air(kind)                                      공기층 (모든 비트에 하나)
  put(비트, items, kw, **vis)                    VIS 에 넣음 — 비트마다 한 번
"""
from __future__ import annotations

from ._hp_assets import FOOTAGE, spot  # noqa: F401  (spot 은 화면 파일이 여기서 가져다 씀)
from ._hp_script import S
from ._items import V
from ._kit import I

CAP = {kw["k"]: cap for cap, _, kw in S}
N = {"in": "none"}
CEN = dict(x=960, y=440)
FULL = dict(x=960, y=440, w=2040, h=1180)
GOLD, WHITE, SOFT, RED, YEL, INK = "#ffc93c", "#ffffff", "#dfe6ee", "#ff6b5e", "#ffe066", "#1d1712"
MINUS = "\u2212"                                                    # 화면 숫자의 빼기표: 하이픈보다 길어 '-11%' 가 '11%' 로 읽히지 않음. 내린 값은 RED, 오른 값은 GOLD
NOTE_KEY = "노란 쪽지 = 사려는 사람"                                    # 집 그림이 그려진 쪽지가 '집'이 아니라 '사려는 사람'이라는 안내 (0:18 · 1:46 · 4:57)
W0, H0 = 1920, 1080                                                 # 영상 원본 크기 (2009 지하철)


def _view(crop, w, h) -> dict:
    """crop=(x0,y0,x1,y1) 원본 네모 → mint_raw 의 zoom·fx·fy (네모 가운데를 지키고, 화면 비율에 맞게 바깥으로 넓히지 않고 안쪽으로 맞춤)."""
    x0, y0, x1, y1 = crop
    r = w / h
    cw, ch = x1 - x0, y1 - y0
    if cw / ch > r:
        cw2 = ch * r
    else:
        cw2 = cw
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    bw, bh = (W0, W0 / r) if W0 / H0 <= r else (H0 * r, H0)          # cover 로 자른 기본 네모
    z = bw / cw2
    sw, sh = bw / z, bh / z
    fx = (cx - sw / 2) / (W0 - sw) if W0 - sw > 1 else 0.5
    fy = (cy - sh / 2) / (H0 - sh) if H0 - sh > 1 else 0.5
    return {"z": round(z, 4), "fx": round(min(1, max(0, fx)), 4), "fy": round(min(1, max(0, fy)), 4)}


def street(clip: str, t=0, *, off: float = 0.0, rate: float = 1.0, crop=None, z: float = 1.0, push: float = 0.05, fx=0.5, fy=0.5,
           grade: str = "contrast(1.05) saturate(0.95)", **kw) -> dict:
    """진짜 영상 화면 가득. off = 구간 안 시작(초) · rate = 빠르기(0.5 = 느리게) · push = 보여 주는 동안 다가가는 만큼.
    한 영상을 다음 비트까지 한 장면으로 이을 땐 뒤 비트에 off = 앞 비트에서 튼 길이, 둘 다 push=0 (또는 뒤 비트 hold=True: 앞 그림을 그대로 붙듦)."""
    assert clip in FOOTAGE, clip
    v = _view(crop, FULL["w"], FULL["h"]) if crop else {"z": z, "fx": fx, "fy": fy}
    return I("mint_rawoff", t, clip=clip, page=f"off{off:g}", off=round(off / rate, 3), rate=rate,   # page = 때 이름표: 앞 비트와 같은 영상이라도 시작점이 다르면 새 그림으로 봄 (없으면 엔진이 '이어지는 그림'으로 보고 끝 장에 멈춤)
             zoom=[v["z"], round(v["z"] * (1 + push), 4)], fx=v["fx"], fy=v["fy"],
             grade=grade, vig=kw.pop("vig", 0.42), grainA=kw.pop("grainA", 0.05), kb=kw.pop("kb", 9), **{**FULL, **N, **kw})


def sky(img: str, cam, t=0, *, grade="contrast(1.08)", **kw) -> dict:
    """우주에서 본 사진: 겹 없이 카메라만. cam = [[초|cue, [x, y, 확대]]…] (x·y = -1~1)."""
    return I("gr_depth", t, img=img, layers=[], cam=cam, grade=grade, **{**CEN, "w": 2040, "h": 1180, **N, **kw})


def photo(img: str, t=0, *, zoom=(1.0, 1.06), fx=0.5, fy=0.5, grade="contrast(1.04)", **kw) -> dict:
    return I("mint_raw", t, img=img, zoom=list(zoom), fx=fx, fy=fy, grade=grade, vig=kw.pop("vig", 0.42), grainA=kw.pop("grainA", 0.05), **{**FULL, **N, **kw})


def smudge(img: str, boxes, *, x, y, w, h, grade="contrast(1.04)", px: int = 8) -> list:
    """사진 속 상호·단지 이름만 초점을 흐린 조각들 (2007 아파트 숲에만 씀 — 다른 사진은 글자를 지운 사본 _hp_assets.CLEAN). photo(img, x=, y=, w=, h=, zoom=(1, 1), vig=False) 바로 뒤에 같은 자리·크기로 얹음. boxes = [(x0, y0, x1, y1)…] 사진 속 자리 0~1."""
    out = []
    for x0, y0, x1, y1 in boxes:
        fw, fh = x1 - x0, y1 - y0
        z = 1 / fw if fw * w / (fh * h) >= w / h else 1 / fh          # 그 네모만 같은 크기·같은 자리에 겹침
        out.append(photo(img, x=round(x + ((x0 + x1) / 2 - 0.5) * w, 1), y=round(y + ((y0 + y1) / 2 - 0.5) * h, 1), w=round(fw * w), h=round(fh * h), zoom=(z, z),
                         fx=x0 / (1 - fw), fy=y0 / (1 - fh), media=False, grain=False, vig=False, grade=f"blur({px}px) {grade}"))
    return out


def apt_forest() -> list:
    """2007년 아파트 숲 (o_buy 0:03 · c4_jan 3:07 = 회수라 똑같아야 해서 한 곳에서 만듦). 전경 그대로 — 오른쪽 끝 단지 이름과 자동차 회사 광고 둘만 흐림 (아래 큰 회사 간판은 화면 밖에 있어야 함: 카메라를 더 내리지 말 것)."""
    at = dict(x=960, y=660, w=2040, h=1530, grade="contrast(1.06) saturate(0.85) brightness(0.8)")
    return [photo("hp_cm_aptrows", zoom=(1, 1), vig=False, **at), *smudge("hp_cm_aptrows", ((0.884, 0.538, 0.914, 0.574), (0.630, 0.612, 0.697, 0.658), (0.545, 0.682, 0.598, 0.713)), px=5, **at),
            shade("left", 0.72, reach=0.62), shade("bottom", 0.45, reach=0.3), when(2007)]


SHADOW = {"raw": True, "soft": True, "depth": 0}


def say(t, s, x, y, size=52, *, color=WHITE, **kw) -> dict:
    """화면 글 한 줄 (고딕)."""
    assert size >= 44, f"글은 44px 이상: {s}"
    return I("text", t, s=s, x=x, y=y, size=size, font="sans", weight=kw.pop("weight", 700), color=color, **{**SHADOW, **kw})


def note(t, s, x, y, size=38, *, color=SOFT, **kw) -> dict:
    """단서·기준 (작은 글, 36px 이상)."""
    assert size >= 36, f"단서는 36px 이상: {s}"
    return I("text", t, s=s, x=x, y=y, size=size, font="sans", weight=600, color=color, **{**SHADOW, **kw})


def big(t, s, x, y, size=200, *, color=GOLD, **kw) -> dict:
    """주인공 숫자 (한 화면에 하나)."""
    assert size >= 88, f"숫자는 크게: {s}"
    return I("text", t, s=s, x=x, y=y, size=size, font="sans", weight=900, color=color, stroke="rgba(5,7,12,0.92)", sw=0.07, enter=kw.pop("enter", "pop"), **{**SHADOW, **kw})


def note_key(t, y=98, x=960, **kw) -> dict:
    """'노란 쪽지 = 사려는 사람' 안내 한 줄. 종이 위쪽 빈자리에 (아래쪽은 쪽지가 붙음)."""
    return say(t, NOTE_KEY, x, y, 58, stroke="rgba(5,7,12,0.88)", sw=0.2, **{"enter": "fade", "dur": 0.25, **kw})


def shade(side: str = "left", a: float = 0.62, t=0, reach: float = 0.55, **kw) -> dict:
    """글 뒤 넓은 그늘 (진짜 영상 위 글이 밝은 곳에 놓일 때): left·right·top·bottom 끝에서 가운데로 옅어짐. 글보다 먼저(앞 순서) 넣을 것."""
    d, st = ("h", "v")[side in ("top", "bottom")], [[0, f"rgba(4,7,13,{a})"], [reach, "rgba(4,7,13,0)"], [1, "rgba(4,7,13,0)"]]
    if side in ("right", "bottom"):
        st = [[0, "rgba(4,7,13,0)"], [round(1 - reach, 3), "rgba(4,7,13,0)"], [1, f"rgba(4,7,13,{a})"]]
    return I("nxthumb_grad", t, dir=d, stops=st, depth=0, **{**CEN, "w": 2040, "h": 1180, **N, **kw})


WHEN = "#d3d7de"                                                    # 때 표시 밝기: 숫자의 제목처럼 읽히지 않게 흰 글보다 어둡게. 밝은 하늘 위에서도 읽히게 테두리를 진하게


def when(s, place=None, t=0, **kw) -> dict:
    """때 표시 (출처가 아님): 오른쪽 위 구석 같은 자리·같은 크기. when(2009) → '2009년 촬영', when(2018, "압구정동") → '2018년 압구정동'
    (곳은 이름을 꼭 밝혀야 하는 압구정동·상계동·서울역만). 나타나는 시각은 t= (초 또는 cue).
    옛 꼴 when("2013 서울", 1.3, …) 도 그대로 됨: 글은 준 대로, 둘째 값은 시각."""
    if isinstance(s, str):
        if place is not None:                                        # 옛 꼴: 둘째 자리 = 나타나는 시각
            t = place
    else:
        if isinstance(place, (int, float)):
            place, t = None, place
        s = f"{int(s)}년 {place or '촬영'}"
    base = {"x": 1800, "y": 64, "size": 38, "font": "sans", "weight": 600, "color": WHEN, "align": "right", "stroke": "rgba(5,7,12,0.92)", "sw": 0.2}
    return I("text", t, s=s, **{**base, **SHADOW, **N, **kw})


def air(kind="s", **kw) -> dict:
    return I("gr_air", 0, kind=kind, **{**CEN, **N, **kw})


def put(vis: dict, k: str, items: list, kw: dict | None = None, **v) -> None:
    assert k in CAP, f"대본에 없는 비트: {k}"
    assert k not in vis, f"비트를 두 번 만듦: {k}"
    v.setdefault("drift", 0.02)
    vis[k] = {"vis": V(items, **v), "kw": kw or {}}
