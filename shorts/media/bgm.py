"""웅장한(에픽/시네마틱) 배경음악을 코드로 직접 작곡·합성합니다. 저작권 걱정 없음.

타임랩스 영상 흐름에 맞춰:
  0초      브람(BRAAM) + 북 한 방 (훅)
  인트로    낮은 드론
  본편      현악 패드 + 스타카토 오스티나토 + 타이코 북이 점점 촘촘해짐 (시간 가속과 함께 고조)
  사건마다  북 + 심벌 악센트
  막판      드럼롤 + 상승 효과음(라이저)
  엔딩      거대한 타격 + 장엄한 화음 (상승이면 장조, 손실이면 단조)

numpy + scipy 만 사용합니다. 결과는 44.1kHz 스테레오 WAV.
"""

from __future__ import annotations

import wave
from pathlib import Path

SR = 44100


def _hz(m: float) -> float:
    return 440.0 * 2 ** ((m - 69) / 12)


def _saw(freq, n, rng, detune_cents=(-9, -3, 3, 9)):
    import numpy as np
    t = np.arange(n) / SR
    out = np.zeros(n)
    for c in detune_cents:
        f = freq * 2 ** (c / 1200)
        ph = rng.random()
        out += 2 * ((t * f + ph) % 1.0) - 1
    return out / len(detune_cents)


def _lp(x, cutoff, order=2):
    from scipy.signal import butter, lfilter
    b, a = butter(order, min(cutoff, SR / 2 * 0.95) / (SR / 2), "low")
    return lfilter(b, a, x)


def _hp(x, cutoff, order=2):
    from scipy.signal import butter, lfilter
    b, a = butter(order, cutoff / (SR / 2), "high")
    return lfilter(b, a, x)


def _bp(x, lo, hi, order=2):
    from scipy.signal import butter, lfilter
    b, a = butter(order, [lo / (SR / 2), min(hi, SR / 2 * 0.95) / (SR / 2)], "band")
    return lfilter(b, a, x)


def _sweep_lp(x, cut_fn, block=2048):
    """시간에 따라 컷오프가 변하는 로우패스 (블록 단위 + 필터 상태 이어붙이기)."""
    import numpy as np
    from scipy.signal import butter, lfilter
    y = np.zeros_like(x)
    zi = np.zeros(2)
    for s in range(0, len(x), block):
        c = float(cut_fn((s + block / 2) / SR))
        b, a = butter(2, min(max(c, 40), SR / 2 * 0.9) / (SR / 2), "low")
        y[s:s + block], zi = lfilter(b, a, x[s:s + block], zi=zi)
    return y


def _add(buf, sig, start_sec, gain=1.0):
    s = int(start_sec * SR)
    if s >= len(buf) or s + len(sig) <= 0:
        return
    if s < 0:
        sig, s = sig[-s:], 0
    e = min(len(buf), s + len(sig))
    buf[s:e] += sig[: e - s] * gain


def _boom(rng, f0=95, f1=42, dur=1.4):
    import numpy as np
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = f1 + (f0 - f1) * np.exp(-t / 0.06)
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.35)
    click = _lp(rng.standard_normal(n) * np.exp(-t / 0.012), 1800) * 0.6
    return np.tanh(1.8 * (body + click))


def _tom(rng, f0=210, f1=110, dur=0.7):
    return _boom(rng, f0, f1, dur) * 0.7


def _crash(rng, dur=3.0):
    import numpy as np
    n = int(dur * SR)
    t = np.arange(n) / SR
    return _hp(rng.standard_normal(n), 5000) * np.exp(-t / 0.6) * 0.5


def _riser(rng, dur):
    import numpy as np
    n = int(dur * SR)
    t = np.arange(n) / SR
    noise = rng.standard_normal(n)
    y = _sweep_lp(noise, lambda s: 300 + 9000 * (s / dur) ** 2)
    sweep_f = 110 * 2 ** (3 * t / dur)
    tone = np.sin(2 * np.pi * np.cumsum(sweep_f) / SR) * 0.3
    env = (t / dur) ** 2
    return (y * 0.6 + tone) * env


def _braam(rng, dur=3.2, chord=(26, 38, 45, 50)):
    import numpy as np
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = sum(_saw(_hz(m), n, rng) for m in chord) / len(chord)
    x = _sweep_lp(x, lambda s: 2600 * np.exp(-s / 0.7) + 220)
    env = np.minimum(1, t / 0.04) * np.exp(-t / 1.6)
    return np.tanh(2.2 * x * env)


