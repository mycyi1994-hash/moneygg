"""앤트로픽 편 화면 담당 a 자료 (콜드 오픈 · 1장 · 2장, 2026-11-11). 형식은 _an_assets.py 머리말.

다시 조판한 인용 문서 (web/assets/img/ana_doc_*.jpg) — 앤트로픽 누리집의 그림·사진은 쓰지 않고, 원문 문장만 짧게 옮겨
  미색 종이에 새로 조판해 인화 문서처럼 씀 (만든 도구: scratchpad/an_a/tools/docshot.py · docs/spec.json, 형광펜 자리 = docs/spec.out.json).
  ana_doc_sc      클로드 오퍼스 4 시스템 카드 4.1.1.2 (2025.5) — 'performs blackmail in 84% of rollouts' · 'only options were blackmail or accepting its replacement'
  ana_doc_road    앤트로픽 로드쇼 발표 (2026.11.10) — 825,000,000 shares · $70.00~$78.00 · symbol “ANT.”
  ana_doc_cloud   마이크로소프트·엔비디아·앤트로픽 발표 (2025.11.18) — 'the only frontier model available on all three'
  ana_doc_kaplan  arXiv 2001.08361 제목 · 저자 10명 (마지막 Dario Amodei) · 초록 첫 문장
  ana_doc_lex1/2  렉스 프리드먼 팟캐스트 #452 공식 녹취 (2024.11.11) — 'False.' · 'That’s not true.' · 'helps with recruiting' · 'make your vision happen'
  ana_doc_core    앤트로픽 'Core Views on AI Safety' (2023.3.8) — 'prioritize using it for safety research rather than public deployments'
  ana_doc_serb    앤트로픽 시리즈 B 발표 (2022.4.29) — 'around 40 people … plant-filled office'
  ana_doc_pace    다리오 아모데이 'We Must Pace the Frontier' (2026.9.12) — 'build carefully and succeed commercially … safety something on which AI companies compete'
청문회 기록 (미국 정부 저작물 = 퍼블릭 도메인, GPO 원문 글자 그대로 고정폭 조판):
  ana_doc_hrg_bio   S. Hrg. 118-108 아모데이 모두 발언 — '2 to 3 years' · 'fill in all the missing pieces'
  ana_doc_hrg_race  같은 발언 — 'a race to the top on safety'
청문회 영상 (2023.7.25 상원 법사위, 미국 정부 저작물): 오픈AI 편에서 잘라 둔 mp4 에서 새 구간만 정함
  ana_amodei_b = 아모데이 모두 발언 뒷부분 (원고를 읽는 모습) · ana_bengio = 벤지오 발언 · ana_russell = 러셀 발언
"""

LOCAL = {k: f"{k}.jpg" for k in [
    "ana_doc_sc", "ana_doc_road", "ana_doc_cloud", "ana_doc_kaplan", "ana_doc_lex1", "ana_doc_lex2",
    "ana_doc_core", "ana_doc_serb", "ana_doc_pace", "ana_doc_hrg_bio", "ana_doc_hrg_race",
]}
REMOTE: dict = {}
FILMS: dict = {}
FOOTAGE = {
    "ana_amodei_b": ("oa_sen23b_2550", 62, 20, 1280),     # 2023.7.25 아모데이 모두 발언 (2612초~)
    "ana_bengio": ("oa_sen23b_2850", 28, 16, 1280),       # 같은 청문회 · 요슈아 벤지오
    "ana_russell": ("oa_sen23b_3150", 58, 16, 1280),      # 같은 청문회 · 스튜어트 러셀
}
FILM_VF: dict = {}
CREDITS = [
    "Photo: Simon Walker / No 10 Downing Street, CC BY 2.0 (2023.5.24 영국 총리 관저)",
    "인용 문서는 원문 문장을 짧게 옮겨 다시 조판함: 클로드 오퍼스 4 시스템 카드(2025.5) · 앤트로픽 발표문 · arXiv 2001.08361 · 렉스 프리드먼 팟캐스트 #452 녹취 · 다리오 아모데이의 글",
    "청문회 기록: S. Hrg. 118-108 (U.S. Government Publishing Office, 미국 정부 저작물)",
]
