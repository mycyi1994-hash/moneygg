"""영어 'Mystery Lab' 1-Minute Mystery 시리즈 (레퍼런스: EN11 생일 역설 EP.05, 60초).

화면: 검은 배경 · 상단 제목 2줄 · 가운데 남색 패널(형광 하늘색 수학 그림, 진행 링, 부엉이 로고) · 하단 자막 2줄
구성: 결론 먼저(0초) → 시리즈 표시 → 흔한 착각/기초 → 단계별 계산 → 20·40초 근처 훅 → 반전 → 댓글 유도 → 'Because remember…' 루프
소리: hype.py 'lab' (96bpm 단조 칠합) + 효과음 + ElevenLabs 내레이션(키가 있으면). 말이 길면 장면도 그만큼 길어짐.

    python -m shorts lab fold              # 내레이션 포함 (ELEVENLABS_API_KEY 필요)
    python -m shorts lab fold --no-voice   # 레퍼런스처럼 음악+효과음만
    python -m shorts lab fold --preview    # 검수용 PNG 몇 장
"""

from __future__ import annotations

import json
import math
import re
from pathlib import Path

CHANNEL = "Mystery Lab"
LEAD = 0.12          # 장면 시작 → 말 시작
TAIL = 0.24          # 말 끝 → 다음 장면 (조사: 문장 사이 0.25~0.35초, 공개 직전만 0.5~0.6초)


def beat(dur: float, cap: str, vis: dict, say: str | None = None, hook: bool = False, **kw) -> dict:
    return {"dur": float(dur), "cap": cap, "vis": vis, "say": say if say is not None else plain(cap), "hook": hook, **kw}


def plain(s: str) -> str:
    return re.sub(r"[*^~]", "", s).replace("\n", " ")


# ---------------------------------------------------------------- 시간 계산 (lab_fold.js 의 nAt 과 같은 식)
def _inout_cubic(x: float) -> float:
    return 4 * x ** 3 if x < 0.5 else 1 - (-2 * x + 2) ** 3 / 2


def _ramp_time(r0: float, r1: float, frac: float) -> float:
    lo, hi = 0.0, 1.0
    for _ in range(40):
        mid = (lo + hi) / 2
        if _inout_cubic(mid) < frac:
            lo = mid
        else:
            hi = mid
    return r0 + (r1 - r0) * lo


def n_time(b: dict, n: float) -> float | None:
    """비트 b 에서 접은 횟수가 n 을 지나는 시각 (영상 전체 기준)."""
    v = b["vis"]
    n0, n1 = v["n"] if isinstance(v.get("n"), list) else (v.get("n"), v.get("n"))
    if n0 is None or n1 == n0 or not (min(n0, n1) < n <= max(n0, n1)):
        return None
    r0, r1 = v["ramp"]
    return b["t0"] + _ramp_time(r0, r1, (n - n0) / (n1 - n0))


H0 = 1e-4                                     # 종이 한 장 두께 0.1mm (m)
LY = 9.4607e15                                # 1광년 (m, IAU)
LANDMARKS = {"burj": 828, "everest": 8849, "space": 1e5, "moon": 384400e3, "sun": 149.6e9,
             "star": 4.24 * LY, "universe": 93e9 * LY}       # 가장 가까운 별 4.24광년, 관측 가능한 우주 지름 930억 광년


def thick(n: int) -> float:
    return H0 * 2 ** n


