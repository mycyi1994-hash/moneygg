"""전기요금 편(elec) 자료 표. 번호(A..)·권리·주의 = docs/편/elec/03_자료표.md, 권리 검수 = 07_검수_권리.md.

PHOTO = {그림 이름: (원래 주소, 설명란에 적을 한 줄)} · FILMS = {영화: 주소} · FOOTAGE = {구간: (영화, 시작초, 길이, 가로)} · CREDIT = 영화마다 설명란 한 줄.
화면에는 구간·그림 이름만 적는다. 설명란에는 실제로 쓴 것만(credits).
"""

from __future__ import annotations

PHOTO = {
    'el_iss038e038300': ('https://images.nasa.gov/details/iss038e038300',
        '우주정거장에서 본 밤의 한반도와 동아시아 — 미국 정부 저작물'),
    'el_winternight': ('https://commons.wikimedia.org/wiki/File:Seoul_Winter_Night_(192266123).jpeg',
        '눈·겨울 밤의 서울 전경, 불 켠 집들 — CC BY 3.0 (Mathew Schwartz)'),
    'el_iss066e158841': ('https://images.nasa.gov/details/iss066e158841',
        '밤의 서울과 한강, 우주에서 — 미국 정부 저작물'),
    'el_meter': ('https://commons.wikimedia.org/wiki/File:Itron_OpenWay_Electricity_Meter_with_Two-Way_Communications.JPG',
        '전기 계량기 정면, 숫자창 00000 — CC BY 3.0 (Dwight Burdette)'),
    'el_hyundai': ('https://commons.wikimedia.org/wiki/File:Hyundai_car_assembly_line.jpg',
        '현대차 조립 라인 — CC BY 2.5 (Anonyme)'),
    'el_road1954': ('https://commons.wikimedia.org/wiki/File:서울_중앙청_앞_대로를_지나는_시내버스_(1954년_7월_14일).jpg',
        '1954년 중앙청 앞 — CC BY 4.0 (한국저작권위원회)'),
    'el_iss073e0003716': ('https://images.nasa.gov/details/iss073e0003716',
        '밤의 서울, 우주에서 — 미국 정부 저작물'),
    'el_kori': ('https://commons.wikimedia.org/wiki/File:Kori_Nuclear_Power_Plant_(8505820845).jpg',
        '고리 원전, 바다에서 — 퍼블릭 도메인 (IAEA Imagebank 표시)'),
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
    'el_chimney': ('https://commons.wikimedia.org/wiki/File:Chimney_of_old_apartment_complex_in_South_Korea.jpg',
        '아파트 단지 굴뚝 — 퍼블릭 도메인'),
    'el_iss069e027403': ('https://images.nasa.gov/details/iss069e027403',
        '밤의 한국 도시와 강, 우주에서 — 미국 정부 저작물'),
    'el_acwall': ('https://commons.wikimedia.org/wiki/File:Stone_wall_of_a_building_with_air_conditioning_units_and_a_satellite_dish_in_a_sunny_outdoor_setting.jpg',
        '돌벽의 에어컨 실외기 — 유럽 사진 — CC BY 2.0 (Shixart1985)'),
    'el_aptfirst': ('https://commons.wikimedia.org/wiki/File:Cherry_Blossoms,_Metasequoia_glyptostroboides_and_the_first_high-rise_apartment_building_in_South_Korea.jpg',
        '국내 첫 고층 아파트와 벚꽃 — CC BY 3.0 (Ox1997cow)'),
}
IMAGES = {k: f"assets/img/{k}.jpg" for k in PHOTO}
SOURCES = {f"{k}.jpg": u for k, (u, _c) in PHOTO.items()}
_UP = "https://upload.wikimedia.org/wikipedia/commons/transcoded/"
FILMS = {
    "el_river": _UP + "e/e8/The_River_%281938%29.webm/The_River_%281938%29.webm.480p.vp9.webm",
    "el_keijo": _UP + "9/9e/1937_Keijo%2C_Korea_VP8.webm/1937_Keijo%2C_Korea_VP8.webm.480p.vp9.webm",
    "el_holmes": _UP + "d/db/Korea_circa_1901%2C_by_Burton_Holmes.webm/Korea_circa_1901%2C_by_Burton_Holmes.webm.240p.vp9.webm",
}
_RESTORE = "deflicker=mode=pm:size=7,hqdn3d=3:2.2:5:4,unsharp=5:5:0.7:5:5:0"
_LIFT = "curves=all='0/0 0.12/0.07 0.45/0.55 0.7/0.9 1/1',"
FILM_VF = {"el_river": _LIFT + _RESTORE, "el_keijo": "curves=all='0/0 0.15/0.08 0.45/0.66 0.6/0.9 1/1'," + _RESTORE, "el_holmes": "crop=iw:ih*0.6:0:ih*0.095," + _RESTORE}
CREDIT = {"el_river": "영화 The River (1938, 미국 농업안정청) — 미국 정부 저작물", "el_keijo": "1937 Keijo, Korea — 퍼블릭 도메인", "el_holmes": "Korea circa 1901 (Burton Holmes) — 퍼블릭 도메인"}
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
    'el_keijo_street': ('el_keijo', 31.2, 13.0, 1280),        # A22 1937년 경성 거리
    'el_river_meal': ('el_river', 1471.2, 11.6, 1280),        # A31 농가의 밥상
}


def credits(shots: list) -> list[str]:
    """화면에 실제로 쓴 자료의 설명란 줄."""
    s, out = repr(shots), []
    for k, (_u, c) in PHOTO.items():
        if f"'{k}'" in s:
            out.append(c)
    return out + [c for f, c in CREDIT.items() if any(f"'{k}'" in s for k, v in FOOTAGE.items() if v[0] == f)]
