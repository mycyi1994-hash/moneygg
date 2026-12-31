"""'종이 콜라주' 해설 쇼츠 (한국어) — 레퍼런스: 미주일기류 다큐 해설(Vox·조니 해리스 스타일)을 세로 레터박스로.

화면: 검은 위(제목 2줄, 분홍 상자 강조) · 가운데 종이/칠판 패널(사진·메모·도장·선 그림, 장면마다 옆으로 미끄러짐) · 검은 아래(자막)
목소리: Typecast (shorts/tts/typecast.py) — 대본 전체를 한 번에 읽히고 낱말 시각으로 장면·자막을 자름
음악: shorts/media/mystery.py 의 'paper' 팔레트 (피치카토·피아노·시계 째깍, 비밀 공개마다 쾅)
길이: 1분 20초 ~ 3분 (사용자 지시). 끝은 댓글 A/B 질문.

    python -m shorts paper tulip              # 목소리 포함 (TYPECAST_API_KEY 필요)
    python -m shorts paper tulip --no-voice   # 음악·효과음만
    python -m shorts paper tulip --preview    # 검수 PNG
"""

from __future__ import annotations

import json
import re
import zlib
from pathlib import Path

from .lab import beat, plain, srt, tighten

PAGE = 28            # 자막 한 쪽 최대 글자 수 (두 줄)


# ---------------------------------------------------------------- 자막 쪽 나누기
def _tokens(cap: str) -> list[list[tuple[str, bool]]]:
    """띄어쓰기 단위 낱말 목록. 낱말 = [(글자, 강조?)…] → '*거품 붕괴*로' 처럼 강조가 낱말 가운데서 끝나도
    조사·문장부호가 앞 낱말에 붙어 있음 (쪽을 나눠도 '붕괴 로' 처럼 벌어지지 않음)."""
    words, cur, hl = [], [], False
    for ch in cap:
        if ch == "*":
            hl = not hl
        elif ch.isspace():
            if cur:
                words.append(cur)
            cur = []
        else:
            cur.append((ch, hl))
    if cur:
        words.append(cur)
    return words


def _join(words: list[list[tuple[str, bool]]]) -> str:
    chars = []
    for i, w in enumerate(words):
        if i:
            chars.append((" ", chars[-1][1] and w[0][1]))          # 강조 구간 안의 띄어쓰기는 강조째로
        chars += w
    out, prev = [], False
    for ch, hl in chars:
        if hl != prev:
            out.append("*")
            prev = hl
        out.append(ch)
    if prev:
        out.append("*")
    return "".join(out)


def _split(toks: list, limit: int) -> list[list[int]]:
    """쪽 나누기 (동적 계획법): 쪽 수는 적게, 길이는 고르게, 문장부호 뒤에서 끊고 강조 구간 안은 피함."""
    import math
    txt = ["".join(c for c, _ in w) for w in toks]
    lens = [len(w) for w in txt]
    n = len(toks)
    total = sum(lens) + n - 1
    target = total / max(1, math.ceil(total / limit))
    best, prev = [0.0] + [math.inf] * n, [0] * (n + 1)
    for j in range(1, n + 1):
        for i in range(j - 1, -1, -1):
            ln = sum(lens[i:j]) + (j - i - 1)
            if ln > limit and j - i > 1:
                break
            c = 10 + 4 * ((ln - target) / target) ** 2
            if j < n:                                           # words[j-1] 뒤에서 끊음
                c += {".": -3, "?": -3, "!": -3, ",": -1.5}.get(txt[j - 1][-1], 0)
                c += 4 if (toks[j - 1][-1][1] and toks[j][0][1]) else 0
                c += 6 if ln < 6 else 0
                c += 3 if lens[j - 1] == 1 else 0                   # '그 / 뒤로도' 처럼 한 글자 낱말 뒤는 피함
            if best[i] + c < best[j]:
                best[j], prev[j] = best[i] + c, i
    groups, j = [], n
    while j > 0:
        groups.append(list(range(prev[j], j)))
        j = prev[j]
    return groups[::-1]


def pages(cap: str, times: list[float] | None, limit: int = PAGE) -> tuple[list, list]:
    """자막을 limit 자 안쪽 쪽들로 나눔 (문장부호 뒤를 먼저). 반환: caps [[시작, 글]], capT [[낱말 시각…]].
    낱말 시각이 없으면 시작은 None (build 가 글자 수 비례로 채움)."""
    toks, groups = [], []
    for chunk in cap.split("|"):                                   # '|' = 여기서 쪽을 나눔 (대본에서 직접 지정)
        tk = _tokens(chunk)
        groups += [[len(toks) + i for i in g] for g in _split(tk, limit)] if tk else []
        toks += tk
    ok = bool(times) and len(times) == len(toks)
    caps, capT = [], []
    for g in groups:
        tt = [round(times[i], 3) for i in g] if ok else None
        caps.append([tt[0] if tt else None, _join([toks[i] for i in g])])
        capT.append(tt)
    return caps, capT


def _plain(cap: str) -> str:
    return " ".join(plain(cap.replace("|", " ")).split())


def pbeat(dur: float, cap: str, vis: dict, say: str | None = None, **kw) -> dict:
    """lab.beat 와 같되 자막의 '|'(쪽 나눔)는 말에서 뺌."""
    return beat(dur, cap, vis, say=say if say is not None else _plain(cap), **kw)


def _kn(w: str) -> str:
    """한국어 낱말 비교용 (문장부호·강조 표시 제거)."""
    return re.sub(r"[^0-9a-z가-힣%]", "", w.lower())


def _cues(b: dict, wt: list[float] | None, dur: float) -> dict:
    """cue={'이름': '낱말'} → 그 낱말을 말하는 시각(비트 시작 기준 초). 목소리가 없으면 글자 수 비례."""
    words = _plain(b["cap"]).split()
    out = {}
    for name, word in (b.get("cue") or {}).items():
        i = next((k for k, w in enumerate(words) if _kn(w).startswith(_kn(word))), None)
        assert i is not None, f"cue 낱말 '{word}' 이(가) 자막에 없음: {b['cap']}"
        if wt:
            out[name] = round(wt[i], 3)
        else:
            pre, tot = sum(len(w) + 1 for w in words[:i]), sum(len(w) + 1 for w in words)
            out[name] = round(0.1 + (dur - 0.6) * pre / tot, 3)
    return out


# ---------------------------------------------------------------- 목소리 → 장면 시각
SENT_END = re.compile(r"[.?!…][\"'”’)\]]*$")


def timeline(beats: list[dict], take: dict, outro: float = 1.8, jcut: float | None = None) -> list[dict]:
    """한 번에 읽은 소리의 낱말 시각으로 비트 길이와 자막 낱말 시각을 정함.
    jcut 초를 주면 다음 장면이 '앞 말이 끝나고 jcut 초 뒤'에 시작 (2026-11-14 사용자: 말이 끝나고 넘어갈 때 딜레이 —
    전에는 다음 말 0.1초 전에야 바뀌어 쉼 동안 화면이 멈춰 보였음)."""
    words = take["words"]
    counts = [len(b["say"].split()) for b in beats]
    if sum(counts) != len(words):                              # 낱말 수가 다르면 글자 수 비례로
        total = sum(len(b["say"]) for b in beats)
        acc, starts = 0, []
        for b in beats:
            starts.append(take["end"] * acc / total)
            acc += len(b["say"])
        spans = [None] * len(beats)
    else:
        spans, i = [], 0
        for c in counts:
            spans.append(words[i:i + c])
            i += c
        starts = [0.0] + [max(0.0, s[0]["start"] - 0.1) for s in spans[1:]]
        if jcut is not None:
            starts = [starts[0]] + [max(0.0, min(st, spans[k - 1][-1]["end"] + jcut)) if spans[k - 1] else st
                                    for k, st in enumerate(starts) if k]
    for k in range(1, len(starts)):
        starts[k] = max(starts[k], starts[k - 1] + 0.6)
    end = take["end"] + outro
    out = []
    for k, b in enumerate(beats):
        t0, t1 = starts[k], starts[k + 1] if k + 1 < len(beats) else end
        wt, sp, se = None, None, []
        if spans[k]:
            wt = [round(w["start"] - t0, 3) for w in spans[k]]
            sp = [round(spans[k][0]["start"] - t0, 3), round(spans[k][-1]["end"] - t0, 3)]   # 이 비트에서 말이 시작·끝나는 시각 (검사기: 숨 쉬는 곳)
            if [_kn(w) for w in _plain(b["cap"]).split()] != [_kn(w["text"]) for w in spans[k]]:
                wt = None                                       # 자막과 말이 다르면 쪽만 시간 비례
            se = [round(w["end"] - t0, 3) for w, x in zip(spans[k], _plain(b["cap"]).split()) if SENT_END.search(x)] if wt else []
            se = [*(e for e in se if e < sp[1] - 1e-6), sp[1]]   # 문장마다 말이 끝나는 시각 (자막 내리기: shotline 의 cap_out)
        out.append({"dur": round(t1 - t0, 3), "wt": wt, "sp": sp, "se": se})
    return out


def _at(b: dict, name) -> float:
    """cue 이름(낱말을 말하는 시각) 또는 숫자(초) → 비트 시작 기준 초."""
    if name is None:
        return 0.0
    if isinstance(name, (int, float)):
        return float(name)
    return (b["vis"].get("at") or {})[name]


def _plan(beats: list[dict]) -> list[dict]:
    """비트의 mus(+mus_cue)·mus_extra=[(구간, cue)] → 음악 구간표. stop 은 0.45초 정적 뒤 tension."""
    plan = []
    for b in beats:
        items = ([(b["mus"], b.get("mus_cue"))] if b.get("mus") else []) + list(b.get("mus_extra") or [])
        for k, cue in items:
            t = round(b["t0"] + _at(b, cue) - (0 if isinstance(cue, str) else b.get("pic_d", 0)), 3)   # 그림만 늦게/일찍 넘겨도(pic) 음악은 말 시작에 맞춤
            if k == "stop":
                plan += [{"t": t, "kind": "stop"}, {"t": round(t + 0.45, 3), "kind": "tension"}]
            else:
                plan.append({"t": t, "kind": k})
    return sorted(plan, key=lambda p: p["t"]) or [{"t": 0.0, "kind": "setup"}]


TRANS_SFX = {                                    # 장면 전환 소리: 휙(종이) · 찢어짐 · 툭(떨어져 붙음) · 빨려 들어감 · 구김 · 불 · 책장 · 번쩍
    "slide": [{"type": "whoosh", "dur": 0.42, "gain": 0.3, "at": 0.0}],
    "tear": [{"type": "rip", "gain": 0.55, "at": 0.02}],
    "drop": [{"type": "whoosh", "dur": 0.3, "gain": 0.18, "at": 0.12}, {"type": "slap", "gain": 0.5, "at": 0.3}],
    "zoom": [{"type": "whoosh", "dur": 0.5, "gain": 0.3, "at": 0.3}],
    "crumple": [{"type": "crumple", "dur": 0.55, "gain": 0.6, "at": 0.0}, {"type": "whoosh", "dur": 0.35, "gain": 0.28, "at": 0.78}],
    "burn": [{"type": "flame", "dur": 1.0, "gain": 0.55, "at": 0.0}],
    "page": [{"type": "page", "dur": 0.5, "gain": 0.6, "at": 0.0}],
    "flash": [{"type": "shutter", "gain": 0.5, "at": 0.0}],
    "dissolve": [{"type": "whoosh", "dur": 0.9, "gain": 0.1, "at": 0.35}],
    "black": [{"type": "thud", "gain": 0.45, "at": 0.42}],
    "spin": [{"type": "whoosh", "dur": 0.85, "gain": 0.32, "at": 0.0}, {"type": "thud", "gain": 0.42, "at": 0.9}],
    "portal": [{"type": "whoosh", "dur": 1.1, "gain": 0.2, "at": 0.12}], "unportal": [{"type": "whoosh", "dur": 1.0, "gain": 0.16, "at": 0.0}],
}

# 조각(items) 등장 소리 — 자동. 조각에 sfx=False 면 끔, sfx={"type", "gain"} 면 그 소리로
_IN_SFX = {"slap": ("slap", 0.3, 0.0), "place": ("slap", 0.42, 0.0), "drop": ("slap", 0.45, 0.2), "pop": ("pop", 0.26, 0.0),
           "slam": ("slap", 0.6, 0.18), "big": ("slap", 0.45, 0.3), "wipe": ("scribble", 0.2, 0.0)}
_SELF_SFX = {"stamp": ("stamp", 0.5), "sticker": ("pop", 0.38), "circle": ("scribble", 0.36), "underline": ("scribble", 0.28),
             "marker": ("scribble", 0.18), "arrow": ("scribble", 0.24), "span": ("scribble", 0.24), "pin": ("pin", 0.45),
             "tag": ("pop", 0.24), "speech": ("pop", 0.3), "bar": ("whoosh", 0.16), "line": ("scribble", 0.2), "lower": ("whoosh", 0.12)}
_SELF = {"stamp", "sticker", "pin", "tag", "speech", "bar", "people", "bubble", "chart", "map", "dust", "circle", "underline",
         "marker", "arrow", "line", "yarn", "span", "kin", "gleam", "sweep", "timeline"}
_CUE_KEYS = ("t", "t2", "out", "pop", "hl")


def _check_cues(node, at: dict, where: str) -> None:
    """items 안의 t·t2·out·pop·hl (키네틱 글자 words 의 시각도) 이 cue 이름이면 자막에 있는 낱말이어야 함 (오타 방지)."""
    if isinstance(node, dict):
        for k, v in node.items():
            if k in _CUE_KEYS and isinstance(v, str) and v != "end":
                assert v in at, f"{where}: cue '{v}' 가 cue={{…}} 에 없음 (있는 것: {sorted(at)})"
            if k == "ev":
                for ev in v:
                    if len(ev) > 2 and isinstance(ev[2], str):
                        assert ev[2] in at, f"{where}: 연표 '{ev[1]}' 의 cue '{ev[2]}' 가 cue={{…}} 에 없음"
                continue
            if k == "words":
                for w in v:
                    if len(w) > 1 and isinstance(w[1], str):
                        assert w[1] in at, f"{where}: 키네틱 글자 '{w[0]}' 의 cue '{w[1]}' 가 cue={{…}} 에 없음"
                continue
            _check_cues(v, at, where)
    elif isinstance(node, list):
        for x in node:
            _check_cues(x, at, where)


