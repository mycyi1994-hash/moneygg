"""에피소드 공통 도우미: 조각(items) 만들기 · 데이터(CSV) 읽기 · 연도 소수 변환."""

from __future__ import annotations

import csv
import datetime as dt
from pathlib import Path

DATA = Path(__file__).parent / "data"
VOICE = "tc_68257f68bc6e3c161ab5078d"      # Typecast '필재' (중년 남성 라디오 톤) — 2026-11-09 이전 편 전용 (캐시·완성본과 같게)
TEMPO = 1.15
# 새 편은 voice·tempo 를 적지 말 것 → 기본 '수호' 속도 1.0 (shorts/tts/typecast.py DEFAULT_VOICE · TEMPOS)


def I(typ: str, t=0, *, enter: str | None = None, leave: str | None = None, **kw) -> dict:
    """조각 하나. t = cue 이름(그 낱말을 말하는 순간) 또는 초. enter = 등장(in) · leave = 사라짐 방식(outIn)."""
    it = {"type": typ, "t": t, **kw}
    if enter:
        it["in"] = enter
    if leave:
        it["outIn"] = leave
    return it


def year(d: str | dt.date) -> float:
    """'1929-09-03' → 1929.67 (그래프 가로축)."""
    if isinstance(d, str):
        d = dt.date.fromisoformat(d)
    start = dt.date(d.year, 1, 1)
    days = (dt.date(d.year + 1, 1, 1) - start).days
    return round(d.year + (d - start).days / days, 4)


def series(name: str) -> list[tuple[str, float]]:
    """eps/data/<name>.csv (date,value) → [(날짜, 값)…]."""
    with open(DATA / f"{name}.csv", encoding="utf-8") as f:
        return [(r["date"], float(r["value"])) for r in csv.DictReader(f)]


def points(rows, keep: list[str] = ()) -> list[list[float]]:
    """[(날짜, 값)…] → 그래프 점 [[연도, 값]…] (keep 날짜는 꼭 넣음)."""
    return [[year(d), round(v, 4)] for d, v in rows]


# ---------------------------------------------------------------- 풍성한 장면 도우미 (행동강령: CLAUDE.md '풍성함 행동강령')
INK, RED, GRAY, GOLD, GREEN, CHALK, YEL, PINK = "#23365e", "#e0383c", "#7b7466", "#f2b632", "#5f8a4b", "#f1eee4", "#ffd84a", "#c64b5f"
_HL = {"*": "box", "~": "red", "_": "mark", "[": "circle"}


def kin(text: str, at=0.0, *, step: float = 0.16, x: float = 960, y: float = 430, size: float = 150, **kw) -> dict:
    """키네틱 글자 (낱말이 하나씩 쾅). text 는 띄어쓰기로 낱말을 나눔:
    *낱말* 분홍 상자 · ~낱말~ 빨강 · _낱말_ 형광펜 · [낱말] 빨간 동그라미 · '/' 줄바꿈.
    at = 첫 낱말 시각(cue 이름|초) → 다음 낱말은 step 초씩 늦게, 또는 낱말마다 시각 목록."""
    toks = text.split()
    words, n, open_hl = [], 0, None
    close = {"*": "*", "~": "~", "_": "_", "[": "]"}
    for tok in toks:
        if tok == "/":
            words.append(["\n", 0])
            continue
        hl, w = open_hl, tok
        if open_hl is None and len(tok) > 1 and tok[0] in _HL:            # 강조 시작 (한 낱말이거나 여러 낱말)
            hl, w = _HL[tok[0]], tok[1:]
            c = close[tok[0]]
            if w.endswith(c):
                w = w[:-1]
            elif c in w:                                                 # '*금고*로' 처럼 조사가 붙으면 낱말 전체를 강조
                w = w.replace(c, "", 1)
            else:
                open_hl = hl
        elif open_hl is not None and tok[-1] in close.values():          # 여러 낱말 강조의 끝
            w, open_hl = tok[:-1], None
        tm = at[n] if isinstance(at, (list, tuple)) else at
        delay = 0.0 if isinstance(at, (list, tuple)) else round(n * step, 3)
        words.append([w, tm, {"hl": hl} if hl else {}, delay])
        n += 1
    if isinstance(at, (list, tuple)):
        assert len(at) == n, f"키네틱 글자 낱말 {n}개 · 시각 {len(at)}개: {text}"
    first = at[0] if isinstance(at, (list, tuple)) else at
    return {"type": "kin", "t": first, "words": words, "x": x, "y": y, "size": size, **kw}


