"""경제 롱폼 5편 '정주영' 전용 배경음악 (mood 'jung', 2026-12-15). 곡은 코드로 짓고(MIDI) 실제 악기 사운드폰트로 연주 (vkmusic 과 같은 연주 틀).

앞선 편(버핏 지폐 판화 · 골드러시 포크·신스 · 볼커 70년대 소울 · 월튼 홍키통크·컨트리)과 겹치지 않게, 이 편은 '한국 5음계 → 건설 행진 → 조선소 쇳소리 → 사막 → 지금':
  field   1998 판문점·고향 통천: 단소(피리 소리) 5음계 주제 · 하프 · 낮은 현 지속음 (북 없음)
  rice    1930년대 서울 쌀가게: 가야금 닮은 뜯는 소리(코토) 5음계 굴림 · 장구 닮은 북(타이코·톰) 세마치 느낌
  march   1960~70 고속도로: 금관 행진 · 작은북 · 튜바 (건설 현장 아침)
  yard    1971~74 조선소(정점): 팀파니·저음 현 오스티나토 · 합창 · 쇳소리 금속 타악 (모루) — 점점 쌓임
  desert  1976 주베일: 시타르 닮은 뜯는 소리 · 틀북 · 프리지안 도미넌트 음계
  split   2000 다툼·쪼개짐: 현악 사중주 단조 · 드문드문 피아노
  now     2026 숫자: 크리스털 뜯는 소리 아르페지오 · 낮은 베이스 · 깨끗한 킥 (월튼 편 마림바와 다른 음색)
  answer  답: 단소 주제를 장조 5음계로 (현 · 하프) · outro · stop(정적)
효과음·장소 소리는 vkmusic 의 합성기와 CC0 녹음(sfxlib)을 그대로 씀. 반환 = (음악, 효과음, 장소 소리) 각 (2, N) float32.
"""

from __future__ import annotations

import hashlib
import json
import tempfile
from pathlib import Path

from .bgm import SR
from .vkmusic import _fluid, _read, _tape, soundfont

CACHE = Path(__file__).resolve().parents[2] / "output" / "cache" / "jymus"
VERSION = 1

KINDS = {"field": (66, 0.0, "x"), "rice": (96, 0.22, "x"), "march": (112, 0.0, "x"), "yard": (90, 0.0, "n"), "desert": (100, 0.0, "x"),
         "split": (70, 0.0, "n"), "now": (108, 0.0, "n"), "answer": (84, 0.0, "x"), "outro": (76, 0.0, "x")}
ALIAS = {"setup": "field", "hook": "now", "build1": "march", "tension": "split", "drop": "answer", "urgent": "yard", "grand": "answer",
         "store": "rice", "road": "march", "tense": "split", "lost": "field", "kitchen": "field", "seoul": "now"}
GAIN = {"field": 1.1, "rice": 0.95, "march": 0.9, "yard": 1.0, "desert": 0.95, "split": 1.05, "now": 1.0, "answer": 1.0, "outro": 0.85}

