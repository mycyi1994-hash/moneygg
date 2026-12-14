"""경제 롱폼 2편 'AI 골드러시' 전용 배경음악·효과음·장소 소리 (mood 'goldrush', 2026-11-19).

2026-11-19 사용자: "bgm, 효과음 이것도 재탕인데? 발전시킨 게 맞나?" → 버핏 편(mintnoir + 같은 CC0 효과음)과 겹치지 않는 이 편만의 소리.
두 시대를 소리로 나눔:
  1848 (w_*)  개척 시대 포크: 손가락으로 뜯는 통기타(카플러스-스트롱) · 밴조 롤 · 하모니카(리드 배음 + 숨결 + 비브라토) ·
              업라이트 베이스 · 발 구르기·브러시. 효과음 = 곡괭이가 바위를 치는 '쨍'·사금이 냄비에 '찰랑'·나무 탁·마른 바람.
  2026 (s_*)  실리콘: 유리 같은 신스 아르페지오(핑퐁 딜레이) · 따뜻한 패드 · 서브 베이스 · 부드러운 킥·하이햇.
              효과음 = 디지털 충격음·짧은 글리치 휙·UI 틱·디지털 차임.
  공통        elegy(브래넌의 끝: 하모니카 독주 + 낮은 현) · answer(답: 기타 + 피아노 + 하모니카 주제 + 신스 패드 — 두 시대가 만남) ·
              stop(공개 직전 정적) · outro.
말풍선 = g_pop(말, 짧게 톡) · g_think(생각 구름, 낮은 '뽁' 두 음).
장소 소리(합성) = river 개울 · camp 바람+모닥불 · harbor 잔물결+삐걱 · server 데이터센터 웅웅+팬 (그 밖은 sfxlib 녹음).
반환 = (음악, 효과음, 장소 소리) 각 (2, N) float32 — render._mix_voice 가 목소리 대비 크기를 맞춤. 모두 코드로 작곡·합성(저작권 문제 없음).
"""

from __future__ import annotations

from .bgm import SR, _add, _hp, _hz, _lp, _reverb
from .calm import soft_bass
from .docu import felt_piano
from .mystery import _sections

_C: dict = {}

# 구간: (시대, BPM, 4마디 화성 [(베이스 근음, 화음)…])
MODES = {
    "w_open":  ("w", 96, [(38, (62, 66, 69)), (43, (62, 67, 71)), (45, (61, 64, 69)), (38, (62, 66, 69))]),        # D G A D
    "w_drive": ("w", 112, [(38, (62, 65, 69)), (36, (60, 64, 67)), (34, (58, 62, 65)), (33, (57, 61, 64))]),        # Dm C B♭ A
    "w_dark":  ("w", 84, [(45, (57, 60, 64)), (38, (57, 62, 65)), (45, (57, 60, 64)), (40, (56, 59, 64))]),         # Am Dm Am E
    "elegy":   ("w", 66, [(38, (62, 65, 69)), (34, (58, 62, 65)), (41, (60, 65, 69)), (33, (57, 61, 64))]),          # Dm B♭ F A
    "s_open":  ("s", 104, [(42, (66, 69, 73)), (38, (66, 69, 74)), (45, (64, 69, 73)), (40, (64, 68, 71))]),        # F#m D A E
    "s_drive": ("s", 118, [(42, (66, 69, 73)), (38, (66, 69, 74)), (45, (64, 69, 73)), (40, (64, 68, 71))]),
    "s_crash": ("s", 100, [(42, (66, 69, 73)), (41, (65, 69, 72)), (40, (64, 68, 71)), (39, (63, 67, 70))]),        # 반음씩 내려앉음
    "answer":  ("a", 92, [(38, (62, 66, 69)), (45, (61, 64, 69)), (47, (62, 66, 71)), (43, (62, 67, 71))]),         # D A Bm G
}
MODES["outro"] = ("a", 84, MODES["answer"][2])
ALIAS = {"setup": "w_open", "hook": "s_open", "build1": "w_drive", "tension": "w_dark", "drop": "answer", "urgent": "s_drive", "grand": "answer"}
# 하모니카 주제 (박, 음, 길이) — 2마디
MOTIF = {
    "w_open": [(0, 69, 1), (1, 71, 0.5), (1.5, 69, 0.5), (2, 66, 1.5), (4, 62, 1), (5, 64, 1), (6, 66, 2)],
    "w_drive": [(0, 69, 0.5), (0.5, 69, 0.5), (1, 72, 1), (2, 70, 0.5), (2.5, 69, 0.5), (3, 67, 1), (4, 65, 1.5), (5.5, 64, 0.5), (6, 62, 2)],
    "w_dark": [(0, 64, 2), (2, 62, 1), (3, 60, 1), (4, 57, 3)],
    "elegy": [(0, 74, 2), (2, 72, 1), (3, 70, 1), (4, 69, 3), (7, 65, 1)],
    "answer": [(0, 66, 1), (1, 69, 1), (2, 74, 2), (4, 73, 1), (5, 71, 1), (6, 69, 2)],
}
GAIN = {"w_open": 1.0, "w_drive": 0.95, "w_dark": 1.1, "elegy": 1.2, "s_open": 1.0, "s_drive": 0.9, "s_crash": 1.0, "answer": 1.0, "outro": 0.8}


