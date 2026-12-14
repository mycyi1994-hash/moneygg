"""'종이 콜라주' 해설 쇼츠 배경음악 (mood 'paper') — 다큐 해설(Vox·미주일기류)의 '호기심' 그루브. 코드 작곡.

레시피: D단조 108bpm, i–VI–iv–V  (Dm(add9) · B♭maj7 · Gm7 · A7sus4→A7)
  - 마림바 오스티나토 (3-3-2 싱코페이션, A4~A5): 폰 스피커가 잘 내는 대역이라 음악의 '얼굴'
  - 펠트 피아노 화음(마디마다) · 둥근 베이스(+폰용 배음) · 부드러운 킥·림샷·셰이커 (붐뱁보다 가볍게)
  - 시계 째깍 (숨은 비밀 이야기의 긴장) · 첼레스타 '질문' 모티프 (훅·끝)
구간표(plan)는 Mystery Lab 과 같음 (shorts/media/mystery.py):
  hook    — 임팩트 + 피아노 화음 + 마림바·베이스 + 첼레스타 질문 + 시계 (0초부터 음악이 들리게)
  setup   — 마림바 + 베이스 + 가벼운 킥·림 + 시계          (groove = setup)
  build1  — + 피치카토 8분 뒷박 + 셰이커 16분, 킥이 바빠짐
  stop    — 정적 (뚝)
  tension — 드론 + 시계 + 심장박동 + 낮은 피아노 + 피치카토 뒷박·베이스 (폰에서도 긴장이 들리게)
  build2  — 4분 킥 + 마림바 16분, 마지막 마디 스네어 롤, 끝 3초 라이저, 마지막 0.5초 정적   (build = build2)
  drop    — 공개: 임팩트 + 낮은 피아노 덩어리 + 풀 그루브(박수)
  outro   — 피아노 + 첼레스타 + 시계, 끝에서 부드럽게 사라짐 (루프 아님)
"""

from __future__ import annotations

from .bgm import SR, _add, _bp, _hp, _hz, _kick, _lp, _reverb, _saw, _sweep_lp
from .mystery import _sections, heart, impact, shepard_riser, tick

BPM = 108
# (마림바 5음, 피치카토 4음, 베이스 근음, 피아노 화음)
CHORDS = [
    ((69, 74, 76, 77, 81), (62, 65, 69, 72), 38, (50, 57, 60, 64, 65)),     # Dm(add9)
    ((70, 74, 77, 81, 82), (58, 62, 65, 69), 34, (46, 53, 57, 62, 65)),     # B♭maj7
    ((67, 70, 74, 77, 79), (55, 58, 62, 65), 43, (43, 50, 53, 58, 62)),     # Gm7
    ((69, 73, 74, 76, 79), (57, 61, 64, 67), 33, (45, 52, 55, 61, 64)),     # A7sus4 → A7
]
MARIMBA_HITS = (0, 3, 6, 8, 11, 14)                    # 3-3-2 + 3-3-2 (16분 위치)
MARIMBA_TONES = ((1, 3, 2, 4, 3, 1), (0, 2, 4, 3, 2, 1))
CELESTA = [(0.0, 86), (0.5, 87), (1.0, 86), (2.0, 81)]  # 박 단위: D6 E♭6 D6 A5 ('비밀' 질문)
SEC = {   # mar 마림바(1=3-3-2, 2=16분) · pizz · bass · kick 패턴 · rim · shk 셰이커(2=8분,1=16분) · tick · heart · cel · gain
    "hook":    dict(mar=1, pizz=0, bass=1, kick=None, rim=0, shk=0, tick=1, heart=0, cel=1, gain=1.0),
    "setup":   dict(mar=1, pizz=0, bass=1, kick=(0, 10), rim=1, shk=2, tick=1, heart=0, cel=0, gain=1.0),
    "build1":  dict(mar=1, pizz=1, bass=1, kick=(0, 7, 10), rim=1, shk=1, tick=0, heart=0, cel=0, gain=1.05),
    "tension": dict(mar=0, pizz=1, bass=1, kick=None, rim=0, shk=0, tick=1, heart=1, cel=1, gain=0.9),
    "build2":  dict(mar=2, pizz=1, bass=1, kick=(0, 4, 8, 12), rim=1, shk=1, tick=0, heart=0, cel=0, gain=1.2),
    "drop":    dict(mar=1, pizz=1, bass=1, kick=(0, 7, 10), rim=2, shk=1, tick=0, heart=0, cel=0, gain=1.15),
    "outro":   dict(mar=3, pizz=0, bass=0, kick=None, rim=0, shk=0, tick=1, heart=0, cel=1, gain=0.9),
}
_CACHE: dict = {}


def _env(n, attack, decay):
    import numpy as np
    t = np.arange(n) / SR
    return np.minimum(1, t / max(attack, 1e-4)) * np.exp(-t / decay)


# ---------------------------------------------------------------- 악기 (음마다 한 번 만들어 재사용)
def marimba(m):
    """나무 건반: 기음 + 4배 배음(마림바 특유) + 10배 딸깍. A4~A5 면 배음이 2~3.5kHz 라 폰에서 또렷."""
    import numpy as np
    key = ("mar", m)
    if key not in _CACHE:
        n = int(0.9 * SR)
        t = np.arange(n) / SR
        f = _hz(m)
        x = (np.sin(2 * np.pi * f * t) * np.exp(-t / 0.32) + 0.45 * np.sin(2 * np.pi * 4 * f * t) * np.exp(-t / 0.07)
             + 0.12 * np.sin(2 * np.pi * 9.9 * f * t) * np.exp(-t / 0.012))
        _CACHE[key] = x * np.minimum(1, t / 0.0015) * 0.5
    return _CACHE[key]


