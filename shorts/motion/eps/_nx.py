"""어둡고 신비로운 판(look='noir') 도우미 — 세 가지를 섞음 (2026-11-10 사용자 선택: '셋 다 섞기')
- 우주·추상: 오프닝·개념(믿음·지능·계산) → space · net · flow · orb
- 실사: 핵심 사건(인물·장소·문서) → cine (영화 색, 가장자리가 어둠으로 녹음, 천천히 다가감, 빛 번짐)
- 선 그림: 설명(원리·연표·비교) → dicon · dpath (분필빛 선이 그려짐)
JS: shorts/motion/web/scenes/paper_noir.js. 좌표는 패널 1920×880 기준.
(2026-12-19 부품 정리: 오픈AI 편 _oa_nx.py 였던 것 — 앤트로픽·엔비디아·버핏 편도 같이 써서 공용 이름으로 옮김)"""
from ._kit import I


def space(t=0, seed=7, n=420, drift=6, neb=True, a=1.0, x=960, y=440, w=2200, h=1200, **kw) -> dict:
    """깊은 우주 바탕 (별 세 겹 + 성운). 화면에 고정(depth 0) — 목록 맨 앞에. 세로 쇼츠는 x=540, y=480, w=1300, h=1100."""
    return I("nx_space", t, x=x, y=y, w=w, h=h, seed=seed, n=n, drift=drift, neb=neb, a=a, depth=0, **{"in": "none", **kw})


def net(t, x=960, y=440, w=900, h=460, layers=(3, 5, 6, 5, 2), grow=1.6, **kw) -> dict:
    """빛나는 신경망: 층마다 점이 생기고 선이 자라며, 빛 알갱이가 선을 타고 흐름."""
    return I("nx_net", t, x=x, y=y, w=w, h=h, layers=list(layers), grow=grow, **{"in": "none", **kw})


def flow(t, x0, y0, x1, y1, n=46, speed=0.35, bend=0.2, **kw) -> dict:
    """빛 알갱이 흐름 (x0,y0 → x1,y1)."""
    return I("nx_flow", t, x=x0, y=y0, to=[x1, y1], n=n, speed=speed, bend=bend, **{"in": "none", **kw})


def orb(t, x=960, y=440, r=120, **kw) -> dict:
    """빛나는 핵 (고리 셋이 천천히 돔)."""
    return I("nx_orb", t, x=x, y=y, r=r, **{"in": "none", **kw})


def cine(t, x, y, w, h, img=None, clip=None, zoom=(1.0, 1.08), feather=0.22, **kw) -> dict:
    """영화 같은 실사: img(사진) 또는 clip(영상). 눌러진 색, 가장자리가 어둠으로 녹음, 천천히 다가감."""
    src = {"img": img} if img else {"clip": clip}
    return I("nx_cine", t, x=x, y=y, w=w, h=h, zoom=list(zoom), feather=feather, **src, **{"in": "none", **kw})


def dicon(t, name, x, y, s=1.0, draw=1.4, **kw) -> dict:
    """분필빛 선 그림 아이콘이 왼→오로 그려짐."""
    return I("nx_draw", t, icon=name, x=x, y=y, s=s, draw=draw, **{"in": "none", **kw})


def dpath(t, paths, draw=1.4, width=3.5, **kw) -> dict:
    """분필빛 선이 길이를 따라 그려짐. paths = [[[x,y],…], …] (패널 절대 좌표)."""
    return I("nx_draw", t, paths=[[list(p) for p in ps] for ps in paths], x=0, y=0, draw=draw, width=width, **{"in": "none", **kw})


# ---- 맞춤 은유 그림용 (2026-11-10 2차: 영상미 풍부함) — JS: paper_noir.js 아래쪽
def ground(t=0, hy=470, vx=960, speed=0.08, a=1.0, **kw) -> dict:
    """원근 밤 들판: 지평선과 소실점으로 모이는 땅 격자, 앞으로 천천히 다가옴. 화면 고정(depth 0)."""
    return I("nx_ground", t, x=0, y=0, hy=hy, vx=vx, speed=speed, a=a, depth=0, **{"in": "none", **kw})


def rain(t, x, y, w=360, top=520, n=120, speed=0.45, **kw) -> dict:
    """하늘에서 빛 알갱이가 쏟아져 (x, y) 한곳에 모임."""
    return I("nx_rain", t, x=x, y=y, w=w, top=top, n=n, speed=speed, **{"in": "none", **kw})


def gate(t, x, y, w=300, h=420, draw=2.0, beam=True, **kw) -> dict:
    """빛나는 문(아치). (x, y) = 문 바닥 가운데."""
    return I("nx_gate", t, x=x, y=y, w=w, h=h, draw=draw, beam=beam, **{"in": "none", **kw})


def hang(t, x, y, length=380, r=90, cut=None, **kw) -> dict:
    """실 한 가닥에 매달린 빛 덩어리. (x, y) = 매다는 점. cut = 붉은 선이 실을 긋는 cue 이름."""
    return I("nx_hang", t, x=x, y=y, len=length, r=r, **({"cut": cut} if cut else {}), **{"in": "none", **kw})


