"""경제 롱폼 1편 '버핏의 플로트'의 쇼츠 (세로 1080×1920, 약 1분, 지폐 판화 판) — 2026-11-14 사용자 "쇼츠도 제작해".

롱폼과 같은 사실만 씀 (숫자 근거 = 롱폼 eps/_bf_script.py 사실표: 플로트 1967년 1,940만 달러(2017 서한) · 2026.9.30 1,785억 달러
(2026년 3분기 실적 발표) · 약 238조 원 · 약 9,200배 · 2001~2025 보험 인수이익 21년(서한·연차보고서) · 보통 사람에게 S&P 500 인덱스 펀드(2013·2016 서한)).
쇼츠 규칙(CLAUDE.md): 0초 가장 센 숫자 · 10초 안 훅 3번 · 20초마다 훅 · 55~65초 · 끝은 댓글 A/B · 이모지 없음.
화면 = 세로 패널 1080×960 (화면 y 430~1390) 좌표 · 위 제목 2줄 · 아래 큰 자막. 3D 동전·3D 통·동전 탑·판화·옛 신문·지폐 이름표 그대로 씀.
"""

from __future__ import annotations

from ..paper import pbeat
from ._bf_assets import DOWNLOAD, FILM_VF, FILMS, FOOTAGE, IMAGES
from ._bf_kit import (GOLD, GOLDT, GRAYT, LIGHT, REDT, ch, clip, coin, doc, etch, person, plate, rect, slam, stacks, tankfill)
from ._kit import I
from ._oa import V
from ._oa_nx import space
from ._oa_vis_mj import label

N = {"in": "none"}
DY = 445
LOSS = {2001, 2002, 2017, 2022}
YT = "이자 한 푼 안 내고 굴리는 238조 원, 버핏의 진짜 무기"


def src(t, s, y=935):
    """출처 글 (세로 패널 맨 아래 오른쪽, 화면 고정)."""
    return I("text", t, s=s, x=1020, y=y, size=24, font="sans", color="#6b6862", align="right", depth=0, z=8)


def bg(seed=5):
    return space(0, seed=seed, drift=2, a=0.4, n=160, fin=0.05)


def tag(t, s, x, y, size=36, **kw):
    return I("mint_tag", t, s=s, x=x, y=y, size=size, **{**N, **kw})


def ribbon(t, s, x, y, size=40, **kw):
    return I("mint_ribbon", t, s=s, x=x, y=y, size=size, **{**N, **kw})


def stamp(t, s, x, y, size=40, **kw):
    return I("mint_postmark", t, s=s, x=x, y=y, size=size, **{**N, **kw})


def B(cap, items, theme="green", group=None, trans=None, set=None, poster=None, **kw):
    vis = V(items, group, drift=0.045 if set else 0.03, **({"trans": trans} if trans else {}))
    if set:                                                         # 장면 종류 (2026-11-15): 바탕마다 잉크 테마가 정해짐
        vis["set"] = set
        if poster:
            vis["poster"] = poster
    else:
        vis["theme"] = theme
    return (cap, vis, kw)


def txt(t, s, x, y, size=46, color=LIGHT, **kw):
    """바탕 위 글 (지폐 판 잉크 테마가 색을 맞춤: 어두운 바탕 = 미색, 밝은 바탕 = 녹색)."""
    return I("text", t, s=s, x=x, y=y, size=size, font="serif", color=color, **kw)