# ---------------------------------------------------------------- 효과음
def _auto_sfx(beats: list[dict], end: float) -> list[dict]:
    s: list[dict] = [{"t": 0.0, "type": "thud", "gain": 0.9}]
    for i, b in enumerate(beats):
        t0, v = b["t0"], b["vis"]
        if i and b.get("hook") and b.get("mus") != "drop":
            if not any(x.get("mus") == "build" for x in beats[max(0, i - 1):i]):
                s.append({"t": round(max(0.0, t0 - 0.7), 3), "type": "riser", "dur": 0.7, "gain": 0.35})
            s.append({"t": t0, "type": "thud", "gain": 0.8})
        elif i and b.get("gs", t0) == t0:
            s.append({"t": t0, "type": "whoosh", "gain": 0.22})
        if v["kind"] in ("tower", "fold") and isinstance(v.get("n"), list) and v["n"][0] != v["n"][1] and not v.get("quiet"):
            n0, n1 = v["n"]
            step = 1 if n1 - n0 <= 8 else 2 if n1 - n0 <= 16 else 3
            for n in range(math.floor(n0) + 1, math.floor(n1) + 1, step if v["kind"] == "tower" else 1):
                tm = n_time(b, n)
                if tm is not None and (v["kind"] == "fold" or v.get("ticks")):
                    s.append({"t": round(tm, 3), "type": "tick" if v["kind"] == "tower" else "pop", "gain": 0.26})
            if v["kind"] == "tower":                       # 랜드마크를 넘는 순간 '띵'
                for key, h in LANDMARKS.items():
                    tm = n_time(b, math.log2(h / H0))
                    if tm is not None:
                        s.append({"t": round(tm, 3), "type": "ding", "gain": 0.45})
        if v["kind"] == "record":
            for j in range(v.get("n", 12)):
                s.append({"t": round(t0 + 0.1 + j * 0.09, 3), "type": "tick", "gain": 0.35})
        if v["kind"] == "paperlen":
            for j in range(len(v["rows"])):
                s.append({"t": round(t0 + 0.3 + j * 0.32, 3), "type": "pop", "gain": 0.35})
        if v["kind"] == "halves":
            s += [{"t": round(t0 + 0.05, 3), "type": "swoosh", "gain": 0.3}, {"t": round(t0 + 0.95, 3), "type": "ding", "gain": 0.5}]
        if v["kind"] == "curve":
            s.append({"t": round(b["t1"] - 0.5, 3), "type": "ding", "gain": 0.5})
        for e in b.get("sfx", []):
            s.append({**{k: x for k, x in e.items() if k != "at"}, "t": round(t0 + e.get("at", 0), 3)})
    return s


# ---------------------------------------------------------------- 자막 낱말 ↔ 목소리 시각
def _norm(w: str) -> str:
    return re.sub(r"[^a-z0-9]", "", w.lower())


def _map_words(cap: str, spoken: list[tuple[str, float]]) -> list[float] | None:
    """자막 낱말마다 시각. 자막과 말의 낱말이 같으면 그대로, 다르면 말한 순서에 비례해서 나눔."""
    cw = [w for w in plain(cap).split() if _norm(w)]
    if not spoken or not cw:
        return None
    ts = [t for _, t in spoken]
    if [_norm(w) for w in cw] == [_norm(w) for w, _ in spoken]:
        return ts
    k = len(ts) - 1
    return [ts[round(j * k / max(1, len(cw) - 1))] for j in range(len(cw))]


def chunk_beats(beats: list[dict]) -> list[dict]:
    """목소리 설정(voice)이 같은 비트끼리 한 번에 읽힘 — 짧은 문장을 따로 만들면 문장마다 쉼이 생겨 느려짐.
    공개 문장처럼 설정이 다른 비트는 따로 읽어 앞뒤에 '틈'을 둘 수 있음."""
    groups = []
    for i, b in enumerate(beats):
        key = json.dumps(b.get("voice") or {}, sort_keys=True)
        if groups and groups[-1]["key"] == key and not b.get("new_take"):
            groups[-1]["idx"].append(i)
        else:
            groups.append({"key": key, "idx": [i], "voice": b.get("voice")})
    for g in groups:
        g["text"] = " ".join(beats[i]["say"] for i in g["idx"])
    return groups


def speech_bounds(path: str, db: float = -40.0) -> tuple[float, float]:
    """실제로 소리가 나는 처음·끝 시각 (20ms 창 RMS 가 db 를 넘는 곳)."""
    import numpy as np

    from ..media.bgm import SR
    from .render import _decode
    x = _decode(path, SR)
    w = int(0.02 * SR)
    n = len(x) // w
    if not n:
        return 0.0, len(x) / SR
    r = np.sqrt(np.mean(x[: n * w].reshape(n, w) ** 2, axis=1))
    on = np.where(20 * np.log10(r + 1e-9) > db)[0]
    if not len(on):
        return 0.0, len(x) / SR
    return on[0] * w / SR, (on[-1] + 1) * w / SR


