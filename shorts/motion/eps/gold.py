"""경제 롱폼 2편 'AI 골드러시' — 골드러시에서 끝까지 웃는 사람은 누구인가 (2026-11-16, 약 10분).

2026-11-16 피드백(시청자 2명 + 사용자) 반영 첫 편: 질문 하나로 끝까지 · 곁가지 없음 · 반복 없음 · 인물 캐릭터가 자주 나와 직접 말함 ·
직독직해 · 롱테이크 2곳 · 클로즈업·모션그래픽 · 글자 떨림 없음(still).
대본 = _gr_script.py · 화면 = _gr_vis.py · 자료 = _gr_assets.py · 편 전용 조각 = web/scenes/paper_gr.js.
python -m shorts paper gold  (미리보기 --preview, 썸네일 --thumb)
"""
from __future__ import annotations

from ..paper import pbeat
from ._gr_assets import CREDITS as _AC, FILM_VF, FILMS, FOOTAGE, IMAGES as _DL
from ._gr_script import CREDITS_SRC, DESC_HEAD, LADDER, S, YT
from ._gr_vis import VIS
from . import _gr_vis2, _gr_vis3, _gr_vis4  # noqa: F401  (2026-11-19 2판 말풍선·물건·공기층 → 3판 깊이·시대 색 → 3.1판 최종 검수 고침)
from ._kit import I
from ._oa import V

HERO = ["브래넌", "마셜", "피어스", "리바이", "데이비스", "폴크", "올트먼", "젠슨", "브리그스"]
JARGON = ["영업이익률", "잉여현금흐름", "기업가치", "시가총액", "HBM", "D램", "GPU", "데이터센터", "약정", "재고"]
PLAIN_EN = ["SK하이닉스", "AI", "GPU", "HBM", "CEO", "MS", "B200"]

IMAGES = {k.rsplit(".", 1)[0]: f"assets/img/{k}" for k in _DL}

# 음악 구간 (누아르 변주 판, 같은 분위기가 이어 붙지 않게 20~60초)
MUSN = {0: "s_open", 4: "w_open", 7: "w_drive", 13: "w_open", 20: "w_drive", 25: "w_dark", 35: "w_open", 41: "s_open", 42: "s_drive",
        49: "s_open", 52: "s_drive", 58: "s_open", 67: "w_open", 69: "elegy", 71: "stop", 72: "s_crash", 80: "answer", 85: "s_open",
        88: "answer", 89: "outro"}     # 2026-11-19: 이 편 전용 음악 goldrush (1848 = w_* 포크, 2026 = s_* 신스, 애도·답)
MOOD = "goldrush"

# 장소 소리 (sfxlib.AMB: bank·clock·exchange·mill·storm·street·train·typing)
AMB = {4: ("camp", 0.16), 7: ("river", 0.14), 8: ("river", 0.16), 9: ("camp", 0.12), 10: ("street", 0.1), 11: ("harbor", 0.16), 12: ("harbor", 0.16),
       13: ("harbor", 0.12), 14: ("harbor", 0.18), 15: ("typing", 0.08), 17: ("typing", 0.08), 18: ("camp", 0.1), 20: ("river", 0.16),
       21: ("camp", 0.12), 22: ("typing", 0.08), 23: ("river", 0.18), 24: ("camp", 0.12), 25: ("river", 0.18), 26: ("harbor", 0.12),
       27: ("camp", 0.14), 28: ("camp", 0.1), 29: ("camp", 0.12), 31: ("river", 0.16), 33: ("camp", 0.1), 35: ("street", 0.1),
       36: ("street", 0.16), 37: ("typing", 0.08), 42: ("server", 0.12), 43: ("server", 0.1), 46: ("server", 0.14), 47: ("server", 0.1),
       49: ("server", 0.1), 52: ("server", 0.12), 54: ("server", 0.16), 57: ("exchange", 0.08), 59: ("server", 0.12), 60: ("server", 0.12),
       62: ("exchange", 0.12), 65: ("server", 0.1), 67: ("camp", 0.1), 68: ("camp", 0.16), 70: ("street", 0.1), 72: ("exchange", 0.1),
       73: ("exchange", 0.12), 74: ("exchange", 0.1), 80: ("street", 0.1), 81: ("street", 0.16), 82: ("street", 0.1), 85: ("typing", 0.08)}