def beats():
    """2026-11-15 '장면 종류' 판 (사용자: "쇼츠도 이 방식으로 다시 만들어줘"): 대본·cue 는 그대로, 화면만 13가지 장면 종류로.
    금고 → 금고 → 원본 기록(1960년대 도로 영상) → 책상 → 빛에 비춤 → 앞면(통) → 포스터 → 앞면 → 원본 기록(1959 신문) → 장부 → 전광판 → 확대경 → 펠트 → 금고(A/B)."""
    S = []
    FULL = dict(x=540, y=515, w=1160, h=2040)                     # 세로 화면 가득 (내린 뒤 화면 가운데 960)
    # 0초 — 금고: 빛줄기 아래 3D 동전 + '238조 원' 쾅
    S.append(B("약 *238조 원*.| 이자 한 푼 안 내고 굴리는| 버핏의 돈입니다.", [
        I("mint_beam", 0, x=540, y=330, top=170, bot=820, h=1100, a=0.26, fin=0.05, **N),
        I("mint_coins3d", 0, x=540, y=650, w=860, h=640, n=300, r=2.4, zoom=1.15, grow=[0.1, 5.0], full=0.35, rain=[[0.2, 9, 4]], seed=5, **N),
        txt(0, "238조 원", 540, 150, size=170, color=GOLDT, enter="big", **{"from": 1.15}),
        txt(0.4, "2026.9 · $178.5B", 540, 250, size=42, color="#cfc9bb"),
    ], set="vault", group="open", hook=True, mus="wonder"))
    S.append(B("그런데 이 돈,| 버핏 것이 아닙니다.", [
        I("mint_rstamp", "not", x=540, y=360, rot=-0.06, s="남의 돈", size=72, back="rgba(233,223,196,0.92)", enter="slam"),
    ], set="vault", group="open", hook=True, cue={"not": "버핏"}))
    # 원본 기록 — 1960년대 미국 도로 기록 영화 (원래 색) + 꼬리표
    S.append(B("주인은 자동차 보험에 든| 수많은 보통 사람들입니다.", [
        I("mint_rawoff", 0, clip="bf_traffic", off=18.0, x=540, y=335, w=1080, h=680, zoom=[1.04, 1.1], grade="saturate(0.7) contrast(1.05)", vig=0.4, grainA=0.08),
        txt(0.2, "1960년대 미국 도로 · 기록 영화", 540, 40, size=36),
        I("mint_mtag", "car", x=330, y=760, w=420, h=180, rot=-0.05, s="자동차 보험", size=58, enter="pop"),
        txt("ppl", "수많은 보통 사람들", 540, 930, size=56, color=GOLDT, enter="pop"),
    ], set="photo", hook=True, cue={"car": "자동차", "ppl": "보통"}))
    # 책상 — 가이코 사고 차량 견적 사진(1976) + 메모 카드 '오늘 / 몇 년 뒤'
    S.append(B("보험료는 오늘 들어오고,| 보험금은 몇 달, 몇 년 뒤에야 나갑니다.", [
        I("mint_blotter", 0, x=540, y=470, w=1010, h=930),
        I("mint_print", 0, img="bf_geico76", x=520, y=250, w=740, h=440, rot=-0.035, cap="가이코 사고 차량 견적 (1976)", grade="grayscale(1) contrast(1.05)"),
        I("mint_card", 0.2, x=540, y=740, w=900, h=250, lh=72, size=46, rot=0.015, lines=[
            {"s": "오늘 — 보험료가 들어옴", "mark": "v", "t": "today"}, {"s": "몇 달·몇 년 뒤 — 보험금이 나감", "t": "late"}], enter="fade"),
        I("mint_pen", 0, x=860, y=905, len=420, rot=-0.3),
    ], set="desk", cue={"today": "보험료는", "late": "보험금은"}))
    # 빛에 비춤 — 통 비침 무늬 + '플로트'
    S.append(B("그 사이 돈은 보험 회사가 쥐고 있죠.| 버핏은 이걸 *플로트*라고 불렀습니다.", [
        I("mint_watermark", 0, img="bf_wm_vat", x=540, y=330, w=560, a=0.5, fin=1.6),
        txt(0.2, "그 사이 보험 회사가 쥔 돈", 540, 30, size=44, color=GOLDT),
        txt("fl", "플로트", 540, 760, size=170, enter="pop"),
        txt("fl", "맡아 둔 남의 돈", 540, 880, size=50, color=GOLDT, dt=0.3),
    ], set="backlit", cue={"fl": "플로트라고"}))
    # 앞면(증권 종이) — 사람이 늘수록 통이 불어남 (통 2번째)
    S.append(B("보험에 드는 사람이 늘수록,| 이 통은 마르지 않고 계속 불어납니다.", [
        bg(15),
        *[ch(0.05 + i * 0.05, person(150 + i * 155, 110, 0.65), draw=0.35, color=LIGHT, width=3) for i in range(6)],
        tankfill(0, 540, 600, 560, 420, level=(0.45, 0.92), lt=(0.3, 4.5), srcs=[(-380, -430, 0.2), (-130, -430, 0.4), (130, -430, 0.6), (380, -430, 0.8)], rate=16, fin=0.3),
        tag("up", "가입자 ↑  =  통 ↑", 540, 905, size=42, tone="ochre"),
    ], cue={"up": "불어납니다"}))
    # 포스터 — 1862년 지폐 + '9,200배'
    S.append(B("1967년 1,940만 달러였던 플로트가| 지금은 1,785억 달러.| *9,200배*입니다.", [
        I("mint_print", 0, img="bf_sec_waltham_bank_100_dollar_note_1862", x=600, y=150, w=660, h=299, border=0, rot=-0.1, grade="saturate(0.85) brightness(0.95)"),
        txt(0.2, "1967 · 1,940만 달러", 540, 420, size=52),
        txt("now", "→ 2026.9 · 1,785억 달러", 540, 510, size=58, color=GOLDT),
        txt("x", "9,200배", 540, 760, size=180, enter="pop"),
    ], set="poster", poster={"x": 540, "y": 1180, "R": 420}, hook=True, mus="signal", cue={"now": "지금은", "x": "9,200배입니다"}))
    # 앞면 — 통 → 주식·회사 (판화)
    S.append(B("버핏은 이 공짜 돈으로| 주식과 회사를 샀습니다.", [
        bg(19),
        tankfill(0, 270, 560, 330, 280, level=(0.8, 0.8), fin=0.3),
        ch(0.2, [[(450, 520), (560, 520), (560, 280), (600, 280)], [(560, 520), (560, 720), (600, 720)]], draw=0.6, color=GOLD, width=4),
        etch(0.1, "bf_eng_exchange_01", 820, 280, 420, fin=0.6),
        etch(0.3, "bf_eng_train_01", 820, 720, 420, fin=0.6),
        tag("st", "주식", 820, 440, size=40, tone="ochre"),
        tag("co", "회사", 820, 870, size=40, tone="ochre"),
    ], theme="gold", cue={"st": "주식과", "co": "회사를"}))
    # 원본 기록 — 1959년 가이코 신문 광고 원래 지면 + '23억 달러'
    S.append(B("1995년엔 자동차 보험사 가이코의| 나머지 절반을 23억 달러에 사들였죠.", [
        I("mint_raw", 0, img="bf_news_19590914_geico_ad_headline", x=540, y=335, w=1080, h=680, zoom=[1.05, 1.12], fx=0.3, fy=0.3, grade="grayscale(1) sepia(0.25) contrast(1.1)", vig=0.35, grainA=0.06),
        txt(0.2, "가이코 신문 광고 · 1959", 540, 40, size=36),
        I("mint_mtag", "buy", x=380, y=780, w=480, h=200, rot=-0.05, s="23억 달러", size=76, sub="1995 · 나머지 절반", subSize=32, enter="pop"),
    ], set="photo", hook=True, cue={"buy": "23억"}))
    # 장부 — 2001~2025, 손실 4해만 빨간 잉크 + '이익 21 / 25년' 도장
    S.append(B("게다가 보험에서 이익까지 나면,| 남의 돈을 쓰면서 오히려 돈을 받는 셈.| 최근 25년 중 *21년*이 그랬습니다.", [
        I("mint_ledger", 0, x=540, y=480, w=1020, h=900, rows=[[y, "손실" if y in LOSS else "이익", "x" if y in LOSS else "v", y in LOSS] for y in range(2001, 2026)],
          split=13, title="보험 영업 손익", title2="2014 – 2025", size=40, ring=[-260, 330, 80]),
        I("mint_rstamp", "n", x=760, y=-10, rot=-0.08, s="이익 21 / 25년", size=48, enter="slam"),
    ], set="ledger", hook=True, mus="breakthrough", cue={"n": "21년이"}))
    # 전광판 — 종목 골라 사기 ▼ vs S&P 500 인덱스 펀드 ▲ (흐린 1963 증권거래소)
    S.append(B("그런데 버핏이 보통 사람에게 권한 건| 정반대였습니다.| 수수료 싼 S&P 500 인덱스 펀드.", [
        I("mint_raw", 0, img="bf_nyse63", grade="blur(5px) brightness(0.32) sepia(0.4)", grain=False, vig=0.5, media=False, **FULL),
        I("mint_board", 0, x=540, y=430, w=1000, h=760, rule=[-430, -205, 860], rows=[
            {"s": "버핏이 보통 사람에게 권한 것", "x": -430, "y": -235, "size": 40, "color": "#ffb341"},
            {"s": "종목 골라 사기", "x": -430, "y": -100, "size": 62, "t": "opp"},
            {"s": "▼", "x": 330, "y": -100, "size": 62, "color": "#ff5a48", "glow": "rgba(255,80,60,0.75)", "t": "opp"},
            {"s": "S&P 500", "x": -430, "y": 60, "size": 72, "color": "#5cff7a", "glow": "rgba(80,255,120,0.7)", "t": "idx"},
            {"s": "인덱스 펀드", "x": -430, "y": 160, "size": 72, "color": "#5cff7a", "glow": "rgba(80,255,120,0.7)", "t": "idx"},
            {"s": "▲", "x": 330, "y": 110, "size": 72, "color": "#5cff7a", "glow": "rgba(80,255,120,0.7)", "t": "idx"},
            {"s": "수수료가 싼", "x": -430, "y": 290, "size": 46, "color": "#ffb341", "t": "idx"}]),
        I("mint_tape", 0, x=540, y=900, w=1300, rot=-0.03, s="S&P 500 ▲ ··· 인덱스 펀드 ··· S&P 500 ▲ ··· 인덱스 펀드 ···", speed=70),
    ], set="board", cue={"opp": "정반대였습니다", "idx": "수수료"}))
    # 확대경 — 아내에게 남긴 지시 (2013 서한) 90% 줄 형광펜
    S.append(B("자기 아내에게 남길 돈도| 90%는 S&P 500 인덱스 펀드에 넣으라고 적었습니다.", [
        I("mint_loupe", 0, img="bf_doc_trust", x=540, y=300, w=1160, h=1100, scale=1.9, u=0.2, v=0.555, band=150, blur=10, crawl=420, kb=9,
          hl=[0.06, 0.566, 0.747, 0.662], hlt="t90"),
        I("mint_note", 0.3, x=540, y=760, w=900, h=200, pad=32, rot=-0.015, lines=[
            {"s": "아내에게 남길 돈", "size": 32, "weight": 600, "color": "#6a5a40", "gap": 0.3},
            {"s": "90% S&P 500 인덱스 펀드", "size": 52, "color": "#9a5e10", "t": "t90"}]),
    ], set="loupe", cue={"t90": "90%는"}))
    # 펠트 — 버핏의 통 vs 보통 사람의 계좌 (통이 없음)
    S.append(B("보통 사람에겐| 이런 통이 없으니까요.", [
        tankfill(0, 290, 470, 380, 330, level=(0.8, 0.8), srcs=[(0, -380, 0.1)], rate=10, fin=0.3),
        txt(0.2, "버핏", 290, 760, size=52, color=GOLDT),
        I("mint_note", 0.2, x=790, y=430, w=440, h=260, pad=34, rot=0.02, lines=[
            {"s": "보통 사람의", "size": 40, "weight": 600, "gap": 0.2}, {"s": "계좌", "size": 80, "weight": 800}]),
        I("mint_rstamp", "no", x=790, y=700, rot=-0.08, s="통이 없음", size=54, enter="slam"),
    ], set="felt", cue={"no": "이런"}))
    # 끝 — 금고(0초 화면으로 돌아옴): 동전 + A/B
    S.append(B("버핏의 진짜 무기는?| A, 종목을 고르는 눈.| B, 공짜 돈이 고이는 통.| 댓글로 골라 주세요.", [
        I("mint_beam", 0, x=540, y=330, top=170, bot=820, h=1100, a=0.22, fin=0.3, **N),
        I("mint_coins3d", 0, x=540, y=760, w=900, h=420, n=260, r=2.4, zoom=1.2, grow=[0, 0.1], full=1.0, rain=[[0, 12, 3]], seed=9, **N),
        txt(0.2, "버핏의 진짜 무기는?", 540, 70, size=66, color=GOLDT),
        I("mint_note", "a", x=540, y=220, w=900, h=150, pad=30, rot=-0.015, lines=[{"s": "A · 종목을 고르는 눈", "size": 60, "weight": 800}], enter="pop"),
        I("mint_note", "b", x=540, y=400, w=900, h=150, pad=30, rot=0.015, lines=[{"s": "B · 공짜 돈이 고이는 통", "size": 60, "weight": 800, "color": "#9a5e10"}], enter="pop"),
        txt("c", "댓글로 골라 주세요", 540, 935, size=48),
    ], set="vault", hook=True, mus="stop", cue={"a": "A,", "b": "B,", "c": "댓글로"}))
    for _cap, vis, _kw in S:                                       # 세로 지폐 판은 화면 전체가 종이 — 그림 칸(0~960)을 화면 y 445~1405 로 내림
        for it in vis["items"]:
            if it.get("type") == "nx_draw" and it.get("paths"):     # 펜 선은 점 좌표 자체를 내림 (조각 y 는 0)
                it["paths"] = [[[x, y + DY] for x, y in path] for path in it["paths"]]
            elif isinstance(it.get("y"), (int, float)):
                it["y"] = it["y"] + DY
    SMUS = {0: "setup", 2: "build1", 6: "grand", 9: "build2", 10: "tension", 13: "outro"}   # 누아르 변주 판 (롱폼과 같은 음악)
    for k, (_c, _v, kw) in enumerate(S):
        kw.pop("mus", None)
        if k in SMUS:
            kw["mus"] = SMUS[k]
    out = []
    for cap, vis, kw in S:
        cue = kw.pop("cue", None)
        meta = {k: v for k, v in kw.items()}
        if cue:
            meta["cue"] = cue
        out.append(pbeat(5, cap, vis, **meta))
    return out


