"""대공황 편 자료 표 (조사·반박 검토 2026-12-23, scratchpad/depr/verify_assets.md).

IMAGES = {파일: 원본 주소} · FILMS = {영화: mp4} · FOOTAGE = {구간: (영화, 시작초, 길이, 가로)}.
권리: 의회 의사록 = 미국 정부 간행물 · 뱁슨 = Bain Collection 'No known restrictions' · 코럴게이블스 = HABS(의회도서관) · 마이애미 1926 = 1931년 이전 공표 ·
      Ford 영화 = 1916~29년 제작, 국립문서보관소 · Prelinger/FedFlix = archive.org Public Domain 표기.
말로 하지 않는 것: fc-fc-2446 은 1919년 극영화 · OaklandC1928 은 캘리포니아 오클랜드 홍보 영화 · ValleyTo1940 은 1940년 제철 마을 영화(그림만) → 설명란에 밝힘.
"""
IMAGES = {
    "dp_babson_1918.jpg": "https://www.loc.gov/item/2014706447",
    "dp_coral_sketch.jpg": "https://www.loc.gov/pictures/collection/hh/ (HABS FL-335-2)",
    "dp_miami_1926.jpg": "https://commons.wikimedia.org/ (Miami's new drydock, results of hurricane, 1926)",
    "dp_crec_page.jpg": "https://www.govinfo.gov/content/pkg/GPO-CRECB-1932-pt14-v75/pdf/GPO-CRECB-1932-pt14-v75-7-1.pdf",
    "dp_crec_letter.jpg": "https://www.govinfo.gov/content/pkg/GPO-CRECB-1932-pt14-v75/pdf/GPO-CRECB-1932-pt14-v75-7-1.pdf",
}
_IDS = {"BetterHo1935": "BetterHo1935", "OaklandC1928": "OaklandC1928", "ValleyTo1940": "ValleyTo1940", "ABetterNewYorkCity1937": "ABetterNewYorkCity1937", "fc-fc-2446": "fc-fc-2446", "fc-fc-2466": "fc-fc-2466",
        "fc-fc-2573": "fc-fc-2573", "fc-fc-2199": "fc-fc-2199"}
FILMS = {k: f"https://archive.org/download/{v}/{v}.mp4" for k, v in _IDS.items()}
FILMS["News19330309"] = "https://archive.org/download/1933-03-09_President_Roosevelts_Emergency_Bank_Bill/1933-03-09_President_Roosevelts_Emergency_Bank_Bill.mp4"
_SOFT = "deflicker=size=5,hqdn3d=1:1:2:2,unsharp=3:3:0.4:3:3:0"
FILM_VF = {f: _SOFT for f in FILMS}
FOOTAGE = {
    "dp_carpenter_1935": ("BetterHo1935", 72.8, 7.0, 1280),         # 목조 주택 공사 (삽질·골조·지붕널)
    "dp_carpenter_b": ("BetterHo1935", 57.2, 6.6, 1280),             # 공사장 흙 파기 (b_jobs 앞)
    "dp_newyork_1937": ("ABetterNewYorkCity1937", 41.5, 6.0, 1280),  # 뉴욕 (1937년 시 영화)
    "dp_brick_1935": ("BetterHo1935", 81.2, 14.0, 1280),             # 벽돌공·지붕 일꾼
    "dp_graph_a": ("BetterHo1935", 14.10, 9.6, 1280),                # 막대그래프 1929 (해설 14.55초와 소리 맞춤)
    "dp_graph_b": ("BetterHo1935", 23.78, 11.0, 1280),               # 막대그래프 1931~ (해설 24.98초와 소리 맞춤)
    "dp_ford_cars": ("fc-fc-2573", 295.6, 12.0, 1280),               # 디트로이트 하일랜드파크 공장 앞 자동차 줄
    "dp_lots_1919": ("fc-fc-2446", 442.3, 4.2, 1280),                # LOTS 팻말 앞 집 살 사람들
    "dp_farm_1923": ("fc-fc-2199", 180.5, 12.0, 1280),               # 농가 사람들
    "dp_oak_air": ("OaklandC1928", 208.2, 16.6, 1280),               # 하늘에서 본 주택가
    "dp_saw_log": ("fc-fc-2466", 435.7, 10.0, 1280),                 # 통나무가 제재소로
    "dp_saw_mill": ("fc-fc-2466", 465.2, 9.0, 1280),                 # 제재톱
    "dp_gate_1940": ("ValleyTo1940", 755.5, 10.0, 1280),             # 멈춘 공장 앞 남자
    "dp_news_1933": ("News19330309", 34.2, 10.0, 1280),              # 1933년 3월 은행 휴무 때 거리
}
CREDITS: list = []
