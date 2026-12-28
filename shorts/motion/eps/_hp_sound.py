"""경제 롱폼 4편 housing(hp) 소리 — '밤의 도시': 느린 하우스, 창문 불이 하나씩 켜지는 느낌 (음악감독 확정본, 2026-12-24, mood 'score').

두 안을 겨뤄 A안(밤의 도시)을 고르고 B안(탐정극)에서 넷을 가져옴 = 4장의 첼로 · 3장 끝의 반음씩 내려옴 · 마무리 시각 · 시각표(AT)에서 빠르기를 계산.
한 주제: '창문 네 개' 도–미♭–파–솔(C E♭ F G). 올라가다 마지막 창 하나(라♭)를 켜지 못하고 멈춤.
  오픈에서 솔에 걸린 채 끊기고(o_q 질문), 끝 비트 e_ask 의 말이 끝난 뒤에야 솔 → 라♭ 으로 올라가 으뜸화음(A♭add9)에 닿음.
  으뜸화음은 그 전까지 어느 구간에도 쓰지 않음(_check). 주제는 구간마다 조·악기·박을 바꿔 돌아옴: RISE(원래 박) · SLOW(두 배 느리게) · OFF(엇박) · PAIR(둘씩).
구간 7개 (시작 = 비트, 마디 머리를 말에 맞춰 빠르기를 계산 — _tempo):
  lights 0:00  F단조 107   비브라폰 주제 + 첼레스타 '창문'이 마디마다 하나씩 늘어남, 손뼉까지 다 들어옴 → 질문에서 드럼 빠짐
  gap    0:35  B♭도리안 109 투스텝(흔들린 하이햇). 왼쪽 칼림바는 솟고(송파) 오른쪽 마림바는 같은 음에 머묾(도봉)
  inside 1:01  D♭리디안 105 딥하우스. 비브라폰이 두 박 뒤에서 따라감(두 집) → 1:29 두 박 비웠다가 하우스 오르간이 새로 들어옴 → 한 사람씩 늘어 열(1:47) → 똑딱
  ninety 2:02  C♯단조 97   반박자 드럼. 첼레스타가 한 마디에 15번 → 9번(15억 − 6억), 10번 → 5번. 끝은 한 박에 반음씩 열세 음이 내려와 뚝 끊김
  heart  3:04  F단조 53    완전 정적 3.5초 → 쿵 → 심장 박동 + 미끄러져 내려앉는 저음 한 줄 + 한 옥타브 위 첼로. 주제가 거꾸로(불이 하나씩 꺼짐)
  flip   4:05  G단조 113   가장 앞으로 감. 내리는 줄(강남) ↔ 오르는 줄(노원), 4:30 두 박 비웠다가 하프가 새로 들어옴,
               옥수동 대목은 두 음에 묶이고 “지금은 집을 팔 수도, 살 수도 없다”(5:21.5)에서 음악이 쉼(악보에 적은 쉼표) → 드럼 돌아옴
  home   5:39  A♭장조 104  창문이 다시 켜지고, 질문이 끝난 뒤(6:39.3) 주제가 풀림
악기 = MuseScore_General 사운드폰트(비브라폰·첼레스타·칼림바·유리 활·FM 피아노·하우스 오르간·하프·첼로·TR-808 북) + 합성 저음·킥·심장(둥근 사인).
지난 편과 겹치지 않게: 버핏(다장조·가단조 피치카토·오르골·째깍) · 골드(라장조 포크 기타·하모니카, 올림바단조 신스) · 볼커(로즈·클라비넷·뮤트 기타·브라스·업라이트 베이스)의 조·악기를 쓰지 않음.
  예외 = 첼로(볼커 편 불황 대목에도 있었음) — 여기서는 앞에 나서지 않고 합성 저음 줄을 한 옥타브 위에서 겹치기만 함(폰에서 들리게).
연주는 공용 엔진 score.render_studio (구간의 "studio" 표). 귀로 확인한 것이 아니라 수치와 스펙트로그램으로만 확인함 — 확정 전에 사람이 한 번 들을 것.

쓰는 법 (housing.py): ep["score"] = SCORE · 비트마다 meta["mus"] = MUS[k] (있는 비트 7개만) · meta["lvl"] = LVL[k] · 장소 소리 = SFX[k] 를 비트 sfx 에 더함.
  장소 소리는 여기 한 곳에만 (화면 파일 _hp_vis_* 는 종이·딸깍·도장만). 숨 쉬는 네 곳의 주인공 = 밤 강가 · 완전한 정적 · 눈 치우는 가래 · 다리 위 전철.
  WHERE(비트 30개가 어느 구간 안에 있나)를 mus 로 달면 안 됨 — 엔진은 mus 가 달린 비트마다 그 구간을 1마디부터 다시 연주함.
"""
from __future__ import annotations

import random

from ...media import score as _sc

_n = _sc.note

# ================================================================= 시각 (06t_실제시각 과 같은 합성, 소수 둘째 자리): 비트 → (시작, 말 시작, 말 끝)
AT = {
    "o_buy": (0.0, 0.10, 10.05), "o_say": (10.30, 11.45, 20.00), "o_2025": (20.25, 20.85, 29.05), "o_q": (29.29, 29.89, 34.47),
    "c1_split": (34.72, 35.87, 41.50), "c1_gu": (41.75, 42.90, 51.92), "c1_ten": (52.17, 52.77, 61.10),
    "c2_buyer": (61.35, 62.50, 77.37), "c3_hh": (77.62, 78.77, 88.86), "c3_94": (89.11, 89.71, 97.29), "c2_one": (97.54, 98.14, 109.71), "c2_pay": (109.95, 110.55, 121.52),
    "c6_cap": (121.77, 125.52, 144.14), "c6_move": (144.39, 145.54, 158.67), "c6_cash": (158.92, 159.52, 174.00), "c3_but": (174.25, 174.85, 183.68),
    "c4_jan": (183.93, 187.68, 200.78), "c4_bill": (201.03, 202.18, 214.88), "c4_why": (215.13, 215.73, 228.39), "c4_8y": (228.64, 229.24, 244.59),
    "c5_gangnam": (244.84, 249.59, 257.23), "c5_rent": (257.47, 258.62, 269.73), "c5_first": (269.98, 270.58, 287.37), "c5_loan": (287.62, 288.22, 302.96),
    "c5_oksu": (303.21, 303.81, 324.13), "c5_tax": (324.37, 324.97, 338.89),
    "e_right": (339.14, 342.89, 355.74), "e_gu": (355.99, 357.14, 375.78), "e_mean": (376.03, 376.63, 392.88), "e_ask": (393.13, 393.73, 398.40),
}
END = 404.40
LEAD = 0.26                                                        # 구간이 시작하고 첫 박까지 (목소리보다 먼저 치지 않게)
STOP = 0.45                                                        # 엔진: mus "stop" 뒤 'tension' 구간을 부를 때까지


def _tempo(beat: str, bar: int, t: float, lead: float = LEAD) -> float:
    """구간이 시작하는 비트 + 'bar 번째 마디 머리가 t 초에 온다' → 빠르기(bpm). 목소리를 다시 만들면 AT 만 고침."""
    return round(bar * 240 / (t - AT[beat][0] - lead), 3)


# ================================================================= 악보 짓기 도구 (전부 자료만 만듦)
def _part(inst: str, notes: list, db: float, bus: str = "keys", pan: int = 64) -> dict:
    """[(박, 음, 길이, 세기)] → 악보 부분. db = 구간 안에서 이 악기의 크기, bus = 다루는 법(score.STUDIO_BUS)."""
    return {"inst": inst, "bus": bus, "db": db, "pan": pan, "notes": [list(e) for e in sorted((round(float(b), 4), _n(m), round(float(d), 4), int(v)) for b, m, d, v in notes)]}


RISE = (0, 0.75, 1.5, 2.5)                                         # '창문 네 개' 의 원래 박
SLOW = (0, 1.5, 3, 5)                                              # 두 배 느리게 (두 마디에 걸쳐)
OFF = (0.5, 1.25, 2.5, 3.25)                                       # 엇박
PAIR = (0, 0.5, 2, 2.5)                                            # 둘씩 켜짐
LATE = (1.0, 1.75, 2.5, 3.25)                                      # 한 박 쉬고


def _rise(bar: float, notes, v: int = 76, beats=RISE, last: float = 1.6, step: int = 4) -> list:
    return [(bar * 4 + b, m, (beats[i + 1] - b) if i + 1 < len(notes) else last, v + step * i) for i, (b, m) in enumerate(zip(beats, notes))]


def _theme(bar: float, v: int = 74) -> list:
    """주제 4마디: 네 음이 오르다 솔에 걸림 → 내려왔다가 → 다시 엇박으로 오름(시♭) → 파에 머묾. 라♭ 은 없음."""
    return _rise(bar, [84, 87, 89, 91], v, last=1.9) + [(bar * 4 + x, m, d, v - 8) for x, m, d in ((5, 89, 0.5), (5.5, 87, 0.5), (6.5, 84, 1.4))] \
        + _rise(bar + 2, [84, 87, 89, 94], v, beats=OFF, last=1.2) + [(bar * 4 + x, m, d, v - 8) for x, m, d in ((13, 91, 0.7), (13.75, 89, 0.7), (14.5, 89, 1.4))]


def _windows(plan: dict, pool: dict, seed: int, v: int = 58, dur: float = 0.22) -> list:
    """창문: 한 마디 16칸 가운데 켜진 칸 수를 마디마다 정함. 켜진 칸은 그 자리에 남고 새 칸이 더해짐(줄면 꺼짐). pool = {마디: 음들}."""
    r = random.Random(seed)
    order, pick = r.sample(range(16), 16), [r.random() for _ in range(16)]
    out = []
    for bar in sorted(plan):
        cur = pool[max([k for k in pool if k <= bar] or [min(pool)])]
        for i, s in enumerate(order[: plan[bar]]):
            out.append((bar * 4 + s * 0.25, cur[int(pick[s] * len(cur))], dur, v + (8 if s % 4 == 0 else 0) - (i % 3) * 5))
    return out