# ============================================================ 악기
def ks(m, dur, bright=0.5, decay=0.996, seed=0):
    """카플러스-스트롱 뜯은 줄 (lfilter 로 빠르게). bright 높을수록 쨍함."""
    import numpy as np
    from scipy.signal import lfilter
    key = ("ks", m, round(dur, 2), bright, decay)
    if key not in _C:
        f = _hz(m)
        p = max(2, int(round(SR / f)))
        n = int(dur * SR)
        rng = np.random.default_rng(int(m * 7) + seed)
        x = np.zeros(n)
        burst = rng.uniform(-1, 1, p)
        burst = _lp(burst, 2000 + 9000 * bright) if p > 8 else burst
        x[:p] = burst
        a = np.zeros(p + 2)
        a[0] = 1.0
        a[p] = -0.5 * decay
        a[p + 1] = -0.5 * decay
        y = lfilter([1.0], a, x)
        t = np.arange(n) / SR
        y *= np.clip((dur - t) / 0.08, 0, 1)
        _C[key] = (y / (np.max(np.abs(y)) + 1e-9) * 0.6).astype(np.float32)
    return _C[key]


def guitar(m, dur=1.6):
    """통기타 한 줄: 뜯은 줄 + 몸통 울림(낮은 공명)."""
    import numpy as np
    key = ("gt", m, round(dur, 2))
    if key not in _C:
        y = ks(m, dur, bright=0.45, decay=0.997)
        body = _lp(y, 900) * 0.5
        _C[key] = (y * 0.8 + body).astype(np.float32)
    return _C[key]


def banjo(m, dur=0.5):
    """밴조: 아주 밝고 짧은 줄 + 쨍한 금속 배음."""
    import numpy as np
    key = ("bj", m, round(dur, 2))
    if key not in _C:
        y = ks(m, dur, bright=0.95, decay=0.985).astype(np.float64)
        n = len(y)
        t = np.arange(n) / SR
        y += 0.15 * np.sin(2 * np.pi * _hz(m) * 3.01 * t) * np.exp(-t / 0.05)
        _C[key] = _hp(y, 300).astype(np.float32)
    return _C[key]


def harmonica(m, dur, bend=True):
    """하모니카: 홀수 배음 많은 리드 + 숨결 + 5.5Hz 비브라토 + 첫머리 살짝 아래에서 올라옴."""
    import numpy as np
    key = ("hm", m, round(dur, 2), bend)
    if key not in _C:
        n = int(dur * SR)
        t = np.arange(n) / SR
        f0 = _hz(m)
        bendc = (1 - 0.03 * np.exp(-t / 0.06)) if bend else 1
        f = f0 * bendc * (1 + 0.006 * np.sin(2 * np.pi * 5.5 * t) * np.minimum(1, t / 0.4))
        ph = 2 * np.pi * np.cumsum(f) / SR
        x = np.zeros(n)
        for h, a in ((1, 1.0), (2, 0.55), (3, 0.6), (4, 0.25), (5, 0.32), (6, 0.12), (7, 0.15)):
            x += a * np.sin(h * ph)
        rng = np.random.default_rng(m)
        breath = _lp(_hp(rng.standard_normal(n), 1500), 5000) * 0.08
        env = np.minimum(1, t / 0.05) * np.clip((dur - t) / 0.12, 0, 1) * (0.85 + 0.15 * np.sin(2 * np.pi * 0.7 * t))
        _C[key] = (_lp(x * 0.22 + breath, 4200) * env).astype(np.float32)
    return _C[key]


