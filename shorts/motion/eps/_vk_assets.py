"""대통령 대 중앙은행 편 자료 표 (조사: scratchpad/vk/research_assets.md · 시트 scratchpad/vk/sheets). 퍼블릭 도메인·이용 제한 없음·미국 정부 저작물만.
IMAGES = {파일: 원래 주소} — 사진은 조사 단계에서 미리 받아 web/assets/img 에 둠(닉슨 도서관 사진은 밀착 인화지에서 한 컷씩 잘라 낸 것이라
주소로 다시 받으면 인화지 전체가 옴 → 받은 파일을 voice-cache-volcker 브랜치에 백업).
FILMS = {영화: mp4} · FOOTAGE = {구간: (영화, 시작초, 길이, 가로)} — 구간은 1초 시트로 글자 카드·로고·검은 화면이 없는지 확인한 것만.
"""

IMAGES = {
    "vk_whpo_burns_nixon_podium1970.jpg": "https://www.nixonlibrary.gov/sites/default/files/forresearchers/find/av/whpo_cs/37-whpo-2881-cs.jpg",  # 번스 연준 의장 취임식, 닉슨이 연설 (1970.1.31) (밀착 인화지에서 한 컷)
    "vk_whpo_burns_oath1970.jpg": "https://www.nixonlibrary.gov/sites/default/files/forresearchers/find/av/whpo_cs/37-whpo-2881-cs.jpg",  # 번스 취임 선서, 닉슨 지켜봄 (1970.1.31) (밀착 인화지에서 한 컷)
    "vk_whpo_campdavid_group1971.jpg": "https://www.nixonlibrary.gov/sites/default/files/forresearchers/find/av/whpo_cs/37-whpo-7018-cs.jpg",  # 캠프 데이비드 경제팀 단체 사진 (번스·볼커·코널리·슐츠 등, 1971.8) (밀착 인화지에서 한 컷)
    "vk_whpo_campdavid_meeting1971.jpg": "https://www.nixonlibrary.gov/sites/default/files/forresearchers/find/av/whpo_cs/37-whpo-7020-cs.jpg",  # 캠프 데이비드 금 태환 정지 회의 (1971.8) (밀착 인화지에서 한 컷)
    "vk_whpo_nixon_burns_ehrlichman1970.jpg": "https://www.nixonlibrary.gov/sites/default/files/forresearchers/find/av/whpo_cs/37-whpo-5301-cs.jpg",  # 닉슨-번스-얼리크먼 집무실 회의 (1970.12.15) (밀착 인화지에서 한 컷)
    "vk_whpo_nixon_burns_oval1970.jpg": "https://www.nixonlibrary.gov/sites/default/files/forresearchers/find/av/whpo_cs/37-whpo-2883-cs.jpg",  # 집무실 벽난로 앞 닉슨과 번스 (1970.1.31) (밀착 인화지에서 한 컷)
    "vk_whpo_tv_cameras_0815_1971.jpg": "https://www.nixonlibrary.gov/sites/default/files/forresearchers/find/av/whpo_cs/37-whpo-7022-cs.jpg",  # 1971.8.15 닉슨 TV 연설을 찍는 카메라들 (집무실) (밀착 인화지에서 한 컷)
    "vk_nixon_ike_dollar1971.jpg": "https://tile.loc.gov/image-services/iiif/master:pnp:ppmsca:50400:50469u/full/2400,/0/default.jpg",  # 닉슨 대통령과 마미 아이젠하워, 아이젠하워 1달러 주화 증정식 (1971.7.27, 닉슨 쇼크 19일 전)
    "vk_fed_boardroom.jpg": "https://live.staticflickr.com/1452/25511741313_d3ff976b55_o.jpg",  # 에클스 빌딩 이사회실 (FOMC 회의실)
    "vk_fed_eccles_1937.jpg": "https://live.staticflickr.com/7346/11208619053_25e5a1e049_o.jpg",  # 막 완공된 에클스 빌딩 (1937.10)
    "vk_fed_eccles_building.jpg": "https://live.staticflickr.com/1561/26114196145_5b376dd142_o.jpg",  # 에클스 빌딩 전경
    "vk_fed_eccles_closeup.jpg": "https://live.staticflickr.com/1472/26088280186_672c1bc85b_o.jpg",  # 에클스 빌딩 외벽 근접
    "vk_fed_eccles_eagle.jpg": "https://live.staticflickr.com/1526/26114201185_42c2e5c44a_o.jpg",  # 에클스 빌딩 독수리 조각
    "vk_fed_eccles_entrance.jpg": "https://live.staticflickr.com/1701/26088200676_f08dec9df9_o.jpg",  # 연준 에클스 빌딩 정문
    "vk_fed_greenspan_bernanke_volcker2005.jpg": "https://live.staticflickr.com/65535/55130393978_02a091ae47_o.jpg",  # 그린스펀·버냉키·볼커 (2005)
    "vk_fed_miller_portrait.jpg": "https://live.staticflickr.com/5451/13896606200_63b1eb4c12_o.jpg",  # G. 윌리엄 밀러 의장 공식 초상
    "vk_fed_volcker_greenspan2013.jpg": "https://live.staticflickr.com/7209/13896575917_b5b5622128_o.jpg",  # 노년의 볼커와 그린스펀 (2013 연준 100주년)
    "vk_fed_warsh_portrait2026.jpg": "https://live.staticflickr.com/65535/55341882470_b800ff76fb_o.jpg",  # 케빈 워시 연준 의장 공식 사진 (2026.6)
    "vk_volcker_senate1983.jpg": "https://tile.loc.gov/image-services/iiif/master:pnp:ppmsca:87400:87454u/full/2400,/0/default.jpg",  # 볼커 연준 의장, 상원 은행위원회 증언 (1983.2.16)
    "vk_miller_fed1979.jpg": "https://tile.loc.gov/image-services/iiif/master:pnp:gtfy:02500:02576u/full/2400,/0/default.jpg",  # 윌리엄 밀러 연준 의장 — 볼커 바로 앞 의장 (뉴욕, 1979.1.31, 세로 사진)
    "vk_carter_energy_meeting1979.jpg": "https://tile.loc.gov/image-services/iiif/master:pnp:ppmsca:56500:56575u/full/2400,/0/default.jpg",  # 카터 대통령, 의회 지도부와 에너지 위기 회의 (백악관 각료회의실, 1979.3.29)
    "vk_carter_inflation_brief1977.jpg": "https://tile.loc.gov/storage-services/master/pnp/ppmsca/54400/54454u.tif",  # 카터 대통령 인플레이션 브리핑 (랜스·블루멘솔·슐츠, 1977.4)
    "vk_carter_on_tv1977.jpg": "https://tile.loc.gov/storage-services/master/pnp/ppmsca/09700/09765u.tif",  # TV 화면 속 카터 첫 노변담화 (1977.2.2) — 화면에 방송 글자 'LIVE FROM THE WHIT
    "vk_reagan_oval1981.jpg": "https://tile.loc.gov/storage-services/master/pnp/ppmsca/98600/98648u.tif",  # 레이건 대통령, 집무실 책상에서 인터뷰 (1981.12.11)
    "vk_ford_carter_tv_debate1976.jpg": "https://tile.loc.gov/storage-services/master/pnp/ppmsca/08400/08496u.tif",  # TV 화면 속 포드-카터 첫 대선 토론 (필라델피아, 1976.9.23)
    "vk_ford_congress1974.jpg": "https://tile.loc.gov/storage-services/master/pnp/ppmsca/08400/08445u.tif",  # 같은 날 포드 연설, 뒤에 칼 앨버트 하원의장 (1974.10.8)
    "vk_ford_win_speech1974.jpg": "https://tile.loc.gov/storage-services/master/pnp/ppmsca/55600/55600u.tif",  # 포드 대통령, 의회 합동회의 인플레이션 연설 날(1974.10.8, WIN 연설) 하원 회의장
    "vk_trump_official2025.jpg": "https://www.whitehouse.gov/wp-content/uploads/2025/06/President-Donald-Trump-Official-Presidential-Portrait.png",  # 트럼프 대통령 공식 초상 (2025)
    "vk_gas_dealers_protest1979.jpg": "https://tile.loc.gov/image-services/iiif/master:pnp:ppmsca:56600:56600u/full/2400,/0/default.jpg",  # 백악관 앞 주유소 업주 피켓 시위, 'NO GAS - CALL JIMMY' 카터 풍자 피켓 (1979.8.1
    "vk_gas_price_sign1981.jpg": "https://tile.loc.gov/storage-services/master/pnp/ppmsca/98500/98597u.tif",  # 주유소 직원이 휘발유 값 $1.31 9/10 간판을 거는 모습 (1981.6)
    "vk_gas_pump_liter1980.jpg": "https://tile.loc.gov/image-services/iiif/master:pnp:ppmsca:98200:98233u/full/2400,/0/default.jpg",  # 리터당 가격 표시로 바꾼 셸 주유기 (1980.2, 갤런 숫자판이 모자라서)
    "vk_gas_signs_line1974.jpg": "https://tile.loc.gov/storage-services/master/pnp/ppmsca/55400/55448u.tif",  # 1974년 1월 주유소 안내판과 대기 줄
    "vk_gasline_1979a.jpg": "https://tile.loc.gov/image-services/iiif/master:pnp:ppmsca:03400:03432u/full/2400,/0/default.jpg",  # 1979년 6월 주유소 앞 긴 차량 줄 (워싱턴)
    "vk_gasline_1979b.jpg": "https://tile.loc.gov/image-services/iiif/master:pnp:ppmsca:03400:03433u/full/2400,/0/default.jpg",  # 1979년 6월 주유 대기 줄 (다른 컷)
    "vk_gasline_director1979.jpg": "https://tile.loc.gov/image-services/iiif/master:pnp:ds:00700:00758u/full/2400,/0/default.jpg",  # 1979년 주유소에서 차량 줄을 정리하는 남자
    "vk_doc_55mph_police.jpg": "https://live.staticflickr.com/4020/4272489126_6f75c4d1d7_o.jpg",  # 55마일 제한 표지와 단속 경찰차
    "vk_doc_danryan_traffic.jpg": "https://live.staticflickr.com/8520/8674890587_874980c49c_o.jpg",  # 시카고 댄 라이언 고속도로 정체, 뒤로 시어스 타워
    "vk_doc_family_dinner.jpg": "https://live.staticflickr.com/3599/3681591061_8bcf0bac5f_o.jpg",  # 1970년대 가정의 저녁 식탁
    "vk_doc_gas_appointment1974.jpg": "https://live.staticflickr.com/4045/4271769243_8ab5a9e6a5_o.jpg",  # '예약제 주유' 손글씨 간판 (오리건)
    "vk_doc_gas_paying_more1974.jpg": "https://live.staticflickr.com/2740/4271797925_c37fe80f30_o.jpg",  # 차 기름 도둑에 대비해 '가스 도둑 조심' 팻말을 만든 아버지와 아들 (1974.4, 기름 구하기도 어렵고 
    "vk_doc_gas_signs_portland1973.jpg": "https://live.staticflickr.com/2627/4271651983_8821ceb8cb_o.jpg",  # '가스 부족으로 영업시간 단축' 텍사코 간판 (1973.6)
    "vk_doc_gascan_line1973.jpg": "https://live.staticflickr.com/2729/4272498928_96b8685cc1_o.jpg",  # 기름이 떨어져 기름통을 들고 줄 선 남자 (포틀랜드)
    "vk_doc_gasstation_dawn1973.jpg": "https://live.staticflickr.com/4014/4271754551_3035e90320_o.jpg",  # 새벽 주유소를 위에서 본 모습, 차들이 몰림 (포틀랜드 1973.12)
    "vk_doc_grocery_shopping1973.jpg": "https://live.staticflickr.com/8539/8676019950_2bfa3024d8_o.jpg",  # 장을 보고 돌아오는 어머니와 딸 (시카고 1973, 세로)
    "vk_doc_housing_aerial1975.jpg": "https://live.staticflickr.com/7104/7158874556_15f1186366_o.jpg",  # 새 주택단지 항공 사진 (1975.6)
    "vk_doc_housing_construction1975.jpg": "https://live.staticflickr.com/7224/7159033926_3c673133dd_o.jpg",  # 짓는 중인 주택들, LA 산자락 (1975)
    "vk_doc_i5_nogas1973.jpg": "https://live.staticflickr.com/4055/4272453454_b60a020a7d_o.jpg",  # I-5 고속도로 주유소 'PUMPS CLOSED' (오리건 1973)
    "vk_doc_lastcar_sorry1973.jpg": "https://live.staticflickr.com/4056/4272498450_de152ee649_o.jpg",  # 몇 시간 줄 선 끝에 '앞차에서 끝' (SORRY) 표지 (포틀랜드 1973)
    "vk_doc_lasvegas_shopping1972.jpg": "https://live.staticflickr.com/7198/7136525311_1c6bd2c48f_o.jpg",  # 'SHOPPERS PARADISE' 쇼핑센터 간판 (라스베이거스 1972)
    "vk_doc_mobilehome_kitchen.jpg": "https://live.staticflickr.com/1347/4727544428_e9372b8ce6_o.jpg",  # 트레일러 주택 부엌의 주부
    "vk_doc_new_housing_orange1975.jpg": "https://live.staticflickr.com/7099/7158908434_2cc70d1c4a_o.jpg",  # 오렌지카운티 새 주택단지 공사 현장 (1975.5)
    "vk_doc_nogas_lincolncity1973.jpg": "https://live.staticflickr.com/4049/4271720183_33d9c4a870_o.jpg",  # 'Sorry… NO GAS TODAY' 간판 (오리건 1973)
    "vk_doc_oddeven_a1974.jpg": "https://live.staticflickr.com/4058/4271783399_56a3e9997f_o.jpg",  # 'EVEN NUMBERS ONLY' 홀짝제 표지 주유소 (오리건)
    "vk_doc_oddeven_lines1974.jpg": "https://live.staticflickr.com/4040/4272531294_1034111f1b_o.jpg",  # 홀짝제로 줄어든 주유 줄, 짝수 날 짝수 번호판 차만 (오리건 1974.2)
    "vk_doc_oddeven_newspaper1974.jpg": "https://live.staticflickr.com/2733/4272512102_2134f3b253_o.jpg",  # 홀짝제 발표 신문을 읽는 사람 (세로)
    "vk_doc_outofgas1973.jpg": "https://live.staticflickr.com/4016/4271653593_49196e7ef5_o.jpg",  # 'OUT OF GAS' 표지 (포틀랜드 1973, 세로)
    "vk_doc_police_gas1973.jpg": "https://live.staticflickr.com/4024/4272499506_bd7c2cb70b_o.jpg",  # 1인 2갤런만 파는 주유소에서 교통 정리하는 경찰 (포틀랜드 1973.12)
    "vk_doc_pump_29cents.jpg": "https://live.staticflickr.com/2677/4272536624_91069f5bf0_o.jpg",  # 버려진 옛 주유기의 갤런당 29.9센트 표시 (1974.4 촬영, '이젠 꿈 같은 값')
    "vk_doc_seniors_inflation_march1973a.jpg": "https://live.staticflickr.com/8524/8674856567_efabf604d6_o.jpg",  # 노인들의 '인플레이션 반대' 행진 (시카고 1973.10)
    "vk_doc_seniors_inflation_march1973b.jpg": "https://live.staticflickr.com/8539/8674855835_f1fcfe17c5_o.jpg",  # 같은 행진, 피켓 근접 (SENIOR CITIZENS DEMAND…)
    "vk_doc_sunday_lonecar1973.jpg": "https://live.staticflickr.com/2724/4272491554_71617df13a_o.jpg",  # 일요일 휘발유 판매 금지로 텅 빈 거리의 차 한 대 (1973.12)
    "vk_doc_trafficjam_herald1973.jpg": "https://live.staticflickr.com/2547/3769851052_5394a36636_o.jpg",  # 헤럴드 스퀘어 교통 체증 속 운전자 (뉴욕 1973.5)
    "vk_doc_tv_living_room.jpg": "https://live.staticflickr.com/1355/4727541406_65929787c8_o.jpg",  # 노부부(보겔 부부) 거실, TV 위에 놓인 가족사진
    "vk_welfare_line1975.jpg": "https://tile.loc.gov/image-services/iiif/master:pnp:ds:00700:00754u/full/2400,/0/default.jpg",  # 볼티모어 복지사무소 앞 긴 줄 (1975.1, 불황)
    "vk_foodstamps1975.jpg": "https://tile.loc.gov/storage-services/master/pnp/ppmscd/04500/04586u.tif",  # 푸드스탬프를 신청하는 여성 (볼티모어 1975.1)
    "vk_march_for_jobs1975.jpg": "https://tile.loc.gov/storage-services/master/pnp/ppmscd/04500/04580u.tif",  # 제시 잭슨이 이끈 '일자리를 위한 행진' — 워싱턴 기념탑 앞 피켓 시위대 (1975.1.15)
    "vk_no_inflation_sign1975.jpg": "https://tile.loc.gov/storage-services/master/pnp/ppmscd/04600/04600u.tif",  # 'No Inflation without Representation(대표 없는 인플레이션 없다)' 팻말과 '밟
    "vk_tractorcade1979.jpg": "https://tile.loc.gov/image-services/iiif/master:pnp:ppmsca:56500:56540u/full/2400,/0/default.jpg",  # 트랙터 행렬이 의사당으로 (1979.2.5, 트랙터케이드)
    "vk_tractors_night1977.jpg": "https://tile.loc.gov/image-services/iiif/master:pnp:ds:00700:00761u/full/2400,/0/default.jpg",  # 밤에 펜실베이니아 애비뉴를 달리는 농민 트랙터 시위 (1977.12)
    "vk_tractors_whitehouse1979.jpg": "https://tile.loc.gov/image-services/iiif/master:pnp:ppmsca:56500:56559u/full/2400,/0/default.jpg",  # 백악관 앞에 세워 둔 농기계들 (1979.2.26)
    "vk_cpi_price_agent1971.jpg": "https://tile.loc.gov/storage-services/master/pnp/ppmsca/50400/50493u.tif",  # 소비자물가지수 조사원이 가게에서 가격을 적는 모습 (1971.9)
    "vk_grocery1976.jpg": "https://tile.loc.gov/storage-services/master/pnp/ppmsca/86200/86210u.tif",  # 1976년 식료품점에서 장 보는 두 여성 (건국 200주년 현수막)
    "vk_grocery_carts1980.jpg": "https://tile.loc.gov/storage-services/master/pnp/ppmsca/98200/98246u.tif",  # 식료품을 가득 실은 카트들 (1980.5)
    "vk_penny_shortage1980.jpg": "https://tile.loc.gov/storage-services/master/pnp/ppmsca/98200/98250u.tif",  # 계산대 위 '동전이 모자랍니다' 안내문 (1980.6)
    "vk_safeway1982.jpg": "https://tile.loc.gov/storage-services/master/pnp/ppmsca/85400/85401u.tif",  # 세이프웨이 슈퍼마켓에서 장 보는 남자 (1982.11)
    "vk_shell_station_nyc1977.jpg": "https://tile.loc.gov/storage-services/master/pnp/mrg/00000/00019u.tif",  # 뉴욕 10번가 셸 주유소, 1970년대 차들 (1977, 컬러)
    "vk_mobil_signs1976.jpg": "https://tile.loc.gov/image-services/iiif/master:pnp:mrg:01600:01643u/full/2400,/0/default.jpg",  # 뉴욕주 시골 정비소의 모빌 휘발유 간판 (1976, 컬러, 세로)
    "vk_arco_station1976.jpg": "https://tile.loc.gov/storage-services/master/pnp/mrg/00000/00017u.tif",  # 뉴욕주 디파짓 마을의 아르코(애틀랜틱 리치필드) 주유소 (1976, 컬러)
    "vk_texaco_sign1976.jpg": "https://tile.loc.gov/image-services/iiif/master:pnp:mrg:01600:01648u/full/2400,/0/default.jpg",  # 텍사코 주유소 간판 (1976, 컬러, 세로)
}

