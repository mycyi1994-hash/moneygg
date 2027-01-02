"""경제 롱폼 10편 전기요금 2판(elec · el) 소리 — '기둥이 기울고, 받치면 선다' (음악감독, 2027-01-02, mood 'score', 물건 판 engine "cut").

한 가락: '기우는 네 음' = 다섯째 음 → 반음 위로 밀렸다가 → 제자리 → 으뜸음(시♭–도♭–시♭–미♭). 반음 밀리는 것이 기우는 것.
  s_13(2025년, 기둥이 바로 섬)에서만 그 반음이 온음으로 펴진다(레♭–미♭–레♭–솔♭). 결에서는 다시 반음이고, 끝까지 풀리지 않는다.
배역(자리 = 화면과 같음): 왼쪽 공장 = 돌아가는 오르간(rock_organ, 모터로 도는 소리) · 오른쪽 우리 집 = 피콜로의 낮은 소리(작은 숨).
  정부·국회·법 = 교회 오르간 · 한전의 기둥과 전선 = 쇠로 뜯는 베이스(pick_bass) · 손님들·주주들 = 사람의 콧소리(oohs) · 빚 = 떠는 현(tremolo_strings) · 바깥 = 공기 소리(fx_atmos).
  두 목소리의 높낮이 = 누가 더 내나: 2016년에는 집이 위, 2023년부터 공장이 위. 우리 집 가락은 s_last(8원)에서 한 음 오르고 그 음에 못 박힌다.
조: 미♭단조(기·승) → 솔♭장조(s_13 에서만) → 라♭단조(전) → 시♭단조(결 앞) → 미♭단조(결 끝, 으뜸음에 내려앉지 않음).
  걸음: 기·승·결은 셋씩 흔들리는 12/8(바람에 흔들리는 기둥), 전은 3+3+2 로 달림.
1판(나단조, 스틸드럼·잉글리시 호른·실로폰·프렛리스·아코디언·교회종)과 조·악기·가락·걸음이 모두 다름. 교회 오르간·로터리 오르간·픽 베이스·피콜로·콧소리·공기 소리는 지난 편들에 없던 악기.
음악이 없는 곳: g_hook · g_until~s_alone(바람) · s_leave~s_court(전구) · s_even · s_endday · j_before~j_off(39초, 장소 소리를 하나씩 뺌 → 정적) · j_us~j_april · r_boss~r_notset.
정점: j_off −13 → 말이 끝나면 장소 소리까지 끊김 → j_door 의 첫 낱말 바로 앞에서 쾅(+4)과 함께 음악이 달리기 시작 → j_homes '안 됩니다'에서 뚝 → 말이 끝난 자리에 쇠에 금.

빠르기와 소리 길이는 시각표 eps/data/el_times_2.json(목소리의 낱말 시각)에서 계산함. 목소리나 쉼(pre·breathe)이 바뀌면 한 줄만 다시 돌림:
  python -m shorts.motion.eps._el_sound        → 시각표를 새로 쓰고 구간마다 마디 수를 보여 줌
귀로 들은 것이 아니라 잰 값으로만 확인함 — 확정 전에 사람이 한 번 들을 것.

쓰는 법(elec.py · cutroom.py): SCORE 악보 · MUS 비트 → 구간(바뀌는 비트만) · LEVELS 비트 → dB(음악·효과음·장소 소리에 함께, 목소리는 그대로) · AMB 한 비트에 한 장소 ·
  SHOT_SFX 물건 소리 + 비트 중간에 바뀌거나 비트를 넘어가는 장소 소리. 카드·도장·넘김(옆으로·종이·위로)의 기본 소리는 엔진이 넣으므로 여기 없음.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

from ...media import score as _sc

# ================================================================= 시각표: 비트 → {"t0" 시작, "len" 길이, "end" 말 끝, "w": [[낱말, 초], …]} (초 = 비트 시작부터)
TIMES_FILE = Path(__file__).parent / "data" / "el_times_2.json"
T: dict = json.loads(TIMES_FILE.read_text(encoding="utf-8"))
_norm = lambda s: re.sub(r"[^가-힣0-9A-Za-z]", "", s)                                     # noqa: E731


def _cut(cue) -> tuple[str, float]:
    m = re.match(r"^(.*?)([+-]\d+(?:\.\d+)?)?$", cue)
    return m.group(1), float(m.group(2) or 0)


def _at(beat: str, cue) -> float:
    """초 | "낱말" | "낱말+0.3" | "말끝" | "비트끝" → 비트 시작부터 초."""
    if isinstance(cue, (int, float)):
        return float(cue)
    word, off = _cut(cue)
    b = T[beat]
    if word in ("말끝", "비트끝"):
        return b["end" if word == "말끝" else "len"] + off
    ws, want = [_norm(w) for w, _ in b["w"]], _norm(word)
    hit = next((b["w"][i][1] for i in range(len(ws)) if "".join(ws[i:i + 6]).startswith(want)), None)
    if hit is None:
        print(f"⚠ 시각표에 낱말이 없음: {beat} '{cue}' → python -m shorts.motion.eps._el_sound 로 시각표를 새로 쓰세요")
    return (hit or 0.0) + off


def _abs(beat: str, cue=0) -> float:
    return T[beat]["t0"] + _at(beat, cue)


def _tempo(start: str, beats: float, beat: str, cue=0, lead: float = 0.0) -> float:
    """구간이 start 에서 시작할 때 'beats 번째 박이 (beat, cue) 에 온다' → 빠르기."""
    return round(beats * 60 / (_abs(beat, cue) - T[start]["t0"] - lead), 2)


def _pos(start: str, bpm: float, lead: float = 0.0):
    """(비트, 낱말) → 구간 안의 박."""
    return lambda beat, cue=0: round((_abs(beat, cue) - T[start]["t0"] - lead) * bpm / 60, 3)


# ================================================================= 악보 짓기 도구 (전부 자료만 만듦)
FACT, HOME = ("rock_organ", 34), ("piccolo", 92)                     # 왼쪽 공장 · 오른쪽 우리 집
_flat = lambda prog: [c for ph in prog for c in ph]                                       # noqa: E731
_third = 1 / 3


def _p(inst, notes: list, vel: int, pan: int = 64) -> dict:
    if isinstance(inst, tuple):
        inst, pan = inst
    return {"inst": inst, "theme": [[round(float(b), 3), m, round(float(d), 3)] for b, m, d in sorted(notes, key=lambda e: e[0])], "vel": vel, "pan": pan}


def _free(t: float, rest) -> bool:
    return not any(a <= t < z for a, z in rest)


def _sway(prog: list, up: int = 0, a: float = 0, z: float = 999, rest=(), steps=((0, 0), (2, 1), (3, 2), (5, 1), (6, 0), (8, 2), (9, 1), (11, 2))) -> list:
    """12/8 흔들림: 길게–짧게(박의 첫째와 셋째 알)로 화음 안의 음을 오감."""
    out = []
    for i, c in enumerate(_flat(prog)):
        v = _sc.chord(c)[1]
        out += [(i * 4 + k * _third, v[s % len(v)] + up, 0.5 if k % 3 == 0 else 0.28) for k, s in steps if a <= i * 4 + k * _third < z and _free(i * 4 + k * _third, rest)]
    return out


def _low(prog: list, hits=((0, 2.5), (8 * _third, 1.2)), up: int = 0, a: float = 0, z: float = 999, rest=()) -> list:
    """저음: 마디마다 근음을 hits [(박, 길이)] 에. 홀수 마디의 둘째는 다섯째 음."""
    return [(i * 4 + b, _sc.chord(c)[0] + up + (7 if k % 2 and i % 2 and "b5" not in c else 0), d) for i, c in enumerate(_flat(prog)) for k, (b, d) in enumerate(hits)
            if a <= i * 4 + b < z and _free(i * 4 + b, rest)]


def _hold(prog: list, up: int = 0, a: float = 0, z: float = 999, rest=()) -> list:
    """길게 까는 화음 (a~z 박). z 에서 끊음."""
    return [(i * 4, m + up, round(min(3.95, z - i * 4), 3)) for i, c in enumerate(_flat(prog)) if a <= i * 4 < z and _free(i * 4, rest) for m in _sc.chord(c)[1]]


def _lean(b: float, five, straight: bool = False, s: float = 1.0, last: float = 2.0) -> list:
    """'기우는 네 음': 다섯째 → 반음 위(바로 서면 온음 위) → 다섯째 → 으뜸음(네 반음… 위 으뜸은 다섯째에서 5반음 위)."""
    f = _sc.note(five)
    return [(b, f, 0.9 * s), (b + s, f + (2 if straight else 1), 1.5 * s), (b + 2.67 * s, f, 0.33 * s), (b + 3 * s, f + 5, last * s)]


def _line(at: list, notes: str, d: float | None = None, tail: float = 1.0) -> list:
    """시각마다 음 하나씩 (다음 음까지 이음)."""
    ns = notes.split()
    return [(b, ns[i], d or max(0.1, (at[i + 1] if i + 1 < len(ns) else b + tail) - b - 0.04)) for i, b in enumerate(at[: len(ns)])]


def _sec(bpm: float, prog: list, parts: dict, **kw) -> dict:
    """악기마다 악보 끝에 숨은 짧은 음 하나 — 엔진은 가락이 끝나면 처음부터 다시 연주하므로 길이를 화음 길이와 똑같이 맞춤 (구간이 끝난 뒤라 들리지 않음)."""
    end = 4 * len(_flat(prog))
    for p in parts.values():
        p["theme"] = [e for e in p["theme"] if e[0] < end - 0.2]
        p["theme"].append([end - 0.06, p["theme"][-1][1] if p["theme"] else "E2", 0.05])
    return {"bpm": bpm, "prog": prog, "parts": parts, "drums": "none", **kw}


# ================================================================= 구간: 기
def _letter() -> dict:
    """g_two~g_heater (29초). 아주 낮게 들어옴 → 3마디(바깥, 가장 많이 번 해)에서 넓어짐 → g_cheap 부터 우리 집의 숨 → 난로에서 다시 얇게."""
    bpm = _tempo("g_two", 12, "g_record")
    at = _pos("g_two", bpm)
    P = [["Ebm", "Ebm7", "Bmaj7", "Abm7"], ["Bmaj7", "Ebm7", "Abm9", "Bb7sus4"], ["Ebm7", "Bmaj7", "Bb7sus4", "Bb7sus4"]]
    ch, he = at("g_cheap"), at("g_heater")
    return _sec(bpm, P, {"wire": _p("pick_bass", _low(P, hits=((0, 3.2),), z=12) + _low(P, a=12), 74, 58), "sway": _p("pick_bass", _sway(P, a=12, z=he), 46, 76), "air": _p("fx_atmos", _hold(P, up=12, a=8, z=he), 40),
                         "fact": _p(FACT, _lean(13, "Bb3", last=2.5) + _lean(ch - 4, "Bb3", last=1.5), 50), "home": _p(HOME, _lean(ch + 1, "Bb4", last=3), 62)}, gain=0.62)


def _one() -> dict:
    """g_price (8초). 한 음만 붙듦. 공장 182원에서 왼쪽 높은 음, 집 159원에서 오른쪽 낮은 음. 박 = 초."""
    at = _pos("g_price", 60)
    f, h = at("g_price", "182원을"), at("g_price", "159원을")
    return _sec(60, [["Ebm"] * 4], {"one": _p("contrabass", [(0.1, "Eb2", at("g_price", "비트끝") - 0.2)], 62), "fact": _p(FACT, [(f, "Db5", 1.6)], 70), "home": _p(HOME, [(h, "Bb4", 1.5)], 66)}, gain=0.5)


# ================================================================= 구간: 승
def _rule() -> dict:
    """s_permit~s_oppose (31초). 정부의 오르간. 소장이 떨어질 때 한 박 쉼 → '그해 여름' 두 목소리가 나란히 한 칸씩 오르다 '절반'에서 걸림 → 걸쇠 화음."""
    bpm = _tempo("s_permit", 24, "s_half", "그해")
    at = _pos("s_permit", bpm)
    P = [["Ebm", "Abm7", "Ebm7", "Bmaj7"], ["Abm7", "Db7sus4", "Ebm7", "Bb7sus4"], ["Ebm7", "Ebm7", "Ebm7", "Ebm7"]]
    su, half = at("s_sued"), at("s_half", "절반")
    gap = [(su - 0.3, su + 1.7), (half + 0.25, at("s_oppose", "반대했다는"))]
    n = 6
    climb = [24 + (half - 24) * k / (n - 1) for k in range(n)]
    stop = at("s_oppose", "반대했다는")
    return _sec(bpm, P, {"state": _p("church_organ", _hold(P, up=-12, a=0, z=24, rest=[(4, 5)]) + [(stop, m, 2.5) for m in ("Eb3", "Bb3", "Eb4")], 50, 70), "wire": _p("pick_bass", _low(P, rest=gap, z=stop), 78, 58),
                         "sway": _p("pick_bass", _sway(P, a=8, z=24, rest=gap), 42, 76), "folk": _p("oohs", _lean(at("s_sum", "주주들이") - 1, "Bb3", last=2), 54, 50),
                         "fact": _p(FACT, _line(climb, "Eb4 F4 Gb4 Ab4 Bb4 B4", tail=0.5), 58), "home": _p(HOME, _line(climb, "Gb4 Ab4 Bb4 B4 Db5 D5", tail=0.5), 62)}, gain=0.72)


def _heat() -> dict:
    """s_crowd~s_9860 (28초). 새 구간: 빠른 걸음, 콧소리가 한 겹씩 늘어남(손님들). 집이 공장 위에 있음. 정부의 말에서 얇아졌다가 등본이 쌓이며 촘촘해지고, 마지막 한 장은 거의 안 들림."""
    bpm = _tempo("s_crowd", 24, "s_4h")
    at = _pos("s_crowd", bpm)
    P = [["Abm7", "Abm7", "Db9", "Db9"], ["Bmaj7", "Abm7", "Gbmaj7", "Bb7sus4"], ["Abm7", "Db7sus4", "Abm7", "Db7sus4"], ["Bb7sus4"] * 4]
    re_, pile, top = at("s_reverse"), at("s_9860", "소송에"), at("s_9860", "있었습니다")
    hum = [(b, m, 1.9) for i, b in enumerate((2, 4, 6, 8, 10, 12)) for m in ("Eb4", "Gb4", "Ab4", "B4")[: 1 + i // 2]]
    up = [pile + (top - pile) * (1 - (1 - k / 27) ** 1.7) for k in range(28)]                                       # 점점 촘촘하게
    scale = [_sc.note("Bb2") + o + s for o in (0, 12, 24) for s in (0, 1, 3, 5, 6, 8, 10)] + [_sc.note("Bb5")] * 9
    return _sec(bpm, P, {"folk": _p("oohs", hum + _hold(P, a=12, z=at("s_4h")), 52, 50), "wire": _p("pick_bass", _low(P, hits=((0, 0.9), (5 * _third, 0.6), (8 * _third, 1)), z=pile), 82, 58), "sway": _p("pick_bass", _sway(P, a=4, z=at("s_4h")), 50, 76),
                         "home": _p(HOME, _lean(re_ + 1, "Eb5", last=3), 66), "fact": _p(FACT, _lean(re_ + 1.5, "Eb3", last=2.5), 52), "cool": _p("fx_atmos", _hold(P, up=12, a=24, z=at("s_9860")), 42),
                         "pile": _p("pick_bass", [(b, scale[k], 0.18) for k, b in enumerate(up[:-1])], 66, 70)}, gain=0.8)


def _table() -> dict:
    """s_lunch~s_cut (26초). 공기가 바뀜(깃발). '쓸수록'에서 음이 가파르게 높아지고 '크게 줄이고'에서 거꾸로 내려옴. 정부가 또 깎아 준 자리에서 기둥이 처음 기욺(반음)."""
    bpm = _tempo("s_lunch", 12, "s_6h", "여름")
    at = _pos("s_lunch", bpm)
    P = [["Abm9", "Db7sus4", "Bmaj7", "Db7sus4"], ["Abm7", "Bmaj7", "Bb7sus4", "Abm7"], ["Ebm7", "Ebm7", "Ebm7", "Ebm7"]]
    a, z, d, e = at("s_table", "많이"), at("s_table", "있었는데요"), at("s_cut", "크게"), at("s_cut", "내린")
    steps = "Eb3 F3 Gb3 Ab3 Bb3 B3 Db4 Eb4 F4 Gb4 Ab4 Bb4 Db5 Eb5 Gb5 Bb5"
    up = [a + (z - a) * (1 - (1 - k / 15) ** 1.6) for k in range(16)]
    dn = [d + (e - d) * k / 11 for k in range(12)]
    return _sec(bpm, P, {"state": _p("church_organ", _hold(P, up=-12, a=4, z=a), 44, 70), "air": _p("fx_atmos", _hold(P, up=12, z=8), 46), "wire": _p("pick_bass", _low(P, a=2), 74, 58),
                         "steps": _p("pick_bass", _line(up, steps, d=0.3) + _line(dn, " ".join(steps.split()[::-1][1:13]), d=0.3), 66, 74), "home": _p(HOME, _lean(at("s_6h", "깎아"), "Bb4", last=2) + _lean(at("s_cut", "또") - 1, "Bb4", last=1.5), 58)}, gain=0.72)


def _fuel() -> dict:
    """s_fuel (8.5초). 편에서 가장 깊은 저음이 처음 들어옴. 박 = 초."""
    at = _pos("s_fuel", 60)
    e = at("s_fuel", "비트끝")
    return _sec(60, [["Ebm"] * 4], {"deep": _p("contrabass", [(0.3, "Eb1", 3.2), (3.5, "Eb1", 2.6), (6.1, "D1", e - 6.1)], 96), "deep8": _p("pick_bass", [(0.3, "Eb2", 3), (3.5, "Eb2", 2.5), (6.1, "D2", 2.2)], 66), "wave": _p("tremolo_strings", [(at("s_fuel", "연료값은"), "Bb2", 2), (6.3, "B2", e - 6.3)], 50)}, gain=0.72)


def _burn() -> dict:
    """s_jump~s_35 (11.6초). 한꺼번에 무거워짐: 떠는 현과 낮은 오르간이 셋씩 밀고, 한 칸에 35원부터는 저음 하나만."""
    bpm = _tempo("s_jump", 12, "s_35")
    at = _pos("s_jump", bpm)
    P = [["Ebm", "Ebm", "Bmaj7", "D"], ["Bb7b9", "Bb7b9", "Bb7b9", "Bb7b9"]]
    e = at("s_35")
    grind = [(k * _third, _sc.chord(_flat(P)[int(k * _third // 4)])[0], 0.3) for k in range(int(e * 3)) if k % 3 != 1]
    return _sec(bpm, P, {"grind": _p("pick_bass", grind, 92, 58), "debt": _p("tremolo_strings", _hold(P, up=-12, z=e), 74, 70), "deep": _p("contrabass", _low(P, hits=((0, 3.8),), up=-12, z=e) + [(e, "Bb1", 3.6)], 92),
                         "fact": _p(FACT, _lean(at("s_jump", "확"), "Bb3", last=1.5) + _lean(at("s_jump", "훨씬"), "Bb4", s=0.7, last=1), 72)}, gain=0.98)


def _prop() -> dict:
    """s_prop~s_twice (12.7초). 카드에서는 저음 하나, '빌려서'에서 나무가 괴며 다섯째 음이 밑을 받침. 두 배 = 두 번. 박 = 초."""
    at = _pos("s_prop", 60)
    b, d, e = at("s_prop", "빌려서"), at("s_twice", "두 배"), at("s_twice", "비트끝")
    return _sec(60, [["Ebm"] * 4] * 1, {"low": _p("contrabass", [(0.2, "Eb2", b - 0.3), (b, "Eb2", d - b), (d + 0.5, "Eb2", e - d - 0.5)], 74), "prop": _p("tremolo_strings", [(b, "Bb1", d - b), (b, "Bb2", d - b), (d, "Bb1", e - d), (d + 0.5, "Bb2", e - d - 0.5), (d + 0.5, "F3", e - d - 0.5)], 62, 74),
                                          "wire": _p("pick_bass", [(b, "Eb2", 1.5), (d, "Bb2", 0.45), (d + 0.5, "Eb2", 1.5)] + [(t, "Bb2", 0.6) for t in (b + 1, b + 1.67, b + 2.67)], 84, 58), "home": _p(HOME, _lean(at("s_prop", "우리"), "Bb4", s=0.7, last=1), 54)}, gain=0.72)


def _lone() -> dict:
    """s_600 (9초). 쇠줄 하나만 남음. 기우는 네 음을 세 번 시작하고, 넷째 음은 오지 않음. 박 = 초."""
    at = _pos("s_600", 60)
    a, b = at("s_600", "빌려주겠다는"), at("s_600", "투자자들한테")
    return _sec(60, [["Ebm"] * 4], {"wire": _p("pick_bass", [(0.3, "Eb3", 1.8), (a, "Bb3", .9), (a + .8, "B3", 1.1), (b - .3, "Bb3", 1.2), (at("s_600", "2천억"), "Bb3", .9), (at("s_600", "빌리려"), "B3", 1)], 70, 60)}, gain=0.4)


def _limit() -> dict:
    """s_limit~s_law (14.8초). 얇게. '모자랄수록' 두 음이 반음씩 다가와 좁아지고 사이가 짧아짐 → '늘려'에서 한 번에 벌어짐. 박 = 초."""
    at = _pos("s_limit", 60)
    a, z, w = at("s_shrink", "손해가"), at("s_shrink", "좁아지거든요") + 0.5, at("s_law", "크게")
    k = [a + (z - a) * (1 - (1 - i / 7) ** 1.35) for i in range(8)]
    return _sec(60, [["Ebm"] * 4] * 2, {"law": _p("church_organ", [(at("s_limit", "법으로"), "Eb4", a - at("s_limit", "법으로"))] + [(w, m, 2.2) for m in ("Ab2", "Eb3", "Bb3", "F4")], 46, 70), "up": _p("pick_bass", _line(k, "Ab2 A2 Bb2 B2 C3 Db3 D3 Eb3"), 72, 52),
                                          "down": _p("tremolo_strings", _line(k, "Bb3 A3 Ab3 G3 Gb3 F3 E3 Eb3"), 50, 78), "low": _p("contrabass", [(0.2, "Ab1", a - 0.4), (w, "Ab1", 2.2)], 62)}, gain=0.5)


def _eight() -> dict:
    """s_delay~s_last (15.3초). 우리 집의 숨. 새해에 한 음 오르고, 8원에서 한 음 더 오른 뒤 그 음에 못 박힘. '마지막입니다' 뒤로 집은 소리를 내지 않음."""
    bpm = _tempo("s_delay", 8, "s_delay", "봄이")
    at = _pos("s_delay", bpm)
    P = [["Abm7", "Bmaj7", "Ebm7", "Ebm7"], ["Abm7", "Bb7sus4", "Bb7sus4", "Bb7sus4"]]
    w, last = at("s_last", "8원이"), at("s_last", "마지막입니다")
    return _sec(bpm, P, {"home": _p(HOME, [(at("s_delay", "우리"), "Gb4", 1), (at("s_delay", "한 번"), "Ab4", 2), (w, "Bb4", last - w)] + _line([last], "Bb4", d=0.4), 64), "wire": _p("pick_bass", _low(P, z=last), 74, 58),
                         "sway": _p("pick_bass", _sway(P, a=2, z=at("s_delay", "봄이")) + _sway(P, a=w - 1, z=last), 44, 76), "state": _p("church_organ", _hold(P, up=-12, a=8, z=12), 44, 70)}, gain=0.66)


def _steel() -> dict:
    """s_steel~s_wider (22초). 쇠판이 덧대짐: 왼쪽 공장만 세 번 올라가고(레♭ → 미♭ → 솔♭), 오른쪽은 말이 없음. 셋씩 흔들리던 걸음이 처음으로 반듯해짐."""
    bpm = _tempo("s_steel", 20, "s_burden", "큰")
    at = _pos("s_steel", bpm)
    P = [["Ebm7", "Ebm7", "Bmaj7", "Db"], ["Abm7", "Db", "Bmaj7", "Db"], ["Ebm7", "Bmaj7", "Db", "Db"]]
    w = at("s_wider", "그 차이는")
    stab = lambda b, m: [(b, m, .4), (b + .75, m, .4), (b + 1.5, m, 1.8)]                                     # noqa: E731
    st = [at("s_steel", "큰"), at("s_steel", "작은"), at("s_wider", "공장이")]
    return _sec(bpm, P, {"wire": _p("pick_bass", _low(P, hits=((0, .7), (1.5, .7), (3, .7))), 84, 58), "plate": _p(FACT, sum((stab(b, m) for b, m in zip(st, ("Db4", "Eb4", "Gb4"))), []) + _line([w, w + 1, w + 2], "Ab4 Bb4 Db5", tail=1.2), 74),
                         "cold": _p("pad_choir", _hold(P, a=4, z=12) + _hold(P, a=20), 44, 70), "tick": _p("pick_bass", [(i * .5, _sc.chord(_flat(P)[int(i * .5 // 4)])[1][0] + 12, .2) for i in range(8, 72) if i % 8 in (2, 5, 7)], 46, 76)}, drums="pulse", gain=0.86)


def _stand() -> dict:
    """s_13~s_calm (14초). 저음이 한 겹 걷히고 → '그러자' 기둥이 바로 섬: 반음이 온음으로 펴지며 솔♭장조(편에서 여기 한 번) → 말이 끝나면 라♭/레♭ 위 공중에서 뚝."""
    bpm = _tempo("s_13", 4, "s_13", "그러자")
    at = _pos("s_13", bpm)
    P = [["Abm7/Db", "Gbadd9", "Bmaj7", "Gbadd9"], ["Db7sus4", "Db7sus4", "Db7sus4", "Db7sus4"]]
    return _sec(bpm, P, {"wire": _p("pick_bass", _low(P, hits=((0, 2.5), (8 * _third, 1.2)), a=4), 80, 58), "sway": _p("pick_bass", _sway(P, a=4), 54, 76), "sway8": _p("pick_bass", _sway(P, up=12, a=8), 38, 84), "state": _p("church_organ", _hold(P, a=4, z=12), 46, 70),
                         "fact": _p(FACT, _lean(4.5, "Db4", straight=True, last=3), 62), "home": _p(HOME, _lean(at("s_calm", "우리"), "Db5", straight=True, s=0.6, last=2), 62), "air": _p("fx_atmos", _hold(P, up=12, z=4), 44)}, gain=0.84)


# ================================================================= 구간: 전 (studio = 첫 소리를 '쾅'에 꼭 맞추려고)
LEAD = round(max(0.3, _at("j_door", "그런데") - 0.24), 2)               # 쾅: 첫 낱말 0.24초 앞. 그 앞은 정적
_trs = ((0, .9), (1, .4), (1.5, .9), (2.5, .4), (3, .9), (3.5, .4))     # 3+3+2


def _door() -> dict:
    """j_door~j_dust (30초). 쾅 → 라♭단조, 3+3+2 로 달림. 2마디부터 나무 테, 4마디부터 공장의 오르간, 8마디쯤 위층이 하나 더. j_dust '그런데'에서 반으로 줄어 쇠줄과 북 하나."""
    half = 56
    bpm = _tempo("j_door", half, "j_dust", "그런데", LEAD)
    P = [["Abm", "Abm", "E", "Gb"], ["Abm", "Abm", "E", "Eb7"], ["Abm", "Gb", "E", "Gb"], ["Abm", "Abm", "E", "Eb7"], ["Abm", "Abm", "Abm", "Abm"]]
    ch = _flat(P)
    root = [_sc.chord(c)[0] for c in ch]
    bass = [[i * 4 + b, root[i], d, 96 if b in (0, 1.5, 3) else 62] for i in range(14) for b, d in _trs] + [[i * 4 + b, root[i], 1.2, 78] for i in range(14, 20) for b in (0, 3)]
    org = [[i * 4 + b, m, .35, 84] for i in range(4, 14) for b in (0, 1.5, 3) for m in _sc.chord(ch[i])[1]]
    high = [[b + k, m, d, 80] for b in (32, 40, 48) for k, m, d in ((0, "Eb5", 1.4), (1.5, "E5", 1.4), (3, "Eb5", 1), (4, "Ab5", 3))]           # 기우는 네 음, 빠르게
    pad = [[i * 4, m - 12, 3.9, 70] for i in range(8, 14) for m in _sc.chord(ch[i])[1]]
    hits = [[i * 4 + b, "kick", 92 if b == 0 else 80] for i in range(14) for b in (0, 1.5, 3)] + [[i * 4, "kick", 70] for i in range(14, 20)]
    hits += [[i * 4 + b, "rim", 70] for i in range(2, 14) for b in (1, 2.5)] + [[i * 4 + k * .5, "shaker", 62 if k % 2 == 0 else 44] for i in range(4, 14) for k in range(8)]
    hits += [[i * 4 + b, "congalo", 74] for i in range(8, 14) for b in (2, 3.5)]
    return {"bpm": bpm, "swing": 0, "gain": 1.15, "prog": P, "parts": {"low": {"inst": "pick_bass", "notes": bass, "bus": "pluck", "db": -6}, "wire": {"inst": "pick_bass", "notes": [[b, m + 12, d, v] for b, m, d, v in bass], "bus": "keys", "db": -10, "pan": 58},
            "fact": {"inst": "rock_organ", "notes": org, "bus": "keys", "db": -12, "pan": 34}, "lean": {"inst": "rock_organ", "notes": high, "bus": "glint", "db": -14, "pan": 40}, "state": {"inst": "church_organ", "notes": pad, "bus": "pad", "db": -16}},
            "studio": {"bars": 20, "hits": hits, "kick_db": -7, "top_db": -17, "lead": LEAD, "boom": [[0, 42]], "body": 0.9}}


def _cross() -> dict:
    """j_cross~j_trade (15초). 왼쪽 공장 요금은 한 칸씩 오르고 시장 값(쇠줄)은 내려오다가 '싼'에서 엇갈림 → 자리를 바꾼 채로 반복."""
    bpm = _tempo("j_cross", 16, "j_cross", "싼")
    at = _pos("j_cross", bpm)
    P = [["Abm7", "Abm7", "E", "Gb"], ["Abm7", "E", "Abm7", "E"], ["Gb", "Gb", "Gb", "Gb"]]
    a = at("j_cross", "그러다")
    k = [a + (16 - a) * i / 5 for i in range(6)] + [18, 20, 22, 24, 26, 28]
    return _sec(bpm, P, {"fact": _p(FACT, [(0, "Eb4", 3.5), (4, "Eb4", a - 4.2)] + _line(k, "Eb4 F4 Gb4 Ab4 Bb4 Eb5 Db5 Eb5 Db5 Eb5 Db5 Eb5", tail=2), 70), "market": _p("pick_bass", [(1.5, "Ab4", .8), (3, "Ab4", .8), (5.5, "Ab4", .8)] + _line(k, "Ab4 Gb4 F4 Eb4 Db4 Ab3 B3 Ab3 B3 Ab3 B3 Ab3", tail=2), 82, 90),
                         "wire": _p("pick_bass", _low(P, hits=((0, 1.2), (1.5, 1.2), (3, .8))), 80, 58), "cold": _p("pad_choir", _hold(P, a=16), 42, 70)}, drums="pulse", gain=0.9)


def _queue() -> dict:
    """j_sill~j_queue (18초). 문턱이 낮은 반음으로 갈리며 올라오고 → 줄을 서자 북이 촘촘해지다가 '스무 곳'에서 북을 비움(종이 꽂히는 소리 스무 번이 대신함)."""
    top = 40
    bpm = _tempo("j_sill", top, "j_queue", "스무", 0.2)
    at = _pos("j_sill", bpm, 0.2)
    q = at("j_queue")
    P = [["Abm", "Abm", "A", "A"], ["Abm", "Abm", "E", "Gb"], ["Abm", "Abm", "Abm", "Abm"]]
    ch = _flat(P)
    root = [_sc.chord(c)[0] for c in ch]
    bass = [[i * 4 + b, root[i], d, 92 if b in (0, 1.5, 3) else 60] for i in range(10) for b, d in _trs if i >= 7 or b in (0, 1.5, 3)] + [[top, root[10], 3.5, 96]]
    sill = [[0, "Ab2", 7.5, 84], [8, "A2", 7.5, 90], [16, "Bb2", 5.8, 92], [22, "B2", q - 22.2, 96]]
    org = [[i * 4 + b, m, .35, 84] for i in range(7, 10) for b in (0, 1.5, 3) for m in _sc.chord(ch[i])[1]] + [[top, m, 2.5, 90] for m in ("Eb4", "Ab4", "Eb5")]
    hits = [[i * 4 + b, "kick", 86] for i in range(10) for b in (0, 1.5, 3)] + [[i * 4 + b, "rim", 66] for i in range(3, 7) for b in (1, 2.5)] + [[round(q + k * .25, 3), "rim", min(96, 48 + k)] for k in range(int((top - q) * 4))] + [[top, "kick", 96]]
    hits += [[i * 4 + k * .5, "shaker", 62 if k % 2 == 0 else 44] for i in range(4, 10) for k in range(8)]
    return {"bpm": bpm, "swing": 0, "gain": 1.02, "prog": P, "parts": {"low": {"inst": "pick_bass", "notes": bass, "bus": "pluck", "db": -6}, "wire": {"inst": "pick_bass", "notes": [[b, m + 12, d, v] for b, m, d, v in bass], "bus": "keys", "db": -11, "pan": 58},
            "sill": {"inst": "tremolo_strings", "notes": sill, "bus": "bow", "db": -13}, "fact": {"inst": "rock_organ", "notes": org, "bus": "keys", "db": -11, "pan": 34}},
            "studio": {"bars": 12, "hits": hits, "kick_db": -7, "top_db": -17, "lead": 0.2}}


def _wide() -> dict:
    """j_29~j_homes (11.6초). 북이 빠지고 넓은 공기만. 29퍼센트에서 위쪽이 열리고, 집 쪽 숨이 한 번 → '안 됩니다'에서 뚝. 박 = 초."""
    at = _pos("j_29", 60)
    o, h, e = at("j_29", "29퍼센트를"), at("j_homes", "집에서"), at("j_homes", "안 됩니다")
    return _sec(60, [["Abm"] * 4] * 1, {"air": _p("fx_atmos", [(0.1, m, o - 0.2) for m in ("Eb4", "Ab4", "B4")] + [(o, m, e - o) for m in ("Eb4", "Gb4", "Bb4", "Eb5")], 62), "low": _p("contrabass", [(0.1, "Ab1", o - 0.2), (o, "E2", e - o)], 70),
                                          "choir": _p("pad_choir", [(o, m, e - o) for m in ("B3", "E4", "Gb4")], 56, 70), "home": _p(HOME, [(h, "Eb5", .9), (h + .9, "E5", e - h - 0.9)], 60)}, gain=0.66)


def _blue() -> dict:
    """j_nine~j_bear (24초). 왼쪽 공장이 처음으로 내려옴. j_less 에서 규칙적인 걸음에 한 박이 빠지고, 다가오던 낮은 음이 '아니라고'에서 물러남. 끝은 반음만 살짝."""
    bpm = _tempo("j_nine", 16, "j_less")
    at = _pos("j_nine", bpm)
    P = [["Abm7", "E", "Abm7", "Bbm7"], ["Gbmaj7", "Ebm7", "Abm7", "Bbm7"], ["Ebm7", "Bb7sus4", "Bb7sus4", "Bb7sus4"]]
    d, n, sh, no, be = at("j_nine", "내리는"), at("j_nine", "9원입니다"), at("j_less"), at("j_less", "아니라고"), at("j_bear")
    come = [sh + 6 + k for k in range(int(no - sh - 6))]
    return _sec(bpm, P, {"fact": _p(FACT, [(1, "Eb5", 3), (4.5, "Eb5", d - 4.8)] + _line([d + (n - d) * k / 4 for k in range(5)], "Eb5 Db5 B4 Ab4 Gb4", tail=3), 62), "wire": _p("pick_bass", [e for e in _low(P, hits=((0, .8), (1, .8), (2, .8), (3, .8)), z=be) if not (e[0] >= sh and e[0] % 4 == 2)], 74, 58),
                         "come": _p("contrabass", _line(come, "Eb2 E2 F2 Gb2 G2 Ab2 A2", tail=0.8) + [(no, "Eb2", 3)], 72), "air": _p("fx_atmos", _hold(P, up=12, a=4, z=be), 40), "lean": _p("tremolo_strings", [(be + 1, "Bb2", 1.5), (be + 2.5, "B2", 1.6), (be + 4.1, "Bb2", 3)], 46, 70)}, gain=0.66)


# ================================================================= 구간: 결
def _short() -> dict:
    """r_short~r_tower (14.4초), 시♭단조. 첫 편지의 가락이 낮은 조로 돌아옴. 봉투 둘 다음에 늦게 온 음 하나."""
    bpm = _tempo("r_short", 4, "r_hand")
    at = _pos("r_short", bpm)
    P = [["Bbm", "Gbmaj7", "Bbm7", "Ebm7"], ["F7sus4", "Bbm7", "Bbm7", "Bbm7"]]
    h = at("r_hand")
    return _sec(bpm, P, {"wire": _p("pick_bass", _low(P, hits=((0, 2.5), (8 * _third, 1.2))), 78, 58), "sway": _p("pick_bass", _sway(P, a=4, z=at("r_tower")), 46, 76), "fact": _p(FACT, _lean(h + 0.5, "F3", last=1.5) + [(at("r_hand", "공장"), "Db4", 1.5)], 54), "debt": _p("tremolo_strings", _hold(P, up=-12, z=5), 44, 70),
                         "air": _p("fx_atmos", _hold(P, up=12, a=h), 40)}, gain=0.62)


def _pit() -> dict:
    """r_hole~r_36 (13.6초). 땅속으로: 낮은 줄이 반음씩 내려가고, 흙이 멈춘 뒤에는 빈 다섯 번째 음만. 박 = 초."""
    at = _pos("r_hole", 60)
    a, z, s, e = at("r_hole", "연료값이"), at("r_36", "보도에"), at("r_36", "적자가"), at("r_36", "비트끝")
    k = [a + (z - a) * i / 7 for i in range(8)]
    return _sec(60, [["Bbm"] * 4], {"down": _p("contrabass", [(0.2, "Bb2", a - 0.3)] + _line(k, "Bb2 A2 Ab2 G2 Gb2 F2 E2 Eb2", tail=s - z), 82), "down8": _p("pick_bass", _line(k, "Bb3 A3 Ab3 G3 Gb3 F3 E3 Eb3", tail=1.5), 62, 58),
                                      "hollow": _p("church_organ", [(s, "Bb2", e - s), (s, "F3", e - s)], 44, 70), "why": _p(HOME, [(at("r_hole", "왜"), "F5", .8), (at("r_hole", "왜") + .9, "Gb5", 1.2)], 50)}, gain=0.66)


def _over() -> dict:
    """r_more~r_stop (24초). 승의 떠는 현이 돌아옴. '12월 말이거든요' 뒤 반 박 비움 → 낮은 음이 나무를 따라가다 '19조'에서 표시를 지나며 어긋남 → 막힌 채로."""
    bpm = _tempo("r_more", 16, "r_19", "한도를")
    at = _pos("r_more", bpm)
    P = [["Bbm7", "Gbmaj7", "Ebm7", "F7sus4"], ["Gbmaj7", "Gb", "Gb", "Gb"], ["F7b9", "F7b9", "F7b9", "F7b9"]]
    nt, d, s, e = at("r_note", "그날이"), at("r_19"), at("r_19", "19조"), at("r_so")
    hush = [(at("r_note", "말이거든요") + 0.7, nt)]
    return _sec(bpm, P, {"debt": _p("tremolo_strings", _hold(P, up=-12, z=d, rest=hush) + [(s, "B2", e - s)], 52, 74), "wire": _p("pick_bass", _low(P, hits=((0, 2.5), (8 * _third, 1)), z=d, rest=hush), 74, 58), "law": _p("church_organ", [(at("r_note", "국회가"), m, max(.5, hush[0][0] - at("r_note", "국회가"))) for m in ("Bb3", "Eb4", "F4")], 42, 70),
                         "walk": _p("contrabass", _line([d, d + (s - d) * .3, d + (s - d) * .55, d + (s - d) * .8, s], "Gb1 Ab1 Bb1 B1 C2", tail=e - s), 88), "drop": _p("pick_bass", [(at("r_note", "예전으로"), "Gb2", 2)], 92), "sour": _p(FACT, [(s, "F4", e - s - 1), (s, "Gb4", e - s - 1)], 36)}, gain=0.72)


def _fit() -> dict:
    """r_so~r_avg (19초). 첫 장면의 까닭이 풀림: 미♭ 위에 다섯째 음이 딱 맞물림 → 어긋난 음이 제자리로 → r_avg 에서 맞물렸던 것이 거꾸로 하나씩 빠지고 빈 봉투. 박 = 초."""
    at = _pos("r_so", 60)
    f, v, a, e = at("r_so", "그만큼"), at("r_vice"), at("r_avg", "들어오지"), at("r_avg", "두 회사가")
    return _sec(60, [["Ebm"] * 4, ["Ebm"] * 4], {"low": _p("contrabass", [(0.3, "Bb1", f - 0.4), (f, "Eb2", a - f)], 74), "prop": _p("church_organ", [(f, "Bb2", a + 0.5 - f), (f, "Gb3", a - f), (v + 1, "Bb3", a - 0.5 - v)], 46, 70),
                                                 "wire": _p("pick_bass", _lean(0.5, "Bb3", s=0.8, last=1.3) + [(f, "Eb2", 2)] + [(f + k * _third, m, .4) for k, m in zip((2, 3, 5, 6, 8, 9, 11, 12, 14, 15, 17, 18), ("Bb3", "Gb3", "Db4") * 4)] + _line([a, a + .45, a + .9, a + 1.35], "Eb4 Bb3 B3 Bb3", tail=e - a - 1.35), 74, 60),
                                                 "home": _p(HOME, [(v + 1, "F5", .9), (v + 2, "Eb5", 1.5)], 46)}, gain=0.74)


def _days() -> dict:
    """r_twice~r_plan (23초), 마지막 구간의 시작. 동그라미 둘 = 두 음 · 상반기 여섯 칸 = 낮은 음 여섯 · 빈칸이 깜빡임 = 낮은 음이 띄엄띄엄. 답 대신 시♭7sus 에 걸어 둠."""
    bpm = _tempo("r_twice", 8, "r_first")
    at = _pos("r_twice", bpm)
    P = [["Ebm7", "Bmaj7", "Abm7", "Ebm7"], ["Bmaj7", "Bb7sus4", "Abm7", "Bb7sus4"], ["Bb7sus4"] * 4]
    two, six, blank, me = at("r_twice", "두 번"), at("r_first", "상반기입니다"), at("r_plan", "어느"), at("r_plan", "우리")
    return _sec(bpm, P, {"wire": _p("pick_bass", _low(P, hits=((0, 2.2),), a=2, z=six) + _low(P, a=12, z=blank) + [(blank + k * 1.5, "Bb1", .5) for k in range(4)], 74, 58), "home": _p(HOME, [(two, "Bb4", .6), (two + .7, "B4", 1.2)] + _lean(me - 0.5, "Bb4", s=0.8, last=1.5), 58),
                         "six": _p("pick_bass", [(six + k * .33, m, .4) for k, m in enumerate("Eb2 F2 Gb2 Ab2 Bb2 B2".split())], 78, 50), "state": _p("church_organ", _hold(P, up=-12, a=12, z=blank), 42, 70), "sway": _p("pick_bass", _sway(P, a=4, z=8) + _sway(P, a=14, z=blank), 42, 76)}, gain=0.64)


def _date() -> dict:
    """r_second~r_news (15.4초). 얇게. '뉴스에서는'에서 짧은 두 음(시♭ → 도♭, 기우는 반음)을 새로 지어 울림 — 다음에 뉴스에서 들으면 떠오르게. 박 = 초."""
    at = _pos("r_second", 60)
    n, h = at("r_news", "뉴스에서는"), at("r_news", "그 말이")
    chime = lambda b: [(b - .5, "Bb4", .22), (b - .25, "B4", .9)]                                                # noqa: E731
    return _sec(60, [["Ebm"] * 4] * 2, {"chime": _p("rock_organ", chime(n) + chime(h), 66), "chime8": _p("piccolo", [(b, _sc.note(m) + 12, d) for b, m, d in chime(n) + chime(h)], 58), "low": _p("contrabass", [(0.3, "B1", 4.5), (5.3, "Ab1", n - 5.9), (n, "Eb2", at("r_maybe") - n)], 62),
                                          "wire": _p("pick_bass", [(0.6 + k * 2.1, m, 1.2) for k, m in enumerate("B2 Gb3 Ab2 Eb3".split())] + [(n + k * 1.4, m, .9) for k, m in enumerate("Eb3 Bb3 Gb3 Db4 Bb3".split())], 58, 58)}, gain=0.46)


def _sea() -> dict:
    """r_maybe~r_interest (19초). 승의 깊은 저음이 짧게 되풀이 → 밤낮이 바뀌는 셋씩 걸음, 이자처럼 멈추지 않음."""
    bpm = _tempo("r_maybe", 12, "r_interest", "그렇게")
    at = _pos("r_maybe", bpm)
    P = [["Ebm", "Ebm", "Bmaj7", "Ebm7"], ["Abm7", "Bb7sus4", "Bb7sus4", "Bb7sus4"]]
    w, i = at("r_maybe", "지난해"), at("r_interest", "그렇게")
    return _sec(bpm, P, {"deep": _p("contrabass", [(w, "Eb1", 2), (w + 2.2, "D1", 1.5)] + _low(P, hits=((0, 3.6),), a=i), 90), "wire": _p("pick_bass", _low(P, hits=((0, 2.5),), a=1, z=w) + [(i + k * _third, _sc.chord(_flat(P)[int((i + k * _third) // 4)])[1][k % 3] - 12, .25) for k in range(60) if k % 3 != 1 and i + k * _third < 31], 66, 58),
                         "debt": _p("tremolo_strings", [(w, "Bb2", 2), (w + 2.2, "B2", i - w - 2.4)] + _hold(P, up=-12, a=i), 48, 74), "home": _p(HOME, _lean(at("r_maybe", "미뤄질") - 0.5, "Bb4", s=0.5, last=1), 46)}, gain=0.66)


def _count() -> dict:
    """r_home~r_3000 (12초). 한 칸의 음이 빗소리처럼 쏟아지다 '332칸'에서 멈춤 → 천 원짜리 셋 = 음 셋, 부풀리지 않음. 박 = 초."""
    at = _pos("r_home", 60)
    a, z = at("r_home", "네 식구가"), at("r_home", "쓰는")
    t3 = at("r_3000", "3천")
    rain = [(a + (z - a) * k / 30, ("Bb4", "Db5", "Eb5", "Gb4", "Ab5", "F5", "Bb5")[(k * 3) % 7], .12) for k in range(30)]
    return _sec(60, [["Ebm"] * 4], {"rain": _p("pick_bass", rain, 54, 76), "low": _p("contrabass", [(0.3, "B1", a - 0.4), (a, "Ab1", z - a), (z, "Bb1", t3 - z)], 62), "home": _p(HOME, [(1.4, "Gb4", 1), (2.5, "F4", 1.3)] + [(t3 - 0.1 + k * .45, m, .4) for k, m in enumerate(("Bb4", "B4", "Bb4"))], 56)}, gain=0.5)


def _last() -> dict:
    """r_ask (7.4초). 시♭ 하나로 남음 — 으뜸음에 내려앉지 않음. 질문이 끝나기 전에 빠지고 바람만. 박 = 초."""
    e = _pos("r_ask", 60)("r_ask", "생각하세요")
    return _sec(60, [["Ebm"] * 4], {"one": _p(HOME, [(0.1, "Bb4", e)], 58), "air": _p("fx_atmos", [(0.1, "Bb3", e + 0.3)], 52)}, gain=0.4)


SCORE = {"default": "letter", "fx": "cc0", "sections": {f.__name__[1:]: f() for f in (_letter, _one, _rule, _heat, _table, _fuel, _burn, _prop, _lone, _limit, _eight, _steel, _stand, _door, _cross, _queue, _wide, _blue, _short, _pit, _over, _fit, _days, _date, _sea, _count, _last)}}

# ---------------------------------------------------------------- 비트 → 음악 구간. 바뀌는 비트만 적음 (적힌 비트마다 그 구간을 1마디부터 새로 연주). "stop" = 음악 없음
MUS = {
    "g_hook": "stop", "g_two": "letter", "g_price": "one", "g_until": "stop",
    "s_permit": "rule", "s_leave": "stop", "s_crowd": "heat", "s_lunch": "table", "s_fuel": "fuel", "s_jump": "burn", "s_prop": "prop", "s_600": "lone", "s_even": "stop",
    "s_limit": "limit", "s_endday": "stop", "s_delay": "eight", "s_steel": "steel", "s_13": "stand",
    "j_before": "stop", "j_door": "door", "j_cross": "cross", "j_sill": "queue", "j_29": "wide", "j_us": "stop", "j_nine": "blue",
    "r_short": "short", "r_hole": "pit", "r_more": "over", "r_so": "fit", "r_boss": "stop", "r_twice": "days", "r_second": "date", "r_maybe": "sea", "r_home": "count", "r_ask": "last",
}

# ---------------------------------------------------------------- 비트 음량 (dB). 음악·효과음·장소 소리에 함께 걸림. 정점 앞 −13 → 정점 +4
LEVELS = {
    "g_hook": 1.0, "g_two": -3.0, "g_empty": -3.0, "g_record": 0.0, "g_cheap": -2.5, "g_heater": -2.0, "g_price": 0.5, "g_until": -4.0,
    "s_alone": -3.0, "s_permit": -1.5, "s_sued": -1.0, "s_sum": 0.0, "s_half": 0.0, "s_oppose": -0.5, "s_leave": -6.0, "s_court": -5.0, "s_crowd": 0.0, "s_reverse": 0.5, "s_4h": -1.5, "s_9860": 1.0,
    "s_lunch": -3.0, "s_6h": -0.5, "s_table": 0.0, "s_cut": 0.0, "s_fuel": 0.5, "s_jump": 3.0, "s_35": -1.0, "s_prop": 0.5, "s_twice": 1.0, "s_600": -4.0, "s_even": -9.0, "s_limit": -3.0, "s_shrink": -2.0, "s_law": -1.0,
    "s_endday": -7.0, "s_delay": -2.0, "s_last": -1.0, "s_steel": 1.5, "s_burden": 0.5, "s_wider": 1.5, "s_13": 1.5, "s_calm": 0.0,
    "j_before": -7.0, "j_donghae": -5.0, "j_eleven": -4.0, "j_cause": -3.0, "j_off": -13.0, "j_door": 4.0, "j_allowed": 2.5, "j_skip": 1.0, "j_dust": -1.0, "j_cross": 1.0, "j_trade": 1.5, "j_sill": 1.0, "j_noback": 1.5, "j_queue": 3.5,
    "j_29": -2.0, "j_homes": -1.0, "j_us": -7.0, "j_bill": -4.5, "j_expert": -5.0, "j_april": -5.0, "j_nine": -1.0, "j_less": -2.5, "j_bear": -4.0,
    "r_short": -2.0, "r_hand": -2.0, "r_tower": 0.5, "r_hole": -1.0, "r_36": 1.0, "r_more": -2.0, "r_note": -1.0, "r_19": 1.0, "r_stop": -0.5, "r_so": 1.5, "r_vice": -0.5, "r_avg": -3.0,
    "r_boss": -6.0, "r_notset": -8.0, "r_twice": -2.0, "r_first": -1.5, "r_plan": -2.5, "r_second": -3.5, "r_news": -1.5, "r_maybe": -0.5, "r_interest": 0.0, "r_home": -3.0, "r_3000": -3.5, "r_ask": -4.0,
}

# ---------------------------------------------------------------- 장소 소리
# 세기 1.0 으로 깔았을 때의 크기(LUFS)를 이름·다듬기마다 재서(2027-01-02) 모두 −28 로 맞춘 뒤, 표의 dB 만큼 더함 → 표의 dB = 곧 들리는 크기 차이.
PLACE = {                                                           # 이름: (소리, 세기 1 의 LUFS, 다듬기)
    "바람": ("camp", -17.4, {"lp": 900}), "높은바람": ("camp", -17.4, {"hp": 250, "lp": 2200}), "방": ("room", -14.3, {}), "전기": ("server", -13.7, {"lp": 800}), "전선": ("server", -13.9, {"lp": 420}),
    "공장": ("mill", -10.2, {"clip": 1}), "먼공장": ("mill", -16.6, {"clip": 1, "lp": 700}), "기계": ("machine", -8.8, {}), "모터": ("machine", -14.2, {"lp": 900}), "울림": ("machine", -16.4, {"lp": 400}),
    "불": ("fire", -15.7, {}), "숯불": ("fire", -18.5, {"lp": 1200}), "거리": ("street", -12.6, {"clip": 1, "from": 13.0}), "새": ("birds", -12.0, {}), "밤": ("night", -12.8, {}), "밤도시": ("citynight", -13.6, {}),
    "항구": ("harbor", -14.5, {}), "물결": ("riverside", -14.3, {}), "사람들": ("bank", -16.3, {"clip": 2, "hp": 160}), "회의장": ("hall", -28.7, {}), "비": ("rain", -18.0, {"clip": 2, "from": 18.0}), "시계": ("clock", -19.3, {"clip": 1, "lp": 1500, "from": 0.0}),
}
TAIL = 0.5                                                          # 엔진이 dur 뒤로 0.5초를 더 깔고 그 끝에서 사라짐 → 표의 끝이 진짜 끝이 되게 뺌


def _g(place: str, db: float) -> float:
    return round(10 ** ((-28.0 + db - PLACE[place][1]) / 20), 4)


# 한 비트 = 한 장소인 곳 (다듬기 없이 이름만 받음)
AMB = {k: (PLACE[p][0], _g(p, db)) for k, p, db in (
    ("s_sum", "방", -2), ("s_9860", "방", -1), ("s_table", "방", -2), ("s_delay", "새", 1), ("s_limit", "방", -3), ("s_law", "방", -2), ("j_bill", "사람들", 0), ("j_expert", "밤도시", 4), ("r_hand", "방", -1), ("r_first", "방", -1), ("r_3000", "방", 0))}
# 비트 중간에 바뀌거나 비트를 넘어가는 곳: (비트, 시작 초 또는 "낱말", 끝 = 초 · "낱말" · "비트끝" · (다른 비트, 시각), 장소, dB, 더 다듬기)
_ROWS = [
    # 기
    ("g_hook", 0.0, "비트끝", "바람", 5, {"fi": 0.05, "fo": 0.2}), ("g_hook", 0.0, "비트끝", "높은바람", 1, {"fi": 0.05, "fo": 0.2}),                         # 편의 첫 소리: 전봇대 꼭대기의 바람
    ("g_two", -0.1, ("g_empty", "비트끝"), "방", 0, {"fi": 0.2, "fo": 0.2}), ("g_two", -0.2, 2.6, "바람", -2, {"lp": 420, "fi": 0.05, "fo": 1.8}),             # 바람이 창밖으로 물러남
    ("g_record", 0.0, "손님한테", "바람", 3, {"fi": 0.1, "fo": 0.2}), ("g_record", 0.0, "손님한테", "모터", 3, {"fi": 0.3, "fo": 0.2}), ("g_record", "손님한테", "비트끝", "바람", 4, {"fi": 0.1, "fo": 0.2}),     # 작업차 팔
    ("g_cheap", 0.0, "비트끝", "밤", 2, {"fi": 0.2, "fo": 0.3}), ("g_heater", 0.0, "비트끝", "방", -1, {"fi": 0.1, "fo": 0.2}), ("g_heater", "전기난로를", "칸이라고+0.1", "전기", 6, {"fi": 0.9, "fo": 0.1}),
    ("g_price", "공장은-0.05", "집은-0.05", "공장", 6, {"fi": 0.03, "fo": 0.03}), ("g_price", "공장은-0.05", "집은-0.05", "울림", 4, {"fi": 0.03, "fo": 0.03}), ("g_price", "집은", "비트끝", "방", -4, {"fi": 0.2, "fo": 0.3}),       # 공장 울림이 뚝 끊기고 집 안의 고요
    ("g_until", -0.2, ("s_permit", 0.2), "바람", 7, {"fi": 0.3, "fo": 0.4}), ("g_until", "이 값에", ("s_alone", "혼자"), "높은바람", 2, {"fi": 0.6, "fo": 0.5}),                                  # 기에서 승으로 바람은 끊기지 않음
    # 승
    ("s_permit", "전기요금을-0.2", "비트끝", "새", -1, {"fi": 0.2, "fo": 0.2}), ("s_permit", "전기요금을-0.2", "비트끝", "거리", -1, {"fi": 0.3, "fo": 0.2, "lp": 1600}),
    ("s_sued", "2011년-0.1", "비트끝", "전선", 3, {"fi": 0.2, "fo": 0.2, "hp": 110}), ("s_half", 0.0, "그해", "방", -1, {"fi": 0.2, "fo": 0.1}), ("s_half", "그해", ("s_oppose", "비트끝"), "울림", 0, {"fi": 0.2, "fo": 0.2}),     # 요금 상자 속
    ("s_leave", 0.0, "사장은-0.05", "전기", 9, {"fi": 0.15, "fo": 0.08, "hp": 110}), ("s_leave", "사장은-0.05", ("s_court", "비트끝"), "방", 5, {"fi": 0.1, "fo": 0.3}),                                       # 전구가 우는 소리만
    ("s_crowd", 0.0, "2016년", "거리", 2, {"fi": 0.1, "fo": 0.2, "lp": 2400}), ("s_crowd", 0.0, "2016년", "새", 1, {"fi": 0.1, "fo": 0.2}), ("s_crowd", "2016년", "비트끝", "방", -1, {"fi": 0.1, "fo": 0.2}), ("s_reverse", 0.0, "비트끝", "울림", 1, {"fi": 0.1, "fo": 0.2}),
    ("s_4h", 0.0, "거실", "전기", 7, {"fi": 0.1, "fo": 0.1}), ("s_4h", 0.0, "거실", "새", 4, {"fi": 0.1, "fo": 0.1}), ("s_4h", "거실", "나오지+0.35", "전기", 3, {"fi": 0.1, "fo": 0.3, "hp": 110}), ("s_4h", "나오지+0.3", "비트끝", "새", 4, {"fi": 0.4, "fo": 0.05}),     # 여름 바깥 → 에어컨 → 꺼지고 다시 바깥
    ("s_lunch", 0.0, "집에서", "높은바람", 6, {"fi": 0.05, "fo": 0.1}), ("s_lunch", "집에서", "비트끝", "사람들", 3, {"fi": 0.15, "fo": 0.2}), ("s_6h", 0.0, "여름", "시계", 6, {"fi": 0.05, "fo": 0.05}), ("s_6h", "여름", "비트끝", "울림", 1, {"fi": 0.1, "fo": 0.2}),
    ("s_cut", "정부가", "비트끝", "바람", 3, {"fi": 0.3, "fo": 0.2}),
    ("s_fuel", 0.0, "그 연료는", "울림", 9, {"fi": 0.1, "fo": 0.3}), ("s_fuel", 0.0, "그 연료는", "공장", 0, {"fi": 0.1, "fo": 0.3}), ("s_fuel", "그 연료는", "비트끝", "물결", 5, {"fi": 0.2, "fo": 0.1}), ("s_fuel", "그 연료는", "비트끝", "항구", 2, {"fi": 0.2, "fo": 0.1}),
    ("s_jump", 0.0, "그해에도", "불", 9, {"fi": 0.15, "fo": 0.15, "env": [(0, .5), (2.2, .8), (2.5, 1.3), (4, 1.3)]}), ("s_jump", "그해에도", "비트끝", "바람", 6, {"fi": 0.1, "fo": 0.1}), ("s_35", -0.1, "비트끝", "비", 5, {"fi": 0.1, "fo": 0.3}),
    ("s_prop", "그 손해가-0.2", "빌려서", "바람", 4, {"fi": 0.2, "fo": 0.04}), ("s_twice", 0.0, "비트끝", "바람", -1, {"fi": 0.3, "fo": 0.2}), ("s_600", -0.1, "투자자들한테", "높은바람", 6, {"fi": 0.3, "fo": 0.2}), ("s_600", -0.1, "투자자들한테", "밤도시", 0, {"fi": 0.3, "fo": 0.2, "lp": 900}), ("s_600", "투자자들한테", "비트끝", "방", -1, {"fi": 0.1, "fo": 0.2}),
    ("s_even", 0.0, "돈 떼일", "방", 6, {"fi": 0.3, "fo": 0.3, "lp": 500}), ("s_even", "돈 떼일", "비트끝", "밤", 5, {"fi": 0.3, "fo": 0.3}),                                                                          # 둘째로 조용함
    ("s_endday", 0.0, "비트끝", "방", 5, {"fi": 0.2, "fo": 0.3}), ("s_last", 0.0, "비트끝", "울림", -1, {"fi": 0.1, "fo": 0.2}),
    ("s_steel", 0.0, "그해가", "항구", 5, {"fi": 0.1, "fo": 0.1}), ("s_steel", 0.0, "그해가", "먼공장", 4, {"fi": 0.1, "fo": 0.1}), ("s_steel", "그해가", "비트끝", "먼공장", 1, {"fi": 0.2, "fo": 0.2}),
    ("s_burden", 0.0, "큰 기업은-0.06", "불", 5, {"fi": 0.1, "fo": 0.03, "hp": 900}), ("s_burden", "큰 기업은-0.06", "비트끝", "공장", 5, {"fi": 0.03, "fo": 0.2}), ("s_burden", "큰 기업은-0.06", "비트끝", "울림", 5, {"fi": 0.03, "fo": 0.2}),          # 지글거림 → 공장
    ("s_wider", 0.0, "그 차이는", "불", 6, {"fi": 0.1, "fo": 0.1, "hp": 1800, "env": [(0, .4), (1.6, 1.2), (3, .5), (4.6, 1.3), (5.9, .4)]}), ("s_wider", 0.0, "그 차이는", "공장", 2, {"fi": 0.1, "fo": 0.1}), ("s_wider", "그 차이는", "비트끝", "울림", 1, {"fi": 0.1, "fo": 0.1}),
    ("s_13", 0.0, "그러자", "울림", 6, {"fi": 0.1, "fo": 0.4, "env": [(0, 1.2), (2.6, 1.0), (4, .4)]}), ("s_13", "그러자", "비트끝", "새", 0, {"fi": 0.3, "fo": 0.3}), ("s_calm", 0.0, "말끝", "밤", 2, {"fi": 0.2, "fo": 0.1}),
    # 전: 음악 없이 장소 소리만 → 하나씩 빠짐 → 정적
    ("j_before", 0.3, "비트끝", "울림", 7, {"fi": 1.0, "fo": 0.3}), ("j_donghae", "강원도-0.3", "이 가마는", "물결", 6, {"fi": 0.3, "fo": 0.3}), ("j_donghae", "강원도-0.3", "이 가마는", "높은바람", 3, {"fi": 0.3, "fo": 0.3}),
    ("j_donghae", "이 가마는", "비트끝", "전기", 9, {"fi": 1.6, "fo": 0.3, "env": [(0, .3), (2.2, .6), (3.2, 1.5), (4, 1.5)]}), ("j_eleven", 0.0, "3년 전만", "숯불", 5, {"fi": 0.2, "fo": 0.2}), ("j_eleven", 0.0, "3년 전만", "전선", 2, {"fi": 0.2, "fo": 0.2}),
    ("j_eleven", "3년 전만", "비트끝-0.05", "불", 9, {"fi": 0.5, "fo": 0.02, "env": [(0, .4), (1.6, 1.4), (3, 1.4)]}), ("j_eleven", "3년 전만", "비트끝-0.05", "전기", 9, {"fi": 0.5, "fo": 0.02, "env": [(0, .4), (1.6, 1.5), (3, 1.5)]}),            # 아홉 겹 → 한꺼번에 꺼짐
    ("j_cause", 0.0, "세계", "불", 7, {"fi": 0.05, "fo": 0.15, "hp": 1400}), ("j_cause", 0.0, "세계", "먼공장", 4, {"fi": 0.1, "fo": 0.15}), ("j_cause", "세계", "비트끝", "항구", 6, {"fi": 0.15, "fo": 0.3}), ("j_cause", "세계", "비트끝", "모터", 1, {"fi": 0.3, "fo": 0.3}),
    ("j_off", 0.0, "공장은", "먼공장", 8, {"fi": 0.2, "fo": 0.6}), ("j_off", 0.0, "끄는", "숯불", 9, {"fi": 0.2, "fo": 0.6}), ("j_off", 0.0, "말끝-0.05", "전선", 10, {"fi": 0.2, "fo": 0.5}),                                         # 하나씩 뺌. 말이 끝나면 아무것도 없음
    ("j_door", LEAD + 0.1, "비트끝", "높은바람", 1, {"fi": 0.6, "fo": 0.2}), ("j_allowed", 0.0, "보도에", "높은바람", -1, {"fi": 0.2, "fo": 0.2}), ("j_allowed", "보도에", "비트끝", "먼공장", 2, {"fi": 0.2, "fo": 0.2}), ("j_skip", 0.0, "비트끝", "전기", 0, {"fi": 0.2, "fo": 0.2}),
    ("j_dust", 0.0, "그런데", "바람", 6, {"fi": 0.1, "fo": 0.1}), ("j_dust", 0.0, "그런데", "전선", 4, {"fi": 0.1, "fo": 0.1}), ("j_dust", "그런데", "비트끝", "방", 3, {"fi": 0.1, "fo": 0.2}), ("j_cross", 0.0, "비트끝", "전기", -2, {"fi": 0.2, "fo": 0.2}),
    ("j_trade", 0.0, "비트끝", "공장", 3, {"fi": 0.1, "fo": 0.2}), ("j_trade", 0.0, "비트끝", "울림", 3, {"fi": 0.1, "fo": 0.2}), ("j_sill", 0.0, "비트끝", "높은바람", 0, {"fi": 0.2, "fo": 0.1}), ("j_noback", 0.0, "비트끝", "방", 1, {"fi": 0.05, "fo": 0.1, "lp": 400}),
    ("j_queue", 0.0, "줄을-0.08", "기계", 8, {"fi": 0.03, "fo": 0.05, "hp": 700}), ("j_queue", "줄을-0.08", "그해", "불", 8, {"fi": 0.02, "fo": 0.1, "hp": 1500}), ("j_29", 0.0, ("j_homes", "안 됩니다"), "밤", 3, {"fi": 0.4, "fo": 0.1}),
    ("j_us", 0.5, "여럿이", "거리", 4, {"fi": 0.5, "fo": 0.2, "lp": 1100}), ("j_us", 0.5, "여럿이", "밤", 5, {"fi": 0.4, "fo": 0.2}), ("j_us", "여럿이", "비트끝", "사람들", 5, {"fi": 0.2, "fo": 0.1}), ("j_expert", 0.0, "비트끝", "사람들", 3, {"fi": 0.2, "fo": 0.3}),
    ("j_april", 0.0, "그동안", "숯불", 9, {"fi": 0.15, "fo": 0.2}), ("j_april", 0.0, "그동안", "울림", 5, {"fi": 0.15, "fo": 0.2}), ("j_april", "그동안", "비트끝", "먼공장", 5, {"fi": 0.2, "fo": 0.3}),
    ("j_nine", 0.0, "내리는", "기계", 5, {"fi": 0.05, "fo": 0.6, "env": [(0, 1.2), (2.4, 1.3), (3.9, .6), (5.5, .15)]}), ("j_nine", "내리는", "비트끝", "울림", 1, {"fi": 0.2, "fo": 0.2}),                                                          # 절단기의 힘이 빠짐
    ("j_less", 0.0, "그 돈을", "공장", 2, {"fi": 0.1, "fo": 0.2, "lp": 2400}), ("j_less", "그 돈을", "비트끝", "새", 3, {"fi": 0.2, "fo": 0.2}), ("j_bear", 0.0, "비트끝", "바람", 4, {"fi": 0.2, "fo": 0.3}),
    # 결
    ("r_short", -0.1, "비트끝", "바람", 6, {"fi": 0.2, "fo": 0.3}), ("r_tower", 0.0, "비트끝", "모터", 6, {"fi": 0.3, "fo": 0.2}), ("r_tower", 0.0, "비트끝", "높은바람", 4, {"fi": 0.2, "fo": 0.2}),
    ("r_hole", 0.0, "연료값이", "바람", 4, {"fi": 0.1, "fo": 0.1}), ("r_hole", "연료값이", ("r_36", "비트끝"), "바람", 6, {"fi": 0.2, "fo": 0.3, "lp": 300}), ("r_more", 0.0, "비트끝", "바람", 3, {"fi": 0.2, "fo": 0.2}),
    ("r_note", 0.0, "그날이", "방", -1, {"fi": 0.2, "fo": 0.2}), ("r_note", "그날이", "비트끝", "밤도시", 4, {"fi": 0.3, "fo": 0.2}), ("r_19", 0.0, ("r_stop", "비트끝"), "방", 0, {"fi": 0.2, "fo": 0.3, "lp": 500}),
    ("r_so", 0.0, "요금을", "바람", 5, {"fi": 0.05, "fo": 0.1}), ("r_so", 0.0, "요금을", "높은바람", 1, {"fi": 0.05, "fo": 0.1}), ("r_vice", "지난해", "비트끝", "회의장", 5, {"fi": 0.2, "fo": 0.3}), ("r_avg", 0.0, "비트끝", "바람", 2, {"fi": 0.4, "fo": 0.3}),
    ("r_boss", 0.0, "한전", "높은바람", 8, {"fi": 0.1, "fo": 0.1}), ("r_boss", "한전", "최소한의", "회의장", 9, {"fi": 0.1, "fo": 0.1}), ("r_boss", "최소한의", "비트끝", "울림", 4, {"fi": 0.1, "fo": 0.2}),
    ("r_notset", 0.0, "정부도", "방", 5, {"fi": 0.2, "fo": 0.2}), ("r_notset", "정부도", "비트끝", "밤도시", 7, {"fi": 0.2, "fo": 0.3}), ("r_notset", "정부도", "비트끝", "밤", 4, {"fi": 0.2, "fo": 0.3}), ("r_twice", "그래도-0.2", "비트끝", "방", 0, {"fi": 0.2, "fo": 0.2}),
    ("r_plan", 0.0, "그 안에", "방", 0, {"fi": 0.1, "fo": 0.2}), ("r_plan", "그 안에", "비트끝", "새", 2, {"fi": 0.2, "fo": 0.2}), ("r_second", 0.0, "그날 바로", "방", 1, {"fi": 0.1, "fo": 0.2}), ("r_second", "그날 바로", "비트끝", "거리", 4, {"fi": 0.2, "fo": 0.2, "lp": 1600}), ("r_second", "그날 바로", "비트끝", "새", 2, {"fi": 0.2, "fo": 0.2}),
    ("r_news", 0.0, "뉴스에서는", "방", 0, {"fi": 0.1, "fo": 0.2}), ("r_news", "뉴스에서는", "비트끝", "밤", 1, {"fi": 0.3, "fo": 0.3}), ("r_maybe", 0.0, "지난해", "바람", 6, {"fi": 0.4, "fo": 0.2}), ("r_maybe", "지난해", "비트끝", "물결", 5, {"fi": 0.2, "fo": 0.2}), ("r_maybe", "지난해", "비트끝", "항구", 2, {"fi": 0.2, "fo": 0.2}),
    ("r_interest", 0.0, "그렇게", "방", 0, {"fi": 0.1, "fo": 0.2}), ("r_interest", "그렇게", "비트끝", "밤도시", 4, {"fi": 0.3, "fo": 0.3}), ("r_home", 0.0, "네 식구가", "불", 5, {"fi": 0.1, "fo": 0.1, "hp": 900}), ("r_home", "네 식구가", "비트끝", "방", -1, {"fi": 0.1, "fo": 0.2}),
    ("r_ask", 0.0, "비트끝", "바람", 7, {"fi": 1.2, "fo": 2.2}), ("r_ask", 0.0, "비트끝", "밤", 0, {"fi": 0.8, "fo": 2.2}),                                                                                             # 기 끝의 바람이 돌아와 혼자 남음
]


# ---------------------------------------------------------------- 물건의 소리 (비트: [(소리, 세기, 비트 시작부터 초 또는 "낱말±초", 더)])
L, R = {"pan": -0.5}, {"pan": 0.5}                                  # 왼쪽 공장 · 오른쪽 우리 집


def _o(at, d: float):
    """시각에 d초를 더함 (초 | "낱말" | "낱말±초")."""
    if isinstance(at, (int, float)):
        return round(at + d, 3)
    w, off = _cut(at)
    return f"{w}{off + d:+.3f}"


def _tok(at, g: float = 1.0, pan: float = 0.0, pitch: float = 1.0) -> list:
    """전기 '한 칸'의 맑은 톡."""
    return [("m_tap", round(0.34 * g, 3), at, {"pitch": 2.3 * pitch, "pan": pan}), ("g_pop", round(0.13 * g, 3), at)]


def _win(at, g: float = 1.0) -> tuple:
    """우리 집 창이 켜지는 딸깍 (편 내내 우리 집의 소리, 오른쪽)."""
    return ("m_click", round(0.95 * g, 3), at, {"pitch": 1.0, **R})


def _lock(at, g: float = 1.0, opening: bool = False) -> list:
    """자물쇠·걸쇠 철컥. 열릴 때는 가벼운 쇠가 먼저, 잠길 때는 무거운 쇠가 나중."""
    a, b = (1.25, 0.95) if opening else (0.85, 0.5)
    return [("m_click", round(0.9 * g, 3), at, {"pitch": a, "pan": 0.0}), ("v_tag", round(0.4 * g, 3), _o(at, 0.03)), ("m_click", round(1.1 * g, 3), _o(at, 0.13), {"pitch": b, "pan": 0.0})] + ([] if opening else [("m_tap", round(0.4 * g, 3), _o(at, 0.14), {"pitch": 0.7, "pan": 0.0})])


def _rack(at, d: float, g: float = 1.0, pan: float = 0.0, down: bool = False, hit: bool = True) -> list:
    """요금 눈금: 쇠 추가 홈을 드르륵 오르다(내리면 음이 낮아짐) 덜컥 멈춤."""
    n = max(4, int(d / 0.055))
    out = [("m_click", round(0.42 * g, 3), _o(at, k * d / n), {"pitch": round((1.3 - 0.5 * k / n) if down else (0.8 + 0.5 * k / n), 3), "pan": pan}) for k in range(n)]
    return out + ([("m_tap", round(0.5 * g, 3), _o(at, d), {"pitch": 0.75, "pan": pan}), ("v_tag", round(0.3 * g, 3), _o(at, d + 0.01))] if hit else [])


def _creak(at, d: float = 0.6, g: float = 1.0) -> list:
    """나무가 끼익: 눌린 나무가 붙었다 미끄러지는 낮은 똑똑을 촘촘히 이어 만듦(끝으로 갈수록 느려짐). 부러지는 소리는 쓰지 않음."""
    n = int(d / 0.03)
    return [("m_click", round(0.5 * g * (0.5 + 0.5 * (1 - abs(2 * k / n - 1))), 3), _o(at, d * (k / n) ** 1.35), {"pitch": round(0.5 - 0.16 * k / n, 3), "pan": 0.0}) for k in range(n)]


def _run(kind: str, at, d: float, n: int, g0: float, g1: float, p0: float = 1.0, p1: float = 1.0, curve: float = 1.0, **how) -> list:
    """같은 소리를 d초 동안 n번. curve < 1 이면 갈수록 촘촘."""
    return [(kind, round(g0 + (g1 - g0) * k / max(1, n - 1), 3), _o(at, d * (k / max(1, n - 1)) ** curve), {"pitch": round(p0 + (p1 - p0) * k / max(1, n - 1), 3), **how}) for k in range(n)]


def _wood(at, g: float = 1.0) -> list:
    """받침목이 괴이는 쿵."""
    return [("m_knock", round(0.85 * g, 3), at, {"pan": 0.0}), ("m_sub", round(0.5 * g, 3), _o(at, 0.01))]


def _iron(at, g: float = 1.0) -> list:
    """쇠 받침목 쿵: 나무보다 차갑고 긴 울림."""
    return [("m_knock", round(0.5 * g, 3), at, {"pan": -0.2}), ("m_click", round(1.1 * g, 3), at, {"pitch": 0.42, "pan": -0.2}), ("m_coin", round(0.2 * g, 3), _o(at, 0.03), {"pan": -0.3})]


_plug = lambda at, g=1.0, pan=0.0: [("m_tap", 0.45 * g, at, {"pitch": 0.9, "pan": pan}), ("m_click", 0.7 * g, _o(at, 0.03), {"pitch": 0.75, "pan": pan})]                     # noqa: E731
_env = lambda a, b, g=1.0: [("m_place", 0.34 * g, a, L), ("m_place", 0.34 * g, b, R)]                                                                                  # noqa: E731  봉투 둘
_file = lambda at, g=1.0: [("m_place", 0.5 * g, at, {"pan": 0.0}), ("m_tap", 0.5 * g, _o(at, 0.03), {"pitch": 0.6, "pan": 0.0})]                                        # noqa: E731  두꺼운 서류철
_tool = lambda at, g=1.0: [("m_click", 1.2 * g, at, {"pitch": 0.5, "pan": 0.1}), ("m_coin", 0.3 * g, _o(at, 0.01), {"pan": 0.15}), ("m_tap", 0.4 * g, at, {"pitch": 1.0, "pan": 0.1})]       # noqa: E731  쇠 공구가 전봇대를 딱
_fold = lambda at, g=1.0: [("m_pen", 0.6 * g, at, {"dur": 0.5}), ("m_tap", 0.22 * g, _o(at, 0.45), {"pitch": 1.5})]                                                       # noqa: E731  종이 접는 소리 (s_endday · r_note 가 같은 소리)

# sfxlib.thin 이 같은 무리(slide·place / coin·coins / flip / pen / stamp·sub)를 0.4초 안에 겹치면 하나만 남긴다 → 0.4초보다 촘촘한 자리는 m_tap·m_click(묶이지 않음).
SHOT_SFX: dict = {
    # 기
    "g_hook": _tool(0.3),
    "g_two": _env("보도에+0.05", "보도에+0.5") + _run("m_tap", "5년", 1.1, 5, 0.3, 0.42, 1.3, 1.7, 0.8) + [("m_slide", 0.3, "미리+0.1"), ("m_place", 0.3, "달라고+0.15")],                    # 다섯 번을 귀로 셈 · 끈
    "g_empty": [("m_slide", 0.5, "두 회사는-0.05"), ("m_slide", 0.34, "받아들이지-0.02"), ("m_tap", 0.16, "받아들이지+0.45", {"pitch": 1.8})],                                                # 나간 소리 = 돌아온 소리, 더 가볍게
    "g_record": [("m_click", 0.9, "바로+0.1", {"pitch": 1.4}), ("v_tag", 0.35, "바로+0.14")] + _creak("이듬해입니다-0.3", 0.5, 0.6),                                                       # 번호찰 찰칵 · 기둥이 처음 나오는 곳
    "g_cheap": [_win("집에는+0.1")],
    "g_heater": [("m_click", 0.9, "1,000와트", {"pitch": 0.8})] + _tok("칸이라고+0.1", 1.3),
    "g_price": _tok("2025년", 1.0, -0.5) + _tok("2025년+0.4", 1.0, 0.5) + [("m_coins", 0.2, "공장은", {"dur": 0.5, "pan": -0.5}), ("m_tap", 0.5, "182원을", {"pitch": 0.9, **L}), _win("집은+0.1", 0.8), ("m_tap", 0.34, "159원을", {"pitch": 1.4, **R})],
    "g_until": _creak("쓸", 0.8, 0.9),
    # 승
    "s_alone": _lock("혼자+0.1"),
    "s_permit": [("m_coin", 0.3, "정부가"), ("m_coin", 0.22, "허락해야")],                                                                                                            # 열쇠 짤랑
    "s_sued": _file("그런데도-0.1", 1.2) + [("m_tap", 0.3, "사장이", {"pitch": 1.5})],
    "s_sum": [("m_tap", 0.5, "주주들이", {"pitch": 0.9, "pan": -0.3}), ("m_tap", 0.44, "주주들이+0.24", {"pitch": 1.1, "pan": 0.35}), ("m_tap", 0.5, "나선", {"pitch": 0.95, "pan": 0.0}), ("m_tap", 0.4, "겁니다", {"pitch": 1.15, "pan": -0.45})],         # 흩어져 여럿
    "s_half": [("m_slide", 0.4, "정부와"), ("m_click", 0.7, "했습니다", {"pitch": 0.8})] + _rack("그해+0.1", 1.5, 0.8, 0.0, hit=False) + _rack("사장이", round(_at("s_half", "절반") - _at("s_half", "사장이"), 2), 0.9),
    "s_oppose": _lock("반대했다는", 0.9),
    "s_leave": [("m_slide", 0.3, "사장은"), ("m_tap", 0.6, "떠났습니다", {"pitch": 1.6, "pan": 0.0})],                                                                                     # 사원증 딱. 발소리 없음
    "s_court": [("m_place", 0.3, "1심"), ("m_slide", 0.34, "들어")],
    "s_crowd": _run("m_tap", "비싸다는", 1.3, 9, 0.12, 0.26, 1.5, 2.0, 0.7) + _file("2016년+0.1", 1.0) + _file("소송에", 1.2),
    "s_reverse": _rack("집이", 0.45, 0.8, 0.5) + _rack("비싼", 0.4, 0.7, -0.5, down=True),
    "s_4h": [("g_pop", 0.34, _o("하루", k * 0.2)) for k in range(4)] + [("m_slide", 0.24, "나오지-0.1"), ("m_click", 0.6, "나오지+0.35", {"pitch": 0.7})],                                     # 리모컨 네 번 · 날개
    "s_9860": _run("m_tap", "소송에", round(_at("s_9860", "쌓여") - _at("s_9860", "소송에"), 2), 20, 0.42, 0.5, 0.6, 1.3, 0.62) + [("m_tap", 0.07, "있었습니다", {"pitch": 2.0})],
    "s_lunch": [("m_coin", 0.1, "마음"), ("m_tap", 0.14, "못 켜는", {"pitch": 2.2, "pan": 0.3})],
    "s_6h": _run("m_click", "여섯", round(_at("s_6h", "여름") - _at("s_6h", "여섯") - 0.05, 2), 18, 0.3, 0.6, 1.1, 1.5, 0.55) + _lock("여름", 1.1, opening=True) + _rack("깎아", 0.5, 0.6, 0.5, down=True),
    "s_table": [r for k in range(10) for r in _tok(_o("많이", (_at("s_table", "있었는데요") - _at("s_table", "많이")) * (k / 9) ** 0.75), 0.5 + 0.06 * k, 0.1, 0.7 + 0.07 * k)],
    "s_cut": [r for k in range(5) for r in _tok(_o("크게", k * 0.28), 0.7 - 0.08 * k, 0.1, 1.25 - 0.13 * k)] + _rack("내린", 0.4, 0.7, 0.5, down=True) + _rack("또", 0.3, 0.6, 0.5, down=True) + _creak("줬고요-0.1", 0.6, 1.1),
    "s_jump": [("v_whoosh", 0.8, "확-0.15"), ("m_sub", 0.6, "확")] + [("m_coins", 0.5, "발전소에서", {"dur": 0.6, "pan": 0.3}), ("m_knock", 0.5, "발전소에서+0.1")] + _creak("훨씬", 1.0, 1.4),                     # 불이 훅 · 쇠사슬 덜컥 · 길게 욺
    "s_35": _tok("한 칸을", 1.1) + [("m_coin", 0.34 - 0.03 * k, _o("35원꼴로", k * 0.42)) for k in range(4)],                                                                             # 동전 넷이 따라 떨어짐
    "s_prop": _creak("모자란-0.3", 0.9, 1.0) + [("m_slide", 0.34, "돈을")] + _wood("빌려서", 1.25),                                                                                         # 끼익이 멎음
    "s_twice": _wood("두 배-0.05", 1.0) + _wood("넘게+0.25", 1.15),
    "s_600": [("m_tap", 0.5, _o("2천억", k * 0.42), {"pitch": 0.8, "pan": -0.4 + 0.2 * k}) for k in range(3)],                                                                             # 탁, 탁, 탁. 넷째는 오지 않음
    "s_limit": [("m_tap", 0.44, "법으로", {"pitch": 1.2}), ("m_knock", 0.4, "한도가")],
    "s_shrink": [("m_coin", 0.3, _o("손해가", (_at("s_shrink", "좁아지거든요") - 0.6) * (1 - (1 - k / 4) ** 1.5))) for k in range(4)] + [r for k in range(4) for r in _rack(_o("손해가+0.15", (_at("s_shrink", "좁아지거든요") - 0.6) * (1 - (1 - k / 4) ** 1.5)), 0.22, 0.6, 0.2, down=True)],
    "s_law": [("m_place", 0.4, "국회가")] + _rack("크게", 0.9, 0.8),
    "s_endday": _fold("끝나는", 1.6) + [("m_tap", 0.2, "몇 해", {"pitch": 1.2})],
    "s_delay": [_win("우리", 0.9)] + _rack("한 번", 0.45, 0.7, 0.5) + _lock("다음", 0.8),
    "s_last": _rack("8원이", 0.35, 0.8, 0.5, hit=False) + [r for k in range(3) for r in _run("m_click", _o("우리", k * 0.5), 0.2, 4, 0.5, 0.6, 0.9 - 0.1 * k, 0.8 - 0.1 * k, pan=0.5)] + [("m_tap", 0.7, "마지막입니다", {"pitch": 0.6, **R})],         # 나사 세 번 조이고 뚝
    "s_steel": [("m_coin", 0.12, "공장"), ("m_coin", 0.1, "요금만+0.2")] + _iron("큰", 1.1) + _iron("작은", 1.2),
    "s_wider": [r for k in range(3) for r in _rack(_o("그 차이는+0.1", k * 0.42), 0.26, 0.8, -0.5)],                                                                                       # 왼쪽에서만 세 번
    "s_13": _creak("그러자", 1.1, 1.0) + [("m_tap", 0.3, "손해를+0.3", {"pitch": 0.8})],
    # 전
    "j_before": [("m_coin", 0.7, 0.5, {"pan": -0.2}), ("m_click", 0.8, 0.5, {"pitch": 0.45, "pan": -0.2})],                                                                            # 식은 쇠가 땡 하나
    "j_donghae": [("m_pen", 0.5, "강원도", {"dur": 0.5}), ("m_pen", 0.5, "합금을", {"dur": 0.5}), ("m_click", 0.9, "전기로", {"pitch": 0.5})],
    "j_eleven": _run("m_tap", "아홉", 0.9, 7, 0.24, 0.34, 0.6, 0.8, pan=0.0) + [("m_knock", 0.5, "비트끝")],
    "j_cause": [("m_knock", g, a, {"pan": p}) for g, a, p in ((0.4, "세계+0.1", -0.3), (0.45, "중국과", 0.2), (0.5, "인도에서", -0.2), (0.55, "쏟아져", 0.3), (0.6, "쏟아져+0.35", 0.0), (0.65, "탓도", -0.3))],          # 컨테이너가 점점 잦게
    "j_door": [("m_stamp", 1.0, LEAD), ("m_knock", 1.0, LEAD, {"pan": 0.0}), ("m_click", 1.6, LEAD, {"pitch": 0.38, "pan": 0.0}), ("v_hit", 0.5, LEAD), ("v_whoosh", 0.5, LEAD + 0.15)] + _creak("다른", 0.8, 0.6),                # 쾅: 빗장이 떨어지고 문이 열림
    "j_allowed": [("m_stamp", 0.8, "허락을"), ("m_click", 1.0, "허락을", {"pitch": 0.45})] + _run("m_tap", "플라스틱", 0.9, 18, 0.2, 0.08, 1.9, 2.5, 0.9),                                 # 쇠문에 도장 · 알갱이
    "j_skip": _plug("발전소에서", 0.9, 0.0) + _plug("시장에서", 0.9, -0.4) + [_win("우리한테", 0.9), ("m_slide", 0.4, "한전을 거치지"), ("m_click", 1.4, "한전을 거치지+0.2", {"pitch": 1.2, **L})],                      # 뽑히는 소리만 크고 꽂히는 소리는 없음
    "j_dust": [("m_flip", 0.5, "20년이"), ("m_flip", 0.45, "신청한"), ("m_flip", 0.4, "한 곳도+0.15")],
    "j_cross": [("m_click", 0.9, "싼", {"pitch": 1.0, **L})],
    "j_sill": _run("m_click", "문턱도", 1.1, 30, 0.3, 0.6, 0.36, 0.5, pan=0.0) + [("m_knock", 0.7, "높였습니다+0.3"), ("m_tap", 0.5, "3년은", {"pitch": 0.7})],                                    # 돌이 갈리며 올라옴
    "j_noback": _lock("돌아올", 1.3),
    "j_queue": [("m_click", 1.2, "줄을-0.05", {"pitch": 1.6})] + _run("m_tap", "스무", 1.15, 20, 0.45, 0.75, 1.1, 1.7, 0.85, pan=0.0),                                                       # 스무 장이 북을 대신함
    "j_29": _run("m_click", "29퍼센트를", 1.1, 29, 0.4, 0.6, 1.6, 2.0),
    "j_homes": _run("m_click", "집에서", 1.5, 16, 0.5, 0.4, 1.0, 1.0, pan=0.5) + [("m_click", 1.9, "말끝+0.04", {"pitch": 0.38, "pan": 0.0}), ("m_coin", 0.8, "말끝+0.05", {"pan": -0.1}), ("v_tag", 0.7, "말끝+0.08"), ("m_click", 1.3, "말끝+0.18", {"pitch": 0.55, "pan": 0.1})],      # 쇠에 금
    "j_us": [_win("우리", 1.0)] + _run("m_tap", "밥값을", 1.7, 6, 0.3, 0.34, 2.0, 2.3),                                                                                                 # 수저 여섯
    "j_bill": [("m_slide", 0.5, "빠지면-0.1")] + [("m_rip", 0.3, _o("남은", k * 0.48)) for k in range(5)],                                                                                # 의자 · 종이 찢는 소리 다섯
    "j_expert": [("m_place", 0.3, "남은"), ("m_place", 0.3, "집에서"), ("m_tap", 0.3, "더 걷을", {"pitch": 1.3})],
    "j_april": [r for k in range(3) for r in _run("m_click", _o("정부가", k * 0.5), 0.2, 4, 0.5, 0.5, 0.55 + 0.1 * k, 0.65 + 0.1 * k, pan=-0.4)] + [("m_coin", 0.3, "내리기로")],                       # 조이던 소리를 거꾸로
    "j_nine": _rack("평균으로", round(_at("j_nine", "9원입니다") - _at("j_nine", "평균으로"), 2), 0.9, -0.5, down=True),
    "j_less": [("m_tap", 0.4, _o(0.3, k * 0.5), {"pitch": 0.8, "pan": -0.3}) for k in range(8) if k != 3],                                                                                # 조립 줄에서 박 하나가 빠짐
    "j_bear": _creak("조금", 0.35, 0.7),
    # 결
    "r_hand": _env("삼성전자와", "SK하이닉스에") + [("m_tap", 0.3, "발표보다", {"pitch": 1.5})],
    "r_tower": _run("m_tap", 0.15, 2.9, 24, 0.16, 0.2, 0.55, 0.55, pan=0.2) + [("m_coins", 0.24, "전선을", {"dur": 0.5})],                                                                   # 헬리콥터의 날개
    "r_36": _run("m_tap", "그 뒤로", round(_at("r_36", "메우고도") - _at("r_36", "그 뒤로") + 0.35, 2), 26, 0.36, 0.3, 0.5, 0.65, 0.9) + [("m_knock", 0.6, "36조"), ("m_sub", 0.5, "36조")],                       # 흙이 쏟아지다 뚝
    "r_more": _creak("오래", 0.7, 1.0) + _run("m_pen", "없습니다-0.1", 0.01, 1, 0.3, 0.3),
    "r_note": _fold("끝나는", 1.0) + _rack("예전으로", 0.3, 0.9, 0.2, down=True) + _wood("예전으로+0.3", 0.9),
    "r_19": [("m_tap", 0.5, "19조", {"pitch": 0.7})] + _creak("넘게", 0.7, 1.1),
    "r_stop": _creak("막힐-0.3", 0.5, 1.0) + _wood("막힐+0.25", 0.7),
    "r_so": _tool("그래서-0.3") + [("m_slide", 0.36, "미리"), ("m_slide", 0.3, "받으면+0.2")] + _wood("그만큼", 1.3) + [("m_click", 1.0, "그만큼+0.02", {"pitch": 0.8})],                                     # 0초의 공구 · 딱 맞물림
    "r_vice": [("m_tap", 0.5, "부사장이", {"pitch": 1.0})],
    "r_avg": [("m_click", 0.8, "들어오지", {"pitch": 1.1}), ("m_slide", 0.34, "들어오지+0.1"), ("m_place", 0.24, "없고요", {"pan": -0.3}), ("m_place", 0.2, "없고요+0.45", {"pan": 0.3})],
    "r_boss": [("m_tap", 0.5, "한전", {"pitch": 1.0}), ("m_tap", 0.3, "한전+0.16", {"pitch": 1.2}), ("m_click", 1.0, "더 빌릴", {"pitch": 0.6}), ("m_tap", 0.6, "인상이", {"pitch": 0.75}), ("v_tag", 0.5, "인상이+0.05")],                 # 명패 · 마이크 툭 · 추 덜그럭
    "r_notset": _run("m_click", "졸라매야", 0.4, 9, 0.9, 1.2, 0.7, 0.95, pan=0.0),                                                                                                      # 쇠띠 드드득
    "r_twice": [("m_pen", 0.5, "두 번", {"dur": 0.4}), ("m_pen", 0.5, "두 번+0.5", {"dur": 0.4})],
    "r_first": [("m_coin", 0.14, "대책을")],                                                                                                                                       # 열쇠를 멀게
    "r_plan": _file("에너지를", 0.7) + [_win("우리", 0.7), ("m_tap", 0.14, "들어가는지", {"pitch": 1.9, **R})],
    "r_second": [("m_tap", 0.5, "12월", {"pitch": 2.0}), ("m_pen", 0.5, "말입니다", {"dur": 0.4})],
    "r_news": [("m_pen", 0.5, "뒤로", {"dur": 0.7})],
    "r_maybe": [("m_coins", 0.4, "연료값이", {"dur": 0.5, "pan": 0.3}), ("m_knock", 0.35, "연료값이+0.1")] + _creak("올라서", 0.5, 0.8),
    "r_interest": _run("m_click", "도로", 0.9, 16, 0.4, 0.5, 0.75, 0.8, pan=0.1) + [("v_flap", 0.3, _o("그렇게", 0.3 + k * 0.72), {"dur": 0.45}) for k in range(7)],                            # 눈금이 덜덜 · 영수증이 쉬지 않음
    "r_home": _run("m_click", "네 식구가", round(_at("r_home", "332칸을") - _at("r_home", "네 식구가") + 0.8, 2), 60, 0.3, 0.55, 1.5, 1.9, 0.85) + _tok("쓰는", 1.0) + [_win("있다고", 1.0)],
    "r_3000": [("m_tap", 0.42, _o("3천", -0.1 + k * 0.45), {"pitch": 1.3, "pan": 0.1 * k}) for k in range(3)],
}


def _finish() -> None:
    """"비트끝"·"말끝"(엔진이 모르는 말)을 초로 바꾸고, _ROWS 를 SHOT_SFX 에 더함."""
    for k, rows in SHOT_SFX.items():
        SHOT_SFX[k] = [(r[0], r[1], round(_at(k, r[2]), 3) if isinstance(r[2], str) and _cut(r[2])[0] in ("비트끝", "말끝") else r[2], *r[3:]) for r in rows]
    for beat, at, to, place, db, how in _ROWS:
        last, cue = to if isinstance(to, tuple) else (beat, to)
        kind, _lu, base = PLACE[place]
        SHOT_SFX.setdefault(beat, []).append((kind, _g(place, db), at, {**base, **how, "dur": round(max(0.2, _abs(last, cue) - _abs(beat, at) - TAIL), 2)}))


_finish()


def _check() -> None:
    from ...media.sfxlib import sounds
    from ..qa import AMBIENT
    from ._el_script import S
    keys = [kw["k"] for _, _, kw in S]
    assert list(T) == keys and list(LEVELS) == keys, "시각표·LEVELS 의 비트 이름·순서가 대본과 다름"
    assert set(MUS) | set(AMB) | set(SHOT_SFX) <= set(keys) and set(MUS.values()) - {"stop"} == set(SCORE["sections"])
    assert min(LEVELS, key=LEVELS.get) == "j_off" and max(LEVELS, key=LEVELS.get) == "j_door" and LEVELS["j_door"] - LEVELS["j_off"] >= 8, "정점 앞이 가장 조용 · 정점이 가장 큼"
    mute = {n for n in [a for a, _ in AMB.values()] + [r[0] for rows in SHOT_SFX.values() for r in rows] if not sounds(n, "score")}
    assert not mute, f"소리가 안 나는 이름: {sorted(mute)}"
    assert {p[0] for p in PLACE.values()} <= AMBIENT
    marks = [*MUS.items(), (None, None)]
    for (k, m), (z, _) in zip(marks, marks[1:]):
        if m != "stop":
            s, end = SCORE["sections"][m], T[z]["t0"] if z else T[keys[-1]]["t0"] + T[keys[-1]]["len"]
            need = (end - T[k]["t0"]) * s["bpm"] / 60
            have = 4 * len(_flat(s["prog"]))
            assert need <= have, f"{m}: 악보 {have}박이 구간 {need:.1f}박보다 짧음 (처음부터 다시 연주됨)"
            assert 40 <= s["bpm"] <= 180, f"{m}: 빠르기 {s['bpm']}"
    assert not [n for n, s in SCORE["sections"].items() if n not in ("stand", "table", "heat", "blue", "door", "cross", "queue", "short", "over") and any(c.startswith("Gb") for c in _flat(s["prog"]))], "솔♭장조는 기둥이 서는 s_13 에서 처음 으뜸이 됨"


def retime() -> None:
    """지금 목소리(캐시)의 낱말 시각으로 시각표를 새로 씀."""
    from .. import cutroom
    from .elec import elec
    ep = elec()
    ep["shot_sfx"], ep["amb"] = {}, {}                                  # 시각만 필요함
    take = cutroom.voice(ep)
    d = cutroom.build(ep, {ep["beats"][0]["k"]: [{"bg": {}, "els": []}]}, take)
    out, i = {}, 0
    for b, x in zip(d["beats"], ep["beats"]):
        n = len(x["say"].split())
        ws = take["words"][i:i + n]
        i += n
        out[b["k"]] = {"t0": round(float(b["t0"]), 2), "len": round(float(b["t1"] - b["t0"]), 2), "end": round(float(ws[-1]["end"] - b["t0"]), 2), "w": [[w["text"], round(float(w["start"] - b["t0"]), 2)] for w in ws]}
    TIMES_FILE.write_text("{\n" + ",\n".join(f"{json.dumps(k)}: {json.dumps(v, ensure_ascii=False)}" for k, v in out.items()) + "\n}\n", encoding="utf-8")


def report() -> None:
    marks = [*MUS.items(), (None, None)]
    last = T[list(T)[-1]]
    for (k, m), (z, _) in zip(marks, marks[1:]):
        if m != "stop":
            s, dur = SCORE["sections"][m], (T[z]["t0"] if z else last["t0"] + last["len"]) - T[k]["t0"]
            print(f"{m:8s} {T[k]['t0']:6.1f}초  {dur:5.1f}초  ♩={s['bpm']:6.1f}  {dur * s['bpm'] / 240:4.1f}마디 / 악보 {len(_flat(s['prog']))}마디")


if __name__ == "__main__":
    import subprocess
    import sys
    if "--report" in sys.argv:
        report()
    else:
        retime()
        subprocess.run([sys.executable, "-m", "shorts.motion.eps._el_sound", "--report"], check=True)     # 새 시각표로 다시 읽음
else:
    _check()
