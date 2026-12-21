"""경제 롱폼 4편 housing (hp) 소리 — 음악감독, 2026-12-21.

받은 것: docs/편/housing/05_개요.md(정점·숨·장) · 06_샷표.md(소리·장소 소리·음량 칸) · 대본 _hp_script.py(32비트).
mood 'score' 악보(shorts/media/score.py). 지난 편과 겹치지 않게: 골드(goldmusic) · 볼커(vkmusic: Am7-D9-Gmaj7-Cmaj7 로즈 소울,
Em9 펑크, Cm-A♭-Fm-G 신스, Dmaj7-Bm7-Gmaj7-A7sus 답) 의 조·진행·악기 조합을 쓰지 않음. 이 편은 구간마다 새 조.

편의 소리 생각 = "불 켜진 창 / 불 꺼진 창":
  꺼진 쪽(일본 빈집·빈 교실·원룸) = 칼림바·뮤직박스·혼자 치는 피아노, 드럼 없음, 바람·시계 소리.
  켜진 쪽(도쿄·서울) = 낮은 신스 베이스·비브라폰 16분 아르페지오·하프타임, 차·거리 소리.
  옛 미국(1935·1954) = 테이프 질감 + 뮤트 트럼펫 스윙.

쓰는 법 (PD·조립가가 housing.py 에 이음):
  ep["score"] = SCORE · 비트 meta["mus"] = MUS[k] · meta["lvl"] = LVL[k] · meta["amb"] = AMB[k]
  MUS_EXTRA = {비트: [(구간, 낱말)]} — 한 문장 안에서 음악이 바뀌는 곳. _hp_vis 의 cue 에 그 낱말을 이름으로 달고
  meta["mus_extra"] = [(구간, cue 이름)] 로 넘김(정점 '0.63명' 의 쾅이 이것 — 빠지면 쾅이 c4_two 로 밀림).
  SHOT_LVL = {"비트@낱말": dB} — 샷표의 한 문장 안 컷 음량(샷에 lvl 을 달 수 있으면).
장소 소리 이름은 qa.AMBIENT 안에서, 실제로 소리가 나는 것만: 녹음(sfxlib) wind·sea(storm)·machine(mill)·crowd(exchange)·
bank·clock·train·street / 합성(vkmusic) gasline·tvroom·traffic. (풀벌레·냉장고·버스 안내 방송 녹음은 아직 없음 → 바람·시계·공회전으로 대신)
"""
from __future__ import annotations

