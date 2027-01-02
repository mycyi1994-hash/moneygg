"""물건 판 편집실 (2027-01-01, 기준서 docs/편집법.md): 대본 비트 + 장면 목록 → 시간표 → 검사 → 렌더. 장면 그림 = web/scenes/cut.js.

  python -m shorts.motion.cutroom <키> --check            장면 수치·글자 검사 (목소리가 있으면 실제 시각, 없으면 음절 어림)
  python -m shorts.motion.cutroom <키> --sheet [--part 승] 장면마다 0.35·0.85 두 장씩 시트 (output/paper/cut/<키>_sheet_*.jpg)
  python -m shorts.motion.cutroom <키> --pilot 기          그 파트만 완성본과 같은 화질·소리로
  python -m shorts.motion.cutroom <키>                     전체 렌더 (output/paper/<파일>.mp4)

에피소드(eps/<키>.py)는 engine="cut" 과 화면 모듈 vis(=eps/_<약칭>_vis.py)를 준다. 화면 모듈:
  VIS = {"비트 이름": [shot(바탕, 조각…, at=None|초|"낱말", trans="cut"), …]}   도우미 = eps/_cutkit.py
  조각의 t·te 와 [시각, 값] 표의 시각은 "낱말" · "낱말+0.3" · 초(장면 시작부터) 로 적음. 낱말은 그 장면이 시작하는 비트부터 네 비트 안에서 찾음.
  비트에 장면이 없으면 앞 장면이 이어짐. 대본 비트의 card=("2024년", "질문?") = 장 질문 카드(앞에 1.9초 자리, pre=2.1 이상).
"""
from __future__ import annotations

import argparse
import copy
import importlib
import json
import os
import re
from pathlib import Path

from .paper import _plain, _quiet_cut, breathe, narrate, timeline  # noqa: F401

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "output" / "paper"
SPS = 5.9                                              # 목소리 전 어림: 초당 음절
NORM = re.compile(r"[^0-9a-zA-Z가-힣%]")
TKEYS = ("lv", "to", "sc", "mv", "v", "spin", "vals", "yr", "on", "txt", "open", "cash", "m", "blow", "fill", "lit", "lamp", "lift", "fan", "a", "ln", "hl", "st", "hi", "gl", "tilt", "debt", "fac", "crack", "slot", "drum", "note", "box", "red")   # [[시각, 값], …] 꼴 (시각에 낱말을 쓸 수 있음)
TONE = ("lt", "bt", "ghost")                               # 조각이 나온 뒤의 시각 하나 (낱말 가능)
PHOTO_KINDS = ("img", "film")
SIDE = re.compile(r"EPSIS|사진은|사진 \d|영상은|출처|산업부|한전 20|보도|정부 (설명|발표|브리핑|전망|예상)|빼고|기준$|한 해 평균|\d{4}년 (미국|울산|서울|세종|NASA)|\d{4}-\d\d")      # 화면에 적지 않는 글


def _n(s: str) -> str:
    return NORM.sub("", s)


def load_episode(key: str) -> tuple[dict, dict]:
    from . import paper
    ep = paper.episodes()[key]()
    assert ep.get("engine") == "cut", f"{key}: engine='cut' 편이 아님"
    vis = importlib.import_module(f"shorts.motion.eps.{ep['vis']}")
    return ep, vis.VIS


def voice(ep: dict) -> dict | None:
    """목소리(캐시가 있으면 그대로). 쉼은 ep tight·breathe 로."""
    from .paper import tighten
    take = narrate(ep, OUT / "voice" / ep["key"])
    tg = ep.get("tight", (0.9, 0.7))
    take = tighten(take, min_gap=tg[0], keep=tg[1])
    return breathe(take, ep["beats"], *ep["breathe"]) if ep.get("breathe") else take


def has_voice(ep: dict) -> bool:
    d = OUT / "voice" / ep["key"]
    return d.exists() and any(d.glob("*.wav"))


def _fake(ep: dict) -> dict:
    """목소리 없이 음절 수로 낱말 시각을 어림."""
    t, words = 0.15, []
    for b in ep["beats"]:
        t += float(b.get("pre") or 0.45)
        for w in b["say"].split():
            d = max(1, len(re.findall(r"[가-힣0-9A-Za-z]", w))) / SPS
            words.append({"text": w, "start": t, "end": t + d})
            t += d + (0.35 if re.search(r"[.?!]$", w) else 0)
    return {"words": words, "end": t, "path": None, "fake": True}


