"""롱폼 1편 · 맥도날드가 햄버거를 파는 진짜 이유 (가로 16:9, 약 5분, 그림체: 종이 콜라주).

숫자·사실 근거 (설명란에도 적음, 자세한 표는 eps/_mcd_data.py):
  McDonald's 2025 회계연도 Form 10-K — 임대료 104.42억 달러 · 로열티 60.18억 · 직영 매장 매출 96.90억 · 총매출 268.85억,
    매장 45,356개(약 95% 가맹), 연결 시장 기준 땅 약 56%·건물 약 80% 소유, 가맹 마진이 매장 마진의 약 90%,
    가맹 계약 보통 20년·끝나도 땅과 건물은 회사가 통제, 앞으로의 최소 임대료 314.51억, 50년 연속 배당·매년 인상,
    전 세계 매장 매출 1,394억 달러
  McDonald's 인베스터 데이 보도자료 2026.9.23 (8-K) — 2036년까지 임대료 감면·투자 지원 약 85억 달러
  McDonald's 8-K 2015.11.10 — 부동산 분리(리츠) 추진하지 않음, 당시 가맹 비율 81% → 약 95% 목표
  McDonald's 공식 연혁 — 1954년 52세 크록 방문, 1955.4.15 데스플레인스 1호점, 1961년 270만 달러 인수
  Ray Kroc 《Grinding It Out》(1977) — 멀티믹서 8대·한 번에 40잔, "This was the beginning of real income for McDonald's",
    원조 가게 제외에 "What a goddam rotten trick!"
  Forbes Greatest Business Stories(Wiley, 1996)·Restaurant Finance Monitor·Lisa Napoli — 가맹비 950달러, 매출 1.9%(형제 0.5%·크록 1.4%),
    첫날 매출 366.12달러, 1960년 이익 15만 9천 달러(Love 인용), 웃돈 20%→40%·고정 월세와 매출 비율 중 큰 쪽, 대학 기금 대출(이자 = 매출 비율)
  John F. Love 《McDonald's: Behind the Arches》(1986) — 1956 프랜차이즈 리얼티, 소넨본 발언 원문("We are not basically in the food business…"),
    "Look for schools, church steeples, and new houses", 1982년 시어스를 제치고 세계 최대 소매 부동산 소유주
  Conrad Kottak 〈Rituals at McDonald's〉 — 크록이 비행기를 빌려 후보지 조사
  CBS News 2017 〈The real Founder〉 — 리처드 맥도날드의 손자가 '악수 0.5% 로열티' 주장 (문서 없음, Napoli 반박)
  사진: 미국 의회도서관 — 캐럴 하이스미스 기록(데스플레인스 1호점 복원 건물·옛 황금 아치 매장), 존 마골리스 로드사이드 아메리카(다우니 옛 간판)
"""

from __future__ import annotations

from ..paper import pbeat
from ._kit import TEMPO, VOICE, I
from ._mcd_data import (BUILDING_PCT, COMPANY_SALES, FR_PCT, LAND_PCT, MIN_RENT_EOK, RENT_EOK, RENT_X, ROYALTY_EOK, STORES,
                        SYSTEMWIDE_SALES_B, TOTAL_EOK, eok_usd)

INK, RED, GRAY, GOLD, GREEN, CHALK, YEL = "#23365e", "#e0383c", "#7b7466", "#f2b632", "#5f8a4b", "#f1eee4", "#ffd84a"


def _chapter(kicker: str, head: str, sub: str | None = None, sub_cue=None) -> list[dict]:
    """칠판 장 표지: 위 손글씨 '비밀 1' · 가운데 큰 명조(왼→오로 쓰임) · 아래 노란 한 줄."""
    out = [I("text", 0.05, s=kicker, x=960, y=190, size=92, font="hand", color=CHALK),
           I("text", 0.3, s=head, x=960, y=420, size=124, color="#ffffff", enter="wipe", w=1560),
           I("underline", 0.9, x=960, y=460, w=900, color="#ff6b6b", width=9)]
    if sub:
        out.append(I("text", sub_cue if sub_cue is not None else 1.3, s=sub, x=960, y=640, size=72, font="hand", color=YEL,
                     enter="type", cps=11))
    return out


