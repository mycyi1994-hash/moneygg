"""경제 롱폼 8편 '대공황 전 가장 먼저 무너지는 산업' 전용 배경음악·장소 소리·효과음 (mood 'depr', 2026-12-23).

ammusic 과 같은 연주 틀(코드 작곡 → 사운드폰트), 악기 조합은 새로:
  job     지금 공사장 (오픈): 마림바 오스티나토 · 우드블록 · 콘트라베이스 피치카토, D 단조 100
  back    1920년대로 거슬러: 클라리넷 · 밴조 · 튜바, 폭스트롯 스윙, G 단조 108
  why     왜 집부터 · 뱁슨: 비올라 · 하프 · 낮은 현, C 단조 76 (작게)
  letter  편지: 나일론 기타 · 하모니카, A 단조 62 (아주 작게)
  test    맞은 때·빗나간 때: 뮤트 기타 · 림 클릭 · 핑거 베이스, E 단조 104
  korea   지금 한국: 칼림바 · 마림바 · 첼로 지속음, A 단조 92
  next    확인할 것: 업라이트 피아노 · 칼림바, F 장조 84
  end     끝: job 주제를 장조로 느리게 (마림바 · 현), D 장조 70
  stop    정적
장소 소리 dp_site(공사장: 망치·톱·먼 기계) · 효과음 d_zip(줄자가 감김) · d_snap(폭락: 줄자 '착' + 나무 무너짐 + 저음) · d_hammer · d_thud · d_shutter(셔터).
반환 = (음악, 효과음, 장소 소리) 각 (2, N) float32.
"""
from __future__ import annotations

import hashlib
import json
import tempfile
from pathlib import Path

from .bgm import SR, _hp, _lp
from .mcmusic import _carve
from .vkmusic import _at, _click, _env, _fluid, _read, soundfont