def _pages(cap: str, limit: int = 25) -> list[int]:
    """자막 쪽마다 낱말 수. '|' 로 나누고, 길면 쉼표·가운데에서 더 나눔."""
    out = []
    for part in cap.split("|"):
        ws = _plain(part).split()
        while ws:
            k, n = 0, 0
            while k < len(ws) and n + len(ws[k]) + (k > 0) <= limit:
                n += len(ws[k]) + (k > 0)
                k += 1
            if k >= len(ws):
                out.append(len(ws))
                break
            rest = len(" ".join(ws))
            half = next((j for j in range(1, len(ws)) if len(" ".join(ws[:j])) >= rest / 2 - 3), k) if rest <= 2 * limit - 4 else k
            k = max(1, min(k, half))
            out.append(k)
            ws = ws[k:]
    return out


def build(ep: dict, VIS: dict, take: dict | None = None) -> dict:
    """시간표 데이터(cut.js 의 d) 를 만듦."""
    beats = ep["beats"]
    fake = take is None
    take = take or _fake(ep)
    tl = timeline(beats, take, outro=ep.get("outro", 3.0), jcut=ep.get("jcut", 0.22))
    t, W, B = 0.0, [], []                                                       # 낱말(절대 시각) · 비트
    counts = [len(b["say"].split()) for b in beats]
    assert sum(counts) == len(take["words"]), "목소리 낱말 수와 대본이 다름"
    i = 0
    for b, x, c in zip(beats, tl, counts):
        ws = take["words"][i:i + c]
        W += [{"s": _n(p), "raw": p, "t": w["start"], "e": w["end"], "b": len(B)} for p, w in zip(_plain(b["cap"]).split(), ws)]
        B.append({"k": b["k"], "t0": round(t, 3), "t1": round(t + x["dur"], 3), "w0": i, "say0": ws[0]["start"], "say1": ws[-1]["end"], "part": b.get("part"), "b": b})
        t += x["dur"]
        i += c
    total = round(t, 3)

    def find(phrase: str, bi: int, where: str) -> float:
        m = re.match(r"^(.*?)([+-]\d+(?:\.\d+)?)?$", phrase)
        want, off = _n(m.group(1)), float(m.group(2) or 0)
        hi = B[bi + 4]["w0"] if bi + 4 < len(B) else len(W)
        for j in range(B[bi]["w0"], hi):
            s = ""
            for k in range(j, min(hi, j + 8)):
                s += W[k]["s"]
                if s.startswith(want):
                    return W[j]["t"] + off
                if not want.startswith(s):
                    break
        raise AssertionError(f"{where}: '{phrase}' 낱말을 대본에서 못 찾음 (비트 {B[bi]['k']})")

    shots, chaps = [], []
    unknown = set(VIS) - {b["k"] for b in B}
    assert not unknown, f"대본에 없는 비트: {sorted(unknown)}"
    for bi, b in enumerate(B):
        card = b["b"].get("card")
        if card:
            q0 = round(B[bi - 1]["say1"] + 0.25, 3) if bi else 0.0
            q1 = round(b["say0"] - 0.3, 3)
            assert q1 - q0 > 1.2, f"장 질문 카드 자리가 모자람 ({b['k']}: {q1 - q0:.1f}초) → 비트 pre=2.1"
            shots.append({"t0": q0, "bg": {"q": True}, "els": [], "trans": "cut", "k": b["k"] + "?", "bi": bi})
            chaps.append({"q0": q0, "q1": q1, "y": card[0], "q": card[1]})
        for si, s in enumerate(VIS.get(b["k"], [])):
            s = copy.deepcopy(s)
            at, where = s.pop("at", None), f"{b['k']}[{si}]"
            base = chaps[-1]["q1"] if card else b["t0"]
            t0 = base if at is None else (find(at, bi, where) - 0.08 if isinstance(at, str) else base + at)
            if card and si == 0:
                s["trans"] = "push"
            shots.append({**s, "t0": round(t0, 3), "k": b["k"] + (f".{si}" if si else ""), "bi": bi})
    assert shots and shots[0]["t0"] < 0.35, "첫 비트에 장면이 없음"
    shots[0]["t0"] = 0.0
    for a, z in zip(shots, [*shots[1:], {"t0": total}]):
        a["t1"] = z["t0"]
        assert a["t1"] - a["t0"] > 0.3, f"장면이 너무 짧음: {a['k']} {a['t0']}~{a['t1']}"
    for a, z in zip(chaps, [*chaps[1:], {"q0": ep.get("chip_end") and find(ep["chip_end"], len(B) - 1, "chip_end") or total}]):
        a["t1"] = z["q0"]
    for h in chaps:                                                             # chip_off = 이야기가 넘어가 앞 장 질문이 안 맞는 비트 → 꼬리표만 먼저 내림 (새 카드 없이 잇는 다리)
        off = [b["t0"] for b in B if b["k"] in (ep.get("chip_off") or ()) and h["q1"] < b["t0"] < h["t1"]]
        if off:
            h["t1"] = min(off)
    for k, (y, q) in (ep.get("chip_on") or {}).items():                         # chip_on = 카드 없이 꼬리표만 거는 비트 {비트: (노란 낱말, 흰 질문)} — 말이 그 질문을 이미 할 때
        t0 = next(b["t0"] for b in B if b["k"] == k)
        end = min([h["q0"] for h in chaps if h["q0"] > t0] + [total])
        chaps.append({"q0": t0, "q1": t0, "t1": end, "y": y, "q": q, "chip": 1})
    chaps.sort(key=lambda h: h["q0"])

    sfx: list[dict] = []

    notes: list[dict] = []                                                      # 출처·기준은 화면에 그리지 않고 따로 낸다 (2027-01-02 사용자: "곁다리 문구들 다 없애. 출처같은건 따로 표기할테니")

    def drop(els: list, s: dict) -> list:
        for e in els:
            if e["k"] == "src":
                notes.append({"t": round(s["t0"], 1), "k": s["k"], "s": e["s"]})
        return [{**e, **({"els": drop(e["els"], s)} if e.get("els") else {})} for e in els if e["k"] != "src"]

    def resolve(els: list, base: float, bi: int, where: str, top: bool = True) -> None:
        for n, e in enumerate(els):
            w = f"{where}·{n}:{e['k']}"
            for key in ("t", "te"):
                if isinstance(e.get(key), str):
                    e[key] = round(find(e[key], bi, w) - base, 3)
            e["t"] = round(max(0.0, float(e.get("t") or 0)), 3)
            t0 = base + e["t"]
            for key in TONE:
                if isinstance(e.get(key), str):
                    e[key] = round(find(e[key], bi, w) - t0, 3)
            for box in [e, *[r for r in e.get("rows") or [] if isinstance(r, dict)]]:
                for key in TKEYS:
                    if isinstance(box.get(key), list):
                        box[key] = [list(r) if isinstance(r, tuple) else r for r in box[key]]
                        for row in box[key]:
                            if isinstance(row, list) and isinstance(row[0], str):
                                row[0] = round(find(row[0], bi, w) - t0, 3)
            if isinstance(e.get("d"), str):                                     # d="낱말" = 그 낱말까지 자람
                e["d"] = round(max(0.3, find(e["d"], bi, w) - t0), 3)
            s = e.pop("sfx", AUTO.get(e["k"]) or AUTO_IN.get(e.get("in", "")))
            for ty, g, *o in ([s] if s and isinstance(s, tuple) else s or []):
                sfx.append({"t": round(t0 + (o[0] if o else 0), 3), "type": ty, "gain": g, **(o[1] if len(o) > 1 else {})})
            if e.get("els"):
                resolve(e["els"], t0, bi, w, False)
    for s in shots:
        s["els"] = drop(s["els"], s)
        if s.get("cam"):                                                        # 카메라 시각도 낱말로 적을 수 있음 (목소리가 바뀌어도 따라감)
            s["cam"] = [[round(find(r[0], s["bi"], s["k"]) - s["t0"], 3) if isinstance(r[0], str) else r[0], *r[1:]] for r in s["cam"]]
        resolve(s["els"], s["t0"], s["bi"], s["k"])
        for ty, g, *o in s.pop("sfx", []):
            sfx.append({"t": round(s["t0"] + (o[0] if o else 0), 3), "type": ty, "gain": g, **(o[1] if len(o) > 1 else {})})
        if s.get("amb"):
            nm, g = s.pop("amb")
            sfx.append({"t": s["t0"], "type": nm, "gain": g, "dur": round(s["t1"] - s["t0"] + 0.4, 2)})
        x = TRANS_SFX.get(s.get("trans", "cut"))
        if x:
            sfx.append({"t": round(s["t0"] + x[2], 3), "type": x[0], "gain": x[1]})
    for h in (h for h in chaps if not h.get("chip")):
        sfx.append({"t": h["q0"], "type": "m_sub", "gain": 0.55})
    at_k = {b["k"]: b for b in B}                                               # 음악감독이 비트 이름으로 적은 소리 (ep shot_sfx · amb)
    for name in ("shot_sfx", "amb"):
        bad = set(ep.get(name) or {}) - set(at_k)
        assert not bad, f"{name}: 대본에 없는 비트 {sorted(bad)}"
    for k, rows in (ep.get("shot_sfx") or {}).items():
        for n, (ty, g, *o) in enumerate(rows):
            at = o[0] if o else 0
            t = find(at, [b["k"] for b in B].index(k), f"shot_sfx {k}[{n}]") if isinstance(at, str) else at_k[k]["t0"] + at
            sfx.append({"t": round(max(0.0, t), 3), "type": ty, "gain": g, **(o[1] if len(o) > 1 else {})})
    for k, (ty, g, *_o) in (ep.get("amb") or {}).items():
        sfx.append({"t": at_k[k]["t0"], "type": ty, "gain": g, "dur": round(at_k[k]["t1"] - at_k[k]["t0"] + 0.4, 2)})

    caps, wi = [], 0
    for b in B:
        for n in _pages(b["b"]["cap"]):
            ws = W[wi:wi + n]
            caps.append({"t0": round(max(0.0, ws[0]["t"] - 0.05), 3), "e": ws[-1]["e"], "s": " ".join(w["raw"] for w in ws)})
            wi += n
    for a, z in zip(caps, [*caps[1:], {"t0": total}]):
        a["t1"] = round(z["t0"] if z["t0"] - a["e"] < 0.9 else a["e"] + 0.45, 3)      # 새 말이 올 때까지 남김, 오래 쉬면 내림
        cut = next((s["t0"] for s in shots if a["e"] + 0.1 <= s["t0"] < a["t1"]), None)      # 말이 끝난 뒤 그림이 바뀌면 앞 자막도 같이 내림
        if cut:
            a["t1"] = round(cut, 3)
        a.pop("e")
        for h in (h for h in chaps if not h.get("chip")):
            if a["t0"] < h["q0"] < a["t1"]:
                a["t1"] = h["q0"]
    plan = []
    for b in B:
        m = b["b"].get("mus")
        if m and (not plan or plan[-1]["kind"] != m):
            plan.append({"t": b["t0"], "kind": m})
    for s in shots:
        for q in s.pop("stop", []):                                            # 정적: [(장면 시작부터 초, 길이)]
            back = [p for p in plan if p["t"] <= s["t0"] + q[0]][-1]["kind"]
            plan += [{"t": round(s["t0"] + q[0], 3), "kind": "stop"}, {"t": round(s["t0"] + q[0] + q[1], 3), "kind": back}]
    plan.sort(key=lambda p: p["t"])
    data = {"size": [1920, 1080], "total": total, "shots": shots, "caps": caps, "chaps": chaps, "images": ep.get("images", {}), "footage": ep.get("footage_meta", {}),
            "sfx": sorted(sfx, key=lambda e: e["t"]), "plan": plan, "beats": [{k: v for k, v in b.items() if k != "b"} for b in B], "fake": fake, "notes": notes,
            **{k: ep[k] for k in ("score", "mix", "master") if ep.get(k)}}
    if ep.get("levels"):
        data["levels"] = [[next(b["t0"] for b in B if b["k"] == k), next(b["t1"] for b in B if b["k"] == k), float(v)] for k, v in ep["levels"].items()]
    return data


