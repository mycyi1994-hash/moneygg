"""버핏 편 자료 표 (경제 롱폼 1편, 2026-11-13). 형식은 _an_assets.py 머리말과 같음.
퍼블릭 도메인 · 미국 정부 저작물 · CC0 · CC BY 만 (CC BY-SA·AP·게티·로이터·C-SPAN·유튜브 퍼온 영상 금지).
조사 원본: scratchpad/buffett/media.md (사진·영상 후보와 라이선스). 다시 조판한 편지 = eps/data/bf_docs.json (docshot).
"""

W = "https://commons.wikimedia.org/wiki/Special:FilePath/"
LOC = "https://tile.loc.gov/storage-services/service/pnp/"
OBI = "https://www.oldbookillustrations.com/site/assets/high-res/"

# 사진: 이름 → (저장 파일, 내려받을 주소). 이미 web/assets/img 에 있으면 안 받음.
REMOTE = {
    "bf_nb_night": ("bf_nb_night.jpg", LOC + "fsa/8c04000/8c04300/8c04386v.jpg"),
    "bf_nb_outside": ("bf_nb_outside.jpg", LOC + "fsa/8c04000/8c04400/8c04407v.jpg"),
    "bf_nb_enter": ("bf_nb_enter.jpg", LOC + "fsa/8c04000/8c04300/8c04368v.jpg"),
    "bf_geico76": ("bf_geico76.jpg", ""),
    "bf_omaha": ("bf_omaha.jpg", ""),
    "bf_omaha_market": ("bf_omaha_market.jpg", ""),
    "bf_nyse61": ("bf_nyse61.jpg", ""),
    "bf_nyse63": ("bf_nyse63.jpg", ""),
    "bf_hine_kilburn": ("bf_hine_kilburn.jpg", ""),
    "bf_wb_a": ("bf_wb_a.jpg", "https://upload.wikimedia.org/wikipedia/commons/5/56/P071811PS-0254_%285951720542%29.jpg"),
    "bf_wb_b": ("bf_wb_b.jpg", "https://upload.wikimedia.org/wikipedia/commons/c/c4/President_Barack_Obama_and_Warren_Buffett_in_the_Oval_Office%2C_July_14%2C_2010.jpg"),
    "bf_adams1911": ("bf_adams1911.jpg", LOC + "nclc/02200/02273v.jpg"),
    "bf_dc1942": ("bf_dc1942.jpg", LOC + "fsa/8b14000/8b14400/8b14455v.jpg"),
    "bf_korea_night": ("bf_korea_night.jpg", "https://images-assets.nasa.gov/image/iss038e038300/iss038e038300~large.jpg"),
    "bf_wm_vat": ("bf_wm_vat.png", ""),           # 2026-11-14 '빛에 비춤' 워터마크: 이 편의 3D 통 렌더를 오려 만든 그림 (자체 제작)
}
DOCS = ["bf_doc_quiet", "bf_doc_core", "bf_doc_janitor", "bf_doc_tender", "bf_doc_stupid", "bf_doc_float", "bf_doc_paid", "bf_doc_1999",
        "bf_doc_noah", "bf_doc_nervous", "bf_doc_fees", "bf_doc_bogle", "bf_doc_trust", "bf_doc_eye", "bf_doc_math", "bf_doc_time",
        "bf_doc_1967", "bf_doc_oxygen", "bf_doc_bucket"]

# 2026-11-14 '다채롭게' 자료 65장 (eps/data/bf_media.json: 옛 판화 30 · 옛 신문 23 · 옛 증권·금융 문서 12, 모두 퍼블릭 도메인/CC0).
# 쓴 그림은 buffett() 가 설명란 [자료]에 이름·출처·권리를 자동으로 적음. 원본에서 자른 곳(edit)은 표에 적혀 있음 — 새 컨테이너에서 다시 받으면
# 자르기 전 원본이 오므로, 그때는 표의 edit 대로 다시 잘라 둘 것.
import json as _json
from pathlib import Path as _Path
MEDIA = _json.loads((_Path(__file__).with_name("data") / "bf_media.json").read_text(encoding="utf-8"))
REMOTE.update({k: (m["file"], m["url"]) for k, m in MEDIA.items()})

IMAGES = {k: f"assets/img/{f}" for k, (f, _u) in REMOTE.items()}
IMAGES.update({k: f"assets/img/{k}.jpg" for k in DOCS})
DOWNLOAD = {f: u for k, (f, u) in REMOTE.items() if u}