def pizz(m):
    """현 피치카토: 1/k 배음, 높은 배음일수록 빨리 사라짐 + 살짝 어긋난 배음(현의 굵기)."""
    import numpy as np
    key = ("pizz", m)
    if key not in _CACHE:
        n = int(0.5 * SR)
        t = np.arange(n) / SR
        f = _hz(m)
        x = sum(np.sin(2 * np.pi * f * k * (1 + 0.0007 * k * k) * t) / k * np.exp(-t * (5 + 3.5 * k)) for k in range(1, 11))
        _CACHE[key] = _lp(x, 3500) * np.minimum(1, t / 0.003) * 0.55
    return _CACHE[key]


def felt_piano(m, dur):
    """펠트 피아노: 두 줄이 살짝 어긋나 맥놀이, 배음별 감쇠, 2.6kHz 로우패스 (부드럽게)."""
    import numpy as np
    key = ("pno", m, round(dur, 2))
    if key not in _CACHE:
        n = int(dur * SR)
        t = np.arange(n) / SR
        f = _hz(m)
        x = np.zeros(n)
        for k, amp in enumerate((1.0, 0.5, 0.3, 0.16, 0.09, 0.05, 0.03), start=1):
            dec = np.exp(-t / (1.8 / k ** 0.7))
            for c in (-0.9, 0.9):
                x += amp * np.sin(2 * np.pi * f * k * (1 + 0.0003 * k * k) * 2 ** (c / 1200) * t) * dec / 2
        x *= np.minimum(1, t / 0.006) * np.minimum(1, (dur - t) / 0.08).clip(0)
        _CACHE[key] = _lp(x, 3200) * 0.32
    return _CACHE[key]


def celesta(m):
    import numpy as np
    key = ("cel", m)
    if key not in _CACHE:
        n = int(1.6 * SR)
        t = np.arange(n) / SR
        f = _hz(m)
        x = np.sin(2 * np.pi * f * t) * np.exp(-t / 0.6) + 0.3 * np.sin(2 * np.pi * 4 * f * t) * np.exp(-t / 0.08)
        _CACHE[key] = x * np.minimum(1, t / 0.002) * 0.45
    return _CACHE[key]


def round_bass(rng, m, dur):
    """둥근 베이스 + 폰용 배음 층(찌그러뜨린 400Hz~2kHz, -12dB) — 폰에서도 '둥둥'이 느껴지게."""
    import numpy as np
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = _hz(m)
    x = (np.sin(2 * np.pi * f * t) + 0.4 * np.sin(2 * np.pi * 2 * f * t) + 0.15 * np.sin(2 * np.pi * 3 * f * t))
    x *= _env(n, 0.005, 0.3) * np.minimum(1, (dur - t) / 0.03).clip(0)
    return x + _bp(np.tanh(5 * x), 400, 2000) * 0.25


def rim(rng):
    import numpy as np
    n = int(0.12 * SR)
    t = np.arange(n) / SR
    tone = np.sin(2 * np.pi * 1750 * t) * np.exp(-t / 0.018)
    noise = _bp(rng.standard_normal(n), 2000, 7000) * np.exp(-t / 0.025)
    return (tone * 0.6 + noise * 0.8) * 0.6


def shaker(rng, accent):
    import numpy as np
    n = int(0.07 * SR)
    t = np.arange(n) / SR
    env = np.minimum(1, t / 0.008) * np.exp(-t / 0.022)
    return _bp(rng.standard_normal(n), 4200, 12000) * env * (0.5 if accent else 0.3)


def clap(rng):
    import numpy as np
    n = int(0.3 * SR)
    t = np.arange(n) / SR
    env = sum(np.exp(-np.clip(t - d, 0, None) / 0.012) * (t >= d) for d in (0, 0.011, 0.022)) / 3 + np.exp(-t / 0.08) * 0.5
    return _bp(rng.standard_normal(n), 900, 5000) * env * 0.8


def paper_swish(rng, dur=0.45):
    """종이가 옆으로 미끄러지는 '샤악': 1.2~7kHz 노이즈 + 바스락 떨림, 왼→오 (2×N). 70% 지점이 최고점."""
    import numpy as np
    n = int(dur * SR)
    t = np.arange(n) / SR
    pk = dur * 0.7
    x = _bp(rng.standard_normal(n), 1200, 7000)
    rustle = 0.55 + 0.45 * np.abs(_lp(rng.standard_normal(n), 40)) / 0.05
    env = np.where(t < pk, (t / pk) ** 2, np.exp(-(t - pk) / 0.07))
    x = x * env * np.clip(rustle, 0, 2) * 0.55
    pan = t / dur
    return np.stack([x * (1 - 0.6 * pan), x * (0.4 + 0.6 * pan)])


