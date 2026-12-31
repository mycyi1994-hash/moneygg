"""화면 겉모습을 숫자로 잼 — 판(바탕)이 얼마나 자주 바뀌나 · 화면 글이 말을 받아 적나 · 첫 말이 언제 나오나.

2026-12-31 채널에 올라간 세 편(월튼·시총·AI 중산층)을 5초 간격으로 보고 만듦: 5초 뒤 그림이 통째로 다른 판인 곳이 대부분이고(슬라이드 넘기듯),
큰 글자가 말하는 문장을 그대로 받아 적고, 첫 말은 5.3초에 나옴. 규칙은 docs/화면법.md, 성적표 줄은 bar41.scorecard.

  python -m shorts.motion.look <mp4>            완성본·파일럿을 5초 간격으로 봄 (판 바뀜 · 같은 판 길이 · 첫 말 · 가장 긴 쉼)
  python -m shorts.motion.look --sheets a.jpg b.jpg --cell 160x90 --every 4.92 [--n 99]     유튜브 미리보기 시트(작은 그림 모음)로 같은 것을 잼

재는 법: 그림 칸(자막 띠 뺌)을 32×14 로 줄인 밝기 지문. 5초 뒤 지문이 크게 다르면(평균 차 NEW_D 넘음) '새 판'.
천천히 다가가는 카메라·글이 하나 더 뜨는 것은 지문이 조금만 달라져 같은 판으로 셈.
"""
from __future__ import annotations

import re
import subprocess
from pathlib import Path

GRID = (14, 32)          # 지문 크기 (세로, 가로)
NEW_D = 20.0             # 5초 뒤 지문 평균 차(0~255)가 이보다 크면 새 판
STEP = 5.0               # 보는 간격(초)
BIG_PX = 44              # 이 크기부터 '큰 글'
ECHO_MIN = 3             # 뜻 있는 낱말(숫자·단위 빼고)이 이만큼은 돼야 '문장을 받아 적음' (숫자·이름표·출처 한두 낱말은 괜찮음)
ECHO_HIT = 0.7           # 큰 글 어절 중 그 순간 말에 있는 비율


def sig(gray):
    """밝기 지문: 2차원 흑백(그림 칸) → GRID 크기 평균 밝기."""
    import numpy as np
    g = np.asarray(gray, dtype=float)
    H, W = g.shape
    gh, gw = GRID
    ys = [round(i * H / gh) for i in range(gh + 1)]
    xs = [round(j * W / gw) for j in range(gw + 1)]
    return np.array([[g[ys[i]:max(ys[i] + 1, ys[i + 1]), xs[j]:max(xs[j] + 1, xs[j + 1])].mean() for j in range(gw)] for i in range(gh)])