def buffett_short() -> dict:
    desc = "\n".join([
        "워런 버핏의 회사 버크셔 해서웨이가 이자 한 푼 내지 않고 굴리는 돈, 약 238조 원(2026년 9월 말 플로트 1,785억 달러).",
        "보험료는 먼저 들어오고 보험금은 나중에 나가는 그 사이의 돈, '플로트'가 버핏의 진짜 엔진이었습니다.",
        "그런데 버핏이 보통 사람에게 권한 투자는 정반대 — 수수료 싼 S&P 500 인덱스 펀드였습니다.",
        "",
        "A 종목을 고르는 눈 vs B 공짜 돈이 고이는 통 — 버핏의 진짜 무기는? 댓글로 골라 주세요.",
        "",
        "[출처]",
        "- 버크셔 해서웨이 주주 서한 (2017: 1967년 플로트 1,940만 달러 · 2013·2016: 인덱스 펀드 권유) · 2001~2025년 연차보고서 인수손익",
        "- 버크셔 해서웨이 2026년 3분기 실적 발표 (2026.11.7): 2026.9.30 플로트 1,785억 달러 (원화는 영상 기준 환율로 어림)",
        "- 그림·사진: 미국 의회도서관(Marion S. Trikosko 1976 가이코 사고 차량 견적, Thomas J. O'Halloran 1963 뉴욕 증권거래소, 이용 제한 없음) · 1862년 월섬 은행 100달러 지폐(의회도서관, 퍼블릭 도메인) · Old Book Illustrations (1837·1880 판화, 퍼블릭 도메인) · 〈Evening Star〉 1959.9.14 가이코 광고 (Chronicling America)",
        "- 영상: 'Anatomy of an Accident' (1960년대 초, Prelinger Archives, 퍼블릭 도메인)",
        "- 다시 짠 화면: 서한 인용(원문 문장 다시 조판) · 장부(연차보고서 숫자 정리) · 시세판 · 빛에 비춤 무늬(이 영상의 통 그림)",
        "- 효과음·장소 소리: OpenGameArt·USC 영화 효과음 보관소 (CC0)",
        "",
        "이 영상은 정보 제공용이며 투자 권유가 아닙니다.",
        "",
        "#shorts #워런버핏 #버크셔해서웨이 #플로트 #보험 #인덱스펀드 #경제",
    ])
    from ._mint_back import strip_src
    bs = beats()
    strip_src(bs)                                                   # 화면 출처 글 없음 (2026-11-14, 설명란에만)
    clips = sorted({it.get("clip") for b in bs for it in b["vis"].get("items", []) if it.get("clip")} - {None})
    return {"key": "buffett_short", "look": "mint", "file": "ECON_01s_buffett_float_short", "yt_title": YT, "desc": desc,
            "title": ["이자 한 푼 안 내는", "버핏의 *238조 원*"], "beats": bs, "images": IMAGES, "size": [1080, 1920], "style": "collage",
            "mood": "mintnoir", "music_vary": True, "footage": clips, "film_fps": 30, "voice": "tc_68257f68bc6e3c161ab5078d", "tts_legacy": False, "tempo": 1.15, "mascot": False,
            "hook_gap": 21, "outro": 1.2, "crf": 20, "tc_silence": 140, "jcut": 0.15, "mix": {"phone_db": 9.0, "min_lu": 8.0},
            "nine": False, "qa": True, "r85": False,              # 8.5 대본 검사는 롱폼용 (쇼츠는 훅 간격 21초·1분 규칙으로 검사)
            "assets": {"films": FILMS, "footage": FOOTAGE, "images": DOWNLOAD, "film_vf": FILM_VF}}


EPISODE = {"buffett_short": buffett_short}
