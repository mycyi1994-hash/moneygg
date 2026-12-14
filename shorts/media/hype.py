"""도파민 스타일 배경음악 + 효과음 (코드로 합성, 저작권 걱정 없음).

스타일
  hype  — D안 웹툰 액션: 140bpm 트랩/EDM (808 베이스·클랩·하이햇 롤·신스 리드)
  pop2  — B안 핀테크 앱: 122bpm 댄스팝 (포온더플로어·오프비트 베이스·알림음)
  chip2 — C안 게임: 150bpm 8비트 (삼각파 베이스·사각파 아르페지오·노이즈 스네어)

구성: 0~intro(훅) 은 효과음만 → intro 에서 '드롭'과 함께 비트 시작 → 사건마다 효과음
     → animEnd 에서 엔딩 한 방.  장면이 meta.sfx = [{t, type, gain, dur}] 로 효과음을 지정.
"""

from __future__ import annotations

from .bgm import (SR, _add, _boom, _crash, _epiano, _hp, _hz, _kick, _lp, _bp, _noise_hit,
                  _reverb, _riser, _saw, _square, _sweep_lp, _tri)

HYPE_STYLES = {
    "hype": dict(bpm=140, tonic=54, prog=[(0, 3, 7), (-4, 0, 3), (3, 7, 10), (-2, 2, 5)]),
    "pop2": dict(bpm=122, tonic=60, prog=[(0, 4, 7), (7, 11, 14), (9, 12, 16), (5, 9, 12)]),
    "chip2": dict(bpm=150, tonic=57, prog=[(0, 3, 7), (-4, 0, 3), (-2, 2, 5), (0, 3, 7)]),
    # S안 '요즘 쇼츠': 104bpm 칠합 비트 (부드러운 킥·스네어, 스윙 하이햇, 일렉피아노 7화음, 서브 베이스)
    "clean": dict(bpm=104, tonic=57, prog=[(0, 3, 7, 10), (-4, 0, 3, 7), (3, 7, 10, 14), (-2, 2, 5, 9)]),
    # 영어 Mystery Lab: clean 과 같은 악기, 조금 느리고 신비로운 단조 진행 (D단조 96bpm)
    "lab": dict(bpm=96, tonic=50, prog=[(0, 3, 7, 10), (-2, 2, 5, 9), (-4, 0, 3, 7), (-5, -1, 2, 5)]),
    # 영수증 채널: 같은 악기, 밝은 장조 재즈 진행 (F장조 98bpm, maj7·m7)
    "receipt": dict(bpm=98, tonic=53, prog=[(0, 4, 7, 11), (-1, 2, 5, 9), (-3, 0, 4, 7), (2, 5, 9, 12)]),
}
CLEANISH = ("clean", "lab", "receipt")
DUCK = {"hit", "stamp", "punch", "ko", "drop", "crash", "boom", "thud"}


# ---------------------------------------------------------------- 효과음
def _t(n):
    import numpy as np
    return np.arange(n) / SR


def _bell(f, dur=1.2, vel=1.0):
    import numpy as np
    n = int(dur * SR)
    t = _t(n)
    x = np.zeros(n)
    for k, (m, a, d) in enumerate(((1.0, 1.0, 0.9), (2.76, 0.5, 0.35), (5.40, 0.3, 0.18), (8.93, 0.15, 0.1))):
        x += a * np.sin(2 * np.pi * f * m * t + k) * np.exp(-t / d)
    return x * np.minimum(1, t / 0.002) * vel * 0.45