def tighten(take: dict, min_gap: float = 0.2, keep: float = 0.14, db: float = -38.0) -> dict:
    """말 사이 긴 쉼(min_gap 이상)을 keep 초로 줄인 소리를 만들고 글자 시각도 같이 당김.
    (조사: 잘 되는 쇼츠는 편집에서 쉼·군더더기를 다 잘라 냄. 목소리 속도는 그대로라 자연스러움)"""
    import numpy as np
    from scipy.io import wavfile

    from ..media.bgm import SR
    from .render import _decode
    src = Path(take["path"])
    out = src.with_name(src.stem + f"_tight{int(min_gap * 100)}_{int(keep * 100)}.wav")
    x = _decode(str(src), SR)
    w = int(0.01 * SR)
    n = len(x) // w
    r = 20 * np.log10(np.sqrt(np.mean(x[: n * w].reshape(n, w) ** 2, axis=1)) + 1e-9)
    loud = np.where(r >= db)[0]
    cuts = []                                                   # 지울 구간 [a, b) (초)
    if len(loud):
        i = loud[0]
        while i <= loud[-1]:
            if r[i] < db:
                j = i
                while j < n and r[j] < db:
                    j += 1
                if (j - i) * 0.01 >= min_gap and j <= loud[-1]:
                    cuts.append((i * 0.01 + keep / 2, j * 0.01 - keep / 2))
                i = j
            else:
                i += 1
    fade = int(0.005 * SR)
    parts, prev = [], 0
    for a, b in cuts:
        seg = x[prev: int(a * SR)].copy()
        if len(seg) > 2 * fade:
            seg[-fade:] *= np.linspace(1, 0, fade)
        parts.append(seg)
        prev = int(b * SR)
        nxt = x[prev: prev + fade]
        if len(nxt) == fade:
            x[prev: prev + fade] = nxt * np.linspace(0, 1, fade)
    parts.append(x[prev:])
    y = np.concatenate(parts) if parts else x
    if not out.exists():
        wavfile.write(str(out), SR, (np.clip(y, -1, 1) * 32767).astype(np.int16))

    def remap(t: float) -> float:
        d = 0.0
        for a, b in cuts:
            if t >= b:
                d += b - a
            elif t > a:
                return a - d
        return t - d
    res = {**take, "path": str(out), "cstart": [round(remap(c), 4) for c in take.get("cstart") or []],
           "cut": round(sum(b - a for a, b in cuts), 3)}
    if take.get("words"):                                       # 낱말 시각 (Typecast) 도 같이 당김
        res["words"] = [{**w, "start": round(remap(w["start"]), 3), "end": round(remap(w["end"]), 3)} for w in take["words"]]
        res["end"] = max(w["end"] for w in res["words"])
    return res


def voice_timeline(beats: list[dict], groups: list[dict], takes: list[dict]) -> tuple[list[dict], list[dict]]:
    """덩어리로 읽은 소리(takes)의 글자 시각으로 비트마다 길이(dur)·자막 낱말 시각(wt)을 정하고 소리 위치(clips)를 냄."""
    per: list[dict] = [{} for _ in beats]
    clips = []
    t = 0.0
    for g, tk in zip(groups, takes):
        idx = g["idx"]
        lead = beats[idx[0]].get("lead", 0.03 if idx[0] == 0 else LEAD)
        T = t + lead - tk["s0"]                                    # 이 덩어리 소리를 놓는 시각
        clips.append({"t": round(T, 3), "path": tk["path"]})
        cs = tk.get("cstart") or []
        ok = len(cs) == len(g["text"])
        offs, pos = [], 0
        for i in idx:
            offs.append(pos)
            pos += len(beats[i]["say"]) + 1
        starts = [t]
        for k in range(1, len(idx)):
            st = T + cs[offs[k]] - 0.06 if ok else t + (tk["s1"] - tk["s0"]) * offs[k] / max(1, len(g["text"]))
            starts.append(max(starts[-1] + 0.35, st))
        end = max(starts[-1] + 0.35, T + tk["s1"] + beats[idx[-1]].get("tail", TAIL))
        for k, i in enumerate(idx):
            t0 = starts[k]
            t1 = starts[k + 1] if k + 1 < len(idx) else end
            per[i]["dur"] = round(t1 - t0, 3)
            if ok:
                say = beats[i]["say"]
                spoken = [(m.group(), round(T + cs[offs[k] + m.start()] - t0, 3))
                          for m in re.finditer(r"\S+", say) if _norm(m.group())]
                wt = _map_words(beats[i]["cap"], spoken)
                if wt:
                    per[i]["wt"] = wt
        t = end
    return per, clips


