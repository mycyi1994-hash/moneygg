"""경제 롱폼 7편 'AI 시대 중산층이 사라지는 이유' 전용 배경음악·장소 소리 (mood 'aimid', 2026-12-21).

곡은 코드로 짓고(MIDI) 실제 악기 사운드폰트로 연주 (mcmusic·vkmusic 과 같은 연주 틀). 앞 편들과 악기 조합이 겹치지 않게:
  data    2026 숫자 (오픈·월급 몫): 로즈 전자 피아노 4분음 화음 · 낮은 사인 베이스(합성 대신 GM 80 사각 대신 38 신스 베이스 여리게) ·
          자판 같은 16분 하이햇(드럼머신) · A 단조 9화음, 92 BPM
  rung    신입 자리가 비는 곳 (스탠퍼드·아마존): 피치카토 현 8분 오스티나토 · 클라비넷 당김음 · 낮은 첼로 지속음, E 단조, 112 BPM
  office  1955·1962 (케네디·퓨·1955 보고서): 쿨 재즈 사중주 — 비브라폰 주제 · 콘트라베이스 워킹 · 브러시 스네어 · 피아노 컴핑, F 장조 ii-V, 스윙
  hope    그럼 어떻게 해야 하나: 통기타 핑거피킹(아르페지오) · 첼로 선율 · 여린 피아노, D 장조, 86 BPM, 북 없음
  next    앞으로 10년: 폴리신스 16분 아르페지오가 마디마다 한 음씩 올라감 · 심장 박동 킥(쿵-쿵) · 유리 패드, C 단조 → 끝 장조, 100 BPM
  end     끝: 로즈 혼자 data 주제를 장조로 되짚고 → 비브라폰(1955) → 통기타(처방) 동기 두 마디씩, 현으로 마침, 72 BPM
  stop    정적 (정점 직전): 음악 문을 0.04 로 닫음
구간마다 BPM·화음 진행이 다름. 음악은 목소리 밑에 깔리므로 1~4kHz 를 약 7dB 파 둠(_carve, mcmusic 과 같음).
장소 소리(합성 + CC0 녹음 섞음) = typingpool 1950년대 타자실 · pressconf 기자회견장(웅성·셔터·플래시 충전음) · openoffice 지금 사무실(공조·자판·진동) ·
  classroom 직업 훈련 교실(분필·의자·낮은 웅성) · autoline 자동화 공장(유압 프레스 주기·컨베이어).
반환 = (음악, 효과음, 장소 소리) 각 (2, N) float32.
"""

from __future__ import annotations

import hashlib
import json
import tempfile
from pathlib import Path

from .bgm import SR, _hp, _lp
from .mcmusic import _carve
from .vkmusic import _at, _click, _env, _fluid, _read, soundfont

CACHE = Path(__file__).resolve().parents[2] / "output" / "cache" / "ammus"
VERSION = 1

KINDS = {"data": (92, 0.0), "rung": (112, 0.0), "office": (132, 0.22), "hope": (86, 0.0), "next": (100, 0.0), "end": (72, 0.0)}
ALIAS = {"setup": "data", "hook": "data", "build1": "rung", "tension": "rung", "drop": "end", "urgent": "next", "grand": "end",
         "answer": "hope", "outro": "end", "now": "data"}
GAIN = {"data": 0.7, "rung": 1.15, "office": 0.95, "hope": 0.5, "next": 1.25, "end": 0.45}   # 음량 폭: 대응·끝은 작게, 신입·전망은 크게
DRUMKIT = {"data": 25, "next": 24}                                                         # TR-808 · 일렉트로닉