def _pads(chords: dict, end: float, v: int = 60) -> list:
    """{마디: 음들} → 다음 화음까지 이어지는 깔림 (None = 쉼표). 유리 활 소리는 저절로 사그라들어 두 마디마다 다시 켬 —
    다시 켤 때 앞 음을 0.03박 먼저 끊음(겹쳐 두면 앞 음의 끄기 신호가 새 음까지 꺼서 깔림이 통째로 빠짐, 1차 A안의 버그)."""
    ks, out = sorted(chords), []
    for i, b in enumerate(ks):
        z, a = (ks[i + 1] if i + 1 < len(ks) else end), b
        while chords[b] and a < z:
            e = min(z, a + 2)
            out += [(a * 4, m, (e - a) * 4 - 0.03, v) for m in chords[b]]
            a = e
    return out


def _bass(roots: dict, end: int, pat, v: int = 92) -> list:
    """{마디: 근음} × 무늬 [(박, 길이, 더할 음, 세기)] — pat 은 마디 번호를 받는 함수."""
    out, r = [], None
    for bar in range(min(roots), end):
        r = roots.get(bar, r)
        out += [(bar * 4 + b, r + k, d, v + dv) for b, d, k, dv in pat(bar)]
    return out


def _stabs(chords: dict, end: int, pat, v: int = 56) -> list:
    out, c = [], None
    for bar in range(min(chords), end):
        c = chords.get(bar, c)
        out += [(bar * 4 + b, m, d, v + dv) for b, d, dv in pat(bar) for m in c]
    return out


def _hits(bars, pat) -> list:
    """마디들 × 무늬 [(박, 북 이름, 세기)]."""
    return [[round(bar * 4 + b, 4), k, int(v)] for bar in bars for b, k, v in pat(bar)]


def _phr(ch: list) -> list:
    """마디마다 화음 이름 → 악보의 4마디 묶음 (이름표)."""
    ch = ch + [ch[-1]] * (-len(ch) % 4)
    return [ch[i: i + 4] for i in range(0, len(ch), 4)]


def _soft(h: list, k: float, names=("hat", "ohat", "shaker")) -> list:
    """높은 북만 살짝 작게 (세기 × k)."""
    return [(b, nm, v * k if nm in names else v) for b, nm, v in h]


# 낮은 보이싱 (200~390Hz, 목소리 핵심 아래) — 손을 거의 움직이지 않게
FM9, DB9, BBM9 = (56, 60, 63, 67), (53, 56, 60, 63), (53, 56, 60, 61)
GB7, C7S, EB9S = (53, 58, 60, 65), (53, 58, 60, 67), (53, 56, 58, 61)
CM7 = (55, 58, 60, 63)
SHK = ((0, 52), (0.25, 26), (0.5, 40), (0.75, 30), (1, 48), (1.25, 24), (1.5, 42), (1.75, 32))


def _shaker(half=False):
    return [(b + k, "shaker", v) for k in (0, 2) for b, v in SHK if not (half and b * 4 % 2)]


# ================================================================= 구간 1: 오픈 0:00~0:35
def _lights() -> dict:
    ch = ["Fm9", "Fm9", "Fm9/Eb", "Dbmaj9", "Bbm9", "Fm9", "Fm9/Eb", "Dbmaj9", "Bbm9", "Fm9", "Gbmaj7", "Dbmaj9", "C7sus4", "Dbmaj9", "Eb7sus4", "Eb7sus4"]
    pads = {0: FM9, 3: DB9, 4: BBM9, 5: FM9, 7: DB9, 8: BBM9, 9: FM9, 10: GB7, 11: DB9, 12: C7S, 13: DB9, 14: EB9S}
    root = {0: 41, 1: 41, 2: 39, 3: 37, 4: 34, 5: 41, 6: 39, 7: 37, 8: 34, 9: 41, 10: 42, 11: 37, 12: 36, 13: 37, 14: 39}

    def bp(bar):
        if bar == 0:
            return [(0, 3.6, 0, 6)]
        if bar < 5:
            return [(0, 1.3, 0, 0), (1.5, 0.9, 0, -10), (3.25, 0.5, 7, -16)]
        if bar < 9:
            return [(0, 0.6, 0, 2), (0.75, 0.2, 12, -18), (1.5, 0.45, 0, -4), (2.5, 0.6, 0, -2), (3.5, 0.35, 7, -12)]
        if bar < 13:
            return [(0, 0.45, 0, 4), (0.75, 0.2, 12, -14), (1.5, 0.4, 0, 0), (2.25, 0.2, 12, -14), (2.5, 0.5, 0, 0), (3.25, 0.2, 7, -10), (3.5, 0.4, 10 if bar % 2 else 7, -6)]
        return [(0, 3.7, 0, -8)] if bar < 15 else [(0, 1.5, 0, -12)]

    def dr(bar):
        h = [(b, "kick", 84 if b in (0, 2) else 76) for b in ((0, 2) if bar < 2 else (0, 1, 2, 3))]
        if bar in (4, 8):
            h = [x for x in h if x[0] != 3] + [(2.75, "kick", 54), (3.5, "kick", 62)]
        if bar == 12:
            h = [x for x in h if x[0] < 2]                         # 질문 앞: 두 박 비움
        if bar != 12:
            h += _shaker(bar < 3)
        if bar >= 5:
            h += [(b + 0.5, "hat", 46) for b in range(4) if not (bar == 12 and b > 1)]
        if bar >= 9:
            h += [(1, "clap", 60)] + ([(3, "clap", 64), (3.75, "rim", 40), (2.25, "rim", 34)] if bar < 12 else [])
        return h
    G = {0: ("C6", "Eb6", "G6", "C7"), 3: ("C6", "F6", "Ab6", "Eb7"), 4: ("C6", "F6", "Ab6", "Db7"), 5: ("C6", "Eb6", "G6", "C7"),
         7: ("C6", "F6", "Ab6", "Eb7"), 9: ("C6", "Eb6", "G6", "C7"), 10: ("Bb5", "F6", "C7", "Db7"), 11: ("C6", "F6", "Ab6", "Eb7"), 12: ("Bb5", "F6", "G6", "C7"),
         13: ("C6", "F6", "Eb7", "Ab6")}
    Q = ["C6", "Eb6", "F6", "G6"]
    lead = _rise(0, Q, 84) + _rise(3, Q, 70, beats=PAIR, last=1.2) + _rise(4, ["F6", "C6"], 64, beats=(1.0, 2.5)) + _theme(5, v=70) + _theme(9, v=78) \
        + _rise(13, Q, 78, last=1.4) + _rise(14, ["Eb6", "F6", "G6"], 70, beats=(1.0, 1.75, 2.5), last=5)
    return {"bpm": _tempo("o_buy", 13, AT["o_q"][1] - 0.5), "gain": 1.0, "prog": _phr(ch), "parts": {
        "lead": _part("vibes", lead, -9, "bell", 58),
        "sheen": _part("glock", [(b, _n(m) + 12, d, v - 26) for b, m, d, v in _rise(0, Q, 84) + _theme(9, v=78)], -22, "bell", 74),
        "win": _part("celesta", _windows({1: 1, 2: 1, 3: 2, 4: 3, 5: 3, 6: 4, 7: 5, 8: 6, 9: 7, 10: 8, 11: 9, 12: 10, 13: 2, 14: 1}, G, 11), -15, "glint", 78),
        "glass": _part("pad_bowed", _pads(pads, 16), -16, "pad"),
        "ep": _part("epiano", _stabs({k: v for k, v in pads.items() if 5 <= k < 13}, 13,
                                     lambda b: [(0.5, 0.3, 0), (1.75, 0.25, -8), (3.0, 0.4, -4)] if b % 2 else [(0.5, 0.3, 0), (2.25, 0.3, -6)]), -15, "keys", 48),
        "bass": _part("synth_bass", _bass(root, 16, bp), -8, "bass")},
        "studio": {"bars": 16, "loop": [13, 16], "lead": LEAD, "open": True, "hits": _hits(range(1, 13), dr), "kick_db": -9, "top_db": -11}}