def _reverb(x, rng, seconds=2.4, wet=0.28):
    """간단한 컨볼루션 리버브 (감쇠 노이즈 임펄스), 좌우 다른 IR 로 스테레오감."""
    import numpy as np
    from scipy.signal import oaconvolve        # 겹쳐 더하기 컨볼루션: 30분 넘는 롱폼도 메모리가 몇 GB씩 튀지 않음 (2026-11-11 엔비디아 편 OOM)
    n = int(seconds * SR)
    t = np.arange(n) / SR
    x = np.asarray(x, dtype=np.float32)
    out = np.empty((2, len(x)), dtype=np.float32)
    for c in range(2):
        ir = rng.standard_normal(n) * np.exp(-t / (seconds / 5))
        ir = _lp(ir, 6000)
        ir /= np.sqrt(np.sum(ir ** 2))
        out[c] = oaconvolve(x, ir.astype(np.float32))[: len(x)] * (wet * 2.2)
        out[c] += x * (1 - wet)
    return out


# 분위기 프리셋: 템포·조·화성 진행
MOODS = {
    "epic":     dict(bpm=96, key=0, prog="minor", pulse=False, bells=False),
    "triumph":  dict(bpm=100, key=-2, prog="major", pulse=False, bells=True),
    "tension":  dict(bpm=88, key=-1, prog="dark", pulse=True, bells=False),
    "wonder":   dict(bpm=90, key=2, prog="lift", pulse=False, bells=True),
    "suspense": dict(bpm=82, key=-3, prog="suspense", pulse=True, bells=True),
}
# 으뜸음(D3=50) 기준 반음 간격 화음들
PROGRESSIONS = {
    "minor": [(0, 3, 7), (-4, 0, 3), (3, 7, 10), (-2, 2, 5)],        # i–VI–III–VII
    "major": [(0, 4, 7), (-5, -1, 2), (-3, 0, 4), (-7, -3, 0)],      # I–V–vi–IV
    "dark": [(0, 3, 7), (1, 5, 8), (0, 3, 7), (-2, 1, 5)],           # i–♭II–i–♭VII
    "lift": [(0, 4, 7), (5, 9, 12), (-3, 0, 4), (-5, -1, 2)],        # I–IV–vi–V
    "suspense": [(0, 3, 7), (0, 3, 8), (0, 3, 9), (0, 3, 8)],        # 라인 클리셰
}


