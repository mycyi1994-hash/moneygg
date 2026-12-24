"""인구는 줄어드는데 집값은 왜 오를까 편(housing) 자료 표.
권리 = docs/편/housing/07_검수_권리.md 에서 '써도 됨'·'조건부'인 것만. 번호(A..)와 구간 = docs/편/housing/03_자료표.md.

IMAGES = {파일: 원래 주소} · FILMS = {영화: 주소} (받은 파일 = web/assets/film/_<영화>.mp4) · FOOTAGE = {구간: (영화, 시작초, 길이, 가로)}_GLC = '영상: Global Lives Project, "Seunghwan Seo - Seoul, Korea" (2013), CC BY 3.0, archive.org (일부 잘라냄·번호판 흐림 처리)'

CREDIT_OF = {그림 파일 또는 영화: 설명란 한 줄} · CREDITS = 그 줄 전부(겹침 없이). 설명란에는 화면에 실제로 쓴 것만 골라 적을 것.

- 자료표 구간은 1초 시트로 정한 것이라 시작·끝 1초 안에 슬레이트·흰 화면·앞뒤 장면이 묻어 있는 곳이 있었음 → 그만큼만 안쪽으로 줄임
  (주석의 '표 a~b' = 자료표 값). 구간은 시작·끝 프레임과 0.5초 시트로 글자 카드·검은 화면이 없는지 봄. '속 컷' = 구간 안에서 장면이 바뀌는 시각.
- 넣지 않음: 권리 '쓰지 않음'(A40~A47, A60 사진, A64, A88, A89, A92~A94, A97) · A36(1950 피난, 자료표에서 이 편에는 쓰지 않기로 함) ·
  111-adc-5403(A39, 자료표에 쓸 구간이 없음) · 직접 그릴 그림(A66~A78, A81, A82, A84, A87: 받은 파일 없음).
- python -m shorts.motion.eps._hp_assets = 파일이 다 있는지, 구간이 영화 길이 안인지 검사.
"""

_WM = "https://commons.wikimedia.org/wiki/Special:FilePath/{}?width={}"
_NASA = "https://images-assets.nasa.gov/image/{0}/{0}~large.jpg"
_IA = "https://archive.org/download/"
_GL = _IA + "globallivesproject_Seunghwan_Seo_2013_kor_Seoul_KR-11-{0}/globallivesproject_Seunghwan_Seo_2013_kor_Seoul_KR-11-{0}.mov"

