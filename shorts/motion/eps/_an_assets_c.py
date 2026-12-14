"""앤트로픽 편 화면 담당 c 의 자료 (형식은 _an_assets.py 머리말) — 5장 '오후 5시의 시한' · 6장 '연습이라고 믿은 AI' (2026-11-11).

법원 기록 (미국 연방 법원 판결문 = 미국 정부 저작물, 퍼블릭 도메인) — scratchpad/anthropic/dl/court 의 PDF 를 pdftoppm -r 200 으로 쪽 그림(1700×2200)으로 뽑음.
  형광펜 자리(쪽 안 비율)는 pdftotext -bbox 로 낱말 상자를 찾아 정함 (도구: scratchpad/an_c/tools/bbox.py, 결과는 _an_vis_c.py 의 BOX).
  anc_pi_p1/p2/p7/p8.jpg = Anthropic PBC v. U.S. Department of War, N.D. Cal. 3:26-cv-01996-RFL Dkt.134 가처분 결정문(2026.3.26) 1·2·7·8쪽
  anc_final_p1.jpg       = 같은 사건 Dkt.251 Order of Final Relief(2026.8.27) 1쪽 ('Anthropic's motion is GRANTED')
  anc_judg_p1.jpg        = 같은 사건 Dkt.252 Judgment(2026.8.27) 1쪽
  anc_pi_p8b · anc_pi_p2b = 8쪽 · 2쪽에서 대본이 인용하지 않은 정치인 게시물 · 비방 인용 문장을 흐리게 한 판 (정치 사안은 담담하게, 2026-11-11 리드 지시)
                           만드는 도구: scratchpad/an_c/tools/blur_pages.py (pdftotext -bbox 낱말 상자로 남길 문장만 또렷하게)
사진
  anc_pentagon_dod.jpg   = Commons 'The Pentagon US Department of Defense building.jpg' — DoD photo by Master Sgt. Ken Hammond, U.S. Air Force
                           (DF-ST-87-06962, 미국 국방부 직원이 직무로 찍은 사진 = 퍼블릭 도메인). Special:FilePath ?width=1600 → 1920×1212
  anc_us_constitution_p1.jpg = Commons 'Constitution of the United States, page 1.jpg' — 미국 국립문서보관소 소장 미국 헌법 원본 첫 쪽 (퍼블릭 도메인). 1920×2324
다시 쓰는 것: st_amodei (2023.7.25 상원 법사위 영상 정지 화면, 미국 정부 저작물) — _oa_assets 에 이미 있음.
지도: web/assets/geo/world.json (Natural Earth, 퍼블릭 도메인) 을 _an_vis_c.py 에서 분필 선으로 그림.
앤트로픽 누리집 글(성명 · 사고 조사 · 미토스 프리뷰 · 연구소 글)은 그림을 쓰지 않고 짧은 문장만 화면에 다시 조판함.
"""
LOCAL: dict = {
    "anc_pi_p1": "anc_pi_p1.jpg",
    "anc_pi_p2": "anc_pi_p2.jpg",
    "anc_pi_p7": "anc_pi_p7.jpg",
    "anc_pi_p8": "anc_pi_p8.jpg",
    "anc_final_p1": "anc_final_p1.jpg",
    "anc_judg_p1": "anc_judg_p1.jpg",
    "anc_pi_p8b": "anc_pi_p8b.jpg",   # 8쪽: 대본이 인용한 게시물 문장만 또렷하게, 나머지 게시물(비방 문구)·헤그세스 게시물은 흐리게
    "anc_pi_p2b": "anc_pi_p2b.jpg",   # 2쪽: 대본에 없는 비방 인용('out of control' 등) 한 문장만 흐리게
    "anc_pi_p23": "anc_pi_p23.jpg",   # (v1.4) 23쪽: 정부(피고) 쪽 주장 'the contract dispute—not Anthropic’s speech—was the motive' (pdftoppm -r 200 -f 23)
}
REMOTE: dict = {   # web/assets 는 git 에 안 올라가므로, 없으면 렌더 때 같은 주소에서 다시 받음
    "anc_pentagon": ("anc_pentagon_dod.jpg", "The_Pentagon_US_Department_of_Defense_building.jpg"),
    "anc_uscon": ("anc_us_constitution_p1.jpg", "Constitution_of_the_United_States,_page_1.jpg"),
}
# (v1.4) 실사 한 컷 — NASA 이미지·영상 라이브러리 'Lights of Human Activity Shine in NASA's Image of Earth at Night'
#   (nasa_id GSFC_20170412_Lights_m12573_EarthAtNight, NASA Goddard 2017-04-12, 1920×1080 30fps 83초) — NASA 저작물(미국 연방 정부, 퍼블릭 도메인).
#   12.5~17.2초 = 자막 없는 밤의 지구(아시아·오스트레일리아 → 아프리카로 돎). 오른쪽 위 작은 NASA 표시는 cine 확대(1.12)로 잘림.
FILMS: dict = {"anc_nasa_night": "https://images-assets.nasa.gov/video/GSFC_20170412_Lights_m12573_EarthAtNight/GSFC_20170412_Lights_m12573_EarthAtNight~large.mp4"}
FOOTAGE: dict = {"anc_nasa_night": ("anc_nasa_night", 12.5, 4.7, 1920)}
FILM_VF: dict = {}
CREDITS: list = [
    "법원 기록: Anthropic PBC v. U.S. Department of War, N.D. Cal. 3:26-cv-01996-RFL — Dkt.134 가처분 결정문(2026.3.26) 1·2·7·8·23쪽, Dkt.251 · 252(2026.8.27) (미국 정부 저작물)",
    "Photo: DoD photo by Master Sgt. Ken Hammond, U.S. Air Force — 펜타곤 (퍼블릭 도메인)",
    "미국 헌법 원본 첫 쪽: 미국 국립문서보관소 (퍼블릭 도메인)",
    "지도: Natural Earth (퍼블릭 도메인)",
    "영상: NASA Goddard Space Flight Center — 'Lights of Human Activity Shine in NASA's Image of Earth at Night' (2017.4.12, images.nasa.gov), 미국 연방 정부 저작물",
]