PROG = {   # (베이스 근음, 화음) — 5음계 위주
    "field": ([(38, (62, 69, 74)), (38, (62, 67, 72)), (36, (60, 67, 72)), (33, (57, 64, 69))],                # D5 Dsus C5 A5 (열린 5도)
              [(38, (62, 69, 74)), (43, (62, 67, 71)), (45, (57, 64, 69)), (38, (62, 69, 74))]),
    "rice": ([(45, (57, 64, 69)), (45, (57, 62, 69)), (43, (55, 62, 67)), (45, (57, 64, 69))],                 # A 5음계 (라 도 레 미 솔)
             [(40, (55, 59, 64)), (43, (55, 62, 67)), (38, (57, 62, 69)), (45, (57, 64, 69))]),
    "march": ([(34, (58, 62, 65)), (41, (57, 60, 65)), (39, (58, 63, 67)), (41, (57, 60, 63, 65))],            # B♭ F E♭ F7
              [(34, (58, 62, 65)), (39, (55, 58, 63)), (41, (57, 60, 65)), (34, (58, 62, 65))]),
    "yard": ([(38, (62, 65, 69)), (34, (62, 65, 70)), (36, (60, 64, 67)), (33, (61, 64, 69))],                 # Dm B♭ C A
             [(38, (62, 65, 69)), (41, (60, 65, 69)), (43, (62, 67, 70)), (33, (61, 64, 69))]),                 # Dm F Gm A
    "desert": ([(40, (56, 59, 64)), (41, (57, 60, 65)), (40, (56, 59, 64)), (38, (57, 62, 65))],               # E F E Dm (프리지안 도미넌트)
               [(40, (56, 59, 64)), (45, (57, 60, 64)), (41, (57, 60, 65)), (40, (56, 59, 64))]),
    "split": ([(40, (59, 64, 67)), (36, (60, 64, 67)), (45, (57, 60, 64)), (47, (59, 63, 66))],                # Em C Am B
              [(40, (59, 64, 67)), (43, (59, 62, 67)), (45, (57, 60, 64)), (47, (59, 63, 66))]),
    "now": ([(37, (61, 64, 68)), (33, (61, 64, 69)), (40, (59, 64, 68)), (42, (61, 66, 69))],                  # C#m A E F#m
            [(37, (61, 64, 68)), (33, (61, 64, 69)), (35, (59, 63, 66)), (40, (59, 64, 68))]),
    "answer": ([(38, (62, 66, 69)), (43, (62, 67, 71)), (35, (59, 62, 66)), (45, (57, 61, 64))],              # D G Bm A (장조 5음계)
               [(38, (62, 66, 69)), (47, (59, 62, 66)), (43, (62, 67, 71)), (45, (57, 61, 64, 67))]),
}
PROG["outro"] = PROG["answer"]
THEME = {   # 단소 주제 (D 5음계: 레 미 솔 라 도)
    "field": [(0, 74, 2), (2, 76, 1), (3, 79, 1), (4, 76, 1.5), (5.5, 74, 0.5), (6, 72, 1), (7, 69, 1)],
    "rice": [(0, 76, 0.75), (0.75, 79, 0.25), (1, 81, 1), (2, 79, 0.5), (2.5, 76, 0.5), (3, 74, 1), (4, 72, 0.75), (4.75, 74, 0.25), (5, 76, 2)],
    "march": [(0, 70, 0.5), (0.5, 74, 0.5), (1, 77, 1.5), (2.5, 75, 0.5), (3, 74, 1), (4, 72, 0.5), (4.5, 74, 0.5), (5, 77, 1), (6, 82, 2)],
    "answer": [(0, 74, 1.5), (1.5, 76, 0.5), (2, 78, 1), (3, 81, 1), (4, 78, 1.5), (5.5, 76, 0.5), (6, 74, 2)],
}
THEME["outro"] = THEME["answer"]
INST = {   # 채널 → GM 악기 (0부터)
    "field": {0: 46, 3: 48, 4: 77},                 # 하프 · 현 · 샤쿠하치(단소 소리)
    "rice": {0: 107, 1: 32, 4: 77},                 # 코토(가야금 소리) · 베이스 · 단소
    "march": {0: 61, 1: 58, 2: 56, 4: 56},          # 금관 합주 · 튜바 · 트럼펫
    "yard": {0: 48, 1: 43, 2: 52, 5: 47},           # 현 · 콘트라베이스 · 합창 · 팀파니
    "desert": {0: 104, 1: 32, 3: 48, 4: 71},        # 시타르 · 베이스 · 현 · 클라리넷
    "split": {0: 40, 1: 41, 2: 42, 3: 0},           # 바이올린 · 비올라 · 첼로 · 피아노
    "now": {0: 98, 1: 38, 6: 88},                   # 크리스털 · 신스 베이스 · 뉴에이지 패드
    "answer": {0: 46, 1: 32, 3: 48, 4: 77},
    "outro": {0: 46, 3: 48, 4: 77},
}
TH_CH = {"field": 4, "rice": 4, "march": 4, "answer": 4, "outro": 4}


