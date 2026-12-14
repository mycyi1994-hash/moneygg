"""경제 롱폼 4편 '월튼 가문' 전용 배경음악 (mood 'walton', 2026-12-14). 곡은 코드로 짓고(MIDI) 실제 악기 사운드폰트로 연주 (vkmusic 과 같은 연주 틀).

볼커 편(70년대 소울·펑크·디스코)·골드러시 편(포크·신스)과 겹치지 않게, 이 편은 '미국 시골 잡화점 → 한국 할인점 → 지금':
  store   1945~50 뉴포트 잡화점: 홍키통크 피아노 스트라이드 · 업라이트 베이스 · 클라리넷 주제 · 브러시 스윙
  lost    쫓겨남: 하모니카 · 나일론 기타 느린 분산화음 (북 없음)
  road    1950~87 소도시·트럭·위성: 컨트리 기차 리듬(붐칙) · 스틸 기타 스트럼 · 밴조 · 피들 주제
  seoul   1998~2006 한국 할인점: 90년대 전자 피아노 · 신스 패드 · 가벼운 드럼 머신 (매장 음악 같은)
  tense   2006 발표·철수: 낮은 피아노 맥박 · 피치카토 현 · 팀파니 (정점 앞)
  kitchen 1953 부엌 식탁: 나일론 기타 핑거피킹 · 첼레스타 · 옅은 현
  now     2026 한국 세법·숫자: 마림바 오스티나토 · 신스 베이스 · 깨끗한 킥
  answer  답: 피들 주제를 장조로 (기타 · 현) · outro · stop(정적)
효과음·장소 소리는 vkmusic 의 합성기와 CC0 녹음(sfxlib)을 그대로 씀. 반환 = (음악, 효과음, 장소 소리) 각 (2, N) float32.
"""

from __future__ import annotations

import hashlib
import json
import tempfile
from pathlib import Path

from .bgm import SR
from .vkmusic import _fluid, _read, _tape, soundfont

CACHE = Path(__file__).resolve().parents[2] / "output" / "cache" / "wtmus"
VERSION = 1

# 구간: (BPM, swing, 'x' 옛 테이프 질감 / 'n' 깨끗하게)
KINDS = {"store": (132, 0.16, "x"), "lost": (68, 0.0, "x"), "road": (118, 0.0, "x"), "seoul": (98, 0.0, "n"), "tense": (84, 0.0, "n"),
         "kitchen": (78, 0.08, "x"), "now": (104, 0.0, "n"), "answer": (90, 0.06, "x"), "outro": (80, 0.06, "x")}
ALIAS = {"setup": "store", "hook": "now", "build1": "road", "tension": "tense", "drop": "answer", "urgent": "tense", "grand": "answer"}
GAIN = {"store": 0.95, "lost": 1.1, "road": 0.95, "seoul": 1.0, "tense": 1.05, "kitchen": 1.05, "now": 1.0, "answer": 1.0, "outro": 0.85}

