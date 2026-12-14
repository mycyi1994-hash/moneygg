"""경제 롱폼 '손그림 판' 도구 (2026-11-13 사용자: "손그림을 그리는 듯한 느낌으로 그려가면서, 사진과 영상을 적절히 섞어서").

어두운 판(look='noir') 위에 분필빛 선이 '손으로' 그려짐 — scenes/paper_noir.js 의 nx_draw(chalk=True):
선 머리의 분필 불빛 · 아주 살짝 떨리는 손맛 · 분필 결 · 획을 차례로 · 그리는 동안 사각사각 소리(paper._item_sfx).
여기 있는 함수는 모양(점 목록)을 만들고 ch() 로 그림. 좌표는 패널 1920×880 (가운데 960, 440).
"""
from __future__ import annotations

import math

from ._kit import I

IVORY, GOLD, RED, TEAL, GRAY = "#efe8d8", "#e8c75a", "#d0655b", "#7fb3c8", "#a7a296"


def _tv(v):
    return float(v) if isinstance(v, (int, float)) or str(v).replace(".", "", 1).isdigit() else v


def ch(t, paths, draw=1.4, width=4.2, color=IVORY, **kw) -> dict:
    """분필 선 그림. paths = [[(x, y)…], …] (패널 좌표). t = cue|초. draw = 그리는 시간."""
    if paths and isinstance(paths[0][0], (int, float)):               # 점 목록 하나(한 획)만 넘겨도 됨
        paths = [paths]
    ps = [[[round(p[0], 1), round(p[1], 1)] for p in path] for path in paths if len(path) > 1]
    return I("nx_draw", t, paths=ps, x=0, y=0, draw=draw, width=width, color=color, chalk=True, **{"in": "none", **kw})


def chi(t, name, x, y, s=1.0, draw=1.2, color=IVORY, **kw) -> dict:
    """분필 아이콘 (paper_icons X.I) — 들쭉날쭉한 경계로 드러나며 분필 끝이 경계를 오르내림."""
    return I("nx_draw", t, icon=name, x=x, y=y, s=s, draw=draw, color=color, chalk=True, **{"in": "none", **kw})


# ---------------------------------------------------------------- 모양 (점 목록)
def circle(cx, cy, r, a0=-100, a1=255, n=None, ry=None) -> list:
    """원(시작 각도 a0 → a1, 도). 손으로 그린 듯 끝이 살짝 겹치게 기본 355도+."""
    n = n or max(16, int(abs(a1 - a0) / 8))
    ry = ry or r
    return [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cy + ry * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]


def rect(x, y, w, h) -> list:
    """왼쪽 위 (x, y) 에서 시계 방향, 끝이 시작점을 살짝 지나침."""
    return [(x, y), (x + w, y), (x + w, y + h), (x, y + h), (x, y - 4)]


def box(cx, cy, w, h) -> list:
    return rect(cx - w / 2, cy - h / 2, w, h)


def arrow(x0, y0, x1, y1, head=26, bend=0.0) -> list:
    """화살표: [몸통, 머리] 두 획. bend = 휨 정도(몸통 길이 비율)."""
    if bend:
        mx, my = (x0 + x1) / 2 - (y1 - y0) * bend, (y0 + y1) / 2 + (x1 - x0) * bend
        body = [((1 - u) ** 2 * x0 + 2 * (1 - u) * u * mx + u * u * x1, (1 - u) ** 2 * y0 + 2 * (1 - u) * u * my + u * u * y1)
                for u in [i / 24 for i in range(25)]]
        dx, dy = x1 - body[-3][0], y1 - body[-3][1]
    else:
        body = [(x0, y0), (x1, y1)]
        dx, dy = x1 - x0, y1 - y0
    a = math.atan2(dy, dx)
    hd = [(x1 + head * math.cos(a + math.radians(150)), y1 + head * math.sin(a + math.radians(150))), (x1, y1),
          (x1 + head * math.cos(a - math.radians(150)), y1 + head * math.sin(a - math.radians(150)))]
    return [body, hd]