STALE: list = []
HOOKS = {13, 16, 26, 30, 37, 44, 53, 61, 65, 69, 75, 77, 82, 87}      # 대본의 hook 에 더하는 강조 순간 (숫자 쾅·직독직해·반전)


def _placeholder(note: str) -> dict:
    return V([I("text", 0, s=note[:60], x=960, y=440, size=46, font="sans")])


def _clips(beats) -> list:
    out = set()
    for b in beats:
        for it in b["vis"].get("items", []):
            if it.get("clip"):
                out.add(it["clip"])
    return sorted(out)


def fill_boxes(vis: dict) -> None:
    """(2026-11-19 "테두리 안에 글자가 없다") 카드·전광판의 줄이 cue 에 맞춰 늦게 떠서 빈 상자만 먼저 보이던 것 →
    줄은 비트 시작 0.25초부터 0.3초 간격으로 차례로 다 나옴 (강조는 형광펜·도장·동그라미가 cue 에)."""
    for it in vis.get("items") or []:
        key = {"mint_card": "lines", "mint_board": "rows", "mint_note": "lines"}.get(it.get("type"))
        if key:
            for j, ln in enumerate(it.get(key) or []):
                ln["t"] = round(0.25 + 0.3 * j, 2)
            if isinstance(it.get("t"), str):
                it["t"] = 0.15


def bubble_sfx(vis: dict) -> list:
    """말풍선이 뜰 때 '톡' (말 = g_pop, 생각 구름 = g_think)."""
    out = []
    for it in vis.get("items") or []:
        if it.get("type") != "gr_char":
            continue
        for bb in ([it["say"]] if it.get("say") else []) + list(it.get("bubbles") or []):
            t = bb.get("t", 0)
            e = {"type": "g_think" if bb.get("kind") == "think" else "g_pop", "gain": 0.32}
            out.append({**e, "cue": t} if isinstance(t, str) else {**e, "at": float(t)})
    return out


