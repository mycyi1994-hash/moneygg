"""엔비디아 편 화면 담당 c 의 자료 (형식은 _nv_assets.py 머리말). 5장 고양이와 그래픽카드 두 장 · 6장 코인과 바닥.

새로 받은 것 (2026-11-11, 모두 미국 정부 저작물 또는 'No known restrictions on publication')
- nvc_artemis1_launch.jpg = NASA images 'DSC07876' Artemis I Launch (2022-11-16, NASA/Brandon Hancock), images-assets.nasa.gov ~large (1920×1069)
  — 미국 정부 저작물(퍼블릭 도메인). k88 앤드루 응 '우주 로켓' 비유에 그림으로 씀 (DGX-1 발표와 같은 때의 로켓이 아님을 출처 글에 밝힘).
- nvc_sf_hyde.jpg = 미국 의회도서관 LCCN 2011633069 'Cable car nears the top of Hyde Street, San Francisco, California'
  (Carol M. Highsmith, 1980~2006년 사이) — 'No known restrictions on publication'. IIIF 1920px (tile.loc.gov service:pnp:highsm:14800:14875).
다시 쓰는 것 (오픈AI 편 자료, 그대로 같은 파일)
- nvc_gtx580 = oa_p_gtx580.jpg (Commons GF110 GeForce GTX 580, Fritzchens Fritz, CC0) — 오픈AI 편 _oa_vis_b.py 가 따로 등록하던 것을 이 편에서도 쓰려고 이름만 붙임
- h2_die (GF110 다이, CC0) · sutskever (Steve Jurvetson, CC BY 2.0) · lecun (© European Union 2026 — Nicolas Kovarik, CC BY 4.0) ·
  brockman (Village Global, CC BY 2.0) · g2_jensen_2023 (總統府, CC BY 2.0) 는 _oa_assets.IMAGES 에 이미 있음
주가 선은 나스닥 공식 일별 종가(분할 반영, scratchpad/nvidia/dl/nvda_daily_nasdaq.csv)를 _nv_vis_c.py 에 숫자로 옮겨 그림.
"""
LOCAL: dict = {
    "nvc_gtx580": "oa_p_gtx580.jpg",
}
REMOTE: dict = {   # web/assets 는 git 에 안 올라가므로, 없으면 렌더 때 같은 주소에서 다시 받음 (이미 받은 파일은 그대로 씀)
    "nvc_artemis": ("nvc_artemis1_launch.jpg", "https://images-assets.nasa.gov/image/DSC07876/DSC07876~large.jpg"),
    "nvc_sf_hyde": ("nvc_sf_hyde.jpg", "https://tile.loc.gov/image-services/iiif/service:pnp:highsm:14800:14875/full/1920,/0/default.jpg"),
}
FILMS: dict = {}
FOOTAGE: dict = {}
FILM_VF: dict = {}
CREDITS: list = [
    "Photo: Fritzchens Fritz — GeForce GTX 580 카드 · GF110 칩 다이 (CC0)",
    "Photo: Steve Jurvetson — 일리야 수츠케버 (2014, CC BY 2.0) · Village Global (Flickr) — 그렉 브록먼 (2019, CC BY 2.0)",
    "Photo: © European Union, 2026 — Nicolas Kovarik, 얀 르쿤 (CC BY 4.0)",
    "Photo: NASA/Brandon Hancock — Artemis I 발사 (2022.11.16, 퍼블릭 도메인)",
    "Photo: Carol M. Highsmith, Library of Congress — 샌프란시스코 하이드 스트리트 (퍼블릭 도메인)",
    "논문: Krizhevsky · Sutskever · Hinton, 'ImageNet Classification with Deep Convolutional Neural Networks' (NIPS 2012) 첫 쪽 문장을 다시 조판",
    "주가: 나스닥 공식 일별 종가(분할 반영) · 문서: SEC 보도자료 2022-79 · FTC 보도자료(2021.12.2) · 엔비디아 8-K 보도자료(2018.11.15 · 2019.3.11)를 다시 조판",
]
