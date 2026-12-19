"""경제 롱폼 2편 'AI 골드러시' — 판(깔) 비교 시안 3개 (2026-11-15 사용자: "1번 좋은데 지금 영상미와 맞지 않을 수도 → 비교 시안 3개 만들어봐").

같은 두 장면(1849년 금광 → 2026년 SK하이닉스 영업이익률 80%), 같은 목소리·음악으로 화면만 다르게:
  gl_a  A 지금 지폐 판 그대로 — 두 시대 모두 크림 증권 종이 + 녹색 잉크 판화
  gl_b  B 은판 변주 — 1849 = 지금 지폐 판(세피아 판화) · 2026 = 같은 판화 기법에 짙은 남색 + 은색 잉크 + 도는 웨이퍼 (scenes/paper_ai.js silicon)
  gl_c  C 완전 현대 테크 — 검정 + 청록·보라 빛 + 고딕 + 광택 3D (scenes/paper_ai.js tech)
자료: 1850년 캘리포니아 금광 캠프 은판 사진 · 1851년 샌프란시스코 항구 은판 사진 (미국 의회도서관, No known restrictions).
  원본 TIFF: https://tile.loc.gov/storage-services/master/pnp/ppmscd/07800/07853u.tif (판 안쪽 x 0.12~0.88 · y 0.16~0.86, 대비 자동 보정)
            https://tile.loc.gov/storage-services/master/pnp/cph/3g00000/3g07000/3g07400/3g07421u.tif (x 0.21~0.78 · y 0.21~0.74)
숫자: SK하이닉스 2026년 3분기 매출 104.6조 원·영업이익 83.3조 원(영업이익률 약 80%, 보도 기준 — 본편 전에 회사 발표 원문으로 다시 확인).
"""
from __future__ import annotations

from ..paper import pbeat
from ._kit import I
from ._items import V

FULL = dict(x=960, y=440, w=2040, h=1180)
IMAGES = {"gr_camp1850": "assets/img/gr_camp1850.jpg", "gr_sf1851": "assets/img/gr_sf1851.jpg"}

CAP0 = "1849년 캘리포니아. 금을 찾아 수많은 사람이 몰려들었습니다. | 하지만 확실하게 돈을 번 쪽은, 그들에게 삽과 냄비를 판 상인들이었죠."
CAP1 = "2026년, AI 골드러시의 삽은 메모리 칩입니다. | SK하이닉스의 3분기 영업이익률은 80%. | 100원어치를 팔면, 80원이 남았습니다."
CUE0 = {"m": "상인들이었죠"}
CUE1 = {"mem": "메모리", "sk": "SK하이닉스의", "n": "80%", "w": "100원어치를"}


def plate(t, name, x, y, sub=None, size=50, **kw):
    return I("mint_plate", t, s=name, x=x, y=y, size=size, **({"sub": sub} if sub else {}), **{"in": "none", **kw})


# ---------------------------------------------------------------- 1849 (A·B 같음: 지금 지폐 판)
def b0_mint():
    """지폐 판의 '나무 책상' 장면: 1850 금광 캠프 은판 사진 인화 + 상인들에 맞춰 1851 샌프란시스코 항구 사진이 툭."""
    return V([
        I("mint_print", 0, img="gr_camp1850", x=760, y=430, w=940, h=707, border=16, bot=62, rot=-0.025, cap="캘리포니아 금광 캠프 · 1850",
          grade="sepia(0.55) contrast(1.02) brightness(0.98)", **{"in": "none"}),
        plate(0.3, "캘리포니아 골드러시", 1530, 150, sub="1849", size=48),
        I("mint_print", "m", img="gr_sf1851", x=1480, y=540, w=560, h=415, border=14, bot=58, rot=0.05, cap="샌프란시스코 항구 · 1851",
          grade="sepia(0.35) contrast(1.05) brightness(0.95)", enter="drop"),
    ], set="desk", drift=0.075)


