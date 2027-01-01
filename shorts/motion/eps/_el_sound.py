"""경제 롱폼 10편 전기요금(elec · el) 소리 — '두 줄이 자리를 바꾼다' (음악감독, 2027-01-01, mood 'score', 물건 판 engine "cut").

한 가락: '한 칸' = 같은 음 둘 → 한 칸 위(시–시–도♯). 계량기 끝자리가 0에서 1로 넘어가는 그 모양.
두 목소리가 편 내내 값표 둘을 대신한다 — 자리도 화면과 같다.
  왼쪽  공장   = 스틸드럼 (쇠통을 두드린 소리)
  오른쪽 우리 집 = 잉글리시 호른 (숨으로 부는 나무)
  더 비싼 쪽이 높은 음. 그래서 값이 뒤집히는 자리마다 두 가락이 서로 엇갈려 자리를 바꾼다: 1973년(집이 위) → 2025년(공장이 위) → 2019년 앞뒤 → 332칸 쓴 집(집이 위).
  승의 '손잡이'에서는 공장 가락만 한 칸씩 올라가고 집은 파♯ 하나에 멈춰 있다(집 요금은 2023년 5월 그대로).
  똑똑 가는 나무 소리(실로폰)는 계량기가 도는 걸음.
조: 나단조(기) → 올림바단조·라장조(승) → 나단조·가장조(전) → 마장조·올림사단조(결) → 나장조(첫 가락이 풀리며 돌아옴). 나장조 으뜸화음은 r_kwh 전에는 쓰지 않음(_check).
악기 = 스틸드럼 · 잉글리시 호른 · 실로폰 · 프렛리스 베이스 · 아코디언 · 팬플루트 · 교회종 · 오버드라이브 기타(도매 값이 뛸 때만) · 바순 · 쇠 패드.
지난 편과 겹치지 않게: 스틸드럼·잉글리시 호른·실로폰·프렛리스·아코디언·교회종·오버드라이브는 앞 아홉 편에 없던 악기. 나단조·올림바단조를 으뜸 조로 쓴 편도 없음.
음악이 없는 곳: 첫 7초(손잡이·쇳물·전열기 소리만) · g_ask · j_before~j_2019(계량기 → 정적 → 쾅) · j_home · r_bill(계량기 → 손잡이 철컥).
빠르기와 소리 길이는 손으로 적지 않고 시각표 eps/data/el_times.json(목소리의 낱말 시각)에서 계산함. 목소리나 쉼(pre·breathe)이 바뀌면 한 줄만 다시 돌림:
  python -m shorts.motion.eps._el_sound        → 시각표를 새로 쓰고 구간마다 마디 수를 보여 줌
귀로 들은 것이 아니라 잰 값으로만 확인함 — 확정 전에 사람이 한 번 들을 것.

쓰는 법(elec.py · cutroom.py): SCORE 악보 · MUS 비트 → 구간(바뀌는 비트만) · LEVELS 비트 → dB(음악·효과음·장소 소리에 함께, 목소리는 그대로) · AMB 한 비트에 한 장소 ·
  SHOT_SFX 물건 소리 + 비트 중간에 바뀌거나 비트를 넘어가는 장소 소리. 카드·도장·넘김(옆으로·종이·위로)의 기본 소리는 엔진이 넣으므로 여기 없음.
"""
from __future__ import annotations

import json
from pathlib import Path

from ...media import score as _sc

# ================================================================= 시각표: 비트 → {"t0" 시작, "len" 길이, "end" 말 끝, "w": [[낱말, 초], …]} (초 = 비트 시작부터)
TIMES_FILE = Path(__file__).parent / "data" / "el_times.json"
T: dict = json.loads(TIMES_FILE.read_text(encoding="utf-8"))


def _at(beat: str, cue) -> float:
    """초 | "낱말" | "낱말+0.3" | "말끝" | "비트끝" → 비트 시작부터 초."""
    if isinstance(cue, (int, float)):
        return float(cue)
    for sign in "+-":
        if sign in cue:
            a, d = cue.rsplit(sign, 1)
            return _at(beat, a) + float(sign + d)
    b = T[beat]
    if cue in ("말끝", "비트끝"):
        return b["end"] if cue == "말끝" else b["len"]
    ws, want = [w for w, _ in b["w"]], cue.replace(" ", "")
    hit = next((b["w"][i][1] for i in range(len(ws)) if "".join(ws[i:i + 6]).startswith(want)), None)
    if hit is None:
        print(f"⚠ 시각표에 낱말이 없음: {beat} '{cue}' → python -m shorts.motion.eps._el_sound 로 시각표를 새로 쓰세요")
    return hit or 0.0


def _tempo(start: str, beats: float, beat: str, cue=0) -> float:
    """구간이 start 비트에서 시작할 때 'beats 번째 박이 (beat, cue) 에 온다' → 빠르기."""
    return round(beats * 60 / (T[beat]["t0"] + _at(beat, cue) - T[start]["t0"]), 2)


# ================================================================= 악보 짓기 도구 (전부 자료만 만듦)
_n = _sc.note


def _part(inst: str, notes: list, vel: int, pan: int = 64) -> dict:
    return {"inst": inst, "theme": [[round(float(b), 3), m, round(float(d), 3)] for b, m, d in sorted(notes, key=lambda e: e[0])], "vel": vel, "pan": pan}


def _flat(prog: list) -> list[str]:
    return [c for ph in prog for c in ph]


def _tick(prog: list, steps=(0, 1, 2, 1), step: float = 0.5, up: int = 12, rest=()) -> list:
    """계량기 걸음: 화음 안의 음을 step 박마다 하나씩, 아주 짧게. rest = [(박, 박)] 비우는 곳."""
    out = []
    for i, c in enumerate(_flat(prog)):
        v = _sc.chord(c)[1]
        for k in range(int(4 / step)):
            b = i * 4 + k * step
            if not any(a <= b < z for a, z in rest):
                out.append((b, v[steps[k % len(steps)] % len(v)] + up, 0.2))
    return out


def _low(prog: list, hits=((0, 2.4), (2.5, 1.3)), up: int = 0, rest=()) -> list:
    """저음: 마디마다 근음을 hits [(박, 길이)] 에. 둘째부터는 다섯째 음과 번갈아."""
    out = []
    for i, c in enumerate(_flat(prog)):
        r = _sc.chord(c)[0] + up
        out += [(i * 4 + b, r + (7 if k % 2 and i % 2 and "/" not in c and "b5" not in c else 0), d) for k, (b, d) in enumerate(hits) if not any(a <= i * 4 + b < z for a, z in rest)]
    return out


def _hold(prog: list, up: int = 0, a: int = 0, z: int | None = None, rest=()) -> list:
    """길게 까는 화음 (a~z 마디)."""
    return [(i * 4, m + up, 3.9) for i, c in enumerate(_flat(prog)) if a <= i < (z or 999) and not any(x <= i * 4 < y for x, y in rest) for m in _sc.chord(c)[1]]


def _sec(bpm: float, prog: list, parts: dict, **kw) -> dict:
    """악기마다 악보 끝에 숨은 짧은 음 하나 — 엔진은 가락이 끝나면 처음부터 다시 연주하므로 길이를 화음 길이와 똑같이 맞춤 (구간이 끝난 뒤라 들리지 않음)."""
    end = 16 * len(prog)
    for p in parts.values():
        p["theme"].append([end - 0.06, p["theme"][-1][1], 0.05])
    return {"bpm": bpm, "prog": prog, "parts": parts, "drums": "none", **kw}


STEEL, HORN, WOOD = dict(inst="steel_drums", pan=34), dict(inst="english_horn", pan=92), dict(inst="xylophone", pan=70)      # 공장 · 우리 집 · 계량기 걸음