def _item_sfx(b: dict) -> list[dict]:
    """비트의 items → 효과음 목록 (조각이 붙는 순간 '탁', 도장 '쾅', 동그라미 '슥슥', 타자기 '타닥' …)."""
    out, t0 = [], b["t0"]
    for it in (b["vis"].get("items") or []):
        if it.get("sfx") is False:
            continue
        T = t0 + _at(b, it.get("t")) + it.get("dt", 0)
        typ = it.get("type")
        if typ == "nx_draw" and it.get("chalk") and it.get("sfx") is None:   # 손그림 판: 분필이 그어지는 동안 사각사각 (아주 작게)
            d = it.get("draw") or 1.4
            if d < 0.3:                                                  # 앞 장면에서 이어지는 그림(바로 다 보임)은 소리 없음
                continue
            out.append({"t": round(T + 0.04, 3), "type": "chalk", "dur": round(min(2.6, max(0.4, d * 0.92)), 2), "gain": it.get("cgain", 0.12)})
            continue
        kind = "self" if (typ in _SELF and not it.get("in")) else it.get("in", "slap")
        if isinstance(it.get("sfx"), dict):
            out.append({"t": round(T, 3), **it["sfx"]})
            continue
        if kind == "type":
            d = it.get("dur") or len(str(it.get("s", ""))) / it.get("cps", 14)
            out.append({"t": round(T, 3), "type": "type", "dur": round(d, 2), "gain": 0.34})
        elif kind in _IN_SFX:
            k, g, dt = _IN_SFX[kind]
            out.append({"t": round(T + 0.36 * (it.get("dur") or 0.6) if kind == "drop" else T + dt, 3), "type": k, "gain": g,
                        **({"dur": 0.4} if k == "scribble" else {})})
        elif kind == "self":
            if typ in _SELF_SFX:
                k, g = _SELF_SFX[typ]
                e = {"t": round(T, 3), "type": k, "gain": g}
                if k == "scribble":
                    e["dur"] = round(min(1.2, it.get("dur") or 0.45), 2)
                if k == "whoosh":
                    e.update(dur=0.4, t=round(T + 0.25, 3))
                out.append(e)
            elif typ == "yarn":
                d = it.get("dur") or 0.6
                out += [{"t": round(T, 3), "type": "pin", "gain": 0.42}, {"t": round(T + d, 3), "type": "pin", "gain": 0.42}]
            elif typ == "people":
                n, step = it.get("n", 10), it.get("step") or min(0.06, 0.9 / max(1, it.get("n", 10)))
                out += [{"t": round(T + i * step * max(1, n // 6), 3), "type": "pop", "gain": 0.2} for i in range(min(n, 6))]
                if it.get("hl"):
                    out.append({"t": round(t0 + _at(b, it["hl"]), 3), "type": "pop", "gain": 0.45})
            elif typ == "bubble" and it.get("pop") is not None:
                tp = round(t0 + _at(b, it["pop"]), 3)
                out += [{"t": tp, "type": "pop", "gain": 0.6}, {"t": tp, "type": "poof", "gain": 0.35}]
            elif typ == "chart":
                d = (_at(b, it["t2"]) - _at(b, it.get("t"))) if it.get("t2") is not None else (it.get("dur") or 3.0)
                out.append({"t": round(T, 3), "type": "scribble", "dur": round(min(2.0, max(0.3, d)), 2), "gain": 0.12})
                for m in it.get("marks") or []:
                    if m.get("t") is not None:
                        out.append({"t": round(t0 + _at(b, m["t"]), 3), "type": "pop", "gain": 0.3})
                if (it.get("ref") or {}).get("t") is not None:
                    out.append({"t": round(t0 + _at(b, it["ref"]["t"]), 3), "type": "scribble", "dur": 0.5, "gain": 0.22})
            elif typ == "kin":                                    # 키네틱 글자: 낱말마다 '탁' (강조 낱말은 더 크게)
                for w in it.get("words") or []:
                    if w[0] == "\n":
                        continue
                    hl = (w[2] if len(w) > 2 else {}).get("hl")
                    out.append({"t": round(t0 + _at(b, w[1]) + (w[3] if len(w) > 3 else 0), 3), "type": "slap", "gain": 0.42 if hl else 0.24})
            elif typ == "timeline":                              # 연표: 사건마다 '톡'
                out.append({"t": round(T, 3), "type": "scribble", "dur": 0.6, "gain": 0.16})
                for ev in it.get("ev") or []:
                    out.append({"t": round(t0 + _at(b, ev[2]), 3), "type": "pin", "gain": 0.36})
            elif typ == "gleam":
                out.append({"t": round(T, 3), "type": "twinkle", "gain": 0.3})
            elif typ == "sweep":
                out.append({"t": round(T + 0.1, 3), "type": "twinkle", "gain": 0.22})
            elif typ == "map":
                for h in it.get("hi") or []:
                    if h.get("t") is not None:
                        out.append({"t": round(t0 + _at(b, h["t"]), 3), "type": "pop", "gain": 0.3})
                for pn in it.get("pins") or []:
                    out.append({"t": round(t0 + _at(b, pn.get("t")), 3), "type": "pin", "gain": 0.4})
        if typ == "footage" and it.get("sfx") is None:              # 옛 영상이 돌기 시작하면 영사기 '따르르'
            out.append({"t": round(T, 3), "type": "projector", "dur": round(min(2.0, it.get("pdur", 1.4)), 2), "gain": 0.32})
        if it.get("type") == "num" and it.get("v0") is not None:
            out.append({"t": round(T + it.get("rollAt", 0), 3), "type": "roll", "dur": it.get("roll", 0.8), "gain": 0.26})
        if it.get("out") is not None and it.get("outIn") in ("poof", "fly"):
            To = (b["t1"] - 0.32) if it["out"] == "end" else t0 + _at(b, it["out"]) + it.get("odt", 0)
            out.append({"t": round(To, 3), **({"type": "poof", "gain": 0.3} if it["outIn"] == "poof" else {"type": "whoosh", "dur": 0.35, "gain": 0.22})})
    return out


# 지폐 판(look 'mint', 경제 롱폼): 실제 녹음 효과음(shorts/media/sfxlib.py, CC0). 2026-11-13 사용자 "효과음도 너무 구리다" →
# 글자마다 '탁'(315번)·분필 사각사각(185번)을 빼고, 큰 순간에만 제 소리: 숫자 = 도장 쾅(+돈이면 동전) · 편지 = 종이 + 타자기 ·
# 판화 사진 = 종이 미끄러짐 · 큰 낱말 = 내려놓음 · 긴 손그림 = 펜 긁힘(아주 작게) · 통에 쏟아지는 돈 = 동전 · 전환 = 책장 넘김.
_MINT_TRANS = {"dissolve": [{"type": "m_flip", "gain": 0.3, "at": 0.18}], "rosette": [{"type": "m_flip", "gain": 0.34, "at": 0.05},
               {"type": "m_sub", "gain": 0.4, "at": 0.42}], "page": [{"type": "m_flip", "gain": 0.45, "at": 0.02}],
               "slide": [{"type": "m_flip", "gain": 0.36, "at": 0.0}], "press": [{"type": "m_stamp", "gain": 0.5, "at": 0.28}],
               "counter": [{"type": "m_flip", "gain": 0.3, "at": 0.0}, {"type": "m_flip", "gain": 0.26, "at": 0.16},
                           {"type": "m_flip", "gain": 0.22, "at": 0.3}], "cut": []}
_MINT_TRANS["black"] = _MINT_TRANS["rosette"]
_MINT_TRANS.update({                                                    # 장면 종류가 바뀔 때 (2026-11-14)
    "ink": [{"type": "m_sub", "gain": 0.36, "at": 0.12}], "lift": [{"type": "m_flip", "gain": 0.3, "at": 0.05}, {"type": "m_knock", "gain": 0.16, "at": 0.0}],
    "resolve": [{"type": "m_slide", "gain": 0.28, "at": 0.05}], "iris": [{"type": "m_place", "gain": 0.3, "at": 0.08}],
    "glow": [], "drop": [{"type": "m_place", "gain": 0.34, "at": 0.3}],
    "tv": [{"type": "m_flip", "gain": 0.42, "at": 0.0}], "leak": [{"type": "v_whoosh", "gain": 0.3, "at": 0.1}],   # 볼커 편: TV 채널 돌림 · 필름 빛샘
    "portal": [{"type": "v_whoosh", "gain": 0.24, "at": 0.15}], "unportal": [{"type": "v_whoosh", "gain": 0.2, "at": 0.0}]})   # 화면 속으로 들어감·나옴 (2026-12-19)
_MONEY = re.compile(r"[$₩원조억]")


def _mint_item_sfx(b: dict) -> list[dict]:
    out, t0 = [], b["t0"]

    def at(v, base):
        return t0 + _at(b, v) if isinstance(v, str) else base + float(v or 0)
    for it in (b["vis"].get("items") or []):
        if it.get("sfx") is False or it.get("cont"):
            continue
        if isinstance(it.get("sfx"), dict):
            out.append({"t": round(t0 + _at(b, it.get("t")) + it.get("dt", 0), 3), **it["sfx"]})
            continue
        T = t0 + _at(b, it.get("t")) + it.get("dt", 0)
        typ = it.get("type")
        if typ == "nxana_num":
            out.append({"t": round(T + 0.1, 3), "type": "m_stamp", "gain": 0.55})
            if _MONEY.search(str(it.get("s", ""))) and (it.get("size") or 0) >= 100:
                out.append({"t": round(T + 0.16, 3), "type": "m_coins", "dur": 0.5, "gain": 0.2})
        elif typ == "nxh1_doc":
            out.append({"t": round(T, 3), "type": "m_slide", "gain": 0.34})
            if not it.get("news"):                                    # 다시 조판한 편지만 타자기 (옛 신문·증권 원본은 종이 소리만)
                out.append({"t": round(T + 0.3, 3), "type": "m_type", "dur": 0.9, "gain": 0.2})
            for h in it.get("hl") or []:
                if len(h) > 4 and h[4] is not None:
                    out.append({"t": round(at(h[4], T), 3), "type": "m_pen", "dur": 0.45, "gain": 0.14})
        elif typ == "nx_cine":
            if T > t0 + 0.05 or it.get("oval"):
                out.append({"t": round(T, 3), "type": "m_slide", "gain": 0.3 if (it.get("w") or 0) < 1800 else 0.22})
        elif typ == "nx_draw" and it.get("chalk"):
            d = it.get("draw") or 1.4
            if d >= 1.0:
                out.append({"t": round(T + 0.05, 3), "type": "m_pen", "dur": round(min(2.0, d * 0.9), 2), "gain": 0.1})
        elif typ == "text" and it.get("enter") == "wipe" and (it.get("size") or 0) >= 80:
            out.append({"t": round(T + 0.05, 3), "type": "m_place", "gain": 0.3})
        elif typ in ("bf_tank", "mint_vat3d"):
            if typ == "mint_vat3d" and T > t0 + 0.05:                  # 3D 통이 늦게 나타나면 묵직하게 놓이는 소리
                out.append({"t": round(T + 0.05, 3), "type": "m_place", "gain": 0.26})
            starts = sorted({round(at(c, T), 2) for _x, _y, c in it.get("srcs") or []})
            last = -9.0
            for st in starts:
                if st - last > 0.6:
                    out.append({"t": round(st, 3), "type": "m_coins", "dur": 1.2, "gain": 0.2})
                    last = st
            if it.get("crack"):
                out.append({"t": round(at(it["crack"][2], T), 3), "type": "m_rip", "gain": 0.3})
        elif typ == "mint_plate":                                     # 이름표: 테두리가 그려진 뒤 이름이 찍힘
            out.append({"t": round(T + 0.45, 3), "type": "m_place", "gain": 0.22})
        elif typ == "mint_stacks3d":                                  # 동전 탑: 탑마다 쌓이는 동안 짤랑
            for i, bar in enumerate(it.get("bars") or []):
                st = at(bar[3], T) if bar[3] is not None else T + 0.2 + i * float(it.get("stagger", 0.35))
                out.append({"t": round(st + 0.1, 3), "type": "m_coins", "dur": round(float(it.get("grow", 1.4)), 2), "gain": 0.14})
        elif typ == "mint_etch":                                      # 옛 판화: 종이가 미끄러져 놓이고 조각칼이 긁음
            out.append({"t": round(T, 3), "type": "m_slide", "gain": 0.3})
            out.append({"t": round(T + 0.15, 3), "type": "m_pen", "dur": round(min(1.4, it.get("fin") or 1.1), 2), "gain": 0.1})
        elif typ == "nx_flow":
            out.append({"t": round(T + 0.2, 3), "type": "m_coins", "dur": 0.8, "gain": 0.14})
        elif typ == "nx_rain":
            out.append({"t": round(T + 0.3, 3), "type": "m_coins", "dur": 2.2, "gain": 0.18})
        elif typ in ("mint_print", "mint_page", "mint_mtag", "mint_card", "mint_note", "mint_cert", "mint_ticket", "mint_lens"):   # 장면 종류 물건: 늦게 놓이면 종이·물건 소리
            if T > t0 + 0.05:
                out.append({"t": round(T + 0.05, 3), "type": "m_place" if it.get("in") in ("drop", "slam") or typ == "mint_lens" else "m_slide", "gain": 0.26})
        elif typ == "mint_rstamp":
            out.append({"t": round(T + 0.12, 3), "type": "m_stamp", "gain": 0.5})
        elif typ == "mint_scrawl":
            out.append({"t": round(T + 0.02, 3), "type": "m_pen", "dur": 0.7 if it.get("mode") != "text" else 0.45, "gain": 0.16})
        elif typ == "mint_board":                                    # 전광판: 줄이 켜질 때 계전기 '딸깍'
            for st in sorted({round(at(r["t"], T), 2) for r in it.get("rows") or [] if r.get("t") is not None}):
                out.append({"t": round(st, 3), "type": "m_type", "dur": 0.22, "gain": 0.12})
        elif typ == "mint_tape":
            out.append({"t": round(T + 0.3, 3), "type": "m_type", "dur": 2.0, "gain": 0.05})
        elif typ == "mint_map" and it.get("rt"):
            out.append({"t": round(at(it["rt"][0], T), 3), "type": "m_pen", "dur": round(float(it["rt"][1] if len(it["rt"]) > 1 else 1.6), 2), "gain": 0.12})
        elif typ == "mint_loupe" and it.get("hlt"):
            out.append({"t": round(at(it["hlt"], T), 3), "type": "m_pen", "dur": 0.45, "gain": 0.14})
        elif typ == "mint_coins3d":                                  # 3D 동전: 더미가 자라는 동안 쏟아지는 소리 + 위로 떨어지는 동전마다 짤랑(드문드문)
            g0, g1 = (it.get("grow") or [0, 4])[:2]
            if g1 - g0 > 0.5 and (it.get("full") or 0) < 1:
                out.append({"t": round(T + g0 + 0.5, 3), "type": "m_coins", "dur": round(min(3.0, g1 - g0), 2), "gain": 0.2})
            for a0, a1, rate in it.get("rain") or []:
                tt = a0 + 0.55
                while tt < a1:
                    out.append({"t": round(T + tt, 3), "type": "m_coin", "gain": 0.09})
                    tt += max(0.9, 3.0 / max(1, rate))
    return out


# 실사 다큐(cine): 종이 소리(탁·슥슥·톡·펑)는 빼고 조용하게 — 크게 붙던 것(강조 낱말·쾅)만 낮은 '쿵'으로
_CINE_DROP = {"slap", "scribble", "chalk", "pin", "pop", "crumple", "rip", "page", "poof", "stamp"}


def _cine_sfx(e: dict) -> dict | None:
    if e["type"] in ("slap", "stamp") and e.get("gain", 0) >= 0.4:
        return {**e, "type": "thud", "gain": round(min(0.45, e["gain"] * 0.75), 2)}
    return None if e["type"] in _CINE_DROP else e


_SFX_DUP = {"m_click": 0.025}                                         # 벽 스위치 '딸깍' 은 빠르게 이어져도 하나씩 다 남김 (창 25개)


def _amb(v) -> tuple:
    """비트 amb → ((이름, 크기[, 길이]), 다듬기 dict). dict 는 마지막 칸에 하나 (lp·hp·clip·from·fi·fo·env)."""
    a = tuple(v) if isinstance(v, (list, tuple)) else (v, 0.2)
    return (a[:-1], dict(a[-1])) if a and isinstance(a[-1], dict) else (a, {})


def _sfx_at(b: dict, e: dict) -> float:
    """비트 효과음의 시각 (그림 시작 기준 초). at 숫자는 '그림 시작부터'인데, base="beat" 면 '말(비트) 시작부터' — 그림 넘김을 옮긴 비트(pic)에서도 소리는 제자리."""
    return _at(b, e.get("cue")) + e.get("at", 0) - (b.get("pic_d", 0.0) if e.get("base") == "beat" and e.get("cue") is None else 0.0)


def _sfx(beats: list[dict], style: str | None = None, look: str | None = None) -> list[dict]:
    """소리 시간표. 비트 스위치: hook_sfx=False = 훅 첫머리 낮은 '쿵' 끔(첫 비트면 0초 도장도) · vis trans_sfx=False = 넘김 소리 끔 · autosfx=False = 조각 등장 소리 끔."""
    mint = look == "mint"
    s = [] if beats and beats[0].get("hook_sfx") is False else [{"t": 0.0, "type": "m_stamp" if mint else "thud", "gain": 0.7 if mint else 0.8}]
    for i, b in enumerate(beats):
        t0 = b["t0"]
        if b.get("amb"):                                            # 환경음: 이 비트부터 같은 group 끝까지 (amb=("종류", 크기[, 길이][, {"lp": 700, …}]) — 다듬기는 sfxlib 맨 위)
            a, how = _amb(b["amb"])
            g_end = max(x["t1"] for x in beats[i:] if x.get("gs") == b.get("gs")) if b.get("gs") == t0 else b["t1"]
            d = a[2] if len(a) > 2 else g_end - t0
            s.append({"t": round(t0, 3), "type": a[0], "dur": round(max(1.0, d + 0.4), 2), "gain": a[1] if len(a) > 1 else 0.2, **how})
        if i and b.get("gs", t0) == t0:
            for e in [] if b["vis"].get("trans_sfx") is False else (_MINT_TRANS if mint else TRANS_SFX).get(b["vis"].get("trans", "slide"), []):   # trans_sfx=False: 넘김 소리 끔 (숨 쉬는 곳)
                s.append({**{k: v for k, v in e.items() if k != "at"}, "t": round(t0 + e["at"], 3)})
        if i and b.get("hook") and b.get("hook_sfx") is not False and b.get("mus") not in ("drop", "stop") and not any(m[0] == "drop" for m in b.get("mus_extra") or []):
            th = t0 + b.get("hook_at", 0)
            own = [t0 + _sfx_at(b, e) for e in b.get("sfx", [])]
            if mint:                                                # 지폐 판: 훅은 낮은 울림만 (숫자 도장이 같은 순간에 있으면 생략)
                own += [x["t"] for x in _mint_item_sfx(b) if x["type"] == "m_stamp"]
                if not any(abs(x - th) < 0.4 for x in own):
                    s.append({"t": round(th + 0.03, 3), "type": "m_sub", "gain": 0.42})
            elif style != "cine" or not any(abs(x - th) < 0.35 for x in own):    # 실사 다큐: 그 순간 이미 소리(망치·쾅)가 있으면 겹치지 않게
                s.append({"t": round(th + 0.03, 3), "type": "thud", "gain": 0.32 if style == "cine" else 0.55})
        for e in b.get("sfx", []):
            s.append({**{k: v for k, v in e.items() if k not in ("at", "cue", "base")}, "t": round(t0 + _sfx_at(b, e), 3)})
        if b.get("autosfx", True):
            s += _mint_item_sfx(b) if mint else _item_sfx(b)
    if style == "cine":
        s = [e2 for e2 in (_cine_sfx(e) for e in s) if e2]
    s.sort(key=lambda e: e["t"])
    out = []
    for e in s:                                                   # 같은 소리가 0.07초 안에 겹치면 하나만 (뭉개짐 방지)
        if any(o["type"] == e["type"] and e["t"] - o["t"] < _SFX_DUP.get(e["type"], 0.07) for o in out[-6:]):
            continue
        out.append(e)
    return out



_DOC = re.compile(r"(paper|page|doc|photo|prt|still|cine|shot)")


def _when(at: dict, v) -> float:
    return float(v) if isinstance(v, (int, float)) else 0.0 if v is None else float(at.get(v, 0.0))


def _swap(x: dict, y: dict) -> bool:
    """x 가 지워지는 자리에 y(같은 종류의 문서·사진)가 뜨는가 — 둘의 상자가 크게 겹침"""
    tx, ty = str(x.get("type")), str(y.get("type"))
    if not (tx == ty or (_DOC.search(tx) and _DOC.search(ty))) or not _DOC.search(tx):
        return False
    wx, wy = max(x.get("w") or 600, y.get("w") or 600), max(x.get("h") or 400, y.get("h") or 400)
    return abs((x.get("x") or 0) - (y.get("x") or 0)) < 0.5 * wx and abs((x.get("y") or 0) - (y.get("y") or 0)) < 0.5 * wy


_NOCUE = {"s", "type", "img", "clip", "src", "group", "out", "in", "outIn", "fly", "hand", "judge", "choose", "kind", "font", "c", "col", "color"}


def _ghost(x: dict, at_a: dict, dur_a: float, out_t: float) -> dict:
    """앞 비트의 그림 x 를 다음 비트로 그대로 이어 그린 복사본 (나이·cue 시각을 숫자로 바꿔 끊김 없이), out_t 에 겹쳐 사라짐"""
    sa = _when(at_a, x.get("t")) + (x.get("dt") or 0)
    g = {k: v for k, v in x.items() if k not in ("dt", "cont", "xcut", "odt", "odur", "out", "outIn")}
    if g.get("cut") is True:
        g.pop("cut")
    g["t"] = round(sa - dur_a, 3)
    for k, v in x.items():
        if k == "t2":
            g[k] = round(_when(at_a, v) - dur_a, 3)
        elif k not in _NOCUE and k != "t" and isinstance(v, str) and v in at_a:
            g[k] = round(at_a[v] - sa, 3)                      # 조각 안의 cue 는 그림 나이 기준 초
    g.update(out=round(out_t, 3), odt=0, odur=0.35, outIn="fade", xfade=True)
    return g


def _mark_cut(it: dict) -> None:
    """엔진 표시 '끝까지 두었다가 바로 넘김' — 조각이 'cut' 을 자기 cue 이름으로 쓰면(nxg5_rank 등) 그 값을 지우지 않고 xcut 에."""
    if "cut" in it and it["cut"] is not True and it["cut"] is not False:
        it["xcut"] = True
    else:
        it["cut"] = True


def _is_cut(it: dict) -> bool:
    return it.get("cut") is True or it.get("xcut") is True


def _auto_depth(out: list, images: dict) -> dict:
    """gr_depth 조각의 auto(카메라 이름) → 겹(depth.layers) + cam·focus 키프레임 (2026-12-19 진짜 자료 도구).
    auto = "push" | {"move": "push", "s": 0.8} | True(=push). 길이 = 조각이 나온 때부터 그 그림판(gs)이 끝날 때까지.
    손으로 준 layers·cam·focus 가 있으면 그대로 둠. 반환: 앞 겹 그림 {key: png} (data["images"] 에 더함)."""
    from . import depth
    ge = {}
    for b in out:
        ge[b["gs"]] = max(ge.get(b["gs"], 0.0), b["t1"])
    masks = {}
    for b in out:
        for it in b["vis"].get("items") or []:
            if it.get("type") != "gr_depth" or not it.get("auto") or it.get("cont"):
                continue
            a = it["auto"]
            kind, s = (a.get("move", "push"), a.get("s", 1.0)) if isinstance(a, dict) else ("push" if a is True else a, 1.0)
            src = images.get(it.get("img"))
            meta = depth.info(Path(src).name) if src else None
            if meta and meta.get("ok"):
                masks[meta["key"]] = meta["png"]
            it.setdefault("layers", depth.layers(meta))
            start = b["t0"] + _at(b, it.get("t")) + (it.get("dt") or 0)
            mv = depth.move(kind, meta, round(ge[b["gs"]] - start, 2), s)
            for k, v in mv.items():
                it.setdefault(k, v)
            it.setdefault("blurMax", 6 if kind == "rack" else 3)
            it.pop("auto")
    return masks


CAMERA = {"push": "다가가기(긴장)", "pull": "당기기(충격: 확대에서 빠르게 물러남)", "pan": "따라가기(이동: 왼→오)",
          "tilt": "훑어 내리기(위→아래)", "away": "멀어지기(고립: 천천히 물러남)", "still": "멈춤(숨 쉬는 곳)"}
_CAM_ALIAS = {"follow": "pan"}


def _camera(out: list, ep: dict) -> None:
    """비트의 camera = 이름 있는 카메라 움직임 → 그 그림판(gs) 끝까지 이어지는 cam 키프레임 (2026-12-19 진짜 자료 도구).
    camera = "push" | ("push", x, y[, z]) | {"move": "push", "at": [x, y], "z": 1.2, "t": cue|초}.  x·y = 패널 좌표(기본 패널 가운데).
    이름을 주면 그 그림판의 느린 흐름(drift)은 거의 끔 (두 움직임이 싸우지 않게). 이름 목록 CAMERA."""
    wide = (ep.get("size") or [1080, 1920])[0] > (ep.get("size") or [1080, 1920])[1]
    cx, cy = (ep["size"][0] / 2, 440) if wide else (540, 910)
    ge = {}
    for b in out:
        ge[b["gs"]] = max(ge.get(b["gs"], 0.0), b["t1"])
    calm = set()
    for b in out:
        c = b.pop("camera", None) or b["vis"].pop("camera", None)
        if not c and not b.get("cam") and b["gs"] == b["t0"] and any(it.get("type") == "gr_set" and not it.get("cont") for it in b["vis"].get("items") or []):
            c = {"move": "push", "z": 1.07}                            # 세트 장면은 카메라 이름이 없어도 천천히 다가감 (그린 방은 스스로 거의 안 움직임)
        if not c:
            continue
        if isinstance(c, str):
            c = {"move": c}
        elif isinstance(c, (list, tuple)):
            c = {"move": c[0], **({"at": [c[1], c[2]]} if len(c) > 2 else {}), **({"z": c[3]} if len(c) > 3 else {})}
        kind = _CAM_ALIAS.get(c["move"], c["move"])
        assert kind in CAMERA, f"카메라 이름 '{c['move']}' 없음 (있는 것: {', '.join(CAMERA)})"
        x, y = c.get("at") or (cx, cy)
        t0 = _at(b, c.get("t"))
        d = max(1.0, ge[b["gs"]] - b["t0"] - t0)
        z = c.get("z")
        if kind == "push":
            ks = [(t0, x, y, z or 1.14, d)]
        elif kind == "pull":
            ks = [(t0, x, y, z or 1.35, 0.01), (t0 + 0.05, cx, cy, 1.0, min(1.1, d * 0.5))]
        elif kind == "pan":
            w = 220 if wide else 160
            ks = [(t0, x - w, y, z or 1.14, 0.01), (t0 + 0.05, x + w, y, z or 1.14, d)]
        elif kind == "tilt":
            ks = [(t0, x, y - 170, z or 1.16, 0.01), (t0 + 0.05, x, y + 170, z or 1.16, d)]
        elif kind == "away":
            ks = [(t0, x, y, z or 1.24, 0.01), (t0 + 0.05, cx, cy, 1.0, d)]
        else:                                                      # still
            ks = []
        b["cam"] = [{"t": round(k[0], 3), "x": round(k[1], 1), "y": round(k[2], 1), "z": k[3], "d": round(k[4], 3)} for k in ks] + list(b.get("cam") or [])
        calm.add(b["gs"])
    for b in out:                                                  # 같은 그림판 전체에서 흐름을 같이 꺼야 비트 경계에서 튀지 않음
        if b["gs"] in calm and b["vis"].get("drift") is None:
            b["vis"]["drift"] = 0.004


def _continuity(out: list) -> None:
    """같은 그림판(group)을 이어 쓰는 비트에서, 앞 비트가 끝 0.32초 전에 지운 그림을 다음 비트가 같은 자리에 다시 띄우면
    0.3초 동안 그림이 사라졌다 다시 뜸(2026-11-11 화면 평가: 엔비디아 7:57·10:44·11:11). → 앞 그림은 비트 끝까지 두고(cut),
    다음 비트의 같은 그림은 나타나는 효과 없이 처음부터 다 보이게(cont).
    같은 자리에서 문서·사진을 바꿀 때도 앞 것이 먼저 지워지고 뒤 것이 늦게 떠 0.3~0.5초 빈 판이 생김(앤트로픽 10:20·16:26·16:39·17:35).
    → 앞 문서를 뒤 문서 아래에 남겨 두었다가, 뒤 문서가 거의 다 떴을 때 겹쳐 사라지게(비트 사이는 복사본 ghost, 비트 안은 odt 늘림)."""
    def key(it):                                                  # 같은 그림인지: 종류 + 담긴 내용(사진·영상·글·문서 제목·본문)
        return (it.get("type"), it.get("img"), it.get("clip"), it.get("s") if isinstance(it.get("s"), str) else None,
                repr(it.get("title")), repr(it.get("body")), repr(it.get("src")), repr(it.get("lines")), repr(it.get("page")))
    for b in out:                                                 # 원본 에피소드 항목은 그대로 두고 이 빌드의 복사본만 고침
        if "items" in b["vis"]:
            b["vis"]["items"] = [dict(it) for it in b["vis"]["items"]]
    for i, b in enumerate(out):                                   # 비트 안·같은 그림판에서 카메라를 0.3초 안에 옮기면 화면 전체가 튐 → 0.45초 이상
        g = b["vis"].get("group")
        same = i > 0 and bool(g) and out[i - 1]["vis"].get("group") == g
        for k in b.get("cam") or []:
            if k.get("d") is not None and k["d"] < 0.3 and (k["t"] > 0.1 or same):
                k["d"] = 0.45
    for b in out:                                                 # 비트 안: out 으로 지워지는 문서 자리에 곧 다른 문서가 뜸
        at, items = b["vis"].get("at") or {}, b["vis"].get("items", [])
        for it in items:
            o = it.get("out")
            if o is None or o == "end" or it.get("fly") or it.get("outIn"):
                continue
            to = _when(at, o) + (it.get("odt") or 0)
            for jt in items:
                if jt is it or not _swap(it, jt):
                    continue
                sj = _when(at, jt.get("t")) + (jt.get("dt") or 0)
                if to - 0.1 <= sj <= to + 0.8:
                    it["odt"] = round((it.get("odt") or 0) + (sj - to) + 0.6 * (jt.get("fin") or 0.6), 3)
                    it["odur"], it["outIn"] = 0.35, "fade"
                    break
    for i in range(1, len(out)):
        a, b = out[i - 1], out[i]
        g = b["vis"].get("group")
        same = bool(g) and a["vis"].get("group") == g
        cut = b["vis"].get("trans") == "cut"
        hard = cut and not same and bool(b["vis"].get("hardcut"))    # 샷 시간표의 진짜 컷: 디졸브로 바꾸지 않고, 앞 그림도 끝까지 그대로
        if not (same or cut):                                     # 사이에 전환(디졸브·밀기·암전)이 있으면 그 전환이 앞 그림을 덮음
            continue
        if same:                                                  # 같은 그림판인데 판 설정이 빠진 비트: 바탕(칠판→검정)·카메라 다가가기(drift 0 → 기본 2.5%)가
            for kk in ("bg", "drift", "dark"):                    # 한 프레임에 바뀌어 화면 전체가 튐(오픈AI 5:21) → 앞 비트 것을 이어받음
                if b["vis"].get(kk) is None and a["vis"].get(kk) is not None:
                    b["vis"][kk] = a["vis"][kk]
        # 같은 그림판(group)은 앞 비트 그림을 뒤 비트에서도 함께 그림(paper_kinds.js V.items, gs) → out 없는 그림은 그대로 남음.
        # 그림판이 다른데 'cut'(즉시) 전환이면 앞 비트에서 지우는 시각이 없는(out 없음) 그림이 끝 프레임까지 있다가 한 프레임에 사라짐
        # (2026-11-12 오픈AI 화면 평가 6:41·8:36·10:39·15:26·21:41 '부분 컷') → 이어받지 않으면 0.3초 서서히 지움
        at_a, at_b = a["vis"].get("at") or {}, b["vis"].get("at") or {}
        items_b = b["vis"].get("items", [])
        nxt = [it for it in items_b if isinstance(it.get("t", 0), (int, float, type(None))) and (it.get("t") or 0) <= 0.2
               and (it.get("dt") or 0) <= 0.05]
        dur_a = a["t1"] - a["t0"]
        ghosts, linked, faded = [], False, []
        for it in a["vis"].get("items", []):
            loose = cut and not same and it.get("out") is None    # 그림판이 다른 'cut' 에서만 out 없는 그림도 다룸
            if not (it.get("out") == "end" or loose) or it.get("xfade"):
                continue
            hit = next((jt for jt in nxt if key(jt) == key(it) and abs((jt.get("x") or 0) - (it.get("x") or 0)) < 6
                        and abs((jt.get("y") or 0) - (it.get("y") or 0)) < 6), None)
            if hit is not None:
                it["out"] = "end"
                _mark_cut(it)
                hit["cont"] = True
                linked = True
                continue
            if _is_cut(it):
                linked = True
                continue
            if hard:
                continue
            sw = None
            for jt in items_b:                                    # 다음 비트 첫 1.2초 안에 같은 자리에 다른 문서가 뜸 → 겹쳐 바꾸기
                if jt.get("cont") or jt.get("xfade") or not _swap(it, jt):
                    continue
                sj = _when(at_b, jt.get("t")) + (jt.get("dt") or 0)
                if sj <= 1.2:
                    sw = (jt, sj)
                    break
            if sw:
                it["out"] = "end"
                _mark_cut(it)
                ghosts.append((sw[0], _ghost(it, at_a, dur_a, sw[1] + 0.6 * (sw[0].get("fin") or 0.6))))
                linked = True
            elif it.get("out") is None:
                it["out"] = "end"                                 # 이어받지 않는 그림: 끝 0.32초 전부터 0.3초 동안 옅어짐
                faded.append(it)
        for jt, gh in ghosts:
            items_b.insert(next(k for k, z in enumerate(items_b) if z is jt), gh)
        if cut and not same and not hard:                         # 그림판이 다른 'cut' 은 늘 0.5초 디졸브로: 카메라 드리프트가 그림판마다 새로 시작하고
            b["vis"]["trans"] = "dissolve"                        # 이어받는 그림도 자리·크기가 조금씩 달라 한 프레임에 튐(오픈AI 10:41·15:27·25:27 확인)
            for it in faded:                                      # 디졸브가 앞 그림을 덮으니 먼저 지우지 않음 (지우면 경계에 빈 판)
                it.pop("out", None)
            for it in a["vis"].get("items", []):                  # 디졸브의 '앞 화면'은 경계 뒤 시각으로 그려짐 → 경계에서 끊는(cut) 그림이 빠져 한 프레임 튐
                if _is_cut(it):                                   # → 표시를 풀고 지우지 않음 (뒤 비트의 같은 그림은 cont 로 처음부터 다 보임)
                    it.pop("xcut", None)
                    if it.get("cut") is True:
                        it.pop("cut")
                    if it.get("out") == "end":
                        it.pop("out")
    for i in range(1, len(out)):                                  # 디졸브·밀기로 들어오는 비트 첫 순간의 화면 가득한 실사: 전환이 이미 섞어 주므로
        a, b = out[i - 1], out[i]                                 # 실사까지 검은색에서 떠오르면 두 겹으로 어두워짐(오픈AI 8:37 확인) → 바로 보이게
        g = b["vis"].get("group")
        if (g and a["vis"].get("group") == g) or b["vis"].get("trans", "slide") not in ("dissolve", "slide", None):
            continue
        for it in b["vis"].get("items", []):
            if it.get("type") == "nx_cine" and (it.get("w") or 0) >= 1600 and (it.get("t") in (0, 0.0, None)) and not it.get("dt") \
                    and it.get("fin") is None:
                it["fin"] = 0.06


def _mint_trans(beats: list[dict]) -> None:
    """지폐 판: 'dissolve' 로 둔 장면 전환을 장면 성격에 맞게 여러 가지로 (2026-11-13 사용자 "이펙트·효과가 너무 적다" — 64번이 다 디졸브였음).
    편지·서류로 시작 = page(장부 넘김) · 첫 화면에 큰 숫자 = press(판 누름) · 화면 가득 판화 = dissolve · 나머지 = slide·counter(지폐 세기)·dissolve 돌려 씀.
    같은 전환 두 번 연속 금지. rosette(검게)·cut 은 그대로."""
    prev, cyc = None, 0
    DARK = {"vault", "board", "photo", "color", "poster", "felt", "desk", "ledger"}
    for i, b in enumerate(beats):
        v = b["vis"]
        if i and (b.get("hold") or v.get("resume") or (v.get("group") and beats[i - 1]["vis"].get("group") == v["group"])):
            continue
        tr = v.get("trans", "dissolve")
        if i == 0 or tr != "dissolve" or v.get("trans_fixed"):
            prev = tr
            continue
        cur_set, prev_set = v.get("set") or "face", beats[i - 1]["vis"].get("set") or "face"
        if cur_set != prev_set:                                       # 장면 종류가 바뀜 (2026-11-14 '장면 종류 13가지'): 바뀌는 성격에 맞는 전환
            tr = {"vault": "ink", "board": "ink", "photo": "resolve", "color": "resolve", "loupe": "iris", "backlit": "glow"}.get(cur_set)
            if tr is None:
                tr = "lift" if prev_set in DARK and cur_set not in DARK else ("drop" if cur_set in ("desk", "ledger", "felt", "lighttable") else None)
            if tr is None or tr == prev:
                tr = next(w for w in ["slide", "counter", "dissolve", "press"] if w != prev)
            v["trans"] = tr
            prev = tr
            continue
        items = [it for it in v.get("items") or [] if it.get("type") not in ("nx_space", "shade")]
        early = [it for it in items if not isinstance(it.get("t"), str) and float(it.get("t") or 0) <= 0.35]
        if any(it.get("type") == "nxh1_doc" for it in early):
            want = ["page", "dissolve"]
        elif any(it.get("type") == "nxana_num" for it in early) or b.get("hook"):
            want = ["press", "counter"]
        elif any(it.get("type") == "nx_cine" and (it.get("w") or 0) >= 1800 for it in early):
            want = ["dissolve", "slide"]
        else:
            order = ["slide", "counter", "dissolve"]
            want = order[cyc % 3:] + order[:cyc % 3]
            cyc += 1
        tr = next((w for w in want if w != prev), want[0])
        v["trans"] = tr
        prev = tr


def _punch(b: dict) -> list[dict]:
    """지폐 판: 큰 숫자(nxana_num 90px+)가 찍히는 순간의 '펀치' 목록 (비트 시작 기준 초)."""
    return [{"t": round(_at(b, it.get("t")) + it.get("dt", 0) + 0.06, 3), "x": it.get("x", 960), "y": it.get("y", 440),
             "a": 1.0 if (it.get("size") or 0) >= 110 else 0.7}
            for it in b["vis"].get("items") or [] if it.get("type") == "nxana_num" and (it.get("size") or 0) >= 90 and not it.get("cont")]


# ---------------------------------------------------------------- 샷 시간표 (2026-12-19 엔진 피드백: 단위가 '문장' — 문장 하나 = 그림 하나 = 넘김)
_VIS_KEEP = ("kind", "bg", "dark", "drift", "set", "theme", "plate", "film", "glow", "atmos")   # 새 컷이 따로 정하지 않으면 이어받는 판 설정 (같은 세계, 다른 화각)
_SPAN_TAGS = ("me", "peak", "react", "k", "ask", "autosfx", "hook_sfx", "loop", "pay")                                     # 문장 전체에 걸친 표시 → 그 문장의 컷마다
_NOT_PIC = ("items", "at", "trans", "hardcut", "resume", "cam", "camera", "portal")                                 # 붙들기·돌아오기 때 이어받지 않는 것 (새 조각·cue·전환)


def _inherit(vis: dict, pv: dict) -> dict:
    """같은 그림을 이어 감(붙들기 hold · 돌아오기 resume): 앞 그림의 판 설정을 모두 받고, 이 비트가 적은 것만 덮어씀."""
    return {**{k: v for k, v in pv.items() if k not in _NOT_PIC}, **vis}


def _rebase(b: dict, d: float, look: str | None) -> None:
    """그림 넘김 시점(pic): 비트 시작이 d 초 옮겨짐. 규칙 — cue 이름(낱말)에 묶인 것은 말을 따라가고(새 시작 기준으로 다시 셈),
    숫자로 준 것(조각 t·카메라·흔들림·효과음 at)은 '그림 시작 기준'이라 그대로. 녹음(tape)·말 구간은 소리라 절대 시각 그대로."""
    v = b["vis"]
    v["at"] = {n: round(a - d, 3) for n, a in (v.get("at") or {}).items()}
    q = b.pop("_q", None) or {}
    for key in ("cam", "shakes"):
        fl = q.get(key) or []
        b[key] = [{**c, "t": round(c["t"] - d, 3)} if k < len(fl) and fl[k] else c for k, c in enumerate(b.get(key) or [])]
    if q.get("hook"):
        b["hook_at"] = round(max(0.0, b.get("hook_at", 0) - d), 3)
    if b.get("quip") and q.get("quip"):
        b["quip"] = {**b["quip"], "t": round(b["quip"]["t"] - d, 3)}
    if b.get("say_span"):
        b["say_span"] = [round(x - d, 3) for x in b["say_span"]]
    if b.get("tape"):
        b["tape"] = {**b["tape"], "at": round(float(b["tape"].get("at", 0.4)) - d, 3)}
    if look == "mint":
        b["punch"] = _punch(b)


def _split_beat(b: dict, shots: list, look: str | None) -> list[dict]:
    """한 문장(비트)을 낱말에 맞춘 컷들로 나눔 (몰아치기). shots = [{at: cue|초, dt, items, trans(기본 'cut' = 진짜 컷), group, resume, cam, …}].
    첫 컷 = 비트 자신의 그림(vis·카메라·효과음·음악·녹음·장소 소리는 모두 여기), 뒤 컷은 저마다 새 그림.
    흔들림·훅·한마디·말 구간은 그 시각이 든 컷으로 옮김."""
    dur = b["t1"] - b["t0"]
    at0 = b["vis"].get("at") or {}
    segs = [(0.0, None)]
    for s in sorted(shots, key=lambda s: _when(at0, s.get("at")) + (s.get("dt") or 0)):
        o = max(_when(at0, s.get("at")) + (s.get("dt") or 0), segs[-1][0] + 0.5)      # 컷 하나는 0.5초 이상
        if o > dur - 0.5 + 1e-6:
            print(f"  ! 컷을 뺌 (문장 끝 0.5초 안이거나 앞 컷과 너무 가까움): '{b['cap'][:20]}' 컷 '{s.get('at')}'")
            continue
        segs.append((round(o, 3), s))
    ends = [o for o, _ in segs[1:]] + [dur]
    seg_of = lambda x: sum(1 for o, _ in segs[1:] if x >= o - 1e-6)                   # noqa: E731  비트 시작 기준 x 초가 든 컷
    subs = []
    for j, (o, s) in enumerate(segs):
        if j == 0:
            sb = dict(b, vis=dict(b["vis"]), shakes=[], punch=[p for p in b.get("punch") or [] if seg_of(p["t"]) == 0])
        else:
            vis = {k: v for k, v in s.items() if k not in ("at", "dt", "cam")}
            vis.setdefault("trans", "cut")
            if vis["trans"] == "cut":
                vis["hardcut"] = True                                 # 진짜 컷 — 엔진이 0.5초 디졸브로 바꾸지 않음 (_continuity)
            if vis.get("resume") is True:                            # 돌아오기 = 이 문장 첫 그림으로
                subs[0]["vis"].setdefault("group", f"_pic{b['of']}")
                vis["resume"] = subs[0]["vis"]["group"]
            if not vis.get("resume"):
                vis = {**{k: b["vis"][k] for k in _VIS_KEEP if k in b["vis"]}, **vis}
            vis["at"] = {n: round(a - o, 3) for n, a in at0.items()}
            sb = {"cap": b["cap"], "say": "", "vis": vis, "hook": False, "hook_at": 0.0, "shakes": [],
                  "cam": [{"t": round(_when(vis["at"], c[0]), 3), "x": c[1], "y": c[2], "z": c[3], **({"d": c[4]} if len(c) > 4 else {})}
                          for c in s.get("cam") or []],
                  **{k: b[k] for k in _SPAN_TAGS if k in b}}
            sb["punch"] = _punch(sb) if look == "mint" else []
        sb.update(t0=round(b["t0"] + o, 3), t1=round(b["t0"] + ends[j], 3), of=b["of"])
        subs.append(sb)
    for x in b.get("shakes") or []:
        j = seg_of(x["t"])
        subs[j]["shakes"].append({**x, "t": round(x["t"] - segs[j][0], 3)})
    if b.get("hook"):
        j = seg_of(b.get("hook_at") or 0)
        for k, sb in enumerate(subs):
            sb["hook"] = k == j
            sb["hook_at"] = round((b.get("hook_at") or 0) - segs[j][0], 3) if k == j else 0.0
    if b.get("quip"):
        j = seg_of(b["quip"]["t"])
        subs[0].pop("quip", None)
        subs[j]["quip"] = {**b["quip"], "t": round(b["quip"]["t"] - segs[j][0], 3)}
    sp = b.get("say_span")
    if sp:
        for j, sb in enumerate(subs):
            a, c = max(sp[0], segs[j][0]), min(sp[1], ends[j])
            sb["say_span"] = [round(a - segs[j][0], 3), round(c - segs[j][0], 3)] if c > a else None
    return subs


CAP_BLINK = 0.15                                                         # 자막이 내려간 뒤 이보다 빨리 다음 자막이 오면 내리지 않음 (깜빡임 막기, 사이에 그림 넘김이 있으면 내림)
CAP_REST, CAP_OUT = 2.5, 0.9                                             # 다음 말까지 2.5초 넘게 비면, 말 끝 0.9초 뒤에 자막을 내림 (샷 시간표를 쓰는 편만)


def shotline(beats: list[dict], look: str | None = None, cap_out: float | None = None) -> list[dict]:
    """샷 시간표 (2026-12-19): 문장(목소리·자막)과 그림(샷)을 떼어 놓음. 대본 비트에 다음을 달면 됨 —
    · shots=[{"at": cue|초, "items": [...], "trans": "cut"(기본, 진짜 컷)|…, "group", "resume", "cam", "dt"}…]: 한 문장 안에서 낱말에 맞춰 컷 (몰아치기)
    · pic=초|cue: 그림 넘김을 말 시작보다 늦게(+초·cue 낱말: 소리가 먼저 다음 장면으로 = J 컷) 또는 일찍(−초: 그림이 먼저 = L 컷)
    · hold=True: 앞 그림을 그대로 이어 받음 (판 설정·조각·카메라·흐름이 이어지고 새 조각만 더함) — 문장 세 개에 한 장면 (붙들기)
    · vis·shot 의 resume="그림판"(또는 True = 이 문장 첫 그림): 삽입 컷 뒤 앞 그림판으로 돌아옴 (그 사이 시간이 흐른 채로, 카메라·조각 이어짐)
    자막은 문장 시간표 그대로 두고 그림 비트에 다시 나눔 — 컷을 넘어 이어지는 쪽은 음수 시각(다시 튀어나오지 않음)에 표시 1(검사기·SRT 가 두 번 세지 않음).
    cap_out=초 (에피소드 bar "4.1" 만, 2026-12-28 housing): 문장이 끝나고 그만큼 뒤, 또는 그 뒤 첫 그림 넘김 가운데 이른 쪽에서 자막을 내림 — 문장 중간 컷은 그대로 이어 둠."""
    out = [dict(b, vis=dict(b["vis"]), of=i, **({"shots": [dict(s) for s in b["shots"]]} if b.get("shots") else {}))
           for i, b in enumerate(beats)]
    track, said = [], []                                          # 자막 전체 시간표 [절대 시작, 글, 절대 낱말 시각, 문장 번호] · 문장마다 말이 끝나는 절대 시각
    for i, b in enumerate(out):
        said += [(round(b["t0"] + e, 3), i) for e in b.pop("_ends", None) or []]
        tts = b.get("capT") or [None] * len(b["caps"])
        for c, tt in zip(b["caps"], tts):
            track.append((round(b["t0"] + (c[0] or 0), 3), c[1], [round(b["t0"] + x, 3) for x in tt] if tt else None, i))
        if b.get("say_span") and cap_out is None:                 # 말이 끝나고 CAP_REST 초 넘게 조용하면(숨 쉬는 곳·끝 여운) 자막도 내림 — 빈 쪽(글 없음)이 앞 쪽을 끝냄
            end = b["t0"] + b["say_span"][1]
            nxt = next((x["t0"] + x["say_span"][0] for x in out[i + 1:] if x.get("say_span")), out[-1]["t1"])
            if nxt - end > CAP_REST:
                track.append((round(end + CAP_OUT, 3), "", None, i))
    for i, b in enumerate(out):                                   # 컷으로 나누는 비트의 장소 소리: 길이를 미리 적어 둠 (원래대로 그림판 끝까지)
        if b.get("amb") and b.get("shots"):
            a, how = _amb(b["amb"])
            a = list(a)
            if len(a) < 3:
                g, j = b["vis"].get("group"), i
                if g and not (i and out[i - 1]["vis"].get("group") == g):
                    while j + 1 < len(out) and out[j + 1]["vis"].get("group") == g:
                        j += 1
                a = a[:2] + [round(out[j]["t1"] - b["t0"], 3)]
            b["amb"] = (*a, how) if how else tuple(a)
    nat = [True] * len(out)                                       # 문장 시작 = 그림 시작 (자막을 옮기지 않는 경계)
    for i in range(1, len(out)):                                  # 그림 넘김 시점
        b = out[i]
        if b.get("pic") in (None, 0) or b.get("hold"):
            continue
        a = out[i - 1]
        p = _when(b["vis"].get("at") or {}, b["pic"]) + (b.get("pic_dt") or 0)
        t0 = round(min(max(b["t0"] + p, a["t0"] + 0.6), b["t1"] - 0.6), 3)
        if abs(t0 - b["t0"]) > 1e-6:
            _rebase(b, t0 - b["t0"], look)
            b["pic_d"] = round(t0 - b["t0"], 3)
            b["t0"] = a["t1"] = t0
            nat[i] = False
    for b in out:
        b.pop("_q", None)
    res = []
    for i, b in enumerate(out):
        shots = b.pop("shots", None)
        subs = _split_beat(b, shots, look) if shots else [b]
        res += [dict(sb, _nat=nat[i] and j == 0) for j, sb in enumerate(subs)]
    for r, sb in enumerate(res):                                  # 붙들기 · 돌아오기: 앞 그림을 이어받음
        if sb.get("hold") and r:
            pv = res[r - 1]["vis"]
            if not pv.get("group"):
                pv["group"] = f"_hold{r - 1}"
            sb["vis"] = dict(_inherit(sb["vis"], pv), group=pv["group"])
        g = sb["vis"].get("resume")
        if g:
            pv = next((x["vis"] for x in reversed(res[:r]) if x["vis"].get("group") == g), None)
            assert pv is not None, f"resume '{g}': 앞에 그런 그림판(group)이 없음 — '{sb['cap'][:20]}'"
            sb["vis"] = dict(_inherit(sb["vis"], pv), group=g)
    for sb in res[1:]:                                            # 진짜 컷 = 다 된 그림으로 넘어감: 컷 순간에 있는 조각은 나타나는 효과 없이
        v = sb["vis"]                                             # (늦게 cue 로 오는 조각은 평소처럼 등장)
        if v.get("hardcut") and not v.get("resume") and v.get("items"):
            at = v.get("at") or {}
            v["items"] = [dict(it, **({"in": "none"} if it.get("in") is None and _when(at, it.get("t")) + (it.get("dt") or 0) <= 0.05 else {}))
                          for it in v["items"]]
    first = {}                                                    # 문장마다 첫 그림 비트
    for r, sb in enumerate(res):
        first.setdefault(sb["of"], r)
    if cap_out is not None:                                       # 자막 내리기: 문장 끝 + cap_out 초, 그 사이 그림이 넘어가면 넘어가는 순간
        turn = [sb["t0"] for sb in res[1:] if not sb.get("hold")]
        for e, i in said:
            pg = max((x for x in track if x[0] <= e and x[1]), key=lambda x: x[0], default=None)
            if pg is None or any(w > e - 1e-6 for w in pg[2] or []):   # 다음 문장 앞머리가 같은 쪽에 있으면 그 쪽이 끝날 때까지 둠
                continue
            nxt = min((x[0] for x in track if x[0] > e - 1e-6 and x[1]), default=res[-1]["t1"])
            cut = next((t for t in turn if t >= e - 1e-6), 1e9)
            off = round(min(e + cap_out, cut), 3)
            if off < nxt - 1e-6 and (nxt - off > CAP_BLINK or cut < nxt):
                track.append((off, "", None, i))
    caps = [[] for _ in res]
    for t, s, tt, h in track:
        r0 = first[h]
        if res[r0]["_nat"] and t < res[r0]["t0"]:
            r = r0                                                # 원래대로 (낱말이 비트 시작보다 앞 — 음수 시각 그대로)
        else:
            r = max([k for k, sb in enumerate(res) if sb["t0"] <= t + 1e-6] or [0])
        caps[r].append((t, s, tt, False))
    for r, sb in enumerate(res):
        mine = sorted(caps[r], key=lambda x: x[0])
        if r and not sb["_nat"] and not (mine and mine[0][0] <= sb["t0"] + 0.05):
            prev = [x for x in track if x[0] < sb["t0"] - 1e-6]
            if prev and res[r - 1].get("caps"):                   # 컷 직전부터 떠 있던 쪽이 그대로 이어짐 (다시 튀어나오지 않음). 앞 그림에 자막이 없었으면(정적) 이을 것도 없음
                t, s, tt, _h = max(prev, key=lambda x: x[0])
                mine.insert(0, (t, s, tt, True))
        t0 = sb["t0"]
        sb["caps"] = [[round(t - t0, 3), s] + ([1] if carried else []) for t, s, tt, carried in mine]
        sb["capT"] = [[round(x - t0, 3) for x in tt] if tt else None for t, s, tt, carried in mine]
        sb["dur"] = round(sb["t1"] - t0, 3)
        sb.pop("_nat")
    return res


def srt_pages(data: dict) -> list[dict]:
    """자막 파일(SRT)용 쪽 목록 [{t0, t1, cap}]. 컷을 넘어 이어 붙인 쪽(표시 1)은 한 번만."""
    beats = data["beats"]
    if not any("of" in b for b in beats):                         # 샷 시간표를 안 쓴 편: 예전 그대로
        return [{"t0": b["t0"] + (c[0] or 0), "t1": (b["caps"][k + 1][0] + b["t0"]) if k + 1 < len(b["caps"]) else b["t1"], "cap": c[1]}
                for b in beats for k, c in enumerate(b["caps"])]
    pg = sorted((b["t0"] + (c[0] or 0), c[1]) for b in beats for c in b["caps"] if not (len(c) > 2 and c[2]))
    end = beats[-1]["t1"] if beats else 0.0
    return [{"t0": t, "t1": pg[k + 1][0] if k + 1 < len(pg) else end, "cap": s} for k, (t, s) in enumerate(pg) if s]   # 글 없는 쪽 = 자막을 내리는 자리


def build(ep: dict, take: dict | None = None) -> tuple[dict, list]:
    beats = ep["beats"]
    if ep.get("look") == "mint" and ep.get("auto_trans", True):
        _mint_trans(beats)
    limit = ep.get("page", PAGE)                                  # 자막 한 쪽 글자 수 (가로 롱폼은 더 길게)
    timing = timeline(beats, take, outro=ep.get("outro", 1.8), jcut=ep.get("jcut")) if take else None   # 끝 여운(초) — 쇼츠 길이 맞출 때 편마다
    t = 0.0
    out = []
    for i, b in enumerate(beats):
        b = {**b, "vis": dict(b["vis"])}
        dur = timing[i]["dur"] if timing else b["dur"]
        wt = timing[i]["wt"] if timing else None
        caps, capT = pages(b["cap"], wt, limit)
        if any(c[0] is None for c in caps):                     # 낱말 시각이 없으면 글자 수 비례로 쪽을 나눔
            lens = [len(c[1]) for c in caps]
            caps = [[round(0.05 + (dur - 0.5) * sum(lens[:k]) / sum(lens), 3), c[1]] for k, c in enumerate(caps)]
            capT = [None] * len(caps)
        b["vis"]["at"] = _cues(b, wt, dur)
        if ep.get("cue_tail"):                                   # 2026-12-08 볼커 편: 비트 마지막 낱말에 맞춘 조각이 1초도 못 머물던 곳 39곳
            tail = float(ep["cue_tail"])                         # → 비트 끝 tail 초 전까지는 나오게 당김 (말보다 조금 먼저 나옴)
            b["vis"]["at"] = {n: round(min(a, max(0.15, dur - tail)), 3) for n, a in b["vis"]["at"].items()}
        _check_cues(b["vis"].get("items"), b["vis"]["at"], f"비트 {i + 1} '{b['cap'][:16]}'")
        b.update(t0=round(t, 3), t1=round(t + dur, 3), caps=caps, capT=capT, hook_at=_at(b, b.get("hook_cue")))
        if timing and timing[i].get("sp"):
            b["say_span"] = timing[i]["sp"]
            if ep.get("bar"):                                        # 새 기준(4.1) 편만: 문장마다 말 끝에서 자막을 내림 (옛 편 결과는 그대로)
                b["_ends"] = timing[i]["se"]
        # 카메라 키프레임 · 흔들림 · 개미 한마디 → 초 단위로 (cue 이름이면 그 낱말을 말하는 순간)
        if b.get("pic"):
            b["cam_raw"] = list(b.get("cam") or [])
        b["cam"] = [{"t": round(_at(b, c[0]), 3), "x": c[1], "y": c[2], "z": c[3], **({"d": c[4]} if len(c) > 4 else {})}
                    for c in b.get("cam") or []]
        shakes = [s if isinstance(s, (list, tuple)) else (s, 1.0) for s in b.get("shake") or []]
        if b.get("hook") and (i or b.get("hook_cue")):                 # 실사 다큐는 훅이 잦으므로(25초마다) 흔들림을 절반으로
            shakes.append((b.get("hook_cue") or 0.0, ep.get("hook_shake", 0.32 if ep.get("style") == "cine" else 0.7)))   # 편마다 세기 (hook_shake)
        b["shakes"] = [{"t": round(_at(b, c), 3), "a": a} for c, a in shakes]
        if b.get("pic"):                                              # 그림 넘김 시점을 옮길 때: 낱말(cue)에 묶인 것만 말을 따라감 (shotline)
            b["_q"] = {"cam": [isinstance(c[0], str) for c in b.get("cam_raw") or []], "shakes": [isinstance(c, str) for c, _ in shakes],
                       "hook": isinstance(b.get("hook_cue"), str), "quip": bool(b.get("quip")) and isinstance(b["quip"][0], str)}
            b.pop("cam_raw", None)
        if ep.get("look") == "mint":                                  # 지폐 판: 큰 숫자가 찍히는 순간 화면이 그쪽으로 살짝 '펀치' (2026-11-13 "효과가 너무 적다")
            b["punch"] = _punch(b)
        for s in b.get("shots") or []:                               # 한 문장 안의 다음 컷들도 cue 오타 검사
            _check_cues(s.get("items"), b["vis"]["at"], f"비트 {i + 1} 컷 '{s.get('at')}'")
        if b.get("quip"):
            q = b["quip"]
            b["quip"] = {"t": round(_at(b, q[0]) + (q[2] if len(q) > 2 else 0), 3), "s": q[1]}
        for k in ("cue", "shake"):
            b.pop(k, None)
        t += dur
        out.append(b)
    levels = [[b["t0"], b["t1"], float(b["lvl"])] for b in out if b.get("lvl")]   # 음량 설계는 문장(비트) 시간표로: 컷으로 나누거나 그림 넘김을 옮겨도 그 비트 동안 그대로 (2026-12-24)
    if ep.get("bar") or any(b.get("shots") or b.get("pic") or b.get("hold") or b["vis"].get("resume") for b in out):   # 샷 시간표 (2026-12-19): 문장과 그림을 떼어 놓음
        out = shotline(out, ep.get("look"), cap_out=ep.get("cap_out", 0.3) if ep.get("bar") else None)
    for i, b in enumerate(out):
        p, g = (out[i - 1] if i else None), b["vis"].get("group")
        if p and g and p["vis"].get("group") == g:
            b["gs"] = p["gs"]
        elif b["vis"].get("resume"):                                  # 삽입 컷 뒤 돌아온 그림판: 그 판의 시작을 이어 씀 (조각·카메라·흐름 그대로)
            b["gs"] = next(x["gs"] for x in reversed(out[:i]) if x["vis"].get("group") == b["vis"]["resume"])
        else:
            b["gs"] = b["t0"]
    masks = _auto_depth(out, ep.get("images") or {})
    _camera(out, ep)
    _continuity(out)
    total = round(t, 2)
    hooks = [b["t0"] + b.get("hook_at", 0) for b in out if b.get("hook")]
    gap = ep.get("hook_gap", 21)                                   # 훅 사이 최대 간격 (쇼츠 21초, 롱폼은 에피소드가 정함)
    bad = [(round(a, 1), round(b2, 1)) for a, b2 in zip(hooks, hooks[1:] + [total]) if b2 - a > gap]
    if any(b.get("loop") for b in out):                            # 궁금증 고리를 단 편(대본법 1.5): 훅 간격 대신 '열린 고리 없는 구간 ≤ 2분'
        op, cl = {}, {}
        for b in out:
            if b.get("loop"):
                op.setdefault(b["loop"], b["t0"])
            if b.get("pay"):
                cl[b["pay"]] = max(cl.get(b["pay"], 0.0), b["t1"])
        z, cur, bad = max(30.0, total - 30.0), 30.0, []
        for s0, s1 in sorted((op[k], cl.get(k, total)) for k in op):
            if min(s0, z) - cur > ep.get("loop_gap", 120):
                bad.append((round(cur, 1), round(min(s0, z), 1)))
            cur = max(cur, s1)
        if z - cur > ep.get("loop_gap", 120):
            bad.append((round(cur, 1), round(z, 1)))
        gap = f"고리 {ep.get('loop_gap', 120)}"
    assert hooks and hooks[0] == 0 and not bad, f"훅 간격이 {gap}초를 넘음: {bad}"
    data = {"title": ep["title"], "beats": out, "total": total, "end": total, "images": {**ep.get("images", {}), **masks},
            "geo": ep.get("geo"), "style": ep.get("style", "collage"), "sfx": _sfx(out, ep.get("style"), ep.get("look")), "plan": _plan(out),
            "flags": ep.get("flags", []), **({"size": ep["size"]} if ep.get("size") else {}),
            "footage": ep.get("footage_meta", {}), "bgm": ep.get("bgm", True), "mascot": ep.get("mascot", True), "look": ep.get("look"),
            **({"mix": ep["mix"]} if ep.get("mix") else {}), **({"vary": True} if ep.get("music_vary") else {}),
            **({"score": ep["score"]} if ep.get("score") else {}),
            **({"levels": levels} if levels else {}),
            **({k: True for k in ("still", "glide") if ep.get(k)}),    # still = 글자 떨림 끔 (2026-12-28: 데이터로 안 넘어가고 있었음) · glide = 긴 카메라 한결같은 속도
            **({"master": m} if (m := ep.get("master") or ("linear" if ep.get("bar") else None)) else {})}
    clips = [{"t": 0.0, "path": take["path"]}] if take else []
    for b in out:                                                  # 실제 기록 소리(닉슨 테이프 등) = 목소리 트랙에 끼움 → 음악이 그 밑으로 비켜 주고 크기도 내레이션과 같게
        tp = b.get("tape")
        if tp and take:
            from ..media.vkmusic import tape_wav
            clips.append({"t": round(b["t0"] + float(tp.get("at", 0.4)), 3), "path": str(tape_wav(tp["kind"])), "gain": float(tp.get("gain", 0.9))})
    return data, clips


# ================================================================ 1편: 튤립 버블의 숨은 비밀
# 지도 투영 (메르카토르): 경도 LON0·위도 LAT0 이 패널 가운데(540, 910), 경도 1도 = KX px  (paper_tulip.js 도 같은 값을 받음)
PROJ = {"lon0": 9.0, "lat0": 50.0, "kx": 22.0}


def _merc(lon: float, lat: float, proj: dict = PROJ) -> tuple[float, float]:
    import math
    m = lambda d: math.log(math.tan(math.pi / 4 + math.radians(d) / 2))         # noqa: E731
    R = proj["kx"] * 180 / math.pi
    return (round(540 + (lon - proj["lon0"]) * proj["kx"], 1), round(910 - (m(lat) - m(proj["lat0"])) * R, 1))


def tulip() -> dict:
    """1637년 튤립 버블. 숫자·사실 근거 (설명란에도 적음):
    위키백과 Tulip mania — 숙련공 연봉 약 300길더, 셈페르 아우구스투스 최고 1만 길더, 바이스로이 = 평균 집값 5배 이상,
      '바람 장사(windhandel)' = 구근이 오가지 않은 계약 거래, 술집 '콜레지'에서 거래, 1637년 2월 붕괴,
      브뤼헐 2세 〈튤립 광풍 풍자〉(c.1640, 투기꾼을 원숭이로), 폿 〈플로라의 바보 마차〉(1637),
      매케이 책의 바이스로이 '물건 목록'(소 4·돼지 8·양 12·치즈 1,000폰트(494kg)·침대… = 2,500길더) — 원래 팸플릿은
      길더의 가치를 보여 주려는 예시였다는 반론(Krelage 1942·Garber 2000), '양파인 줄 알고 먹은 선원(감옥)' 일화,
      골드가: 재정 문제를 겪은 사람 6명 미만·경제 여파 매우 제한적, 하를럼시 5월 결정: 계약값의 3.5% 내면 계약 취소,
      모자이크 바이러스가 줄무늬·새끼 구근 감소
    위키백과 Dutch Golden Age — 17세기 유럽 최대 상선단, 황금기 1588~1672
    알크마르 경매 1637.2.5 약 9만 길더 (Encyclopaedia Romana·크리스티), 1928년 도로시 케일리(존 이니스 연구소)."""
    price, wage = 10_000, 300
    years = price // wage                                          # 33
    auction = 90_000
    ppl = auction // wage                                          # 300
    fee = 3.5
    goods = {"ox": 4, "pig": 8, "sheep": 12, "cheese_kg": 494, "total": 2_500}
    assert (years, ppl) == (33, 300) and round(goods["cheese_kg"], -1) == 490
    ams, nl = _merc(4.9, 52.37), _merc(5.4, 52.2)
    beats = [
        # ---- 훅 (0~10초): 결론 숫자 쾅 → 33년 치 도장 → "숨은 비밀 두 개"
        pbeat(4.2, f"1637년 네덜란드,| 튤립 뿌리 하나가 *숙련공 {years}년 치 연봉*이었습니다.",
              {"kind": "price", "price": price, "unit": "길더", "year": "1637년, 네덜란드", "eq1": "= 숙련공 연봉",
               "eq2": f"{years}년 치", "n": years, "note": f"숙련공 1년 ≈ {wage}길더"},
              hook=True, mus="hook", cue={"eq": "숙련공", "yrs": f"{years}년"}, shake=[(0.3, 1.0), ("yrs", 0.8)],
              cam=[("eq", 700, 1010, 1.07)], quip=("yrs", "헐…", 0.7),
              sfx=[{"at": 0.28, "type": "slap", "gain": 0.55}, {"cue": "eq", "type": "pop", "gain": 0.35},
                   {"cue": "yrs", "type": "stamp", "gain": 0.6}, {"cue": "yrs", "at": 0.2, "type": "roll", "dur": 0.75, "gain": 0.3}]),
        pbeat(4.6, "역사상 첫 번째 거품, 튤립 버블.| 그런데 이 이야기엔 *숨은 비밀이 두 개* 있습니다.",
              {"kind": "secrets", "head": "튤립 버블", "sub": "역사상 첫 번째 거품", "foot": "숨은 비밀 2가지"},
              hook=True, mus="setup", cue={"bub": "거품,", "env": "숨은"}, shake=[("env", 0.8)],
              sfx=[{"cue": "bub", "type": "pop", "gain": 0.25}, {"cue": "env", "type": "pop", "gain": 0.5},
                   {"cue": "env", "at": 0.1, "type": "slap", "gain": 0.45}, {"cue": "env", "at": 0.4, "type": "slap", "gain": 0.45}]),
        # ---- 배경: 무역 강국(지도) → 최고 품종 → 집값 5배
        pbeat(4.8, "당시 네덜란드는 유럽에서| 배가 가장 많은 *무역 강국*이었고,| 튤립은 부자들의 사치품이었죠.",
              {"kind": "map", "trans": "drop", "proj": PROJ, "ams": "암스테르담", "nl": "네덜란드", "sea": "북해",
               "lux": "부자들의 사치품"},
              cue={"nl": "네덜란드는", "ships": "배가", "lux": "튤립은"},
              cam=[("nl", nl[0], nl[1], 2.6, 1.0), ("lux", ams[0] + 30, ams[1] + 40, 3.4)],
              sfx=[{"cue": "nl", "type": "whoosh", "dur": 0.6, "gain": 0.25}, {"cue": "lux", "type": "slap", "gain": 0.4},
                   {"cue": "lux", "at": 0.35, "type": "kaching", "gain": 0.3}]),
        pbeat(3.2, "그중 최고는 붉은 불꽃무늬의 *셈페르 아우구스투스*.",
              {"kind": "specimen", "trans": "zoom", "caption": "Semper Augustus", "note": "불꽃무늬!", "note2": "그 시절 최고가 튤립"},
              hook=True, mus="build1", cue={"flame": "불꽃무늬의", "name": "셈페르"}, cam=[("flame", 540, 800, 1.06)],
              sfx=[{"at": 0.25, "type": "shutter", "gain": 0.5}, {"cue": "flame", "type": "scribble", "gain": 0.45}]),
        pbeat(4.2, "값은 무섭게 뛰어서| *평균 집값의 다섯 배*를 넘는 구근까지 나왔습니다.",
              {"kind": "scale", "head": "구근 1개 > 집 5채", "note": "바이스로이 구근: 평균 집값의 5배 이상", "bulb": "바이스로이"},
              cue={"houses": "평균", "five": "다섯"}, shake=[("five", 0.6)],
              sfx=[{"cue": "houses", "at": 0.16 * i, "type": "slap", "gain": 0.35} for i in range(5)]
              + [{"cue": "five", "at": 0.15, "type": "stamp", "gain": 0.5}]),
        # ---- 이상한 점: 구근은 땅속에, 오간 건 종이 → '바람 장사'
        pbeat(5.6, "이상한 건,| 그 겨울 구근은 전부 땅속에 있었다는 겁니다.",
              {"kind": "wind", "group": "wind", "phase": 0, "trans": "drop", "head": "그 겨울, 오간 것은?", "ground": "땅속에서 겨울잠",
               "bar": "술집에서", "paper": "계약서", "credit": "에겐베르거 〈1637년, 튤립 바람 장사〉"},
              cue={"ground": "땅속에"}, cam=[("ground", 540, 1040, 1.12)],
              sfx=[{"cue": "ground", "type": "poof", "gain": 0.4}]),
        pbeat(3.0, "술집에서 오간 건 *종이 계약서*뿐이었죠.",
              {"kind": "wind", "group": "wind", "phase": 1, "head": "그 겨울, 오간 것은?", "ground": "땅속에서 겨울잠",
               "bar": "술집에서", "paper": "계약서", "credit": "에겐베르거 〈1637년, 튤립 바람 장사〉"},
              cue={"bar": "술집에서", "paper": "종이"}, cam=[("bar", 540, 870, 1.0, 0.6)],
              sfx=[{"cue": "bar", "type": "shutter", "gain": 0.45}]
              + [{"cue": "paper", "at": 0.12 * i, "type": "slap", "gain": 0.35} for i in range(3)]),
        pbeat(3.0, "그래서 이 거래를 *바람 장사*라고 불렀습니다.",
              {"kind": "wagon", "big": "바람 장사", "sub": "windhandel", "credit": "헨드릭 폿 〈플로라의 바보 마차〉 1637"},
              hook=True, hook_cue="big", cue={"big": "바람"}, quip=("big", "종이만?!", 0.5),
              sfx=[{"at": 0.15, "type": "whoosh", "dur": 1.1, "gain": 0.4}, {"cue": "big", "type": "stamp", "gain": 0.45}]),
        # ---- 정점과 붕괴
        pbeat(4.2, "1637년 2월 5일 알크마르 경매에선| *하루 만에 9만 길더*가 오갔죠.",
              {"kind": "auction", "date": "1637. 2. 5 · 알크마르", "amount": auction, "unit": "길더", "stamp": "낙찰",
               "foot": f"= 숙련공 {ppl}명의 1년 연봉"},
              hook=True, hook_cue="hit", cue={"hit": "하루", "stamp": "오갔죠."}, shake=[("stamp", 0.6)],
              sfx=[{"cue": "hit", "type": "hit", "gain": 0.5}, {"cue": "hit", "at": 0.05, "type": "roll", "dur": 0.6, "gain": 0.3},
                   {"cue": "stamp", "type": "stamp", "gain": 0.55}]),
        pbeat(3.4, "그런데 바로 그달,| *사겠다는 사람이 갑자기 사라졌습니다*.",
              {"kind": "empty", "head": "그런데… 살 사람이 없다?"}, mus="stop", react="think", cue={"gone": "갑자기"},
              sfx=[{"cue": "gone", "at": 0.14 * i, "type": "poof", "gain": 0.35} for i in range(5)]
              + [{"cue": "gone", "at": 0.9, "type": "whoosh", "dur": 0.8, "gain": 0.2}]),
        pbeat(3.6, "값은 순식간에 곤두박질쳤고,| 역사상 첫 *거품 붕괴*로 남았습니다.",
              {"kind": "crash", "tag": "가격 흐름 (개념도)", "peak": "1637년 2월", "stamp": "붕괴"},
              hook=True, hook_cue="fall", cue={"fall": "곤두박질쳤고,", "stamp": "거품"}, shake=[("stamp", 0.9)],
              sfx=[{"cue": "fall", "type": "whoosh", "dur": 0.45, "gain": 0.35}, {"cue": "stamp", "type": "stamp", "gain": 0.6}]),
        pbeat(4.6, "몇 년 뒤 화가 얀 브뤼헐 2세는| 투기꾼들을 *원숭이*로 그려 비웃었죠.",
              {"kind": "monkeys", "trans": "drop", "label": "투기꾼 = 원숭이", "credit": "얀 브뤼헐 2세 〈튤립 광풍 풍자〉 1640년경"},
              mus="setup", react="happy", cue={"paint": "화가", "monkey": "원숭이로"}, quip=("monkey", "푸하하!", 0.4),
              sfx=[{"cue": "monkey", "type": "scribble", "gain": 0.45}]),
        # ---- 비밀 1: 가장 비싼 무늬는 병
        pbeat(3.4, "첫 번째 비밀.| 그 비싼 불꽃무늬는 사실 *병*이었습니다.",
              {"kind": "chapter", "dark": True, "trans": "tear", "kicker": "비밀 1", "head": "가장 비싼 꽃은",
               "head2": "사실 병든 꽃이었다", "word": "병든", "striped": True},
              hook=True, mus="drop", cue={"reveal": "사실", "sick": "병이었습니다."}, shake=[("sick", 0.7)],
              quip=("sick", "병이라고?!", 0.3), sfx=[{"cue": "reveal", "type": "chalk", "gain": 0.4}, {"cue": "sick", "type": "scribble", "gain": 0.4}]),
        pbeat(5.2, "진딧물이 옮긴 *바이러스*가| 꽃잎 색을 깨뜨린 거죠.| 바이러스 때문이라는 건 1928년에야 밝혀졌습니다.",
              {"kind": "virus", "l1": "진딧물", "l2": "바이러스", "l3": "줄무늬 = 병", "foot": "1928년에야 밝혀진 원인",
               "foot2": "도로시 케일리 · 영국 존 이니스 연구소"},
              cue={"virus": "바이러스가", "petal": "꽃잎", "year": "1928년에야"},
              sfx=[{"cue": "virus", "at": 0.1 * i, "type": "pop", "gain": 0.3} for i in range(3)]
              + [{"cue": "petal", "type": "scribble", "gain": 0.35}, {"cue": "year", "type": "stamp", "gain": 0.45}]),
        pbeat(4.4, "게다가 병든 구근은 새끼 구근을| 잘 못 만들어서 *귀할 수밖에 없었습니다*.",
              {"kind": "bulbs", "l1": "건강한 구근", "l2": "병든 구근", "chain": ["새끼가 적다", "귀하다", "비싸다"]},
              mus="setup", cue={"sick": "병든", "baby": "새끼", "rare": "귀할"},
              sfx=[{"at": 0.25 + 0.12 * i, "type": "pop", "gain": 0.3} for i in range(4)]
              + [{"cue": "baby", "at": 0.3, "type": "pop", "gain": 0.3}]
              + [{"cue": "rare", "at": 0.25 * i, "type": "slap", "gain": 0.35} for i in range(3)]),
        pbeat(3.6, "결국 사람들이 집값을 주고 산 건,| *병이 그린 무늬*였던 셈이죠.",
              {"kind": "irony", "trans": "zoom", "tag": "집값", "l1": "병이 그린 무늬"},
              cue={"house": "집값을", "virus": "병이"},
              sfx=[{"cue": "house", "type": "pop", "gain": 0.3}] + [{"cue": "virus", "at": 0.08 * i, "type": "pop", "gain": 0.3} for i in range(4)]
              + [{"cue": "virus", "at": 0.35, "type": "scribble", "gain": 0.4}]),
        # ---- 비밀 2: '다들 파산'은 부풀려졌다 (매케이의 책 → 물건 목록의 진실 → 양파 선원 → 기록은 6명)
        pbeat(3.6, "두 번째 비밀.| *다들 파산했다*는 이야기는 부풀려졌습니다.",
              {"kind": "chapter", "dark": True, "trans": "tear", "kicker": "비밀 2", "head": "다들 파산했다?",
               "head2": "부풀려진 이야기였다", "balloon": "파산!"},
              hook=True, mus="stop", cue={"bust": "다들", "reveal": "부풀려졌습니다."}, quip=("reveal", "뻥이었어?", 0.4),
              sfx=[{"cue": "reveal", "type": "chalk", "gain": 0.4}, {"cue": "reveal", "at": 0.1, "type": "whoosh", "dur": 0.7, "gain": 0.25}]),
        pbeat(4.4, "이 전설을 널리 퍼뜨린 건 *200년 뒤*,| 1841년 찰스 매케이의 책이었어요.",
              {"kind": "book", "trans": "drop", "lines": ["Extraordinary", "Popular", "Delusions", "1841"], "l1": "찰스 매케이의 책",
               "y0": "1637", "y1": "1841", "l2": "200년 뒤!"},
              mus="build1", cue={"late": "200년", "year": "1841년"},
              sfx=[{"cue": "late", "type": "whoosh", "dur": 0.5, "gain": 0.3}, {"cue": "year", "type": "pop", "gain": 0.35}]),
        pbeat(6.0, f"이 책엔 구근 하나에| 소 {goods['ox']}마리, 돼지 {goods['pig']}마리, 양 {goods['sheep']}마리,| 치즈 500kg에 *침대까지* 줬다고 나오죠.",
              {"kind": "goods", "group": "goods", "phase": 0, "ox": goods["ox"], "pig": goods["pig"], "sheep": goods["sheep"],
               "cheese": "치즈 500kg", "bed": "침대", "bulb": "바이스로이 1개"},
              hook=True, hook_cue="bed", cue={"bulb": "구근", "ox": "소", "pig": "돼지", "sheep": "양", "cheese": "치즈", "bed": "침대까지"},
              quip=("bed", "침대까지?!", 0.4),
              sfx=[{"cue": c, "type": "slap", "gain": 0.4} for c in ("ox", "pig", "sheep", "cheese")]
              + [{"cue": "bulb", "type": "pop", "gain": 0.3}]),
        pbeat(5.0, f"그런데 이 목록, 사실은| {goods['total']:,}길더가 얼마나 큰돈인지 보여 주려던 *예시*였어요.",
              {"kind": "goods", "group": "goods", "phase": 1, "ox": goods["ox"], "pig": goods["pig"], "sheep": goods["sheep"],
               "cheese": "치즈 500kg", "bed": "침대", "bulb": "바이스로이 1개", "total": f"= {goods['total']:,}길더", "stamp": "예시"},
              cue={"real": "사실은", "price": f"{goods['total']:,}길더가", "ex": "예시였어요."}, shake=[("ex", 0.7)],
              sfx=[{"cue": "price", "type": "pop", "gain": 0.4}, {"cue": "ex", "type": "stamp", "gain": 0.6}]),
        pbeat(4.6, "구근을 양파인 줄 알고 먹었다가| 감옥에 간 선원 이야기도 *이 책에 나오죠*.",
              {"kind": "onion", "q": "양파인 줄…", "jail": "감옥행?", "stamp": "전설"},
              cue={"onion": "양파인", "eat": "먹었다가", "jail": "감옥에", "stamp": "이"}, shake=[("jail", 0.6)],
              sfx=[{"cue": "eat", "type": "crunch", "gain": 0.5}, {"cue": "jail", "type": "clang", "gain": 0.45},
                   {"cue": "stamp", "type": "stamp", "gain": 0.5}]),
        pbeat(5.4, "그런데 역사학자 앤 골드가가| 당시 기록을 뒤져 보니,| 돈 문제를 겪은 사람은 *여섯 명도 안 됐습니다*.",
              {"kind": "archive", "trans": "drop", "big": 6, "unit": "명 미만", "l1": "돈 문제를 겪은 사람",
               "foot": "역사학자 앤 골드가 · 2007년 책 《튤립 마니아》"},
              hook=True, hook_cue="big", mus="build2", mus_extra=[("drop", "big")], cue={"dig": "기록을", "big": "여섯"},
              quip=("big", "겨우?", 0.5), sfx=[{"cue": "dig", "type": "roll", "dur": 1.0, "gain": 0.25}]),
        pbeat(5.6, f"대부분은 계약을 깨고 돈을 안 냈을 뿐이었어요.| 하를럼시는 *값의 {fee}%*만 내면| 계약을 끝내게 해 줬죠.",
              {"kind": "contract", "doc": "계약서", "docsub": "튤립 구근 매매", "l1": "돈 안 내고 파기", "full": "계약값 100%",
               "fee": f"{fee}%", "where": "하를럼시 · 1637년 5월"},
              cue={"tear": "깨고", "fee": "값의"}, shake=[("fee", 0.5)],
              sfx=[{"cue": "tear", "type": "rip", "gain": 0.5}, {"cue": "fee", "type": "slap", "gain": 0.45}]),
        pbeat(3.6, "그리고 네덜란드 경제는| 그 뒤로도 *황금기를 이어 갔습니다*.",
              {"kind": "golden", "head": "황금기 계속", "note": "네덜란드 황금기 1588~1672", "tag": "1637 튤립 버블"},
              react="proud", cue={"gold": "황금기를"}, sfx=[{"cue": "gold", "type": "kaching", "gain": 0.4}]),
        # ---- 왜 믿나 → 댓글 질문
        pbeat(4.8, "그럼 왜 우리는 아직도 이 이야기를 믿을까요?| *무서운 이야기가 더 잘 퍼지니까요*.",
              {"kind": "spread", "trans": "zoom", "center": "무서운 이야기", "words": ["다 망했대!", "파산!", "거품!", "광기!", "폭락!"],
               "foot": "교훈이 담긴 공포는 빨리 퍼진다"},
              hook=True, hook_cue="why", mus="setup", cue={"why": "무서운"},
              sfx=[{"cue": "why", "at": 0.06 * i, "type": "pop", "gain": 0.22} for i in range(10)]),
        pbeat(5.0, "튤립 버블, 진짜 거품이었을까요?| *A는 진짜 거품, B는 부풀려진 전설*.| 댓글로 골라 주세요!",
              {"kind": "ab", "trans": "drop", "q": "튤립 버블은?", "a": "진짜\n거품", "b": "부풀려진\n전설", "foot": "댓글로 A, B 골라 주세요!"},
              mus="outro", react="point", cue={"a": "A는", "b": "B는", "foot": "댓글로"},
              sfx=[{"cue": "a", "type": "slap", "gain": 0.4}, {"cue": "b", "type": "slap", "gain": 0.4}]),
    ]
    yt_title = f"튤립 하나에 연봉 {years}년 치, 역사상 첫 거품의 숨은 비밀 2가지"      # 파일 이름이 되므로 ? 없이
    desc = (
        f"1637년 네덜란드, 튤립 구근 하나가 숙련공 {years}년 치 연봉(약 {price:,}길더)에 거래됐습니다. "
        "역사상 첫 거품으로 유명한 튤립 버블, 그런데 이 이야기에는 숨은 비밀이 두 개 있습니다. "
        "가장 비싼 줄무늬 튤립은 사실 바이러스에 걸린 꽃이었고, '다들 파산했다'는 이야기는 200년 뒤에 부풀려졌습니다.\n\n"
        "튤립 버블, 진짜 거품 A vs 부풀려진 전설 B? 댓글로 골라 주세요.\n\n"
        "자료 (확인한 숫자)\n"
        "- 셈페르 아우구스투스 최고가 약 1만 길더, 당시 숙련공 연봉 약 300길더 (위키백과 Tulip mania)\n"
        "- 바이스로이 구근 한 개가 평균 집값의 5배 이상 (위키백과 Tulip mania)\n"
        "- 17세기 네덜란드: 유럽 최대 상선단, 황금기 1588~1672년 (위키백과 Dutch Golden Age)\n"
        "- '바람 장사(windhandel)': 구근이 실제로 오가지 않은 계약 거래, 술집 모임에서 거래 (위키백과 Tulip mania)\n"
        "- 1637년 2월 5일 알크마르 경매 총액 약 9만 길더 (University of Chicago Encyclopaedia Romana, Christie's)\n"
        "- 1637년 2월 가격 붕괴 (위키백과 Tulip mania)\n"
        "- 얀 브뤼헐 2세 〈튤립 광풍 풍자〉(1640년경): 투기꾼을 원숭이로 그림 (위키백과 Tulip mania)\n"
        "- 줄무늬의 원인: 튤립 모자이크(브레이킹) 바이러스, 진딧물이 옮김. 1928년 도로시 케일리(존 이니스 연구소)가 밝혀냄\n"
        "- 병든 구근은 새끼 구근을 덜 만듦 (위키백과 Tulip mania)\n"
        "- 찰스 매케이, 《대중의 미망과 광기》(1841). 바이스로이 구근 하나와 바꿨다는 물건 목록(밀·호밀, 소 4마리, 돼지 8마리, "
        "양 12마리, 와인·맥주·버터, 치즈 1,000파운드(약 494kg), 침대, 옷, 은잔 = 2,500길더)과 "
        "구근을 양파인 줄 알고 먹은 선원 일화가 이 책에 실림\n"
        "  (원래 출처인 팸플릿은 이 목록을 2,500길더의 가치를 보여 주려고 든 예시였다는 지적: Krelage 1942, Garber 2000 — 위키백과 Tulip mania 주석)\n"
        "- 앤 골드가, 《튤립 마니아》(2007): 재정 문제를 겪은 사람 6명 미만, 경제 여파는 매우 제한적 (위키백과 Tulip mania 인용)\n"
        "  (골드가도 '금전 피해를 본 사람은 적었지만 사회적 충격은 컸다'고 봄)\n"
        f"- 하를럼시 1637년 5월 결정: 계약값의 {fee}%를 내면 계약 취소 가능 (위키백과 Tulip mania)\n"
        "- 가격 그래프는 흐름을 보여 주는 개념도이며 실제 시세 그래프가 아닙니다\n"
        "- 그림(모두 퍼블릭 도메인, 위키미디어 공용): 〈셈페르 아우구스투스〉 17세기, 얀 브뤼헐 2세 〈튤립 광풍 풍자〉, "
        "헨드릭 폿 〈플로라의 바보 마차〉, 에겐베르거 〈1637년, 튤립 바람 장사〉(암스테르담 박물관)\n"
        "- 지도: Natural Earth (퍼블릭 도메인)\n\n"
        "#튤립버블 #경제사 #거품 #투자 #경제상식 #쇼츠"
    )
    return {"key": "tulip", "file": "KR_paper_01_tulip", "yt_title": yt_title, "desc": desc,
            "title": [f"튤립 하나에 *연봉 {years}년 치*", "첫 거품 속 *숨은 비밀 2가지*"],
            "images": {"tulip": "assets/img/semper_augustus.jpg", "monkeys": "assets/img/brueghel_monkeys.jpg",
                       "wagon": "assets/img/flora_wagon.jpg", "tavern": "assets/img/windhandel.jpg"},
            "geo": "assets/geo/europe.json", "beats": beats, "mood": "paper",
            "voice": "tc_68257f68bc6e3c161ab5078d", "tempo": 1.15}


EPISODES = {"tulip": tulip}


def episodes() -> dict:
    """1편(튤립) + shorts/motion/eps/ 의 에피소드 (모듈마다 EPISODE = {키: 함수})."""
    from .eps import load
    return {**EPISODES, **load()}


# ---------------------------------------------------------------- 만들기
def _suho() -> str:
    from ..tts import typecast
    return typecast.SUHO


def narrate(ep: dict, vdir: Path) -> dict:
    """대본 전체를 한 번에 읽힘. Typecast(필재) 키나 저장해 둔 소리가 있으면 그것, 없으면 Edge 무료 임시 목소리."""
    from ..tts import typecast
    says = [b["say"] for b in ep["beats"]]
    text = " ".join(says)
    vid = ep.get("voice") or typecast.DEFAULT_VOICE                   # 새 편 기본 '수호' (옛 편은 voice 에 '필재'가 적혀 있음)
    ep = {**ep, "voice": vid, "tempo": ep.get("tempo", typecast.TEMPOS.get(vid, 1.1))}
    try:
        breaks = {i for i, b in enumerate(ep["beats"]) if b.get("chap")}
        if not ep.get("tts_legacy", vid != typecast.SUHO):        # 2026-11-11 기준 (수호 새 편): 500자 이하 덩어리 · 맥락 200자 · −20 LUFS · 받아쓰기 대조
            take = typecast.synth_chunks(says, vdir, voice=ep.get("voice"), tempo=ep.get("tempo", 1.1), breaks=breaks,
                                         keep_silence_ms=ep.get("tc_silence", 140), max_chars=500, ctx_chars=200, lufs=-20.0,
                                         verify=ep.get("tts_verify", True))
            if ep.get("respeak"):                                   # 발음이 뭉개진 구절만 다시 읽혀 끼움
                take = respeak(take, ep["respeak"], vdir, voice=vid, tempo=ep["tempo"], keep_silence_ms=ep.get("tc_silence", 140))
            return take
        if len(text) > 1900:                                       # 옛 편: Typecast 는 한 번에 2,000자까지 → 장 시작에서 되도록 끊어 나눠 읽음
            return typecast.synth_chunks(says, vdir, voice=ep.get("voice"), tempo=ep.get("tempo", 1.1), breaks=breaks,
                                         keep_silence_ms=ep.get("tc_silence", 140))
        return typecast.synth(text, vdir, voice=ep.get("voice"), tempo=ep.get("tempo", 1.1), keep_silence_ms=ep.get("tc_silence", 140))
    except typecast.TypecastError as e:
        if typecast.api_key():                                     # 키가 있는데 실패(크레딧·오류) → 그대로 알림
            raise
        print(f"ℹ  {e} → Edge 무료 임시 목소리로 만듭니다 (수익 영상은 Typecast 키를 넣고 다시 만들기)")
    from ..tts.edge import synth as edge_synth
    return edge_synth(text, vdir, voice=ep.get("edge_voice"), rate=ep.get("edge_rate", "+12%"))


def respeak(take: dict, fixes: list, vdir: Path, voice: str | None = None, tempo: float = 1.1, keep_silence_ms: int = 140, lufs: float = -20.0) -> dict:
    """몇 구절만 다시 읽혀 같은 자리에 끼움 (글은 그대로). fixes = [(대본에 한 번만 나오는 구절, 앞 맥락 글자 수, 뒤 맥락 글자 수[, {"tempo", "keep_silence_ms"}]), …].
    2026-12-28 집값 편: '메우는데'가 2초에 뭉개져 받아쓰기가 번번이 '외우는데'로 들음(글자 대조는 0.98 로 통과) → 덩어리째 다시 만들면 뒤 문장까지 다 바뀌므로 그 구절만.
    구절은 앞뒤에 쉼이 있는 단위로 고를 것. 크기는 바꾸기 전 구절에 맞추고, 뒤 낱말 시각은 길이 차이만큼 밂."""
    import hashlib

    import numpy as np
    from scipy.io import wavfile

    from ..media.bgm import SR
    from ..tts import typecast
    from .render import _decode
    words, text = [dict(w) for w in take["words"]], take["text"]
    toks = [w["text"] for w in words]
    x, tag = np.array(_decode(take["path"], SR), dtype=float), []

    def level(y) -> float:
        v = np.asarray(y)[np.abs(y) > 0.01]
        return 10 * np.log10(np.mean(v ** 2)) if len(v) else -20.0

    for say, pv, nx, *more in fixes:
        how = {"tempo": tempo, "keep_silence_ms": keep_silence_ms, **(more[0] if more else {})}
        t = say.split()
        at = [k for k in range(len(toks)) if toks[k:k + len(t)] == t]
        assert len(at) == 1 and text.count(say) == 1, f"다시 읽힐 구절이 대본에 {len(at)}번 나옴 (한 번이어야 함): {say}"
        i, j, c = at[0], at[0] + len(t) - 1, text.index(say)
        r = typecast.synth(say, vdir, voice=voice, lufs=lufs, **how,
                           prev=text[max(0, c - pv):c].strip() if pv else "", nxt=text[c + len(say):c + len(say) + nx].strip() if nx else "")
        assert len(r["words"]) == len(t), f"다시 읽힌 구절의 낱말 수가 다름: {say}"
        y = np.array(_decode(r["path"], SR), dtype=float)
        a = _quiet_cut(x, SR, (words[i - 1]["end"] + words[i]["start"]) / 2) if i else 0
        b = _quiet_cut(x, SR, (words[j]["end"] + words[j + 1]["start"]) / 2) if j + 1 < len(words) else len(x)
        y *= 10 ** ((level(x[a:b]) - level(y)) / 20)
        lead = max(0.0, words[i]["start"] - r["words"][0]["start"] - a / SR)   # 앞 쉼은 원래만큼
        tail = max(0.0, b / SR - words[j]["end"])                              # 뒤 쉼도 원래만큼
        f = min(int(0.01 * SR), len(y) // 4)
        y[:f] *= np.linspace(0, 1, f)
        y[-f:] *= np.linspace(1, 0, f)
        new = np.concatenate([np.zeros(int(lead * SR)), y, np.zeros(int(tail * SR))])
        d, t0 = (len(new) - (b - a)) / SR, a / SR + int(lead * SR) / SR
        x = np.concatenate([x[:a], new, x[b:]])
        for k, w in enumerate(r["words"]):
            words[i + k].update(start=round(t0 + w["start"], 3), end=round(t0 + w["end"], 3))
        for w in words[j + 1:]:
            w["start"], w["end"] = round(w["start"] + d, 3), round(w["end"] + d, 3)
        tag.append(Path(r["path"]).stem)
        print(f"   다시 읽힌 구절: '{say[:24]}' ({d:+.2f}초)")
    src = Path(take["path"])
    out = src.with_name(f"{src.stem}_re{hashlib.sha1('|'.join(tag).encode()).hexdigest()[:8]}.wav")
    if not out.exists():
        wavfile.write(str(out), SR, (np.clip(x, -1, 1) * 32767).astype(np.int16))
    return {**take, "path": str(out), "words": words, "end": max(w["end"] for w in words)}


def _quiet_cut(x, sr: int, t: float, back: float = 0.10, ahead: float = 0.20, win: float = 0.012) -> int:
    """t 초 둘레(−back~+ahead)에서 소리가 가장 작은 곳(샘플 번호). 낱말 시각은 말끝의 울림보다 일찍 끝나, 그 한가운데를 자르면 '다'가 두 동강 남
    (2026-12-28 집값 편 0:24 '많았습니다': 잘린 토막이 0.46초 뒤 다음 문장 앞에서 따로 들렸음)."""
    import numpy as np
    a, b, w = max(0, int((t - back) * sr)), min(len(x), int((t + ahead) * sr)), max(1, int(win * sr))
    if b - a <= 2 * w:
        return min(len(x), int(round(t * sr)))
    e = np.concatenate([[0.0], np.cumsum(np.asarray(x[a:b], dtype=float) ** 2)])
    p = (e[w:] - e[:-w]) / w                                        # 창마다 세기
    mid = np.arange(len(p)) + w // 2
    quiet = np.flatnonzero(p <= max(p.min() * 1.6, 1e-9))           # 거의 똑같이 조용한 곳이 여럿이면 처음 자리(t)에 가장 가까운 곳
    k = quiet[np.argmin(np.abs(mid[quiet] - (int(t * sr) - a)))]
    return a + int(mid[k])


def _even(x, sr: int, cuts: list[int], keep: float):
    """문장(cuts 로 나눈 토막)마다 말 크기를 재서 가운데 값 ±keep dB 밖의 것만 그 끝까지 당김 (같은 목소리라도 덩어리마다 3~6dB 달라, 폰에서 묻히거나 튐)."""
    import numpy as np
    x = np.array(x, dtype=float)
    edges = [0, *cuts, len(x)]
    lv = []
    for a, b in zip(edges, edges[1:]):
        n = int(0.05 * sr)
        fr = x[a:a + (b - a) // n * n].reshape(-1, n) if b - a >= n else np.zeros((0, n))
        p = np.mean(fr ** 2, axis=1) if len(fr) else np.array([])
        p = p[p > 10 ** (-4.5)]                                      # 말하는 곳만 (−45dB 위)
        lv.append(10 * np.log10(np.mean(p)) if len(p) >= 4 else None)
    med = float(np.median([v for v in lv if v is not None])) if any(v is not None for v in lv) else 0.0
    out = []
    for (a, b), v in zip(zip(edges, edges[1:]), lv):
        g = 0.0 if v is None else (med - keep - v if v < med - keep else med + keep - v if v > med + keep else 0.0)
        if g:
            x[a:b] *= 10 ** (g / 20)
            out.append((round(a / sr, 2), round(g, 1)))
    return x, out


def _find_say(toks: list[str], say: str) -> tuple[int, int]:
    """대본에 한 번만 나오는 구절 → (첫 낱말, 끝 낱말) 번호."""
    t = say.split()
    at = [k for k in range(len(toks)) if toks[k:k + len(t)] == t]
    assert len(at) == 1, f"목소리 손질: 구절이 대본에 {len(at)}번 나옴 (한 번이어야 함): {say}"
    return at[0], at[0] + len(t) - 1


def touch_up(x, sr: int, words: list[dict], fix: list[dict]):
    """완성된 목소리의 몇 자리만 손질 (다시 합성하지 않음, 전체 길이와 다른 낱말의 시각은 그대로). fix 의 각 줄:
      {"before": 구절, "mute": 초}   그 구절 바로 앞 이만큼을 무음으로 (대본에 없는 군소리)
      {"say": 구절, "gain": dB}      그 구절만 크게·작게
      {"say": 구절, "stretch": 배}   그 구절만 천천히(1.1 = 1.1배 길게) — 늘어난 만큼 바로 뒤 쉼에서 뺌
      {"say": 구절, "cut": 초}       여기서는 안 씀 (breathe 가 쉼을 넣을 때 씀)
    반환 (소리, 낱말)."""
    import subprocess

    import numpy as np
    x, words = np.array(x, dtype=float), [dict(w) for w in words]
    toks = [w["text"] for w in words]
    r = int(0.012 * sr)

    def scale(a: int, b: int, g: float) -> None:                      # a~b 를 g 배, 양 끝 12ms 는 서서히 (구간 안쪽에서)
        n = min(r, (b - a) // 2)
        env = np.full(b - a, g)
        env[:n], env[len(env) - n:] = np.linspace(1, g, n), np.linspace(g, 1, n)
        x[a:b] *= env

    for f in fix:
        if "mute" in f:
            i, _ = _find_say(toks, f["before"])
            b = _quiet_cut(x, sr, words[i]["start"], back=0.04, ahead=0.02)
            a = b - int(f["mute"] * sr)
            assert i == 0 or a / sr > words[i - 1]["end"], f"무음이 앞말을 지움: {f}"
            scale(a, b, 0.0)
        if "gain" in f or "stretch" in f:
            i, j = _find_say(toks, f["say"])
            nxt = words[j + 1]["start"] if j + 1 < len(words) else len(x) / sr
            a = _quiet_cut(x, sr, words[i]["start"] - 0.06, back=0.08, ahead=0.04)
            b = _quiet_cut(x, sr, min(words[j]["end"] + 0.08, nxt - 0.02), back=0.06, ahead=0.06)
            if f.get("gain"):
                scale(a, b, 10 ** (f["gain"] / 20))
            if f.get("stretch"):
                k, more = f["stretch"], int((b - a) * (f["stretch"] - 1))
                assert b + more < int((nxt - 0.12) * sr), f"뒤 쉼이 모자라 늘일 수 없음: {f}"
                raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-f", "f32le", "-ar", str(sr), "-ac", "1", "-i", "-", "-af", f"atempo={1 / k:.5f}", "-f", "f32le", "-"],
                                     input=x[a:b].astype(np.float32).tobytes(), capture_output=True, check=True).stdout
                y, n = np.frombuffer(raw, np.float32).astype(float), b - a + more
                y = np.concatenate([y, np.zeros(max(0, n - len(y)))])[:n]
                y[:r] *= np.linspace(0, 1, r)
                y[-r:] *= np.linspace(1, 0, r)
                x[a:b + more] = y
                x[b + more:b + more + r] *= np.linspace(0, 1, r)      # 이어지는 쉼(숨소리)도 딱 소리 없이
                for w in words[i:j + 1]:
                    w["start"], w["end"] = (round(a / sr + (w[e] - a / sr) * k, 3) for e in ("start", "end"))
    return x, words


def breathe(take: dict, beats: list[dict], sent: float = 0.45, beat: float = 0.7, chap: float = 1.2, even: float = 0, fix: list[dict] | None = None) -> dict:
    """다큐 호흡: 문장 끝(sent) · 비트 사이(beat) · 장 표지 앞뒤(chap) 의 쉼을 최소 그 길이로 늘림 (사이에 무음을 끼우고 낱말 시각도 밂).
    even = 문장마다 말 크기를 가운데 값 ± 이 dB 안으로 (0 = 그대로).
    fix = 자리 몇 곳만 손질 (touch_up). {"say": 구절, "cut": 초} = 이 구절 뒤에 쉼을 넣을 때 자르는 자리를 낱말 끝에서 이만큼 뒤로 —
      붙여 읽은 말은 _quiet_cut 이 '습니' 와 '다' 사이의 닫힌 소리를 쉼으로 잘못 고름 (2026-12-28 집값 편 1:57 '넘었습니 … 다'. 받아쓰기는 이어 붙여 들어서 못 잡음).
    Typecast 는 remove_silence 로 쉼을 0.2초까지 줄여 읽음 → 15분 실사 다큐는 숨 쉴 틈이 필요 (2026-10 폰지 본편).
    낱말 수가 대본과 다르면(시각을 믿을 수 없으면) 그대로 돌려줌. 같은 설정은 파일로 저장해 다시 씀."""
    import numpy as np
    from scipy.io import wavfile

    from ..media.bgm import SR
    from .render import _decode
    words = take["words"]
    counts = [len(b["say"].split()) for b in beats]
    if sum(counts) != len(words):
        return take
    bound, i = {}, 0
    for bi, c in enumerate(counts):
        i += c
        bound[i - 1] = bi
    end_re = re.compile(r"[.?!…][’'\"”)]*$")
    toks = [w["text"] for w in words]
    late = {_find_say(toks, f["say"])[1]: f["cut"] for f in fix or [] if "cut" in f}
    ins, cut_at = [], []                                           # [(넣을 시각, 샘플 수)] · 손으로 정한 자르는 자리(없으면 None)
    for k in range(len(words) - 1):
        g = words[k + 1]["start"] - words[k]["end"]
        if k in bound:
            bi = bound[k]
            req = chap if (beats[bi].get("chap") or beats[bi + 1].get("chap")) else beat
            req = max(req, float(beats[bi + 1].get("pre") or 0))      # 다음 비트 말 앞을 비워 둠 (그 사이에 실제 기록 소리 = tape)
        elif end_re.search(words[k]["text"]):
            req = sent
        else:
            continue
        if req > g + 0.01:
            ins.append((words[k]["end"] + g / 2, int(round((req - g) * SR))))
            cut_at.append(words[k]["end"] + late.pop(k) if k in late else None)
    assert not late, "목소리 손질 'cut': 쉼을 넣는 자리가 아님 — 문장 끝 구절을 적을 것"
    src = Path(take["path"])
    import hashlib
    sig = hashlib.md5(repr([(round(a, 3), n) for a, n in ins]).encode()).hexdigest()[:8]     # 쉼 자리가 바뀌면(pre 등) 새 파일 — 옛 파일을 다시 쓰면 말과 화면이 어긋남
    out = src.with_name(src.stem + f"_br{round(sent * 100)}_{round(beat * 100)}_{round(chap * 100)}q{f'e{round(even * 10)}' if even else ''}{f'_fix{zlib.crc32(repr(fix).encode()):08x}' if fix else ''}_{sig}.wav")
    if not out.exists():
        x = _decode(str(src), SR)
        qs = [_quiet_cut(x, SR, t) if c is None else _quiet_cut(x, SR, c, back=0.03, ahead=0.03) for (t, _), c in zip(ins, cut_at)]   # 자르는 자리만 옮김: 뒤 낱말의 시각·전체 길이는 그대로
        if even:                                                      # 문장마다 말 크기 고르게 (에피소드 breathe 의 넷째 값 = 허락하는 차이 dB)
            x, moved = _even(x, SR, qs, even)
            print(f"   문장 크기 고르기: {len(moved)}곳 {moved}")
        parts, prev, fd, fo = [], 0, int(0.008 * SR), int(0.030 * SR)
        for q, (_, n) in zip(qs, ins):
            seg = np.array(x[prev:q], dtype=float)
            if len(seg) > 2 * fo:                                     # 말끝은 30ms 로 사그라들고, 다음 말 앞은 8ms 로 (딱 소리 없이)
                seg[-fo:] *= np.cos(np.linspace(0, np.pi / 2, fo))
                if prev:
                    seg[:fd] *= np.linspace(0, 1, fd)
            parts += [seg, np.zeros(n)]
            prev = q
        last = np.array(x[prev:], dtype=float)
        if prev and len(last) > 2 * fd:
            last[:fd] *= np.linspace(0, 1, fd)
        parts.append(last)
        done = np.concatenate(parts)
    ts = np.array([t for t, _ in ins])
    cum = np.concatenate([[0], np.cumsum([n for _, n in ins])]) / SR

    def shift(t: float) -> float:
        return round(t + float(cum[int(np.searchsorted(ts, t, side="right"))]), 3)

    print(f"   쉼 넣기: {len(ins)}곳, +{cum[-1]:.1f}초 (문장 {sent}·비트 {beat}·장 {chap}초)")
    moved = [{**w, "start": shift(w["start"]), "end": shift(w["end"])} for w in words]
    memo = out.with_suffix(".words.json")                             # 천천히 읽힌 구절은 낱말 시각도 바뀜 → 소리와 함께 저장
    if not out.exists():
        if fix:
            done, moved = touch_up(done, SR, moved, fix)
            memo.write_text(json.dumps([[w["start"], w["end"]] for w in moved]), encoding="utf-8")
        wavfile.write(str(out), SR, (np.clip(done, -1, 1) * 32767).astype(np.int16))
    elif fix:
        moved = [{**w, "start": a, "end": b} for w, (a, b) in zip(moved, json.loads(memo.read_text(encoding="utf-8")), strict=True)]
    return {**take, "path": str(out), "words": moved, "end": shift(take["end"])}


def mute_sounds(data: dict, mood: str) -> list[str]:
    """소리 시간표에서 이 음악 판이 낼 줄 모르는 이름들 → 사람이 읽을 문장 (없으면 빈 목록)."""
    from ..media.sfxlib import silent
    beats = data.get("beats") or []
    out = []
    for name, t in silent(data.get("sfx"), mood).items():
        b = next((b for b in reversed(beats) if b["t0"] <= t + 1e-6), {})
        out.append(f"'{name}' 은 음악 판 '{mood}' 이 모르는 소리 이름 — {t:.1f}초" + (f", 비트 {b['k']}" if b.get("k") else ""))
    return out


def check(data: dict, strict: bool = True, ep: dict | None = None) -> dict:
    """렌더 전 화면 검사 (shorts/motion/qa.py). 빈 화면·작은 그림만·반쪽 빔·글자 끝 잘림이 있으면 strict 일 때 멈춤.
    사용자 지시 (2026-10): '너무 작아서 빈 화면이나 오류처럼 보이는 것' 이 앞으로 없도록.
    9점 행동강령 (2026-10-21, 실사 다큐 기본 · 에피소드 nine=False 면 끔): 옛 영상 6편·구간 2번·진짜 자료 50%·글자 화면 10%·
    같은 화면 8초·음악 3가지·멈춤 0곳도 렌더 전에 막음."""
    from .assets import FOOTAGE
    from . import bar41
    from .qa import NINE, PROBE9, hard_errors, moving9, nine, print_nine, print_report, report, scan_full, score, static_sizes
    nine_on = bool(ep) and ep.get("nine", ep.get("style") == "cine")
    if ep and ep.get("mood"):                                          # 2026-12-24: 모르는 효과음·장소 소리 이름은 조용히 소리 0 이었음 → 문장으로 멈춤
        no = mute_sounds(data, ep["mood"])
        if no:
            print("\n".join(f"   ⛔ {x}" for x in no))
            if strict:
                raise RuntimeError(f"소리가 안 나는 이름 {len(no)}개 — 그 자리가 조용히 비어 버립니다. 이름을 고치거나 shorts/media/sfxlib.py·score.py 에 소리를 더한 뒤 다시:\n" + "\n".join(no))
    small = static_sizes(data)
    for w in small[:30]:
        print(f"   △ 작은 글자·그림: {w}")
    full = scan_full("paper", data)                                # 2026-12-19: 한 번 그리며 화면 표본·겹침 상자·모든 글자·브라우저 오류를 같이 받음
    hard = hard_errors(full)
    for e in hard[:30]:
        print(f"   ⛔ {e}")
    if hard and strict:
        raise RuntimeError(f"그리기 오류 {len(hard)}건 — 이대로 렌더하면 그 자리가 빈 화면이 됩니다 (위 목록: 부품 이름·그림 파일을 고친 뒤 다시)")
    samples = full["samples"] or []
    rep = report(samples, data, skip_end=1.2, still=PROBE9["still"] if nine_on else None)
    if bar41.on(ep):                                                  # 2026-12-28: '멈춤'은 완성 영상과 같은 0.25초 눈금으로 (0.5초 간격은 움직임을 두 배로 봄 → 렌더 뒤에야 18곳이 나왔음)
        from .qa import fine_stills
        fine = [p for p in fine_stills("paper", data, samples) if p["t0"] < data["total"] - 1.2]
        rep["problems"] = sorted([p for p in rep["problems"] if p["kind"] != "멈춤"] + fine, key=lambda p: p["t0"])
        print(f"   멈춤(완성 영상 눈금, 2초+): {len(fine)}곳" + ("" if not fine else " ✗"))
        for p in fine:
            print(f"   ✗ 멈춤 {p['t0']:7.2f}~{p['t1']:7.2f}초  비트 {p['beat']}  움직임 {p['mot']:.2f} (기준 1.7)  {p['cap']}")
    rep["small"] = small
    rep["score"] = score(rep["summary"], data)
    print_report(rep)
    sc = rep["score"]
    print(f"   풍성함 점수 {sc['score']:.2f} (맥도날드 1편의 {sc['vs_mcd']:.1f}배) = 풍성한 화면 {sc['rich']:.0%} × (1 + 진짜 자료 {sc['media']:.0%})"
          f" × (1 + 환경음 {sc['ambient']:.0%})")
    block = ("빈 화면", "작은 그림만", "반쪽 빔", "끝 잘림") + (("멈춤",) if nine_on else ())
    bad = [p for p in rep["problems"] if p["kind"] in block]
    if ep and ep.get("look") == "mijoo":                          # 미주일기 문법(2026-11-10): 여백·반쪽 빔·정지는 레퍼런스의 일부
        bad = [p for p in bad if p["kind"] == "끝 잘림" or (p["kind"] == "빈 화면" and p["t1"] - p["t0"] >= 3.0)]
    if ep and ep.get("look") == "noir":                           # 어두운 판: 우주·눌러진 실사는 '채움' 값이 낮게 잡힘 → 거의 새까만 화면 4초 이상만 막음
        from .qa import _runs
        dt = samples[1]["t"] - samples[0]["t"] if len(samples) > 1 else 0.5
        dark = [{"kind": "빈 화면", "t0": a, "t1": b} for a, b in _runs(samples, lambda s: s["fill"] < 0.012, dt) if b - a >= 4.0]
        for d in dark:
            print(f"   ✗ 새까만 화면 {d['t0']:.1f}~{d['t1']:.1f}초")
        bad = [p for p in bad if p["kind"] == "끝 잘림"] + dark
        for p in bad:                                             # 막는 것만 따로 모두 보여 줌 (목록이 길면 앞부분만 찍히므로)
            print(f"   ⛔ {p['kind']} {p['t0']:.1f}~{p['t1']:.1f}초 비트 {p.get('beat')} {p.get('cap', '')}"[:170])
    if nine_on:
        rep["nine"] = nine(data, FOOTAGE, ep.get("nine_rules"))
        mv = moving9(samples)
        rep["nine"]["stats"]["moving"] = mv
        want = {**NINE, **(ep.get("nine_rules") or {})}["moving"]
        if mv < want:
            rep["nine"]["problems"].append(f"움직이는 시간 {mv:.0%} < {want:.0%} (그래프·글자 화면에 움직임 더하기)")
        print_nine(rep["nine"])
        print(f"   움직이는 시간(완성 영상 기준에 맞춘 값) {mv:.0%}")
    from . import retention                                       # 8.5 행동강령 (2026-11-09): 대본·썸네일 검사 (롱폼·실사 다큐 새 편)
    r85_on = retention.on(ep)
    if r85_on:
        rep["r85"] = retention.check(data, ep)
        retention.report(rep["r85"])
    n85 = len(rep["r85"]["problems"]) if r85_on else 0
    if ep and ep.get("look") == "mint":                              # 지폐 판: 손그림 선·글자·숫자·사진이 서로 겹치는 곳 (2026-11-13 사용자 "이런게 너무 많다")
        from .qa import overlaps_from, summarize_overlaps
        ov = summarize_overlaps(overlaps_from(full, data))
        rep["overlaps"] = ov
        print(f"   겹침 검사: {len(ov)}곳" + ("" if not ov else " ✗"))
        for f in ov[:40]:
            print(f"   ✗ {f['kind']:10s} {f['t']:7.2f}초  비트 {f['beat'] + 1}  '{f['a']}' ↔ {f['b']}")
        bad = list(bad) + ov
    gate = bar41.on(ep)                                               # 4.1 합격선 (4편부터 bar="4.1" 이면 막음, 그 전 편은 보여 주기만)
    gi = bar41.glyph_issues(full, data) + bar41.empty_boxes(full, data) + bar41.late_slots(full, data)
    rep["glyphs"] = gi
    print(f"   글자 검사(모든 글자 자동): {len(gi)}곳" + ("" if not gi else " ✗") + ("" if gate else " — 이 편은 보여 주기만 (bar='4.1' 이면 막음)"))
    bar41.print_issues(gi)
    n41 = 0
    if gate or (ep and ep.get("look") == "mint"):
        card = bar41.scorecard(data, ep, full, overlaps=len(rep.get("overlaps") or []) + len(gi),
                               stills=sum(1 for p in rep["problems"] if p["kind"] == "멈춤"), rich=sc["score"])
        rep["bar41"] = card
        bar41.print_card(card)
        n41 = len(card["fails"]) if gate else 0
    if gate:
        bad = list(bad) + gi
    if strict and (bad or (nine_on and rep["nine"]["problems"]) or n85 or n41):
        n9 = len(rep["nine"]["problems"]) if nine_on else 0
        raise RuntimeError(f"화면 검사 실패: 화면 문제 {len(bad)}곳 · 9점 기준 {n9}건 · 8.5 대본 기준 {n85}건 · 4.1 합격선 {n41}건 (위 목록을 고친 뒤 다시 만드세요)")
    return rep


def script_check(ep: dict, strict: bool = True) -> dict:
    """8.5 행동강령: 목소리를 만들기 전(크레딧 쓰기 전)에 대본·썸네일을 검사. 길이는 음절 수로 어림 (retention.estimate)."""
    from . import retention
    est = retention.estimate(ep)
    res = retention.check(est, ep)
    print(f"🧪 8.5 대본 검사 (목소리 전, 길이 어림): {ep.get('key')}")
    retention.report(res)
    from . import bar41
    n41 = 0
    if bar41.on(ep) or ep.get("look") == "mint":                     # 4.1 합격선 중 대본·제목·썸네일 줄 (목소리 전 어림 길이로)
        card = bar41.scorecard(est, ep)
        card["rows"] = [r for r in card["rows"] if r[0] in ("대본", "흡인력") or r[1] in ("원문 카드", "정점 길이") or r[1] in bar41.SHOT_ROWS]
        card["fails"] = [r for r in card["rows"] if r[4] is False and r[1] not in ("설명란 챕터", "가장 센 진짜 자료", *(ep.get("bar_waive") or {}))]
        bar41.print_card(card)
        res["bar41"] = card
        n41 = len(card["fails"]) if bar41.on(ep) else 0
    if strict and (res["problems"] or n41):
        raise RuntimeError(f"대본 검사 실패: 8.5 기준 {len(res['problems'])}건 · 4.1 합격선 {n41}건 → 대본·썸네일을 고친 뒤 다시 (목소리는 아직 만들지 않았음)")
    return res


def shot_table(ep: dict) -> dict:
    """샷 표만 (목소리·렌더 없이, 음절 수로 어림한 길이): 샷마다 시작·길이·넘김·소리·문장 수 + 완급 수치 (python -m shorts paper <편> --shots)."""
    from . import bar41, retention
    est = retention.estimate(ep)
    bar41.print_shots(est, ep.get("look"))
    return bar41.shot_stats(est, ep.get("look"))


def _sec(x: str) -> float:
    """'3:10' · '190' · '1:02:05' → 초."""
    t = 0.0
    for part in str(x).strip().split(":"):
        t = t * 60 + float(part)
    return t


def real_chapters(desc: str, beats: list[dict]) -> str:
    """설명란의 챕터 줄('0:35 1장 …')을 실제 목소리 시각으로 바꿈: 에피소드를 지을 때는 음절 수 어림뿐이라 4~23초 어긋났음 (2026-12-28 집값 편).
    장(chap)마다 첫 그림의 시작을 반올림(앞 문장 꼬리가 들리지 않게). 줄 수와 장 수가 다르면 손으로 적은 챕터로 보고 그대로 둠."""
    starts, seen = [], set()
    for b in beats:
        c = b.get("chap")
        if c and c not in seen:
            seen.add(c)
            starts.append(0 if not starts else int(b["t0"] + 0.5))
    rows = desc.split("\n")
    at = [i for i, r in enumerate(rows) if re.match(r"\d{1,2}:\d{2} \S", r)]
    if len(at) != len(starts) or len(at) < 3 or at != list(range(at[0], at[0] + len(at))):
        return desc
    for i, t in zip(at, starts):
        rows[i] = f"{t // 60}:{t % 60:02d} " + rows[i].split(" ", 1)[1]
    return "\n".join(rows)


def make(key: str, out_dir: Path, voice: bool = True, preview: bool = False, times=None, qa: bool = True,
         redo: str | None = None, src: str | None = None, resound: bool = False) -> dict:
    """redo='3:10-3:25,7:02-7:10' 이면 완성 영상(src, 기본 out_dir/<file>.mp4)의 그 구간만 다시 그려 끼운 <file>_redo.mp4 (소리는 원본 그대로).
    resound=True 면 소리(목소리+음악+효과음)를 지금 설정으로 다시 섞어 끼움 (그림은 그대로 복사, 자막·설명란도 새로 씀). redo 와 함께 쓸 수 있고, 혼자 쓰면 소리만 바뀐 <file>_redo.mp4."""
    from .assets import ensure_flags, ensure_geo, ensure_images
    from .render import preview as _preview, render as _render
    from . import assets as _as, manifest
    ep = episodes()[key]()
    if any(not r["have"] for r in manifest.status(key, ep)["images"].values()):   # 새 기계: 백업 브랜치에서 되살리고 → 주소로 받음
        manifest.fetch(key, ep, strict=not preview)
    ensure_images([Path(p).name for p in ep.get("images", {}).values()], strict=not preview)
    gap = manifest.report(key)
    if gap and not preview:
        raise RuntimeError("자료가 모자람 (목소리·렌더 전에 멈춤):\n  " + "\n  ".join(gap) +
                           f"\n→ 그림을 web/assets/img 에 넣거나 python -m shorts.motion.manifest {key} --fetch (백업 브랜치 asset-cache-{key})")
    if set(_as.GUESSED) & {Path(p).name for p in ep.get("images", {}).values()}:   # 그림이 없을 때 크기를 어림해 지은 편(편 모듈이 불러올 때 계산) → 받은 뒤 다시 불러 지음
        from .eps import reload as _reload
        _as.GUESSED.clear()
        _reload()
        ep = episodes()[key]()
        left = set(_as.GUESSED) & {Path(p).name for p in ep.get("images", {}).values()}
        if left and not preview:
            raise RuntimeError(f"그림 크기를 어림한 곳이 남음 (그림 없음): {', '.join(sorted(left)[:8])}")
    from . import depth
    depth.ensure(ep)                                               # 사진 자동 입체(auto): 앞 겹 그림을 미리 만들어 둠
    if ep.get("mood") == "score":                                   # 악보 음악: 틀린 악기·무늬·화음 이름은 목소리·렌더 전에 멈춤
        from ..media.score import check as score_check
        errs = score_check(ep.get("score") or {}) or ([] if (ep.get("score") or {}).get("sections") else ["mood 'score' 인데 에피소드 score={'sections': …} 가 없음"])
        if errs:
            raise RuntimeError("악보 오류:\n" + "\n".join(errs))
    if ep.get("geo"):
        ensure_geo(Path(ep["geo"]).stem)
    if ep.get("flags"):
        ensure_flags(ep["flags"], shapes=("4x3",))
    if ep.get("footage"):                                          # 옛 기록 영상 구간 → 프레임 그림
        from .assets import ensure_footage
        fps, w = manifest.film_fps(ep)
        ep["footage_meta"] = ensure_footage(ep["footage"], fps=fps, width=w)
    out_dir.mkdir(parents=True, exist_ok=True)
    from . import retention
    if qa and ep.get("qa", True) and not preview and retention.on(ep):   # 8.5 행동강령: Typecast 크레딧을 쓰기 전에 대본부터
        script_check(ep, strict=True)
    take = None
    if voice:
        take = narrate(ep, out_dir / "voice" / key)
        tg = ep.get("tight", (0.32, 0.24))                      # 0.32초 넘는 쉼만 0.24초로 (말 속도는 그대로). 실사 다큐는 숨 쉴 틈을 더 남김
        take = tighten(take, min_gap=tg[0], keep=tg[1])
        if ep.get("breathe"):                                    # 실사 다큐: 문장·비트·장 사이 쉼 되살리기
            take = breathe(take, ep["beats"], *ep["breathe"])
    data, clips = build(ep, take)
    res = {"total": data["total"], "voice": bool(clips)}
    if preview:
        ts = times or [round(b["t0"] + min(1.8, (b["t1"] - b["t0"]) * 0.75), 2) for b in data["beats"]]
        res["png"] = _preview("paper", data, ts, out_dir / "preview" / key)
        if qa:
            res["qa"] = check(data, strict=False, ep=ep)
        return res
    if qa and ep.get("qa", True):                                   # 롱폼·새 편은 렌더 전에 꼭 검사
        res["qa"] = check(data, strict=True, ep=ep)
    stem = ep["file"] + ("" if clips else "_novoice") + ("_edge" if take and take.get("provider") == "edge" else "")
    def texts() -> dict:
        (out_dir / f"{stem}.srt").write_text(srt({"beats": srt_pages(data)}), encoding="utf-8")
        txt = out_dir / f"{ep['yt_title'].rstrip('.')}.txt"
        txt.write_text(real_chapters(ep["desc"], data["beats"]).strip() + "\n", encoding="utf-8")   # 설명칸에 그대로 붙일 내용만 (제목은 파일 이름)
        return {"srt": str(out_dir / f"{stem}.srt"), "txt": str(txt)}

    if redo or resound:                                            # 부분 다시 그리기 (키프레임~키프레임) · 소리만 다시 섞기
        from .render import _frames, redo as _redo
        srcp = Path(src) if src else out_dir / f"{stem}.mp4"
        assert srcp.exists(), f"다시 그릴 완성 영상이 없음: {srcp}"
        fps = 30
        n = _frames(srcp)
        assert -2 <= round(data["total"] * fps) - n <= 5, (   # 조각을 이어 붙이고 소리에 맞춰 끝내면(-shortest) 끝에서 몇 장 짧아짐 (집값 편 4장)
            f"완성 영상({n}프레임)과 지금 시간표({round(data['total'] * fps)}프레임) 길이가 다름 → "
            "대본·목소리가 바뀌었으면 부분 다시 그리기 대신 전체 렌더")
        out = srcp.with_name(srcp.stem.removesuffix("_redo") + "_redo.mp4")
        cur, done = srcp, []
        for rng in (redo or "").split(",") if redo else []:
            a, b = (_sec(x) for x in rng.split("-"))
            r = _redo("paper", data, cur, a, b, out, fps=fps, crf=ep.get("crf", 17), workers=ep.get("workers", 1))
            done.append((round(r["a"], 2), round(r["b"], 2)))
            cur = out
        if resound:
            assert clips, "목소리가 없어 소리를 다시 섞을 수 없음"
            from .pilot import mix
            from .render import put_sound
            wav = mix(data, ep, clips, out.with_suffix(".mix.wav"))
            put_sound(cur, wav, out)
            wav.unlink(missing_ok=True)
            res.update(texts())
        res.update(mp4=str(out), redo=done, resound=resound)
        return res
    mp4 = _render("paper", data, out_dir / f"{stem}.mp4", mood=ep["mood"], voice=clips or None, crf=ep.get("crf", 17),
                  workers=ep.get("workers", 1))                   # 롱폼은 나눠 그리기 (4코어 기준 3갈래)
    res.update(mp4=mp4, **texts())
    return res
