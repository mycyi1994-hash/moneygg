"""경제 롱폼 1편 · 손그림 판 — 워런 버핏의 '플로트' (가로 16:9, 목표 약 10분, 어둡고 신비로운 판 + 분필 손그림).

2026-11-13 사용자: "only-AI 오픈AI 편처럼 경제 롱폼", "손그림을 그리는 듯한 느낌으로 그려가면서 참고 영상처럼 사진과 영상을 적절히 섞어서,
10분짜리, 사람들이 좋아할 주제" → 주제 = 버핏이 보험회사의 돈(플로트)으로 버크셔를 키운 구조 + 그런데: 그가 보통 사람에게 권한 투자.
대본 = eps/_bf_script.py (근거 = 사실표 ID, scratchpad/buffett/facts.md) · 화면 = eps/_bf_vis_*.py (비트 번호 k → vis)
분필 그림 도구 = eps/_bf_kit.py · 자료 = eps/_bf_assets.py · 음악 mood 'ai' · 목소리 Typecast 수호 1.0 · 마스코트 없음 · 8.5 대본 검사.
"""

from __future__ import annotations

import importlib

from ..paper import pbeat
from ._oa import V, card
from ._bf_script import CREDITS_SRC, DESC_HEAD, LADDER, S, YT
from ._bf_assets import CREDITS as _AC, DOWNLOAD, FILM_VF, FILMS, FOOTAGE, IMAGES, MEDIA

HERO = ["버핏", "워런", "멍거", "찰리", "에이블", "그레이엄", "데이비드슨", "스탠턴", "링월트", "보글", "시데스", "골드만"]
JARGON = ["플로트", "언더라이팅", "보험료", "보험금", "인수", "재보험", "우선주", "인덱스 펀드", "헤지펀드", "복리", "시가총액", "주주총회"]
PLAIN_EN = ["CEO", "GEICO", "S&P"]


def _vis() -> dict:
    out = {}
    for part in ["a", "b", "c", "d", "x", "x1", "x2", "x3"]:       # x·x1~x3 = 2026-11-14 장면 종류 13가지 (앞 파일의 같은 비트를 덮어씀)
        try:
            out.update(importlib.import_module(f"._bf_vis_{part}", __package__).VIS)
        except ModuleNotFoundError:
            pass
        except Exception as e:                                       # 한 파일이 고치는 중이라 깨져도 나머지는 그대로 (도우미 동시 작업)
            print(f"   [경고] _bf_vis_{part} 불러오기 실패: {type(e).__name__}: {e}")
    return out


def _placeholder(note: str) -> dict:
    return V([card(0, note[:60], 960, 440, w=1500, h=200, size=46, font="sans")])


STALE: list = []
BACKLOG: list = []                                                  # 글자 받침으로 바뀐 것 (검사용)


def _cues_ok(cap: str, v: dict) -> bool:
    from ..paper import _kn, _plain
    words = [_kn(w) for w in _plain(cap).split()]
    kw = v.get("kw") or {}
    cue = kw.get("cue") or {}
    need = list(cue.values()) + [w for w in (kw.get("hook_cue"),) if isinstance(w, str) and w not in cue]
    for w in need:
        w = cue.get(w, w)
        if not any(x.startswith(_kn(w)) for x in words):
            return False
    for (c, *_r) in kw.get("cam") or []:
        if isinstance(c, str) and c not in cue and not any(x.startswith(_kn(c)) for x in words):
            return False
    return True


# 지폐 색 테마 (2026-11-14 "다채롭게"): 이야기 부분마다 지폐 한 장의 색 — 시작·지금 녹색 → 1951~67 역사 청회색 → 플로트 원리 적갈색 →
# 제너럴 리·9·11·금융 위기 보라 → 보통 사람의 교훈 금색 → 마무리 다시 녹색 (부분 경계는 검게 바뀌는 rosette 전환과 맞춤)
THEMES = [(0, "green"), (10, "blue"), (25, "brown"), (38, "purple"), (56, "gold"), (69, "green")]


