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

구간에 "studio" 표가 있으면 (2026-12-24, housing 편부터) 정해진 무늬 대신 음 하나하나를 적고, 악기마다 따로 연주해 섞음(render_studio):
        "night": {"bpm": 107, "swing": 0, "gain": 1.0, "prog": [[…]],                  # prog 는 화음 이름표 (연주는 parts 가 함)
                  "parts": {"lead": {"inst": "vibes", "notes": [[박, 음, 길이, 세기], …], "bus": "bell", "db": -9, "pan": 58}},   # db = 구간 안에서 그 악기의 크기
                  "studio": {"bars": 16, "loop": [13, 16], "hits": [[박, 북 이름, 세기], …], "kick_db": -9, "top_db": -11, …}}
  bus(다루는 법) = STUDIO_BUS · 북 이름 = STUDIO_KIT(TR-808 소리) + kick(합성)·lub·dub(심장).
  studio 칸: lead 첫 박까지의 초 · glide 저음이 미끄러지는 초 · boom [[박, 세기]] 정적 뒤 '쿵' · open=True 영상 맨 앞 구간(엔진의 1초 페이드를 되돌림) ·
             cut 초(구간 끝보다 이만큼 먼저 소리를 끊음 — 다음이 정적일 때) · loop [a, b] 구간이 악보보다 길면 되풀이할 마디.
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
    if sec.get("studio"):
        return render_studio(sec, dur, seed)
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


# ============================================================ studio: 악기마다 따로 연주해 섞기 (2026-12-24, housing 편)
STUDIO_VERSION = 1                                                 # 연주·섞기를 고치면 올림 (캐시 무효)
STUDIO_KIT = {"clap": 39, "rim": 37, "hat": 42, "ohat": 46, "shaker": 70, "conga": 63, "congalo": 64}        # GM 드럼 묶음 25 (TR-808)
_TOPS = {"clap": -2.0, "rim": 0.0, "hat": 0.0, "ohat": -3.0, "shaker": 0.0, "conga": 0.0, "congalo": 0.0}
STUDIO_BUS = {
    "bell": "종소리 선율 — 420Hz 아래를 덜고 점8분 에코가 좌우로 튐",
    "glint": "짧게 반짝이는 소리 — bell 보다 에코가 작음",
    "keys": "건반·뜯는 소리 — 500~2400Hz 를 덜어 목소리 자리를 비움, 킥에 눌림",
    "pad": "길게 까는 소리 — 420Hz 아래와 3.4kHz 위만 남김, 킥에 눌림",
    "bow": "활로 긋는 낮은 줄 — 살짝 어긋난 두 대, 천천히 부풀고 2kHz 위를 덜어 냄",
    "air": "900Hz 위의 옅은 공기",
    "bass": "합성 저음 — 둥근 사인", "pluck": "합성 저음 — 짧게", "glide": "합성 저음 — 음 사이를 미끄러짐", "low": "합성 저음 한 줄 — 길게 부풀며 미끄러짐",
}
_LOW = ("bass", "pluck", "glide", "low")


def check_studio(sec: dict) -> None:
    """studio 구간의 오류를 연주 전에 (없는 악기·bus·북 이름·화음, 악보 밖 음)."""
    P, parts = sec["studio"], sec.get("parts") or {}
    end = float(P.get("bars", 0)) * 4
    assert end > 0, "studio 에 bars(마디 수)가 있어야 함"
    for c in (c for ph in sec["prog"] for c in ph):
        chord(c)
    if P.get("loop"):
        a, z = P["loop"]
        assert 0 <= a < z <= P["bars"], f"loop {P['loop']} 이 악보({P['bars']}마디) 밖"
    for k in ("kick_db", "top_db"):
        assert isinstance(P.get(k), (int, float)), f"studio 에 {k} 가 있어야 함"
    for name, p in parts.items():
        assert p.get("inst") in INSTR, f"악기 '{p.get('inst')}' 없음 (있는 것: {', '.join(INSTR)})"
        assert p.get("bus") in STUDIO_BUS, f"'{name}' 의 bus '{p.get('bus')}' 없음 (있는 것: {', '.join(STUDIO_BUS)})"
        for e in p.get("notes") or []:
            assert len(e) == 4 and 0 <= e[0] < end and e[2] > 0 and 0 < e[3] < 128, f"'{name}' 의 음 {e} — [박, 음, 길이, 세기 1~127], 박은 0~{end:g}"
            assert 20 <= note(e[1]) <= 115, f"'{name}' 의 음 {e} 이 너무 낮거나 높음"
    for h in P.get("hits") or []:
        assert h[1] in STUDIO_KIT or h[1] in ("kick", "lub", "dub"), f"북 '{h[1]}' 없음 (있는 것: kick, lub, dub, {', '.join(STUDIO_KIT)})"
        assert 0 <= h[0] < end, f"북 {h} 이 악보({P['bars']}마디) 밖"