AUTO = {"card": ("m_slide", 0.34), "pola": ("m_place", 0.34), "stamp": ("m_stamp", 0.62), "strike": ("m_pen", 0.3), "ring": ("m_pen", 0.3), "mark": ("m_pen", 0.24), "tag": ("m_click", 0.2)}
AUTO_IN = {"slide": ("m_slide", 0.3), "drop": ("m_place", 0.34), "left": ("m_slide", 0.3), "right": ("m_slide", 0.3), "stamp": ("m_stamp", 0.55)}
TRANS_SFX = {"whip": ("m_slide", 0.5, 0.0), "peel": ("m_flip", 0.6, 0.0), "push": ("m_slide", 0.34, 0.0), "strips": ("m_flip", 0.4, 0.0)}


def prepare(key: str, need_voice: bool = False) -> tuple[dict, dict, list]:
    """편을 읽고 자료를 갖추고 시간표까지. → (data, ep, clips)"""
    from . import manifest
    from .assets import ensure_footage, ensure_images
    ep, VIS = load_episode(key)
    used_img, used_film = set(), set()

    def walk(x):
        if isinstance(x, dict):
            if isinstance(x.get("img"), str):
                used_img.add(x["img"])
            if isinstance(x.get("film"), str):
                used_film.add(x["film"])
            for v in x.values():
                walk(v)
        elif isinstance(x, (list, tuple)):
            for v in x:
                walk(v)
    walk(VIS)
    miss = used_img - set(ep.get("images", {}))
    assert not miss, f"자료표에 없는 그림: {sorted(miss)}"
    ep["images"] = {k: v for k, v in ep["images"].items() if k in used_img}
    ensure_images([Path(p).name for p in ep["images"].values()])
    if used_film:
        fps, w = manifest.film_fps(ep)
        ep["footage_meta"] = ensure_footage(sorted(used_film), fps=fps, width=w)
    take = voice(ep) if need_voice or has_voice(ep) else None
    data = build(ep, VIS, take)
    clips = [{"t": 0.0, "path": take["path"]}] if take else []
    return data, ep, clips


