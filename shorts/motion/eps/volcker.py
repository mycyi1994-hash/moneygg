"""경제 롱폼 3편 '대통령 대 중앙은행' — 대통령이 금리를 내리라고 하면 내 월급과 대출은 어떻게 될까 (2026-12-08, 약 11분).

1970년대 물가: 닉슨·번스(1970~72 싼 돈) → 청구서(석유·물가 12%·WIN 배지) → 습관이 된 물가 → 볼커(19% 금리·실업 10.8%·물가 2.5%) → 답 → 2026.
이 편의 새 판 = 1970년대 TV·뒤집히는 숫자판·녹음테이프·물가 계기판·가격표·줄어드는 지폐(web/scenes/paper_vk.js),
새 소리 = 코드로 작곡해 실제 악기 사운드폰트로 연주한 70년대 소울·펑크(mood 'seventies', media/vkmusic.py).
대본 = _vk_script.py · 화면 = _vk_vis.py · 자료 = _vk_assets.py.
python -m shorts paper volcker  (미리보기 --preview, 썸네일 --thumb)
"""
from __future__ import annotations

from ..paper import pbeat
from ._kit import I
from ._items import V
from ._vk_assets import CREDITS as _AC, FILM_VF, FILMS, FOOTAGE, IMAGES as _DL
from ._vk_script import CREDITS_SRC, DESC_HEAD, LADDER, S, YT
from ._vk_vis import AMB, HOOKS, MUSN, VIS

HERO = ["닉슨", "번스", "에얼릭먼", "포드", "그린스펀", "카터", "랜스", "볼커", "레이건", "트럼프", "워시"]
JARGON = ["기준금리", "스태그플레이션", "재할인율", "실질 시급", "변동금리", "주택담보대출"]
PLAIN_EN = ["WIN", "TV", "SNS"]

IMAGES = {k.rsplit(".", 1)[0]: f"assets/img/{k}" for k in _DL}
MOOD = "seventies"
STALE: list = []


def _placeholder(note: str) -> dict:
    return V([I("text", 0, s=note[:60] or "(빈 비트)", x=960, y=440, size=46, font="sans")])


def _clips(beats) -> list:
    out = set()
    for b in beats:
        for it in b["vis"].get("items", []):
            if it.get("clip"):
                out.add(it["clip"])
            for _, ch in it.get("src") or []:                                   # vk_tv 채널 바꾸기
                if ch.get("clip"):
                    out.add(ch["clip"])
    return sorted(out)


