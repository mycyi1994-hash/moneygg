"""housing(4편) 전용 조각 도우미 2 — 중개소 유리창(hp_glass)과 시세 종이(hp_sheet). 그림 코드 = web/scenes/paper_hp2.js.

  pane(비트)                그 비트의 유리창 (비친 거리·시간대·문틀 자리·가게 안이 비트마다 다르게 맞춰 둔 것) — 보통은 이것만 부르면 됨
  glass(구간, …)            유리창 앞에 선 눈: 진짜 거리 영상이 좌우로 뒤집혀 비침 (비트의 첫 조각으로)
  sheet(제목, 값, …)        유리에 테이프로 붙인 종이 한 장 (고침·줄·옮기기·떨어지기·기울기·쪽지·흐려짐)
  grid(제목, 칸, 줄, …)     작은 종이 여러 장 + 빨간 '계약' 딱지
  CUT                       샷표 3.3절 자르기 값(기사·번호가 안 보이게) — glass 가 구간 이름으로 알아서 씀

시각을 적는 자리(표에 '시각'이라고 적은 것)는 셋 다 됨: 초(그 그림이 시작한 때부터) · cue 이름 · 'cue+0.3' / 'cue-0.2'.
없는 cue 이름은 브라우저 오류로 남아 그리기가 멈춤. 두 조각 모두 자동 효과음이 없으니 소리는 비트 `sfx` 에 따로 적을 것.
"""
from __future__ import annotations

from ._hp_items import CEN, FOOTAGE, FULL, N
from ._kit import I

__all__ = ["CUT", "PANES", "pane", "glass", "sheet", "grid"]

# 읽히면 안 되는 간판을 따라가는 자리 (원본 화면의 천분율 x,y · 프레임 2장마다) — 색·모양 추적으로 잰 값, 비침에서 그 자리만 제 색으로 뭉갬
#   hill_alley = 절 표시가 있는 점집 간판(좌우로 뒤집히면 나치 문양처럼 보임) · blvd = 햄버거 가게 표지(뒤집어도 읽힘)
_HILL = (
    "406,171 415,168 408,194 390,204 390,211 388,210 384,214 369,246 342,258 343,253 348,241 349,232 347,236 351,306 353,332 361,393 359,403 362,410 364,414 365,418 360,420 "
    "360,420 360,370 363,292 366,278 368,267 372,264 376,260 379,262 382,264 389,275 389,302 375,328 368,329 368,318 374,292 372,298 370,350 372,397 374,402 376,397 378,380 "
    "382,357 380,335 380,318 386,249 388,209 397,179 399,186 397,190 406,201 407,202 407,202 406,238 406,279 402,314 397,314 402,312 407,300 407,302 407,318 406,334 403,340 "
    "410,342 408,342 392,346 388,357 362,362 366,362 366,365 366,370 365,370 368,368 370,335 373,312 385,306 387,311 384,314 390,310 392,300 415,288 426,290 440,290 441,298 "
    "435,296 432,293 430,292 434,303 423,311 416,310 411,308 410,306 413,306 412,308 406,311 357,330 342,332 349,330 364,324 362,328 362,347 356,346 353,344 353,344 350,344 "
    "353,372 352,382 353,400 346,382 348,370 350,335 350,330 349,321 349,293 348,248 343,170 346,164 344,165 341,164 338,165 329,170 328,170 329,173 324,200 320,216 320,217 "
    "320,216 324,220 ")
_BLVD = (
    "641,232 645,223 648,221 654,218 657,216 657,212 644,214 635,221 631,231 634,229 640,229 645,227 648,223 668,214 676,216 680,212 686,208 688,210 693,216 696,227 697,255 "
    "686,266 683,264 689,260 668,266 665,266 683,260 688,258 690,256 712,245 717,242 ")


def _pts(s: str) -> list:
    return [[int(v) / 1000 for v in q.split(",")] for q in s.split()]


