"""housing(4편) 전용 조각 도우미 2 — 유리창(hp_pane)과 시세 종이(hp_sheet). 그림 코드 = web/scenes/paper_hp2.js.

  pane(비트)                그 비트의 유리창 (시간대·문틀 자리·씨앗이 비트마다 다르게 맞춰 둔 것) — 보통은 이것만 부르면 됨
  glass(시간대, …)          초점 나간 창밖: 흐린 자동차 불빛·가로등·신호등·건물 창 (코드로 그림, 진짜 영상 안 씀)
  backdrop("sanggye")       유리창틀 없이 세게 흐린 상계동 낮 사진만 (막대·숫자 뒤 바탕)
  sheet(제목, 값, …)        테이프로 붙인 종이 한 장 (빨간 딱지 tag · 빨간 손글씨 pen · 떨어지기 fall · 쪽지 notes · 줄 strike · 옮기기 move)
  grid(제목, …)             종이 30장 + 빨간 '계약' 도장 23개

시각을 적는 자리(표에 '시각'이라고 적은 것)는 셋 다 됨: 초(그 그림이 시작한 때부터) · cue 이름 · 'cue+0.3' / 'cue-0.2'.
없는 cue 이름은 브라우저 오류로 남아 그리기가 멈춤. 두 조각 모두 자동 효과음이 없으니 소리는 비트 `sfx` 에 따로 적을 것.
"""
from __future__ import annotations

from ._hp_items import FULL, N
from ._kit import I

__all__ = ["MOODS", "DAYS", "PANES", "pane", "glass", "backdrop", "sheet", "grid"]

MOODS = ("rain", "dusk", "night", "cloudy")                          # 비 온 뒤 밤 · 저녁 파랑 · 깊은 밤 · 흐린 낮
DAYS = ("sanggye", "aptrows", "seoul2012")                           # 세게 흐려 바탕으로 쓰는 우리 사진 (글자·사람 못 알아봄)
_OLD = {"clip", "seq", "rate", "off", "need", "crop", "alpha", "room", "eave", "grade", "tint", "fx", "fy", "zoom", "hide"}   # 옛 영상 유리창의 인자: 받아도 그냥 버림 (2026-12-28 영상을 안 쓰게 됨)


def glass(mood: str = "night", t=0, *, seed: int = 0, calm: bool = False, day: str | None = None, gap=None, rail=None, handle: int = 0, lamp: float = 0.5,
          dim: float | None = None, level: float | None = None, traffic: float = 1.0, wet: float | None = None, soft: float | None = None, flow: float | None = None, **kw) -> dict:
    """초점 나간 창밖 (비트 items 의 맨 앞에). 자동차 앞·뒷불빛이 두 방향으로 천천히 흐르고 신호등이 바뀜. 영상·사진을 쓰지 않음.

    mood    "rain" 비 온 뒤 밤(유리에 물방울, 길에 비친 불빛) · "dusk" 저녁 파랑 · "night" 깊은 밤(차·창이 드묾) · "cloudy" 흐린 낮
    seed    거리·간판·차 자리 (비트마다 다르게. 홀수면 길이 왼쪽으로 뻗음)
    calm    True = 앞에 숫자·막대가 있을 때: 흐림 세게, 밝기 절반, 차는 느리게. 먼 풍경이 한쪽으로 한결같이 흐르고(23초까지 한 방향) 창턱 위로 차 불빛이 낮게 지나감 → 막대만 서 있어도 멈춘 화면이 아님
    flow    조용한 판·낮 사진이 옆으로 흐르는 빠르기 배수 (1 = 초당 28px, 낮 사진 44px)
    day     "sanggye"·"aptrows"·"seoul2012" = 유리창틀 없이 세게 흐린 낮 사진만 (backdrop 과 같음) · level 그 밝기 0~1 (기본 0.92, calm 0.74)
    gap     세로 문틀 한 줄의 가운데 x (화면 좌표, None = 없음, 여럿이면 [x, x]) · rail 가로 문틀의 y · handle 문틀 옆 손잡이(1 오른쪽·-1 왼쪽)
    lamp    유리에 비친 가게 안 조명 0~1 (모서리에 번진 따뜻한 빛, flip=True 좌우 바꿈) · traffic 차 수 배수(0 = 없음)
    dim     종이·쪽지가 따뜻하게 어두워지는 만큼 0~1 (안 주면 시간대에 맞춤)
    wet     유리에 맺힌 물방울 0~1 (안 주면 비 온 뒤 밤만 1). 막대 뒤 조용한 창도 유리로 보이게 · soft 흐림 배수 (1 기본, 0.62 = 덜 흐려 빛망울이 작아짐 — 글자·사람은 여전히 못 알아봄)

    예) glass("rain", seed=3, gap=1500)      glass("night", seed=5, calm=True)      glass(day="sanggye", calm=True)
    """
    kw = {k: v for k, v in kw.items() if k not in _OLD}
    if mood not in MOODS:                                            # 옛 부름(첫 칸이 영상 이름)
        assert mood == "" or mood.startswith(("hp_", "gl_")), f"없는 시간대: {mood} (쓸 수 있는 것 {MOODS})"
        mood = "night"
    assert day is None or day in DAYS, f"없는 낮 사진: {day} (쓸 수 있는 것 {DAYS})"
    if isinstance(dim, list):
        dim = None
    opt = dict(day=day, gap=None if day else gap, rail=None if day else rail, handle=handle or None, dim=dim, level=level, calm=calm or None, wet=wet, soft=soft, flow=flow)
    return I("hp_pane", t, mood=mood, seed=seed, lamp=lamp, traffic=traffic, **{k: v for k, v in opt.items() if v is not None}, **{**FULL, **N, **kw})


