"""경제 롱폼 6편 '세계 시가총액 1위 변화의 역사' 전용 배경음악·장소 소리 (mood 'mcap', 2026-12-16).

곡은 코드로 짓고(MIDI) 실제 악기 사운드폰트로 연주 (vkmusic 과 같은 연주 틀). 1위 회사가 바뀔 때마다 그 시대의 소리로 바뀜:
  voc    1600년대 네덜란드 항구: 하프시코드 16분 분산화음 · 류트(나일론 기타) · 첼로 통주저음 · 리코더 주제 (G 단조 5도권, 북 없음)
  oil    1880~1911 기름과 철: 래그타임 피아노(왼손 쿵-짝, 오른손 당김음) · 튜바 · 트롬본 · 쇳소리 박자(아고고·모루) (F 장조 부속 7화음)
  phone  1929~1991 전화·자동차·컴퓨터: 앞 절반 빅밴드 스윙(금관·색소폰·워킹 베이스·라이드) → 뒤 절반 60~70년대 드로바 오르간·일렉 베이스·곧은 8비트
  tokyo  1987 도쿄 거품: 시티팝 신스(FM 전자 피아노·신스 베이스·신스 브라스·드럼머신) — 끝 2초는 테이프가 멈추듯 음이 내려앉으며 꺼짐
  net    1998~2011 인터넷 거품·기름: 빠른 브레이크비트(160) · 신스 베이스 · 사각파 아르페지오 → 뒤 35% 는 북·베이스가 빠지고 텅 빈 패드만
  now    2011~2026 폰·AI: 맑은 피아노 8분 분산 · 낮은 신스 펄스 · 따뜻한 패드 (D♭ 장조, 북 없음, 가장 조용)
  end    끝 회수: 하프시코드 → 래그 피아노 → 금관 → FM 피아노 → 사각파 → 피아노, 앞 시대 동기를 두 마디씩 되짚고 현으로 마침 (E♭ 장조)
  stop   정적 (정점 직전 1~2초): 다른 엔진과 같이 음악 문을 0.04 로 닫음
구간마다 BPM·박자·화음 진행이 다름(같은 진행을 돌려쓰지 않음). 음악은 목소리 밑에 깔리므로 1~4kHz 를 약 7dB 파 둠(_carve).
장소 소리(합성) = dock 항구(파도·밧줄 삐걱·갈매기) · foundry 제철소(용광로 웅·쇳물 끓음·망치) · switchboard 전화 교환실(벨·잭 꽂는 소리·교환원 웅성) ·
  trading 증권 객장(웅성임·외침·종) · serverroom 서버실(팬 바람·웅 소리·가끔 삑).
그 밖의 효과음·장소 소리는 vkmusic 합성기와 CC0 녹음(sfxlib)을 그대로 씀. 반환 = (음악, 효과음, 장소 소리) 각 (2, N) float32.
"""

from __future__ import annotations

import hashlib
import json
import tempfile
from pathlib import Path

from .bgm import SR, _hp, _lp
from .vkmusic import _at, _click, _env, _fluid, _read, _tape, soundfont

CACHE = Path(__file__).resolve().parents[2] / "output" / "cache" / "mcmus"
VERSION = 3                                                        # 곡을 고치면 올림 (캐시 무효)

# 구간: (BPM, 스윙, 질감 'x'(옛 녹음 테이프) / 'n'(깨끗하게))
KINDS = {"voc": (84, 0.0, "n"), "oil": (100, 0.0, "x"), "phone": (126, 0.2, "x"), "tokyo": (112, 0.0, "n"),
         "net": (160, 0.0, "n"), "now": (76, 0.0, "n"), "end": (92, 0.0, "n")}
ALIAS = {"setup": "voc", "hook": "now", "build1": "oil", "tension": "net", "drop": "end", "urgent": "net", "grand": "end",
         "answer": "end", "outro": "end"}
# 구간끼리 크기 차이(음량 폭 8 LU+): 텅 빈 지금·바로크는 작게, 기름·도쿄·인터넷은 크게
GAIN = {"voc": 0.55, "oil": 1.2, "phone": 1.0, "tokyo": 1.15, "net": 1.25, "now": 0.4, "end": 0.6}
DRUMKIT = {"tokyo": 25, "net": 24}                                   # GS 드럼 세트: 25 TR-808 · 24 일렉트로닉