IMAGES = {
    # NASA 우주정거장 밤 사진 (미국 정부 저작물)
    "hp_iss37.jpg": _NASA.format("iss037e005370"),              # A53 한밤의 남한 전체, 수도권만 하얗게 (2013-10-03) — 이 편의 핵심 그림
    "hp_iss38.jpg": _NASA.format("iss038e038300"),              # A54 어두운 바다 사이 남한 불빛, 지구 가장자리 (2014-01-30)
    "hp_iss_seoul_night.jpg": _NASA.format("iss073e0003716"),   # A55 서울과 한강, 도로 불빛 그물 (2025-04-24 새벽)
    "hp_iss_seoul_day.jpg": _NASA.format("iss072e757318"),      # A56 서울과 한강 (2025-03-05 밤, 파일 이름만 day)
    "hp_iss66.jpg": _NASA.format("iss066e158841"),              # A57 한강 가까이 당긴 야경 (2022-03-08)
    "hp_iss62.jpg": _NASA.format("iss062e082060"),              # A58 수도권 전체 야경 (2020-03-05)
    "hp_iss64.jpg": _NASA.format("iss064e023844"),              # A59 한강과 강남·송파 격자 도로 (2021-01-16), 어두움 → 밝기 올림
    # 위키미디어 공용 (CC0·CC BY·퍼블릭 도메인)
    "hp_apgujeong_hy.jpg": _WM.format("Apgujeong_20181213_101214.jpg", 1920),          # A48 눈 치우는 사람, 압구정 단지 길 (2018)
    "hp_dangsan_night.jpg": _WM.format("Dangsan_Railway_Bridge_Night_View.jpg", 1280),  # A49 당산철교 야경 (2020). 조건: 원래 구도로만, 고층 확대·썸네일 금지
    "hp_seoulstn2025.jpg": _WM.format("20250429_%EC%84%9C%EC%9A%B8%EC%97%AD.jpg", 1280),  # A50 서울역 앞 (2025, 세로)
    "hp_yokjido_empty.jpg": _WM.format("Abandoned_homes_in_Yokjido_Island_in_2025.jpg", 1920),   # A51 욕지도 빈집 (2025)
    "hp_cm_lwt_seongsu.jpg": _WM.format("Seongsu_Bridge_and_Lotte_World_Tower.jpg", 1920),       # A90 다리 밑에서 본 한강·성수대교 (2020). 타워 쪽으로 다가가기 금지
    "hp_cm_sanggye.jpg": _WM.format("Cityscape_of_Sanggye_3%2C_4%2C_5_Dong.jpg", 1920),          # A91 노원 상계 전경 (2021). 조건: 전경 그대로만, 특정 동 확대·썸네일 금지
    "hp_cm_aptrows.jpg": _WM.format("Seoul_Apartment_Buildings_(1509272335).jpg", 1920),         # A95 끝없는 아파트 단지 (2007). 조건: 전경 그대로만, 확대·썸네일 금지, 아래 HYUNDAI 간판 잘라 냄
    # A96 저녁 아파트 줄과 강변 공원 (2012). 조건: 확대·썸네일 금지, 동네 이름 달지 않기. 받은 파일은 흰 테두리를 잘라 낸 1836x1369 (다시 받으면 테두리가 붙어 옴 → 백업 브랜치)
    "hp_cm_seoul2012.jpg": _WM.format("September_Asia_Backstrike_City_Seoul_Corea_-_Master_Asia_Photography_2012_-_panoramio_(6).jpg", 1920),
    "hp_cm_hangang_night.jpg": _WM.format("Hangang_20171020_224204.jpg", 1920),        # A98 아주 어두운 한강 밤 (2017), 예비 → 밝기 올림
    "hp_cm_bok_museum.jpg": _WM.format("Bank_of_Korea_Museum_20240219.jpg", 1920),     # A99 한국은행 화폐박물관 (2024). 번호판 확대 금지
    "hp_cm_bok_2007.jpg": _WM.format("Bank_of_Korea_20070103.jpg", 1920),              # A100 같은 건물 (2007). 현수막 = 2007년 새 돈 안내 → 2008년 화면에 쓸 때 주의
}

