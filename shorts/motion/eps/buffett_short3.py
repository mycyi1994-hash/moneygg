"""경제 롱폼 1편 '버핏의 플로트'의 쇼츠 3편 (세로 1080×1920, 약 1분, 지폐 판화 판 · 장면 종류) — 2026-11-15 사용자 "버핏 쇼츠 2~3편으로 끝내자".

주제: 9·11로 세전 약 24억 달러를 잃고 '노아의 규칙'을 배운 버핏, 2008년엔 3주 만에 156억 달러를 쏟아부었다.
사실 = 롱폼 사실표(scratchpad/buffett/facts.md): F55~F57(제너럴 리·9·11 세전 약 24억 달러·노아의 규칙, 2001 서한·연차보고서) ·
F62·F65(골드만삭스 50억 달러 우선주·배당 10%, 2008.9.23 · 3주 동안 156억 달러·현금 = 산소, 2008 서한) · F66(2011 128억 달러 조기 상환·세전 연 12억 달러) ·
F67(2009 서한 '금비가 내리면 골무가 아니라 양동이').
쇼츠 규칙(CLAUDE.md): 0초 가장 센 숫자 · 10초 안 훅 3번 · 20초마다 훅 · 55~65초 · 끝은 댓글 A/B · 이모지 없음 · 9·11 은 날짜와 숫자만(사진·불·건물 없음).
화면 = 장면 종류(vis.set) 금고 → 포스터 → 금고 → 앞면 → 펠트 → 금고 → 확대경 → 책상 → 전광판 → 펠트 → 장부 → 금고 → 책상 → 금고(A/B).
"""

from __future__ import annotations

import math

from ..paper import pbeat
from ._bf_assets import DOWNLOAD, FILM_VF, FILMS, FOOTAGE, IMAGES
from ._bf_kit import GOLD, IVORY, RED, ch, cross, tankfill
from ._kit import I
from ._oa_nx import rain
from .buffett_short import DY, LIGHT, B, N, txt

GOLDT, SOFT, REDB = "#e8c75a", "#cfc9bb", "#e0604e"
YT = "9·11로 24억 달러 잃은 버핏, 2008년엔 3주 만에 156억 달러를 쏟아부었다"
FULL = dict(x=540, y=515, w=1160, h=2040)                         # 세로 화면 가득 (내린 뒤 화면 가운데 960)


