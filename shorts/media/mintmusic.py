"""경제 롱폼 '지폐 판화 판' 배경음악 (mood 'mint', 2026-11-13) — only-AI 의 'ai'(종·플럭·패드)와 겹치지 않는 고유 소리.

돈·장부·금고의 질감: 현 피치카토(카플러스-스트롱으로 뜯은 줄) · 오르골 · 옛 계산기/시세기의 아주 작은 째깍 · 펠트 피아노 · 낮은 콘트라베이스.
말 밑에 아주 작게 깔림(render._mix_voice, calm 과 같은 기준). 92bpm, 코드로 작곡(저작권 문제 없음).
대본의 mus 구간 이름을 그대로 받음:
  wonder        장부를 펼침     C장조 — 오르골 8분 분산 + 피치카토 베이스, 밝고 가벼움
  signal        셈이 돌아감     A단조 — 피치카토 16분 오스티나토 + 째깍(엇박) + 걷는 베이스
  winter        장부의 빨간 줄   D단조 — 펠트 피아노 단음이 내려감 + 활로 켠 낮은 현, 박자 없음
  breakthrough  다시 오름       F장조 — 피아노 화음 + 피치카토 + 오르골 노래가 올라감
  stop          반전 직전 정적
반환: (음악 (2,N), 효과음 (2,N)) — 효과음·환경음은 누아르 처리 그대로(compose_noir music=False).
"""

from __future__ import annotations

from .bgm import SR, _add, _hz, _lp, _reverb
from .calm import soft_bass, soft_hit
from .docu import felt_piano
from .mystery import _sections
from .noir import compose_noir

BPM = 92
MODES = {
    "wonder": [(36, (60, 64, 67, 72)), (41, (60, 65, 69, 72)), (43, (59, 62, 67, 71)), (36, (60, 64, 67, 72))],        # C · F/C · G · C
    "signal": [(45, (57, 60, 64, 69)), (41, (57, 60, 65, 69)), (43, (55, 59, 62, 67)), (40, (56, 59, 64, 68))],        # Am · F · G · E
    "winter": [(38, (62, 65, 69)), (34, (62, 65, 70)), (33, (61, 64, 69)), (38, (62, 65, 69))],                          # Dm · B♭ · A · Dm
    "breakthrough": [(41, (65, 69, 72, 77)), (36, (64, 67, 72, 76)), (38, (62, 65, 69, 74)), (34, (65, 70, 74, 77))],   # F · C · Dm · B♭
}
BASE = {"hook": "wonder", "setup": "wonder", "outro": "wonder", "build1": "signal", "tension": "signal", "build2": "signal",
        "drop": "breakthrough"}
GAIN = {"wonder": 1.15, "signal": 1.3, "winter": 0.7, "breakthrough": 0.8}     # 구간마다 크기가 비슷하게 (rms 차이 4dB 안쪽)
TUNE = [(0, 72), (1, 74), (2, 76), (3, 79), (4, 81), (6, 79)]          # 다시 오름: 두 마디 오르는 오르골 노래
FALL = [69, 67, 65, 64, 62, 64, 60, 57]
_C: dict = {}


def pizz(m, dur=0.45):
    """현 피치카토: 카플러스-스트롱(잡음 한 줄을 되먹임하며 걸러 뜯은 줄 소리)."""
    import numpy as np
    key = ("pz", m, round(dur, 2))
    if key not in _C:
        f = _hz(m)
        p = max(2, int(SR / f))
        n = int(dur * SR)
        rng = np.random.default_rng(m)
        buf = rng.uniform(-1, 1, p)
        out = np.zeros(n)
        idx = 0
        for i in range(n):
            out[i] = buf[idx]
            nxt = (idx + 1) % p
            buf[idx] = 0.497 * (buf[idx] + buf[nxt])
            idx = nxt
        t = np.arange(n) / SR
        _C[key] = _lp(out * np.minimum(1, t / 0.002) * np.exp(-t / (dur * 0.5)), 3000) * 0.6
    return _C[key]


