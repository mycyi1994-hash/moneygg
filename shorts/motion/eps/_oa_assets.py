"""오픈AI 편 자료 표 (only-AI 1편). 조사: scratchpad/openai (research.md · facts.csv · footage.json · images.json, 2026-11-09).

움직이는 자료 (모두 미국 연방 정부 저작물 = 퍼블릭 도메인, 위성은 코페르니쿠스 자유 이용)
  상원 청문회 HLS 에서 쓸 구간만 잘라 web/assets/film/_oa_<출처>_<시작초>.mp4 로 둠 (자르는 스크립트: docs/only_AI/분석도구/oa_cut.py).
  sen23  = 2023-05-16 상원 법사위 'Oversight of A.I.: Rules for AI' (올트먼·몽고메리·마커스, S. Hrg. 118-037)
  sen23b = 2023-07-25 상원 법사위 'Principles for Regulation' (아모데이·벤지오·러셀, S. Hrg. 118-108)
  sen24  = 2024-09-17 상원 법사위 'Insiders' Perspectives' (토너·손더스)
  sen25  = 2025-05-08 상원 상무위 'Winning the AI Race' (올트먼, S. Hrg. 119-143)
  sen26  = 2026-09-30 상원 국토안보위 소위 'Rogue AI' (홀리·코코타일로)
  wh25   = 2025-01-21 백악관 스타게이트 발표 (archive.org 사본 360p — 작은 TV 틀로)
  nasa   = NASA SVS 5634 밤 불빛 변화 (NASA's Scientific Visualization Studio)
  s2tl   = Sentinel-2 L2A 애빌린 월별 34장 타임랩스 (Contains modified Copernicus Sentinel data 2024–2026)
사진: 위키미디어 공용 CC BY · 백악관 공식 사진(퍼블릭 도메인) · 상원·백악관 영상 정지 화면 · 법원 공개 기록 · 위성.
"""

CUTS = {   # 이름: 길이(초) — 원본에서 잘라 둔 구간
    "oa_sen23_1140": 300, "oa_sen23_2185": 235, "oa_sen23_3180": 140, "oa_sen23_3900": 60, "oa_sen23_4380": 60,
    "oa_sen23_2460": 140, "oa_sen23_2700": 250, "oa_sen23b_2550": 170, "oa_sen23b_3600": 60, "oa_sen23b_4200": 200,
    "oa_sen24_1500": 30, "oa_sen24_2550": 170, "oa_sen24_4050": 300, "oa_sen24_2850": 150,
    "oa_sen25_1785": 250, "oa_sen25_2040": 35, "oa_sen25_4200": 60, "oa_sen25_4500": 60, "oa_sen25_5550": 60,
    "oa_sen26_1300": 360, "oa_sen26_1650": 120, "oa_sen26_1800": 300, "oa_sen26_2250": 200, "oa_sen26_3150": 150, "oa_sen26_7800": 60,
    "oa_wh25_0": 25, "oa_wh25_60": 230, "oa_wh25_300": 120, "oa_wh25_420": 115, "oa_wh25_538": 87, "oa_wh25_630": 330,
    "oa_nasa_21": 12, "oa_nasa_0": 8, "oa_nasa_51": 9, "oa_s2tl": 11.3,
}
# 화면에 쓸 이름: (잘라 둔 파일, 그 안의 시작 초, 길이 초, 가로 화소)
# 2026-11-11 기준: 사진을 이어 붙인 타임랩스는 0.3초(9프레임) 겹쳐 바뀌게 — 한 장씩 툭툭 바뀌면 깜빡이고 끊겨 보임
FILM_VF = {"oa_s2tl": "tmix=frames=9"}

