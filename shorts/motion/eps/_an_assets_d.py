"""앤트로픽 편 화면 담당 d 자료 (7장 속도를 늦추자는 회사 · 8장 그런데 · 결말) — 형식은 _an_assets.py 머리말.

새로 받은 파일 없음. 이미 있는 자료만 씀:
  an_bengio  = 2023-07-25 상원 법사위 'Principles for Regulation' 영상(미국 연방 정부 저작물)에서 요슈아 벤지오 모두 발언 구간
               (잘라 둔 web/assets/film/_oa_sen23b_2850.mp4, 2850초부터 200초 — 10~120초에 벤지오가 말함). k86 에 씀.
  오픈AI 편 자료 그대로: altman25 (Steve Jurvetson, CC BY 2.0 — Flickr 54446118165, 2025.4.11 TED) · wh_si_a (백악관 2026.9.29 오찬, PD)
"""

# (v1.4) 썸네일 얼굴: and_st_amodei_front.jpg = 2023.7.25 상원 법사위 영상(미국 정부 저작물) 잘라 둔 _oa_sen23b_4200.mp4 의 1.33초 정지 화면
#   (본편 3:44 무렵 b_amodei2 구간, 앞을 보는 프레임 — ffmpeg -ss 1.33 -frames:v 1, 1280×720)
LOCAL: dict = {"st_amodei_front": "and_st_amodei_front.jpg"}
REMOTE: dict = {}
FILMS: dict = {}
FOOTAGE = {
    "an_bengio": ("oa_sen23b_2850", 70, 26, 1280),        # 요슈아 벤지오 모두 발언 (2023.7.25 상원 법사위, 미국 정부 저작물)
}
FILM_VF: dict = {}
CREDITS = [
    "Photo: Steve Jurvetson (Sam Altman, TED 2025), CC BY 2.0",
]