# ---------------------------------------------------------------- 악보
SCORE = {
    "fx": "cc0",
    "default": "akiya",
    "alias": {"tension": "stop", "breath": "stop"},          # stop 뒤 엔진이 부르는 tension 도 정적 유지 · 숨 쉬는 곳 = 음악 없음
    "sections": {
        # 오픈 0:00 — 일본 시골 빈집. F#단조, 칼림바 혼자, 드럼 없음 (불 꺼진 창)
        "akiya": {"bpm": 72, "swing": 0.0, "gain": 0.85,
                  "prog": [["F#m9", "Dmaj7", "Bm9", "C#7sus4"], ["F#m9", "Dmaj7", "Bm9", "C#7"]],
                  "parts": {"kal": {"inst": "kalimba", "theme": [[0, "C#5", 1], [1, "E5", 0.5], [1.5, "F#5", 1.5], [4, "A5", 1],
                                                                  [5, "F#5", 1], [6, "E5", 2], [8, "C#5", 1.5], [10, "B4", 0.5],
                                                                  [10.5, "C#5", 1.5], [12, "A4", 4]], "vel": 74},
                            "halo": {"inst": "pad_halo", "play": "pad", "vel": 52, "from": 1},
                            "low": {"inst": "fretless", "play": "pedal", "vel": 60, "from": 2}},
                  "drums": "none"},
        # 도쿄·서울 밤 (o_tokyo·o_tfr·o_seoul) — E♭단조, 신스 베이스 오스티나토 + 비브라폰 16분, 하프타임 (불 켜진 창)
        "neon": {"bpm": 86, "swing": 0.0, "gain": 0.95,
                 "prog": [["Ebm9", "Bmaj7", "Abm7", "Bb7#9"]],
                 "parts": {"sb": {"inst": "synth_bass2", "play": "ostinato", "vel": 82},
                           "vib": {"inst": "vibes", "play": "arp16", "vel": 58},
                           "poly": {"inst": "pad_poly", "play": "pad", "vel": 50, "from": 2}},
                 "drums": "halftime"},
        # 빈 교실 질문·서울 고립 (o_q·o_low) — G 서스, 뮤직박스 종소리만, 거의 멈춘 박
        "hush": {"bpm": 56, "swing": 0.0, "gain": 0.6,
                 "prog": [["Gsus2", "Cadd9", "Em7", "Dsus4"]],
                 "parts": {"box": {"inst": "music_box", "play": "bell", "vel": 60},
                           "air": {"inst": "fx_atmos", "play": "pad", "vel": 40}},
                 "drums": "none"},
        # 1935·1954 미국 (o_mankiw·c1_boom) — B♭ 장조 스윙, 테이프 질감, 뮤트 트럼펫 + 워킹 콘트라베이스 + 라이드
        "film35": {"bpm": 116, "swing": 0.14, "tape": True, "gain": 0.9,
                   "prog": [["Bb6", "G7", "Cm7", "F7"], ["Dm7", "Db7", "Cm7", "F7"]],
                   "parts": {"tp": {"inst": "muted_trumpet", "every": "A", "vel": 84,
                                    "theme": [[0, "D5", 1], [1, "F5", 0.5], [1.5, "G5", 1], [2.5, "F5", 0.5], [3, "D5", 1],
                                              [4, "Eb5", 1.5], [5.5, "C5", 0.5], [6, "Bb4", 2], [8, "D5", 0.5], [8.5, "Eb5", 0.5],
                                              [9, "F5", 1], [10, "A4", 2], [12, "Bb4", 3]]},
                             "walk": {"inst": "upright_bass", "play": "walk", "vel": 80},
                             "pno": {"inst": "piano", "play": "stab", "vel": 66},
                             "cl": {"inst": "clarinet", "play": "pad", "vel": 46, "every": "B"}},
                   "drums": "ride"},
        # 빗나감 (c1_miss·c1_wrong·c1_split) — G단조, 첼로 한 줄 + 콘트라베이스, 드럼 없음
        "miss": {"bpm": 62, "swing": 0.0, "gain": 0.85,
                 "prog": [["Gm", "Ebmaj7", "Cm6", "D7b9"]],
                 "parts": {"vc": {"inst": "cello", "theme": [[0, "D4", 3], [3, "C4", 1], [4, "Bb3", 3], [7, "A3", 1],
                                                              [8, "G3", 2], [10, "A3", 2], [12, "F#3", 4]], "vel": 78},
                           "cb": {"inst": "contrabass", "play": "whole", "vel": 62},
                           "bow": {"inst": "pad_bowed", "play": "pad", "vel": 44, "from": 1}},
                 "drums": "none"},
        # 일본 장 (c2_japan~c2_price) — A♭ 장조 오음, 하프 아르페지오 + 팬플루트(샤쿠하치 결) + 피치카토, 느린 펄스
        "japan": {"bpm": 78, "swing": 0.0, "gain": 0.9,
                  "prog": [["Abmaj9", "Fm9", "Dbmaj7", "Eb7sus4"], ["Fm9", "Dbmaj7", "Bbm7", "Eb7sus4"]],
                  "parts": {"harp": {"inst": "harp", "play": "arp", "vel": 64},
                            "pf": {"inst": "pan_flute", "every": "A", "vel": 72,
                                   "theme": [[0, "Eb5", 2], [2, "F5", 1], [3, "Ab5", 1], [4, "Bb5", 2.5], [6.5, "Ab5", 0.5],
                                             [7, "F5", 1], [8, "Eb5", 3], [11, "C5", 1], [12, "Eb5", 4]]},
                            "piz": {"inst": "pizzicato", "play": "pulse", "vel": 56, "from": 2},
                            "sb": {"inst": "synth_bass", "play": "whole", "vel": 66}},
                  "drums": "pulse"},
        # 한국으로 다리·가구 (c2_bridge·c3_pop·c3_hh) — E 장조, 나일론 기타 + 클라리넷 + 피크 베이스, 소울 박
        "kor": {"bpm": 96, "swing": 0.04, "gain": 0.9,
                "prog": [["Emaj7", "C#m9", "Amaj7", "B7sus4"], ["G#m7", "C#m9", "F#m7", "B7"]],
                "parts": {"gtr": {"inst": "nylon_guitar", "play": "arp", "vel": 66},
                          "cl": {"inst": "clarinet", "every": "A", "vel": 74,
                                 "theme": [[0, "B4", 1], [1, "G#4", 0.5], [1.5, "E4", 1.5], [4, "F#4", 1], [5, "G#4", 1],
                                           [6, "B4", 2], [8, "C#5", 1.5], [9.5, "B4", 0.5], [10, "G#4", 2], [12, "F#4", 4]]},
                          "bass": {"inst": "pick_bass", "play": "push", "vel": 74}},
                "drums": "soul"},
        # 원룸·식탁 (c3_table) — D♭ 장조, 혼자 치는 피아노 발라드
        "alone": {"bpm": 66, "swing": 0.0, "gain": 0.8,
                  "prog": [["Dbmaj7", "Bbm9", "Gbmaj7", "Ab7sus4"]],
                  "parts": {"pno": {"inst": "piano", "play": "ballad", "vel": 64},
                            "warm": {"inst": "pad_warm", "play": "pad", "vel": 38, "from": 4}},
                  "drums": "none"},
        # 정점 준비 (c4_supply~c4_tokyo) — C#단조, 트레몰로 현 + 클라비 펄스 + 신스 베이스, 심장 박
        "build": {"bpm": 104, "swing": 0.0, "gain": 0.95,
                  "prog": [["C#m7", "Amaj7", "F#m9", "G#7b9"]],
                  "parts": {"trem": {"inst": "tremolo_strings", "play": "pad", "vel": 62},
                            "clav": {"inst": "clav", "play": "pulse", "vel": 60, "from": 2},
                            "sb": {"inst": "synth_bass", "play": "ostinato", "vel": 80},
                            "tim": {"inst": "timpani", "play": "octave", "vel": 70, "from": 4}},
                  "drums": "heart"},
        # 정점 쾅 '0.63명' (c4_bus 안 → c4_two) — B단조, 금관 + 합창 + 팀파니, 느린 행진
        "peak": {"bpm": 70, "swing": 0.0, "gain": 1.15,
                 "prog": [["Bm", "Gmaj7", "D/F#", "F#7"], ["Em7", "Gmaj7", "Asus4", "F#7b9"]],
                 "parts": {"brass": {"inst": "brass", "play": "stab", "vel": 92},
                           "choir": {"inst": "choir", "play": "pad", "vel": 70},
                           "cb": {"inst": "contrabass", "play": "octave", "vel": 82},
                           "tim": {"inst": "timpani", "play": "pedal", "vel": 88},
                           "hn": {"inst": "horn", "every": "B", "vel": 80,
                                  "theme": [[0, "F#4", 2], [2, "B4", 2], [4, "D5", 3], [7, "C#5", 1], [8, "B4", 4], [12, "A#4", 4]]}},
                 "drums": "march"},
        # 정점 끝 값 (c4_price) — 반음 올려 C단조, 현 + 호른 주제
        "rise": {"bpm": 74, "swing": 0.0, "gain": 1.1,
                 "prog": [["Cm9", "Abmaj7", "Ebmaj7/Bb", "G7b9"]],
                 "parts": {"str": {"inst": "slow_strings", "play": "pad", "vel": 74},
                           "hn": {"inst": "horn", "vel": 84,
                                  "theme": [[0, "G4", 2], [2, "C5", 2], [4, "Eb5", 3], [7, "D5", 1], [8, "C5", 4], [12, "B4", 4]]},
                           "cb": {"inst": "contrabass", "play": "half", "vel": 80},
                           "pno": {"inst": "bright_piano", "play": "half", "vel": 62, "from": 2}},
                 "drums": "march"},
        # 답·계산 (e_answer·e_calc) — F 장조, 잉글리시 호른 + 전자 피아노, 가벼운 펄스
        "answer": {"bpm": 82, "swing": 0.03, "gain": 0.85,
                   "prog": [["Fmaj9", "Am7", "Bbmaj7", "C7sus4"], ["Dm9", "Am7", "Bbmaj7", "C7"]],
                   "parts": {"eh": {"inst": "english_horn", "every": "A", "vel": 72,
                                    "theme": [[0, "A4", 1.5], [1.5, "C5", 0.5], [2, "E5", 2], [4, "D5", 1], [5, "C5", 1],
                                              [6, "A4", 2], [8, "G4", 1.5], [9.5, "A4", 0.5], [10, "C5", 2], [12, "F4", 4]]},
                             "ep": {"inst": "epiano", "play": "half", "vel": 60},
                             "fl": {"inst": "fretless", "play": "half", "vel": 68}},
                   "drums": "pulse"},
        # 끝 질문 (e_ask '10년' 뒤) — E♭ 장조, 뮤직박스 + 우 합창, 드럼 없음
        "outro": {"bpm": 70, "swing": 0.0, "gain": 0.75,
                  "prog": [["Ebmaj7", "Cm9", "Abmaj9", "Bb7sus4"]],
                  "parts": {"box": {"inst": "glock", "play": "bell", "vel": 54},
                            "ooh": {"inst": "oohs", "play": "pad", "vel": 50},
                            "kal": {"inst": "kalimba", "theme": [[0, "G5", 1], [1, "Bb5", 0.5], [1.5, "C6", 1.5], [4, "Eb6", 4]], "vel": 60}},
                  "drums": "none"},
    },
}