def b1_mint(silver=False):
    kind = "silver" if silver else "gold"
    items = [
        I("ai_hbm3d", 0, x=600, y=405, w=900, h=820, mode="engrave", n=12, grow=[0.2, "mem"], gap=0.08, dist=7.8, **{"in": "none"}),
        plate("sk", "SK하이닉스", 1420, 125, sub="2026년 3분기 · 영업이익률", size=50),
        I("nxana_num", "n", s="80%", x=1420, y=350, size=210, dur=0.5, **{"in": "none"}),
        I("mint_stacks3d", "w", x=1420, y=655, w=520, h=170, bars=[[100, "매출", "100원", None, kind], [80, "영업이익", "80원", None, kind]],
          stagger=0.5, **{"in": "none"}),
    ]
    return V(items, set="silicon", drift=0.075) if silver else V(items, drift=0.075)


# ---------------------------------------------------------------- C 현대 테크
def b0_tech():
    return V([
        I("mint_raw", 0, img="gr_camp1850", grade="sepia(0.45) saturate(1.3) contrast(1.05) brightness(0.8)", zoom=[1.14, 1.22], fy=0.82, kb=9, vig=0.5,
          grainA=0.08, **FULL, **{"in": "none"}),
        I("tech_fade", 0, dir="left", a=0.8, **FULL, **{"in": "none"}),
        I("tech_fade", 0, dir="bottom", a=0.6, **FULL, **{"in": "none"}),
        I("tech_text", 0.15, s="1849", x=150, y=330, size=250, weight=800, outline=3, color="rgba(255,255,255,0.9)", align="left", glow="rgba(53,214,255,0.6)"),
        I("tech_tag", 0.5, s="캘리포니아 골드러시", top="CALIFORNIA GOLD RUSH", x=150, y=520, h=120, size=66),
        I("tech_photo", "m", img="gr_sf1851", x=1420, y=430, w=640, h=470, cap="샌프란시스코 항구 · 1851", grade="sepia(0.25) saturate(1.2) contrast(1.12) brightness(0.88)",
          enter="pop"),
    ], set="tech", tech={"grid": False}, drift=0.075)


def b1_tech():
    return V([
        I("ai_hbm3d", 0, x=600, y=405, w=900, h=820, mode="clean", n=12, grow=[0.2, "mem"], gap=0.08, dist=7.8, **{"in": "none"}),
        I("tech_text", "sk", s="SK하이닉스 · 2026년 3분기", x=1460, y=95, size=38, weight=700, color="#6fe3ff", track=2),
        I("tech_glass", "sk", x=1460, y=330, w=560, h=440),
        I("tech_num", "n", v=80, suffix="%", x=1460, y=320, r=160, size=130, sub="영업이익률", subSize=32),
        I("tech_bars", "w", x=1460, y=680, w=600, rows=[["매출", 100, "100원"], ["영업이익", 80, "80원"]], rh=110),
    ], set="tech", trans="zoom", trans_fixed=True, drift=0.075)


def _ep(key, b0, b1, desc):
    beats = [pbeat(7, CAP0, b0, cue=CUE0, hook=True, mus="setup"),
             pbeat(8, CAP1, b1, cue=CUE1, mus="build1")]
    return {"key": key, "look": "mint", "file": f"ECON_02_look_{key[-1]}", "yt_title": f"AI 골드러시 깔 시안 {key[-1].upper()}", "desc": desc,
            "title": ["", ""], "beats": beats, "images": IMAGES, "size": [1920, 1080], "style": "collage", "mood": "mintnoir", "music_vary": True,
            "voice": "tc_68257f68bc6e3c161ab5078d", "tts_legacy": False, "test": True, "mascot": False, "page": 30, "hook_gap": 42, "hook_shake": 0.25,
            "workers": 1, "outro": 1.5, "crf": 20, "tc_silence": 200, "tight": (0.9, 0.7), "breathe": (0.5, 0.7, 1.2), "jcut": 0.25,
            "mix": {"phone_db": 9.0, "min_lu": 8.0}, "nine": False, "qa": False}


def gl_a():
    return _ep("gl_a", b0_mint(), b1_mint(False), "A 지금 지폐 판 그대로")


def gl_b():
    return _ep("gl_b", b0_mint(), b1_mint(True), "B 은판 변주")


def gl_c():
    return _ep("gl_c", b0_tech(), b1_tech(), "C 완전 현대 테크")


EPISODE = {"gl_a": gl_a, "gl_b": gl_b, "gl_c": gl_c}
