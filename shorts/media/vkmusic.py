"""경제 롱폼 3편 '대통령 대 중앙은행'(1970년대 물가와 볼커) 전용 배경음악·효과음·장소 소리 (mood 'seventies', 2026-12-08).

영상미 계획 7번 "코드 합성 악기 → 실제 악기 소리": 곡은 코드로 짓고(MIDI), 소리는 실제 악기를 녹음한 사운드폰트로 냄.
  사운드폰트 = MuseScore_General (S. Christian Collins 외, MIT · 일부 CC0·퍼블릭 도메인) — 데비안 패키지 musescore-general-soundfont,
  없으면 FluidR3_GM (Frank Wen, MIT). 연주 = fluidsynth. 설명란 [자료]에 이름을 밝힘.
시대마다 다른 소리 (골드러시 편의 포크·신스, 버핏 편의 피치카토와 겹치지 않음):
  soul    1970~72 닉슨·번스: 로즈 전자 피아노 · 핑거 베이스 · 칭 기타 · 현악 · 플루트 주제 (필라델피아 소울)
  funk    1971~72 닉슨 쇼크·호황: 클라비넷 16분 · 슬랩 베이스 · 브라스 찌르기 · 탬버린
  oil     1973~74 석유 파동: 콘트라베이스 오스티나토 · 트레몰로 현 · 팀파니 · 약음 트럼펫 (70년대 음모 영화)
  win     1974 포드 'WIN': 브라스 행진 · 글로켄슈필 · 튜바 · 스네어 (씁쓸한 광고 노래)
  slump   1975~79 스태그플레이션·카터: 느린 로즈 · 테너 색소폰 · 업라이트 베이스 · 라이드
  volcker 1979~81 볼커: 단조 디스코(옥타브 신스 베이스 · 네 박 킥 · 신스 브라스 · 스윕 패드)
  pain    1981~82 불황: 피아노 · 첼로 · 느린 현
  now     2026 지금: 스타카토 피아노 오스티나토 · 서브 베이스 · 헤일로 패드 · 낮은 킥·클랩
  answer  답: 소울 주제를 장조로 (로즈 · 현 · 플루트) · outro · stop(정적)
효과음(이 편만): 채널 돌리는 TV(장면 전환) · 슬라이드 영사기 '찰칵'(사진이 놓일 때) · 기계식 금전 등록기 · 주유소 종 · 플랩 숫자판 ·
  릴 테이프 · 의사봉 · 가격표 총 · 오케스트라 히트(큰 공개만) · 전화벨 · 박수 · 말풍선(로즈 '띵', 생각 = 비브라폰 두 음).
장소 소리(합성): gasline 주유 줄(공회전·경적) · crowd 웅성임 · tvroom 거실 TV · newsroom 텔레타이프·전화 · hall 큰 회의장 · traffic 70년대 거리.
반환 = (음악, 효과음, 장소 소리) 각 (2, N) float32.
"""

from __future__ import annotations

import hashlib
import json
import subprocess
import tempfile
from pathlib import Path

from .bgm import SR, _add, _hp, _lp, _reverb
from .mystery import _sections

SOUNDFONTS = (Path("/usr/share/sounds/sf3/MuseScore_General_Full.sf3"), Path("/usr/share/sounds/sf3/MuseScore_General.sf3"),
              Path("/usr/share/sounds/sf2/FluidR3_GM.sf2"))
CACHE = Path(__file__).resolve().parents[2] / "output" / "cache" / "vkmus"
VERSION = 3                                                        # 곡을 고치면 올림 (캐시 무효)


def soundfont() -> Path:
    for p in SOUNDFONTS:
        if p.exists():
            return p
    raise RuntimeError("실제 악기 소리 꾸러미가 없습니다 → apt-get install -y fluidsynth musescore-general-soundfont 를 먼저 실행하세요")


# ============================================================ 곡 (구간 → MIDI 트랙)
# 구간: (BPM, 그루브 swing, 시대 'x'(70년대 테이프 질감) / 'n'(지금, 깨끗하게))
KINDS = {"soul": (94, 0.06, "x"), "funk": (104, 0.04, "x"), "oil": (80, 0.0, "x"), "win": (116, 0.0, "x"), "slump": (72, 0.12, "x"),
         "volcker": (118, 0.0, "x"), "pain": (66, 0.0, "x"), "now": (100, 0.0, "n"), "answer": (88, 0.05, "x"), "outro": (80, 0.05, "x")}
ALIAS = {"setup": "soul", "hook": "now", "build1": "funk", "tension": "oil", "drop": "answer", "urgent": "volcker", "grand": "answer"}
GAIN = {"soul": 1.0, "funk": 0.95, "oil": 1.05, "win": 0.9, "slump": 1.0, "volcker": 0.95, "pain": 1.1, "now": 1.0, "answer": 1.0, "outro": 0.85}

