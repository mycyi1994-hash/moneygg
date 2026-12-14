"""롱폼 '편안한' 배경음악 (mood 'calm') — 사용자 지시 2026-10: "bgm 을 빼거나 좀 더 편안한거로 교체해".

레시피: F장조 70bpm, Fmaj9 – Am7 – Dm9 – B♭maj9
  윗소리(A·C·E·G)를 거의 그대로 두고 베이스만 움직임 → 잔잔하고 따뜻함 (긴장·째깍 없음)
  - 펠트 피아노: 마디 첫 박 낮은 근음 + 분산 화음(4분음표, 고조 구간은 8분), 네 마디마다 짧은 노래(F 펜타토닉)
  - 따뜻한 패드(톱니 4겹, 850Hz 로우패스, 1.2초 어택) · 부드러운 사인 베이스
  - 고조(build·drop)도 피아노가 촘촘해지고 아주 작은 킥·브러시가 더해지는 정도
  - 시계·마림바·심장박동·영화식 '쾅' 없음 (paper 음악과 다른 점)
구간표(plan)는 paper 와 같음: hook·setup·build1·stop·tension·build2·drop·outro (박자는 0초부터 하나로 이어짐)
  stop = 음악이 거의 사라짐 · 쾅(hit·thud·boom) = 낮은 피아노 + 부드러운 서브 '둥'
반환: (음악, 효과음) 따로 → render._mix_voice 가 목소리 대비 크기를 따로 맞춤 (음악은 아주 작게, 효과음은 또렷하게)
music=False 면 음악 없이 효과음·환경음만 (에피소드 "bgm": False).
"""

from __future__ import annotations

from .bgm import SR, _add, _hz, _kick, _lp, _reverb, _saw
from .docu import felt_piano, paper_fx, paper_swish, shaker
from .mystery import _sections

BPM = 70
CHORDS = [(41, (57, 60, 64, 67)),        # Fmaj9   (F2 / A3 C4 E4 G4)
          (45, (57, 60, 64, 67)),        # Am7     (A2 / 같은 윗소리)
          (38, (57, 60, 64, 65)),        # Dm9     (D2 / A3 C4 E4 F4)
          (46, (57, 60, 62, 65))]        # B♭maj9  (B♭2 / A3 C4 D4 F4)
MOTIF = [(0.0, 72), (1.0, 69), (2.0, 67), (3.0, 65), (4.5, 67), (5.0, 69)]     # 박 단위 (두 마디), F 펜타토닉
ARP8 = (0, 1, 2, 3, 2, 1, 2, 3)
SEC = {   # arp 0 없음/1 4분/2 8분 · mel 노래 · kick · brush · low(긴장: 낮은 음만) · gain
    "hook":    dict(arp=1, mel=1, kick=0, brush=0, low=0, gain=1.0),
    "setup":   dict(arp=1, mel=1, kick=0, brush=0, low=0, gain=1.0),
    "build1":  dict(arp=2, mel=1, kick=0, brush=1, low=0, gain=1.05),
    "tension": dict(arp=0, mel=0, kick=0, brush=0, low=1, gain=0.85),
    "build2":  dict(arp=2, mel=0, kick=1, brush=1, low=0, gain=1.1),
    "drop":    dict(arp=2, mel=1, kick=1, brush=1, low=0, gain=1.1),
    "outro":   dict(arp=1, mel=1, kick=0, brush=0, low=0, gain=0.9),
}
_PAD: dict = {}


def pad_chord(rng, notes, dur):
    """따뜻한 패드: 음마다 톱니 4겹(±7센트) → 850Hz 로우패스, 1.2초 어택 · 1.4초 꼬리."""
    import numpy as np
    key = (tuple(notes), round(dur, 2))
    if key not in _PAD:
        n = int((dur + 1.4) * SR)
        t = np.arange(n) / SR
        x = sum(_saw(_hz(m), n, rng, (-7, -2, 2, 7)) for m in notes) / len(notes)
        x = _lp(_lp(x, 850), 1400)
        env = np.minimum(1, t / 1.2) * np.clip((dur + 1.4 - t) / 1.4, 0, 1)
        _PAD[key] = x * env * 0.5
    return _PAD[key]


def soft_bass(m, dur):
    import numpy as np
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = _hz(m)
    x = np.sin(2 * np.pi * f * t) + 0.25 * np.sin(2 * np.pi * 2 * f * t)
    return x * np.minimum(1, t / 0.08) * np.exp(-t / 2.2) * np.clip((dur - t) / 0.2, 0, 1) * 0.5


def soft_hit(rng, size=1.0):
    """잔잔한 '둥': 낮은 피아노 두 음(F1·F2) + 55Hz 서브 (영화식 쾅 대신)."""
    import numpy as np
    n = int(2.2 * SR)
    t = np.arange(n) / SR
    sub = np.sin(2 * np.pi * np.cumsum(50 + 25 * np.exp(-t / 0.06)) / SR) * np.minimum(1, t / 0.006) * np.exp(-t / 0.45)
    x = sub * 0.8
    for m in (29, 41):
        p = felt_piano(m, 2.2)
        x[: len(p)] += p * 1.6
    return x * size