FILMS = {
    "kr45rail": _IA + "gov.archives.arc.19239/gov.archives.arc.18132_512kb.mp4",       # 1945-10 서울역 (111-ADC-5440). 받은 것은 320x240, 같은 곳에 640x480 원본 .mpeg(496MB) 있음
    "kr46rations": _IA + "111-adc-6102/111-adc-6102.mp4",        # 1946 한국 (서울인지 확인 안 됨)
    "kr47indep": _IA + "111-adc-6919/111-adc-6919.mp4",          # 1947-11 서울
    "kr50flour": _IA + "111-adc-8528/111-adc-8528.mp4",          # 1950-11 서울 밀가루 배급
    "kr50straw": _IA + "111-adc-8836/111-adc-8836.mp4",          # 1950 서울 짚 꼬는 사람 (312초 뒤는 평양·원산 → 쓰지 않음)
    "kr52dust": _IA + "111-lc-29484/111-lc-29484.mp4",           # 1952-03 서울 시장
    # The Big Picture 원본(27분 52초, 1.36GB)에서 640x480 으로 잘라 만든 두 조각 — 이 주소로 다시 받으면 전체가 와서 아래 초가 안 맞음(check 가 길이로 잡음).
    # 다시 만들 때: 원본의 약 102.5초부터 93.46초 = market, 약 768.5초부터 193.56초 = build
    "kr55assist_market": _IA + "gov.archives.arc.2569541/gov.archives.arc.2569541.mpeg",
    "kr55assist_build": _IA + "gov.archives.arc.2569541/gov.archives.arc.2569541.mpeg",
    "kr60anniv": _IA + "111-lc-43750/111-lc-43750.mp4",          # 1960-05 한국 (도시·누구 집인지 모름)
    # 자료표의 _hp_nasa_bm_korea.mp4 는 이 원본 32.4~37.0초를 잘라 낸 것 → 주소로 다시 만들 수 있게 원본 + 아래 FILM_VF 로 같은 그림을 냄
    "hp_nasa_blackmarble": "https://images-assets.nasa.gov/video/GSFC_20170412_Lights_m12573_EarthAtNight/GSFC_20170412_Lights_m12573_EarthAtNight~orig.mp4",
    # 요즘 서울 (2013 Global Lives · 2009 지하철) — 원본(.mov, 편당 25GB)에서 잘라 만든 조각. 주소로 받으면 전체가 옴 → 백업 브랜치에서 되살림 (CUT_FILMS).
    # 각 줄 주석 = 원본 안의 시작초. a_apt_enter·a_realtor 는 상호·전화번호가 주인공이라 넣지 않음.
    "gl_a_corridor": _GL.format("173000-175959"),  # 497.5초
    "gl_a_towers": _GL.format("163000-165959"),  # 1752.6초
    "gl_a_mailbox": _GL.format("173000-175959"),  # 592.3초
    "gl_a_wall_road": _GL.format("163000-165959"),  # 1612초
    "gl_a_apt_road": _GL.format("173000-175959"),  # 283초
    "gl_a_blvd": _GL.format("173000-175959"),  # 38초
    "gl_a_alley_walk": _GL.format("173000-175959"),  # 1442.2초
    "gl_b_river_apt": _GL.format("183000-185959"),  # 1241.0초
    "gl_b_apt_road": _GL.format("183000-185959"),  # 1544.0초
    "gl_b_hill_alley": _GL.format("183000-185959"),  # 475.0초
    "gl_b_river_view": _GL.format("183000-185959"),  # 1220.4초
    "gl_b_jam_ridge": _GL.format("180000-182959"),  # 973.0초
    "gl_b_gate_alley": _GL.format("183000-185959"),  # 101.5초
    "gl_b_stone_stairs": _GL.format("183000-185959"),  # 157.0초
    "gl_b_tower_dusk": _GL.format("183000-185959"),  # 1366.0초
    "gl_b_villa_walk": _GL.format("183000-185959"),  # 320.0초
    "gl_b_doorway": _GL.format("183000-185959"),  # 249.0초
    "gl_c_night_lights1": _GL.format("223000-225959"),  # 949.5초
    "gl_c_night_taillights1": _GL.format("223000-225959"),  # 279초
    "gl_c_night_corridor1": _GL.format("223000-225959"),  # 503.5초
    "gl_c_night_mailbox1": _GL.format("223000-225959"),  # 377.8초
    "gl_c_night_signal1": _GL.format("223000-225959"),  # 342초
    "gl_c_night_avenue1": _GL.format("223000-225959"),  # 303.5초
    "gl_c_subway_arrive1": _IA + "sights-and-sounds-of-seoul-07-16-2009/Sights%20and%20Sounds%20of%20Seoul%2007-16-2009.MOV",  # 15초
    "gl_c_night_wide1": _GL.format("223000-225959"),  # 1031.5초
}