EVEN = {"english_horn": 1.28, "xylophone": 1.85}                     # 같은 세기라도 소리샘 크기가 다름(악기 하나씩 재 봄: 호른 −4, 실로폰 −18 LU) → 맞춤


def _v(who: dict, notes: list, vel: int) -> dict:
    return _part(who["inst"], notes, min(115, round(vel * EVEN.get(who["inst"], 1))), who["pan"])


# ================================================================= 구간
def _meter() -> dict:
    """g_182~g_flip (27초). 0마디 공장이 위 · 3마디(1973년) 집이 위로 · 9마디(뒤집혔습니다) 반 박 비웠다가 다시 공장이 위."""
    P = [["Bm7", "Gmaj7", "Em9", "D/F#"], ["Em7", "Gmaj7", "A7sus4", "Em9"], ["F#7sus4", "Bm7/F#", "Gmaj7", "F#7sus4"]]
    gap = [(35.5, 38.0)]
    steel = [(0, "B4", .4), (.5, "B4", .4), (1, "C#5", 1.5), (4.5, "B4", .4), (5, "B4", .4), (5.5, "D5", 1.5),           # 공장이 위
             (12, "F#4", .4), (12.5, "F#4", .4), (13, "E4", 1), (17, "D4", .4), (17.5, "D4", .4), (18, "E4", 1), (24, "E4", .4), (24.5, "E4", .4), (25, "D4", 1.5), (29, "E4", .4), (29.5, "E4", .4), (30, "F#4", 1.5),
             (38, "C#5", .4), (38.5, "C#5", .4), (39, "D5", 3), (44, "C#5", 3.5)]                                       # 다시 위로
    horn = [(2, "F#4", 1), (3, "E4", 1), (6.5, "D4", 1.5), (9, "E4", .5), (9.5, "E4", .5), (10, "F#4", 1.8),
            (14, "B4", .5), (14.5, "B4", .5), (15, "C#5", 1), (18.5, "D5", 1.5), (20.5, "C#5", .5), (21, "B4", 2.5), (26, "D5", .5), (26.5, "D5", .5), (27, "E5", 1), (31, "C#5", 1), (32, "B4", 3.2),      # 1973년: 집이 위
            (38, "B4", .5), (38.5, "A4", .5), (39, "F#4", 4.5), (44, "E4", 3.5)]
    return _sec(_tempo("g_182", 36, "g_flip"), P, {"steel": _v(STEEL, steel, 78), "horn": _v(HORN, horn, 62), "wood": _v(WOOD, _tick(P, rest=gap), 44),
                          "bass": _part("fretless", _low(P, rest=gap), 76), "pad": _part("pad_metal", _hold(P, a=3, z=8) + _hold(P, a=10), 46)}, gain=0.95)


def _bill() -> dict:
    """s_still~s_debt (15초), 낮게. 카드 1.5초는 저음 하나. 4마디(한전 적자)부터 낮은 줄이 한 음씩 기어오름 = 나라 밖에서 밀려오는 값."""
    P = [["F#m7", "F#m7", "Dmaj7", "Bm7"], ["C#m7", "Dmaj7", "E7sus4", "C#7"]]
    crawl = [(16, "C#3", 3.8), (20, "D3", 3.8), (24, "E3", 1.9), (26, "F#3", 1.9), (28, "G#3", 3.9)]
    horn = [(5, "F#4", .5), (5.5, "F#4", .5), (6, "G#4", 1.5), (9, "F#4", .5), (9.5, "F#4", .5), (10, "E4", 1.5), (13, "D4", .5), (13.5, "D4", .5), (14, "C#4", 2)]
    steel = [(13, "F#4", .4), (13.5, "F#4", .4), (14, "E4", 1.5), (17, "G#4", .4), (17.5, "G#4", .4), (18, "A4", 1), (21, "A4", .4), (21.5, "A4", .4), (22, "B4", 1), (25, "B4", .4), (25.5, "B4", .4), (26, "C#5", 1)]
    return _sec(_tempo("s_still", 16, "s_debt"), P, {"horn": _v(HORN, horn, 58), "steel": _v(STEEL, steel, 60), "bass": _part("fretless", _low(P, hits=((0, 3.6),)), 74), "crawl": _part("contrabass", crawl, 80, 52),
                          "wood": _v(WOOD, _tick(P, step=1.0, rest=[(0, 4)]), 40), "box": _part("accordion", _hold(P, up=-12, a=4), 40, 74)}, gain=0.6)


def _surge() -> dict:
    """s_double~s_385 (11.8초). 도매 값 두 배 — 낮은 전기 기타가 웅웅대고, 교회종이 한 번 치고(94원) 옥타브 위에서 두 번(197원). 끝 반 초는 비움."""
    P = [["F#5", "F#5", "D5", "B5"], ["F#5", "C#5", "C#5", "C#5"]]
    end = [(25.0, 40)]                                                     # 11.5초부터 아무 음도 없음
    grind = [(i * 4 + k * .5, _sc.chord(c)[0], .32) for i, c in enumerate(_flat(P)) for k in range(8) if i * 4 + k * .5 < 25]
    fifth = [(i * 4 + b, _sc.chord(c)[0] + 7, d) for i, c in enumerate(_flat(P)) for b, d in ((0, 1.3), (2.5, .9)) if i * 4 + b < 24]
    bells = [(0, "F#4", 3), (6, "F#5", 1), (6.5, "F#4", 1), (7, "F#5", 2), (12, "D5", 2), (16, "C#5", 2), (20, "G#4", 2), (24, "C#4", .9)]
    steel = [(6.5, "A4", .4), (7, "A4", .4), (7.5, "C#5", 1), (10, "D5", .4), (10.5, "D5", .4), (11, "F#5", 1), (14, "D5", .4), (14.5, "D5", .4), (15, "E5", 1), (18, "C#5", .4), (18.5, "C#5", .4), (19, "F#5", 1), (22, "G#4", .4), (22.5, "G#4", .4), (23, "C#5", 1)]
    return _sec(_tempo("s_double", 25.3, "s_385", "말끝"), P, {"grind": _part("overdrive", grind, 88, 58), "fifth": _part("overdrive", fifth, 70, 74), "bass": _part("fretless", _low(P, hits=((0, 1.4), (1.5, .9), (2.5, 1.3)), rest=end), 88),
                         "bells": _part("bells", bells, 74, 64), "steel": _v(STEEL, steel, 74)}, gain=0.78)


def _levers() -> dict:
    """s_only~s_top (20초). 공장 가락은 손잡이가 돌 때마다 한 칸씩 위로(시 → 도♯ → 미 → 파♯), 집은 파♯ 하나에 멈춰 있음."""
    P = [["Bm7", "Bm7", "Gmaj7", "Gmaj7"], ["C#7sus4", "C#7sus4", "A6", "Em9"], ["F#7sus4", "F#7sus4", "F#7sus4", "F#7sus4"]]
    cell = lambda b, x, y: [(b, x, .4), (b + .5, x, .4), (b + 1, y, 1.4)]                      # noqa: E731
    steel = cell(1, "F#4", "A4") + cell(5, "B4", "C#5") + cell(9, "B4", "C#5") + cell(13, "B4", "D5") + cell(17, "C#5", "E5") + cell(21, "C#5", "E5") + cell(25, "E5", "F#5") + cell(29, "E5", "F#5") + [(33, "F#5", 1)]
    horn = [(b, "F#4", 1.6) for b in (3, 7, 11, 15, 19, 23, 27, 31)]
    low = [(i * 4 + b, _sc.chord(c)[0], d) for i, c in enumerate(_flat(P)) for b, d in ((0, .8), (1.5, .4), (2, 1.6))]
    return _sec(_tempo("s_only", 16, "s_2024"), P, {"steel": _v(STEEL, steel, 82), "horn": _v(HORN, horn, 52), "bass": _part("fretless", low, 84), "bsn": _part("bassoon", [(i * 4 + b, _sc.chord(c)[0] + 12, .35) for i, c in enumerate(_flat(P)) for b in (0, 1, 2, 3)], 52, 50),
                        "wood": _v(WOOD, _tick(P, step=.5, rest=[(0, 4)]), 42)}, drums="pulse", gain=0.95)


