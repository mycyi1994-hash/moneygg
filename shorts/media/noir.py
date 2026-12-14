"""실화 다큐(실사 다큐 모드)용 배경음악 (mood 'noir') — 사기·범죄 실화를 영화처럼 들려줄 때.

레시피: D단조 60bpm, Dm(add9) – B♭maj7 – Gm9 – A7sus4
  - 아주 낮고 어두운 패드(톱니 4겹, 600Hz 로우패스, 2초 어택) · 깊은 사인 베이스
  - 펠트 피아노: 마디 첫 박 낮은 근음, 네 마디마다 높은 노래 한 줄(D 자연단음계, 아주 작게)
  - 긴장(tension) 구간: 낮은 '둥…둥' 맥박(1·3박) + 높은 유리 같은 한 음
  - 고조(build·drop): 피아노 분산 화음 8분음표 + 부드러운 낮은 맥박
  - 째깍·마림바·드럼 없음 (calm 과 같은 원칙: 말 밑에 아주 작게)
  - urgent(긴박)·elegy(애도)·grand(화려함) 구간 (9점 행동강령: 분위기 3가지 이상, 같은 음악 3분 넘게 금지)
  - jazz 구간 (1920년대 '마법사의 여름'): F장조 스트라이드 피아노 — 왼손 '쿵(베이스)·짝(화음)' 번갈아, 오른손 싱코페이션 한 줄
    F6 – D7 – Gm7 – C7 (래그타임 돌림 화음). 같은 60bpm 위에서 8분음표로 쳐서 120bpm 느낌
구간표(plan)는 paper·calm 과 같음: hook·setup·build1·stop·tension·build2·drop·outro
반환: (음악, 효과음) 따로 → render._mix_voice 가 목소리 대비 크기를 따로 맞춤. music=False 면 효과음·환경음만.
"""

from __future__ import annotations

from .bgm import SR, _add, _hz, _lp, _reverb, _saw
from .calm import soft_bass, soft_hit
from .docu import felt_piano, paper_fx, paper_swish
from .mystery import _sections

BPM = 60
CHORDS = [(38, (57, 62, 64, 65)),        # Dm(add9)  (D2 / A3 D4 E4 F4)
          (34, (57, 62, 65, 69)),        # B♭maj7    (B♭1 / A3 D4 F4 A4)
          (31, (57, 58, 62, 65)),        # Gm9       (G1 / A3 B♭3 D4 F4)
          (33, (55, 57, 62, 64))]        # A7sus4    (A1 / G3 A3 D4 E4)
MOTIF = [(0.0, 74), (1.5, 72), (2.0, 69), (3.0, 65), (5.0, 64), (6.0, 62)]     # 박 단위 (두 마디), D 자연단음계
# vary=True (2026-11-14 사용자 "너무 짧은 음악을 계속 써서 피로감"): 네 마디 묶음마다 진행 A·B·A·C, 노래 세 가지를 돌려 씀,
# 네 번째 묶음마다 피아노를 빼고 패드·베이스만(숨 쉴 틈), 구간마다 조를 옮김(KEYS) → 같은 16초가 연달아 2번 넘게 나오지 않음.
CHORDS_B = [(38, (57, 62, 65, 69)), (31, (58, 62, 65, 70)), (34, (58, 62, 65, 69)), (33, (57, 61, 64, 69))]   # Dm · Gm(add9) · B♭maj7 · A
CHORDS_C = [(41, (57, 60, 65, 69)), (40, (55, 60, 64, 67)), (38, (57, 62, 65, 69)), (34, (58, 62, 65, 70))]   # F · C/E · Dm · B♭
PROGS = [CHORDS, CHORDS_B, CHORDS, CHORDS_C]
MOTIFS = [MOTIF, [(0.0, 69), (1.0, 72), (2.0, 74), (4.0, 72), (5.0, 69), (6.0, 65)],
          [(0.0, 77), (2.0, 76), (3.0, 74), (4.0, 72), (6.0, 69)]]