FILMS = {
    "vk_circuit1": "https://archive.org/download/WhentheC1975/WhentheC1975.mp4",          # When the Circuit Breaks I (연방에너지청 1975)
    "vk_circuit2": "https://archive.org/download/WhentheC1975_2/WhentheC1975_2.mp4",      # 같은 영화 II
    "vk_meat": "https://archive.org/download/how_to_buy_meat_1/how_to_buy_meat_1.mp4",    # How to Buy Meat (미 농무부)
    "vk_bep": "https://archive.org/download/WashingtonStoriesBureauOfEngravingAndPrintingEngraving/Washington%20Stories%20Bureau%20of%20Engraving%20and%20Printing--Engraving.mp4",
    "vk_dayamerica": "https://archive.org/download/DayinAme1968/DayinAme1968.mp4",        # A Day in America (미 국방부 1968)
}

_RESTORE = "hqdn3d=2:2:3:3,unsharp=5:5:0.5"
FILM_VF = {
    "vk_circuit1": _RESTORE, "vk_circuit2": _RESTORE, "vk_meat": _RESTORE,
    "vk_bep": "crop=960:720:160:0,deflicker,hqdn3d=3:3:4:4,unsharp=5:5:0.6",            # 양옆 검은 띠 잘라 냄 (4:3 흑백, 무성)
    "vk_dayamerica": "colorbalance=rs=-0.14:gs=0.04:bs=0.08:rm=-0.08:bm=0.04,eq=saturation=0.9," + _RESTORE,   # 분홍으로 바랜 색 바로잡기
}