PROG = {   # (베이스 근음, 화음)
    "store": ([(43, (59, 62, 67)), (40, (59, 64, 67)), (45, (57, 60, 64, 67)), (38, (57, 60, 62, 66))],          # G Em Am7 D7
              [(43, (59, 62, 67)), (36, (60, 64, 67)), (38, (57, 60, 62, 66)), (43, (59, 62, 67))]),           # G C D7 G
    "lost": ([(45, (57, 60, 64)), (41, (57, 60, 65)), (36, (55, 60, 64)), (40, (56, 59, 64))],                    # Am F C E
             [(45, (57, 60, 64)), (38, (57, 62, 65)), (40, (56, 59, 64)), (45, (57, 60, 64))]),                   # Am Dm E Am
    "road": ([(40, (56, 59, 64)), (40, (56, 59, 64)), (45, (57, 61, 64)), (47, (59, 63, 66))],                    # E E A B
             [(40, (56, 59, 64)), (45, (57, 61, 64)), (47, (59, 63, 66)), (40, (56, 59, 64))]),
    "seoul": ([(41, (57, 60, 64, 65)), (43, (59, 62, 65, 67)), (40, (55, 59, 62, 64)), (45, (55, 60, 64, 67))],   # Fmaj7 G7sus Em7 Am7
              [(38, (57, 60, 62, 65)), (43, (59, 62, 65, 67)), (36, (55, 59, 62, 64)), (36, (55, 59, 62, 64))]),
    "tense": ([(38, (62, 65, 69)), (38, (62, 65, 68)), (34, (62, 65, 70)), (37, (61, 64, 67))],                   # Dm Ddim Bb C#dim
              [(38, (62, 65, 69)), (43, (62, 67, 70)), (33, (61, 64, 69)), (33, (61, 64, 69))]),
    "kitchen": ([(48, (64, 67, 72)), (45, (64, 69, 72)), (41, (65, 69, 72)), (43, (62, 67, 71))],                 # C Am F G
                [(48, (64, 67, 72)), (40, (64, 67, 71)), (41, (65, 69, 72)), (43, (62, 65, 71))]),                 # C Em F G7
    "now": ([(45, (64, 69, 72)), (41, (65, 69, 72)), (36, (64, 67, 72)), (43, (62, 67, 71))],                     # Am F C G
            [(45, (64, 69, 72)), (41, (65, 69, 72)), (43, (62, 67, 71)), (40, (64, 68, 71))]),                     # Am F G E
    "answer": ([(43, (59, 62, 67)), (47, (59, 62, 66)), (40, (59, 64, 67)), (36, (60, 64, 67))],                  # G Bm Em C
               [(43, (59, 62, 67)), (38, (57, 62, 66)), (36, (60, 64, 67)), (38, (57, 62, 66))]),
}
PROG["outro"] = PROG["answer"]
THEME = {
    "store": [(0, 74, 0.5), (0.5, 76, 0.5), (1, 79, 1), (2, 76, 0.5), (2.5, 74, 0.5), (3, 71, 1.5), (5, 74, 0.5), (5.5, 72, 0.5), (6, 71, 0.5), (6.5, 69, 0.5), (7, 67, 1)],
    "road": [(0, 71, 1), (1, 73, 0.5), (1.5, 76, 1.5), (3, 73, 1), (4, 71, 0.5), (4.5, 69, 0.5), (5, 68, 1), (6, 66, 1), (7, 64, 1)],
    "answer": [(0, 74, 1), (1, 76, 0.5), (1.5, 79, 1.5), (3, 76, 1), (4, 74, 0.5), (4.5, 71, 0.5), (5, 72, 1.5), (6.5, 71, 0.5), (7, 67, 1)],
    "lost": [(0, 69, 2), (2, 72, 1), (3, 71, 1), (4, 69, 1.5), (5.5, 68, 0.5), (6, 69, 2)],
}
THEME["outro"] = THEME["answer"]
INST = {   # 채널 → GM 악기 (0부터)
    "store": {0: 3, 1: 32, 4: 71},
    "lost": {0: 24, 4: 22},
    "road": {0: 25, 1: 32, 2: 105, 4: 110},
    "seoul": {0: 5, 1: 33, 6: 89},
    "tense": {0: 0, 1: 45, 3: 48, 5: 47},
    "kitchen": {0: 24, 2: 8, 3: 48},
    "now": {0: 12, 1: 38, 6: 92},
    "answer": {0: 25, 1: 32, 3: 48, 4: 110},
    "outro": {0: 25, 3: 48, 4: 110},
}
TH_CH = {"store": 4, "road": 4, "answer": 4, "outro": 4, "lost": 4}