# ---------------------------------------------------------------- 검사
BOARD = {"kinds": 8, "photo": (0.28, 0.62), "cut": (3.5, 7.0), "long": 12.5, "fresh": 2.6, "still": 4.2, "cutshare": 0.68, "cards": 3, "px": 30}
PLAIN = {"t", "src", "tag", "rect", "dot", "line", "arrow", "strike", "ring", "mark", "stamp", "tri", "pic", "hbar", "bar", "pola", "card", "tank"}


def stats(data: dict) -> dict:
    import statistics as st
    S = [s for s in data["shots"] if not s["bg"].get("q")]
    L = [s["t1"] - s["t0"] for s in S]
    tot = sum(L)
    ph = sum(l for s, l in zip(S, L) if any(s["bg"].get(k) for k in PHOTO_KINDS))
    kinds, scenes, marks = set(), set(), []

    def walk(els, base):
        for e in els:
            marks.append(base + e["t"])
            for key in TKEYS:
                if isinstance(e.get(key), list):
                    marks.extend(base + e["t"] + r[0] for r in e[key][1:])
            if e["k"] not in PLAIN:
                kinds.add(e["k"])
            elif e["k"] in ("card", "tank"):
                kinds.add(f"{e['k']}:{e.get('hd') or e.get('name') or ''}")
            walk(e.get("els") or [], base + e["t"])
    for s in data["shots"]:
        marks.append(s["t0"])
        walk(s["els"], s["t0"])
        scenes.add(s["k"])
    m = sorted(set(round(x, 1) for x in marks))
    gaps = [b - a for a, b in zip(m, m[1:]) if b - a > 0.25]
    tr = [s.get("trans", "cut") for s in data["shots"][1:] if not s["bg"].get("q")]
    nosrc = []
    for s in S:
        flat: list = []

        def fl(els):
            for e in els:
                flat.append(e)
                fl(e.get("els") or [])
        fl(s["els"])
        txt = " ".join(str(e.get("s", "")) + " ".join(str(r.get("s", "")) for r in e.get("runs", [])) for e in flat if e["k"] in ("t", "tag", "stamp"))
        if re.search(r"\d[\d,.]*\s*(원|%|조|억|배|만|kWh)", txt) and not any(e["k"] == "src" for e in flat) and not s.get("nosrc"):
            pass
        for e in flat:                                                          # 곁다리 글: 출처·기준·사진 설명·조건
            w = str(e.get("s", "")) + "".join(str(r.get("s", "")) for r in e.get("runs", []))
            if SIDE.search(w) or (e["k"] in ("t", "tag") and w and not e.get("ok") and (max([e.get("size") or 50, *[r.get("size", 0) for r in e.get("runs", [])]]) < 50)):
                nosrc.append(f"{s['k']}:{w[:16]}")
    return {"n": len(S), "median": st.median(L), "max": max((l, s["k"]) for s, l in zip(S, L)), "photo": ph / tot, "kinds": kinds, "fresh": st.median(gaps), "gap": max(gaps),
            "gap_at": next(a for a, b in zip(m, m[1:]) if b - a == max(gaps)), "cutshare": sum(x == "cut" for x in tr) / max(1, len(tr)), "trans": {x: tr.count(x) for x in set(tr)}, "cards": len(data["chaps"]), "nosrc": nosrc}


