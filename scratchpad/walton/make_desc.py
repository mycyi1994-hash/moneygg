"""월튼 편 설명란 (렌더 뒤 비트 시각으로 챕터를 채움). python scratchpad/walton/make_desc.py"""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from shorts.motion.eps import _wt_script as s

beats = json.load(open("output/paper/ECON_04_walton.beats.json"))
keys = [kw["k"] for _, _, kw in s.S]
CH = [("o_evict", "첫 가게를 뺏긴 월마트 창업자"), ("c1_1945", "1945 뉴포트 가게와 임대 계약서"), ("c2_self", "작은 마을, 트럭, 위성"),
      ("c3_1998", "한국에서 진 8년 (월마트 → 이마트)"), ("c4_turn", "1953년 가족 회사와 한국 증여세"), ("e_now", "1970년 100주는 지금 얼마")]
def mmss(t): t = int(t); return f"{t // 60}:{t % 60:02d}"
chap = "\n".join(f"{mmss(beats[keys.index(k)]['t0'])} {n}" for k, n in CH)
shares = 100 * 2**11 * 3
krw = shares * s.WMT * s.KRW
desc = f"""월마트 월튼 가문은 어떻게 세계 1위 부자 가문이 됐나 | 샘 월튼, 이마트 인수, 상속세·증여세
첫 가게를 뺏기고 한국에서도 철수한 월마트. 그 집안이 680조 원을 가진 이유를 1945년 임대 계약서와 1953년 가족 회사에서 찾습니다.

{chap}

#월마트 #월튼가문 #증여세

[숫자 기준]
- 월튼 가문 재산 5,134억 달러: 블룸버그 2025 세계 부자 가문 순위(2025-12-09 기준 순자산). 원화는 2026-12-11 원/달러 {s.KRW:,.1f}원으로 환산(약 680조 원), 한국 주민등록인구(약 5,100만 명)로 나누면 1명당 약 1,300만 원
- 1970년 공모 100주(주당 16.50달러, 1,650달러) → 주식 분할(2대1 11번, 3대1 1번) 뒤 {shares:,}주. 2026-12-11 종가 {s.WMT}달러·같은 날 환율로 약 {krw / 1e8:,.0f}억 원, 배당은 뺀 값
- 1998년 환율 893원 → 1,295원: 미 연준 G.5 (1997년 7월·1998년 7월 월평균)
- 1998년 인수 1억 7,900만 달러는 한국마크로 매장 4곳의 지분 과반과 미개발 부지 6곳을 합친 값 (월마트 10-Q)
- 한국 월마트 2005년 매출 7,287억 원·적자 99억 원, 매각가 8,250억 원·투자금 8,120억 원: 2006년 국내 보도
- 독일 85개 매장 매각·세전 손실 약 10억 달러: 월마트 8-K (2006-07-28)
- 가문 보유 월마트 주식 약 35억 주(44.11%): 월마트 2026 위임장 설명서 (기준일 2026-04-10)
- 한국 세법: 상속세 및 증여세법(최고세율 50%, 30억 원 초과분, 2024년 40% 인하안 부결), 증여재산공제 10년 합산 5,000만 원(미성년 2,000만 원), 상가건물 임대차보호법 제10조(갱신 요구 10년)
- 1987년 위성 통신망: 월마트 기업사, 비용 2,400만 달러는 Supermarket News(2000) 보도
- 밥 클라크의 이익 공유 계좌 70만 7,000달러(1990년대 초): 자서전에 실린 그의 기억(월마트 박물관 인용)
- 이 영상은 투자 권유가 아니며, 세금 판단은 세무 전문가와 상의하세요

[주요 출처]
- Sam Walton, Made in America (1992)
- Walmart 기업사(corporate.walmart.com/about/history), 주식 분할 기록(stock.walmart.com), SEC 공시(10-Q 1998, 8-K 2006, DEF 14A 2026)
- Public Papers of the Presidents, George H. W. Bush, 1992 Book I (govinfo.gov)
- 미 연준 G.5 환율, 서울신문(1998)·경향신문(2000·2006)·프레시안(2006) 보도, New York Times 2006-08-02(주부 인터뷰), Harvard Business School Working Knowledge
- 국가법령정보·찾기쉬운 생활법령(상가건물 임대차보호법, 상속세 및 증여세법)

[자료]
- 사진: 미 의회도서관 (No known restrictions on publication) — FSA/OWI 컬렉션, John Margolies 로드사이드 아메리카, Carol M. Highsmith 아카이브 외
- 실제 인물의 말은 공개된 기록(자서전·연설문·신문 인터뷰)에서만 옮겼고, 그림 장면은 기록을 바탕으로 다시 그린 것입니다
- 목소리: Typecast AI, 음악: 코드로 작곡해 연주
"""
out = Path("output/paper") / f"{s.YT}.txt"
out.write_text(desc, encoding="utf-8")
print(out); print(desc[:600])