FILM_LEN = {"kr45rail": 480.25, "kr46rations": 350.38, "kr47indep": 496.83, "kr50flour": 571.90, "kr50straw": 520.02, "kr52dust": 175.07,
            "kr55assist_market": 93.46, "kr55assist_build": 193.56, "kr60anniv": 556.92, "hp_nasa_blackmarble": 83.25,   # 받은 파일의 길이(초)
            "gl_a_corridor": 8.01, "gl_a_towers": 4.34, "gl_a_mailbox": 6.3, "gl_a_wall_road": 10.01, "gl_a_apt_road": 5.51, "gl_a_blvd": 5.84, "gl_a_alley_walk": 8.01, "gl_b_river_apt": 7.42, "gl_b_apt_road": 7.63, "gl_b_hill_alley": 8.51, "gl_b_river_view": 3.96, "gl_b_jam_ridge": 6.51, "gl_b_gate_alley": 10.01, "gl_b_stone_stairs": 7.51, "gl_b_tower_dusk": 9.93, "gl_b_villa_walk": 5.63, "gl_b_doorway": 4.0, "gl_c_night_lights1": 5.0, "gl_c_night_taillights1": 4.5, "gl_c_night_corridor1": 5.51, "gl_c_night_mailbox1": 4.21, "gl_c_night_signal1": 4.5, "gl_c_night_avenue1": 6.01, "gl_c_subway_arrive1": 8.0, "gl_c_night_wide1": 6.01}

_RESTORE = "hqdn3d=2:2:3:3,unsharp=5:5:0.5"
_SAR = "scale=iw*sar:ih,setsar=1,"                               # 720x480 화소 비율(10:11) 바로잡기
_EDGE = "crop=708:472:6:4," + _SAR                               # 필름 창 검은 가장자리
_LIFT55 = "crop=620:466:9:6,curves=all='0/0 0.25/0.40 0.62/1',"  # 양옆 검은 줄 잘라 내고 어두운 화면 밝기 올림
FILM_VF = {
    "kr45rail": "crop=314:236:3:2," + _RESTORE,
    "kr46rations": _SAR + _RESTORE, "kr47indep": _EDGE + _RESTORE, "kr50flour": _EDGE + _RESTORE,
    "kr50straw": _EDGE + "curves=all='0/0 0.25/0.36 0.62/1'," + _RESTORE,
    "kr52dust": "crop=676:456:24:6," + _SAR + "hue=s=0," + _RESTORE,                    # 둥근 창 모서리·붉은 테두리 잘라 냄
    "kr55assist_market": _LIFT55 + _RESTORE, "kr55assist_build": _LIFT55 + _RESTORE,
    "kr60anniv": "crop=1440:1080:240:0,curves=all='0/0 0.12/0.06 0.3/0.42 0.6/1'," + _RESTORE,   # 가운데 4:3 만, 뿌연 회색 펴기
    "hp_nasa_blackmarble": "crop=1670:940:0:140",                # 왼쪽 위 글·오른쪽 위 NASA 로고 잘라 냄
}