def paper_fx(kind: str, rng, dur=None):
    """종이 콜라주 전용 효과음 (모노). 없는 종류면 None → hype 효과음으로."""
    import numpy as np
    if kind == "slap":                                       # 종이가 '탁' 붙음: 짧은 종이 소리 + 낮은 '툭'
        n = int(0.18 * SR); t = np.arange(n) / SR
        paper = _bp(rng.standard_normal(n), 500, 4500) * np.exp(-t / 0.018)
        thump = np.sin(2 * np.pi * np.cumsum(70 + 90 * np.exp(-t / 0.02)) / SR) * np.exp(-t / 0.06)
        return np.tanh(1.5 * (paper * 0.9 + thump * 0.8)) * 0.8
    if kind == "rip":                                        # 종이 찢어짐: 거친 잡음 + 섬유가 뜯기는 딱딱 소리
        d = dur or 0.55; n = int(d * SR); t = np.arange(n) / SR
        env = np.minimum(1, t / 0.03) * np.exp(-np.maximum(0, t - d * 0.6) / 0.06)
        crack = (rng.random(n) < 0.012).astype(float) * rng.standard_normal(n) * 3
        x = _bp(rng.standard_normal(n) * (0.6 + 0.4 * np.abs(np.sin(t * 90))) + crack, 900, 7000) * env
        return x * 0.9
    if kind == "scribble":                                   # 마커로 슥슥 동그라미
        d = dur or 0.45; n = int(d * SR); t = np.arange(n) / SR
        am = 0.5 + 0.5 * np.abs(np.sin(2 * np.pi * 7 * t))
        return _bp(rng.standard_normal(n), 2200, 7500) * am * np.minimum(1, t / 0.02) * np.minimum(1, (d - t) / 0.05) * 0.55
    if kind == "chalk":                                      # 분필로 칠판에 씀 (사각사각)
        d = dur or 0.6; n = int(d * SR); t = np.arange(n) / SR
        am = (0.4 + 0.6 * (np.sin(2 * np.pi * 11 * t) > 0)) * np.minimum(1, t / 0.02) * np.minimum(1, (d - t) / 0.06)
        return _bp(rng.standard_normal(n), 1800, 6000) * am * 0.45
    if kind == "shutter":                                    # 사진기 '찰칵'
        n = int(0.16 * SR); x = np.zeros(n)
        for t0, g in ((0.0, 1.0), (0.07, 0.7)):
            m = int(0.02 * SR); s0 = int(t0 * SR)
            x[s0:s0 + m] += _bp(rng.standard_normal(m), 1500, 8000) * np.exp(-np.arange(m) / SR / 0.004) * g
        return x * 1.2
    if kind == "clang":                                      # 쇠창살 '쾅'
        n = int(1.0 * SR); t = np.arange(n) / SR
        x = sum(np.sin(2 * np.pi * f * t) * np.exp(-t / dd) * a for f, dd, a in ((233, 0.5, 0.6), (541, 0.35, 0.5), (1170, 0.22, 0.4), (2210, 0.12, 0.3), (3650, 0.06, 0.2)))
        x[: int(0.01 * SR)] += _hp(rng.standard_normal(int(0.01 * SR)), 2000) * 0.8
        return np.tanh(1.3 * x) * 0.8
    if kind == "poof":                                       # 펑 하고 사라짐
        n = int(0.3 * SR); t = np.arange(n) / SR
        return _lp(rng.standard_normal(n), 1800) * np.minimum(1, t / 0.01) * np.exp(-t / 0.08) * 0.8
    if kind == "crunch":                                     # 와삭 (한 입)
        n = int(0.28 * SR); t = np.arange(n) / SR
        bits = (rng.random(n) < 0.03).astype(float) * rng.standard_normal(n) * 2
        return _bp(rng.standard_normal(n) * 0.4 + bits, 900, 6500) * np.exp(-t / 0.09) * 0.9
    if kind == "crumple":                                    # 종이 구기는 소리: 바스락 딱딱 소리가 촘촘히 (0.6초)
        d = dur or 0.6; n = int(d * SR); t = np.arange(n) / SR
        dens = 0.02 + 0.05 * np.sin(np.pi * np.clip(t / d, 0, 1))
        bits = (rng.random(n) < dens).astype(float) * rng.standard_normal(n) * 2.2
        body = _bp(rng.standard_normal(n), 700, 3500) * 0.25 * np.sin(np.pi * np.clip(t / d, 0, 1))
        return (_bp(bits, 1500, 9000) + body) * 0.8
    if kind == "flame":                                      # 불이 확 붙어 타오름: 낮은 '화르륵' + 타닥타닥
        d = dur or 1.0; n = int(d * SR); t = np.arange(n) / SR
        env = np.minimum(1, t / 0.12) * np.exp(-np.maximum(0, t - d * 0.6) / 0.15)
        roar = _lp(rng.standard_normal(n), 900) * (0.7 + 0.3 * np.sin(2 * np.pi * 7 * t)) * env
        crack = (rng.random(n) < 0.004).astype(float) * rng.standard_normal(n) * 4 * env
        return roar * 1.4 + _bp(crack, 1200, 8000) * 0.8
    if kind == "page":                                       # 책장 넘김: 짧은 '샥' + 끝에 '팔락'
        d = dur or 0.45; n = int(d * SR); t = np.arange(n) / SR
        sw = _bp(rng.standard_normal(n), 1500, 8000) * np.where(t < d * 0.7, (t / (d * 0.7)) ** 1.5, np.exp(-(t - d * 0.7) / 0.04)) * 0.6
        flap = np.zeros(n); m = int(0.05 * SR); s0 = int(d * 0.68 * SR)
        flap[s0:s0 + m] = _bp(rng.standard_normal(m), 300, 2500)[: max(0, min(m, n - s0))] * np.exp(-np.arange(m) / SR / 0.012)[: max(0, min(m, n - s0))]
        return sw + flap * 1.2
    if kind == "type":                                       # 타자기 '타닥타닥' (dur 동안, 끝에 띵 없음)
        d = dur or 0.8; n = int(d * SR); x = np.zeros(n)
        k = 0.0
        while k < d - 0.02:
            m = int(0.04 * SR); s0 = int(k * SR); tt = np.arange(m) / SR
            clack = _bp(rng.standard_normal(m), 1800, 7000) * np.exp(-tt / 0.006) + np.sin(2 * np.pi * 190 * tt) * np.exp(-tt / 0.018) * 0.6
            e = min(m, n - s0); x[s0:s0 + e] += clack[:e] * (0.7 + 0.3 * rng.random())
            k += 0.055 + 0.04 * rng.random()
        return x * 0.9
    if kind == "twinkle":                                    # 반짝 (작은 종 세 개가 위로: 다이아몬드·금빛)
        n = int(1.2 * SR); x = np.zeros(n)
        for i, f in enumerate((2637, 3136, 3951)):
            s0 = int(i * 0.06 * SR); tt = np.arange(n - s0) / SR
            x[s0:] += np.sin(2 * np.pi * f * tt) * np.exp(-tt / 0.35) * (0.7 - 0.15 * i) + 0.3 * np.sin(2 * np.pi * f * 2.01 * tt) * np.exp(-tt / 0.12)
        return x * 0.45
    if kind == "ding":                                       # 타자기 줄 끝 '띵'
        n = int(0.9 * SR); t = np.arange(n) / SR
        return (np.sin(2 * np.pi * 2350 * t) * np.exp(-t / 0.35) + 0.4 * np.sin(2 * np.pi * 5900 * t) * np.exp(-t / 0.12)) * 0.6
    if kind == "pin":                                        # 압정 '톡'
        n = int(0.12 * SR); t = np.arange(n) / SR
        return (_bp(rng.standard_normal(n), 2000, 7000) * np.exp(-t / 0.004) + np.sin(2 * np.pi * 420 * t) * np.exp(-t / 0.02) * 0.5) * 0.9
    if kind == "projector":                                  # 옛 영사기 '따르르르' (dur 동안)
        d = dur or 1.2; n = int(d * SR); t = np.arange(n) / SR
        clicks = (np.sin(2 * np.pi * 24 * t) > 0.92).astype(float)
        return _bp(clicks * rng.standard_normal(n) + rng.standard_normal(n) * 0.08, 1000, 6000) * np.minimum(1, t / 0.1) * np.minimum(1, (d - t) / 0.2) * 0.7
    if kind == "propeller":                                  # 작은 프로펠러 비행기 '부우웅' (dur 동안, 다가왔다 멀어짐)
        d = dur or 3.0; n = int(d * SR); t = np.arange(n) / SR
        f0 = 92 * (1 + 0.05 * np.cos(np.pi * t / d))                 # 지나가며 살짝 낮아짐
        ph = 2 * np.pi * np.cumsum(f0) / SR
        engine = sum(np.sin(k * ph) / k for k in range(1, 9))
        blade = 0.55 + 0.45 * np.sin(2 * np.pi * 31 * t) ** 2       # 날개가 도는 '부르르'
        wind = _bp(rng.standard_normal(n), 400, 2500) * 0.25
        env = np.sin(np.pi * np.clip(t / d, 0, 1)) ** 0.8
        return np.tanh(1.2 * (engine * 0.35 * blade + wind)) * env * 0.8
    if kind == "sizzle":                                     # 철판 위 고기 '치이익' + 기름 튐 (dur 동안)
        d = dur or 2.0; n = int(d * SR); t = np.arange(n) / SR
        hiss = _bp(rng.standard_normal(n), 3000, 9500) * (0.6 + 0.4 * np.clip(_lp(np.abs(rng.standard_normal(n)), 3) / 0.3, 0, 2))
        pops = (rng.random(n) < 0.0012).astype(float) * rng.standard_normal(n) * 4
        env = np.minimum(1, t / 0.15) * np.minimum(1, (d - t) / 0.3)
        return (hiss * 0.35 + _bp(pops, 2000, 8000) * 0.6) * env
    if kind == "phone":                                      # 옛날 전화벨 '따르르릉' 두 번 (약 2.6초)
        n = int(2.6 * SR); t = np.arange(n) / SR
        bell = np.sin(2 * np.pi * 1020 * t) + 0.7 * np.sin(2 * np.pi * 1310 * t) + 0.3 * np.sin(2 * np.pi * 2550 * t)
        trem = (np.sin(2 * np.pi * 20 * t) > 0).astype(float)        # 망치가 두 종을 번갈아 침
        gate = ((t % 1.4) < 0.9).astype(float)                       # 울림 0.9초 · 쉼 0.5초
        return bell * trem * gate * np.exp(-(t % 1.4) / 2.0) * 0.45
    if kind == "crowd":                                      # 사람들 웅성웅성 (dur 동안, 낮게 깔림)
        d = dur or 3.0; n = int(d * SR); t = np.arange(n) / SR
        x = np.zeros(n)
        for _ in range(10):                                          # 목소리 10개: 음절처럼 끊기는 포먼트 잡음
            f1, f2 = 450 + 400 * rng.random(), 1200 + 1300 * rng.random()
            syl = _lp((np.sin(2 * np.pi * (3 + 3 * rng.random()) * t + rng.random() * 6) > 0.2).astype(float), 12)
            voice = _bp(rng.standard_normal(n), f1 * 0.8, f1 * 1.25) + 0.6 * _bp(rng.standard_normal(n), f2 * 0.85, f2 * 1.2)
            x += voice * syl * (0.5 + 0.5 * rng.random())
        env = np.minimum(1, t / 0.4) * np.minimum(1, (d - t) / 0.5)
        return x / 10 * env * 1.5
    # ---- 실사 다큐(cine)용 '사운드 모먼트' (2026-10, 폰지 본편)
    if kind == "gavel":                                      # 판사 망치 '탕! 탕!' (나무가 울리는 두 번)
        n = int(0.9 * SR); x = np.zeros(n)
        for t0, g in ((0.0, 1.0), (0.24, 0.8)):
            m = int(0.5 * SR); s0 = int(t0 * SR); tt = np.arange(m) / SR
            knock = _bp(rng.standard_normal(m), 900, 4500) * np.exp(-tt / 0.006) * 1.3
            body = sum(np.sin(2 * np.pi * f * tt) * np.exp(-tt / dd) * a for f, dd, a in ((165, 0.07, 1.0), (430, 0.05, 0.6), (980, 0.035, 0.4), (1720, 0.02, 0.25)))
            e = min(m, n - s0); x[s0:s0 + e] += (knock + body)[:e] * g
        return np.tanh(1.4 * x) * 0.85
    if kind == "telegraph":                                  # 전신기 '딱 딱딱 딱' (dur 동안 모스 부호)
        d = dur or 1.4; n = int(d * SR); x = np.zeros(n)
        k = 0.02
        while k < d - 0.25:
            hold = 0.06 if rng.random() < 0.6 else 0.18             # 점 · 선
            for tk, g in ((k, 1.0), (k + hold, 0.55)):              # 누를 때 · 뗄 때
                m = int(0.03 * SR); s0 = int(tk * SR); tt = np.arange(m) / SR
                c = _bp(rng.standard_normal(m), 2500, 7000) * np.exp(-tt / 0.0025) + np.sin(2 * np.pi * 1150 * tt) * np.exp(-tt / 0.007) * 0.5
                e = min(m, n - s0); x[s0:s0 + e] += c[:e] * g
            k += hold + (0.07 if rng.random() < 0.7 else 0.2)
        return x * 0.8
    if kind == "shiphorn":                                   # 증기선 뱃고동 '부우웅' (멀리서, 약 2.6초)
        d = dur or 2.6; n = int(d * SR); t = np.arange(n) / SR
        f0 = 98 * (1 + 0.004 * np.sin(2 * np.pi * 4.5 * t))
        ph = 2 * np.pi * np.cumsum(f0) / SR
        x = sum(np.sin(k * ph) / k ** 0.8 for k in range(1, 10))
        env = np.minimum(1, t / 0.25) * np.clip((d - t) / 0.7, 0, 1)
        return _lp(np.tanh(0.8 * x), 1600) * env * 0.5
    if kind == "clock":                                      # 벽시계 '똑딱' (dur 동안 1초에 두 번)
        d = dur or 2.0; n = int(d * SR); x = np.zeros(n)
        k, hi = 0.0, True
        while k < d - 0.06:
            tk = tick(rng, hi) * 0.8; s0 = int(k * SR); e = min(len(tk), n - s0)
            x[s0:s0 + e] += tk[:e]; k += 0.5; hi = not hi
        return x
    if kind == "heartbeat":                                  # 심장 '쿵-쿵' (dur 동안, 1초에 한 번)
        d = dur or 2.0; n = int(d * SR); x = np.zeros(n)
        k = 0.0
        while k < d - 0.4:
            for off, v in ((0.0, 1.0), (0.22, 0.7)):
                h = heart(rng, v); s0 = int((k + off) * SR); e = min(len(h), n - s0)
                if e > 0:
                    x[s0:s0 + e] += h[:e]
            k += 1.0
        return x * 0.9
    # ---- 환경음 (장면 내내 낮게 깔리는 소리, dur 동안 · 앞뒤 부드럽게). 비트의 amb=("종류", 크기) 로 씀
    if kind in AMB:
        d = dur or 4.0
        n = int(d * SR)
        x = AMB[kind](rng, n, np.arange(n) / SR)
        fade = min(0.8, d / 4)
        t = np.arange(n) / SR
        return x * np.minimum(1, t / fade) * np.clip((d - t) / fade, 0, 1)
    if kind == "roll":                                       # 숫자 촤라락 (빠른 째깍)
        d = dur or 0.6; n = int(d * SR); x = np.zeros(n)
        k = 0.0
        while k < d:
            tk = tick(rng, True) * 0.7
            s0 = int(k * SR); m = min(len(tk), n - s0)
            x[s0:s0 + m] += tk[:m]
            k += 0.035 + 0.05 * (k / d) ** 2                       # 점점 느려짐
        return x
    return None


