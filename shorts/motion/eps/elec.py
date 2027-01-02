"""경제 롱폼 10편 전기요금 (elec · 약칭 el, 2판 2027-01-02, 10분) — 물건 판(engine "cut", docs/편집법.md).

가장 많이 번 이듬해, 한전이 삼성전자와 SK하이닉스에 5년 치 전기요금을 미리 달라고 했다. 값은 못 정하고 빚과 공장으로 버텨 온 회사의 이야기. 중심 물건 = 기우는 전봇대와 받침목.
대본 = _el_script.py · 화면 = _el_vis.py(파트마다 한 파일) · 소리 = _el_sound.py · 자료 = _el_assets.py. 1판(4분 12초)의 화면·소리 = docs/편/elec/1판/.
python -m shorts.motion.cutroom elec [--check | --sheet --part 기 | --pilot 기]
"""
from __future__ import annotations

import importlib

from ..paper import pbeat
from ._kit import script_meta
from ._items import V



def _opt(name: str):
    try:
        return importlib.import_module(f"{__package__}.{name}")
    except ModuleNotFoundError as e:
        if name not in str(e):
            raise
        return None


def elec() -> dict:
    from ._el_script import DESC, HERO, JARGON, S, YT
    snd, ast = _opt("_el_sound"), _opt("_el_assets")
    mus = getattr(snd, "MUS", {})
    beats = []
    for cap, _note, kw in S:
        k = kw["k"]
        beats.append(pbeat(5, cap, V([]), k=k, **script_meta(kw), **({"card": kw["card"]} if kw.get("card") else {}), **({"mus": mus[k]} if k in mus else {})))
    keys = [b["k"] for b in beats]
    assert len(set(keys)) == len(keys), "비트 이름이 겹침"
    fall = keys.index("j_donghae")                                  # '공장이 더 내는 동안은 괜찮아 보인다'가 무너지는 곳 (전의 첫 비트)
    turn = keys.index("r_short")                                    # 마지막 큰 '그런데': 떠안는다던 한전이 이미 돈이 모자랐다 (전→결)
    return {"key": "elec", "engine": "cut", "vis": "_el_vis", "series": "econ", "length": (9, 11), "look": "cut", "file": "ECON_elec", "yt_title": YT, "desc": DESC.replace("{자료}", "\n".join("- " + c for c in ast.credits([v for v in _opt("_el_vis").VIS.values()]))),
            "title": ["", ""], "beats": beats, "images": getattr(ast, "IMAGES", {}), "footage": [], "size": [1920, 1080], "style": "collage", "still": True,
            "mood": "score", "score": getattr(snd, "SCORE", {}), "levels": getattr(snd, "LEVELS", {}), "shot_sfx": getattr(snd, "SHOT_SFX", {}), "amb": getattr(snd, "AMB", {}),
            "voice": "tc_68257f68bc6e3c161ab5078d", "tts_legacy": False, "tempo": 1.0, "mascot": False, "page": 30, "hook_gap": 999, "workers": 4, "outro": 3.5, "crf": 18,
            "tight": (0.75, 0.55), "breathe": (0.56, 0.86, 1.5, 0), "jcut": 0.22, "chip_off": ["r_short"], "chip_on": {"r_hole": ("모자란 까닭", "많이 벌었는데 왜?")}, "mix": {"phone_db": 16.0, "min_lu": 15.0, "fx_lu": 10.0}, "nine": False, "thumb_by_user": True,
            "r85_rules": {"fall": (0.3, 0.75)}, "promise": ["전기"], "hero": HERO, "jargon": JARGON, "plain_en": ["kWh", "W"], "test": True,
            "story": {"claim": "공장에 더 얹기는 어려워졌고 한전이 더 빌리게 해 준 법도 끝나 가니, 언제까지인지 볼 때는 올해 두 번이다", "words": ["언제까지"], "fall": fall, "turn": turn},
            "sources": getattr(ast, "SOURCES", {}), "assets": {"films": getattr(ast, "FILMS", {}), "film_vf": getattr(ast, "FILM_VF", {}), "footage": getattr(ast, "FOOTAGE", {}), "images": {}, "cut_films": getattr(ast, "CUT_FILMS", [])}}


EPISODE = {"elec": elec}
