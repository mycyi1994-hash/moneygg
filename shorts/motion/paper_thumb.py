"""종이 콜라주 편 썸네일 (1080×1920 JPG · 가로 롱폼은 1280×720, 파일 이름 = 유튜브 제목.jpg → mp4·txt 와 나란히).

구성 (폰 피드에서 손톱만 하게 보여도 눌리게):
  위 = 오린 종이 띠 한 줄(상황) + 아주 큰 빨간 숫자(흰·검정 두 겹 테두리) · 가운데 = 그 편의 사진·그림 + 햇살 무늬 +
  빨간 동그라미·도장 · 아래 = 놀란 개미 + 말풍선 + 스티커. 그림체(신문·리소)는 영상과 같게, 큰 글자·개미는 원래 색 그대로.
숫자는 손으로 쓰지 않고 그 편의 제목·설명(코드로 계산된 값)에서 꺼내 씀 (pick).

    python -m shorts paper tulip crash1929 --thumb
"""

from __future__ import annotations

import base64
import re
from pathlib import Path

from .eps._kit import I

RED, YEL, INK, PAPER = "#ff2a2a", "#ffe14a", "#1b1b1f", "#fbf8f1"


def pick(ep: dict, pattern: str) -> str:
    """에피소드 제목·설명에서 숫자 꺼내기 (못 찾으면 오류 → 손으로 쓴 숫자가 섞이지 않게)."""
    text = "\n".join([ep["yt_title"], *ep["title"], ep["desc"]])
    m = re.search(pattern, text)
    assert m, f"{ep['key']}: '{pattern}' 를 제목·설명에서 못 찾음"
    return m.group(1)


def _top(line1: str, line2: str, *, size1=118, size2=250, accent=RED, y1=320, y2=600) -> list[dict]:
    return [I("thumb_big", 0, enter="none", s=line1, x=540, y=y1, size=size1, font="black", fill=INK, accent=accent,
              strip=PAPER, rot=-0.025, maxW=960, z=5),
            I("thumb_big", 0, enter="none", s=line2, x=540, y=y2, size=size2, font="black", fill=YEL, accent=accent,
              rot=-0.04, maxW=1010, z=6)]


def _badge(s: str, x=760, y=1400, size=88, rot=-0.06) -> dict:
    """빨간 띠에 흰 글자 (반전 2가지 · 함정 2가지 …)."""
    return I("thumb_big", 0, enter="none", s=s, x=x, y=y, size=size, font="black", fill="#ffffff", accent=YEL,
             strip="#e0262b", rot=rot, maxW=600, z=8, seed=9)


def _ant(say: str, *, mood="shock", x=190, y=1800) -> list[dict]:
    """왼쪽 아래 놀란 개미 + 말풍선 (머리 옆)."""
    return [I("thumb_ant", 0, enter="none", x=x, y=y, s=1.7, mood=mood, z=7),
            I("thumb_say", 0, enter="none", s=say, x=x + 440, y=y - 235, tail=[x + 125, y - 205], size=62, z=8)]


def _rays(color="rgba(224,56,60,0.13)", y=1000) -> dict:
    return {"y": y, "color": color}


def tulip(ep):
    years = pick(ep, r"연봉 (\d+)년 치")
    return {"rays": _rays(),
            "art": [I("photo", 0, img="tulip", x=540, y=1030, w=560, h=560, rot=-0.035, caption="1637년, 튤립 한 송이", fx=0.5, fy=0.32),
                    I("circle", 0, x=540, y=960, rx=220, ry=235, width=12, color="#e0383c"),
                    I("stamp", 0, s="실화", x=860, y=1230, r=105, rot=-0.22)],
            "over": _top("튤립 *한 송이* 값이", f"*연봉 {years}년 치*") + [_badge("숨은 비밀 2가지")] + _ant("꽃 한 송이가?!")}