def scan(data: dict, step: float = 0.5) -> dict:
    """브라우저로 그려 보며: 작은 글자 · 화면 밖 · 글자 겹침 · 가만히 있는 시간(0.25초 간격)."""
    import base64

    import numpy as np
    from playwright.sync_api import sync_playwright

    from .render import _open
    small, off, hit, frames = {}, {}, {}, []
    with sync_playwright() as p:
        browser, page, httpd, _meta, errors = _open(p, "cut", data)
        try:
            n = int(data["total"] / 0.25)
            for i in range(n):
                t = i * 0.25
                b64 = page.evaluate("async ([t, w, h]) => { let u = window.__probe(t, 0, 0, 1920, 1080, w, h); for (let i = 0; i < 4 && (window.__pendingLoads || []).length; i++) { await Promise.all(window.__pendingLoads.splice(0)); u = window.__probe(t, 0, 0, 1920, 1080, w, h); } return u; }", [t, 240, 135])
                frames.append(np.frombuffer(base64.b64decode(b64), np.uint8).reshape(135, 240).astype(np.int16))
                if i % max(1, round(step / 0.25)):
                    continue
                R = page.evaluate("t => window.__cutrec(t)", t)
                sh = next((s for s in data["shots"] if s["t0"] <= t < s["t1"]), data["shots"][-1])
                if t - sh["t0"] < 0.45:                                                # 넘김 중은 건너뜀
                    continue
                for r in R:
                    x0, y0, x1, y1 = r["b"]
                    if r["px"] < BOARD["px"] - 1 and r["s"].strip():
                        small.setdefault((sh["k"], r["s"][:16]), (round(t, 1), r["px"]))
                    if x0 < 12 or x1 > 1908 or y0 < 10 or y1 > 1070:
                        off.setdefault((sh["k"], r["s"][:16]), (round(t, 1), r["b"]))
                    if x1 > 1640 and y0 < 140 and r.get("id") != "chip":                    # 로고 자리
                        off.setdefault((sh["k"], r["s"][:16] + " (로고 자리)"), (round(t, 1), r["b"]))
                for a in range(len(R)):
                    for b in range(a + 1, len(R)):
                        A, Z = R[a]["b"], R[b]["b"]
                        w, h = min(A[2], Z[2]) - max(A[0], Z[0]), min(A[3], Z[3]) - max(A[1], Z[1])
                        if w > 6 and h > 6 and w * h > 0.06 * min((A[2] - A[0]) * (A[3] - A[1]), (Z[2] - Z[0]) * (Z[3] - Z[1])):
                            hit.setdefault((sh["k"], R[a]["s"][:14], R[b]["s"][:14]), round(t, 1))
        finally:
            browser.close()
            httpd.shutdown()
    mot = [float(np.abs(b - a)[:118].mean()) for a, b in zip(frames, frames[1:])]
    runs, st0 = [], None
    for i, m in enumerate(mot + [9]):
        if m < 0.16:
            st0 = i if st0 is None else st0
        elif st0 is not None:
            runs.append((round((i - st0) * 0.25, 2), round(st0 * 0.25, 1)))
            st0 = None
    return {"small": small, "off": off, "hit": hit, "errors": errors, "still": sorted(runs, reverse=True)[:5], "dark": [round(i * 0.25, 1) for i, f in enumerate(frames) if f.mean() < 4]}