# 화성 (베이스 근음, 화음 보이싱) — 4마디 A / 4마디 B
PROG = {
    "soul": ([(45, (55, 60, 64, 67)), (38, (54, 57, 60, 64)), (43, (54, 59, 62, 66)), (36, (55, 59, 62, 64))],        # Am7 D9 Gmaj7 Cmaj7
             [(41, (57, 60, 64, 65)), (40, (55, 59, 62, 64)), (38, (53, 57, 60, 64)), (40, (56, 59, 62, 64))]),       # Fmaj7 Em7 Dm7 E7
    "funk": ([(40, (55, 59, 62, 66)), (40, (55, 59, 62, 66)), (45, (55, 59, 61, 64)), (40, (55, 59, 62, 66))],        # Em9 Em9 A13 Em9
             [(48, (55, 59, 62, 64)), (45, (55, 59, 61, 64)), (47, (57, 62, 63, 66)), (47, (57, 62, 63, 66))]),       # Cmaj9 A13 B7#9
    "oil": ([(38, (62, 65, 69)), (38, (62, 65, 69)), (34, (62, 65, 70)), (33, (61, 64, 69))],                           # Dm Dm B♭ A
            [(38, (62, 65, 69)), (36, (60, 64, 67)), (34, (58, 62, 65)), (33, (57, 61, 64))]),                         # Dm C B♭ A
    "win": ([(46, (58, 62, 65)), (41, (57, 60, 63)), (46, (58, 62, 65)), (39, (58, 63, 67))],                           # B♭ F7 B♭ E♭
            [(46, (58, 62, 65)), (41, (57, 60, 63)), (39, (58, 63, 67)), (41, (57, 60, 63))]),
    "slump": ([(38, (60, 64, 65, 69)), (43, (59, 64, 65, 69)), (36, (59, 62, 64, 67)), (45, (55, 58, 61, 65))],       # Dm9 G13 Cmaj9 A7alt
              [(41, (57, 60, 64, 67)), (40, (55, 59, 62, 64)), (38, (57, 60, 64, 65)), (43, (59, 62, 65, 69))]),
    "volcker": ([(36, (60, 63, 67)), (44, (60, 63, 68)), (41, (60, 65, 68)), (43, (59, 62, 67))],                      # Cm A♭ Fm G
                [(36, (60, 63, 67)), (39, (58, 63, 67)), (44, (60, 63, 68)), (43, (59, 62, 65, 67))]),
    "pain": ([(45, (57, 60, 64)), (41, (57, 60, 65)), (36, (55, 60, 64)), (43, (55, 59, 62))],                         # Am F C G
             [(45, (57, 60, 64)), (41, (57, 60, 65)), (38, (57, 62, 65)), (40, (56, 59, 64))]),                       # Am F Dm E
    "now": ([(40, (59, 64, 67)), (36, (59, 64, 67, 71)), (45, (60, 64, 67, 69)), (47, (59, 64, 66))],                  # Em Cmaj7 Am7 Bsus4
            [(40, (59, 64, 67)), (36, (60, 64, 67)), (43, (59, 62, 67)), (47, (59, 63, 66))]),                         # Em C G B
    "answer": ([(38, (57, 61, 62, 66)), (35, (57, 62, 66)), (43, (59, 62, 66, 69)), (45, (55, 59, 62, 64))],          # Dmaj7 Bm7 Gmaj7 A7sus
               [(40, (55, 59, 62, 64)), (42, (57, 61, 64)), (43, (59, 62, 66)), (45, (57, 61, 64, 67))]),             # Em7 F#m7 G A7
}
PROG["outro"] = PROG["answer"]
# 주제 선율 (박, 음, 길이) — 2마디. 소울(단조) ↔ 답(장조)이 같은 모양
THEME = {
    "soul": [(0, 76, 1), (1, 79, 0.5), (1.5, 81, 1), (2.5, 79, 0.5), (3, 76, 1), (4, 74, 0.5), (4.5, 76, 0.5), (5, 72, 1.5), (6.5, 71, 0.5), (7, 69, 1)],
    "answer": [(0, 78, 1), (1, 81, 0.5), (1.5, 83, 1), (2.5, 81, 0.5), (3, 78, 1), (4, 76, 0.5), (4.5, 78, 0.5), (5, 74, 1.5), (6.5, 73, 0.5), (7, 74, 1)],
    "slump": [(0, 69, 1.5), (1.5, 72, 0.5), (2, 74, 1), (3, 72, 0.5), (3.5, 69, 2.5), (6.5, 67, 0.5), (7, 65, 1)],
    "pain": [(0, 64, 2), (2, 65, 1), (3, 64, 1), (4, 62, 2), (6, 60, 1), (7, 59, 1)],
    "oil": [(0, 69, 3), (3, 70, 1), (4, 69, 2), (6, 65, 1), (7, 64, 1)],
    "win": [(0, 70, 0.5), (0.5, 72, 0.5), (1, 74, 1), (2, 77, 0.75), (2.75, 74, 0.25), (3, 70, 1), (4, 72, 0.5), (4.5, 74, 0.5), (5, 75, 1), (6, 74, 0.5), (6.5, 72, 0.5), (7, 70, 1)],
}
THEME["outro"] = THEME["answer"]
# 채널 → GM 악기 (0부터)
INST = {
    "soul": {0: 4, 1: 33, 2: 27, 3: 48, 4: 73},
    "funk": {0: 7, 1: 36, 2: 28, 3: 48, 5: 61},
    "oil": {1: 43, 3: 44, 4: 59, 6: 47, 0: 45},
    "win": {1: 58, 0: 61, 7: 9, 3: 48},
    "slump": {0: 4, 1: 32, 4: 66, 3: 49},
    "volcker": {1: 38, 6: 90, 5: 62, 3: 50, 7: 95},
    "pain": {0: 0, 4: 42, 3: 49},
    "now": {0: 0, 1: 39, 6: 94, 3: 49},
    "answer": {0: 4, 1: 33, 3: 48, 4: 73},
    "outro": {0: 4, 3: 48, 4: 73},
}


