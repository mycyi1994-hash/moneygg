"""현대 AI·과학 롱폼용 배경음악 (mood 'ai', 2026-11-09) — only-AI 채널.

말 밑에 아주 작게 깔고(calm 과 같은 크기 기준), 장마다 분위기를 바꿈. 76bpm, 코드로 작곡(저작권 문제 없음).
  wonder 경이       우주·뇌·미시세계·'처음 본 것': F장조 리디안 빛 — 밝은 패드 + 높은 종소리(FM 벨) 8분 분산 + 낮은 지속음
  signal 신호       컴퓨터·회사·경쟁: D단조 — 짧은 신스 플럭 16분 분산 + 8분 베이스 맥박 + 1·3박 낮은 '둥'
  winter 겨울       위기·좌절·추락: A단조 — 어두운 현악 패드 + 펠트 피아노 단음이 내려감, 박자 없음
  breakthrough 돌파 반등·발표·정점: D장조 — 밝은 패드 + 피아노 8분 분산이 올라감 + 두 마디마다 오르는 노래, 구간 시작에 부풀어 오름
  stop             반전 직전 정적(0.45초) — 구간표가 stop 다음에 tension 을 넣으므로 tension 은 signal 로 이어짐
기본 구간 이름도 받음: hook·setup·outro → wonder, build1·tension·build2 → signal, drop → breakthrough.
반환: (음악 (2,N), 효과음 (2,N)) — render._mix_voice 가 목소리 대비 크기를 맞춤. music=False 면 효과음만.
"""

from __future__ import annotations

from .bgm import SR, _add, _hz, _lp, _reverb, _saw
from .calm import soft_bass, soft_hit
from .docu import felt_piano
from .mystery import _sections
from .noir import compose_noir, dark_pad, pulse

BPM = 76
MODES = {
    "wonder": [(41, (57, 60, 64, 71)), (45, (57, 60, 64, 71)), (36, (55, 60, 62, 64)), (43, (55, 57, 62, 64))],   # Fmaj7#11 · Am(add9) · C(add9) · G6sus2
    "signal": [(38, (57, 62, 65, 69)), (34, (58, 62, 65, 70)), (41, (57, 60, 65, 69)), (36, (55, 60, 64, 67))],   # Dm · B♭ · F · C
    "winter": [(45, (57, 60, 64)), (41, (57, 60, 65)), (40, (55, 60, 64)), (40, (56, 59, 64))],                   # Am · F · C/E · E
    "breakthrough": [(38, (62, 66, 69, 74)), (37, (61, 64, 69, 73)), (35, (59, 62, 66, 71)), (43, (59, 62, 67, 71))],  # D · A/C# · Bm · G
}
BASE = {"hook": "wonder", "setup": "wonder", "outro": "wonder", "build1": "signal", "tension": "signal", "build2": "signal",
        "drop": "breakthrough"}
GAIN = {"wonder": 0.9, "signal": 1.55, "winter": 1.6, "breakthrough": 1.0}   # 구간끼리 크기 차이 5dB 안으로
RISE = [(0.0, 74), (1.0, 76), (2.0, 78), (3.0, 81), (4.0, 83), (6.0, 81)]     # 돌파: 박 단위 두 마디, 오르는 노래
FALL = [62, 60, 59, 57, 55, 57, 52, 50]                                       # 겨울: 2박마다 한 음씩 내려감
_C: dict = {}


def bright_pad(rng, notes, dur):
    """밝은 패드: 톱니 3겹 → 1.8kHz 로우패스, 1.5초 어택 · 2초 꼬리."""
    import numpy as np
    key = ("bp", tuple(notes), round(dur, 2))
    if key not in _C:
        n = int((dur + 2.0) * SR)
        t = np.arange(n) / SR
        x = sum(_saw(_hz(m), n, rng, (-7, 0, 7)) for m in notes) / len(notes)
        x = _lp(_lp(x, 1800), 2400)
        _C[key] = x * np.minimum(1, t / 1.5) * np.clip((dur + 2.0 - t) / 2.0, 0, 1) * 0.45
    return _C[key]


def bell(m, dur=1.8):
    """FM 종소리 (셀레스타·글로켄 느낌): 반송파 + 3.5배 변조, 변조 깊이가 빨리 줄어듦."""
    import numpy as np
    key = ("bell", m, round(dur, 2))
    if key not in _C:
        n = int(dur * SR)
        t = np.arange(n) / SR
        f = _hz(m)
        idx = 2.2 * np.exp(-t / 0.18)
        x = np.sin(2 * np.pi * f * t + idx * np.sin(2 * np.pi * 3.5 * f * t)) * np.exp(-t / (dur * 0.38))
        _C[key] = _lp(x * np.minimum(1, t / 0.003), 5200) * 0.5
    return _C[key]


def pluck(m, dur=0.22):
    """짧은 신스 플럭: 톱니 하나, 빨리 사라지는 소리 + 1.6kHz 로우패스 (말소리를 덮지 않게)."""
    import numpy as np
    key = ("pl", m, round(dur, 3))
    if key not in _C:
        n = int(dur * SR)
        t = np.arange(n) / SR
        x = 2 * ((t * _hz(m)) % 1.0) - 1
        _C[key] = _lp(x * np.exp(-t / (dur * 0.35)) * np.minimum(1, t / 0.002), 1600) * 0.5
    return _C[key]


def drone(m, dur):
    """낮은 지속음: 사인 + 약한 2배음, 천천히 들어오고 나감."""
    import numpy as np
    key = ("dr", m, round(dur, 2))
    if key not in _C:
        n = int(dur * SR)
        t = np.arange(n) / SR
        f = _hz(m)
        x = np.sin(2 * np.pi * f * t) + 0.18 * np.sin(4 * np.pi * f * t)
        _C[key] = x * np.minimum(1, t / 1.2) * np.clip((dur - t) / 1.2, 0, 1) * 0.5
    return _C[key]