def check(data: dict, do_scan: bool = True) -> list[tuple]:
    s, B = stats(data), BOARD
    rows = [("물건 종류", f"{len(s['kinds'])}가지", f"≥ {B['kinds']}", len(s["kinds"]) >= B["kinds"]),
            ("화면 가득 사진·영상", f"{s['photo']:.0%}", "28~62%", B["photo"][0] <= s["photo"] <= B["photo"][1]),
            ("장면 길이 가운데", f"{s['median']:.1f}초 ({s['n']}장면)", "3.5~7초", B["cut"][0] <= s["median"] <= B["cut"][1]),
            ("가장 긴 장면", f"{s['max'][0]:.1f}초 ({s['max'][1]})", f"≤ {B['long']}", s["max"][0] <= B["long"]),
            ("새것 간격 가운데", f"{s['fresh']:.1f}초", f"≤ {B['fresh']}", s["fresh"] <= B["fresh"]),
            ("넘김 중 그냥 컷", f"{s['cutshare']:.0%} {s['trans']}", f"≥ {B['cutshare']:.0%}", s["cutshare"] >= B["cutshare"]),
            ("장 질문 카드", f"{s['cards']}장", f"≥ {B['cards']}", s["cards"] >= B["cards"]),
            ("곁다리 글(출처·사진 설명·조건·50px 안 되는 글)", "0" if not s["nosrc"] else f"{len(s['nosrc'])}곳 {s['nosrc'][:6]}", "0", not s["nosrc"])]
    if do_scan:
        q = scan(data)
        st = q["still"][0] if q["still"] else (0, 0)
        show = lambda d: "0" if not d else f"{len(d)}곳 " + " / ".join(f"{k} {v}" for k, v in list(d.items())[:5])      # noqa: E731
        rows += [("가만히 있는 시간", f"{st[0]}초 ({st[1]}초부터)", f"≤ {B['still']}", st[0] <= B["still"]), ("작은 글자", show(q["small"]), "0", not q["small"]),
                 ("화면 밖·로고 자리", show(q["off"]), "0", not q["off"]), ("글자 겹침", show(q["hit"]), "0", not q["hit"]), ("브라우저 오류", show(dict.fromkeys(q["errors"], "")), "0", not q["errors"])]
    for n, v, g, ok in rows:
        print(f"   {'✓' if ok else '✗'} {n}: {v}  (기준 {g})")
    return rows