PROG = {   # (베이스 근음, 화음) — 4마디 A / 4마디 B
    "voc": ([(43, (67, 70, 74)), (36, (67, 72, 75)), (41, (65, 69, 72)), (34, (65, 70, 74))],                  # Gm Cm F B♭
            [(39, (63, 67, 70)), (45, (63, 67, 69, 72)), (38, (66, 69, 72)), (43, (67, 70, 74))]),             # E♭ Am7♭5 D Gm (5도권)
    "oil": ([(41, (65, 69, 72)), (38, (66, 69, 72, 74)), (43, (65, 67, 71, 74)), (36, (64, 67, 70, 72))],      # F D7 G7 C7 (래그 부속 7화음)
            [(41, (65, 69, 72)), (46, (65, 70, 74)), (36, (64, 67, 70, 72)), (41, (65, 69, 72))]),             # F B♭ C7 F
    "phone": ([(46, (62, 65, 67, 70)), (43, (62, 65, 67, 71)), (36, (63, 67, 70, 72)), (41, (63, 65, 69, 72))],  # B♭6 G7 Cm7 F7 (스윙 I-vi-ii-V)
              [(45, (61, 64, 67, 69)), (38, (60, 62, 66, 69)), (45, (61, 64, 67, 69)), (40, (62, 64, 68, 71))]),  # A7 D7 A7 E7 (오르간 블루스)
    "tokyo": ([(41, (64, 65, 69, 72)), (40, (62, 64, 68, 71)), (45, (64, 67, 69, 72)), (43, (65, 67, 70, 74))],  # Fmaj7 E7 Am7 Gm7 (시티팝)
              [(41, (64, 65, 69, 72)), (40, (62, 64, 68, 71)), (45, (64, 67, 69, 72)), (36, (64, 67, 70, 74))]),  # … C9
    "net": ([(41, (65, 68, 72)), (37, (65, 68, 73)), (44, (63, 68, 72)), (39, (63, 67, 70))],                  # Fm D♭ A♭ E♭
            [(41, (65, 68, 72)), (37, (65, 68, 73)), (46, (65, 70, 73)), (48, (64, 67, 70))]),                 # Fm D♭ B♭m C
    "now": ([(37, (60, 65, 68, 72)), (36, (63, 68, 72)), (34, (61, 65, 68, 70)), (42, (61, 65, 66, 70))],      # D♭maj7 A♭/C B♭m7 G♭maj7
            [(37, (60, 65, 68, 72)), (39, (63, 66, 70)), (34, (61, 65, 70)), (44, (60, 63, 66, 68))]),         # … E♭m B♭m A♭7
    "end": ([(39, (63, 67, 70)), (38, (62, 65, 70)), (36, (60, 63, 67)), (44, (60, 63, 68))],                  # E♭ B♭/D Cm A♭
            [(41, (60, 65, 68)), (46, (62, 65, 68, 70)), (39, (63, 67, 70)), (39, (63, 67, 70))]),             # Fm7 B♭7 E♭ E♭
}
THEME = {   # 주제 (박, 음, 길이) — 2마디
    "voc": [(0, 74, 0.5), (0.5, 72, 0.25), (0.75, 70, 0.25), (1, 69, 0.5), (1.5, 70, 0.5), (2, 67, 1), (3, 74, 0.5), (3.5, 75, 0.5),
            (4, 74, 0.5), (4.5, 72, 0.5), (5, 70, 0.5), (5.5, 69, 0.5), (6, 67, 2)],
    "phone": [(0, 74, 0.5), (0.5, 77, 0.5), (1, 79, 1), (2.5, 77, 0.5), (3, 74, 1), (4, 72, 0.5), (4.5, 74, 0.5), (5, 70, 2.5)],
    "tokyo": [(0, 77, 0.5), (0.5, 76, 0.5), (1, 72, 0.75), (1.75, 69, 0.75), (2.5, 72, 1.5), (4, 74, 0.5), (4.5, 72, 0.5), (5, 70, 0.75),
              (5.75, 69, 0.75), (6.5, 67, 1.5)],
    "now": [(0, 80, 1.5), (1.5, 77, 0.5), (2, 75, 2), (4, 73, 1.5), (5.5, 75, 0.5), (6, 72, 2)],
}
INST = {   # 채널 → GM 악기 (0부터)
    "voc": {0: 6, 1: 42, 2: 24, 4: 74},                    # 하프시코드 · 첼로 · 나일론 기타(류트) · 리코더
    "oil": {0: 0, 1: 58, 2: 57, 3: 113},                   # 피아노 · 튜바 · 트롬본 · 아고고(쇳소리)
    "phone": {0: 61, 1: 32, 2: 65, 3: 0, 4: 56, 5: 16, 6: 33, 7: 17},   # 금관 · 워킹 베이스 · 알토 색소폰 · 피아노 · 트럼펫 / 드로바 오르간 · 일렉 베이스 · 퍼커시브 오르간
    "tokyo": {0: 5, 1: 38, 2: 62, 4: 81, 6: 89},           # FM 전자 피아노 · 신스 베이스 · 신스 브라스 · 톱니 리드 · 따뜻한 패드
    "net": {0: 80, 1: 39, 6: 92, 7: 11},                   # 사각파 리드 · 신스 베이스 2 · 유리 패드 · 비브라폰
    "now": {0: 0, 1: 38, 6: 89},                           # 피아노 · 신스 베이스(펄스) · 따뜻한 패드
    "end": {0: 6, 1: 43, 2: 0, 3: 48, 4: 61, 5: 5, 6: 80, 7: 74},   # 하프시코드 · 콘트라베이스 · 피아노 · 현 · 금관 · FM 피아노 · 사각파 · 리코더
}
# 끝 회수: 앞 시대 동기 (채널, [(박, 음, 길이)]) — 두 마디씩 차례로
RECALL = [
    (0, [(0, 75, 0.5), (0.5, 74, 0.25), (0.75, 72, 0.25), (1, 70, 0.5), (1.5, 72, 0.5), (2, 67, 1), (4, 70, 0.5), (4.5, 72, 0.5), (5, 74, 1), (6, 75, 2)]),  # 바로크
    (2, [(0, 72, 0.25), (0.25, 75, 0.5), (0.75, 79, 0.25), (1, 77, 0.5), (1.5, 75, 0.25), (1.75, 72, 0.75), (2.5, 74, 0.5), (3, 75, 1),
         (4, 70, 0.25), (4.25, 74, 0.5), (4.75, 77, 0.25), (5, 75, 1)]),                                                                # 래그
    (4, [(0, 70, 0.5), (0.5, 75, 0.5), (1, 79, 1.5), (3, 77, 0.5), (3.5, 75, 0.5), (4, 74, 2)]),                                         # 금관
    (5, [(0, 79, 0.5), (0.5, 77, 0.5), (1, 75, 0.75), (1.75, 72, 0.75), (2.5, 75, 1.5), (4, 74, 0.5), (4.5, 72, 0.5), (5, 70, 2)]),     # FM 피아노
    (6, [(e * 0.25, (63, 67, 70, 75)[e % 4] + (12 if e % 8 >= 4 else 0), 0.2) for e in range(24)]),                                   # 사각파 아르페지오
    (2, [(0, 79, 1.5), (1.5, 75, 0.5), (2, 74, 2), (4, 72, 1.5), (5.5, 74, 0.5), (6, 75, 2)]),                                         # 지금 피아노
]


