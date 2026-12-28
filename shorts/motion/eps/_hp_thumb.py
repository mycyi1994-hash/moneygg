"""housing(4편) 썸네일 두 장 — 제목은 T1 고정(인구는 2020년부터 줄었는데 서울 집값은 오른 이유, 내 동네 집값 볼 때 확인할 숫자).

    python -m shorts.motion.eps._hp_thumb        # output/paper/thumb_hp/final_a.jpg · final_b.jpg + 폭 168px 사본

시안 넷(a~d)을 시청자 셋이 보고 고름: c 10 · d 7 · b 7 · a 6 (둘이 d 를 b 보다 앞에 둠) → thumb = c 를 고친 것, thumb_b = d 를 고친 것 (유튜브 '테스트 및 비교').
편에 다는 법(PD): housing.py 에서  from ._hp_thumb import thumb  →  THUMBS = {"housing": thumb}

사진은 권리 검수(07_검수_권리)에서 '써도 됨'인 것만. 시안에 쓴 노을 영상(archive.org seoul-korea-sunset)은 뺌:
CC0 표시를 단 사람이 촬영자가 아님(설명에 'video clip from pixabay') + 여러 건물의 전경은 썸네일 금지(07 판단 기준).
시리즈 틀 = 왼쪽 끝 빨간 세로 띠 + 사진 위 어두운 그라데이션. (맨 아래 가로 띠는 유튜브 '끝까지 본 영상' 막대로 보인다는 시청자 지적으로 옮김)
이 편의 판 = 중개소 시세표 종이 쪽지에 적은 해. 오른쪽 아래(가로 1600+, 세로 900+)는 영상 길이가 찍히는 자리라 비움.
"""
from __future__ import annotations

import csv
import math
from functools import lru_cache
from pathlib import Path

from ._hp_script import S
from ._kit import I

ROOT = Path(__file__).resolve().parents[3]
OUT = ROOT / "output/paper/thumb_hp"
DATA = Path(__file__).parent / "data"
FONT = ROOT / "shorts/motion/web/assets/fonts/Pretendard-Black.otf"
RED, GOLD, WHITE, INK, PAPER = "#c4141f", "#ffc93c", "#ffffff", "#1d1712", "#f7f0e0"
N0 = {"in": "none"}
X0, X1 = 60, 1872                                                   # 글자가 놓이는 가로 폭


def _cap(k: str) -> str:
    return next(c for c, _, kw in S if kw["k"] == k).replace("|", "")


def _photo(img, **kw) -> dict:
    return I("nxthumb_photo", 0, **{"img": img, "x": 960, "y": 540, "w": 1920, "h": 1080, "fx": 0.5, "fy": 0.5, "zoom": 1.0, **N0, **kw})


def _band() -> dict:
    """시리즈 틀: 왼쪽 끝 빨간 세로 띠 (1280 기준 16px)."""
    return I("nxthumb_grad", 0, x=12, y=540, w=24, h=1080, dir="v", stops=[[0, RED], [1, RED]], **N0)


def _shade(y0, y1, a0, a1, rgb="8,12,20") -> dict:
    """사진 위 어두운 그라데이션 (y0 에서 a0, y1 에서 a1)."""
    return I("nxthumb_grad", 0, x=960, y=(y0 + y1) / 2, w=1920, h=y1 - y0, dir="v",
             stops=[[0, f"rgba({rgb},{a0})"], [1, f"rgba({rgb},{a1})"]], **N0)


@lru_cache(None)
def _em(s: str) -> float:
    """글 한 줄의 폭 (글자 크기 1 기준)."""
    from PIL import ImageFont
    return ImageFont.truetype(str(FONT), 1000).getlength(s) / 1000


def _row(parts, base, x=X0, gap=24, track=-9) -> list[dict]:
    """크기가 다른 낱말을 한 줄(같은 밑줄 base)에. parts = [(글, 크기, 색)] · 색이 PAPER 면 종이 쪽지에 먹색 글.
    큰 글자를 먼저 그려 그림자가 옆 글을 덮지 않게 함."""
    out = []
    for s, size, fill in parts:
        w = _em(s) * size + track * len(s)
        y = base - 0.335 * size
        if fill == PAPER:
            pad = size * 0.17
            out.append((0, [I("nxthumb_grad", 0, x=x + pad + w / 2, y=y + size * 0.03, w=w + pad * 2, h=size * 1.12, rot=-0.02, shadow=26, dir="v",
                              stops=[[0, PAPER], [1, "#e9dfc8"]], **N0),
                            I("nxthumb_text", 0, s=s, x=x + pad, y=y, size=size, font="sans", weight=900, fill=INK, align="left", track=track, shadow=False, **N0)]))
            w += pad * 2
        else:
            out.append((-size, [I("nxthumb_text", 0, s=s, x=x, y=y, size=size, font="sans", weight=900, fill=fill, align="left", track=track, **N0)]))
        x += w + gap
    assert x - gap <= X1 + 2, f"썸네일 글이 화면 폭을 넘음: {[p[0] for p in parts]} 끝 {x - gap:.0f} > {X1}"
    assert min(p[1] for p in parts) >= 150, "가장 작은 글자는 1280 기준 100px 이상"
    return [it for _, its in sorted(out, key=lambda o: o[0]) for it in its]


def _spec(ep, img, over) -> dict:
    return {"vignette": 0.0, "art": [], "over": [*over, _band()], "images": {**ep.get("images", {}), img: f"assets/img/{img}.jpg"}}


def _seoul_index() -> dict[str, float]:
    with open(DATA / "hp_reb_apt_sale_index.csv", encoding="utf-8") as f:
        return {r["month"]: float(r["index_2026_06_eq_100"]) for r in csv.DictReader(f) if r["cls_id"] == "500008"}


