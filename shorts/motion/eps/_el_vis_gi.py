"""전기요금 2판 화면 — 기 파트 (g_hook ~ g_until). 근거 = docs/편/elec/06_샷표.md, 공통 자리 = _el_kit.py. 왼쪽 = 공장, 오른쪽 = 우리 집.

시각은 모두 낱말(목소리가 바뀌어도 따라감). 효과음은 _el_sound.py 가 낱말에 맞춰 넣으므로 조각의 자동 소리는 끔(_quiet).
출처는 src() 로만(화면에 안 나오고 출처 파일로).
"""
from __future__ import annotations

from ._cutkit import fl, num, ph, shot, title
from ._el_kit import LEAN, el, src, tag

NONE = {"in": "none"}                                                  # 처음부터 서 있음
S_ASK = "삼성전자·SK하이닉스 전기요금 5년 치 선납 제안: 세계일보 2026-10-24, 한국경제 2026-09-14"
S_BEST = "2025년 한전 영업이익 13조 5,248억 원(창사 최대, 연결), 앞 기록 2016년 12조 원: 뉴시스 2026-02-26"
S_PRICE = "2025년 평균 판매단가(산업용 181.90원 · 주택용 158.97원, 부가세·기금 뺀 값): 전력통계정보시스템 EPSIS"
YEARS = ["2027", "2028", "2029", "2030", "2031"]                       # 제안에 적힌 다섯 해 (F210)
WHO = (("삼성전자", 505), ("SK하이닉스", 1415))
SMALL, BIG = (362, 1558, 690, 1.05), (650, 1.5)                        # 봉투: 청구서가 들어가는 자리(왼쪽 x, 오른쪽 x, y, 크기) → 앞으로 다가온 자리(y, 크기)
LAND = "달라고+0.8"                                                    # 청구서가 봉투에 다 내려앉는 때
COIN = 0.5                                                             # 동전 한 층 = 5천억 원 (2016년 12조 = 24층, 2025년 13.5조 = 27층)
T16, T25 = round(12.0 / COIN), round(13.5248 / COIN)
TOWN = dict(f=dict(what="factory", x=300, y=518, s=0.6, c="#8d98a3"), h=dict(what="house", x=1640, y=470, s=0.84))      # g_price: 값이 붙기 전과 뒤가 같은 자리
WIRES = (([[690, 210], [385, 462]], 24, 34), ([[1230, 210], [1620, 330]], 7, 40))
PROPS = ((1500, 486, 76), (1262, 640, 58))                             # 어둠 속 받친 것: 땅 x, 기둥에 닿는 y(변압기 아래), 굵기
NAVY_POST = dict(x=960, y=1060, s=1.32, tilt=LEAN["start"], fw=0, hw=0, night=1)      # 꼭대기만 보이는 기둥 (밑동은 화면 밖)


def _cam(*rows) -> list:
    """[시각, x, y, 배율] — 화면이 바탕(1920×1080) 밖을 비추지 않게 가운데를 안으로 당김."""
    return [[t, min(max(x, 960 / z), 1920 - 960 / z), min(max(y, 540 / z), 1080 - 540 / z), z] for t, x, y, z in rows]


def _back_off(word: str, d: float, z0: float, n: int = 10) -> list:
    """왼쪽 끝을 붙든 채 배율 z0 → 1 로 물러남 (가운데와 배율을 따로 움직이면 왼쪽 번호찰이 잠깐 잘림)."""
    out = []
    for i in range(n + 1):
        q = i / n
        z = z0 + (1 - z0) * q * q * (3 - 2 * q)
        out.append([f"{word}+{d * q:.3f}", 960 / z, 522 + 18 * q, z])
    return out


ENTER = {"el_post": "none", "el_wire": "none", "ev_env": "slide"}      # cut_el.js·cut_ev.js 가 적어 둔 등장 방식 (엔진의 C.kind 이 읽지 않아 여기서 적음)