# ---------------------------------------------------------------- 환경음 만들기 (mono, 길이 n). 모두 '작게 깔리는' 소리
def _clicks(rng, n, rate, make, jitter=1.0):
    """초당 rate 번쯤 무작위로 make(rng) 소리를 찍음."""
    import numpy as np
    x = np.zeros(n)
    t = rng.random() / rate
    while t < n / SR:
        sig = make(rng)
        s0 = int(t * SR)
        m = min(len(sig), n - s0)
        x[s0:s0 + m] += sig[:m]
        t += (0.35 + jitter * rng.random() * 1.3) / rate
    return x


def _cat(*xs):
    """길이가 다른 소리들을 앞에서부터 겹쳐 더함."""
    import numpy as np
    out = np.zeros(max(len(x) for x in xs))
    for x in xs:
        out[:len(x)] += x
    return out


def _ping(rng, f, dec, amp=1.0):
    import numpy as np
    m = int(dec * 6 * SR)
    t = np.arange(m) / SR
    return (np.sin(2 * np.pi * f * t) + 0.5 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t / dec * 2)) * np.exp(-t / dec) * amp


def _murmur(rng, n, t, voices=8, rate=4.0):
    import numpy as np
    x = np.zeros(n)
    for _ in range(voices):
        f1, f2 = 420 + 380 * rng.random(), 1150 + 1200 * rng.random()
        syl = _lp((np.sin(2 * np.pi * (rate * (0.7 + 0.6 * rng.random())) * t + rng.random() * 6) > 0.25).astype(float), 10)
        v = _bp(rng.standard_normal(n), f1 * 0.8, f1 * 1.25) + 0.5 * _bp(rng.standard_normal(n), f2 * 0.85, f2 * 1.2)
        x += v * syl * (0.4 + 0.6 * rng.random())
    return x / voices


