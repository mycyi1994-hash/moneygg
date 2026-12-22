"""경제 롱폼 '세계 시가총액 1위 변화의 역사' (topcap · 약칭 tc, 2026-12-20 3판 — 사용자 지적 '훅 부족 초반부'·'이야기가 중구난방' 반영, 약 7분 50초).

질문 하나: 1위에서 내려온 엔비디아는 1위로 돌아올까, 시스코처럼 오래 기다리게 될까?
콜드 오픈(1위가 된 날 샀다면 25년 8개월 = 시스코 → 엔비디아 4위·−45%·국민연금 → 질문) 뒤로는 시간 순서대로, 장마다 단서 하나를 같은 판에 쌓음:
폭락(1929 AT&T — 모두 함께 떨어지면 1위는 안 바뀜) → 도박(1964 IBM — 큰돈을 건 1위는 주문이 답할 때 버팀)
→ 거품(1987 도쿄 NTT · 2000 뉴욕 시스코 — 시대가 부풀린 값으로 앉은 1위는 돌아오지 못함) → 기름값(2019~2024 아람코·애플·엔비디아 — 한때의 사정이 옮긴 1위는 1년 안에 돌아옴)
→ AI 걱정(정점: 1년 넘은 1위·5조 → 애플에 내준 뒤 젠슨 황 퇴임 → 12월 8일 넷째 줄) → 끝: 단서 넷을 엔비디아에 대 봄 → 어디를 보면 되나(남들이 AI 에 쓰는 돈 = 주문)
→ 오늘 순위판 · 애플 = 삼성전자 일곱 개쯤 + 예측 질문.
지금은 대본(_tc_script.py)만 있고, 화면은 비트 메모를 띄우는 임시 판. 화면(_tc_vis.py)·자료(_tc_assets.py)·
소리(mood 'score' 악보)는 연출·미술·소리팀 몫. 썸네일은 시안 D(25년 8개월)로 확정(2026-12-22).
python -m shorts paper topcap --check  (대본·썸네일 검사만)
"""
from __future__ import annotations

import re

from ..paper import pbeat
from ._kit import I
from ._items import V, full
from ._tc_script import (CREDITS_MEDIA, CREDITS_SRC, DESC_HEAD, DESC_NUM, DESC_TAGS, LADDER, S, YT, beat_secs,
                         chapter_lines)

HERO = ["AT&T", "IBM", "NTT", "시스코", "아람코", "애플", "엔비디아", "젠슨 황",
        "마이크로소프트", "삼성전자", "국민연금", "블룸버그", "모닝스타"]
JARGON = ["시가총액", "종가", "보통주", "상장", "매도세", "유가", "주주", "명세", "데이터센터"]
PLAIN_EN = ["AT", "T", "IBM", "NTT", "GE", "AI", "SK"]
MOOD = "score"                                      # 소리팀이 편 전용 악보(ep['score'])를 채움 — 재탕 금지
STALE: list = []

# 대본 b(…, full=("A<번호>", 초)) = 그 비트 말 앞부터 화면 가득 깔 진짜 영상 (자료표 번호 → 구간). 미술팀이 _tc_assets.py 로 옮길 때까지 여기.
# A12 = 자료표 〈New York City, Regional Geography V〉 1921 월가 깃발 1:54~2:10 (2:12 글자 카드 전에서 끊음, 퍼블릭 도메인 PD mark + 1921 출판).
FILMS = {"tc_nyc21": "https://archive.org/download/fc-fc-942/fc-fc-942.mp4"}
FILM_VF = {"tc_nyc21": "crop=iw:ih*0.84:0:0,deflicker=size=5,hqdn3d=1.5:1.5:3:3,unsharp=3:3:0.5:3:3:0"}   # 포드 필름 아래 시간 숫자 잘라 냄 · 무성 영화는 약하게
FOOTAGE = {"tc_wall_flags": ("tc_nyc21", 114.0, 16.0, 1280)}
CLIP_OF = {"A12": "tc_wall_flags"}
# 썸네일 D 그림 = 같은 영화(A12)의 113.8초 한 장면(깃발 + 아래 거리의 사람들, 글자 카드 112초 뒤). 새 기계에서도 같은 장면을 뽑음(assets._film_jpg).
THUMB_IMG = "tc_wall_flags_1921"
IMAGES = {THUMB_IMG: f"assets/img/{THUMB_IMG}.jpg"}
IMG_SRC = {f"{THUMB_IMG}.jpg": {"film": "tc_nyc21", "at": 113.8}}


def _placeholder(note: str, y: int = 440) -> dict:
    return V([I("text", 0, s=note[:60] or "(빈 비트)", x=960, y=y, size=46, font="sans")])