CACHE = Path(__file__).resolve().parents[2] / "output" / "cache" / "dpmus"
VERSION = 1
KINDS = {"job": (100, 0.0), "back": (108, 0.2), "why": (76, 0.0), "letter": (62, 0.0), "test": (104, 0.0), "korea": (92, 0.0), "next": (84, 0.0), "end": (70, 0.0)}
ALIAS = {"setup": "job", "hook": "job", "build1": "why", "tension": "why", "drop": "end", "urgent": "test", "grand": "end", "answer": "next", "outro": "end", "now": "korea"}
GAIN = {"job": 1.2, "back": 1.05, "why": 0.6, "letter": 0.34, "test": 1.2, "korea": 1.0, "next": 0.6, "end": 0.5}
_m = lambda r, *c: (r, c)                                                # noqa: E731
PROG = {
    "job": ([_m(38, 62, 65, 69), _m(34, 62, 65, 70), _m(41, 60, 65, 69), _m(36, 60, 64, 67)], [_m(38, 62, 65, 69), _m(43, 62, 67, 70), _m(34, 62, 65, 70), _m(33, 61, 64, 69)]),
    "back": ([_m(43, 62, 67, 70), _m(36, 63, 67, 72), _m(43, 62, 67, 70), _m(38, 60, 66, 69)], [_m(39, 63, 67, 70), _m(34, 62, 65, 70), _m(33, 63, 67, 69), _m(38, 60, 66, 69)]),
    "why": ([_m(36, 60, 63, 67), _m(32, 60, 63, 68), _m(41, 60, 65, 68), _m(31, 59, 62, 67)], [_m(36, 60, 63, 67), _m(39, 58, 63, 67), _m(38, 60, 65, 68), _m(31, 59, 65, 67)]),
    "letter": ([_m(45, 60, 64, 69), _m(41, 60, 65, 69), _m(38, 62, 65, 69), _m(40, 59, 64, 68)], [_m(45, 60, 64, 69), _m(43, 59, 62, 67), _m(41, 60, 65, 69), _m(40, 59, 64, 68)]),
    "test": ([_m(40, 59, 64, 67), _m(43, 59, 62, 67), _m(45, 60, 64, 69), _m(36, 60, 64, 67)], [_m(40, 59, 64, 67), _m(38, 62, 66, 69), _m(36, 60, 64, 67), _m(35, 59, 63, 66)]),
    "korea": ([_m(45, 60, 64, 69), _m(43, 59, 62, 67), _m(41, 60, 65, 69), _m(40, 59, 64, 67)], [_m(38, 62, 65, 69), _m(45, 60, 64, 69), _m(41, 60, 65, 69), _m(43, 59, 62, 67)]),
    "next": ([_m(41, 60, 65, 69), _m(36, 60, 64, 67), _m(38, 62, 65, 69), _m(34, 62, 65, 70)], [_m(41, 60, 65, 69), _m(45, 60, 64, 69), _m(34, 62, 65, 70), _m(36, 60, 64, 67)]),
    "end": ([_m(38, 62, 66, 69), _m(43, 62, 67, 71), _m(35, 62, 66, 71), _m(33, 61, 64, 69)], [_m(38, 62, 66, 69), _m(42, 61, 66, 69), _m(43, 62, 67, 71), _m(38, 62, 66, 69)]),
}
THEME = {                                                                # (박, 음, 길이) — 두 마디
    "job": [(0, 81, .5), (.75, 77, .25), (1, 79, .5), (1.5, 81, 1), (3, 74, 1), (4, 77, .5), (4.75, 74, .25), (5, 76, .5), (5.5, 77, 1), (7, 72, 1)],
    "back": [(0, 74, .75), (1, 79, .75), (2, 82, 1.5), (3.5, 81, .5), (4, 79, .75), (5, 78, .5), (5.5, 79, 1.5), (7, 74, 1)],
    "why": [(0, 67, 3), (3, 68, 1), (4, 65, 2), (6, 63, 2)],
    "letter": [(0, 76, 2), (2, 74, 1), (3, 72, 1), (4, 74, 1.5), (5.5, 72, .5), (6, 69, 2)],
    "test": [(.5, 71, .5), (1.5, 74, .5), (2.5, 76, 1), (4.5, 79, .5), (5.5, 76, .5), (6.5, 74, 1)],
    "korea": [(0, 76, 1), (1.5, 79, .5), (2, 81, 1.5), (4, 79, 1), (5.5, 76, .5), (6, 74, 2)],
    "next": [(0, 77, 1), (1, 81, 1), (2, 84, 1.5), (4, 82, 1), (5, 81, 1), (6, 79, 2)],
    "end": [(0, 81, 1), (1.5, 78, .5), (2, 79, 1), (3, 81, 1), (4, 86, 2), (6, 81, 2)],
}
INST = {"job": {0: 12, 1: 32, 2: 12, 3: 48}, "back": {0: 71, 1: 58, 2: 105, 3: 22}, "why": {0: 41, 1: 43, 2: 46, 3: 48}, "letter": {0: 22, 1: 42, 2: 24, 3: 48},
        "test": {0: 28, 1: 33, 2: 28, 3: 89}, "korea": {0: 108, 1: 42, 2: 12, 3: 49}, "next": {0: 108, 1: 43, 2: 1, 3: 48}, "end": {0: 12, 1: 43, 2: 48, 3: 49}}