def compose_epic(total: float, intro: float, anim_end: float, intensity=None,
                 hits=(), triumphant: bool = True, seed: int = 7, mood: str = "epic"):
    """에픽 BGM 파형(2, N) 반환.

    intensity: 0~1 을 반환하는 함수 f(초). 없으면 본편 동안 선형으로 고조.
    hits: 사건 악센트를 넣을 시각(초) 목록.
    mood: epic / triumph / tension / wonder / suspense
    """
    import numpy as np
    cfg = MOODS.get(mood, MOODS["epic"])
    beat = 60 / cfg["bpm"]
    bar = beat * 4
    tonic = 50 + cfg["key"]
    chords = [tuple(tonic + i for i in c) for c in PROGRESSIONS[cfg["prog"]]]
    roots = [c[0] - 12 for c in chords]

    rng = np.random.default_rng(seed)
    N = int(total * SR)
    if intensity is None:
        def intensity(s):
            return float(np.clip((s - intro) / max(anim_end - intro, 1), 0, 1))

    pad = np.zeros(N)
    ost = np.zeros(N)
    bass = np.zeros(N)
    drums = np.zeros(N)
    fx = np.zeros(N)
    bell = np.zeros(N)

    # ---- 현악 패드 + 베이스 (한 마디에 한 화음) ----
    n_bars = int(np.ceil(anim_end / bar)) + 1
    for b in range(n_bars):
        st = b * bar
        if st >= anim_end:
            break
        ch, root = chords[b % 4], roots[b % 4]
        dur = min(bar + 0.6, anim_end - st + 0.4)
        n = int(dur * SR)
        t = np.arange(n) / SR
        env = np.minimum(1, t / 0.45) * np.minimum(1, (dur - t) / 0.5).clip(0)
        lvl = 0.35 + 0.65 * intensity(st)
        voices = [m for m in ch] + [m + 12 for m in ch]
        if intensity(st) > 0.55:
            voices += [ch[0] + 24]
        x = sum(_saw(_hz(m), n, rng) for m in voices) / len(voices)
        _add(pad, x * env * lvl, st)
        bx = (_saw(_hz(root), n, rng, (-4, 4)) * 0.6 + np.sin(2 * np.pi * _hz(root - 12) * t))
        _add(bass, bx * env * (0.5 + 0.5 * intensity(st)), st)

    # ---- 긴장감용 8분음표 저음 펄스 ----
    if cfg["pulse"]:
        s = intro
        while s < anim_end - 0.05:
            ch_root = roots[int(s // bar) % 4]
            n = int(beat / 2 * 0.9 * SR)
            t = np.arange(n) / SR
            x = _saw(_hz(ch_root), n, rng, (-3, 3)) * np.exp(-t / 0.12)
            _add(bass, _lp(x, 500) * (0.35 + 0.5 * intensity(s)), s)
            s += beat / 2

    # ---- 스타카토 오스티나토 (강도 0.3 이후, 0.7 이후 16분음표) ----
    s = intro
    while s < anim_end - 0.05:
        it = intensity(s)
        step = beat / 4 if it > 0.7 else beat / 2
        if it > 0.28:
            ch = chords[int(s // bar) % 4]
            k = int(round(s / step))
            pattern = [ch[0], ch[2], ch[0] + 12, ch[2], ch[1] + 12, ch[2], ch[0] + 12, ch[1]]
            m = pattern[k % len(pattern)] + 12
            n = int(0.22 * SR)
            t = np.arange(n) / SR
            x = _saw(_hz(m), n, rng, (-5, 5)) * np.exp(-t / 0.07)
            _add(ost, x * (0.25 + 0.55 * it), s)
        s += step

    # ---- 신비로운 벨 아르페지오 (wonder/suspense/triumph) ----
    if cfg["bells"]:
        s = intro
        k = 0
        while s < anim_end - 0.05:
            ch = chords[int(s // bar) % 4]
            m = (ch[0] + 24, ch[1] + 24, ch[2] + 24, ch[1] + 36)[k % 4]
            n = int(1.4 * SR)
            t = np.arange(n) / SR
            x = (np.sin(2 * np.pi * _hz(m) * t) + 0.35 * np.sin(2 * np.pi * _hz(m) * 2.76 * t)
                 * np.exp(-t / 0.15)) * np.exp(-t / 0.5)
            _add(bell, x * (0.5 - 0.25 * intensity(s)), s)
            s += beat
            k += 1

    # ---- 타이코 북 ----
    s = intro
    while s < anim_end - 0.05:
        it = intensity(s)
        pos = round((s % bar) / (beat / 2)) % 8   # 8분음표 위치 0..7
        g = 0.5 + 0.5 * it
        if pos == 0:
            _add(drums, _boom(rng), s, 1.0 * g)
        if it > 0.35 and pos == 4:
            _add(drums, _boom(rng, 90, 45), s, 0.85 * g)
        if it > 0.55 and pos in (3, 7):
            _add(drums, _tom(rng), s, 0.55 * g)
        if it > 0.8 and pos in (1, 2, 5, 6):
            _add(drums, _tom(rng, 260, 140, 0.4), s, 0.4 * g)
        s += beat / 2

    # ---- 막판 드럼롤 + 라이저 ----
    roll_len = min(4.0, anim_end - intro)
    rs = anim_end - roll_len
    _add(fx, _riser(rng, roll_len), rs, 0.9)
    k = 0
    while True:
        t0 = rs + k * beat / 4
        if t0 >= anim_end - 0.02:
            break
        prog = (t0 - rs) / roll_len
        _add(drums, _tom(rng, 230, 120, 0.35), t0, 0.25 + 0.6 * prog)
        k += 1

    # ---- 오프닝 브람 + 사건 악센트 ----
    low = tonic - 24
    _add(fx, _braam(rng, 3.2, (low, low + 12, low + 19, low + 24)), 0.0, 0.9)
    _add(drums, _boom(rng, 80, 36, 2.0), 0.0, 1.0)
    n = int((intro + 1) * SR)
    t = np.arange(n) / SR
    drone = _saw(_hz(low), n, rng, (-6, 6)) * 0.5 + np.sin(2 * np.pi * _hz(low + 12) * t) * 0.5
    _add(bass, _lp(drone, 260) * np.minimum(1, (intro + 1 - t) / 1.0).clip(0) * 0.6, 0.0)
    for h in hits:
        if intro <= h < anim_end - 0.5:
            _add(drums, _boom(rng, 100, 40, 1.6), h, 0.9)
            _add(fx, _crash(rng, 1.6), h, 0.22)

    # ---- 엔딩: 거대한 타격 + 장엄한 화음 ----
    end_len = total - anim_end
    if end_len > 0.3:
        _add(drums, _boom(rng, 75, 32, 3.0), anim_end, 1.3)
        _add(fx, _crash(rng, 3.5), anim_end, 0.45)
        _add(fx, _braam(rng, min(4.0, end_len), (low, low + 12, low + 19, low + 24)),
             anim_end, 0.7)
        n = int(end_len * SR)
        t = np.arange(n) / SR
        third = 4 if triumphant else 3
        final = [tonic + i for i in (0, third, 7, 12, 12 + third, 19)]
        x = sum(_saw(_hz(m), n, rng) for m in final) / len(final)
        x = x + sum(_saw(_hz(m), n, rng, (-4, 4)) for m in (low, low + 12)) / 2 * 0.8
        env = np.minimum(1, t / 0.08) * np.clip((end_len - t) / (end_len * 0.75), 0, 1) ** 1.5
        _add(pad, x * env * 1.1, anim_end)

    # ---- 필터/믹스 ----
    def cut(sec):
        if sec >= anim_end:
            return 5000
        return 700 + 4300 * intensity(sec) ** 1.2

    pad = _sweep_lp(pad, cut) * 0.55
    ost = _lp(_hp(ost, 180), 3200) * 0.45
    bass = _lp(bass, 320) * 0.55
    drums = drums * 0.8
    fx = fx * 0.6
    bell = _hp(bell, 300) * 0.35

    music = _reverb(pad + ost * 0.9 + bell, rng, 2.6, 0.32)
    perc = _reverb(drums + fx, rng, 1.8, 0.2)
    mix = music + perc + np.stack([bass, bass])

    fade_in = np.minimum(1, np.arange(N) / (0.01 * SR))
    mix *= fade_in
    mix = np.tanh(1.3 * mix / (np.max(np.abs(mix)) + 1e-9) * 1.4)
    mix /= np.max(np.abs(mix)) + 1e-9
    return (mix * 0.92).astype(np.float32)


def write_wav(path: Path, stereo) -> Path:
    import numpy as np
    pcm = (np.clip(stereo, -1, 1) * 32767).astype("<i2").T.copy()
    path.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    return path


# =====================================================================
#  스타일별 음악 (시안 A·B·C): 다큐 피아노 / 산뜻한 팝 / 8비트 게임
# =====================================================================
def _env(n, a=0.005, d=0.3, sr=SR):
    import numpy as np
    t = np.arange(n) / sr
    return np.minimum(1, t / max(a, 1e-4)) * np.exp(-t / max(d, 1e-4))


def _piano(f, dur, vel=1.0):
    import numpy as np
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for k, amp in enumerate((1.0, 0.45, 0.25, 0.12, 0.07, 0.04), start=1):
        x += amp * np.sin(2 * np.pi * f * k * t * (1 + 0.0004 * k * k)) * np.exp(-t * (1.1 + 0.9 * k))
    x *= np.minimum(1, t / 0.004)
    return x * vel * 0.5


def _epiano(f, dur, vel=1.0):
    import numpy as np
    n = int(dur * SR)
    t = np.arange(n) / SR
    idx = 1.6 * np.exp(-t / 0.25)
    x = np.sin(2 * np.pi * f * t + idx * np.sin(2 * np.pi * f * 2 * t))
    return x * np.minimum(1, t / 0.005) * np.exp(-t / 0.9) * vel * 0.45


def _square(f, dur, duty=0.5, vel=1.0, decay=0.25):
    import numpy as np
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.where((t * f) % 1.0 < duty, 1.0, -1.0)
    return _lp(x, 6000) * np.minimum(1, t / 0.003) * np.exp(-t / decay) * vel * 0.25


def _tri(f, dur, vel=1.0):
    import numpy as np
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = 2 * np.abs(2 * ((t * f) % 1.0) - 1) - 1
    return x * np.minimum(1, t / 0.003) * np.exp(-t / 0.35) * vel * 0.5


def _noise_hit(rng, dur, lo, hi, decay, vel=1.0):
    import numpy as np
    n = int(dur * SR)
    t = np.arange(n) / SR
    return _bp(rng.standard_normal(n), lo, hi) * np.exp(-t / decay) * vel


def _kick(rng, vel=1.0, f0=150, f1=45):
    import numpy as np
    n = int(0.45 * SR)
    t = np.arange(n) / SR
    f = f1 + (f0 - f1) * np.exp(-t / 0.035)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.16) * vel


STYLES = {
    # 시안 A: 다큐멘터리 피아노 (가라앉은 단조, 느린 템포)
    "docu": dict(bpm=76, tonic=57, prog=[(0, 3, 7), (-4, 0, 3), (3, 7, 10), (-2, 2, 5)]),
    # 시안 B: 산뜻한 팝 (밝은 장조)
    "pop": dict(bpm=104, tonic=60, prog=[(0, 4, 7), (7, 11, 14), (9, 12, 16), (5, 9, 12)]),
    # 시안 C: 8비트 게임 (빠른 단조)
    "chip": dict(bpm=140, tonic=57, prog=[(0, 3, 7), (-4, 0, 3), (-2, 2, 5), (0, 3, 7)]),
}


def compose_style(style: str, total: float, intro: float, anim_end: float, intensity=None,
                  hits=(), triumphant: bool = True, seed: int = 7):
    """시안 스타일 전용 배경음악 (2, N)."""
    import numpy as np
    cfg = STYLES[style]
    beat = 60 / cfg["bpm"]
    bar = beat * 4
    tonic = cfg["tonic"]
    chords = [tuple(tonic + i for i in c) for c in cfg["prog"]]
    rng = np.random.default_rng(seed)
    N = int(total * SR)
    if intensity is None:
        def intensity(s):
            return float(np.clip((s - intro) / max(anim_end - intro, 1), 0, 1))
    mel = np.zeros(N)
    harm = np.zeros(N)
    bass = np.zeros(N)
    drums = np.zeros(N)
    fx = np.zeros(N)

    t = 0.0
    step = 0
    while t < anim_end - 0.05:
        it = intensity(t)
        ch = chords[int(t // bar) % 4]
        if style == "docu":
            # 8분음표 피아노 아르페지오 + 1·3박 저음 + 은은한 현악
            pat = [ch[0], ch[1], ch[2], ch[1] + 12, ch[2] + 12, ch[1] + 12, ch[2], ch[1]]
            _add(mel, _piano(_hz(pat[step % 8]), 1.6, 0.55 + 0.3 * it), t)
            if step % 4 == 0:
                _add(bass, _piano(_hz(ch[0] - 24), 2.4, 0.7), t)
            if step % 8 == 0 and it > 0.25:
                n = int(bar * SR) + int(0.5 * SR)
                tt = np.arange(n) / SR
                pad = sum(_saw(_hz(m), n, rng, (-6, 6)) for m in ch) / 3
                env = np.minimum(1, tt / 0.8) * np.minimum(1, (n / SR - tt) / 0.6).clip(0)
                _add(harm, _lp(pad, 900 + 1200 * it) * env * (0.1 + 0.25 * it), t)
            if step % 8 == 4 and it > 0.5:
                _add(drums, _kick(rng, 0.35, 90, 40), t)
            t += beat / 2
        elif style == "pop":
            # 일렉피아노 화음(박마다) + 플럭 아르페지오 + 킥·클랩·하이햇
            if step % 2 == 0:
                for m in ch:
                    _add(harm, _epiano(_hz(m), 1.2, 0.5), t)
            pat = [ch[0] + 12, ch[2] + 12, ch[1] + 24, ch[2] + 12]
            if it > 0.2:
                _add(mel, _square(_hz(pat[step % 4]), 0.25, 0.25, 0.45, 0.08), t)
            pos = step % 8
            if pos in (0, 4):
                _add(drums, _kick(rng, 0.9), t)
                _add(bass, _tri(_hz(ch[0] - 12), 0.5, 0.9), t)
            if pos in (2, 6):
                _add(drums, _noise_hit(rng, 0.2, 900, 5000, 0.06, 0.5 + 0.2 * it), t)
            _add(drums, _noise_hit(rng, 0.06, 6000, 15000, 0.015, 0.25), t)
            t += beat / 2
        else:  # chip
            pat = [ch[0], ch[1], ch[2], ch[0] + 12, ch[2], ch[1], ch[0] + 12, ch[2]]
            _add(mel, _square(_hz(pat[step % 8] + 12), 0.14, 0.25, 0.5 + 0.3 * it, 0.06), t)
            pos = step % 16
            if pos % 4 == 0:
                _add(bass, _tri(_hz(ch[0] - 12), 0.22, 1.0), t)
                _add(drums, _kick(rng, 0.8, 180, 50), t)
            if pos in (4, 12):
                _add(drums, _noise_hit(rng, 0.15, 1500, 9000, 0.05, 0.6), t)
            if pos % 2 == 0:
                _add(drums, _noise_hit(rng, 0.04, 7000, 16000, 0.01, 0.25), t)
            if pos % 4 == 2 and it > 0.4:
                _add(mel, _square(_hz(ch[2] + 24), 0.1, 0.125, 0.35, 0.04), t)
            t += beat / 4
        step += 1

    # 첫 화면 '훅' 효과음
    if style == "docu":
        _add(fx, _boom(rng, 70, 32, 2.2), 0.0, 0.8)
        for i, m in enumerate((tonic - 12, tonic - 5, tonic)):
            _add(mel, _piano(_hz(m), 2.5, 0.9), 0.05 + i * 0.12)
    elif style == "pop":
        for i, m in enumerate((tonic + 12, tonic + 16, tonic + 19, tonic + 24)):
            _add(mel, _epiano(_hz(m), 1.0, 0.8), 0.05 + i * 0.09)
    else:
        for i, m in enumerate((tonic, tonic + 7, tonic + 12, tonic + 19)):
            _add(mel, _square(_hz(m + 12), 0.2, 0.5, 0.7, 0.12), 0.05 + i * 0.1)

    # 사건 효과음
    for h in hits:
        if not (intro <= h < anim_end + 3):
            continue
        if style == "docu":
            _add(fx, _boom(rng, 90, 38, 1.6), h, 0.7)
            _add(mel, _piano(_hz(tonic + 24), 2.0, 0.6), h)
            _add(mel, _piano(_hz(tonic + 31), 2.0, 0.4), h + 0.02)
        elif style == "pop":   # 알림음 '딩동'
            _add(fx, np.concatenate([_epiano(_hz(tonic + 28), 0.18, 1.2)[: int(0.15 * SR)], _epiano(_hz(tonic + 24), 0.9, 1.2)]), h, 0.9)
        else:                  # 파워업 + 코인
            n = int(0.35 * SR)
            tt = np.arange(n) / SR
            f = 300 * (4 ** (tt / 0.35))
            sweep = np.where((np.cumsum(f) / SR) % 1.0 < 0.5, 1.0, -1.0) * np.exp(-tt / 0.3) * 0.3
            _add(fx, _lp(sweep, 7000), h, 0.8)
            _add(fx, _square(_hz(83), 0.08, 0.5, 0.9, 0.05), h + 0.36)
            _add(fx, _square(_hz(88), 0.4, 0.5, 0.9, 0.18), h + 0.44)

    # 엔딩
    end_len = total - anim_end
    if end_len > 0.3:
        third = 4 if triumphant else 3
        if style == "docu":
            for i, m in enumerate((tonic - 12, tonic, tonic + third, tonic + 7, tonic + 12)):
                _add(mel, _piano(_hz(m), end_len, 0.8), anim_end + i * 0.06)
            _add(fx, _boom(rng, 70, 32, 3.0), anim_end, 0.9)
        elif style == "pop":
            for m in (tonic, tonic + 4, tonic + 7, tonic + 12):
                _add(harm, _epiano(_hz(m), end_len, 0.8), anim_end)
            _add(drums, _kick(rng, 1.0), anim_end)
        else:   # 스테이지 클리어 팡파르
            for i, m in enumerate((tonic, tonic + 4, tonic + 7, tonic + 12, tonic + 16, tonic + 19, tonic + 24)):
                _add(mel, _square(_hz(m + 12), 0.16 if i < 6 else 1.2, 0.5, 0.8, 0.1 if i < 6 else 0.6), anim_end + i * 0.09)
            _add(bass, _tri(_hz(tonic - 12), 1.5, 1.0), anim_end)

    mel = _hp(mel, 120)
    music = _reverb(mel + harm, rng, 2.2 if style == "docu" else 1.4, 0.3 if style == "docu" else 0.18)
    perc = _reverb(drums + fx, rng, 1.2, 0.12)
    mix = music + perc + np.stack([_lp(bass, 400), _lp(bass, 400)]) * 0.8
    mix *= np.minimum(1, np.arange(N) / (0.01 * SR))
    fade = np.clip((N - np.arange(N)) / (0.6 * SR), 0, 1)
    mix *= fade
    mix = np.tanh(1.2 * mix / (np.max(np.abs(mix)) + 1e-9) * 1.3)
    mix /= np.max(np.abs(mix)) + 1e-9
    return (mix * 0.92).astype(np.float32)