def chapter(kicker: str, head: str, sub: str | None = None, sub_cue=None, *, cy: float = 440) -> list[dict]:
    """칠판 장 표지 (vis 에 "dark": True): 위 손글씨 '비밀 1' · 가운데 큰 명조(왼→오로 쓰임) · 아래 노란 한 줄 (타자기)."""
    out = [I("text", 0.05, s=kicker, x=960, y=cy - 250, size=96, font="hand", color=CHALK),
           I("text", 0.3, s=head, x=960, y=cy - 20, size=132, color="#ffffff", enter="wipe", w=1600),
           I("underline", 0.9, x=960, y=cy + 22, w=980, color="#ff6b6b", width=10)]
    if sub:
        out.append(I("text", sub_cue if sub_cue is not None else 1.3, s=sub, x=960, y=cy + 200, size=76, font="hand",
                     color=YEL, enter="type", cps=11))
    return out


def title_card(kicker: str, head: str, sub: str | None = None, sub_cue=None, *, cy: float = 440) -> list[dict]:
    """실사 다큐(cine) 장 표지 (어두운 무대): 위 빨간 고딕 '1장' · 가운데 큰 흰 명조(왼→오로 펼쳐짐) · 가는 빨간 선 · 아래 회색 한 줄(타자기)."""
    out = [I("text", 0.05, s=kicker, x=960, y=cy - 175, size=52, font="sans", weight=700, color="#e0383c", enter="fade", dur=0.6),
           I("text", 0.3, s=head, x=960, y=cy + 20, size=128, color="#ffffff", enter="wipe", w=1600),
           I("rule", 0.8, x=960, y=cy + 92, w=760, width=4)]
    if sub:
        out.append(I("text", sub_cue if sub_cue is not None else 1.2, s=sub, x=960, y=cy + 200, size=54, font="sans", weight=500,
                     color="#c9ccd3", enter="type", cps=14))
    return out


def film(t, clip, *, x=960, y=430, w=1240, h=700, frame="film", label=None, **kw) -> dict:
    """옛 기록 영상 (퍼블릭 도메인). clip = 구간 이름 하나 또는 [(구간, 초), …] 몽타주."""
    it = I("footage", t, x=x, y=y, w=w, h=h, frame=frame, **kw)
    if isinstance(clip, (list, tuple)):
        it["seq"] = [list(c) for c in clip]
        it["clip"] = clip[0][0]
    else:
        it["clip"] = clip
    if label:
        it["label"] = label
    return it


def clips_of(items) -> list[str]:
    """비트 목록에서 쓰인 옛 영상 구간 이름 (에피소드 footage 목록 만들 때)."""
    out = []
    for b in items:
        for it in (b["vis"].get("items") or []):
            if it.get("type") == "footage":
                for c in ([q[0] for q in it.get("seq", [])] or [it.get("clip")]):
                    if c and c not in out:
                        out.append(c)
    return out


def card(t, x, y, w, h, rows, rot=0.0, seed=3, **kw):
    """종이 카드 (rows = [(글, 크기, 글꼴, 색)…])."""
    n = len(rows)
    text = [{"s": s, "y": round((i - (n - 1) / 2) * (sz * 1.25) + sz * 0.33), "size": sz, "font": f, "color": c}
            for i, (s, sz, f, c) in enumerate(rows)]
    return I("card", t, x=x, y=y, w=w, h=h, rot=rot, seed=seed, text=text, **kw)


def scard(t, x, y, w, h, rows, rot=0.0, seed=3, **kw) -> dict:
    """종이 카드 — 줄마다 글자 크기가 달라도 겹치지 않게 줄 높이(크기×1.22)를 쌓아 배치. rows = [(글, 크기, 글꼴, 색)…]."""
    hs = [sz * 1.22 for _, sz, _, _ in rows]
    acc, text = -sum(hs) / 2, []
    for (txt, sz, font, color), hh in zip(rows, hs):
        text.append({"s": txt, "y": round(acc + hh * 0.78), "size": sz, "font": font, "color": color})
        acc += hh
    return I("card", t, x=x, y=y, w=w, h=h, rot=rot, seed=seed, text=text, **kw)


