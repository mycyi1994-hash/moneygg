"""엔비디아 편 화면 담당 e 의 자료 (형식은 _nv_assets.py 머리말). 9장 · 10장 · 결말.

받은 날 2026-11-11 (라이선스는 위키미디어 공용 imageinfo · energy.gov 페이지로 확인, scratchpad/nvidia/media/c_hw2.json).
- nve_tpu_v4   Commons 'TPU v4.png' — Norman P. Jouppi 외 (arXiv 2304.01433), CC BY 4.0 (TPU v4 패키지 넷이 달린 기판)
- nve_summit   Commons 'Summit (supercomputer).jpg' — Carlos Jones/ORNL, CC BY 2.0 (오크리지 서밋 서버실, 2018)
- nve_jh_wh25  Commons 'P20250430JB-0891.jpg' — Official White House Photo by Joyce N. Boghosian, 퍼블릭 도메인 (2025.4.30 '미국에 투자' 행사에서 발언하는 젠슨 황)
오픈AI 편 자료도 같은 이름으로 씀: h2_die (Fritzchens Fritz GF110 다이, CC0) · g2_jensen_2023 (總統府, CC BY 2.0).
담당 a 의 자료도 같은 이름으로 씀(첫 장면 회수): nva_doe_c1 (미국 에너지부 1952 착공 사진) · nva_naip (USDA NAIP 2023 항공사진) — 저작자 표기는 a 의 CREDITS.
담당 b 의 조각도 이름 그대로 부름: nxnvb_canvas (3장 모나리자 점 그림, k212) · nxnvb_shop (4장 불 켜 둔 가게, k215).
"""
LOCAL: dict = {}
REMOTE: dict = {
    "nve_tpu_v4": ("nve_tpu_v4.jpg", "TPU_v4.png"),
    "nve_summit": ("nve_summit_hall.jpg", "Summit_(supercomputer).jpg"),
    "nve_jh_wh25": ("nve_jensen_wh2025.jpg", "P20250430JB-0891.jpg"),
}
FILMS: dict = {}
FOOTAGE: dict = {}
FILM_VF: dict = {}
CREDITS: list = [
    "Norman P. Jouppi 외 — TPU v4 사진 (arXiv 2304.01433, CC BY 4.0)",
    "Carlos Jones / Oak Ridge National Laboratory — 서밋 슈퍼컴퓨터 사진 (CC BY 2.0)",
    "Official White House Photo by Joyce N. Boghosian — 2025.4.30 젠슨 황 사진 (퍼블릭 도메인)",
    "Fritzchens Fritz — GF110(지포스 GTX 580) 칩 다이 사진 (CC0)",
    "總統府(중화민국 총통부) — 젠슨 황 사진 2023.11.9 (CC BY 2.0)",
]
