"""Mystery Lab 전용 '미스터리' 배경음악 + 효과음 (코드 작곡, 저작권 걱정 없음).

조사 결과를 따른 레시피 (영화 예고편·미스터리 라이브러리 음악 공통점):
  - D단조 + 프리지안 E♭(♭2) + 화성단음계 A(C#) — Dm(add9) · B♭maj7 · E♭maj7/D · A7(♭9), 120bpm
  - 폰 스피커는 500Hz 아래를 거의 못 냄 → 음악의 '존재감'은 배음에서: 시계 째깍(2.4~5kHz),
    스트레인저 띵스식 아르페지오(사각파+서브), 맥동 베이스의 찌그러뜨린 '폰 레이어'(400Hz~2.5kHz)
  - 긴장 = 음높이·필터·음 밀도·음량을 함께 올림. 반전 앞 '스톱다운'(완전 정적) → 쿵 + 브람 → 드롭

구간(plan = [{t, kind}], 장면 데이터가 줌; 구간이 시작될 때마다 박자를 새로 맞춤):
  hook    — 0초: 임팩트 + Dm(maj9) 스탭 + 시계 + 벨 '질문' 모티프
  setup   — 맥동 베이스(8분) + 아르페지오(8분, 어둡게) + 시계     (groove = setup)
  build1  — 심장박동 킥 + 아르페지오 16분, 필터가 열림
  stop    — 정적 (5ms 페이드로 뚝 끊김)
  tension — 드론 + 시계 + 4분 베이스 + 심장박동 + 벨
  build2  — 16분 하이햇·베이스, 박마다 심장박동, 필터 활짝, +3dB, 끝 3초 셰퍼드 라이저, 마지막 0.5초 정적
            (build = build2)
  drop    — 공개: 임팩트 + 브람, 하프타임 킥·클랩, 16분 하이햇, 아르페지오 최대
  outro   — 드론 + 시계 + 벨, 풀리지 않는 A7(♭9)로 끝, 마지막 프레임에 역심벌이 끝나 0초 임팩트로 루프
"""

from __future__ import annotations

from .bgm import SR, _add, _bp, _hp, _hz, _lp, _reverb, _saw, _sweep_lp

BPM = 120
# (아르페지오 5음: 근·3·5·7(또는 9)·옥타브, 베이스 근음, 패드)
CHORDS = [
    ((62, 65, 69, 76, 77), 38, (50, 53, 57, 64)),        # Dm(add9)
    ((58, 62, 65, 69, 70), 34, (46, 50, 53, 57)),        # B♭maj7
    ((63, 67, 70, 74, 75), 38, (51, 55, 58, 62)),        # E♭maj7/D  (♭2 의 서늘함)
    ((57, 61, 64, 67, 70), 33, (45, 49, 52, 55, 58)),    # A7(♭9)
]
UPDOWN = [0, 1, 2, 3, 4, 3, 2, 1]
HOOK_CHORD = (38, 50, 53, 57, 61, 64)                    # Dm(maj9): D2 / D3 F3 A3 C#4 E4
BELL = [(0.0, 74), (0.5, 75), (1.0, 74), (2.0, 69)]      # 박 단위: D5 E♭5 D5 A4 (8분 8분 4분 2분)
ALIAS = {"groove": "setup", "build": "build2"}
SEC = {   # tick 시계 · arp/bass 음표 간격(16분 몇 개) · heart 박당 · hats · kit · bell · cut 필터(시작, 끝) · gain
    "hook":    dict(tick=1, arp=0, bass=0, heart=0, hats=0, kit=0, bell=1, cut=(700, 700), gain=1.0),
    "setup":   dict(tick=1, arp=2, bass=2, heart=0, hats=0, kit=0, bell=0, cut=(700, 1000), gain=1.0),
    "build1":  dict(tick=1, arp=1, bass=2, heart=2, hats=0, kit=0, bell=0, cut=(1000, 1800), gain=1.0),
    "tension": dict(tick=1, arp=0, bass=4, heart=2, hats=0, kit=0, bell=1, cut=(700, 700), gain=0.9),
    "build2":  dict(tick=0, arp=1, bass=1, heart=1, hats=1, kit=0, bell=0, cut=(1800, 3500), gain=1.41),
    "drop":    dict(tick=0, arp=1, bass=2, heart=0, hats=1, kit=1, bell=0, cut=(3500, 3500), gain=1.25),
    "outro":   dict(tick=1, arp=0, bass=0, heart=0, hats=0, kit=0, bell=1, cut=(700, 700), gain=0.9),
}