FOOTAGE = {
    # 1945-10 서울역 — 화면 글 '1945 서울역'. 268~305초(A35 셋째 구간)는 A60·A65 와 같은 장면이라 따로 두지 않음
    "hp_45_square": ("kr45rail", 40.55, 33.45, 1280),      # A35 표 40~74: 역 앞 광장, 짐 놓고 앉은 사람들·인파 (속 컷 48.6·56.8·61.7·67.7, 뒤 둘은 흰 번쩍임)
    "hp_45_street": ("kr45rail", 201.0, 19.5, 1280),       # A35 표 201~221: 큰길의 사람·우마차·버스 (207초쯤부터 길에 앉은 아기가 작게 보임)
    "hp_45_boxcar_line": ("kr45rail", 268.0, 27.0, 1280),  # A60 화물열차 앞에 줄지어 선 사람들 (속 컷 279.6)
    "hp_45_boarding": ("kr45rail", 296.3, 20.7, 1280),     # A65 표 296~317: 화물열차 문으로 올라타는 사람들
    "hp_45_steam": ("kr45rail", 411.0, 20.0, 1280),        # A61 증기기관차가 멀어짐, 화면 글 '1945'
    # 1946 — 화면 글 '1946'만
    "hp_46_carts": ("kr46rations", 6.45, 23.55, 1280),     # A62 표 6~30: 짐을 가득 실은 우마차 (속 컷 9.4·14.6·20.0·25.6)
    # 1947-11 서울 — 독립 기념행사라 '인파'로만
    "hp_47_coats": ("kr47indep", 48.45, 5.55, 1280),       # A63 표 48~54: 외투 입은 사람들
    "hp_47_crowd": ("kr47indep", 57.0, 10.0, 1280),        # A63 표 57~67: 한쪽으로 걸어가는 인파 (멀리 행사 단상·현수막)
    # 1950-11 서울 밀가루 배급
    "hp_50_square": ("kr50flour", 9.95, 4.05, 1280),       # A37 표 9~14: 광장의 짐수레, 뒤에 산
    "hp_50_carts": ("kr50flour", 22.25, 9.75, 1280),       # A37 표 22~32: 자루 실은 수레들 (속 컷 28.6)
    "hp_50_sacks": ("kr50flour", 39.35, 4.65, 1280),       # A37 표 39~44: 끝없이 쌓인 자루
    "hp_50_field": ("kr50flour", 104.6, 3.4, 1280),        # A37 표 104~108: 넓은 터와 산
    "hp_50_pull": ("kr50flour", 114.2, 12.8, 1280),        # A37 표 114~127: 수레를 끄는 사람들 (속 컷 124.3)
    "hp_50_queue": ("kr50flour", 256.25, 10.75, 1280),     # A37 표 256~267: 집 앞에 길게 줄 선 사람들
    "hp_50_alley": ("kr50flour", 372.0, 8.0, 1280),        # A37 통을 이고 골목을 걷는 여성들
    "hp_50_straw": ("kr50straw", 14.3, 15.7, 1280),        # A38 표 0~30(앞 14초는 보관소 표지·슬레이트): 짚 꼬는 사람들, 예비 (속 컷 19.7·25.8)
    # 1952-03 서울 — 방역 접종 장면이라 거리 풍경으로만
    "hp_52_shop": ("kr52dust", 24.35, 11.65, 1280),        # A52 표 24~36: 판잣집 가게 앞, 世信商會 간판 (속 컷 31.3, 뒤쪽은 팔에 접종하는 모습)
    "hp_52_market": ("kr52dust", 76.5, 4.5, 1280),         # A52 표 76~81: 판자 시장
    "hp_52_firewood": ("kr52dust", 112.2, 4.8, 1280),      # A52 표 112~117: 머리에 장작더미를 인 여성
    # 1950년대 The Big Picture — 도시·연도 모름 → 화면 글 '옛 영상', 소리는 쓰지 않음
    "hp_55_shanty": ("kr55assist_market", 4.0, 10.0, 1280),   # A80 판잣집이 빽빽한 동네를 위에서 훑음
    "hp_55_stalls": ("kr55assist_market", 46.0, 14.0, 1280),  # A101 천막·판자 지붕 채소 가게, 흙길
    "hp_55_market": ("kr55assist_market", 61.2, 8.8, 1280),   # A102 표 61~70: 좌판 수레와 시장 인파 (미군 보임, 속 컷 65.8)
    "hp_55_street": ("kr55assist_market", 79.25, 10.75, 1280),  # A103 표 79~90: 짐꾼·손수레가 지나는 상점 거리 (미군 보임, 속 컷 85.4)
    "hp_55_dobong_sign": ("kr55assist_market", 91.0, 2.0, 1280),  # A104 'DO-BONG ORPHAN ASYLUM' 팻말 — 고아원 팻말임을 숨기지 말 것
    "hp_55_site": ("kr55assist_build", 12.35, 18.65, 1280),   # A105 표 12~31: 공사터에서 일하는 사람들
    "hp_55_rebar": ("kr55assist_build", 32.4, 9.6, 1280),     # A106 표 32~42: 위에서 본 철근 기초 (속 컷 38.5)
    "hp_55_tileyard": ("kr55assist_build", 43.0, 26.7, 1280),  # A107 표 43~70: 기와 공장, 흙을 틀에 얹는 손 (속 컷 47.7·51.9·63.7)
    "hp_55_tile_press": ("kr55assist_build", 76.0, 11.0, 1280),  # A86 손으로 기와를 틀에 눌러 찍음
    "hp_55_frame": ("kr55assist_build", 93.0, 4.0, 1280),     # A108 목조 골조 앞 작업
    "hp_55_tile_stack": ("kr55assist_build", 101.0, 7.0, 1280),  # A86 쌓인 기와 (속 컷 101.8)
    "hp_55_gate": ("kr55assist_build", 156.0, 2.0, 1280),     # A109 문루가 보이는 다리 위 트럭 — 어느 문인지 모름
    "hp_55_bridge": ("kr55assist_build", 182.0, 4.0, 1280),   # A109 긴 트러스 철교와 흰옷 노인 — 어느 강인지 모름
    # 1960-05 — 도시·누구 집인지 모름(미군 가족 주택일 수도) → 화면 글 '1960 한국'까지만
    "hp_60_road": ("kr60anniv", 220.45, 7.55, 1440),       # A110 표 220~228: 낮은 집 단지와 새로 닦은 길
    "hp_60_rows": ("kr60anniv", 229.0, 17.0, 1440),        # A83 같은 모양 기와지붕 집이 줄지어 선 단지 (속 컷 238.3 = 흰 번쩍임 1장)
    "hp_60_yard": ("kr60anniv", 248.0, 10.0, 1440),        # A111 새 집 현관 옆에서 땅 고르는 사람
    "hp_60_laundry": ("kr60anniv", 259.0, 9.0, 1440),      # A111 빨래 넌 집과 승용차
    "hp_60_roofs": ("kr60anniv", 269.15, 12.85, 1440),     # A85 표 269~282: 지붕이 멀리까지 이어짐
    # NASA 밤의 지구 (2017 공개) — 위성 자료로 만든 지도이지 촬영이 아님
    "hp_bm_korea": ("hp_nasa_blackmarble", 32.4, 4.6, 1600),  # A79 밤의 한반도 지도가 다가감
    # 요즘 서울 — 1초 시트를 보고 얼굴·상호·번호가 큰 곳, 심하게 흔들리는 첫머리를 뺀 구간. 화면 글은 촬영 해(2013 · 지하철은 2009)
    "hp_a_corridor": ("gl_a_corridor", 0, 8.0, 1920),
    "hp_a_towers": ("gl_a_towers", 0, 4.3, 1920),
    "hp_a_mailbox": ("gl_a_mailbox", 0, 6.2, 1920),
    "hp_a_wall_road": ("gl_a_wall_road", 0, 10.0, 1920),
    "hp_a_apt_road": ("gl_a_apt_road", 0, 5.5, 1920),
    "hp_a_blvd": ("gl_a_blvd", 0, 5.8, 1920),
    "hp_a_alley_walk": ("gl_a_alley_walk", 0, 8.0, 1920),
    "hp_b_river_apt": ("gl_b_river_apt", 0, 7.4, 1920),
    "hp_b_apt_road": ("gl_b_apt_road", 0, 7.6, 1920),
    "hp_b_hill_alley": ("gl_b_hill_alley", 0, 8.5, 1920),
    "hp_b_river_view": ("gl_b_river_view", 2.15, 1.75, 1920),
    "hp_b_jam_ridge": ("gl_b_jam_ridge", 0, 6.5, 1920),
    "hp_b_gate_alley": ("gl_b_gate_alley", 0, 10.0, 1920),
    "hp_b_stone_stairs": ("gl_b_stone_stairs", 0, 4.8, 1920),
    "hp_b_tower_dusk": ("gl_b_tower_dusk", 0, 9.9, 1920),
    "hp_b_villa_walk": ("gl_b_villa_walk", 0, 5.6, 1920),
    "hp_b_doorway": ("gl_b_doorway", 2.0, 2.0, 1920),
    "hp_c_night_lights1": ("gl_c_night_lights1", 0.4, 4.6, 1920),
    "hp_c_night_taillights1": ("gl_c_night_taillights1", 0.7, 3.8, 1920),
    "hp_c_night_corridor1": ("gl_c_night_corridor1", 0, 5.5, 1920),
    "hp_c_night_mailbox1": ("gl_c_night_mailbox1", 0.35, 2.35, 1920),
    "hp_c_night_signal1": ("gl_c_night_signal1", 0.5, 4.0, 1920),
    "hp_c_night_avenue1": ("gl_c_night_avenue1", 0, 6.0, 1920),
    "hp_c_subway_arrive1": ("gl_c_subway_arrive1", 0, 8.0, 1920),
    "hp_c_night_wide1": ("gl_c_night_wide1", 0, 6.0, 1920),
}