HIDE = {
    "hp_b_hill_alley": {"t0": 0, "dt": 2 / 30, "p": _pts(_HILL), "w": [0.024, 0.053], "h": [0.09, 0.145]},
    "hp_a_blvd": {"t0": 3.8, "dt": 2 / 30, "p": _pts(_BLVD), "w": [0.022, 0.03], "h": [0.036, 0.05]},
}
# 강변 아파트: 카메라가 위아래로 크게 흔들려 고정 자르기로는 빈 하늘만 남음 → 건물을 따라가는 세로 자리 (0.1초마다)
_RIVER = {"t0": 0, "dt": 0.1, "v": [
    0.678, 0.771, 0.908, 0.929, 0.926, 0.901, 0.897, 0.667, 0.517, 0.391, 0.346, 0.367, 0.399, 0.396, 0.403, 0.407, 0.387, 0.31, 0.257, 0.234, 0.257, 0.287, 0.287, 0.294, 0.31, 0.307, 0.298, 0.273, 0.209, 0.153, 0.096, 0.096, 0.089, 0.084, 0.08, 0.071, 0.068, 0.059,
    0.055, 0.016, 0, 0, 0, 0, 0, 0, 0.043, 0.075, 0.18, 0.237, 0.25, 0.246, 0.205, 0.205, 0.193, 0.193, 0.198, 0.205, 0.198, 0.201, 0.201, 0.209, 0.214, 0.209, 0.205, 0.214, 0.209, 0.148, 0.1, 0.089, 0.089, 0.089, 0.08, 0.075, 0.052]}

# 구간: (zoom, fx, fy) — 샷표 3.3절. 좌우 뒤집기 전 원본 기준 (기준 창 1960×898)
#   유리창은 자막 자리까지(그림판 -100~980) 보이므로 그 범위로 다시 보고 넷을 고침:
#   a_apt_road 2.2→2.45 · a_wall_road 1.5→1.75 (구석에 기사 헬멧·배달통) · night_wide1 세로 0→0.05 · night_signal1 0→0.1 (불빛이 더 보이게) · apt_lane 세로 0.06→0 (헬멧 끝) · river_apt 2.8→2.6 + 건물 따라가기
CUT = {
    "hp_b_jam_ridge": (1.0, 0.0, 0.3), "hp_b_hill_alley": (1.3, 0.4, 0.0), "hp_a_apt_road": (2.45, 0.0, 0.0), "hp_a_blvd": (2.2, 1.0, 0.0),
    "hp_a_wall_road": (1.75, 1.0, 0.0), "hp_b_tower_dusk": (1.5, 0.5, 0.0), "hp_c_night_wide1": (1.9, 0.5, 0.05), "hp_b_apt_lane": (1.6, 0.85, 0.0),
    "hp_b_apt_road": (1.6, 0.85, 0.0), "hp_a_alley_walk": (2.0, 1.0, 0.06), "hp_b_river_apt": (2.6, 1.0, _RIVER), "hp_c_night_lights1": (2.0, 0.5, 0.0),
    "hp_c_night_signal1": (1.5, 0.5, 0.1), "hp_c_night_avenue1": (1.6, 0.4, 0.0),
}


NIGHT = "saturate(1.1) brightness(1.5) contrast(1.06)"                # 밤 영상은 어두워 조금 밝힘 (낮 영상의 기본값은 그림 코드에)


def _len(clip: str) -> float:
    return float(FOOTAGE[clip][2])


