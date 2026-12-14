"""AI 골드러시 편 자료 표 (조사: scratchpad/gr/research.md · 접촉 시트 scratchpad/gr/frames). 퍼블릭 도메인·이용 제한 없음·미국 정부 저작물·CC0 만.
IMAGES = {파일: 주소 또는 [주소…] 또는 {"tif", "w", "crop"}} · FILMS = {영화: mp4} · FOOTAGE = {구간: (영화, 시작초, 길이, 가로)}.
위키미디어는 Special:FilePath?width= (줄인 그림)로 받음 — 원본 주소는 429 가 잦음.
"""
LOC = "https://tile.loc.gov/storage-services/"
WM = "https://commons.wikimedia.org/wiki/Special:FilePath/"


def wm(name: str, w: int = 1600) -> str:
    return f"{WM}{name}?width={w}"


IMAGES = {
    "gr_camp1850.jpg": {"tif": LOC + "master/pnp/ppmscd/07800/07853u.tif", "w": 1800, "crop": [0.12, 0.16, 0.88, 0.86], "auto": True},
    "gr_sf1851.jpg": {"tif": LOC + "master/pnp/cph/3g00000/3g07000/3g07400/3g07421u.tif", "w": 1800, "crop": [0.21, 0.21, 0.78, 0.74]},
    "gr_marshall_mill.jpg": LOC + "service/pnp/cph/3c30000/3c37000/3c37100/3c37164v.jpg",
    "gr_mill1849.jpg": wm("Sutter's_Saw_Mill_-_16_April_1849_-_William_Rich_Hutton.jpg"),
    "gr_brannan.jpg": wm("Samuel_Brannan.jpg", 600),       # 유타 역사학회 사진(작음, 두 배로 키워 씀)
        "gr_levi.jpg": wm("Levi_Strauss_1.jpg", 1300),
    "gr_levi_ad.jpg": wm("Advertising_for_Levi_Strauss--It's_no_use_they_can't_be_ripped.jpg", 1400),
    "gr_four_miners.jpg": wm("-Four_Gold_Miners_Seated_in_Front_of_Their_House-_MET_DP332504.jpg", 1400),
    "gr_longtom.jpg": wm("California_gold_miners_with_long_tom.jpg", 1600),
    "gr_miner_portrait.jpg": wm("Portrait_of_a_California_Gold_Rush_Miner,_by_George_H._Johnson.jpg", 1200),
    "gr_ships.jpg": wm("Ships-abandoned-in-Yerba-Buena-Cove-San-Francisco-during-the-California-gold-rush.-1849.jpg", 2000),
    "gr_waytheygo.jpg": [LOC + "service/pnp/pga/05000/05072v.jpg", wm("The_way_they_go_to_California_-_lith._&_pub._by_N._Currier._LCCN91481165.jpg", 2000)],
    "gr_thingsare.jpg": [LOC + "service/pnp/cph/3a10000/3a13000/3a13800/3a13856r.jpg", wm("Things_as_they_are_LCCN2008661518.jpg", 1600)],
        "gr_marshall.jpg": wm("James_Marshall2.jpg", 1000),
    "gr_nasa_wafer.jpg": "https://images-assets.nasa.gov/image/1300929/1300929~large.jpg",
    "gr_nasa_rack.jpg": "https://images-assets.nasa.gov/image/GSFC_20171208_Archive_e002030/GSFC_20171208_Archive_e002030~orig.jpg",
    "gr_nasa_pleiades.jpg": "https://images-assets.nasa.gov/image/ARC-2008-ACD08-0272-005/ARC-2008-ACD08-0272-005~orig.jpg",
    "gr_nasa_chip.jpg": "https://images-assets.nasa.gov/image/GRC-2015-C-00598/GRC-2015-C-00598~orig.jpg",
    "gr_korea_night.jpg": "https://images-assets.nasa.gov/image/iss038e038300/iss038e038300~large.jpg",
}