_BY4, _BY3, _BY2 = (f"CC BY {v} (creativecommons.org/licenses/by/{v}/)" for v in ("4.0", "3.0", "2.0"))
_FILE = "commons.wikimedia.org/wiki/File:"
_CUT = " (잘라내기·색 보정)"
_ARMY = "영상: U.S. Army Signal Corps, "
_BIG = '영상: U.S. Army, The Big Picture "Armed Forces Assistance to Korea", NARA, archive.org/details/gov.archives.arc.2569541 (CC0)'
_GLC = '영상: Global Lives Project, "Seunghwan Seo - Seoul, Korea" (2013), CC BY 3.0, archive.org (일부 잘라냄·번호판 흐림 처리)'

CREDIT_OF = {
    "hp_iss37.jpg": "사진: NASA (ISS037-E-5370)",
    "hp_iss38.jpg": "사진: NASA (ISS038-E-38300)",
    "hp_iss_seoul_night.jpg": "사진: NASA (ISS073-E-3716)",
    "hp_iss_seoul_day.jpg": "사진: NASA (ISS072-E-757318)",
    "hp_iss66.jpg": "사진: NASA (ISS066-E-158841)",
    "hp_iss62.jpg": "사진: NASA (ISS062-E-82060)",
    "hp_iss64.jpg": "사진: NASA (ISS064-E-23844)",
    "hp_apgujeong_hy.jpg": f"압구정 아파트 단지 길(2018): H. Y. Shin, {_BY4}, {_FILE}Apgujeong_20181213_101214.jpg{_CUT}",
    "hp_dangsan_night.jpg": f"당산철교 야경(2020): Tony, {_BY2}, {_FILE}Dangsan_Railway_Bridge_Night_View.jpg{_CUT}",
    "hp_seoulstn2025.jpg": f"서울역(2025): Striker9498, CC0, {_FILE}20250429_서울역.jpg",
    "hp_yokjido_empty.jpg": f"욕지도 빈집(2025): Pranay chakraborty 2004, {_BY4}, {_FILE}Abandoned_homes_in_Yokjido_Island_in_2025.jpg{_CUT}",
    "hp_cm_lwt_seongsu.jpg": f"성수대교(2020): lazy fri13th, {_BY2}, {_FILE}Seongsu_Bridge_and_Lotte_World_Tower.jpg{_CUT}",
    "hp_cm_sanggye.jpg": f"상계동 전경(2021): Ox1997cow, {_BY3}, {_FILE}Cityscape_of_Sanggye_3,_4,_5_Dong.jpg{_CUT}",
    "hp_cm_aptrows.jpg": f"서울 아파트 전경(2007): Francisco Anzola, {_BY2}, {_FILE}Seoul_Apartment_Buildings_(1509272335).jpg{_CUT}",
    "hp_cm_seoul2012.jpg": f"저녁 아파트와 강변 공원(2012): pictures Jettcom, {_BY3}, {_FILE}September_Asia_Backstrike_City_Seoul_Corea_-_"
                           f"Master_Asia_Photography_2012_-_panoramio_(6).jpg{_CUT}",
    "hp_cm_hangang_night.jpg": f"한강 밤(2017): H. Y. Shin, {_BY4}, {_FILE}Hangang_20171020_224204.jpg{_CUT}",
    "hp_cm_bok_museum.jpg": f"한국은행 화폐박물관(2024): Sean Young (@assanges), {_BY4}, {_FILE}Bank_of_Korea_Museum_20240219.jpg{_CUT}",
    "hp_cm_bok_2007.jpg": f"한국은행(2007): Kaflan, 퍼블릭 도메인, {_FILE}Bank_of_Korea_20070103.jpg",
    "kr45rail": _ARMY + "1945년 서울, NARA 111-ADC-5440, archive.org/details/gov.archives.arc.19239",
    "kr46rations": _ARMY + "1946년 한국, NARA 111-ADC-6102, archive.org/details/111-adc-6102",
    "kr47indep": _ARMY + "1947년 서울, NARA 111-ADC-6919, archive.org/details/111-adc-6919",
    "kr50flour": _ARMY + "1950년 서울, NARA 111-ADC-8528, archive.org/details/111-adc-8528",
    "kr50straw": _ARMY + "1950년 서울, NARA 111-ADC-8836, archive.org/details/111-adc-8836",
    "kr52dust": _ARMY + "1952년 서울, NARA 111-LC-29484, archive.org/details/111-lc-29484",
    "kr55assist_market": _BIG, "kr55assist_build": _BIG,
    "kr60anniv": _ARMY + "1960년 한국, NARA 111-LC-43750, archive.org/details/111-lc-43750",
    "hp_nasa_blackmarble": '밤의 한반도 지도: NASA Goddard Space Flight Center, "Earth at Night" (Black Marble, Suomi NPP VIIRS), 2017',
    **{f"gl_{n}": _GLC for n in ("a_corridor", "a_towers", "a_mailbox", "a_wall_road", "a_apt_road", "a_blvd", "a_alley_walk",
                                "b_river_apt", "b_apt_road", "b_hill_alley", "b_river_view", "b_jam_ridge", "b_gate_alley",
                                "b_stone_stairs", "b_tower_dusk", "b_villa_walk", "b_doorway", "c_night_lights1", "c_night_taillights1",
                                "c_night_corridor1", "c_night_mailbox1", "c_night_signal1", "c_night_avenue1", "c_night_wide1")},
    "gl_c_subway_arrive1": '영상: Peter Rimar, "Sights & Sounds of Seoul" (2009), 퍼블릭 도메인(Public Domain Mark), archive.org/details/sights-and-sounds-of-seoul-07-16-2009',
}
# 손으로 잘라 만든 조각 (주소로 받으면 전체가 와서 구간 초가 안 맞음) → manifest 백업·되살리기 대상
CUT_FILMS = ["kr55assist_market", "kr55assist_build", *(f for f in FILMS if f.startswith("gl_"))]
CREDITS = list(dict.fromkeys(CREDIT_OF.values()))