# ---------------------------------------------------------------- 소리 하나하나
def _env(n, attack, decay):
    import numpy as np
    t = np.arange(n) / SR
    return np.minimum(1, t / max(attack, 1e-4)) * np.exp(-t / decay)


def tick(rng, hi=True):
    """시계 째깍 (폰에서 가장 잘 들리는 층). hi=False 면 '똑'."""
    import numpy as np
    n = int(0.06 * SR)
    t = np.arange(n) / SR
    f1, f2 = (3200, 5100) if hi else (2400, 3600)
    x = (np.sin(2 * np.pi * f1 * t) + 0.6 * np.sin(2 * np.pi * f2 * t)) * np.exp(-t / 0.01)
    x[: int(0.002 * SR)] += _hp(rng.standard_normal(int(0.002 * SR)), 4000) * 0.6
    return x * 0.5


def arp_note(rng, m, cut, dur=0.24):
    """사각파 + 한 옥타브 아래 서브(70%), 12dB 로우패스, 10ms 어택 · 180ms 감쇠."""
    import numpy as np
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = _hz(m)
    x = np.sign(np.sin(2 * np.pi * f * t + rng.random())) + 0.7 * np.sign(np.sin(2 * np.pi * f / 2 * t))
    return _lp(x, cut) * _env(n, 0.01, 0.18) * 0.5


def pulse_bass(rng, m, dur):
    """맥동 베이스: 톱니파 로우패스 300Hz + 120ms 필터 엔벨로프, 그리고 폰용 찌그러뜨린 배음 층."""
    import numpy as np
    n = int(dur * SR)
    x = _saw(_hz(m), n, rng, (-5, 5))
    body = _sweep_lp(x, lambda s: 300 + 600 * np.exp(-s / 0.12)) * _env(n, 0.004, dur * 0.7)
    phone = _bp(np.tanh(6 * body), 400, 2500) * 0.32           # -10dB
    return body + phone


def heart(rng, vel=1.0):
    """심장박동 킥: 120→55Hz 40ms, 250ms 감쇠 + 5kHz 클릭 (폰에서도 '툭' 들림)."""
    import numpy as np
    n = int(0.4 * SR)
    t = np.arange(n) / SR
    f = 55 + 65 * np.exp(-t / 0.013)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.25)
    x[: int(0.002 * SR)] += np.sin(2 * np.pi * 5000 * t[: int(0.002 * SR)]) * 0.5
    return np.tanh(1.4 * x) * vel


def bell_fm(m, dur=2.0, vel=1.0):
    """FM 벨 (1:3.5, 지수 3→0 이 1.5초)."""
    import numpy as np
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = _hz(m)
    idx = 3 * np.exp(-t / 0.5)
    x = np.sin(2 * np.pi * f * t + idx * np.sin(2 * np.pi * f * 3.5 * t))
    return x * _env(n, 0.002, 0.7) * vel * 0.5


def impact(rng, size=1.0):
    """서브 110→40Hz + 바디(탐 180→60Hz, 드라이브) + 1.5kHz 위 트랜지언트 + 폰용 중역."""
    import numpy as np
    n = int(1.6 * SR)
    t = np.arange(n) / SR
    sub = np.sin(2 * np.pi * np.cumsum(40 + 70 * np.exp(-t / 0.1)) / SR) * np.minimum(1, t / 0.005) * np.exp(-t / 0.55)
    body = np.tanh(2.5 * np.sin(2 * np.pi * np.cumsum(60 + 120 * np.exp(-t / 0.05)) / SR) * np.exp(-t / 0.18))
    tr = np.zeros(n)
    m = int(0.02 * SR)
    tr[:m] = _hp(rng.standard_normal(m), 1500) * np.linspace(1, 0, m)
    mid = _bp(np.tanh(4 * body), 300, 3000) * 0.8               # 폰에서도 '쿵'이 들리게
    return (sub * 0.9 + body * 0.6 + mid + tr * 0.7) * size