def bowed(m, dur):
    """낮은 현 (활): 사인 겹 + 느린 비브라토, 천천히 들고 남."""
    import numpy as np
    key = ("bw", m, round(dur, 2))
    if key not in _C:
        n = int(dur * SR)
        t = np.arange(n) / SR
        f = _hz(m) * (1 + 0.003 * np.sin(2 * np.pi * 5.0 * t))
        ph = 2 * np.pi * np.cumsum(f) / SR
        x = np.sin(ph) + 0.45 * np.sin(2 * ph) + 0.2 * np.sin(3 * ph)
        _C[key] = (_lp(x, 1200) * np.minimum(1, t / 0.8) * np.clip((dur - t) / 0.9, 0, 1) * 0.35).astype(np.float32)
    return _C[key]


def stomp(rng):
    """발 구르기 (나무 바닥): 낮은 '쿵' + 짧은 나무 결."""
    import numpy as np
    n = int(0.3 * SR)
    t = np.arange(n) / SR
    body = np.sin(2 * np.pi * (70 + 40 * np.exp(-t / 0.02)) * t) * np.exp(-t / 0.08)
    wood = _lp(rng.standard_normal(n), 1800) * np.exp(-t / 0.015) * 0.4
    return (body + wood).astype(np.float32) * 0.7


def brush(rng, dur=0.18):
    import numpy as np
    n = int(dur * SR)
    t = np.arange(n) / SR
    return (_lp(_hp(rng.standard_normal(n), 2500), 9000) * np.minimum(1, t / 0.01) * np.exp(-t / (dur * 0.35))).astype(np.float32) * 0.35


def synth_pluck(m, dur=0.45):
    """유리 같은 신스 플럭: 톱니 배음 몇 개 + 빠른 감쇠 + 로우패스."""
    import numpy as np
    key = ("sp", m, round(dur, 2))
    if key not in _C:
        n = int(dur * SR)
        t = np.arange(n) / SR
        f = _hz(m)
        x = np.zeros(n)
        for h in range(1, 9):
            x += np.sin(2 * np.pi * f * h * t * (1 + 0.0015 * h)) / h * np.exp(-t * (6 + 3 * h))
        x += 0.25 * np.sin(2 * np.pi * f * 2 * t) * np.exp(-t / 0.4)
        _C[key] = (_lp(x, 6000) * np.minimum(1, t / 0.003) * 0.35).astype(np.float32)
    return _C[key]


def pad(ms, dur):
    """따뜻한 패드: 살짝 어긋난 사인 둘씩, 천천히 들어오고 나감."""
    import numpy as np
    key = ("pd", tuple(ms), round(dur, 2))
    if key not in _C:
        n = int(dur * SR)
        t = np.arange(n) / SR
        x = np.zeros(n)
        for m in ms:
            f = _hz(m)
            x += np.sin(2 * np.pi * f * t) + 0.7 * np.sin(2 * np.pi * f * 1.004 * t + 1.3) + 0.2 * np.sin(2 * np.pi * f * 2 * t)
        x *= np.minimum(1, t / 1.2) * np.clip((dur - t) / 1.2, 0, 1) * (0.85 + 0.15 * np.sin(2 * np.pi * 0.2 * t))
        _C[key] = (_lp(x, 2400) * 0.06).astype(np.float32)
    return _C[key]


def kick(rng):
    import numpy as np
    n = int(0.35 * SR)
    t = np.arange(n) / SR
    f = 45 + 80 * np.exp(-t / 0.03)
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.12) * 0.8).astype(np.float32)