# ================================================================= 구간 2: 1장 0:35~1:01 (송파는 솟고 도봉은 그대로)
def _gap() -> dict:
    ch = ["Bbm9", "Bbm9", "Eb13", "Eb13", "Eb13", "Bbm9", "Eb13", "Eb13", "Gbmaj9", "Db/F", "Bbm9", "Bbm9", "Bbm9", "Bbm9", "Eb13", "Eb13"]
    eb13, gb9 = (55, 60, 61, 65), (53, 56, 58, 61)
    pads = {0: BBM9, 2: eb13, 5: BBM9, 6: eb13, 8: gb9, 9: (53, 56, 61, 63), 10: BBM9, 12: BBM9, 14: eb13}
    root = {0: 34, 2: 39, 5: 34, 6: 39, 8: 30, 9: 41, 10: 34, 11: 34, 12: 34, 14: 39}

    def bp(bar):
        if bar == 11:
            return [(0, 0.5, 0, 0)]                                # '도봉에서는 900만 원' — 저음이 한 번 치고 비킴
        a = [(0, 0.3, 0, 4), (0.75, 0.16, 12, -10), (1.75, 0.2, 0, -4), (2.5, 0.35, 7, -4), (3.25, 0.16, 12, -14)]
        return a if bar % 2 == 0 else [(0, 0.3, 0, 4), (1.25, 0.16, 12, -10), (1.75, 0.3, 10, -8), (2.75, 0.2, 0, -4), (3.5, 0.3, -2 if bar % 4 == 1 else 7, -8)]

    def dr(bar):
        if bar == 11:
            return [(0, "kick", 84)]
        h = [(0, "kick", 90), (2.5, "kick", 80)] + ([(1.75, "kick", 52)] if bar % 2 else [])
        h += [(1, "rim", 66), (3, "rim", 70)] + ([(1, "clap", 46), (3, "clap", 50)] if bar >= 4 else [])
        h += [(b, "hat", 50 if b % 1 == 0.5 else 32) for b in (0.5, 0.75, 1.5, 1.75, 2.25, 2.5, 3.5, 3.75)]
        if bar >= 4:
            h += _shaker(True)
        if bar % 4 == 3:
            h += [(3.25, "rim", 40), (3.75, "rim", 52)] + ([(3.5, "ohat", 40)] if bar < 8 else [])
        if bar == 10:
            h = [x for x in h if x[0] < 3]
        return h
    Q = ["C6", "Eb6", "F6", "G6"]
    up = [(5 * 4 + 0.5 * i, m, 0.6, 60 + 4 * i) for i, m in enumerate(["Bb5", "C6", "Db6", "F6", "Ab6", "Bb6", "C7"])]      # 송파: 계단을 오름
    up += _rise(0, Q, 74) + _rise(2, Q, 70, beats=PAIR) + [(4 * 4 + b, m, 0.5, 66) for b, m in ((0.5, "F6"), (1.25, "G6"), (2.5, "C6"))]
    up += [(8 * 4 + 0.75 * i, m, 0.6, 62 + 3 * i) for i, m in enumerate(["Bb5", "Db6", "F6", "Bb5", "Eb6", "F6", "Db6", "F6", "Ab6", "Eb6", "Ab6", "Bb6", "F6", "Bb6", "C7", "Db7"]) if 0.75 * i < 11.9]
    up += _rise(12, Q, 66, beats=OFF) + _rise(14, Q, 62)
    low = [(1 * 4 + 1.5, "Bb4", 0.4, 60), (3 * 4 + 1.5, "Bb4", 0.4, 58)] + [(6 * 4 + b, "Bb4", 0.5, v) for b, v in ((2.5, 72), (3.5, 58))] + [(7 * 4 + b, "Bb4", 0.5, v) for b, v in ((0.5, 66), (2, 56))]
    low += [(11 * 4 + b, "Bb4", 1.2, v) for b, v in ((1.5, 74), (3, 58))]
    return {"bpm": _tempo("c1_split", 11, 59.25), "swing": 0.2, "gain": 0.95, "prog": _phr(ch), "parts": {                  # 11마디 = '붙은 셈입니다' 와 '도봉에서는' 사이
        "up": _part("kalimba", up, -9, "bell", 34),
        "stay": _part("marimba", low, -11, "keys", 98),
        "ep": _part("epiano", _stabs({k: v for k, v in pads.items() if k < 11}, 11,
                                     lambda b: [(0.5, 0.2, 0), (0.75, 0.2, -12), (2.25, 0.25, -4)] if b % 2 == 0 else [(0.5, 0.2, 0), (2.0, 0.25, -6), (3.25, 0.2, -12)]), -13, "keys", 76),
        "warm": _part("pad_warm", _pads(pads, 16, 54), -19, "pad"),
        "bass": _part("synth_bass", _bass(root, 16, bp), -8, "pluck")},
        "studio": {"bars": 16, "loop": [12, 16], "lead": LEAD, "hits": _hits(range(0, 12), dr) + _hits(range(12, 16), lambda b: dr(b - 8)), "kick_db": -9, "top_db": -13}}


# ================================================================= 구간 3: 2장 1:01~2:02 (서울 안에서, 두 채, 100가구에 94채, 열 사람)
def _inside() -> dict:
    X, V4 = ["Dbmaj9", "Cm7", "Bbm9", "Eb7sus4"], (DB9, CM7, BBM9, EB9S)
    ch = X + X[:3] + ["Fm9", "Cm7", "Dbmaj9", "Bbm9", "Eb7sus4"] + X + ["Bbm9/Eb"] * 5 + ["Dbmaj9", "Cm7", "Bbm9", "Gbmaj7", "Gbmaj7", "Gbmaj7"]
    vo = [*V4, *V4[:3], FM9, CM7, DB9, BBM9, EB9S, *V4, EB9S, BBM9, EB9S, BBM9, EB9S, DB9, CM7, BBM9, GB7, GB7, GB7]
    ro = [37, 36, 34, 39, 37, 36, 34, 41, 36, 37, 34, 39, 37, 36, 34, 39, 39, 39, 39, 39, 39, 37, 36, 34, 30, 30, 30]
    pads, root = dict(enumerate(vo)), dict(enumerate(ro))

    def bp(bar):
        if 16 <= bar < 21:                                         # 한 음에 몰림: 저음도 한 음, 마디마다 잘게
            n = (2, 4, 4, 8, 8)[bar - 16]
            return [(4 / n * k, 4 / n * 0.6, 0, -12 + 2 * (bar - 16)) for k in range(n)]
        if bar >= 21:
            return [(0, 2.8, 0, -4)]
        if bar == 0:
            return [(0, 1.6, 0, 0), (2.5, 1.0, 0, -8)]
        a = [(0, 1.1, 0, 2), (1.5, 0.35, 0, -10), (2.25, 0.2, 7, -14), (2.75, 0.9, 0, -2)] + ([(3.75, 0.2, 12, -14)] if bar % 2 else [])
        if bar == 11:                                              # '실제로 서울은' 앞 두 박을 비움
            a = [x for x in a if x[0] < 1.5]
        if bar == 15:                                              # '94채도' 가 나오는 동안 비웠다가 돌아옴
            a = [x for x in a if x[0] >= 2.5]
        return a

    def dr(bar):
        if bar >= 21:                                              # 꼬박꼬박: 킥 없이 똑딱
            return [(b, "rim", 50 if b % 2 == 0 else 38) for b in (0, 1, 2, 3)] + [(b + 0.5, "shaker", 34) for b in range(4)] if bar < 25 else [(0, "rim", 44), (2, "rim", 34)]
        h = [(b, "kick", 86) for b in range(4)] if bar >= 1 else [(2, "kick", 70), (3, "kick", 76)]
        if bar < 4:                                                # 2장 첫머리는 낮게 시작
            h = [x for x in h if x[0] in (0, 2)] if bar else h
        if 7 <= bar < 9:
            h = [(0, "kick", 82), (2, "kick", 74)]                 # 한 사람이 나감: 반으로 줄었다가
        if bar >= 1:
            h += [(b + 0.5, "ohat", 34 if bar < 12 else 46) for b in range(4)]
        if bar >= 4:
            h += _shaker(bar < 9)
        if bar >= 4 and not 7 <= bar < 9:
            h += [(1, "clap", 50 if bar < 12 else 58), (3, "clap", 54 if bar < 12 else 62)]
        if bar == 6:
            h += [(3.25, "rim", 46), (3.5, "rim", 38), (3.75, "rim", 54)]
        if bar == 11:
            h = [x for x in h if x[0] < 1.6] + [(3.5, "rim", 48), (3.75, "rim", 58)]
        if bar == 15:
            h = [(0, "clap", 40)] + [x for x in h if x[0] >= 2 and x[1] != "clap"] + [(3, "clap", 60), (3.25, "rim", 46), (3.75, "rim", 54)]
        if 16 <= bar < 21:
            h = [x for x in _soft(h, 0.9) if x[1] != "ohat"] + ([(b * 0.5, "rim", 30 + b * 3) for b in range(8)] if bar >= 18 else [])
        if bar == 20:
            h = [x for x in h if x[0] < 3]
        return h
    Q = ["C6", "Eb6", "F6", "G6"]
    lead = _rise(1, [m - 12 for m in (84, 87, 89, 91)], 68, beats=SLOW, last=2.5) + _rise(4, ["C6", "Eb6", "F6", "Bb6"], 66, beats=PAIR) + _theme(7, v=74) + _rise(13, Q, 72, beats=OFF)
    canon = [(b + 2, m - 12 if _n(m) >= 84 else m, d, v - 8) for b, m, d, v in _theme(7, v=74)]
    folk = ["F6", "Db6", "Ab6", "Bb5", "C7", "Eb6", "Bb6", "C6", "Db7", "F6"]     # 집은 하나, 사려는 사람이 한 마디에 하나씩 늘어 끝에 열
    crowd = []
    for i, (bar, k) in enumerate(((16, 1), (17, 2), (18, 3), (19, 5))):
        crowd += [(bar * 4 + (0, 2, 1, 3, 2.5)[j] + (0.5 if i else 0), folk[j], 0.5, 58 - 3 * j) for j in range(k)]
    crowd += [(20 * 4 + 0.25 * j, folk[j], 0.24, 54 + 3 * j) for j in range(10)]
    G = {4: ("C6", "F6", "Ab6", "Eb7"), 7: ("C6", "Eb6", "G6", "C7"), 9: ("C6", "F6", "Ab6", "Eb7"), 12: ("C6", "F6", "Eb7", "Ab6")}
    count = [(bar * 4 + b, m, 0.5, 60 - (bar - 21) * 4) for bar in range(21, 25) for b, m in ((0, "Eb6"), (1, "Eb6"), (2, "Eb6"), (3, "F6"))]
    organ = {12: DB9, 13: CM7, 14: BBM9, 15: EB9S, 16: EB9S, 17: BBM9, 18: EB9S, 19: BBM9, 20: EB9S}
    return {"bpm": _tempo("c2_buyer", 12, AT["c3_94"][0]), "gain": 0.95, "prog": _phr(ch), "parts": {
        "lead": _part("epiano", lead, -10, "bell", 52),
        "echo": _part("vibes", canon + count, -12, "bell", 84),
        "crowd": _part("glock", crowd, -20.5, "bell", 64),
        "win": _part("celesta", _windows({5: 1, 6: 2, 9: 2, 10: 3, 11: 4, 12: 7, 13: 8, 14: 9, 15: 6}, G, 23), -16, "glint", 40),
        "warm": _part("pad_warm", _pads(pads, 27, 58), -14, "pad"),
        "ep": _part("epiano", _stabs({k: v for k, v in pads.items() if 3 <= k < 12}, 12, lambda b: [(0.75, 0.5, 0), (2.5, 0.3, -6)] if b % 2 == 0 else [(0.75, 0.5, 0), (1.5, 0.3, -8), (3.25, 0.4, -4)]),
                    -14, "keys", 74),
        "organ": _part("organ", _stabs(organ, 21, lambda b: [(0.5, 0.22, 0), (1.5, 0.22, -6), (2.25, 0.16, -10), (2.75, 0.3, 2)] if b != 15 else [(2.75, 0.3, 2), (3.5, 0.22, 0)], 66), -14, "keys", 88),   # 1:29 새로 들어오는 소리
        "bass": _part("synth_bass", _bass(root, 27, bp), -8, "bass")},
        "studio": {"bars": 27, "loop": [21, 25], "lead": LEAD, "hits": _hits(range(0, 27), dr), "kick_db": -9, "top_db": -12.5}}


