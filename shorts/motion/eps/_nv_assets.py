"""엔비디아 편 자료 표 (only-AI 2편) — 화면 담당마다 자기 파일(_nv_assets_<a~e>.py)만 고치고 여기서 합침 (2026-11-11).

담당 파일 형식 (퍼블릭 도메인 · 미국 정부 저작물 · CC0 · CC BY 만. CC BY-SA·AP·게티·로이터·유튜브 퍼온 것·엔비디아 제공 사진 금지):
  LOCAL   = {"이름": "web/assets/img 안 파일 이름"}               이미 받아 둔 그림
  REMOTE  = {"이름": ("저장할 파일 이름", "위키미디어 파일 이름 또는 전체 주소")}   렌더 때 없으면 받음
  FILMS   = {"영화키": "내려받을 mp4 주소"}                          (잘라 둔 _<영화키>.mp4 가 web/assets/film 에 있으면 안 받음)
  FOOTAGE = {"구간 이름": ("영화키", 시작초, 길이초, 가로화소)}
  FILM_VF = {"영화키": "ffmpeg 필터"}                               (사진 이어 붙인 타임랩스면 "tmix=frames=9")
  CREDITS = ["설명란 '자료' 줄 (저작자·라이선스)"]
오픈AI 편 자료(_oa_assets: 상원·백악관 영상, 위성, 알렉스넷 칩 사진 등)도 그대로 쓸 수 있음 — 같은 이름으로 부르면 됨.
"""
import importlib as _il

from . import _oa_assets as _OA

W = "https://commons.wikimedia.org/wiki/Special:FilePath/"
IMAGES = dict(_OA.IMAGES)
DOWNLOAD = dict(_OA.DOWNLOAD)
FOOTAGE = dict(_OA.FOOTAGE)
FILM_VF = dict(_OA.FILM_VF)
FILMS: dict = {}
CREDITS: list = []
for _p in "abcde":
    try:
        _m = _il.import_module(f"._nv_assets_{_p}", __package__)
    except ModuleNotFoundError:
        continue
    IMAGES.update({k: f"assets/img/{f}" for k, f in getattr(_m, "LOCAL", {}).items()})
    for k, (f, src) in getattr(_m, "REMOTE", {}).items():
        IMAGES[k] = f"assets/img/{f}"
        if src:
            DOWNLOAD[f] = src if src.startswith("http") else W + src + "?width=1600"
    FILMS.update(getattr(_m, "FILMS", {}))
    FOOTAGE.update(getattr(_m, "FOOTAGE", {}))
    FILM_VF.update(getattr(_m, "FILM_VF", {}))
    CREDITS.extend(c for c in getattr(_m, "CREDITS", []) if c not in CREDITS)