# ---------------------------------------------------------------- 비트 → 음악 구간 (없으면 앞 구간이 이어짐)
MUS = {
    "o_akiya": "akiya", "o_tokyo": "neon", "o_q": "hush", "o_seoul": "neon", "o_low": "hush",
    "o_mankiw": "film35",
    "c1_miss": "miss",                          # 밝던 관악이 뚝 끊기고 첼로 (c1_wrong·c1_split 이어짐)
    "c1_now": "breath",                         # 숨: 1935 모델하우스 + 2026 거실, 음악 없이 장소 소리만
    "c2_japan": "japan", "c2_akiya": "akiya",   # 첫 장면 회수 = 같은 칼림바
    "c2_bridge": "kor",
    "c3_alone": "breath",                       # 숨: 빈 교실 시계 소리만
    "c3_table": "alone",
    "c4_supply": "build",
    "c4_bus": "stop",                           # 정점 앞 정적 (peak 첫 비트)
    "c4_price": "rise",
    "e_answer": "answer",
    "e_ask": "breath",                          # 숨: 처마 집 풀·바람만
}
MUS_EXTRA = {                                   # 한 문장 안에서 음악이 바뀌는 곳 (낱말 → _hp_vis cue 이름으로)
    "c4_bus": [("peak", "0.63명")],              # 정적 1.5초 뒤 쾅 (c4_two 는 이어짐: 낮은 지속음 위로 말)
    "c3_alone": [("alone", "현관에는")],          # 롱테이크 원룸에 혼자 치는 피아노가 들어옴
    "e_ask": [("outro", "10년")],                # 끝 질문에 뮤직박스
}

