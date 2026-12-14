"""버핏 쇼츠 2편 — '12.5센트(8분의 1달러)에 욱해서 산 방직 회사가 시가총액 1조 달러' (세로 1080×1920, 약 1분, 지폐 판 장면 종류).
2026-11-15 사용자: "버핏 쇼츠를 한 편으로 끝내지 말고 2~3편으로". 1편(buffett_short) = 플로트 238조 원 · 2편 = 버크셔의 시작 · 3편 = 위기와 양동이.

사실 근거 (scratchpad/buffett/facts.md, 롱폼 대본 eps/_bf_script.py 와 같음):
  F24 1962년 12월 첫 매수 주당 7.50달러, '한 모금 남은 꽁초' (2014 서한 p.24)
  F25 1964.5.6 스탠턴 공개매수: 약속 11.50 → 실제 11.375달러(8분의 1달러 차), "monumentally stupid decision", 더 사들임 (2014 서한 p.24)
  F26 1965년 5월 초 이사회에서 경영권, 스탠턴은 자리를 잃음 (2014 서한 p.25)
  F27 "내가 산 가장 멍청한 주식은 버크셔 … $200 billion" (CNBC 2010.10.18 인터뷰 — 보도)
  F37~F39 1967년 초 내셔널 인뎀니티 860만 달러 · 15분 만의 거래 · 변호사·감사 없음 · 1967.2.22 두 쪽 편지 계약 (2014 서한·2014 연차보고서)
  F73·F88 시가총액 1조 달러 첫 돌파 2024.8.28(장중) · 2026.10.30 약 1.255조 달러
쇼츠 규칙: 0초 가장 센 숫자 · 10초 안 훅 3번 · 20초마다 훅 · 55~65초 · 끝은 댓글 A/B · 이모지 없음 · 화면 출처 글 없음(설명란에만).
"""

from __future__ import annotations

import math

from ..paper import pbeat
from ._bf_assets import DOWNLOAD, FILM_VF, FILMS, FOOTAGE, IMAGES
from ._bf_kit import GOLD, GOLDT, LIGHT, ch, tankfill
from ._kit import I
from .buffett_short import DY, B, N, bg, tag, txt

YT = "12.5센트에 욱해서 산 회사가 1조 달러로, 버핏 최악의 결정이 만든 반전"
SOFT = "#cfc9bb"
REDT = "#d0655b"