def beats():
    S = []
    # 0초 — 금고: 빛줄기 아래 쏟아지는 3D 동전 + '156억 달러' (가장 센 숫자부터)
    S.append(B("3주 만에 *156억 달러*.| 모두가 현금을 찾던 2008년,| 버핏이 쏟아부은 돈입니다.", [
        I("mint_beam", 0, x=540, y=330, top=170, bot=820, h=1100, a=0.26, fin=0.05, **N),
        I("mint_coins3d", 0, x=540, y=660, w=860, h=600, n=300, r=2.4, zoom=1.15, grow=[0.1, 5.0], full=0.35, rain=[[0.0, 9, 5]], seed=15, **N),
        txt(0, "156억 달러", 540, 150, size=150, color=GOLDT, enter="big", **{"from": 1.15}),
        txt(0.4, "2008 · 3주 만에", 540, 250, size=46, color=SOFT),
    ], set="vault", hook=True))
    # 포스터 — 7년 전엔 반대로 약 24억 달러 손실
    S.append(B("그런데 7년 전엔| 반대로 *24억 달러*를 잃었습니다.", [
        txt(0, "7년 전", 540, 120, size=60, color=GOLDT),
        txt(0.1, "약 24억 달러", 540, 420, size=140, color=REDB, enter="pop"),   # 장면 시작부터 (훅 구간에 빈 화면 2초 없게)
        I("mint_rstamp", "loss", x=540, y=620, rot=-0.06, s="손실", size=80, back="rgba(233,223,196,0.92)", enter="slam", dt=0.3),
    ], set="poster", poster={"x": 540, "y": 1180, "R": 420}, hook=True, cue={"loss": "24억"}))
    # 금고 — 2001.9.11 (날짜와 숫자만)
    S.append(B("2001년 9월 11일 테러.| 버크셔 보험 회사들의 세전 손실이었죠.", [
        I("mint_beam", 0, x=540, y=300, top=170, bot=760, h=1000, a=0.18, fin=0.4, **N),
        txt(0, "2001.9.11", 540, 330, size=130, color=LIGHT),
        txt(0.4, "버크셔의 보험 회사들", 540, 470, size=48, color=SOFT),
        txt("pre", "세전 약 24억 달러 손실", 540, 610, size=64, color=REDB, enter="pop"),
    ], set="vault", hook=True, cue={"pre": "세전"}))
    # 앞면(증권 종이) — 제너럴 리: 큰 재난 위험을 보험료에 매기지 않음
    S.append(B("자회사 제너럴 리가| 큰 재난 위험을 보험료에 제대로 매기지 않은 겁니다.", [
        I("mint_etch", 0, img="bf_eng_umbrella_02", x=300, y=470, w=440, zoom=[1.0, 1.05], fin=0.9),
        I("mint_plate", 0.2, s="제너럴 리", x=760, y=150, sub="버크셔의 재보험 자회사", size=56),
        txt("risk", "큰 재난 위험", 760, 420, size=62),
        txt("price", "보험료에", 760, 540, size=50, color=SOFT),
        txt("price", "제대로 안 매김", 760, 630, size=58, color=RED, dt=0.2),
    ], theme="purple", cue={"risk": "큰", "price": "보험료에"}))
    # 펠트 — 금이 가 새는 통: 싸게 받은 보험료 = 비싼 돈
    S.append(B("싸게 받은 보험료로 모은 돈은| 공짜가 아니라 비싼 돈이었어요.", [
        tankfill(0, 330, 500, 420, 380, level=(0.82, 0.82), crack=(-100, 100, "cheap"), drain=0.25, fin=0.3),
        I("mint_mtag", "cheap", x=770, y=260, w=440, h=180, rot=-0.05, s="싸게 받은", size=56, sub="보험료", subSize=34, enter="pop"),
        txt("exp", "공짜가 아니라", 760, 560, size=48, color=SOFT),
        txt("exp", "비싼 돈", 760, 700, size=110, color=GOLDT, enter="pop", dt=0.4),
    ], set="felt", cue={"cheap": "싸게", "exp": "공짜가"}))
    # 금고 — 노아의 방주 판화 금색 음각 + '나는 노아의 규칙을 어겼다'
    S.append(B("버핏은 그해 서한에 적었습니다.| *나는 노아의 규칙을 어겼다.*", [
        I("mint_etch", 0, img="bf_eng_ark_01", x=540, y=330, w=1000, crop=[0.0, 0.05, 1.0, 0.9], ink="ochre", zoom=[1.0, 1.06], fin=1.0, feather=0.08),
        txt(0.3, "버크셔 2001년 주주 서한", 540, 700, size=40, color=GOLDT),
        txt("noah", "“나는 노아의 규칙을 어겼다.”", 540, 810, size=58, enter="pop"),
    ], set="vault", hook=True, cue={"noah": "나는"}))
    # 확대경 — 2001 서한 원문(다시 조판) 'building arks does' 형광펜
    S.append(B("비를 예측하는 건 소용없다.| 방주를 지어야 한다.", [
        I("mint_loupe", 0, img="bf_doc_noah", x=540, y=300, w=1160, h=1100, scale=1.8, u=0.6, v=0.733, band=140, blur=10, crawl=700, kb=3.5,
          hl=[0.663, 0.685, 0.947, 0.782], hlt="ark"),
        I("mint_note", 0.3, x=540, y=760, w=900, h=210, pad=32, rot=-0.015, lines=[
            {"s": "비를 예측하는 건 소용없다.", "size": 44, "t": "rain", "gap": 0.3},
            {"s": "방주를 지어야 한다.", "size": 52, "color": "#9a5e10", "t": "ark"}]),
    ], set="loupe", cue={"rain": "비를", "ark": "방주를"}))
    # 책상 — 1815년 화재 보험 증권 + 원칙 카드 + '거절' 도장
    S.append(B("그 뒤 원칙은 하나.| 보험료가 모자란 계약은| 아무리 커도 받지 않는다.", [
        I("mint_blotter", 0, x=540, y=470, w=1010, h=930),
        I("mint_print", 0, img="bf_sec_fire_assurance_policy_1815", x=300, y=330, w=400, h=520, border=0, rot=-0.04, grade="sepia(0.15)"),
        txt(0.2, "원칙은 하나", 780, 150, size=56, color=GOLDT),
        I("mint_card", "prem", x=540, y=790, w=940, h=200, lh=64, size=46, rot=0.012, lines=[
            {"s": "보험료가 모자란 계약 →", "t": "prem"}, {"s": "아무리 커도 받지 않는다", "t": "big", "color": "#b0362a"}], enter="fade"),
        I("mint_rstamp", "big", x=790, y=420, rot=-0.1, s="거절", size=90, enter="slam", dt=0.3),
    ], set="desk", cue={"prem": "보험료가", "big": "아무리"}))
    # 전광판 — 2008.9 금융 위기 · 모두 현금을 찾는 중 (흐린 증권거래소 사진)
    S.append(B("그리고 2008년 9월.| 금융 위기로 모두가 현금을 찾을 때,", [
        I("mint_raw", 0, img="bf_nyse61", grade="blur(6px) brightness(0.3) sepia(0.4)", grain=False, vig=0.5, media=False, **FULL),
        I("mint_board", 0, x=540, y=430, w=1000, h=760, rule=[-430, -205, 860], rows=[
            {"s": "2008.9 · 금융 위기", "x": -430, "y": -235, "size": 44, "color": "#ffb341"},
            {"s": "주가", "x": -430, "y": -90, "size": 66, "t": "cr"},
            {"s": "▼ ▼ ▼", "x": 120, "y": -90, "size": 66, "color": "#ff5a48", "glow": "rgba(255,80,60,0.75)", "t": "cr"},
            {"s": "모두가", "x": -430, "y": 80, "size": 66, "t": "cash"},
            {"s": "현금을 찾는 중", "x": -430, "y": 180, "size": 66, "color": "#ffd9a0", "t": "cash"}],
          spark={"pts": [[i / 19, min(1.0, ((i ** 1.2) * 5.5 + 8 * math.sin(i * 1.4) + 10) / 150)] for i in range(20)], "x": -430, "y": 240, "w": 860, "h": 80, "t": "cr", "draw": 1.6}),
    ], set="board", mus="urgent", cue={"cr": "금융", "cash": "현금을"}))
    # 펠트 — 골드만삭스 증서(다시 짠 화면) 50억 달러 + 배당 10% 꼬리표
    S.append(B("버크셔는 골드만삭스에 *50억 달러*를 넣었습니다.| 해마다 10% 배당을 받는 조건으로.", [
        I("mint_cert", 0, x=540, y=300, w=920, h=420, rot=-0.02, top="GOLDMAN SACHS · 2008.9", s="50억 달러", sub="우선주 · 버크셔", size=150, color="#2f6a48"),
        I("mint_mtag", "div", x=700, y=700, w=480, h=200, rot=-0.05, s="배당 10%", size=74, sub="해마다", subSize=34, enter="pop"),
        txt("gs", "골드만삭스", 260, 650, size=52, color=GOLDT, enter="pop"),
    ], set="felt", hook=True, cue={"gs": "골드만삭스에", "div": "해마다"}))
    # 장부 — 3주 동안: 골드만삭스 50억 · GE 30억 · 그 밖의 기업들 → 합계 156억 달러 · 오른쪽 '현금 = 산소'
    S.append(B("3주 동안 미국 기업에 댄 돈은 156억 달러.| 버핏은 현금을 산소에 빗댔죠.", [
        I("mint_ledger", 0, x=540, y=470, w=920, h=880, rows=[
            ["2008", "골드만삭스 50억", "", False], ["2008", "GE 30억", "", False], ["2008", "그 밖의 기업들", "", False], ["3주", "합계 156억 달러", "", True, "sum"],
            ["", "있을 때는", "", False, "oxy"], ["", "아무도 생각 안 함", "", False, "oxy"], ["", "없을 때는", "", False, "oxy"], ["", "그것만 생각함", "", True, "oxy"]],
          split=4, title="3주 동안 댄 돈", title2="현금 = 산소", size=46, lh=62, ring=[-260, 330, 70]),
    ], set="ledger", cue={"sum": "156억", "oxy": "산소에"}))
    # 금고 — 금비 + 골무(✗) vs 양동이 = 플로트
    BK = (540, 600)
    bucket = [[(BK[0] - 170, BK[1] - 120), (BK[0] - 125, BK[1] + 110), (BK[0] + 125, BK[1] + 110), (BK[0] + 170, BK[1] - 120)],
              [(BK[0] - 170, BK[1] - 120), (BK[0] + 170, BK[1] - 120)],
              [(BK[0] - 170 + 340 * (1 - math.cos(a)) / 2, BK[1] - 120 - 110 * math.sin(a)) for a in [i * math.pi / 20 for i in range(21)]]]
    S.append(B("하늘에서 금비가 내릴 때는| 골무가 아니라 양동이를 들고 나가라.| 그 양동이가 보험료로 쌓아 둔 돈,| *플로트*였습니다.", [
        I("mint_spot", 0, x=540, y=520, r=620, a=0.22, beam=360),
        rain(0, BK[0], BK[1] - 100, w=560, top=700, n=300, speed=0.5),
        I("mint_coins3d", 0.2, x=BK[0], y=BK[1] + 20, w=300, h=210, n=160, r=1.5, zoom=1.0, grow=[0.3, 9.0], full=0.3, rain=[[0.5, 11.0, 3]], seed=50, **N),
        ch(0.2, bucket, draw=1.0, color=GOLD, width=5),
        ch(0.3, [[(130, 560), (148, 680), (222, 680), (240, 560), (130, 560)]], draw=0.7, color=IVORY, width=4),
        txt(0.4, "골무", 185, 760, size=46, color=SOFT),
        ch("th", cross(185, 620, 70), draw=0.5, color=RED, width=7, dt=0.3, xov=True),
        txt(0.2, "하늘에서 금비가 내릴 때", 540, 90, size=50, color=GOLDT),
        txt("bk", "양동이", 900, 610, size=54, color=LIGHT),
        txt("fl", "= 플로트", 540, 880, size=96, color=GOLDT, enter="pop"),
    ], set="vault", mus="grand", cue={"th": "골무가", "bk": "양동이를", "fl": "보험료로"}))
    # 책상 — 2011 세 회사가 128억 달러를 치르고 미리 갚음 (봉투 세 장)
    S.append(B("2011년, 세 회사는 *128억 달러*를 치르고| 그 돈을 미리 갚았습니다.", [
        I("mint_blotter", 0, x=540, y=470, w=1010, h=930),
        I("mint_envelope", 0.1, x=380, y=180, w=520, h=280, rot=-0.06, to="골드만삭스", post="2011", enter="drop"),
        I("mint_envelope", 0.4, x=640, y=360, w=520, h=280, rot=0.04, to="GE", post="2011", stampColor="#7a3a2a", enter="drop"),
        I("mint_envelope", 0.7, x=420, y=540, w=520, h=280, rot=-0.03, to="스위스 리", post="2011", stampColor="#2a3a6a", enter="drop"),
        I("mint_mtag", "back", x=720, y=760, w=500, h=200, rot=-0.06, s="128억 달러", size=74, sub="2011 · 미리 갚음", subSize=32, enter="pop"),
        I("mint_pen", 0, x=930, y=420, len=380, rot=-1.35),
    ], set="desk", hook=True, cue={"back": "128억"}))
    # 끝 — 금고(0초 화면으로 돌아옴): 동전 + A/B
    S.append(B("위기 때 더 중요한 건?| A, 미리 내다보는 눈.| B, 미리 쌓아 둔 양동이.| 댓글로 골라 주세요.", [
        I("mint_beam", 0, x=540, y=330, top=170, bot=820, h=1100, a=0.22, fin=0.3, **N),
        I("mint_coins3d", 0, x=540, y=760, w=900, h=420, n=260, r=2.4, zoom=1.2, grow=[0, 0.1], full=1.0, rain=[[0, 12, 3]], seed=19, **N),
        txt(0.2, "위기 때 더 중요한 건?", 540, 70, size=66, color=GOLDT),
        I("mint_note", "a", x=540, y=220, w=900, h=150, pad=30, rot=-0.015, lines=[{"s": "A · 미리 내다보는 눈", "size": 60, "weight": 800}], enter="pop"),
        I("mint_note", "b", x=540, y=400, w=900, h=150, pad=30, rot=0.015, lines=[{"s": "B · 미리 쌓아 둔 양동이", "size": 60, "weight": 800, "color": "#9a5e10"}], enter="pop"),
        txt("c", "댓글로 골라 주세요", 540, 935, size=48),
    ], set="vault", hook=True, mus="stop", cue={"a": "A,", "b": "B,", "c": "댓글로"}))
    for _cap, vis, _kw in S:                                       # 세로 지폐 판: 그림 칸(0~960)을 화면 y 445~1405 로 내림
        for it in vis["items"]:
            if it.get("type") == "nx_draw" and it.get("paths"):
                it["paths"] = [[[x, y + DY] for x, y in path] for path in it["paths"]]
            elif isinstance(it.get("y"), (int, float)):
                it["y"] = it["y"] + DY
    SMUS = {0: "tension", 1: "elegy", 5: "build1", 8: "urgent", 11: "grand", 13: "outro"}   # 누아르 변주 판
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