def compose_section(kind: str, bars: int, seed: int) -> dict:
    """구간 하나 → {채널: [(박, 음, 길이(박), 세기)]}. 8마디마다 A/B, 4마디 끝마다 필, 처음 2마디는 들어오는 길."""
    import numpy as np
    rng = np.random.default_rng(seed)
    bpm, swing, _ = KINDS[kind]
    A, B = PROG[kind]
    T: dict = {}

    def n(ch, b, m, d, v):
        if b < 0:
            return
        sw = swing if abs((b * 4) % 2 - 1) < 1e-6 else 0.0           # 홀수 16분은 살짝 늦게 (그루브)
        T.setdefault(ch, []).append((b + sw * 0.25, int(m), max(0.05, d), int(np.clip(v + rng.integers(-6, 7), 8, 127))))

    for bar in range(bars):
        part = A if (bar // 4) % 2 == 0 else B
        root, ch = part[bar % 4]
        b0 = bar * 4
        intro = bar < 2
        last = bar == bars - 1
        fill = bar % 4 == 3
        if kind == "soul":
            for k, dur in ((0, 1.4), (1.5, 0.45), (2.5, 0.9)):         # 로즈 싱코페이션
                for m in ch:
                    n(0, b0 + k, m, dur, 66 if k == 0 else 54)
            if not intro:
                for k, iv, d in ((0, 0, 0.7), (0.75, 12, 0.2), (1.5, 7, 0.45), (2, 0, 0.45), (2.75, 10, 0.2), (3, 12, 0.45), (3.5, 7, 0.4)):
                    n(1, b0 + k, root + iv, d, 98)
                for k in (1, 3):
                    for m in ch[1:]:
                        n(2, b0 + k, m + 12, 0.12, 72)
                for s in range(16):
                    b = b0 + s / 4
                    if s in (0, 6, 10):
                        n(9, b, 36, 0.2, 100)
                    if s in (4, 12):
                        n(9, b, 38, 0.2, 90)
                    if fill and s >= 13:
                        n(9, b, (50, 48, 45)[s - 13], 0.2, 92)
                    n(9, b, 42, 0.1, 58 if s % 2 == 0 else 38)
                if bar % 2 == 0:
                    n(9, b0 + 1.5, 69, 0.2, 40)
            n(3, b0, ch[0] + 12, 4, 46)
            n(3, b0, ch[-1] + 12, 4, 40)
        elif kind == "funk":
            riff = [1, 0, 1, 1, 0, 1, 0, 1, 1, 0, 1, 0, 0, 1, 1, 0]
            for s in range(16):
                b = b0 + s / 4
                if riff[s]:
                    for m in ch[1:] if s % 4 else ch:
                        n(0, b, m, 0.18, 74 if s % 4 == 0 else 52)
                if not intro:
                    n(9, b, 42, 0.1, 64 if s % 2 == 0 else 44)
                    if s in (0, 6, 10) or (s == 15 and bar % 2):
                        n(9, b, 36, 0.2, 104)
                    if s in (4, 12):
                        n(9, b, 38, 0.2, 100)
                        n(9, b, 54, 0.2, 62)
                    if s in (7, 15):
                        n(9, b, 38, 0.1, 34)
                    if s % 2 == 1:
                        n(2, b, ch[2] + 12, 0.08, 40)
            if not intro:
                for s, iv in ((0, 0), (3, 0), (6, 12), (8, 0), (10, 10), (11, 12), (14, 7)):
                    n(1, b0 + s / 4, root + iv, 0.22, 110 if iv == 12 else 96)
            if bar % 2 == 1 and not intro:                            # 브라스 찌르기
                for m in ch:
                    n(5, b0 + 3.5, m + 12, 0.25, 92)
                    n(5, b0 + 3.75 if fill else b0 + 2.5, m + 12, 0.2, 80)
            n(3, b0, ch[0] + 12, 4, 38)
        elif kind == "oil":
            ost = [0, 0, 3, 0, 2, 0, -2, 0]
            for e in range(8):
                n(1, b0 + e / 2, root + 12 + ost[e], 0.42, 92 if e % 2 == 0 else 70)
            if not intro:
                for m in ch:
                    n(3, b0, m + 12, 4, 50)
                for e in range(8):
                    n(9, b0 + e / 2, 42, 0.1, 40 if e % 2 else 52)
                n(9, b0, 36, 0.3, 74)
            if bar % 4 == 0:                                           # 팀파니 롤 → 쿵
                for r in range(12):
                    n(6, b0 + r / 8, root + 12, 0.12, 40 + r * 5)
                n(6, b0 + 1.5, root + 12, 1.0, 110)
            if bar % 2 == 1:
                n(0, b0 + 3, ch[-1] + 12, 0.5, 70)
        elif kind == "win":
            for k in (0, 2):                                           # 움파: 튜바 + 브라스 화음
                n(1, b0 + k, root + (0 if k == 0 else 7), 0.8, 96)
            for k in (1, 3):
                for m in ch:
                    n(3, b0 + k, m, 0.35, 70)
            for s in range(16):
                b = b0 + s / 4
                if s in (0, 8):
                    n(9, b, 36, 0.2, 96)
                if s in (4, 12):
                    n(9, b, 38, 0.2, 92)
                if (fill and s >= 8) or s in (14, 15):
                    n(9, b, 38, 0.1, 52 + s * 3)
            if bar % 4 == 0:
                n(9, b0, 49, 1, 96)
        elif kind == "slump":
            n(0, b0, ch[0], 3.5, 60)
            for m in ch[1:]:
                n(0, b0 + 0.02, m, 3.5, 54)
            n(0, b0 + 2.5, ch[-1] + 12, 1.2, 40)
            n(1, b0, root, 1.9, 86)
            n(1, b0 + 2, root + 7, 1.9, 74)
            if not intro:
                for e in range(4):
                    n(9, b0 + e, 51, 0.5, 46)
                    n(9, b0 + e + 0.66, 51, 0.3, 30)
                n(9, b0 + 1, 37, 0.2, 52)
                n(9, b0 + 3, 37, 0.2, 52)
            n(3, b0, ch[1] + 12, 4, 34)
        elif kind == "volcker":
            for e in range(8):                                         # 디스코 옥타브 베이스
                n(1, b0 + e / 2, root + (12 if e % 2 else 0), 0.4, 104 if e % 2 == 0 else 88)
            n(6, b0, ch[0], 4, 64)
            for m in ch[1:]:
                n(6, b0, m, 4, 58)
            if not intro:
                for e in range(4):
                    n(9, b0 + e, 36, 0.3, 108)
                    n(9, b0 + e + 0.5, 46, 0.2, 60)
                    n(9, b0 + e + 0.25, 42, 0.1, 36)
                    n(9, b0 + e + 0.75, 42, 0.1, 36)
                n(9, b0 + 1, 40, 0.2, 92)
                n(9, b0 + 3, 40, 0.2, 92)
                n(9, b0 + 1, 39, 0.2, 70)
                n(9, b0 + 3, 39, 0.2, 70)
            if bar % 4 == 0 and not intro:                              # 신스 브라스 찌르기
                for m in ch:
                    n(5, b0, m + 12, 0.5, 96)
                    n(5, b0 + 0.75, m + 12, 0.25, 84)
            if bar % 8 == 6:
                n(7, b0, ch[0] + 12, 8, 60)
            n(3, b0, ch[-1] + 12, 4, 40)
        elif kind == "pain":
            arp = list(ch) + [ch[1] + 12]
            for e in range(8):
                n(0, b0 + e / 2, arp[e % 4], 1.2, 58 if e % 4 == 0 else 44)
            n(0, b0, root, 3.8, 60)
            n(3, b0, ch[0], 4, 42)
            n(3, b0, ch[2], 4, 36)
        elif kind == "now":
            pat = [ch[0], ch[1], ch[2], ch[1], ch[0] + 12, ch[1], ch[2], ch[1]]
            for e in range(8):                                         # 스타카토 피아노 오스티나토
                n(0, b0 + e / 2, pat[e] + 12, 0.22, 66 if e % 4 == 0 else 50)
            n(1, b0, root - 12 + 12, 4, 90)
            n(6, b0, ch[0], 4, 50)
            for m in ch[1:]:
                n(6, b0, m, 4, 44)
            if not intro:
                n(9, b0, 36, 0.3, 92)
                n(9, b0 + 2, 36, 0.3, 84)
                n(9, b0 + 1, 39, 0.2, 60)
                n(9, b0 + 3, 39, 0.2, 60)
                for e in range(8):
                    n(9, b0 + e / 2, 42, 0.1, 34 if e % 2 else 44)
        else:                                                          # answer · outro
            for k, dur in ((0, 1.9), (2, 1.4), (3.5, 0.45)):
                for m in ch:
                    n(0, b0 + k, m, dur, 60 if k == 0 else 48)
            if kind == "answer" and not intro:
                for k, iv, d in ((0, 0, 0.9), (1.5, 7, 0.45), (2, 0, 0.9), (3.5, 12, 0.4)):
                    n(1, b0 + k, root + iv, d, 90)
                for e in range(4):
                    n(9, b0 + e, 42, 0.1, 44)
                    n(9, b0 + e + 0.5, 54, 0.1, 40 if e % 2 else 0)
                n(9, b0, 36, 0.2, 76)
                n(9, b0 + 2.5, 36, 0.2, 60)
                n(9, b0 + 1, 37, 0.2, 54)
                n(9, b0 + 3, 37, 0.2, 54)
            n(3, b0, ch[0] + 12, 4, 44)
            n(3, b0, ch[-1] + 12, 4, 38)
        # 주제: 8마디 묶음의 뒤 4마디 중 앞 2마디 (쉼을 둬서 되풀이 피로 줄임) · 마지막 마디엔 안 넣음
        if kind in THEME and bar % 8 == 4 and bar + 2 <= bars - 1:
            ch_t = {"win": 0, "oil": 4}.get(kind, 4)
            for bb, m, d in THEME[kind]:
                n(ch_t, b0 + bb, m + (12 if kind == "win" else 0), d * 0.95, 84)
                if kind == "win":
                    n(7, b0 + bb, m + 24, 0.3, 70)
        if last:
            pass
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
            tr.append(mido.Message("control_change", channel=ch, control=10, value=(64, 50, 82, 64, 70, 58, 64, 76)[ch % 8], time=0))   # 좌우 자리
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


def _fluid(mid: Path, out: Path, gain: float = 0.55) -> None:
    subprocess.run(["fluidsynth", "-ni", "-q", "-g", str(gain), "-r", str(SR), "-O", "float", "-T", "wav", "-F", str(out),
                    "-o", "synth.reverb.room-size=0.55", "-o", "synth.reverb.level=0.45", str(soundfont()), str(mid)],
                   check=True, capture_output=True)


def _read(path: Path):
    import warnings

    import numpy as np
    from scipy.io import wavfile
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")                               # fluidsynth 가 붙이는 LIST 덩어리 경고
        sr, x = wavfile.read(str(path))
    x = np.asarray(x, dtype=np.float32)
    if x.ndim == 1:
        x = np.stack([x, x], 1)
    if x.dtype != np.float32 or np.abs(x).max() > 4:
        x = x / 32768.0
    return x.T.copy()


def render_section(kind: str, dur: float, seed: int):
    """구간 하나를 실제 악기 소리로 → (2, n). 같은 곡은 output/cache/vkmus 에 기억."""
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
    return x * (0.08 / rms)                                           # 구간끼리 크기를 맞춤 (전체 크기는 render._mix_voice 가)


def _tape(x, rng):
    """70년대 질감: 테이프 포화(부드러운 tanh) + 고음 살짝 깎음 + 아주 작은 히스."""
    import numpy as np
    y = np.tanh(x * 2.2) / np.tanh(2.2) * (np.max(np.abs(x)) + 1e-9) / (np.max(np.abs(np.tanh(x * 2.2) / np.tanh(2.2))) + 1e-9)
    y = np.stack([_lp(y[0], 11500), _lp(y[1], 11500)])
    hiss = _hp(rng.standard_normal(y.shape[1]).astype(np.float32), 3000) * 0.0025
    return (y + hiss[None, :]).astype(np.float32)


# ============================================================ 효과음
_ONE: dict = {}


def _oneshot(prog: int, notes, dur: float, ch: int = 0, gain: float = 0.7):
    """사운드폰트 한 음(오케스트라 히트·박수·전화벨 등) → 모노."""
    import numpy as np
    key = (prog, tuple(notes), dur, ch)
    if key not in _ONE:
        import mido
        with tempfile.TemporaryDirectory() as td:
            mid = mido.MidiFile(ticks_per_beat=480)
            tr = mido.MidiTrack()
            mid.tracks.append(tr)
            tr.append(mido.MetaMessage("set_tempo", tempo=mido.bpm2tempo(60), time=0))
            if ch != 9:
                tr.append(mido.Message("program_change", channel=ch, program=prog, time=0))
            for m, v in notes:
                tr.append(mido.Message("note_on", channel=ch, note=m, velocity=v, time=0))
            tr.append(mido.Message("note_off", channel=ch, note=notes[0][0], velocity=0, time=int(dur * 480)))
            for m, v in notes[1:]:
                tr.append(mido.Message("note_off", channel=ch, note=m, velocity=0, time=0))
            mid.save(str(Path(td) / "o.mid"))
            _fluid(Path(td) / "o.mid", Path(td) / "o.wav", gain)
            x = _read(Path(td) / "o.wav").mean(0)
        _ONE[key] = x / (np.max(np.abs(x)) + 1e-9)
    return _ONE[key].copy()


def _env(n, a, d):
    import numpy as np
    t = np.arange(n) / SR
    return np.minimum(1, t / max(a, 1e-4)) * np.exp(-t / d)


def _click(rng, n, f=2500, d=0.004, g=0.6):
    import numpy as np
    return _hp(rng.standard_normal(n), f) * _env(n, 0.0003, d) * g


def _at(x, sig, t, g=1.0):
    import numpy as np
    a = int(t * SR)
    if a >= len(x):
        return
    b = min(len(x), a + len(sig))
    x[a:b] += sig[: b - a] * g


def fx_sound(kind: str, rng, dur: float = 0.6):
    """한 번 울리는 효과음 (모노)."""
    import numpy as np
    if kind == "m_flip":                                             # 장면 전환 = TV 채널 돌리기: 다이얼 '드르륵 탁' + 짧은 지지직 + 브라운관 웅
        n = int(0.55 * SR); x = np.zeros(n); t = np.arange(n) / SR
        for i in range(3):
            _at(x, _click(rng, int(0.03 * SR), 1800, 0.003, 0.5), 0.02 + i * 0.045)
        _at(x, np.sin(2 * np.pi * np.cumsum(140 + 40 * np.exp(-t[: int(0.12 * SR)] / 0.01)) / SR) * _env(int(0.12 * SR), 0.001, 0.03) * 0.7, 0.15)
        st = _lp(_hp(rng.standard_normal(int(0.28 * SR)), 900), 7000) * np.sin(np.linspace(0, np.pi, int(0.28 * SR))) * 0.35
        _at(x, st, 0.16)
        _at(x, np.sin(2 * np.pi * 15734 * t[: int(0.3 * SR)]) * _env(int(0.3 * SR), 0.01, 0.12) * 0.03, 0.18)
        return x
    if kind in ("m_slide", "m_place"):                               # 슬라이드 영사기: 모터 '위잉' + '철컥'
        n = int(0.4 * SR); x = np.zeros(n); t = np.arange(n) / SR
        whirr = np.sin(2 * np.pi * np.cumsum(90 + 30 * t / t[-1]) / SR) * np.sin(np.pi * t / t[-1]) * 0.12
        x += whirr + _lp(rng.standard_normal(n), 900) * np.sin(np.pi * t / t[-1]) * 0.08
        clack = np.sin(2 * np.pi * np.cumsum(420 + 300 * np.exp(-t[: int(0.08 * SR)] / 0.004)) / SR) * _env(int(0.08 * SR), 0.0005, 0.018) * 0.55
        _at(x, clack + _click(rng, int(0.08 * SR), 1500, 0.006, 0.45), 0.2 if kind == "m_slide" else 0.08)
        return x
    if kind == "m_stamp":                                             # 숫자 쾅 = 묵직한 사무용 펀치 '철컥' + 테이프 낀 저음 쿵
        n = int(0.8 * SR); t = np.arange(n) / SR
        thump = np.sin(2 * np.pi * np.cumsum(48 + 90 * np.exp(-t / 0.025)) / SR) * np.exp(-t / 0.22)
        chunk = np.sin(2 * np.pi * np.cumsum(260 + 500 * np.exp(-t / 0.003)) / SR) * np.exp(-t / 0.03) * 0.5
        metal = sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t / d) for f, a, d in ((1180, 0.18, 0.06), (2570, 0.1, 0.04)))
        return np.tanh((thump * 0.9 + chunk + metal + _click(rng, n, 2000, 0.004, 0.4)) * 1.6) * 0.8
    if kind == "m_sub":
        n = int(0.6 * SR); t = np.arange(n) / SR
        return np.sin(2 * np.pi * np.cumsum(44 + 26 * np.exp(-t / 0.04)) / SR) * np.exp(-t / 0.2) * 0.9
    if kind == "m_coin":                                              # 25센트 동전이 계산대에 '찰캉' (골드러시 편보다 낮고 짧게)
        n = int(0.5 * SR); t = np.arange(n) / SR
        return sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t / d) for f, a, d in ((2280, 0.4, 0.07), (3760, 0.22, 0.04), (5310, 0.12, 0.03))) + _click(rng, n, 3000, 0.002, 0.3)
    if kind == "m_coins":
        n = int(max(0.8, dur) * SR); x = np.zeros(n); tt = 0.0; k = 0
        while tt < n / SR - 0.1 and k < 14:
            _at(x, fx_sound("m_coin", rng) * (0.4 + 0.6 * rng.random()), tt)
            tt += 0.05 + rng.random() * 0.12; k += 1
        return x
    if kind in ("m_cash", "v_reg"):                                   # 기계식 금전 등록기: 레버 드르륵 + 서랍 탁 + 종 '칭'
        n = int(1.3 * SR); x = np.zeros(n); t = np.arange(n) / SR
        for i in range(7):
            _at(x, _click(rng, int(0.02 * SR), 1200, 0.003, 0.45), 0.02 + i * 0.022)
        _at(x, np.sin(2 * np.pi * np.cumsum(160 + 200 * np.exp(-t[: int(0.15 * SR)] / 0.005)) / SR) * _env(int(0.15 * SR), 0.001, 0.04) * 0.7, 0.2)
        bell = sum(a * np.sin(2 * np.pi * f * t[: int(1.0 * SR)]) * np.exp(-t[: int(1.0 * SR)] / d) for f, a, d in ((2093, 0.5, 0.45), (4290, 0.25, 0.25), (6340, 0.1, 0.12)))
        _at(x, bell, 0.24)
        return x
    if kind == "g_pop":                                               # 말풍선: 로즈 '띵' 한 음
        return _oneshot(4, [(84, 96)], 0.25)[: int(0.5 * SR)] * _env(int(0.5 * SR), 0.002, 0.18) * 0.6
    if kind == "g_think":                                             # 생각 구름: 비브라폰 두 음
        a = _oneshot(11, [(72, 80)], 0.4)[: int(0.9 * SR)]
        b = _oneshot(11, [(76, 74)], 0.4)[: int(0.9 * SR)]
        x = np.zeros(int(1.0 * SR)); _at(x, a, 0); _at(x, b, 0.11)
        return x * 0.45
    if kind == "v_flap":                                              # 플랩 숫자판 '촤라락' (dur 동안)
        n = int(max(0.5, dur) * SR); x = np.zeros(n); tt = 0.0
        while tt < n / SR - 0.02:
            _at(x, _click(rng, int(0.012 * SR), 2200 + rng.random() * 1500, 0.0025, 0.35 + rng.random() * 0.25), tt)
            tt += 0.018 + rng.random() * 0.02
        return x
    if kind == "v_tape":                                              # 릴 테이프: 버튼 '탁' + 모터가 돌기 시작 + 히스
        n = int(1.0 * SR); x = np.zeros(n); t = np.arange(n) / SR
        _at(x, np.sin(2 * np.pi * np.cumsum(300 + 400 * np.exp(-t[: int(0.06 * SR)] / 0.003)) / SR) * _env(int(0.06 * SR), 0.0005, 0.015) * 0.6, 0)
        mot = np.sin(2 * np.pi * np.cumsum(60 + 120 * np.minimum(1, t / 0.5)) / SR) * np.minimum(1, t / 0.3) * np.exp(-np.maximum(0, t - 0.6) / 0.2) * 0.12
        x += mot + _hp(rng.standard_normal(n), 4000) * np.minimum(1, t / 0.4) * 0.04
        return x
    if kind == "v_gavel":                                             # 의사봉 '탕 탕'
        n = int(0.7 * SR); x = np.zeros(n); t = np.arange(n) / SR
        hit = np.sin(2 * np.pi * np.cumsum(380 + 500 * np.exp(-t[: int(0.2 * SR)] / 0.002)) / SR) * _env(int(0.2 * SR), 0.0003, 0.04)
        hit += np.sin(2 * np.pi * 190 * t[: int(0.2 * SR)]) * _env(int(0.2 * SR), 0.0005, 0.06) * 0.6
        _at(x, hit, 0); _at(x, hit * 0.8, 0.22)
        return x * 0.8
    if kind == "v_tag":                                               # 가격표 총 '착칵'
        n = int(0.25 * SR); x = np.zeros(n)
        _at(x, _click(rng, int(0.04 * SR), 1600, 0.004, 0.6), 0)
        _at(x, _click(rng, int(0.05 * SR), 900, 0.008, 0.5), 0.06)
        return x
    if kind == "v_ding":                                              # 주유소 호스 종 '딩딩'
        n = int(1.1 * SR); x = np.zeros(n); t = np.arange(int(0.9 * SR)) / SR
        b = sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t / d) for f, a, d in ((1568, 0.5, 0.35), (3920, 0.2, 0.15), (2350, 0.15, 0.2)))
        _at(x, b, 0); _at(x, b * 0.85, 0.16)
        return x * 0.7
    if kind == "v_hit":                                               # 큰 공개: 오케스트라 히트 + 팀파니 (자주 쓰지 않음)
        a = _oneshot(55, [(60, 120), (67, 110)], 0.6)[: int(1.4 * SR)]
        b = _oneshot(47, [(43, 120)], 1.2)[: int(1.4 * SR)]
        x = np.zeros(int(1.5 * SR)); _at(x, a, 0, 0.8); _at(x, b, 0, 0.7)
        return np.tanh(x * 1.4)
    if kind == "v_phone":                                             # 70년대 전화벨
        return _oneshot(124, [(72, 100)], min(2.0, max(0.8, dur)))[: int(max(0.8, dur) * SR)] * 0.6
    if kind == "v_applause":
        return _oneshot(126, [(60, 90)], max(1.5, dur))[: int(max(1.5, dur) * SR)] * 0.6
    if kind == "v_whoosh":                                            # 신문·지면이 휙 (테이프 늘어지듯 낮게)
        n = int(0.5 * SR); t = np.arange(n) / SR
        return _lp(_hp(rng.standard_normal(n), 250), 1800) * np.sin(np.pi * t / t[-1]) ** 2 * 0.6
    return None


