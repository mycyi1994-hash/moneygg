# 4편 월튼 — 사실표·자료표 (2026-12-14)

## 조사 한계
- 이번 세션은 웹 검색만 됐다. govinfo·presidency.ucsb.edu·sec.gov·law.go.kr·신문사 원문은 네트워크에서 막혀 직접 열지 못했다.
- 그래서 '인용'은 대부분 검색 결과에 실린 문구다.
- 신뢰도 '중간' 이하의 인용은 원문 대조 전까지 대본에서 **말로 풀어 쓰고, 따옴표 인용으로 쓰지 않는다**.

**숫자 계산**: `scratchpad/walton/numbers.py` (assert)

## 사실표

| ID | 사실 | 근거 문구 (발췌) | 출처 | 신뢰도 | 대본에 쓰는 법 |
| --- | --- | --- | --- | --- | --- |
| F01 | 월튼 가문 세계 부자 가문 1위, 5,134억 달러 | 블룸버그 2025 (2025-12-09 순자산 기준) | https://www.bloomberg.com/features/2025-richest-families/ · https://qz.com/worlds-richest-families-2025-bloomberg | 높음 | 기준일을 설명란에 적음. 2026판이 이달 중 나오면 바꿈 |
| F02 | 샘 월튼 1918-03-29 생, 1945년 뉴포트 벤 프랭클린 가맹점 인수(27세, 제대 직후) | "1945: Sam Walton Buys His First Store" | https://walmartmuseum.auth.cap-hosting.com/blog/1945__sam_walton_buys_his_first_store · https://encyclopediaofarkansas.net/entries/samuel-moore-walton-1792/ | 높음(연도) · 중간(9월 1일) | "1945년" (날짜 빼기) |
| F03 | 인수 자금: 장인에게 빌린 돈 + 저축 (2만/5천 vs 2만 5천, 출처 엇갈림) | — | https://en.wikipedia.org/wiki/Sam_Walton | 중간 | "장인에게 돈을 빌려" (숫자 안 씀) |
| F04 | 매출: 인수 전 7만 2천 → 첫해 10만 5천 → 5년째 25만 달러. 6개 주 벤 프랭클린 가맹점 가운데 매출·이익 1위 | "the number-one Ben Franklin store … not only in Arkansas, but in the whole six-state region" | 박물관 블로그(F02) · Made in America (검색 인용) | 높음 | "6개 주 가맹점 가운데 1등", 7만 2천 → 25만 달러 |
| F05 | 임대료 매출의 5%, 계약 갱신 조항 없음 | "contained no renewal clause" | https://www.library.hbs.edu/working-knowledge/sam-walton-great-from-the-start | 높음 | 그대로 |
| F06 | 회고록: "the low point of my business life", "I felt sick to my stomach" | Fortune 1992-06-29 발췌 | https://money.cnn.com/magazines/fortune/fortune_archive/1992/06/29/76578/index.htm | 중간 | 생각 구름(고인) 또는 말로 "사업 인생 최악의 순간이었다고 썼습니다" |
| F07 | 집주인(동네 백화점 주인 P.K. 홈스)이 갱신 거절, 가게는 아들에게. 재고·집기는 집주인이 약 5만 달러에 삼. 월튼은 "공정한 값"이라고 씀 | "a fair price" | 위키백과·HBS (F05) | 중간~높음 | "물건값 5만 달러는 받았지만 자리를 잃었다" |
| F08 | 1950년 벤턴빌 Walton's 5&10, 미국에서 세 번째 셀프서비스 잡화점 | "only the third self-service variety store in the country" | https://one.walmart.com/content/walmartmuseum/en_us/timeline/decades/1950/artifact/2343 | 높음 | 그대로 |
| F09 | 1962-07-02 로저스 첫 Wal-Mart Discount City (44세) | — | https://corporate.walmart.com/about/history | 높음 | 그대로 |
| F10 | 작은 마을 전략: "little one-horse towns which everybody else was ignoring", 매장은 물류센터에서 "within a day's drive" | Made in America (2차 인용) | https://fs.blog/the-ink-spot-strategy/ · https://www.minneapolisfed.org/article/2006/thomas-j-holmes-on-walmarts-location-strategy | 중간 | 말로 풀어 씀. "인구 5천~2만 5천"은 쓰지 않음 |
| F11 | 1970-10-01 상장, 30만 주, 주당 16.50달러. 100주 → 2024-02 분할 뒤 614,400주 | "offered 300,000 shares … at a price of $16.50 per share" | https://stock.walmart.com/stock-data/stock-split-history | 높음 | numbers.py |
| F12 | 1953년 Walton Enterprises: 자녀 넷 각 20%, 부부 합쳐 20%. 맏아들 롭은 1944-10 생(8~9세). "The best way to reduce paying estate taxes is to give your assets away before they appreciate." | Made in America (Dallas News 인용) | https://www.dallasnews.com/business/retail/2013/09/14/how-wal-marts-waltons-keep-the-tax-man-at-bay/ | 높음(지분) · 중간(문구) | "아홉 살도 안 된", 원문 카드 1장(대조 후) |
| F13 | "The transfer of ownership was made so long ago that we didn't have to pay substantial gift or inheritance taxes on it." | Made in America (2차 인용) | 위 Dallas News | 중간 | 말로: "큰 증여세나 상속세를 낼 필요가 없었다고 본인이 썼습니다" |
| F14 | 1987년 미국 최대 민간 위성 통신망, 2,400만 달러 | "largest private satellite communication system in the United States" | https://corporate.walmart.com/about/history · Supermarket News 2000 | 높음(망) · 중간(비용) | 비용은 "보도에 따르면" |
| F15 | 1985 포브스 미국 최고 부자. 1979년식 포드 F-150 픽업을 몰았고 지금 월마트 박물관에 있음 | — | https://time.com/archive/6734187/discounting-dynamo-sam-walton | 높음 | 그대로 |
| F16 | 1992-03-17 벤턴빌, 부시 대통령이 대통령 자유 훈장 수여. "His success is our success, America's success." | Public Papers 1992 Book I | https://www.govinfo.gov/content/pkg/PPP-1992-book1/html/PPP-1992-book1-doc-pg464.htm | 높음 (2026-12-14 govinfo 원문 대조 완료: "The story of Sam Walton is an illustration of the American dream. His success is our success, America's success." · 같은 연설에 "that old red pickup truck") | 말풍선·내레이션. 실제 녹음은 아직 못 찾음 |
| F17 | 1992-04-05 사망(74세). 부시 애도 성명 4-06 | — | https://www.upi.com/Archives/1992/04/05/Billionaire-retailer-Sam-Moore-Walton-dies/9579702450000/ | 높음 | "3주 뒤" (3/17 → 4/5 = 19일) |
| F18 | 벤턴빌 인구 1990년 11,257명 | — | https://encyclopediaofarkansas.net/entries/bentonville-828/ | 중간 | "1만 1천 명 남짓" |
| F20 | 1998년 7월 한국마크로 과반 지분 인수, 매장 4곳 + 미개발 부지 6곳, 약 1억 7,900만 달러 | 월마트 10-Q 1998-12: "acquired a majority interest in four units as well as six undeveloped sites for approximately $179 million" | https://stock.walmart.com/sec-filings/all-sec-filings/content/0000104169-98-000009/10-Q.txt · https://www.seoul.co.kr/news/1998/07/13/19980713009003 | 높음 | 그대로 |
| F21 | 1998년 7월 평균 환율 1,295.76원 (1997년 7월 893.09원) | 미 연준 G.5 | https://federalreserve.gov/releases/g5/19980803/g5.htm | 높음 | "1년 전보다 원화 값이 3분의 1 넘게 떨어진 때" (계산) |
| F22 | 2000년 매장 6곳 | "98년 마크로 4개점 인수 이후 2년 동안 … 2개 점포만을 추가" | https://www.khan.co.kr/article/200011201859341 | 높음 | 그대로 |
| F23 | 2005년 매출 7,287억 원, 적자 99억 원 | 경향 2006-05-22 | https://www.khan.co.kr/article/200605221744291 | 중상 | "보도에 따르면", "적자"(영업·순 구분 안 함) |
| F24 | 실패 원인: 월마트 선반이 경쟁사보다 높아 손님이 사다리를 쓰거나 손을 뻗어야 했다. 대용량 포장. 공산품 중심, 토종 업체는 식품에 집중 | NYT 2006-08-02 (Grist 인용) · Regent GBR 2008 | https://grist.org/article/wal-mart-and-culture/ · https://regent.edu/journal/regent-global-business-review/why-walmart-did-not-succeed-in-south-korea | 중간~높음 | "미국 신문 보도에 따르면". 시식·생선 손질 비교는 근거 없음, 쓰지 않음 |
| F25 | 서울 주부(46세, 영문 표기 Lee Jin Sook): "Why would you buy a box of shampoo bottles?" | NYT 2006 (Grist 인용) | https://grist.org/article/wal-mart-and-culture/ | 중간 | 기록이 남은 보통 사람 ②. 한글 이름이 불확실하므로 "46살 주부"로만 부름 |
| F26 | 이마트는 신선식품에 집중 | Middlesex 사례연구 2012 · 파이낸셜뉴스 2006-06-13 | https://www.fnnews.com/news/200606131513363431 | 중간 | "신선식품을 앞세운" |
| F27 | 2006-05-22 서울 조선호텔, 구학서 신세계 사장 기자회견. 월마트코리아 지분 100%, 16개점, 8,250억 원(약 8억 8,200만 달러). 직원 고용 100% 승계 | "구학서 사장은 조선호텔에서 주식인수 계약식을 연 뒤 기자회견" | https://pressian.com/pages/articles/32769 · https://www.khan.co.kr/article/200605221744291 | 높음 | 정점 장면 |
| F28 | 월마트 측: "지금까지 투자금이 8,120억 원이라 매각 차익이 거의 없다" | 경향 (익명 '월마트 관계자') | 위 경향 | 중상 | "8년 동안 넣은 돈을 겨우 돌려받은 수준" |
| F29 | 2006-07-28 독일 85개 매장을 메트로에 매각, 세전 손실 약 10억 달러 | 월마트 8-K | https://www.sec.gov/Archives/edgar/data/0000104169/000116923206003240/d68850_ex99-1.htm | 높음 | "약 10억 달러 손실" |
| F30 | 까르푸도 2006년 4월 한국 철수(이랜드, 1조 7,500억 원) | 경향 2006-04-28 | https://www.khan.co.kr/article/200604281808081 | 중상 | 한 줄 다리 |
| F31 | 트럭 기사 밥 클라크(1972년 입사): 샘이 기사들에게 20년 다니면 이익 공유로 10만 달러가 쌓일 거라 했고, 1990년대 초 잔액 70만 7,000달러 | Made in America (2차 인용) · 박물관 사진 설명 | https://walmartethics.com/content/walmartmuseum/en_us/timeline/decades/1970/artifact/2576 | 중간 | 기록이 남은 보통 사람 ①. 숫자는 '자서전에 따르면' |
| F32 | 샘 본인의 후회: 1970년 상장 때 이익 공유를 관리자에게만 줬다(직원 전체는 1971년부터) | Made in America (2차 인용) | — | 중간 | 반론 처리 |
| F40 | 2026-12-11 원/달러 주간 종가 1,327.7원 | 보도 | https://www.snmnews.com/news/articleView.html?idxno=578647 | 중상 | numbers.py 기준 |
| F41 | 2026-12-11 WMT 종가 124.17달러 | stockanalysis 등 | https://stockanalysis.com/stocks/wmt/history/ | 중상 | numbers.py 기준 |
| F45 | 2026 위임장 설명서(기준일 2026-04-10): Walton Enterprises 3,002,673,393주 + 가문 신탁 513,524,456주 = 3,516,197,849주, 44.11% | DEF 14A 2026-04-23 | https://www.sec.gov/Archives/edgar/data/0000104169/000119312526173673/wmt-20260423.htm | 높음 | "약 35억 주, 월마트의 44%" |
| F46 | 2022-06 덴버 브롱코스 인수 계약, 46억 5천만 달러(보도), 2022-08-09 NFL 승인 | — | https://www.nfl.com/news/broncos-walton-penner-family-enter-into-purchase-sale-agreement-to-acquire-team | 높음 | "보도에 따르면" |
| F50 | 상가건물 임대차보호법 제10조 ②: 최초 기간 포함 전체 10년을 넘지 않는 범위에서 갱신 요구(2018-10-16 개정). 제2조 ③에 따라 환산보증금 한도를 넘어도 적용 | 조문 | https://www.easylaw.go.kr/CSA/template/hwp/csm/627/3-4-3-10/parsed/content.view.html | 높음 | 그대로. 거절 사유(3기 연체 등) 한 줄 |
| F51 | 상속세 최고세율 50%(30억 원 초과), 2026-12 현재 유지. 2024-12-10 40% 인하안 부결 | — | https://mobile.newsis.com/view/NISX20241210_0002991385 · https://www.fnnews.com/news/202612022152475975 | 높음 | 그대로 |
| F52 | 증여재산공제: 직계존속에게 받으면 10년 합산 5,000만 원(미성년 2,000만 원) | 상증법 제53조 | https://korea.legal/wiki/상속세-및-증여세법-제53조 | 높음 | "부모에게 받는 돈은 10년에 5,000만 원까지" |
| F53 | 증여재산 가액 = 증여일 현재 시가 | 상증법 제60조 ① | — | 높음 | 그대로 |