def _open() -> dict:
    """s_april~s_end (13초). 깎아 준다는 말 — 라장조로 밝아지고, 1970년대처럼 집이 위·공장이 아래로 돌아가는 듯하다가 물음표(라7sus)에 걸린 채 끊김."""
    P = [["D", "Gmaj7", "Bm7", "Gmaj7"], ["A7sus4", "A7sus4", "A7sus4", "A7sus4"]]
    steel = [(1, "A5", .4), (1.5, "A5", .4), (2, "G5", 1), (5, "F#5", .4), (5.5, "F#5", .4), (6, "E5", 1), (9, "D5", .4), (9.5, "D5", .4), (10, "C#5", 1), (13, "B4", .4), (13.5, "B4", .4), (14, "A4", 1), (17, "E4", 1)]
    horn = [(3, "F#4", 1), (4, "G4", 2), (8, "A4", .5), (8.5, "A4", .5), (9, "B4", 2.5), (12, "B4", .5), (12.5, "B4", .5), (13, "D5", 2.5), (16, "D5", 1), (17, "E5", 6)]
    return _sec(_tempo("s_april", 8, "s_back"), P, {"steel": _v(STEEL, steel, 58), "horn": _v(HORN, horn, 66), "box": _part("accordion", _hold(P), 46, 74), "bass": _part("fretless", _low(P, hits=((0, 3.4),)), 70),
                          "wood": _v(WOOD, _tick(P, step=1.0), 38)}, gain=0.8)


def _crack() -> dict:
    """j_46~j_2015 (11초), 정점의 여운. 46장이 부채로 펴지는 스틸드럼 줄 → 두 가락이 멀리서 시작해 반 걸음씩 다가섬(차이 52원 → 16원). 낮은 북이 한 박씩."""
    P = [["Bm", "Gmaj7", "Em7", "C#m7b5"], ["F#7sus4", "Gmaj7", "F#7sus4", "F#7sus4"]]
    fan = [(1.5 + k * .125, m, .2) for k, m in enumerate("B3 C#4 D4 E4 F#4 G4 A4 B4 C#5 D5 E5 F#5".split())] + [(3.75, "B5", 2)]
    steel = fan + [(8, "D4", .4), (8.5, "D4", .4), (9, "E4", 1), (14, "F#4", 1), (15, "G4", 1), (16, "A4", 1), (17, "B4", 1), (18, "C#5", 3), (24, "B4", 1)]
    horn = [(5, "F#5", 2), (8, "F#5", 1), (9, "G5", 3), (13.5, "B5", 1.5), (15, "A5", 1), (16, "G5", 1), (17, "F#5", 1), (18, "E5", 3.5), (24, "E5", 3)]
    return _sec(_tempo("j_46", 14, "j_2015", "한때는"), P, {"steel": _v(STEEL, steel, 88), "horn": _v(HORN, horn, 66), "bass": _part("fretless", _low(P, hits=((0, .9), (1, .9), (2, .9), (3, .9))), 88), "bsn": _part("bassoon", _low(P, hits=((0, 3.6),), up=12), 60, 50),
                         "box": _part("accordion", _hold(P, up=-12, a=2), 46, 74), "bells": _part("bells", [(0, "B3", 4), (16, "F#4", 4)], 70)}, drums="heart", gain=0.85)


def _hold1() -> dict:
    """j_flat (4.9초). 4년 내내 제자리 — 음 하나만 붙듦."""
    return _sec(46, [["Bm", "Bm", "Bm", "Bm"]], {"bsn": _part("bassoon", [(0, "B2", 7.8), (8, "B2", 7.8)], 66, 56), "low": _part("contrabass", [(0, "B1", 7.8), (8, "B1", 7.8)], 70, 64)}, gain=0.6)


def _ease() -> dict:
    """j_six~j_summer (20초). 나무 계단 여섯 단이 한 음씩 높아짐 → 2마디 뒤 세 단으로 내려앉음 → '이듬해'부터 따뜻한 가장조(팬플루트) → 여름."""
    P = [["A6", "A6", "Dmaj7", "E7sus4"], ["A6", "F#m7", "Dmaj7", "C#m7"], ["Bm7", "Bm7", "E7sus4", "E7sus4"]]
    stairs = [(1.75, "E4", .3), (2.6, "A4", .3), (3.45, "C#5", .3), (4.35, "F#5", .3), (5.4, "B5", .3), (6.4, "E6", .3), (12, "C#5", .3), (12.65, "A4", .3), (13.3, "E4", .3)]
    more = [(b, m, .2) for b, m, _ in _tick(P, step=.5, up=12) if b >= 16] + stairs
    pan = [(14, "E5", .5), (14.5, "E5", .5), (15, "F#5", 1.5), (17, "E5", 1), (18, "C#5", 1.8), (20.5, "A4", .5), (21, "C#5", .5), (21.5, "E5", 1.5), (24, "F#5", .5), (24.5, "F#5", .5), (25, "E5", 2), (28, "C#5", .5), (28.5, "C#5", .5), (29, "B4", 2), (33, "D5", 2)]
    steel = [(20 + i * 4 + b, m, .3) for i, c in enumerate(_flat(P)[5:]) for b in (1.5, 3.5) for m in _sc.chord(c)[1][:2]]
    return _sec(_tempo("j_six", 8, "j_three"), P, {"wood": _v(WOOD, more, 56), "pan": _part("pan_flute", pan, 64, 92), "steel": _v(STEEL, steel, 46), "bass": _part("fretless", _low(P, hits=((0, 1.4), (2.5, 1.2))), 74),
                         "box": _part("accordion", _hold(P, a=3), 44, 74)}, gain=0.72)


def _scales() -> dict:
    """j_same~r_gap (11.5초). 둘이 같은 음(파♯)을 번갈아 부름 = 거의 같은 값 → 6박(크게 비싸진)에서 위아래로 벌어짐 → 카드를 지나 낮게 이어지며 위쪽이 조금 내려옴."""
    P = [["Bm7", "Gmaj7", "Em9", "Em9"], ["Gmaj7", "F#7sus4", "F#7sus4", "F#7sus4"]]
    steel = [(0, "F#4", .5), (2, "F#4", .5), (4, "F#4", .5), (6, "G4", .5), (6.5, "A4", .5), (7, "B4", .5), (7.5, "D5", .5), (8, "F#5", 2.5), (13, "F#5", .4), (13.5, "F#5", .4), (14, "E5", 2), (17, "E5", .4), (17.5, "E5", .4), (18, "D5", 2)]
    horn = [(1, "F#4", .9), (3, "F#4", .9), (5, "F#4", .9), (6, "E4", 1), (7, "D4", 1), (8, "B3", 3.5), (14, "B3", 2), (18, "B3", 4)]
    return _sec(_tempo("j_same", 6, "j_wide"), P, {"steel": _v(STEEL, steel, 74), "horn": _v(HORN, horn, 64), "bass": _part("fretless", _low(P, hits=((0, 3.6),)), 74), "wood": _v(WOOD, _tick(P, step=1.0, rest=[(8, 12)]), 40),
                        "pad": _part("pad_metal", _hold(P, a=2), 44)}, gain=0.8)