def crash1929(ep):
    drop = pick(ep, r"(\d+)% 떨어졌")
    yrs = pick(ep, r"본전까지 (\d+)년")
    return {"rays": _rays("rgba(224,56,60,0.12)"),
            "art": [I("photo", 0, img="crowd", x=520, y=1010, w=640, h=520, rot=0.03, caption="1929년 월가, 폭락하던 날"),
                    I("icon", 0, name="arrowDown", x=900, y=1150, s=1.5, rot=0.1)],
            "over": _top("*꼭대기*에서 샀다면", f"본전까지 *{yrs}년*", size2=220)
            + [I("thumb_big", 0, enter="none", s=f"*-{drop}%*", x=250, y=800, size=150, fill=YEL, accent=RED, rot=-0.1, z=6),
               _badge("함정 2가지")] + _ant(f"{yrs}년?!")}


def pizza(ep):
    won = pick(ep, r"피자 두 판에 ([\d조억, ]+원)")
    return {"rays": _rays("rgba(255,72,176,0.22)"),
            "art": [I("icon", 0, name="pizza", x=330, y=1000, s=2.1, rot=-0.12),
                    I("icon", 0, name="pizza", x=740, y=1040, s=2.1, rot=0.2),
                    I("icon", 0, name="bitcoin", x=920, y=1250, s=1.05, rot=0.2),
                    I("icon", 0, name="bitcoin", x=560, y=1230, s=0.9, rot=-0.3),
                    I("tag", 0, label="2010년, 1만 비트코인", x=540, y=800, w=580, size=56, z=3)],
            "over": _top("피자 *2판* 값이", f"*{won.replace(' 원', '').replace('원', '')}* 원", size2=230)
            + [_badge("반전 2가지", y=1420)] + _ant("이걸 먹었다고?!")}


def japan(ep):
    left = pick(ep, r"([\d,]+만 원)만 남았")
    yrs = pick(ep, r"본전까지 (\d+)년")
    return {"rays": _rays(),
            "art": [I("photo", 0, img="kabuto", x=500, y=1010, w=600, h=500, rot=-0.04, caption="도쿄 증권거래소"),
                    I("icon", 0, name="arrowDown", x=890, y=1100, s=1.6, rot=0.08)],
            "over": _top("일본 주식에 *1억* 넣었더니", f"*{left}*", size1=100, size2=230)
            + [I("thumb_big", 0, enter="none", s=f"본전까지 *{yrs}년*", x=600, y=1350, size=84, fill=INK, accent=RED,
                 strip=PAPER, rot=0.04, z=8, seed=4)]
            + _ant("내 1억…", mood="sad")}


def weimar(ep):
    bread = pick(ep, r"빵 1kg에 ([\d,]+억)")
    return {"rays": _rays("rgba(224,56,60,0.14)"),
            "art": [I("photo", 0, img="toys", x=500, y=1010, w=520, h=540, rot=-0.04, caption="1923년, 돈다발로 노는 아이들"),
                    I("icon", 0, name="bread", x=870, y=1150, s=1.35, rot=0.12),
                    I("stamp", 0, s="실화", x=860, y=880, r=100, rot=0.2)],
            "over": _top("빵 *1kg* 가격이", f"*{bread}* 마르크", size2=210)
            + [_badge("진짜 승자는?")] + _ant("빵 하나에?!")}


def zimbabwe(ep):
    zeros = pick(ep, r"0이 (\d+)개")
    cents = pick(ep, r"돈으로는 (\d+센트)")
    return {"rays": _rays("rgba(255,72,176,0.2)"),
            "art": [I("icon", 0, name="zim_note", x=540, y=990, s=1.8, rot=-0.06),
                    I("circle", 0, x=520, y=930, rx=440, ry=120, width=12, color="#e0383c")],
            "over": _top(f"0이 *{zeros}개*", "*100조 달러*", size1=130, size2=230)
            + [I("thumb_big", 0, enter="none", s=f"실제 가치 *{cents}*", x=640, y=1260, size=84, fill=INK, accent=RED,
                 strip=PAPER, rot=0.04, z=8, seed=4),
               _badge("반전 2가지", y=1420)] + _ant("이게 보물?!")}


