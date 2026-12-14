"""엔비디아 편 화면 담당 a 의 자료 (형식은 _nv_assets.py 머리말) — 콜드 오픈 · 1장 · 2장 (2026-11-11).

모두 web/assets/img 안. 공시 원문 조각(nva_doc_*)은 SEC EDGAR 사본(scratchpad/nvidia/dl)을 브라우저로 그려 자른 것
(도구: scratchpad/nv_a/tools/docshot.py, 형광펜 자리 = scratchpad/nv_a/docs/spec.out.json). 미국 정부 기록이라 퍼블릭 도메인.
"""
LOCAL: dict = {
    # USDA NAIP 2023-05 (0.3m) 항공사진 — 오하이오 파이크 카운티 옛 포츠머스 기체확산 공장 터 (-83.045, 38.988 ~ -82.955, 39.03), 2400×1370 (퍼블릭 도메인)
    "nva_naip": "nva_naip_ports2023.jpg",
    # SEC 공시 원문 조각 (형광펜은 화면에서 칠함)
    "nva_doc_8k": "nva_doc_8k.jpg",                    # 8-K 2026.8.17 SB에너지 임대 보증 (상한 1,050억 달러 · 파산·임대료 미납 시 부족분)
    "nva_doc_q2rev": "nva_doc_q2rev.jpg",              # 2026.8.26 실적 발표 (매출 962억 달러 +106% · 데이터센터 890억 달러)
    "nva_doc_q2quote": "nva_doc_q2quote.jpg",          # 같은 발표의 젠슨 인용 'Now, compute is revenue'
    "nva_doc_10k_emp": "nva_doc_10k_emp.jpg",          # 10-K 2026.2.25 직원 약 4만 2천 명 · 연구개발 3만 1천 명
    "nva_doc_10k_cust": "nva_doc_10k_cust.jpg",        # 10-K 직접 고객 22% · 14%
    "nva_doc_10k_oa": "nva_doc_10k_oa.jpg",            # 10-K 'There is no assurance …' (오픈AI 계약)
    "nva_doc_8k_hf": "nva_doc_8k_hf.jpg",              # 8-K 2026.9.2 허깅페이스 인수 계약 (약 119억 달러)
    "nva_doc_pros_cover": "nva_doc_pros_cover.jpg",    # 1999.1.21 공모 설명서 표지 (PRICE $12 A SHARE · "NVDA")
    "nva_doc_pros_nv1": "nva_doc_pros_nv1.jpg",        # 공모 설명서: NV1 · 표준 · NV2 개발 중단 · RIVA128
    "nva_doc_pros_rev": "nva_doc_pros_rev.jpg",        # 공모 설명서 매출 표 (창업 1993.4.5 · 1995 $1,182 · 1996 $3,912 · 1997 $29,071 천 달러)
    "nva_doc_pros_bio": "nva_doc_pros_bio.jpg",        # 공모 설명서: 젠슨 황 1985~1993 LSI 로직
}
REMOTE: dict = {
    # 미국 에너지부 PPPO 'Portsmouth Background' 사진 (미국 정부 저작물) — 1952년 착공 현장 · 공정 건물 안
    "nva_doe_c1": ("nva_doe_ports_constr1.png", "https://www.energy.gov/sites/default/files/Ports%20history%20Construction_0.png"),
    "nva_doe_c2": ("nva_doe_ports_constr2.png", "https://www.energy.gov/sites/default/files/Ports%20history%20Construction2_0.png"),
}
FILMS: dict = {}
FOOTAGE: dict = {}
FILM_VF: dict = {}
CREDITS: list = [
    "미국 에너지부 — 포츠머스 기체확산 공장 사진 (미국 정부 저작물)",
    "항공사진: USDA Farm Service Agency, National Agriculture Imagery Program (NAIP) 2023 — 오하이오 파이크 카운티 (퍼블릭 도메인)",
    "시가총액 그래프: Nasdaq 공식 일별 종가(분할 반영) × SEC 공시 발행 주식 수로 계산",
    "總統府(중화민국 총통부) — 젠슨 황 사진 (CC BY 2.0)",
]