def compose_section(kind: str, bars: int, seed: int) -> dict:
    import numpy as np
    rng = np.random.default_rng(seed)
    bpm, swing, _ = KINDS[kind]
    A, B = PROG[kind]
    T: dict = {}

    def n(ch, b, m, d, v):
        if b < 0:
            return
        sw = swing if abs((b * 2) % 2 - 1) < 1e-6 else 0.0
        T.setdefault(ch, []).append((b + sw * 0.5, int(m), max(0.05, d), int(np.clip(v + rng.integers(-6, 7), 8, 127))))

    for bar in range(bars):
        part = A if (bar // 4) % 2 == 0 else B
        root, ch = part[bar % 4]
        b0 = bar * 4
        intro = bar < 2
        fill = bar % 4 == 3
        if kind == "field":                                          # 하프 느린 분산화음 + 현 지속음, 북 없음
            arp = [ch[0] - 12, ch[0], ch[1], ch[2], ch[1], ch[0]]
            for e, m in enumerate(arp):
                n(0, b0 + e * 0.66, m, 2.0, 50 if e == 0 else 38)
            n(3, b0, root, 4, 42)
            n(3, b0, root + 7, 4, 34)
        elif kind == "rice":                                         # 코토 굴림(세마치: 3+3+2) · 장구 닮은 덩·기덕
            for k, d in ((0, 1.5), (1.5, 1.5), (3, 1.0)):
                n(0, b0 + k, ch[0] + 12, d * 0.8, 66)
                n(0, b0 + k + 0.5, ch[2], 0.4, 50)
                n(0, b0 + k + 1.0, ch[1] + 12, 0.4, 44)
            if not intro:
                n(1, b0, root, 1.4, 84)
                n(1, b0 + 1.5, root + 7, 1.4, 74)
                n(1, b0 + 3, root + 12, 0.9, 70)
                n(9, b0, 50, 0.2, 82)           # 높은 톰 = 덩
                n(9, b0 + 1.5, 47, 0.2, 64)
                n(9, b0 + 2, 37, 0.1, 48)       # 사이드스틱 = 기덕
                n(9, b0 + 3, 50, 0.2, 70)
                n(9, b0 + 3.5, 37, 0.1, 44)
                if fill:
                    for e in range(4):
                        n(9, b0 + 3 + e / 4, 45, 0.1, 50 + e * 6)
        elif kind == "march":                                        # 금관 화음 붙임 · 튜바 근음-5도 · 행진 작은북
            for k in range(4):
                n(1, b0 + k, root + (0 if k % 2 == 0 else 7), 0.6, 90)
                if k % 2 == 1:
                    for m in ch:
                        n(0, b0 + k, m, 0.5, 58)
            if not intro:
                for e in range(8):
                    n(9, b0 + e / 2, 38, 0.1, 62 if e % 2 == 0 else 40)
                n(9, b0 + 3.75, 38, 0.1, 54)
                n(9, b0, 36, 0.2, 76)
                n(9, b0 + 2, 36, 0.2, 70)
                if fill:
                    n(9, b0 + 3.5, 49, 0.5, 66)
        elif kind == "yard":                                         # 현 16분 오스티나토 · 모루(카우벨·트라이앵글 닮은 쇳소리) · 팀파니 · 합창
            for e in range(16):
                n(0, b0 + e / 4, (ch[0] if e % 4 < 2 else ch[1]) - 12, 0.22, 72 if e % 4 == 0 else 54)
            n(1, b0, root - 12 + 12, 4, 88)
            if not intro:
                n(9, b0, 81, 0.3, 70)           # 트라이앵글 열림 = 쇳소리
                n(9, b0 + 1.5, 56, 0.2, 58)     # 카우벨 = 망치
                n(9, b0 + 3, 56, 0.2, 52)
                n(5, b0, root + 12, 1.2, 96)
                n(5, b0 + 2.5, root + 12, 0.6, 76)
                if bar % 4 >= 2:
                    n(2, b0, ch[0] + 12, 4, 54)
                    n(2, b0, ch[2] + 12, 4, 48)
                if fill:
                    for e in range(4):
                        n(5, b0 + 3 + e / 4, root + 12, 0.2, 70 + e * 8)
        elif kind == "desert":                                       # 시타르 장식음 · 틀북(둠·텍) · 현 지속음
            sc = [64, 65, 68, 69, 71, 72, 74, 76]
            for e in range(8):
                n(0, b0 + e / 2, sc[(bar * 3 + e * 2) % 8] - 12 + (12 if e in (3, 6) else 0), 0.45, 62 if e % 4 == 0 else 46)
            n(3, b0, ch[0], 4, 38)
            if not intro:
                n(1, b0, root, 1.4, 84)
                n(1, b0 + 2, root, 1.4, 72)
                n(9, b0, 41, 0.2, 80)           # 낮은 톰 = 둠
                n(9, b0 + 1.5, 41, 0.2, 62)
                n(9, b0 + 1, 37, 0.1, 54)       # 텍
                n(9, b0 + 3, 37, 0.1, 54)
                n(9, b0 + 3.5, 37, 0.1, 40)
        elif kind == "split":                                        # 현악 사중주 긴 화음 · 첼로 하강 · 드문 피아노
            n(0, b0, ch[2] + 12, 3.8, 50)
            n(1, b0, ch[1], 3.8, 46)
            n(2, b0, root + 12, 1.9, 56)
            n(2, b0 + 2, root + 10, 1.9, 50)
            if bar % 2 == 1:
                n(3, b0 + 1, ch[0] + 12, 1.5, 46)
                n(3, b0 + 2.5, ch[2] + 12, 1.0, 40)
        elif kind == "now":                                          # 크리스털 16분 아르페지오 · 신스 베이스 · 깨끗한 킥
            pat = [ch[0] + 12, ch[1] + 12, ch[2] + 12, ch[1] + 12]
            for e in range(16):
                n(0, b0 + e / 4, pat[e % 4] + (12 if e % 8 == 6 else 0), 0.2, 58 if e % 4 == 0 else 42)
            n(6, b0, ch[0], 4, 40)
            if not intro:
                n(1, b0, root, 0.9, 92)
                n(1, b0 + 1.5, root, 0.4, 70)
                n(1, b0 + 2.5, root + 12, 0.4, 70)
                n(9, b0, 36, 0.3, 94)
                n(9, b0 + 2, 36, 0.3, 84)
                n(9, b0 + 1, 39, 0.2, 52)
                n(9, b0 + 3, 39, 0.2, 52)
        else:                                                        # answer · outro: 하프 · 현 · 단소 주제(장조)
            for e in range(4):
                n(0, b0 + e, ch[e % 3] + (12 if e == 3 else 0), 1.6, 50 if e == 0 else 40)
            n(3, b0, ch[0], 4, 40)
            n(3, b0, ch[-1], 4, 34)
            if kind == "answer" and not intro:
                n(1, b0, root, 1.8, 84)
                n(1, b0 + 2, root + 7, 1.8, 76)
                n(9, b0, 41, 0.3, 60)
                n(9, b0 + 2.5, 41, 0.2, 48)
        if kind in THEME and bar % 8 == 4 and bar + 2 <= bars - 1:
            for bb, m, d in THEME[kind]:
                n(TH_CH[kind], b0 + bb, m, d * 0.95, 82)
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


def compose_jung(total: float, plan: list[dict] | None = None, sfx_list=(), seed: int = 52, music: bool = True):
    """효과음·장소 소리는 볼커 편 합성기를 그대로 쓰고(물건 소리), 음악 구간만 이 편 곡으로."""
    import numpy as np
    from scipy.ndimage import uniform_filter1d

    from . import vkmusic
    from .mystery import _sections
    mine = [e for e in sfx_list if str(e.get("type", "")).startswith("j_")]
    _, fx, amb = vkmusic.compose_seventies(total, plan=[], sfx_list=[e for e in sfx_list if e not in mine], seed=seed, music=False)
    N = fx.shape[1]
    for e in mine:                                                    # 이 편의 물건 소리 (뱃고동·용접 불꽃·망치)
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
    """물건 소리 합성: j_horn 뱃고동(낮은 두 음, 2.2초) · j_spark 용접 불꽃(지지직 0.8초) · j_hammer 쇠망치(쨍 0.5초) · j_moo 소 울음(1.4초)."""
    import numpy as np
    from scipy.signal import butter, lfilter
    rng = np.random.default_rng(7)
    if kind == "j_horn":
        n = int(2.2 * SR); tt = np.arange(n) / SR
        x = sum(np.sign(np.sin(2 * np.pi * f * tt)) * a for f, a in ((87.3, 1.0), (110.0, 0.7), (174.6, 0.3)))
        b, a = butter(2, 700 / (SR / 2)); x = lfilter(b, a, x)
        env = np.minimum(1, tt / 0.15) * np.clip((2.2 - tt) / 0.5, 0, 1)
        return (x / 2.0 * env * 0.5).astype(np.float32)
    if kind == "j_spark":
        n = int(0.8 * SR); tt = np.arange(n) / SR
        x = rng.standard_normal(n) * (rng.random(n) < 0.08)
        b, a = butter(2, [2500 / (SR / 2), 9000 / (SR / 2)], btype="band"); x = lfilter(b, a, x)
        env = np.clip((0.8 - tt) / 0.3, 0, 1)
        return (x * env * 0.9).astype(np.float32)
    if kind == "j_hammer":
        n = int(0.5 * SR); tt = np.arange(n) / SR
        x = sum(np.sin(2 * np.pi * f * tt) * np.exp(-tt * d) for f, d in ((1180, 9), (2710, 14), (4130, 20)))
        x[: int(0.004 * SR)] += rng.standard_normal(int(0.004 * SR)) * 2
        return (x * 0.18).astype(np.float32)
    if kind == "j_moo":
        n = int(1.4 * SR); tt = np.arange(n) / SR
        f0 = 120 + 30 * np.sin(np.pi * tt / 1.4)
        ph = 2 * np.pi * np.cumsum(f0) / SR
        x = sum(np.sin(ph * k) / k for k in range(1, 8))
        b, a = butter(2, [250 / (SR / 2), 1400 / (SR / 2)], btype="band"); x = lfilter(b, a, x)
        env = np.minimum(1, tt / 0.2) * np.clip((1.4 - tt) / 0.4, 0, 1)
        return (x * env * 0.3).astype(np.float32)
    return None