def _april() -> dict:
    """r_173~r_8 (18초), 마장조. 공장이 두 칸 내려오지만 아직 집보다 위. 3마디('4월에 끝나지 않습니다')에서 아코디언이 한 번 크게 숨을 쉼."""
    P = [["Emaj7", "C#m7", "F#m7", "Amaj7"], ["E/G#", "C#m7", "F#7sus4", "F#7sus4"]]
    steel = [(3, "G#5", .4), (3.5, "G#5", .4), (4, "F#5", .8), (5, "F#5", .4), (5.5, "F#5", .4), (6, "E5", 1.5), (9, "C#5", .4), (9.5, "C#5", .4), (10, "D#5", 1.5), (17, "B4", .4), (17.5, "B4", .4), (18, "C#5", 1.5), (22, "B4", .4), (22.5, "B4", .4), (23, "C#5", 1)]
    horn = [(7, "G#4", 1), (8, "A4", 2), (12, "A4", .5), (12.5, "A4", .5), (13, "B4", 3), (19, "G#4", .5), (19.5, "G#4", .5), (20, "A#4", 1.8), (24, "G#4", 3)]
    breath = [(12, m, 3.8) for m in ("A3", "C#4", "E4", "G#4")]
    return _sec(_tempo("r_173", 12, "r_notend"), P, {"steel": _v(STEEL, steel, 70), "horn": _v(HORN, horn, 64), "bass": _part("fretless", _low(P), 78), "box": _part("accordion", _hold(P, up=-12, a=1, z=3) + _hold(P, up=-12, a=4), 42, 74),
                        "swell": _part("accordion", breath, 72, 54), "wood": _v(WOOD, _tick(P, rest=[(12, 16)]), 42)}, drums="pulse", gain=0.9)


def _night() -> dict:
    """r_until~r_tax (32초). 앞 3마디는 답이 없는 화음만(북·걸음 없음) → 3마디 눈 온 밤 → 6마디 고지서 → 9마디 176원: 집 가락이 공장 위로 올라섬 → 끝은 둘이 같은 크기로."""
    P = [["F#7sus4", "E6", "F#7sus4", "G#m7"], ["Emaj7", "C#m7", "G#m7", "Emaj7"], ["F#7sus4", "G#m7", "C#m7", "Emaj7"], ["F#7sus4", "F#7sus4", "F#7sus4", "F#7sus4"]]
    pan = [(13, "A#4", .5), (13.5, "A#4", .5), (14, "B4", 2), (17, "D#5", 1), (18, "B4", 2), (21, "G#4", .5), (21.5, "G#4", .5), (22, "A#4", 2)]
    horn = [(25, "F#4", .5), (25.5, "F#4", .5), (26, "G#4", 1.5), (29, "E4", .5), (29.5, "E4", .5), (30, "F#4", 1.5), (33, "G#4", .5), (33.5, "G#4", .5), (34, "B4", 1), (35, "C#5", 1), (36, "D#5", 3.5), (41, "E5", 2), (45, "C#5", 1), (47, "C#5", 1)]
    steel = [(27.5, "B4", .4), (28, "B4", .4), (28.5, "C#5", 1), (32, "B4", .4), (32.5, "B4", .4), (36.5, "G#4", .4), (37, "G#4", .4), (37.5, "F#4", 1), (42, "G#4", 1), (45, "G#4", 1), (47, "G#4", 1)]
    low = [e for e in _low(P, hits=((0, 3.4),)) if e[0] >= 12]
    return _sec(_tempo("r_until", 12, "r_avg"), P, {"air": _part("pad_metal", _hold(P, z=3), 50), "pan": _part("pan_flute", pan, 58, 84), "horn": _v(HORN, horn, 62), "steel": _v(STEEL, steel, 58), "bass": _part("fretless", low, 72),
                          "box": _part("accordion", _hold(P, up=-12, a=6), 40, 74), "wood": _v(WOOD, _tick(P, step=1.0, rest=[(0, 24)]), 38)}, gain=0.6)


def _count() -> dict:
    """r_310~r_apt (15초). 낮은 줄 하나가 차오르다 310에서 멈춤. 9박('4월부터')에 반음 위로 = 선을 넘은 칸. 여름·아파트는 다시 풀림. 딸깍 소리 자리라 악기는 적게."""
    P = [["Bm7", "Bm7", "Cmaj7", "Cmaj7"], ["Em9", "Amaj7", "F#7sus4", "F#7sus4"]]
    low = [(k * .5, "B1", .4) for k in range(13)] + [(9.5 + k * .5, "C2", .4) for k in range(13)] + [(16, "E2", 3.5), (20, "A1", 3.5), (24, "F#2", 3.5), (28, "F#2", 3.5)]
    rise = [(0, "F#3", 2), (2, "A3", 2), (4, "B3", 1), (5, "D4", 2.4), (9.5, "E4", 2.5), (12, "G4", 4), (16, "F#4", 3.5), (20, "E4", 3.5), (24, "C#4", 3.5), (28, "C#4", 3.5)]
    horn = [(13, "B4", .5), (13.5, "B4", .5), (14, "C5", 1.8), (17, "B4", .5), (17.5, "B4", .5), (18, "A4", 1.8), (21, "G#4", .5), (21.5, "G#4", .5), (22, "C#5", 2)]
    return _sec(_tempo("r_310", 9.5, "r_310", "4월부터"), P, {"low": _part("fretless", low, 80), "rise": _part("bassoon", rise, 62, 50), "horn": _v(HORN, horn, 58), "box": _part("accordion", _hold(P, up=-12, a=4), 42, 74)}, gain=0.8)


def _again() -> dict:
    """r_kwh (5.3초). 첫 가락이 나장조로 돌아와 처음으로 풀림 — 두 목소리가 한 음(시)에서 만남."""
    P = [["Emaj7", "B", "B", "B"]]
    steel = [(0, "B4", .4), (.5, "B4", .4), (1, "C#5", 1.5), (3, "C#5", .4), (3.5, "C#5", .4), (4, "D#5", 1.5), (6, "B4", 2)]
    horn = [(2, "G#4", 1), (4, "F#4", 1.5), (5.5, "A#4", .5), (6, "B4", 3)]
    return _sec(_tempo("g_182", 36, "g_flip"), P, {"steel": _v(STEEL, steel, 74), "horn": _v(HORN, horn, 64), "wood": _v(WOOD, _tick(P), 44), "bass": _part("fretless", _low(P), 76), "box": _part("accordion", _hold(P, up=-12, a=1), 44, 74)}, gain=0.8)


SCORE = {
    "default": "meter", "fx": "cc0",
    "sections": {"meter": _meter(), "bill": _bill(), "surge": _surge(), "levers": _levers(), "open": _open(), "crack": _crack(), "hold": _hold1(), "ease": _ease(), "scales": _scales(),
                 "april": _april(), "night": _night(), "count": _count(), "again": _again()},
}

# ---------------------------------------------------------------- 비트 → 음악 구간. 바뀌는 비트만 적음 (적힌 비트마다 그 구간을 1마디부터 새로 연주). "stop" = 음악 없음
MUS = {
    "g_182": "meter", "g_ask": "stop",
    "s_still": "bill", "s_double": "surge", "s_only": "levers", "s_april": "open",
    "j_before": "stop", "j_46": "crack", "j_flat": "hold", "j_home": "stop", "j_six": "ease", "j_same": "scales",
    "r_173": "april", "r_until": "night", "r_310": "count", "r_kwh": "again", "r_bill": "stop",
}

