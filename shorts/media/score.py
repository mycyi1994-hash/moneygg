"""악보를 데이터로 — 공용 작곡기 (2026-12-19 5단계 음악·믹스, mood 'score').

편마다 새 음악(재탕 금지)을 만들 때 예전엔 편 전용 파이썬 모듈(goldmusic·vkmusic…)을 새로 짰음 → 이제 에피소드가 `score` 에
'악보'를 데이터로 적으면 이 모듈이 MIDI 로 짓고 실제 악기 소리(사운드폰트, fluidsynth)로 연주함. 작곡은 연출가·음악 담당이 데이터로.

에피소드:  mood="score", score={
    "alias": {"setup": "open", "hook": "now", "tension": "dark", "drop": "answer", ...},   # 엔진 음악 구간 이름(mus=…) → 악보 구간
    "default": "open",                                                                  # 없는 이름이 오면
    "fx": "cc0" | "seventies",                                                          # 효과음 팔레트 (기본 CC0 녹음)
    "sections": {
        "open": {"bpm": 92, "swing": 0.05, "tape": True, "gain": 1.0,
                 "prog": [["Am7", "D9", "Gmaj7", "Cmaj7"], ["Fmaj7", "Em7", "Dm7", "E7"]],   # 4마디씩 A·B… 차례로 돎
                 "parts": {"keys": {"inst": "rhodes", "play": "offbeat"},
                           "bass": {"inst": "finger_bass", "play": "push"},
                           "pad": {"inst": "strings", "play": "pad", "from": 2},          # 2마디부터 들어옴
                           "lead": {"inst": "flute", "theme": [[0, "E5", 1], [1, "G5", 0.5], ...], "every": "A"}},
                 "drums": "soul"},
        ...}}
악기 이름 INSTR · 반주 무늬 BASS·KEYS · 드럼 DRUMS. 화음 = 'Am7' 'D9' 'Gmaj7' 'F#m7b5' 'E7#9' 'C/G' 같은 기호.
처음 2마디는 들어오는 길(드럼 없이), 4마디 끝마다 드럼 필. 같은 구간·마디 수·씨앗이면 output/cache/score 에 기억.
"""

from __future__ import annotations

import hashlib
import json
import re
import tempfile
from pathlib import Path

from .bgm import SR

CACHE = Path(__file__).resolve().parents[2] / "output" / "cache" / "score"
VERSION = 1                                                        # 연주 방식을 고치면 올림 (캐시 무효)

INSTR = {   # 이름 → GM 악기 번호 (0부터) — 사운드폰트 MuseScore_General
    "piano": 0, "bright_piano": 1, "rhodes": 4, "epiano": 5, "harpsichord": 6, "clav": 7, "celesta": 8, "glock": 9, "music_box": 10,
    "vibes": 11, "marimba": 12, "xylophone": 13, "bells": 14, "organ": 16, "rock_organ": 18, "church_organ": 19, "accordion": 21,
    "harmonica": 22, "nylon_guitar": 24, "steel_guitar": 25, "jazz_guitar": 26, "clean_guitar": 27, "muted_guitar": 28, "overdrive": 29,
    "upright_bass": 32, "finger_bass": 33, "pick_bass": 34, "fretless": 35, "slap_bass": 36, "synth_bass": 38, "synth_bass2": 39,
    "violin": 40, "viola": 41, "cello": 42, "contrabass": 43, "tremolo_strings": 44, "pizzicato": 45, "harp": 46, "timpani": 47,
    "strings": 48, "slow_strings": 49, "synth_strings": 50, "choir": 52, "oohs": 53, "orch_hit": 55, "trumpet": 56, "trombone": 57,
    "tuba": 58, "muted_trumpet": 59, "horn": 60, "brass": 61, "synth_brass": 62, "soprano_sax": 64, "alto_sax": 65, "tenor_sax": 66,
    "oboe": 68, "english_horn": 69, "bassoon": 70, "clarinet": 71, "piccolo": 72, "flute": 73, "recorder": 74, "pan_flute": 75,
    "square_lead": 80, "saw_lead": 81, "pad_new_age": 88, "pad_warm": 89, "pad_poly": 90, "pad_choir": 91, "pad_bowed": 92,
    "pad_metal": 93, "pad_halo": 94, "pad_sweep": 95, "fx_crystal": 98, "fx_atmos": 99, "kalimba": 108, "steel_drums": 114,
}
QUAL = {"": (0, 4, 7), "m": (0, 3, 7), "7": (0, 4, 7, 10), "maj7": (0, 4, 7, 11), "m7": (0, 3, 7, 10), "9": (0, 4, 7, 10, 14),
        "m9": (0, 3, 7, 10, 14), "maj9": (0, 4, 7, 11, 14), "13": (0, 4, 10, 14, 21), "6": (0, 4, 7, 9), "m6": (0, 3, 7, 9),
        "sus4": (0, 5, 7), "sus2": (0, 2, 7), "7sus4": (0, 5, 7, 10), "dim": (0, 3, 6), "dim7": (0, 3, 6, 9), "m7b5": (0, 3, 6, 10),
        "aug": (0, 4, 8), "7#9": (0, 4, 7, 10, 15), "7b9": (0, 4, 7, 10, 13), "add9": (0, 4, 7, 14), "5": (0, 7)}
