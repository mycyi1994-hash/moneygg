"""전기요금 편(elec) 자료 표. 번호(A..)·권리·주의 = docs/편/elec/03_자료표.md, 권리 검수 = 07_검수_권리.md.

PHOTO = {그림 이름: (원래 주소, 설명란에 적을 한 줄)} · FILMS = {영화: 주소} · FOOTAGE = {구간: (영화, 시작초, 길이, 가로)} · CREDIT = 영화마다 설명란 한 줄.
화면에는 구간·그림 이름만 적는다. 설명란에는 실제로 쓴 것만(credits).
"""

from __future__ import annotations

PHOTO = {
    'el_iss038e038300': ('https://images.nasa.gov/details/iss038e038300',
        '우주정거장에서 본 밤의 한반도와 동아시아 — NASA (미국 정부 저작물)'),
    'el_winternight': ('https://commons.wikimedia.org/wiki/File:Seoul_Winter_Night_(192266123).jpeg',
        '눈·겨울 밤의 서울 전경, 불 켠 집들 — CC BY 3.0 (Mathew Schwartz)'),
    'el_iss066e158841': ('https://images.nasa.gov/details/iss066e158841',
        '밤의 서울과 한강, 우주에서 — NASA (미국 정부 저작물)'),
    'el_meter': ('https://commons.wikimedia.org/wiki/File:Itron_OpenWay_Electricity_Meter_with_Two-Way_Communications.JPG',
        '전기 계량기 정면, 숫자창 00000 — CC BY 3.0 (Dwight Burdette)'),
    'el_hyundai': ('https://commons.wikimedia.org/wiki/File:Hyundai_car_assembly_line.jpg',
        '현대차 조립 라인 — CC BY 2.5 (Taneli Rajala / Anonyme)'),
    'el_road1954': ('https://commons.wikimedia.org/wiki/File:서울_중앙청_앞_대로를_지나는_시내버스_(1954년_7월_14일).jpg',
        '1954년 중앙청 앞 — CC BY 4.0 (한국저작권위원회)'),
    'el_iss073e0003716': ('https://images.nasa.gov/details/iss073e0003716',
        '밤의 서울, 우주에서 — 미국 정부 저작물'),
    'el_dobong': ('https://commons.wikimedia.org/wiki/File:Dobong-gu_Apartment_1.jpg',
        '도봉구 아파트 단지, 앞에 전선 — CC0'),
    'el_wangsimni': ('https://commons.wikimedia.org/wiki/File:Korea-Seoul-Wangsimni.jpg',
        '왕십리 — CC BY 2.0 (taylorandayumi)'),
    'el_seoulapt': ('https://commons.wikimedia.org/wiki/File:Seoul_Apartment_Buildings_(1509272335).jpg',
        '서울 아파트 단지 내려다봄 — CC BY 2.0 (Francisco Anzola)'),
    'el_nightview': ('https://commons.wikimedia.org/wiki/File:Night_View_(127028137).jpeg',
        '서울 야경과 철탑 — CC BY 3.0 (Ji Won Eum)'),
    'el_yanghwa': ('https://commons.wikimedia.org/wiki/File:Rain_and_Night_in_Yanghwa-ro.jpg',
        '비 오는 밤 양화로 — CC BY 2.0 (Tony)'),
    'el_market': ('https://commons.wikimedia.org/wiki/File:Street-night-city-crowd-cityscape-bazaar-market-shopping-public-space-metropolis-retail-shopping-mall-urban-area-human-settlement-121760.jpg',
        '백열등 켜진 밤 수산시장 — CC0'),
    'el_breaker': ('https://commons.wikimedia.org/wiki/File:EU-SE-Stockholm-Skarholmen-Distribution_board.JPG',
        '집 안 분전반 — 퍼블릭 도메인'),
    'el_garak': ('https://commons.wikimedia.org/wiki/File:Seoul_garak_APT.jpg',
        '가락 아파트와 시장 지붕 — 퍼블릭 도메인'),
    'el_songpa': ('https://commons.wikimedia.org/wiki/File:Songpagu_from_South_end_of_Jamsil_Bridge.jpg',
        '밤의 잠실 다리, 가로등과 아파트 불 — CC BY 2.0 (Tony)'),
    'el_iss069e027403': ('https://images.nasa.gov/details/iss069e027403',
        '밤의 한국 도시와 강, 우주에서 — 미국 정부 저작물'),
    'el_acwall': ('https://commons.wikimedia.org/wiki/File:Stone_wall_of_a_building_with_air_conditioning_units_and_a_satellite_dish_in_a_sunny_outdoor_setting.jpg',
        '돌벽의 에어컨 실외기 — 유럽 사진 — CC BY 2.0 (Nenad Stojković/Shixart1985)'),
    'el_aptfirst': ('https://commons.wikimedia.org/wiki/File:Cherry_Blossoms,_Metasequoia_glyptostroboides_and_the_first_high-rise_apartment_building_in_South_Korea.jpg',
        '국내 첫 고층 아파트와 벚꽃 — CC BY 3.0 (Ox1997cow)'),
    'el_substation': ('https://commons.wikimedia.org/wiki/File:Eighth_Army_Commanding_General_tours_Korea_Electric_Power_Corporation_(8555062).jpg',
        '한전 설비 — 퍼블릭 도메인 · 미국 정부 저작물 (U.S. Army, Kelsey Kollar)'),
    'el_cables': ('https://commons.wikimedia.org/wiki/File:Eighth_Army_Commanding_General_tours_Korea_Electric_Power_Corporation_(8555068).jpg',
        '전력 케이블이 줄지은 지하 설비를 올려다보는 사람들 — 퍼블릭 도메인 · 미국 정부 저작물 (U.S. Army, Kelsey Kollar)'),
    'el_ulsanyard': ('https://commons.wikimedia.org/wiki/File:Hyundai_Heavy_Industries_Ulsan_Shipyard_from_Jujeon_Beacon_Mound_-_2023-07-24.jpg',
        '울산 현대중공업 조선소 전경, 붉은 골리앗 크레인 — CC0 (Wvdp)'),
    'el_yard1976': ('https://commons.wikimedia.org/wiki/File:%EC%9A%B8%EC%82%B0_%ED%98%84%EB%8C%80%EC%A1%B0%EC%84%A0%EC%86%8C_%EC%A0%84%EA%B2%BD_1976.jpg',
        '1976년 울산 현대조선소, 건조 중인 대형 유조선 — 퍼블릭 도메인 (대한민국 정부)'),
    'el_sejong': ('https://commons.wikimedia.org/wiki/File:%EC%A0%95%EB%B6%80%EC%84%B8%EC%A2%85%EC%B2%AD%EC%82%AC_%EC%A4%91%EC%95%99%EB%8F%99.jpg',
        '정부세종청사 중앙동 — CC0 (Seojoohyun)'),
    'el_fridge': ('https://commons.wikimedia.org/wiki/File:Inside_domestic_refrigerator.JPG',
        '불 켜진 냉장고 속 — 퍼블릭 도메인 (Cosoleto)'),
    'el_fridgeopen': ('https://commons.wikimedia.org/wiki/File:Inside_of_double_sided_refrigerator.jpg',
        '문을 활짝 연 양문형 냉장고, 병·반찬통 가득 — CC BY 4.0 (Candeadly)'),
    'el_bulb': ('https://commons.wikimedia.org/wiki/File:Electric_Bulb.jpg',
        '어둠 속에 켜진 백열전구 근접 — CC BY 4.0 (Anirudh Bala photographer)'),
    'el_lamp': ("https://commons.wikimedia.org/wiki/File:Diner's_humble_electric_sun.jpg",
        '아래에서 올려다본 켜진 전등, 방사형 갓 — CC BY 4.0 (Pytagora222)'),
    'el_pylons': ('https://commons.wikimedia.org/wiki/File:Pylons_(15506430277).jpg',
        '산비탈을 따라 선 송전탑과 전선, 흐린 하늘 — CC BY 2.0 (oatsy40)'),
    'el_busannight': ('https://commons.wikimedia.org/wiki/File:Busan,_South_Korea_-_Night_skyline,_2024-09-20.jpg',
        '부산역 광장의 밤, 불 켠 상가 간판과 건물 — CC BY 2.0 (Sharon Hahn Darlin)'),
    'el_summersite': ('https://commons.wikimedia.org/wiki/File:Army_engineers_promote_hot_weather_safety_in_South_Korea_(8605839).jpg',
        '한국 여름 공사 현장의 미 육군 공병단과 작업자들 — 퍼블릭 도메인 · 미국 정부 저작물 (U.S. Army USACE)'),
    'el_chiller': ('https://commons.wikimedia.org/wiki/File:New_air_conditioner_120730-F-GO396-660.jpg',
        '대형 냉방 장치 안을 정비하는 사람 — 퍼블릭 도메인 · 미국 정부 저작물 (U.S. Air Force)'),
}
IMAGES = {k: f"assets/img/{k}.jpg" for k in PHOTO}
SOURCES = {f"{k}.jpg": u for k, (u, _c) in PHOTO.items()}
_UP = "https://upload.wikimedia.org/wikipedia/commons/transcoded/"
FILMS = {
    "el_river": _UP + "e/e8/The_River_%281938%29.webm/The_River_%281938%29.webm.480p.vp9.webm",
    "el_dome": "https://images-assets.nasa.gov/video/MAF_20220727-0801_Cs3%20Lox%20Dome%20Lifts/MAF_20220727-0801_Cs3%20Lox%20Dome%20Lifts~medium.mp4",
    "el_spacertl": "https://images-assets.nasa.gov/video/SLS-6020_MSFC_08122026_4755_SPACER%20Lift%20to%20RWT%20Timelapse/SLS-6020_MSFC_08122026_4755_SPACER%20Lift%20to%20RWT%20Timelapse~medium.mp4",
}
# 2판 조각(원본 쪽 주소). 손으로 잘라 만들어 주소로 다시 받을 수 없음 → 백업 브랜치에서 되살림
_CUT = {
    "el_sparks": "https://www.dvidshub.net/video/1001703",
    "el_redsteel": "https://www.dvidshub.net/video/931761",
    "el_crane": "https://www.dvidshub.net/video/993153",
    "el_hallweld": "https://www.dvidshub.net/video/993153",
    "el_plasma": "https://www.dvidshub.net/video/993153",
    "el_cnc": "https://www.dvidshub.net/video/705161",
    "el_weld": "https://www.dvidshub.net/video/705161",
    "el_racks": "https://images.nasa.gov/details/ARC-20190821-AAV3214-ModularSupercomputer-BRollResource-NASAWeb",
    "el_cables": "https://images.nasa.gov/details/ARC-20190821-AAV3214-ModularSupercomputer-BRollResource-NASAWeb",
    "el_boards": "https://images.nasa.gov/details/ARC-20190821-AAV3214-ModularSupercomputer-BRollResource-NASAWeb",
    "el_substation": "https://www.dvidshub.net/video/839565",
    "el_generator": "https://www.dvidshub.net/video/839565",
    "el_linemen": "https://www.dvidshub.net/video/586548",
    "el_bucket": "https://www.dvidshub.net/video/586548",
    "el_towerlift": "https://www.dvidshub.net/video/589388",
    "el_turbine": "https://www.dvidshub.net/video/615721",
    "el_seoultower": "https://www.dvidshub.net/video/650284",
    "el_seoulnight": "https://www.dvidshub.net/video/650284",
    "el_aptpark": "https://www.dvidshub.net/video/416238",
    "el_pan": "https://www.dvidshub.net/video/830008",
    "el_weldsparks": "https://www.dvidshub.net/video/1001703",
}
FILMS.update(_CUT)
CUT_FILMS = list(_CUT)
_RESTORE = "deflicker=mode=pm:size=7,hqdn3d=3:2.2:5:4,unsharp=5:5:0.7:5:5:0"
_LIFT = "curves=all='0/0 0.12/0.07 0.45/0.55 0.7/0.9 1/1',"
FILM_VF = {"el_river": _LIFT + _RESTORE}
CREDIT = {**{f: "공장·전기 일·서울 영상: 미군 공개 영상(DVIDS)" for f in CUT_FILMS}, **{f: "서버 영상: NASA" for f in ("el_racks", "el_cables", "el_boards")}, "el_dome": "공장 영상(미국, 2022): NASA", "el_spacertl": "공장 영상(미국, 2026): NASA", "el_river": "영화 The River (1938, 미국 농업안정청) — 미국 정부 저작물"}
FOOTAGE = {
    'el_river_switch': ('el_river', 1827.2, 12.4, 1280),        # A01 배전반 손
    'el_river_tower': ('el_river', 1868.2, 8.8, 1280),        # A04 송전탑이 하늘로 줄지어 섬, 전선을 따라 올려다봄
    'el_river_kitchen': ('el_river', 1458.4, 11.0, 1280),        # A05 어두운 농가 부엌
    'el_river_steel': ('el_river', 685.2, 26.3, 1280),        # A06 제철소
    'el_river_sub': ('el_river', 1823.2, 3.6, 1280),        # A15 변전소 철탑 뒤로 댐, 애자 클로즈업
    'el_river_line': ('el_river', 1860.2, 5.6, 1280),        # A16 송전선·철탑이 하늘을 가로지름
    'el_river_dam': ('el_river', 1849.2, 10.0, 1280),        # A17 댐 방류 물보라와 전선
    'el_river_build': ('el_river', 1700.2, 10.0, 1280),        # A18 댐 건설 현장
    'el_river_smoke': ('el_river', 668.2, 13.6, 1280),        # A19 제철소 굴뚝 연기
    'el_river_meal': ('el_river', 1471.2, 11.6, 1280),        # A31 농가의 밥상
    'el_dome_cart': ('el_dome', 176.0, 9.5, 1280),        # A38 공장
    'el_dome_hands': ('el_dome', 377.0, 8.0, 1280),        # A39 공장
    'el_lift': ('el_spacertl', 58.0, 12.0, 1280),        # A40 공장 타임랩스
    # 2판 (2027-01-02): 손으로 잘라 둔 조각이라 시작은 0 (CUT_FILMS 로 백업)
    'el_sparks': ('el_sparks', 0, 10, 1280),        # A54
    'el_redsteel': ('el_redsteel', 0, 10.9, 1280),        # A55
    'el_crane': ('el_crane', 0, 23.9, 1280),        # A56
    'el_hallweld': ('el_hallweld', 0, 15.5, 1280),        # A57
    'el_plasma': ('el_plasma', 0, 23.9, 1280),        # A58
    'el_cnc': ('el_cnc', 0, 39.5, 1280),        # A59
    'el_weld': ('el_weld', 0, 9.9, 1280),        # A60
    'el_racks': ('el_racks', 0, 33.9, 1280),        # A61
    'el_cables': ('el_cables', 0, 17.9, 1280),        # A62
    'el_boards': ('el_boards', 0, 12.9, 1280),        # A63
    'el_substation': ('el_substation', 0, 12.9, 1280),        # A64
    'el_generator': ('el_generator', 0, 12.9, 1280),        # A65
    'el_linemen': ('el_linemen', 0, 17.9, 1280),        # A66
    'el_bucket': ('el_bucket', 0, 10.9, 1280),        # A67
    'el_towerlift': ('el_towerlift', 0, 4.7, 1280),        # A68 (원본 880x494)
    'el_turbine': ('el_turbine', 0, 27.9, 1280),        # A69
    'el_seoultower': ('el_seoultower', 0, 6.9, 1280),        # A70
    'el_seoulnight': ('el_seoulnight', 0, 9.9, 1280),        # A73
    'el_aptpark': ('el_aptpark', 0, 3.9, 1280),        # A74
    'el_pan': ('el_pan', 0, 9.7, 1280),        # A75
    'el_weldsparks': ('el_weldsparks', 0, 9.9, 1280),        # A77
}


def credits(shots: list) -> list[str]:
    """화면에 실제로 쓴 자료의 설명란 줄."""
    s, out = repr(shots), []
    for k, (_u, c) in PHOTO.items():
        if f"'img': '{k}'" in s:                            # 물건 부품 이름(el_meter)과 헷갈리지 않게
            out.append(c)
    return out + list(dict.fromkeys(c for f, c in CREDIT.items() if any(f"'film': '{k}'" in s for k, v in FOOTAGE.items() if v[0] == f)))
