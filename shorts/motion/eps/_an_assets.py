"""앤트로픽 편 자료 표 (only-AI 3편) — 화면 담당마다 자기 파일(_an_assets_<a~c>.py)만 고치고 여기서 합침 (2026-11-11).

담당 파일 형식 (퍼블릭 도메인 · 미국 정부 저작물 · CC0 · CC BY 만. CC BY-SA·AP·게티·로이터·유튜브 퍼온 것·앤트로픽 누리집 그림·영상 금지):
  LOCAL   = {"이름": "web/assets/img 안 파일 이름"}               이미 받아 둔 그림
  REMOTE  = {"이름": ("저장할 파일 이름", "위키미디어 파일 이름 또는 전체 주소")}   렌더 때 없으면 받음
  FILMS   = {"영화키": "내려받을 mp4 주소"}                          (잘라 둔 _<영화키>.mp4 가 web/assets/film 에 있으면 안 받음)
  FOOTAGE = {"구간 이름": ("영화키", 시작초, 길이초, 가로화소)}
  FILM_VF = {"영화키": "ffmpeg 필터"}                               (사진 이어 붙인 타임랩스면 "tmix=frames=9")
  MAKE    = {"파일 이름": {"pdf": 주소, "page": 쪽, "dpi": 160, "gray": False}}   손으로 만든 쪽 그림 → 없으면 PDF 에서 다시 그림
  CREDITS = ["설명란 '자료' 줄 (저작자·라이선스)"]
오픈AI 편 자료(_oa_assets)도 같은 이름으로 그대로 씀. 이 편에 쓸 만한 것:
  영상  sen23b_amodei (2023.7.25 상원 법사위, 아모데이 모두 발언 — 미국 정부 저작물) · b_amodei2 (같은 날 다른 답변) · oa_sen23b_3600
  정지  st_amodei (같은 영상 2600초 정지 화면)
  사진  ceos23 (백악관 2023.5.4 AI CEO 회의, PD) · no10 (다우닝가 10번지 2023.5.24, Simon Walker / No 10, CC BY 2.0 — 아모데이·하사비스·올트먼)
        wh_si_a · wh_si_b (백악관 2026.9.29 초지능 오찬, PD — 사진 속 사람 이름은 붙이지 않음) · altman25 (CC BY)
조사 노트의 자료 후보·라이선스: scratchpad/anthropic/research.md 5절 (법원 결정문 쪽 = PD, 헌법 AI 논문 그림 = CC BY 4.0, 클로드 헌법 = CC0).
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
for _p in "abcd":
    try:
        _m = _il.import_module(f"._an_assets_{_p}", __package__)
    except ModuleNotFoundError:
        continue
    IMAGES.update({k: f"assets/img/{f}" for k, f in getattr(_m, "LOCAL", {}).items()})
    for k, (f, src) in getattr(_m, "REMOTE", {}).items():
        IMAGES[k] = f"assets/img/{f}"
        if src:
            DOWNLOAD[f] = src if src.startswith("http") else W + src + "?width=1600"
    DOWNLOAD.update(getattr(_m, "MAKE", {}))                 # MAKE = {"파일": {"pdf": 주소, "page": 쪽, …}} 손으로 만든 쪽 그림을 다시 만드는 법
    FILMS.update(getattr(_m, "FILMS", {}))
    FOOTAGE.update(getattr(_m, "FOOTAGE", {}))
    FILM_VF.update(getattr(_m, "FILM_VF", {}))
    CREDITS.extend(c for c in getattr(_m, "CREDITS", []) if c not in CREDITS)