# ============================================================ 장소 소리 (합성)
def amb_sound(name: str, dur: float, rng):
    """장소 소리 (모노): gasline · crowd · tvroom · newsroom · hall · traffic."""
    import numpy as np
    from scipy.ndimage import uniform_filter1d
    n = int(dur * SR)
    t = np.arange(n, dtype=np.float32) / SR
    w = rng.standard_normal(n).astype(np.float32)

    def slow(rate, k=3):
        g = uniform_filter1d(np.abs(rng.standard_normal(int(dur * rate) + 3)), k)
        return np.interp(np.arange(n), np.linspace(0, n, len(g)), g / (g.max() + 1e-9))

    if name == "gasline":                                            # 줄 선 차들 공회전(낮은 털털) + 가끔 경적·문 닫힘
        x = np.zeros(n, dtype=np.float32)
        for f in (24, 29, 33):
            x += (np.sin(2 * np.pi * f * t + rng.random() * 6) * (0.6 + 0.4 * np.sign(np.sin(2 * np.pi * f / 2 * t)))) * 0.12
        x = _lp(x, 300) + _lp(_hp(w, 80), 600) * 0.15 * (0.6 + 0.4 * slow(0.5))
        for _ in range(max(1, int(dur / 6))):
            s0 = rng.uniform(0.5, max(0.6, dur - 1.0)); m = int(0.45 * SR); tt = np.arange(m) / SR
            horn = (np.sign(np.sin(2 * np.pi * 415 * tt)) + np.sign(np.sin(2 * np.pi * 523 * tt))) * np.minimum(1, tt / 0.02) * np.exp(-np.maximum(0, tt - 0.3) / 0.05) * 0.03
            _at(x, _lp(horn, 2500), s0)
        return x
    if name == "crowd":                                              # 사람들 웅성임: 말소리 대역 잡음 여러 겹 + 가끔 큰 목소리 덩어리
        x = np.zeros(n, dtype=np.float32)
        for _ in range(6):
            f = rng.uniform(350, 900)
            x += _lp(_hp(rng.standard_normal(n).astype(np.float32), f * 0.6), f * 2.2) * slow(rng.uniform(2, 4), 2) * 0.18
        return x
    if name == "tvroom":                                             # 거실: 브라운관 웅(60Hz) + 아주 작은 고음 + 방 소리 + 가끔 시계
        x = np.sin(2 * np.pi * 60 * t) * 0.05 + np.sin(2 * np.pi * 120 * t) * 0.03 + _lp(w, 500) * 0.12
        x += np.sin(2 * np.pi * 15734 * t) * 0.006
        for k in range(int(dur)):
            _at(x, _click(rng, int(0.01 * SR), 3000, 0.0015, 0.05), k + 0.3)
        return x
    if name == "newsroom":                                           # 텔레타이프 덜컥덜컥 + 멀리 전화벨
        x = _lp(w, 800) * 0.08
        tt = 0.0
        while tt < dur - 0.05:
            if rng.random() < 0.85:
                _at(x, _click(rng, int(0.015 * SR), 1200, 0.003, 0.22), tt)
            tt += 0.07 + rng.random() * 0.03
            if rng.random() < 0.02:
                tt += 0.6
        if dur > 4:
            ring = _oneshot(124, [(72, 70)], 1.2)[: int(1.4 * SR)]
            _at(x, _lp(ring, 2500) * 0.15, rng.uniform(1, dur - 2))
        return x
    if name == "hall":                                               # 큰 회의장: 넓은 울림 + 웅성 + 기침·의자
        x = _lp(w, 400) * 0.15 + amb_sound("crowd", dur, rng) * 0.35
        for _ in range(max(1, int(dur / 4))):
            m = int(0.15 * SR)
            _at(x, _lp(_hp(rng.standard_normal(m), 300), 2000) * _env(m, 0.005, 0.05) * 0.3, rng.uniform(0, max(0.1, dur - 0.2)))
        return x
    if name == "traffic":                                            # 70년대 거리: 차가 지나감(휙 + 엔진) 여러 번
        x = _lp(w, 400) * 0.1
        for _ in range(max(1, int(dur / 2.5))):
            s0 = rng.uniform(0, max(0.1, dur - 2)); m = int(2.0 * SR); tt = np.arange(m) / SR
            env = np.exp(-((tt - 1.0) / 0.45) ** 2)
            car = _lp(rng.standard_normal(m), 900) * env * 0.4 + np.sin(2 * np.pi * np.cumsum(70 - 20 * np.tanh((tt - 1) * 3)) / SR) * env * 0.15
            _at(x, car, s0)
        return x
    return None