# ---------------------------------------------------------------- 비트 음량 (dB). 음악·효과음·장소 소리에 함께 걸림. 정점 앞 −12 → 정점 +4
LEVELS = {
    "g_hook": 1.0, "g_who": 0.0, "g_unit": -1.0, "g_182": 0.0, "g_159": 0.0, "g_1973": 0.0, "g_why": -1.0, "g_decades": -1.5, "g_flip": 1.0, "g_ask": -10.0,
    "s_still": -4.0, "s_both": -2.0, "s_debt": -2.0, "s_double": 3.0, "s_cheap": 1.0, "s_385": 0.0, "s_only": 0.5, "s_reason": -1.5, "s_2024": 1.0, "s_top": 1.5, "s_april": -0.5, "s_back": -2.0, "s_end": -4.0,
    "j_before": -12.0, "j_2019": 4.0, "j_46": 2.0, "j_2015": 1.0, "j_flat": -5.0, "j_home": -9.0, "j_six": -1.0, "j_three": -1.0, "j_heat": -0.5, "j_summer": -1.0, "j_same": -2.0, "j_wide": 1.0,
    "r_gap": -5.0, "r_173": 0.0, "r_notend": 1.5, "r_8": -1.0, "r_until": -4.0, "r_avg": -3.5, "r_332": -2.5, "r_176": -0.5, "r_tax": -3.0,
    "r_310": 1.0, "r_summer": -1.0, "r_apt": -2.0, "r_kwh": 0.0, "r_bill": -6.0,
}

# ---------------------------------------------------------------- 장소 소리
# 세기 1.0 으로 깔았을 때의 크기(LUFS)를 이름·다듬기마다 재서(2027-01-01) 모두 −28 로 맞춘 뒤, 표의 dB 만큼 더함 → 표의 dB = 곧 들리는 크기 차이.
PLACE = {                                                           # 이름: (소리, 세기 1 의 LUFS, 다듬기)
    "계량기": ("server", -14.2, {"lp": 420}),                         # 원판을 돌리는 낮은 전기 웅 (고음을 깎아 데이터센터의 바람과 '삑'은 없음)
    "원판": ("clock", -20.0, {"clip": 1, "lp": 1500, "from": 0.0}),    # 원판이 한 바퀴 돌 때마다 작게 '똑' — 진짜 녹음, 유리 덮개 너머처럼 고음을 깎음
    "전기": ("server", -13.9, {"lp": 800}),                           # 열선 · 냉장고 · 에어컨
    "방": ("room", -14.6, {}),
    "바람": ("camp", -17.3, {"lp": 900}),                             # 높은 곳의 바람 (모닥불 튀는 소리는 깎여 없음)
    "기계": ("machine", -10.2, {}), "공장": ("mill", -10.2, {"clip": 1}), "쇳물": ("fire", -16.1, {}),
    "거리": ("street", -21.8, {"clip": 1, "from": 13.0}), "새": ("birds", -12.2, {}), "밤": ("night", -13.0, {}), "밤도시": ("citynight", -14.7, {}),
    "항구": ("harbor", -14.7, {}), "사람들": ("bank", -16.6, {"clip": 2, "hp": 160}), "비": ("rain", -16.0, {"clip": 2, "from": 18.0}),
}
TAIL = 0.5                                                          # 엔진이 dur 뒤로 0.5초를 더 깔고 그 끝에서 사라짐 → 표의 끝이 진짜 끝이 되게 뺌


def _g(place: str, db: float) -> float:
    return round(10 ** ((-28.0 + db - PLACE[place][1]) / 20), 4)


# 한 비트 = 한 장소인 곳 (다듬기 없이 이름만 받음)
AMB = {
    "g_182": ("room", _g("방", -2)), "g_decades": ("harbor", _g("항구", 2)),
    "s_both": ("room", _g("방", -2)), "s_2024": ("room", _g("방", -1)), "s_top": ("bank", _g("사람들", 2)), "s_back": ("room", _g("방", -1)),
    "j_2015": ("room", _g("방", -2)),
    "r_173": ("room", _g("방", -2)), "r_notend": ("birds", _g("새", 1)), "r_310": ("room", _g("방", -3)), "r_tax": ("room", _g("방", -1)),
}
METER = ("계량기+원판",)                                            # 전기 웅 + 한 바퀴마다 '똑' (원판은 1dB 크게)
CLOSE = "말끝+2.0"                                                  # 마지막 손잡이가 닫히는 때: 질문이 끝나고 2초 뒤
# 비트 중간에 바뀌거나 비트를 넘어가는 곳: (비트, 시작 초 또는 "낱말", 끝 = 초 · "낱말" · "비트끝" · (다른 비트, 시각), 장소, dB, 더 다듬기)
_ROWS = [
    ("g_hook", 0.0, "비트끝+0.1", "기계", 2, {"fi": 0.9, "fo": 0.3}),                                            # 바늘이 돌며 올라오는 기계 울림
    ("g_who", -0.2, "비트끝", "쇳물", 5, {"fi": 0.15, "fo": 0.3}), ("g_who", -0.2, "비트끝", "공장", 0, {"fi": 0.2, "fo": 0.3}),     # 누구인지 소리가 먼저
    ("g_unit", 0.0, "비트끝+0.1", "방", 0, {"fi": 0.1, "fo": 0.3}), ("g_unit", "전열기를+0.1", "비트끝", "전기", 7, {"fi": 0.7, "fo": 0.1}),
    ("g_159", 0.0, ("g_1973", "비트끝"), *METER, -1, {"fi": 0.5, "fo": 0.3}),                                    # 1973년으로 가도 그대로(쓴 양은 안 바뀜)
    ("g_why", 0.2, "전기를", "바람", 3, {"fi": 0.2, "fo": 0.2}), ("g_why", 0.2, "전기를", "전기", -2, {"fi": 0.2, "fo": 0.2, "hp": 90}), ("g_why", "전기를", "비트끝", "방", -2, {"fi": 0.2, "fo": 0.3}),
    ("g_flip", 0.0, "또", "방", -1, {"fi": 0.1, "fo": 0.15}), ("g_flip", "또", "비트끝", "밤도시", 2, {"fi": 0.2, "fo": 0.2}),
    ("g_ask", -0.05, ("s_still", 1.8), *METER, 8, {"fi": 0.3, "fo": 0.35}),                                     # LEVELS −10 을 지나서도 들리게. 질문 카드를 넘어 승으로 이어짐
    ("s_still", 1.5, "요금이", "새", 3, {"fi": 0.4, "fo": 0.2}), ("s_still", 1.5, "요금이", "거리", 1, {"fi": 0.4, "fo": 0.2}), ("s_still", "요금이", "비트끝", "방", 0, {"fi": 0.2, "fo": 0.3}),
    ("s_debt", 0.3, "비트끝", *METER, 0, {"fi": 0.3, "fo": 0.04}), ("s_debt", "2022년에", "비트끝", "바람", 4, {"fi": 0.5, "fo": 0.04}),            # s_double 에서 뚝
    ("s_double", "도매시장에서", "비트끝", "전기", 1, {"fi": 0.3, "fo": 0.2, "hp": 110}),
    ("s_cheap", -0.1, "비트끝", "비", 3, {"fi": 0.2, "fo": 0.3}),                                                # 비 오는 밤거리
    ("s_only", 0.0, "큰 공장", "항구", 5, {"fi": 0.2, "fo": 0.15}), ("s_only", 0.0, "큰 공장", "공장", -3, {"fi": 0.2, "fo": 0.15}), ("s_only", "큰 공장", "비트끝", "방", -1, {"fi": 0.1, "fo": 0.2}),
    ("s_reason", 0.3, "큰 기업은", "전기", 2, {"fi": 0.15, "fo": 0.06}), ("s_reason", "큰 기업은-0.08", "비트끝", "기계", 7, {"fi": 0.05, "fo": 0.3}), ("s_reason", "큰 기업은-0.08", "비트끝", "공장", 3, {"fi": 0.05, "fo": 0.3}),          # 냉장고 웅 → 자동차 조립 줄, 크기를 확 벌림
    ("s_april", -0.1, "비트끝", "바람", 3, {"fi": 0.3, "fo": 0.4}), ("s_april", -0.1, "비트끝", "밤도시", 1, {"fi": 0.3, "fo": 0.4}), ("s_april", -0.1, "비트끝", "전기", -3, {"fi": 0.3, "fo": 0.4, "hp": 90}),        # 밤 철탑: 높은 바람 · 발밑의 서울 · 전선 울림
    ("s_end", -0.15, "비트끝", *METER, 3, {"fi": 0.3, "fo": 0.3}),                                                # 계량기 둘이 다시 걸림. s_end 뒤 음악이 끊기고 이 소리만
    ("j_before", -0.1, "말끝+0.1", *METER, 5, {"fi": 0.3, "fo": 0.12}),                                         # 말이 끝나면 이것까지 끊어 정적
    ("j_2019", "공장이", "비트끝+0.3", *METER, 1, {"fi": 0.8, "fo": 0.4}),                                       # 여운 속에 다시 돎
    ("j_flat", 0.0, "비트끝", "공장", 4, {"fi": 0.3, "fo": 0.2, "lp": 2400}), ("j_flat", 0.0, "비트끝", "기계", 1, {"fi": 0.3, "fo": 0.2, "lp": 900}),           # 넓은 공장 안, 수레가 천천히 지나감
    ("j_six", "요금은-0.1", ("j_three", "한 칸에"), "방", 0, {"fi": 0.15, "fo": 0.15}),                             # j_home 의 쉼이 끝나고 계단이 보일 때부터 전구 앞까지
    ("j_three", "한 칸에-0.08", "비트끝", "전기", 2, {"fi": 0.2, "fo": 0.3, "hp": 110}),                             # 전구의 가는 떨림
    ("j_heat", 0.0, "폭염+0.6", "거리", 2, {"fi": 0.15, "fo": 0.5, "lp": 1200}), ("j_heat", "폭염", "비트끝", "전기", 6, {"fi": 0.4, "fo": 0.15}), ("j_heat", "폭염", "비트끝", "바람", 2, {"fi": 0.5, "fo": 0.15}),       # 창 너머 거리 → 에어컨 바람
    ("j_summer", 0.0, "비트끝", "전기", 4, {"fi": 0.1, "fo": 0.3}), ("j_summer", 0.0, "비트끝", "거리", 2, {"fi": 0.2, "fo": 0.3}),                    # 끝까지 실외기 앞
    ("j_same", 0.0, ("r_gap", "비트끝"), *METER, 2, {"fi": 0.4, "fo": 0.4}),                                     # 카드를 넘어 r_gap 끝까지
    ("r_8", 0.0, "그만큼+0.15", "전기", -1, {"fi": 0.2, "fo": 0.15, "hp": 110}), ("r_8", "그만큼+0.1", "비트끝", "방", 0, {"fi": 0.15, "fo": 0.3}),
    ("r_until", 0.0, "정부는", *METER, 3, {"fi": 0.4, "fo": 0.15}), ("r_until", "정부는", "비트끝", "바람", 5, {"fi": 0.15, "fo": 0.3}), ("r_until", "정부는", "비트끝", "사람들", -3, {"fi": 0.2, "fo": 0.3, "lp": 900}),
    ("r_avg", 0.0, "비트끝", "밤", 3, {"fi": 0.4, "fo": 0.4}),                                                   # 눈 온 밤의 고요
    ("r_332", 0.0, "이 요금을", "거리", 3, {"fi": 0.15, "fo": 0.2}), ("r_332", "이 요금을", "비트끝", "방", 0, {"fi": 0.2, "fo": 0.3}),
    ("r_176", 0.0, "비트끝", "방", 0, {"fi": 0.2, "fo": 0.3}), ("r_176", 0.0, "비트끝", "원판", 0, {"fi": 0.2, "fo": 0.3}),
    ("r_summer", 0.35, "비트끝", "거리", 3, {"fi": 0.15, "fo": 0.2}), ("r_summer", 0.35, "비트끝", "전기", 2, {"fi": 0.2, "fo": 0.2}),
    ("r_apt", 0.3, "비트끝", "바람", 5, {"fi": 0.15, "fo": 0.3}),
    ("r_kwh", 0.0, "비트끝", "방", 0, {"fi": 0.2, "fo": 0.2}), ("r_kwh", "전열기를+0.05", ("r_bill", 0.1), "전기", 7, {"fi": 0.5, "fo": 0.2}),
    ("r_bill", 0.0, CLOSE, "전기", 4, {"fi": 0.2, "fo": 0.06, "hp": 110}),                                        # 아직 켜진 전열기
    ("r_bill", -0.1, CLOSE, *METER, 9, {"fi": 0.4, "fo": 0.06}),                                                 # 철컥과 함께 멈춤
]