## 자료표 (화면용 — 아직 받지 않음, 화면 단계에서 확보)
| 자료 | 권리 | 비고 |
| --- | --- | --- |
| 1940~60년대 미국 소도시·잡화점 사진 | 의회도서관 FSA/OWI (No known restrictions) | tile.loc.gov 로 받기 |
| 1950~60년대 상점 옛 영상 | Prelinger(퍼블릭 도메인) | 지금 네트워크에서 archive.org 막힘 → 허용 필요 |
| 1992 훈장식 사진·영상 | 백악관 사진은 미국 정부 저작물. 영상은 부시 도서관 확인 필요 | 월마트 박물관 영상은 회사 권리 → 쓰지 않음 |
| 부시 연설 녹음 | 정부 기록 | 원문·음성 확보 필요 |
| 월마트 매장·샘 월튼 사진 | 대부분 회사·통신사 → 쓰지 않음 | 캐릭터·판화 초상으로 |
| 한국 매장 | 한국 신문 사진 쓰지 않음 | 그림 세트 |
| 공시 지면(10-Q 1998, 8-K 2006, DEF 14A 2026) | 미국 정부 제출 문서 | 지면 캡처 |

## 2026-12-14 사실 감사(워크플로) 뒤 보탠 행
| F28b | 월마트가 밝힌 철수 이유: "향후 5년 내에 상위 2~3위 입지를 구축하는 것이 어려울 것으로 판단" (영문 "difficult for us to reach the scale we desired") | 한국 할인점 연구 논문 인용 | https://koreascience.kr/article/JAKO202112354514526.pdf | 중상 | c3_even 그대로 |
| F31b | 밥 클라크 일화: 안전 회의에서 기사 20명에게 "20년 남으면 이익 공유로 각 10만 달러" — 밥 클라크가 전한 기억(자서전 수록) | Made in America (월마트 박물관 인용) | F31 과 같음 | 중간 | "자서전에 실린 그의 기억으로는" 으로 말함, 말풍선 쓰지 않음 |
| F14b | 매장 계산대가 위성망에 연결돼 판매 기록이 본사·물류센터로 바로 감 | 월마트 기업사 | https://corporate.walmart.com/about/history | 중상 | c2_sat |
| F32b | "1970년 상장 때 이익 공유를 관리자에게만 준 것이 가장 큰 후회" | Made in America (2차 인용) | — | 중간 | "가장 크게 후회한 일 가운데 하나" |
| F60 | 한국 주민등록인구 약 5,100만 명 (어림, 원문 대조 필요) | 행정안전부 주민등록 인구통계 | https://jumin.mois.go.kr/ | 중간 | o_rank 1인당 1,300만 원 (5,100만~5,200만 어느 쪽이어도 약 1,300만 원) |
감사에서 뺀 말: '기사들은 웃었다'(근거 없음) · '땅값이 쌌다'(근거 없음) · '창고를 먼저 지었다'(순서 근거 없음) · '가장 큰 이유 = 저녁 장거리'(근거 없음) · '매장 4곳을 사는 데 1억 7,900만 달러'(부지 6곳 포함으로 고침).