FOOTAGE = {k: (k, 0, v, 1280) for k, v in CUTS.items()}
FOOTAGE.update({
    "sen25_abilene": ("oa_sen25_1785", 78, 14, 1280),      # 1863~1877초: '어제 애빌린에… 세계 최대 AI 훈련 시설'
    "sen25_open": ("oa_sen25_1785", 20, 30, 1280),         # 올트먼 모두 발언
    "sen25_room": ("oa_sen25_2040", 0, 20, 1280),          # 청문회장 전경
    "sen25_qa": ("oa_sen25_4200", 0, 40, 1280),
    "sen23_altman": ("oa_sen23_2185", 30, 40, 1280),       # 올트먼 모두 발언 (종이 원고)
    "sen23_altman2": ("oa_sen23_3180", 10, 40, 1280),
    "sen23_altman3": ("oa_sen23_3900", 0, 40, 1280),
    "sen23_open": ("oa_sen23_1140", 0, 40, 1280),          # 블루먼솔 개회 (AI 복제 목소리)
    "sen23b_amodei": ("oa_sen23b_2550", 10, 40, 1280),
    "sen24_toner": ("oa_sen24_2550", 10, 40, 1280),
    "sen24_room": ("oa_sen24_1500", 0, 25, 1280),
    "sen24_saunders": ("oa_sen24_2850", 10, 30, 1280),
    "sen26_hawley": ("oa_sen26_1300", 45, 40, 1280),
    "sen26_kokotajlo": ("oa_sen26_3150", 10, 40, 1280),
    "wh_walkin": ("oa_wh25_0", 0, 25, 640),
    "wh_trump": ("oa_wh25_60", 5, 40, 640),
    "wh_ellison": ("oa_wh25_300", 5, 30, 640),
    "wh_son": ("oa_wh25_420", 5, 30, 640),
    "wh_altman": ("oa_wh25_538", 3, 40, 640),
    "wh_group": ("oa_wh25_630", 10, 40, 640),
    "nasa_us": ("oa_nasa_21", 0, 12, 1280),
    "nasa_asia": ("oa_nasa_0", 0, 8, 1280),
    "s2_all": ("oa_s2tl", 0, 11.3, 1280),
    "s2_early": ("oa_s2tl", 0, 4.4, 1280),                 # 2024-01 빈 들판 → 2024-12 첫 두 동 뼈대
    "s2_late": ("oa_s2tl", 6.5, 4.8, 1280),                # 2025-09 1동 가동 → 2026-10 8동
    "b_amodei2": ("oa_sen23b_4200", 0, 26, 1280),          # 아모데이 (2023.7.25 상원 법사위, 다른 답변)
    "b_altman23": ("oa_sen23_2185", 130, 25, 1280),        # 올트먼 모두 발언 뒷부분 (2023.5.16)
    "b_altman25": ("oa_sen25_5550", 8, 36, 1280),          # 올트먼 답변 (2025.5.8 상원 상무위)
})

W = "https://commons.wikimedia.org/wiki/Special:FilePath/"
_REMOTE = {
    "altman09": ("oa_p_altman_2009.jpg", "Sam_Altman_in_2009.jpg"),
    "altman22": ("oa_p_altman_2022.jpg", "Sam_Altman_November_2022.jpg"),
    "altman25": ("oa_p_altman_ted2025.jpg", "Sam_Altman_speaking_at_TED.jpg"),
    "altman_tc17": ("oa_p_altman_tc2017.jpg", "Sam_Altman_-_TechCrunch_Disrupt_SF_2017_(36522988343).jpg"),
    "altman_tc19": ("oa_p_altman_tc2019.jpg", "Sam_Altman_TechCrunch_SF_2019_Day_2_Oct_3_(cropped).jpg"),
    "altman_son": ("oa_p_altman_son_kantei.jpg", None),
    "sutskever": ("oa_p_sutskever_2014.jpg", None),
    "brockman": ("oa_p_brockman_2019.jpg", "Greg_Brockman,_2019.jpg"),
    "musk": ("oa_p_musk_eaglobal_2015.jpg", "AI_Existential_Risk_panel_at_EA_Global.jpg"),
    "ceos23": ("oa_p_harris_ai_ceos_2023.jpg", "V20230504LJ-0199-2.jpg"),
    "no10": ("oa_p_no10_ai_2023.jpg", "The_Prime_Minister_meets_with_AI_developers.jpg"),
    "lecun": ("oa_p_lecun_ec_2026.jpg", None),
    "murati": ("oa_p_murati_2026.jpg", None),
    "wh_si_a": ("oa_p_wh_si_lunch_2026a.jpg", None),
    "wh_si_b": ("oa_p_wh_si_lunch_2026b.jpg", None),
}
_LOCAL = {
    "court1": "oa_court_complaint_p1.png", "court2": "oa_court_complaint_p2.png",
    "s2_before": "oa_s2_before.png", "s2_after": "oa_s2_after.png",
    "st_sen23_altman": "oa_still_sen2023_altman_2230s.jpg", "st_sen23_altman2": "oa_still_sen2023_altman_3200s.jpg",
    "st_amodei": "oa_still_sen2023_amodei_2600s.jpg", "st_toner": "oa_still_sen2024_toner_2600s.jpg",
    "st_sen25_altman": "oa_still_sen2025_altman_1868s.jpg", "st_sen25_room": "oa_still_sen2025_room_2050s.jpg",
    "st_hawley": "oa_still_sen2026_hawley_1400s.jpg", "st_kokotajlo": "oa_still_sen2026_kokotajlo_3200s.jpg",
    "st_wh_walkin": "oa_still_wh2025_walkin_8s.jpg", "st_wh_altman": "oa_still_wh2025_altman_570s.jpg",
    "st_wh_group": "oa_still_wh2025_group_800s.jpg",
    "naip22": "oa_naip2022.jpg",                 # USDA NAIP 2022-07-26 0.6m 항공사진 (퍼블릭 도메인), s2_before 와 같은 범위 -99.816,32.476 ~ -99.758,32.519
    "frontier": "oa_p_frontier_aisle.jpg",       # Commons 'Frontier supercomputer (25).jpg' — Oak Ridge National Laboratory, CC BY 2.0
}
IMAGES = {k: f"assets/img/{f}" for k, (f, _) in _REMOTE.items()}
IMAGES.update({k: f"assets/img/{f}" for k, f in _LOCAL.items()})
DOWNLOAD = {f: (W + src + "?width=1600") for f, src in _REMOTE.values() if src}       # 위키미디어에서 다시 받을 주소 (이미 받은 건 그대로 씀)