def _pace(cap: str, note: str, kw: dict, depth: int) -> tuple[dict, dict]:
    """대본의 완급 표시(tr · hold · cuts) → 임시 그림판과 비트 설정 (연출팀 06_샷표 가 화면으로 바꿀 때까지).
    tr = 새 그림으로 넘어가는 뜻(cut 은 진짜 컷: 디졸브로 바꾸지 않음) · hold = 앞 그림을 붙듦(임시 글은 아래 줄로 내려 겹치지 않게) ·
    cuts = [(낱말, 그림)…] 한 문장 안에서 그 낱말에 맞춰 진짜 컷 (몰아치기)."""
    v = _placeholder(note, 440 + 110 * min(depth, 3))
    if kw.get("full"):                                              # 화면 가득 진짜 영상을 메모 글 아래에 깖 (첫 15초 가장 센 진짜 자료 — 4.1 흡인력)
        mat, at = kw["full"]
        v["items"].insert(0, full(at, CLIP_OF[mat]))
    extra: dict = {}
    if kw.get("hold"):
        extra["hold"] = True
    elif kw.get("tr"):
        v.update(trans=kw["tr"], trans_fixed=True, **({"hardcut": True} if kw["tr"] == "cut" else {}))
    if kw.get("cuts"):
        extra["cue"] = {f"c{j}": w for j, (w, _n) in enumerate(kw["cuts"])}
        extra["shots"] = [{"at": f"c{j}", "trans": "cut", "items": [I("text", 0, s=n[:60], x=960, y=440, size=46, font="sans")]}
                          for j, (_w, n) in enumerate(kw["cuts"])]
    return v, extra


def topcap() -> dict:
    from ._kit import script_meta
    keys = [kw["k"] for _, _, kw in S]
    assert len(set(keys)) == len(keys), "비트 이름(k)이 겹침"
    beats, depth = [], 0
    for cap, note, kw in S:                                         # k = 비트 이름 (정점·샷 표가 이 이름으로 찾음)
        depth = depth + 1 if kw.get("hold") else 0
        v, extra = _pace(cap, note, kw, depth)
        beats.append(pbeat(round(beat_secs(cap, {}), 2), cap, v, k=kw["k"], **script_meta(kw), **extra))
    desc = "\n".join([*DESC_HEAD, "", *chapter_lines(), "", DESC_TAGS, "", *DESC_NUM, "", "[주요 출처]", *CREDITS_SRC,
                      "", "[자료]", *CREDITS_MEDIA])
    return {"key": "topcap", "series": "econ", "bar": "4.1", "length": (8, 15), "look": "mint", "still": True, "file": "ECON_topcap",
            "yt_title": YT, "desc": desc, "title": ["", ""], "beats": beats, "images": IMAGES, "size": [1920, 1080], "style": "collage",
            "mood": MOOD, "score": {}, "voice": "tc_68257f68bc6e3c161ab5078d", "tts_legacy": False, "tempo": 1.05,
            "mascot": False, "page": 30, "hook_gap": 60, "workers": 3, "outro": 6.0, "crf": 22,
            "tight": (0.9, 0.7), "breathe": (0.6, 0.85, 1.4), "jcut": 0.25, "cue_tail": 1.5,
            "mix": {"phone_db": 16.0, "min_lu": 15.0, "fx_lu": 11.0},
            "nine": False, "r85_rules": {"fall": (0.35, 0.55)}, "promise": ["1위"], "hero": HERO, "jargon": JARGON, "plain_en": PLAIN_EN,
            "story": {"claim": "1위가 돌아오느냐는 1위를 옮긴 까닭이 갈랐다 — 한때의 사정이면 1년 안에 돌아왔고, 시대가 부풀린 값이면 돌아오지 못했다",
                      "words": ["1위", "돌아"], "fall": keys.index("g5"), "turn": keys.index("pk1")},
            "peak": ["pk1", "pk3"],                         # 정적(pk1 pre = 개요 a0) → 1년 넘은 1위·5조 → 11월에도 애플(L7 풀이) → 정적 → 4위·45%(L6 풀이) (정점 ≥ 40초)
            "ladder": LADDER,
            "footage": sorted({it["clip"] for b in beats for it in b["vis"].get("items", []) if it.get("clip")}),
            "assets": {"films": FILMS, "film_vf": FILM_VF, "footage": FOOTAGE, "images": IMG_SRC}}


EPISODE = {"topcap": topcap}


def _thumb(ep):
    """썸네일 시안 D (01_약속 3판, 2026-12-22 사용자가 고름) — 1921 월가 깃발 영상 한 장면(A12, 첫 장면과 같은 그림) + "1위 된 날 샀다면" · "25년 8개월".
    숫자는 대본 첫 비트 o1(F35 · F37)에서 꺼냄. 짝 제목은 1 · 3 (제목 2 는 같은 숫자라 겹침 — 4.6)."""
    hook = next(c for c, _, kw in S if kw["k"] == "o1")
    y, m = re.findall(r"(\d+)년 (\d+)개월", hook)[0]
    assert (y, m) == ("25", "8")
    N0 = {"in": "none"}
    return {"vignette": 0.0, "art": [], "over": [
        I("nxthumb_grad", 0, x=960, y=540, w=1920, h=1080, dir="v", stops=[[0, "#0d1410"], [1, "#030504"]], **N0),
        I("nxthumb_photo", 0, img=THUMB_IMG, x=600, y=540, w=1200, h=1080, fx=0.42, fy=0.5, zoom=1.0,
          grade="grayscale(1) sepia(0.35) contrast(1.2) brightness(0.85)", fade={"r": 300}, **N0),
        I("nxthumb_text", 0, s="1위 된 날 샀다면", x=1440, y=360, size=112, family="Hahmlet", weight=800, fill="#ffffff", maxW=860, **N0),
        I("nxthumb_text", 0, s=f"{y}년 {m}개월", x=1440, y=620, size=200, family="Hahmlet", weight=800, fill="#ffb341", maxW=860, **N0),
    ]}


THUMBS = {"topcap": _thumb}