FOOTAGE = {
    "vk_gas_meter": ("vk_circuit2", 194.0, 7.0, 1280),     # 주유기 숫자판 GALLONS / TOTAL SALE 근접
    "vk_carline": ("vk_circuit1", 794.0, 10.0, 1280),      # 줄지어 선 차들
    "vk_nozzle": ("vk_circuit1", 807.0, 4.0, 1280),        # 주유 노즐 근접
    "vk_highway": ("vk_circuit1", 206.0, 8.0, 1280),       # 고속도로 차량 행렬
    "vk_tanker": ("vk_circuit1", 436.0, 10.0, 1280),       # 유조선 부두 항공 → 송유관 밸브
    "vk_employment": ("vk_circuit1", 544.0, 3.0, 1280),    # 주 고용 사무소 문 앞
    "vk_commuters": ("vk_circuit1", 614.0, 14.0, 1280),    # 카풀·버스 출근길
    "vk_pumpjack": ("vk_circuit1", 826.0, 9.0, 1280),      # 노을 속 석유 펌프
    "vk_powerlines": ("vk_circuit2", 754.0, 5.4, 1280),    # 노을 속 송전탑
    "vk_press_run": ("vk_bep", 452.0, 22.0, 1280),         # 인쇄기 위로 지폐 전지가 지나감
    "vk_sheet_flip": ("vk_bep", 500.0, 14.0, 1280),        # 지폐 전지를 손으로 넘김
    "vk_plates": ("vk_bep", 426.0, 18.4, 1280),            # 지폐 판 근접
    "vk_meat_locker": ("vk_meat", 640.0, 16.0, 1280),      # 정육 냉장실
    "vk_meat_fridge": ("vk_meat", 352.0, 8.0, 1280),       # 포장육을 냉장고에서 꺼냄
    "vk_eltrain": ("vk_dayamerica", 201.2, 8.4, 1280),    # 뉴욕 고가철도 맨 앞 시점
    "vk_day_traffic": ("vk_dayamerica", 233.2, 5.4, 1280), # 1960년대 말 자동차들
    "vk_day_crowd": ("vk_dayamerica", 248.0, 8.0, 1280),   # 도심 인도 인파
    "vk_steel": ("vk_dayamerica", 592.0, 19.0, 1280),      # 맨해튼 → 용접공 → 철골 위 노동자 (앞 572~589 전투 장면 피함)
    "vk_auto_line": ("vk_dayamerica", 485.2, 4.6, 1280),   # 자동차 조립 라인
    "vk_capitol": ("vk_dayamerica", 308.0, 14.0, 1280),    # 국회의사당 돔
    "vk_street": ("vk_dayamerica", 776.0, 10.0, 1280),     # 거리의 사람들
}