def hat(rng, open_=False):
    import numpy as np
    d = 0.12 if open_ else 0.04
    n = int(d * SR)
    t = np.arange(n) / SR
    return (_hp(rng.standard_normal(n), 7000) * np.exp(-t / (d * 0.3)) * 0.18).astype(np.float32)


def subbass(m, dur):
    import numpy as np
    n = int(dur * SR)
    t = np.arange(n) / SR
    return (np.sin(2 * np.pi * _hz(m) * t) * np.minimum(1, t / 0.01) * np.clip((dur - t) / 0.05, 0, 1) * 0.5).astype(np.float32)


def heartbeat(rng):
    import numpy as np
    n = int(0.6 * SR)
    t = np.arange(n) / SR
    x = np.sin(2 * np.pi * 52 * t) * np.exp(-t / 0.07)
    x2 = np.sin(2 * np.pi * 48 * (t - 0.22)) * np.exp(-np.maximum(0, t - 0.22) / 0.07) * (t > 0.22)
    return ((x + 0.7 * x2) * 0.7).astype(np.float32)


# ============================================================ 효과음 (시대별)
def _env(n, a, d):
    import numpy as np
    t = np.arange(n) / SR
    return np.minimum(1, t / max(a, 1e-4)) * np.exp(-t / d)