def southsea(ep):
    man = pick(ep, r"(\d+)만 파운드 벌고")
    return {"rays": _rays(),
            "art": [I("photo", 0, img="newton", x=520, y=1010, w=520, h=560, rot=0.03, caption="아이작 뉴턴", fx=0.55, fy=0.3),
                    I("stamp", 0, s="개미", x=860, y=1180, r=105, rot=-0.2)],
            "over": _top("천재 *뉴턴*도", "*개미*였다", size1=130, size2=270)
            + [_badge(f"{man}만 파운드 벌고 다 잃음", size=74, y=1400, x=640)] + _ant("뉴턴도?!")}


def ltcm(ep):
    pct = pick(ep, r"자본 (\d+)%")
    months = pick(ep, r"(\d+)개월 만에")
    return {"rays": _rays("rgba(224,56,60,0.14)"),
            "art": [I("icon", 0, name="ltcm_portrait", x=310, y=990, s=1.3, rot=-0.06, o={"label": "노벨상", "glasses": True}),
                    I("icon", 0, name="ltcm_portrait", x=770, y=1000, s=1.3, rot=0.07, o={"label": "노벨상", "hair": "#8a7a6a"}),
                    I("stamp", 0, s="증발", x=540, y=1150, r=120, rot=-0.2)],
            "over": _top("노벨상 천재 *2명*의 펀드", f"*-{pct}%*", size1=100, size2=280)
            + [I("thumb_big", 0, enter="none", s=f"*{months}개월* 만에", x=800, y=760, size=78, fill=INK, accent=RED,
                 strip=PAPER, rot=0.06, z=8, seed=4),
               _badge("진짜 이유", y=1420)] + _ant("천재들이?!")}


def dotcom(ep):
    usd = pick(ep, r"(\d+)달러 주식이")
    cents = pick(ep, r"(\d+)센트로")
    months = pick(ep, r"상장 (\d+)개월")
    return {"rays": _rays("rgba(255,72,176,0.2)"),
            "art": [I("icon", 0, name="sockdog", x=340, y=1040, s=1.8),
                    I("icon", 0, name="cert", x=800, y=960, s=1.2, rot=0.08, o={"label": "PETS.COM"}),
                    I("stamp", 0, s="폐업", x=800, y=960, r=95, rot=-0.25),
                    I("icon", 0, name="arrowDown", x=820, y=1200, s=1.2)],
            "over": _top(f"*{usd}달러* 주식이", f"*{cents}센트*", size2=280)
            + [I("thumb_big", 0, enter="none", s=f"상장 *{months}개월* 만에", x=300, y=780, size=72, fill=INK, accent=RED,
                 strip=PAPER, rot=-0.06, z=8, seed=4),
               _badge("반전 2가지", y=1420)] + _ant("이게 실화?!")}



def mcd(ep):
    """롱폼 16:9 (1920×1080 으로 그려 1280×720 저장): 왼쪽 옛 맥도날드 사진 + 오른쪽 큰 글자 '월세만 104억 달러'."""
    rent = pick(ep, r"임대료로 (\d+)억 달러")
    return {"rays": {"x": 1300, "y": 520, "color": "rgba(224,56,60,0.13)"},
            "art": [I("photo", 0, img="store", x=560, y=440, w=760, h=520, rot=-0.05, caption="옛 맥도날드 매장", fx=0.5, fy=0.45),
                    I("circle", 0, x=560, y=400, rx=380, ry=270, width=12, color="#e0383c"),
                    I("stamp", 0, s="건물주", x=860, y=700, r=120, rot=-0.2)],
            "over": [I("thumb_big", 0, enter="none", s="맥도날드의 진짜 정체", x=1390, y=190, size=92, font="black", fill=INK,
                       accent=RED, strip=PAPER, rot=-0.025, maxW=880, z=5),
                     I("thumb_big", 0, enter="none", s="*월세*만", x=1390, y=430, size=230, font="black", fill=YEL, accent=RED,
                       rot=-0.04, maxW=860, z=6),
                     I("thumb_big", 0, enter="none", s=f"*{rent}억 달러*", x=1390, y=660, size=190, font="black", fill=YEL, accent=RED,
                       rot=-0.04, maxW=900, z=6),
                     _badge("숨은 비밀 3가지", x=1450, y=900, size=84, rot=-0.05),
                     I("thumb_ant", 0, enter="none", x=150, y=1060, s=1.25, mood="shock", z=7),
                     I("thumb_say", 0, enter="none", s="햄버거 회사 아니었어?!", x=560, y=900, tail=[260, 830], size=52, z=8)]}