def _quiet(vis: dict) -> dict:
    """조각의 자동 소리를 끄고 등장 방식을 채움."""
    def walk(els):
        for e in els:
            e.setdefault("sfx", [])
            if e["k"] in ENTER:
                e.setdefault("in", ENTER[e["k"]])
            walk(e.get("els") or [])
    for shots in vis.values():
        for s in shots:
            walk(s["els"])
    return vis


def _dim() -> list:
    return [["전기를", 0], ["쓸+0.25", 1]]


def _two() -> list:
    """빈 봉투 둘이 놓이고, 이름이 불릴 때 겉에 적힘."""
    out = []
    for (who, x), land, word in zip(WHO, ("보도에-0.27", "보도에+0.2"), ("삼성전자와", "SK하이닉스에")):
        base = dict(x=x, y=530, s=1.55)
        out += [el("ev_env", land, te=word, **base), el("ev_env", word, lab=who, **base, **NONE)]
    return out


def _top(y: float, s: float, n: int) -> float:
    """동전 탑(ev_gi_tower) 뒷줄 윗면의 화면 y."""
    return y - s * (n * 21 + 34)


def _five() -> list:
    """청구서 다섯 장이 겹쳐 묶이고, 빈 종이 두 벌로 나뉘어 두 봉투 입으로 내려앉음."""
    xl, xr, y, z = SMALL
    envs = [dict(x=x, y=y, s=z) for x in (xl, xr)]
    return [*[el("ev_env", 0, open=[["미리", 0], ["달라고", 1]], te=LAND, **e, **NONE) for e in envs],                       # 봉투 뒤쪽(덮개가 열려 기다림)
            el("ev_gi_bills", 0, x=960, y=62, s=0.88, yrs=YEARS, v=[["5년-0.08", 0], ["5년+1.1", 5]], st=[["전기요금을+0.35", 0], ["미리", 1]], m=[["달라고-0.05", 0], [LAND, 1]],
               to=[[xl, y], [xr, y]], es=z, te=LAND),
            tag("미리", "25조 원", 960, 782, size=136, al="c"),                                                                # 묶음 아래 빈 자리
            *[el("ev_env", 0, lab=who, st=-1, v=[[LAND, 0], [LAND, 5]], **e, **NONE) for (who, _x), e in zip(WHO, envs)]]      # 봉투 앞쪽


def _back() -> list:
    """앞 장면 끝과 똑같은 그림에서 이어짐: 봉투 둘이 앞으로 다가오고, 이자 쪽지를 붙여 내밀면 청구서만 위로 빠져나가고, 빈 봉투가 미끄러져 돌아옴."""
    xl, xr, y0, z0 = SMALL
    y1, z1 = BIG
    k, a, b = z0 / z1, "이자까지-0.62", "이자까지-0.04"
    out = [tag(0, "25조 원", 960, 782, size=136, al="c", te="이자까지-0.6", **NONE)]
    for (who, x), x0 in zip(WHO, (xl, xr)):
        env = dict(x=x, y=y1, s=z1)
        near = dict(px=x, py=y1)
        size = lambda: [[a, k], [b, 1]]                                                                                       # noqa: E731
        trip = lambda d=((x0 - x) / k, (y0 - y1) / k): [[a, *d], [b, 0, 0], ["두-0.04", 0, 0], ["받아들이지-0.04", 0, -400], ["받아들이지+0.4", 0, 0]]      # noqa: E731
        out += [el("ev_env", 0, lab=who, st=-1, v=[["두+0.02", 5], ["받아들이지+0.02", 0]], open=[["받아들이지", 0], ["받아들이지+0.02", 1]], sc=size(), mv=trip(), **near, **env, **NONE),
                el("ev_gi_mouth", 0, lv=[["받아들이지+0.3", 0], ["받아들이지+0.68", 1]], mv=trip(), **env), tag("이자까지", "+ 이자", x, 836, size=84, al="c", mv=trip()[1:])]
    return out