def sheet(key: str, data: dict, a: float = 0, z: float = 1e9, at=(0.35, 0.85), cols: int = 4) -> list[str]:
    """장면마다 at 지점을 그려 시트로 (한 장에 20칸)."""
    from PIL import Image, ImageDraw

    from .render import preview
    ts = [(round(s["t0"] + (s["t1"] - s["t0"]) * f, 2), s["k"]) for s in data["shots"] if a <= s["t0"] < z for f in at]
    d = OUT / "cut" / f"tmp{os.getpid()}"
    import shutil
    shutil.rmtree(d, ignore_errors=True)
    files = []
    ps = preview("cut", data, [t for t, _ in ts], d)
    w, h = 480, 270
    for c in range(0, len(ps), cols * 5):
        S = Image.new("RGB", (cols * w, 5 * (h + 16)))
        dr = ImageDraw.Draw(S)
        for i, (p, (t, k)) in enumerate(zip(ps[c:c + cols * 5], ts[c:c + cols * 5])):
            x, y = (i % cols) * w, (i // cols) * (h + 16)
            S.paste(Image.open(p).convert("RGB").resize((w, h)), (x, y + 16))
            dr.text((x + 4, y + 2), f"{t:.1f}s {k}", fill=(255, 255, 0))
        f = OUT / "cut" / f"{key}_sheet_{a:.0f}_{c // (cols * 5)}.jpg"
        S.save(f, quality=86)
        files.append(str(f))
    shutil.rmtree(d, ignore_errors=True)
    return files


def part_span(data: dict, name: str) -> tuple[float, float]:
    cur, sp = None, {}
    for b in data["beats"]:
        if b.get("part") and b["part"] != cur:
            if cur:
                sp[cur] = (sp[cur][0], b["t0"])
            cur = b["part"]
            sp[cur] = (b["t0"], data["total"])
    assert name in sp, f"파트 표시가 없음: {name} (있는 것 {list(sp)})"
    return sp[name]


def sound(data: dict, ep: dict, clips: list, out: Path) -> Path:
    """전체 소리를 한 번에 섞어 wav 로 (파일럿·완성본이 같은 소리를 씀)."""
    import subprocess

    from .render import _compose_music, master_af
    meta = {"intensity": [0.5], "intensityStep": 0.1, "sfx": data["sfx"], "plan": data["plan"], "bgm": True, **{k: data[k] for k in ("score", "mix", "levels") if data.get(k)}}
    wav = _compose_music(meta, float(data["total"]), out, ep["mood"], 7, clips)
    full = out.with_suffix(".wav")
    tmp = out.with_suffix(".m.wav")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(wav), "-af", master_af(wav, data.get("master")), "-ar", "44100", str(tmp)], check=True)
    Path(wav).unlink(missing_ok=True)
    tmp.replace(full)
    return full