def musicbox(m, dur=1.2):
    """오르골: 높은 사인 + 약한 비정수 배음(빗살 금속), 빨리 사라짐."""
    import numpy as np
    key = ("mb", m, round(dur, 2))
    if key not in _C:
        n = int(dur * SR)
        t = np.arange(n) / SR
        f = _hz(m)
        x = np.sin(2 * np.pi * f * t) + 0.28 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t / 0.12) + 0.12 * np.sin(2 * np.pi * f * 5.4 * t) * np.exp(-t / 0.05)
        _C[key] = _lp(x * np.exp(-t / (dur * 0.33)) * np.minimum(1, t / 0.001), 6000) * 0.35
    return _C[key]


def tick(rng, a=1.0):
    """옛 계산기·시세기의 째깍 (아주 짧은 띠잡음)."""
    import numpy as np
    n = int(0.018 * SR)
    t = np.arange(n) / SR
    x = rng.standard_normal(n) * np.exp(-t / 0.003)
    x = x - _lp(x, 2500)
    return _lp(x, 7000) * 0.5 * a


def bowed(m, dur):
    """활로 켠 낮은 현: 톱니 대신 사인 겹 + 느린 비브라토, 천천히 들어오고 나감."""
    import numpy as np
    key = ("bw", m, round(dur, 2))
    if key not in _C:
        n = int(dur * SR)
        t = np.arange(n) / SR
        f = _hz(m) * (1 + 0.003 * np.sin(2 * np.pi * 5.2 * t))
        ph = 2 * np.pi * np.cumsum(f) / SR
        x = np.sin(ph) + 0.45 * np.sin(2 * ph) + 0.22 * np.sin(3 * ph) + 0.1 * np.sin(4 * ph)
        _C[key] = _lp(x, 1400) * np.minimum(1, t / 0.9) * np.clip((dur - t) / 1.0, 0, 1) * 0.35
    return _C[key]