def fx_sound(kind: str, era: str, rng, dur: float = 0.6):
    """한 번 울리는 효과음 (모노)."""
    import numpy as np
    if kind == "m_stamp":
        if era == "s":                                              # 디지털 충격: 서브가 떨어지며 + 걸러진 딸깍 + 짧은 비트 깨짐
            n = int(0.5 * SR); t = np.arange(n) / SR
            sub = np.sin(2 * np.pi * np.cumsum(40 + 70 * np.exp(-t / 0.05)) / SR) * np.exp(-t / 0.18)
            clk = _hp(rng.standard_normal(n), 2500) * np.exp(-t / 0.006) * 0.5
            crush = np.round(_lp(rng.standard_normal(n), 3000) * 6) / 6 * np.exp(-t / 0.04) * 0.25
            return sub * 0.9 + clk + crush
        n = int(0.9 * SR); t = np.arange(n) / SR                        # 곡괭이가 바위를 침: 쇳소리 배음 + 바위 쿵 + 부스러기
        metal = sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t / d) for f, a, d in ((820, 0.5, 0.25), (1310, 0.35, 0.18), (2160, 0.25, 0.12), (3450, 0.12, 0.06)))
        rock = np.sin(2 * np.pi * np.cumsum(60 + 60 * np.exp(-t / 0.02)) / SR) * np.exp(-t / 0.09)
        grit = _lp(rng.standard_normal(n), 4000) * np.exp(-t / 0.05) * 0.35
        return metal * 0.6 + rock * 0.8 + grit
    if kind == "m_sub":
        n = int(0.5 * SR); t = np.arange(n) / SR
        return np.sin(2 * np.pi * np.cumsum(50 + 30 * np.exp(-t / 0.03)) / SR) * np.exp(-t / 0.15) * (0.8 if era == "w" else 0.9)
    if kind == "m_flip":
        n = int(0.55 * SR); t = np.arange(n) / SR
        if era == "s":                                              # 글리치 휙: 계단처럼 바뀌는 띠잡음 + 작은 삑
            x = rng.standard_normal(n)
            steps = np.repeat(rng.uniform(0.2, 1.0, n // 1200 + 1), 1200)[:n]
            x = _hp(x, 1200) * steps * np.sin(np.pi * t / t[-1]) ** 2 * 0.5
            bl = np.sin(2 * np.pi * (1800 + 2400 * t / t[-1]) * t) * np.exp(-((t - 0.2) / 0.03) ** 2) * 0.25
            return x + bl
        x = _lp(_hp(rng.standard_normal(n), 300), 2400) * np.sin(np.pi * t / t[-1]) ** 1.5 * 0.7   # 마른 바람이 휙
        return x
    if kind in ("m_slide", "m_place"):
        n = int(0.3 * SR); t = np.arange(n) / SR
        if era == "s":                                              # UI 틱: 높은 사인 톡
            return np.sin(2 * np.pi * 1400 * t) * np.exp(-t / 0.03) * 0.35 + np.sin(2 * np.pi * 2100 * t) * np.exp(-t / 0.015) * 0.15
        return np.sin(2 * np.pi * np.cumsum(180 + 60 * np.exp(-t / 0.01)) / SR) * np.exp(-t / 0.05) * 0.6 + _lp(rng.standard_normal(n), 2500) * np.exp(-t / 0.01) * 0.3
    if kind == "m_coin":
        n = int(0.6 * SR); t = np.arange(n) / SR
        if era == "s":                                              # 디지털 차임 두 음
            return (np.sin(2 * np.pi * 1568 * t) * np.exp(-t / 0.12) + np.sin(2 * np.pi * 2093 * np.maximum(0, t - 0.07)) * np.exp(-np.maximum(0, t - 0.07) / 0.18) * (t > 0.07)) * 0.3
        return sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t / d) for f, a, d in ((3200, 0.4, 0.09), (5100, 0.25, 0.05), (2400, 0.2, 0.12)))   # 사금이 냄비에 '찰랑'
    if kind == "m_coins":
        n = int(max(0.8, dur) * SR); x = np.zeros(n)
        k, tt = 0, 0.0
        while tt < n / SR - 0.1 and k < 14:
            s = fx_sound("m_coin", era, rng) * (0.4 + 0.6 * rng.random())
            a = int(tt * SR); b = min(n, a + len(s)); x[a:b] += s[:b - a]
            tt += 0.05 + rng.random() * 0.12; k += 1
        return x
    if kind == "m_cash":
        n = int(1.2 * SR); t = np.arange(n) / SR
        if era == "s":
            return sum(np.sin(2 * np.pi * _hz(m) * np.maximum(0, t - i * 0.06)) * np.exp(-np.maximum(0, t - i * 0.06) / 0.25) * (t > i * 0.06) for i, m in enumerate((76, 81, 85, 88))) * 0.22
        return sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t / d) for f, a, d in ((1050, 0.5, 0.5), (2730, 0.3, 0.3), (4110, 0.15, 0.15)))   # 옛 놋쇠 종
    if kind == "g_pop":                                              # 말풍선: 짧은 '톡' (음 높이가 살짝 올라감)
        n = int(0.16 * SR); t = np.arange(n) / SR
        return np.sin(2 * np.pi * np.cumsum(520 + 500 * t / t[-1]) / SR) * _env(n, 0.003, 0.04) * 0.5
    if kind == "g_think":                                            # 생각 구름: 낮은 '뽁' 두 음
        n = int(0.4 * SR); t = np.arange(n) / SR
        a = np.sin(2 * np.pi * 330 * t) * _env(n, 0.005, 0.06)
        b = np.sin(2 * np.pi * 495 * np.maximum(0, t - 0.09)) * np.exp(-np.maximum(0, t - 0.09) / 0.08) * (t > 0.09)
        return (a + b) * 0.4
    return None