def braam(rng, dur=2.4):
    """D1 D2 A2 E♭3 톱니 ±10센트, 드라이브, 필터 200→1500Hz(150ms)→400Hz(1.5s)."""
    import numpy as np
    n = int(dur * SR)
    x = sum(_saw(_hz(m), n, rng, (-10, 10)) for m in (26, 38, 45, 51)) / 4

    def cut(s):
        return 200 + 1300 * s / 0.15 if s < 0.15 else 400 + 1100 * np.exp(-(s - 0.15) / 0.5)
    return np.tanh(2.2 * _sweep_lp(x, cut)) * _env(n, 0.01, 1.2)


def whoosh(rng, dur=0.4):
    """밴드패스 노이즈 500→3k→800Hz, 왼→오 패닝 (2×N). 70% 지점이 최고점."""
    import numpy as np
    n = int(dur * SR)
    t = np.arange(n) / SR
    pk = dur * 0.7

    def cut(s):
        return 500 + 2500 * (s / pk if s < pk else max(0.0, 1 - (s - pk) / (dur - pk)) * 0.9)
    x = _hp(_sweep_lp(rng.standard_normal(n), cut), 350)
    env = np.where(t < pk, (t / pk) ** 2, np.exp(-(t - pk) / 0.08))
    x = x * env * 0.8
    pan = t / dur
    return np.stack([x * (1 - 0.6 * pan), x * (0.4 + 0.6 * pan)])


def shepard_riser(rng, dur):
    """셰퍼드-리셋 상승음(옥타브 간격 6개, 800Hz 중심 창, 초당 0.5옥타브) + 300→8k 노이즈, 가속하며 커짐."""
    import numpy as np
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for k in range(6):
        oc = (k + 0.5 * t) % 6                                   # 0..6 옥타브 위치
        f = 800 * 2 ** (oc - 3)
        w = 0.5 - 0.5 * np.cos(2 * np.pi * oc / 6)
        x += np.sin(2 * np.pi * np.cumsum(f) / SR) * w
    noise = _sweep_lp(rng.standard_normal(n), lambda s: 300 * (8000 / 300) ** (s / dur))
    g = 10 ** ((-30 + 24 * (t / dur) ** 2.2) / 20)
    return _hp((x / 3 + noise * 0.6) * g * 2, 150)


def reverse_cymbal(rng, dur=0.8):
    import numpy as np
    n = int(dur * SR)
    x = _hp(rng.standard_normal(n), 3000) * np.exp(-np.arange(n) / SR / 0.25)
    return x[::-1] * 0.7


# ---------------------------------------------------------------- 작곡
def _sections(plan, total):
    plan = sorted(plan or [{"t": 0.0, "kind": "hook"}, {"t": 2.0, "kind": "setup"}], key=lambda s: s["t"])
    out = []
    for i, s in enumerate(plan):
        en = plan[i + 1]["t"] if i + 1 < len(plan) else total
        if en > s["t"]:
            out.append({"t": float(s["t"]), "en": float(en), "kind": ALIAS.get(s["kind"], s["kind"])})
    return out