def compose_mint(total: float, plan: list[dict] | None = None, sfx_list=(), seed: int = 53, music: bool = True):
    """(음악 (2,N), 효과음 (2,N), 장소 소리 (2,N)) float32. 정규화 안 함 (render._mix_voice 가 목소리 대비로 맞춤 —
    장소 소리를 효과음과 같이 재면 쾅·짤랑이 작아지므로 따로)."""
    import numpy as np
    from scipy.ndimage import uniform_filter1d

    from .sfxlib import convert, render as render_fx
    rng = np.random.default_rng(seed)
    N = int(total * SR)
    mine, rest = convert(list(sfx_list or []))                         # 지폐 판 효과음 = 실제 녹음(CC0), 환경음 등 나머지만 누아르 합성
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
    e16, bar = beat / 4, beat * 4
    secs = _sections(plan, total)
    keys = [BASE.get(s["kind"], s["kind"]) for s in secs]

    def sec_at(t):
        cur = 0
        for i, s in enumerate(secs):
            if s["t"] <= t + 1e-6:
                cur = i
        return secs[cur], keys[cur]

    strings, box, bass, pno, clk = (np.zeros(N, dtype=np.float32) for _ in range(5))
    gate = np.ones(N, dtype=np.float32)
    hits = np.zeros((2, N), dtype=np.float32)
    for s in secs:
        if s["kind"] == "stop":
            a, b = max(0, int(s["t"] * SR)), min(N, int(s["en"] * SR))
            gate[a:b] = 0.06
    j = 0
    while j * e16 < total:
        t = j * e16
        pos, bn = j % 16, j // 16
        s, mode = sec_at(t)
        if mode not in MODES:
            j += 1
            continue
        root, up = MODES[mode][bn % 4]
        g = GAIN[mode]
        vel = 0.8 + 0.2 * rng.random()
        if mode == "wonder":
            if pos in (0, 8):
                _add(bass, pizz(root, 0.7), t, 0.55 * g)
            if pos % 2 == 0:
                arp = [m + 12 for m in up]
                _add(box, musicbox(arp[(pos // 2) % len(arp)]), t, (0.24 if pos % 4 == 0 else 0.16) * vel * g)
        elif mode == "signal":
            arp = list(up) + [up[1] + 12, up[2] + 12]
            _add(strings, pizz(arp[(pos * 3) % len(arp)], 0.32), t, (0.28 if pos % 4 == 0 else 0.18) * vel * g)
            if pos % 4 == 0:
                walk = [root, root + 3, root + 5, root + 7]
                _add(bass, soft_bass(walk[(pos // 4) % 4] + 12, beat * 0.95), t, 0.42 * g)
            if pos % 4 == 2:
                _add(clk, tick(rng, 0.9 if pos == 2 else 0.6), t, 1.0)
        elif mode == "winter":
            if pos == 0:
                _add(strings, bowed(root + 12, bar * 1.05), t, 0.55 * g)
                _add(bass, soft_bass(root, bar * 0.98), t, 0.4 * g)
            if pos % 8 == 0:
                _add(pno, felt_piano(FALL[(bn * 2 + pos // 8) % len(FALL)], beat * 2.6), t, 0.26 * vel * g)
        else:                                                           # breakthrough
            if pos == 0:
                for m in up[:3]:
                    _add(pno, felt_piano(m, bar * 0.9), t, 0.12 * g)
                _add(bass, soft_bass(root + 12, bar * 0.98), t, 0.55 * g)
            if pos % 2 == 0:
                arp = list(up) + [m + 12 for m in up]
                _add(strings, pizz(arp[(pos // 2) % len(arp)], 0.4), t, (0.24 if pos % 4 == 0 else 0.16) * vel * g)
            if pos == 0 and bn % 2 == 1:
                for b_at, m in TUNE:
                    if t + b_at * beat < s["en"]:
                        _add(box, musicbox(m + 12, 1.4), t + b_at * beat, 0.26 * g)
        j += 1
    for i, s in enumerate(secs):                                        # 구간 시작 '둥' (첫 화면 포함)
        if s["kind"] in ("hook", "drop", "breakthrough") and s["t"] > 0.05:
            for c in (0, 1):
                _add(hits[c], soft_hit(rng, 0.7), s["t"], 1.0)
    # (0초 '둥'은 뺌 — 2026-11-14 사용자 "처음 시작할 때 나오는 부우웅 하는 효과음은 없애고")
    gsm = uniform_filter1d(gate, int(0.3 * SR)); del gate
    tt = np.arange(N, dtype=np.float32) / SR
    gsm *= np.minimum(1, tt / 1.2) * np.clip((total - tt) / 3.0, 0, 1); del tt
    bus = box * 0.55 + strings * 0.5 + pno * 0.5; del box, strings, pno
    bed = _reverb(bus, rng, 2.6, 0.38); del bus
    bed = bed + (bass * 0.36)[None, :] if bed.ndim == 2 else bed + bass * 0.36
    del bass
    clk2 = np.stack([clk * 0.22, np.roll(clk, int(0.004 * SR)) * 0.22]); del clk
    bed = bed + clk2 if bed.ndim == 2 else bed + clk2[0]
    bed *= gsm
    fx += hits
    return bed, fx, amb


def compose_mint_noir(total: float, plan: list[dict] | None = None, sfx_list=(), seed: int = 53, music: bool = True):
    """(2026-11-14 사용자: 다큐 BGM 비교 중 '2번(어두운 실화 다큐)'이 제일 나음 + "짧은 음악 반복은 피로감")
    음악 = 누아르 변주 판(compose_noir vary=True: 구간마다 조·진행·노래가 바뀌고 가끔 피아노가 쉼),
    효과음·장소 소리 = 지폐 판 그대로(실제 녹음). 구간 이름은 누아르 것(setup·build1·tension·drop·urgent·elegy·grand·outro·stop…)."""
    from .noir import compose_noir
    _, fx, amb = compose_mint(total, None, sfx_list, seed=seed, music=False)
    if not music:
        return _, fx, amb
    bed, _fx2 = compose_noir(total, plan, [], seed=29, music=True, vary=True)
    return bed, fx, amb