def beats():
    S = []
    BAND = dict(x=540, y=335, w=1080, h=680)                       # 세로 화면의 가로 사진·영상 띠 (위 제목과 겹치지 않게)
    # 0초 — 포스터: '1조 달러' 가 첫 프레임부터 + '12.5센트'
    S.append(B("*12.5센트* 때문에 산 회사가,| 지금 시가총액 *1조 달러*.", [
        txt(0, "8분의 1달러 = 12.5센트", 540, 90, size=56, color=GOLDT),
        txt(0, "지금 시가총액", 540, 330, size=58, color=SOFT),
        txt(0, "1조 달러", 540, 560, size=210, color=GOLDT, enter="big", **{"from": 1.15}),
        I("mint_coins3d", 0, x=540, y=890, w=760, h=170, n=160, r=2.0, zoom=1.1, grow=[0.2, 6.0], full=0.4, rain=[[0.3, 9, 3]], seed=12, **N),
    ], set="poster", poster={"x": 540, "y": 1150, "R": 440}, group="open", hook=True))
    S.append(B("버핏 스스로는 이걸| *2,000억 달러짜리 실수*라고 불렀죠.", [
        txt("mis", "버핏 본인의 평가 · 2010", 540, 650, size=40, color=SOFT),
        I("mint_rstamp", "mis", x=540, y=745, rot=-0.05, s="2,000억 달러짜리 실수", size=56, back="rgba(233,223,196,0.92)", enter="slam"),
    ], set="poster", poster={"x": 540, "y": 1150, "R": 440}, group="open", hook=True, cue={"mis": "2,000억"}))
    # 1962 — 밀착 인화지: 방직 공장 사진 4장 + 빨간 동그라미 + 꼬리표 '주당 7달러 50센트'
    S.append(B("1962년, 버핏은 기울어 가던 방직 회사 주식을| 주당 *7달러 50센트*에 샀습니다.", [
        I("mint_contact", 0, x=540, y=400, frames=[{"img": "bf_adams1911"}, {"img": "bf_nb_outside"}, {"img": "bf_nb_enter"}, {"clip": "bf_loom2", "frame": 119}],
          cols=2, cw=460, ch=300, gx=30, gy=60),
        I("mint_scrawl", "mill", x=785, y=220, rx=250, ry=170, rot=-0.05, seed=4),
        I("mint_mtag", "px", x=440, y=870, w=620, h=170, rot=-0.04, s="1962 · 주당 $7.50", size=56, enter="pop"),
    ], set="lighttable", hook=True, cue={"mill": "방직", "px": "7달러"}))
    # 꽁초 — 앞면(증권 종이) + 펜으로 그린 꽁초
    S.append(B("회사 재산에 비하면 헐값.| 버핏은 한 모금 남은 꽁초라고 불렀어요.", [
        bg(9),
        txt(0.2, "회사 재산에 비하면 헐값", 540, 160, size=52),
        ch(0.3, [[(170, 420), (760, 420), (760, 520), (170, 520), (170, 420)], [(760, 420), (850, 420), (850, 520), (760, 520)]], draw=1.0, color=LIGHT, width=5),
        ch(0.8, [[(862, 470), (905, 470)]], draw=0.3, color="#d0655b", width=7),
        ch("cig", [[(900, 420), (880, 360), (912, 300), (884, 240), (918, 180)]], draw=1.4, color="#a7a296", width=3),
        txt("cig", "한 모금 남은 꽁초", 540, 760, size=86, color=GOLDT, enter="pop"),
    ], cue={"cig": "한"}))
    # 1964 — 원본 기록: 공장 입구(1941) 띠 + 1955년 신문(스탠턴 이름에 동그라미) + 이름 쪽지 + '$11.50 약속'
    S.append(B("1964년, 경영자 스탠턴과| 주당 *11달러 50센트*에 되팔기로 약속하죠.", [
        I("mint_raw", 0, img="bf_nb_enter", zoom=[1.1, 1.16], fx=0.5, fy=0.5, kb=9, vig=0.45, **BAND),
        I("mint_print", 0.2, img="bf_news_19550213_textile_disaster", x=330, y=420, w=520, h=386, border=12, rot=-0.035, grade="sepia(0.2) contrast(1.08)", enter="drop"),
        I("mint_scrawl", "ss", x=330 + (0.56 - 0.5) * 520, y=420 + (0.845 - 0.5) * 386, rx=84, ry=32, rot=-0.035, width=6, seed=6),
        I("mint_note", "ss", x=790, y=150, w=470, h=190, pad=28, rot=0.02, lines=[
            {"s": "경영자", "size": 30, "weight": 600, "color": "#6a5a40", "gap": 0.25}, {"s": "시버리 스탠턴", "size": 54, "weight": 800}], enter="fade"),
        I("mint_mtag", "px", x=740, y=840, w=480, h=190, rot=-0.05, s="$11.50", size=84, sub="되팔기로 약속", subSize=32, enter="pop"),
    ], set="photo", cue={"ss": "스탠턴과", "px": "11달러"}))
    # 확대경 — 1964.5.6 매수 제안서 '$11.375' + 메모
    S.append(B("그런데 날아온 편지엔| *11달러 37.5센트*.| 딱 8분의 1달러가 모자랐죠.", [
        I("mint_loupe", 0, img="bf_doc_tender", x=540, y=300, w=1160, h=1100, scale=2.0, u=0.177, v=0.655, band=90, blur=10, hl=[0.058, 0.612, 0.333, 0.699], hlt="m"),
        I("mint_grad", 0, x=540, y=-150, w=1240, h=560, dir="down", stops=[[0, "rgba(236,227,204,0.97)"], [0.6, "rgba(236,227,204,0.88)"], [1, "rgba(236,227,204,0)"]]),
        I("mint_lens", "m", img="bf_doc_tender", u=0.125, v=0.655, span=0.1, r=190, x=356, y=300, paper="#ece3cc", enter="pop"),
        I("mint_note", 0.3, x=540, y=740, w=900, h=250, pad=34, rot=-0.015, lines=[
            {"s": "약속: 11달러 50센트", "size": 42, "strike": True},
            {"s": "실제: 11달러 37.5센트", "size": 52, "color": "#b0362a"},
            {"s": "8분의 1달러 모자람", "size": 40}]),
    ], set="loupe", cue={"m": "11달러"}))
    # 금고 — 1835년 직조 공장 판화 금색 음각 + '팔지 않았다' + 동전이 쌓임
    S.append(B("화가 난 버핏, 팔지 않았습니다.| 오히려 주식을 쓸어 담았죠.", [
        I("mint_beam", 0, x=540, y=330, top=170, bot=820, h=1100, a=0.22, fin=0.3, **N),
        I("mint_etch", 0, img="bf_eng_mill_01", x=540, y=300, w=1000, crop=[0.0, 0.0, 1.0, 1.0], ink="ochre", zoom=[1.0, 1.05], fin=1.0, feather=0.1),
        txt("no", "팔지 않았다", 540, 140, size=96, color=GOLDT, enter="pop"),
        I("mint_coins3d", "buy", x=540, y=800, w=720, h=280, n=220, r=2.0, zoom=1.1, grow=[0.2, 4.5], full=0.05, rain=[[0.2, 6, 5]], seed=21, **N),
        txt("buy", "오히려 쓸어 담음", 540, 655, size=56, dt=0.2),
    ], set="vault", hook=True, cue={"no": "팔지", "buy": "쓸어"}))
    # 펠트 — 1965.5 경영권 · 스탠턴 자리를 잃음
    S.append(B("1965년 5월, 회사를 통째로 손에 넣고| 스탠턴은 자리를 잃었습니다.", [
        I("mint_plate", "ctl", s="버크셔 해서웨이", x=540, y=200, sub="1965.5 · 경영권", size=66),
        I("mint_note", 0.2, x=540, y=540, w=720, h=230, pad=34, rot=-0.02, lines=[
            {"s": "경영자", "size": 34, "weight": 600, "color": "#6a5a40", "gap": 0.3}, {"s": "시버리 스탠턴", "size": 74, "weight": 800}]),
        I("mint_rstamp", "lost", x=700, y=760, rot=-0.08, s="자리를 잃음", size=60, back="rgba(233,223,196,0.92)", enter="slam"),
    ], set="felt", cue={"ctl": "1965년", "lost": "스탠턴은"}))
    # 원본 기록 — 밤의 방직 공장(1941) + '엄청나게 멍청한 결정'
    S.append(B("근데 그 회사는 기울어 가는 방직 공장.| 버핏은 훗날| *엄청나게 멍청한 결정*이었다고 적었어요.", [
        I("mint_raw", 0, img="bf_nb_night", zoom=[1.12, 1.18], fx=0.5, fy=0.42, kb=9, vig=0.45, **BAND),
        txt(0.3, "뉴베드퍼드 방직 공장의 밤 · 1941", 540, 40, size=36),
        txt("stu", "“엄청나게", 540, 790, size=76, enter="pop"),
        txt("stu", "멍청한 결정”", 540, 885, size=76, dt=0.15, enter="pop"),
    ], set="photo", cue={"stu": "엄청나게"}))
    # 반전 — 컬러 사진: 오늘의 오마하 올드마켓 + 1967 보험 회사 주인
    S.append(B("반전은 2년 뒤.| 1967년, 오마하의 보험 회사 주인이 버핏을 찾아옵니다.", [
        I("mint_raw", 0, img="bf_omaha_market", zoom=[1.02, 1.08], fx=0.5, fy=0.55, grade="saturate(0.9) contrast(1.04)", vig=0.35, grainA=0.06, **BAND),
        txt(0.3, "네브래스카 오마하 (오늘)", 540, 40, size=36),
        txt(0, "반전은 2년 뒤", 540, 760, size=64, color=GOLDT),
        I("mint_note", "ring", x=540, y=870, w=760, h=150, pad=26, rot=-0.015, lines=[{"s": "1967 · 보험 회사 주인 잭 링월트", "size": 44, "weight": 800}], enter="fade"),
    ], set="color", hook=True, cue={"ring": "보험"}))
    # 책상 — 두 쪽짜리 편지 · 860만 달러 · 15분 · 변호사 없음
    S.append(B("15분 만에 거래 끝.| 계약서는 두 쪽짜리 편지 한 장,| 값은 *860만 달러*.", [
        I("mint_blotter", 0, x=540, y=470, w=1010, h=930),
        I("mint_page", 0, x=420, y=330, w=600, h=500, rot=0.06, lines=0, pageno="2 / 2"),
        I("mint_page", 0, img="bf_doc_1967", x=380, y=300, w=600, h=520, rot=-0.04, pageno="1 / 2"),
        I("mint_clipm", 0, x=150, y=70, rot=0.05),
        I("mint_mtag", "won", x=800, y=420, w=330, h=180, rot=-0.12, s="860만", size=62, sub="달러 · 1967", subSize=30, enter="slap"),
        I("mint_card", "m15", x=540, y=790, w=900, h=230, lh=68, size=44, rot=0.015, lines=[
            {"s": "15분 만에 거래 끝", "mark": "v"}, {"s": "변호사·회계 감사 — 없음", "mark": "x", "t": "letter"}], enter="fade"),
    ], set="desk", cue={"m15": "15분", "letter": "계약서는", "won": "860만"}))
    # 앞면 — 방직 회사 돈 → 보험 회사 = 보험료가 고이는 통 (플로트의 시작)
    S.append(B("방직 회사 돈으로 산 이 보험 회사가| 보험료가 고이는 돈 통,| *플로트*의 시작이었죠.", [
        bg(13),
        txt(0.2, "방직 회사 돈 → 보험 회사", 540, 90, size=52),
        tankfill(0, 540, 520, 520, 400, level=(0.3, 0.75), lt=(0.4, 5.0), srcs=[(-380, -360, 0.4), (-130, -360, 0.7), (130, -360, 1.0), (380, -360, 1.3)], rate=16, fin=0.3),
        tag("fl", "보험료가 고이는 통 = 플로트", 540, 900, size=44, tone="ochre"),
    ], cue={"fl": "플로트의"}))
    # 전광판 — 그 꽁초 회사 = 버크셔 해서웨이 · 시가총액 1조 달러+
    RISE = [[i / 23, 0.92 - 0.84 * (i / 23) ** 1.7 + 0.03 * math.sin(i * 1.4)] for i in range(24)]
    S.append(B("그 꽁초 회사가 바로| 지금의 버크셔 해서웨이.| 시가총액 *1조 달러*가 넘습니다.", [
        I("mint_raw", 0, img="bf_nyse61", grade="blur(5px) brightness(0.32) sepia(0.4)", grain=False, vig=0.5, media=False, x=540, y=515, w=1160, h=2040),
        I("mint_board", 0, x=540, y=430, w=1000, h=760, rule=[-430, -205, 860], rows=[
            {"s": "그 꽁초 회사", "x": -430, "y": -235, "size": 44, "color": "#ffb341"},
            {"s": "버크셔 해서웨이", "x": -430, "y": -100, "size": 66, "t": "brk"},
            {"s": "시가총액", "x": -430, "y": 40, "size": 52, "color": "#ffb341", "t": "cap"},
            {"s": "1조 달러+", "x": -430, "y": 170, "size": 96, "color": "#5cff7a", "glow": "rgba(80,255,120,0.7)", "t": "cap"}],
          spark={"pts": RISE, "x": 80, "y": 30, "w": 330, "h": 300, "t": "cap", "draw": 1.4, "color": "#5cff7a", "glow": "rgba(80,255,120,0.8)", "r": 6}),
        I("mint_tape", 0, x=540, y=900, w=1300, rot=-0.03, s="BRK ▲ ··· 버크셔 해서웨이 ··· BRK ▲ ··· 1조 달러+ ···", speed=70),
    ], set="board", hook=True, cue={"brk": "버크셔", "cap": "시가총액"}))
    # 끝 — 포스터(첫 화면으로 돌아옴): A/B
    S.append(B("12.5센트에 욱해서 산 회사.| A, 엄청나게 멍청한 결정.| B, 신의 한 수.| 댓글로 골라 주세요.", [
        txt(0.1, "그래서, 이 결정은", 540, 80, size=58, color=GOLDT),
        I("mint_note", "a", x=540, y=250, w=900, h=150, pad=30, rot=-0.015, lines=[{"s": "A · 엄청나게 멍청한 결정", "size": 58, "weight": 800}], enter="pop"),
        I("mint_note", "b", x=540, y=440, w=900, h=150, pad=30, rot=0.015, lines=[{"s": "B · 신의 한 수", "size": 62, "weight": 800, "color": "#9a5e10"}], enter="pop"),
        I("mint_coins3d", 0, x=540, y=760, w=820, h=260, n=220, r=2.2, zoom=1.15, grow=[0, 0.1], full=1.0, rain=[[0, 12, 3]], seed=14, **N),
        txt("c", "댓글로 골라 주세요", 540, 935, size=48),
    ], set="poster", poster={"x": 540, "y": 1150, "R": 440}, hook=True, cue={"a": "A,", "b": "B,", "c": "댓글로"}))
    for _cap, vis, _kw in S:                                       # 세로 지폐 판: 그림 칸(0~960)을 화면 y 445~1405 로 내림
        for it in vis["items"]:
            if it.get("type") == "nx_draw" and it.get("paths"):
                it["paths"] = [[[x, y + DY] for x, y in path] for path in it["paths"]]
            elif isinstance(it.get("y"), (int, float)):
                it["y"] = it["y"] + DY
    SMUS = {0: "setup", 2: "build1", 5: "tension", 8: "elegy", 9: "build2", 12: "grand", 13: "outro"}   # 누아르 변주 판
    for k, (_c, _v, kw) in enumerate(S):
        kw.pop("mus", None)
        if k in SMUS:
            kw["mus"] = SMUS[k]
    out = []
    for cap, vis, kw in S:
        cue = kw.pop("cue", None)
        meta = dict(kw)
        if cue:
            meta["cue"] = cue
        out.append(pbeat(5, cap, vis, **meta))
    return out