def plate_key(s) -> str:
    """지문 → 판 종류: 한 밝기가 넓게 깔리면 그 밝기의 판, 아니면 자료(사진·영상·빽빽한 그림)."""
    import numpy as np
    q = (np.asarray(s) // 32).astype(int).ravel()
    top = int(np.bincount(q, minlength=8).argmax())
    near = float((abs(q - top) <= 1).mean())
    if near < 0.6:
        return "자료"
    return "어두운 판" if top <= 1 else "밝은 판" if top >= 5 else "중간 판"


def dist(a, b) -> float:
    import numpy as np
    return float(np.abs(np.asarray(a) - np.asarray(b)).mean())


def stats(sigs: list, every: float = STEP, bases: list | None = None) -> dict:
    """5초 간격 지문들 → {n, new: 새 판 비율, switch: 판 종류가 바뀐 비율, run: 같은 판이 이어진 길이 가운데 값(초), longest, kinds}.
    bases(화면 검사 때만) = 그 순간 맨 밑에 그린 조각 — 같은 조각이 이어지면 카메라가 크게 움직여도 같은 판으로 셈."""
    n = len(sigs)
    if n < 2:
        return {"n": n, "new": 0.0, "switch": 0.0, "run": every * n, "longest": every * n, "kinds": {}}
    keys = [plate_key(s) for s in sigs]
    bases = bases or [None] * n
    new = [dist(sigs[i], sigs[i + 1]) > NEW_D and not (bases[i] is not None and bases[i] == bases[i + 1]) for i in range(n - 1)]
    runs, k = [], 1
    for x in new:
        if x:
            runs.append(k)
            k = 1
        else:
            k += 1
    runs.append(k)
    runs.sort()
    kinds: dict = {}
    for key in keys:
        kinds[key] = kinds.get(key, 0) + 1
    return {"n": n, "new": round(sum(new) / len(new), 3), "switch": round(sum(a != b for a, b in zip(keys, keys[1:])) / (n - 1), 3),
            "run": round(runs[len(runs) // 2] * every, 1), "longest": round(runs[-1] * every, 1),
            "kinds": {k: round(v / n, 3) for k, v in sorted(kinds.items(), key=lambda x: -x[1])}}


OVER = {"gr_air", "vk_air", "gr_grade", "vk_grade", "nxthumb_grad"}     # 화면 전체에 얹는 조각(공기·색·어둠) — 바탕으로 안 침


def base_of(rec: dict, panel=(1920, 880)) -> str | None:
    """화면 검사 기록 한 순간 → 그 장면의 바탕 조각 이름표. 그림 칸의 절반 넘게 덮는 물체(화면 가득 사진·영상·세트)가 있으면 그것,
    없으면 맨 밑에 그린 조각. 같은 조각이 이어지면 같은 장면(카메라가 크게 움직여도)."""
    pw, ph = panel
    best, big = None, 0.0
    for r in rec.get("ra") or []:
        if r.get("k") == "m" and r.get("id"):
            b = r["b"]
            w, h = min(pw, b[2]) - max(0, b[0]), min(ph, b[3]) - max(0, b[1])
            if w > 0 and h > 0 and w * h > big:
                best, big = r["id"], w * h
    if big >= 0.5 * pw * ph:
        return best
    for d in rec.get("dr") or []:
        if d.get("id") and d.get("a", 1) >= 0.5 and d.get("ty") not in OVER:
            return d["id"]
    return None


def from_samples(samples: list[dict], every: float = STEP) -> dict | None:
    """화면 검사 표본(qa.scan_full·scan_video 의 samples, 표본마다 'sg' = 지문 · 'base' = 바탕 조각) → stats. 지문이 없으면 None."""
    pick, bases, nxt = [], [], 0.0
    for s in samples:
        if "sg" in s and s["t"] >= nxt - 1e-6:
            pick.append(s["sg"])
            bases.append(s.get("base"))
            nxt = s["t"] + every
    return stats(pick, every, bases) if len(pick) >= 2 else None


def part_spans(data: dict) -> dict:
    """파트(기·승·전·결) → (시작 초, 끝 초). 대본 비트의 part 표시(그 파트 첫 비트에만 적음)로 나눔. 표시가 없으면 {}."""
    out, cur = {}, None
    for b in data.get("beats") or []:
        p = b.get("part")
        if p and p != cur:
            if cur is not None:
                out[cur] = (out[cur][0], b["t0"])
            cur = p
            out[p] = (b["t0"], float(data["total"]))
    return out


def by_part(samples: list[dict], data: dict, every: float = STEP) -> dict:
    """파트마다 stats. 비트에 part 가 없으면 {}."""
    out = {}
    for name, (a, z) in part_spans(data).items():
        st = from_samples([s for s in samples if a <= s["t"] < z], every)
        if st:
            out[name] = st
    return out


# ---------------------------------------------------------------- 화면 글이 말을 받아 적나
_TOK = re.compile(r"[0-9A-Za-z가-힣]+")
_JOSA = re.compile(r"(으로|에서|에게|까지|부터|보다|처럼|이라|라고|이다|입니다|은|는|이|가|을|를|의|에|도|만|와|과|로)$")


def _words(text: str) -> list[str]:
    """글 → 뜻 있는 낱말(두 글자 이상, 숫자·단위 빼고, 조사 뗌). 숫자와 그 이름표('청년 28만 5천 개')는 강조라 낱말 수에 안 넣음."""
    out = []
    for w in _TOK.findall(text or ""):
        if len(w) < 2 or re.search(r"\d", w):
            continue
        w = _JOSA.sub("", w) if len(w) > 2 else w
        if len(w) >= 2:
            out.append(w)
    return out


def _lines(gl: list, ph: float) -> list[tuple[str, float]]:
    """그 순간 그린 글자 기록 → 줄마다 (글, 크기). 한 글자씩 그리는 글도 가로 순서로 이어 붙임(글자 사이가 벌어지면 띄어쓰기)."""
    rows: dict = {}
    for g in gl or []:
        b = g.get("b") or [0, 0, 0, 0]
        if g.get("px", 0) >= BIG_PX and g.get("a", 1) >= 0.6 and g.get("id") and b[1] < ph and g.get("s", "").strip():
            rows.setdefault((g["id"], round((b[1] + b[3]) / 2 / max(12.0, g["px"] * 0.6))), []).append(g)
    out = []
    for gs in rows.values():
        gs.sort(key=lambda g: g["b"][0])
        uniq = []
        for g in gs:                                                   # 그림자·테두리로 같은 글을 여러 번 그림 → 한 번만
            if not any(u["s"] == g["s"] and abs(u["b"][0] - g["b"][0]) < g["px"] * 0.3 for u in uniq):
                uniq.append(g)
        gs = uniq
        text, end = "", None
        for g in gs:
            if end is not None and g["b"][0] - end > g["px"] * 0.3 and not text.endswith(" "):
                text += " "
            text += g["s"]
            end = g["b"][2]
        out.append((text.strip(), max(g["px"] for g in gs)))
    return out


def echo(scan: dict, data: dict, win: float = 3.0) -> dict:
    """큰 글(BIG_PX+)이 그때 말하는 문장을 그대로 옮긴 곳. 한 줄에 낱말(숫자 빼고) ECHO_MIN 개 이상이고 그 ECHO_HIT 이상이 앞뒤 win 초 안의 말에 있으면 '받아 적음'.
    숫자·이름처럼 한두 낱말짜리 글은 세지 않음(강조는 괜찮음 — 문제는 문장을 통째로 또 쓰는 것, 아래 자막이 이미 같은 말을 함).
    반환 {share: 받아 적은 글이 떠 있던 시간 비율, list: [(처음 뜬 때, 글)]}"""
    beats = data["beats"]
    total = float(data["total"])
    ph = (scan.get("panel") or (1920, 880))[1]

    def said(t: float) -> str:
        return re.sub(r"[^0-9A-Za-z가-힣]", "", " ".join((b.get("say") or "") + (b.get("cap") or "") for i, b in enumerate(beats)
                                                         if b["t0"] <= t + win and (beats[i + 1]["t0"] if i + 1 < len(beats) else total) >= t - win))
    recs = scan.get("recs") or []
    hit, seen, found = 0, set(), []
    for rc in recs:
        narr, bad = said(rc["t"]), False
        for text, _px in _lines(rc.get("gl"), ph):
            ws = _words(text)
            if len(ws) >= ECHO_MIN and sum(w in narr for w in ws) / len(ws) >= ECHO_HIT:
                bad = True
                if text not in seen:
                    seen.add(text)
                    found.append((rc["t"], text))
        hit += bad
    return {"share": round(hit / max(1, len(recs)), 3), "list": found}


# ---------------------------------------------------------------- 완성본·미리보기 시트
def video_sigs(mp4, every: float = STEP, size=(1920, 1080)) -> list:
    import numpy as np
    from .qa import _layout
    x0, y0, pw, ph = _layout(size)["panel"]
    W, H = 160, round(160 * ph / pw)
    vf = f"fps=1/{every},crop=iw*{pw / size[0]:.4f}:ih*{ph / size[1]:.4f}:iw*{x0 / size[0]:.4f}:ih*{y0 / size[1]:.4f},scale={W}:{H}:flags=area,format=gray"
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(mp4), "-vf", vf, "-f", "rawvideo", "-"], check=True, capture_output=True).stdout
    return [sig(f) for f in np.frombuffer(raw, np.uint8).reshape(-1, H, W)]


def sheet_sigs(paths: list, cell=(160, 90), n: int | None = None, band: float = 0.815) -> list:
    """유튜브 미리보기 시트(작은 그림을 가로세로로 붙인 것) → 지문. band = 자막 띠를 뺀 위쪽 비율(가로 롱폼 880/1080)."""
    import numpy as np
    from PIL import Image
    out = []
    cw, ch = cell
    for p in paths:
        im = np.asarray(Image.open(p).convert("L"))
        for r in range(im.shape[0] // ch):
            for c in range(im.shape[1] // cw):
                out.append(sig(im[r * ch: r * ch + round(ch * band), c * cw: (c + 1) * cw]))
    return out[:n] if n else out


def speech(mp4, floor_db: float = -34.0) -> dict:
    """소리로 어림: 첫 말 시각 · 가장 긴 쉼. 목소리 띠(300~3400Hz)만 남겨 조용한 곳을 찾음 — 음악이 크면 쉼을 못 볼 수 있음(어림)."""
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(mp4), "-vn", "-af",
                        f"highpass=f=300,lowpass=f=3400,silencedetect=noise={floor_db}dB:d=0.35", "-f", "null", "-"], capture_output=True, text=True).stderr
    st = [float(x) for x in re.findall(r"silence_start: ([-\d.]+)", r)]
    en = [(float(a), float(b)) for a, b in re.findall(r"silence_end: ([-\d.]+) \| silence_duration: ([-\d.]+)", r)]
    first = en[0][0] if st and st[0] <= 0.05 and en else 0.0
    gaps = sorted(((d, e - d) for e, d in en if e - d > first + 0.5), reverse=True)
    return {"first": round(first, 2), "pause": round(gaps[0][0], 2) if gaps else 0.0, "pause_at": round(gaps[0][1], 1) if gaps else None}


def print_stats(name: str, st: dict) -> None:
    kinds = " · ".join(f"{k} {v:.0%}" for k, v in st["kinds"].items())
    print(f"   {name}: 5초 뒤 새 판 {st['new']:.0%} · 같은 판이 이어진 길이 가운데 {st['run']:.0f}초(가장 긴 {st['longest']:.0f}초) · 판 종류 바뀜 {st['switch']:.0%} · {kinds}  ({st['n']}장)")


def main(argv: list[str] | None = None) -> int:
    import argparse
    a = argparse.ArgumentParser(prog="shorts.motion.look")
    a.add_argument("mp4", nargs="?")
    a.add_argument("--sheets", nargs="+")
    a.add_argument("--cell", default="160x90")
    a.add_argument("--every", type=float, default=STEP)
    a.add_argument("--n", type=int)
    o = a.parse_args(argv)
    if o.sheets:
        cw, ch = (int(x) for x in o.cell.split("x"))
        print_stats("미리보기 시트", stats(sheet_sigs(o.sheets, (cw, ch), o.n), o.every))
        return 0
    if not o.mp4:
        a.error("mp4 또는 --sheets")
    print(f"🔎 겉모습 {Path(o.mp4).name}")
    print_stats("판", stats(video_sigs(o.mp4, o.every), o.every))
    sp = speech(o.mp4)
    print(f"   첫 말 {sp['first']:.1f}초 · 가장 긴 쉼 {sp['pause']:.1f}초" + (f" ({int(sp['pause_at'] // 60)}:{int(sp['pause_at'] % 60):02d})" if sp["pause_at"] is not None else "") + "  (소리로 어림)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