def untangle(notes: list, gap: float = 0.012) -> list:
    """[(시작 초, 끝 초, 음, 세기)] — 같은 음이 겹치면 앞 음을 다음 음 바로 앞에서 끊음.
    MIDI 는 '그 음을 끄라'만 알아서, 겹친 채 두면 앞 음의 끄기가 새로 켠 음까지 끔 (housing 1차: 깔림이 1.6~3.8초씩 꺼지던 까닭)."""
    out, nxt = [], {}
    for a, z, m, v in sorted(notes, key=lambda e: (e[0], e[2]), reverse=True):
        if m in nxt:
            if nxt[m] - a < 2 * gap:                               # 같은 순간에 두 번 = 하나로
                continue
            z = min(z, nxt[m] - gap)
        nxt[m] = a
        out.append((a, z, m, v))
    return out[::-1]


def _hz(m) -> float:
    return 440.0 * 2 ** ((m - 69) / 12)


def render_studio(sec: dict, dur: float, seed: int, probe: dict | None = None):
    """'studio' 표가 있는 구간 → (2, n) float32. 악기 = 사운드폰트를 악기마다 따로 연주, 저음·킥·심장 = 둥근 사인 합성.
    악기마다 크기(db)를 재서 맞추고, bus 대로 다듬고, 목소리 자리를 조금 비운 뒤 -19 LUFS 로.
    probe = {} 를 주면 악기별 소리(다듬은 뒤, 마지막 크기까지)를 담아 줌 — 어느 악기가 목소리를 덮는지 잴 때 (기억해 둔 것을 쓰지 않음)."""
    import subprocess
    import zlib
    from concurrent.futures import ThreadPoolExecutor

    import mido
    import numpy as np
    import pyloudnorm as pyln
    from scipy.io import wavfile
    from scipy.ndimage import uniform_filter1d
    from scipy.signal import butter, lfilter, sosfilt, sosfiltfilt

    from .vkmusic import _read, soundfont
    key = hashlib.sha1(json.dumps([STUDIO_VERSION, sec, round(dur, 3), seed, str(soundfont())], sort_keys=True, ensure_ascii=False).encode()).hexdigest()[:16]
    CACHE.mkdir(parents=True, exist_ok=True)
    wav = CACHE / f"studio_{key}.wav"
    if wav.exists() and probe is None:
        return _read(wav)
    P, rng = sec["studio"], np.random.default_rng(seed)
    bpm, swing, lead = float(sec["bpm"]), float(sec.get("swing", 0)), float(P.get("lead", 0.26))
    beat, T = 60 / bpm, dur + 1.3
    N = int(T * SR)
    f = lambda kind, hz, order=2: butter(order, hz, kind, fs=SR, output="sos")   # noqa: E731

    def when(b):                                                   # 박 → 초 (흔들림: 16분 뒷박을 늦춤)
        return lead + (b + (swing * 0.25 if abs((b * 4) % 2 - 1) < 1e-6 else 0.0)) * beat

    def spread(ev):                                                # 구간이 악보보다 길면 loop 마디를 되풀이
        end, out = P["bars"] * 4, list(ev)
        if P.get("loop"):
            a, z = (x * 4 for x in P["loop"])
            k = 0
            while when(end + k * (z - a)) < T:
                out += [(e[0] - a + end + k * (z - a), *e[1:]) for e in ev if a <= e[0] < z]
                k += 1
        return [e for e in out if when(e[0]) < dur - 0.05]         # 꼬리(다음 구간과 겹치는 1.2초)에는 새 소리를 시작하지 않음

    def play(name, notes, prog, pan=64, ch=0, reverb=(0.6, 0.35), cents=0.0, late=0.0):   # 악기 하나를 사운드폰트로
        rng = np.random.default_rng([seed, zlib.crc32(name.encode())])   # 사람 손의 흔들림: 악기마다 따로 → 한 악기를 고쳐도 다른 악기는 그대로
        sec_ = []
        for b, m, d, v in notes:
            t0 = max(0.0, when(b) + late + (0.0 if ch == 9 else float(rng.normal(0, 0.004))))
            sec_.append((t0, t0 + max(0.05, d * beat), m, int(np.clip(v + rng.integers(-4, 5), 8, 124))))
        ev = []
        for t0, t1, m, v in untangle(sec_):
            ev += [(int(t0 * 1000), 1, m, v), (max(int(t0 * 1000) + 1, int(t1 * 1000)), 0, m, 0)]
        mid = mido.MidiFile(ticks_per_beat=500)                    # 한 박 0.5초 = 500틱 → 1틱 1ms
        tr = mido.MidiTrack()
        mid.tracks.append(tr)
        tr += [mido.MetaMessage("set_tempo", tempo=500000, time=0), mido.Message("program_change", channel=ch, program=prog, time=0),
               mido.Message("control_change", channel=ch, control=10, value=pan, time=0), mido.Message("pitchwheel", channel=ch, pitch=int(cents / 200 * 8191), time=0)]
        last = 0
        for t, on, m, v in sorted(ev, key=lambda e: (e[0], e[1])):
            tr.append(mido.Message("note_on" if on else "note_off", channel=ch, note=m, velocity=v, time=t - last))
            last = t
        with tempfile.TemporaryDirectory() as td:
            mid.save(str(Path(td) / "s.mid"))
            subprocess.run(["fluidsynth", "-ni", "-q", "-g", "0.5", "-r", str(SR), "-O", "float", "-T", "wav", "-F", str(Path(td) / "s.wav"),
                            "-o", f"synth.reverb.room-size={reverb[0]}", "-o", f"synth.reverb.level={reverb[1]}", "-o", "synth.chorus.active=0", "-o", "synth.dynamic-sample-loading=1",
                            str(soundfont()), str(Path(td) / "s.mid")], check=True, capture_output=True)
            x = _read(Path(td) / "s.wav")
        out = np.zeros((2, N), np.float32)
        m = min(N, x.shape[1])
        out[:, :m] = x[:, :m]
        return out

    def level(x, db):                                              # 소리가 있는 50ms 칸의 위쪽 30% 를 기준 크기로
        e = np.sqrt(np.maximum(uniform_filter1d(np.mean(np.atleast_2d(x) ** 2, axis=0), int(0.05 * SR))[:: int(0.02 * SR)], 0))
        top = np.sort(e[e > e.max() * 0.03])[::-1] if e.max() > 0 else e
        ref = float(np.sqrt(np.mean(top[: max(1, int(len(top) * 0.3))] ** 2))) + 1e-9
        return x * (0.1 * 10 ** (db / 20) / ref)

    def duck(times, depth, rel=0.13):                              # 킥이 칠 때 눌렸다가 돌아옴
        g = np.ones(N, np.float32)
        for t0, v in times:
            a = int(t0 * SR)
            m = min(N - a, int(0.6 * SR))
            if m > 0:
                g[a:a + m] = np.minimum(g[a:a + m], 1 - depth * (v / 92) * np.exp(-np.arange(m) / SR / rel))
        return uniform_filter1d(g, int(0.006 * SR))

    def mono(notes, glide, atk, rel, harm, bite):                  # 둥근 저음: 사인 + 옅은 배음, 음 사이를 미끄러짐
        ev = sorted(notes)
        fr, am, br = np.zeros(N), np.zeros(N), np.zeros(N)
        fr[:] = _hz(ev[0][1])
        for b, m, d, v in ev:
            a, z = int(when(b) * SR), min(N, int((when(b) + d * beat) * SR))
            if a >= N:
                continue
            fr[a:] = _hz(m)
            k = np.arange(z - a) / SR
            am[a:z] = (v / 100) ** 1.3 * (0.82 + 0.18 * np.exp(-k / 0.18))
            if atk > 0.05:                                         # 저음 한 줄: 음마다 부풀었다 가라앉음
                am[a:z] *= 0.72 + 0.28 * np.sin(np.pi * np.clip(k / (d * beat), 0, 1))
            br[a:z] = np.exp(-k / bite)
        w = int(max(0.004, glide) * SR)
        fr = np.exp(uniform_filter1d(np.log(fr), w, origin=-(w // 2) if w > 2 else 0))
        up, dn = np.exp(-1 / (atk * SR)), np.exp(-1 / (rel * SR))
        e_up, e_dn = lfilter([1 - up], [1, -up], am), lfilter([1 - dn], [1, -dn], am)
        am = np.where(am > 0, e_up, np.minimum(e_dn, e_up + e_dn))
        am = sosfiltfilt(f("low", 60, 1), am).clip(0)
        br = sosfiltfilt(f("low", 60, 1), br).clip(0)
        ph = 2 * np.pi * np.cumsum(fr) / SR
        x = np.sin(ph) + sum(h * (0.45 + 0.55 * br) * np.sin(k * ph) for k, h in harm)
        return np.tanh(x * am * 1.1)

    def thump(ev, f0, f1, drop, dec, click, skin=0.0):             # 부드러운 킥 / 심장. skin = 폰에서도 들리는 짧은 가죽 소리(330·470Hz)
        out = np.zeros(N)
        for t0, v in ev:
            a = int(t0 * SR)
            k = np.arange(int(0.55 * SR)) / SR
            ph = 2 * np.pi * np.cumsum(f1 + (f0 - f1) * np.exp(-k / drop)) / SR
            s = np.sin(ph) * np.exp(-k / dec) * np.minimum(1, k / 0.002) + 0.16 * np.sin(2 * ph) * np.exp(-k / (dec * 0.5))
            if skin:
                s += skin * np.minimum(1, k / 0.004) * (np.sin(2 * np.pi * 330 * k) * np.exp(-k / 0.045) + 0.6 * np.sin(2 * np.pi * 470 * k + 0.7) * np.exp(-k / 0.03))
            if click:
                s[: int(0.02 * SR)] += click * sosfilt(f("low", 2600), rng.standard_normal(int(0.02 * SR))) * np.exp(-k[: int(0.02 * SR)] / 0.004)
            m = min(N - a, len(s))
            if m > 0:
                out[a:a + m] += s[:m] * (v / 92) ** 1.2 * np.clip((0.55 - k[:m]) / 0.05, 0, 1)
        return out

    hits = spread([(float(b), k, int(v)) for b, k, v in P.get("hits") or []])
    evs = {name: spread([(float(b), note(m), float(d), int(v)) for b, m, d, v in p.get("notes") or []]) for name, p in sec["parts"].items()}
    jobs: dict = {}                                                # 사운드폰트 연주는 악기마다 2초쯤 걸림 → 한꺼번에
    for name, p in sec["parts"].items():
        if evs[name] and p["bus"] not in _LOW:
            prog, pan = INSTR[p["inst"]], int(p.get("pan", 64))
            if p["bus"] == "bow":                                  # 두 대가 조금 어긋나게 (독주 샘플 하나의 '기계 티'를 줄임)
                jobs[name] = (name, evs[name], prog, pan - 26, 0, (0.85, 0.6), -6)
                jobs[name + "+"] = (name + "+", evs[name], prog, pan + 26, 0, (0.85, 0.6), 7, 0.035)
            else:
                jobs[name] = (name, evs[name], prog, pan, 0, (0.78, 0.5) if p["bus"] == "bell" else (0.6, 0.3))
    for nm in STUDIO_KIT:                                          # 북도 악기별로 따로 (크기를 맞추려고)
        one = [(b, STUDIO_KIT[k], 0.2, v) for b, k, v in hits if k == nm]
        if one:
            jobs["북:" + nm] = ("북:" + nm, one, 25, 64, 9, (0.35, 0.18))
    with ThreadPoolExecutor(4) as pool:
        stem = dict(zip(jobs, pool.map(lambda a: play(*a), jobs.values())))
    kicks = [(when(b), v) for b, k, v in hits if k == "kick"]
    lub, dub = ([(when(b), v) for b, k, v in hits if k == nm] for nm in ("lub", "dub"))
    mix = np.zeros((2, N))

    def add(name, x):
        nonlocal mix
        mix += x
        if probe is not None:
            probe[name] = probe.get(name, 0) + np.broadcast_to(x, (2, N))
    for name, p in sec["parts"].items():
        ev = evs[name]
        if not ev:
            continue
        bus, db = p["bus"], float(p.get("db", -12))
        if bus in _LOW:
            cfg = {"bass": (0.03, 0.007, 0.05, ((2, 0.55), (3, 0.24), (4, 0.09)), 0.22), "pluck": (0.012, 0.004, 0.035, ((2, 0.6), (3, 0.32), (4, 0.15), (5, 0.06)), 0.09),
                   "glide": (P.get("glide", 0.07), 0.01, 0.07, ((2, 0.6), (3, 0.26), (4, 0.1)), 0.3), "low": (P.get("glide", 0.5), 0.09, 0.35, ((2, 0.75), (3, 0.45), (4, 0.2), (5, 0.1)), 2.5)}[bus]
            x = level(sosfilt(f("low", 340 if bus == "low" else 620), mono(ev, *cfg)), db) * duck(kicks, 0.55)
            add(name, x[None])
            continue
        x = stem[name]
        if bus == "bow":
            x = x + stem[name + "+"]
            g = np.zeros(N)
            for b, _, d, _ in ev:                                  # 음마다 0.35초에 걸쳐 부풂
                a, z = int(when(b) * SR), min(N, int((when(b) + d * beat + 0.8) * SR))
                if a < N:
                    g[a:z] = np.maximum(g[a:z] * 0.6, np.clip(0.25 + 0.75 * np.arange(z - a) / SR / 0.35, 0, 1))
            x = sosfilt(f("low", 2000, 1), sosfilt(f("high", 120), x * uniform_filter1d(g, int(0.05 * SR))))
            add(name, level(x - 0.4 * sosfiltfilt(f("band", (1000, 2600), 1), x), db))
            continue
        if bus in ("bell", "glint"):
            x = level(sosfilt(f("high", 420), x), db)
            d8, wet = int(0.75 * beat * SR), 0.36 if bus == "bell" else 0.22   # 점8분 에코가 좌우로 튐
            tap, cur = np.zeros_like(x), x.mean(axis=0)
            for k in range(1, 5):
                cur = sosfilt(f("low", 5200 - 700 * k), cur) * (0.62 if k > 1 else 1.0)
                if d8 * k < N:
                    side = (0.95, 0.35) if k % 2 else (0.35, 0.95)
                    for c in range(2):
                        tap[c, d8 * k:] += cur[: N - d8 * k] * side[c]
            x = x + tap * wet
        elif bus == "keys":
            x = sosfilt(f("high", 150), x)
            x = level(x - 0.45 * sosfiltfilt(f("band", (500, 2400), 1), x), db) * duck(kicks, 0.35)
        elif bus == "pad":                                         # 목소리 자리를 비움: 아래(~420Hz)와 위(3.4kHz~)만 남김
            x = sosfilt(f("low", 420), x) + 0.5 * sosfilt(f("high", 3400), x)
            x = level(sosfilt(f("high", 110), x), db) * duck(kicks, 0.6, 0.17)
        elif bus == "air":
            x = level(sosfilt(f("high", 900), x), db)
        add(name, x)
    if kicks:
        add("kick", level(thump(kicks, 118, 47, 0.026, 0.15, 0.10), P["kick_db"])[None])
    if lub:                                                        # 심장: 더 낮고 느리게
        x = thump(lub, 82, 43, 0.05, 0.17, 0.03, P.get("skin", 0.0)) + thump(dub, 96, 52, 0.04, 0.12, 0.02, 0.7 * P.get("skin", 0.0))
        add("heart", level(sosfilt(f("low", 700 if P.get("skin") else 420), x), P["kick_db"])[None])
    for b, v in P.get("boom") or []:                               # 정적 뒤 첫 박: 길게 내려앉는 '쿵'
        a, k = int(when(b) * SR), np.arange(int(3.2 * SR)) / SR
        s = np.sin(2 * np.pi * np.cumsum(36 + 46 * np.exp(-k / 0.09)) / SR) * np.exp(-k / 0.75)
        s += 0.35 * np.sin(2 * np.pi * np.cumsum(87 + 40 * np.exp(-k / 0.07)) / SR) * np.exp(-k / 0.5)
        s *= np.minimum(1, k / 0.003) * np.clip((3.2 - k) / 0.6, 0, 1) * 0.42 * v / 100
        body = sum(g * np.sin(2 * np.pi * np.cumsum(hz * (1 + 0.12 * np.exp(-k / 0.02))) / SR + i) * np.exp(-k / t)       # 큰 북 가죽·닫히는 문의 몸통 (210~760Hz, 0.2초 안에 사라짐)
                   for i, (hz, g, t) in enumerate(((214, 1.0, 0.08), (331, 0.9, 0.066), (472, 0.75, 0.052), (618, 0.5, 0.04), (762, 0.35, 0.03))))
        nz = sosfilt(f("band", (240, 1100)), rng.standard_normal(len(k))) * np.exp(-k / 0.028)
        body = (body + nz * (1.1 / (np.abs(nz).max() + 1e-9))) * np.minimum(1, k / 0.002) * np.clip((0.24 - k) / 0.06, 0, 1)
        s += float(P.get("body", 0.0)) * v / 100 * body
        x = np.zeros(N)
        x[a:a + len(s)] = s[: max(0, N - a)]
        add("boom", x[None])
    for nm in STUDIO_KIT:
        if "북:" + nm not in stem:
            continue
        d = stem["북:" + nm]
        if nm in ("shaker", "hat"):
            d = sosfilt(f("high", 4200 if nm == "shaker" else 5000), d)
            d = np.stack([d[0] * (0.85 if nm == "hat" else 1.1), d[1] * (1.1 if nm == "hat" else 0.85)])
        elif nm == "ohat":
            d = sosfilt(f("high", 4500), d)
        elif nm == "clap":
            d = sosfilt(f("high", 900), d)
        add("북:" + nm, level(d, P["top_db"] + _TOPS[nm]) * np.mean([v for _, k, v in hits if k == nm]) / 60)    # 세기 평균을 크기에 남김 (level 이 지우지 않게)
    mix = sosfilt(f("high", 28), mix)
    mix = mix - 0.18 * sosfiltfilt(f("band", (550, 2600), 1), mix)  # 마지막으로 목소리 자리를 조금 더
    t = np.arange(N) / SR
    if P.get("open"):                                              # 엔진이 영상 첫 1초를 서서히 올림 → 첫 소리가 묻히지 않게 미리 키움
        mix = mix * (1 / np.clip(t, 0.33, 1.0))
    if P.get("cut") is not None:                                   # 정적 앞: 다음 구간으로 꼬리를 넘기지 않음
        mix = mix * np.clip((dur - float(P["cut"]) - t) / 0.7, 0, 1)
    L = pyln.Meter(SR).integrated_loudness(mix[:, int(lead * SR): int(dur * SR)].T)
    g = min(10 ** ((-19.0 - L) / 20), 1.05 / (np.percentile(np.abs(mix), 99.98) + 1e-9))
    mix = mix * g
    if probe is not None:
        probe.update({k: (x * g).astype(np.float32) for k, x in probe.items()})
    a, pk = np.abs(mix), 0.8                                       # 봉우리만 부드럽게 (0.8 위)
    mix = np.where(a > pk, np.sign(mix) * (pk + (0.97 - pk) * np.tanh((a - pk) / (0.97 - pk))), mix).astype(np.float32)
    tmp = wav.with_suffix(f".{seed}.tmp.wav")
    wavfile.write(str(tmp), SR, mix.T)
    tmp.replace(wav)
    return mix


def check(score: dict) -> list[str]:
    """악보 오류를 미리 (없는 악기·무늬·화음 기호) — 연주 전에 문장으로."""
    errs = []
    for name, sec in (score.get("sections") or {}).items():
        try:
            assert sec.get("bpm") and sec.get("prog"), "bpm·prog 가 있어야 함"
            if sec.get("studio"):
                check_studio(sec)
            else:
                compose(sec, 4, 1)
        except AssertionError as e:
            errs.append(f"악보 구간 '{name}': {e}")
    for k, v in (score.get("alias") or {}).items():
        if v not in (score.get("sections") or {}) and v != "stop":
            errs.append(f"악보 alias '{k}' → 없는 구간 '{v}'")
    return errs


# ---- 장소 소리 가운데 sfxlib.AMB 표에 없던 이름 (2026-12-24: night·birds·room·river 가 조용히 소리 0 이던 것).
# 녹음(sfx_cc0/amb_<이름>_NN.ogg)이 있으면 그것, 없으면 합성. 크기는 모두 'street' 녹음과 비슷하게 맞춤 → 같은 세기 숫자면 비슷한 크기로 들림.
PLACES = {"citynight": "밤 찻길", "subway": "다리 위 전철의 덜컹임", "shovel": "눈 치우는 가래", "night": "조용한 밤 공기",      # 요즘 소리
          "riverside": "큰 강가의 물살과 강바람",                                                                                     # (한강 같은 넓은 강. 'river' 는 물방울 튀는 개울)
          "birds": "새소리", "room": "방 안 공기", "mine": "광산", "bells": "교회 종", "cheer": "환호", "fire": "모닥불", "press": "윤전기",   # docu.py 합성
          "river": "개울", "camp": "바람과 모닥불", "harbor": "잔물결과 나무 배", "server": "데이터센터"}                              # goldmusic.py 합성
PLACE_LU = -17.0                                                   # 맞추는 크기 (amb_street 두 녹음의 값: −17.9 · −16.3)


def _place_lu(x) -> float:
    """들리는 크기 어림 (dB): 150Hz 위, 0.4초 창마다 재서 조용한 창(가장 큰 창보다 25dB 아래)은 뺌 → 띄엄띄엄한 새소리·가래도 울릴 때 크기로."""
    import numpy as np

    from .bgm import _hp
    y, w = _hp(np.asarray(x, dtype=np.float64), 150), int(0.4 * SR)
    r = np.array([np.mean(y[i:i + w] ** 2) for i in range(0, max(1, len(y) - w + 1), w // 2)])
    return float(10 * np.log10(r[r >= r.max() * 10 ** -2.5].mean() + 1e-12))


def _car(rng, d: float):
    """차 한 대가 지나감 (d 초): 바퀴 소리가 다가왔다 멀어지고 엔진 음이 살짝 내려감."""
    import numpy as np

    from .bgm import _bp, _lp
    n = int(d * SR)
    t = np.arange(n) / SR
    u = (t - d * 0.45) / (d * 0.16)
    near = 1 / (1 + u * u)                                         # 가까울수록 크게
    tyre = _lp(_bp(rng.standard_normal(n), 250, 1500), 2600) * near ** 1.1 + _bp(rng.standard_normal(n), 1800, 5200) * near ** 2.4 * 0.35
    f = (58 + 34 * rng.random()) * (1 - 0.05 * np.tanh(u))
    engine = sum(np.sin(k * 2 * np.pi * np.cumsum(f) / SR + k) / k for k in (1, 2, 3, 4)) * near * 0.12
    return (tyre + engine) * np.sin(np.pi * np.clip(t / d, 0, 1)) ** 0.5


def place_sound(name: str, dur: float, rng):
    """장소 소리 합성 (모노, dur 초). 녹음이 없는 이름만 여기로 옴."""
    import numpy as np

    from . import docu, goldmusic
    from .bgm import _bp, _hp, _lp
    n = int(dur * SR)
    t = np.arange(n) / SR

    def put(x, sig, at):
        a = int(at * SR)
        k = min(len(sig), n - a)
        if a >= 0 and k > 0:
            x[a:a + k] += sig[:k]
    if name == "citynight":                                        # 밤 찻길: 멀리 깔린 도시 웅웅(갈색 잡음) + 지나가는 차 (2~4.5초마다)
        far = _hp(_lp(np.cumsum(rng.standard_normal(n)) * 0.02, 700), 45)
        x = far / (np.sqrt(np.mean(far ** 2)) + 1e-9) * 0.10 * (0.85 + 0.15 * np.sin(2 * np.pi * 0.07 * t + rng.random() * 6))
        at = -1.2 + rng.random()
        while at < dur:
            d = 2.6 + 1.8 * rng.random()
            c = _car(rng, d) * (0.45 + 0.55 * rng.random())
            put(x, c if at >= 0 else c[int(-at * SR):], max(0.0, at))
            at += 2.0 + 2.5 * rng.random()
        return x
    if name == "subway":                                           # 다리 위 전철: 낮은 우르릉 + 이음매 '덜컹덜컹'(바퀴 두 쌍씩, 0.86초마다) + 쇠 스치는 소리 조금
        x = _hp(_lp(rng.standard_normal(n), 210), 40) * 1.1 + _bp(rng.standard_normal(n), 300, 900) * 0.16
        x += _bp(rng.standard_normal(n), 1800, 3400) * 0.035 * (0.6 + 0.4 * np.sin(2 * np.pi * 0.31 * t))
        at = 0.1 * rng.random()
        while at < dur:
            for off, v in ((0.0, 1.0), (0.13, 0.8), (0.36, 0.55), (0.49, 0.45)):
                m = int(0.16 * SR)
                tt = np.arange(m) / SR
                k = (_lp(rng.standard_normal(m), 1100) * np.exp(-tt / 0.012) * 1.5 + np.sin(2 * np.pi * (74 + 8 * rng.random()) * tt) * np.exp(-tt / 0.045) * 0.9
                     + np.sin(2 * np.pi * 640 * tt) * np.exp(-tt / 0.02) * 0.14)
                put(x, k * v * (0.85 + 0.3 * rng.random()), at + off + 0.006 * rng.standard_normal())
            at += 0.86 + 0.02 * rng.standard_normal()
        return x
    if name == "riverside":                                        # 넓은 강가: 느리게 부푸는 강바람 + 불규칙하게 기슭에 닿는 낮은 물살 ('찰싹'이 아니라 '스르륵')
        slow = np.interp(t, np.arange(0, dur + 2.5, 2.5), 0.45 + 0.55 * rng.random(len(np.arange(0, dur + 2.5, 2.5))))
        x = _hp(_lp(rng.standard_normal(n), 380), 70) * 0.42 * slow
        x += _bp(rng.standard_normal(n), 260, 1500) * 0.045           # 물낯의 고른 바스락거림
        at = -0.6 * rng.random()
        while at < dur:
            m = int((1.1 + 1.2 * rng.random()) * SR)
            tt = np.arange(m) / m
            lap = _bp(rng.standard_normal(m), 240 + 120 * rng.random(), 1300 + 900 * rng.random()) * np.sin(np.pi * tt ** 0.55) ** 2.2
            put(x, (lap * (0.16 + 0.16 * rng.random()))[int(max(0.0, -at) * SR):], max(0.0, at))
            at += 0.7 + 1.3 * rng.random()
        return x
    if name == "shovel":                                           # 눈 치우는 가래: 1.6초마다 '스으윽' 밀고 '푹' 눈을 던짐
        x = _lp(rng.standard_normal(n), 500) * 0.012                 # 눈 온 날의 거의 없는 바깥 공기
        at = 0.12
        while at < dur:
            d = 0.72 + 0.16 * rng.random()
            m = int(d * SR)
            tt = np.arange(m) / SR
            push = np.sin(np.pi * np.clip(tt / d, 0, 1) ** 0.7) ** 1.3    # 천천히 들어가 끝에 힘이 빠짐
            grain = 0.55 + 0.45 * np.clip(np.interp(tt, np.arange(0, d + 0.03, 0.03), rng.standard_normal(len(np.arange(0, d + 0.03, 0.03)))), -1, 1.4)
            grit = (rng.random(m) < 0.006) * rng.standard_normal(m) * 3.2
            put(x, (_bp(rng.standard_normal(m), 500, 3800) * grain * 0.8 + _bp(rng.standard_normal(m), 2600, 7500) * 0.28 + _bp(grit, 1200, 6500) * 0.5) * push * (0.85 + 0.3 * rng.random()), at)
            m2 = int(0.3 * SR)
            t2 = np.arange(m2) / SR
            put(x, (_lp(rng.standard_normal(m2), 420) * 1.6 + _bp(rng.standard_normal(m2), 800, 3000) * 0.16) * np.minimum(1, t2 / 0.012) * np.exp(-t2 / 0.06) * 0.55, at + d + 0.2 + 0.05 * rng.random())
            at += 1.6 + 0.05 * rng.standard_normal()
        return x
    if name == "night":                                            # (녹음이 없을 때) 밤 공기 + 아주 멀리 풀벌레
        x = _hp(_lp(rng.standard_normal(n), 420), 60) * 0.5
        trill = np.sin(2 * np.pi * 4150 * t) * (np.sin(2 * np.pi * 19 * t) > 0.1) * np.clip(np.sin(2 * np.pi * t / 2.7) * 3, 0, 1)
        return x + _lp(trill, 5000) * 0.02
    if name in docu.AMB:
        return docu.AMB[name](rng, n, t)
    if name in goldmusic.SYNTH_AMB:
        return np.asarray(goldmusic.amb_sound(name, dur, rng), dtype=np.float64)
    raise KeyError(name)


def _places(N: int, events: list[dict], seed: int):
    """PLACES 의 장소 소리들 → (2, N)."""
    import numpy as np

    from .sfxlib import _place, load, names, render as render_fx, shape
    amb = np.zeros((2, N))
    rng = np.random.default_rng(seed * 7 + 5)
    for e in events:
        k, g, dur = e["type"], float(e.get("gain", 0.2)), float(e.get("dur", 6.0))
        ns = names(f"amb_{k}")
        if ns:
            i = (int(e["clip"]) - 1) % len(ns) if e.get("clip") else int(rng.integers(len(ns)))
            trim = 10 ** ((PLACE_LU - _place_lu(load(ns[i]))) / 20)
            render_fx(amb, [{**e, "type": "m_amb", "name": k, "clip": i + 1, "gain": g * trim}], seed=int(rng.integers(1 << 30)), amb=amb)
        else:
            sig = place_sound(k, dur + 0.5, rng)
            top = 10 ** ((PLACE_LU + 13) / 20)                       # 들리는 크기보다 13dB 넘게 튀는 봉우리는 둥글게 누름
            _place(amb, shape(top * np.tanh(sig * 10 ** ((PLACE_LU - _place_lu(sig)) / 20) / top), e), float(e["t"]), g, 0.0)
    return amb


def _fx(total: float, sfx_list, seed: int, palette: str):
    """효과음·장소 소리: CC0 녹음(sfxlib) 먼저, 녹음에 없는 이름은 장소 소리 표(PLACES) → 70년대 합성 소리(vkmusic)로. palette 'seventies' 면 70년대 소리 우선."""
    import numpy as np

    from . import vkmusic
    from .sfxlib import convert, render as render_fx
    N = int(total * SR)
    here = [e for e in sfx_list or [] if e["type"] in PLACES]
    sfx_list = [e for e in sfx_list or [] if e["type"] not in PLACES]
    if here:
        fx, amb = _fx(total, sfx_list, seed, palette)
        return fx, (amb + _places(N, here, seed)).astype(np.float32)
    if palette == "seventies":
        _, fx, amb = vkmusic.compose_seventies(total, [], sfx_list, seed=seed, music=False)
        return fx, amb
    mine, rest = convert(sfx_list)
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