PROG = {
    "data": ([(45, (64, 67, 71, 72)), (41, (64, 69, 72, 76)), (43, (62, 67, 71, 74)), (40, (62, 67, 71, 76))],      # Am9 Fmaj7#11 G6 Em7
             [(45, (64, 67, 71, 72)), (38, (65, 69, 72, 76)), (41, (64, 67, 69, 72)), (40, (62, 64, 68, 71))]),     # Am9 Dm9 Fmaj7 E7
    "rung": ([(40, (64, 67, 71)), (36, (64, 67, 72)), (38, (62, 66, 69)), (35, (63, 66, 71))],                      # Em C D B
             [(40, (64, 67, 71)), (43, (62, 67, 71)), (45, (64, 69, 72)), (35, (63, 66, 69, 71))]),                 # Em G Am B7
    "office": ([(43, (65, 69, 70, 74)), (36, (64, 67, 70, 74)), (41, (64, 67, 69, 72)), (38, (66, 69, 72, 74))],    # Gm9 C9 Fmaj7 D7
               [(43, (65, 69, 70, 74)), (36, (64, 67, 70, 74)), (45, (64, 67, 69, 72)), (38, (66, 69, 72, 75))]),   # Gm9 C9 Am7 D7♭9
    "hope": ([(38, (62, 66, 69, 74)), (45, (61, 64, 69, 73)), (47, (62, 66, 71, 74)), (43, (62, 67, 71, 74))],      # D A/C# Bm G
             [(38, (62, 66, 69, 74)), (42, (61, 66, 69, 73)), (43, (62, 67, 71, 74)), (45, (61, 64, 67, 69))]),     # D F#m G A7
    "next": ([(36, (60, 63, 67, 72)), (44, (60, 63, 68, 72)), (39, (63, 67, 70, 75)), (46, (62, 65, 70, 74))],      # Cm A♭ E♭ B♭
             [(41, (60, 65, 68, 72)), (44, (60, 63, 68, 72)), (43, (62, 67, 71, 74)), (36, (60, 64, 67, 72))]),     # Fm A♭ G C(장조로 열림)
    "end": ([(48, (64, 67, 71, 72)), (45, (64, 67, 69, 72)), (41, (64, 69, 72, 76)), (43, (62, 67, 71, 74))],       # Cmaj7 Am7 Fmaj7 G6
            [(48, (64, 67, 71, 72)), (40, (62, 67, 71, 76)), (41, (65, 69, 72, 77)), (48, (64, 67, 72, 76))]),      # … Em7 F C
}
THEME = {
    "data": [(0, 76, 1.5), (1.5, 74, 0.5), (2, 72, 1), (3, 71, 1), (4, 69, 2.5), (6.5, 71, 0.5), (7, 72, 1)],
    "office": [(0, 74, 0.67), (0.67, 77, 0.33), (1, 81, 1), (2.5, 79, 0.5), (3, 77, 0.67), (3.67, 74, 0.33), (4, 72, 2), (6, 74, 1.5)],
    "hope": [(0, 78, 1), (1, 76, 0.5), (1.5, 74, 0.5), (2, 76, 2), (4, 81, 1), (5, 79, 0.5), (5.5, 78, 0.5), (6, 76, 2)],
}
INST = {
    "data": {0: 4, 1: 38, 6: 88},                        # 로즈 · 신스 베이스 · 뉴에이지 패드
    "rung": {0: 45, 1: 7, 2: 42, 6: 49},                 # 피치카토 현 · 클라비넷 · 첼로 · 느린 현
    "office": {0: 11, 1: 32, 2: 0},                      # 비브라폰 · 콘트라베이스 · 피아노
    "hope": {0: 25, 1: 42, 2: 0},                        # 통기타(쇠줄) · 첼로 · 피아노
    "next": {0: 90, 1: 39, 6: 92},                       # 폴리신스 · 신스 베이스 2 · 유리 패드
    "end": {0: 4, 1: 43, 3: 48, 4: 11, 5: 25},           # 로즈 · 콘트라베이스(활) · 현 · 비브라폰 · 통기타
}
RECALL = [   # 끝 회수 (채널, 선율) — 두 마디씩
    (0, [(b, m - 0 + (3 if m in (72, 69) else 0), d) for b, m, d in THEME["data"]]),     # data 주제를 장조(C)로
    (4, [(b, m - 2, d) for b, m, d in THEME["office"]]),                                 # 1955 비브라폰
    (5, [(b, m - 2, d) for b, m, d in THEME["hope"]]),                                   # 처방 통기타
]