def compose_mystery(total: float, plan: list[dict] | None = None, sfx_list=(), seed: int = 11):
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
    bus = {k: np.zeros(N) for k in ("arp", "bass", "heart", "tickL", "tickR", "kit", "hats", "bell", "pad")}
    fx = np.zeros((2, N))
    gate = np.ones(N)                                               # 정적 구간·스톱다운을 뚝 끊는 문
    duck = np.zeros(N)                                              # 임팩트 아래 잠깐 줄임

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
                both(shepard_riser(rng, end - 0.5 - r0), r0, 0.9)
        j = 0
        t = s["t"]
        while t < end - 1e-6:
            pos = j % 16
            if pos == 0 and j:
                barn += 1
            arp5, root, padc = CHORDS[3] if k == "outro" else CHORDS[barn % 4]
            prog = (t - s["t"]) / max(0.1, end - s["t"])
            cut = cfg["cut"][0] + (cfg["cut"][1] - cfg["cut"][0]) * prog
            g = cfg["gain"]
            # 아르페지오 (8단계 위아래, build2 마지막 두 마디는 한 옥타브 위)
            if cfg["arp"] and pos % cfg["arp"] == 0:
                up = 12 if (k == "build2" and end - t < 2 * bar) else 0
                m = arp5[UPDOWN[(j // cfg["arp"]) % 8]] + up
                _add(bus["arp"], arp_note(rng, m, cut), t, g * (1.0 if pos % 4 == 0 else 0.75))
            # 맥동 베이스 (근음 ↔ 옥타브)
            if cfg["bass"] and pos % cfg["bass"] == 0:
                m = root + (12 if (j // cfg["bass"]) % 2 else 0)
                _add(bus["bass"], pulse_bass(rng, m, step * cfg["bass"] * 0.95), t, g)
            # 심장박동 (박마다 또는 1·3박) + 8분 뒤 작은 메아리
            if cfg["heart"] and pos % (4 * cfg["heart"]) == 0:
                _add(bus["heart"], heart(rng), t, g)
                _add(bus["heart"], heart(rng, 0.5), t + 2 * step, g)
            # 시계 째깍·똑 (8분)
            if cfg["tick"] and pos % 2 == 0:
                hi = pos % 4 == 0
                x = tick(rng, hi)
                _add(bus["tickL"], x * (1.0 if hi else 0.65), t, 1.0)
                _add(bus["tickR"], x * (0.65 if hi else 1.0), t, 1.0)
            # 하이햇 16분 / 드롭 킷
            if cfg["hats"]:
                hh = _hp(rng.standard_normal(int(0.05 * SR)), 7000) * _env(int(0.05 * SR), 0.001, 0.025)
                _add(bus["hats"], hh, t, (0.55 if pos % 2 == 0 else 0.35) * g)
            if cfg["kit"]:
                if pos == 0:
                    _add(bus["kit"], heart(rng, 1.2), t)
                if pos == 8:
                    clap = _bp(rng.standard_normal(int(0.25 * SR)), 900, 5000) * _env(int(0.25 * SR), 0.002, 0.07)
                    _add(bus["kit"], clap * 0.9, t)
            # 화음 패드 (마디마다, 아주 어둡게)
            if pos == 0:
                n = int(bar * SR)
                p = sum(_saw(_hz(m), n, rng) for m in padc) / len(padc)
                env = np.minimum(1, np.arange(n) / (0.3 * SR)) * np.minimum(1, (bar - np.arange(n) / SR) / 0.2).clip(0)
                _add(bus["pad"], _lp(p, 900 if k in ("hook", "tension", "outro") else 1400) * env, t, 0.6 * g)
            # 벨 '질문' 모티프 (두 마디에 한 번)
            if cfg["bell"] and pos == 0 and (j // 16) % 2 == 0:
                for b_at, m in BELL:
                    _add(bus["bell"], bell_fm(m), t + b_at * beat, 0.9)
            j += 1
            t = s["t"] + j * step
        # 구간 시작 효과
        if k == "hook":
            both(impact(rng), s["t"])
            n = int(1.8 * SR)
            stab = sum(_saw(_hz(m), n, rng, (-7, 7)) for m in HOOK_CHORD) / len(HOOK_CHORD)
            _add(bus["pad"], _lp(stab, 2600) * _env(n, 0.005, 0.6), s["t"], 2.0)
            duck[int(s["t"] * SR): int((s["t"] + 0.25) * SR)] = 1
        if k == "drop":
            both(impact(rng, 1.15), s["t"])
            both(braam(rng), s["t"], 0.6)
            duck[int(s["t"] * SR): int((s["t"] + 0.25) * SR)] = 1
        if k == "tension":
            both(impact(rng, 0.5), s["t"])
        if k == "setup" and si and secs[si - 1]["kind"] == "hook":
            both(reverse_cymbal(rng, 0.6), s["t"] - 0.6, 0.6)
    both(reverse_cymbal(rng, 0.8), total - 0.8, 0.8)              # 마지막 프레임에 끝남 → 루프 0초 임팩트가 받음

    # 드론 (늘 깔림): D2·A2·D3 톱니 ±7센트, 로우패스 600Hz ±200Hz (0.08Hz LFO) + 가끔 E♭5 + 공기 노이즈
    tt = np.arange(N) / SR
    dr = sum(_saw(_hz(m), N, rng, (-7, 7)) for m in (38, 45, 50)) / 3
    dr = _sweep_lp(dr, lambda s: 600 + 200 * np.sin(2 * np.pi * 0.08 * s)) * np.minimum(1, tt / 0.05)
    eb = np.sin(2 * np.pi * _hz(75) * tt) * (0.5 - 0.5 * np.cos(2 * np.pi * tt / 5.0)) ** 3 * 0.06
    air = _bp(rng.standard_normal(N), 6000, 10000) * 0.03
    drone = dr * 0.22 + eb + air                                   # 저역은 폰에서 안 들리니 줄이고

    # 장면 효과음 (whoosh·hit 는 이 키트로, 나머지는 hype 효과음)
    for e in sfx_list or ():
        typ, t0, gn = e.get("type", "hit"), float(e["t"]), float(e.get("gain", 1.0))
        if typ in ("whoosh", "swoosh"):
            d = e.get("dur") or 0.4
            w = whoosh(rng, d)
            _add(fx[0], w[0], t0 - d * 0.7, gn * 0.8)               # 최고점이 컷에 오게
            _add(fx[1], w[1], t0 - d * 0.7, gn * 0.8)
            continue
        if typ in ("hit", "thud", "boom"):
            if t0 < 0.05:
                continue                                           # 0초 임팩트는 hook 이 이미 냄
            both(impact(rng, 0.7), t0, gn)
            duck[int(t0 * SR): int((t0 + 0.25) * SR)] = 1
            continue
        try:
            sig = hype_sfx(typ, rng, e.get("dur"))
        except ValueError:
            continue
        both(sig, t0, gn * 0.8)

    # ---- 믹스
    g = uniform_filter1d(gate, int(0.005 * SR))                      # 5ms 페이드로 뚝
    dk = 1 - (1 - 10 ** (-4 / 20)) * uniform_filter1d(duck, int(0.03 * SR))   # 임팩트 아래 -4dB
    mono = (bus["arp"] * 0.52 + bus["pad"] * 0.16 + drone + bus["bass"] * 0.34 + bus["heart"] * 0.5
            + bus["kit"] * 0.5 + bus["hats"] * 0.26)                    # 폰이 내는 중고역(아르페지오)은 키움
    arp_d = np.zeros(N)
    _add(arp_d, bus["arp"] * 0.52 * 0.3, beat * 0.75)               # 점8분 딜레이
    bed = np.stack([mono + arp_d * 0.6, mono + arp_d])
    bed = bed + np.stack([bus["tickL"], bus["tickR"]]) * 0.55
    bed = bed + _reverb(bus["bell"] * 0.32 + bus["pad"] * 0.05, rng, 2.4, 0.3)
    bed = bed * g * dk
    dry = (fx[0] + fx[1]) * 0.15
    fx_rev = _reverb(dry, rng, 3.0, 0.35) - np.stack([dry, dry]) * 0.65   # 젖은 꼬리만
    mix = _hp(bed + fx * 0.75 + fx_rev, 28)
    peak = np.max(np.abs(mix)) + 1e-9
    mix = np.tanh(1.1 * mix / peak * 1.1)
    mix /= np.max(np.abs(mix)) + 1e-9
    return (mix * 0.92).astype(np.float32)


def hit_times(plan, sfx_list=()) -> list[float]:
    """임팩트가 나는 시각 (목소리 아래 덕킹에서 보호할 자리)."""
    out = [float(s["t"]) for s in plan or () if ALIAS.get(s["kind"], s["kind"]) in ("hook", "drop")]
    out += [float(e["t"]) for e in sfx_list or () if e.get("type") in ("hit", "thud", "boom") and float(e["t"]) >= 0.05]
    return sorted(out)