def diamond(ep):
    """롱폼 16:9: 왼쪽 1920년 '값은 절대 안 내려간다' 신문 광고 + 빨간 동그라미 · 오른쪽 '절대 안 내린다더니 −96%'."""
    drop = pick(ep, r"2018년보다 (\d+)% 떨어졌고")
    return {"rays": {"x": 1350, "y": 520, "color": "rgba(224,56,60,0.13)"},
            "art": [I("newsclip", 0, img="cable1920", x=560, y=470, w=900, rot=-0.04),
                    I("circle", 0, x=700, y=400, rx=400, ry=95, width=13, color="#e0383c"),
                    I("stamp", 0, s="1920", x=930, y=150, r=105, rot=-0.18)],
            "over": [I("thumb_big", 0, enter="none", s="절대 안 내린다더니", x=1400, y=190, size=92, font="black", fill=INK, accent=RED,
                       strip=PAPER, rot=-0.025, maxW=880, z=5),
                     I("thumb_big", 0, enter="none", s=f"*-{drop}%*", x=1400, y=500, size=300, font="black", fill=YEL, accent=RED,
                       rot=-0.04, maxW=860, z=6),
                     I("thumb_big", 0, enter="none", s="실험실 다이아 도매가", x=1400, y=700, size=84, font="black", fill="#ffffff", accent=RED,
                       rot=-0.03, maxW=760, z=6),
                     _badge("숨은 비밀 3가지", x=1450, y=900, size=84, rot=-0.05),
                     I("thumb_ant", 0, enter="none", x=150, y=1060, s=1.25, mood="shock", z=7),
                     I("thumb_say", 0, enter="none", s="공장에서 만든다고?!", x=560, y=900, tail=[260, 830], size=52, z=8)]}


def luna(ep):
    """롱폼 16:9: 왼쪽 '연 19.5%' 앱 화면 + 뒤에 1930년 문 닫은 은행 앞 예금자들 · 오른쪽 '연 19.5% 준다더니 7일 만에 51조 증발'."""
    rate = pick(ep, r"연 ([\d.]+)% 이자를 준다던")
    jo = pick(ep, r"약 (\d+)조 원\) 이상")
    return {"rays": {"x": 1350, "y": 520, "color": "rgba(224,56,60,0.13)"},
            "art": [I("photo", 0, img="bankus", x=520, y=470, w=980, h=561, rot=-0.04, fx=0.5, fy=0.4),
                    I("icon", 0, name="luna_phone", x=560, y=520, s=1.55, o={"label": f"{rate}%", "sub": "연 이자 · 고정", "size": 74}),
                    I("circle", 0, x=560, y=500, rx=230, ry=110, width=13, color="#e0383c")],
            "over": [I("thumb_big", 0, enter="none", s=f"연 {rate}% 준다더니", x=1400, y=190, size=92, font="black", fill=INK, accent=RED,
                       strip=PAPER, rot=-0.025, maxW=880, z=5),
                     I("thumb_big", 0, enter="none", s="7일 만에", x=1400, y=380, size=120, font="black", fill="#ffffff", accent=RED,
                       rot=-0.03, maxW=760, z=6),
                     I("thumb_big", 0, enter="none", s=f"*{jo}조* 증발", x=1400, y=600, size=230, font="black", fill=YEL, accent=RED,
                       rot=-0.04, maxW=900, z=6),
                     _badge("숨은 반전 3가지", x=1450, y=900, size=84, rot=-0.05),
                     I("thumb_ant", 0, enter="none", x=150, y=1060, s=1.25, mood="shock", z=7),
                     I("thumb_say", 0, enter="none", s="이자가 어디서 났지?!", x=560, y=900, tail=[260, 830], size=52, z=8)]}


