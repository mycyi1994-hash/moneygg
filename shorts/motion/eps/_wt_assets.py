"""월튼 편 자료 표 (조사: scratchpad/walton/research.md 자료표). 퍼블릭 도메인 · 의회도서관 'No known restrictions' · 미국 정부 저작물만.
IMAGES = {파일: 주소} — 의회도서관 IIIF(가로 2400) 를 먼저, 서버가 525 를 내면 1024px 사본으로.
FILMS · FOOTAGE — Prelinger(퍼블릭 도메인). archive.org 내려받기 서버(*.archive.org)가 열려야 받음.
"""

_T = "https://tile.loc.gov/"


def _loc(path: str) -> list:
    """의회도서관 사진 'fsa/8b33000/8b33000/8b33031' → [IIIF 2400px, 1024px 사본]."""
    parts = path.split("/")
    return [_T + "image-services/iiif/service:pnp:" + ":".join(parts) + "v/full/2400,/0/default.jpg",
            _T + "storage-services/service/pnp/" + path + "v.jpg"]


IMAGES = {
    # 1장 — 1945 뉴포트 잡화점 · 계약 · 쫓겨남
    "wt_benfranklin_sign1980.jpg": _loc("mrg/01000/01091"),               # 'BEN FRANKLIN' 잡화점 간판 (네브래스카 수어드, 1980, 컬러 · 존 마골리스)
    "wt_mainstreet_night1939.jpg": _loc("fsa/8b18000/8b18300/8b18358"),   # 토요일 밤 소도시 중심가 인파 (아이오와 폴스, 1939 · 아서 로스스타인)
    "wt_pittsboro_store1939.jpg": _loc("fsa/8b33000/8b33800/8b33863"),    # '1센트~5달러' 잡화점 앞 사람들 (노스캐롤라이나, 1939)
    "wt_woolworth1941.jpg": _loc("fsa/8c33000/8c33800/8c33810"),          # 10센트 가격표 진열대에서 물건 고르는 손님 (워싱턴, 1941)
    "wt_closed_register1937.jpg": _loc("fsa/8b36000/8b36700/8b36791"),    # 문 닫은 가게의 금전등록기와 빈 선반 (미네소타, 1937 · 러셀 리)
    # 2장 — 셀프서비스 · 소도시 · 상장
    "wt_waltons_510_2020.jpg": _loc("highsm/64700/64768"),                # 벤턴빌 광장의 'Walton's 5-10' 옛 가게 건물 (2020 · 캐럴 하이스미스)
    "wt_rogers1938.jpg": _loc("fsa/8b33000/8b33000/8b33031"),             # 아칸소 로저스 소도시 거리 (1938 — 1962년 첫 월마트가 생긴 마을)
    "wt_truck1943.jpg": _loc("fsa/8d14000/8d14200/8d14280"),              # 장거리 화물 트럭 (볼티모어-뉴욕, 1943)
    "wt_sears_register1979.jpg": _loc("ppmsca/56500/56533"),              # 백화점 계산대 전자 금전등록기 (1979 · U.S. News & World Report)
}

FILMS = {
    "wt_shopping": "https://archive.org/download/Shopping1957/Shopping1957.mp4",          # Shopping Can Be Fun (1957, 셀프서비스 상점 홍보 영화)
    "wt_transport": "https://archive.org/download/Transpor1946/Transpor1946.mp4",         # Transportation: Bus, Truck, and Taxi (1946)
    "wt_wealth": "https://archive.org/download/Americas1955/Americas1955.mp4",            # America's Distribution of Wealth (1955, 소도시·상점·소비)
}

_RESTORE = "deflicker,hqdn3d=2:2:3:3,unsharp=5:5:0.5"
FILM_VF = {k: _RESTORE for k in FILMS}

FOOTAGE: dict = {}          # 구간 = 영화를 받은 뒤 1초 시트로 고름

CREDITS = [
    "미 의회도서관 사진 (No known restrictions on publication): FSA/OWI 컬렉션 (Arthur Rothstein, Russell Lee 외), "
    "John Margolies 로드사이드 아메리카, Carol M. Highsmith 아카이브, Gottscho-Schleisner 컬렉션, U.S. News & World Report 컬렉션",
    "옛 영상 (Internet Archive Prelinger, 퍼블릭 도메인): Shopping Can Be Fun (1957) · Transportation: Bus, Truck, and Taxi (1946) · America's Distribution of Wealth (1955)",
    "부시 대통령 연설문: Public Papers of the Presidents, 1992 Book I (govinfo.gov)",
]