PC = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
BASS = ("whole", "half", "eighths", "walk", "octave", "ostinato", "pedal", "push")
KEYS = ("pad", "half", "offbeat", "arp", "arp16", "stab", "pulse", "ballad", "bell")
DRUMS = ("none", "pulse", "soul", "funk", "disco", "march", "ride", "halftime", "heart")
GM = {"kick": 36, "snare": 38, "rim": 37, "clap": 39, "hat": 42, "ohat": 46, "pedal": 44, "ride": 51, "crash": 49, "tom": 45, "tamb": 54, "shaker": 70}


def note(s) -> int:
    """'E5' · 'Bb3' · 'F#4' · 64 → MIDI 번호 (C4 = 60)."""
    if isinstance(s, (int, float)):
        return int(s)
    m = re.fullmatch(r"([A-G])([#b]?)(-?\d)", str(s).strip())
    assert m, f"음 이름 '{s}' 을 읽지 못함 (예: E5, Bb3, F#4)"
    return 12 * (int(m.group(3)) + 1) + PC[m.group(1)] + {"#": 1, "b": -1, "": 0}[m.group(2)]


def chord(sym: str) -> tuple[int, list[int]]:
    """화음 기호 → (베이스 음 36~47, 가운데 보이싱 55~74). 'C/G' 는 베이스만 G."""
    m = re.fullmatch(r"([A-G])([#b]?)([^/]*)(?:/([A-G][#b]?))?", sym.strip())
    assert m and m.group(3) in QUAL, f"화음 기호 '{sym}' 을 읽지 못함 (되는 것: {', '.join(k or '(장)' for k in QUAL)})"
    root = PC[m.group(1)] + {"#": 1, "b": -1, "": 0}[m.group(2)]
    bass = root if not m.group(4) else PC[m.group(4)[0]] + {"#": 1, "b": -1}.get(m.group(4)[1:], 0)
    iv = QUAL[m.group(3)]
    tones = sorted({(root + i) % 12 for i in (iv[1:] if len(iv) >= 4 else iv)})       # 네 음 이상이면 근음은 베이스에 맡김
    voic = sorted(55 + ((t - 55) % 12) for t in tones)
    return 36 + (bass % 12), voic