# ================================================================= 구간 4: 3장 2:02~3:04 (15에서 6을 빼면 9)
def _ninety() -> dict:
    csm9, a9, fs13, b69 = (56, 59, 63, 64), (56, 59, 61, 64), (58, 61, 64, 63), (56, 59, 61, 66)
    fsm9, gsm7 = (52, 56, 57, 61), (54, 56, 59, 63)
    ch = ["C#m9", "C#m9", "C#m9", "C#m9", "F#13", "F#13", "C#m9", "Amaj9", "F#13", "Amaj9", "B6", "C#m9", "Amaj9", "B6", "G#7sus4",
          "F#m9", "G#m7", "Amaj9", "F#m9", "G#m7", "Amaj9", "C#m", "A", "G#7", "C#m/G#"]
    vo = {0: csm9, 1: csm9, 4: fs13, 6: csm9, 7: a9, 8: fs13, 9: a9, 10: b69, 11: csm9, 12: a9, 13: b69, 14: (54, 56, 59, 61), 15: fsm9, 16: gsm7, 17: a9, 18: fsm9, 19: gsm7, 20: a9}
    root = {2: 37, 4: 42, 6: 37, 7: 33, 8: 42, 9: 33, 10: 35, 11: 37, 12: 33, 13: 35, 14: 32, 15: 42, 16: 44, 17: 45, 18: 42, 19: 44, 20: 45, 21: 37, 22: 33, 23: 32, 24: 32}

    def bp(bar):
        if bar < 9:
            return [(0, 1.6, 0, 0), (2.75, 1.0, 0, -8)] if bar % 2 == 0 else [(0, 1.2, 0, -2), (1.75, 0.3, 12, -14), (2.75, 0.4, 7, -8), (3.5, 0.4, 10, -12)]
        if bar < 15:
            return [(0, 0.9, 0, 0), (1.25, 0.3, 7, -12), (1.75, 0.6, 12, -8), (2.75, 0.5, 0, -4), (3.5, 0.4, 2, -10)]
        if bar < 21:
            return [(0, 0.6, 0, 2), (0.75, 0.3, 0, -10), (1.5, 0.4, 12, -8), (2.25, 0.3, 0, -8), (2.75, 0.6, 7, -4), (3.5, 0.4, 12, -10)]
        return [(0, 3.7 if bar < 24 else 1.2, 0, -14 - 5 * (bar - 21))]

    def dr(bar):
        if bar >= 21:
            return []
        h = [(0, "kick", 90), (2.75, "kick", 74)] + ([(1.75, "kick", 56)] if bar % 2 else [])
        h += [(2, "clap", 56), (2, "rim", 50)]
        h += [(b * 0.5, "hat", 42 if b % 2 else 30) for b in range(8)]
        if bar >= 9:
            h += _shaker(bar < 15)
        if bar >= 15:
            h += [(1, "rim", 36), (3.25, "rim", 40)] + [(b + 0.5, "ohat", 38) for b in (1, 3)]
        if bar in (8, 14):
            h = [x for x in h if x[0] < 3] + [(3, "rim", 44), (3.5, "rim", 56)]
        if bar == 20:
            h = [x for x in h if x[0] < 2.5]
        return h
    calc, cell = [], ("G#6", "D#6", "E6")                          # 셈: 한 마디 15번 → 9번 / 10번 → 5번
    for bar in range(2, 21):
        k = 15 if bar < 5 else 9 if bar < 9 else 10 if bar < 12 else 5 if bar < 15 else (6, 7, 8, 9, 10, 9)[bar - 15]
        slots = [round(i * 16 / k) for i in range(k)] if bar >= 9 else list(range(k))   # 앞: 왼쪽부터 채우고 6칸이 빔 / 뒤: 고르게
        calc += [(bar * 4 + s * 0.25, cell[s % 3], 0.2, 58 + (12 if s % 3 == 0 else 0)) for s in slots]
    L = ["G#5", "B5", "C#6", "D#6"]
    lead = [(0, "G#6", 5, 62)] + _rise(6, L, 70, beats=SLOW, last=2.5) + _rise(9, L, 74) + _rise(11, ["G#5", "B5", "C#6", "F#6"], 74, beats=OFF) \
        + _rise(15, ["C#6", "E6", "F#6", "G#6"], 76) + _rise(17, ["C#6", "E6", "F#6", "B6"], 78, beats=PAIR) + _rise(19, ["B6", "G#6", "F#6", "D#6"], 74, beats=OFF)
    fall = ["C#7", "C7", "B6", "Bb6", "A6", "G#6", "G6", "F#6", "F6", "E6", "D#6", "D6", "C#6"]                                     # 한 박에 하나씩 반음 내려감 (송파도 강남도 … 하나도)
    fall = [(21 * 4 + 1 + i, m, 0.7, 72 - 2 * i) for i, m in enumerate(fall)]
    return {"bpm": _tempo("c6_cap", 9, AT["c6_move"][0]), "swing": 0.06, "gain": 0.92, "prog": _phr(ch), "parts": {
        "calc": _part("celesta", calc, -15.5, "glint", 82),
        "lead": _part("vibes", lead, -9, "bell", 50),
        "fall": _part("celesta", fall, -8.5, "glint", 60),
        "deep": _part("kalimba", [(b, _n(m) - 24, d, v) for b, m, d, v in fall[::2]], -10, "keys", 70),
        "glass": _part("pad_bowed", _pads(vo, 21, 56), -15, "pad"),
        "tick": _part("kalimba", [(bar * 4 + b, m, 0.3, 58) for bar in range(9, 21) for b, m in ((0.75, "C#5"), (2.25, "G#4"))], -18, "keys", 100),
        "bass": _part("synth_bass", _bass(root, 25, bp), -8, "glide")},
        "studio": {"bars": 25, "lead": LEAD, "glide": 0.07, "cut": 0.3, "hits": _hits(range(2, 21), dr), "kick_db": -9, "top_db": -11}}


# ================================================================= 구간 5: 4장 3:04~4:05 (정적 → 쿵 → 심장 박동 + 내려앉는 저음과 첼로)
def _heart() -> dict:
    ch = ["Fm", "Fm", "Fm/Eb", "Dbmaj7", "Cm7", "Cm7", "Bbm7", "F/A", "Gm7b5", "Gbmaj7", "Gbmaj7", "Gbmaj7", "Fm"]
    line = [(0, 41, 4, 104), (4, 41, 4, 92), (8, 39, 3, 90), (11, 38, 1, 86), (12, 37, 4, 90), (16, 36, 4, 88), (20, 36, 4, 88), (24, 34, 4, 86), (28, 33, 4, 86),
            (32, 31, 2.1, 84), (36, 30, 4, 86), (40, 30, 4, 86), (44, 30, 4, 86), (48, 29, 2.4, 98)]
    cello = [(b, m + 12, d, v - 22) for b, m, d, v in line if b > 0]                                                   # 저음 줄을 한 옥타브 위에서 (폰에서 들리는 높이)

    def dr(bar):
        at = (0, 2) if bar < 3 else (0, 1, 2, 3) if bar < 6 else (0, 2) if bar < 8 else (0,) if bar == 8 else (0, 2) if bar < 12 else (0,)
        v = 88 if bar < 3 else 92 if bar < 6 else 84 if bar < 8 else 72
        return [x for b in at for x in ((b, "lub", v), (b + 0.3, "dub", v - 26))]
    off = [(4, "G5", 3.5, 70), (8, "F5", 3.5, 66), (12, "Eb5", 3.5, 66), (16, "C5", 3.5, 62), (20, "Bb4", 3.5, 58)]   # 주제가 거꾸로: 불이 하나씩 꺼짐
    back = [(36, "C5", 3.6, 60), (40, "Eb5", 3.6, 64), (46, "F5", 4, 68)]                                            # 세 창까지만 다시 켜짐 (솔은 오지 않음)
    air = [(12, "C6", 7.8, 50), (12, "Db6", 7.8, 40), (20, "C6", 11, 46), (36, "F6", 7.8, 44), (44, "F6", 7, 40)]
    lead = round(AT["c4_jan"][1] - 0.28 - AT["c4_jan"][0] - STOP, 3)                                                  # 쿵 = 첫 낱말 0.28초 앞
    return {"bpm": _tempo("c4_jan", 3, AT["c4_bill"][0], lead + STOP), "gain": 0.8, "prog": _phr(ch), "parts": {        # 3마디 = c4_bill, 12마디(가장 낮은 파) = '8년 2개월'
        "low": _part("synth_bass2", line, -5, "low"),
        "cello": _part("cello", cello, -6, "bow", 60),
        "vib": _part("vibes", off + back, -5.5, "bell", 60),
        "air": _part("pad_halo", air, -26, "air", 64)},
        "studio": {"bars": 13, "loop": [9, 12], "lead": lead, "glide": 0.5, "boom": [[0, 100]], "body": 0.5, "skin": 1.0, "hits": _hits(range(0, 13), dr), "kick_db": -7, "top_db": -14}}


