"""경제 다큐 배경음악 (mood 'docfilm', 2026-11-14 사용자 "좀 더 다큐 느낌의 BGM 없니?") — 넷플릭스·BBC 경제 다큐 같은 결.

지폐 판(mint)의 오르골·피치카토·째깍은 가볍고 귀여운 쪽 → 이 곡은 '진지한 다큐':
  · 피아노 오스티나토 — 펠트 피아노 8분음표가 같은 무늬로 되풀이 (다큐 설명 장면의 기본 결)
  · 현악 패드 — 톱니 세 줄을 살짝 어긋나게 겹쳐 2.2kHz 로 깎고 1.4초에 걸쳐 부풀었다 사라짐
  · 첼로 — 근음을 길게 켬 (활 비브라토)
  · 낮은 맥박 — 긴장 구간에서 1·3박 '둥'
  · 높은 반짝임 — 시작·도약 구간에서 아주 옅게
72bpm · D단조 중심, 도약(breakthrough)은 F장조로 밝게 올라감. 코드로 작곡(저작권 없음).
구간 이름은 mint 와 같음(wonder·signal·winter·breakthrough·stop) + 공통(hook·setup·build1·tension·build2·drop·outro).
반환: (음악, 효과음, 장소 소리) — 효과음·장소 소리는 mint 와 똑같이(sfxlib 녹음).
"""

from __future__ import annotations

from .bgm import SR, _add, _hz, _lp, _reverb
from .calm import soft_bass, soft_hit
from .docu import felt_piano
from .mintmusic import bowed
from .mystery import _sections
from .noir import compose_noir, pulse

BPM = 72
MODES = {   # (근음, 위 화음) — 한 마디에 하나
    "open":   [(38, (62, 65, 69, 76)), (34, (62, 65, 70, 74)), (41, (60, 65, 69, 72)), (36, (60, 64, 67, 72))],   # Dm(add9) · B♭ · F · C
    "drive":  [(38, (62, 65, 69, 74)), (34, (62, 65, 70, 74)), (31, (62, 67, 70, 74)), (33, (61, 64, 69, 73))],   # Dm · B♭ · Gm · A
    "somber": [(38, (62, 65, 69)), (31, (62, 67, 70)), (33, (61, 64, 69)), (38, (62, 65, 69))],                   # Dm · Gm · A · Dm
    "lift":   [(41, (65, 69, 72, 76)), (36, (64, 67, 72, 76)), (38, (62, 65, 69, 74)), (34, (62, 65, 70, 77))],   # F · C · Dm · B♭(add9)
}
BASE = {"wonder": "open", "hook": "open", "setup": "open", "outro": "open", "signal": "drive", "build1": "drive", "tension": "drive",
        "build2": "drive", "winter": "somber", "breakthrough": "lift", "drop": "lift"}
GAIN = {"open": 1.0, "drive": 1.05, "somber": 0.9, "lift": 0.95}
OST = [0, 2, 1, 3, 2, 1, 3, 2]          # 8분음표 오스티나토 무늬 (위 화음 번호)
_C: dict = {}


def strings(notes, dur, seed=3):
    """현악 패드: 음마다 톱니 세 줄(±6센트) → 2.2kHz 로우패스, 1.4초 부풂·1.2초 사라짐, 느린 비브라토."""
    import numpy as np
    key = ("st", tuple(notes), round(dur, 2))
    if key not in _C:
        n = int(dur * SR)
        t = np.arange(n) / SR
        x = np.zeros(n)
        for k, m in enumerate(notes):
            for c in (-6, 0, 6):
                f = _hz(m) * 2 ** (c / 1200) * (1 + 0.0025 * np.sin(2 * np.pi * (4.8 + 0.3 * k) * t + c))
                ph = np.cumsum(f) / SR
                x += 2 * (ph - np.floor(ph + 0.5))
        x = _lp(x / (3 * len(notes)), 2200)
        env = np.minimum(1, t / 1.4) * np.clip((dur - t) / 1.2, 0, 1)
        _C[key] = (x * env * 0.5).astype(np.float32)
    return _C[key]


def shimmer(m, dur):
    """아주 옅은 높은 반짝임 (사인 두 개가 천천히 떨림)."""
    import numpy as np
    key = ("sh", m, round(dur, 2))
    if key not in _C:
        n = int(dur * SR)
        t = np.arange(n) / SR
        f = _hz(m)
        x = np.sin(2 * np.pi * f * t) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.35 * t)) + 0.3 * np.sin(2 * np.pi * f * 2.003 * t)
        _C[key] = (x * np.minimum(1, t / 1.5) * np.clip((dur - t) / 1.5, 0, 1) * 0.08).astype(np.float32)
    return _C[key]