def compose_section(kind: str, bars: int, seed: int) -> dict:
    """구간 하나 → {채널: [(박, 음, 길이(박), 세기)]}. 처음 2마디는 들어오는 길, 4마디 끝마다 필."""
    import numpy as np
    rng = np.random.default_rng(seed)
    swing = KINDS[kind][1]
    A, B = PROG[kind]
    T: dict = {}
    sw_on = [True]

    def n(ch, b, m, d, v):
        if b < 0:
            return
        sw = swing if (sw_on[0] and abs((b * 2) % 2 - 1) < 1e-6) else 0.0     # 스윙: 뒤 8분을 늦게
        T.setdefault(ch, []).append((b + sw * 0.5, int(m), max(0.05, d), int(np.clip(v + rng.integers(-6, 7), 8, 127))))

    half = max(4, bars // 2)
    hollow = int(bars * 0.65)
    for bar in range(bars):
        part = A if (bar // 4) % 2 == 0 else B
        root, ch = part[bar % 4]
        b0 = bar * 4
        intro = bar < 2
        fill = bar % 4 == 3
        if kind == "voc":                                            # 하프시코드 16분 분산 · 첼로 8분 통주저음 · 류트 화음 · 리코더 주제
            pat = [ch[0], ch[1], ch[2], ch[1] + 12 if len(ch) < 4 else ch[3]]
            for e in range(16):
                n(0, b0 + e / 4, pat[e % 4] - (12 if e % 8 < 4 else 0), 0.24, 60 if e % 4 == 0 else 44)
            if not intro:
                for e in range(8):
                    n(1, b0 + e / 2, root + (0 if e % 2 == 0 else 12), 0.45, 70 if e % 4 == 0 else 54)
                for k in (0, 2):
                    for j, m in enumerate(ch[:3]):
                        n(2, b0 + k + j * 0.06, m - 12, 1.6, 46)
            if bar % 8 == 4 and bar + 2 <= bars:
                for bb, m, d in THEME["voc"]:
                    n(4, b0 + bb, m + 12, d * 0.9, 70)
        elif kind == "oil":                                          # 래그타임: 왼손 쿵(근음)-짝(화음) · 오른손 16분 당김음 · 튜바 · 쇳소리
            for k in range(4):
                if k % 2 == 0:
                    n(0, b0 + k, root - (12 if k == 2 else 0) + 12, 0.45, 92)
                else:
                    for m in ch[:3]:
                        n(0, b0 + k, m - 12, 0.35, 76)
            rh = [0, 0.5, 0.75, 1.25, 1.5, 2, 2.5, 2.75, 3.25, 3.5]
            for j, k in enumerate(rh):
                if intro and k >= 2:
                    break
                m = ch[(j * 2 + bar) % len(ch)] + (12 if j in (2, 6) else 0)
                n(0, b0 + k, m, 0.3 if k % 0.5 else 0.22, 100 if k in (0.75, 2.75) else 86)
            if not intro:
                n(1, b0, root - 12 + 12, 0.8, 86)
                n(1, b0 + 2, root + 7 - 12 + 12, 0.8, 80)
                if bar % 2 == 1:
                    n(2, b0 + 1.5, ch[0] - 12, 0.4, 70)
                    n(2, b0 + 3.5, ch[1] - 12, 1.2, 64)
                n(3, b0 + 1, 70, 0.15, 64)           # 아고고(쇳소리) 2·4 박
                n(3, b0 + 3, 70, 0.15, 64)
                n(9, b0, 35, 0.2, 78)                # 큰북 = 쇳물 망치 아래 쿵
                n(9, b0 + 2, 35, 0.2, 70)
                n(9, b0 + 1, 81, 0.3, 46)            # 열린 트라이앵글 = 모루
                n(9, b0 + 3, 81, 0.3, 46)
                if fill:
                    for e in range(4):
                        n(9, b0 + 3 + e / 4, 76, 0.1, 50 + e * 8)
        elif kind == "phone":
            sw_on[0] = bar < half
            if bar < half:                                           # 빅밴드 스윙: 워킹 베이스 · 라이드 · 하이햇 2·4 · 금관 찌르기 · 피아노 컴핑
                walk = [root, root + 4, root + 7, root + 9] if bar % 2 == 0 else [root + 12, root + 10, root + 7, root + 5]
                for k in range(4):
                    if not intro:
                        n(1, b0 + k, walk[k], 0.9, 82)
                    n(9, b0 + k, 51, 0.3, 56)
                    if k % 2 == 1:
                        n(9, b0 + k, 44, 0.2, 52)
                    n(9, b0 + k + 0.5, 51, 0.2, 40)
                n(3, b0 + 1.5, ch[0] - 12, 0.4, 48)
                for m in ch:
                    n(3, b0 + 1.5, m - 12, 0.4, 42)
                if not intro:
                    for m in ch:
                        n(0, b0 + 0.5, m, 0.35, 58)
                        n(0, b0 + 2.5, m, 0.8, 54)
                    n(2, b0, ch[1], 1.4, 50)
                    n(2, b0 + 2, ch[2], 1.8, 48)
                    if fill:
                        n(9, b0 + 3.5, 49, 0.6, 60)
                        n(9, b0 + 3.5, 38, 0.2, 66)
                if bar % 8 == 4 and bar + 2 <= half:
                    for bb, m, d in THEME["phone"]:
                        n(4, b0 + bb, m, d * 0.9, 72)
            else:                                                    # 60~70년대: 드로바 오르간 긴 화음 · 퍼커시브 오르간 리프 · 일렉 베이스 · 곧은 8비트
                for m in ch:
                    n(5, b0, m - 12, 3.8, 50)
                for k in (0.5, 1.5, 2.5, 3.0):
                    n(7, b0 + k, ch[(int(k * 2) + bar) % len(ch)], 0.25, 54)
                for k, iv in ((0, 0), (1.5, 0), (2, 7), (3, 10), (3.5, 12)):
                    n(6, b0 + k, root + iv, 0.45, 84)
                for e in range(8):
                    n(9, b0 + e / 2, 42, 0.1, 56 if e % 2 == 0 else 40)
                n(9, b0, 36, 0.2, 84)
                n(9, b0 + 2.5, 36, 0.2, 72)
                n(9, b0 + 1, 38, 0.2, 76)
                n(9, b0 + 3, 38, 0.2, 76)
                if fill:
                    for e in range(4):
                        n(9, b0 + 3 + e / 4, (50, 48, 47, 45)[e], 0.1, 70)
        elif kind == "tokyo":                                        # 시티팝: FM 피아노 당김 화음 · 옥타브 신스 베이스 · 808 · 신스 브라스 찌르기 · 패드
            for k, d in ((0, 0.9), (1.5, 0.4), (2.5, 0.9), (3.5, 0.4)):
                for m in ch:
                    n(0, b0 + k, m, d, 56 if k in (0, 2.5) else 46)
            n(6, b0, ch[0] - 12, 4, 34)
            if not intro:
                for e in range(8):
                    n(1, b0 + e / 2, root + (12 if e % 2 else 0), 0.35, 84 if e % 2 == 0 else 66)
                for s in range(16):
                    b = b0 + s / 4
                    if s in (0, 7, 10):
                        n(9, b, 36, 0.2, 92)
                    if s in (4, 12):
                        n(9, b, 39, 0.2, 80)                 # 808 박수
                        n(9, b, 38, 0.2, 74)
                    if s % 2 == 0:
                        n(9, b, 42, 0.1, 50)
                if bar % 2 == 1:
                    for m in ch[1:]:
                        n(2, b0 + 3.5, m, 0.3, 66)
            if bar % 8 == 4 and bar + 2 <= bars:
                for bb, m, d in THEME["tokyo"]:
                    n(4, b0 + bb, m, d * 0.9, 60)
        elif kind == "net":
            if bar < hollow:                                         # 브레이크비트 · 신스 베이스 당김 · 사각파 16분 아르페지오 · 유리 패드
                pat = [ch[0], ch[1], ch[2], ch[1]]
                for e in range(16):
                    n(0, b0 + e / 4, pat[e % 4] + (12 if e % 8 >= 6 else 0), 0.18, 50 if e % 4 == 0 else 36)
                n(6, b0, ch[0] - 12, 4, 36)
                if not intro:
                    for k, iv, d in ((0, 0, 0.6), (0.75, 0, 0.2), (1.5, 12, 0.4), (2.5, 0, 0.5), (3.25, 7, 0.3), (3.5, 10, 0.4)):
                        n(1, b0 + k, root + iv - 12 + 12, d, 90)
                    kick = (0, 2.5) if bar % 2 == 0 else (0, 1.75, 2.5)
                    snare = (1, 3, 3.75) if bar % 2 == 0 else (1, 2.25, 3)
                    for k in kick:
                        n(9, b0 + k, 36, 0.15, 96)
                    for k in snare:
                        n(9, b0 + k, 38, 0.15, 84 if k in (1, 3) else 58)
                    for e in range(16):
                        n(9, b0 + e / 4, 42, 0.05, 54 if e % 2 == 0 else 34)
                    if fill:
                        for e in range(8):
                            n(9, b0 + 2 + e / 4, 38, 0.08, 50 + e * 6)
            else:                                                    # 거품이 꺼진 뒤: 북·베이스 없이 텅 빈 패드 + 드문 비브라폰
                if bar == hollow:
                    n(9, b0, 49, 2.0, 70)                    # 마지막 심벌 하나
                n(6, b0, ch[0] - 12, 4, 30)
                n(6, b0, ch[2] - 12, 4, 24)
                if bar % 2 == 0:
                    n(7, b0 + 1, ch[2] + 12, 2.5, 34)
        elif kind == "now":                                          # 맑은 피아노 8분 분산 · 낮은 신스 펄스(8분) · 패드
            arp = [ch[0], ch[1], ch[2], ch[-1] + 12, ch[2], ch[1], ch[-1] + 12, ch[2] + 12]   # 가운데~높은 음역 (맑게)
            for e in range(8):
                if intro and e % 2:
                    continue
                n(0, b0 + e / 2, arp[e], 0.9, 88 if e % 4 == 0 else 74)   # 사운드폰트 피아노는 여리게 치면 먹먹함 → 세게 치고 크기는 뒤에서 맞춤
            n(6, b0, ch[0] - 12, 4, 30)
            if not intro:
                for e in range(8):
                    n(1, b0 + e / 2, root - 12 + 12, 0.3, 62 if e % 2 == 0 else 46)
            if bar % 8 == 4 and bar + 2 <= bars:
                for bb, m, d in THEME["now"]:
                    n(0, b0 + bb, m + 12, d * 0.95, 96)
        else:                                                        # end: 현 · 콘트라베이스 위에 앞 시대 동기를 두 마디씩
            for m in ch:
                n(3, b0, m - 12, 3.9, 42)
            n(1, b0, root, 3.8, 66)
            slot = (bar - 2) // 2
            if 0 <= slot < len(RECALL) and (bar - 2) % 2 == 0 and bar + 2 <= bars:
                c, mel = RECALL[slot]
                for bb, m, d in mel:
                    n(c, b0 + bb, m, d * 0.92, 84)
            elif slot >= len(RECALL) or bar < 2:
                for e in range(4):
                    n(2, b0 + e, ch[e % len(ch)] + (12 if e == 3 else 0), 1.8, 72 if e == 0 else 60)
            if bar == bars - 1:
                n(7, b0, 75, 3.5, 56)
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
            tr.append(mido.Message("control_change", channel=ch, control=10, value=(64, 50, 82, 58, 74, 46, 70, 86)[ch % 8], time=0))
        elif kind in DRUMKIT:
            tr.append(mido.Message("program_change", channel=9, program=DRUMKIT[kind], time=0))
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
    """구간 하나를 실제 악기 소리로 → (2, n). 같은 곡은 output/cache/mcmus 에 기억."""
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


def _tapestop(x, a: int, b: int):
    """x[:, a:b] 를 테이프가 멈추듯 (속도 1 → 0, 음이 내려앉음), b 뒤는 무음."""
    import numpy as np
    L = b - a
    if L <= 0:
        return x
    u = np.arange(L) / L
    pos = a + np.cumsum((1 - u) ** 1.6)
    y = x.copy()
    for c in range(x.shape[0]):
        y[c, a:b] = np.interp(pos, np.arange(x.shape[1]), x[c]) * (1 - u ** 3)
    y[:, b:] = 0
    return y


def _carve(bed):
    """목소리 자리 비우기: 1~4kHz 를 약 7dB 파냄 (영위상 대역 통과를 빼서)."""
    from scipy.signal import butter, sosfiltfilt
    sos = butter(2, [1000 / (SR / 2), 4000 / (SR / 2)], btype="band", output="sos")
    return (bed - 0.55 * sosfiltfilt(sos, bed, axis=1)).astype("float32")


def compose_mcap(total: float, plan: list[dict] | None = None, sfx_list=(), seed: int = 66, music: bool = True):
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
        if KINDS[kind][2] == "x":
            x = _tape(x, rng)
        x = x * (0.1 / (float(np.sqrt(np.mean(x[:, : int(min(x.shape[1], 30 * SR))] ** 2))) + 1e-9)) * GAIN.get(kind, 1.0)
        m = min(x.shape[1], int((dur + 1.2) * SR))
        x = x[:, :m]
        tt = np.arange(m) / SR
        env = np.minimum(1, tt / 0.25) * np.clip((dur + 1.2 - tt) / 1.2, 0, 1)
        if kind == "tokyo":                                          # 거품이 꺼짐: 끝 2초 테이프 멈춤, 다음 구간과 겹치지 않음
            ts = int(max(0.0, dur - 2.0) * SR)
            x = _tapestop(x, ts, min(m, int(dur * SR)))
            env = np.minimum(1, tt / 0.25)
        a = int(s["t"] * SR)
        b = min(N, a + m)
        bed[:, a:b] += (x[:, : b - a] * env[None, : b - a]).astype(np.float32)
    gsm = uniform_filter1d(gate, int(0.25 * SR))
    tt = np.arange(N, dtype=np.float32) / SR
    gsm *= np.minimum(1, tt / 1.0) * np.clip((total - tt) / 3.0, 0, 1)
    bed = _carve(bed * gsm[None, :])
    return bed.astype(np.float32), fx, amb


# ============================================================ 장소 소리 (합성, 모노)
def amb_sound(name: str, dur: float, rng):
    """dock 항구 · foundry 제철소 · switchboard 전화 교환실 · trading 증권 객장 · serverroom 서버실."""
    import numpy as np
    from scipy.ndimage import uniform_filter1d
    from scipy.signal import butter, lfilter

    from .vkmusic import amb_sound as vk_amb
    n = int(dur * SR)
    t = np.arange(n, dtype=np.float32) / SR
    w = rng.standard_normal(n).astype(np.float32)

    def bp(x, lo, hi):
        b, a = butter(2, [lo / (SR / 2), hi / (SR / 2)], btype="band")
        return lfilter(b, a, x)

    def slow(rate, k=3):
        g = uniform_filter1d(np.abs(rng.standard_normal(int(dur * rate) + 3)), k)
        return np.interp(np.arange(n), np.linspace(0, n, len(g)), g / (g.max() + 1e-9))

    if name == "dock":                                               # 파도 넘실(7초 주기) + 밧줄·나무 삐걱 + 갈매기
        swell = (0.55 + 0.45 * np.sin(2 * np.pi * t / 7.0 + rng.random() * 6)) ** 2
        x = _lp(w, 700) * 0.35 * swell + _hp(_lp(w, 5000), 1500) * 0.05 * swell ** 3
        for _ in range(max(1, int(dur / 3.5))):                      # 밧줄 삐걱: 끈끈한 마찰(딸깍 사이가 점점 좁아짐)
            s0 = rng.uniform(0, max(0.1, dur - 0.8)); m = int(rng.uniform(0.35, 0.6) * SR)
            cr = np.zeros(m); rate = np.linspace(40, 180, m); ph = np.cumsum(rate / SR)
            cr[np.nonzero(np.diff(np.floor(ph)))[0]] = 1.0
            cr = bp(cr, 350, 1100) * np.sin(np.linspace(0, np.pi, m)) * 1.6
            _at(x, cr, s0)
        for _ in range(max(1, int(dur / 5))):                        # 갈매기 '끼-오'
            s0 = rng.uniform(0, max(0.1, dur - 1.0)); m = int(0.55 * SR); tt = np.arange(m) / SR
            f0 = 1700 + 600 * np.sin(np.pi * np.minimum(1, tt / 0.18)) - 500 * np.maximum(0, tt - 0.18) / 0.37
            ph = 2 * np.pi * np.cumsum(f0) / SR
            g = (np.sin(ph) + 0.4 * np.sin(2 * ph) + 0.15 * np.sin(3 * ph)) * (0.7 + 0.3 * np.sin(2 * np.pi * 28 * tt))
            g *= np.minimum(1, tt / 0.03) * np.clip((0.55 - tt) / 0.2, 0, 1) * 0.06
            _at(x, _lp(g, 6000), s0)
            if rng.random() < 0.6:
                _at(x, _lp(g, 4000) * 0.6, s0 + 0.65)
        return x.astype(np.float32)
    if name == "foundry":                                            # 용광로 웅(낮은 굉음) + 쇳물 끓음 + 멀리 망치
        x = _lp(w, 220) * 0.5 * (0.8 + 0.2 * slow(0.7)) + np.sin(2 * np.pi * 43 * t) * 0.06
        bub = bp(rng.standard_normal(n), 700, 2600) * (rng.random(n) < 0.004) * 3.0
        x += _lp(bub, 3000) * 0.5 * slow(1.5)
        k = rng.uniform(0.2, 0.8)
        while k < dur - 0.6:                                         # 망치: 쇠의 어긋난 배음 + 0.12초 메아리
            m = int(0.6 * SR); tt = np.arange(m) / SR
            hm = sum(np.sin(2 * np.pi * f * tt) * np.exp(-tt * d) for f, d in ((523, 7), (1213, 11), (2451, 16), (3790, 22)))
            hm[: int(0.003 * SR)] += rng.standard_normal(int(0.003 * SR)) * 1.5
            hm = _lp(hm, 5000) * 0.09
            _at(x, hm, k)
            _at(x, _lp(hm, 2000) * 0.35, k + 0.12)
            k += rng.uniform(1.1, 2.0)
        return x.astype(np.float32)
    if name == "switchboard":                                        # 방 소리 + 교환원 웅성 + 잭 꽂는 '딸깍-툭' + 기계식 벨
        x = _lp(w, 400) * 0.08 + vk_amb("crowd", dur, rng) * 0.25
        k = rng.uniform(0.2, 0.9)
        while k < dur - 0.2:
            m = int(0.08 * SR)
            plug = _click(rng, int(0.02 * SR), 2200, 0.002, 0.5)
            _at(x, plug, k)
            _at(x, _lp(rng.standard_normal(m), 300) * _env(m, 0.001, 0.02) * 0.6, k + 0.012)
            k += rng.uniform(0.7, 2.2)
        for _ in range(max(1, int(dur / 6))):                        # 벨: 두 종을 초당 20번 때림, 1초 울리고 쉼, 두 번
            s0 = rng.uniform(0.3, max(0.4, dur - 3.2))
            for r in range(2):
                m = int(1.0 * SR); tt = np.arange(m) / SR
                strike = (np.sin(2 * np.pi * 20 * tt) > 0.9).astype(float)
                bell = (np.sin(2 * np.pi * 1180 * tt) + 0.6 * np.sin(2 * np.pi * 2830 * tt)) * uniform_filter1d(strike, int(0.02 * SR))
                _at(x, _lp(bell, 5000) * 0.05, s0 + r * 2.0)
        return x.astype(np.float32)
    if name == "trading":                                            # 객장: 큰 웅성 + 외침 덩어리 + 종(처음 한 번, 길면 한 번 더)
        x = vk_amb("crowd", dur, rng) * 0.8 + vk_amb("crowd", dur, rng) * 0.5 * slow(0.4)
        for _ in range(max(2, int(dur / 1.5))):
            s0 = rng.uniform(0, max(0.1, dur - 0.5)); m = int(rng.uniform(0.18, 0.4) * SR)
            f = rng.uniform(450, 900)
            sh = bp(rng.standard_normal(m), f, f * 2.4) * np.sin(np.linspace(0, np.pi, m)) ** 0.7 * 0.35
            _at(x, sh, s0)
        for s0 in ([0.4] + ([dur * 0.6] if dur > 8 else [])):
            m = int(2.8 * SR); tt = np.arange(m) / SR
            bell = sum(a * np.sin(2 * np.pi * f * tt) * np.exp(-tt / d) for f, a, d in ((523, 1.0, 1.4), (1247, 0.5, 0.9), (2031, 0.3, 0.6), (3105, 0.15, 0.4)))
            k = 0.0
            while k < 1.2:                                           # 땡땡땡 (종을 여러 번)
                _at(x, bell * 0.05, s0 + k)
                k += 0.3
        return x.astype(np.float32)
    if name == "serverroom":                                         # 팬 바람(넓은 잡음) + 전원 웅(60·120·180Hz) + 팬 날개 음 + 가끔 삑
        x = _lp(_hp(w, 120), 2500) * 0.22 * (0.95 + 0.05 * slow(0.3))
        x += sum(np.sin(2 * np.pi * f * t) * a for f, a in ((60, 0.05), (120, 0.035), (180, 0.02)))
        x += np.sin(2 * np.pi * (173 + 1.5 * np.sin(2 * np.pi * 0.2 * t)) * t) * 0.012
        for _ in range(max(0, int(dur / 7))):
            s0 = rng.uniform(0.5, max(0.6, dur - 0.5)); m = int(0.09 * SR); tt = np.arange(m) / SR
            _at(x, np.sin(2 * np.pi * 2093 * tt) * np.minimum(1, tt / 0.005) * np.clip((0.09 - tt) / 0.01, 0, 1) * 0.02, s0)
        return x.astype(np.float32)
    return None


SYNTH_AMB = {"dock", "foundry", "switchboard", "trading", "serverroom"}
