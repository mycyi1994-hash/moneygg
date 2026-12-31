"""AI 중산층 편 자료 표 (조사·반박 검토: Workflow wf_32c785ec-931, 2026-12-21).

IMAGES = {파일: 원본 주소} (이미 web/assets/img 에 옮겨 둔 그림은 다시 받지 않음) · FILMS = {영화: mp4} · FOOTAGE = {구간: (영화, 시작초, 길이, 가로)}.
권리: 1955 합동경제위 소위 보고서·1962 대통령 공문서집 = 미국 정부 간행물(govinfo, 퍼블릭 도메인) ·
      옛 영화 = Prelinger Archives, archive.org 'Public Domain'(licenseurl creativecommons.org/licenses/publicdomain/).
뺀 것: OfficeCo1952 (첫 화면에 'Copyright MCMLII Encyclopaedia Britannica Films') · DynamicA1956 (검토 안 됨).
구간은 1초 시트로 글자 카드·보관소 표지·검은 화면·어두워지는 끝이 없는 것을 확인함 (끝점 = 컷 바뀜·디졸브 바로 앞).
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

_AO = "https://dn{}.us.archive.org/0/items/{}/{}.mp4"                  # archive.org/download 가 막힌 저장 서버로 넘어가서 직통 주소
_SRV = {"HumanBri1949": "800301", "OnGuard1956": "800307", "Speeding1950": "600307", "Miracleo1956_2": "600307",
        "GreaterG1953": "600300", "DetroitC1965": "801204", "MenandJo1944": "800307", "Learning1959": "600307"}
FILMS = {f: _AO.format(s, f, f) for f, s in _SRV.items()}
_SOFT = "deflicker=size=5,hqdn3d=1:1:2:2,unsharp=3:3:0.4:3:3:0"        # 640px 원본 → 약하게
FILM_VF = {f: _SOFT for f in FILMS}
FOOTAGE = {
    "am_drafting_1949": ("HumanBri1949", 592.0, 14.0, 1280),           # 큰 제도실, 책상 수십 줄 (Ford 후원)
    "am_punch_1956": ("OnGuard1956", 159.0, 14.0, 1280),              # 천공카드 기계 (시총 편과 다른 구간)
    "am_operators_1950": ("Speeding1950", 88.0, 12.0, 1280),          # 전화교환원 줄 (AT&T 후원)
    "am_can_1956": ("Miracleo1956_2", 218.0, 10.0, 1280),             # 자동 캔 제조기 + 노동자 1명 (10초 디졸브 앞에서 끊음)
    "am_spin_1953": ("GreaterG1953", 426.0, 10.0, 1280),              # 방적 자동 기계 · 방추 줄
    "am_mill_1953": ("GreaterG1953", 222.0, 8.0, 1280),               # 교대 시간 공장 노동자 무리
    "am_detroit_1965": ("DetroitC1965", 660.0, 8.0, 1280),            # 디트로이트 도심 출퇴근 인파
    "am_jobcenter_1944": ("MenandJo1944", 236.0, 8.0, 1280),          # 고용사무소 대기실 · 구직자 얼굴
    "am_trade_1959": ("Learning1959", 289.0, 13.0, 1280),             # 직업훈련 강사와 청년 훈련생
}
CREDITS = [
    "옛 영화: Prelinger Archives (archive.org, Public Domain) — 항목 HumanBri1949, OnGuard1956, Speeding1950, Miracleo1956_2, "
    "GreaterG1953, DetroitC1965, MenandJo1944, Learning1959",
    "문서: 미국 의회 합동경제위원회 소위원회 보고서(1955, govinfo CPRT-84JPRT69847) · "
    "Public Papers of the Presidents of the United States: John F. Kennedy, 1962 (govinfo PPP-1962-book1)",
]
