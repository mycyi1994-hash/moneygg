"""경제 뉴스 쇼츠 자동화 패키지.

명령어(자세한 건 README.md):
    python -m shorts news              # 오늘의 핫한 경제 뉴스 Top N
    python -m shorts brief <번호|주제>   # 고른 뉴스/주제로 '제작 브리핑' 생성
    python -m shorts media <슬러그>      # 이미지/차트 수집
    python -m shorts voice <슬러그>      # TTS 음성 + 자막(SRT) 생성
    python -m shorts package <슬러그>    # CapCut용 묶음(자막+이미지+안내) 생성
"""

__version__ = "0.1.0"