def buffett_short3() -> dict:
    desc = "\n".join([
        "2001년 9월 11일 테러로 버크셔 해서웨이의 보험 회사들은 세전 약 24억 달러의 손실을 입었습니다.",
        "버핏은 그해 서한에 '나는 노아의 규칙을 어겼다 — 비를 예측하는 건 소용없다, 방주를 지어야 한다'고 적었고,",
        "7년 뒤 2008년 금융 위기에는 모두가 현금을 찾을 때 3주 동안 156억 달러를 미국 기업에 넣었습니다(골드만삭스 50억 달러, 배당 10%).",
        "금비가 내릴 때 필요한 건 골무가 아니라 양동이 — 그 양동이가 보험료로 쌓아 둔 돈, 플로트였습니다.",
        "",
        "A 미리 내다보는 눈 vs B 미리 쌓아 둔 양동이 — 위기 때 더 중요한 건? 댓글로 골라 주세요.",
        "",
        "[출처]",
        "- 버크셔 해서웨이 2001년 주주 서한('I violated the Noah rule: Predicting rain doesn't count; building arks does.') · 2001년 연차보고서(9·11 관련 세전 인수손실 24억 달러)",
        "- 골드만삭스 보도자료 2008.9.23(버크셔에 50억 달러 영구 우선주, 배당 10%) · 버크셔 2008년 주주 서한(3주 동안 156억 달러 · '현금은 기업에 산소')",
        "- 버크셔 2009년 주주 서한('비가 금으로 내릴 때는 골무가 아니라 양동이를') · 2011년 주주 서한(스위스 리·골드만삭스·GE 128억 달러 조기 상환, 세전 연 약 12억 달러)",
        "- 그림: 크리스핀 더 파세 〈방주로 들어감〉 1612(메트로폴리탄 미술관) · 우산 판화(Old Book Illustrations) · 1815년 화재 보험 증권(미국 의회도서관) · 뉴욕 증권거래소 1961(Thomas J. O'Halloran, 미국 의회도서관), 모두 퍼블릭 도메인",
        "- 다시 짠 화면: 서한 인용(원문 문장 다시 조판) · 장부·시세판(숫자 정리, 시세판 그래프는 모양만) · 골드만삭스 증서·봉투(모양은 상징)",
        "- 효과음·장소 소리: OpenGameArt·USC 영화 효과음 보관소 (CC0)",
        "",
        "이 영상은 정보 제공용이며 투자 권유가 아닙니다.",
        "",
        "#shorts #워런버핏 #버크셔해서웨이 #금융위기 #골드만삭스 #플로트 #경제",
    ])
    from ._mint_back import strip_src
    bs = beats()
    strip_src(bs)                                                   # 화면 출처 글 없음 (설명란에만)
    clips = sorted({it.get("clip") for b in bs for it in b["vis"].get("items", []) if it.get("clip")} - {None})
    return {"key": "buffett_short3", "look": "mint", "file": "ECON_01s3_buffett_crisis_short", "yt_title": YT, "desc": desc,
            "title": ["모두가 현금을 찾던 날", "버핏의 *156억 달러*"], "beats": bs, "images": IMAGES, "size": [1080, 1920], "style": "collage",
            "mood": "mintnoir", "music_vary": True, "footage": clips, "film_fps": 30, "voice": "tc_68257f68bc6e3c161ab5078d", "tts_legacy": False, "tempo": 1.15,
            "mascot": False, "hook_gap": 21, "outro": 1.2, "crf": 20, "tc_silence": 140, "jcut": 0.15, "mix": {"phone_db": 9.0, "min_lu": 8.0},
            "nine": False, "qa": True, "r85": False,
            "assets": {"films": FILMS, "footage": FOOTAGE, "images": DOWNLOAD, "film_vf": FILM_VF}}


EPISODE = {"buffett_short3": buffett_short3}