def bars(t, x0, base, vals, w=150, gap=90, hmax=480, col=RED, fmt="", lab=None, step=0.25, vs=54, **kw):
    """막대 여러 개 (vals = [(값, 아래 글, 색|None)…]). 큰 값 = hmax."""
    vmax = max(v for v, *_ in vals)
    out = []
    for i, (v, label, c, *val) in enumerate(vals):
        out.append(I("bar", t, dt=round(i * step, 2), x=x0 + i * (w + gap), y=base, w=w, h=max(8, hmax * v / vmax),
                     color=c or col, label=label, val=(val[0] if val else fmt.format(v) if fmt else None), vs=vs, ls=40, lw=w + 120,
                     small=True, **kw))
    return out


def V(items: list, group: str | None = None, **kw) -> dict:
    """비트 그림(vis) 줄여 쓰기: V([조각…], "그룹", bg="desk", trans="drop", dark=True …)."""
    return {"kind": "items", "items": items, **({"group": group} if group else {}), **kw}


def B(cap: str, vis: dict, **kw) -> dict:
    """비트 줄여 쓰기 (길이는 목소리가 정하므로 5초로 둠): B("자막 *강조*", V([...]), cue={...}, hook=True …)."""
    from ..paper import pbeat
    return pbeat(5.0, cap, vis, **kw)


# ---- 편 만들 때 공용 (2026-12-19 부품 정리: 버핏·골드 편에 있던 것을 다른 편이 빌려 쓰던 것)
SCRIPT_META = ("hook", "chap", "ask", "pre", "tape", "me", "loop", "pay", "part")   # 대본 b(…) 의 표시 중 비트로 넘길 것 (me = 시청자 몫, loop/pay = 궁금증 고리 열기/풀기 — docs/대본법.md 1.5)


def script_meta(kw: dict) -> dict:
    """대본 비트의 표시(kw) → pbeat 에 넘길 것만."""
    return {k: kw[k] for k in SCRIPT_META if kw.get(k)}


def cues_ok(cap: str, v: dict) -> bool:
    """비트 화면(v)의 cue·hook_cue·카메라 낱말이 모두 자막에 있나 (없으면 편이 임시 화면으로 바꿈)."""
    from ..paper import _kn, _plain
    words = [_kn(w) for w in _plain(cap).split()]
    kw = v.get("kw") or {}
    cue = kw.get("cue") or {}
    need = list(cue.values()) + [w for w in (kw.get("hook_cue"),) if isinstance(w, str) and w not in cue]
    for w in need:
        w = cue.get(w, w)
        if not any(x.startswith(_kn(w)) for x in words):
            return False
    for (c, *_r) in kw.get("cam") or []:
        if isinstance(c, str) and c not in cue and not any(x.startswith(_kn(c)) for x in words):
            return False
    return True


def fill_boxes(vis: dict) -> None:
    """(2026-11-19 "테두리 안에 글자가 없다") 카드·전광판의 줄이 cue 에 맞춰 늦게 떠서 빈 상자만 먼저 보이던 것 →
    줄은 비트 시작 0.25초부터 0.3초 간격으로 차례로 다 나옴 (강조는 형광펜·도장·동그라미가 cue 에)."""
    for it in vis.get("items") or []:
        key = {"mint_card": "lines", "mint_board": "rows", "mint_note": "lines"}.get(it.get("type"))
        if key:
            for j, ln in enumerate(it.get(key) or []):
                ln["t"] = round(0.25 + 0.3 * j, 2)
            if isinstance(it.get("t"), str):
                it["t"] = 0.15


def bubble_sfx(vis: dict) -> list:
    """말풍선이 뜰 때 '톡' (말 = g_pop, 생각 구름 = g_think)."""
    out = []
    for it in vis.get("items") or []:
        if it.get("type") != "gr_char":
            continue
        for bb in ([it["say"]] if it.get("say") else []) + list(it.get("bubbles") or []):
            t = bb.get("t", 0)
            e = {"type": "g_think" if bb.get("kind") == "think" else "g_pop", "gain": 0.32}
            out.append({**e, "cue": t} if isinstance(t, str) else {**e, "at": float(t)})
    return out
