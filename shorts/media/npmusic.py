"""경제 롱폼 9편 '국민연금, 나는 얼마 받을까' 전용 배경음악·장소 소리·효과음 (mood 'pension', 2026-12-29).

dpmusic 과 같은 연주 틀(코드 작곡 → 사운드폰트), 악기 조합은 새로:
  open    번호표 (오픈): 스타카토 현 · 글로켄슈필 · 콘트라베이스, E 단조 112
  fund    기금 운용실: 신스 아르페지오 · 신스 베이스 · 하이햇, C 단조 118
  old     1990년대 안방: 풍금(리드 오르간) · 나일론 기타 · 플루트, G 장조 74
  mine    지금 우리: 일렉트릭 피아노 · 핑거 베이스 · 브러시, A 단조 96
  reply   댓글 반론: 멜로디카(하모니카) · 보사노바 기타 · 셰이커, D 단조 120
  us82    1982년 미국: 첼로 · 프렌치 호른 · 팀파니, C 단조 66 (작게)
  korea   한국은: 피아노 저음 반복 · 현, F 단조 88
  check   확인할 것: 비브라폰 · 통기타 · 베이스, C 장조 100
  end     끝: old 주제를 느리게 (풍금 · 현), G 장조 66
  stop    정적
장소 소리 n_bank(창구: 웅성·딩동·통장 프린터) · n_vault(운용실: 낮은 웅·자판) · 효과음 n_print · n_coin · n_coins · n_door(정점: 빈 금고 문 '쾅') · n_ding.
"""
from __future__ import annotations

import hashlib
import json
import tempfile
from pathlib import Path

from .bgm import SR, _hp, _lp
from .dpmusic import _band
from .mcmusic import _carve
from .vkmusic import _at, _click, _fluid, _read, soundfont