FILMS = {
    "HowTexti1948": "https://archive.org/download/HowTexti1948/HowTexti1948.mp4",
    "Californ1924": "https://archive.org/download/Californ1924/Californ1924.mp4",
    "flood55": "https://archive.org/download/1955-08-22_Northeast_Devastated_by_Floods/1955-08-22_Northeast_Devastated_by_Floods.mpeg",
    "lifeins48": "https://archive.org/download/LifeInsu1948/LifeInsu1948.mp4",
    "accident61": "https://archive.org/download/anatomy_of_an_accident/anatomy_of_an_accident.mp4",
}
FOOTAGE = {
    "bf_loom1": ("HowTexti1948", 13 * 60 + 36, 14, 1280),     # 직기 북(셔틀) 움직임 가까이
    "bf_loom2": ("HowTexti1948", 3 * 60 + 12, 17, 1280),      # 넓은 방적실, 줄지은 기계
    "bf_loom3": ("Californ1924", 5 * 60 + 20, 30, 1280),      # 직기가 늘어선 직조실 (1924, 흑백)
    "bf_train": ("lifeins48", 99.95, 4.9, 1280),               # 1940년대 유선형 열차가 다가와 지나감 (1:39.9~1:44.8, 그 뒤는 다른 장면)
    "bf_flood1": ("flood55", 6, 38, 1280),                     # 1955 홍수: 불어난 강물·떠내려가는 집 (0:00 제목 카드 뺌)
    "bf_flood2": ("flood55", 85, 48, 1280),                    # 부서진 집·차, 진흙 거리
    "bf_traffic": ("accident61", 15 * 60 + 45, 34, 1280),      # 1960년대 고속도로 차량 행렬
    "bf_wreck": ("accident61", 1297.6, 5.2, 1280),             # 부서진 차 앞부분만 (21:37.6~21:42.8 · 그 앞은 다친 사람·구경꾼이 나와서 뺌)
}
FILM_VF: dict = {}
CREDITS = [
    "Photo: Marion S. Trikosko, U.S. News & World Report Magazine Photograph Collection, Library of Congress (1976 가이코 사고 차량 견적 라인, 저작권 제한 없음)",
    "Official White House Photo by Pete Souza (2010.7.14 · 2011.7.18 집무실의 워런 버핏, 퍼블릭 도메인)",
    "Image: NASA, ISS Expedition 38 (iss038e038300, 2014.1.30 한반도의 밤, 퍼블릭 도메인)",
    "Photo: Jack Delano, Farm Security Administration / Office of War Information, Library of Congress (1941 뉴베드퍼드 방직 공장, 퍼블릭 도메인)",
    "Photo: Carol M. Highsmith, Library of Congress (오마하, 이용 제한 없음)",
    "Photo: Lewis W. Hine, National Child Labor Committee Collection, Library of Congress (1911 매사추세츠 애덤스의 버크셔 코튼 밀스, 이용 제한 없음)",
    "Photo: John Ferrell, FSA/OWI, Library of Congress (1942 워싱턴의 연방 공무원들, 이용 제한 없음)",
    "Photo: Thomas J. O'Halloran, U.S. News & World Report Magazine Photograph Collection, Library of Congress (뉴욕 증권거래소 1961·1963, 저작권 제한 없음)",
    "영상: Universal-International News 'Northeast Devastated by Floods' (1955.8.22, Universal Newsreels, 퍼블릭 도메인) · 'Anatomy of an Accident' (1960년대 초, Prelinger Archives, 퍼블릭 도메인)",
    "영상: 'How Textile Mills Are Modernizing' (1948) · 'Life Insurance Occupations' (1948), Prelinger Archives (퍼블릭 도메인)",
    "인용 문서는 버크셔 해서웨이 주주 서한·보도자료의 원문 문장을 짧게 옮겨 다시 조판함",
    "다시 짠 화면: 편지·서한 인용(원문 문장 다시 조판) · 기록 카드·장부(연차보고서 숫자 정리) · 시세판(1998.6~2000.3 버크셔 주가 흐름을 모양으로만) · 증서(모양은 상징) · 지도(해안선 Natural Earth, 퍼블릭 도메인) · 빛에 비춤 무늬(이 영상의 3D 통 그림)",
]
