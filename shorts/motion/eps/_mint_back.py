"""지폐 판 글자 받침 (2026-11-14 사용자: "글자만 덩그러니 나오면 뒤에 뭔가 덧대서 풍성하게" → 시안 중 'B + 역할별' 선택).

화면 글자(자막·출처 아님)를 역할에 따라 종이 물건 위에 올림 — 에피소드의 비트 목록을 받아 그림 조각만 바꿈(대본·시각은 그대로):
  · 위쪽 머리말 중 날짜·연도가 든 짧은 글   → 날짜 도장  mint_postmark
  · 그 밖의 위쪽 머리말 · 긴 줄 · 강조 줄    → 리본       mint_ribbon
  · 따옴표 인용 줄 (“…”) — 붙어 있는 줄끼리 → 뒤에 타자 쪽지 mint_slip 을 깔고 글자는 그대로
  · 짧은 설명 이름표                          → 꼬리표     mint_tag (빨간 글 = 빨간 꼬리표)
그대로 두는 것: 출처 줄(작은 글) · 숫자만인 눈금 · 아주 큰 낱말(70px 이상) · 강조 표시(* ~ _ [ /)가 든 글 · 이미 띠가 있는 글 ·
조각에 back=False · skip 목록(겹침 검사에서 걸려 빼기로 한 글: eps/data/bf_back_skip.json).
"""

from __future__ import annotations

import json
import re
from functools import lru_cache
from pathlib import Path

FONT = Path(__file__).resolve().parents[1] / "web" / "assets" / "fonts" / "Hahmlet-VF.ttf"
DATE = re.compile(r"(1[89]\d\d|20\d\d)|\d+\.\d+")
NUMONLY = re.compile(r"^[\d\s.,·→$%~+\-/×x년월일BMK억조원]+$")
MARK = re.compile(r"[*~_\[\]/]")


@lru_cache(maxsize=None)
def _font(size: int):
    from PIL import ImageFont
    f = ImageFont.truetype(str(FONT), size)
    try:
        f.set_variation_by_axes([700])
    except Exception:
        pass
    return f


def width(s: str, size: float) -> float:
    return _font(int(round(size))).getlength(s)


def _tone(c: str | None) -> str:
    c = (c or "").lower()
    if not c.startswith("#") or len(c) < 7:
        return "ink"
    r, g, b = (int(c[i:i + 2], 16) for i in (1, 3, 5))
    if r > 150 and g < 120:
        return "red"
    if r > g > b and r - b > 60:
        return "ochre"
    return "ink"


def _keep(it: dict) -> dict:
    return {k: it[k] for k in ("dt", "out", "odt", "depth", "z", "rot", "group", "slot") if k in it}


