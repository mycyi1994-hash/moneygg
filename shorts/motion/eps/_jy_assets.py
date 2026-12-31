"""정주영 편 자료 표 (조사: scratchpad/jung/research.md 자료표).

사진 = 미국 국립기록원 RG 330 (국방부 장관실 기록) 'Combined Military Service Digital Photographic Files',
1998-10-27 판문점 두 번째 소떼 방북(소 501마리·차량 50대) 촬영분. 이용 제한 'Unrestricted' · 미국 정부 저작물.
주소 = catalog.archives.gov/medialz/stillpix/330-cfd/<파일> (NAID 6508979~6509004). 원본 1268×1012 (저해상도).
움직이는 옛 영상·실제 육성: 아직 없음 (research.md 위험 2).
"""

_N = "https://catalog.archives.gov/medialz/stillpix/330-cfd/"

IMAGES = {
    "jy_convoy98.jpg": _N + "DD-SD-00-01849.jpeg",        # 나무 사이 굽은 길을 따라 늘어선 소 트럭 행렬 (세로)
    "jy_pavilion98.jpg": _N + "DD-SD-00-01843.jpeg",      # 팔각정 너머 멀리 이어진 트럭 행렬
    "jy_enter98.jpg": _N + "DD-SD-00-01844.jpeg",         # 트럭이 판문점 안으로 들어옴 (감시탑)
    "jy_jsa98.jpg": _N + "DD-SD-00-01846.jpeg",           # 판문각 앞 하늘색 회담장 사이로 넘어가는 트럭
    "jy_truck98.jpg": _N + "DD-SD-00-01848.jpeg",         # 트럭 옆면 (대한적십자사)
    "jy_drivers98.jpg": _N + "DD-SD-00-01850.jpeg",       # 트럭을 넘겨주고 걸어 돌아오는 운전사들
    "jy_press98.jpg": _N + "DD-SD-00-01851.jpeg",         # 자유의 집 앞 취재진 카메라
    "jy_wave98.jpg": _N + "DD-SD-00-01854.jpeg",          # 중절모·트렌치코트의 정주영이 손을 흔듦
    "jy_face98.jpg": _N + "DD-SD-00-01863.jpeg",          # 자유의 집 회견 — 얼굴 가까이
    "jy_face98b.jpg": _N + "DD-SD-00-01862.jpeg",         # 같은 자리, 옆을 보는 얼굴
}

FILMS: dict = {}
FILM_VF: dict = {}
FOOTAGE: dict = {}

CREDITS = [
    "사진: U.S. National Archives, Records of the Office of the Secretary of Defense (RG 330), 1998-10-27 Panmunjom (NAID 6508980~6509003), 퍼블릭 도메인",
]