def _amb_wind(rng, n, t):
    import numpy as np
    gust = np.clip(0.55 + 0.45 * np.sin(2 * np.pi * 0.11 * t + rng.random() * 6) * np.sin(2 * np.pi * 0.047 * t + 1), 0.08, 1)
    base = _bp(rng.standard_normal(n), 140, 1100) * gust
    whistle = _bp(rng.standard_normal(n), 620, 820) * gust ** 3 * 0.6
    return (base + whistle) * 2.2


def _amb_sea(rng, n, t):
    import numpy as np
    cyc = 6.5 + rng.random()
    ph = (t / cyc + rng.random()) % 1
    surge = np.where(ph < 0.35, (ph / 0.35) ** 1.5, np.exp(-(ph - 0.35) / 0.22))
    rumble = _lp(rng.standard_normal(n), 450) * (0.35 + 0.65 * surge)
    fizz = _bp(rng.standard_normal(n), 1800, 7500) * np.clip(surge - 0.15, 0, 1) * 0.6
    return (rumble * 1.6 + fizz) * 1.4


def _amb_mine(rng, n, t):
    """광산: 멀리서 곡괭이 '깡' (쇠·돌) + 낮은 웅웅 + 가끔 돌 부스러기."""
    import numpy as np
    pick = _clicks(rng, n, 1.6, lambda r: _cat(_ping(r, 1900 + 1500 * r.random(), 0.03 + 0.04 * r.random(), 0.5 + 0.5 * r.random()),
                                               _lp(r.standard_normal(int(0.03 * SR)), 900) * 1.4))
    rumble = _lp(rng.standard_normal(n), 160) * 0.9
    rubble = _clicks(rng, n, 0.25, lambda r: _bp(r.standard_normal(int(0.5 * SR)), 900, 5000) * np.exp(-np.arange(int(0.5 * SR)) / SR / 0.15)
                     * (r.random(int(0.5 * SR)) < 0.08) * 3)
    return _lp(pick, 5000) * 0.55 + rumble + rubble * 0.4