# ---------------------------------------------------------------- 비트 → 장면 데이터
def build(title: list[str], beats: list[dict], timing: list[dict] | None = None, clips: list[dict] | None = None,
          series: str = "") -> dict:
    """비트에 시각을 매김. timing(목소리에서 계산)이 있으면 장면 길이 = 말 길이, 자막 낱말이 말과 함께 뜸."""
    t = 0.0
    out = []
    for i, b in enumerate(beats):
        b = {**b, "vis": dict(b["vis"])}
        dur = timing[i]["dur"] if timing else b["dur"]
        if timing and timing[i].get("wt"):
            b["wt"] = timing[i]["wt"]
        if b["vis"].get("hit_word"):                         # 그 낱말을 말하는 순간에 맞춤 (없으면 hit 그대로)
            words = [_norm(w) for w in plain(b["cap"]).split() if _norm(w)]
            hw = _norm(b["vis"]["hit_word"])
            if b.get("wt") and hw in words:
                b["vis"]["hit"] = round(max(0.3, b["wt"][words.index(hw)] - 0.03), 3)
            b["sfx"] = [{**e, "at": b["vis"]["hit"]} if e.get("at_hit") else e for e in b.get("sfx", [])]
        b["t0"], b["t1"] = round(t, 3), round(t + dur, 3)
        vis = b["vis"]
        if isinstance(vis.get("n"), list) or vis["kind"] == "curve":
            vis.setdefault("ramp", [0.15, round(max(0.55, dur - 0.45), 3)])
        t += dur
        out.append(b)
    for i, b in enumerate(out):                         # 같은 group 이 이어지는지 (효과음용)
        p = out[i - 1] if i else None
        b["gs"] = p["gs"] if p and b["vis"].get("group") and p["vis"].get("group") == b["vis"]["group"] else b["t0"]
    total = round(t, 2)
    data = {"title": title, "channel": CHANNEL, "series": series, "beats": out, "total": total, "end": total,
            "sfx": _auto_sfx(out, total), "plan": music_plan(out)}
    return {"data": data, "clips": clips or []}


def music_plan(beats: list[dict]) -> list[dict]:
    """비트의 mus 표시 → 음악 구간표. stop 은 0.45초 정적 뒤 tension 으로 이어짐."""
    plan = []
    for b in beats:
        k = b.get("mus")
        if not k:
            continue
        if k == "stop":
            plan += [{"t": b["t0"], "kind": "stop"}, {"t": round(b["t0"] + 0.45, 3), "kind": "tension"}]
        else:
            plan.append({"t": b["t0"], "kind": k})
    return plan or [{"t": 0.0, "kind": "groove"}]


def srt(data: dict) -> str:
    def ts(x: float) -> str:
        ms = int(round(x * 1000))
        return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"
    rows = []
    for i, b in enumerate(data["beats"], 1):
        rows.append(f"{i}\n{ts(b['t0'])} --> {ts(b['t1'] - 0.02)}\n{re.sub(r'[*^]|(?<!\d)~|~(?!\d)', '', b['cap'])}\n")
    return "\n".join(rows)


# ================================================================ EP.06 종이 42번 접으면 달까지 (빠른 미스터리판)
# 구조: 0초 기둥이 달까지 솟음(결론) → "왜 아무도 못 했지?"(열린 고리) → 2배씩 → 부르즈·우주·달·태양(몇 초마다 한 방)
#       → 반전: 기록은 12번 → 4배씩 종이가 필요 → 42번이면 종이 길이가 10만 7천 광년 = 은하보다 김(드롭) → 댓글 → 루프
MILKY_WAY_LY = 100_000                           # 우리 은하 지름 약 10만 광년 (NASA)