def argentina(ep):
    """롱폼 16:9: 왼쪽 1913년 부에노스아이레스 5월 대로 사진 + 빨간 동그라미 · 오른쪽 '1913년 한국보다 5.2배 부자 → 9번 부도'."""
    x = pick(ep, r"\(당시 한반도\)의 ([\d.]+)배")
    n = pick(ep, r"나라 빚을 (\d+)번 못 갚았고")
    return {"rays": {"x": 1350, "y": 520, "color": "rgba(224,56,60,0.13)"},
            "art": [I("photo", 0, img="avenida1913", x=540, y=470, w=820, h=708, rot=-0.04, fx=0.5, fy=0.45),
                    I("circle", 0, x=540, y=430, rx=360, ry=300, width=13, color="#e0383c"),
                    I("stamp", 0, s="1913", x=860, y=170, r=105, rot=-0.18)],
            "over": [I("thumb_big", 0, enter="none", s="1913년, 한국보다", x=1400, y=190, size=92, font="black", fill=INK, accent=RED,
                       strip=PAPER, rot=-0.025, maxW=880, z=5),
                     I("thumb_big", 0, enter="none", s=f"*{x}배* 부자", x=1400, y=430, size=210, font="black", fill=YEL, accent=RED,
                       rot=-0.04, maxW=900, z=6),
                     I("thumb_big", 0, enter="none", s=f"→ 나라 빚 {n}번 못 갚음", x=1400, y=650, size=84, font="black", fill="#ffffff", accent=RED,
                       rot=-0.03, maxW=820, z=6),
                     _badge("숨은 반전 3가지", x=1450, y=900, size=84, rot=-0.05),
                     I("thumb_ant", 0, enter="none", x=150, y=1060, s=1.25, mood="shock", z=7),
                     I("thumb_say", 0, enter="none", s="여기가 어디야?!", x=560, y=900, tail=[260, 830], size=52, z=8)]}


def iceland(ep):
    """롱폼 16:9: 왼쪽 2008년 의회 발코니 '팝니다 21억 달러 · IMF SOLD' 현수막 사진 + 빨간 동그라미 · 오른쪽 '은행이 나라 경제의 9배 → 일주일 만에 붕괴'."""
    x = pick(ep, r"나라 경제\(GDP\)의 (\d+)배까지")
    return {"rays": {"x": 1350, "y": 520, "color": "rgba(224,56,60,0.13)"},
            "art": [I("photo", 0, img="sale", x=540, y=470, w=820, h=708, rot=-0.04, fx=0.5, fy=0.5),
                    I("circle", 0, x=540, y=470, rx=170, ry=105, width=13, color="#e0383c"),
                    I("stamp", 0, s="SOLD", x=860, y=170, r=105, rot=-0.18)],
            "over": [I("thumb_big", 0, enter="none", s="은행이 나라 경제의", x=1400, y=190, size=92, font="black", fill=INK, accent=RED,
                       strip=PAPER, rot=-0.025, maxW=880, z=5),
                     I("thumb_big", 0, enter="none", s=f"*{x}배*", x=1400, y=440, size=260, font="black", fill=YEL, accent=RED,
                       rot=-0.04, maxW=900, z=6),
                     I("thumb_big", 0, enter="none", s="→ 일주일 만에 붕괴", x=1400, y=660, size=88, font="black", fill="#ffffff", accent=RED,
                       rot=-0.03, maxW=820, z=6),
                     _badge("숨은 반전 3가지", x=1450, y=900, size=84, rot=-0.05),
                     I("thumb_ant", 0, enter="none", x=150, y=1060, s=1.25, mood="shock", z=7),
                     I("thumb_say", 0, enter="none", s="나라를 판다고?!", x=560, y=900, tail=[260, 830], size=52, z=8)]}