CREDITS = [
    "닉슨 대통령 도서관 백악관 사진실(WHPO) 사진 (미국 정부 저작물, 퍼블릭 도메인): 1970.1.31 번스 의장 취임식 (Jack Kightlinger·Oliver Atkins), 1970.12.15 집무실 회의 (Oliver Atkins), 1971.8 캠프 데이비드·TV 연설 (Byron Schumaker)",
    "미 의회도서관 U.S. News & World Report 컬렉션 (No known restrictions on publication): 사진 Thomas J. O'Halloran, Marion S. Trikosko, Warren K. Leffler, Chick Harrity",
    "미 의회도서관 Bernard Gotfryd 컬렉션 · John Margolies 컬렉션 (No known restrictions on publication)",
    "미 국립문서보관소 EPA DOCUMERICA 사진 (RG 412, 이용 제한 없음)",
    "미 연방준비제도 이사회 공식 사진 (미국 정부 저작물 / 퍼블릭 도메인 마크)",
    "백악관 트럼프 대통령 공식 초상 (미국 정부 저작물)",
    "옛 영상 (Internet Archive, 퍼블릭 도메인): When the Circuit Breaks (미 연방에너지청, 1975) · How to Buy Meat (미 농무부) · Washington Stories: Bureau of Engraving and Printing (미 국립문서보관소) · A Day in America (미 국방부, 1968)",
    "닉슨 백악관 녹음 Conversation 016-082 (1971.12.10, 미 국립문서보관소·닉슨 대통령 도서관)",
    "음악: 코드로 작곡해 MuseScore_General 사운드폰트(MIT 라이선스)로 연주",
]