# ================================================================= 구간 6: 5장 4:05~5:39 (뒤집힘 — 내리는 줄과 오르는 줄)
def _flip() -> dict:
    gm9, eb9, cm9, dm7, f13, bb9 = (53, 57, 58, 62), (55, 58, 62, 65), (55, 58, 62, 63), (53, 57, 60, 62), (55, 57, 62, 63), (57, 58, 60, 62)
    d7s, am5, d7b = (55, 57, 60, 62), (55, 57, 60, 63), (54, 57, 60, 63)
    A = [("Gm9", gm9, 43), ("Gm9/F", gm9, 41), ("Ebmaj9", eb9, 39), ("Cm9", cm9, 36)]
    B = [("Cm9", cm9, 36), ("Dm7", dm7, 38), ("Ebmaj9", eb9, 39), ("F13", f13, 41)]
    row = [A[0], A[0], *A, *A, ("Ebmaj9", eb9, 39), ("D7sus4", d7s, 38), *B, *B, A[0], ("Bbmaj9/D", bb9, 38), A[2], A[3], A[0], ("Dm7", dm7, 38), A[2],
           *[("Cm9", cm9, 36)] * 6, *[("Am7b5", am5, 33)] * 2, *[("D7b9", d7b, 38)] * 3, *A[:3], ("D7sus4", d7s, 38), ("Cm9", cm9, 36), ("Bbmaj9/D", bb9, 38), ("Cm9", cm9, 36)]
    assert len(row) == 45, len(row)
    REST = 36                                                      # “지금은 집을 팔 수도, 살 수도 없다” 한 마디 = 쉼표
    pads = {i: r[1] for i, r in enumerate(row) if i and (i < 2 or row[i - 1][0] != r[0])}
    pads.update({REST: None, REST + 1.5: gm9})
    root = {i: r[2] for i, r in enumerate(row)}
    root.update({37: 43, 38: 43, 39: 41, 40: 39, 41: 38, 42: 36, 43: 34, 44: 31})                                   # 마지막: 저음이 계단으로 내려감 (넉 달 내내)

    def bp(bar):
        if bar < 2 or bar == REST:
            return []
        if bar < 4:
            return [(0.5, 0.4, 0, -4), (1.5, 0.4, 0, -4), (2.5, 0.4, 0, -4), (3.5, 0.4, 0, -4)]
        if bar == 11:                                              # '실제로 보도를 보면' 앞 두 박을 비움
            return [(0, 0.3, 0, -8), (0.5, 0.35, 0, 2), (1.5, 0.3, 12, -6)]
        if 27 <= bar < 36:                                         # 옥수동: 두 음을 옮기려다 제자리로
            return [(0, 0.5, 0, -4), (1.5, 0.35, 2, -14), (2, 0.9, 0, -10)] if bar < 34 else [(0, 1.6, 0, -10)] if bar == 34 else [(0, 2.6, 0, -12)]
        if bar == REST + 1:
            return [(2, 0.4, 0, 0), (2.5, 0.3, 0, -4), (3.5, 0.35, 12, -6)]
        if bar >= 42:
            return [(0, 3.4, 0, -8 - 2 * (bar - 42))]
        if bar >= 38:
            return [(0, 0.5, 0, 0), (1.5, 0.4, 0, -6), (2.5, 0.4, 0, -4), (3.5, 0.3, 0, -8)]
        if 20 <= bar < 27:                                         # 15억 원 아래로 몰림: 윗음(+12) 없이 근음만 촘촘히
            return [(b, 0.22, 0, -2 if b % 1 == 0.5 else -14) for b in (0, 0.5, 0.75, 1.5, 1.75, 2.5, 2.75, 3.5, 3.75)]
        if 16 <= bar < 20:                                         # 노원구가 가장 높다: 저음이 두 배로 촘촘해짐
            return [(0, 0.2, 0, -6), (0.5, 0.3, 0, 2), (0.75, 0.18, 12, -10), (1.5, 0.3, 0, -2), (1.75, 0.18, 12, -10), (2.5, 0.3, 0, 0), (2.75, 0.18, 7, -8), (3.25, 0.18, 12, -10), (3.5, 0.3, 10, -4)]
        return [(0, 0.3, 0, -8), (0.5, 0.35, 0, 2), (1.5, 0.35, 12, -6), (2.5, 0.35, 0, 0), (3.25, 0.2, 7, -12), (3.5, 0.35, 12 if bar % 2 else 10, -6)]

    def dr(bar):
        if bar < 2 or bar >= 43 or bar == REST:
            return []
        if 27 < bar < REST:                                        # 묶임: 킥 없이 노크만
            return ([(1, "rim", 48), (2.75, "rim", 40)] + ([(b * 0.5, "hat", 42 if b % 2 else 32) for b in range(8)] if bar < 32 else [])) if bar < 35 else []
        h = [(b, "kick", 92 if b % 2 == 0 else 84) for b in range(4)]
        if bar >= 4:
            h += [(b + 0.5, "ohat", 38 if bar < 12 else 48) for b in range(4)] + _shaker(bar < 8)
        if bar >= 6:
            h += [(1, "clap", 54 if bar < 12 else 64), (3, "clap", 56 if bar < 12 else 66)]
        if 12 <= bar < 27:
            h += [(0.75, "conga", 44), (1.75, "congalo", 50), (2.5, "conga", 40), (3.25, "conga", 48), (3.75, "congalo", 42)]
        if bar == 11:
            h = [x for x in h if x[0] < 1.6] + [(3.25, "rim", 44), (3.5, "rim", 50), (3.75, "rim", 60)]
        if bar in (5, 19, 41):
            h = [x for x in h if x[0] < 3 or x[1] == "shaker"] + [(3, "clap", 44), (3.5, "clap", 54), (3.75, "rim", 56)]
        if bar in (20, 21):                                        # 한도가 줄어든다는 말: 킥이 빠졌다가 22마디에 돌아옴
            h = [x for x in h if x[1] not in ("kick", "ohat")]
        if 20 <= bar < 28:                                         # 대출 한도 숫자가 나오는 대목: 하이햇·셰이커를 2.5dB 작게
            h = _soft(h, 0.86)
        if bar == 27:                                              # '하지만' 앞에서 드럼이 빠짐
            h = [x for x in h if x[0] < 1.6]
        if bar == REST + 1:                                        # '했습니다' 뒤에 돌아옴
            h = [(1.5, "rim", 46), (1.75, "rim", 56)] + [x for x in h if x[0] >= 2]
        if bar == 42:
            h = [(0, "kick", 80)]
        return h
    U, D = ["D6", "F6", "G6", "A6"], ["D6", "Bb5", "A5", "G5"]     # 오르는 줄(노원) / 뒤집어 내리는 줄(강남)
    up = _rise(4, U, 76, beats=LATE, last=1.5) + _rise(10, ["D6", "F6", "G6", "C7"], 74, beats=OFF) + _rise(12, ["Eb6", "G6", "A6", "Bb6"], 80) + _rise(14, ["D6", "F6", "A6", "C7"], 78, beats=PAIR) \
        + _rise(16, ["Eb6", "G6", "A6", "Bb6"], 80, beats=SLOW, last=2.2) + _rise(18, ["D6", "F6", "A6", "D7"], 82, beats=OFF)
    under = _rise(7, [m - 12 for m in (86, 89, 91, 93)], 70, beats=SLOW, last=2.2) + _rise(22, [m - 12 for m in (86, 89, 91, 93)], 66, beats=SLOW, last=2.2)       # 한 옥타브 아래 마림바
    dn = _rise(2, D, 76, beats=SLOW, last=2.4) + _rise(9, D, 66, beats=OFF) + _rise(13, ["D6", "C6", "A5", "F5"], 64, beats=OFF) + _rise(17, ["D6", "C6", "A5", "F5"], 64, beats=LATE) \
        + [(34 * 4 + b, m, 0.45, v) for b, m, v in ((0, "Eb6", 66), (0.5, "D6", 60), (2, "D6", 64), (2.5, "C6", 56))] \
        + _rise(38, D, 76, beats=(0, 2, 4, 6), last=1.8, step=-2) + _rise(41, ["D6", "C6", "A5", "G5"], 70, beats=LATE) \
        + [(42 * 4, "Eb6", 1.8, 70), (42 * 4 + 2, "D6", 1.8, 64), (43 * 4, "C6", 1.8, 60), (43 * 4 + 2, "Bb5", 1.8, 54), (44 * 4, "G5", 3, 50)]                # 34마디 = 값을 두 번 낮춤, 38마디 = 넉 달 내내
    stuck = [(bar * 4 + b, m, 0.5, v) for bar in range(28, 34) for b, m, v in ((0.5, "D6", 62), (1.25, "Eb6", 58), (2.0, "D6", 50))] + [(35 * 4 + 0.5, "D6", 2.5, 54)]   # 옮기려다 되돌아옴
    G = {6: ("D6", "F6", "A6", "Bb6"), 8: ("D6", "G6", "Bb6", "F6"), 12: ("Eb6", "G6", "Bb6", "D7"), 16: ("Eb6", "G6", "Bb6", "D7"), 38: ("D6", "F6", "A6", "Bb6")}
    ceil = []                                                      # 15억 원 천장: 같은 높은 음 아래 촘촘히 모임
    for bar in range(20, 27):
        ceil += [(bar * 4 + s * 0.25, ("Bb5", "D6", "F6", "A6", "A6", "A6")[min(5, (s * 7 + bar) % 6)], 0.2, 50 + (10 if s % 4 == 2 else 0)) for s in range(16) if (s * 5) % 16 < 4 + (bar - 20) * 1.2]
    win = _windows({6: 2, 7: 2, 8: 3, 9: 4, 10: 4, 11: 3, 12: 6, 13: 7, 14: 8, 15: 8, 16: 9, 17: 10, 18: 11, 19: 6, 38: 6, 39: 5, 40: 4, 41: 3, 42: 1}, G, 37)
    harp = []                                                      # 4:30 새로 들어오는 하프: 근음·5도·옥타브를 16분으로 (볼커 편 펑크의 뮤트 기타·클라비넷과 겹치지 않게 고름)
    for bar in range(12, 27):
        r = root[bar] + 12
        harp += [(bar * 4 + b, r + k, 0.2, v) for b, k, v in ((0, 0, 82), (0.75, 12, 66), (1.0, 7, 74), (1.75, 19, 68), (2.25, 12, 62), (2.5, 7, 76), (3.0, 19 if bar % 2 else 12, 72), (3.5, 12, 64))]
    return {"bpm": _tempo("c5_gangnam", 12, AT["c5_first"][1]), "gain": 1.0, "prog": _phr([r[0] for r in row]), "parts": {
        "up": _part("vibes", [(0.0, "D6", 5, 60)] + up, -10.5, "bell", 46),
        "stuck": _part("vibes", stuck, -13, "bell", 58),
        "down": _part("epiano", dn, -11, "bell", 82),
        "under": _part("marimba", under, -14, "keys", 100),
        "sheen": _part("glock", [(b, _n(m) + 12, d, v - 22) for b, m, d, v in up if 64 <= b < 80], -20, "bell", 70),
        "win": _part("celesta", win, -18, "glint", 88),
        "ceil": _part("celesta", ceil, -20.5, "glint", 88),
        "glass": _part("pad_bowed", [(0, m, 4 - 0.03, 34) for m in gm9] + _pads(pads, 45, 56), -17, "pad"),
        "ep": _part("epiano", _stabs({i: r[1] for i, r in enumerate(row) if 4 <= i < 27 or 38 <= i < 42}, 42,
                                     lambda b: [] if 27 <= b < 38 else [(0.75, 0.2, 0), (1.5, 0.2, -8), (2.75, 0.25, -2)] if b % 2 == 0 else [(0.75, 0.2, 0), (2.25, 0.2, -8), (3.0, 0.2, -4), (3.75, 0.2, -10)]),
                    -13, "keys", 40),
        "harp": _part("harp", harp, -13, "keys", 96),
        "bass": _part("synth_bass", _bass(root, 45, bp), -8, "pluck")},
        "studio": {"bars": 45, "lead": LEAD, "hits": _hits(range(0, 45), dr), "kick_db": -8, "top_db": -13.5}}