def ponzi_full(ep):
    """실사 다큐 16:9: 왼쪽 폰지 초상(바인 뉴스 서비스) + 1920.8.12 체포 1면 띠 · 오른쪽 '1920년 한 이민자에게 매주 214억 → 그런데 투자는 0원'.
    (투자 0 = 대법원 'He made no investments of any kind'). 개미 없음(실사 다큐)."""
    won = pick(ep, r"일주일 100만 달러 ≈ (\d+)억 원")
    return {"rays": {"x": 1350, "y": 520, "color": "rgba(224,56,60,0.16)"},
            "art": [I("photo", 0, img="portrait", x=470, y=500, w=760, h=960, rot=-0.035, fx=0.5, fy=0.27),
                    I("circle", 0, x=455, y=300, rx=185, ry=225, width=12, color="#e0383c"),
                    I("photo", 0, img="ew12", x=520, y=960, w=930, h=143, rot=0.02, frame="none")],
            "over": [I("thumb_big", 0, enter="none", s="1920년, 한 이민자에게", x=1390, y=180, size=84, font="black", fill=INK, accent=RED,
                       strip=PAPER, rot=-0.025, maxW=880, z=5),
                     I("thumb_big", 0, enter="none", s=f"매주 *{won}억*", x=1390, y=420, size=220, font="black", fill=YEL, accent=RED,
                       rot=-0.04, maxW=930, z=6),
                     I("thumb_big", 0, enter="none", s="그런데 *투자는 0원*", x=1390, y=650, size=100, font="black", fill="#ffffff", accent=RED,
                       rot=-0.03, maxW=900, z=6),
                     _badge("실화 다큐", x=1450, y=880, size=86, rot=-0.05)]}


SPECS = {"ponzi_full": ponzi_full, "tulip": tulip, "crash1929": crash1929, "pizza": pizza, "japan": japan, "weimar": weimar,
         "zimbabwe": zimbabwe, "southsea": southsea, "ltcm": ltcm, "dotcom": dotcom, "mcd": mcd, "diamond": diamond, "luna": luna,
         "argentina": argentina, "iceland": iceland}


def make_thumbs(keys: list[str], out_dir: Path) -> list[Path]:
    """편마다 '<유튜브 제목>.jpg' (2MB 아래, 유튜브 썸네일 한도)."""
    from io import BytesIO

    from PIL import Image
    from playwright.sync_api import sync_playwright

    from .assets import ensure_fonts, ensure_images
    from .eps import load_thumbs
    from .paper import episodes
    from .render import _open

    ensure_fonts()
    eps = episodes()
    out_dir.mkdir(parents=True, exist_ok=True)
    done = []
    with sync_playwright() as p:
        for key in keys:
            ep = eps[key]()
            ensure_images([Path(v).name for v in ep.get("images", {}).values()])
            spec = {**load_thumbs(), **SPECS}[key](ep)
            data = {"style": ep.get("style", "collage"), "images": ep.get("images", {}),
                    **({"size": ep["size"]} if ep.get("size") else {}), **spec}      # 가로 롱폼이면 1920×1080 → 1280×720 로 줄여 저장
            browser, page, httpd, _meta, errors = _open(p, "paper_thumb", data)
            try:
                url = page.evaluate("t => window.__frame(t, 'png')", 0.0)
            finally:
                browser.close()
                httpd.shutdown()
            if errors:
                print("⚠  브라우저 오류:\n" + "\n".join(errors[:5]))
            img = Image.open(BytesIO(base64.b64decode(url.split(",", 1)[1]))).convert("RGB")
            if img.width > img.height:
                img = img.resize((1280, 720), Image.LANCZOS)
            path = out_dir / f"{ep['yt_title'].rstrip('.')}.jpg"
            for q in (93, 88, 82, 75):
                img.save(path, "JPEG", quality=q, optimize=True, progressive=True)
                if path.stat().st_size < 1_900_000:
                    break
            done.append(path)
    return done