def backdrop(key: str = "sanggye", t=0, *, calm: bool = True, level: float | None = None, **kw) -> dict:
    """흐린 낮 사진만 (유리창 아님). calm=False 면 덜 흐리고 더 밝음. 예) backdrop("sanggye")"""
    return glass(t=t, day=key, calm=calm, level=level, **kw)


def sheet(title, val=None, x: float = 960, y: float = 440, w: float = 560, t=0, *, h=None, ts: int = 60, vs: int = 96, sub: str | None = None, fix=None, strike=None, up=None,
          pen=None, tag=None, move=None, grow=None, big=None, fall=None, off=None, tilt=None, stick=None, vt=None, notes=None, most: int = 6, rise: float | None = None, quiet=None, seed: int = 0, **kw) -> dict:
    """테이프로 붙인 종이 한 장. 제목·값은 비트 시작부터 다 보이고(빈 상자 없음), 시각에는 '바뀌는 일'만 적음.

    title   제목 한 줄. 바뀌면 [(0, "좋은 자리 아파트"), (시각, "똘똘한 한 채", 88)] — 새 종이띠가 제목 위에 덧붙음
    sub     제목 아래 작은 한 줄 ("매매") — 전단지는 이쪽이 자연스러움 (제목이 주인공, 값 칸·색띠 없음). ss 크기(제목의 0.74배)
    val     값 한 줄 (None = 값도 줄도 안 그림). 바뀌면 [(0, "10억"), (시각, "12억")]
    x, y, w 종이 가운데와 너비. h 를 안 주면 글 줄 수에 맞춰 정해짐 · ts 제목 크기 48~88 · vs 값 크기 72~200 (주인공 숫자)
    tag     [(시각, "값 내림"), (시각, "한 번 더 내림")] 빨간 딱지가 종이 아래 끝에 탁 붙음 — 첫째는 왼쪽, 둘째는 오른쪽 아래로 엇갈려 비스듬히.
            자리를 직접 주려면 (시각, 글, dx, dy[, 기울기]) = 종이 가운데에서 잰 자리 · tz 글자 크기(68)
    pen     (시각, "더 불러도 팔림 ↑"[, 크기 126[, dx, dy]]) 빨간 손글씨가 아래 테두리에 걸쳐 써짐. 끝의 ↑ 는 손으로 그은 화살표. 여러 줄이면 목록으로
    fall    시각 = 완전히 떨어져 화면 밖으로 (테이프·딱지·쪽지도 같이, 1초쯤. 뒤에 아무것도 안 남음). off 는 같은 뜻의 옛 이름
    fix     [(시각, "+2억 원 넘게"[, 크기 110[, 굵기 1]]), …] 빨간 펜 손글씨가 값 아래에 왼쪽부터 한 글자씩 써짐 (자리는 처음부터 비워 둠 — 빈 종이로 보이면 rise)
    rise    1.35 처럼 배율을 주면 손글씨(fix·pen) 자리를 비워 두지 않음: 처음엔 글이 그만큼 크게 종이 한가운데에 있다가, 첫 손글씨 0.45초 전부터 제자리로 올라가며 자리를 내줌
    strike  [시각, …] 값에 빨간 줄 (여러 번이면 엇갈려 그음) · up 시각 = 값 옆에 빨간 위 화살표
    move    [(시각, x, y[, 휘는 폭]), …] 떼어져 들렸다가 호를 그리며 옮겨 붙음 (moveT 0.95초)
    grow    (시각, 배율) 종이가 커짐 · big (시각, 크기) 값 글자만 커짐
    tilt    시각 = 오른쪽 테이프가 떨어져 왼쪽 하나에 매달려 기울어짐 (tiltA 0.17)
    stick   시각 = 그때 새로 붙음 (안 주면 처음부터 붙어 있음) · vt 시각 = 값이 그때 찍힘 (주인공 숫자를 말에 맞출 때만)
    notes   [(시각, 모두 몇 장), …] 집 그림 노란 쪽지 — 종이 둘레에 붙고, 글자 둘레 40px 안에는 안 붙음. 많이 적어도 most(6)장까지만 (12까지: 넷째 줄부터 아래·바깥 줄) · nw 쪽지 크기(140)
    quiet   (시각, None[, 0.25]) 그때부터 0.5초에 걸쳐 종이·글이 0.25배로 어두워짐 (위에 큰 글을 얹을 때 — 글보다 0.5초 먼저 적어야 겹침에 안 걸림)
    row     True = 제목(왼쪽 칸)·값(오른쪽 칸) 한 줄짜리 낮은 종이. cell 제목 칸 비율(0.4)
    그 밖   foot 맨 아래 작은 글(fs 40) · lean 기울기(라디안) · band 인쇄색('#2d4a66') · base 종이색 · vc 값 색 · dim 어둑함(안 주면 유리창을 따라감) · slot

    예) sheet("송파구 아파트", "10억", 560, 430, 640, fix=[("2억", "+2억 원 넘게", 116)])
        sheet("좋은 자리 아파트", sub="매매", w=620, ts=76, pen=("불러도", "더 불러도 팔림 ↑"), notes=[("집은", 2), ("집은+0.5", 4), ("열이면", 6)])
        sheet("팝니다", sub="매매", w=620, ts=120, tag=[("두", "값 내림"), ("낮춰도", "한 번 더 내림")], fall="계획을")
    """
    for z in [ts] + [q[2] for q in (title if isinstance(title, list) else []) if len(q) > 2]:
        assert z >= 44, f"종이 제목은 44px 이상: {z}"
    assert val is None or vs >= 60, f"종이 값은 크게: {vs}"
    assert val is None or sub is None, "val 과 sub 는 둘 중 하나만"
    assert not sub or kw.get("ss", ts * 0.74) >= 40, f"아랫줄은 40px 이상 (ts {ts} 를 키우거나 ss 를)"
    assert not tag or all(len(q) in (2, 4, 5) for q in tag), "tag 는 (시각, 글) 또는 (시각, 글, dx, dy[, 기울기])"
    kw.pop("flood", None)                                            # 옛 인자: 쪽지가 종이를 덮던 것 (이제 글자 둘레를 비움)
    opt = dict(h=h, sub=sub, fix=fix, strike=strike, up=up, pen=pen, tag=tag, move=move, grow=grow, big=big, fall=fall if fall is not None else off, tilt=tilt, stick=stick, vt=vt, notes=notes, quiet=quiet, rise=rise)
    assert rise is None or (1 <= rise <= 1.7 and (fix or pen)), "rise 는 손글씨(fix·pen)가 있는 종이에만, 1~1.7배"
    return I("hp_sheet", t, title=title, val=val, x=x, y=y, w=w, ts=ts, vs=vs, most=most, seed=seed, **{k: v for k, v in opt.items() if v is not None}, **{**N, **kw})


