"""housing(4편) 전용 조각 도우미 1 — 밤 아파트 벽(hp_win)과 사진 위 빛·어둠(hp_lit). 그림 코드 = web/scenes/paper_hp.js.

  win(연도, …)        밤 아파트 벽: 창 25개 = 서울 25개 구 (비트의 첫 조각으로). '내 집'(HOME) = 셋째 줄 가운데 칸
  win_more(…)         hold·resume 비트에서 앞 비트의 벽에 '할 일'만 더 얹음 (벽은 한 번만 그려지고 상태가 이어짐)
  near(…)             같은 벽의 창 둘만 화면 가득 (불빛 하나가 벽을 건너감)
  lit(…)              진짜 사진 위: dim(단계로 어두워짐) · twinkle(불빛 깜박임) · one(불빛 하나) · on_pass(전철) · soft(앞·뒤 초점)
  clicks(…)           off·mark·last 로 창이 꺼지는 순간 25개(초) — 효과음 담당용
  cam_to · box · home_box · at   창 하나로 다가가는 카메라 줄 · 그 창의 화면 상자 (portal 값·겹침 확인용)
  pct · downs · order 화면·효과음에 쓸 값 (모두 CSV 에서 계산)

시각을 적는 자리는 모두: 초(그 그림이 시작한 때부터) · cue 이름 · 'cue+0.3' / 'cue-0.2' · [cue, 0.3].
없는 cue 이름은 브라우저 오류로 남아 그리기가 멈춤. 두 조각 모두 자동 효과음이 없으니 소리는 비트 `sfx` 에 따로 적을 것.
한국부동산원 값은 data/hp_reb_gu_annual.csv(해마다 오른 비율) · data/hp_reb_apt_sale_index.csv(달마다 지수) 에서 읽음 — 손으로 쓴 숫자 없음.
"""
from __future__ import annotations

import csv
from functools import lru_cache

from ._hp_items import CEN, FULL, MINUS, N
from ._kit import DATA, I

# 창 자리 (왼쪽 위 → 오른쪽 아래, 샷표 3.2절). paper_hp.js 의 GU 와 같은 차례
GU = ("은평구", "강북구", "도봉구", "노원구", "중랑구",
      "서대문구", "종로구", "성북구", "동대문구", "광진구",
      "강서구", "마포구", "중구", "성동구", "강동구",
      "양천구", "영등포구", "용산구", "강남구", "송파구",
      "구로구", "금천구", "관악구", "동작구", "서초구")
HOME = "내 집"                                                     # 드나드는 창 = 셋째 줄 가운데 칸 (lit 의 칸 이름). 2026-12-28: 반지하처럼 보이던 맨 아래 26번째 창은 없앰
HOME_CELL = "중구"                                                 # 그 칸이 있는 자리
_CELL = {HOME: HOME_CELL, "1층": HOME_CELL}                         # '1층' = 옛 이름 (적혀 있어도 새 칸으로 감)
LEGEND = "창 하나 = 서울의 구 하나 · 많이 오를수록 밝음"               # 지붕 위 하늘의 안내 글 (0:42 c1_gu)
LEGEND25 = "창 25칸 = 서울 25개 구"                                  # 다시 나올 때 (2:51 · 2:57 · 5:24 · 5:50)
YEARS = (2022, 2023, 2024, 2025, 2026)                             # 2026 = 1월~11월
CX, CY, WW, WH = (620, 860, 1100, 1340, 1580), (150, 276, 402, 528, 654), 200, 92   # 창 가운데 자리와 크기 (paper_hp.js 와 같은 값)


@lru_cache
def gu_year() -> dict[int, dict[str, float]]:
    """{연도: {구: 그해 오른 비율 %}} — 2026 은 1월~11월."""
    with open(DATA / "hp_reb_gu_annual.csv", encoding="utf-8") as f:
        rows = {r["gu"]: r for r in csv.DictReader(f)}
    assert set(rows) == set(GU), set(rows) ^ set(GU)
    col = {2026: "2026_jan_nov_pct"}
    return {y: {g: float(rows[g][col.get(y, f"{y}_pct")]) for g in GU} for y in YEARS}