FILMS = {
    "gr_fc98": "https://archive.org/download/fc-fc-98/fc-fc-98.mp4",
    "gr_rush25": "https://archive.org/download/the-gold-rush-film-1925/The-Gold-Rush-1925.mp4",
    "gr_trip06": "https://archive.org/download/TripDown1905/TripDown1905.mp4",
    "gr_story50": "https://archive.org/download/StoryWit1950/StoryWit1950.mp4",
    "gr_sharp": "https://archive.org/download/sharp_calculator_2/sharp_calculator_2.mp4",
    "gr_msf": "https://images-assets.nasa.gov/video/ARC-20190821-AAV3214-ModularSupercomputer-BRollResource-NASAWeb/ARC-20190821-AAV3214-ModularSupercomputer-BRollResource-NASAWeb~large.mp4",
}
_RESTORE = "deflicker=size=5,hqdn3d=3:3:6:6,unsharp=5:5:0.7:5:5:0,eq=contrast=1.06:saturation=0.9"   # 3판: 옛 영상 복원 (깜빡임·잡음 줄이고 또렷하게)
FILM_VF: dict = {"gr_fc98": _RESTORE, "gr_rush25": "deflicker=size=5,hqdn3d=1:1:2:2,unsharp=3:3:0.4:3:3:0", "gr_trip06": _RESTORE, "gr_story50": _RESTORE}
FOOTAGE = {
    "gr_pan_wide": ("gr_fc98", 88.5, 9.0, 1280),     # 개울가 원경: 냄비질 + 삽질 (포드 1920)
    "gr_pan_close": ("gr_fc98", 100.5, 18.0, 1280),  # 가까이: 쭈그려 냄비 흔들기 + 삽으로 자갈
    "gr_pan_pan": ("gr_fc98", 120.2, 3.6, 1280),     # 냄비 클로즈업
    "gr_pan_pick": ("gr_fc98", 253.2, 7.6, 1280),    # 냄비 속 손가락으로 금 고르기
    "gr_nugget": ("gr_fc98", 262.2, 5.6, 1280),      # 손바닥 위 사금
    "gr_line": ("gr_rush25", 28.5, 3.6, 1280),       # 눈 비탈을 줄지어 오르는 사람들 (1925 영화) — 3.7초부터 어두워져 글자 카드(The Chilkoot Pass…)라 앞 3.6초만
    "gr_camp": ("gr_rush25", 51.2, 4.8, 1280),       # 산 아래 천막촌과 행렬 — 4.9초부터 글자 카드(The Top of the Pass.)라 앞 4.8초만
    "gr_climb": ("gr_rush25", 64.5, 35.0, 1280),     # 칠쿳 고개를 기어오르는 사람들
    "gr_jim": ("gr_rush25", 222.5, 7.0, 1280),       # 금을 찾고 두 팔 번쩍
    "gr_mkt_wide": ("gr_trip06", 47.0, 40.0, 1280),  # 1906 마켓 거리
    "gr_mkt_cross": ("gr_trip06", 185.0, 44.0, 1280),
    "gr_mkt_auto": ("gr_trip06", 599.0, 44.0, 1280),
    "gr_sw_racks": ("gr_story50", 346.0, 33.0, 1280),  # 끝없이 늘어선 전화 교환기 선반 (1950)
    "gr_sw_parts": ("gr_story50", 725.5, 14.0, 1280),
    "gr_sw_lab": ("gr_story50", 825.5, 19.0, 1280),
    "gr_sw_relay": ("gr_story50", 945.5, 14.0, 1280),
    "gr_sw_rack2": ("gr_story50", 985.5, 19.0, 1280),
    "gr_sh_dollar": ("gr_sharp", 3.2, 11.5, 1280),   # 1달러 지폐가 점점 작아짐
    "gr_sh_digits": ("gr_sharp", 17.2, 5.6, 1280),
    "gr_sh_roll": ("gr_sharp", 24.2, 8.6, 1280),
    "gr_msf_ext": ("gr_msf", 30.2, 11.8, 1280),
    "gr_msf_racks": ("gr_msf", 74.7, 13.1, 1280),
    "gr_msf_cables": ("gr_msf", 111.5, 10.8, 1280),
    "gr_msf_boards": ("gr_msf", 185.9, 18.4, 1280),
}

CREDITS = [
    "사진: 미국 의회도서관 — 캘리포니아 금광 캠프 은판 1850 · 샌프란시스코 항구 1851 · 서터 제재소 앞 제임스 마셜(R. H. 밴스 1850) · N. 커리어 〈The way they go to California〉 1849 · 〈Things as they are〉 1849 (저작권 제한 없음)",
    "사진·그림: 위키미디어 공용 퍼블릭 도메인 — 샘 브래넌 사진(유타 역사학회) · 서터 제재소 스케치(W. R. 허턴 1849) · 리바이 스트라우스 초상 · 리바이스 옛 광고 · 롱 톰과 광부들(G. H. 존슨) · 광부 초상(G. H. 존슨) · 예르바 부에나 만의 버려진 배(윌리엄 슈) · 제임스 마셜 초상",
    "사진: 메트로폴리탄 미술관 〈Four Gold Miners Seated in Front of Their House〉 c.1852 (CC0)",
    "사진·영상: NASA (실리콘 웨이퍼·슈퍼컴퓨터·한반도의 밤 ISS038 · 에임스 모듈형 슈퍼컴퓨팅 시설 2019), 미국 연방 정부 저작물",
    "영상: Ford Educational Weekly (1920, 사금 냄비질) · 〈The Gold Rush〉(찰리 채플린, 1925, 미국 퍼블릭 도메인 — 1897년 클론다이크 배경이라 '골드러시의 상징'으로만 씀) · 〈A Trip Down Market Street〉(1906) · 〈Story Without End〉(1950, Prelinger Archives) · 1970년대 계산기 광고(Prelinger Archives)",
    "그림: 인물 캐릭터·돈의 길·주가 선·장부·지면은 이 영상을 위해 다시 그린 화면입니다 (숫자·문장은 위 출처 그대로)",
]