# ---------------------------------------------------------------- 비트 음량 (dB, 목소리는 그대로) — 샷표 음량 칸
LVL = {
    "o_akiya": -2, "o_tokyo": 0, "o_tfr": -2, "o_q": -6, "o_seoul": 2, "o_low": -4, "o_mankiw": 0,
    "c1_boom": 0, "c1_miss": -5, "c1_wrong": -2, "c1_split": -3, "c1_now": -8,
    "c2_japan": 0, "c2_move": 0, "c2_supply": -1, "c2_price": 1, "c2_akiya": -3, "c2_bridge": 0,
    "c3_pop": 0, "c3_hh": 0, "c3_alone": -10, "c3_table": -2,
    "c4_supply": 0, "c4_seoul": 1, "c4_move": 0, "c4_tokyo": 1,
    "c4_bus": -12,                              # 정점 앞 = 가장 조용
    "c4_two": 3, "c4_price": 3,                 # 정점 +3
    "e_answer": -2, "e_calc": -3, "e_ask": -10,
}
SHOT_LVL = {                                    # 한 문장 안 컷 (샷표 '비트@낱말' 줄)
    "o_tokyo@21.8%": 1, "c1_split@값이": 0, "c1_split@집이": -3, "c1_now@한국에서도": -4,
    "c2_akiya@385만": -3, "c2_bridge@수도권": -1, "c3_alone@1인": -6, "c3_alone@현관에는": -4,
    "c4_move@열에": 1, "c4_tokyo@창마다": 2, "c4_tokyo@0.96": 2,
    "c4_bus@0.63명": 4,                          # 쾅: -12 → +4 = 16dB, 엔진이 0.06초 만에 올림
    "c4_price@바로": 2, "e_answer@나가는": -2, "e_answer@늘고": -2, "e_ask@10년": -6,
}

