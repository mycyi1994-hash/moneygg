"""경제 롱폼 10편 전기요금 (elec · 약칭 el, 2027-01) — 물건 판(engine "cut", docs/편집법.md) 첫 편.

전기를 제일 많이 사 가는 공장이 우리 집보다 비싸게 산다. 공장만 올려서 뒤집힌 줄 알았는데, 도매 값이 뛰기 전 2019년에 이미 뒤집혀 있었다.
대본 = _el_script.py(대본팀) · 화면 = _el_vis.py(기·승·전·결 네 파일) · 소리 = _el_sound.py(음악감독) · 자료 = _el_assets.py.
python -m shorts.motion.cutroom elec [--check | --sheet --part 기 | --pilot 기]
"""
from __future__ import annotations

import importlib

from ..paper import pbeat
from ._kit import script_meta
from ._items import V, text

# 첫 화면 숫자: 06_샷표 g_hook 「손님이」(목소리 1.86초)에 뜨는 글. 물건 판은 그림이 _el_vis 에 따로 있어 대본 검사(retention._screen_num)가 못 보므로 여기서 알려 준다.
FIRST = (1.86, "2025년 한국, 전기의 51%", "51%")


def _opt(name: str):
    try:
        return importlib.import_module(f"{__package__}.{name}")
    except ModuleNotFoundError as e:
        if name not in str(e):
            raise
        return None


def _first_screen() -> list:
    """첫 화면 숫자. 기 화면이 만들어진 뒤에는 그 안에 정말 있을 때만 넘김(없으면 대본 검사가 다시 ✗)."""
    made = getattr(_opt("_el_vis"), "VIS", {}).get("g_hook")
    return [] if made and FIRST[2] not in repr(made) else [text(FIRST[0], FIRST[1], 420, 800, 44)]


def elec() -> dict:
    from ._el_script import DESC, HERO, JARGON, S, YT
    snd, ast = _opt("_el_sound"), _opt("_el_assets")
    mus = getattr(snd, "MUS", {})
    beats = []
    for cap, _note, kw in S:
        k = kw["k"]
        beats.append(pbeat(5, cap, V([] if beats else _first_screen()), k=k, **script_meta(kw), **({"card": kw["card"]} if kw.get("card") else {}), **({"mus": mus[k]} if k in mus else {})))
    keys = [b["k"] for b in beats]
    assert len(set(keys)) == len(keys), "비트 이름이 겹침"
    fall = keys.index("j_before")                                   # '4월이면 끝날 것 같다'는 믿음이 무너지는 곳 (전의 첫 비트, 정점)
    turn = keys.index("r_avg")                                      # 마지막 '그런데': 평균으로는 4월에 안 끝나지만, 많이 쓰는 집은 4월에 넘어간다
    return {"key": "elec", "engine": "cut", "vis": "_el_vis", "series": "econ", "length": (4.5, 7), "look": "cut", "file": "ECON_elec", "yt_title": YT, "desc": DESC.replace("{자료}", "\n".join("- " + c for c in ast.credits([v for v in _opt("_el_vis").VIS.values()]))),
            "title": ["", ""], "beats": beats, "images": getattr(ast, "IMAGES", {}), "footage": [], "size": [1920, 1080], "style": "collage", "still": True,
            "mood": "score", "score": getattr(snd, "SCORE", {}), "levels": getattr(snd, "LEVELS", {}), "shot_sfx": getattr(snd, "SHOT_SFX", {}), "amb": getattr(snd, "AMB", {}),
            "voice": "tc_68257f68bc6e3c161ab5078d", "tts_legacy": False, "tempo": 1.05, "mascot": False, "page": 30, "hook_gap": 999, "workers": 4, "outro": 3.5, "crf": 18,
            "tight": (0.75, 0.55), "breathe": (0.5, 0.72, 1.2, 0, [{"before": "지금 요금표 그대로면,", "mute": 0.95}]), "jcut": 0.22, "mix": {"phone_db": 16.0, "min_lu": 15.0, "fx_lu": 10.0}, "nine": False, "thumb_by_user": True,
            "r85_rules": {"fall": (0.3, 0.75)}, "promise": ["전기"], "hero": HERO, "jargon": JARGON, "plain_en": ["kWh", "W"], "test": True,
            "story": {"claim": "4월에 공장 요금을 깎아도 평균으로는 우리 집이 더 싸고, 언제까지일지는 집과 공장 요금이 앞으로 어떻게 바뀌느냐에 달렸다", "words": ["요금표"], "fall": fall, "turn": turn},
            "sources": getattr(ast, "SOURCES", {}), "assets": {"films": getattr(ast, "FILMS", {}), "film_vf": getattr(ast, "FILM_VF", {}), "footage": getattr(ast, "FOOTAGE", {}), "images": {}, "cut_films": getattr(ast, "CUT_FILMS", [])}}


EPISODE = {"elec": elec}
