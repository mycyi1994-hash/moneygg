"""엔비디아 편 화면 담당 b 의 자료 (형식은 _nv_assets.py 머리말) — 3장 '점 수백만 개' · 4장 '가장 나빴던 해'.

만든 법 (2026-11-11, 다시 만들 때)
- nv_b_monalisa.jpg = Commons 'Mona Lisa, by Leonardo da Vinci, from C2RMF retouched.jpg' (Special:FilePath ?width=1400 → 1920 폭, 1200 폭으로 줄임)
  — 레오나르도 다빈치의 그림(퍼블릭 도메인, Commons LicenseShortName 'Public domain' 2026-11-11 확인). 점 그림의 색도 이 그림에서 뽑음.
- nv_b_bluemarble2012.jpg = NASA images 'GSFC_20171208_Archive_e001386' (Blue Marble 2012, Suomi NPP VIIRS 2012.1.4 합성) ~large — 미국 정부 저작물
- SEC 공시 문서(미국 증권거래위원회 EDGAR 공개 기록) — 원문 htm(scratchpad/nvidia/dl)을 크로미움으로 그대로 그려(글꼴만 Times 호환 Liberation Serif)
  잘라 냄. 도구 = scratchpad/nv_b/tools/secshot.py (형광펜 자리도 함께 뽑음), 좌우 흰 여백만 덧붙임:
    nv_b_8k_20080702.jpg   8-K (2008.7.2) 한 쪽 전체 — Item 8.01 '$150 million to $200 million charge … weak die/packaging material set … notebook systems'
    nv_b_8k_20080918.jpg   8-K (2008.9.18) Item 2.05·5.02 — 약 360명 감원(6.5%) · 임원 성과급 0
    nv_b_pr_20090210.jpg   2009.2.10 실적 발표문(8-K 첨부 99.1) 첫머리~젠슨 인용 'one of our best years of innovation … CUDA and Tesla'
    nv_b_10k_fy09_cuda.jpg 2009 회계연도 10-K — 'over 25,000 developers' · 'Over 100 universities' · 'even General Mills'
    nv_b_10k_fy09_rd.jpg   같은 10-K — 연구개발비 $855.9 million · $691.6 million
    nv_b_10k_fy26_cuda.jpg 2026 회계연도 10-K — 'With our introduction of CUDA in 2006, we opened the parallel processing capabilities of our GPU'
- 타이탄 사진 2장 (Oak Ridge National Laboratory, CC BY 2.0 — Commons·플리커 페이지에서 라이선스 확인 2026-11-11):
  위키미디어가 요청 과다(429)로 막혀 REMOTE 로 둠 → 렌더(ensure_images) 때 받음. 받지 못하면 화면은 분필 그림만 남고 사진 자리는 비어 보임.
"""
LOCAL = {
    "nvb_mona": "nv_b_monalisa.jpg",
    "nvb_earth": "nv_b_bluemarble2012.jpg",
    "nvb_8k0702": "nv_b_8k_20080702.jpg",
    "nvb_8k0918": "nv_b_8k_20080918.jpg",
    "nvb_pr0210": "nv_b_pr_20090210.jpg",
    "nvb_10k09": "nv_b_10k_fy09_cuda.jpg",
    "nvb_10k09rd": "nv_b_10k_fy09_rd.jpg",
    "nvb_10k26": "nv_b_10k_fy26_cuda.jpg",
}
REMOTE = {
    "nvb_titan": ("nv_b_titan_2012.jpg", "Titan_supercomputer_(12507365975).jpg"),          # 2012.10.11 통로 (4724×2892)
    "nvb_titan2": ("nv_b_titan_intro_2012.jpg", "Introducing_Titan_(8134322849).jpg"),      # 2012.10.11 캐비닛 정면 (2685×2015)
}
FILMS: dict = {}
FOOTAGE: dict = {}
FILM_VF: dict = {}
CREDITS = [
    "모나리자: 레오나르도 다빈치 (퍼블릭 도메인, Wikimedia Commons C2RMF 사본) — 점 그림 재연의 색",
    "Blue Marble 2012: NASA / NOAA Suomi NPP VIIRS (미국 정부 저작물)",
    "Photo: Oak Ridge National Laboratory (Titan supercomputer, 2012), CC BY 2.0",
    "엔비디아 SEC 공시 원문 화면: 8-K(2008.7.2 · 2008.9.18) · 실적 발표(2009.2.10) · 10-K(2009 · 2026 회계연도), 미국 증권거래위원회 EDGAR 공개 기록",
]