def mcd() -> dict:
    company_eok = eok_usd(COMPANY_SALES)                                  # 97억 달러 (직영 매장 매출)
    assert company_eok == 97 and RENT_EOK > company_eok
    royalty_7 = round(SYSTEMWIDE_SALES_B * 10 * 0.005, 2)                  # 0.5% × 1,394억 달러 = 6.97억 → '약 7억'
    assert round(royalty_7) == 7
    lots_k = round(25 * LAND_PCT / 100)                                    # 땅 25칸 중 14칸 = 56%
    bld_k = round(5 * BUILDING_PCT / 100)                                  # 건물 5채 중 4채 = 80%
    assert (lots_k, bld_k) == (14, 4)
    stores_s = f"{STORES // 10000}만 {STORES % 10000:,}개"                 # 4만 5,356개

    beats = [
        # ================================================================ 훅 (0~20초)
        pbeat(4.6, f"지난해 맥도날드가 가맹점주들에게 받은 *임대료*,| *{RENT_EOK}억 달러*입니다.",
              {"kind": "items", "items": [
                  I("photo", 0, img="store", x=540, y=440, w=660, h=440, rot=-0.035, caption="맥도날드 매장", enter="big",
                    zoom=[1.0, 1.08], **{"from": 1.2}),
                  I("text", 0, s="2025년 맥도날드 임대료 수입", x=1370, y=250, size=50, font="hand", color=GRAY, enter="big"),
                  I("text", 0, s=f"{RENT_EOK}억 달러", x=1370, y=470, size=176, color=RED, enter="big", **{"from": 2.4}),
                  I("circle", "num", x=1370, y=410, rx=400, ry=120, width=10),
                  I("icon", 0.5, name="mcd_key", x=1500, y=700, s=0.8, rot=-0.18),
              ]},
              hook=True, mus="hook", cue={"rent": "임대료,", "num": f"{RENT_EOK}억"}, shake=[(0.3, 1.0)],
              sfx=[{"at": 0.3, "type": "stamp", "gain": 0.55}]),
        pbeat(4.6, f"직영 매장에서 햄버거를 직접 팔아 올린 매출,| *{company_eok}억 달러*보다 많습니다.",
              {"kind": "items", "trans": "slide", "items": [
                  I("mcd_balance", 0.05, enter="pop", tiltAt="more", x=960, y=430, tilt=-0.13, arm=380,
                    left={"label": f"임대료 {RENT_EOK}억 달러", "icon": "mcd_key", "n": 3, "is": 0.28, "color": RED},
                    right={"label": f"직영 매출 {company_eok}억 달러", "icon": "mcd_burger", "n": 3, "is": 0.26}),
              ]},
              hook=True, hook_cue="num", cue={"num": f"{company_eok}억", "more": "많습니다."}, quip=("more", "햄버거보다?!", 0.3),
              sfx=[{"cue": "more", "type": "slap", "gain": 0.5}]),
        pbeat(3.8, "햄버거 회사가| 직접 판 햄버거보다 *월세*로 더 많이 번 셈이죠.",
              {"kind": "items", "trans": "zoom", "items": [
                  I("card", 0.05, x=960, y=330, w=980, h=250, rot=-0.02, s="햄버거 회사", size=120, font="serif", color=INK, seed=11),
                  I("icon", 0.3, name="mcd_burger", x=470, y=640, s=0.85, rot=-0.1),
                  I("line", "rent", pts=[[560, 360], [1360, 300]], color=RED, width=16, dur=0.35),
                  I("sticker", "rent", dt=0.35, s="월세 회사?", x=1360, y=600, size=104, rot=-0.06),
                  I("icon", "rent", dt=0.6, name="mcd_key", x=1700, y=430, s=0.8, rot=0.3),
              ]},
              hook=True, hook_cue="rent", cue={"rent": "월세로"}),
        pbeat(5.6, "이 회사엔 *숨은 비밀이 세 가지* 있습니다.| 세 번째 비밀은 지금 이 순간에도 진행 중이죠.",
              {"kind": "items", "bg": "cork", "trans": "page", "items": [
                  I("photo", 0.05, img="neon", x=960, y=300, w=560, h=330, rot=0.03, caption="옛 맥도날드 네온 간판", print=True),
                  I("card", "secret", x=420, y=700, w=330, h=150, rot=-0.05, s="비밀 1  ?", size=64, color=RED, seed=21),
                  I("card", "secret", dt=0.25, x=960, y=720, w=330, h=150, rot=0.03, s="비밀 2  ?", size=64, color=RED, seed=22),
                  I("card", "secret", dt=0.5, x=1500, y=700, w=330, h=150, rot=0.05, s="비밀 3  ?", size=64, color=RED, seed=23),
                  I("yarn", "secret", dt=0.2, x=960, y=470, to=[420, 630]),
                  I("yarn", "secret", dt=0.45, x=960, y=470, to=[960, 650]),
                  I("yarn", "secret", dt=0.7, x=960, y=470, to=[1500, 630]),
                  I("circle", "now", x=1500, y=700, rx=200, ry=110, width=9),
              ]},
              hook=True, hook_cue="secret", mus="setup", cue={"secret": "숨은", "now": "지금"}),
        # ================================================================ 프롤로그
        pbeat(5.4, "1954년, 쉰두 살 밀크셰이크 기계 외판원| *레이 크록*이 캘리포니아로 찾아갑니다.",
              {"kind": "items", "trans": "drop", "items": [
                  I("map", 0, proj={"lon0": -98, "lat0": 38, "kx": 22}, hi=[{"iso": "USA", "t": 0.1, "color": "#d9a53f"}], grid=False,
                    pins=[{"lon": -87.63, "lat": 41.88, "t": 0.4, "label": "시카고", "dy": -50},
                          {"lon": -117.29, "lat": 34.11, "t": "ca", "label": "샌버너디노", "dy": 60}],
                    routes=[{"pts": [[-87.63, 41.88], [-100, 41], [-110, 38], [-117.29, 34.11]], "t": "kroc", "dur": 1.8,
                             "icon": "briefcase", "is": 0.22}]),
                  I("card", "kroc", x=1640, y=680, w=420, h=210, rot=0.03, seed=31, text=[
                      {"s": "레이 크록, 52세", "y": -40, "size": 50, "font": "serif", "color": INK},
                      {"s": "멀티믹서 외판원", "y": 36, "size": 44, "font": "hand", "color": RED}]),
                  I("icon", "kroc", dt=0.3, name="mcd_mixer", x=1640, y=470, s=0.42),
              ]},
              chap="프롤로그 · *1954년*, 외판원 크록", cue={"kroc": "레이", "ca": "캘리포니아로"}),
        pbeat(6.6, "작은 햄버거 가게 하나가| 그의 기계를 *여덟 대*나 돌리고 있었거든요.| 한 번에 셰이크 *40잔*이었습니다.",
              {"kind": "items", "trans": "slide", "items": [
                  I("icon", 0.05, name="mcd_stand", x=380, y=560, s=0.75, o={"sign": "McDONALD'S"}, enter="drop"),
                  I("text", 0.4, s="작은 햄버거 가게", x=380, y=640, size=50, font="hand", color=GRAY),
                  *[I("icon", "eight", dt=0.11 * i, name="mcd_mixer", x=760 + 190 * (i % 4), y=300 if i < 4 else 600, s=0.36,
                      enter="pop") for i in range(8)],
                  I("stamp", "eight", dt=1.0, s="8대", x=1640, y=250, r=110, rot=-0.18),
                  I("text", "forty", s="한 번에", x=1640, y=470, size=54, font="hand", color=GRAY),
                  I("num", "forty", v=40, v0=0, roll=0.8, suf="잔", x=1640, y=650, size=160, color=RED, enter="slam"),
              ]},
              hook=True, hook_cue="eight", cue={"eight": "여덟", "forty": "40잔"}, quip=("eight", "8대나?!", 0.5)),
        pbeat(6.0, "가게 주인은 *맥도날드 형제*.| 크록은 전국 가맹 사업을 맡겠다며 계약을 따냅니다.",
              {"kind": "items", "trans": "slide", "items": [
                  I("photo", 0.05, img="sign500", x=500, y=420, w=600, h=430, rot=-0.03, caption="옛 맥도날드 간판 (다우니)", zoom=[1.1, 1.18]),
                  I("icon", "bro", name="person", x=1080, y=440, s=1.0, enter="drop"),
                  I("icon", "bro", dt=0.15, name="person", x=1230, y=440, s=1.0, enter="drop"),
                  I("text", "bro", dt=0.4, s="딕 · 맥 맥도날드", x=1155, y=610, size=46, font="hand", color=INK),
                  I("icon", "kroc", name="person", x=1660, y=440, s=1.1, o={"tie": True}, enter="drop"),
                  I("text", "kroc", dt=0.3, s="크록", x=1660, y=610, size=46, font="hand", color=INK),
                  I("card", "contract", x=1400, y=760, w=380, h=120, rot=-0.03, s="가맹 계약", size=56, font="serif", color=RED, seed=33),
                  I("arrow", "contract", dt=0.2, x=1300, y=720, to=[1210, 650], color=INK, bend=0.2),
                  I("arrow", "contract", dt=0.3, x=1500, y=720, to=[1610, 650], color=INK, bend=-0.2),
              ]},
              cue={"bro": "맥도날드", "kroc": "크록은", "contract": "계약을"}),
        pbeat(5.8, "1955년 4월 15일, 시카고 근교 데스플레인스에| *크록의 첫 맥도날드*가 문을 엽니다.",
              {"kind": "items", "trans": "flash", "items": [
                  I("photo", 0, img="desplaines", x=720, y=440, w=930, h=620, rot=-0.02, caption="데스플레인스 1호점을 되살린 건물",
                    zoom=[1.0, 1.14], pan=[[0.5, 0.5], [0.35, 0.3]], enter="none"),
                  I("tag", 0.3, x=1500, y=170, label="1955. 4. 15", w=360, h=110, size=50),
                  I("card", "first", x=1490, y=600, w=400, h=230, rot=0.04, seed=35, text=[
                      {"s": "첫날 매출", "y": -46, "size": 44, "font": "hand", "color": GRAY},
                      {"s": "366.12달러", "y": 36, "size": 66, "font": "serif", "color": RED}]),
              ]},
              hook=True, hook_cue="first", cue={"first": "크록의"}, cam=[("first", 880, 420, 1.03, 1.2)]),
        # ================================================================ 비밀 1 — 팔수록 안 남는 장사
        pbeat(4.6, "첫 번째 비밀.| 크록은 가게를 늘려도 *돈이 남지 않았습니다*.",
              {"kind": "items", "dark": True, "trans": "tear", "items": [
                  *_chapter("비밀 1", "팔수록 안 남는 장사"),
                  *[I("icon", "more", dt=0.1 * i, name="mcd_stand", x=470 + 230 * i, y=800, s=0.3, enter="pop") for i in range(5)],
                  I("sticker", "nomoney", s="이익은 텅…", x=1600, y=640, size=80, color=YEL, rot=0.08),
              ]},
              hook=True, mus="drop", chap="비밀 1 · 팔수록 *안 남는* 장사", cue={"more": "늘려도", "nomoney": "돈이"}),
        pbeat(6.6, "조건은 가맹비 *950달러*,| 그리고 매출의 *1.9퍼센트*.| 그중 0.5퍼센트는 형제 몫이었습니다.",
              {"kind": "items", "bg": "desk", "trans": "slide", "items": [
                  I("card", 0.05, x=640, y=440, w=820, h=640, rot=-0.02, lines=True, seed=41, text=[]),
                  I("text", 0.2, s="가맹 계약 조건", x=640, y=210, size=54, color=GRAY),
                  I("text", "fee", s="가맹비 950달러", x=640, y=380, size=76, color=INK, enter="type", cps=12),
                  I("text", "pct", s="매출의 1.9%", x=640, y=560, size=96, color=RED, enter="slam"),
                  I("circle", "pct", dt=0.35, x=640, y=530, rx=290, ry=86, width=9),
                  I("mcd_pie", "bro", x=1450, y=440, r=230, hole=0.42, center="1.9%", cs=56,
                    parts=[{"v": 0.5, "color": GREEN, "label": "형제\n0.5%", "out": 90, "size": 58},
                           {"v": 1.4, "color": RED, "label": "크록\n1.4%", "out": 90, "size": 58}]),
              ]},
              cue={"fee": "950달러,", "pct": "1.9퍼센트.", "bro": "0.5퍼센트는"}),
        pbeat(5.6, "크록에게 남는 건 *1.4퍼센트*.| 이 돈으로 교육과 매장 관리까지 다 해야 했죠.",
              {"kind": "items", "trans": "zoom", "items": [
                  I("text", 0.05, s="100달러어치 팔면", x=560, y=250, size=66, font="hand", color=INK),
                  I("arrow", 0.3, x=560, y=300, to=[560, 430], color=INK, bend=0.0),
                  I("num", "kroc", v=1.4, dec=2, suf="달러", x=560, y=600, size=150, color=RED, enter="slam"),
                  I("text", "kroc", dt=0.4, s="크록 몫", x=560, y=720, size=50, font="hand", color=GRAY),
                  I("icon", "edu", name="coins", x=1120, y=470, s=1.0, o={"n": 3}),
                  I("mcd_flow", "edu", x=1200, y=420, to=[1520, 290], label="교육", n=2, color=INK),
                  I("mcd_flow", "mgmt", x=1200, y=500, to=[1520, 630], label="매장 관리", n=2, color=INK),
                  I("icon", "edu", dt=0.4, name="envelope", x=1650, y=290, s=0.6),
                  I("icon", "mgmt", dt=0.4, name="envelope", x=1650, y=630, s=0.6),
              ]},
              hook=True, hook_cue="kroc", cue={"kroc": "1.4퍼센트.", "edu": "교육과", "mgmt": "매장"}),
        pbeat(5.6, "기록에 따르면 1960년,| 크록 회사에 남은 이익은 *15만 9천 달러*뿐이었습니다.",
              {"kind": "items", "trans": "slide", "items": [
                  *[I("icon", 0.1 + 0.07 * i, name="mcd_stand", x=360 + 190 * (i % 5), y=380 if i < 5 else 640, s=0.27, enter="pop")
                    for i in range(10)],
                  I("text", 0.8, s="매장은 계속 늘었는데…", x=740, y=790, size=50, font="hand", color=GRAY),
                  I("text", "profit", dt=-0.15, s="1960년 회사 이익", x=1480, y=290, size=50, font="hand", color=GRAY),
                  I("text", "profit", s="15만 9천 달러", x=1480, y=470, size=100, color=RED, enter="slam", maxW=640),
                  I("icon", "profit", dt=0.4, name="coins", x=1480, y=650, s=0.45, o={"n": 1}),
              ]},
              hook=True, hook_cue="profit", mus="stop", react="sad", cue={"profit": "15만"}, quip=("profit", "겨우?", 0.6)),
        pbeat(7.6, "이때 재무 담당 *해리 소넨본*이 등장합니다.| 1956년, 그는 부동산 회사를 따로 세웁니다.| 이름은 *프랜차이즈 리얼티*.",
              {"kind": "items", "trans": "drop", "items": [
                  I("icon", 0.1, name="person", x=520, y=430, s=1.7, o={"tie": True}, enter="drop"),
                  I("text", 0.6, s="해리 소넨본", x=520, y=680, size=58, font="serif", color=INK),
                  I("text", 0.8, s="재무 담당", x=520, y=750, size=44, font="hand", color=GRAY),
                  I("stamp", "year", s="1956", x=1600, y=230, r=100, rot=-0.16),
                  I("card", "name", x=1220, y=470, w=820, h=270, rot=0.02, seed=43, text=[
                      {"s": "Franchise Realty", "y": -26, "size": 74, "font": "serif", "color": INK},
                      {"s": "프랜차이즈 리얼티 · 부동산 회사", "y": 66, "size": 46, "font": "hand", "color": RED}]),
              ]},
              mus="build1", cue={"year": "1956년,", "name": "프랜차이즈"}),
        pbeat(5.4, "방법은 단순했습니다.| 회사가 *땅과 건물*을 사거나 20년씩 빌립니다.",
              {"kind": "items", "trans": "slide", "items": [
                  I("text", 0.05, s="방법은 단순했다", x=760, y=200, size=72, font="hand", color=INK),
                  I("icon", 0.3, name="mcd_key", x=1460, y=380, s=0.7, rot=-0.15, out="lease", leave="fly", fly="up"),
                  I("icon", "land", name="mcd_lot", x=760, y=650, s=1.7, o={"label": "회사 땅"}, enter="drop"),
                  I("icon", "bld", name="mcd_stand", x=700, y=600, s=0.6, enter="place", w=500, h=360),
                  I("tag", "lease", x=1460, y=180, label="20년씩 임차", w=380, h=110, size=52),
                  I("icon", "lease", dt=0.4, name="mcd_deed", x=1460, y=560, s=0.85, o={"title": "임대 계약", "sub": "20년"}),
              ]},
              cue={"land": "땅과", "bld": "건물을", "lease": "20년씩"}, cam=[("land", 880, 470, 1.06, 0.9)]),
        pbeat(6.4, "그리고 가맹점주에게 *웃돈*을 붙여 다시 빌려줍니다.| 처음엔 20퍼센트, 나중엔 *40퍼센트*였죠.",
              {"kind": "items", "trans": "slide", "items": [
                  I("icon", 0.1, name="house", x=330, y=420, s=1.3),
                  I("text", 0.2, s="땅 주인", x=330, y=600, size=50, font="hand", color=INK),
                  I("icon", 0.25, name="mcd_key", x=960, y=420, s=0.9),
                  I("text", 0.35, s="맥도날드", x=960, y=560, size=56, font="serif", color=INK),
                  I("icon", 0.4, name="person", x=1600, y=430, s=1.2),
                  I("text", 0.5, s="가맹점주", x=1600, y=620, size=50, font="hand", color=INK),
                  I("mcd_flow", 0.6, x=800, y=440, to=[470, 440], label="원래 월세", n=2, color=GRAY, ly=-50),
                  I("mcd_flow", "markup", x=1460, y=440, to=[1120, 440], label="월세 + 웃돈", n=3, color=GREEN, ly=-50),
                  I("text", "p20", s="+20%", x=1290, y=650, size=100, color=RED, enter="slam", out="p40", leave="poof"),
                  I("text", "p40", s="+40%", x=1290, y=650, size=140, color=RED, enter="slam"),
              ]},
              hook=True, hook_cue="p40", cue={"markup": "웃돈을", "p20": "20퍼센트,", "p40": "40퍼센트였죠."}, quip=("p40", "40%?!", 0.4)),
        pbeat(6.6, "장사가 잘되면 월세도 매출을 따라 올랐습니다.| 고정 월세와 매출 연동,| 둘 중 *더 큰 쪽*으로요.",
              {"kind": "items", "trans": "slide", "items": [
                  I("bar", 0.1, x=820, y=330, w=120, h=220, color=GREEN, val="매출", vs=44, dur=1.2, out="fixed", leave="poof"),
                  I("bar", 0.4, x=1100, y=330, w=120, h=200, color=RED, val="월세", vs=44, dur=1.2, out="fixed", leave="poof"),
                  I("text", 0.6, s="같이 오른다", x=960, y=420, size=60, font="hand", color=INK, out="fixed", leave="poof"),
                  I("card", "fixed", x=600, y=420, w=560, h=280, rot=-0.03, seed=51, text=[
                      {"s": "고정 월세", "y": -30, "size": 70, "font": "serif", "color": INK},
                      {"s": "매달 정해진 금액", "y": 54, "size": 44, "font": "hand", "color": GRAY}]),
                  I("card", "link", x=1260, y=420, w=560, h=280, rot=0.03, seed=52, text=[
                      {"s": "매출 연동", "y": -30, "size": 70, "font": "serif", "color": INK},
                      {"s": "매출의 일정 %", "y": 54, "size": 44, "font": "hand", "color": GRAY}]),
                  I("text", "link", dt=0.3, s="vs", x=930, y=440, size=70, font="hand", color=RED),
                  I("stamp", "bigger", s="큰 쪽", x=930, y=700, r=110, rot=-0.12),
              ]},
              cue={"fixed": "고정", "link": "연동,", "bigger": "더"}),
        pbeat(5.2, "크록은 자서전에 이렇게 씁니다.| *이것이 맥도날드 진짜 수입의 시작이었다.*",
              {"kind": "items", "bg": "desk", "trans": "page", "items": [
                  I("card", 0.05, x=960, y=440, w=1200, h=560, rot=-0.015, lines=True, seed=53, text=[]),
                  I("text", 0.15, s="레이 크록 《Grinding It Out》 1977", x=960, y=230, size=44, font="hand", color=GRAY),
                  I("text", 0.4, s="“This was the beginning of real income for McDonald's.”", x=960, y=340, size=42, color=INK,
                    enter="type", cps=34),
                  I("text", "quote", s="이것이 맥도날드 진짜 수입의 시작이었다", x=960, y=500, size=66, color=RED, enter="type", cps=12),
                  I("underline", "real", dt=0.6, x=960, y=530, w=980),
              ]},
              hook=True, hook_cue="quote", cue={"quote": "이것이", "real": "진짜"}),
        pbeat(8.4, "크록은 비행기를 빌려| 하늘에서 매장 자리를 찾았습니다.| 직원들에겐 이렇게 말했죠.| *학교와 교회 첨탑, 새 집을 찾아라.*",
              {"kind": "items", "trans": "slide", "items": [
                  I("mcd_fly", "plane", t2="said", icon="mcd_plane", x=0, y=0, **{"from": [180, 200], "to": [1720, 160],
                    "is": 0.6, "trail": True}),
                  I("line", 0, pts=[[60, 800], [1860, 800]], color="#8a8070", width=10, enter="none"),
                  I("text", 0.4, s="하늘에서 매장 자리 찾기", x=960, y=330, size=56, font="hand", color=GRAY),
                  I("icon", "school", name="mcd_school", x=480, y=800, s=0.85, enter="drop"),
                  I("icon", "church", name="mcd_church", x=960, y=800, s=0.8, enter="drop"),
                  *[I("icon", "house", dt=0.1 * i, name="house", x=1360 + 150 * i, y=732, s=0.75, enter="drop") for i in range(3)],
                  I("circle", "school", dt=0.3, x=480, y=700, rx=200, ry=140, width=8),
                  I("circle", "church", dt=0.3, x=960, y=620, rx=150, ry=220, width=8),
                  I("circle", "house", dt=0.15, x=1510, y=720, rx=260, ry=120, width=8),
              ]},
              mus="setup", cue={"plane": "비행기를", "said": "직원들에겐", "school": "학교와", "church": "교회", "house": "새"}),
        pbeat(4.8, "아이 있는 가족이 모이는 동네의 길목.| *그 땅이 곧 돈*이었습니다.",
              {"kind": "items", "trans": "slide", "items": [
                  I("icon", 0.1, name="person", x=360, y=560, s=1.0, o={"tie": True}, enter="pop"),
                  I("icon", 0.2, name="person", x=510, y=570, s=0.95, o={"fill": "rgba(198,75,95,0.2)"}, enter="pop"),
                  I("icon", 0.3, name="person", x=630, y=620, s=0.6, enter="pop"),
                  I("icon", 0.4, name="person", x=720, y=630, s=0.55, o={"fill": "rgba(198,75,95,0.2)"}, enter="pop"),
                  I("arrow", 0.8, x=800, y=560, to=[1000, 560], color=INK, bend=0.1),
                  I("icon", 0.5, name="mcd_lot", x=1300, y=660, s=1.5, o={"label": "길목"}),
                  I("icon", "money", name="coins", x=1300, y=420, s=1.0, o={"n": 6}, enter="slam"),
                  I("sticker", "money", dt=0.4, s="= 돈", x=1620, y=360, size=110, rot=0.08),
              ]},
              hook=True, hook_cue="money", react="happy", cue={"money": "그"}),
        # ================================================================ 비밀 2 — 사장이 밝힌 정체
        pbeat(5.6, "두 번째 비밀.| 맥도날드 사장이 직접 말했습니다.| *우리는 햄버거 회사가 아니라고요.*",
              {"kind": "items", "dark": True, "trans": "tear", "items": [
                  *_chapter("비밀 2", "사장이 직접 말했다", "“우리는 햄버거 회사가 아니다”", "not"),
              ]},
              hook=True, mus="stop", chap="비밀 2 · 사장이 밝힌 *정체*", cue={"not": "우리는"}),
        pbeat(8.0, "월가 투자자들 앞에서 소넨본은 이렇게 말합니다.| 우리는 본질적으로 음식 사업을 하지 않습니다.| *우리는 부동산 사업을 합니다.*",
              {"kind": "items", "trans": "slide", "items": [
                  I("icon", 0.1, name="person", x=400, y=560, s=1.4, o={"tie": True}, enter="drop"),
                  I("text", 0.3, s="해리 소넨본", x=400, y=790, size=44, font="hand", color=INK),
                  *[I("icon", "wall", dt=0.12 * i, name="person", x=1420 + 170 * i, y=640, s=0.85, o={"hat": True}, enter="pop")
                    for i in range(3)],
                  I("text", "wall", dt=0.5, s="월가 투자자들", x=1590, y=830, size=42, font="hand", color=GRAY),
                  I("speech", "food", s="우리는 본질적으로\n음식 사업을 하지 않습니다", x=780, y=230, tail=[480, 420], size=48),
                  I("text", "re", s="우리는 부동산 사업을 합니다", x=1080, y=480, size=80, color=RED, enter="slam"),
                  I("underline", "re", dt=0.5, x=960, y=508, w=350),
              ]},
              hook=True, hook_cue="re", mus="build2", mus_extra=[("drop", "re")], cue={"wall": "월가", "food": "우리는", "re": "부동산"},
              quip=("re", "부동산?!", 0.6)),
        pbeat(8.2, "15센트짜리 햄버거를 파는 유일한 이유는,| 그게 세입자들이 *임대료를 낼 수 있게* 해 주는| 가장 큰 수입원이기 때문입니다.",
              {"kind": "items", "trans": "zoom", "items": [
                  I("icon", 0.1, name="mcd_burger", x=420, y=430, s=0.95),
                  I("tag", 0.4, x=420, y=540, label="15센트", w=240, h=96, size=48),
                  I("mcd_flow", 0.8, x=580, y=430, to=[820, 430], label="매출", n=2, color=GREEN, ly=-50),
                  I("icon", 0.9, name="person", x=960, y=440, s=1.1),
                  I("text", 1.1, s="세입자 (가맹점주)", x=960, y=630, size=46, font="hand", color=INK),
                  I("mcd_flow", "rent", x=1100, y=430, to=[1340, 430], label="임대료", n=3, color=RED, ly=-50),
                  I("icon", "rent", dt=0.3, name="mcd_rent", x=1530, y=430, s=0.75, o={"amount": "월세", "sub": "매출의 %"}),
                  I("text", "main", s="햄버거는 월세를 내게 하는 장치", x=960, y=790, size=54, font="hand", color=RED),
              ]},
              hook=True, hook_cue="rent", cue={"rent": "임대료를", "main": "가장"}),
        pbeat(4.6, "1961년, 크록은 형제에게 묻습니다.| *얼마면 손을 떼겠냐고.*",
              {"kind": "items", "trans": "drop", "items": [
                  I("stamp", 0.15, s="1961", x=1650, y=200, r=100, rot=-0.14),
                  I("icon", 0.1, name="phone", x=560, y=470, s=1.5),
                  I("speech", "how", s="얼마면\n손 떼겠소?", x=980, y=290, tail=[680, 380], size=56),
                  I("icon", 0.3, name="person", x=1380, y=500, s=1.1),
                  I("icon", 0.45, name="person", x=1560, y=500, s=1.1),
                  I("text", 0.7, s="맥도날드 형제", x=1470, y=690, size=48, font="hand", color=INK),
              ]},
              mus="setup", cue={"how": "얼마면"}),
        pbeat(6.6, "답은 *270만 달러*.| 세금 떼고 한 사람에 100만 달러였죠.| 나눠서 내겠다는 제안은 거절당합니다.",
              {"kind": "items", "bg": "desk", "trans": "slide", "items": [
                  I("icon", "price", name="mcd_check", x=760, y=360, s=1.45, o={"to": "맥도날드 형제", "amount": "270만 달러",
                    "memo": "1961년", "sign": "R. Kroc"}, enter="slam"),
                  I("text", "each", s="세금 떼고 1인당 100만 달러", x=760, y=640, size=58, font="hand", color=INK),
                  I("card", "split", x=1540, y=380, w=460, h=220, rot=0.04, seed=61, text=[
                      {"s": "나눠서 낼게요", "y": -10, "size": 56, "font": "hand", "color": INK}]),
                  I("stamp", "no", s="거절", x=1600, y=450, r=100, rot=-0.2),
              ]},
              hook=True, hook_cue="price", cue={"price": "270만", "each": "세금", "split": "나눠서", "no": "거절당합니다."},
              quip=("price", "270만!", 0.4)),
        pbeat(7.6, "소넨본은 대학 기금 같은 곳에서 돈을 빌려 왔습니다.| 이자는 맥도날드 매출의 일정 비율로 내는 조건이었죠.",
              {"kind": "items", "trans": "slide", "items": [
                  I("icon", 0.1, name="bank", x=470, y=420, s=1.5, o={"label": "대학 기금"}),
                  I("mcd_flow", "loan", x=680, y=420, to=[1260, 420], label="빌린 돈", n=3, color=GREEN, ly=-60),
                  I("icon", "loan", dt=0.3, name="building", x=1450, y=620, s=1.0, o={"h": 320, "w": 150}),
                  I("text", "loan", dt=0.5, s="맥도날드", x=1450, y=680, size=48, font="serif", color=INK),
                  I("tag", "interest", x=960, y=560, label="이자 = 매출의 %", w=460, h=110, size=52),
              ]},
              cue={"loan": "빌려", "interest": "이자는"}),
        pbeat(6.8, "그런데 형제는 원조 가게 하나만은 넘기지 않았습니다.| 크록은 자서전에 이렇게 적었죠.| *이런 더러운 수작이!*",
              {"kind": "items", "trans": "slide", "items": [
                  I("icon", 0.1, name="mcd_stand", x=640, y=700, s=0.9, o={"sign": "원조 가게"}),
                  I("stamp", "keep", s="제외", x=900, y=330, r=96, rot=0.16),
                  I("icon", 0.4, name="person", x=1500, y=600, s=1.3, o={"tie": True}),
                  I("speech", "trick", s="이런 더러운\n수작이!", x=1430, y=250, tail=[1490, 440], size=60, shout=True),
              ]},
              hook=True, hook_cue="trick", mus="tension", react="shock", cue={"keep": "넘기지", "trick": "이런"}),
        pbeat(6.4, "이름을 잃은 원조 가게 근처에 새 맥도날드가 들어섰고,| 원조 가게는 *결국 문을 닫았습니다*.",
              {"kind": "items", "trans": "slide", "items": [
                  I("line", 0, pts=[[60, 735], [1860, 735]], color="#8a8070", width=12, enter="none"),
                  I("icon", 0.1, name="mcd_stand", x=560, y=720, s=0.8, o={"sign": "THE BIG M"}),
                  I("text", 0.4, s="이름을 잃은 원조 가게", x=560, y=800, size=40, font="hand", color=GRAY),
                  I("icon", "new", name="mcd_stand", x=1380, y=720, s=0.8, o={"sign": "McDONALD'S"}, enter="drop"),
                  I("text", "new", dt=0.4, s="새 맥도날드", x=1380, y=800, size=40, font="hand", color=GRAY),
                  I("stamp", "closed", s="폐업", x=560, y=380, r=110, rot=-0.2),
              ]},
              cue={"new": "새", "closed": "결국"}, shake=[("closed", 0.6)]),
        pbeat(8.4, "리처드 맥도날드의 손자는 2017년 방송에서 주장했습니다.| 크록이 매출의 0.5퍼센트를 계속 주겠다고| *악수로 약속했지만, 한 푼도 주지 않았다고요.*",
              {"kind": "items", "trans": "crumple", "items": [
                  I("tag", 0.2, x=380, y=170, label="2017년 · CBS 방송", w=400, h=100, size=44),
                  I("icon", 0.3, name="person", x=420, y=560, s=1.2, enter="drop"),
                  I("text", 0.6, s="리처드 맥도날드의 손자", x=420, y=760, size=42, font="hand", color=INK),
                  I("stamp", "claim", s="주장", x=1560, y=260, r=100, rot=0.14),
                  I("card", "pct", x=1040, y=300, w=680, h=150, rot=-0.02, s="매출의 0.5% 계속 준다?", size=56, color=INK, seed=71),
                  I("icon", "shake", name="mcd_shake", x=960, y=600, s=1.5),
                  I("text", "zero", s="한 푼도 못 받음", x=1560, y=640, size=66, color=RED, enter="slam"),
              ]},
              hook=True, hook_cue="shake", mus="stop", cue={"claim": "주장했습니다.", "pct": "0.5퍼센트를", "shake": "악수로", "zero": "한"}),
        pbeat(6.2, "이를 뒷받침하는 문서는 없습니다.| 크록 부부의 전기를 쓴 작가는| 그런 약속이 없었다고 반박하죠.",
              {"kind": "items", "trans": "slide", "items": [
                  I("card", 0.1, x=560, y=440, w=600, h=420, rot=-0.03, seed=73, text=[
                      {"s": "증거 문서", "y": -120, "size": 56, "font": "serif", "color": INK},
                      {"s": "(없음)", "y": 40, "size": 80, "font": "hand", "color": RED}]),
                  I("speech", 0.6, s="약속했다", x=1250, y=260, tail=[1200, 400], size=52),
                  I("text", 0.8, s="형제 가족", x=1220, y=470, size=42, font="hand", color=GRAY),
                  I("speech", "author", s="그런 약속 없었다", x=1550, y=560, tail=[1560, 700], size=52, fill="#fff4c8"),
                  I("text", "author", dt=0.3, s="전기 작가 리사 나폴리", x=1560, y=790, size=42, font="hand", color=GRAY),
              ]},
              react="think", cue={"doc": "문서는", "author": "작가는"}),
        pbeat(7.6, "그래도 계산은 해 볼 수 있습니다.| 0.5퍼센트를 지난해 전 세계 매장 매출에 곱하면,| 1년에 *약 7억 달러*입니다.",
              {"kind": "items", "bg": "desk", "trans": "slide", "items": [
                  I("card", 0.05, x=900, y=440, w=1100, h=600, rot=-0.015, lines=True, seed=75, text=[]),
                  I("text", "sales", s=f"2025년 전 세계 매장 매출 {SYSTEMWIDE_SALES_B * 10:,.0f}억 달러", x=900, y=270, size=58, color=INK,
                    enter="type", cps=16),
                  I("text", "mult", s="× 0.5%", x=900, y=420, size=78, color=INK, enter="slam"),
                  I("text", "seven", s="= 1년에 약 7억 달러", x=900, y=600, size=96, color=RED, enter="slam"),
                  I("tag", "seven", dt=0.6, x=1620, y=170, label="가정 계산", w=300, h=100, size=46),
              ]},
              hook=True, hook_cue="seven", mus="build1", cue={"sales": "전", "mult": "곱하면,", "seven": "약"}, quip=("seven", "7억?!", 0.6)),
        # ================================================================ 비밀 3 — 지금도 그대로
        pbeat(4.8, "세 번째 비밀.| 이 구조는 지금도 그대로입니다.| *오히려 더 커졌죠.*",
              {"kind": "items", "dark": True, "trans": "tear", "items": [
                  *_chapter("비밀 3", "지금도 그대로", "오히려 더 커졌다", "bigger"),
              ]},
              hook=True, mus="drop", chap="비밀 3 · 지금도 *그대로*", cue={"bigger": "오히려"}),
        pbeat(6.4, f"지난해 말 맥도날드 매장은 *{stores_s}*.| 그 가운데 약 {FR_PCT}퍼센트를 가맹점주가 운영합니다.",
              {"kind": "items", "trans": "slide", "items": [
                  I("text", 0.1, s="2025년 말 전 세계 매장", x=600, y=250, size=52, font="hand", color=GRAY),
                  I("num", "n", v=STORES, v0=0, roll=1.2, suf="개", x=600, y=430, size=150, color=RED, enter="slam"),
                  I("photo", 0.3, img="billboard", x=600, y=680, w=420, h=250, rot=-0.04, caption="미국·멕시코 국경 마을 광고판", print=True),
                  I("people", 0.3, n=20, cols=5, k=19, x=1400, y=350, gap=128, ps=0.42, hl="pct", tie=True),
                  I("text", "pct", dt=0.2, s=f"가맹점주 운영 약 {FR_PCT}%", x=1400, y=760, size=62, color=RED),
              ]},
              cue={"n": "4만", "pct": f"{FR_PCT}퍼센트를"}),
        pbeat(7.6, f"본사가 직접 관리하는 시장의 매장을 보면,| 땅의 약 *{LAND_PCT}퍼센트*와 건물의 약 *{BUILDING_PCT}퍼센트*가| 맥도날드 소유입니다.",
              {"kind": "items", "trans": "slide", "items": [
                  I("text", 0.2, s="본사 연결 시장 기준 (10-K)", x=1450, y=150, size=40, font="hand", color=GRAY),
                  I("mcd_lots", 0.1, x=640, y=420, n=25, cols=5, k=lots_k, gap=170, hl="land"),
                  I("text", "land", dt=0.3, s=f"땅 {LAND_PCT}%", x=640, y=760, size=88, color=RED, enter="slam"),
                  *[I("icon", 0.3 + 0.08 * i, name="building", x=1210 + 120 * i, y=620, s=0.62, o={"h": 300, "w": 100}) for i in range(5)],
                  *[I("icon", "bld", dt=0.1 * i, name="building", x=1210 + 120 * i, y=620, s=0.62,
                      o={"h": 300, "w": 100, "fill": "#f2b8c0", "win": "rgba(224,56,60,0.35)"}, enter="pop") for i in range(bld_k)],
                  I("text", "bld", dt=0.4, s=f"건물 {BUILDING_PCT}%", x=1450, y=760, size=88, color=RED, enter="slam"),
              ]},
              hook=True, hook_cue="land", cue={"land": f"{LAND_PCT}퍼센트와", "bld": f"{BUILDING_PCT}퍼센트가"}),
        pbeat(7.2, f"가맹점에서 받은 돈을 나눠 보면| 임대료 {RENT_EOK}억 달러, 로열티 {ROYALTY_EOK}억 달러.| 월세가 로열티의 *{RENT_X}배*입니다.",
              {"kind": "items", "trans": "slide", "items": [
                  I("line", 0, pts=[[520, 760], [1400, 760]], color=INK, width=5, enter="none"),
                  I("bar", "rent", x=760, y=760, w=230, h=round(480 * RENT_EOK / RENT_EOK), color=RED, val=f"{RENT_EOK}억 달러", label="임대료", vs=56, ls=50),
                  I("bar", "roy", x=1160, y=760, w=230, h=round(480 * ROYALTY_EOK / RENT_EOK), color=GOLD, val=f"{ROYALTY_EOK}억 달러",
                    label="로열티", vs=56, ls=50),
                  I("sticker", "x", s=f"×{RENT_X}", x=1600, y=380, size=150, rot=-0.08),
              ]},
              hook=True, hook_cue="x", mus="build1", cue={"rent": "임대료", "roy": "로열티", "x": f"{RENT_X}배입니다."}, quip=("x", f"{RENT_X}배!", 0.4)),
        pbeat(6.6, "이익으로 보면 더 극단적입니다.| 매장에서 나온 이익의 *약 90퍼센트*가| 가맹점 쪽에서 나옵니다.",
              {"kind": "items", "trans": "zoom", "items": [
                  I("icon", 0.05, name="moneybag", x=1600, y=420, s=1.3, enter="drop"),
                  I("text", 0.3, s="매장 이익, 어디서?", x=1600, y=660, size=56, font="hand", color=INK),
                  I("mcd_pie", "pct", x=860, y=440, r=260, hole=0.46, center="매장 이익", cs=50, hl=0, hlAt="fr", start=0.314,
                    parts=[{"v": 90, "color": RED, "label": "가맹점 쪽\n약 90%", "out": 110, "size": 56},
                           {"v": 10, "color": "#9fd3c7", "label": "직영\n약 10%", "out": 90}]),
              ]},
              cue={"pct": "약", "fr": "가맹점"}),
        pbeat(7.0, "가맹 계약은 보통 *20년*.| 계약이 끝나도 땅과 건물은 맥도날드가 쥐고,| 다음 점주를 고릅니다.",
              {"kind": "items", "trans": "slide", "items": [
                  I("text", 0.05, s="가맹 계약 기간", x=470, y=250, size=52, font="hand", color=GRAY),
                  I("num", "y20", v=20, v0=0, roll=0.9, suf="년", x=470, y=470, size=170, color=INK, enter="slam"),
                  I("icon", "keep", name="mcd_key", x=1000, y=420, s=1.0, enter="slam"),
                  I("text", "keep", dt=0.3, s="땅·건물은 본사", x=1000, y=580, size=52, font="hand", color=RED),
                  I("icon", 0.3, name="person", x=1560, y=440, s=1.1, out="next", leave="fly", fly="right"),
                  I("icon", "next", dt=0.2, name="person", x=1560, y=440, s=1.1, o={"fill": "rgba(95,138,75,0.3)"}, enter="drop"),
                  I("text", "next", dt=0.5, s="다음 점주", x=1560, y=640, size=50, font="hand", color=INK),
              ]},
              cue={"y20": "20년.", "keep": "땅과", "next": "다음"}),
        pbeat(5.0, f"이미 계약서에 정해진| 앞으로의 최소 임대료만 *{MIN_RENT_EOK}억 달러*입니다.",
              {"kind": "items", "bg": "desk", "trans": "drop", "items": [
                  *[I("card", 0.05 + 0.08 * i, x=860 + 14 * i, y=480 - 16 * i, w=760, h=440, rot=-0.04 + 0.02 * i, lines=True,
                      seed=80 + i, text=[], enter="drop") for i in range(5)],
                  I("text", 0.5, s="앞으로 받을 최소 임대료", x=920, y=300, size=56, font="hand", color=GRAY),
                  I("text", "min", s=f"{MIN_RENT_EOK}억 달러", x=920, y=480, size=150, color=RED, enter="slam"),
                  I("tag", "min", dt=0.6, x=1650, y=200, label="이미 계약된 돈", w=360, h=100, size=46),
              ]},
              hook=True, hook_cue="min", mus="build2", cue={"min": f"{MIN_RENT_EOK}억"}),
        pbeat(6.0, "1982년에는 시어스를 제치고| *세계 최대 소매용 부동산 주인*이 됐다는 기록도 있습니다.",
              {"kind": "items", "trans": "flash", "items": [
                  I("clip", 0.05, x=720, y=440, w=820, h=600, rot=-0.02, mast="1982", head="세계 최대\n소매 부동산 주인", sub="시어스를 제쳤다", hs=88,
                    seed=9),
                  I("icon", "top", name="medal", x=1450, y=420, s=1.6, enter="slam"),
                  I("text", "top", dt=0.5, s="출처: 존 F. 러브", x=1450, y=700, size=40, font="hand", color=GRAY),
                  I("text", "top", dt=0.6, s="《Behind the Arches》 1986", x=1450, y=760, size=40, font="hand", color=GRAY),
              ]},
              hook=True, hook_cue="top", mus="drop", mus_cue="top", cue={"top": "세계"}),
        pbeat(8.6, "2015년엔 부동산만 떼어 따로 상장하는| *리츠 분리*도 검토했지만, 하지 않았습니다.| 대신 직영점을 점주들에게 넘겨| 가맹 비율을 81퍼센트에서 약 95퍼센트로 올렸죠.",
              {"kind": "items", "trans": "slide", "items": [
                  I("icon", 0.1, name="mcd_deed", x=480, y=430, s=1.2, o={"title": "부동산만", "sub": "따로 상장?"}),
                  I("icon", "reit", name="zim_scissors", x=760, y=300, s=0.8, rot=-0.5, enter="pop"),
                  I("stamp", "no", s="안 함", x=700, y=660, r=100, rot=-0.16),
                  I("line", 0.2, pts=[[1150, 760], [1800, 760]], color=INK, width=5, enter="none"),
                  I("bar", "pct", x=1320, y=760, w=170, h=324, color="#c9b49a", val="81%", label="2015년", vs=56, ls=46),
                  I("bar", "pct", dt=0.6, x=1620, y=760, w=170, h=380, color=RED, val="약 95%", label="지금", vs=56, ls=46),
              ]},
              cue={"reit": "리츠", "no": "하지", "pct": "81퍼센트에서"}),
        pbeat(4.4, "장사는 점주에게 맡기고,| *땅은 끝까지 쥔* 겁니다.",
              {"kind": "items", "trans": "slide", "items": [
                  I("photo", 0.05, img="columbus", x=560, y=420, w=620, h=420, rot=-0.03, caption="장사는 점주가", print=True),
                  I("icon", "land", name="mcd_key", x=1360, y=380, s=1.4, enter="slam"),
                  I("text", "land", dt=0.3, s="땅은 끝까지 본사", x=1360, y=600, size=78, color=RED),
              ]},
              react="proud", cue={"land": "땅은"}),
        # ================================================================ 투자자의 눈
        pbeat(4.4, "그럼 맥도날드 주식을 사면,| 우리는 *무엇을 사는 걸까요*?",
              {"kind": "items", "trans": "page", "items": [
                  I("icon", 0.1, name="cert", x=760, y=440, s=1.7, o={"label": "맥도날드 주식", "w": 380, "h": 250}),
                  I("sticker", "what", s="?", x=1280, y=420, size=260, rot=0.1),
              ]},
              hook=True, hook_cue="what", mus="setup", chap="투자자의 눈 · 주식을 사면 *무엇*을 사나", cue={"what": "무엇을"}),
        pbeat(7.4, "햄버거 조리법이 아니라,| 전 세계 길목 땅의 *장기 임대 계약 묶음*입니다.| 여기에 브랜드 로열티가 붙어 있죠.",
              {"kind": "items", "trans": "zoom", "items": [
                  I("card", 0.05, x=440, y=300, w=520, h=180, rot=-0.04, s="햄버거 조리법", size=66, color=INK, seed=91),
                  I("line", "not", pts=[[220, 320], [660, 280]], color=RED, width=12, dur=0.3),
                  *[I("icon", "bundle", dt=0.1 * i, name="mcd_deed", x=900 + 130 * i, y=480 + (i % 2) * 30, s=0.62, rot=-0.18 + 0.07 * i,
                      o={"title": "임대 계약", "sub": "20년"}, enter="drop") for i in range(6)],
                  I("tag", "brand", x=1300, y=150, label="+ 브랜드 로열티", w=440, h=100, size=50),
              ]},
              cue={"not": "아니라,", "bundle": "장기", "brand": "브랜드"}),
        pbeat(5.6, "그래서 현금이 꾸준합니다.| 맥도날드는 *50년 연속* 배당을 줬고, 해마다 올렸습니다.",
              {"kind": "items", "trans": "slide", "items": [
                  I("line", 0.1, pts=[p for i in range(50) for p in ([420 + i * 22, 760 - i * 9], [442 + i * 22, 760 - i * 9])],
                    color=GREEN, width=8, dur=1.6),
                  I("text", 0.3, s="배당이 해마다 오름 (모양은 개념도)", x=760, y=820, size=40, font="hand", color=GRAY),
                  I("stamp", "fifty", s="50년", x=1580, y=300, r=120, rot=-0.14),
                  I("text", "fifty", dt=0.4, s="연속 지급·매년 인상", x=1580, y=500, size=54, font="hand", color=RED),
              ]},
              hook=True, hook_cue="fifty", cue={"fifty": "50년"}, quip=("fifty", "50년!", 0.5)),
        pbeat(7.0, "다만 함정도 있습니다.| 임대료는 상당 부분 점주 매출에 연동됩니다.| *손님이 줄면 집주인도 흔들리죠.*",
              {"kind": "items", "trans": "slide", "items": [
                  I("icon", 0.1, name="warn", x=430, y=380, s=1.3),
                  I("text", 0.3, s="함정", x=430, y=620, size=96, color=RED),
                  *[I("icon", 0.4 + 0.08 * i, name="person", x=820 + 130 * i, y=430, s=0.8, enter="pop",
                      **({"out": "fewer", "odt": 0.12 * i, "leave": "poof"} if i >= 2 else {})) for i in range(5)],
                  I("text", 0.6, s="손님", x=1080, y=600, size=48, font="hand", color=GRAY),
                  I("icon", 0.5, name="mcd_key", x=1700, y=430, s=0.9),
                  I("text", 0.7, s="집주인 (맥도날드)", x=1690, y=600, size=48, font="hand", color=GRAY),
              ]},
              mus="tension", react="think", cue={"fewer": "손님이", "shake": "흔들리죠."}, shake=[("shake", 0.8)]),
        pbeat(7.4, "실제로 맥도날드는 2036년까지| 임대료 감면과 투자 지원으로| 점주들에게 *약 85억 달러*를 쓰겠다고 밝혔습니다.",
              {"kind": "items", "trans": "slide", "items": [
                  I("text", 0.2, s="2026년 9월 인베스터 데이 발표", x=1400, y=180, size=40, font="hand", color=GRAY),
                  I("card", "relief", x=600, y=440, w=660, h=320, rot=-0.03, fill="#fff4c8", seed=95, text=[
                      {"s": "임대료 감면", "y": -40, "size": 76, "font": "serif", "color": RED},
                      {"s": "+ 투자 지원", "y": 56, "size": 56, "font": "hand", "color": INK}]),
                  I("text", "amt", s="약 85억 달러", x=1400, y=450, size=130, color=RED, enter="slam"),
                  I("tag", "amt", dt=0.5, x=1400, y=560, label="2036년까지", w=320, h=100, size=46),
              ]},
              hook=True, hook_cue="amt", cue={"relief": "임대료", "amt": "약"}),
        # ================================================================ 정리 · 댓글
        pbeat(5.0, "정리하면 맥도날드는| 햄버거로 손님을 부르고,| *땅으로 돈을 법니다.*",
              {"kind": "items", "trans": "drop", "items": [
                  I("icon", "call", name="mcd_burger", x=520, y=380, s=1.2),
                  *[I("icon", "call", dt=0.3 + 0.1 * i, name="person", x=400 + 120 * i, y=660, s=0.6, enter="pop") for i in range(3)],
                  I("text", "call", dt=0.6, s="손님을 부르는 미끼", x=520, y=820, size=48, font="hand", color=GRAY),
                  I("icon", "land", name="mcd_lot", x=1360, y=640, s=1.4, o={"label": "본업"}),
                  I("icon", "land", dt=0.3, name="coins", x=1360, y=420, s=1.0, o={"n": 6}, enter="slam"),
              ]},
              hook=True, hook_cue="land", chap="정리", cue={"call": "햄버거로", "land": "땅으로"}),
        pbeat(6.4, "A는 맥도날드는 부동산 회사다.| B는 그래도 결국 햄버거 회사다.| 댓글로 골라 주세요!",
              {"kind": "items", "dark": True, "trans": "drop", "items": [
                  I("text", 0.05, s="맥도날드는?", x=960, y=150, size=90, color=CHALK),
                  I("card", "a", x=560, y=460, w=620, h=400, rot=-0.03, seed=97, text=[
                      {"s": "A", "y": -90, "size": 120, "font": "hand", "color": RED},
                      {"s": "부동산 회사", "y": 60, "size": 76, "font": "serif", "color": INK}]),
                  I("icon", "a", dt=0.4, name="mcd_key", x=720, y=610, s=0.5, rot=-0.2),
                  I("card", "b", x=1360, y=460, w=620, h=400, rot=0.03, seed=98, text=[
                      {"s": "B", "y": -90, "size": 120, "font": "hand", "color": RED},
                      {"s": "햄버거 회사", "y": 60, "size": 76, "font": "serif", "color": INK}]),
                  I("icon", "b", dt=0.4, name="mcd_burger", x=1520, y=620, s=0.35),
                  I("text", "c", s="댓글로 A, B 골라 주세요!", x=960, y=790, size=66, font="hand", color=YEL),
              ]},
              mus="outro", react="point", cue={"a": "A는", "b": "B는", "c": "댓글로"}),
    ]
    yt_title = "맥도날드가 햄버거를 파는 진짜 이유"
    desc = (
        f"맥도날드는 지난해 가맹점주들에게 임대료로 {RENT_EOK}억 달러를 받았습니다. 직영 매장에서 햄버거를 직접 팔아 올린 매출({company_eok}억 달러)보다 많습니다.\n"
        "1950년대 밀크셰이크 기계 외판원 레이 크록과 재무 담당 해리 소넨본이 만든 '땅을 쥐는 프랜차이즈'의 숨은 비밀 3가지, "
        "그리고 맥도날드 주식을 산다는 게 실제로 무엇을 사는 것인지 정리했습니다.\n\n"
        "A는 맥도날드는 부동산 회사다, B는 그래도 햄버거 회사다. A vs B? 댓글로 골라 주세요.\n\n"
        "자료 (확인한 숫자)\n"
        f"- McDonald's 2025 회계연도 Form 10-K (2026년 2월 제출): 임대료 104.42억 달러, 로열티 60.18억 달러, 가입비 0.88억 달러, "
        f"직영 매장 매출 96.90억 달러, 총매출 268.85억 달러, 매장 {STORES:,}개(약 {FR_PCT}% 가맹), 연결 시장 기준 땅 약 {LAND_PCT}%·건물 약 {BUILDING_PCT}% 소유, "
        "가맹 마진이 매장 마진의 약 90%, 가맹 계약 보통 20년·계약이 끝나도 땅과 건물은 회사가 통제, "
        f"앞으로의 최소 임대료 314.51억 달러(영상에서는 약 {MIN_RENT_EOK}억 달러), 50년 연속 배당 지급·매년 인상, 전 세계 매장 매출 1,394억 달러\n"
        "- McDonald's 인베스터 데이 보도자료 (2026년 9월 23일, SEC 8-K): 2036년까지 임대료 감면·투자 지원 약 85억 달러\n"
        "- McDonald's 8-K (2015년 11월 10일): 부동산 분리 상장(리츠) 추진하지 않기로 결정, 당시 가맹 비율 81%에서 약 95% 목표\n"
        "- McDonald's 공식 연혁: 1954년 52세 크록 방문, 1955년 4월 15일 데스플레인스 1호점, 1961년 270만 달러에 형제 지분 인수\n"
        "- 레이 크록 《Grinding It Out》(1977): 멀티믹서 8대·한 번에 셰이크 40잔, \"This was the beginning of real income for McDonald's\", "
        "원조 가게를 넘기지 않자 \"What a goddam rotten trick!\"\n"
        "- Forbes Greatest Business Stories of All Time (Wiley, 1996) · Restaurant Finance Monitor · 리사 나폴리 팩트체크: 가맹비 950달러, 매출의 1.9%"
        "(형제 0.5%, 크록 1.4%), 첫날 매출 366.12달러, 1960년 회사 이익 15만 9천 달러(존 F. 러브 인용), 웃돈 20%에서 40%, "
        "고정 월세와 매출 비율 중 큰 쪽, 대학 기금 등에서 빌린 인수 자금(이자는 매출의 일정 비율)\n"
        "- 존 F. 러브 《McDonald's: Behind the Arches》(1986): 1956년 프랜차이즈 리얼티 설립(일부 자료는 1957년), 소넨본 발언 원문, "
        "\"Look for schools, church steeples, and new houses\", 1982년 시어스를 제치고 세계 최대 소매용 부동산 소유주\n"
        "- 콘래드 코택 〈Rituals at McDonald's〉: 크록이 비행기를 빌려 매장 후보지를 살핌\n"
        "- CBS News (2017) 〈The real Founder〉: 리처드 맥도날드의 손자가 '악수로 약속한 0.5% 로열티' 주장\n"
        "- 사진: 미국 의회도서관 캐럴 하이스미스 기록, 존 마골리스 로드사이드 아메리카 기록 (모두 이용 제한 없음)\n\n"
        "주의\n"
        "- 소넨본 발언은 러브(1986) 원문 \"We are not basically in the food business. We are in the real estate business.\"를 옮긴 것입니다 "
        "(인터넷에 도는 'technically' 문장은 원문과 다릅니다).\n"
        f"- '악수로 약속한 0.5% 로열티'는 맥도날드 형제 가족의 주장이며 문서 증거는 없습니다. 1년에 약 7억 달러는 2025년 전 세계 매장 매출 "
        f"1,394억 달러에 0.5%를 곱한 가정 계산입니다.\n"
        "- 1960년 이익 15만 9천 달러는 Forbes(Wiley, 1996)가 존 F. 러브를 인용한 숫자입니다.\n"
        "- 땅·건물 소유 비율은 본사 연결 시장(consolidated markets) 기준입니다.\n"
        "- 배당 계단 그림은 '해마다 올랐다'는 모양을 보여 주는 개념도이며 실제 금액 그래프가 아닙니다.\n"
        "- 이 영상은 투자 권유가 아니며, 투자 판단의 책임은 본인에게 있습니다.\n\n"
        "#맥도날드 #부동산 #레이크록 #프랜차이즈 #배당주 #미국주식 #경제다큐 #경제상식"
    )
    return {"key": "mcd", "file": "KR_long_01_mcd", "yt_title": yt_title, "desc": desc,
            "title": [f"월세만 *{RENT_EOK}억 달러*", "맥도날드의 *숨은 비밀 3가지*"],
            "images": {"store": "assets/img/mcd_capegirardeau.jpg", "neon": "assets/img/mcd_neon.jpg",
                       "sign500": "assets/img/mcd_speedee.jpg", "desplaines": "assets/img/mcd_desplaines.jpg",
                       "billboard": "assets/img/mcd_billboard.jpg", "columbus": "assets/img/mcd_columbus.jpg"},
            "geo": "assets/geo/world.json", "beats": beats, "mood": "paper", "style": "collage",
            "size": [1920, 1080], "page": 30, "hook_gap": 25, "crf": 20, "workers": 3,
            "voice": VOICE, "tempo": TEMPO, "edge_voice": "ko-KR-HyunsuMultilingualNeural", "edge_rate": "+15%"}


EPISODE = {"mcd": mcd}
