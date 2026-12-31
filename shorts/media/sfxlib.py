"""경제 롱폼 '지폐 판' 효과음 — 합성음 대신 실제 녹음(CC0) 조각 (2026-11-13 사용자: "효과음도 너무 구리다").

소리 파일 = shorts/media/sfx_cc0/*.ogg (모두 CC0, 출처는 sfx_cc0/CREDITS.md). 같은 소리가 되풀이돼 기계처럼 들리지 않게
같은 종류 안에서 돌려 쓰고, 높낮이(±3%)·크기·좌우를 조금씩 바꿈.

종류 (paper._mint_item_sfx · mintmusic 이 붙임):
  m_flip   책장 넘김 (장면 전환)            m_stamp  도장 '쾅' (숫자가 찍힐 때: 나무 두드림 + 종이 탁 + 낮은 울림)
  m_sub    낮은 울림만 (훅 강조)            m_coin   동전 하나 '짤랑'          m_coins  동전이 쏟아짐 (dur 동안 드문드문)
  m_cash   금전 등록기 느낌 (종 + 동전)     m_type   타자기 (dur 동안)          m_slide  종이가 미끄러져 놓임 (판화 사진·서류)
  m_place  종이·책을 내려놓음 (큰 낱말)      m_pen    펜이 종이를 긁음 (아주 작게, 긴 그림만)   m_crumple · m_rip
  m_click  스위치 '딸깍' (창 불이 켜지고 꺼질 때). 무리로 묶지 않음 → 빠르게 이어져도 하나씩 다 남. pitch = 높낮이 배율(1 = 그대로, 꺼질 때 0.85)
  m_tap    작은 도장 '탁' (종이 여러 장에 잇달아 찍을 때, m_stamp 의 낮은 울림 없이). m_click 처럼 하나씩 다 남음. pitch 있음

장소 소리(m_amb)에 줄 수 있는 것 — 안 주면 예전과 똑같음 (비트 amb=("street", 0.3, {"lp": 700}) 또는 sfx 줄에 같이):
  lp 고음 깎기 Hz(유리 너머 = 600~900) · hp 저음 깎기 Hz · clip 몇 번째 녹음(1부터) · from 녹음 시작 초 · fi·fo 들어오고 빠지는 초(기본 0.8·1.2) ·
  env [[초, 배율], …] 크기 흐름(소리 시작 기준)
"""

from __future__ import annotations

import subprocess
from pathlib import Path

from .bgm import SR, _hp, _lp

DIR = Path(__file__).with_name("sfx_cc0")
_C: dict = {}
KINDS = ("m_flip", "m_stamp", "m_knock", "m_sub", "m_coin", "m_coins", "m_cash", "m_type", "m_slide", "m_place", "m_pen", "m_crumple", "m_rip", "m_amb", "m_click", "m_tap")
# 장소 소리(실제 녹음, sfx_cc0/amb_<이름>_NN.ogg): 비트의 amb=("이름", 크기) 가 이 이름이면 녹음을 깔고, 아니면 옛 합성 환경음
AMB = {"storm": "storm", "rain": "storm", "sea": "storm", "wind": "storm", "mill": "mill", "machine": "mill", "exchange": "exchange",
       "ticker": "exchange", "market": "exchange", "crowd": "exchange", "bank": "bank", "office": "typing", "typing": "typing",
       "clock": "clock", "train": "train", "street": "street"}


def load(name: str):
    """sfx_cc0/<name>.ogg → float32 모노 (SR). 한 번 읽으면 기억."""
    import numpy as np
    if name not in _C:
        raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(DIR / f"{name}.ogg"), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                             capture_output=True, check=True).stdout
        x = np.frombuffer(raw, np.float32).astype(np.float64)
        _C[name] = x / (np.max(np.abs(x)) + 1e-9)
    return _C[name]


def names(prefix: str) -> list[str]:
    return sorted(p.stem for p in DIR.glob(f"{prefix}_*.ogg"))


def _pick(prefix: str, rng, last: dict):
    """같은 종류 안에서 바로 앞에 쓴 것은 피해서 고름."""
    ns = names(prefix)
    cand = [n for n in ns if n != last.get(prefix)] or ns
    n = cand[int(rng.integers(len(cand)))]
    last[prefix] = n
    return load(n)


