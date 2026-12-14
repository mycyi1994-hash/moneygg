"""대본 v2 화면 h1 새 자료 (퍼블릭 도메인 · 미국 정부 저작물 · CC0 · CC BY 만. CC BY-SA·AP·게티·로이터·유튜브 퍼온 것 금지).
LOCAL = {"이름": "web/assets/img 안 파일 이름"} · CREDITS = ["설명란 '자료' 줄 (저작자·라이선스)"]

만든 법 (2026-11-11, 다시 만들 때)
- oa_h1_hrg_p11.jpg · oa_h1_hrg_p12.jpg = 미국 상원 상무위원회 청문회 기록 S. Hrg. 119-143 (2025.5.8, govinfo CHRG-119shrg61426.pdf,
  미국 연방 정부 저작물 = 퍼블릭 도메인) 11쪽(올트먼 서면 증언 머리 'PREPARED STATEMENT OF SAM ALTMAN')·12쪽('Infrastructure is destiny,
  and we need a lot more of it.')을 330dpi 로 그려(pdftoppm -r 330) 본문 칸만 잘라 냄: x 120~495pt, 11쪽 y 285~520pt · 12쪽 y 330~700pt.
  (PDF 사본: scratchpad/openai/dl/chrg_119_61426.pdf)
- oa_h1_s2tl_first.jpg · oa_h1_s2tl_last.jpg = 애빌린 Sentinel-2 월별 타임랩스(_oa_s2tl.mp4, 초당 30장 = web/assets/film/s2_all@30)의
  첫 장(0001, 2024-01)과 마지막 장(0339, 2026-10) — 영상과 같은 틀의 정지 화면 (영상 앞뒤를 끊김 없이 잇는 데 씀).
  Contains modified Copernicus Sentinel data 2024–2026 (이미 CREDITS 에 있음).
"""
LOCAL = {
    "h1_hrg11": "oa_h1_hrg_p11.jpg",
    "h1_hrg12": "oa_h1_hrg_p12.jpg",
    "h1_s2first": "oa_h1_s2tl_first.jpg",
    "h1_s2last": "oa_h1_s2tl_last.jpg",
}
CREDITS = [
    "청문회 기록: 미국 상원 상무위원회 S. Hrg. 119-143 (2025.5.8, 올트먼 서면 증언), 미국 연방 정부 저작물",
]