def sfx(kind: str, rng, dur: float | None = None):
    """효과음 파형(모노) 하나."""
    import numpy as np
    if kind == "hit":
        n = int(1.8 * SR); t = _t(n)
        f = 36 + 110 * np.exp(-t / 0.05)
        sub = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.5)
        crack = _lp(rng.standard_normal(n), 6000) * np.exp(-t / 0.035) * 0.9
        cr = _hp(rng.standard_normal(n), 4000) * np.exp(-t / 0.5) * 0.28
        return np.tanh(1.6 * (sub + crack)) + cr
    if kind == "boom":
        return _boom(rng, 110, 38, 1.6) * 0.9 + np.concatenate([_crash(rng, 1.2), np.zeros(int(0.4 * SR))]) * 0.4
    if kind == "thud":        # 깔끔한 저음 '쿵' (S안 훅용, 심벌 소음 없음)
        n = int(0.9 * SR); t = _t(n)
        f = 38 + 72 * np.exp(-t / 0.06)
        body = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.33)
        click = _hp(rng.standard_normal(n), 2500) * np.exp(-t / 0.006) * 0.22
        return np.tanh(1.5 * body) * 0.95 + click
    if kind in ("whoosh", "swoosh"):
        d = dur or (0.35 if kind == "whoosh" else 0.5)
        n = int(d * SR); t = _t(n)
        x = _hp(rng.standard_normal(n), 300)
        up = kind == "whoosh"
        y = _sweep_lp(x, (lambda s: 600 + 7000 * (s / d) ** 1.5) if up else (lambda s: 7000 - 6000 * (s / d)))
        env = np.sin(np.pi * np.clip(t / d, 0, 1)) ** 2
        return y * env * 1.1
    if kind == "pop":
        n = int(0.16 * SR); t = _t(n)
        f = 260 + 900 * np.exp(-t / 0.018)
        return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.05) * 0.9
    if kind == "ding":
        return np.concatenate([_bell(_hz(88), 0.16, 1.0)[: int(0.13 * SR)], _bell(_hz(84), 1.0, 1.0)])
    if kind == "coin":
        a = _square(_hz(83), 0.08, 0.5, 1.0, 0.06)
        b = _square(_hz(88), 0.45, 0.5, 1.0, 0.16)
        return np.concatenate([a, b]) * 1.4
    if kind == "kaching":
        n = int(0.6 * SR); t = _t(n)
        rattle = _bp(rng.standard_normal(n), 3000, 9000) * np.exp(-t / 0.08) * (0.6 + 0.4 * np.sin(2 * np.pi * 60 * t))
        x = rattle * 0.5
        b1 = _bell(2093, 0.6)
        x[: len(b1)] += b1[:n]
        s0 = int(0.07 * SR)
        x[s0:] += _bell(2637, 0.6)[: n - s0]
        return x * 1.2
    if kind == "stamp":
        n = int(0.5 * SR); t = _t(n)
        k = _kick(rng, 1.0, 150, 52)
        thud = np.zeros(n)
        thud[: min(n, len(k))] = k[:n]
        slap = _bp(rng.standard_normal(n), 700, 3500) * np.exp(-t / 0.03)
        return np.tanh(1.4 * (thud + slap * 0.8))
    if kind == "punch":
        n = int(0.45 * SR); t = _t(n)
        f = 48 + 120 * np.exp(-t / 0.03)
        body = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.12)
        crack = _hp(rng.standard_normal(n), 1200) * np.exp(-t / 0.02)
        return np.tanh(2.0 * (body + crack * 0.7))
    if kind == "ko":
        n = int(3.0 * SR); t = _t(n)
        gong = sum(a * np.sin(2 * np.pi * 92 * m * t) * np.exp(-t / d)
                   for m, a, d in ((1, 1.0, 1.6), (1.48, 0.6, 1.0), (2.1, 0.4, 0.7), (2.9, 0.25, 0.4)))
        h = sfx("hit", rng)
        x = np.zeros(n)
        x[: min(n, len(h))] += h[:n]
        return x + gong * 0.5
    if kind == "buzz":
        n = int(0.55 * SR); t = _t(n)
        x = np.sign(np.sin(2 * np.pi * 98 * t)) + np.sign(np.sin(2 * np.pi * 104 * t))
        return _lp(x, 1800) * np.minimum(1, t / 0.01) * np.exp(-t / 0.35) * 0.35
    if kind == "tick":
        n = int(0.03 * SR); t = _t(n)
        return np.sin(2 * np.pi * 3200 * t) * np.exp(-t / 0.004) * 0.6
    if kind == "slot":
        d = dur or 1.0
        n = int((d + 0.6) * SR)
        x = np.zeros(n)
        tt, k = 0.0, 0
        while tt < d:
            rate = 16 + 22 * (tt / d)
            f = 2200 + 1400 * (tt / d)
            m = int(0.025 * SR); tm = _t(m)
            _add(x, np.sin(2 * np.pi * f * tm) * np.exp(-tm / 0.005) * 0.5, tt)
            tt += 1 / rate; k += 1
        _add(x, _bell(_hz(88), 0.6, 1.0), d)
        return x
    if kind == "rewind":
        d = dur or 0.5
        n = int(d * SR); t = _t(n)
        f = 500 + 2200 * (t / d) + 350 * np.sin(2 * np.pi * 16 * t)
        chirp = np.sin(2 * np.pi * np.cumsum(f) / SR) * (0.55 + 0.45 * np.sign(np.sin(2 * np.pi * 24 * t)))
        hiss = _hp(rng.standard_normal(n), 3000) * 0.25
        env = np.minimum(1, t / 0.03) * np.minimum(1, (d - t) / 0.03).clip(0)
        return _lp(chirp * 0.5 + hiss, 7000) * env
    if kind == "glitch":
        n = int((dur or 0.3) * SR)
        x = np.zeros(n)
        seg = int(0.025 * SR)
        for s in range(0, n, seg):
            if rng.random() < 0.7:
                m = min(seg, n - s)
                q = np.round(rng.standard_normal(m) * 3) / 3
                x[s:s + m] = _lp(q, 2000 + 6000 * rng.random()) * 0.6
        return x
    if kind == "drop":
        n = int(1.4 * SR); t = _t(n)
        f = 42 + 60 * np.exp(-t / 0.12)
        sub = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.7)
        return np.tanh(1.8 * sub) + sfx("hit", rng)[:n] * 0.45
    if kind == "riser":
        return _riser(rng, dur or 1.5) * 0.9
    if kind == "applause":
        d = dur or 2.0
        n = int(d * SR); t = _t(n)
        x = np.zeros(n)
        m = int(0.02 * SR); tm = _t(m)
        cnt = int(260 * d)
        for i in range(cnt):
            s = rng.random() * d
            clap = _bp(rng.standard_normal(m), 900, 4200) * np.exp(-tm / (0.004 + 0.006 * rng.random()))
            _add(x, clap * (0.3 + 0.7 * rng.random()), s)
        env = np.minimum(1, t / 0.15) * np.minimum(1, (d - t) / 0.6).clip(0)
        return x * env * 0.8
    if kind == "powerup":
        n = int(0.4 * SR); t = _t(n)
        f = 300 * (4 ** (t / 0.4))
        return _lp(np.where((np.cumsum(f) / SR) % 1.0 < 0.5, 1.0, -1.0) * np.exp(-t / 0.35) * 0.4, 7000)
    if kind == "levelup":
        x = np.zeros(int(0.9 * SR))
        for i, m in enumerate((72, 76, 79, 84)):
            _add(x, _square(_hz(m), 0.12 if i < 3 else 0.5, 0.5, 0.9, 0.08 if i < 3 else 0.25), i * 0.08)
        return x
    if kind == "crash":       # 유리 깨짐 + 쿵
        n = int(1.6 * SR); t = _t(n)
        x = _hp(rng.standard_normal(n), 2500) * np.exp(-t / 0.18) * 0.5
        for _ in range(40):
            s = rng.random() * 0.6
            f = 2500 + 6000 * rng.random()
            m = int(0.15 * SR); tm = _t(m)
            _add(x, np.sin(2 * np.pi * f * tm) * np.exp(-tm / 0.03) * 0.25 * rng.random(), s)
        return x + _boom(rng, 90, 36, 1.6)[:n] * 0.8
    if kind == "bell3":       # 땡땡땡 (경기 시작)
        x = np.zeros(int(1.5 * SR))
        for i in range(3):
            _add(x, _bell(1400, 0.8, 1.0), i * 0.18)
            _add(x, _bell(2100, 0.6, 0.4), i * 0.18)
        return x
    if kind == "beep":
        n = int(0.12 * SR); t = _t(n)
        return np.sign(np.sin(2 * np.pi * 880 * t)) * np.exp(-t / 0.08) * 0.3
    if kind == "print":       # 영수증 프린터 '지이익' (스테퍼 모터 + 종이 긁힘)
        d = dur or 0.6
        n = int(d * SR); t = _t(n)
        motor = np.sign(np.sin(2 * np.pi * 180 * t)) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 38 * t)))
        paper = _bp(rng.standard_normal(n), 2500, 7000) * 0.5
        env = np.minimum(1, t / 0.02) * np.minimum(1, (d - t) / 0.04).clip(0)
        return _lp(motor * 0.35 + paper, 6000) * env * 0.7
    if kind == "cash":        # 지폐 넘기는 소리
        d = dur or 0.8
        x = np.zeros(int((d + 0.1) * SR))
        tt = 0.0
        while tt < d:
            m = int(0.03 * SR); tm = _t(m)
            _add(x, _bp(rng.standard_normal(m), 1500, 6000) * np.exp(-tm / 0.008) * 0.6, tt)
            tt += 1 / 18
        return x
    raise ValueError(kind)