def _rate(x, r: float):
    """높낮이·길이를 r 배로 (단순 다시 뽑기)."""
    import numpy as np
    if abs(r - 1) < 1e-3:
        return x
    idx = np.arange(0, len(x) - 1, r)
    return np.interp(idx, np.arange(len(x)), x)


def _sub(dur: float = 0.24, f0: float = 62.0):
    """낮은 울림 (도장·훅): 사인이 살짝 내려가며 빨리 사라짐."""
    import numpy as np
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = f0 * (1 + 0.6 * np.exp(-t / 0.02))
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / (dur * 0.32)) * np.minimum(1, t / 0.002)


def _place(buf, sig, t: float, gain: float, pan: float):
    import numpy as np
    s = int(t * SR)
    if s >= buf.shape[1] or s + len(sig) <= 0:
        return
    a, b = max(0, s), min(buf.shape[1], s + len(sig))
    seg = sig[a - s:b - s] * gain
    buf[0, a:b] += seg * (1 - pan) / 1.0
    buf[1, a:b] += seg * (1 + pan) / 1.0


def shape(sig, e: dict, fi: float = 0.8, fo: float = 1.2):
    """장소 소리 다듬기: 고음·저음 깎기(lp·hp) → 크기 흐름(env) → 들어오고(fi) 빠지기(fo). 아무것도 안 주면 fi·fo 만."""
    import numpy as np
    if e.get("lp"):
        sig = _lp(_lp(sig, float(e["lp"])), float(e["lp"]))
    if e.get("hp"):
        sig = _hp(sig, float(e["hp"]))
    m = len(sig)
    env = np.minimum(1, np.arange(m) / (max(0.01, float(e.get("fi", fi))) * SR)) * np.clip((m - np.arange(m)) / (max(0.01, float(e.get("fo", fo))) * SR), 0, 1)
    if e.get("env"):
        env = env * np.interp(np.arange(m) / SR, [float(p[0]) for p in e["env"]], [float(p[1]) for p in e["env"]])
    return sig * env