def _amb_street(rng, n, t):
    """옛 거리: 웅성웅성 + 마차 바퀴 덜컹 + 말발굽 '따각따각' (가끔)."""
    import numpy as np
    clop = lambda r: _bp(r.standard_normal(int(0.04 * SR)), 500, 1600) * np.exp(-np.arange(int(0.04 * SR)) / SR / 0.008) * 2   # noqa: E731
    hooves = np.zeros(n)
    k = rng.random() * 2
    while k < n / SR - 0.5:                                          # 2~3초 지나가는 말 한 마리씩
        for q in range(int(4 + 4 * rng.random())):
            for dd in (0.0, 0.11):
                s0 = int((k + q * 0.42 + dd) * SR)
                c = clop(rng)
                m = min(len(c), n - s0)
                if m > 0:
                    hooves[s0:s0 + m] += c[:m] * (0.6 + 0.4 * rng.random())
        k += 4 + 5 * rng.random()
    wheels = _lp(rng.standard_normal(n), 300) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.2 * t))
    return _murmur(rng, n, t, 7, 3.5) * 1.6 + hooves * 0.5 + wheels * 0.5


def _amb_office(rng, n, t):
    """옛 사무실: 타자기 몇 대 (띄엄띄엄) + 웅성 + 종이 넘김."""
    import numpy as np

    def burst(r):
        d = 0.6 + 1.4 * r.random()
        return paper_fx("type", r, d) * 0.6
    return _clicks(rng, n, 0.6, burst) + _murmur(rng, n, t, 5, 3.0) * 1.1 + _lp(rng.standard_normal(n), 300) * 0.15


def _amb_rain(rng, n, t):
    import numpy as np
    hiss = _bp(rng.standard_normal(n), 700, 8000) * 0.5
    drops = _bp((rng.random(n) < 0.004) * rng.standard_normal(n) * 3, 1500, 6000)
    return hiss + drops


def _amb_bells(rng, n, t):
    """교회 종 (결혼식): 내려가는 네 음을 0.62초마다 차례로, 맥놀이 배음."""
    import numpy as np
    x = np.zeros(n)
    notes = (79, 77, 76, 72)                                          # G5 F5 E5 C5
    k, i = 0.1, 0
    while k < n / SR:
        f = _hz(notes[i % 4] - 12)
        m = int(3.0 * SR)
        tt = np.arange(m) / SR
        b = sum(a * np.sin(2 * np.pi * f * r * tt) * np.exp(-tt / dd) for r, a, dd in
                ((0.5, 0.5, 2.0), (1.0, 1.0, 1.6), (1.19, 0.5, 1.0), (1.5, 0.35, 0.8), (2.0, 0.4, 0.6), (2.74, 0.2, 0.35)))
        s0 = int(k * SR)
        e = min(m, n - s0)
        x[s0:s0 + e] += b[:e] * (0.8 + 0.2 * rng.random())
        k += 0.62
        i += 1
    return x * 0.35


def _amb_cheer(rng, n, t):
    import numpy as np
    swell = np.clip(np.sin(np.pi * np.clip(t / (n / SR), 0, 1)) * 1.3, 0, 1)
    voices = _murmur(rng, n, t, 12, 7.0) * 2.0
    claps = _clicks(rng, n, 18, lambda r: _bp(r.standard_normal(int(0.03 * SR)), 900, 5000) * np.exp(-np.arange(int(0.03 * SR)) / SR / 0.007))
    return (voices + claps * 0.5) * swell


def _amb_ticker(rng, n, t):
    """주식 시세 테이프 기계: 빠른 딸깍 (뭉텅이로) + 종이 테이프 사각거림."""
    import numpy as np
    on = (np.sin(2 * np.pi * 0.35 * t + rng.random() * 6) > -0.2).astype(float)
    clk = (np.sin(2 * np.pi * 15 * t) > 0.96).astype(float) * on
    clicks = _bp(clk * rng.standard_normal(n), 1500, 6500) * 2.5
    tape = _bp(rng.standard_normal(n), 2500, 7000) * on * 0.12
    return clicks + tape


def _amb_birds(rng, n, t):
    import numpy as np

    def chirp(r):
        m = int((0.05 + 0.1 * r.random()) * SR)
        tt = np.arange(m) / SR
        f0 = 2600 + 2400 * r.random()
        f = f0 * (1 + 0.35 * np.sin(np.pi * tt / tt[-1]) * (1 if r.random() < 0.5 else -1))
        return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * tt / tt[-1]) * 0.6
    x = _clicks(rng, n, 2.2, lambda r: np.concatenate([chirp(r), np.zeros(int(0.04 * SR)), chirp(r)]))
    return x + _lp(rng.standard_normal(n), 400) * 0.05


def _amb_machine(rng, n, t):
    """공장 기계: 0.8초마다 '철컥' + 낮은 웅 (60Hz 배음) + 쉭."""
    import numpy as np
    hum = sum(np.sin(2 * np.pi * 60 * k * t) / k for k in range(1, 7)) * 0.12
    clank = np.zeros(n)
    k = 0.2
    while k < n / SR:
        s0 = int(k * SR)
        c = _cat(_ping(rng, 700 + 200 * rng.random(), 0.06, 0.7), _ping(rng, 1650, 0.03, 0.4))
        m = min(len(c), n - s0)
        clank[s0:s0 + m] += c[:m]
        k += 0.8
    return hum + clank * 0.6 + _bp(rng.standard_normal(n), 3000, 8000) * 0.06


def _amb_market(rng, n, t):
    import numpy as np
    coins = _clicks(rng, n, 0.7, lambda r: _cat(*[_ping(r, 3000 + 2500 * r.random(), 0.04, 0.4) for _ in range(3)]))
    return _murmur(rng, n, t, 9, 4.0) * 1.7 + coins * 0.35