# 장소 소리 (2026-11-14 "다채롭게"): 실제 녹음(CC0, shorts/media/sfx_cc0/amb_*) — 그 장면의 장소. 아주 작게(0.08~0.16) 깔림.
# 9·11(41~42)은 소리를 비움. 이름 = sfxlib.AMB (bank·clock·exchange·mill·storm·street·train·typing)
AMB = {0: ("bank", 0.1), 5: ("bank", 0.13), 6: ("typing", 0.1), 8: ("typing", 0.1),
       10: ("street", 0.14), 11: ("street", 0.12), 12: ("clock", 0.14), 13: ("typing", 0.1), 14: ("exchange", 0.1), 15: ("typing", 0.1),
       16: ("mill", 0.16), 17: ("mill", 0.14), 18: ("mill", 0.16), 19: ("typing", 0.1), 20: ("mill", 0.14), 21: ("clock", 0.12),
       22: ("typing", 0.12), 23: ("typing", 0.1), 24: ("street", 0.1), 25: ("street", 0.14), 26: ("bank", 0.1), 28: ("typing", 0.1),
       29: ("street", 0.1), 31: ("clock", 0.1), 33: ("exchange", 0.12), 34: ("exchange", 0.1), 35: ("street", 0.1), 36: ("clock", 0.1),
       38: ("exchange", 0.12), 39: ("exchange", 0.14), 40: ("typing", 0.1),
       43: ("storm", 0.16), 44: ("storm", 0.1), 45: ("exchange", 0.12), 46: ("typing", 0.1), 47: ("clock", 0.1), 48: ("storm", 0.13),
       49: ("exchange", 0.12), 50: ("typing", 0.1), 51: ("bank", 0.1), 52: ("clock", 0.1), 53: ("exchange", 0.1), 54: ("bank", 0.1), 55: ("exchange", 0.12),
       56: ("street", 0.1), 57: ("typing", 0.1), 58: ("exchange", 0.12), 59: ("exchange", 0.1), 60: ("typing", 0.1), 61: ("exchange", 0.12),
       62: ("typing", 0.1), 63: ("typing", 0.1), 64: ("clock", 0.1), 65: ("bank", 0.1), 66: ("clock", 0.1), 67: ("typing", 0.1), 68: ("street", 0.12),
       69: ("clock", 0.14), 71: ("street", 0.12)}


# 음악 구간 (2026-11-14 사용자: 다큐 BGM 2번 + "짧은 음악 반복은 피로감") — 누아르 변주 판의 분위기를 이야기 흐름대로 24구간에 배정.
# 같은 분위기가 이어 붙지 않게, 한 구간은 20~60초. 구간마다 조도 바뀜(noir KEYS). stop = 0.45초 정적 뒤 tension.
MUSN = {0: "setup", 5: "build1", 10: "setup", 16: "tension", 21: "elegy", 22: "build1", 25: "drop", 29: "build2", 32: "grand",
        37: "stop", 38: "urgent", 41: "elegy", 43: "build1", 46: "build2", 48: "urgent", 50: "setup", 52: "grand", 55: "stop",
        56: "build1", 59: "drop", 62: "setup", 64: "build2", 66: "tension", 69: "outro"}
MOOD = "mintnoir"


def _theme(i: int) -> str:
    return [t for k, t in THEMES if k <= i][-1]


