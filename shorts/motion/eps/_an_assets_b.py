"""앤트로픽 편 자료 — 화면 담당 b (3장 이웃집 와이파이 · 4장 같은 날의 출발선), 2026-11-11.

문서 쪽 그림은 1차 자료 PDF 를 그대로 쪽 그림으로 뽑은 것 (scratchpad/anthropic/dl):
  anb_cai_p1·p7·p8  헌법 AI 논문 arXiv 2212.08073 1·7·8쪽 (160dpi) — CC BY 4.0, 저작자 Bai et al.
  anb_bartz_p1~p9   Bartz v. Anthropic, N.D. Cal. 3:24-cv-05417 Dkt.231 (2025.6.23 공정 이용 판결) 1·2·3·4·9쪽 (150dpi) — 미국 연방 법원 판결문 (퍼블릭 도메인)
사진 anb_udhr_er = Wikimedia Commons 'Eleanor Roosevelt UDHR.jpg' (FDR Presidential Library & Museum, CC BY 2.0).
web/assets 는 git 에 안 올라감 → 없으면 다시 만들기 (원본 PDF: https://arxiv.org/pdf/2212.08073v1 ·
CourtListener Bartz v. Anthropic 3:24-cv-05417 Dkt.231):
  pdftoppm -r 160 -f N -l N -jpeg -jpegopt quality=86 -singlefile cai_2212.08073.pdf anb_cai_pN   (N = 1, 7, 8)
  pdftoppm -r 150 -f N -l N -jpeg -jpegopt quality=86 -singlefile bartz_231.0.pdf anb_bartz_pN    (N = 1, 2, 3, 4, 9)
형광펜 좌표(쪽 안 비율)는 pdftotext -bbox 로 잰 값 — 해상도를 바꿔도 그대로 맞음."""

LOCAL = {
    "anb_cai_p1": "anb_cai_p1.jpg",
    "anb_cai_p7": "anb_cai_p7.jpg",
    "anb_cai_p8": "anb_cai_p8.jpg",
    "anb_bartz_p1": "anb_bartz_p1.jpg",
    "anb_bartz_p2": "anb_bartz_p2.jpg",
    "anb_bartz_p3": "anb_bartz_p3.jpg",
    "anb_bartz_p4": "anb_bartz_p4.jpg",
    "anb_bartz_p9": "anb_bartz_p9.jpg",
}
_CAI = "https://arxiv.org/pdf/2212.08073v1"
MAKE = {f"anb_cai_p{n}.jpg": {"pdf": _CAI, "page": n, "dpi": 160, "gray": False} for n in (1, 7, 8)}   # 없으면 PDF 에서 그 쪽을 다시 그림 (2026-12-19 재현성)
REMOTE = {
    "anb_udhr_er": ("anb_udhr_er.jpg", "Eleanor_Roosevelt_UDHR.jpg"),
}
CREDITS = [
    "논문 그림·문장: Bai et al., 'Constitutional AI: Harmlessness from AI Feedback', arXiv 2212.08073 (CC BY 4.0)",
    "법원 기록: 미국 연방 캘리포니아 북부지방법원 Bartz v. Anthropic(2025.6.23 판결) · Anthropic v. Department of War(2026.3.26 가처분 결정, 2026.8.27 판결) (미국 정부 저작물)",
    "클로드 헌법 원문: Anthropic, 'Claude's Constitution' (2026.1.22, CC0 1.0)",
    "사진: 세계인권선언 포스터를 든 엘리너 루스벨트 (1949.11, 레이크석세스) — FDR Presidential Library & Museum, CC BY 2.0 (Wikimedia Commons)",
]
