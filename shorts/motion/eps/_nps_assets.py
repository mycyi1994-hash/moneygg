"""국민연금 편 자료 표 (조사 2026-12-28~29, scratchpad/nps/us.md D15~D28).

권리: 1939·1962년 사회보장 영화 = Internet Archive(Prelinger/국립문서보관소) 퍼블릭 도메인 표기 · 1960년 서울 = 미 육군 통신대, 국립문서보관소 Unrestricted ·
      1969년 서울 = 미 해군 촬영(미국 정부 저작물, 목록의 이용 제한 칸은 '미정').
주의: 1962년 영화는 배우가 연기한 장면 → 실제 수급자·1982년 장면이라고 하지 않고 화면에 연도를 적음. 1960·1969년 사람들도 연금 수급자라고 부르지 않음.
"""
IMAGES = {                                                              # NASA 우주비행사 사진 (미국 정부 저작물)
    "np_seoul_a.jpg": "https://images-assets.nasa.gov/image/iss066e158841/iss066e158841~large.jpg",     # 2022-03-08 서울 야경
    "np_seoul_b.jpg": "https://images-assets.nasa.gov/image/iss073e0003716/iss073e0003716~large.jpg",   # 2025-04-24 서울 야경
}
FILMS = {
    # 레이건 도서관(국립문서보관소, Use Restriction: Unrestricted) — 설명란에 'Courtesy Ronald Reagan Presidential Library'
    "np_rg_sign": "https://catalog.archives.gov/medialz/presidential-libraries/reagan/video-5730544/4-20-1983-804.mp4",        # 1983-04-20 서명식 NAID 74627732
    "np_dc_1982": "https://catalog.archives.gov/medialz/presidential-libraries/reagan/rr-whtv/5730544/Batch0008/4-30-1982-112bc.mp4",   # 1982-04-30 워싱턴 NAID 354520368
    "np_nyse_1985": "https://catalog.archives.gov/medialz/presidential-libraries/reagan/video-5730544/3-28-1985-352.mp4",       # 1985-03-28 증권거래소 NAID 75717720
    "np_ss_1940": "https://catalog.archives.gov/medialz/mopix/047/GENERAL/47-13.wmv",                                         # 사회보장위원회 영화, 1940년 무렵 NAID 11285
    "np_nasa_night": "https://images-assets.nasa.gov/video/GSFC_20170412_Lights_m12573_EarthAtNight/GSFC_20170412_Lights_m12573_EarthAtNight~large.mp4",
    "np_seoul_1960_progress": "https://catalog.archives.gov/medialz/mopix/111/lc/111-lc-44092.mp4",
    "np_seoul_1969_navy": "https://catalog.archives.gov/medialz/mopix/428/NPC/428-npc-43612.mp4",
    "np_ss_people_1939": "https://archive.org/details/SocialSecurityForThePeople1939",
    "np_ss_story_1962": "https://archive.org/details/SocialSe1962",
}
_SOFT = "deflicker=size=5,hqdn3d=1:1:2:2,unsharp=3:3:0.4:3:3:0"
FILM_VF = {
    "np_rg_sign": "bwdif=mode=send_frame,crop=706:478:6:1,eq=gamma=1.12:contrast=1.05:saturation=1.15,hqdn3d=1:1:2:2,unsharp=5:5:0.5:5:5:0",
    "np_dc_1982": "bwdif=mode=send_frame,crop=706:478:6:1,eq=contrast=1.05,hqdn3d=1:1:2:2,unsharp=5:5:0.5:5:5:0",
    "np_nyse_1985": "bwdif=mode=send_frame,crop=706:478:6:1,eq=gamma=1.45:contrast=1.12:saturation=1.15,hqdn3d=1:1:2:2,unsharp=5:5:0.5:5:5:0",
    "np_ss_1940": "crop=616:470:6:5," + _SOFT,
    "np_nasa_night": "crop=1600:900:120:150,eq=gamma=1.15:contrast=1.08",   # 위쪽 글자·로고는 잘라 냄
    "np_seoul_1960_progress": "crop=1420:1050:250:14,eq=gamma=1.35:contrast=1.12," + _SOFT,
    "np_seoul_1969_navy": "colorbalance=rm=0.10:gm=-0.07:bm=-0.02:rh=0.06:gh=-0.05,eq=contrast=1.12:saturation=1.2," + _SOFT,
    "np_ss_people_1939": _SOFT,
    "np_ss_story_1962": "hqdn3d=1.5:1.5:3:3,unsharp=5:5:0.6:5:5:0",
}
FOOTAGE = {
    "np_rg_wide": ("np_rg_sign", 5.0, 34.0, 1280),          # 백악관 뜰 전경 → 연단으로 다가감
    "np_rg_clap": ("np_rg_sign", 760.5, 6.0, 1280),
    "np_rg_talk": ("np_rg_sign", 97.8, 7.5, 1280),          # 'Just a few months ago…' 말하는 그 순간 (입과 소리가 맞음)
    "np_rg_pen": ("np_rg_sign", 654.5, 22.0, 1280),         # 서명
    "np_rg_crowd": ("np_rg_sign", 828.5, 14.0, 1280),       # 노인 청중 속으로
    "np_82_yard": ("np_dc_1982", 14.0, 9.0, 1280),
    "np_82_street": ("np_dc_1982", 51.2, 10.0, 1280),
    "np_85_floor": ("np_nyse_1985", 322.0, 14.0, 1280),
    "np_85_bell": ("np_nyse_1985", 546.0, 20.0, 1280),
    "np_40_desk": ("np_ss_1940", 875.0, 9.4, 1280),
    "np_40_press": ("np_ss_1940", 890.3, 15.0, 1280),
    "np_40_sign": ("np_ss_1940", 906.2, 8.6, 1280),
    "np_40_man": ("np_ss_1940", 974.5, 16.0, 1280),
    "np_n_europe": ("np_nasa_night", 22.1, 4.3, 1600),
    "np_n_us": ("np_nasa_night", 27.1, 4.6, 1600),
    "np_n_korea": ("np_nasa_night", 32.1, 4.5, 1600),
    "np_n_asia": ("np_nasa_night", 47.1, 4.6, 1600),
    "np_60_wall": ("np_seoul_1960_progress", 283.0, 3.6, 1280),
    "np_60_pick": ("np_seoul_1960_progress", 229.3, 8.2, 1280),
    "np_69_street": ("np_seoul_1969_navy", 46.4, 12.0, 1280),
    "np_69_square": ("np_seoul_1969_navy", 75.3, 12.6, 1280),
    "np_69_rice": ("np_seoul_1969_navy", 265.3, 22.5, 1280),
    "np_69_cart": ("np_seoul_1969_navy", 593.3, 9.4, 1280),
    "np_39_crowd": ("np_ss_people_1939", 24.4, 8.0, 1280),
    "np_39_letter": ("np_ss_people_1939", 57.3, 5.4, 1280),
    "np_39_couple": ("np_ss_people_1939", 80.4, 13.6, 1280),
    "np_62_mail": ("np_ss_story_1962", 724.7, 9.0, 1280),
    "np_62_cards": ("np_ss_story_1962", 344.4, 18.0, 1280),
    "np_62_env": ("np_ss_story_1962", 718.0, 5.2, 1280),
    "np_62_print": ("np_ss_story_1962", 624.2, 8.0, 1280),
    "np_62_reel": ("np_ss_story_1962", 553.6, 10.4, 1280),
}
CREDITS: list = []
