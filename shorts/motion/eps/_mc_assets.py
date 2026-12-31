"""시가총액 1위 편 자료 표 (조사: scratchpad/mcap/research.md '갈래: assets', 구간 시트: 1초 간격으로 다시 봄 2026-12-16).

IMAGES = {파일: 주소 | [주소…] | {"tif", "w", "crop"}} · FILMS = {영화: mp4} · FOOTAGE = {구간: (영화, 시작초, 길이, 가로)} · FILM_VF = {영화: ffmpeg 필터}.
권리: 미국 의회도서관 (Puck 판화 — 1901·1904 출판, 저작권 제한 없음) · 위키미디어 공용 퍼블릭 도메인 · Prelinger Archives(PD) ·
포드 필름 컬렉션(1920·1921 출판, 미국 PD) · 미국 전시정보국 영화(정부 저작물). AP·게티·CC BY-SA 없음, 출처 불분명 사진(Crowd_outside_nyse) 안 씀.
위키미디어 서버가 429 로 막혀 있으면 받지 못한 그림은 빠짐 → _mc_vis 가 그 비트를 그린 판으로 대신함(HAVE 로 확인).
"""
from pathlib import Path

LOC = "https://tile.loc.gov/storage-services/"
_WM = "https://upload.wikimedia.org/wikipedia/commons/"


def wm(path: str, name: str, w: int | None = 1920) -> list:
    """위키미디어 원본·줄인 그림 주소 (path = 'e/ed')."""
    return ([f"{_WM}thumb/{path}/{name}/{w}px-{name}"] if w else []) + [f"{_WM}{path}/{name}"]


IMAGES = {
    "mc_octopus1904.jpg": {"tif": LOC + "master/pnp/ppmsca/25800/25884u.tif", "w": 4400, "crop": [0.545, 0.09, 0.965, 0.64]},   # 펼친 두 쪽 중 오른쪽 쪽(문어 눈·유정탑·의사당). Puck 〈Next!〉 1904 (우도 케플러) 스탠더드오일 문어 — LOC ppmsca 25884
    "mc_bubble1901.jpg": LOC + "service/pnp/cph/3g00000/3g07000/3g07800/3g07880v.jpg",       # Puck 〈Wall Street Bubbles — Always the Same〉 1901
    "mc_ticker1922.jpg": LOC + "service/pnp/ds/06700/06719v.jpg",                          # 뉴욕증권거래소 시세기 통제실 1922
}
_WMI = {   # 위키미디어 (퍼블릭 도메인) — 429 로 막혀 못 받았으면 표에서 빠짐 (렌더가 받다가 멈추지 않게)
    "mc_voc1606.jpg": wm("e/ed", "VOC_aandeel_9_september_1606.jpg"),                       # 가장 오래된 VOC 주식 1606-09-09
    "mc_rockefeller.jpg": wm("a/a0", "Portrait_of_J._D._Rockefeller.jpg", 1280),             # 존 D. 록펠러 초상 (1885년 무렵, 퍼블릭 도메인)
    "mc_carnegie1913.jpg": wm("b/b5", "Andrew_Carnegie,_three-quarter_length_portrait,_seated,_facing_slightly_left,_1913.jpg", 1280),   # 앤드루 카네기 1913 (LOC, 제한 없음)
    "mc_bellops.jpg": wm("8/8e", "Photograph_of_Women_Working_at_a_Bell_System_Telephone_Switchboard_%283660047829%29.jpg"),   # 벨 시스템 교환원 (NARA)
}
_IMG = Path(__file__).resolve().parents[1] / "web" / "assets" / "img"
IMAGES.update({k: v for k, v in _WMI.items() if (_IMG / k).exists()})
HAVE = {k.rsplit(".", 1)[0] for k in IMAGES if (_IMG / k).exists()}