KEYS = [0, 3, -2, 2, -4, 5, -1, 4]
ARP8 = (0, 1, 2, 3, 2, 1, 2, 3)
SEC = {   # arp 0 없음/2 8분 · mel 노래 · pulse 낮은 맥박 · glass 높은 한 음 · gain
    "hook":    dict(arp=0, mel=1, pulse=1, glass=0, gain=1.0),
    "setup":   dict(arp=0, mel=1, pulse=0, glass=0, gain=0.95),
    "build1":  dict(arp=2, mel=1, pulse=1, glass=0, gain=1.0),
    "tension": dict(arp=0, mel=0, pulse=1, glass=1, gain=0.9),
    "build2":  dict(arp=2, mel=0, pulse=1, glass=1, gain=1.05),
    "drop":    dict(arp=2, mel=1, pulse=1, glass=0, gain=1.05),
    "outro":   dict(arp=0, mel=1, pulse=0, glass=0, gain=0.85),
    "jazz":    dict(arp=0, mel=0, pulse=0, glass=0, gain=0.8, stride=1),
    # 9점 행동강령 (2026-10-21): 음악 분위기 3가지 이상 · 같은 음악 3분 넘게 이어지지 않게 → 장마다 다른 색
    "urgent":  dict(arp=0, mel=0, pulse=0, glass=0, gain=0.9, mode="urgent"),   # 긴박: 반음씩 내려가는 베이스 위 8분 스타카토 + 매 박 맥박
    "elegy":   dict(arp=0, mel=0, pulse=0, glass=0, gain=0.85, mode="elegy"),   # 애도: 느린 분산 화음 + 내려가는 긴 노래 (몰락·죽음)
    "grand":   dict(arp=0, mel=0, pulse=0, glass=0, gain=0.85, mode="grand"),   # 화려함: B♭장조 두 옥타브 분산 화음 (전성기·부)
}
MODES = {
    "urgent": [(38, (50, 57, 62)), (37, (49, 57, 64)), (36, (48, 57, 65)), (35, (47, 55, 62))],          # Dm · A/C# · F/C · G/B (반음 하행)
    "elegy":  [(38, (62, 65, 69, 74)), (34, (62, 65, 70, 74)), (41, (60, 65, 69, 72)), (33, (61, 64, 67, 69))],   # Dm · B♭ · F · A
    "grand":  [(34, (58, 62, 65, 69)), (31, (58, 62, 65, 67)), (39, (58, 63, 67, 70)), (41, (57, 60, 65, 69))],   # B♭maj7 · Gm7 · E♭maj7 · F
}
ELEGY_MEL = [(0.0, 81), (1.5, 79), (2.0, 77), (4.0, 76), (6.0, 74)]       # 박 단위 두 마디, 내려가는 긴 음
GRAND_MEL = [(0.0, 77), (1.0, 79), (2.0, 81), (3.0, 82), (4.0, 81), (6.0, 77)]
JAZZ = [(41, (57, 60, 62, 65)),          # F6   (F2 / A3 C4 D4 F4)
        (38, (54, 57, 60, 62)),          # D7   (D2 / F#3 A3 C4 D4)
        (43, (55, 58, 62, 65)),          # Gm7  (G2 / G3 B♭3 D4 F4)
        (36, (52, 55, 58, 60))]          # C7   (C2 / E3 G3 B♭3 C4)
JMEL = [(0.0, 77), (0.75, 74), (1.0, 72), (1.5, 69), (2.5, 72), (3.0, 74), (3.5, 77)]   # 박 단위 한 마디, F장조 5음
_PAD: dict = {}


def dark_pad(rng, notes, dur):
    """어두운 패드: 음마다 톱니 4겹(±6센트) → 600Hz 로우패스, 2초 어택 · 2초 꼬리."""
    import numpy as np
    key = (tuple(notes), round(dur, 2))
    if key not in _PAD:
        n = int((dur + 2.0) * SR)
        t = np.arange(n) / SR
        x = sum(_saw(_hz(m), n, rng, (-6, -2, 2, 6)) for m in notes) / len(notes)
        x = _lp(_lp(x, 600), 900)
        env = np.minimum(1, t / 2.0) * np.clip((dur + 2.0 - t) / 2.0, 0, 1)
        _PAD[key] = x * env * 0.5
    return _PAD[key]