def compose_section(kind: str, bars: int, seed: int) -> dict:
    import numpy as np
    rng = np.random.default_rng(seed)
    bpm, swing, _ = KINDS[kind]
    A, B = PROG[kind]
    T: dict = {}

    def n(ch, b, m, d, v):
        if b < 0:
            return
        sw = swing if abs((b * 2) % 2 - 1) < 1e-6 else 0.0           # 8분 뒤 박을 늦게 (스윙)
        T.setdefault(ch, []).append((b + sw * 0.5, int(m), max(0.05, d), int(np.clip(v + rng.integers(-6, 7), 8, 127))))

    for bar in range(bars):
        part = A if (bar // 4) % 2 == 0 else B
        root, ch = part[bar % 4]
        b0 = bar * 4
        intro = bar < 2
        fill = bar % 4 == 3
        if kind == "store":                                          # 스트라이드: 왼손 베이스-화음 번갈아 · 워킹 베이스 · 브러시
            for k in range(4):
                if k % 2 == 0:
                    n(0, b0 + k, root + (0 if k == 0 else 7), 0.45, 74)
                else:
                    for m in ch:
                        n(0, b0 + k, m, 0.35, 58)
            if not intro:
                walk = [0, 4, 7, 9] if bar % 2 == 0 else [0, 2, 4, 5]
                for k, iv in enumerate(walk):
                    n(1, b0 + k, root - 12 + 12 + iv, 0.9, 88)
                for k in range(4):
                    n(9, b0 + k, 38 if k % 2 else 36, 0.2, 40 if k % 2 else 54)
                    n(9, b0 + k + 0.5, 42, 0.1, 30)
                    n(9, b0 + k, 42, 0.1, 44)
            if bar % 2 == 1:                                         # 오른손 장식
                n(0, b0 + 3.5, ch[-1] + 12, 0.3, 56)
        elif kind == "lost":
            arp = [ch[0] - 12, ch[1], ch[2], ch[1]]
            for e in range(8):
                n(0, b0 + e / 2, arp[e % 4] + (12 if e >= 4 else 0), 1.4, 52 if e % 4 == 0 else 40)
            n(0, b0, root, 3.8, 50)
        elif kind == "road":                                         # 붐칙: 베이스 근음-5도 / 기타 스트럼 / 밴조 롤
            for k in range(4):
                if k % 2 == 0:
                    n(1, b0 + k, root + (0 if k == 0 else 7), 0.8, 92)
                for m in ch:
                    n(0, b0 + k + (0.5 if k % 2 else 0), m, 0.3, 60 if k % 2 else 50)
            if not intro:
                roll = [ch[0] + 12, ch[1] + 12, ch[2] + 12, ch[1] + 12]
                for s in range(8):
                    n(2, b0 + s / 2, roll[s % 4], 0.25, 50 if s % 3 == 0 else 38)
                for e in range(8):                                    # 기차 리듬 스네어 브러시
                    n(9, b0 + e / 2, 38, 0.1, 44 if e % 2 else 30)
                n(9, b0, 36, 0.2, 70)
                n(9, b0 + 2, 36, 0.2, 64)
                if fill:
                    n(9, b0 + 3.5, 49, 0.5, 60)
        elif kind == "seoul":                                        # 매장 음악: 전자 피아노 리듬 · 패드 · 드럼 머신
            for k, d in ((0, 0.9), (1.5, 0.4), (2.5, 0.9)):
                for m in ch:
                    n(0, b0 + k, m, d, 58 if k == 0 else 46)
            n(6, b0, ch[0], 4, 46)
            n(6, b0, ch[-1], 4, 40)
            if not intro:
                n(1, b0, root, 0.9, 86)
                n(1, b0 + 1.5, root, 0.4, 70)
                n(1, b0 + 2, root + 7, 0.9, 80)
                n(1, b0 + 3.5, root + 12, 0.4, 70)
                for e in range(8):
                    n(9, b0 + e / 2, 42, 0.1, 40 if e % 2 else 50)
                n(9, b0, 36, 0.2, 76)
                n(9, b0 + 2.5, 36, 0.2, 60)
                n(9, b0 + 1, 39, 0.2, 52)
                n(9, b0 + 3, 39, 0.2, 52)
        elif kind == "tense":                                        # 낮은 피아노 8분 맥박 · 피치카토 · 팀파니
            for e in range(8):
                n(0, b0 + e / 2, root + 12, 0.3, 70 if e % 4 == 0 else 52)
            if not intro:
                for e in (0, 1.5, 3):
                    n(1, b0 + e, ch[int(e) % 3], 0.3, 70)
                n(3, b0, ch[0], 4, 44)
                n(3, b0, ch[2], 4, 38)
                for e in range(4):
                    n(9, b0 + e, 42, 0.05, 30)
            if bar % 4 == 0:
                n(5, b0, root + 12, 1.5, 96)
        elif kind == "kitchen":                                      # 핑거피킹 (엄지 베이스 + 위 음)
            for e in range(8):
                n(0, b0 + e / 2, (root + 12) if e % 2 == 0 else ch[(e // 2) % 3], 0.9, 56 if e % 2 == 0 else 44)
            if bar % 2 == 0:
                n(2, b0 + 2, ch[-1] + 12, 1.5, 44)
                n(2, b0 + 3, ch[1] + 12, 1.0, 38)
            n(3, b0, ch[0], 4, 34)
        elif kind == "now":
            pat = [ch[0], ch[2], ch[1], ch[2], ch[0] + 12, ch[2], ch[1], ch[2]]
            for e in range(8):
                n(0, b0 + e / 2, pat[e], 0.3, 70 if e % 4 == 0 else 54)
            n(1, b0, root - 12 + 12, 3.8, 90)
            n(6, b0, ch[0], 4, 40)
            if not intro:
                n(9, b0, 36, 0.3, 92)
                n(9, b0 + 1.75, 36, 0.3, 70)
                n(9, b0 + 2, 36, 0.3, 84)
                n(9, b0 + 1, 39, 0.2, 56)
                n(9, b0 + 3, 39, 0.2, 56)
                for e in range(8):
                    n(9, b0 + e / 2, 42, 0.1, 30 if e % 2 else 40)
        else:                                                        # answer · outro: 기타 스트럼 + 현 + 피들 주제
            for k in range(4):
                for m in ch:
                    n(0, b0 + k + (0.5 if k % 2 else 0), m, 0.5, 54 if k == 0 else 44)
            if kind == "answer" and not intro:
                n(1, b0, root, 1.8, 86)
                n(1, b0 + 2, root + 7, 1.8, 78)
                n(9, b0, 36, 0.2, 60)
                n(9, b0 + 2, 36, 0.2, 54)
                for e in range(4):
                    n(9, b0 + e + 0.5, 38, 0.1, 30)
            n(3, b0, ch[0] + 12, 4, 40)
            n(3, b0, ch[-1] + 12, 4, 34)
        if kind in THEME and bar % 8 == 4 and bar + 2 <= bars - 1:
            for bb, m, d in THEME[kind]:
                n(TH_CH[kind], b0 + bb, m, d * 0.95, 80)
    return T


def _midi(T: dict, kind: str, bpm: float, path: Path) -> None:
    import mido
    mid = mido.MidiFile(ticks_per_beat=480)
    tempo = mido.bpm2tempo(bpm)
    for ch, notes in sorted(T.items()):
        tr = mido.MidiTrack()
        mid.tracks.append(tr)
        tr.append(mido.MetaMessage("set_tempo", tempo=tempo, time=0))
        if ch != 9:
            tr.append(mido.Message("program_change", channel=ch, program=INST[kind].get(ch, 0), time=0))
            tr.append(mido.Message("control_change", channel=ch, control=10, value=(64, 52, 80, 60, 72, 56, 64, 76)[ch % 8], time=0))
        ev = []
        for b, m, d, v in notes:
            ev.append((int(round(b * 480)), 1, m, v))
            ev.append((int(round((b + d) * 480)), 0, m, 0))
        ev.sort(key=lambda e: (e[0], e[1]))
        last = 0
        for t, on, m, v in ev:
            tr.append(mido.Message("note_on" if on else "note_off", channel=ch, note=m, velocity=v, time=max(0, t - last)))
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
            mid = Path(td) / "s.mid"
            _midi(compose_section(kind, bars, seed), kind, bpm, mid)
            _fluid(mid, Path(td) / "s.wav")
            Path(td, "s.wav").replace(wav)
    x = _read(wav)
    rms = float(np.sqrt(np.mean(x[:, : int(min(x.shape[1], 30 * SR))] ** 2)) + 1e-9)
    return x * (0.08 / rms)


def compose_walton(total: float, plan: list[dict] | None = None, sfx_list=(), seed: int = 45, music: bool = True):
    """효과음·장소 소리는 볼커 편 합성기를 그대로 쓰고(물건 소리), 음악 구간만 이 편 곡으로."""
    import numpy as np
    from scipy.ndimage import uniform_filter1d

    from . import vkmusic
    from .mystery import _sections
    mine = [e for e in sfx_list if str(e.get("type", "")).startswith("w_")]
    _, fx, amb = vkmusic.compose_seventies(total, plan=[], sfx_list=[e for e in sfx_list if e not in mine], seed=seed, music=False)
    N = fx.shape[1]
    for e in mine:                                                    # 이 편의 물건 소리 (트럭 경적·바코드 삑)
        x = _obj(e["type"])
        if x is None:
            continue
        a = int(float(e["t"]) * SR)
        b = min(N, a + x.size)
        if a < N:
            fx[:, a:b] += (x[: b - a] * float(e.get("gain", 0.5)))[None, :]
    if not music:
        return np.zeros((2, N), dtype=np.float32), fx, amb
    rng = np.random.default_rng(seed)
    secs = _sections(plan, total)
    bed = np.zeros((2, N), dtype=np.float32)
    gate = np.ones(N, dtype=np.float32)
    for i, s in enumerate(secs):
        kind = ALIAS.get(s["kind"], s["kind"])
        if kind == "stop":
            gate[int(s["t"] * SR): min(N, int(s["en"] * SR))] = 0.04
            continue
        if kind not in KINDS:
            continue
        dur = s["en"] - s["t"]
        x = render_section(kind, dur, seed + i * 7)
        if KINDS[kind][2] == "x":
            x = _tape(x, rng)
        x = x * (0.1 / (float(np.sqrt(np.mean(x[:, : int(min(x.shape[1], 30 * SR))] ** 2))) + 1e-9)) * GAIN.get(kind, 1.0)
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
    bed *= gsm[None, :]
    return bed.astype(np.float32), fx, amb


def _obj(kind: str):
    """물건 소리 합성: w_horn 트럭 공기 경적(두 음 화음, 0.9초) · w_beep 바코드 '삑'(0.11초)."""
    import numpy as np
    from scipy.signal import butter, lfilter
    if kind == "w_horn":
        n = int(0.9 * SR); tt = np.arange(n) / SR
        x = sum(np.sign(np.sin(2 * np.pi * f * tt + 0.3 * np.sin(2 * np.pi * 5 * tt))) for f in (233.1, 293.7, 349.2)) / 3
        b, a = butter(2, 2400 / (SR / 2)); x = lfilter(b, a, x)
        env = np.minimum(1, tt / 0.04) * np.clip((0.9 - tt) / 0.15, 0, 1)
        return (x * env * 0.32).astype(np.float32)
    if kind == "w_beep":
        n = int(0.11 * SR); tt = np.arange(n) / SR
        env = np.minimum(1, tt / 0.004) * np.clip((0.11 - tt) / 0.01, 0, 1)
        return (np.sin(2 * np.pi * 2730 * tt) * env * 0.28).astype(np.float32)
    return None