def compose_docfilm(total: float, plan: list[dict] | None = None, sfx_list=(), seed: int = 61, music: bool = True):
    import numpy as np
    from scipy.ndimage import uniform_filter1d

    from .sfxlib import convert, render as render_fx
    rng = np.random.default_rng(seed)
    N = int(total * SR)
    mine, rest = convert(list(sfx_list or []))
    _, fx = compose_noir(total, None, rest, seed=seed, music=False)
    fx = np.array(fx, dtype=np.float64)
    if fx.shape[1] < N:
        fx = np.pad(fx, ((0, 0), (0, N - fx.shape[1])))
    amb = np.zeros_like(fx)
    render_fx(fx, mine, seed=seed, amb=amb)
    fx, amb = fx.astype(np.float32), amb.astype(np.float32)
    if not music:
        return np.zeros((2, N), dtype=np.float32), fx, amb
    beat = 60 / BPM
    e8, bar = beat / 2, beat * 4
    secs = _sections(plan, total)
    keys = [BASE.get(s["kind"], "open") if s["kind"] != "stop" else "stop" for s in secs]

    def sec_at(t):
        cur = 0
        for i, s in enumerate(secs):
            if s["t"] <= t + 1e-6:
                cur = i
        return secs[cur], keys[cur]

    pad, pno, low, cel, hi = (np.zeros(N, dtype=np.float32) for _ in range(5))
    gate = np.ones(N, dtype=np.float32)
    for s, k in zip(secs, keys):
        if k == "stop":
            a, b = max(0, int(s["t"] * SR)), min(N, int(s["en"] * SR))
            gate[a:b] = 0.05
    j = 0
    while j * e8 < total:
        t = j * e8
        pos, bn = j % 8, j // 8
        s, mode = sec_at(t)
        if mode not in MODES:
            j += 1
            continue
        root, up = MODES[mode][bn % 4]
        g = GAIN[mode]
        vel = 0.82 + 0.18 * rng.random()
        if pos == 0:                                                   # 마디 첫 박: 현악 패드 + 첼로 근음
            _add(pad, strings(up[:3] if mode == "somber" else up, bar * 1.15), t, (0.55 if mode != "drive" else 0.45) * g)
            _add(cel, bowed(root + 12, bar * 1.05), t, (0.5 if mode in ("somber", "lift") else 0.32) * g)
            if mode == "lift":
                _add(low, soft_bass(root, bar * 0.98), t, 0.35 * g)
        if mode == "somber":                                           # 무거움: 피아노는 두 박에 한 음, 아래로
            if pos % 4 == 0:
                _add(pno, felt_piano(up[(bn + pos // 4) % len(up)] + (12 if pos == 0 else 0), beat * 2.8), t, 0.22 * vel * g)
        else:                                                          # 오스티나토 8분음표
            arp = list(up) + [up[1] + 12]
            m = arp[OST[pos] % len(arp)] + (12 if mode == "lift" and pos % 4 == 3 else 0)
            _add(pno, felt_piano(m, beat * 1.6), t, (0.2 if pos % 4 == 0 else 0.14) * vel * g)
        if mode == "drive" and pos in (0, 4):                          # 긴장: 1·3박 낮은 맥박
            _add(low, pulse(rng, 1.0), t, 0.5 * g)
        if mode in ("open", "lift") and pos == 0 and bn % 2 == 0:      # 시작·도약: 높은 반짝임
            _add(hi, shimmer(up[-1] + 12, bar * 2), t, 1.0)
        j += 1
    hits = np.zeros((2, N), dtype=np.float32)
    for s in secs:                                                     # 도약 구간 시작 '둥' (0초는 없음)
        if s["kind"] in ("drop", "breakthrough") and s["t"] > 0.05:
            for c in (0, 1):
                _add(hits[c], soft_hit(rng, 0.6), s["t"], 1.0)
    gsm = uniform_filter1d(gate, int(0.4 * SR)); del gate
    tt = np.arange(N, dtype=np.float32) / SR
    gsm *= np.minimum(1, tt / 1.5) * np.clip((total - tt) / 3.5, 0, 1); del tt
    bus = pad * 0.42 + pno * 0.55 + cel * 0.32 + hi * 0.5; del pad, pno, cel, hi
    bed = _reverb(bus, rng, 3.2, 0.42); del bus
    bed = bed + (low * 0.4)[None, :] if bed.ndim == 2 else bed + low * 0.4
    del low
    bed *= gsm
    fx += hits
    return bed, fx, amb