# ---------------------------------------------------------------- 물건의 소리 (비트: [(소리, 세기, 비트 시작부터 초 또는 "낱말±초", 더)])
def _lever(at, g: float = 1.0, d: float = 0.15) -> list:
    """요금 손잡이 '철컥': 걸쇠가 풀리고(at) d초 뒤 무거운 쇠뭉치가 다음 눈금에 닿음(화면 손잡이는 0.22초에 한 눈금). 첫 장면·승·마지막에서만 (다른 자리에 쓰면 뜻이 흐려짐)."""
    word, _, off = (str(at), "", "0") if isinstance(at, (int, float)) else at.partition("+")
    base = float(at) if isinstance(at, (int, float)) else float(off or 0)
    a = (lambda d: round(base + d, 3)) if isinstance(at, (int, float)) else (lambda d: f"{word}+{base + d:.2f}")
    return [("m_tap", 0.45 * g, a(0.0), {"pitch": 1.35, "pan": 0.0}), ("v_tag", 0.45 * g, a(0.02)), ("m_knock", 0.6 * g, a(d), {"pan": 0.0}), ("m_click", 0.9 * g, a(d + 0.02), {"pitch": 0.5, "pan": 0.0})]


def _click(at, g: float = 1.0, pitch: float = 1.0) -> tuple:
    """한 칸 '딸깍' — g_unit · r_310 · r_kwh 에서만."""
    return ("m_click", round(1.5 * g, 3), at, {"pitch": pitch, "pan": 0.15})


def _fill(t0: float, t1: float, n: int, g0: float = 0.25, g1: float = 0.55, pitch: float = 1.0) -> list:
    """전기 칸이 차오름: 화면의 칸(cut.js 의 eio)과 같은 빠르기로 딸깍 — 드문드문 → 빗소리 → 선 앞에서 느려져 멈춤."""
    inv = lambda y: (y / 4) ** (1 / 3) if y < 0.5 else 1 - ((1 - y) * 2) ** (1 / 3) / 2                     # noqa: E731
    return [_click(round(t0 + (t1 - t0) * inv((k + 0.5) / n), 3), g0 + (g1 - g0) * k / n, pitch) for k in range(n)]


