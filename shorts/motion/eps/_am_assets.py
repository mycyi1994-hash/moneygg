"""AI 중산층 편 자료 표 (조사: scratchpad/aimid/assets 갈래 · Workflow wf_32c785ec-931). 임시판 — 영상 구간은 검수 결과로 바꿈.

IMAGES = {파일: 원본 주소} (이미 web/assets/img 에 옮겨 둔 그림은 다시 받지 않음) · FILMS = {영화: mp4} · FOOTAGE = {구간: (영화, 시작초, 길이, 가로)}.
권리: 1955 합동경제위 소위 보고서·1962 대통령 공문서집 = 미국 정부 간행물(govinfo, 퍼블릭 도메인) · Prelinger Archives(PD).
"""
from pathlib import Path

GOV = "https://www.govinfo.gov/content/pkg/"
IMAGES = {
    "am_jec1955_cover.jpg": GOV + "CPRT-84JPRT69847/pdf/CPRT-84JPRT69847.pdf",       # 1955-11-25 소위 보고서 표지 (pdftoppm)
    "am_jec1955_p7.jpg": GOV + "CPRT-84JPRT69847/pdf/CPRT-84JPRT69847.pdf",          # 같은 보고서 7쪽 (VII·VIII절)
    "am_ppp1962_p195.jpg": GOV + "PPP-1962-book1/pdf/PPP-1962-book1.pdf",             # 공문서집 1962 135쪽: 2월 14일 기자회견 [3.] 자동화 문답
}
_IMG = Path(__file__).resolve().parents[1] / "web" / "assets" / "img"
HAVE = {k.rsplit(".", 1)[0] for k in IMAGES if (_IMG / k).exists()}

FILMS = {
    "OfficeCo1952": "https://archive.org/download/OfficeCo1952/OfficeCo1952.mp4",
    "DynamicA1956": "https://archive.org/download/DynamicA1956/DynamicA1956.mp4",
}
_SOFT = "deflicker=size=5,hqdn3d=1.5:1.5:3:3,unsharp=3:3:0.5:3:3:0"
FILM_VF = {"OfficeCo1952": _SOFT, "DynamicA1956": _SOFT}
FOOTAGE = {   # 임시 (검수 전)
    "am_office1": ("OfficeCo1952", 60.0, 14.0, 1280),
    "am_factory1": ("DynamicA1956", 60.0, 18.0, 1280),
}
CREDITS: list = []