def volcker() -> dict:
    from ._kit import cues_ok as _cues_ok
    from ._kit import bubble_sfx, fill_boxes
    beats = []
    keys = [kw["k"] for _, _, kw in S]
    assert len(set(keys)) == len(keys), "비트 이름(k)이 겹침"
    for i, (cap, note, kw) in enumerate(S):
        key = kw["k"]                                                        # 화면·음악·장소 소리는 비트 이름으로 찾음 (대본을 고쳐 순서가 바뀌어도 그대로)
        v = VIS.get(key) or {"vis": _placeholder(note), "kw": {}}
        if not _cues_ok(cap, v):
            STALE.append(key)
            print(f"   [경고] 비트 {i} {key} cue 가 자막에 없음 → 임시 화면")
            v = {"vis": _placeholder(note), "kw": {}}
        meta = {k: kw[k] for k in ("hook", "chap", "ask", "pre", "tape") if kw.get(k)}
        if key in HOOKS:
            meta["hook"] = True
        if key in MUSN:
            meta["mus"] = MUSN[key]
        meta.update(v.get("kw") or {})
        fill_boxes(v["vis"])
        if bubble_sfx(v["vis"]):
            meta["sfx"] = list(meta.get("sfx") or []) + bubble_sfx(v["vis"])
        if key in AMB and "amb" not in meta:
            meta["amb"] = AMB[key]
        beats.append(pbeat(5, cap, v["vis"], **meta))
    from ._mint_back import pin_edges, strip_src
    strip_src(beats)
    pin_edges(beats)
    desc = "\n".join([*DESC_HEAD, "", "[주요 출처]", *CREDITS_SRC, "", "[자료]", *[f"- {c}" for c in _AC], "",
                      "#금리 #인플레이션 #연준 #볼커 #닉슨 #물가 #대출 #경제 #역사 #한국은행"])
    return {"key": "volcker", "series": "econ", "length": (9, 15), "look": "mint", "still": True, "file": "ECON_03_president_vs_fed", "yt_title": YT,
            "desc": desc, "title": ["", ""], "beats": beats, "images": IMAGES, "geo": "assets/geo/world.json", "size": [1920, 1080], "style": "collage",
            "mood": MOOD, "music_vary": True, "voice": "tc_68257f68bc6e3c161ab5078d", "tts_legacy": False, "tempo": 1.05,
            "mascot": False, "page": 30, "hook_gap": 60, "hook_shake": 0.2, "workers": 3, "outro": 6.0, "crf": 22, "tc_silence": 200,
            "tight": (0.9, 0.7), "breathe": (0.6, 0.85, 1.4), "jcut": 0.25, "cue_tail": 1.5,
            "mix": {"phone_db": 16.0, "min_lu": 15.0, "fx_lu": 11.0},
            "nine": False, "r85_rules": {"fall": (0.35, 0.55)}, "promise": ["금리", "대출"], "hero": HERO, "jargon": JARGON, "plain_en": PLAIN_EN,
            "story": {"claim": "대통령 말대로 금리를 내리면 당장은 대출이 싸지지만, 청구서는 몇 년 뒤 물가로 오고 그 청구서는 더 높은 금리와 실업으로 갚는다",
                      "words": ["금리", "대출"], "fall": keys.index("c2_cpi74"), "turn": keys.index("c4_1984")},
            "ladder": LADDER,
            "footage": _clips(beats),
            "assets": {"films": FILMS, "footage": FOOTAGE, "images": {}, "film_vf": FILM_VF},
            "sources": _DL}                                          # 그림 원래 주소 (밀착 인화지에서 잘라 낸 것은 다시 받으면 다름 → 백업 브랜치가 먼저)


EPISODE = {"volcker": volcker}


def _thumb(ep):
    """썸네일 — 왼쪽 볼커 사진(1983) + 오른쪽 '대통령 vs 중앙은행 · 대출 이자 18.6%'. 숫자는 대본 첫 비트에서 꺼냄."""
    import re
    first = S[0][0]
    rate = re.findall(r"(\d+\.\d)%", first)[0]
    assert rate == "18.6"
    N0 = {"in": "none"}
    return {"vignette": 0.0, "art": [], "over": [
        I("nxthumb_grad", 0, x=960, y=540, w=1920, h=1080, dir="v", stops=[[0, "#1a120c"], [1, "#050403"]], **N0),
        I("nxthumb_grad", 0, x=560, y=560, w=1200, h=1080, dir="r", r=620, stops=[[0, "rgba(226,140,48,0.30)"], [1, "rgba(0,0,0,0)"]], **N0),
        I("nxthumb_photo", 0, img="vk_volcker_senate1983", x=420, y=540, w=840, h=1080, fx=0.55, fy=0.34, zoom=1.22,       # 볼커 (의회도서관, 1983) — 필름 구멍 줄은 잘라 냄
          grade="grayscale(1) sepia(0.45) contrast(1.22) brightness(0.86)", fade={"r": 320, "b": 120, "t": 60}, **N0),
        I("nxthumb_text", 0, s="[대통령 vs 중앙은행]", x=1370, y=200, size=84, family="Hahmlet", weight=800, fill="#ffffff", box="#b3121f", **N0),
        I("nxthumb_text", 0, s=f"대출 이자 {rate}%", x=1370, y=430, size=140, family="Hahmlet", weight=800, fill="#ffb341", maxW=1000, **N0),
        I("nxthumb_text", 0, s="금리 내리라던 대통령", x=1370, y=640, size=96, family="Hahmlet", weight=800, fill="#ffffff", maxW=1000, **N0),
        I("nxthumb_text", 0, s="10년 뒤 청구서", x=1370, y=820, size=96, family="Hahmlet", weight=800, fill="#ffffff", **N0),
    ]}


THUMBS = {"volcker": _thumb}