def swell(rng, dur=2.0):
    """부풀어 오르는 소리: 낮게 거른 잡음이 점점 커졌다 멈춤 (돌파 구간 시작 직전)."""
    import numpy as np
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = _lp(rng.standard_normal(n), 900) * (t / dur) ** 2.2
    return x * 0.35


def compose_ai(total: float, plan: list[dict] | None = None, sfx_list=(), seed: int = 41, music: bool = True):
    """(음악 (2,N), 효과음 (2,N)) float64. 정규화 안 함 (render._mix_voice 가 목소리 대비로 맞춤)."""
    import numpy as np
    from scipy.ndimage import uniform_filter1d

    rng = np.random.default_rng(seed)
    N = int(total * SR)
    _, fx = compose_noir(total, None, sfx_list, seed=seed, music=False)      # 장면 효과음·환경음은 누아르와 같은 처리
    fx = np.asarray(fx, dtype=np.float32)                                    # 30분 넘는 롱폼: 배열을 32비트로 (메모리 절반)
    if not music:
        return np.zeros((2, N), dtype=np.float32), fx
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

    pad, keys_bus, bass, low, pno = (np.zeros(N, dtype=np.float32) for _ in range(5))
    gate = np.ones(N, dtype=np.float32)
    hits = np.zeros((2, N), dtype=np.float32)
    for s in secs:
        if s["kind"] == "stop":
            a, b = max(0, int(s["t"] * SR)), min(N, int(s["en"] * SR))
            gate[a:b] = 0.08
    j = 0
    while j * e16 < total:
        t = j * e16
        pos, bn = j % 16, j // 16
        s, mode = sec_at(t)
        if mode not in MODES:                                         # stop 등 → 앞 분위기를 아주 작게 이어감
            j += 1
            continue
        root, up = MODES[mode][bn % 4]
        g = GAIN[mode]
        vel = 0.8 + 0.2 * rng.random()
        if mode == "wonder":
            if pos == 0:
                _add(pad, bright_pad(rng, up, bar), t, 0.55 * g)
                _add(low, drone(root - 12 if root > 40 else root, bar + 0.5), t, 0.35 * g)
            if pos % 2 == 0:
                hi = [m + 12 for m in up] + [up[0] + 24]
                _add(keys_bus, bell(hi[(pos // 2) % len(hi)]), t, (0.2 if pos % 4 == 0 else 0.13) * vel * g)
        elif mode == "signal":
            if pos == 0:
                _add(pad, dark_pad(rng, up, bar), t, 0.4 * g)
            arp = list(up) + [up[1] + 12]
            _add(keys_bus, pluck(arp[pos % len(arp)] + 12), t, (0.24 if pos % 4 == 0 else 0.15) * vel * g)
            if pos % 2 == 0:
                _add(bass, soft_bass(root + 12, e16 * 1.8), t, 0.42 * g)
            if pos in (0, 8):
                _add(low, pulse(rng, 1.0 if pos == 0 else 0.7), t, 0.6 * g)
        elif mode == "winter":
            if pos == 0:
                _add(pad, dark_pad(rng, up, bar), t, 0.6 * g)
                _add(bass, soft_bass(root, bar * 0.98), t, 0.5 * g)
            if pos % 8 == 0:
                _add(pno, felt_piano(FALL[(bn * 2 + pos // 8) % len(FALL)] + 12, beat * 2.6), t, 0.26 * vel * g)
        else:                                                         # breakthrough
            if pos == 0:
                _add(pad, bright_pad(rng, up, bar), t, 0.5 * g)
                _add(bass, soft_bass(root + 12, bar * 0.98), t, 0.6 * g)
            if pos % 2 == 0:
                arp = list(up) + [m + 12 for m in up]
                _add(pno, felt_piano(arp[(pos // 2) % len(arp)], beat * 0.9), t, (0.3 if pos % 4 == 0 else 0.22) * vel * g)
            if pos == 0 and bn % 2 == 1:
                for b_at, m in RISE:
                    if t + b_at * beat < s["en"]:
                        _add(pno, felt_piano(m, beat * 1.3), t + b_at * beat, 0.26 * g)
        j += 1
    for i, s in enumerate(secs):                                      # 구간 시작 표시: 돌파 앞 부풀기 · 첫 화면과 구간 시작 '둥'
        if keys[i] == "breakthrough" and s["t"] > 2.0:
            w = swell(rng, 2.0)
            _add(hits[0], w, s["t"] - 2.0, 0.6)
            _add(hits[1], w, s["t"] - 2.0, 0.6)
        if s["kind"] in ("hook", "drop", "breakthrough") and s["t"] > 0.05:
            for c in (0, 1):
                _add(hits[c], soft_hit(rng, 0.75), s["t"], 1.0)
    for c in (0, 1):
        _add(hits[c], soft_hit(rng, 0.6), 0.0, 1.0)
    gsm = uniform_filter1d(gate, int(0.3 * SR)); del gate
    tt = np.arange(N, dtype=np.float32) / SR
    gsm *= np.minimum(1, tt / 1.5) * np.clip((total - tt) / 3.0, 0, 1); del tt
    bus = keys_bus * 0.5 + pno * 0.5 + pad * 0.25; del keys_bus, pno
    bed = _reverb(bus, rng, 3.6, 0.45); del bus
    mono = bass * 0.34 + low * 0.45 + pad * 0.12; del bass, low, pad
    bed += mono; del mono
    bed *= gsm; del gsm
    fx += hits
    return bed, fx