# 물건 소리를 적을 때: sfxlib.thin 이 같은 무리(slide·place / coin·coins / flip / pen / stamp·sub)를 0.4초 안에 겹치면 하나만 남긴다 → 0.4초보다 촘촘한 자리는 m_tap(묶이지 않음).
# 종이 넘김(m_flip)은 녹음마다 소리 나는 때가 0.1~0.7초로 달라 한 박 먼저 두고, 장이 닿는 순간은 m_place·m_tap 이 맞춘다. 정적 곁(j_before·j_2019·j_home)과 고른 네 장(j_flat)에는 쓰지 않는다.
SHOT_SFX: dict = {
    # 기
    "g_hook": _lever(0.28, 0.85, 0.22) + [("m_tap", 0.16, "손님이+0.52", {"pitch": 2.0})],                            # 손이 도는 때 0.3~0.6초 · 계기 바늘이 가서 서는 때
    "g_unit": [("m_tap", 0.5, "전열기를+0.12", {"pitch": 0.9}), ("m_slide", 0.24, "한 시간-0.12"), _click("칸입니다+0.18", 1.3)],       # 플러그 · 계량기 들어옴 · 한 칸
    "g_182": [("m_slide", 0.34, "182원을-0.6"), ("m_place", 0.36, "182원을+0.03"), ("m_tap", 0.3, "182원을+0.1", {"pitch": 1.7})],     # 계량기가 가운데로 · 값표가 걸림
    "g_159": [("m_slide", 0.2, "우리-0.12"), ("m_place", 0.26, "159원입니다+0.03"), ("m_tap", 0.2, "159원입니다+0.1", {"pitch": 2.0}), ("m_coins", 0.45, "둘+0.12", {"dur": 0.7}), ("m_coin", 0.34, "한 해-0.06")],       # 스물세 닢, 마지막 한 닢
    "g_1973": [("m_flip", 0.7, "예전엔-0.1"), ("v_flap", 0.16, "예전엔+0.1", {"dur": 1.55}), ("m_place", 0.36, "1973년에+0.14"), ("m_slide", 0.32, "집의-0.1"), ("m_pen", 0.3, "절반도", {"dur": 0.35})],         # 막대 둘이 섬 · 절반 금
    "g_why": [("m_pen", 0.6, "전기를+0.14", {"dur": 0.7})] + [("m_pen", 0.3, f"집집마다+{k * 0.42:.2f}", {"dur": 0.28}) for k in range(3)],
    "g_decades": [("m_place", 0.28, "공장이-0.06"), ("m_place", 0.28, "공장이+0.39")],
    "g_flip": [("m_flip", 0.7, "뒤집혔습니다-0.16"), ("m_stamp", 0.5, "뒤집혔습니다+0.12"), ("m_coins", 0.22, "뒤집혔습니다+0.28", {"dur": 0.3}), ("m_place", 0.22, "또+0.03"), ("m_flip", 0.36, "우리-0.14"), ("m_place", 0.26, "우리+0.2")],
    # 승
    "s_still": _lever("2023년", 0.4),
    "s_both": _lever("같이+0.1", 1.0) + [("m_knock", 0.5, "같이+0.27")],                                         # 셋이 한 소리로
    "s_debt": [("m_knock", 0.55, "한전+0.05"), ("g_pop", 0.12, "적자가")],
    "s_double": [("m_cash", 1.0, 0.02), ("g_pop", 0.14, "두 배가"), ("m_stamp", 0.45, "두 배가+0.36")],                 # 전광판 숫자 · '2배' 도장
    "s_cheap": [("v_flap", 0.3, "한전은", {"dur": 0.35}), ("v_flap", 0.3, "값보다-0.25", {"dur": 0.6})],                   # 영수증 드르륵: 첫 줄 · 사 온 값과 판 값이 잇달아
    "s_385": [("m_slide", 0.5, "그해까지-0.05"), ("m_coins", 0.34, "쌓인+0.05", {"dur": 0.35}), ("m_coin", 0.34, "쌓인+0.55"), ("m_stamp", 0.35, "38조+0.05")],        # 서랍이 열리고, 비고, 마지막 한 닢
    "s_only": [("m_tap", 0.3, 0.45, {"pitch": 1.9, "pan": -0.4}), ("m_tap", 0.22, 1.35, {"pitch": 1.7, "pan": 0.4})] + _lever("올랐습니다", 0.95),        # 먼 조선소의 쇠 소리 · 손잡이 하나만
    "s_2024": _lever("작은 공장+0.2", 0.75) + _lever("요금까지+0.1", 0.95) + [("m_tap", 0.34, "더 올렸습니다", {"pitch": 1.2})],         # 조정표의 도장 둘은 화면이 냄
    "s_top": [("m_tap", 0.2, "가게나+0.06", {"pitch": 2.1}), ("m_tap", 0.28, "비싸게+0.06", {"pitch": 2.1})],
    "s_back": [("v_flap", 0.12, "내렸을", {"dur": 0.55}), ("m_place", 0.34, "때+0.03")],                            # 거꾸로 가는 점선 · 빈 값표
    "s_end": [("m_pen", 0.26, "더 싼", {"dur": 0.4}), ("m_slide", 0.3, "4월이면-0.05")],
    # 전: 정적 → 쾅 → 부채 → 다가서는 동전
    "j_before": [("m_slide", 0.55, "이미-0.08"), ("m_slide", 0.36, "뒤집혔습니다-0.08")],                             # 두 번에 나눠 들리다 멈춤
    "j_2019": [("v_whoosh", 0.4, "2019년에-0.28"), ("m_stamp", 0.7, "2019년에-0.06"), ("m_knock", 0.45, "2019년에-0.03", {"pan": 0.0}), ("m_sub", 0.4, "2019년에+0.4"), ("m_sub", 0.22, "2019년에+0.95"), ("m_pen", 0.24, "더 비쌌습니다", {"dur": 0.4})],
    "j_46": [("m_flip", 0.5, "46년-0.42"), ("v_flap", 0.3, "46년-0.28", {"dur": 0.68}), ("m_tap", 0.6, "한 번도")],
    "j_2015": [("m_flip", 0.6, "2015년만-0.08"), ("m_place", 0.28, "2015년만+0.48"), ("m_coins", 0.5, "16원-0.02", {"dur": 0.7}), ("m_coins", 0.42, "한때는", {"dur": 0.8}),
               ("m_slide", 0.5, "공장 요금이"), ("m_coins", 0.4, "공장 요금이+0.25", {"dur": 1.0}), ("m_slide", 0.4, "공장 요금이+0.6"), ("m_place", 0.45, "공장 요금이+1.48")],            # 나무 자가 동전을 밀고 가 섬
    "j_flat": [("v_flap", 0.12, "4년+0.1", {"dur": 0.9}), *[("m_tap", 0.24, f"4년+{0.24 + 0.25 * k:.2f}", {"pitch": 1.6}) for k in range(4)]],        # 장 넷이 고르게 닿음
    "j_home": [("v_whoosh", 0.7, "우리-0.12"), ("m_place", 0.45, "우리+0.46")],             # 줄이 풀려 내려오다 섬. 뒤는 비움
    "j_six": [("m_tap", 0.34 + 0.04 * i, t, {"pitch": p}) for i, (t, p) in enumerate(zip([round(_at("j_six", "많이") + (_at("j_six", "여섯이었습니다") - _at("j_six", "많이")) * k / 5, 2) for k in range(6)], (0.75, 0.84, 0.94, 1.06, 1.19, 1.33)))],
    "j_three": [("m_slide", 0.3, "정부가-0.05"), ("m_knock", 0.5, "셋으로-0.02"), ("m_sub", 0.45, "셋으로+0.03"), ("m_slide", 0.34, "13원을-0.28"), ("m_place", 0.28, "13원을+0.14")],
    "j_heat": [("g_pop", 0.14, "폭염"), ("m_slide", 0.26, "여름-0.08"), ("m_tap", 0.26, "두+0.1", {"pitch": 1.3})],             # 리모컨 삑 · 종이 · 딱지
    "j_summer": [("m_place", 0.28, "아예+0.03"), ("m_stamp", 0.45, "여름마다+0.06"), ("m_pen", 0.24, "비쌌던", {"dur": 0.4}), ("m_sub", 0.25, "2019년이")],
    "j_same": [("m_flip", 0.5, "올리기-0.1"), ("m_slide", 0.24, "둘은-0.05"), ("m_tap", 0.22, "둘은+0.45", {"pitch": 1.2})],         # 둘이 다가와 맞섬
    "j_wide": [("m_flip", 0.75, "공장이-0.12"), ("m_coins", 0.65, "크게", {"dur": 1.5})],
    # 결
    "r_gap": [("m_coin", 0.3, "벌어진+0.05"), ("m_slide", 0.3, "4월에-0.05"), ("m_coins", 0.26, "줄어듭니다-0.05", {"dur": 0.55})],        # 아홉 닢이 떪
    "r_173": [("m_flip", 0.7, "173원입니다-0.12"), ("m_coins", 0.45, "173원입니다+0.35", {"dur": 1.1, "pan": -0.5}), ("m_pen", 0.2, "2025년", {"dur": 0.3}), ("m_tap", 0.4, "14원+0.27")],
    "r_notend": [("m_place", 0.32, "4월에+0.04")],                                                          # 달력
    "r_8": [("m_tap", 0.3, "마지막으로", {"pitch": 1.8}), ("m_coins", 0.32, "그만큼+0.18", {"dur": 0.4}), ("m_pen", 0.34, "올라도", {"dur": 0.3}), ("m_slide", 0.36, "올라도+0.3"), ("m_coin", 0.2, "쌉니다+0.05")],
    "r_until": [("m_slide", 0.22, "언제까지-0.05"), ("m_slide", 0.22, "공장-0.05"), ("m_flip", 0.45, "바뀌느냐에-0.1"), ("m_place", 0.26, "바뀌느냐에+0.58"), ("m_tap", 0.28, "정하지+0.06", {"pitch": 1.1})],        # 백지로 넘어감 · '미정'
    "r_avg": [*[("m_tap", round(0.2 - 0.02 * i, 2), f"많이+{i * 0.2:.1f}", {"pitch": 2.1 - 0.05 * i, "pan": p}) for i, p in enumerate((-0.3, -0.45, 0.0, 0.15, 0.45))], ("m_tap", 0.22, "비쌉니다", {"pitch": 1.5}), ("m_coins", 0.16, "집 요금이+0.05", {"dur": 0.5}),
              ("v_whoosh", 0.3, "4월이면"), ("m_tap", 0.3, "비싸게", {"pitch": 1.5}), ("m_tap", 0.34, "넘어가는", {"pitch": 1.6})],
    "r_332": [("m_rip", 0.14, "네 식구가-0.62"), ("m_crumple", 0.2, "네 식구가-0.26"), ("m_pen", 0.45, "4월에+0.1", {"dur": 0.45}), ("m_tap", 0.26, "332칸을+0.32", {"pitch": 1.2})],         # 봉투 · 펴짐 · 형광펜 · 금액
    "r_176": [("m_pen", 0.3, "할인이", {"dur": 0.3}), ("m_pen", 0.36, "한 칸에", {"dur": 0.5}), ("m_slide", 0.4, "정부가-0.15"), ("m_tap", 0.28, "정부가+0.3", {"pitch": 1.3}), ("m_pen", 0.22, "공장 평균보다", {"dur": 0.35}), ("m_stamp", 0.35, "비쌉니다+0.05")],
    "r_tax": [("m_tap", 0.4, "세금과", {"pitch": 1.1, "pan": -0.3}), ("m_tap", 0.4, "기금은", {"pitch": 1.1, "pan": 0.3})],
    "r_310": _fill(_at("r_310", "저압"), _at("r_310", "310칸쯤이+0.3"), 44) + [_click("310칸쯤이+0.45", 1.5)]
             + [_click(f"많이+{k * 0.27 + 0.04:.2f}", 0.8, 1.06) for k in range(6)] + _fill(_at("r_310", "많이+1.55"), _at("r_310", "비싸게+0.25"), 9, 0.3, 0.36, 1.06),                # 넘은 칸은 반음 높게, 끝은 주르륵
    "r_summer": [("m_slide", 0.5, "기준이-0.12"), ("m_pen", 0.3, "기준이+0.35", {"dur": 0.22})],
    "r_apt": [("m_tap", 0.28, "단지마다", {"pitch": 1.0, "pan": -0.4}), ("m_tap", 0.28, "다르게", {"pitch": 1.25, "pan": 0.0}), ("m_tap", 0.28, "매겨서", {"pitch": 1.5, "pan": 0.4}), ("m_slide", 0.36, "기준이")],
    "r_kwh": [_click("칸을", 1.2), ("m_tap", 0.5, "전열기를-0.02", {"pitch": 0.9}), _click("만큼입니다+0.28", 1.3)],                               # 첫머리와 같은 순서
    "r_bill": [("m_slide", 0.6, 0.0), ("m_crumple", 0.3, 0.12), ("m_pen", 0.34, "사용량이", {"dur": 0.38})] + _lever(round(_at("r_bill", CLOSE), 2), 2.4),
}