def buffett() -> dict:
    vis = _vis()
    beats, fall, turn = [], None, None
    for i, (cap, note, kw) in enumerate(S):
        v = vis.get(kw.get("k", i)) or {"vis": _placeholder(note), "kw": {}}
        if not _cues_ok(cap, v):
            STALE.append(kw.get("k", i))
            v = {"vis": _placeholder(note), "kw": {}}
        meta = {k: kw[k] for k in ("hook", "chap", "mus", "ask") if kw.get(k)}
        if MOOD == "mintnoir":                                         # 누아르 변주 판 구간표로 바꿈
            meta.pop("mus", None)
            if i in MUSN:
                meta["mus"] = MUSN[i]
        meta.update(v.get("kw") or {})
        if i in AMB and "amb" not in meta:
            meta["amb"] = AMB[i]
        beats.append(pbeat(5, cap, v["vis"], **meta))
        if not beats[-1]["vis"].get("set"):                         # 장면 종류(vis.set)가 있으면 그 바탕의 잉크를 씀
            beats[-1]["vis"]["theme"] = _theme(i)
        fall = i if kw.get("fall") else fall
        turn = i if kw.get("turn") else turn
    from pathlib import Path as _P
    from ._mint_back import apply as _back, load_skip
    _back(beats, load_skip(_P(__file__).with_name("data") / "bf_back_skip.json"), BACKLOG)   # 글자 받침 (B + 역할별, 2026-11-14)
    from ._mint_back import pin_edges, strip_src
    strip_src(beats)
    pin_edges(beats)                                                # 가장자리 글은 화면에 고정 (카메라 다가감 7.5%)                                                # 화면 출처 글 없음 (2026-11-14 사용자: 영상미를 해침 → 설명란에만)
    used = {it.get("img") for b in beats for it in (b["vis"].get("items") or []) if it.get("img") in MEDIA}
    def _credit(k: str) -> str:                                     # 설명란 한 줄: 그림·신문·문서 (제목은 짧게, 출처·권리)
        m = MEDIA[k]
        if k.startswith("bf_news"):
            d = m["date"].split("-")
            return f"신문: 〈Evening Star〉 (워싱턴) {int(d[0])}.{int(d[1])}.{int(d[2])} — Chronicling America, 미국 의회도서관 (퍼블릭 도메인)"
        title = m["title"].strip("[] ").replace(" - ", " — ")
        if len(title) > 64:
            title = title[:64].rsplit(" ", 1)[0] + "…"
        who = f"{m['artist']}, {m['date']}" if m["artist"] and not m["artist"].lower().startswith("unknown") else m["date"]
        src = m["source"] or "미국 의회도서관"
        return f"{'그림' if k.startswith('bf_eng') else '문서'}: {title} ({who}) — {src}, {'CC0' if 'CC0' in m['rights'] else '퍼블릭 도메인'}"
    media = list(dict.fromkeys(_credit(k) for k in sorted(used)))   # 같은 날 같은 신문은 한 줄
    desc = "\n".join([*DESC_HEAD, "", "[주요 출처]", *CREDITS_SRC, "", "[자료]", *[f"- {c}" for c in _AC + media], "",
                      "#워런버핏 #버크셔해서웨이 #플로트 #보험 #가치투자 #인덱스펀드 #경제 #투자"])
    return {"key": "buffett", "series": "econ", "length": (9, 11), "look": "mint", "file": "ECON_01_buffett_float", "yt_title": YT, "desc": desc,
            "title": ["", ""], "beats": beats, "images": IMAGES, "geo": "assets/geo/world.json", "size": [1920, 1080], "style": "collage", "mood": MOOD, "music_vary": True, "voice": "tc_68257f68bc6e3c161ab5078d", "tts_legacy": False,
            "mascot": False, "page": 30, "hook_gap": 42, "hook_shake": 0.25, "workers": 3, "outro": 7.0, "crf": 22, "tc_silence": 200,
            "tight": (0.9, 0.7), "breathe": (0.5, 0.7, 1.2), "jcut": 0.25,       # 2026-11-14 쉼 줄임(장면 1.1→0.7·부분 2.0→1.2) + 말 끝 0.25초 뒤 화면 전환
            "mix": {"phone_db": 9.0, "min_lu": 8.0},                    # BGM 2번 크기 (사용자 선택, 전보다 약 4dB 큼)
            "nine": False, "promise": ["플로트", "보험"], "hero": HERO, "jargon": JARGON,
            "plain_en": PLAIN_EN,
            "story": {"claim": "버핏의 진짜 무기는 종목을 고르는 눈보다 보험이 모아 주는 공짜 돈(플로트)이라는 구조였다",
                      "words": ["플로트", "보험"], "fall": fall, "turn": turn},
            "ladder": LADDER,
            "footage": sorted(({it.get("clip") for b in beats for it in b["vis"].get("items", []) if it.get("type") in ("footage", "nx_cine") or str(it.get("type", "")).startswith(("nx", "mint_"))}
                               | {f.get("clip") for b in beats for it in b["vis"].get("items", []) for f in (it.get("frames") or []) if isinstance(f, dict)}
                               | {c[0] for b in beats for it in b["vis"].get("items", []) for c in it.get("seq", [])}) - {None}),
            "assets": {"films": FILMS, "footage": FOOTAGE, "images": DOWNLOAD, "film_vf": FILM_VF}}


EPISODE = {"buffett": buffett}


def _thumb(ep):
    """썸네일 한 장 — 경제 롱폼 고유 '지폐 판화 판' (2026-11-13 사용자: '다른 영상과 똑같은 깔 → 독자적인 깔'):
    지폐 한 장처럼 — 위조방지 종이·기요셰·테두리 두 줄 · 오른쪽 타원 틀 안 버핏 초상을 선 판화로(백악관 공식 사진 2011, 퍼블릭 도메인) ·
    왼쪽 액면처럼 큰 녹흑 '238조 원' · 황토 라벨 · 주홍 일련번호. 어두운 판·금색(only-AI)과 반대로 밝은 종이 위 잉크."""
    from ._kit import I
    N = {"in": "none"}
    INK, OCHRE = "#1f3a32", "#9a5e10"
    return {"vignette": 0.12, "art": [],
            "over": [I("mint_thumb", 0, x=960, y=540, img="bf_wb_a", fx=0.145, fy=0.07, zoom=2.6, ox=1480, oy=540, rx=350, ry=430,
                       serial="BH 1967 0238", **N),
                     I("nxthumb_text", 0, s="버핏의 플로트 · 보험", x=120, y=255, size=68, family="Hahmlet", weight=700, fill=OCHRE, align="left",
                       track=6, shadow=False, **N),
                     I("nxthumb_text", 0, s="238조 원", x=106, y=470, size=232, family="Hahmlet", weight=800, fill=INK, align="left", shadow=False, **N),
                     I("nxthumb_line", 0, pts=[[120, 625], [900, 625]], width=4, color=OCHRE, alpha=0.9, **N),
                     I("nxthumb_text", 0, s="이자 없이 쓰는 남의 돈", x=120, y=725, size=84, family="Hahmlet", weight=700, fill=INK, align="left",
                       shadow=False, **N)]}


THUMBS = {"buffett": _thumb}