def compose_calm(total: float, plan: list[dict] | None = None, sfx_list=(), seed: int = 23, music: bool = True):
    """(음악 (2,N), 효과음 (2,N)) float64. 둘 다 정규화 안 함 (render._mix_voice 가 목소리 대비로 맞춤)."""
    import numpy as np
    from scipy.ndimage import uniform_filter1d

    from .hype import sfx as hype_sfx

    rng = np.random.default_rng(seed)
    N = int(total * SR)
    beat = 60 / BPM
    e8 = beat / 2
    bar = beat * 4
    secs = _sections(plan, total)

    def sec_at(t):
        cur = secs[0]
        for s in secs:
            if s["t"] <= t + 1e-6:
                cur = s
        return cur

    pno, pad, bass, kick, brush = (np.zeros(N) for _ in range(5))
    gate = np.ones(N)
    fx = np.zeros((2, N))

    def both(sig, t0, gain=1.0):
        _add(fx[0], sig, t0, gain)
        _add(fx[1], sig, t0, gain)

    if music:
        for s in secs:                                             # stop = 거의 정적 (패드 꼬리만 아주 작게)
            if s["kind"] == "stop":
                a, b = max(0, int(s["t"] * SR)), min(N, int(s["en"] * SR))
                gate[a:b] = 0.12
        j = 0
        while j * e8 < total:
            t = j * e8
            pos, bn = j % 8, j // 8
            root, up = CHORDS[bn % 4]
            s = sec_at(t)
            cfg = SEC.get(s["kind"], SEC["setup"])
            g = cfg["gain"]
            vel = 0.82 + 0.18 * rng.random()
            if pos == 0:
                _add(pad, pad_chord(rng, up, bar), t, 0.55 * g)
                _add(bass, soft_bass(root, bar * 0.98), t, 0.8 * g)
                _add(pno, felt_piano(root - 12 if root >= 41 else root, bar), t, 0.75 * g)
            if cfg["low"]:
                if pos == 0:
                    _add(pno, felt_piano(root, bar), t + 0.02, 0.5)
                if pos == 4 and bn % 2 == 1:
                    _add(pno, felt_piano(up[3] + 12, 2.5), t, 0.18)    # 높은 한 음 (유리처럼, 아주 작게)
            elif cfg["arp"] == 1 and pos % 2 == 0:
                _add(pno, felt_piano(up[pos // 2], beat * 1.6), t, 0.5 * vel * g)
            elif cfg["arp"] == 2:
                _add(pno, felt_piano(up[ARP8[pos]], beat * 1.1), t, (0.46 if pos % 2 == 0 else 0.34) * vel * g)
            if cfg["mel"] and pos == 0 and bn % 4 == 0:                # 네 마디마다 짧은 노래
                for b_at, m in MOTIF:
                    if t + b_at * beat < s["en"]:
                        _add(pno, felt_piano(m, beat * 1.8), t + b_at * beat, 0.42 * g)
            if cfg["kick"] and pos in (0, 4):
                _add(kick, _lp(_kick(rng, 0.5, 95, 46), 260), t, 0.9 * g)
            if cfg["brush"] and pos % 2 == 1:
                _add(brush, shaker(rng, pos % 4 == 3), t, 0.35 * g)
            j += 1
        for s in secs:                                             # 구간 시작 '둥' (hook·drop)
            if s["kind"] in ("hook", "drop") and s["t"] > 0.05:
                both(soft_hit(rng, 0.7 if s["kind"] == "hook" else 0.85), s["t"])
        both(soft_hit(rng, 0.6), 0.0)

    # 장면 효과음 (종이·환경음)
    for e in sfx_list or ():
        typ, t0, gn = e.get("type", "hit"), float(e["t"]), float(e.get("gain", 1.0))
        if typ in ("whoosh", "swoosh"):
            d = e.get("dur") or 0.45
            w = paper_swish(rng, d)
            _add(fx[0], w[0], t0 - d * 0.7, gn)
            _add(fx[1], w[1], t0 - d * 0.7, gn)
            continue
        if typ in ("hit", "thud", "boom"):
            if t0 < 0.05:
                continue
            both(soft_hit(rng, 0.75), t0, gn)
            continue
        sig = paper_fx(typ, rng, e.get("dur"))
        if sig is not None:
            sig = sig / max(1.0, float(np.max(np.abs(sig))) / 0.9)
        else:
            try:
                sig = hype_sfx(typ, rng, e.get("dur"))
            except ValueError:
                continue
        both(sig, t0, gn * 0.8)

    tt = np.arange(N) / SR
    gsm = uniform_filter1d(gate, int(0.25 * SR))                    # 정적은 0.25초에 걸쳐 부드럽게
    dry = pno * 0.55 + pad * 0.32 + bass * 0.3 + kick * 0.35 + brush * 0.22
    bed = _reverb(pno * 0.55 + pad * 0.2, rng, 2.8, 0.38) + np.stack([dry - pno * 0.55 - pad * 0.2] * 2)
    bed = bed * gsm * np.minimum(1, tt / 1.0) * np.clip((total - tt) / 2.5, 0, 1)    # 처음·끝 부드럽게
    fx_rev = _reverb((fx[0] + fx[1]) * 0.12, rng, 2.2, 0.3) - np.stack([(fx[0] + fx[1]) * 0.12] * 2) * 0.7
    return bed, fx + fx_rev
