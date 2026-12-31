# 03x_nasa — NASA 움직이는 자료 (hp, 2026-12-23)

## 결론
- 쓸 수 있는 것은 **Black Marble 한반도 확대 4.6초 하나**.
- **우주정거장 야경 타임랩스 중 한반도·서울이 지나가는 영상은 못 찾음** (images-api.nasa.gov 검색 범위 안).
- **랜드샛 서울 변화 영상은 못 찾음** (랜드샛 도시 타임랩스 검색 결과는 라스베이거스·피닉스 등 미국).
- 영상 합계가 4.6초뿐이라 옛 영상 분량 목표에는 거의 보탬이 안 됨.

## N01 — 밤의 한반도 (Black Marble)
| 항목 | 내용 |
| --- | --- |
| 파일 (바로 쓰는 것) | `shorts/motion/web/assets/film/_hp_nasa_bm_korea.mp4` — 1920x1080, 4.6초, 무음 |
| 파일 (원본) | `shorts/motion/web/assets/film/_hp_nasa_blackmarble.mp4` — 1920x1080, 83.2초, 29.97fps |
| 쓸 구간 (원본 기준) | **32.40 ~ 37.00초** (32.37초에 이 장면으로 컷, 37.07초에 이집트로 컷) |
| 자른 방법 | `crop=1670:940:0:140` 뒤 1920x1080 확대. 원본 32.7~35.0초의 좌상단 글 "boats on the water..." 와 우상단 NASA 로고를 잘라 냄 |
| 본 그대로 | 검은 바다 위 불빛 지도가 한반도 쪽으로 천천히 다가감. 남한에서 **수도권이 가장 크고 하얀 덩어리**, 나머지 도시는 작은 점과 줄, 제주도 윤곽. 왼쪽 중국 해안, 오른쪽·아래 일본. 북한은 거의 캄캄함(위쪽 일부만 화면에 남음) |
| 확인 | 원본 전체 1초 시트, 컷 경계와 글 구간은 프레임 단위, 자른 파일은 0.5초 시트. 자른 파일에 글·로고·시간코드 없음 |
| 성격 | **위성 자료로 만든 지도 애니메이션**(실제 비행 촬영이 아님). "우주에서 찍은 영상"이라고 말하지 말 것 |
| 기준 시점 | 2017-04-12 공개 영상. 지도는 2012년 이후 처음 새로 낸 것. 2016년 자료 합성으로 알고 있으나 이 영상 설명에는 연도가 없어 확인 필요. **지금(2026)의 모습이라고 말하지 말 것** |
| 제작 | NASA Goddard Space Flight Center. 파일 메타의 SecondaryCreator: "Kathryn Mersmann, Joshua Stevens, Mike Carlowicz, Kate Ramsayer, Miguel Roman" (Photographer 칸은 비어 있음). 영상 속 글: VIIRS / NASA-NOAA Suomi NPP 위성 |
| 주소 | https://images.nasa.gov/details/GSFC_20170412_Lights_m12573_EarthAtNight · 파일 https://images-assets.nasa.gov/video/GSFC_20170412_Lights_m12573_EarthAtNight/GSFC_20170412_Lights_m12573_EarthAtNight~orig.mp4 |
| 권리 | 미국 정부 저작물 (NASA) |
| 설명란 줄 | 밤의 한반도 지도: NASA Goddard Space Flight Center, "Earth at Night" (Black Marble, Suomi NPP VIIRS), 2017 |

### 라이선스 원문
- NASA 「Images and Media Usage Guidelines」 https://www.nasa.gov/nasa-brand-center/images-and-media/
  - "NASA images, audio, video, and media files used in 3-D models, such as texture maps and polygon data, generally are not subject to copyright in the United States."
  - **주의: 이 문장은 웹 검색 결과에 실린 발췌를 옮긴 것.** 페이지 자체는 www.nasa.gov 가 이 세션에서 막혀 직접 못 읽음 → 권리 검수원이 한 번 열어 볼 것.
  - 같은 검색 결과 요지: NASA 휘장·로고는 퍼블릭 도메인이 아님(자른 파일에는 로고 없음), 출처로 NASA 를 밝힐 것.
- 영상 자체의 파일 메타(`metadata.json`)에는 저작권·제3자 표시 칸이 없음.
- 원본 소리(음악)는 권리를 확인하지 않았으므로 쓰지 않음.

### 이 편에서 쓸 자리
- 1순위: 첫 장면 또는 "인구 감소는 전국에 고르게 오지 않는다" 대목. 불빛이 수도권에 몰린 것이 말 없이 보임.
- 4.6초라 A53(2013 ISS 남한 야경)과 이어 붙이는 것이 좋음: 지도 확대 → 실제 사진.
- 불빛은 사람 수·집값의 자료가 아님. 화면 위에 인구 비율을 얹을 때 근거는 A31(F25) 처럼 통계로.
- 더 길게 필요하면 4.6초를 0.7배속(약 6.6초)까지. 그보다 느리면 끊겨 보일 수 있음(시험 안 함).

### 덤 (원본의 다른 구간, 필요할 때만)
- 12.6 ~ 16.4초: 밤의 지구가 도는 장면(아시아·호주 → 아프리카 쪽). 글 없음, 우상단 NASA 로고 있음(가리거나 잘라야 함). 한국은 아주 작아 알아보기 어려움.

## 받아서 봤지만 안 쓰는 것
| 영상 | 본 것 |
| --- | --- |
| Earth Views from the ISS (NHQ_2019_0626, 44분) | 8초 시트의 0~2632초(끝 8초쯤은 못 봄): 낮·해 질 녘 지구. 한국 야경 없음, 좌상단 워터마크 |
| 4K Earth Views Extended Cut (jsc2021m000138, 52분) | 8초 시트 전체: 낮 풍경. 야경 구간 없음 |
| Earth Views from the International Space Station (HDEV, 200초) | 2초 시트 0~158초만 봄: 낮 지구·도킹 우주선. 야경 없음 |
| This Week @NASA 2023-04-28 (2분) | 8~11초, 66~87초에 야경·오로라 타임랩스가 있으나 장소 표시가 없고 한국으로 확인되지 않음. 정치인 장면도 섞임. 한국처럼 보이게 쓰면 안 됨 |

## 참고 (정지 사진, 받지 않음)
- iss042e052977 · 052986 · 052993 (2014-12-21, 제목 "china korea japan at night"): 연속 촬영으로 보이는 3장. 열어 보지 않음. 움직임이 꼭 더 필요하면 확인할 후보.

## 막힌 곳
- www.nasa.gov (라이선스 페이지), science.nasa.gov, assets.science.nasa.gov, earthobservatory.nasa.gov, eoimages.gsfc.nasa.gov, plus.nasa.gov: 이 세션 네트워크 설정에서 거절. svs.gsfc.nasa.gov, eol.jsc.nasa.gov 는 응답 없음. 우회하지 않음.
- 우주비행사 야경 타임랩스 원본은 eol.jsc.nasa.gov 쪽에 있을 가능성이 있음(확인 못 함). 필요하면 사용자가 이 세션의 네트워크 허용 목록에 eol.jsc.nasa.gov 를 더해야 함.