def gallivan(n: int, t: float = H0) -> float:
    """한 방향으로 n 번 접는 데 필요한 최소 종이 길이 (m). Britney Gallivan(2002) 공식."""
    return math.pi * t / 6 * (2 ** n + 4) * (2 ** n - 1)


def fold() -> dict:
    """EP.06 — 조사(유지율·채널 분석·음향) 반영판.

    0초 결론(달) → 2초 역설(은하만 한 종이?) → 2배씩 → 부르즈·우주·달·태양·별·우주 끝까지 몇 초마다 한 방
    → 반전: 실제 기록은 12번 → 단서1 유압 프레스도 7번째에 '펑' → 단서2 한 번 더 접으려면 종이 4배
    → (스톱다운) 107,000광년 = 은하 지름 → 역반전: 달까지 닿는 띠도 21번, 210m(에펠탑보다 낮음) → 'And yet…' 루프
    """
    nf = lambda h: math.ceil(math.log2(h / H0))                       # noqa: E731  높이 h 를 넘는 접기 수
    n_moon, n_burj, n_space = nf(LANDMARKS["moon"]), nf(LANDMARKS["burj"]), nf(LANDMARKS["space"])
    n_sun, n_star, n_univ = nf(LANDMARKS["sun"]), nf(LANDMARKS["star"]), nf(LANDMARKS["universe"])
    km = lambda n: thick(n) / 1000                                    # noqa: E731
    moon_km = round(km(n_moon))                                       # 439,805
    rows = [{"n": n, "m": round(gallivan(n), 1)} for n in (9, 10, 11, 12)]
    ratio = rows[-1]["m"] / rows[-2]["m"]
    strip_ly = gallivan(n_moon) / LY                                  # 107,052
    strip_k = round(strip_ly, -3)                                     # 107,000
    n_inv = max(n for n in range(1, 40) if gallivan(n) <= LANDMARKS["moon"])   # 달까지 띠로는 21번
    inv_m = round(thick(n_inv))                                       # 210 m
    univ_gly = thick(n_univ) / LY / 1e9                               # 107 (십억 광년)
    tissue_m = round(4000 * 0.3048)                                   # 4,000 ft = 1,219 m (기네스)
    assert (n_moon, n_burj, n_space, n_sun, n_star, n_univ, n_inv, inv_m) == (42, 23, 30, 51, 69, 103, 21, 210)
    assert round(ratio) == 4 and strip_ly > MILKY_WAY_LY and inv_m < 330 and univ_gly > 93

    hook_vis = {"kind": "tower", "n": [n_moon, n_moon], "grow": True, "ramp": [0.0, 1.1], "fixed": n_moon, "group": "hook"}
    hit_moon = round(_ramp_time(0.0, 1.1, LANDMARKS["moon"] / thick(n_moon)), 3)   # 기둥 끝이 달에 닿는 시각
    gal = {"stripLy": strip_k, "galaxyLy": MILKY_WAY_LY}
    beats = [
        beat(2.4, f"Fold paper *{n_moon} times*, and it reaches the *Moon*.", hook_vis, hook=True, mus="hook",
             sfx=[{"at": 0.02, "type": "whoosh", "dur": 0.9, "gain": 0.5}, {"at": hit_moon, "type": "ding", "gain": 0.5}]),
        beat(2.4, "The catch? You'd need paper as long as our *galaxy*.", {"kind": "galaxy", "stage": "teaser", **gal},
             mus="setup"),
        beat(2.0, "Every fold *doubles* the thickness.", {"kind": "fold", "n": [0, 3], "layers": True}),
        # 말은 쌍점 대신 쉼표로 (쌍점은 목소리가 오래 쉼). 자막 낱말은 같아서 시각이 그대로 맞음
        beat(2.0, f"*{n_burj} folds*: taller than the *Burj Khalifa*.", {"kind": "tower", "n": [3, n_burj], "group": "tw"},
             hook=True, mus="build1", say=f"{n_burj} folds, taller than the Burj Khalifa."),
        beat(1.3, f"*{n_space}*: you're in *space*.", {"kind": "tower", "n": [n_burj, n_space], "group": "tw"},
             say=f"{n_space}, you're in space."),
        beat(1.2, f"*{n_moon}*: the *Moon*.", {"kind": "tower", "n": [n_space, n_moon], "group": "tw"},
             say=f"{n_moon}, the Moon."),
        beat(1.2, f"*{n_sun}*: the *Sun*.", {"kind": "tower", "n": [n_moon, n_sun], "group": "tw"},
             say=f"{n_sun}, the Sun."),
        beat(1.5, f"*{n_star}*: the *nearest star*.", {"kind": "tower", "n": [n_sun, n_star], "group": "tw"},
             say=f"{n_star}, the nearest star."),
        beat(2.2, f"*{n_univ}*: longer than the whole *observable universe*.",
             {"kind": "tower", "n": [n_star, n_univ], "group": "tw"}, hook=True,
             say=f"{n_univ}, longer than the whole observable universe."),
        beat(2.0, "But in real life, the record is just *12*.", {"kind": "record", "n": 12}, hook=True, mus="stop"),
        beat(2.6, "A hydraulic press tried. At fold *7*, the paper *exploded*.",
             {"kind": "press", "hit": 1.6, "hit_word": "exploded"},
             sfx=[{"at": 1.6, "at_hit": True, "type": "boom", "gain": 0.9},
                  {"at": 1.6, "at_hit": True, "type": "crash", "gain": 0.4}]),
        beat(2.0, f"Because every fold needs *{round(ratio)} times* more paper.",
             {"kind": "paperlen", "formula": "L = \\frac{\\pi t}{6}(2^{n}+4)(2^{n}-1)", "rows": rows,
              "note": "paper needed for n folds"}, mus="build2"),
        beat(2.2, f"So for *{n_moon} folds*, your paper would need to be…", {"kind": "galaxy", "stage": "warp", "n": [12, n_moon]},
             say=f"So for {n_moon} folds, your paper would need to be...", tail=0.6),
        beat(1.8, f"*{strip_k:,.0f} light-years* long!", {"kind": "galaxy", "stage": "reveal", **gal, "group": "gal"},
             hook=True, mus="drop", voice={"speed": 1.0}),
        beat(1.6, "As long as our *galaxy* is wide.", {"kind": "galaxy", "stage": "reveal", **gal, "compare": True, "group": "gal"}),
        beat(2.4, f"And a strip all the way to the Moon? Only *{n_inv} folds*.",
             {"kind": "inverse", "stage": "strip", "n": n_inv}, sfx=[{"at": 0.0, "type": "whoosh", "dur": 0.5, "gain": 0.6}]),
        beat(2.2, f"Just *{inv_m} meters*. Shorter than the *Eiffel Tower*.",
             {"kind": "inverse", "stage": "eiffel", "n": n_inv, "meters": inv_m, "ask": "How many can YOU fold? Comment!"},
             mus="outro"),
        beat(0.9, "And yet…", {"kind": "tower", "n": [n_moon, n_moon], "grow": "start", "fixed": n_moon, "group": "loop"},
             say="And yet..."),
    ]
    facts = dict(moon_km=moon_km, tissue_m=tissue_m, rows=rows, strip_ly=round(strip_ly), strip_k=strip_k,
                 n_inv=n_inv, inv_m=inv_m, n_star=n_star, n_univ=n_univ)
    yt_title = "Fold Paper 42 Times to Reach the Moon. You'd Need a Galaxy of Paper."
    desc = (
        f"A sheet of paper is about 0.1 mm thick and every fold doubles it: 23 folds beat the Burj Khalifa, "
        f"42 reach the Moon, {n_sun} the Sun, {n_star} the nearest star, and {n_univ} folds would be longer than the "
        f"observable universe. So why is the record only 12? Each extra fold needs about 4 times more paper, so "
        f"42 folds would need a strip about {strip_k:,.0f} light-years long, about as long as our galaxy is wide. "
        f"Even a strip all the way to the Moon only allows {n_inv} folds: a {inv_m} m stack, shorter than the Eiffel Tower.\n\n"
        "How many times can you fold a sheet? Tell us in the comments.\n\n"
        "Facts and assumptions:\n"
        "- Paper 0.1 mm thick (typical 80 gsm office paper); thickness after n folds = 0.1 mm x 2^n\n"
        "- Fold counts match Phil Plait, Scientific American (Aug 7, 2026): Moon 42, Sun 51, Proxima 69, observable universe ~103\n"
        "- Moon 384,400 km (NASA Moon Fact Sheet); Sun 149.6 million km (1 AU); Proxima Centauri 4.24 light-years (NASA APOD);\n"
        "  observable universe about 93 billion light-years across; Burj Khalifa 828 m (CTBUH); edge of space 100 km (Karman line)\n"
        "- Record: Britney Gallivan folded a 4,000 ft (1,219 m) roll of tissue paper 12 times (Guinness World Records)\n"
        "- The Hydraulic Press Channel's paper burst apart at the 7th fold\n"
        "- Paper needed for n folds in one direction: L = (pi t / 6)(2^n + 4)(2^n - 1) (Gallivan's formula), about 4x per fold;\n"
        f"  n = 42 gives {gallivan(n_moon):.3e} m = {strip_ly:,.0f} light-years; the Milky Way is about 100,000 light-years across (NASA, ESA)\n"
        f"- A strip 384,400 km long allows {n_inv} folds = {thick(n_inv):.1f} m; Eiffel Tower 330 m (since 2022)\n\n"
        "#shorts #math #science #space #paperfolding #mysterylab"
    )
    return {"key": "fold", "file": "EN12_1-Minute_Mystery_EP06_Paper_Fold", "yt_title": yt_title, "desc": desc,
            "title": ["Fold Paper *42 Times* = *Moon*", "You'd Need a *Galaxy* of Paper"], "series": "1-MINUTE MYSTERY · EP.06",
            "beats": beats, "facts": facts, "mood": "mystery",
            "voice": "n1PvBOwxb8X6m7tahp2h",                   # Michael C. Vincent — Suspenseful Storyteller
            "voice_settings": {"speed": 1.2, "stability": 0.4, "similarity_boost": 0.75, "style": 0.3}}