def grid(title: str = "팝니다", nx: int = 6, ny: int = 5, t=0, *, x: float = 960, y: float = 400, w: float = 1780, h: float = 800, ts: int | None = None, sold=None, deal: str = "계약",
         quiet=None, wall=None, seed: int = 0, **kw) -> dict:
    """종이 nx×ny 장(기본 6×5 = 30)이 유리를 채움 + 빨간 '계약' 도장 (c4_why). 바람이 한 번씩 왼쪽에서 오른쪽으로 훑음.

    title   종이마다 같은 글. ts 크기(안 주면 칸에 맞춰 36~64) · pw·ph 종이 크기(기본 칸에 맞춤)
    sold    (시작 시각, 끝 시각, 23) 빨간 '계약' 도장이 왼쪽 위부터 한 줄씩 그 장수만큼 다다닥 찍히고 뚝 멈춤 (도장이 종이 글자를 다 덮음) · dz 도장 글자 크기
            · soldCols 도장을 찍을 칸 수(기본 전부)
    quiet   (시각, [x0, y0, x1, y1][, 0.25]) 그 상자 밑 종이를 0.25배로 (큰 글 자리). 상자 None = 전부
    wall    {"cols": 14, "rows": 11, "n": 152, "at": 시각, "d": 걸리는 초 1.1, "z": 0.46, "box": [글 자리]} 그때 뒤로 물러나며 같은 크기 종이가 n 장까지 드러남.
            이때 도장은 줄 차례가 아니라 글 자리 밖에 흩어져 찍힘. 물러난 뒤에도 글자가 36px 이상이게 ts·dz 를 키울 것
    split   몇째 칸 뒤에 문틀 자리를 비움 (splitW 80) — glass(gap=…) 와 맞출 때 (6칸이면 split=3, gap=x)

    예) grid(sold=("10월", "스물세", 23), quiet=("스물세-0.5", None))
    """
    assert (ts is None or ts >= 36) and (not sold or sold[2] <= (wall["n"] if wall else nx * ny))
    assert not wall or (wall["cols"] * wall["rows"] >= wall["n"] and (ts or 0) * wall["z"] >= 36 and kw.get("dz", 0) * wall["z"] >= 36), "넓은 벽: 물러난 뒤 글자가 36px 보다 작음"
    return I("hp_sheet", t, title=title, grid=[nx, ny], x=x, y=y, w=w, h=h, seed=seed, deal=deal, **{k: v for k, v in (("ts", ts), ("sold", sold), ("quiet", quiet), ("wall", wall)) if v is not None}, **{**N, **kw})