def buffett_short2() -> dict:
    desc = "\n".join([
        "1962년 워런 버핏은 기울어 가던 방직 회사 주식을 주당 7달러 50센트에 샀습니다. 1964년 경영자 스탠턴과 11달러 50센트에 되팔기로 했는데,",
        "날아온 매수 제안서엔 11달러 37.5센트. 8분의 1달러(12.5센트)가 모자랐습니다. 화가 난 버핏은 오히려 회사를 통째로 사들였고,",
        "훗날 이 결정을 '엄청나게 멍청한 결정'이라고 적었습니다. 그런데 2년 뒤 이 회사 돈으로 산 보험 회사가 플로트의 시작이 됐고,",
        "그 꽁초 회사가 지금 시가총액 1조 달러가 넘는 버크셔 해서웨이입니다.",
        "",
        "A 엄청나게 멍청한 결정 vs B 신의 한 수 — 댓글로 골라 주세요.",
        "",
        "[출처]",
        "- 버크셔 해서웨이 2014년 주주 서한 'Berkshire – Past, Present and Future' pp.24–25 (1962년 주당 7.50달러·꽁초, 1964.5.6 매수 제안 11.375달러와 11.50달러 약속, 'monumentally stupid decision', 1965년 5월 경영권) · p.8 (15분 만의 거래, 변호사·감사 없음)",
        "- 버크셔 해서웨이 2014년 연차보고서 pp.128–129 (1967.2.22 내셔널 인뎀니티 두 쪽 편지 계약) · 1977·2014 서한 (인수가 약 860만 달러)",
        "- CNBC 2010.10.18 'Warren Buffett: Buying Berkshire Hathaway Was $200 Billion Blunder' (버핏 인터뷰)",
        "- 시가총액: 2024.8.28 첫 1조 달러 돌파(NBC·CNBC 보도), 2026.10.30 약 1.25조 달러",
        "- 사진: 잭 델러노 1941 뉴베드퍼드 방직 공장(FSA/OWI), 루이스 하인 1911(애덤스 방직 공장), 캐럴 하이스미스(오늘의 오마하), 토머스 오핼러런 1961 뉴욕 증권거래소 — 미국 의회도서관(이용 제한 없음)",
        "- 그림·영상·신문: 토머스 앨럼 〈역직기로 짜는 공장〉 1835(의회도서관) · 'How Textile Mills Are Modernizing' 1948(Prelinger Archives) · 〈Sunday Star〉 1955.2.13 (Chronicling America) — 퍼블릭 도메인",
        "- 다시 짠 화면: 서한·계약 편지 인용(원문 문장 다시 조판) · 시세판",
        "- 효과음·장소 소리: OpenGameArt·USC 영화 효과음 보관소 (CC0)",
        "",
        "이 영상은 정보 제공용이며 투자 권유가 아닙니다.",
        "",
        "#shorts #워런버핏 #버크셔해서웨이 #가치투자 #주식 #경제",
    ])
    from ._mint_back import strip_src
    bs = beats()
    strip_src(bs)                                                   # 화면 출처 글 없음 (설명란에만)
    clips = sorted(({it.get("clip") for b in bs for it in b["vis"].get("items", []) if it.get("clip")}
                    | {f.get("clip") for b in bs for it in b["vis"].get("items", []) for f in (it.get("frames") or []) if isinstance(f, dict)}) - {None})
    return {"key": "buffett_short2", "look": "mint", "file": "ECON_01s2_buffett_berkshire_short", "yt_title": YT, "desc": desc,
            "title": ["12.5센트에 욱해서 산", "회사가 *1조 달러*"], "beats": bs, "images": IMAGES, "size": [1080, 1920], "style": "collage",
            "mood": "mintnoir", "music_vary": True, "footage": clips, "film_fps": 30,
            "voice": "tc_68257f68bc6e3c161ab5078d", "tts_legacy": False, "tempo": 1.15, "mascot": False,
            "hook_gap": 21, "outro": 1.2, "crf": 20, "tc_silence": 140, "jcut": 0.15, "mix": {"phone_db": 9.0, "min_lu": 8.0},
            "nine": False, "qa": True, "r85": False,
            "assets": {"films": FILMS, "footage": FOOTAGE, "images": DOWNLOAD, "film_vf": FILM_VF}}


EPISODE = {"buffett_short2": buffett_short2}
