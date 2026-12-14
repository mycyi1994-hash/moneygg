"""대본 v2.2 화면 h5 새 자료 (퍼블릭 도메인 · 미국 정부 저작물 · CC0 · CC BY 만. CC BY-SA·AP·게티·로이터·유튜브 퍼온 것 금지).
LOCAL = {"이름": "web/assets/img 안 파일 이름"} · CREDITS = ["설명란 '자료' 줄"] · FOOTAGE = {화면 이름: (잘라 둔 파일, 시작 초, 길이 초, 가로 화소)}

만든 법 (2026-11-11, 다시 만들 때)
- web/assets/film/_oa_nasa_msf.mp4 = NASA 이미지·영상 라이브러리(images.nasa.gov) 'Ames Research Center Unveils New Modular Supercomputing Facility'
  (nasa_id ARC-20190821-AAV3214-ModularSupercomputer-BRollResource-NASAWeb, NASA Ames Research Center 2019-08-21, B-roll)
  ~large.mp4 (1280×720, 244초) 그대로. 주소: https://images-assets.nasa.gov/video/ARC-20190821-AAV3214-ModularSupercomputer-BRollResource-NASAWeb/
  ARC-20190821-AAV3214-ModularSupercomputer-BRollResource-NASAWeb~large.mp4 — NASA 저작물(미국 연방 정부, 퍼블릭 도메인).
  장면 경계(ffmpeg scene 0.25): 30.1 · 42.2 · 60.0 · 67.6 · 74.6 · 87.9 · 104.3 · 111.4 · 122.4 · 136.2 · … · 177.2 · 185.8 · 194.1 · 204.5
"""
LOCAL = {}
CREDITS = [
    "영상: NASA Ames Research Center — Modular Supercomputing Facility B-roll (2019.8.21, images.nasa.gov), 미국 연방 정부 저작물",
]
CUTS = {"oa_nasa_msf": 244}
FOOTAGE = {
    "msf_ext": ("oa_nasa_msf", 30.2, 11.8, 1280),       # 바깥: 주차장 너머 컨테이너 모듈(데이터센터 한 칸)
    "msf_racks": ("oa_nasa_msf", 74.7, 13.1, 1280),     # 안: 줄지어 선 서버 선반, 파란 선
    "msf_cables": ("oa_nasa_msf", 111.5, 10.8, 1280),   # 선반 뒤 굵은 선 다발 가까이
    "msf_boards": ("oa_nasa_msf", 185.9, 18.4, 1280),   # 기판 위 칩과 냉각관 가까이 (두 장면)
}