def glass(clip: str = "", t=0, *, off: float = 0.0, rate: float = 1.0, crop=None, seq=None, need: float | None = None, alpha: float = 0.85,
          dim: float | list = 0.0, gap=None, rail=None, handle: int = 0, room: int = 0, lamp: float = 0.7, seed: int = 0, **kw) -> dict:
    """부동산 유리창 앞에 선 눈 — 거리 영상이 좌우로 뒤집혀 비침. 비트 items 의 맨 앞에.

    clip    구간 이름 (FOOTAGE). seq 를 쓰면 비워 둬도 됨(첫 구간 이름이 들어감)
    off     구간 안 시작(원본 초) · rate 빠르기(0.65 = 느리게, 앞뒤 장면을 섞어 뚝뚝 끊기지 않음)
    crop    (zoom, fx, fy) — 안 주면 CUT(샷표 3.3절) 값
    seq     [(구간, 시작초, 쓰는 길이초[, zoom, fx, fy]), …] — 구간을 1초씩 겹쳐 녹여 이음. 길이는 '원본에서 쓰는 초'
            → 화면에 나오는 시간 = 길이합 ÷ rate − (구간 수 − 1)
    need    이 유리창이 화면에 있는 시간(초). 주면 영상이 모자라는지 여기서 셈해 멈춤(모자라면 마지막 장면에서 굳음)
    alpha   비침의 진하기 0.6~1 (0.6 미만은 얼룩처럼 보여 막음)
    dim     어둑함 0~1 : 0 낮 · 0.2 해 질 녘 · 0.35~0.5 밤(밤 영상은 이미 어두움). 종이·쪽지도 같이 따뜻하게 어두워짐. 시간이 흐르면 [[초, 값], …]
    gap     세로 문틀 한 줄의 가운데 x (화면 좌표, None = 없음, 여럿이면 [x, x]) · rail 가로 문틀의 y · handle 문틀 옆 손잡이(1 오른쪽·-1 왼쪽)
    room    유리 너머 어두운 가게 안: 0 천장 등 두 줄 · 1 매달린 등과 서류 선반 · 2 벽 액자와 책상 갓등 · 3 불 꺼진 가게(초록 비상등) · lamp 그 밝기(0 = 안 보임)
    seed    먼지·지문·빛줄기 자리 (비트마다 다르게)
    그 밖   gapW 문틀 폭(58) · handleY · grade CSS 필터('saturate(0.95) brightness(0.9) contrast(1.12)') · tint 유리빛('#d3dfec', 밤엔 더 푸르게) · far 비침이 카메라를 따라오는 정도(0.42)
            · glare 빛줄기 세기(1) · eave 위쪽 처마 그늘 0~1(0.42, 밝은 하늘을 눌러 줌) · flip=True 가게 안 좌우 바꿈 · slot (이어 쓸 때)

    예) glass("hp_b_jam_ridge", off=0, rate=0.98, need=3.4, gap=1500, room=0)
        glass(seq=[("hp_a_wall_road", 0, 10), ("hp_b_tower_dusk", 2, 6)], rate=0.65, need=23.6, dim=0.35, gap=330, room=2, seed=3)
    """
    sq = None
    if seq:
        sq = []
        for s in seq:
            name, st, ln, *c = s
            assert name in FOOTAGE, f"없는 구간: {name}"
            z, fx, fy = c if c else CUT[name]
            assert st + ln <= _len(name) + 0.05, f"{name}: {st}+{ln}초는 구간 길이 {_len(name)}초를 넘음"
            sq.append([name, st, ln, z, fx, fy, HIDE.get(name), kw.get("grade") or (NIGHT if "_night_" in name else None)])
        clip = clip or sq[0][0]
        have = sum(s[2] for s in sq) / rate - (len(sq) - 1)
        kw.update(seq=sq, clips=[{"clip": s[0]} for s in sq])         # clips = 구간을 미리 뽑는 목록(housing._clips)이 보게
    else:
        assert clip in FOOTAGE, f"없는 구간: {clip}"
        z, fx, fy = crop or CUT.get(clip, (1.0, 0.5, 0.5))
        have = (_len(clip) - off) / rate
        kw.update(off=off, zoom=z, fx=fx, fy=fy, hide=HIDE.get(clip), grade=kw.get("grade") or (NIGHT if "_night_" in clip else None))
    assert alpha >= 0.6, f"유리창 비침은 0.6 이상: {alpha}"
    assert need is None or have >= need - 0.05, f"유리창 {clip}: 영상 {have:.1f}초 < 화면 {need:.1f}초 (rate 를 낮추거나 구간을 더)"
    return I("hp_glass", t, clip=clip, rate=rate, alpha=alpha, dim=dim, gap=gap, rail=rail, handle=handle, room=room, lamp=lamp, seed=seed, **{**FULL, **N, **kw})