EPISODES = {"fold": fold}


# ---------------------------------------------------------------- 만들기
def make(key: str, out_dir: Path, voice: bool = True, preview: bool = False, times=None) -> dict:
    from .render import preview as _preview, render as _render
    ep = EPISODES[key]()
    out_dir.mkdir(parents=True, exist_ok=True)
    timing = clips = None
    if voice:
        from ..tts.eleven import synth_lines
        groups = chunk_beats(ep["beats"])
        takes = synth_lines([g["text"] for g in groups], out_dir / "voice" / key, voice=ep.get("voice"),
                            settings=ep.get("voice_settings"), per_line=[g["voice"] for g in groups])
        takes = [tighten(tk) for tk in takes]
        for tk in takes:
            tk["s0"], tk["s1"] = speech_bounds(tk["path"])
        timing, clips = voice_timeline(ep["beats"], groups, takes)
    built = build(ep["title"], ep["beats"], timing, clips, series=ep.get("series", ""))
    data = built["data"]
    res = {"total": data["total"], "voice": bool(clips)}
    if preview:
        ts = times or [round(b["t0"] + min(1.6, (b["t1"] - b["t0"]) * 0.7), 2) for b in data["beats"]]
        res["png"] = _preview("lab", data, ts, out_dir / "preview" / key)
        return res
    stem = ep["file"] + ("" if clips else "_novoice")
    mp4 = _render("lab", data, out_dir / f"{stem}.mp4", mood=ep["mood"], voice=built["clips"] or None)
    (out_dir / f"{stem}.srt").write_text(srt(data), encoding="utf-8")
    txt = out_dir / f"{ep['yt_title'].rstrip('.')}.txt"
    txt.write_text(ep["yt_title"] + "\n\n" + ep["desc"] + "\n", encoding="utf-8")
    res.update(mp4=mp4, srt=str(out_dir / f"{stem}.srt"), txt=str(txt))
    return res