SYNTH_AMB = {"gasline", "crowd", "tvroom", "newsroom", "hall", "traffic"}
OWN_FX = {"m_stamp", "m_sub", "m_flip", "m_slide", "m_place", "m_coin", "m_coins", "m_cash", "g_pop", "g_think",
          "v_reg", "v_flap", "v_tape", "v_gavel", "v_tag", "v_ding", "v_hit", "v_phone", "v_applause", "v_whoosh"}


def compose_seventies(total: float, plan: list[dict] | None = None, sfx_list=(), seed: int = 71, music: bool = True):
    import numpy as np
    from scipy.ndimage import uniform_filter1d

    from .sfxlib import convert, render as render_fx
    rng = np.random.default_rng(seed)
    N = int(total * SR)
    secs = _sections(plan, total)
    for s in secs:
        s["kind"] = ALIAS.get(s["kind"], s["kind"])

    # ---------------- 효과음·장소 소리
    events = list(sfx_list or [])
    fx = np.zeros((2, N), dtype=np.float32)
    amb = np.zeros((2, N), dtype=np.float32)
    own = [e for e in events if e.get("type") in OWN_FX]
    own_amb = [e for e in events if e.get("type") in SYNTH_AMB]
    rest = [e for e in events if e.get("type") not in OWN_FX and e.get("type") not in SYNTH_AMB]
    mine, _ = convert(rest)                                          # 그 밖(타자기 m_type 등)은 CC0 녹음 그대로
    for e in own:
        sig = fx_sound(e["type"], rng, float(e.get("dur", 0.6)))
        if sig is None:
            continue
        pan = (rng.random() - 0.5) * 0.4
        g = float(e.get("gain", 0.5))
        a = int(float(e["t"]) * SR)
        if a >= N:
            continue
        b = min(N, a + len(sig))
        fx[0, a:b] += (sig[: b - a] * g * (1 - pan)).astype(np.float32)
        fx[1, a:b] += (sig[: b - a] * g * (1 + pan)).astype(np.float32)
    if mine:
        f64 = np.zeros((2, N)); a64 = np.zeros((2, N))
        render_fx(f64, mine, seed=seed, amb=a64)
        fx += f64.astype(np.float32)
        amb += a64.astype(np.float32)
    for e in own_amb:
        dur = float(e.get("dur", 6.0))
        sig = amb_sound(e["type"], dur + 0.5, rng)
        if sig is None:
            continue
        m = len(sig)
        env = np.minimum(1, np.arange(m) / (0.8 * SR)) * np.clip((m - np.arange(m)) / (1.2 * SR), 0, 1)
        a = int(float(e["t"]) * SR)
        b = min(N, a + m)
        g = float(e.get("gain", 0.15))
        amb[0, a:b] += ((sig * env)[: b - a] * g).astype(np.float32)
        amb[1, a:b] += ((np.roll(sig, 331) * env)[: b - a] * g).astype(np.float32)
    if not music:
        return np.zeros((2, N), dtype=np.float32), fx, amb

    # ---------------- 음악: 구간마다 제 BPM 으로 처음부터, 끝은 1.2초 겹쳐 사라짐
    bed = np.zeros((2, N), dtype=np.float32)
    gate = np.ones(N, dtype=np.float32)
    for i, s in enumerate(secs):
        kind = s["kind"]
        if kind == "stop":
            gate[int(s["t"] * SR): min(N, int(s["en"] * SR))] = 0.04
            continue
        if kind not in KINDS:
            continue
        dur = s["en"] - s["t"]
        x = render_section(kind, dur, seed + i * 7)
        if KINDS[kind][2] == "x":
            x = _tape(x, rng)
        x = x * (0.1 / (float(np.sqrt(np.mean(x[:, : int(min(x.shape[1], 30 * SR))] ** 2))) + 1e-9)) * GAIN.get(kind, 1.0)   # 테이프 질감 뒤에 크기 맞춤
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
    bed *= gsm[None, :]
    return bed.astype(np.float32), fx, amb