def apply(beats: list[dict], skip: set | None = None, log: list | None = None) -> list[dict]:
    from ._kit import I
    skip = skip or set()
    for bi, b in enumerate(beats):
        items = b["vis"].get("items")
        if not items or b["vis"].get("set"):                          # 장면 종류(책상·지도·전광판…) 장면은 글이 이미 물건 위에 있음
            continue
        out, quotes = [], []
        for it in items:
            if it.get("type") != "text":
                out.append(it)
                continue
            s, size = str(it.get("s", "")), float(it.get("size") or 0)
            y, x = float(it.get("y", 440)), float(it.get("x", 960))
            plain = s.strip()
            if (not plain or it.get("plate") or it.get("back") is False or size < 34 or y > 830 or it.get("slot") == "cap"
                    or it.get("enter") == "wipe" or size >= 70 or MARK.search(s) or (bi, plain) in skip
                    or (NUMONLY.match(plain) and y > 200)):
                out.append(it)
                continue
            if "(" in plain and plain.endswith(")") and y > 200:          # 사진·영상 밑 설명(괄호로 끝남)은 그대로
                out.append(it)
                continue
            if plain[0] in "“\"‘'":                                 # 인용 줄: 글자는 그대로, 쪽지는 나중에 묶어서 깖
                quotes.append((len(out), it))
                out.append(it)
                continue
            kw = _keep(it)
            tone = _tone(it.get("color"))
            if y < 200 and DATE.search(plain) and len(plain) <= 20:
                new = I("mint_postmark", it.get("t", 0), s=plain, x=x, y=y, size=round(min(size, 46) * 0.76), accent="red" if tone == "red" else None,
                        **{**kw, "in": "none"})
            elif y < 200 or len(plain) > 22 or (size >= 56 and len(plain.replace(" ", "")) > 3):
                new = I("mint_ribbon", it.get("t", 0), s=plain, x=x, y=y, size=round(min(size, 54) * 0.82), tone="ink" if tone == "ink" else tone,
                        **{**kw, "in": "none"})
            else:
                new = I("mint_tag", it.get("t", 0), s=plain, x=x + 14, y=y, size=round(min(size, 52) * 0.8), accent="red" if tone == "red" else None,
                        tone="ochre" if tone == "ochre" else None, **{**kw, "in": "none"})
            new = {k: v for k, v in new.items() if v is not None}
            if log is not None:
                log.append((bi, new["type"], plain))
            out.append(new)
        # 인용 줄 묶음 → 타자 쪽지 (x 가 비슷하고 줄 간격 160 이하)
        groups: list[list] = []
        for k, it in quotes:
            if groups and abs(groups[-1][-1][1]["x"] - it["x"]) < 80 and 0 < it["y"] - groups[-1][-1][1]["y"] < 160:
                groups[-1].append((k, it))
            else:
                groups.append([(k, it)])
        for g in reversed(groups):
            its = [it for _, it in g]
            sz = max(float(it.get("size", 50)) for it in its)
            wmax = max(width(str(it["s"]), float(it.get("size", 50))) for it in its)
            y0, y1 = min(it["y"] for it in its), max(it["y"] for it in its)
            cx = sum(it["x"] for it in its) / len(its)
            top, bot = y0 - sz * 1.05 - (24 if len(its) > 1 else 0), y1 + sz * 0.55       # 글자 위 칸(머리 글) 조금 + 아래 여유
            slip = I("mint_slip", its[0].get("t", 0), x=cx, y=(top + bot) / 2, w=round(wmax + 130), h=round(bot - top),
                     head="INTERVIEW" if len(its) > 1 else None, **{**_keep(its[0]), "in": "none"})
            slip = {k: v for k, v in slip.items() if v is not None}
            if isinstance(slip.get("t"), str):
                slip["dt"] = slip.get("dt", 0) - 0.15
            out.insert(g[0][0], slip)
            if log is not None:
                log.append((bi, "mint_slip", " / ".join(str(it["s"]) for it in its)))
        b["vis"]["items"] = out
    return beats


def load_skip(path: Path) -> set:
    if not path.exists():
        return set()
    return {(int(a), s) for a, s in json.loads(path.read_text(encoding="utf-8"))}


# 2026-11-14 사용자: "출처 등 이런 것 좀 다 없애 — 영상미를 너무 해친다" → 지폐 판 화면에는 출처·'다시 짠 화면' 글을 넣지 않음 (모두 설명란 [자료]에)
SRC_RE = re.compile(r"^\s*(그림|사진|영상|자료|출처|Photo|Image|Film)\s*[:：]|다시 (짠|조판)|문장을 다시|Chronicling America|의회도서관|퍼블릭 도메인|Library of Congress|Prelinger")


def strip_src(beats: list[dict]) -> int:
    """화면 출처 글(오른쪽 아래 작은 고딕·'사진: …'·'다시 짠 화면')을 모두 뺌. 뺀 개수를 돌려줌."""
    n = 0
    for b in beats:
        items = b["vis"].get("items")
        if not items:
            continue
        keep = []
        for it in items:
            if it.get("type") == "text":
                s, size = str(it.get("s", "")), float(it.get("size") or 0)
                tiny = size <= 26 and it.get("depth") == 0 and float(it.get("y", 0)) >= 830
                if tiny or SRC_RE.search(s):
                    n += 1
                    continue
            keep.append(it)
        b["vis"]["items"] = keep
    return n


def pin_edges(beats: list[dict], lo: float = 175, hi: float = 1745) -> int:
    """화면 가장자리 가까운 글(왼쪽 위 장소·연도 이름표, 오른쪽 숫자 등)은 카메라가 다가가도 화면 끝에 닿지 않게 화면에 고정(depth 0).
    2026-11-14: 장면 종류 판에서 카메라 다가감을 7.5% 로 키우자 가장자리 글 12곳이 끝에 닿음."""
    n = 0
    for b in beats:
        for it in b["vis"].get("items") or []:
            if it.get("type") != "text" or "depth" in it:
                continue
            x, size, al = float(it.get("x", 960)), float(it.get("size") or 46), it.get("align") or "center"
            w = len(str(it.get("s", ""))) * size * 0.92
            x0 = x if al == "left" else x - w if al == "right" else x - w / 2
            x1 = x + w if al == "left" else x if al == "right" else x + w / 2
            if x0 < lo or x1 > hi:
                it["depth"] = 0
                n += 1
    return n
