"""엔비디아 편 화면 담당 d 의 자료 (형식은 _nv_assets.py 머리말) — 7장 '하루 만의 24%' · 8장 '국경과 메모리' (2026-11-11).

사진 (미국 정부 저작물 = 퍼블릭 도메인 · CC BY)
- nvd_wh_summit_20250723.jpg   백악관 공식 사진 P20250723JB-0398 (2025.7.23 AI 정상회의, 연설 중 일으켜 세운 젠슨 황) — Flickr 'The White House'
                                202101414@N05/54677035268 (2048px), 'United States government work'. Commons 같은 파일: 'Nvidia CEO Jensen Huang is recognized
                                by President Donald Trump during remarks at the White House AI Summit … (54677035268).jpg'
- nvd_jensen_wh_20251118.jpg   백악관 공식 사진 (2025.11.18 만찬 도착, Daniel Torok) — Flickr 54934445728 (2048px), 미국 정부 저작물. Commons 'Jen-Hsun Huang 2025 (2).jpg' 의 원본
- nvd_jensen_gtcjapan_2016.jpg Commons 'Jensen Huang at GTC Japan 20161005.jpg' — Masaru Kamikura, CC BY 2.0
실제 문서 (미국 정부 공개 기록 · SEC 공시 원문을 브라우저로 그려 한 부분만 자름: scratchpad/nv_d/tools/docshot.py, 사본 scratchpad/nvidia/dl)
- nvd_doc_pr23.jpg       엔비디아 8-K 첨부 실적 발표문 (2023.5.24, EX-99.1) 머리 — 'Second quarter fiscal 2024 revenue outlook of $11.00 billion'
- nvd_doc_8k22_head.jpg  8-K (2022.8.31 제출, 2022.8.26 사건) 표지 머리 · nvd_doc_8k22.jpg 같은 8-K Item 8.01 — 'new license requirement … A100 and forthcoming H100'
- nvd_doc_dcpd.jpg       대통령 문서집 DCPD-202500787 (2025.7.23 연설 녹취) 한 문단 — 'he has 100 percent' · 'at least 10 years to catch him'
- nvd_doc_10q_*.jpg      2027 회계연도 2분기 10-Q (2026.8.26): d5(2023.10 규제·사우디·UAE·베트남) · h20(2025.4 H20 허가·45억 달러) · tariff(25% 관세)
                         · fore('effectively foreclosed') · pct(중국 1% 미만) · track(칩 추적·성능 제한 장치)
- nvd_doc_cfo.jpg        2027 회계연도 2분기 CFO 해설 (2026.8.26) — 공급 약정 1,190억 → 2,790억 달러, 'primarily related to the procurement of memory'
- nvd_doc_10k.jpg        2026 회계연도 10-K — 미국 밖 본사 고객 매출 비중 31%·41%
"""
LOCAL: dict = {
    "nvd_wh_summit": "nvd_wh_summit_20250723.jpg",
    "nvd_jensen_wh25": "nvd_jensen_wh_20251118.jpg",
    "nvd_jensen_gtcj": "nvd_jensen_gtcjapan_2016.jpg",
    "nvd_doc_pr23": "nvd_doc_pr23.jpg",
    "nvd_doc_8k22_head": "nvd_doc_8k22_head.jpg",
    "nvd_doc_8k22": "nvd_doc_8k22.jpg",
    "nvd_doc_dcpd": "nvd_doc_dcpd.jpg",
    "nvd_doc_10q_d5": "nvd_doc_10q_d5.jpg",
    "nvd_doc_10q_h20": "nvd_doc_10q_h20.jpg",
    "nvd_doc_10q_tariff": "nvd_doc_10q_tariff.jpg",
    "nvd_doc_10q_fore": "nvd_doc_10q_fore.jpg",
    "nvd_doc_10q_pct": "nvd_doc_10q_pct.jpg",
    "nvd_doc_10q_track": "nvd_doc_10q_track.jpg",
    "nvd_doc_cfo": "nvd_doc_cfo.jpg",
    "nvd_doc_10k": "nvd_doc_10k.jpg",
}
REMOTE: dict = {}
FILMS: dict = {}
FOOTAGE: dict = {}
FILM_VF: dict = {}
CREDITS: list = [
    "백악관 공식 사진 (Official White House Photo, 미국 정부 저작물·퍼블릭 도메인) — 2025.7.23 AI 정상회의(P20250723JB-0398) · 2025.11.18 (Daniel Torok)",
    "Photo: Masaru Kamikura — 젠슨 황, GTC Japan 2016 (CC BY 2.0)",
    "미국 증권거래위원회(SEC EDGAR) 공시 원문 — 엔비디아 8-K(2022.8.31 · 2023.5.24 실적 발표문) · 10-Q(2026.8.26) · CFO 해설(2026.8.26) · 10-K(2026 회계연도)",
    "미국 대통령 문서집 DCPD-202500787 (govinfo, 2025.7.23 연설 녹취) · 미국 법무부 보도자료 (2025.12.8)",
    "주가: 나스닥 공식 일별 종가 (분할 반영) · 지도: Natural Earth (퍼블릭 도메인)",
]