# ---------------------------------------------------------------- 실제 기록 소리 (닉슨 백악관 테이프, NARA = 미국 정부 기록 → 퍼블릭 도메인)
NARA = "https://catalog.archives.gov/medialz/presidential-libraries/nixon/rn-wht/"
TAPES = {   # 이름: (녹음 mp3, 시작초, 끝초, 화면 영어 줄) — 시각 = faster-whisper 낱말 시각 (2026-12-08 scratchpad/vk/tape)
    "nix_good": (NARA + "17412458/6116902/37-wht-conversation-016-082-pa.mp3", 43.15, 48.35,
                 "...to further economic expansion. / Good, good, good."),                    # 1971-12-10 번스 → 닉슨 전화 (Conv. 016-082)
    "nix_kick": (NARA + "17412458/6116902/37-wht-conversation-016-082-pa.mp3", 74.85, 81.55,
                 "Well, you can lead them, you can lead them... / just kick them in the rump a little."),
    # 1935년 연방주택청 후원 영화 〈Better Housing News Flashes〉 해설 (Prelinger, archive.org 'Public Domain') — 대공황 편 (2026-12-23)
    "dp_1929": ("https://archive.org/download/BetterHo1935/BetterHo1935.mp4", 14.55, 21.10,
                "But in 1929, even before the depression became general, / building dropped off to slightly under two billion."),
    "dp_laidoff": ("https://archive.org/download/BetterHo1935/BetterHo1935.mp4", 24.98, 29.70,
                   "Each succeeding drop meaning thousands more men laid off / in the building and allied industries."),
    # 레이건 1983-04-20 사회보장법 서명식 실제 연설 (국립문서보관소 NAID 74627732, Unrestricted) — 국민연금 편 (2026-12-29)
    "np_alarm": ("https://catalog.archives.gov/medialz/presidential-libraries/reagan/video-5730544/4-20-1983-804.mp4", 98.70, 104.55,
                 "Just a few months ago, there was legitimate alarm / that Social Security would soon run out of money."),
    "np_clap": ("https://catalog.archives.gov/medialz/presidential-libraries/reagan/video-5730544/4-20-1983-804.mp4", 760.80, 765.60, "(박수)"),
}
TAPE_CACHE = Path(__file__).resolve().parents[2] / "output" / "cache" / "vk_tapes"