def render(buf, events: list[dict], seed: int = 7, amb=None) -> int:
    """events 중 m_* 종류를 buf (2,N) 에 더함. 장소 소리(m_amb)는 amb (2,N) 가 있으면 거기에 따로 (크기를 따로 맞추려고). 반환: 넣은 개수."""
    import numpy as np
    rng = np.random.default_rng(seed)
    last: dict = {}
    n = 0
    for e in sorted(events, key=lambda e: e["t"]):
        k, t, g = e["type"], float(e["t"]), float(e.get("gain", 0.5))
        if k not in KINDS:
            continue
        pan = float(e.get("pan", (rng.random() - 0.5) * 0.36))
        r = 1 + (rng.random() - 0.5) * 0.06
        if k == "m_flip":
            _place(buf, _rate(_pick("flip", rng, last), r) * 0.9, t, g, pan)
        elif k in ("m_stamp", "m_sub"):
            body = _sub(0.26, 58 + rng.random() * 8) * 0.9
            if k == "m_stamp":
                knock = _lp(_rate(_pick("knock", rng, last), r * 0.92), 5000) * 0.75
                slap = _hp(_rate(load("close_01"), r), 300) * 0.55
                L = max(len(body), len(knock), len(slap))
                sig = np.zeros(L)
                sig[:len(body)] += body
                sig[:len(knock)] += knock
                sig[:len(slap)] += slap
            else:
                sig = body
            _place(buf, sig, t, g, pan * 0.3)
        elif k == "m_knock":                                          # 문 두드림 (나무)
            _place(buf, _lp(_rate(_pick("knock", rng, last), r), 4000), t, g, pan * 0.3)
        elif k == "m_coin":
            _place(buf, _rate(_pick("coin", rng, last), r) * 0.8, t, g, pan)
        elif k == "m_coins":                                          # 쏟아지는 동전: 처음 한 줌 + 드문드문 짤랑
            dur = float(e.get("dur", 1.6))
            _place(buf, _rate(_pick("coins", rng, last), r) * 0.7, t, g, pan)
            k2, tt = 0, t + 0.18
            while tt < t + dur and k2 < 7:
                _place(buf, _rate(_pick("coin", rng, last), 1 + (rng.random() - 0.5) * 0.1) * (0.35 + 0.35 * rng.random()), tt, g,
                       (rng.random() - 0.5) * 0.6)
                tt += 0.16 + rng.random() * 0.32
                k2 += 1
        elif k == "m_cash":
            _place(buf, _rate(load("bell_01"), r) * 0.55, t, g, pan)
            _place(buf, _rate(_pick("coins", rng, last), r) * 0.6, t + 0.06, g, -pan)
        elif k == "m_type":                                           # 타자기: dur 동안 녹음 조각을 이어 붙임
            dur = float(e.get("dur", 0.8))
            tt = t
            while tt < t + dur:
                x = _rate(_pick("type", rng, last), r)
                _place(buf, x * 0.8, tt, g, pan)
                tt += len(x) / SR * 0.92
        elif k == "m_slide":
            _place(buf, _rate(_pick("slide", rng, last), r) * 0.85, t, g, pan)
        elif k == "m_place":
            _place(buf, _rate(_pick("place", rng, last), r) * 0.8, t, g, pan)
        elif k == "m_pen":                                            # 펜: 종이 비비는 소리를 높은 대역만 남겨 아주 작게
            dur = float(e.get("dur", 1.0))
            x = _hp(_rate(_pick("rustle", rng, last), 0.85 + rng.random() * 0.2), 1800)
            m = min(len(x), int(dur * SR))
            env = np.minimum(1, np.arange(m) / (0.05 * SR)) * np.clip((m - np.arange(m)) / (0.12 * SR), 0, 1)
            _place(buf, x[:m] * env * 0.7, t, g, pan)
        elif k == "m_crumple":
            _place(buf, _rate(load("crumple_01"), r), t, g, pan)
        elif k == "m_rip":
            _place(buf, _rate(load("rip_01"), r), t, g, pan)
        elif k == "m_click":                                          # 스위치 '딸깍': 짧고 마른 소리 (뒤따르는 울림 없음)
            _place(buf, _hp(_rate(_pick("click", rng, last), r * float(e.get("pitch", 1.0))), 180) * 0.7, t, g, pan)
        elif k == "m_tap":                                            # 작은 도장: 나무 두드림의 앞머리만 + 종이 탁
            p = r * float(e.get("pitch", 1.0))
            x = _lp(_rate(_pick("knock", rng, last), p * 1.15), 3200)[: int(0.09 * SR)] * 0.8
            y = _hp(_rate(load("close_01"), p * 1.1), 500)[: len(x)] * 0.35
            x = x + np.pad(y, (0, len(x) - len(y)))
            _place(buf, x * np.clip((len(x) - np.arange(len(x))) / (0.05 * SR), 0, 1), t, g, pan)
        elif k == "m_amb":                                            # 장소 소리: 녹음을 dur 동안 이어 깔고(겹쳐 이음) 0.8초 들어오고 1.2초 빠짐
            dur = float(e.get("dur", 6.0))
            ns = names(f"amb_{e.get('name', 'street')}")
            if not ns:
                continue
            i = int(rng.integers(len(ns)))
            x = load(ns[i if not e.get("clip") else (int(e["clip"]) - 1) % len(ns)])
            m, xf = int(dur * SR), int(0.5 * SR)
            sig = np.zeros(m + xf)
            pos = int(rng.integers(max(1, len(x) // 3)))
            if e.get("from") is not None:
                pos = int(float(e["from"]) * SR) % max(1, len(x) - 2 * xf)
            w = 0
            while w < m:                                              # 녹음 조각을 0.5초씩 겹쳐 이어 붙임 (녹음보다 길면 처음부터 다시)
                seg = x[pos:pos + (m + xf - w)]
                pos = 0
                if len(seg) <= xf * 2:
                    seg = x[:m + xf - w]
                ramp = np.ones(len(seg))
                if w:
                    ramp[:xf] = np.linspace(0, 1, xf)
                if len(seg) >= xf:
                    ramp[-xf:] = np.minimum(ramp[-xf:], np.linspace(1, 0, xf))
                k2 = min(len(seg), len(sig) - w)
                sig[w:w + k2] += seg[:k2] * ramp[:k2]
                w += max(xf, len(seg) - xf)
            _place(buf if amb is None else amb, shape(sig, e), t, g, 0.0)
        n += 1
    return n


# 다른 판의 효과음 이름 → 지폐 판 소리 (없애는 것은 None). (gain 배율)
LEGACY = {"thud": ("m_knock", 1.0), "stamp": ("m_stamp", 1.0), "whoosh": ("m_flip", 1.6), "page": ("m_flip", 1.2),
          "slap": (None, 0), "chalk": (None, 0), "scribble": ("m_pen", 0.8), "pop": ("m_place", 0.6), "type": ("m_type", 0.7),
          "projector": (None, 0), "twinkle": ("m_coin", 0.7), "kaching": ("m_cash", 1.0), "crumple": ("m_crumple", 1.0),
          "rip": ("m_rip", 1.0), "roll": ("m_coins", 0.6), "pin": ("m_place", 0.6), "poof": (None, 0)}


GROUP = {"m_stamp": "hit", "m_sub": "hit", "m_knock": "knock", "m_coins": "coin", "m_coin": "coin", "m_flip": "flip", "m_slide": "slide",
         "m_place": "slide", "m_type": "type", "m_pen": "pen"}


def thin(events: list[dict], gap: float = 0.4) -> list[dict]:
    """같은 무리(도장·울림 / 동전 / 책장 …)가 gap 초 안에 겹치면 큰 것 하나만 (0초 도장 + 숫자 도장이 두 번 울리던 것)."""
    out: list[dict] = []
    for e in sorted(events, key=lambda e: e["t"]):
        gname = GROUP.get(e["type"])
        if gname and gname != "knock":
            prev = [o for o in out[-8:] if GROUP.get(o["type"]) == gname and e["t"] - o["t"] < gap]
            if prev:
                if e.get("gain", 0.5) > prev[-1].get("gain", 0.5) and prev[-1]["type"] == e["type"]:
                    prev[-1]["gain"] = e.get("gain", 0.5)
                continue
        out.append(dict(e))
    return out


def convert(events: list[dict]) -> tuple[list[dict], list[dict]]:
    """(지폐 판 소리, 나머지(환경음 등 — 누아르 합성으로)) 로 나눔."""
    mine, rest = [], []
    for e in events:
        k = e["type"]
        if k in KINDS:
            mine.append(e)
        elif k in AMB and names(f"amb_{AMB[k]}"):
            mine.append({**e, "type": "m_amb", "name": AMB[k]})
        elif k in LEGACY:
            k2, gm = LEGACY[k]
            if k2:
                mine.append({**e, "type": k2, "gain": round(float(e.get("gain", 0.5)) * gm, 3)})
        else:
            rest.append(e)
    return thin(mine), rest


_KNOWN: dict = {}


def _noir_ok(name: str) -> bool:
    """종이·누아르 합성(docu.paper_fx → hype.sfx)이 낼 줄 아는 이름인가."""
    if name not in _KNOWN:
        import numpy as np

        from .docu import AMB as SYN, paper_fx
        from .hype import sfx
        ok = name in SYN or name in ("whoosh", "swoosh", "hit", "thud", "boom")
        if not ok:
            rng = np.random.default_rng(1)
            ok = paper_fx(name, rng, 1.0) is not None
            if not ok:
                try:
                    sfx(name, rng, 1.0)
                    ok = True
                except ValueError:
                    pass
        _KNOWN[name] = ok
    return _KNOWN[name]


def sounds(name: str, mood: str) -> bool:
    """이 음악 판(mood)에서 이 효과음·장소 소리 이름이 실제로 소리를 내는가. 모르는 이름은 지금까지 조용히 소리 0 이었음 (2026-12-24)."""
    rec = name in KINDS or name in LEGACY or (name in AMB and bool(names(f"amb_{AMB[name]}")))
    if mood in ("score", "seventies"):
        from . import vkmusic
        if rec or name in vkmusic.OWN_FX or name in vkmusic.SYNTH_AMB:
            return True
        if mood == "score":
            from .score import PLACES
            return name in PLACES
        return False
    if mood == "goldrush":
        from . import goldmusic
        return rec or name in goldmusic.OWN_FX or name in goldmusic.SYNTH_AMB or _noir_ok(name)
    if mood in ("mint", "mintnoir", "docfilm"):
        return rec or _noir_ok(name)
    if mood in ("noir", "calm", "ai", "paper"):
        return _noir_ok(name)
    return True                                                       # 그 밖의 판(쇼츠 음악)은 살피지 않음


def silent(events, mood: str) -> dict:
    """{소리가 안 나는 이름: 처음 나오는 초} — paper.check 가 렌더 전에 문장으로 멈춤."""
    out: dict = {}
    for e in sorted(events or [], key=lambda e: e["t"]):
        k = e["type"]
        if k not in out and (not sounds(k, mood) or (k == "m_amb" and not names(f"amb_{e.get('name', 'street')}"))):
            out[k] = round(float(e["t"]), 2)
    return out