CREDITS = [   # 설명란 '자료' 줄
    "Sentinel-2 위성 사진: Contains modified Copernicus Sentinel data 2024–2026",
    "지도: Natural Earth (퍼블릭 도메인)",
    "항공사진: USDA Farm Service Agency, National Agriculture Imagery Program (NAIP) 2022 (퍼블릭 도메인)",
    "Photo: Oak Ridge National Laboratory (Frontier supercomputer), CC BY 2.0",
    "밤 불빛: NASA's Scientific Visualization Studio (SVS 5634)",
    "청문회 영상: 미국 상원 법사위원회(2023.5.16 · 2023.7.25 · 2024.9.17) · 상무위원회(2025.5.8) · 국토안보위원회(2026.9.30), 미국 연방 정부 저작물",
    "백악관 영상·사진: The White House (2025.1.21 스타게이트 발표, 2026.9.29) · Official White House Photo by Lawrence Jackson (2023.5.4)",
    "Photo: Phil Glockner, CC BY 2.0 · Village Global (Flickr), CC BY 2.0 · Steve Jurvetson, CC BY 2.0",   # TechCrunch 사진(게티 촬영 표기)은 쓰지 않음 (2026-11-10)
    "Photo: Prime Minister's Office of Japan, CC BY 4.0 · Image: The Simulation #361 (YouTube), CC BY 3.0",
    "Photo: Robbie Shade, CC BY 2.0 · Simon Walker / No 10 Downing Street, CC BY 2.0 · Fritzchens Fritz (GTX 580), CC0",
    "Photo: © European Union, 2026 — Nicolas Kovarik, CC BY 4.0 · SWinxy, CC BY 4.0",
    "데이터: Epoch AI (CC BY 4.0) — Notable AI Models · AI Data Centers (애빌린) · 논문 첫 쪽: Villalobos et al., arXiv 2211.04325 (CC BY 4.0)",
    "법원 기록: Musk v. Altman, N.D. Cal. 4:24-cv-04722 (공개 기록) · Photo: Carol M. Highsmith, Library of Congress (퍼블릭 도메인, LCCN 2011632566)",
]


# 구간별(g1~g7) 새 자료 — 각 구간 담당이 자기 파일(_oa_assets_g<n>.py)의 LOCAL·CREDITS 만 고침 (2026-11-10)
import importlib as _il
for _g in [f"g{i}" for i in range(1, 8)] + [f"h{i}" for i in range(1, 6)]:     # h = 대본 v2 화면 (2026-11-11) · h5 = 대본 v2.2
    try:
        _m = _il.import_module(f"._oa_assets_{_g}", __package__)
    except ModuleNotFoundError:
        continue
    IMAGES.update({k: f"assets/img/{f}" for k, f in getattr(_m, "LOCAL", {}).items()})
    CREDITS.extend(c for c in getattr(_m, "CREDITS", []) if c not in CREDITS)
    CUTS.update(getattr(_m, "CUTS", {}))                      # h5 부터: 새 실사(미국 정부 저작물)도 구간 파일에서 합침
    FOOTAGE.update(getattr(_m, "FOOTAGE", {}))