def compose_section(kind: str, bars: int, seed: int) -> dict:
    """채널 0 = 주제, 1 = 베이스, 2 = 반주 무늬, 3 = 깔림, 9 = 두드림. 첫 두 마디는 반주만."""
    import numpy as np
    rng = np.random.default_rng(seed)
    sw = KINDS[kind][1]
    A, B = PROG[kind]
    T: dict = {}

    def n(c, b, m, d, v):
        off = sw * 0.5 if abs((b * 2) % 2 - 1) < 1e-6 else 0.0
        T.setdefault(c, []).append((b + off, int(m), max(0.05, d), int(np.clip(v + rng.integers(-6, 7), 8, 127))))

    for bar in range(bars):
        root, ch = (A if (bar // 4) % 2 == 0 else B)[bar % 4]
        b0, full = bar * 4, bar >= 2
        lo, mi, hi = ch
        if kind in ("job", "korea"):
            for e, m in enumerate((lo, hi, mi, hi, lo + 12, hi, mi, hi)):
                n(2, b0 + e / 2, m - 12, 0.3, 78 if e in (0, 3, 6) else 56)
            if kind == "job" and full:
                for k in (0, 1.5, 3):
                    n(1, b0 + k, root, 0.5, 84)
                for k, m in ((0, 77), (0.75, 76), (1.5, 77), (2.5, 77), (3, 76)):
                    n(9, b0 + k, m, 0.1, 58)                          # 우드블록 = 못 박는 박자
                n(9, b0 + 2, 70, 0.1, 40)
            elif full:
                n(1, b0, root, 3.9, 62)
                n(9, b0, 41, 0.2, 60)
                n(9, b0 + 2.5, 43, 0.2, 46)
                n(9, b0 + 1, 70, 0.1, 40)
                n(9, b0 + 3, 70, 0.1, 40)
        elif kind == "back":                                             # 튜바 1·3 · 밴조 2·4 + 8분 · 브러시
            n(1, b0, root - 0, 0.8, 92)
            n(1, b0 + 2, root + 7 if root < 40 else root - 5, 0.8, 84)
            for k in (1, 3):
                for m in ch:
                    n(2, b0 + k, m, 0.25, 76)
            for k in (1.5, 3.5):
                n(2, b0 + k, hi, 0.2, 54)
            if full:
                for k in range(4):
                    n(9, b0 + k, 76 if k % 2 else 36, 0.1, 50)
        elif kind == "why":
            for e, m in enumerate((lo - 12, lo, mi, hi, mi, lo)):
                n(2, b0 + e * 2 / 3, m, 1.0, 58)
            n(1, b0, root, 3.9, 52)
            if full:
                for m in ch:
                    n(3, b0, m - 12, 3.9, 38)
        elif kind == "letter":
            for e, m in enumerate((root, lo, mi, hi, mi, lo)):
                n(2, b0 + e * 2 / 3, m, 1.4, 60 if e == 0 else 46)
            if full and bar % 2 == 0:
                n(1, b0, root, 7.5, 34)
        elif kind == "test":
            for e in range(8):
                n(2, b0 + e / 2, (lo, lo, mi, lo, hi, lo, mi, hi)[e], 0.18, 80 if e % 3 == 0 else 58)
            if full:
                for k in (0, 1.5, 2.5):
                    n(1, b0 + k, root, 0.6, 84)
                n(9, b0, 36, 0.2, 80)
                n(9, b0 + 2.5, 36, 0.2, 64)
                for k in (1, 3):
                    n(9, b0 + k, 37, 0.1, 72)
                n(3, b0, lo, 3.9, 34)
        elif kind == "next":
            for k in (0, 2):
                for j, m in enumerate(ch):
                    n(2, b0 + k + j * 0.02, m, 1.8, 56 if k == 0 else 44)
            n(1, b0, root, 3.8, 44)
        else:
            for m in ch:
                n(2, b0, m - 12, 3.9, 42)
            n(1, b0, root, 3.8, 50)
        if full and bar % 4 in ((2,) if kind in ("why", "letter", "korea") else (0, 2)) and bar + 2 <= bars and not (kind in ("job", "test") and bar % 8 == 6):
            for bb, m, d in THEME[kind]:
                n(0, b0 + bb, m, d * 0.95, 84 if kind != "letter" else 58)
    return T


def _midi(T: dict, kind: str, bpm: float, path: Path) -> None:
    import mido
    mid = mido.MidiFile(ticks_per_beat=480)
    for c, notes in sorted(T.items()):
        tr = mido.MidiTrack()
        mid.tracks.append(tr)
        tr.append(mido.MetaMessage("set_tempo", tempo=mido.bpm2tempo(bpm), time=0))
        if c != 9:
            tr.append(mido.Message("program_change", channel=c, program=INST[kind][c], time=0))
            tr.append(mido.Message("control_change", channel=c, control=10, value=(72, 62, 46, 80)[c], time=0))
            tr.append(mido.Message("control_change", channel=c, control=91, value=70 if kind in ("letter", "why", "end") else 34, time=0))
        ev = sorted([(round(b * 480), 1, m, v) for b, m, d, v in notes] + [(round((b + d) * 480), 0, m, 0) for b, m, d, v in notes], key=lambda e: (e[0], e[1]))
        last = 0
        for t, on, m, v in ev:
            tr.append(mido.Message("note_on" if on else "note_off", channel=c, note=m, velocity=v, time=max(0, t - last)))
            last = t
    mid.save(str(path))


def render_section(kind: str, dur: float, seed: int):
    import numpy as np
    bpm = KINDS[kind][0]
    bars = int(np.ceil((dur + 2.0) / (4 * 60 / bpm)))
    key = hashlib.sha1(json.dumps([VERSION, kind, bars, seed, str(soundfont())]).encode()).hexdigest()[:16]
    CACHE.mkdir(parents=True, exist_ok=True)
    wav = CACHE / f"{kind}_{key}.wav"
    if not wav.exists():
        with tempfile.TemporaryDirectory() as td:
            _midi(compose_section(kind, bars, seed), kind, bpm, Path(td) / "s.mid")
            _fluid(Path(td) / "s.mid", Path(td) / "s.wav")
            Path(td, "s.wav").replace(wav)
    return _read(wav)


# ============================================================ 소리
def _band(x, lo, hi):
    from scipy.signal import butter, lfilter
    b, a = butter(2, [lo / (SR / 2), hi / (SR / 2)], btype="band")
    return lfilter(b, a, x)


def _hammer(rng, g=1.0):
    import numpy as np
    n = int(0.22 * SR)
    t = np.arange(n) / SR
    f = rng.uniform(620, 860)
    return g * ((np.sin(2 * np.pi * f * t) * np.exp(-t * 46) + 0.6 * np.sin(2 * np.pi * f * 2.7 * t) * np.exp(-t * 70)) * 0.35 + _click(rng, n, 2300, 0.003, 0.4))


def _zip(rng, dur=0.7):
    """줄자가 감기는 소리: 얇은 쇠띠가 스치며 점점 높아지고 눈금처럼 떨림."""
    import numpy as np
    n = int(dur * SR)
    t = np.arange(n) / SR
    u = t / dur
    w = _band(rng.standard_normal(n), 1800, 7000)
    trem = 0.55 + 0.45 * np.sign(np.sin(2 * np.pi * np.cumsum(38 + 90 * u) / SR))
    ring = np.sin(2 * np.pi * np.cumsum(900 + 1500 * u * u) / SR) * 0.12
    return (w * 0.5 * trem + ring) * np.minimum(1, t / 0.03) * np.clip((dur - t) / 0.05, 0, 1) * (0.4 + 0.6 * u)


def fx_sound(kind: str, rng):
    import numpy as np
    if kind == "d_zip":
        return _zip(rng) * 0.5
    if kind == "d_hammer":
        x = np.zeros(int(1.1 * SR))
        for s, g in ((0, 0.8), (0.34, 1.0), (0.66, 0.9)):
            _at(x, _hammer(rng, g), s)
        return x
    if kind == "d_thud":
        n = int(0.6 * SR)
        t = np.arange(n) / SR
        return (np.sin(2 * np.pi * 74 * t) * np.exp(-t * 11) + _lp(rng.standard_normal(n), 420) * np.exp(-t * 18) * 1.4) * 0.6
    if kind == "d_shutter":                                              # 셔터: 쇠살이 드르르륵 → 바닥 '쾅'
        n = int(2.2 * SR)
        x = np.zeros(n)
        s = 0.0
        while s < 1.45:
            _at(x, _band(rng.standard_normal(int(0.05 * SR)), 700, 4200) * _env(int(0.05 * SR), 0.002, 0.016) * 0.5, s)
            s += 0.034
        t = np.arange(int(0.6 * SR)) / SR
        _at(x, (np.sin(2 * np.pi * 92 * t) * np.exp(-t * 9) + _band(rng.standard_normal(len(t)), 200, 2600) * np.exp(-t * 14)) * 0.8, 1.5)
        return x
    if kind == "d_snap":                                                 # 폭락: 줄자 '촤악-착' → 저음 쿵 → 나무 뼈대가 무너짐
        n = int(4.4 * SR)
        x = np.zeros(n)
        _at(x, _zip(rng, 0.55) * 1.0, 0)
        _at(x, _click(rng, int(0.06 * SR), 2600, 0.004, 1.2), 0.55)
        t = np.arange(int(3.2 * SR)) / SR
        _at(x, np.sin(2 * np.pi * np.cumsum(62 - 16 * np.minimum(1, t)) / SR) * np.exp(-t * 1.6) * 1.1, 0.55)
        for _ in range(26):
            s = 0.6 + rng.exponential(0.55)
            if s < 3.6:
                _at(x, _hammer(rng, rng.uniform(0.3, 0.9)) + _lp(rng.standard_normal(int(0.22 * SR)), 900) * np.exp(-np.arange(int(0.22 * SR)) / SR * 20) * 0.7, s)
        return np.tanh(x * 1.6)                                             # 봉우리만 눌러 꽉 찬 '쾅'으로
    return None


OWN_FX = {"d_zip", "d_hammer", "d_thud", "d_shutter", "d_snap"}
SYNTH_AMB = {"dp_site"}


def amb_sound(name: str, dur: float, rng):
    """공사장: 먼 기계 웅 + 바람 + 망치질 무더기 + 톱."""
    import numpy as np
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = _lp(rng.standard_normal(n), 320) * 0.13 + _lp(np.sign(np.sin(2 * np.pi * 47 * t)), 260) * 0.012 * (1 + 0.4 * np.sin(2 * np.pi * 0.21 * t)) + _hp(_lp(rng.standard_normal(n), 1500), 400) * 0.025
    k = rng.uniform(0.2, 0.8)
    while k < dur - 1.2:
        for r in range(int(rng.integers(2, 6))):
            _at(x, _hammer(rng, rng.uniform(0.12, 0.3)), min(dur - 0.3, k + r * rng.uniform(0.33, 0.39)))
        k += rng.uniform(2.4, 4.6)
    k = rng.uniform(2, 4)
    while k < dur - 1.6:
        m = int(1.2 * SR)
        tt = np.arange(m) / SR
        _at(x, _band(rng.standard_normal(m), 900, 3200) * (0.5 + 0.5 * np.sin(2 * np.pi * 2.6 * tt)) * np.sin(np.pi * tt / 1.2) * 0.09, k)
        k += rng.uniform(6, 10)
    return x.astype(np.float32)


def compose_depr(total: float, plan: list[dict] | None = None, sfx_list=(), seed: int = 81, music: bool = True):
    import numpy as np
    from scipy.ndimage import uniform_filter1d

    from . import vkmusic
    from .mystery import _sections
    mine = [e for e in sfx_list if e.get("type") in SYNTH_AMB | OWN_FX]
    _, fx, amb = vkmusic.compose_seventies(total, plan=[], sfx_list=[e for e in sfx_list if e not in mine], seed=seed, music=False)
    N = fx.shape[1]
    rng = np.random.default_rng(seed)
    for e in mine:
        a = int(float(e["t"]) * SR)
        if a >= N:
            continue
        g = float(e.get("gain", 0.15))
        if e["type"] in OWN_FX:
            sig, dst = fx_sound(e["type"], rng) * g, fx
        else:
            dur = float(e.get("dur", 6.0)) + 0.5
            sig = amb_sound(e["type"], dur, rng)
            m = np.arange(len(sig))
            sig, dst = sig * np.minimum(1, m / (0.8 * SR)) * np.clip((len(sig) - m) / (1.2 * SR), 0, 1) * g, amb
        b = min(N, a + len(sig))
        dst[0, a:b] += sig[: b - a].astype(np.float32)
        dst[1, a:b] += np.roll(sig, 331)[: b - a].astype(np.float32)
    if not music:
        return np.zeros((2, N), dtype=np.float32), fx, amb
    bed = np.zeros((2, N), dtype=np.float32)
    gate = np.ones(N, dtype=np.float32)
    for i, s in enumerate(_sections(plan, total)):
        kind = ALIAS.get(s["kind"], s["kind"])
        if kind == "stop":
            gate[int(s["t"] * SR): min(N, int(s["en"] * SR))] = 0.03
            continue
        if kind not in KINDS:
            continue
        dur = s["en"] - s["t"]
        x = render_section(kind, dur, seed + i * 7)
        x = x * (0.1 / (float(np.sqrt(np.mean(x[:, : int(min(x.shape[1], 30 * SR))] ** 2))) + 1e-9)) * GAIN[kind]
        m = min(x.shape[1], int((dur + 1.2) * SR))
        tt = np.arange(m) / SR
        a = int(s["t"] * SR)
        b = min(N, a + m)
        bed[:, a:b] += (x[:, : b - a] * (np.minimum(1, tt / 0.25) * np.clip((dur + 1.2 - tt) / 1.2, 0, 1))[None, : b - a]).astype(np.float32)
    tt = np.arange(N, dtype=np.float32) / SR
    gsm = uniform_filter1d(gate, int(0.25 * SR)) * np.minimum(1, tt / 0.6) * np.clip((total - tt) / 3.0, 0, 1)
    return _carve(bed * gsm[None, :]).astype(np.float32), fx, amb