def _amb_train(rng, n, t):
    import numpy as np
    x = np.zeros(n)
    k = 0.1
    while k < n / SR:
        for dd in (0.0, 0.16):
            s0 = int((k + dd) * SR)
            c = _lp(rng.standard_normal(int(0.06 * SR)), 900) * np.exp(-np.arange(int(0.06 * SR)) / SR / 0.015) * 2
            m = min(len(c), n - s0)
            if m > 0:
                x[s0:s0 + m] += c[:m]
        k += 0.95
    return x * 0.6 + _lp(rng.standard_normal(n), 220) * 0.7


def _amb_fire(rng, n, t):
    import numpy as np
    crack = (rng.random(n) < 0.002).astype(float) * rng.standard_normal(n) * 4
    return _lp(rng.standard_normal(n), 600) * 0.4 + _bp(crack, 1200, 8000) * 0.7


def _amb_room(rng, n, t):
    return _lp(rng.standard_normal(n), 380) * 0.35


def _amb_press(rng, n, t):
    """1920년대 윤전기·인쇄기: 1초에 두 번 남짓 '철컥' + 낮은 '웅' + 종이 사각거림."""
    import numpy as np
    x = np.zeros(n)
    per = 0.44
    k = 0.0
    while k < n / SR:
        m = int(0.12 * SR); s0 = int(k * SR); tt = np.arange(m) / SR
        clank = _bp(rng.standard_normal(m), 1400, 5200) * np.exp(-tt / 0.012) * 0.9 + np.sin(2 * np.pi * 85 * tt) * np.exp(-tt / 0.05) * 0.8
        e = min(m, n - s0)
        if e > 0:
            x[s0:s0 + e] += clank[:e] * (0.75 + 0.25 * rng.random())
        k += per * (0.97 + 0.06 * rng.random())
    whirr = _bp(rng.standard_normal(n), 180, 700) * (0.5 + 0.5 * np.sin(2 * np.pi * (1 / per) * t) ** 2) * 0.25
    hiss = _bp(rng.standard_normal(n), 3000, 8000) * 0.05
    return x + whirr + hiss


AMB = {"wind": _amb_wind, "sea": _amb_sea, "mine": _amb_mine, "street": _amb_street, "office": _amb_office,
       "rain": _amb_rain, "bells": _amb_bells, "cheer": _amb_cheer, "ticker": _amb_ticker, "birds": _amb_birds,
       "machine": _amb_machine, "market": _amb_market, "train": _amb_train, "fire": _amb_fire, "room": _amb_room,
       "press": _amb_press}