def _bar(sec: dict, bar: int):
    prog = sec["prog"]
    phrase = prog[(bar // 4) % len(prog)]
    return chord(phrase[bar % len(phrase)]), (bar // 4) % len(prog)


def compose(sec: dict, bars: int, seed: int) -> tuple[dict, dict]:
    """구간 하나 → ({채널: [(박, 음, 길이, 세기)]}, {채널: (악기, 좌우)})."""
    import numpy as np
    rng = np.random.default_rng(seed)
    T: dict = {}
    swing = float(sec.get("swing", 0))

    def n(ch, b, m, d, v):
        sw = swing if abs((b * 4) % 2 - 1) < 1e-6 else 0.0
        T.setdefault(ch, []).append((b + sw * 0.25, int(m), max(0.05, d), int(np.clip(v + rng.integers(-6, 7), 8, 127))))

    prog_ch, parts = {}, list((sec.get("parts") or {}).items())
    assert len(parts) <= 8, "한 구간에 악기는 8개까지 (드럼 빼고)"
    for ci, (name, p) in enumerate(parts):
        ch = ci if ci < 9 else ci + 1
        inst = p.get("inst", "piano")
        assert inst in INSTR, f"악기 '{inst}' 없음 (있는 것: {', '.join(INSTR)})"
        prog_ch[ch] = (INSTR[inst], int(p.get("pan", (64, 46, 82, 58, 70, 52, 76, 64)[ci])))
        oct_, vel, start, every = 12 * int(p.get("oct", 0)), int(p.get("vel", 80)), int(p.get("from", 0)), p.get("every")
        theme = [(float(b), note(m), float(d)) for b, m, d in p.get("theme") or []]
        span = max([b + d for b, _, d in theme] or [0]) or 32
        play = p.get("play")
        assert theme or play in BASS + KEYS, f"'{name}' 의 반주 무늬 '{play}' 없음 (베이스: {', '.join(BASS)} · 건반: {', '.join(KEYS)})"
        for bar in range(start, bars):
            (bs, vc), ph = _bar(sec, bar)
            if every == "A" and ph % 2 or every == "B" and not ph % 2:
                continue
            b0, last = bar * 4, bar == bars - 1
            if theme:                                               # 주제 선율: 박 위치는 주제 처음부터 (여러 마디)
                if (bar - start) % max(1, int(np.ceil(span / 4))) == 0:
                    for b, m, d in theme:
                        if b0 + b < bars * 4:
                            n(ch, b0 + b, m + oct_, d * 0.95, vel)
                continue
            r, f = bs + oct_, bs + 7 + oct_
            if play == "whole" or play == "pedal":
                n(ch, b0, r, 4 if play == "whole" else 4.0, vel)
            elif play == "half":
                n(ch, b0, r, 1.9, vel); n(ch, b0 + 2, f if bar % 2 else r, 1.9, vel - 8)
            elif play == "eighths":
                for k in range(8):
                    n(ch, b0 + k * 0.5, r, 0.42, vel - (0 if k % 2 == 0 else 14))
            elif play == "walk":
                (nb, _), _ = _bar(sec, bar + 1)
                for k, m in enumerate((r, r + vc[0] % 12 - bs % 12 + (12 if vc[0] % 12 < bs % 12 else 0), f, nb + oct_ - 1)):
                    n(ch, b0 + k, m, 0.9, vel - (10 if k % 2 else 0))
            elif play == "octave":
                for k in range(8):
                    n(ch, b0 + k * 0.5, r + (12 if k % 2 else 0), 0.4, vel - (12 if k % 2 else 0))
            elif play == "ostinato":
                for k in range(16):
                    n(ch, b0 + k * 0.25, r if k % 4 else r + (12 if k % 8 == 4 else 0), 0.2, vel - (0 if k % 4 == 0 else 22))
            elif play == "push":
                for b, d, v in ((0, 0.7, 0), (0.75, 0.25, -18), (1.5, 0.45, -8), (2.5, 0.45, -4), (3.25, 0.25, -16), (3.5, 0.4, -10)):
                    n(ch, b0 + b, r if b != 2.5 else f, d, vel + v)
            else:                                                   # 건반·현·패드 무늬 (보이싱 + oct)
                ch_notes = [m + oct_ for m in vc]
                if play == "pad":
                    for m in ch_notes:
                        n(ch, b0, m, 4.0 if not last else 3.6, vel - 10)
                elif play == "half":
                    for b in (0, 2):
                        for m in ch_notes:
                            n(ch, b0 + b, m, 1.85, vel - 12)
                elif play == "offbeat":
                    for b in (0.5, 1.5, 2.5, 3.5):
                        for m in ch_notes:
                            n(ch, b0 + b, m, 0.3, vel - 10)
                elif play in ("arp", "arp16"):
                    stp = 0.5 if play == "arp" else 0.25
                    seq = ch_notes + [ch_notes[0] + 12] + ch_notes[1:-1][::-1]
                    for k in range(int(4 / stp)):
                        n(ch, b0 + k * stp, seq[k % len(seq)], stp * 0.9, vel - (0 if k % 4 == 0 else 14))
                elif play == "stab":
                    for b in (0, 1.5) if bar % 2 == 0 else (0, 2.5, 3.5):
                        for m in ch_notes:
                            n(ch, b0 + b, m, 0.22, vel)
                elif play == "pulse":
                    for k in range(8):
                        for m in ch_notes:
                            n(ch, b0 + k * 0.5, m, 0.25, vel - (0 if k % 2 == 0 else 16))
                elif play == "ballad":
                    seq = [bs + 12 + oct_, ch_notes[0], ch_notes[-1], ch_notes[0] + 12]
                    for k in range(8):
                        n(ch, b0 + k * 0.5, seq[k % 4], 0.9, vel - (0 if k % 4 == 0 else 12))
                elif play == "bell":
                    for b, m in ((0, ch_notes[-1] + 12), (1.5, ch_notes[1] + 12), (3, ch_notes[0] + 12)):
                        n(ch, b0 + b, m, 1.0, vel - 6)
    dr = sec.get("drums", "none")
    assert dr in DRUMS, f"드럼 '{dr}' 없음 (있는 것: {', '.join(DRUMS)})"
    if dr != "none":
        for bar in range(2, bars):                                  # 처음 2마디는 드럼 없이 들어옴
            b0, fill = bar * 4, bar % 4 == 3
            hit = lambda b, k, v, d=0.1: n(9, b0 + b, GM[k], d, v)   # noqa: E731
            if dr == "pulse":
                hit(0, "kick", 70); hit(2, "kick", 62)
            elif dr == "heart":
                hit(0, "kick", 84); hit(0.35, "kick", 60)
            elif dr == "halftime":
                hit(0, "kick", 92); hit(2, "snare", 88); [hit(k, "hat", 50) for k in range(4)]
            elif dr == "ride":
                [hit(k * 1.0, "ride", 62 - (k % 2) * 10) for k in range(4)]; hit(1, "pedal", 46); hit(3, "pedal", 46)
                hit(0, "kick", 50)
            elif dr == "march":
                hit(0, "kick", 86); hit(2, "kick", 80); [hit(b, "snare", 70 + (b == 1) * 16) for b in (1, 1.75, 3, 3.5)]
            else:
                kicks = {"soul": (0, 2.5), "funk": (0, 0.75, 2.5), "disco": (0, 1, 2, 3)}[dr]
                [hit(b, "kick", 96) for b in kicks]
                [hit(b, "snare", 92) for b in (1, 3)]
                step = 0.25 if dr == "funk" else 0.5
                for k in range(int(4 / step)):
                    b = k * step
                    if dr == "disco" and b % 1 == 0.5:
                        hit(b, "ohat", 62, 0.2)
                    else:
                        hit(b, "hat", 64 - (k % 2) * 18)
                if dr == "funk":
                    [hit(b, "snare", 34) for b in (1.75, 2.25, 3.75)]       # 고스트 노트
                if dr == "soul":
                    hit(3.5, "tamb", 44)
            if fill:
                [hit(3 + k * 0.25, "snare" if k < 3 else "tom", 70 + k * 8) for k in range(4)]
            if bar % 8 == 2 and dr not in ("pulse", "heart"):
                hit(0, "crash", 70, 1.5)
    return T, prog_ch


def _midi(T: dict, prog_ch: dict, bpm: float, path: Path) -> None:
    import mido
    mid = mido.MidiFile(ticks_per_beat=480)
    for ch, notes in sorted(T.items()):
        tr = mido.MidiTrack()
        mid.tracks.append(tr)
        tr.append(mido.MetaMessage("set_tempo", tempo=mido.bpm2tempo(bpm), time=0))
        if ch != 9:
            pg, pan = prog_ch[ch]
            tr.append(mido.Message("program_change", channel=ch, program=pg, time=0))
            tr.append(mido.Message("control_change", channel=ch, control=10, value=pan, time=0))
        ev = sorted([(int(round(b * 480)), 1, m, v) for b, m, d, v in notes] + [(int(round((b + d) * 480)), 0, m, 0) for b, m, d, v in notes],
                    key=lambda e: (e[0], e[1]))
        last = 0
        for t, on, m, v in ev:
            tr.append(mido.Message("note_on" if on else "note_off", channel=ch, note=m, velocity=v, time=max(0, t - last)))
            last = t
    mid.save(str(path))


def render_section(sec: dict, dur: float, seed: int):
    """구간 하나를 실제 악기 소리로 → (2, n) float32. 같은 악보는 output/cache/score 에 기억."""
    import numpy as np

    from .vkmusic import _fluid, _read, soundfont
    bpm = float(sec["bpm"])
    bars = int(np.ceil((dur + 2.0) / (4 * 60 / bpm)))
    key = hashlib.sha1(json.dumps([VERSION, sec, bars, seed, str(soundfont())], sort_keys=True, ensure_ascii=False).encode()).hexdigest()[:16]
    CACHE.mkdir(parents=True, exist_ok=True)
    wav = CACHE / f"{key}.wav"
    if not wav.exists():
        with tempfile.TemporaryDirectory() as td:
            mid = Path(td) / "s.mid"
            _midi(*compose(sec, bars, seed), bpm, mid)
            _fluid(mid, Path(td) / "s.wav")
            Path(td, "s.wav").replace(wav)
    x = _read(wav)
    rms = float(np.sqrt(np.mean(x[:, : int(min(x.shape[1], 30 * SR))] ** 2)) + 1e-9)
    return x * (0.1 / rms)


def check(score: dict) -> list[str]:
    """악보 오류를 미리 (없는 악기·무늬·화음 기호) — 연주 전에 문장으로."""
    errs = []
    for name, sec in (score.get("sections") or {}).items():
        try:
            assert sec.get("bpm") and sec.get("prog"), "bpm·prog 가 있어야 함"
            compose(sec, 4, 1)
        except AssertionError as e:
            errs.append(f"악보 구간 '{name}': {e}")
    for k, v in (score.get("alias") or {}).items():
        if v not in (score.get("sections") or {}) and v != "stop":
            errs.append(f"악보 alias '{k}' → 없는 구간 '{v}'")
    return errs


def _fx(total: float, sfx_list, seed: int, palette: str):
    """효과음·장소 소리: CC0 녹음(sfxlib) 먼저, 녹음에 없는 이름은 70년대 합성 소리(vkmusic)로. palette 'seventies' 면 70년대 소리 우선."""
    import numpy as np

    from . import vkmusic
    from .sfxlib import convert, render as render_fx
    N = int(total * SR)
    if palette == "seventies":
        _, fx, amb = vkmusic.compose_seventies(total, [], sfx_list, seed=seed, music=False)
        return fx, amb
    mine, rest = convert(list(sfx_list or []))
    f64, a64 = np.zeros((2, N)), np.zeros((2, N))
    if mine:
        render_fx(f64, mine, seed=seed, amb=a64)
    fx, amb = f64.astype(np.float32), a64.astype(np.float32)
    if rest:
        _, fx2, amb2 = vkmusic.compose_seventies(total, [], rest, seed=seed, music=False)
        fx += fx2
        amb += amb2
    return fx, amb


def compose_score(total: float, plan: list[dict] | None = None, sfx_list=(), seed: int = 41, music: bool = True, score: dict | None = None):
    """에피소드 악보(score) + 엔진 음악 구간표(plan) → (음악, 효과음, 장소 소리) 각 (2, N) float32."""
    import numpy as np
    from scipy.ndimage import uniform_filter1d

    from .vkmusic import _tape
    assert score and score.get("sections"), "mood 'score' 는 에피소드 score={'sections': …} 가 있어야 함"
    errs = check(score)
    assert not errs, "\n".join(errs)
    rng = np.random.default_rng(seed)
    N = int(total * SR)
    fx, amb = _fx(total, sfx_list, seed, score.get("fx", "cc0"))
    bed = np.zeros((2, N), dtype=np.float32)
    if not music:
        return bed, fx, amb
    S, alias, default = score["sections"], score.get("alias") or {}, score.get("default") or next(iter(score["sections"]))
    plan = sorted(plan or [{"t": 0.0, "kind": default}], key=lambda s: s["t"])
    gate = np.ones(N, dtype=np.float32)
    for i, s in enumerate(plan):
        en = plan[i + 1]["t"] if i + 1 < len(plan) else total
        if en <= s["t"]:
            continue
        kind = alias.get(s["kind"], s["kind"])
        if kind == "stop":
            gate[int(s["t"] * SR): min(N, int(en * SR))] = 0.04
            continue
        sec = S.get(kind) or S[default]
        dur = en - s["t"]
        x = render_section(sec, dur, seed + i * 7)
        if sec.get("tape"):
            x = _tape(x, rng)
            x = x * (0.1 / (float(np.sqrt(np.mean(x[:, : int(min(x.shape[1], 30 * SR))] ** 2))) + 1e-9))
        x = x * float(sec.get("gain", 1.0))
        m = min(x.shape[1], int((dur + 1.2) * SR))
        x = x[:, :m]
        tt = np.arange(m) / SR
        env = np.minimum(1, tt / 0.25) * np.clip((dur + 1.2 - tt) / 1.2, 0, 1)
        a = int(s["t"] * SR)
        b = min(N, a + m)
        bed[:, a:b] += (x[:, : b - a] * env[None, : b - a]).astype(np.float32)
    gsm = uniform_filter1d(gate, int(0.25 * SR))
    tt = np.arange(N, dtype=np.float32) / SR
    gsm *= np.minimum(1, tt / 1.0) * np.clip((total - tt) / 3.0, 0, 1)
    return (bed * gsm[None, :]).astype(np.float32), fx, amb