def amb_sound(name: str, dur: float, rng):
    """장소 소리 합성 (모노): river · camp · harbor · server."""
    import numpy as np
    from scipy.ndimage import uniform_filter1d
    n = int(dur * SR)
    t = np.arange(n, dtype=np.float32) / SR
    w = rng.standard_normal(n).astype(np.float32)
    if name == "river":                                              # 개울: 여러 띠 잡음 + 물방울 '퐁'
        x = _lp(_hp(w, 400), 3500) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.3 * t + 1)) * 0.5
        x += _lp(_hp(rng.standard_normal(n), 1500), 7000) * 0.25
        for _ in range(int(dur * 3)):
            s0 = rng.uniform(0, dur - 0.1); f = rng.uniform(500, 1200); m = int(0.08 * SR)
            tt = np.arange(m) / SR
            b = np.sin(2 * np.pi * np.cumsum(f * (1 + 2 * tt / 0.08)) / SR) * np.exp(-tt / 0.02) * 0.25
            a = int(s0 * SR); x[a:a + m] += b[:len(x[a:a + m])]
        return x
    if name == "camp":                                               # 바람 + 모닥불 탁탁
        gust = uniform_filter1d(np.abs(rng.standard_normal(n // 2000 + 2)), 3)
        gust = np.interp(np.arange(n), np.linspace(0, n, len(gust)), gust)
        x = _lp(w, 700) * (0.3 + 0.7 * gust / (gust.max() + 1e-9)) * 0.6
        for _ in range(int(dur * 6)):
            s0 = rng.uniform(0, dur - 0.05); m = int(0.01 * SR)
            a = int(s0 * SR); x[a:a + m] += (rng.standard_normal(m) * np.exp(-np.arange(m) / (0.002 * SR)) * rng.uniform(0.2, 0.6))[:len(x[a:a + m])]
        return x
    if name == "harbor":                                             # 잔물결 + 나무 배 삐걱
        x = _lp(w, 900) * (0.4 + 0.6 * np.sin(2 * np.pi * 0.18 * t) ** 2) * 0.6
        for _ in range(int(dur / 3)):
            s0 = rng.uniform(0, dur - 0.6); m = int(0.5 * SR); tt = np.arange(m) / SR
            c = np.sin(2 * np.pi * np.cumsum(140 + 60 * np.sin(2 * np.pi * 3 * tt)) / SR) * np.sin(np.pi * tt / tt[-1]) * 0.12
            a = int(s0 * SR); x[a:a + m] += c[:len(x[a:a + m])]
        return x
    if name == "server":                                             # 데이터센터: 웅웅(60·120Hz) + 팬 바람 + 가끔 삑
        x = (np.sin(2 * np.pi * 60 * t) * 0.25 + np.sin(2 * np.pi * 120 * t) * 0.18) + _lp(_hp(w, 200), 2500) * 0.35
        for _ in range(int(dur / 2)):
            s0 = rng.uniform(0, dur - 0.1); m = int(0.05 * SR); tt = np.arange(m) / SR
            a = int(s0 * SR); x[a:a + m] += (np.sin(2 * np.pi * rng.choice([2400, 3000, 3600]) * tt) * np.exp(-tt / 0.015) * 0.08)[:len(x[a:a + m])]
        return x
    return None


SYNTH_AMB = {"river", "camp", "harbor", "server"}
OWN_FX = {"m_stamp", "m_sub", "m_flip", "m_slide", "m_place", "m_coin", "m_coins", "m_cash", "g_pop", "g_think"}


def compose_goldrush(total: float, plan: list[dict] | None = None, sfx_list=(), seed: int = 61, music: bool = True):
    import numpy as np
    from scipy.ndimage import uniform_filter1d

    from .sfxlib import convert, render as render_fx
    from .noir import compose_noir
    rng = np.random.default_rng(seed)
    N = int(total * SR)
    secs = _sections(plan, total)
    for s in secs:
        s["kind"] = ALIAS.get(s["kind"], s["kind"])

    def era_at(t):
        e = "w"
        for s in secs:
            if s["t"] <= t + 1e-6 and s["kind"] in MODES:
                e = MODES[s["kind"]][0]
        return "w" if e == "a" else e

    # ---------------- 효과음·장소 소리
    events = list(sfx_list or [])
    own_amb = [e for e in events if e.get("type") in SYNTH_AMB]
    own_g = [e for e in events if e.get("type") in ("g_pop", "g_think")]
    rest_ev = [e for e in events if e.get("type") not in SYNTH_AMB and e.get("type") not in ("g_pop", "g_think")]
    mine, rest = convert(rest_ev)
    fx = np.zeros((2, N), dtype=np.float64)
    amb = np.zeros((2, N), dtype=np.float64)
    if rest:
        _, nf = compose_noir(total, None, rest, seed=seed, music=False)
        nf = np.asarray(nf, dtype=np.float64)
        fx[:, :min(N, nf.shape[1])] += nf[:, :N]
    others = []
    for e in mine + own_g:
        k, t = e["type"], float(e["t"])
        if k in OWN_FX:
            sig = fx_sound(k, era_at(t), rng, float(e.get("dur", 0.6)))
            if sig is None:
                continue
            pan = (rng.random() - 0.5) * 0.4
            g = float(e.get("gain", 0.5))
            a = int(t * SR)
            if a >= N:
                continue
            b = min(N, a + len(sig))
            fx[0, a:b] += sig[:b - a] * g * (1 - pan)
            fx[1, a:b] += sig[:b - a] * g * (1 + pan)
        else:
            others.append(e)                                        # 타자기·장소 녹음(m_amb) 등은 녹음 그대로
    render_fx(fx, others, seed=seed, amb=amb)
    for e in own_amb:
        dur = float(e.get("dur", 6.0))
        sig = amb_sound(e["type"], dur + 0.5, rng)
        if sig is None:
            continue
        m = len(sig)
        env = np.minimum(1, np.arange(m) / (0.8 * SR)) * np.clip((m - np.arange(m)) / (1.2 * SR), 0, 1)
        a = int(float(e["t"]) * SR)
        b = min(N, a + m)
        g = float(e.get("gain", 0.15))
        amb[0, a:b] += (sig * env)[:b - a] * g
        amb[1, a:b] += (np.roll(sig, 331) * env)[:b - a] * g
    fx, amb = fx.astype(np.float32), amb.astype(np.float32)
    if not music:
        return np.zeros((2, N), dtype=np.float32), fx, amb

    # ---------------- 음악 (구간마다 제 BPM 으로 처음부터)
    bus = {k: np.zeros(N, dtype=np.float32) for k in ("gtr", "bjo", "harp", "bass", "drum", "syn", "pad", "pno", "str")}
    gate = np.ones(N, dtype=np.float32)
    for s in secs:
        kind = s["kind"]
        if kind == "stop":
            a, b = int(s["t"] * SR), min(N, int(s["en"] * SR))
            gate[a:b] = 0.05
            continue
        if kind not in MODES:
            continue
        era, bpm, prog = MODES[kind]
        beat = 60 / bpm
        e16 = beat / 4
        g = GAIN.get(kind, 1.0)
        j = 0
        t0 = s["t"]
        while t0 + j * e16 < s["en"] - 0.05:
            t = t0 + j * e16
            pos, bn = j % 16, j // 16
            root, ch = prog[bn % 4]
            vel = 0.85 + 0.15 * rng.random()
            if kind == "w_open":                                     # 손가락 피킹: 베이스(1·3 근음, 2·4 5도) + 8분 뒷박에 화음
                if pos % 4 == 0:
                    bnote = root + 12 if pos in (0, 8) else root + 19
                    _add(bus["gtr"], guitar(bnote, 1.4), t, 0.5 * g)
                if pos % 4 == 2:
                    _add(bus["gtr"], guitar(ch[(pos // 4) % 3] + 12, 1.0), t, 0.32 * vel * g)
                if pos == 0:
                    _add(bus["bass"], soft_bass(root, beat * 1.9), t, 0.4 * g)
                    _add(bus["harp"], harmonica(ch[0], beat * 3.5, bend=False), t, 0.06 * g)
            elif kind == "w_drive":                                  # 밴조 롤 16분 + 발 구르기·브러시 + 걷는 베이스
                roll = [ch[0] + 12, ch[1] + 12, ch[2] + 12, ch[1] + 24]
                _add(bus["bjo"], banjo(roll[pos % 4], 0.35), t, (0.3 if pos % 4 == 0 else 0.2) * vel * g)
                if pos in (0, 8):
                    _add(bus["drum"], stomp(rng), t, 0.55 * g)
                if pos in (4, 12):
                    _add(bus["drum"], brush(rng), t, 0.6 * g)
                if pos % 4 == 0:
                    walk = [root, root + 7, root + 12, root + 7]
                    _add(bus["bass"], soft_bass(walk[pos // 4] + 12, beat * 0.9), t, 0.4 * g)
                if pos in (4, 12):
                    for i_, m in enumerate(ch):
                        _add(bus["gtr"], guitar(m, 0.25), t + i_ * 0.008, 0.16 * g)
            elif kind in ("w_dark", "elegy"):                        # 느린 단조 아르페지오 + 낮은 현
                if pos % 4 == 0:
                    _add(bus["gtr"], guitar((list(ch) + [ch[0] + 12])[(pos // 4) % 4], 2.2), t, 0.34 * vel * g)
                if pos == 0:
                    _add(bus["str"], bowed(root + 12, beat * 4.1), t, 0.6 * g)
                    if kind == "elegy" and bn % 2 == 1:
                        _add(bus["pno"], felt_piano(ch[2] + 12, beat * 3), t, 0.16 * g)
            elif kind in ("s_open", "s_drive", "s_crash"):           # 신스: 16분 아르페지오(핑퐁) + 패드 + 서브
                arp = [ch[0] + 12, ch[1] + 12, ch[2] + 12, ch[1] + 24] if kind != "s_crash" else [ch[2] + 12, ch[1] + 12, ch[0] + 12, ch[1]]
                step = 1 if kind == "s_drive" else 2
                if pos % step == 0:
                    m = arp[(pos // step) % 4] - (0 if kind != "s_crash" else (pos // 4) % 2)
                    _add(bus["syn"], synth_pluck(m, 0.4), t, (0.3 if pos % 4 == 0 else 0.2) * vel * g)
                if pos == 0:
                    _add(bus["pad"], pad(ch, beat * 4.2), t, 1.0 * g)
                if pos % 8 == 0:
                    _add(bus["bass"], subbass(root, beat * 1.8), t, 0.45 * g)
                if kind == "s_drive":
                    if pos % 4 == 0:
                        _add(bus["drum"], kick(rng), t, 0.45 * g)
                    if pos % 4 == 2:
                        _add(bus["drum"], hat(rng), t, 0.8 * g)
                if kind == "s_crash" and pos in (0, 8):
                    _add(bus["drum"], heartbeat(rng), t, 0.5 * g)
            else:                                                   # answer · outro: 기타 피킹 + 피아노 화음 + 신스 패드 (두 시대가 만남)
                if pos % 4 == 0:
                    _add(bus["gtr"], guitar(root + 12 if pos in (0, 8) else root + 19, 1.4), t, 0.42 * g)
                if pos % 4 == 2:
                    _add(bus["gtr"], guitar(ch[(pos // 4) % 3] + 12, 1.0), t, 0.26 * vel * g)
                if pos == 0:
                    for m in ch:
                        _add(bus["pno"], felt_piano(m, beat * 3.6), t, 0.1 * g)
                    _add(bus["pad"], pad(ch, beat * 4.2), t, 0.8 * g)
                    _add(bus["bass"], soft_bass(root, beat * 3.6), t, 0.4 * g)
            # 하모니카 주제 (1848·답·애도): 두 마디마다, 짝수 묶음에만 (쉼을 두어 되풀이 피로 줄임)
            if pos == 0 and bn % 4 in (1, 2) and kind in MOTIF:
                for b_at, m, d in MOTIF[kind]:
                    tt = t + b_at * beat
                    if tt + d * beat < s["en"]:
                        _add(bus["harp"], harmonica(m, d * beat * 0.95), tt, 0.2 * g)
            j += 1
    # 섞기
    gsm = uniform_filter1d(gate, int(0.25 * SR))
    tt = np.arange(N, dtype=np.float32) / SR
    gsm *= np.minimum(1, tt / 1.0) * np.clip((total - tt) / 3.0, 0, 1)
    del tt
    dry = bus["gtr"] * 0.9 + bus["bjo"] * 0.7 + bus["harp"] * 0.8 + bus["syn"] * 0.75 + bus["pno"] * 0.6 + bus["str"] * 0.6 + bus["pad"] * 0.9
    bed = _reverb(dry, rng, 2.2, 0.32)
    del dry
    d = int(0.19 * SR)                                              # 신스 핑퐁 딜레이 (좌·우 번갈아)
    syn = bus["syn"]
    bed[0, d:] += syn[:-d] * 0.22
    bed[1, 2 * d:] += syn[:-2 * d] * 0.16
    low = bus["bass"] * 0.5 + bus["drum"] * 0.6
    bed += low[None, :]
    bed *= gsm[None, :]
    return bed.astype(np.float32), fx, amb