# ================================================================= 구간 7: 끝 5:39~6:44 (말이 끝난 뒤 마지막 창이 켜짐)
def _home() -> dict:
    ch = ["Dbmaj9", "Dbmaj9", "Dbmaj9", "Eb7sus4", "Cm7", "Fm9", "Dbmaj9", "Eb7sus4", "Dbmaj9", "Eb7sus4", "Cm7", "Fm9", "Bbm9", "Cm7", "Dbmaj9", "Eb7sus4",
          "Dbmaj9", "Eb7sus4", "Cm7", "Fm9", "Bbm9", "Dbmaj9", "Eb7sus4", "Dbmaj9", "Dbmaj9", "Eb7sus4", "Abadd9", "Abadd9", "Abadd9", "Abadd9"]
    V = {"Dbmaj9": DB9, "Eb7sus4": EB9S, "Cm7": CM7, "Fm9": FM9, "Bbm9": BBM9, "Abadd9": (51, 56, 58, 60)}
    R = {"Dbmaj9": 37, "Eb7sus4": 39, "Cm7": 36, "Fm9": 41, "Bbm9": 34, "Abadd9": 32}
    pads = {i: V[c] for i, c in enumerate(ch) if i == 0 or ch[i - 1] != c}
    root = {i: R[c] for i, c in enumerate(ch)}

    def bp(bar):
        if bar < 2 or bar > 26:
            return []
        if bar < 7:
            return [(0, 1.5, 0, -4), (2.5, 1.2, 0, -10)]
        if bar < 23:
            return [(0, 0.9, 0, 0), (1.25, 0.25, 12, -14), (1.75, 0.5, 0, -8), (2.75, 0.8, 7 if bar % 2 else 0, -6)] + ([(3.75, 0.2, 12, -12)] if bar >= 16 else [])
        return [(0, 3.8, 0, -8)] if bar < 26 else [(0, 10.0, 0, 6)]

    def dr(bar):
        if bar < 2 or bar >= 23:
            return []
        h = [(b, "kick", 80 if b % 2 == 0 else 70) for b in ((0, 2) if bar < 7 else range(4))]
        h += _shaker(bar < 7)
        if bar >= 7:
            h += [(b + 0.5, "hat", 42) for b in range(4)] + [(3, "rim", 46)]
        if bar >= 12:
            h += [(1, "rim", 42), (2.25, "rim", 30)]
        if bar >= 16:
            h += [(1, "clap", 54), (3, "clap", 56)] + [(b + 0.5, "ohat", 32) for b in (1, 3)]
        if bar in (6, 15):
            h = [x for x in h if x[0] < 3] + [(3.25, "rim", 40), (3.5, "rim", 48), (3.75, "rim", 40)]
        if bar == 22:
            h = [x for x in h if x[0] < 2]
        return h
    G = {8: ("C6", "F6", "Eb7", "Ab6"), 9: ("Bb5", "F6", "Db7", "Ab6"), 10: ("Bb5", "Eb6", "G6", "C7"), 12: ("C6", "F6", "Ab6", "Db7"), 14: ("C6", "F6", "Eb7", "Ab6"),
         16: ("C6", "F6", "Eb7", "Ab6"), 18: ("Bb5", "Eb6", "G6", "C7"), 20: ("C6", "F6", "Ab6", "Db7"), 22: ("Bb5", "F6", "Db7", "Ab6")}
    win = _windows({8: 2, 9: 3, 10: 3, 11: 4, 12: 5, 13: 5, 14: 6, 15: 6, 16: 7, 17: 8, 18: 9, 19: 10, 20: 11, 21: 12, 22: 13}, G, 11, 54)
    Q = ["C6", "Eb6", "F6", "G6"]
    end = [(25 * 4 + b, m, d, v) for b, m, d, v in ((2, "C6", 0.45, 72), (2.5, "Eb6", 0.45, 76), (3, "F6", 0.45, 78), (3.5, "G6", 0.5, 84),          # 반 박씩 올라가 26마디 머리에 닿음 (말 끝 0.9초 뒤)
                                                    (4, "Ab6", 9, 94), (4, "Ab5", 9, 72), (4.5, "C7", 8, 58), (5, "Eb7", 8, 50))]
    lead = [(0, "Eb6", 5, 60)] + _rise(4, Q, 68) + _rise(8, [m - 12 for m in (84, 87, 89, 91)], 62, beats=SLOW, last=2.2) + _rise(12, ["C6", "Eb6", "F6", "Bb6"], 66, beats=OFF) + _theme(16, v=76) \
        + _rise(20, ["C6", "Eb6", "F6", "Bb6"], 78, beats=PAIR) + _rise(23, Q, 70, last=5) + end                                                 # 23마디 = 첫 장면의 물음이 그대로
    return {"bpm": _tempo("e_right", 26, AT["e_ask"][2] + 0.9), "gain": 0.95, "prog": _phr(ch), "parts": {
        "lead": _part("vibes", lead, -8, "bell", 58),
        "sheen": _part("glock", [(b, _n(m) + 12, d, v - 24) for b, m, d, v in _theme(16, v=76)] + [(104, "Ab7", 3, 44)], -21, "bell", 74),
        "win": _part("celesta", win, -15, "glint", 84),
        "glass": _part("pad_bowed", _pads(pads, 30), -15, "pad"),
        "ep": _part("epiano", _stabs({i: V[c] for i, c in enumerate(ch) if 7 <= i < 23}, 23, lambda b: [(0.5, 0.4, 0), (2.25, 0.4, -6)] if b % 2 == 0 else [(0.5, 0.4, 0), (1.75, 0.3, -8), (3.0, 0.5, -6)])
                    + [(26 * 4, m, 9, 58) for m in (56, 60, 63, 70)], -14, "keys", 46),
        "bass": _part("synth_bass", _bass(root, 30, bp), -8, "bass")},
        "studio": {"bars": 30, "lead": LEAD, "hits": _hits(range(0, 30), dr), "kick_db": -10, "top_db": -12}}


SCORE = {
    "alias": {"setup": "lights", "hook": "gap", "build1": "inside", "urgent": "ninety", "tension": "heart", "drop": "flip", "grand": "home"},   # tension = 'stop' 뒤에 엔진이 자동으로 거는 이름 → heart
    "default": "lights",
    "fx": "cc0",
    "sections": {"lights": _lights(), "gap": _gap(), "inside": _inside(), "ninety": _ninety(), "heart": _heart(), "flip": _flip(), "home": _home()},
}

# ---------------------------------------------------------------- 비트 → 음악 구간. 바뀌는 비트만 적음 (비트마다 다 적으면 엔진이 그때마다 1마디부터 다시 연주함)
MUS = {
    "o_buy": "lights",
    "c1_split": "gap",
    "c2_buyer": "inside",
    "c6_cap": "ninety",
    "c4_jan": "stop",               # 엔진: 정적 0.45초 → 'tension'(= heart). heart 악보 앞 3초가 비어 있어 합 3.5초 정적 뒤 쿵, 0.28초 뒤 '맨 처음에 본'
    "c5_gangnam": "flip",
    "e_right": "home",
}
WHERE = {                           # 비트 30개가 어느 구간 안에 있나 (보는 표 — 엔진에는 MUS 를 넣음)
    **dict.fromkeys(["o_buy", "o_say", "o_2025", "o_q"], "lights"),
    **dict.fromkeys(["c1_split", "c1_gu", "c1_ten"], "gap"),
    **dict.fromkeys(["c2_buyer", "c3_hh", "c3_94", "c2_one", "c2_pay"], "inside"),
    **dict.fromkeys(["c6_cap", "c6_move", "c6_cash", "c3_but"], "ninety"),
    **dict.fromkeys(["c4_jan", "c4_bill", "c4_why", "c4_8y"], "heart"),
    **dict.fromkeys(["c5_gangnam", "c5_rent", "c5_first", "c5_loan", "c5_oksu", "c5_tax"], "flip"),
    **dict.fromkeys(["e_right", "e_gu", "e_mean", "e_ask"], "home"),
}