def sheet(title, val=None, x: float = 960, y: float = 440, w: float = 560, t=0, *, h=None, ts: int = 60, vs: int = 96, fix=None, strike=None, up=None,
          move=None, grow=None, big=None, off=None, tilt=None, stick=None, vt=None, notes=None, quiet=None, seed: int = 0, **kw) -> dict:
    """유리에 테이프로 붙인 종이 한 장. 제목·값은 비트 시작부터 다 보이고(빈 상자 없음), 시각에는 '바뀌는 일'만 적음.

    title   제목 한 줄. 바뀌면 [(0, "좋은 자리 아파트"), (시각, "똘똘한 한 채", 88)] — 새 종이띠가 제목 위에 덧붙음
    val     값 한 줄 (None = 값도 줄도 안 그림). 바뀌면 [(0, "10억"), (시각, "12억")]
    x, y, w 종이 가운데와 너비. h 를 안 주면 글 줄 수에 맞춰 정해짐 · ts 제목 크기 48~88 · vs 값 크기 72~200 (주인공 숫자)
    fix     [(시각, "+2억 원 넘게"[, 크기 110[, 굵기 1]]), …] 빨간 펜 손글씨가 값 아래에 왼쪽부터 써짐 (자리는 처음부터 비워 둠)
    strike  [시각, …] 값에 빨간 줄 (여러 번이면 엇갈려 그음) · up 시각 = 값 옆에 빨간 위 화살표
    move    [(시각, x, y[, 휘는 폭]), …] 떼어져 들렸다가 호를 그리며 옮겨 붙음 (moveT 0.95초)
    grow    (시각, 배율) 종이가 커짐 · big (시각, 크기) 값 글자만 커짐
    off     시각 = 한쪽부터 떨어져 바닥으로 (테이프 자국만 남음) · tilt 시각 = 오른쪽 테이프가 떨어져 왼쪽 하나에 매달려 기울어짐 (tiltA 0.17)
    stick   시각 = 그때 새로 붙음 (안 주면 처음부터 붙어 있음) · vt 시각 = 값이 그때 찍힘 (주인공 숫자를 말에 맞출 때만)
    notes   [(시각, 모두 몇 장), …] 노란 쪽지. 늘면 붙고 줄면 떨어짐. 많이 늘면 우수수. 앞 비트부터 있던 것은 (0, 장수) · nw 쪽지 크기(140)
            · flood=True 종이 위까지 덮음(값 줄이 없는 종이에서 제목만 남기고) — 기본은 제목·값을 가리지 않게 둘레에만
    quiet   (시각, None[, 0.25]) 그때부터 0.5초에 걸쳐 종이·글이 0.25배로 어두워짐 (위에 큰 글을 얹을 때 — 글보다 0.5초 먼저 적어야 겹침에 안 걸림)
    row     True = 제목(왼쪽 칸)·값(오른쪽 칸) 한 줄짜리 낮은 종이. cell 제목 칸 비율(0.4)
    그 밖   foot 맨 아래 작은 글(fs 40) · lean 기울기(라디안) · band 인쇄색('#2d4a66') · base 종이색 · vc 값 색 · dim 밝기(안 주면 유리창을 따라감) · slot

    예) sheet("송파구 아파트", "10억", 560, 430, 640, fix=[("2억", "+2억 원 넘게", 116)])
        sheet("팝니다", "부르는 값", ts=80, strike=["두", "낮춰도"], tilt="계획을", quiet=("“지금은-0.5", None))
    """
    for z in [ts] + [q[2] for q in (title if isinstance(title, list) else []) if len(q) > 2]:
        assert z >= 44, f"종이 제목은 44px 이상: {z}"
    assert val is None or vs >= 60, f"종이 값은 크게: {vs}"
    opt = dict(h=h, fix=fix, strike=strike, up=up, move=move, grow=grow, big=big, off=off, tilt=tilt, stick=stick, vt=vt, notes=notes, quiet=quiet)
    return I("hp_sheet", t, title=title, val=val, x=x, y=y, w=w, ts=ts, vs=vs, seed=seed, **{k: v for k, v in opt.items() if v is not None}, **{**N, **kw})