def film(data: dict, ep: dict, wav, out: Path, a: float = 0.0, z: float | None = None, fps: int = 30, workers: int = 4) -> Path:
    import subprocess

    from .render import _render_parallel, fix_loudness
    z = float(data["total"]) if z is None else z
    parts = _render_parallel("cut", data, round(z * fps), fps, ep.get("crf", 18), workers, out.with_suffix(".tmp.mp4"), start=round(a * fps))
    lst = out.with_suffix(".txt")
    lst.write_text("".join(f"file '{Path(p).resolve()}'\n" for p in parts), encoding="utf-8")
    au = ["-ss", f"{a:.3f}", "-t", f"{z - a:.3f}", "-i", str(wav)] if wav else ["-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo"]
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lst), *au, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                    "-t", f"{z - a:.3f}", "-movflags", "+faststart", str(out)], check=True)
    for p in [*parts, lst]:
        Path(p).unlink(missing_ok=True)
    if wav and a == 0 and z == data["total"]:
        fix_loudness(out)
    return out


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="shorts.motion.cutroom")
    ap.add_argument("key")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--fast", action="store_true", help="브라우저 없이 수치만")
    ap.add_argument("--sheet", action="store_true")
    ap.add_argument("--part")
    ap.add_argument("--pilot")
    ap.add_argument("--voice", action="store_true", help="목소리 합성까지만")
    o = ap.parse_args(argv)
    data, ep, clips = prepare(o.key, need_voice=o.voice or not (o.check or o.sheet or o.fast))
    (OUT / "cut").mkdir(parents=True, exist_ok=True)
    (OUT / "cut" / f"{o.key}.json").write_text(json.dumps(data, ensure_ascii=False, default=lambda v: v.item() if hasattr(v, "item") else str(v)), encoding="utf-8")
    print(f"🎬 {o.key}: {data['total']:.1f}초 · 장면 {len(data['shots'])} · {'목소리 시각' if clips else '음절 어림'}")
    if o.voice:
        return 0
    if o.check or o.fast:
        return 0 if all(r[3] for r in check(data, not o.fast)) else 1
    a, z = part_span(data, o.part) if o.part else (0.0, 1e9)
    if o.sheet:
        print("\n".join(sheet(o.key, data, a, z)))
        return 0
    wav = sound(data, ep, clips, OUT / "cut" / f"{o.key}_mix")
    if o.pilot:
        a, z = part_span(data, o.pilot)
        print("✅ 파일럿(완본 아님):", film(data, ep, wav, OUT / "pilot" / f"{o.key}_pilot_{o.pilot}.mp4", a, z))
        return 0
    bad = [r for r in check(data) if not r[3] and r[0] not in (ep.get("bar_waive") or {})]
    assert not bad, f"검사 ✗ {len(bad)}건 → 고친 뒤 렌더"
    from .paper import real_chapters
    mp4 = film(data, ep, wav, OUT / f"{ep['file']}.mp4")
    (OUT / f"{ep['file']}.srt").write_text(_srt(data), encoding="utf-8")
    txt = OUT / f"{ep['yt_title'].rstrip('.')}.txt"
    (OUT / f"{ep['yt_title'].rstrip('.')}_출처.txt").write_text("\n".join(f"{int(n['t'] // 60)}:{int(n['t'] % 60):02d}  {n['s']}" for n in data["notes"]) + "\n", encoding="utf-8")
    txt.write_text(real_chapters(ep["desc"], [{**b, "chap": e.get("chap")} for b, e in zip(data["beats"], ep["beats"])]).strip() + "\n", encoding="utf-8")
    print("✅", mp4, txt)
    return 0


def _srt(data: dict) -> str:
    f = lambda t: f"{int(t // 3600):02d}:{int(t % 3600 // 60):02d}:{int(t % 60):02d},{int(t * 1000 % 1000):03d}"     # noqa: E731
    return "\n".join(f"{i}\n{f(c['t0'])} --> {f(c['t1'])}\n{c['s']}\n" for i, c in enumerate(data["caps"], 1))


if __name__ == "__main__":
    raise SystemExit(main())