def pulse(rng, size=1.0):
    """낮은 맥박 '둥': 46Hz 서브가 살짝 내려가며 0.35초에 사라짐 (심장 소리보다 부드럽게)."""
    import numpy as np
    n = int(0.9 * SR)
    t = np.arange(n) / SR
    x = np.sin(2 * np.pi * np.cumsum(44 + 18 * np.exp(-t / 0.05)) / SR) * np.minimum(1, t / 0.008) * np.exp(-t / 0.3)
    return _lp(x, 180) * size


def compose_noir(total: float, plan: list[dict] | None = None, sfx_list=(), seed: int = 29, music: bool = True, vary: bool = False):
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

    pno, pad, bass, low = (np.zeros(N) for _ in range(4))
    gate = np.ones(N)
    fx = np.zeros((2, N))

    def both(sig, t0, gain=1.0):
        _add(fx[0], sig, t0, gain)
        _add(fx[1], sig, t0, gain)

    if music:
        for s in secs:                                             # stop = 거의 정적
            if s["kind"] == "stop":
                a, b = max(0, int(s["t"] * SR)), min(N, int(s["en"] * SR))
                gate[a:b] = 0.1
        j = 0
        while j * e8 < total:
            t = j * e8
            pos, bn = j % 8, j // 8
            root, up = CHORDS[bn % 4]
            s = sec_at(t)
            cfg = SEC.get(s["kind"], SEC["setup"])
            ks, rest = 0, False
            if vary:
                si = secs.index(s)
                ks = KEYS[si % len(KEYS)]                               # 구간마다 조를 옮김
                b0 = int(s["t"] / bar + 1e-6)                           # 구간 안에서 몇 번째 마디인지
                g4 = max(0, bn - b0) // 4
                root, up = PROGS[g4 % 4][bn % 4]
                rest = g4 % 4 == 3                                      # 네 번째 묶음: 피아노 쉼
                root, up = root + ks, tuple(m + ks for m in up)
            g = cfg["gain"]
            vel = 0.8 + 0.2 * rng.random()
            mode = cfg.get("mode")
            if mode:                                                # 분위기 구간 (긴박·애도·화려함)
                mr, mu = MODES[mode][bn % 4]
                mr, mu = mr + ks, tuple(m + ks for m in mu)
                if mode == "urgent":
                    if pos == 0:
                        _add(pad, dark_pad(rng, mu, bar), t, 0.5 * g)
                        _add(bass, soft_bass(mr + 12, bar * 0.98), t, 0.6 * g)
                    _add(pno, felt_piano(mr + (12 if pos % 2 else 24), beat * 0.22), t, (0.42 if pos % 4 == 0 else 0.26) * vel * g)
                    if pos % 2 == 0:
                        _add(low, pulse(rng, 1.0 if pos == 0 else 0.62), t, 0.75 * g)
                    if pos in (3, 7):
                        _add(pno, felt_piano(mu[-1] + 12, beat * 0.3), t, 0.1 * g)
                elif mode == "elegy":
                    if pos == 0:
                        _add(pad, dark_pad(rng, mu, bar), t, 0.55 * g)
                        _add(bass, soft_bass(mr + 12, bar * 0.98), t, 0.55 * g)
                    if pos % 2 == 0:
                        _add(pno, felt_piano(mu[pos // 2], beat * 2.4), t, 0.24 * vel * g)
                    if pos == 0 and bn % 2 == 0:
                        for b_at, m in ELEGY_MEL:
                            if t + b_at * beat < s["en"]:
                                _add(pno, felt_piano(m + ks, beat * 2.6), t + b_at * beat, 0.28 * g)
                else:                                               # grand
                    if pos == 0:
                        _add(pad, dark_pad(rng, mu, bar), t, 0.45 * g)
                        _add(bass, soft_bass(mr + 12, bar * 0.5), t, 0.6 * g)
                    if pos == 4:
                        _add(bass, soft_bass(mr + 19, bar * 0.48), t, 0.45 * g)
                    arp = list(mu) + [m + 12 for m in mu]
                    _add(pno, felt_piano(arp[pos], beat * 0.9), t, (0.3 if pos % 2 == 0 else 0.22) * vel * g)
                    if pos == 0 and bn % 2 == 1:
                        for b_at, m in GRAND_MEL:
                            if t + b_at * beat < s["en"]:
                                _add(pno, felt_piano(m + ks, beat * 1.2), t + b_at * beat, 0.26 * g)
                j += 1
                continue
            if cfg.get("stride"):                                   # 1920년대 스트라이드: 짝수 8분 = 베이스(근음·5도), 홀수 = 짧은 화음
                jr, jc = JAZZ[bn % 4]
                if pos % 2 == 0:
                    _add(pno, felt_piano(jr + (7 if pos in (2, 6) else 0), beat * 0.9), t, 0.5 * g * vel)
                else:
                    for m in jc:
                        _add(pno, felt_piano(m + 12, beat * 0.32), t, 0.17 * g * vel)
                if pos == 0 and bn % 2 == 1:
                    for b_at, m in JMEL:
                        if t + b_at * beat < s["en"]:
                            _add(pno, felt_piano(m, beat * 0.6), t + b_at * beat, 0.24 * g)
                j += 1
                continue
            if pos == 0:
                _add(pad, dark_pad(rng, up, bar), t, 0.6 * g)
                _add(bass, soft_bass(root + 12, bar * 0.98), t, 0.75 * g)
                if not rest:
                    _add(pno, felt_piano(root + 12, bar), t, 0.55 * g)
            if cfg["pulse"] and pos in (0, 4):
                _add(low, pulse(rng, 1.0 if pos == 0 else 0.7), t, 0.8 * g)
            if cfg["glass"] and pos == 4 and bn % 2 == 1:
                _add(pno, felt_piano(up[3] + 12, 3.0), t, 0.16)    # 높은 한 음 (유리처럼, 아주 작게)
            if cfg["arp"] == 2 and not rest:
                _add(pno, felt_piano(up[ARP8[pos]], beat * 1.1), t, (0.36 if pos % 2 == 0 else 0.26) * vel * g)
            if cfg["mel"] and pos == 0 and bn % 4 == 2 and not rest:   # 네 마디마다 높은 노래 한 줄
                mot = MOTIFS[(bn // 4) % len(MOTIFS)] if vary else MOTIF
                for b_at, m in mot:
                    if t + b_at * beat < s["en"]:
                        _add(pno, felt_piano(m + ks, beat * 2.2), t + b_at * beat, 0.3 * g)
            j += 1
        for s in secs:                                             # 구간 시작 '둥' (hook·drop)
            if s["kind"] in ("hook", "drop") and s["t"] > 0.05:
                both(soft_hit(rng, 0.7 if s["kind"] == "hook" else 0.85), s["t"])
        if not vary:                                               # 0초 '둥' (vary 판은 뺌 — 사용자 "시작 부우웅 없애고")
            both(soft_hit(rng, 0.6), 0.0)

    for e in sfx_list or ():                                       # 장면 효과음·환경음
        typ, t0, gn = e.get("type", "hit"), float(e["t"]), float(e.get("gain", 1.0))
        if typ in ("whoosh", "swoosh"):
            d = e.get("dur") or 0.45
            w = paper_swish(rng, d)
            _add(fx[0], w[0], t0 - d * 0.7, gn * 0.7)
            _add(fx[1], w[1], t0 - d * 0.7, gn * 0.7)
            continue
        if typ in ("hit", "thud", "boom"):
            if t0 < 0.05:
                continue
            both(soft_hit(rng, 0.8), t0, gn)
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
    gsm = uniform_filter1d(gate, int(0.3 * SR))
    dry = pno * 0.5 + pad * 0.36 + bass * 0.32 + low * 0.45
    bed = _reverb(pno * 0.5 + pad * 0.22, rng, 3.4, 0.42) + np.stack([dry - pno * 0.5 - pad * 0.22] * 2)
    bed = bed * gsm * np.minimum(1, tt / 1.5) * np.clip((total - tt) / 3.0, 0, 1)
    fx_rev = _reverb((fx[0] + fx[1]) * 0.12, rng, 2.4, 0.3) - np.stack([(fx[0] + fx[1]) * 0.12] * 2) * 0.7
    return bed, fx + fx_rev