# ---------------------------------------------------------------- 비트 음량 (dB). 음악·효과음·장소 소리에 함께 걸림
# 숨 쉬는 비트(c6_cap·c5_gangnam·e_right)는 여기서 내리지 않음 — 내리면 장소 소리도 같이 작아짐. 대신 악보 첫 2마디가 거의 비어 있음.
# 2026-12-24 섞어서 잰 뒤 샷표 값에서 바꾼 곳: 말이 원래 작게 녹음돼 음악이 12dB 안으로 붙던 곳을 낮춤(o_2025 +1→0 · c2_one +1→0 · c6_cash +0.5→0 · c5_first +0.5→−1 · c5_tax 0→−0.5 · e_mean +0.5→0),
#   물러날 곳을 더 물림(c2_pay −2.5→−3.5 · c4_why −2→−4 · c5_oksu −1→−2), 마지막 화음을 넓힘(e_ask +1→+2.5, 말 밑 여유 15dB).
# 음량 폭(LRA)은 이 표로 넓어지지 않음: 음악이 말보다 16dB 작아 전체 크기는 목소리가 정함(목소리만 5.1 · 다 섞어 5.0). 숫자를 채우려고 여기서 음악을 출렁이게 하지 말 것.
LVL = {
    "o_buy": 0.0, "o_say": -1.5, "o_2025": 0.0, "o_q": -2.0,
    "c1_split": -0.5, "c1_gu": 1.0, "c1_ten": 0.0,
    "c2_buyer": -3.0, "c3_hh": -2.0, "c3_94": 1.0, "c2_one": 0.0, "c2_pay": -3.5,
    "c6_cap": -0.5, "c6_move": -1.0, "c6_cash": 0.0, "c3_but": -9.0,           # 정점 앞이 가장 조용
    "c4_jan": 3.5, "c4_bill": 1.0, "c4_why": -4.0, "c4_8y": 0.5,             # 정적 뒤 첫 박 한순간이 가장 큼
    "c5_gangnam": -0.5, "c5_rent": -2.5, "c5_first": -1.0, "c5_loan": -0.5, "c5_oksu": -2.0, "c5_tax": -0.5,
    "e_right": -0.5, "e_gu": -1.5, "e_mean": 0.0, "e_ask": 2.5,
}

# ---------------------------------------------------------------- 장소 소리 (샷표 7절의 시각표를 옮김)
# 비트 amb 는 하나뿐이라 AMB 는 비워 두고, 아래 _ROWS 를 비트 sfx 로 펼침 (SFX → housing._beat_sfx, at = 비트 시작부터 초).
# 다듬는 값 = 이 자리만 재서(LUFS) 세기 0.3 일 때 모두 −28 이 되게 맞춘 dB → 아래 표의 dB 는 곧 '들리는 크기 차이'.
# street 2번 녹음의 0~14초는 1940년대 교통 체증(경적이 줄줄이)이라 쓰지 않음. 1번 녹음(1920~40년대)의 13초부터, 경적 없는 낮은 거리 울림만 씀(유리골목 = c1_ten 유리창 너머).
AMB: dict = {}
PLACE = {                                                           # 이름: (소리, 맞춤 dB, 다듬기)
    "먼길": ("citynight", 0.6, {"hp": 90, "lp": 1000}),               # 높은 데서 내려다본 도시 (합성)
    "유리길": ("citynight", 1.4, {"hp": 90, "lp": 800}),              # 중개소 유리 너머 — 유리창 장면은 늘 이 소리
    "빈길": ("citynight", 2.7, {"hp": 90, "lp": 550}),                # 차가 거의 안 다니는 먼 거리 (거래가 끊긴 창밖 · 눈 온 날 · 밤하늘 아래 도시)
    "유리골목": ("street", 4.5, {"clip": 1, "from": 13.0, "hp": 90, "lp": 900}),       # 진짜 거리 녹음에서 차가 멀리 다가오는 대목
    "강가": ("riverside", -3.3, {"hp": 80}),                          # 한강 기슭: 낮은 물살과 강바람 (합성)
    "사람들": ("bank", -1.3, {"clip": 2, "from": 16.0, "hp": 160}),    # 웅성거림 (승강장 · 역 앞)
    "창구": ("bank", -1.6, {"clip": 2, "from": 8.0}),
    "석조홀": ("bank", 0.8, {"clip": 1, "from": 10.0, "hp": 130}),
    "밤공기": ("night", -4.9, {"from": 0.5, "hp": 130}),
    "전철": ("subway", -3.1, {}),                                    # 진짜 바퀴 소리 (서울 녹음은 아님)
    "가래": ("shovel", -6.6, {"hp": 60}),                            # 눈 치우는 가래 (합성)
    "시계": ("clock", 0.5, {"clip": 1, "from": 0.0, "hp": 60}),       # 1초에 한 번 똑딱
    "방": ("room", -3.1, {"hp": 70, "lp": 900}),                      # 밤 부엌의 낮은 공기 (합성)
}
SMALL, MID, LARGE, STAR = -5.0, 0.0, 3.0, 11.0                      # 섞은 뒤 목소리보다 24 · 19 · 16 · 8 LU 쯤 작음 = 작게 · 보통 · 크게(말 밑) · 숨 쉬는 곳의 주인공
TAIL = 0.5                                                          # 엔진은 dur 뒤로 0.5초를 더 깔고 그 끝에서 사라짐 → 표의 '끝' 이 진짜 끝이 되게 뺌
TICK = 15.05                                                        # 시계 녹음에서 똑딱 15번의 길이 — 이만큼씩 잘라 이어야 박이 안 어긋남
_ROWS = [                                                           # (비트, 시작, 끝 초 또는 (비트, 초), 장소, dB, 다듬기). 위성에서 내려다본 짧은 하늘 장면은 소리 없음
    # 여는 장면: 하늘(소리 없음) → 3.4초 아파트 숲 → 11.45초('주민등록') 승강장. 열차가 0:13.0 에 화면 앞까지 들이닥치고 0:17 유리창으로 끊김
    ("o_buy", 3.0, ("o_say", 1.25), "먼길", MID, {"fi": 0.8, "fo": 0.2, "env": [[0, 0.5], [0.6, 1.0], [3.7, 1.0]]}),
    ("o_say", 1.0, 6.8, "전철", LARGE, {"fi": 0.2, "fo": 0.15, "env": [[0, 0.43], [0.25, 0.45], [1.65, 1.0], [3.85, 0.95], [5.75, 0.7]]}),
    ("o_say", 1.0, 6.8, "사람들", SMALL, {"fi": 0.2, "fo": 0.15, "env": [[0, 0.9], [0.25, 0.9], [1.85, 0.45]]}),
    ("o_say", 6.6, 10.0, "유리길", SMALL, {"fi": 0.25, "fo": 0.15}),
    ("o_2025", -0.1, 5.15, "전철", MID, {"from": 9.0, "fi": 0.12, "fo": 0.2, "env": [[0, 1.0], [2.5, 0.75], [5.1, 0.35]]}),                # 떠나는 열차
    ("o_2025", 4.95, 9.8, "강가", SMALL, {"fi": 0.25, "fo": 1.0}),
    # 1장
    ("c1_gu", 0.2, ("c1_ten", 1.2), "먼길", SMALL, {"fi": 1.5, "fo": 0.2, "env": [[0, 0.2], [4.0, 0.6], [5.4, 1.0]]}),
    ("c1_gu", 4.6, ("c1_ten", 1.2), "밤공기", SMALL, {"fi": 1.3, "fo": 0.2}),
    ("c1_ten", 1.0, ("c2_buyer", 0.6), "유리골목", SMALL, {"fi": 0.2, "fo": 0.2, "env": [[0, 1.3], [5.0, 1.0], [9.0, 0.45]]}),
    # 2장: 승강장 사람들 → (하늘) → 달리는 전동차 창 → 역 앞 → 저녁 도시
    ("c2_buyer", 0.4, 7.95, "사람들", MID, {"fi": 0.15, "fo": 0.12}),
    ("c2_buyer", 0.4, 7.95, "전철", SMALL, {"from": 3.0, "fi": 0.2, "fo": 0.12, "env": [[0, 0.5], [7.5, 0.8]]}),
    ("c2_buyer", 11.65, ("c3_hh", 0.8), "전철", MID, {"from": 12.0, "fi": 0.1, "fo": 0.6}),
    ("c3_hh", 6.7, 11.9, "사람들", SMALL, {"fi": 0.2, "fo": 0.9}),
    ("c3_hh", 6.7, ("c2_one", 0.9), "먼길", -2.0, {"fi": 0.2, "fo": 0.8, "env": [[0, 1], [4.2, 1], [5.8, 0.6]]}),                        # 역 앞 → 저녁의 먼 도시로 그대로 이어짐
    ("c2_one", 0.6, ("c2_pay", 3.3), "유리길", SMALL, {"fi": 0.5, "fo": 0.12}),                                                        # 15초 한 장면 = 한 소리
    ("c2_pay", 7.8, 11.7, "창구", SMALL, {"fi": 0.15, "fo": 0.8}),
    # 3장: 첫 숨 = 밤 강가
    ("c6_cap", -0.9, 8.6, "강가", STAR, {"fi": 0.6, "fo": 0.15, "env": [[0, 0.25], [0.8, 0.45], [1.6, 1.0], [4.3, 1.0], [5.0, 0.35], [9.5, 0.35]]}),   # 앞 비트 끝말 밑에서 옅게 → 숨에서 크게 → 말이 오면 물러남
    ("c6_cap", -0.9, 8.6, "먼길", LARGE, {"fi": 0.6, "fo": 0.15, "env": [[0, 0.25], [0.8, 0.45], [1.6, 1.0], [4.3, 1.0], [5.0, 0.35], [9.5, 0.35]]}),   # 강 건너 찻길
    ("c6_cap", 8.4, 17.1, "유리길", SMALL, {"fi": 0.2, "fo": 0.15}),
    ("c6_cap", 16.9, 22.75, "강가", LARGE, {"fi": 0.12, "fo": 0.2}),
    ("c6_move", -0.1, ("c6_cash", 8.8), "유리길", SMALL, {"fi": 0.2, "fo": 0.4}),
    ("c6_cash", 8.5, 15.3, "석조홀", SMALL, {"fi": 0.4, "fo": 0.15}),                      # 한국은행 화면이 비트 끝까지 (2026-12-28)
    # c3_but · c4_jan: 아무것도 없음 (완전한 정적)
    # 4장: 밤 부엌 → 통장이 덮이고 팝니다 종이 벽 → 하늘 → 저녁 아파트
    ("c4_bill", 0.92, ("c4_why", 1.0), "시계", MID, {"fi": 0.1, "fo": 0.15}),
    ("c4_bill", 0.92, ("c4_why", 1.0), "방", -7.0, {"fi": 0.1, "fo": 0.15}),
    ("c4_why", 0.75, 9.5, "빈길", -6.0, {"fi": 0.15, "fo": 0.06}),                                                                      # 23장에서 뚝
    ("c4_8y", 8.9, ("c5_gangnam", 0.8), "먼길", MID, {"fi": 0.8, "fo": 0.7}),
    # 5장: 셋째 숨 = 눈 치우는 가래
    ("c5_gangnam", 0.0, 9.7, "가래", STAR, {"fi": 0.05, "fo": 0.15, "env": [[0, 1], [4.35, 1], [4.85, 0.32], [9.65, 0.22]]}),
    ("c5_gangnam", -0.2, 9.7, "빈길", -7.0, {"fi": 0.8, "fo": 0.15}),                                                                # 가래질 사이가 뚝 비지 않게: 눈에 묻힌 먼 도시
    ("c5_gangnam", 9.55, ("c5_first", -0.1), "먼길", -2.0, {"fi": 0.15, "fo": 0.15, "env": [[0, 1.0], [3.0, 0.85], [15.0, 0.85]]}),        # 상계동 산비탈 16초 = 한 소리
    ("c5_first", -0.25, 14.15, "빈길", SMALL, {"fi": 0.3, "fo": 0.15}),
    ("c5_first", 14.0, ("c5_oksu", 13.65), "유리길", SMALL, {"fi": 0.15, "fo": 0.15, "env": [[0, 1], [13.0, 1], [32.0, 0.75]]}),         # 33초 한 장면 = 한 소리
    ("c5_oksu", 13.5, 18.3, "빈길", -6.0, {"fi": 0.15, "fo": 0.3}),                                                                  # 인용 앞에서 끊김
    # 끝: 넷째 숨 = 밤 철교(강물과 전철) → 유리 → 들어오는 열차 → 부엌 → 창밖
    ("e_right", -0.9, 3.85, "전철", STAR, {"from": 1.2, "fi": 0.6, "fo": 0.15, "env": [[0, 0.2], [0.8, 0.4], [1.6, 1.0], [5.0, 1.0]]}),
    ("e_right", -0.3, 3.85, "강가", LARGE, {"fi": 0.8, "fo": 0.15}),
    ("e_right", 3.65, 7.45, "유리길", SMALL, {"fi": 0.15, "fo": 0.12}),
    ("e_right", 7.3, 10.95, "전철", LARGE, {"from": 4.0, "fi": 0.12, "fo": 0.12, "env": [[0, 0.3], [1.4, 0.55], [2.45, 1.0], [3.6, 0.95]]}),   # 0:13 과 같은 열차: 불빛이 다가오다 '다시 돌아왔'(9.8초)에 들이닥침
    ("e_gu", 0.6, ("e_ask", 5.3), "시계", MID, {"fi": 1.0, "fo": 0.6, "env": [[0, 0.9], [25.2, 0.8], [28.7, 1.25], [36.2, 1.0], [38.2, 0.8], [40.9, 0.7], [41.8, 0.3]]}),   # e_mean 8.7초부터 또렷이, 부엌을 나가면(6:37.6) 물러남
    ("e_gu", 0.6, ("e_ask", 5.3), "방", -7.0, {"fi": 1.0, "fo": 0.8}),
    ("e_ask", 4.4, 11.2, "먼길", -9.0, {"fi": 1.0, "fo": 3.0}),                                                                      # 창밖 밤 도시. 끝 화음(6:39.3) 밑에 아주 옅게
]