# ---------------------------------------------------------------- 장소 소리 (이름, 크기) — 32비트 전부, 사무·종이 소리 0
AMB = {
    "o_akiya": ("wind", 0.16),       # 시골 여름 마당 바람 (풀벌레 녹음 없음)
    "o_tokyo": ("traffic", 0.16),    # 대도시 밤 저음·먼 차
    "o_tfr": ("tvroom", 0.12),       # 형광등 지잉(60Hz 웅)
    "o_q": ("clock", 0.2),           # 빈 교실 벽시계 초침
    "o_seoul": ("street", 0.2),      # 서울 큰길
    "o_low": ("traffic", 0.14),      # 차 소리만 남음
    "o_mankiw": ("machine", 0.14),   # 1935 공사 터 기계·망치
    "c1_boom": ("street", 0.1),      # 50년대 교외 오후, 멀리
    "c1_miss": ("wind", 0.12),       # 관악이 끊기고 남는 바깥
    "c1_wrong": ("wind", 0.12),
    "c1_split": ("wind", 0.14),      # 교외 바람 → (컷) 도쿄 밤 → 시골 바람
    "c1_now": ("tvroom", 0.2),       # 숨: TV 속 1935 집 안 → 2026 거실 밤
    "c2_japan": ("tvroom", 0.1),     # TV 속 방송 잡음
    "c2_move": ("train", 0.16),      # 밤 열차 멀리
    "c2_supply": ("train", 0.14),
    "c2_price": ("train", 0.14),
    "c2_akiya": ("wind", 0.18),      # 첫 장면과 같은 소리 = 회수
    "c2_bridge": ("street", 0.2),    # 1941 출근길 → 서울 승강장
    "c3_pop": ("bank", 0.14),        # 동사무소 번호표 창구
    "c3_hh": ("bank", 0.12),
    "c3_alone": ("clock", 0.22),     # 숨: 빈 교실 초침 → 원룸
    "c3_table": ("clock", 0.16),     # 부엌 벽시계
    "c4_supply": ("traffic", 0.12),  # 큰길 멀리
    "c4_seoul": ("street", 0.2),     # 다가갈수록 서울 큰길
    "c4_move": ("traffic", 0.18),    # 고속도로
    "c4_tokyo": ("sea", 0.14),       # 바다 건너 밤바람
    "c4_bus": ("gasline", 0.3),      # 숨·정점 앞: 광역버스 공회전
    "c4_two": ("wind", 0.1),         # 밤 지구 지속음
    "c4_price": ("street", 0.18),    # 서울 아침 큰길
    "e_answer": ("street", 0.12),    # 단지 저녁
    "e_calc": ("clock", 0.14),       # 식탁 벽시계 (열쇠 소리는 효과음)
    "e_ask": ("wind", 0.18),         # 숨: 처마 집, 오픈과 같은 소리
}


def _check() -> None:
    from ._hp_script import S
    keys = [kw["k"] for _, _, kw in S]
    for name, d in (("MUS", MUS), ("LVL", LVL), ("AMB", AMB), ("MUS_EXTRA", MUS_EXTRA)):
        bad = set(d) - set(keys)
        assert not bad, f"{name} 에 대본에 없는 비트: {bad}"
    assert set(AMB) == set(keys), "장소 소리는 모든 비트에"
    secs = set(SCORE["sections"]) | set(SCORE["alias"]) | {"stop"}
    for v in [*MUS.values(), *(s for xs in MUS_EXTRA.values() for s, _ in xs)]:
        assert v in secs, f"없는 음악 구간 '{v}'"
    allv = [*LVL.values(), *SHOT_LVL.values()]
    assert max(allv) - min(allv) >= 8 and min(allv) == LVL["c4_bus"], "음량 폭 8dB+, 정점 앞이 가장 조용"
    caps = {kw["k"]: cap for cap, _, kw in S}
    for k, xs in MUS_EXTRA.items():
        for _, w in xs:
            assert w in caps[k], f"{k}: '{w}' 가 자막에 없음"


_check()