VIS = {
    "g_hook": [shot(fl("el_linemen", 11.75, z=1.0, grad="b", ga=0.25, dark=0.0, br=1.06, sat=1.05), src(0, S_ASK),
                    cam=_cam([0, 960, 540, 1.03], ["25조", 900, 525, 1.10], ["25조+0.7", 760, 500, 1.34], ["한전이", 770, 505, 1.36], ["한전이+1.0", 985, 575, 1.1], ["했습니다+1.2", 990, 560, 1.06]))],

    "g_two": [shot("wood", *_two(), src("보도에", S_ASK), at="보도에-0.2", cam=_cam([0, 960, 540, 1.0], ["5년", 960, 556, 1.05])),
              shot("wood", *_five(), src("미리", S_ASK), at="5년", cam=_cam([0, 960, 540, 1.0], ["미리", 960, 540, 1.03], ["달라고", 960, 540, 1.03], ["달라고+0.9", 960, 556, 1.0]))],

    "g_empty": [shot("wood", *_back(), src("이자까지", S_ASK), cam=_cam([0, 960, 540, 1.0], ["받아들이지+0.3", 960, 540, 1.01], ["받아들이지+1.3", 960, 566, 1.05]))],

    "g_record": [shot(fl("el_bucket", 0.9, rate=1.5, z=[1.62, 1.8], fx=[0.84, 0.95], fy=[0.3, 0.2], grad="b", ga=0.25, dark=0.0, br=1.24, sat=1.05), src(0, S_BEST), at=0.3),
                 shot("dark",
                      el("rect", 0, x=-60, y=858, w=2040, h=300, c="#2a1c12", **NONE), el("rect", 0, x=-60, y=858, w=2040, h=8, c="#6a4a30", **NONE),
                      el("ev_gi_glow", "2025년이거든요", x=1290, y=470, r=760, al=0.42, lv=[[0, 0], [0.4, 1]]),
                      el("line", 0, pts=[[330, _top(888, 0.92, T16)], [1610, _top(888, 0.92, T16)]], c="rgba(255,255,255,0.8)", w=6, dash=[26, 20], d=0),      # 앞 기록의 높이
                      el("ev_gi_tower", 0, x=560, y=888, s=0.92, n=T16, dim=1), title(0, "2016년", x=560, y=_top(888, 0.92, T16) - 104, size=130, al="c", **NONE),
                      el("ev_gi_tower", 0, x=1290, y=888, s=0.92, v=[[0, 3], ["해가", T16 - 2], ["2025년이거든요-0.05", T16 - 1], ["2025년이거든요+0.3", T25]]),
                      title("2025년이거든요+0.08", "2025년", x=1290, y=_top(888, 0.92, T25) - 136, size=200, al="c", c="y"), src("2025년이거든요", S_BEST),
                      at="가장", cam=_cam([0, 940, 640, 1.2], ["해가", 950, 620, 1.16], ["2025년이거든요+0.3", 960, 540, 1.0], ["2025년이거든요+1.4", 980, 535, 1.03])),
                 shot("concrete",
                      el("ev_gi_trunk", 0, x=330, w=400), el("el_wire", 0, pts=[[510, 268], [1990, 236]], w=10, c="#15181b", sag=60, d=0.01, flow=0),
                      el("ev_gi_hang", "바로-0.1", x=915, y=300, s=1.1, lab="삼성전자", j=0, m=[["이듬해입니다-0.2", 0], ["이듬해입니다+0.3", 1]], mv=[["바로-0.1", 1300, -22], ["바로+0.34", 0, 0]]),
                      el("ev_gi_hang", "바로-0.1", x=1535, y=294, s=1.1, lab="SK하이닉스", j=1.3, m=[["이듬해입니다-0.08", 0], ["이듬해입니다+0.42", 1]], mv=[["바로-0.1", 1300, -22], ["바로+0.34", 0, 0]]),
                      el("ev_gi_plate", 0, x=330, y=520, s=1.12, vals=[[0, "2025"], ["바로", "2026"]]),
                      src("이듬해입니다", S_ASK), at="손님한테", cam=_cam([0, 440, 522, 2.12], *_back_off("바로", 0.38, 2.22), ["이듬해입니다+0.9", 965, 535, 1.04]))],

    "g_cheap": [shot(ph("el_winternight", z=[1.14, 1.4], fx=0.55, fy=1.0, grad="b", ga=0.5, dark=0.0, br=1.3),
                     el("ev_gi_dark", "우리-0.45", y=-500, y2=560, al=0.66, **{"in": "fade"}, ind=0.5),                       # 두 집만 남게 사진을 가라앉힘
                     el("el_wire", "우리-0.35", pts=[[1010, -30], [1470, 352]], w=9, c="#dbe7ff", sag=80, d=0.5, n=4),
                     el("ev_gi_night", "우리-0.15", what="house", x=1470, y=762, s=1.34, rim=1, lit=[["집에는+0.05", 0], ["집에는+0.2", 1]]),
                     el("el_wire", "공장보다-0.25", pts=[[910, -30], [600, 420]], w=28, c="#dbe7ff", sag=80, d=0.4, n=4),
                     el("ev_gi_night", "공장보다-0.1", what="factory", x=430, y=762, s=1.3, rim=1),
                     title("공장보다", "공장", x=430, y=852, size=130, al="c"), title("싸게", "우리 집", x=1480, y=852, size=130, al="c"), src("싸게", S_PRICE))],

    "g_heater": [shot("wall",
                      el("rect", 0, x=-60, y=812, w=2040, h=340, c="#35261a", **NONE), el("rect", 0, x=-60, y=-60, w=2040, h=1200, c="rgba(12,15,26,0.56)", **NONE),
                      el("ev_gi_glow", "견주기", x=560, y=830, r=760, rgb="255,120,40", al=0.42, lv=[[0, 0], ["1,000와트", 0.35], ["전기난로를+0.5", 1], ["만큼을", 1], ["칸이라고+0.1", 0.25]]),
                      el("el_heater", 0, x=560, y=488, s=1.56, on=[[0, 0.2], ["견주기", 0.24], ["1,000와트", 0.42], ["전기난로를+0.5", 1], ["만큼을", 1], ["칸이라고+0.1", 0.3]], **NONE),
                      el("ev_gi_knob", 0, x=560, y=488, s=1.56, v=[["1,000와트-0.02", 20], ["1,000와트+0.2", 100]], lamp=1),
                      el("ev_gi_badge", "1,000와트", s="1,000W", x=966, y=650, size=200, sc=[["한 시간-0.4", 1], ["한 시간", 0.62]], py=744, te="만큼을-0.1"),
                      el("ev_clock", "한 시간-0.25", x=1420, y=318, s=0.84, v=[["한 시간", 7], ["만큼을", 8]], **{"from": 7}, te="만큼을+0.1"),
                      el("ev_gi_glow", "만큼을", x=560, y=450, x2=1400, y2=480, r=330, core=46, arc=160, lv=[[0, 0.1], [0.45, 1]], m=[["만큼을+0.35", 0], ["칸이라고", 1]], te="칸이라고+0.05"),
                      el("ev_cell", "칸이라고-0.08", x=1400, y=500, s=3.1, **{"in": "drop"}, dist=120),
                      src("1,000와트", "1kW를 한 시간 = 1kWh: 대한민국 정책브리핑 2023-03-23"),
                      at=0.3, cam=_cam([0, 640, 500, 1.32], ["1,000와트-0.25", 740, 508, 1.25], ["1,000와트+0.3", 960, 540, 1.0], ["만큼을", 960, 540, 1.02], ["할게요+0.4", 975, 530, 1.05]))],

    "g_price": [shot("navy",
                     el("el_post", 0, **NAVY_POST),
                     *[el("el_wire", 0, pts=pts, w=w, c="#aeb6c0", sag=sag, d=0.5, n=2, sp=200) for pts, w, sag in WIRES],
                     el("ev_gi_glow", 0, x=1640, y=500, r=330, al=0.6), el("el_icon", 0, **TOWN["f"], **NONE), el("el_icon", 0, **TOWN["h"], **NONE),
                     el("ev_gi_plate", "2025년-0.15", x=960, y=720, s=1.0, vals=[[0, "2025"]], **{"in": "drop"}),
                     el("ev_cell", "2025년-0.15", x=430, y=782, s=1.62, **{"in": "drop"}), el("ev_cell", "2025년+0.25", x=1480, y=782, s=1.62, **{"in": "drop"}),
                     src("2025년", S_PRICE), cam=_cam([0, 965, 470, 1.12], ["세금", 965, 475, 1.11], ["2025년", 965, 540, 1.03], ["공장은", 970, 540, 1.016])),
                shot(fl("el_crane", 0.0, rate=1.9, z=[1.02, 1.14], fx=0.35, grad="b", ga=0.7, dark=0.05, br=1.18, sat=1.1),
                     title("공장은", "공장", x=92, y=215, size=200), num("182원을-0.05", "182원", x=80, y=690, size=470, c="r"), src("182원을", S_PRICE), at="공장은"),
                shot("navy",
                     el("el_post", 0, **NAVY_POST),
                     *[el("el_wire", 0, pts=pts, w=w, c="#aeb6c0", sag=sag, d=0.01, n=2, sp=200) for pts, w, sag in WIRES],
                     el("el_icon", 0, **TOWN["f"], **NONE), title(0, "공장", x=478, y=572, size=116, **NONE), num(0, "182원", x=430, y=786, size=276, c="r", al="c", **NONE),
                     el("ev_gi_glow", "집은+0.1", x=1640, y=500, r=330, al=0.6), el("el_icon", 0, **TOWN["h"], **NONE), title("집은", "우리 집", x=1130, y=572, size=116),
                     num("159원을-0.05", "159원", x=1480, y=786, size=276, c="B", al="c", px=1480, py=786, sc=[[0, 1.12], ["냈습니다", 1.12], ["냈습니다+0.45", 1]]),
                     src("집은", S_PRICE), at="집은", trans="whip", cam=_cam([0, 975, 540, 1.016], ["냈습니다", 975, 540, 1.016], ["냈습니다+0.5", 960, 540, 1.0]))],

    "g_until": [shot(ph("el_nightview", z=[1.5, 1.62], fx=0.93, fy=[0.3, 1.0], grad="b", ga=0.3, dark=0.0, br=1.35), src(0, S_PRICE), at=0.45),
                shot("navy",
                     el("ev_gi_glow", 0, x=1180, y=720, r=820, rgb="104,136,190", al=0.5),
                     *[el("ev_gi_prop", 0, x=x, y=914, x2=968, y2=y2, w=w, sil=1, lv=_dim()) for x, y2, w in PROPS],        # 무엇인지 안 보이는 검은 윤곽(기둥 뒤)
                     el("el_post", 0, x=960, y=912, s=1.24, tilt=LEAN["start"], night=1),
                     el("ev_gi_dark", 0, y=430, y2=900, al=0.84),
                     el("rect", 0, x=-60, y=913, w=2040, h=400, c="#090c12", **NONE),
                     at="이", cam=_cam([0, 960, 345, 1.56], ["쓸+0.1", 1118, 683, 1.36], ["있을까요+1.3", 1126, 689, 1.39]))],      # 끝 자리 = 승 첫 장면(1100,724,1.66)과 기둥·땅이 화면에서 같은 곳
}
_quiet(VIS)