def tape_wav(kind: str) -> Path:
    """닉슨 테이프 한 구간 → 전화 대역 정리(200~3600Hz·잡음 줄임) + −20 LUFS(내레이션과 같은 크기) wav. 원본 mp3 는 한 번만 받음."""
    import urllib.request

    import numpy as np
    from scipy.io import wavfile
    url, a, b, _ = TAPES[kind]
    TAPE_CACHE.mkdir(parents=True, exist_ok=True)
    out = TAPE_CACHE / f"{kind}_{a:.2f}_{b:.2f}.wav"
    if out.exists():
        return out
    src = TAPE_CACHE / url.rsplit("/", 1)[1]
    if not src.exists():
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=300) as r, open(src.with_suffix(".part"), "wb") as f:
            f.write(r.read())
        src.with_suffix(".part").rename(src)
    dur = b - a
    af = f"highpass=f=200,lowpass=f=3600,afftdn=nr=10:nf=-40,afade=t=in:d=0.06,afade=t=out:st={dur - 0.12:.2f}:d=0.12"
    tmp = out.with_suffix(".raw.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{a:.3f}", "-t", f"{dur:.3f}", "-i", str(src), "-af", af,
                    "-ac", "1", "-ar", str(SR), str(tmp)], check=True)
    sr, x = wavfile.read(str(tmp))
    x = x.astype(np.float64) / (32768.0 if x.dtype == np.int16 else 1.0)
    try:
        import pyloudnorm as pyln
        x = x * 10 ** ((-20.0 - pyln.Meter(sr).integrated_loudness(x)) / 20)
    except ImportError:
        x = x / (np.sqrt(np.mean(x ** 2)) + 1e-9) * 0.1
    wavfile.write(str(out), sr, (np.clip(x, -1, 1) * 32767).astype(np.int16))
    tmp.unlink(missing_ok=True)
    return out