# ---------------------------------------------------------------- 음악
def compose_hype(style: str, total: float, intro: float, anim_end: float, intensity=None,
                 hits=(), sfx_list=(), triumphant: bool = True, seed: int = 7):
    """스테레오 (2, N) float32."""
    import numpy as np
    cfg = HYPE_STYLES[style]
    rng = np.random.default_rng(seed)
    beat = 60 / cfg["bpm"]
    step16 = beat / 4
    bar = beat * 4
    tonic = cfg["tonic"]
    chords = [tuple(tonic + i for i in c) for c in cfg["prog"]]
    N = int(total * SR)
    if intensity is None:
        def intensity(s):
            return float(np.clip((s - intro) / max(anim_end - intro, 1), 0, 1))
    mel, harm, bass, drums, fx = (np.zeros(N) for _ in range(5))

    # 미리 만들어 두는 소리
    kick = _kick(rng, 1.0, 160, 46)
    clap = _noise_hit(rng, 0.22, 900, 6000, 0.05, 0.9)
    hat = _noise_hit(rng, 0.05, 7000, 16000, 0.012, 0.32)
    ohat = _noise_hit(rng, 0.25, 6000, 16000, 0.09, 0.22)

    def b808(m, dur):
        n = int(dur * SR); t = _t(n)
        f = _hz(m)
        x = np.sin(2 * np.pi * f * t + 0.6 * np.sin(2 * np.pi * f * t))
        return np.tanh(1.6 * x) * np.minimum(1, t / 0.004) * np.exp(-t / (dur * 0.7)) * 0.9

    def pluck(m, dur, bright):
        n = int(dur * SR); t = _t(n)
        x = _saw(_hz(m), n, rng, (-12, -4, 4, 12))
        x = _sweep_lp(x, lambda s: 400 + bright * 7000 * np.exp(-s / 0.09))
        return x * np.minimum(1, t / 0.003) * np.exp(-t / 0.22) * 0.5

    # clean 전용 소리
    soft_kick = _kick(rng, 0.9, 118, 46)
    snare = _noise_hit(rng, 0.2, 1200, 7500, 0.055, 0.75)
    snare[: int(0.12 * SR)] += _noise_hit(rng, 0.12, 300, 900, 0.03, 0.35)

    def sub(m, dur):
        n = int(dur * SR); t = _t(n)
        x = np.sin(2 * np.pi * _hz(m) * t)
        return x * np.minimum(1, t / 0.008) * np.exp(-t / (dur * 0.8)) * 0.85

    def bell_pluck(m, dur):
        n = int(dur * SR); t = _t(n)
        f = _hz(m)
        x = np.sin(2 * np.pi * f * t) + 0.35 * np.sin(2 * np.pi * f * 2 * t) * np.exp(-t / 0.08)
        return x * np.minimum(1, t / 0.004) * np.exp(-t / 0.28) * 0.4

    s = 0
    t = intro
    post_start = anim_end + 0.6          # 엔딩 뒤에도 가벼운 비트를 이어서 (조용한 엔딩 방지)
    while t < total - 0.9:
        if anim_end - 0.02 <= t < post_start:
            t += step16
            s += 1
            continue
        post = t >= post_start
        it = intensity(min(t, anim_end - 0.05))
        ch = chords[0] if post else chords[int((t - intro) // bar) % 4]
        pos = s % 16
        barn = int((t - intro) // bar)
        if post:                          # 엔딩: 드럼 + 근음 베이스만 작게
            g = 0.55
            if style == "hype":
                if pos in (0, 10):
                    _add(drums, kick, t, g)
                if pos in (4, 12):
                    _add(drums, clap, t, g * 0.8)
                if pos % 2 == 0:
                    _add(drums, hat, t, g * 0.7)
            elif style == "pop2":
                if pos % 4 == 0:
                    _add(drums, kick, t, g)
                if pos % 4 == 2:
                    _add(drums, ohat, t, g * 0.8)
                if pos in (4, 12):
                    _add(drums, clap, t, g * 0.7)
            elif style in CLEANISH:
                if pos in (0, 7, 10):
                    _add(drums, soft_kick, t, g)
                if pos in (4, 12):
                    _add(drums, snare, t, g * 0.7)
                if pos % 2 == 0:
                    _add(drums, hat, t, g * 0.5)
                if pos == 0:
                    for m in ch:
                        _add(harm, _epiano(_hz(m + 12), bar * 0.95, 0.3), t)
            else:
                if pos in (0, 8):
                    _add(drums, _kick(rng, 0.85, 190, 50), t, g)
                if pos % 2 == 0:
                    _add(drums, _noise_hit(rng, 0.04, 7000, 16000, 0.01, 0.25), t, g)
                if pos in (4, 12):
                    _add(drums, _noise_hit(rng, 0.14, 1500, 9000, 0.05, 0.7), t, g * 0.8)
            t += step16
            s += 1
            continue
        if style == "hype":
            if pos in (0, 6, 10) or (pos == 14 and barn % 2 == 1):
                _add(drums, kick, t, 1.0)
                _add(bass, b808(ch[0] - 12, step16 * (4 if pos == 0 else 3)), t, 1.0)
            if pos in (4, 12):
                _add(drums, clap, t, 0.9)
            if pos % 2 == 0 or (barn % 2 == 1 and pos >= 12):
                _add(drums, hat, t, 0.9 if pos % 4 == 0 else 0.6)
                if barn % 2 == 1 and pos >= 12:          # 하이햇 롤 (32분)
                    _add(drums, hat, t + step16 / 2, 0.5)
            if pos == 14 and barn % 2 == 0:
                _add(drums, ohat, t, 0.9)
            if it > 0.3:
                arp = [ch[0] + 12, ch[2] + 12, ch[1] + 24, ch[2] + 12, ch[0] + 24, ch[2] + 12, ch[1] + 12, ch[2] + 12]
                _add(mel, pluck(arp[pos % 8], 0.4, 0.4 + 0.6 * it), t, 0.35 + 0.35 * it)
            if pos == 0:
                n = int(bar * SR)
                pad = sum(_saw(_hz(m), n, rng, (-8, 8)) for m in ch) / 3
                env = np.minimum(1, _t(n) / 0.05) * np.minimum(1, (bar - _t(n)) / 0.1).clip(0)
                _add(harm, _lp(pad, 700 + 2600 * it) * env * (0.12 + 0.16 * it), t)
        elif style == "pop2":
            if pos % 4 == 0:
                _add(drums, kick, t, 0.95)
            if pos in (4, 12):
                _add(drums, clap, t, 0.75)
            if pos % 4 == 2:
                _add(drums, ohat, t, 0.8)
                _add(bass, _tri(_hz(ch[0] - 12), step16 * 2, 1.0), t, 0.9)
                for m in ch:
                    _add(harm, _epiano(_hz(m + 12), 0.35, 0.55), t)
            if pos % 2 == 1:
                _add(drums, hat, t, 0.45)
            if it > 0.3 and pos % 2 == 0:
                arp = [ch[0] + 24, ch[2] + 12, ch[1] + 24, ch[2] + 24]
                _add(mel, _square(_hz(arp[(pos // 2) % 4]), 0.18, 0.25, 0.4 + 0.2 * it, 0.07), t)
        elif style in CLEANISH:
            swing = step16 * 0.14 if pos % 4 == 2 else 0.0
            if pos in (0, 7, 10):
                _add(drums, soft_kick, t, 0.9 if pos == 0 else 0.65)
                _add(bass, sub(ch[0] - 12, step16 * (6 if pos == 0 else 3)), t, 1.0)
            if pos in (4, 12):
                _add(drums, snare, t, 0.8)
            if pos % 2 == 0:
                _add(drums, hat, t + swing, 0.6 if pos % 4 == 0 else 0.38)
            elif it > 0.75 and pos in (13, 15):
                _add(drums, hat, t + swing, 0.22)
            if pos == 0:
                for m in ch:
                    _add(harm, _epiano(_hz(m + 12), bar * 0.95, 0.42), t)
            if pos == 8 and barn % 2 == 1:
                for m in ch[1:]:
                    _add(harm, _epiano(_hz(m + 12), bar * 0.45, 0.22), t)
            if it > 0.55 and pos in (2, 6, 11, 14):
                top = ch[3] if len(ch) > 3 else ch[2]
                notes = [ch[2] + 12, ch[1] + 12, top + 12, ch[0] + 24]
                _add(mel, bell_pluck(notes[(2, 6, 11, 14).index(pos)], 0.5), t, 0.25 + 0.25 * it)
        else:  # chip2
            if pos in (0, 8):
                _add(drums, _kick(rng, 0.85, 190, 50), t)
            if pos in (4, 12):
                _add(drums, _noise_hit(rng, 0.14, 1500, 9000, 0.05, 0.7), t)
            if pos % 2 == 0:
                _add(drums, _noise_hit(rng, 0.04, 7000, 16000, 0.01, 0.25), t)
                _add(bass, _tri(_hz(ch[0] - 12 + (12 if pos % 4 == 2 else 0)), step16 * 2, 1.0), t, 0.9)
            pat = [ch[0], ch[1], ch[2], ch[1] + 12, ch[2] + 12, ch[1] + 12, ch[2], ch[1]]
            _add(mel, _square(_hz(pat[pos % 8] + 12), step16 * 0.95, 0.25, 0.45 + 0.3 * it, 0.05), t)
            if it > 0.45 and pos in (0, 6, 10):
                lead = [ch[2] + 24, ch[1] + 24, ch[0] + 24]
                _add(mel, _square(_hz(lead[[0, 6, 10].index(pos)]), step16 * 1.8, 0.5, 0.35, 0.12), t)
        t += step16
        s += 1

    # 엔딩 직전 라이저
    if anim_end - intro > 6:
        _add(fx, _riser(rng, 1.6) * 0.5, anim_end - 1.6)
    # 엔딩
    end_len = total - anim_end
    if end_len > 0.3:
        third = 4 if triumphant else 3
        root = tonic + (0 if style != "pop2" else 0)
        if style in CLEANISH:
            _add(fx, sfx("thud", rng), anim_end, 0.7)
        else:
            _add(fx, sfx("hit", rng), anim_end, 0.9)
        if style == "chip2":
            for i, m in enumerate((root, root + third, root + 7, root + 12, root + 12 + third, root + 19, root + 24)):
                _add(mel, _square(_hz(m + 12), 0.16 if i < 6 else 1.4, 0.5, 0.8, 0.1 if i < 6 else 0.7), anim_end + i * 0.08)
            _add(bass, _tri(_hz(root - 12), 1.6, 1.0), anim_end)
        else:
            n = int(min(end_len, 6) * SR); tt = _t(n)
            chord = (root - 12, root, root + third, root + 7, root + 12)
            pad = sum(_saw(_hz(m), n, rng, (-7, 7)) for m in chord) / len(chord)
            env = np.minimum(1, tt / 0.02) * np.exp(-tt / 2.2)
            _add(harm, _lp(pad, 2400) * env * 0.5, anim_end)
            _add(bass, b808(root - 12, 2.5), anim_end, 1.0)
            if style in ("pop2", *CLEANISH):
                for m in (root + 12, root + 12 + third, root + 19):
                    _add(harm, _epiano(_hz(m), 2.0, 0.7), anim_end)

    # 효과음
    for h in hits:
        kind = {"hype": "hit", "pop2": "ding", "chip2": "powerup", "clean": "ding", "lab": "ding", "receipt": "ding"}[style]
        _add(fx, sfx(kind, rng), h, 0.8)
    duck = np.zeros(N)
    for e in sfx_list or ():
        try:
            sig = sfx(e.get("type", "hit"), rng, e.get("dur"))
        except ValueError:
            continue
        _add(fx, sig, float(e["t"]), float(e.get("gain", 1.0)))
        if e.get("type") in DUCK:
            s0 = int(float(e["t"]) * SR)
            if 0 <= s0 < N:
                m = min(N - s0, int(0.6 * SR))
                duck[s0:s0 + m] = np.maximum(duck[s0:s0 + m], np.exp(-_t(m) / 0.22))

    music_mono = mel + harm + drums
    music = _reverb(music_mono, rng, 1.2, 0.14) + np.stack([_lp(bass, 600), _lp(bass, 600)]) * 0.85
    music *= (1 - 0.5 * duck)
    # 훅 구간(0~intro)은 비트 없음 → intro 에서 드롭
    fxs = _reverb(fx, rng, 0.9, 0.1)
    mix = music * 0.62 + fxs * 1.0
    mix *= np.minimum(1, np.arange(N) / (0.005 * SR))
    mix *= np.clip((N - np.arange(N)) / (0.6 * SR), 0, 1)
    peak = np.max(np.abs(mix)) + 1e-9
    mix = np.tanh(1.25 * mix / peak * 1.2)
    mix /= np.max(np.abs(mix)) + 1e-9
    return (mix * 0.92).astype(np.float32)