def grid(title: str = "팝니다", nx: int = 10, ny: int = 6, t=0, *, x: float = 960, y: float = 376, w: float = 1640, h: float = 800, ts: int = 38, sold=None, deal: str = "계약",
         quiet=None, seed: int = 0, **kw) -> dict:
    """작은 종이 nx×ny 장이 유리를 채움 (c4_why). 바람이 한 번씩 왼쪽에서 오른쪽으로 훑음.

    title   종이마다 같은 글 (ts 36px 이상) · pw·ph 종이 크기(기본 칸에 맞춤)
    sold    (시작 시각, 끝 시각, 23) 빨간 동그란 '계약' 딱지가 왼쪽 soldCols(4)칸에 위에서부터 그 장수만큼 다다닥 붙고 뚝 멈춤
    quiet   (시각, [x0, y0, x1, y1][, 0.25]) 그 상자 밑 종이를 0.25배로 (큰 글 자리). 상자 None = 전부
    split   몇째 칸 뒤에 문틀 자리를 비움 (splitW 80) — glass(gap=…) 와 맞출 때

    예) grid("팝니다", 10, 6, sold=("10월", "스물세", 23), quiet=("스물세-0.5", [1000, 100, 1900, 780]), split=5)
    """
    assert ts >= 36 and (not sold or sold[2] <= nx * ny)
    return I("hp_sheet", t, title=title, grid=[nx, ny], x=x, y=y, w=w, h=h, ts=ts, seed=seed, deal=deal, **{k: v for k, v in (("sold", sold), ("quiet", quiet)) if v is not None}, **{**N, **kw})


# 비트마다 다른 창: 비친 거리 · 문틀 자리(gap) · 가게 안(room) · 어둑함(dim) · 먼지(seed). need = 샷표의 화면 시간(초)
#   c5_gangnam · c5_first 끝(밤) · c5_oksu 는 CUT 대신 여기 값: 빈 하늘이 화면 절반이라 나무·건물·불빛 쪽으로 옮김 (2026-12-24 조립, 빈 칸 46→40%)
PANES = {
    "o_say": dict(clip="hp_b_jam_ridge", rate=0.98, need=3.4, gap=1490, room=0, seed=0),
    "c1_ten": dict(clip="hp_b_hill_alley", rate=0.9, need=9.2, gap=962, room=1, seed=1),
    "c2_one": dict(clip="hp_a_apt_road", rate=0.6, need=9.15, gap=1200, room=2, seed=2),
    "c6_cap": dict(clip="hp_a_blvd", rate=0.68, need=8.4, gap=1660, handle=-1, room=0, flip=True, lamp=0.55, dim=0.05, seed=3),
    "c6_move": dict(seq=[("hp_a_wall_road", 0, 10), ("hp_b_tower_dusk", 2, 6)], rate=0.65, need=23.6, gap=250, room=1, flip=True, dim=[[0, 0.05], [16, 0.2]], seed=4),
    "c4_why": dict(clip="hp_c_night_wide1", rate=0.55, need=10.3, gap=960, room=3, dim=0.4, seed=5),
    "c5_gangnam": dict(clip="hp_b_apt_lane", crop=(2.5, 1.0, 0.0), off=2.9, rate=0.68, need=4.8, gap=400, room=1, dim=0.0, seed=6),
    "c5_first": dict(seq=[("hp_a_alley_walk", 0.8, 6.9), ("hp_b_river_apt", 0.8, 6.3), ("hp_c_night_lights1", 0, 4.6, 2.0, 0.0, 0.3)], rate=0.58, need=28.6, gap=1700, room=2, dim=[[0, 0], [10, 0.12], [20, 0.35]], seed=7),
    "c5_oksu": dict(seq=[("hp_c_night_signal1", 0, 4.0, 2.0, 1.0, 0.3), ("hp_c_night_avenue1", 2.8, 3.2, 1.6, 1.0, 0.15)], rate=0.62, need=10.3, gap=1560, handle=1, room=3, dim=0.12, seed=8),
    "e_right": dict(clip="hp_b_jam_ridge", off=3.2, rate=0.88, need=3.6, gap=420, room=0, flip=True, dim=0.1, seed=9),
}


def pane(k: str, t=0, **over) -> dict:
    """그 비트에 맞춰 둔 유리창 (PANES). 바꿀 것만 덧붙임. 값의 뜻은 glass 참고.

    k       o_say · c1_ten · c2_one · c6_cap · c6_move(c6_move~c6_cash 내내 한 조각) · c4_why · c5_gangnam · c5_first(c5_first~c5_loan~c5_oksu 앞 내내 한 조각) · c5_oksu(셋째 컷 밤 창) · e_right
    예) pane("c1_ten")            pane("c6_move", gap=1700)            pane("c5_first", dim=[[0, 0], [18, 0.4]])
    """
    return glass(t=t, **{**PANES[k], **over})