def check() -> None:
    """그림·영화 파일이 모두 있고, 영화 길이가 맞고, 구간이 영화 안에 들어가는지."""
    import subprocess

    from ..assets import ASSET_DIR
    gone = [n for n in IMAGES if not (ASSET_DIR / "img" / n).is_file()]
    assert not gone, f"그림 파일이 없음: {gone}"
    for f in FILMS:
        p = ASSET_DIR / "film" / f"_{f}.mp4"
        assert p.is_file(), f"영화 파일이 없음: {p.name}"
        n = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                                 capture_output=True, text=True, check=True).stdout)
        assert abs(n - FILM_LEN[f]) < 0.5, f"{p.name} 길이가 {n:.1f}초 (표는 {FILM_LEN[f]}초) → 다른 파일이라 구간 초가 안 맞음"
    for k, (f, start, dur, _w) in FOOTAGE.items():
        assert f in FILMS and start >= 0 and dur > 0 and start + dur <= FILM_LEN[f], f"{k} 구간이 영화 밖: {f} {start}+{dur}"
    assert set(FILMS) == {v[0] for v in FOOTAGE.values()} == set(FILM_LEN), "구간이 없는 영화가 있음"
    assert set(CREDIT_OF) == set(IMAGES) | set(FILMS), "설명란 줄이 빠진 자료가 있음"
    print(f"자료 표 이상 없음: 그림 {len(IMAGES)}장 · 영화 {len(FILMS)}개 · 구간 {len(FOOTAGE)}개 "
          f"(합 {sum(v[2] for v in FOOTAGE.values()):.0f}초) · 설명란 {len(CREDITS)}줄")


if __name__ == "__main__":
    check()