CACHE = Path(__file__).resolve().parents[2] / "output" / "cache" / "npmus"
VERSION = 1
KINDS = {"open": (112, 0.0), "fund": (118, 0.0), "old": (74, 0.0), "mine": (96, 0.12), "reply": (120, 0.0), "us82": (66, 0.0), "korea": (88, 0.0), "check": (100, 0.0), "end": (66, 0.0)}
ALIAS = {"setup": "open", "hook": "open", "build1": "fund", "tension": "us82", "drop": "end", "urgent": "korea", "grand": "end", "answer": "check", "outro": "end", "now": "mine"}
GAIN = {"open": 1.15, "fund": 1.15, "old": 0.6, "mine": 0.95, "reply": 1.05, "us82": 0.55, "korea": 0.85, "check": 0.8, "end": 0.5}
_m = lambda r, *c: (r, c)                                                # noqa: E731
PROG = {
    "open": ([_m(40, 59, 64, 67), _m(36, 60, 64, 67), _m(43, 59, 62, 67), _m(38, 57, 62, 66)], [_m(40, 59, 64, 67), _m(45, 60, 64, 69), _m(36, 60, 64, 67), _m(35, 59, 63, 66)]),
    "fund": ([_m(36, 60, 63, 67), _m(44, 60, 63, 68), _m(39, 58, 63, 67), _m(34, 58, 62, 65)], [_m(41, 60, 65, 68), _m(36, 60, 63, 67), _m(44, 60, 63, 68), _m(43, 59, 62, 67)]),
    "old": ([_m(43, 59, 62, 67), _m(40, 59, 64, 67), _m(36, 60, 64, 67), _m(38, 57, 62, 66)], [_m(43, 59, 62, 67), _m(47, 59, 62, 66), _m(45, 60, 64, 69), _m(38, 57, 62, 66)]),
    "mine": ([_m(45, 60, 64, 67), _m(38, 60, 65, 69), _m(43, 59, 62, 65), _m(36, 59, 64, 67)], [_m(41, 60, 64, 69), _m(43, 59, 62, 65), _m(45, 60, 64, 67), _m(40, 59, 62, 68)]),
    "reply": ([_m(38, 60, 65, 69), _m(43, 59, 65, 71), _m(36, 59, 64, 67), _m(45, 61, 64, 67)], [_m(46, 62, 65, 69), _m(45, 60, 64, 67), _m(43, 58, 62, 65), _m(45, 61, 64, 67)]),
    "us82": ([_m(36, 55, 60, 63), _m(32, 56, 60, 63), _m(41, 56, 60, 65), _m(31, 55, 59, 62)], [_m(36, 55, 60, 63), _m(34, 53, 58, 62), _m(32, 56, 60, 63), _m(31, 55, 59, 65)]),
    "korea": ([_m(41, 60, 65, 68), _m(37, 61, 65, 68), _m(44, 60, 63, 68), _m(39, 58, 63, 67)], [_m(41, 60, 65, 68), _m(46, 61, 65, 70), _m(37, 61, 65, 68), _m(36, 60, 64, 67)]),
    "check": ([_m(36, 60, 64, 67), _m(45, 60, 64, 69), _m(41, 60, 65, 69), _m(43, 59, 62, 67)], [_m(36, 60, 64, 67), _m(40, 59, 64, 67), _m(41, 60, 65, 69), _m(43, 60, 62, 67)]),
    "end": ([_m(43, 59, 62, 67), _m(40, 59, 64, 67), _m(36, 60, 64, 67), _m(38, 57, 62, 66)], [_m(43, 59, 62, 67), _m(36, 60, 64, 67), _m(38, 57, 62, 66), _m(43, 59, 62, 67)]),
}
THEME = {                                                                # (박, 음, 길이) — 두 마디
    "open": [(0, 83, .4), (.5, 79, .4), (1.5, 81, .5), (2, 83, 1), (3.5, 86, .5), (4, 84, .75), (5, 79, .5), (6, 78, 1.5)],
    "fund": [(0, 75, 1.5), (2, 79, .5), (2.5, 82, 1), (4, 80, 1.5), (6, 79, .5), (6.5, 77, 1)],
    "old": [(0, 74, 1), (1, 79, 1.5), (2.5, 78, .5), (3, 76, 1), (4, 74, 2), (6, 71, 2)],
    "mine": [(.5, 76, .5), (1, 79, 1), (2.5, 77, .5), (3, 76, 1), (4.5, 74, .5), (5, 72, 1.5)],
    "reply": [(0, 81, .5), (1, 77, .5), (1.5, 79, .5), (2.5, 81, 1), (4, 83, .5), (5, 79, .5), (5.5, 77, 1.5)],
    "us82": [(0, 63, 2), (2, 62, 1), (3, 60, 1), (4, 63, 1), (5, 65, 1), (6, 59, 2)],
    "korea": [(0, 72, 1.5), (1.5, 73, .5), (2, 72, 1), (4, 68, 1.5), (6, 70, 2)],
    "check": [(0, 79, .5), (.5, 84, 1), (2, 83, .5), (2.5, 81, 1), (4, 79, 1), (5.5, 76, .5), (6, 74, 1.5)],
    "end": [(0, 74, 1.5), (1.5, 79, 1.5), (3, 78, 1), (4, 76, 2), (6, 74, 2)],
}
INST = {"open": {0: 9, 1: 32, 2: 45, 3: 48}, "fund": {0: 81, 1: 38, 2: 80, 3: 89}, "old": {0: 73, 1: 32, 2: 24, 3: 20}, "mine": {0: 26, 1: 33, 2: 4, 3: 89},
        "reply": {0: 22, 1: 32, 2: 24, 3: 48}, "us82": {0: 60, 1: 42, 2: 48, 3: 49}, "korea": {0: 68, 1: 43, 2: 0, 3: 48}, "check": {0: 11, 1: 32, 2: 25, 3: 48}, "end": {0: 20, 1: 42, 2: 48, 3: 49}}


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
        if kind == "open":                                               # 스타카토 현 8분 + 콘트라베이스
            for e in range(8):
                n(2, b0 + e / 2, (lo, mi, hi, mi, lo, hi, mi, hi)[e], 0.2, 82 if e in (0, 3, 6) else 58)
            n(1, b0, root, 0.6, 84)
            n(1, b0 + 1.5, root, 0.4, 70)
            if full:
                n(1, b0 + 3, root + 7, 0.4, 72)
                n(9, b0 + 1, 37, 0.1, 52)
                n(9, b0 + 3, 37, 0.1, 56)
        elif kind == "fund":                                             # 16분 아르페지오
            for e in range(16):
                n(2, b0 + e / 4, (lo, mi, hi, lo + 12)[e % 4] - (12 if e % 8 < 4 else 0), 0.18, 66 if e % 4 == 0 else 44)
            for k in (0, 0.75, 1.5, 2.5, 3.25):
                n(1, b0 + k, root, 0.4, 84)
            if full:
                for e in range(8):
                    n(9, b0 + e / 2, 42, 0.1, 50 if e % 2 else 34)
                for k in (0, 2):
                    n(9, b0 + k, 36, 0.1, 76)
        elif kind == "old":                                              # 왈츠 같은 4박 뜯기
            for e, m in enumerate((root + 12, lo, mi, hi, mi, lo)):
                n(2, b0 + e * 2 / 3, m, 1.0, 60 if e == 0 else 46)
            if full:
                for m in ch:
                    n(3, b0, m, 3.9, 30)
        elif kind == "mine":
            for k in (0, 1.5, 2.5):
                for m in ch:
                    n(2, b0 + k, m, 0.8, 62 if k == 0 else 48)
            n(1, b0, root, 1.2, 80)
            n(1, b0 + 1.5, root, 0.5, 66)
            n(1, b0 + 3, root + 7 if root < 42 else root - 5, 0.6, 70)
            if full:
                for k in (1, 3):
                    n(9, b0 + k, 38, 0.1, 40)
                for e in range(8):
                    n(9, b0 + e / 2, 42, 0.1, 34)
        elif kind == "reply":                                            # 보사노바
            for k in (0, 1, 1.5, 2.5, 3.5):
                for m in ch:
                    n(2, b0 + k, m, 0.35, 66 if k in (0, 2.5) else 52)
            for k, m in ((0, root), (1.5, root + 7 if root < 42 else root - 5), (2, root + 7 if root < 42 else root - 5), (3.5, root)):
                n(1, b0 + k, m, 0.5, 78)
            if full:
                for e in range(8):
                    n(9, b0 + e / 2, 70, 0.1, 46 if e % 2 else 32)
                for k in (0, 1.5, 3):
                    n(9, b0 + k, 37, 0.1, 50)
        elif kind == "us82":                                             # 심장 박동 같은 팀파니 · 낮은 현
            n(1, b0, root + 12, 3.9, 60)
            for m in ch:
                n(2, b0, m, 3.9, 38)
            n(9, b0, 41, 0.3, 66)
            n(9, b0 + 0.5, 41, 0.3, 44)
        elif kind == "korea":
            for e in range(8):
                n(2, b0 + e / 2, root + 12 if e % 2 == 0 else (lo, mi, hi, mi)[e // 2], 0.45, 64 if e % 4 == 0 else 46)
            if full:
                n(1, b0, root, 3.9, 56)
                for m in ch:
                    n(3, b0, m - 12, 3.9, 30)
        elif kind == "check":
            for e, m in enumerate((lo, hi, mi, hi, lo + 12, hi, mi, hi)):
                n(2, b0 + e / 2, m, 0.5, 66 if e in (0, 4) else 48)
            n(1, b0, root, 1.4, 72)
            n(1, b0 + 2, root, 1.4, 62)
            if full:
                for k in (1, 3):
                    n(9, b0 + k, 39, 0.1, 40)
        else:
            for m in ch:
                n(2, b0, m, 3.9, 40)
            n(1, b0, root, 3.8, 48)
        if full and bar % 4 in ((2,) if kind in ("old", "us82", "end", "korea") else (0, 2)) and bar + 2 <= bars and not (kind in ("open", "fund", "reply") and bar % 8 == 6):
            for bb, m, d in THEME[kind]:
                n(0, b0 + bb, m, d * 0.95, 76 if kind != "us82" else 62)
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
def _tone(f, dur, dec, h=((1, 1.0), (2.76, 0.4), (5.4, 0.2))):
    import numpy as np
    t = np.arange(int(dur * SR)) / SR
    return sum(a * np.sin(2 * np.pi * f * k * t) * np.exp(-t * dec * (1 + 0.5 * i)) for i, (k, a) in enumerate(h))


def _coin(rng, g=1.0):
    return _tone(rng.uniform(2900, 4200), 0.35, 15, ((1, 0.6), (1.52, 0.5), (2.31, 0.35))) * 0.35 * g


def _printer(rng, dur=0.55):
    """통장 프린터: 핀이 다다다 찍히고 머리가 돌아옴."""
    import numpy as np
    x = np.zeros(int((dur + 0.25) * SR))
    s = 0.0
    while s < dur:
        _at(x, _click(rng, int(0.012 * SR), 2600, 0.002, 0.5) + _band(rng.standard_normal(int(0.012 * SR)), 1500, 5200) * 0.35, s)
        s += 0.0125 if rng.random() > 0.12 else 0.034
    m = int(0.16 * SR)
    _at(x, _band(rng.standard_normal(m), 500, 1800) * np.sin(np.pi * np.arange(m) / m) * 0.4, dur + 0.03)
    return x


def fx_sound(kind: str, rng):
    import numpy as np
    if kind == "n_print":
        return _printer(rng) * 0.8
    if kind == "n_coin":
        x = np.zeros(int(0.6 * SR))
        _at(x, _coin(rng), 0)
        _at(x, _coin(rng, 0.6), 0.09)
        return x
    if kind == "n_coins":
        x = np.zeros(int(1.6 * SR))
        for _ in range(22):
            _at(x, _coin(rng, rng.uniform(0.3, 0.9)), rng.beta(1.6, 2.6) * 1.2)
        return x
    if kind == "n_ding":                                                 # 창구 번호 '딩동'
        x = np.zeros(int(1.5 * SR))
        _at(x, _tone(1318.5, 0.9, 4.5, ((1, 1.0), (2, 0.25))) * 0.4, 0)
        _at(x, _tone(1046.5, 1.0, 4.0, ((1, 1.0), (2, 0.25))) * 0.4, 0.32)
        return x
    if kind == "n_door":                                                 # 정점: 빈 금고 문이 닫힘 — 쇳소리 '쾅' + 긴 울림
        n = int(4.6 * SR)
        x = np.zeros(n)
        t = np.arange(int(3.8 * SR)) / SR
        _at(x, np.sin(2 * np.pi * np.cumsum(58 - 14 * np.minimum(1, t)) / SR) * np.exp(-t * 1.5) * 1.2, 0)
        _at(x, _lp(rng.standard_normal(len(t)), 700) * np.exp(-t * 7) * 1.6, 0)
        _at(x, sum(a * np.sin(2 * np.pi * f * t + p) * np.exp(-t * d) for f, a, d, p in ((143, .5, 2.2, 0), (227, .35, 2.8, 1), (391, .25, 3.6, 2), (612, .16, 5, 3))), 0)
        for s, g in ((0.62, 0.25), (0.98, 0.14)):
            _at(x, _coin(rng, g), s)
        return np.tanh(x * 1.6)
    return None


OWN_FX = {"n_print", "n_coin", "n_coins", "n_ding", "n_door"}
SYNTH_AMB = {"n_bank", "n_vault"}


def amb_sound(name: str, dur: float, rng):
    import numpy as np
    n = int(dur * SR)
    t = np.arange(n) / SR
    if name == "n_vault":                                                # 운용실: 낮은 웅 + 자판 무더기
        x = (np.sin(2 * np.pi * 60 * t) * 0.03 + np.sin(2 * np.pi * 120.4 * t) * 0.02) * (1 + 0.2 * np.sin(2 * np.pi * 0.13 * t)) + _lp(rng.standard_normal(n), 900) * 0.05
        k = rng.uniform(0.2, 0.8)
        while k < dur - 1:
            for r in range(int(rng.integers(4, 12))):
                _at(x, _click(rng, int(0.02 * SR), 1900, 0.003, 0.16), min(dur - 0.1, k + r * rng.uniform(0.09, 0.15)))
            k += rng.uniform(1.4, 3.0)
        return x.astype(np.float32)
    x = _band(rng.standard_normal(n), 220, 900) * 0.10 * (0.7 + 0.3 * np.sin(2 * np.pi * 0.37 * t + 1) * np.sin(2 * np.pi * 1.9 * t)) + _hp(_lp(rng.standard_normal(n), 2400), 600) * 0.02
    k = rng.uniform(1.0, 2.2)
    while k < dur - 1.5:
        _at(x, (fx_sound("n_ding", rng) * 0.22) if rng.random() < 0.45 else _printer(rng, 0.4) * 0.16, k)
        k += rng.uniform(3.2, 5.5)
    return x.astype(np.float32)


def compose_pension(total: float, plan: list[dict] | None = None, sfx_list=(), seed: int = 81, music: bool = True):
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