def morph(t, x, y, w, h, img, img2, at="2.0", dur=2.4, **kw) -> dict:
    """전 → 후 사진이 빛나는 훑기 선으로 바뀜. at = 바뀌기 시작하는 cue 이름(또는 초)."""
    at_v = float(at) if isinstance(at, (int, float)) or str(at).replace(".", "", 1).isdigit() else at
    return I("nx_morph", t, x=x, y=y, w=w, h=h, img=img, img2=img2, at=at_v, dur=dur, **{"in": "none", **kw})


def const(t, x, y, pts, draw=2.2, **kw) -> dict:
    """별자리: 별이 하나씩 켜지고 선으로 이어짐. pts 는 (x, y) 기준 상대 좌표."""
    return I("nx_const", t, x=x, y=y, pts=[list(p) for p in pts], draw=draw, **{"in": "none", **kw})


def qmark(scale=1.0) -> list:
    """물음표 모양 별자리 점."""
    import math
    arc = [(math.cos(math.radians(a)) * 80, -110 + math.sin(math.radians(a)) * 80) for a in range(200, 395, 28)]
    pts = arc + [(28, -10), (0, 20), (0, 50)]
    return [(round(x * scale), round(y * scale)) for x, y in pts]


# ---- 3차 (영상미 6 → 8): 원근 땅 사진 + 입체 건물 + 점선 길 · 사진 → 분필 선 그림 · 움직이는 선
def plane(t, x, y, img, w=1100, h=760, lay="0.6", ldur=2.2, hy=-260, ny=380, wn=1900, zf=5, blocks=(), path=(), pathT=None, marks=(), **kw) -> dict:
    """사진이 원근으로 눕혀져 땅이 되고, 그 위로 입체 건물(blocks)이 솟고, 점선 길(path)과 표시(marks)가 그려짐.
    blocks = [(u, v, 폭, 깊이, 높이, 솟는 cue|초, 불켜짐, 추정)] · path = [(u, v)…] · marks = [(u, v, 글, cue|초)] — u, v 는 사진 안 0~1."""
    def tv(v):
        return float(v) if isinstance(v, (int, float)) or str(v).replace(".", "", 1).isdigit() else v
    return I("nx_plane", t, x=x, y=y, img=img, w=w, h=h, lay=tv(lay), ldur=ldur, hy=hy, ny=ny, wn=wn, zf=zf,
             blocks=[[b[0], b[1], b[2], b[3], b[4], tv(b[5]), (b[6] if isinstance(b[6], bool) else tv(b[6])), bool(b[7])] for b in blocks],
             path=[list(p) for p in path], pathT=tv(pathT) if pathT is not None else 0, marks=[[m[0], m[1], m[2], tv(m[3])] + list(m[4:5]) for m in marks],
             **{"in": "none", **kw})


def trace(t, x, y, w, h, img, at="2.0", dur=1.8, zoom=(1.0, 1.06), **kw) -> dict:
    """사진이 같은 모습의 분필 선 그림으로 바뀜 (가장자리 찾기). at = 바뀌기 시작 cue|초."""
    at_v = float(at) if str(at).replace(".", "", 1).isdigit() else at
    return I("nx_trace", t, x=x, y=y, w=w, h=h, img=img, at=at_v, dur=dur, zoom=list(zoom), **{"in": "none", **kw})


def mline(t, a, b, dur=1.4, **kw) -> dict:
    """선이 a([[x,y],[x,y]])에서 b 로 움직임 — 앞 장면의 선이 다음 장면의 지평선이 되는 식의 이어 붙이기."""
    return I("nx_mline", t, x=0, y=0, a=[list(p) for p in a], b=[list(p) for p in b], dur=dur, **{"in": "none", **kw})


def phone(t, x, y, text="오늘 저녁 메뉴는", chips=(), pick=None, typeT=0, w=420, **kw) -> dict:
    """어두운 유리 휴대폰 (빛나는 테두리 · 글 쳐짐 · 추천 낱말 · 고른 낱말 금빛). chips = [(글, cue|초)…], pick = (번호, cue|초)."""
    return I("nx_phone", t, x=x, y=y, w=w, text=text, chips=[list(c) for c in chips], typeT=typeT,
             **({"pick": list(pick)} if pick else {}), **{"in": "none", **kw})


def scale(t, x, y, a, b, c, crack=None, la="크기", lb="전기", lc="믿음", bl=380, **kw) -> dict:
    """분필빛 저울: a 에 왼쪽 접시로 칩이 떨어져 기울고, b 에 오른쪽으로 번개가 내려와 균형, c 에 받침점 '믿음' 빛, crack 에 금이 감. (x, y) = 받침점."""
    return I("nx_scale", t, x=x, y=y, a=a, b=b, c=c, la=la, lb=lb, lc=lc, bl=bl, **({"crack": crack} if crack else {}), **{"in": "none", **kw})


def tower(t, x, y, w=360, h=560, draw=1.6, steam=0.8, **kw) -> dict:
    """분필빛 냉각탑 (아래에서 위로 그려지고 김이 피어오름). (x, y) = 바닥 가운데."""
    return I("nx_tower", t, x=x, y=y, w=w, h=h, draw=draw, steam=steam, **{"in": "none", **kw})