# ---------------------------------------------------------------- 작곡
def compose_paper(total: float, plan: list[dict] | None = None, sfx_list=(), seed: int = 21):
    """스테레오 (2, N) float32. 구간표대로 연주하고 장면 효과음(sfx_list)도 섞음."""
    import numpy as np
    from scipy.ndimage import uniform_filter1d

    from .hype import sfx as hype_sfx

    rng = np.random.default_rng(seed)
    N = int(total * SR)
    beat = 60 / BPM
    step = beat / 4
    bar = beat * 4
    secs = _sections(plan, total)
    bus = {k: np.zeros(N) for k in ("mar", "pizz", "pno", "bass", "kick", "rim", "shk", "tickL", "tickR", "cel", "heart")}
    fx = np.zeros((2, N))
    gate = np.ones(N)
    duck = np.zeros(N)

    def silence(a, b):
        a, b = max(0, int(a * SR)), min(N, int(b * SR))
        if b > a:
            gate[a:b] = 0

    def both(sig, t0, gain=1.0):
        _add(fx[0], sig, t0, gain)
        _add(fx[1], sig, t0, gain)

    barn = 0
    for si, s in enumerate(secs):
        k = s["kind"]
        if k == "stop":
            silence(s["t"], s["en"])
            continue
        cfg = SEC.get(k, SEC["setup"])
        nxt = secs[si + 1]["kind"] if si + 1 < len(secs) else None
        end = s["en"]
        if k == "build2" and nxt == "drop":
            silence(end - 0.5, end)                                 # 공개 직전 0.5초 정적
            r0 = max(s["t"], end - 3.5)
            if end - 0.5 - r0 > 0.3:
                both(shepard_riser(rng, end - 0.5 - r0), r0, 0.7)
        j = 0
        t = s["t"]
        while t < end - 1e-6:
            pos = j % 16
            if pos == 0 and j:
                barn += 1
            mar5, pz4, root, pno = CHORDS[0] if k == "outro" else CHORDS[barn % 4]
            g = cfg["gain"]
            last_bar = end - t < bar
            # 마림바
            if cfg["mar"] == 1 and pos in MARIMBA_HITS:
                tone = MARIMBA_TONES[barn % 2][MARIMBA_HITS.index(pos)]
                _add(bus["mar"], marimba(mar5[tone]), t, g * (1.0 if pos in (0, 8) else 0.8))
            elif cfg["mar"] == 2 and pos % 2 == 0:
                tone = (0, 2, 4, 3, 1, 3, 2, 4)[(j // 2) % 8]
                _add(bus["mar"], marimba(mar5[tone] + (12 if last_bar and pos >= 8 else 0)), t, g * (1.0 if pos % 4 == 0 else 0.75))
            elif cfg["mar"] == 3 and pos in (0, 6):
                _add(bus["mar"], marimba(mar5[1 if pos == 0 else 3]), t, 0.7)
            # 피치카토 (8분 뒷박)
            if cfg["pizz"] and pos % 4 == 2:
                _add(bus["pizz"], pizz(pz4[(pos // 4 + barn) % 4]), t, g)
            # 베이스: 1박 + 2박 뒤 8분 + 4박 (옥타브)
            if cfg["bass"] and pos in (0, 6, 12):
                m = root + (12 if pos == 12 else 0)
                _add(bus["bass"], round_bass(rng, m, step * (5 if pos == 0 else 3)), t, g)
            # 킥 / 림·박수 / 셰이커
            if cfg["kick"] and pos in cfg["kick"]:
                _add(bus["kick"], _kick(rng, 0.9 if pos == 0 else 0.7, 130, 50), t, g)
            if cfg["rim"] and pos in (4, 12):
                _add(bus["rim"], rim(rng), t, g)
                if cfg["rim"] == 2:
                    _add(bus["rim"], clap(rng), t, g * 0.8)
            if k == "build2" and last_bar and pos >= 8:              # 스네어 롤 (점점 크게)
                _add(bus["rim"], rim(rng), t, g * (0.4 + 0.5 * (pos - 8) / 8))
            if cfg["shk"] and pos % cfg["shk"] == 0:
                _add(bus["shk"], shaker(rng, pos % 4 == 2), t, g)
            # 시계 째깍·똑 (8분)
            if cfg["tick"] and pos % 2 == 0:
                hi = pos % 4 == 0
                x = tick(rng, hi)
                _add(bus["tickL"], x * (1.0 if hi else 0.65), t, 1.0)
                _add(bus["tickR"], x * (0.65 if hi else 1.0), t, 1.0)
            # 심장박동 (1·3박)
            if cfg["heart"] and pos in (0, 8):
                _add(bus["heart"], heart(rng), t, g)
                _add(bus["heart"], heart(rng, 0.5), t + 2 * step, g)
            # 피아노 화음 (마디마다) / 긴장 구간은 낮은 근음만
            if pos == 0:
                if k == "tension":
                    for m in (pno[0] - 12, pno[0]):
                        _add(bus["pno"], felt_piano(m, bar), t, 0.9)
                else:
                    for i, m in enumerate(pno):
                        _add(bus["pno"], felt_piano(m, bar), t + i * 0.012, (0.75 if k in ("setup", "build1") else 1.0) * g)
            # 첼레스타 '질문' 모티프 (두 마디에 한 번)
            if cfg["cel"] and pos == 0 and (j // 16) % 2 == 0:
                for b_at, m in CELESTA:
                    _add(bus["cel"], celesta(m), t + b_at * beat, 0.9)
            j += 1
            t = s["t"] + j * step
        # 구간 시작 효과
        if k == "hook":
            both(impact(rng, 0.9), s["t"])
            duck[int(s["t"] * SR): int((s["t"] + 0.25) * SR)] = 1
        if k == "drop":
            both(impact(rng, 1.0), s["t"])
            for m in (26, 38, 45):                                   # 낮은 피아노 덩어리 '쾅'
                _add(bus["pno"], felt_piano(m, 2.4), s["t"], 1.6)
            duck[int(s["t"] * SR): int((s["t"] + 0.25) * SR)] = 1
        if k == "tension":
            both(impact(rng, 0.45), s["t"])

    # 드론 (아주 작게 늘 깔림): D2·A2 톱니 로우패스 500Hz + 공기
    tt = np.arange(N) / SR
    dr = sum(_saw(_hz(m), N, rng, (-6, 6)) for m in (38, 45)) / 2
    dr = _sweep_lp(dr, lambda s: 500 + 150 * np.sin(2 * np.pi * 0.07 * s)) * np.minimum(1, tt / 0.05)
    air = _bp(rng.standard_normal(N), 5000, 9000) * 0.02
    drone = dr * 0.08 + air

    # 장면 효과음
    for e in sfx_list or ():
        typ, t0, gn = e.get("type", "hit"), float(e["t"]), float(e.get("gain", 1.0))
        if typ in ("whoosh", "swoosh"):
            d = e.get("dur") or 0.45
            w = paper_swish(rng, d)
            _add(fx[0], w[0], t0 - d * 0.7, gn)                      # 최고점이 컷에 오게
            _add(fx[1], w[1], t0 - d * 0.7, gn)
            continue
        if typ in ("hit", "thud", "boom"):
            if t0 < 0.05:
                continue                                             # 0초 임팩트는 hook 이 이미 냄
            both(impact(rng, 0.65), t0, gn)
            duck[int(t0 * SR): int((t0 + 0.25) * SR)] = 1
            continue
        sig = paper_fx(typ, rng, e.get("dur"))
        if sig is not None:
            sig = sig / max(1.0, float(np.max(np.abs(sig))) / 0.9)      # 효과음끼리 크기를 맞춤
        if sig is None:
            try:
                sig = hype_sfx(typ, rng, e.get("dur"))
            except ValueError:
                continue
        both(sig, t0, gn * 0.8)

    # ---- 믹스
    g = uniform_filter1d(gate, int(0.005 * SR))
    dk = 1 - (1 - 10 ** (-4 / 20)) * uniform_filter1d(duck, int(0.03 * SR))
    mono = (bus["mar"] * 0.62 + bus["pizz"] * 0.4 + bus["pno"] * 0.5 + bus["bass"] * 0.34 + bus["kick"] * 0.32
            + bus["rim"] * 0.34 + bus["shk"] * 0.34 + bus["heart"] * 0.45 + drone)       # 저역은 폰에서 안 들리니 덜고 중고역을 살림
    mar_d = np.zeros(N)
    _add(mar_d, bus["mar"] * 0.62 * 0.28, beat * 0.75)               # 점8분 딜레이 (오른쪽이 조금 더)
    bed = np.stack([mono + mar_d * 0.6, mono + mar_d])
    bed = bed + np.stack([bus["tickL"], bus["tickR"]]) * 0.4
    bed = bed + _reverb(bus["cel"] * 0.35 + bus["pno"] * 0.12 + bus["mar"] * 0.08, rng, 2.2, 0.3)
    bed = bed * g * dk
    fade = np.minimum(1, (total - tt) / 1.2).clip(0)                 # 끝에서 부드럽게 사라짐
    bed = bed * fade
    dry = (fx[0] + fx[1]) * 0.15
    fx_rev = _reverb(dry, rng, 2.6, 0.3) - np.stack([dry, dry]) * 0.7
    mix = _hp(bed + fx * 0.75 + fx_rev, 30)
    peak = np.max(np.abs(mix)) + 1e-9
    mix = np.tanh(1.1 * mix / peak * 1.1)
    mix /= np.max(np.abs(mix)) + 1e-9
    return (mix * 0.92).astype(np.float32)