# 비트마다 다른 창: 시간대 · 문틀 자리(gap) · 씨앗. 숫자·막대가 앞에 있으면 calm
PANES = {
    "o_say": dict(mood="rain", gap=1490, seed=0),
    "c1_ten": dict(day="aptrows", calm=False, soft=0.35, level=0.7),           # 유리창 대신 흐린 아파트 줄 (앞 3분의 1 이 빛망울뿐이라는 지적 2026-12-28)
    "c2_one": dict(mood="cloudy", gap=1200, seed=2),
    "c6_cap": dict(mood="night", gap=1660, handle=-1, seed=13, calm=True, wet=1, soft=0.5, traffic=1.2),
    "c6_move": dict(mood="night", gap=250, seed=4, calm=True, wet=1, soft=0.5),
    "c4_why": dict(mood="night", gap=960, seed=5),
    "c5_gangnam": dict(mood="cloudy", gap=400, seed=6),
    "c5_first": dict(day="sanggye", calm=True, soft=0.7),
    "c5_oksu": dict(mood="rain", gap=1560, handle=1, seed=8),
    "e_right": dict(mood="dusk", gap=420, seed=9),
}


def pane(k: str, t=0, **over) -> dict:
    """그 비트에 맞춰 둔 유리창 (PANES). 바꿀 것만 덧붙임. 값의 뜻은 glass 참고. 영상은 하나도 부르지 않음(옛 인자 rate·seq·need·off·crop 은 버려짐).

    k       o_say(비 온 뒤) · c1_ten(흐린 아파트 줄 — 유리창 아님) · c2_one(흐린 낮) · c6_cap·c6_move(밤, 조용히) · c4_why(깊은 밤) · c5_gangnam(흐린 낮) · c5_first(흐린 상계동 낮 — 유리창 아님) · c5_oksu(비 온 뒤) · e_right(저녁)
    예) pane("c1_ten")            pane("c6_move", gap=1700)            pane("o_say", calm=True)
    """
    return glass(t=t, **{**PANES[k], **over})