def gold() -> dict:
    from .buffett import _cues_ok
    beats = []
    for i, (cap, note, kw) in enumerate(S):
        v = VIS.get(i) or {"vis": _placeholder(note), "kw": {}}
        if not _cues_ok(cap, v):
            STALE.append(i)
            print(f"   [경고] 비트 {i} cue 가 자막에 없음 → 임시 화면")
            v = {"vis": _placeholder(note), "kw": {}}
        meta = {k: kw[k] for k in ("hook", "chap", "ask") if kw.get(k)}
        if i in HOOKS:
            meta["hook"] = True
        if i in MUSN:
            meta["mus"] = MUSN[i]
        meta.update(v.get("kw") or {})
        fill_boxes(v["vis"])
        if bubble_sfx(v["vis"]):
            meta["sfx"] = list(meta.get("sfx") or []) + bubble_sfx(v["vis"])
        if i in AMB and "amb" not in meta:
            meta["amb"] = AMB[i]
        elif "amb" not in meta and not v["vis"].get("group"):                 # 3판: 장소 소리가 없던 장면도 시대 바탕 소리 (1848 바람·모닥불 / 2026 데이터센터)
            from ._gr_vis2 import ERA_2026
            meta["amb"] = ("server", 0.07) if i in ERA_2026 else ("camp", 0.07)
        beats.append(pbeat(5, cap, v["vis"], **meta))
    from ._mint_back import pin_edges, strip_src
    strip_src(beats)
    pin_edges(beats)
    desc = "\n".join([*DESC_HEAD, "", "[주요 출처]", *CREDITS_SRC, "", "[자료]", *[f"- {c}" for c in _AC], "",
                      "#AI #골드러시 #SK하이닉스 #엔비디아 #HBM #반도체 #시스코 #리바이스 #경제 #투자"])
    return {"key": "gold", "series": "econ", "length": (9, 13), "look": "mint", "still": True, "file": "ECON_02_ai_goldrush", "yt_title": YT, "desc": desc,
            "title": ["", ""], "beats": beats, "images": IMAGES, "geo": "assets/geo/world.json", "size": [1920, 1080], "style": "collage", "mood": MOOD, "music_vary": True,
            "voice": "tc_68257f68bc6e3c161ab5078d", "tts_legacy": False, "tempo": 1.05,
            "mascot": False, "page": 30, "hook_gap": 60, "hook_shake": 0.2, "workers": 3, "outro": 6.0, "crf": 22, "tc_silence": 200,
            "tight": (0.9, 0.7), "breathe": (0.6, 0.85, 1.4), "jcut": 0.25,
            "mix": {"phone_db": 9.0, "min_lu": 8.0},
            "nine": False, "r85_rules": {"fall": (0.33, 0.55)}, "promise": ["골드러시", "삽"], "hero": HERO, "jargon": JARGON, "plain_en": PLAIN_EN,
            "story": {"claim": "골드러시에서 끝까지 웃는 쪽은 삽 장수 중에서도 골드러시가 끝난 뒤에도 살 사람이 있는 물건을 판 쪽이다",
                      "words": ["골드러시", "삽"], "fall": 34, "turn": 83},
            "ladder": LADDER,
            "footage": _clips(beats),
            "assets": {"films": FILMS, "footage": FOOTAGE, "images": {}, "film_vf": FILM_VF}}


EPISODE = {"gold": gold}


def _thumb(ep):
    """썸네일 — 어두운 판: 왼쪽 1850 금광 캠프 사진이 어둠에 녹고, 오른쪽 금빛 '100원 팔면 80원' + 빨간 상자 'AI 골드러시'.
    숫자는 대본 첫 비트에서 꺼냄 (손으로 쓴 숫자 금지)."""
    import re
    first = S[0][0]
    a, b = re.findall(r"(\d+)원", first)[:2]
    assert (a, b) == ("100", "80")
    N0 = {"in": "none"}
    return {"vignette": 0.0, "art": [], "over": [
        I("nxthumb_grad", 0, x=960, y=540, w=1920, h=1080, dir="v", stops=[[0, "#07080a"], [1, "#000000"]], **N0),
        I("nxthumb_grad", 0, x=1380, y=560, w=1300, h=1080, dir="r", r=640, stops=[[0, "rgba(214,160,52,0.32)"], [1, "rgba(0,0,0,0)"]], **N0),
        I("nxthumb_photo", 0, img="gr_camp1850", x=430, y=540, w=900, h=1080, fx=0.45, fy=0.55, zoom=1.15,
          grade="sepia(0.6) contrast(1.25) brightness(0.8)", fade={"r": 380, "b": 160, "t": 80}, **N0),
        I("nxthumb_text", 0, s="[AI 골드러시]", x=1370, y=200, size=92, family="Hahmlet", weight=800, fill="#ffffff", box="#b3121f", **N0),
        I("nxthumb_text", 0, s=f"{a}원 팔면", x=1370, y=420, size=150, family="Hahmlet", weight=800, fill="#ffffff", **N0),
        I("nxthumb_text", 0, s=f"{b}원 남는다", x=1370, y=640, size=190, family="Hahmlet", weight=800, fill="#f2c55c", maxW=900, **N0),
        I("nxthumb_text", 0, s="삽 장수의 178년 전 반전", x=1370, y=850, size=84, font="sans", weight=800, fill="#ffffff", **N0),
    ]}


THUMBS = {"gold": _thumb}