def compose_section(kind: str, bars: int, seed: int) -> dict:
    """구간 하나 → {채널: [(박, 음, 길이(박), 세기)]}. 처음 2마디는 들어오는 길, 4마디 끝마다 필."""
    import numpy as np
    rng = np.random.default_rng(seed)
    swing = KINDS[kind][1]
    A, B = PROG[kind]
    T: dict = {}

    def n(ch, b, m, d, v):
        if b < 0:
            return
        sw = swing if abs((b * 2) % 2 - 1) < 1e-6 else 0.0
        T.setdefault(ch, []).append((b + sw * 0.5, int(m), max(0.05, d), int(np.clip(v + rng.integers(-6, 7), 8, 127))))

    for bar in range(bars):
        part = A if (bar // 4) % 2 == 0 else B
        root, ch = part[bar % 4]
        b0 = bar * 4
        intro = bar < 2
        fill = bar % 4 == 3
        if kind == "data":                                           # 로즈 화음 4분(2·4박 짧게) · 베이스 점8분 · 자판 하이햇
            for k in range(4):
                for j, m in enumerate(ch):
                    n(0, b0 + k + j * 0.015, m - 12 + (12 if j == 3 else 0), 0.9 if k % 2 == 0 else 0.4, 70 if k % 2 == 0 else 54)
            n(6, b0, ch[0] - 12, 4, 34)
            if not intro:
                for k in (0, 1.5, 2.5, 3.5):
                    n(1, b0 + k, root - 12 + 12, 0.35, 66)
                for e in range(16):                                  # 자판: 16분 하이햇, 세기 들쭉날쭉
                    if rng.random() < 0.72:
                        n(9, b0 + e / 4, 42, 0.05, int(28 + rng.integers(0, 26)))
                n(9, b0, 36, 0.2, 70)
                n(9, b0 + 2.5, 36, 0.2, 58)
                n(9, b0 + 1, 39, 0.1, 44)                            # 손뼉(작게)
                n(9, b0 + 3, 39, 0.1, 50)
            if bar % 8 == 4 and bar + 2 <= bars:
                for bb, m, d in THEME["data"]:
                    n(0, b0 + bb, m, d * 0.95, 86)
        elif kind == "rung":                                         # 피치카토 8분 오스티나토 · 클라비넷 16분 당김음 · 첼로 지속
            pat = [ch[0], ch[1], ch[2], ch[1], ch[0] + 12, ch[2], ch[1], ch[2]]
            for e in range(8):
                n(0, b0 + e / 2, pat[e] - 12, 0.3, 80 if e % 4 == 0 else 64)
            if not intro:
                n(2, b0, root, 3.9, 60)
                for k in (0.75, 1.5, 2.75, 3.5):
                    for m in ch[:2]:
                        n(1, b0 + k, m, 0.2, 74)
                n(9, b0, 36, 0.2, 76)
                n(9, b0 + 2, 38, 0.15, 60)
                n(9, b0 + 2.75, 36, 0.15, 58)
                if fill:
                    for e in range(4):
                        n(9, b0 + 3 + e / 4, 45 + e * 2, 0.1, 54 + e * 6)
            if bar % 8 == 6:
                n(6, b0, ch[2] + 12, 8, 50)
        elif kind == "office":                                       # 쿨 재즈: 베이스 워킹 4분 · 브러시 · 피아노 컴핑 · 비브라폰 주제
            walk = [root, root + 4 if len(ch) > 3 else root + 3, root + 7, root + 10 if bar % 2 else root + 9]
            if not intro:
                for k in range(4):
                    n(1, b0 + k, walk[k] - 12 + 12, 0.9, 74 if k == 0 else 62)
            for k in (1, 2.5) if bar % 2 == 0 else (0.5, 3):
                for j, m in enumerate(ch):
                    n(2, b0 + k + j * 0.01, m - 12, 0.4, 50)
            for e in range(4):                                       # 브러시: 스네어 쓸기(40 작게) · 라이드
                n(9, b0 + e, 51, 0.3, 46)
                n(9, b0 + e + 0.5, 51, 0.2, 34)
                if e % 2 == 1:
                    n(9, b0 + e, 44, 0.1, 40)
            if bar % 8 in (2, 6) and bar + 2 <= bars:
                for bb, m, d in THEME["office"]:
                    n(0, b0 + bb, m, d * 1.1, 82)
            elif bar % 8 in (0, 4) and not intro:
                n(0, b0 + 2, ch[-1] + 12, 1.5, 54)
        elif kind == "hope":                                         # 핑거피킹 8분 (엄지 근음 + 위 세 줄) · 첼로 · 피아노 한 점
            pick = [root, ch[2], ch[1] + 12 if ch[1] < 64 else ch[1], ch[3], root + 7, ch[2], ch[3], ch[1]]
            for e in range(8):
                n(0, b0 + e / 2, pick[e] - (12 if e in (0, 4) else 0) + (12 if pick[e] < 50 else 0), 1.2, 72 if e % 4 == 0 else 58)
            if not intro:
                if bar % 8 in (2, 6) and bar + 2 <= bars:
                    for bb, m, d in THEME["hope"]:
                        n(1, b0 + bb, m - 24, d, 70)
                else:
                    n(1, b0, root, 3.8, 50)
                if bar % 2 == 1:
                    n(2, b0 + 3, ch[-1] + 12, 1, 46)
        elif kind == "next":                                         # 16분 아르페지오 (마디마다 한 음씩 높아짐) · 심장 박동 킥 · 패드
            lift = min(12, bar // 2)
            arp = [ch[0], ch[1], ch[2], ch[3], ch[2] + 12, ch[1] + 12, ch[3], ch[2]]
            for e in range(16):
                n(0, b0 + e / 4, arp[e % 8] + lift - 12, 0.2, 66 if e % 4 == 0 else 50)
            n(6, b0, ch[0] - 12, 4, 40)
            if not intro:
                n(1, b0, root, 1.8, 74)
                n(1, b0 + 2, root, 1.8, 66)
                for k in (0, 0.35, 2, 2.35):                         # 쿵-쿵 (심장)
                    n(9, b0 + k, 36, 0.2, 88 if k in (0, 2) else 66)
                if bar >= bars // 2:
                    for e in range(8):
                        n(9, b0 + e / 2, 42, 0.05, 40)
                if fill:
                    n(9, b0 + 3.5, 49 if bar % 8 == 7 else 46, 0.5, 60)
        else:                                                        # end: 현·콘트라베이스 위에 동기 회수
            for m in ch:
                n(3, b0, m - 12, 3.9, 40)
            n(1, b0, root - 12 + 12, 3.8, 60)
            slot = (bar - 2) // 2
            if 0 <= slot < len(RECALL) and (bar - 2) % 2 == 0 and bar + 2 <= bars:
                c, mel = RECALL[slot]
                for bb, m, d in mel:
                    n(c, b0 + bb, m, d * 0.92, 80)
            else:
                for k in range(4):
                    for j, m in enumerate(ch):
                        n(0, b0 + k + j * 0.015, m - 12, 0.9, 52 if k == 0 else 40)
            if bar == bars - 1:
                n(4, b0, 84, 3.5, 50)
    return T


def _midi(T: dict, kind: str, bpm: float, path: Path) -> None:
    import mido
    mid = mido.MidiFile(ticks_per_beat=480)
    tempo = mido.bpm2tempo(bpm)
    for ch, notes in sorted(T.items()):
        tr = mido.MidiTrack()
        mid.tracks.append(tr)
        tr.append(mido.MetaMessage("set_tempo", tempo=tempo, time=0))
        if ch != 9:
            tr.append(mido.Message("program_change", channel=ch, program=INST[kind].get(ch, 0), time=0))
            tr.append(mido.Message("control_change", channel=ch, control=10, value=(64, 52, 80, 58, 76, 46, 70, 86)[ch % 8], time=0))
            tr.append(mido.Message("control_change", channel=ch, control=91, value=50 if kind in ("office", "hope", "end") else 30, time=0))
        elif kind in DRUMKIT:
            tr.append(mido.Message("program_change", channel=9, program=DRUMKIT[kind], time=0))
        elif kind == "office":
            tr.append(mido.Message("program_change", channel=9, program=40, time=0))   # 브러시 세트
        ev = []
        for b, m, d, v in notes:
            ev.append((int(round(b * 480)), 1, m, v))
            ev.append((int(round((b + d) * 480)), 0, m, 0))
        ev.sort(key=lambda e: (e[0], e[1]))
        last = 0
        for t, on, m, v in ev:
            tr.append(mido.Message("note_on" if on else "note_off", channel=ch, note=m, velocity=v, time=max(0, t - last)))
            last = t
    mid.save(str(path))


def render_section(kind: str, dur: float, seed: int):
    """구간 하나를 실제 악기 소리로 → (2, n). 같은 곡은 output/cache/ammus 에 기억."""
    import numpy as np
    bpm = KINDS[kind][0]
    bars = int(np.ceil((dur + 2.0) / (4 * 60 / bpm)))
    key = hashlib.sha1(json.dumps([VERSION, kind, bars, seed, str(soundfont())]).encode()).hexdigest()[:16]
    CACHE.mkdir(parents=True, exist_ok=True)
    wav = CACHE / f"{kind}_{key}.wav"
    if not wav.exists():
        with tempfile.TemporaryDirectory() as td:
            mid = Path(td) / "s.mid"
            _midi(compose_section(kind, bars, seed), kind, bpm, mid)
            _fluid(mid, Path(td) / "s.wav")
            Path(td, "s.wav").replace(wav)
    x = _read(wav)
    rms = float(np.sqrt(np.mean(x[:, : int(min(x.shape[1], 30 * SR))] ** 2)) + 1e-9)
    return x * (0.08 / rms)


def compose_aimid(total: float, plan: list[dict] | None = None, sfx_list=(), seed: int = 77, music: bool = True):
    """효과음·다른 장소 소리는 볼커 편 합성기·CC0 녹음 그대로, 이 편의 장소 소리 5종과 음악 구간은 이 모듈에서."""
    import numpy as np
    from scipy.ndimage import uniform_filter1d

    from . import vkmusic
    from .mystery import _sections
    mine = [e for e in sfx_list if e.get("type") in SYNTH_AMB]
    _, fx, amb = vkmusic.compose_seventies(total, plan=[], sfx_list=[e for e in sfx_list if e not in mine], seed=seed, music=False)
    N = fx.shape[1]
    rng = np.random.default_rng(seed)
    for e in mine:
        dur = float(e.get("dur", 6.0))
        sig = amb_sound(e["type"], dur + 0.5, rng)
        m = len(sig)
        env = np.minimum(1, np.arange(m) / (0.8 * SR)) * np.clip((m - np.arange(m)) / (1.2 * SR), 0, 1)
        a = int(float(e["t"]) * SR)
        b = min(N, a + m)
        if a >= N:
            continue
        g = float(e.get("gain", 0.15))
        amb[0, a:b] += ((sig * env)[: b - a] * g).astype(np.float32)
        amb[1, a:b] += ((np.roll(sig, 331) * env)[: b - a] * g).astype(np.float32)
    if not music:
        return np.zeros((2, N), dtype=np.float32), fx, amb
    secs = _sections(plan, total)
    bed = np.zeros((2, N), dtype=np.float32)
    gate = np.ones(N, dtype=np.float32)
    for i, s in enumerate(secs):
        kind = ALIAS.get(s["kind"], s["kind"])
        if kind == "stop":
            gate[int(s["t"] * SR): min(N, int(s["en"] * SR))] = 0.04
            continue
        if kind not in KINDS:
            continue
        dur = s["en"] - s["t"]
        x = render_section(kind, dur, seed + i * 7)
        x = x * (0.1 / (float(np.sqrt(np.mean(x[:, : int(min(x.shape[1], 30 * SR))] ** 2))) + 1e-9)) * GAIN.get(kind, 1.0)
        m = min(x.shape[1], int((dur + 1.2) * SR))
        x = x[:, :m]
        tt = np.arange(m) / SR
        env = np.minimum(1, tt / 0.25) * np.clip((dur + 1.2 - tt) / 1.2, 0, 1)
        a = int(s["t"] * SR)
        b = min(N, a + m)
        bed[:, a:b] += (x[:, : b - a] * env[None, : b - a]).astype(np.float32)
    gsm = uniform_filter1d(gate, int(0.25 * SR))
    tt = np.arange(N, dtype=np.float32) / SR
    gsm *= np.minimum(1, tt / 1.0) * np.clip((total - tt) / 3.0, 0, 1)
    bed = _carve(bed * gsm[None, :])
    return bed.astype(np.float32), fx, amb


# ============================================================ 장소 소리 (합성 + CC0 녹음, 모노)
def _rec(name: str, dur: float, rng):
    """sfx_cc0 의 장소 녹음(amb_<name>_0N.ogg)을 dur 만큼 이어 붙여 모노로. 없으면 None."""
    import numpy as np

    from . import sfxlib
    fs = sfxlib.names(f"amb_{name}")
    if not fs:
        return None
    x = np.asarray(sfxlib.load(fs[int(rng.integers(0, len(fs)))]), dtype=np.float32)
    n = int(dur * SR)
    if len(x) < 10:
        return None
    off = int(rng.integers(0, max(1, len(x) - 1)))
    reps = int(np.ceil((n + off) / len(x))) + 1
    y = np.tile(x, reps)[off: off + n]
    return (y / (np.sqrt(np.mean(y ** 2)) + 1e-9) * 0.12).astype(np.float32)


def amb_sound(name: str, dur: float, rng):
    """typingpool 타자실 · pressconf 기자회견장 · openoffice 지금 사무실 · classroom 훈련 교실 · autoline 자동화 공장."""
    import numpy as np
    from scipy.signal import butter, lfilter

    from .vkmusic import amb_sound as vk_amb
    n = int(dur * SR)
    t = np.arange(n, dtype=np.float32) / SR
    w = rng.standard_normal(n).astype(np.float32)

    def bp(x, lo, hi):
        b, a = butter(2, [lo / (SR / 2), hi / (SR / 2)], btype="band")
        return lfilter(b, a, x)

    def fit(y):
        return y[:n] if y is not None and len(y) >= n else np.zeros(n, dtype=np.float32)

    if name == "typingpool":                                         # 1950년대 타자실: 타자 녹음(여러 대) + 줄 끝 '땡'·캐리지 + 방 소리
        x = fit(_rec("typing", dur, rng)) * 1.0 + fit(_rec("typing", dur, rng)) * 0.6 + _lp(w, 300) * 0.04
        k = rng.uniform(1.0, 3.0)
        while k < dur - 0.8:
            m = int(1.2 * SR); tt = np.arange(m) / SR
            ding = (np.sin(2 * np.pi * 2490 * tt) + 0.4 * np.sin(2 * np.pi * 6230 * tt)) * np.exp(-tt * 5) * 0.05
            _at(x, ding, k)
            ret = bp(rng.standard_normal(int(0.35 * SR)), 300, 2400) * np.linspace(1, 0.2, int(0.35 * SR)) * 0.12   # 캐리지 '드르륵'
            _at(x, ret, k + 0.15)
            k += rng.uniform(2.5, 5.0)
        return x.astype(np.float32)
    if name == "pressconf":                                          # 기자회견장: 큰 방 웅성 + 셔터 '찰칵' 무더기 + 플래시 충전 '삐이'
        x = vk_amb("crowd", dur, rng) * 0.55 + _lp(w, 250) * 0.05
        for _ in range(max(2, int(dur / 1.2))):
            s0 = rng.uniform(0, max(0.1, dur - 0.3))
            for r in range(int(rng.integers(1, 4))):
                _at(x, _click(rng, int(0.03 * SR), 3200, 0.002, 0.35) + _click(rng, int(0.03 * SR), 1800, 0.003, 0.25), s0 + r * 0.11)
        for _ in range(max(1, int(dur / 6))):
            s0 = rng.uniform(0.2, max(0.3, dur - 1.6)); m = int(1.4 * SR); tt = np.arange(m) / SR
            whine = np.sin(2 * np.pi * np.cumsum(3000 + 2500 * tt / 1.4) / SR) * np.minimum(1, tt / 0.2) * np.clip((1.4 - tt) / 0.1, 0, 1) * 0.006
            _at(x, whine, s0)
        return x.astype(np.float32)
    if name == "openoffice":                                         # 지금 사무실: 공조 바람 + 낮은 자판(키보드) 띄엄 + 휴대폰 진동 + 먼 대화
        x = _lp(_hp(w, 80), 900) * 0.1 + vk_amb("crowd", dur, rng) * 0.12
        k = rng.uniform(0.1, 0.5)
        while k < dur - 0.2:
            for r in range(int(rng.integers(3, 9))):
                _at(x, _click(rng, int(0.015 * SR), rng.uniform(1500, 2600), 0.001, 0.12), k + r * rng.uniform(0.08, 0.16))
            k += rng.uniform(0.9, 2.4)
        for _ in range(max(0, int(dur / 9))):
            s0 = rng.uniform(0.5, max(0.6, dur - 1.2)); m = int(0.9 * SR); tt = np.arange(m) / SR
            buzz = np.sign(np.sin(2 * np.pi * 150 * tt)) * ((tt % 0.45) < 0.32) * 0.012
            _at(x, _lp(buzz, 600), s0)
        return x.astype(np.float32)
    if name == "classroom":                                          # 훈련 교실: 방 울림 + 분필 '딱딱 사각' + 의자 끌림 + 낮은 웅성
        x = _lp(w, 350) * 0.05 + vk_amb("crowd", dur, rng) * 0.18
        k = rng.uniform(0.3, 1.2)
        while k < dur - 0.6:
            for r in range(int(rng.integers(2, 5))):
                m = int(0.12 * SR)
                ch = bp(rng.standard_normal(m), 2500, 7000) * _env(m, 0.002, 0.06) * 0.25
                _at(x, ch, k + r * rng.uniform(0.15, 0.3))
            k += rng.uniform(1.5, 3.5)
        for _ in range(max(0, int(dur / 8))):
            s0 = rng.uniform(0.3, max(0.4, dur - 0.8)); m = int(0.5 * SR)
            sc = bp(rng.standard_normal(m), 180, 900) * np.sin(np.linspace(0, np.pi, m)) * 0.2
            _at(x, sc, s0)
        return x.astype(np.float32)
    if name == "autoline":                                           # 자동화 공장: 컨베이어 웅 + 유압 프레스 '쉬익-쾅' 2.4초 주기 + 쇠 딸깍
        x = _lp(w, 500) * 0.12 + np.sin(2 * np.pi * 50 * t) * 0.03 + fit(_rec("mill", dur, rng)) * 0.5
        k = rng.uniform(0.2, 0.8)
        while k < dur - 0.8:
            m = int(0.45 * SR)
            hiss = _hp(rng.standard_normal(m), 2000) * np.linspace(0.6, 0, m) * 0.05
            _at(x, hiss, k)
            m2 = int(0.5 * SR); tt = np.arange(m2) / SR
            thud = (_lp(rng.standard_normal(m2), 180) * 2 + np.sin(2 * np.pi * 62 * tt)) * np.exp(-tt * 9) * 0.25
            _at(x, thud, k + 0.4)
            _at(x, _click(rng, int(0.03 * SR), 2900, 0.002, 0.2), k + 1.2)
            k += 2.4
        return x.astype(np.float32)
    return None


SYNTH_AMB = {"typingpool", "pressconf", "openoffice", "classroom", "autoline"}