def _sfx() -> dict:
    """_ROWS → {비트: [{"type", "at", "dur", "gain", 다듬기 …}]}"""
    out: dict = {}
    for beat, a, z, place, db, how in _ROWS:
        end = AT[z[0]][0] + z[1] - AT[beat][0] if isinstance(z, tuple) else z
        kind, trim, base = PLACE[place]
        gain, row = round(0.3 * 10 ** ((db + trim) / 20), 4), {**base, **how}
        n = int((end - a - 1.0) // TICK) + 1 if place == "시계" else 1
        for i in range(n):                                          # 시계만 여러 토막 (토막 사이 0.2초는 똑딱과 똑딱 사이)
            t, stop = a + i * TICK, end if i == n - 1 else a + (i + 1) * TICK + 0.2
            more = {**row, "fi": row["fi"] if i == 0 else 0.1, "fo": row["fo"] if i == n - 1 else 0.2}
            if i and row.get("env"):
                more["env"] = [[round(x - i * TICK, 2), v] for x, v in row["env"]]
            out.setdefault(beat, []).append({"type": kind, "at": round(t, 2), "dur": round(stop - t - TAIL, 2), "gain": gain, **more})
    return out


SFX = _sfx()


def marks() -> list[tuple[str, float, float]]:
    """말에 묶어 둔 자리 [(무엇, 악보가 치는 초, 말의 초)] — 목소리를 다시 만들면 AT 를 고친 뒤 이 표로 어긋남을 봄."""
    def t(beat, sec, bar):
        s = SCORE["sections"][sec]
        return round(AT[beat][0] + (STOP if sec == "heart" else 0) + s["studio"]["lead"] + bar * 240 / s["bpm"], 2)
    return [
        ("오픈 손뼉(9마디) = o_2025", t("o_buy", "lights", 9), AT["o_2025"][0]), ("드럼 빠짐 = o_q", t("o_buy", "lights", 13), AT["o_q"][0]),
        ("오르간 = c3_94", t("c2_buyer", "inside", 12), AT["c3_94"][0]), ("한 사람씩 = c2_one", t("c2_buyer", "inside", 16), AT["c2_one"][0]), ("똑딱 = c2_pay", t("c2_buyer", "inside", 21), AT["c2_pay"][0]),
        ("10 → 5 = c6_move", t("c6_cap", "ninety", 9), AT["c6_move"][0]), ("내 창문 = c6_cash", t("c6_cap", "ninety", 15), AT["c6_cash"][0]), ("반음 내려옴 = c3_but", t("c6_cap", "ninety", 21), AT["c3_but"][0]),
        ("쿵 = 첫 낱말", t("c4_jan", "heart", 0), AT["c4_jan"][1]), ("박마다 심장 = c4_bill", t("c4_jan", "heart", 3), AT["c4_bill"][0]), ("다시 느린 심장 = c4_why", t("c4_jan", "heart", 6), AT["c4_why"][0]),
        ("하프 = c5_first", t("c5_gangnam", "flip", 12), AT["c5_first"][1]), ("킥 빠짐 = c5_loan", t("c5_gangnam", "flip", 20), AT["c5_loan"][0]), ("묶임 = c5_oksu", t("c5_gangnam", "flip", 27.5), AT["c5_oksu"][0]),
        ("드럼 돌아옴 = c5_tax", t("c5_gangnam", "flip", 37.5), AT["c5_tax"][0]),
        ("다 켜짐 = e_mean", t("e_right", "home", 16), AT["e_mean"][0]), ("첫 물음 = e_ask", t("e_right", "home", 23), AT["e_ask"][0]), ("풀림 = 말 끝", t("e_right", "home", 26), AT["e_ask"][2]),
    ]


def _check() -> None:
    from ._hp_script import S
    keys = [kw["k"] for _, _, kw in S]
    assert list(AT) == keys and list(WHERE) == keys and list(LVL) == keys, "비트 이름·순서가 대본과 다름"
    assert set(MUS) <= set(keys) and set(MUS.values()) <= set(SCORE["sections"]) | {"stop"} and set(AMB) | set(SFX) <= set(keys)
    quiet = [(AT["c3_but"][0], AT["c4_bill"][0]), (AT["c5_tax"][0], AT["c5_tax"][2] - 1.0)]      # 꺼진 벽 → 정적 → 쿵 · 2026 벽: 장소 소리도 없음
    on = [(AT[k][0] + e["at"], AT[k][0] + e["at"] + e["dur"], k) for k, L in SFX.items() for e in L]
    assert not [x for x in on for a, z in quiet if x[0] < z and x[1] > a], "정적 자리에 장소 소리가 들어감"
    assert min(LVL, key=LVL.get) == "c3_but" and max(LVL.values()) - min(LVL.values()) >= 8, "정점 앞이 가장 조용 · 8dB+"
    tonic = [(s, i) for s, d in SCORE["sections"].items() for i, c in enumerate(c for ph in d["prog"] for c in ph) if c.startswith("Ab")]
    assert tonic and all(s == "home" and i >= 26 for s, i in tonic), "으뜸화음 A♭ 은 맨 끝에만"


_check()