@lru_cache
def gu_index() -> dict[str, dict[str, float]]:
    """{구: {'202607': 지수}} (2026년 6월 = 100)."""
    out: dict[str, dict[str, float]] = {g: {} for g in GU}
    with open(DATA / "hp_reb_apt_sale_index.csv", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            g = r["region"].split(">")[-1]
            if r["region"].startswith("서울>") and g in out:
                out[g][r["month"]] = float(r["index_2026_06_eq_100"])
    assert all(out.values())
    return out


def _prev(m: str) -> str:
    y, k = map(int, m.split("-"))
    return f"{y - (k == 1)}-{12 if k == 1 else k - 1:02d}"


def _change(g: str, a: str, b: str) -> float:
    ix = gu_index()[g]
    return (ix[b.replace("-", "")] / ix[a.replace("-", "")] - 1) * 100


def downs(month: str) -> list[str]:
    """그달 지수가 전달보다 내린 구 (많이 내린 차례). downs('2026-08') → ['강남구', '서초구']"""
    d = {g: _change(g, _prev(month), month) for g in GU}
    return sorted((g for g in GU if d[g] < 0), key=d.get)


def order(year: int = 2022) -> list[str]:
    """그해 내린 구를 많이 내린 차례로. order(2022)[0] = '노원구'"""
    v = gu_year()[year]
    return sorted((g for g in GU if v[g] < 0), key=v.get)


def pct(gu: str, year: int) -> str:
    """화면에 쓸 값. pct('송파구', 2025) → '+22.5%'"""
    return f"{gu_year()[year][gu]:+.1f}%".replace("-", MINUS)


def _cell(gu: str) -> str:
    g = _CELL.get(gu, gu)
    assert g in GU, f"hp_win: 없는 창 '{gu}' (구 이름 끝까지, 또는 '{HOME}')"
    return g


def at(gu: str, first_x: float | None = None) -> tuple[float, float]:
    """카메라가 가운데(960, 440, 1.0)일 때 그 창 가운데의 그림칸 좌표. at('서초구') → (1580, 654)."""
    i = GU.index(_cell(gu))
    x, y = CX[i % 5], CY[i // 5]
    if first_x is None:
        return x, y
    k = min(1.0, (1800 - first_x) / (CX[-1] - CX[0] + WW))
    return round(first_x + (x - CX[0] + WW / 2) * k, 1), round(440 + (y - 440) * k, 1)


def cam_to(gu: str, z: float = 2.0, t=0, d: float = 2.0, *, to=(960, 440), first_x: float | None = None) -> tuple:
    """창 하나로 다가가는 비트 cam 한 줄 (t, x, y, 배율, 걸리는 초). to = 그 창이 화면에서 놓일 그림칸 자리(기본 한가운데).
    2.0~2.2배까지 창틀·타일이 또렷함(1.25배부터 벽을 더 곱게 다시 그린 그림으로 저절로 바뀜). 예) {'cam': [(0, 960, 440, 1.0, .5), cam_to(LAST, 2.0, 7.3, 2.2)]}"""
    x, y = at(gu, first_x)
    cx, cy = x - (to[0] - 960) / z, y - (to[1] - 440) / z
    k = 1.0 if first_x is None else min(1.0, (1800 - first_x) / (CX[-1] - CX[0] + WW))
    right, bottom = (2100, 1050) if first_x is None else (first_x + (2100 - CX[0] + WW / 2) * k, 440 + (1050 - 440) * k)   # 벽 그림이 있는 끝
    assert cx + 960 / z <= right + 1 and cy + 540 / z <= bottom + 1 and (first_x or cx - 960 / z >= -161) and cy - 540 / z >= 440 - 611 * k, \
        f"cam_to({gu}, {z}): 벽 그림 밖이 보임 — z 를 키우거나 to 를 창 쪽으로"
    return (t, round(cx, 1), round(cy, 1), z, d)


def box(gu: str, cam=(960, 440, 1.0), first_x: float | None = None) -> list[int]:
    """그 창의 화면 상자 [x0, y0, x1, y1] — 1920x1080 화면 좌표(= 그림칸 y + 100). cam = (x, y, 배율) 또는 cam 한 줄 (t, x, y, 배율, 초).
    portal·unportal 을 직접 적을 때 그대로 넣음. 비트의 느린 흐름(drift)·흔들림 때문에 몇 px 은 다를 수 있음."""
    cx, cy, z = cam[1:4] if len(cam) == 5 else cam
    x, y = at(gu, first_x)
    k = 1.0 if first_x is None else min(1.0, (1800 - first_x) / (CX[-1] - CX[0] + WW))
    sx, sy, w, h = 960 + (x - cx) * z, 440 + (y - cy) * z + 100, WW * k * z / 2, WH * k * z / 2
    return [round(sx - w), round(sy - h), round(sx + w), round(sy + h)]


def home_box(cam=(960, 440, 1.0), first_x: float | None = None) -> list[int]:
    """'내 집' 창(셋째 줄 가운데)의 1920x1080 화면 상자. 이 벽에서 부엌으로 들어가거나(portal) 나올 때(unportal) 값을 꼭 적어야 하면 이것.
    적지 않아도 벽이 그 상자를 X.screen 으로 남기므로 카메라가 어디 있든 그 창으로 드나듦 — 보통은 trans 만 적으면 됨."""
    return box(HOME, cam, first_x)


HOME_BOX = home_box()                                               # 카메라가 가운데(960,440,1.0)일 때 = [1000, 456, 1200, 548]


def _off_plan(t0: float, t1: float, slow: float, year: int, mark, last) -> list[tuple[float, str]]:
    held = [_cell(m[1]) for m in mark or ()] + ([_cell(last[1])] if last else [])
    assert len(set(held)) == len(held), f"같은 창을 두 번 끔: {held}"
    rest = [g for g in order(year) if g not in held]
    return [(t0 + (t1 - t0) * (k / (len(rest) - 1)) ** slow, g) for k, g in enumerate(rest)]


def clicks(t0: float, t1: float, slow: float = 2.0, year: int = 2022, *, mark=None, last=None) -> list[float]:
    """off=(t0, t1, slow) 로 창이 하나씩 꺼지는 순간들 (초, 많이 내린 구부터). 효과음 m_click 을 이 시각에 놓으면 그림과 맞음.
    그림은 0.12~0.14초에 걸쳐 꺼지므로 딸깍은 이 값 그대로. clicks(4.7, 8.7) → 25개, 처음엔 촘촘하고 끝으로 갈수록 벌어짐.
    mark·last 를 win 에 준 것과 똑같이 주면 그 창들은 차례에서 빠지고 제 시각에 들어감 (시각 차례로 25개). 여기서는 시각을 초로 — cue 이름이면 click_sfx."""
    out = [t for t, _ in _off_plan(t0, t1, slow, year, mark, last)]
    for m in mark or ():
        assert isinstance(m[0], (int, float)), "clicks: mark 시각은 초로 (cue 이름이면 click_sfx)"
        out.append(m[0] + (m[2] if len(m) > 2 and m[2] is not None else MARK_OFF))
    if last:
        assert isinstance(last[0], (int, float)), "clicks: last 시각은 초로 (cue 이름이면 click_sfx)"
        out.append(last[0])
    return [round(t, 3) for t in sorted(out)]


MARK_OFF = 0.3                                                      # 테가 뜬 뒤 불이 꺼지기까지 (paper_hp.js mark 기본값)


def click_sfx(off: tuple, *, mark=None, last=None, year: int = 2022, gain=(0.85, 1.05), pitch=(1.0, 0.84), mark_gain: float = 1.4, last_gain: float = 1.6) -> list[dict]:
    """비트 sfx 에 그대로 넣는 딸깍 25개. 그림(win 의 off·mark·last)과 같은 값을 주면 저절로 맞음 — mark·last 의 시각은 cue 이름이어도 됨.
    gain·pitch = (첫 창, 끝 창). 이 비트(c3_but)의 음량이 -9dB 라 그만큼 크게 적음. 송파·강남(mark)과 마지막 창(last)이 가장 또렷함. 예) OFF, MARK, LAST_AT = …; win_more(off=OFF, mark=MARK, last=LAST_AT) + {'sfx': click_sfx(OFF, mark=MARK, last=LAST_AT)}"""
    seq = _off_plan(*(off if len(off) > 2 else (*off, 2.0)), year, mark, last)
    n = len(seq) - 1
    out = [{"at": round(t, 3), "type": "m_click", "dur": 0.14, "gain": round(gain[0] + (gain[1] - gain[0]) * i / n, 3),
            "pitch": round(pitch[0] + (pitch[1] - pitch[0]) * i / n, 3)} for i, (t, _) in enumerate(seq)]
    ev = [(m[0], m[2] if len(m) > 2 and m[2] is not None else MARK_OFF, mark_gain) for m in mark or ()] + ([(last[0], 0.0, last_gain)] if last else [])
    for t, d, g in ev:
        out.append({**({"cue": t, "at": d} if isinstance(t, str) else {"at": round(t + d, 3)}), "type": "m_click", "dur": 0.14, "gain": g, "pitch": pitch[1]})
    return out


def _check() -> None:                                               # 샷표에 적힌 값과 자료가 맞는지 (다르면 불러올 때 멈춤)
    y = gu_year()
    assert pct("송파구", 2025) == "+22.5%" and pct("도봉구", 2025) == "+0.9%"
    assert max(GU, key=y[2025].get) == "송파구"
    assert all(v < 0 for v in y[2022].values()) and order(2022)[0] == "노원구" and order(2022)[-1] == "서초구"
    assert set(order(2026)) == {"강남구", "서초구"}
    assert not downs("2026-07") and set(downs("2026-08")) == {"강남구", "서초구"}
    assert set(downs("2026-09")) == set(downs("2026-10")) == {"강남구", "서초구", "송파구"}
    assert set(downs("2026-11")) == {"강남구", "서초구", "송파구", "동작구", "강동구"}
    assert HOME_BOX == [1000, 456, 1200, 548] and at(HOME) == (1100, 402)
    c = clicks(4.5, 5.8, 1.0, mark=[(5.96, "송파구"), (6.42, "강남구")], last=(8.7, LAST))
    assert len(c) == 25 and c[-3:] == [6.26, 6.72, 8.7] and len(clicks(4.5, 8.7)) == 25


LAST = order(2022)[-1]                                              # 마지막까지 켜 둘 창 = 2022년에 가장 덜 내린 구(서초구) — 자료 차례 그대로
_check()


def win(year=None, t=0, *, month=None, on=None, off=None, floor=None, lit=None, dim=None, focus=None, label=None, size=None, xy=None,
        quiet=None, breeze=None, sweep=None, spread=None, legend=None, ring=None, mark=None, last=None, solo=None, tag=None, first_x=None, moon=None, swap=None, flow=None, **kw) -> dict:
    """밤 아파트 벽 hp_win. 비트의 첫 조각으로 놓고 그 뒤에 air()·글을 놓음. 카메라(cam)는 비트에 주면 벽이 움직이고 연도·구 이름·숫자는 화면에 붙어 있음.
    벽은 카메라가 없어도 늘 초당 10px 로 오른쪽으로 흐름(flow) — 창·테·창 이름표(tag)는 벽과 함께 움직이므로 창에 붙는 글은 say 대신 tag 로 놓을 것.

    year   2025  또는  [[시각, 2025], ['그때그때', 2026]]. 창 밝기 = 그해 오른 비율(가장 덜 오른 구 = floor, 가장 많이 오른 구 = 1.0), 내린 구 = 꺼짐.
           2022 는 25개가 모두 내려 다 꺼짐. 값이 바뀌면 창마다 0~0.32초 어긋나게 바뀜(spread).
    month  [[초, '2026-08'], …] 달마다 전달보다 내린 구만 꺼짐. 글자는 달만 바로 바뀜(굴리지 않음). 간격은 0.5초 안팎으로 — 아래 글보다 1.5초 넘게 늦게 바뀌면 검사기가 '값이 늦게'로 봄. 첫 달 전에는 직전 달(7월)까지의 2026년 밝기 + 글자 '2026년'.
    on     (시작, 끝[, 첫 창]) 어두운 벽에서 하나씩 켜짐, 첫 창(기본 송파구)에서 옆으로 번짐.
    off    (시작, 끝[, 느려짐 2.0]) 그해(year) 내린 구를 많이 내린 차례로 하나씩 끔. year 를 2022 로 바꾸는 줄과 같이 주면 연도 글자만 먼저 바뀌고
           불은 off 때부터 꺼짐. 꺼지는 시각은 clicks(시작초, 끝초, 느려짐).
    floor  켜진 창의 가장 낮은 밝기(기본 0.15). 모두 또렷이 켜져 보여야 하면 0.5.
    legend 지붕 위 하늘의 안내 글(왼쪽 240 부터, 48px). (시작, 끝 또는 None, 글[, 크기]) 하나 또는 여럿 · 글만 주면 처음부터 끝까지 · False = (win_more) 앞 비트 것을 내림.
           글 = LEGEND / LEGEND25. 하늘 가운데 높이에 저절로 맞춤. 카메라가 가까워 하늘이 모자란 동안은 안 나오고 2초 넘게 모자라면 오류로 멈춤
           → 비트 cam 을 (y - 36) × 배율 ≤ 440 으로 (1.0배면 y 476 까지, 1.18배면 y 405 까지).
    ring   [(시작, 끝 또는 None, '강남구')] 그 창에 금색 테만 (불은 그대로).
    mark   [(시각, '송파구'[, 끄기까지 0.3[, 테가 남는 초 0.38]])] 말에 맞춰: 금색 테 → 곧바로 그 창이 꺼짐 → 테도 사라짐. off 와 같이 쓰면 그 창은 off 차례에서 빠짐
           (나머지 차례 = 자료 그대로. 짚은 창이 '더 많이 내렸다'로 읽히지 않게 테로만 가려 냄).
    last   (시각, LAST) 마지막까지 켜 둘 창 하나와 끄는 시각. off 차례에서 빠짐. 카메라는 cam_to(LAST, 2.0, …).
    solo   [(시각, '송파구'[, 윗줄, 아랫줄[, 나머지 밝기 0.3]]), (시각, '노원구', …), (시각, None)] 그 창 하나만 환하고 금색 테, 나머지는 30% 로 가라앉음.
           줄을 주면 왼쪽에 윗줄 64px 흰색(때) · 아랫줄 80px 금색(누구)이 함께 바뀌고 왼쪽이 어두워짐, 연도 글자는 저절로 비켜남. None = 모두 제 밝기로.
           창 자리에 HOME 을 주면 테 없이 '내 집' 창만 환함 → 그 창으로 portal 해 들어가기 좋음. 예) [('any', '송파구', '2025년', '집·현금 있던 사람'), ('then', '노원구', '2026년', '첫 집 사는 사람'), (4.6, HOME)]
           창 자리에 ['송파구', '노원구'] 처럼 여럿을 주면 그 창들이 같이 환함.
    tag    [(시작, 끝 또는 None, '송파구'[, 글, 자리, 크기])] 그 창에 붙어 함께 움직이는 이름표(44px 이상). 글을 안 주면 구 이름. 자리 = 'in' 창 한가운데(기본) · 'above' 창 바로 위 · 'below' 창 바로 아래.
           예) (0.8, None, '송파구', None, 'above') · (1.0, None, HOME, '내 집', 'below'). HOME 은 글을 안 줘도 '내 집'.
    flow   벽이 옆으로 흐르는 빠르기 px/초 (기본 10 = 오른쪽으로, 음수 = 왼쪽, 0 = 멈춤) 또는 (빠르기, 제자리에 오는 시각). 안 주면 그림판 한가운데(last 를 주면 그 창을 끄는 때)에 제자리라,
           at·box·cam_to 의 자리에서 많아야 빠르기 × 그림판 길이의 절반(8초 장면이면 40px)만큼 옆에 있음. 글(연도·안내·왼쪽 두 줄)은 화면에 고정.
    first_x 첫 창 줄이 화면 x 어디서 시작할지 (820 = 왼쪽을 글 자리로 비움). 건물을 오른쪽으로 밀고 마지막 줄이 1800 에서 끝나게 조금 작게(820 이면 0.84배) 그림. 그 비트(그림판) 내내 같음.
           왼쪽은 어두운 벽이라 글이 그대로 읽힘. 카메라 1.0 둘레에서 쓸 것. at·cam_to·box·home_box 에도 같은 first_x 를.
    moon   다 꺼진 벽의 윤곽 밝기. 안 주면 저절로(불이 거의 다 꺼지면 1 = 층 띠·창틀·난간이 드러남, 켜진 창이 많으면 0). 숫자를 주면 그 값으로 못박음(0 = 옛날처럼 어둡게).
    swap   연도·달 글자가 바뀔 때 겹쳐 흐려지는 초 (0 = 바로 바뀜, 기본 · 많아야 0.15). 굴리기는 없앰.
    lit    [[시각, 창, 밝기 0~1.3[, 걸리는 초 0.16]], …] 창 하나만 직접. 창 = 구 이름 또는 HOME('내 집', 셋째 줄 가운데). 밝기 1 넘으면 더 번짐.
    dim    [[시각, 값[, 걸리는 초 0.9]], …] 벽 전체 밝기(1 = 그대로, 0.35 = 희미). lit 로 켠 '내 집' 창은 dim 을 안 받음.
    focus  [(시각, '송파구'[, 글, 숫자 뜨는 시각, 끝 시각, 색])] 왼쪽에 구 이름 56px + 숫자 180px + 그 창까지 가는 금·테.
           글을 비우면 그때 연도(첫 year)의 pct. 왼쪽 240~900 은 알아서 어두워짐. 다음 focus 가 오면 앞 것은 내려감. 5% 넘으면 금색, 아니면 흰색.
    label  None = 처음부터 연도(연·월) 글자 · False = 숨김 · (시작, 끝) = 그 사이만(하나는 None 가능).
    size   연도 글자 크기(기본 44, c5_tax·e_right 는 64). xy = (왼쪽 x, 글자 밑줄 y), 기본 (240, 208).
    quiet  [(시작, 끝 또는 None, 'left' 또는 0.4 또는 [x0, y0, x1, y1], 밝기 0.25)] 글이 놓일 자리만 어둡게. 'left' = 화면 왼쪽 900 까지(first_x 를 주면 첫 창 앞까지) · 0.4 = 왼쪽 40%.
           왼쪽에 직접 글을 놓을 때 꼭 줄 것(focus 는 저절로).
    breeze '강남구' 처럼 주면 그 창 커튼만 바람에 크게 흔들림 (다 꺼진 벽에서 혼자 움직이는 것).
    sweep  [(시각, 걸리는 초 3.2[, 세기 0.42[, 방향 1/-1]])] 골목을 도는 차 전조등이 벽을 훑고 지나감. 기본은 없음 — 다 꺼진 벽을 오래 붙들 때 '멈춤' 검사를 넘기는 용도.

    움직임: 벽이 늘 흐르고(flow) 지붕 위 밤구름도 따로 흘러서 카메라가 없어도 '멈춤'에 안 걸림(완성 영상 눈금 0.25초로 잼). 카메라를 더 줄 땐 컷 길이만큼 길게.
    portal: '내 집' 창(셋째 줄 가운데) 상자를 X.screen 으로 남기므로 다음 비트에 trans='portal' 만 주면(portal 값 없이) 카메라가 어디 있든 그 창으로 들어감.
            unportal 로 이 벽에 돌아올 때도 마찬가지. 값을 꼭 적어야 하면 home_box(cam) (1920x1080 화면 좌표).

    예  put(VIS, 'c1_gu', …, shots=[{'at': 'most', 'items': [win(2025, focus=[('pct1', '송파구'), ('dobong', '도봉구', None, 'pct2')], label=(1.3, None)), air()],
             'cam': [(1.3, 1180, 405, 1.18, 1.2), (3.5, 1010, 330, 1.18, 0.9)]}])   # legend 를 함께 띄우려면 이 y (470 이면 하늘이 모자람)
    """
    ys = [[0, year]] if isinstance(year, int) else [list(q) for q in year or []]
    d: dict = {"vals": {str(y): [gu_year()[y][g] for g in GU] for y in sorted({y for _, y in ys} | {2025})}}
    if ys:
        d["year"] = year if isinstance(year, int) else ys
    if month:
        b = _prev(month[0][1])
        d["month"] = [list(q) for q in month]
        d["base"] = "ytd"
        d["vals"]["ytd"] = [round(_change(g, f"{int(b[:4]) - 1}-12", b), 3) for g in GU]
        d["downs"] = {m: downs(m) for _, m in month}
        d["month0"] = f"{b[:4]}년"
    if focus:
        d["focus"] = []
        for f in focus:
            c, g, s, ts, te, col = (*f, *[None] * (6 - len(f)))
            y = ys[0][1] if ys else 2025
            s = s or pct(g, y)
            d["focus"].append([c, g, s, ts, te, col or ("#ffc93c" if not s.startswith(MINUS) and float(s.strip("%")) >= 5 else "#e9eef5")])
    if xy:
        d["lx"], d["ly"] = xy
    if legend is not None and legend is not False:
        legend = [(0, None, legend)] if isinstance(legend, str) else [legend] if isinstance(legend, tuple) else legend
        for lg in legend:
            assert len(lg) >= 3 and isinstance(lg[2], str) and (len(lg) < 4 or lg[3] >= 48), f"legend = (시작, 끝, 글[, 48 이상]): {lg}"
    if first_x is not None:
        assert 520 <= first_x <= 1000, "first_x 는 520(제자리)~1000"
        d["firstX"] = first_x
    if last:
        assert off, "last 는 off 와 같이 (마지막 한 창만 늦게 끔)"
    assert swap is None or 0 <= swap <= 0.15, "swap 은 0~0.15초"
    if flow is not None:
        d["flow"] = list(flow) if isinstance(flow, (tuple, list)) else flow
        assert abs(flow[0] if isinstance(flow, (tuple, list)) else flow) <= 14, "flow 는 초당 14px 까지 (더 빠르면 벽 그림 끝이 보임)"
    if tag:
        for g in tag:
            assert len(g) >= 3 and (len(g) < 5 or g[4] in (None, "in", "above", "below")) and (len(g) < 6 or g[5] >= 44), f"tag = (시작, 끝, 창[, 글, 자리, 44 이상]): {g}"
    d.update({k: ([list(q) if isinstance(q, tuple) else q for q in v] if isinstance(v, (list, tuple)) else v)
              for k, v in dict(on=on, off=off, floor=floor, lit=lit, dim=dim, label=label, size=size, quiet=quiet, breeze=breeze, sweep=sweep, spread=spread,
                               legend=legend, ring=ring, mark=mark, last=last, solo=solo, tag=tag, moon=moon, swap=swap).items() if v is not None})
    for q in (*(c for _, c, *_ in d.get("lit", [])), *(f[1] for f in d.get("focus", [])), *([breeze] if breeze else []), *(r[2] for r in ring or []),
              *(m[1] for m in mark or []), *([last[1]] if last else []), *(g for q in solo or [] if q[1] is not None for g in ([q[1]] if isinstance(q[1], str) else q[1])), *(g[2] for g in tag or [])):
        _cell(q)
    assert not (last or mark) or len({_cell(m[1]) for m in mark or []} | ({_cell(last[1])} if last else set())) == len(mark or []) + bool(last), "같은 창을 두 번 끔"
    return I("hp_win", t, **{**FULL, **N, "cont": True, **d, **kw})     # cont = 장면(세트)이라 '글이 늦게 온 빈 상자' 검사에서 뺌


def win_more(t=0, **kw) -> dict:
    """hold=True(또는 resume) 비트에서 앞 비트의 벽에 할 일만 더함. 파라미터는 win 과 같고 시각은 '이 비트' 기준. 처음 상태는 적지 않음(앞 비트 그대로 이어짐).
    label=False 는 '이 비트부터 연도 글자를 내림', legend=False 는 안내 글을 내림. 예) c4_jan: win_more(label=False, legend=False, breeze='강남구')
    c3_but: win_more(year=[('y', 2022)], off=(4.5, 5.8, 1.2), mark=[('song', '송파구'), ('gang', '강남구')], last=(8.7, LAST)) + cam_to(LAST, 2.0, 7.3, 2.0)"""
    return win(kw.pop("year", None), t, **kw)


def near(hop=None, t=0, *, lit=None, cells=("성북구", "동대문구"), **kw) -> dict:
    """같은 건물의 창 둘만 화면 가득 (hp_win near). 왼쪽 = 살림이 찬 집, 오른쪽 = 상자 몇 개 놓인 빈 집.
    hop  [시작, 건너기, 닿음] 불빛 하나가 왼쪽 스탠드에서 떨어져(시작) 벽을 건너(건너기) 오른쪽 방 스탠드에 앉음(닿음) → 그 순간 오른쪽 창이 켜짐.
         두 개만 주면 [시작, 닿음]. 왼쪽 창은 켜진 채로 있음.
    lit  직접 켜고 끄고 싶을 때 [[시각, 창 이름, 밝기]] (없으면 왼쪽 처음부터 켜짐 + 오른쪽은 닿을 때).
    글자는 없음. 두 창 아래 콘크리트 띠와 벽(그림칸 y 620~830, 가운데)에 글 자리를 비워 둠. cam 은 (960,440) 둘레 1.0~1.08.
    예  near(['one', 'apart', 'home'])   # c3_hh: 한 · 따로 · 집은"""
    a, b = cells
    ev = lit or [[0, a, 1.0], *([[hop[-1], b, 1.0, 0.3]] if hop else [])]
    return win(None, t, near=list(cells), hop=list(hop) if hop else None, lit=ev, label=False, **kw)


def lit(t=0, *, dim=None, rect=None, twinkle=None, one=None, on_pass=None, soft=None, band=None, out=None, **kw) -> dict:
    """사진·세트 위에 얹는 빛과 어둠 hp_lit. 사진(세트) 바로 다음, 글 앞에 놓음. 화면 가득만.

    dim      [[시각, 검정 진하기 0~1[, 걸리는 초 0.8]], …] 단계로 어두워졌다 풀림. 첫 줄 시각이 0 이하면 처음부터 그 값.
             hold·resume 비트에서 lit(dim=[…]) 을 또 놓으면 앞 값에서 이어짐(처음 값을 다시 적지 않음).
    rect     'screen' = 앞에 놓인 세트의 창 상자 안만 어두워짐 (창 상자가 없으면 오류). 커튼 안쪽 가장자리도 조금 어두워지므로,
             부엌은 kitchen(dim=[…]) (_hp_parts3) 쪽이 더 깨끗함. 둘 중 하나만.
    twinkle  True(0.8) 또는 세기 0~1. 사진 속 밝은 점만 그 자리에서 깜박임(밑 그림을 읽어서 만드니 카메라가 움직여도 안 어긋남).
    one      {'x', 'y', 'at', 'r': 26, 'd': 켜지는 초 0.7, 'stick': False} 불빛 하나. x·y 는 그림칸 좌표(글 조각과 같은 좌표).
             stick=True 면 비트 카메라(cam)와 같이 움직임 = 사진에 붙음(e_ask), 아니면 화면에 고정(c4_jan 의 선 끝).
    on_pass  {'y', 'x0', 'x1', 'at', 'dur', 's': 1, 'dir': 1, 'fade': 90, 'water': 58} 다리 위로 지나가는 전철 불빛 여섯 칸 (화면 조각 이름은 pass).
             사진과 같이 움직임(x0·x1·y 는 그림칸 좌표). dir=-1 이면 오른쪽에서 왼쪽. water = 물에 비친 자리까지의 거리(False 면 없음).
    soft     [[시각, '앞' 또는 '뒤', 흐림 px[, 걸리는 초 1.4]], …] 띠 아래(앞) · 위(뒤)를 흐림. 0 이면 또렷. 사진 바로 다음에 놓을 것 (그 앞에 그린 글·때 표시까지 같이 흐려짐).
    band     [y0, y1] 앞과 뒤가 갈리는 띠 (사진과 같이 움직이는 그림칸 좌표, 기본 [430, 520]).
    좌표     글·one·on_pass·band 는 모두 '그림칸 좌표'(가운데 960,440). portal=[…] 만 1920x1080 '화면 좌표'라 y 에 100 을 더해야 함.
    out      이 시각에 조각 전체가 0.4초에 사라짐.

    예  lit(twinkle=True, dim=[[7, .12], [8.2, .24]], one={'x': 767, 'y': 583, 'at': 11.4})
        lit(rect='screen', dim=[[0, .15], ['bill', .5]])    lit(on_pass={'y': 868, 'x0': 0, 'x1': 1920, 'at': 0.4, 'dur': 3.0})"""
    assert rect in (None, "screen")
    for e in soft or []:
        assert e[1] in ("앞", "뒤"), e
    d = dict(dim=[list(q) for q in dim] if dim else None, rect=rect, twinkle=twinkle, one=one, soft=[list(q) for q in soft] if soft else None, band=band, out=out)
    d["pass"] = on_pass
    return I("hp_lit", t, **{**CEN, "w": 2040, "h": 1180, **N, **{k: v for k, v in d.items() if v is not None}, **kw})