FILMS = {
    "306-163": "https://archive.org/download/306-163/306-163.mp4",                       # 〈Steel Town〉 1944 전시정보국(OWI)
    "SteelASy1936": "https://archive.org/download/SteelASy1936/SteelASy1936.mp4",        # 〈Steel: A Symphony of Industry〉 1936 (Prelinger)
    "MasterHa1936": "https://archive.org/download/MasterHa1936/MasterHa1936.mp4",        # 〈Master Hands〉 1936 쉐보레(GM) 공장 (Prelinger)
    "fc-fc-94": "https://archive.org/download/fc-fc-94/fc-fc-94.mp4",                    # 포드 1921 (유전 · 전화 교환원)
    "fc-fc-1010a-b": "https://archive.org/download/fc-fc-1010a-b/fc-fc-1010a-b.mp4",     # 〈Number Please〉 1920 전화
    "fc-fc-942": "https://archive.org/download/fc-fc-942/fc-fc-942.mp4",                 # 뉴욕 1921 (월가)
    "OnGuard1956": "https://archive.org/download/OnGuard1956/OnGuard1956.mp4",           # 〈On Guard! The Story of SAGE〉 1956 IBM (Prelinger)
    "WhatMake1952": "https://archive.org/download/WhatMake1952/WhatMake1952.mp4",        # 증권거래소 애니메이션 1952 (Prelinger)
}
_SOFT = "deflicker=size=5,hqdn3d=1.5:1.5:3:3,unsharp=3:3:0.5:3:3:0"                # 무성 영화(640~720px): 약하게
_RESTORE = "deflicker=size=5,hqdn3d=3:3:6:6,unsharp=5:5:0.7:5:5:0,eq=contrast=1.06:saturation=0.9"
FILM_VF = {
    "306-163": "crop=960:720:160:0," + _RESTORE,                       # 1280×720 안 4:3 → 양옆 검은 띠 잘라 냄
    "SteelASy1936": _SOFT,
    "MasterHa1936": _SOFT,
    "fc-fc-94": _SOFT + ",eq=contrast=0.94:brightness=-0.03",          # 하얗게 날아간 곳을 조금 누름
    "fc-fc-1010a-b": "crop=iw:ih*0.84:0:0," + _SOFT,                    # 아래 가운데 타임코드 글자 잘라 냄
    "fc-fc-942": "crop=iw:ih*0.84:0:0," + _SOFT,                        # 같음
    "OnGuard1956": _SOFT,
    "WhatMake1952": "hqdn3d=1:1:2:2",
}
# 1초 시트로 확인: 글자 카드·보관소 표지·검은 화면·타임코드가 구간 안에 없음
FOOTAGE = {
    "mc_steel_slab": ("306-163", 862.0, 28.0, 1280),        # 빨갛게 단 강판이 압연기를 지남
    "mc_steel_pour": ("306-163", 198.0, 26.0, 1280),        # 쇳물을 쳐 내는 사람 실루엣 → 쇳물 줄기 → 국자 속 불꽃
    "mc_steel_town": ("SteelASy1936", 154.0, 23.0, 1280),   # 굴뚝이 늘어선 제철소 원경 · 연기
    "mc_steel_furnace": ("SteelASy1936", 254.0, 18.0, 1280),  # 용광로 앞 일꾼 · 방호 두건
    "mc_oil_pipe": ("fc-fc-94", 11.0, 19.0, 1280),          # 1921 유전: 큰 관을 굴리는 일꾼들
    "mc_oil_derrick": ("fc-fc-94", 35.0, 6.5, 1280),        # 1921 유전탑 · 연기
    "mc_phone_rows": ("fc-fc-94", 564.0, 19.5, 1280),       # 줄지어 앉은 교환원 (584초 흰 화면 전에서 끊음)
    "mc_phone_ops": ("fc-fc-94", 526.0, 10.0, 1280),     # 교환원 손이 플러그를 꽂음 (523초 하얗게 날아간 장면 뒤)
    "mc_phone_rack": ("fc-fc-1010a-b", 361.0, 9.5, 1280),   # 교환국 천장 케이블 다발 (371초 글자 카드 전)
    "mc_gm_hands": ("MasterHa1936", 91.0, 28.0, 1280),      # 숙련공 얼굴 · 손 (88~90초 겹침 화면 뒤)
    "mc_gm_wheel": ("MasterHa1936", 255.0, 30.0, 1280),     # 큰 바퀴 · 기계 · 지붕 채광창 (251초 'GEAR & AXLE' 표지 뒤)
    "mc_ibm_bldg": ("OnGuard1956", 94.0, 16.0, 1280),       # IBM 건물 · 출근하는 사람들
    "mc_ibm_room": ("OnGuard1956", 114.0, 19.0, 1280),      # 컴퓨터 앞 기술자 · 콘솔
    "mc_ibm_women": ("OnGuard1956", 230.0, 16.0, 1280),     # 프린터를 다루는 직원
    "mc_wall_flags": ("fc-fc-942", 113.0, 20.0, 1280),      # 1921 월가 성조기 → 위로 훑는 빌딩 (112초 글자 카드 뒤)
    "mc_nyse_toon": ("WhatMake1952", 526.0, 13.5, 1280),    # 1952 거래소 객장 만화 (사고파는 사람들)
}

CREDITS = [
    "그림: 미국 의회도서관 — Puck 〈Next!〉(우도 케플러, 1904) · Puck 〈Wall Street Bubbles — Always the Same〉(1901) · 뉴욕증권거래소 시세기 통제실(1922), 저작권 제한 없음",
    "영상: 〈Steel Town〉(1944, 미국 전시정보국, 정부 저작물) · 〈Steel: A Symphony of Industry〉(1936) · 〈Master Hands〉(1936) · 〈On Guard! The Story of SAGE〉(1956) · 〈What Makes Us Tick〉(1952) — Prelinger Archives, 퍼블릭 도메인",
    "영상: Ford Motion Picture Collection(미국 국립기록원) — 〈Number Please〉(1920) · 1921 유전·전화 교환원 · 〈New York City〉(1921), 퍼블릭 도메인",
    "그림: 회사 이름표·왕관·순위판·숫자판·항구·제철소·객장 장면은 이 영상을 위해 다시 그린 화면입니다 (회사 로고는 쓰지 않음, 숫자는 위 출처 그대로)",
]
_WMN = (("mc_voc1606", "VOC 주식 1606(서프리슬란트 기록보관소)"), ("mc_rockefeller", "존 D. 록펠러 초상"),
        ("mc_carnegie1913", "앤드루 카네기 1913(의회도서관)"), ("mc_bellops", "벨 시스템 교환원(미국 국립기록원)"))
if any(k in HAVE for k, _ in _WMN):
    CREDITS.insert(1, "사진: 위키미디어 공용 퍼블릭 도메인 — " + " · ".join(
        n for k, n in _WMN if k in HAVE))