def _spread() -> None:
    """_ROWS → SHOT_SFX 에 더함."""
    for beat, at, to, place, db, how in _ROWS:
        last, cue = to if isinstance(to, tuple) else (beat, to)
        dur = T[last]["t0"] + _at(last, cue) - T[beat]["t0"] - _at(beat, at)
        for name in place.split("+"):
            kind, _lu, base = PLACE[name]
            SHOT_SFX.setdefault(beat, []).append((kind, _g(name, db + (name == "원판")), at, {**base, **how, "dur": round(dur - TAIL, 2)}))


_spread()


def _check() -> None:
    from ...media.sfxlib import sounds
    from ..qa import AMBIENT
    from ._el_script import S
    keys = [kw["k"] for _, _, kw in S]
    assert list(LEVELS) == keys, "LEVELS 의 비트 이름·순서가 대본과 다름"
    assert set(MUS) | set(AMB) | set(SHOT_SFX) <= set(keys) and set(MUS.values()) <= set(SCORE["sections"]) | {"stop"}
    assert min(LEVELS, key=LEVELS.get) == "j_before" and max(LEVELS, key=LEVELS.get) == "j_2019" and LEVELS["j_2019"] - LEVELS["j_before"] >= 8, "정점 앞이 가장 조용 · 정점이 가장 큼"
    mute = {n for n in [a for a, _ in AMB.values()] + [r[0] for L in SHOT_SFX.values() for r in L] if not sounds(n, "score")}
    assert not mute, f"소리가 안 나는 이름: {sorted(mute)}"
    assert {a for a, _ in AMB.values()} | {PLACE[n][0] for r in _ROWS for n in r[3].split("+")} <= AMBIENT
    tick = {k for k, L in SHOT_SFX.items() for r in L if r[0] == "m_click" and r[3]["pitch"] >= 1}
    assert tick == {"g_unit", "r_310", "r_kwh"}, "한 칸 '딸깍'은 세 곳에서만"
    for name, s in SCORE["sections"].items():
        for p, x in s["parts"].items():
            assert 16 * len(s["prog"]) - 1 < max(b + d for b, _, d in x["theme"]) <= 16 * len(s["prog"]) + 0.01, f"{name}.{p}: 가락 길이가 화음과 어긋남 (중간에 처음부터 다시 연주됨)"
    assert not [n for n, s in SCORE["sections"].items() if n != "again" and any(c in ("B", "Bmaj7", "Badd9", "B6") for c in _flat(s["prog"]))], "나장조 으뜸화음은 r_kwh 에서 처음"


_check()


def retime() -> None:
    """지금 목소리(캐시)의 낱말 시각으로 시각표를 새로 씀."""
    import importlib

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
        out[b["k"]] = {"t0": round(float(b["t0"]), 2), "len": round(float(b["t1"] - b["t0"]), 2), "end": round(float(ws[-1]["end"] - b["t0"]), 2), "w": [[cutroom._n(w["text"]), round(float(w["start"] - b["t0"]), 2)] for w in ws]}
    TIMES_FILE.write_text("{\n" + ",\n".join(f"{json.dumps(k)}: {json.dumps(v, ensure_ascii=False)}" for k, v in out.items()) + "\n}\n", encoding="utf-8")
    me = importlib.import_module("shorts.motion.eps._el_sound")
    marks = [(k, m) for k, m in me.MUS.items()]
    for (k, m), (z, _) in zip(marks, marks[1:] + [(None, None)]):
        if m != "stop":
            s, dur = me.SCORE["sections"][m], out[z]["t0"] - out[k]["t0"]
            print(f"{m:8s} {out[k]['t0']:6.1f}초  {dur:5.1f}초 = {dur * s['bpm'] / 240:4.1f}마디 / 악보 {4 * len(s['prog'])}마디")


if __name__ == "__main__":
    retime()