def curve(pts, n=40) -> list:
    """점 몇 개를 지나는 부드러운 곡선 (Catmull-Rom)."""
    P = [pts[0]] + list(pts) + [pts[-1]]
    out = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        m = max(2, n // (len(pts) - 1))
        for j in range(m):
            u = j / m
            out.append(tuple(0.5 * ((2 * p1[k]) + (-p0[k] + p2[k]) * u + (2 * p0[k] - 5 * p1[k] + 4 * p2[k] - p3[k]) * u * u
                                    + (-p0[k] + 3 * p1[k] - 3 * p2[k] + p3[k]) * u ** 3) for k in (0, 1)))
    out.append(tuple(pts[-1]))
    return out


def wave(x0, x1, y, amp=10, per=60) -> list:
    n = max(8, int((x1 - x0) / 10))
    return [(x0 + (x1 - x0) * i / n, y + amp * math.sin(2 * math.pi * (x1 - x0) * i / n / per)) for i in range(n + 1)]


def underline(x0, x1, y) -> list:
    return [(x0, y + 3), ((x0 + x1) / 2, y - 2), (x1, y + 4)]


def cross(cx, cy, r=40) -> list:
    return [[(cx - r, cy - r), (cx + r, cy + r)], [(cx + r, cy - r), (cx - r, cy + r)]]


def check(cx, cy, r=40) -> list:
    return [(cx - r, cy), (cx - r * 0.3, cy + r * 0.7), (cx + r, cy - r * 0.8)]


def coin(cx, cy, r=46, mark="$") -> list:
    """동전: 바깥 원 + 안쪽 원 + 표시($ 는 S 자 곡선 + 세로줄)."""
    out = [circle(cx, cy, r), circle(cx, cy, r * 0.74, a0=80, a1=430)]
    if mark == "$":
        s = r * 0.32
        out += [curve([(cx + s, cy - s * 1.2), (cx, cy - s * 1.5), (cx - s, cy - s * 0.8), (cx, cy), (cx + s, cy + s * 0.8),
                       (cx, cy + s * 1.5), (cx - s, cy + s * 1.2)], n=30), [(cx, cy - s * 2), (cx, cy + s * 2)]]
    return out


def umbrella(cx, cy, r=170) -> list:
    """우산 (보험의 상징): 지붕 호 + 아래 물결 3개 + 대 + 손잡이."""
    top = circle(cx, cy, r, a0=180, a1=360, n=36, ry=r * 0.78)
    sc = [(cx - r + i * (2 * r / 3), cy) for i in range(4)]
    scal = []
    for i in range(3):
        a, b = sc[i], sc[i + 1]
        scal += [(a[0] + (b[0] - a[0]) * j / 10, cy - r * 0.16 * math.sin(math.pi * j / 10)) for j in range(11)]
    pole = [(cx, cy - r * 0.78), (cx, cy + r * 1.05)]
    hook = circle(cx - r * 0.16, cy + r * 1.05, r * 0.16, a0=0, a1=180, n=12)
    return [top, scal, pole, hook]


def house(cx, cy, w=220, h=170) -> list:
    """집: 벽 + 지붕 + 문 + 창."""
    x, y = cx - w / 2, cy - h / 2
    return [[(x, y + h), (x, y), (x + w, y), (x + w, y + h), (x - 6, y + h)],
            [(x - 24, y + 6), (cx, y - h * 0.62), (x + w + 24, y + 6)],
            [(cx - w * 0.12, y + h), (cx - w * 0.12, y + h * 0.45), (cx + w * 0.12, y + h * 0.45), (cx + w * 0.12, y + h)],
            rect(x + w * 0.62, y + h * 0.2, w * 0.24, h * 0.24)]


def car(cx, cy, w=300) -> list:
    """자동차 옆모습: 몸통 + 지붕 + 바퀴 둘."""
    h = w * 0.22
    x0, x1, yb = cx - w / 2, cx + w / 2, cy + h / 2
    body = [(x0, yb), (x0, cy - h * 0.1), (x0 + w * 0.2, cy - h * 0.3), (x0 + w * 0.32, cy - h * 1.2), (x0 + w * 0.7, cy - h * 1.2),
            (x0 + w * 0.82, cy - h * 0.3), (x1, cy - h * 0.15), (x1, yb), (x0 + w * 0.85, yb)]
    r = w * 0.1
    return [body, circle(x0 + w * 0.22, yb, r, a0=0, a1=360), circle(x0 + w * 0.78, yb, r, a0=0, a1=360),
            [(x0 + w * 0.36, cy - h * 1.05), (x0 + w * 0.5, cy - h * 1.05), (x0 + w * 0.5, cy - h * 0.35), (x0 + w * 0.3, cy - h * 0.35)]]


def tank(cx, cy, w=420, h=360) -> list:
    """물탱크(저수지) 단면: 위가 열린 통 + 오른쪽 벽 아래 꼭지(옆으로 나와 살짝 꺾임 — 통 아래 이름표를 가로지르지 않게, 2026-11-13).
    물줄기 시작점(통 가운데 기준) = TAP(w, h)."""
    x0, x1, y0, y1 = cx - w / 2, cx + w / 2, cy - h / 2, cy + h / 2
    sx, sy = TAP(w, h)
    return [[(x0 - 18, y0), (x0, y0 + 10), (x0, y1), (x1, y1), (x1, y0 + 10), (x1 + 18, y0)],
            [(x1, cy + sy - 24), (cx + sx, cy + sy - 24), (cx + sx, cy + sy)]]


def TAP(w, h):
    """꼭지 물줄기 시작점 (통 가운데 기준)."""
    return (w / 2 + 40, h / 2 - 22)


def bars(x0, y0, w, h, vals, gap=0.32, log=False) -> list:
    """막대그래프 (바닥 y0, 높이 h 안에): 축 + 막대 획들. vals 는 숫자."""
    vmax = max(math.log10(v) if log else v for v in vals)
    bw = w / len(vals)
    out = [[(x0 - 10, y0), (x0 + w + 10, y0)]]
    for i, v in enumerate(vals):
        hh = h * ((math.log10(v) if log else v) / vmax)
        bx = x0 + i * bw + bw * gap / 2
        out.append([(bx, y0), (bx, y0 - hh), (bx + bw * (1 - gap), y0 - hh), (bx + bw * (1 - gap), y0)])
    return out


def series(x0, y0, w, h, ys, ymin=None, ymax=None) -> list:
    """선 그래프 점들 (가로 고르게)."""
    lo = min(ys) if ymin is None else ymin
    hi = max(ys) if ymax is None else ymax
    return [(x0 + w * i / (len(ys) - 1), y0 - h * (v - lo) / ((hi - lo) or 1)) for i, v in enumerate(ys)]


def person(cx, cy, s=1.0) -> list:
    """작은 사람(머리 원 + 어깨 호) — 막대 인간이 아닌 상반신 실루엣 선."""
    return [circle(cx, cy - 46 * s, 22 * s, a0=-90, a1=275), circle(cx, cy + 30 * s, 46 * s, a0=180, a1=360, n=20, ry=40 * s)]


def train(cx, cy, w=520) -> list:
    """증기 기관차 옆모습 (1951년 워싱턴행)."""
    h = w * 0.3
    x0, yb = cx - w / 2, cy + h / 2
    cab = rect(x0 + w * 0.66, cy - h * 0.6, w * 0.3, h * 1.1)
    boiler = [(x0 + w * 0.66, yb - h * 0.15), (x0 + w * 0.1, yb - h * 0.15), (x0 + w * 0.08, cy - h * 0.25), (x0 + w * 0.66, cy - h * 0.25)]
    stack = [(x0 + w * 0.18, cy - h * 0.25), (x0 + w * 0.16, cy - h * 0.75), (x0 + w * 0.28, cy - h * 0.75), (x0 + w * 0.26, cy - h * 0.25)]
    wheels = [circle(x0 + w * f, yb, w * 0.065, a0=0, a1=360) for f in (0.22, 0.4, 0.58, 0.82)]
    rail = [(x0 - 40, yb + w * 0.07), (x0 + w + 40, yb + w * 0.07)]
    return [boiler, stack, cab, rail] + wheels


def paper(cx, cy, w=300, h=380, lines=6) -> list:
    """문서 한 장 (모서리 접힘 + 글줄)."""
    x, y = cx - w / 2, cy - h / 2
    out = [[(x, y), (x + w - 50, y), (x + w, y + 50), (x + w, y + h), (x, y + h), (x, y - 3)], [(x + w - 50, y), (x + w - 50, y + 50), (x + w, y + 50)]]
    for i in range(lines):
        yy = y + 90 + i * (h - 130) / max(1, lines - 1)
        out.append([(x + 34, yy), (x + w - 34 - (90 if i == lines - 1 else 0), yy)])
    return out


def clock(cx, cy, r=90, hh=10, mm=10) -> list:
    a_h, a_m = math.radians(hh * 30 - 90), math.radians(mm * 6 - 90)
    return [circle(cx, cy, r, a0=-90, a1=268), [(cx, cy), (cx + r * 0.5 * math.cos(a_h), cy + r * 0.5 * math.sin(a_h))],
            [(cx, cy), (cx + r * 0.78 * math.cos(a_m), cy + r * 0.78 * math.sin(a_m))]]


def mill(cx, cy, w=620, h=300) -> list:
    """방직 공장: 긴 벽돌 건물 + 창 줄 + 굴뚝."""
    x, y = cx - w / 2, cy - h / 2
    out = [[(x, y + h), (x, y + h * 0.25), (x + w, y + h * 0.25), (x + w, y + h), (x - 8, y + h)],
           [(x - 14, y + h * 0.27), (x + w * 0.5, y + h * 0.02), (x + w + 14, y + h * 0.27)],
           [(x + w * 0.84, y + h * 0.15), (x + w * 0.84, y - h * 0.55), (x + w * 0.92, y - h * 0.55), (x + w * 0.92, y + h * 0.1)]]
    for r in range(2):
        for c in range(8):
            out.append(rect(x + 28 + c * (w - 56) / 8, y + h * (0.38 + r * 0.3), (w - 56) / 8 * 0.6, h * 0.16))
    return out


# ---------------------------------------------------------------- 화면 조각 (어두운 판)
LIGHT, GOLDT, REDT, GRAYT = "#f3efe6", "#e8c75a", "#d0655b", "#a7a296"
PL = "rgba(6,7,10,0.78)"


def _boxes() -> dict:
    import json
    from pathlib import Path
    p = Path(__file__).with_name("data") / "bf_docs.out.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}


DOCBOX = _boxes()


def doc(t, name, x, y, w, hl=None, rot=0.0, **kw) -> dict:
    """다시 조판한 편지 문장 (eps/data/bf_docs.json → web/assets/img/<name>.jpg) + 형광펜 hl = {형광펜 키: cue|초}."""
    hls = [list(DOCBOX.get(name, {}).get(k, [0, 0, 0, 0])) + [c] for k, c in (hl or {}).items()]
    return I("nxh1_doc", t, img=name, x=x, y=y, w=w, rot=rot, fin=kw.pop("fin", 0.6), grade=kw.pop("grade", "sepia(0.2) brightness(0.78) contrast(1.06)"),
             hl=hls, **{"in": "none", **kw})


def slam(t, s, x, y, size=170, color=GOLD, glow="232,199,90", **kw) -> dict:
    """숫자 쾅 (1.25배에서 제자리로 + 은은한 빛)."""
    return I("nxana_num", t, s=s, x=x, y=y, size=size, color=color, gc=glow, dur=kw.pop("dur", 0.5), **{"in": "none", **kw})


def tankfill(t, x, y, w=420, h=360, level=(0.5, 0.7), lt=(0, 4), srcs=(), tap=None, crack=None, **kw) -> dict:
    """플로트 통 — 지폐 판(2026-11-14)부터 3D 판화 유리 통 (scenes/paper_mint3d.js mint_vat3d: 통·테·받침·꼭지까지 한 조각).
    옛 손그림 통(내용물 bf_tank + 분필 테두리 ch(t, tank(...)))은 kind="bf_tank"."""
    def tv(v):
        return v if isinstance(v, str) else float(v)
    return I(kw.pop("kind", "mint_vat3d"), t, x=x, y=y, w=w, h=h, level=list(level), lt=[tv(v) for v in lt], srcs=[[a, b, tv(c)] for a, b, c in srcs],
             **({"tap": [tap[0], tap[1], tv(tap[2])]} if tap else {}), **({"crack": [crack[0], crack[1], tv(crack[2])]} if crack else {}),
             **{"in": "none", **kw})


# ------------------------------------------------------------------ 2026-11-14 '다채롭게' 도구 (지폐 판 전용 조각)
def etch(t, img, x, y, w, crop=None, ink="ink", zoom=(1.0, 1.06), fin=1.1, **kw) -> dict:
    """옛 판화 그림(bf_eng_*)을 지금 테마 잉크로 위→아래 새김. crop [x, y, w, h] 0~1 · depth 0.6~0.8 이면 배경처럼 덜 움직임."""
    return I("mint_etch", t, img=img, x=x, y=y, w=w, ink=ink, zoom=list(zoom), fin=fin, **({"crop": list(crop)} if crop else {}), **{"in": "none", **kw})


def clip(t, img, x, y, w, rot=0.0, hl=None, ul=None, **kw) -> dict:
    """옛 신문·증권 문서 원본(bf_news_* · bf_sec_*)을 종이 그대로 (판화로 바꾸지 않음 — 글자를 읽을 수 있게).
    hl = [[u0, v0, u1, v1, cue|초]…] 형광펜 (그림 안 0~1 비율) · ul = [[u0, v, u1, cue|초]…] 밑줄."""
    return I("nxh1_doc", t, img=img, x=x, y=y, w=w, rot=rot, news=True, fin=kw.pop("fin", 0.5),
             grade=kw.pop("grade", "sepia(0.35) brightness(0.92) contrast(1.08)"),
             hl=[list(h) for h in (hl or [])], ul=[list(u) for u in (ul or [])], **{"in": "none", **kw})


def plate(t, name, x, y, sub=None, size=50, sub_t=None, **kw) -> dict:
    """지폐 장식 이름표 (사람·회사 소개). sub = 부제(직함·연도), sub_t = 부제가 찍히는 cue."""
    return I("mint_plate", t, s=name, x=x, y=y, size=size, **({"sub": sub} if sub else {}), **({"sub_t": sub_t} if sub_t else {}), **{"in": "none", **kw})


def stacks(t, x, y, w, h, bars, **kw) -> dict:
    """3D 동전 탑 막대그래프. bars = [(값, 아래 이름, 위 숫자 글, 시작 cue|초 또는 None, 종류 'gold'|'red'|'ink')…].
    바닥 = y + h/2 (그 아래 이름 줄이 약 70px), 꼭대기 숫자는 탑 위 약 20px."""
    bb = [[float(b[0]), b[1] if len(b) > 1 else "", b[2] if len(b) > 2 else "", b[3] if len(b) > 3 else None, b[4] if len(b) > 4 else "gold"] for b in bars]
    return I("mint_stacks3d", t, x=x, y=y, w=w, h=h, bars=bb, **{"in": "none", **kw})