def _record_years(year=2025) -> int:
    """그해 서울 아파트값 오름폭보다 더 오른 마지막 해까지 몇 년인지 (F28, 월간 아파트 지수 12월/전년 12월)."""
    with open(DATA / "hp_reb_apt_annual.csv", encoding="utf-8") as f:
        v = {int(r["year"]): float(r["dec_to_dec_pct"]) for r in csv.DictReader(f) if r["region"] == "서울"}
    return year - max(y for y, p in v.items() if y < year and p >= v[year])


def thumb(ep):
    """본편 o_2025 와 같은 말: 2025년 서울은 떠난 사람이 더 많았는데(F67 순유출 2만 6,800명) 아파트값은 19년 만에 가장 크게 오름(F28 +8.98%).
    '집값'이 아니라 '아파트': 19년 만의 기록은 아파트 지수로만 확인됨(주택종합은 +7.07%, F31). '2025 서울'을 빼지 말 것: 2026년은 1~11월에 이미 +9.2%라 해를 빼면 틀린 말이 되고, 전국은 +1.04%뿐임.
    사진 = A56 우주에서 본 서울의 밤(NASA, 2025-03-05) — 글의 해와 사진의 해가 같음. (처음 고른 A48 눈길 사진은 아파트가 안 보여 PD 가 바꿈)"""
    c, n = _cap("o_2025"), _record_years()
    assert "2025년, 서울은 이사 온 사람보다 떠난 사람이 더 많았습니다" in c and f"아파트값은 {n}년 만에 가장 크게 올랐습니다" in c
    return _spec(ep, "hp_iss_seoul_day", [
        _photo("hp_iss_seoul_day", **A_PHOTO), _shade(0, 230, 0.82, 0.62), _shade(230, 400, 0.62, 0.0), _shade(500, 700, 0.0, 0.80), _shade(700, 1080, 0.80, 0.94),
        *_row([("아파트", 150, GOLD), (f"{n}년", 316, GOLD), ("만에 최대 상승", 150, GOLD)], 836),
        *_row([("2025 서울", 150, PAPER), ("떠난 사람이 더 많은데", 150, WHITE)], 190, gap=16, track=-11)])


def thumb_b(ep):
    """본편 o_buy → c4_8y 와 같은 약속: 2022년 1월 꼭대기에 산 서울 아파트, 서울 평균이 그 값을 되찾은 것은 2025년 10월(F54·F75) = 3년 9개월.
    '본전'은 쓰지 않음: 이자를 뺀 셈이라 본편도 '산 값을 되찾는 데'라고 말함.
    사진 = A57 우주에서 본 서울과 한강(NASA, 2022-03-08), 북쪽이 위로 오게 90도 돌림."""
    s = _seoul_index()
    top = max((m for m in s if m <= "202212"), key=s.get)
    back = next(m for m in sorted(s) if m > top and s[m] > s[top])
    y, m = divmod((int(back[:4]) - int(top[:4])) * 12 + int(back[4:]) - int(top[4:]), 12)
    assert (top, back) == ("202201", "202510") and f"산 값을 되찾는 데 {y}년 {m}개월이 걸렸습니다" in _cap("c4_8y") and _cap("o_buy").startswith("2022년 1월,")
    return _spec(ep, "hp_iss66", [
        _photo("hp_iss66", **B_PHOTO), _shade(0, 360, 0.86, 0.66, "4,6,14"), _shade(360, 700, 0.66, 0.0, "4,6,14"),
        *_row([("평균 회복", 150, WHITE), (f"{y}년 {m}개월", 318, GOLD)], 506),     # '평균' = 서울 평균 지수. 2025-10 까지 못 되찾은 구가 13곳
        *_row([(top[:4], 150, PAPER), ("꼭대기에 산 서울 집", 168, WHITE)], 190)])


A_PHOTO = dict(fx=0.485, fy=0.60, zoom=1.65, grade="blur(1.2px) brightness(2.2) contrast(1.2) saturate(1.25)")
# rot 은 drawItem 과 조각이 한 번씩 돌려 두 배로 먹음 → 45도 = 90도
B_PHOTO = dict(w=1100, h=1940, rot=math.pi / 4, fx=0.465, fy=0.42, grade="blur(1.4px) brightness(1.45) contrast(1.2)")
SHOTS = {"final_a": thumb, "final_b": thumb_b}


def render(ids: list[str]) -> list[Path]:
    """`paper housing --thumb` 과 같은 함수(paper_thumb.make_thumbs)로 그리고, 폭 168px 사본을 같이 둠."""
    import shutil
    import tempfile

    from PIL import Image

    from .. import paper_thumb
    OUT.mkdir(parents=True, exist_ok=True)
    done = []
    keep = paper_thumb.SPECS.get("housing")
    try:
        for k in ids:
            paper_thumb.SPECS["housing"] = SHOTS[k]
            with tempfile.TemporaryDirectory() as tmp:
                p = paper_thumb.make_thumbs(["housing"], Path(tmp))[0]
                shutil.copy(p, OUT / f"{k}.jpg")
            im = Image.open(OUT / f"{k}.jpg")
            im.resize((168, round(168 * im.height / im.width)), Image.LANCZOS).save(OUT / f"{k}_168.jpg", quality=92)
            done.append(OUT / f"{k}.jpg")
            print("썸네일", k, im.size, OUT / f"{k}.jpg")
    finally:
        paper_thumb.SPECS.pop("housing", None)
        if keep:
            paper_thumb.SPECS["housing"] = keep
    return done


if __name__ == "__main__":
    import sys
    render(sys.argv[1:] or list(SHOTS))
