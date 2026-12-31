"""화면 검사 — 사용자 지시 (2026-10): "화면 중간중간 너무 작아서 빈 화면이나 오류처럼 보이는 것들이 있다. 앞으로 그런 것이 없도록".

종이 콜라주(가로 롱폼·세로 쇼츠) 패널을 작은 흑백 그림(가로 480)으로 줄여 잼:
  채움(fill)   — 종이 바탕과 뚜렷이 다른 화소 비율 (바탕을 41칸 평균으로 흐리게 한 것과 비교)
  큰 그림(big) — 가장 큰 덩어리(사진·카드·그림 하나)의 테두리 상자 넓이 / 패널 넓이
  움직임(mot)  — 앞 그림과의 평균 밝기 차이 (0~255)
개미 자리·장 이름표 자리는 빼고 잼 (늘 떠 있는 장식이라).

  빈 화면   : 채움 < EMPTY_FILL 이 0.5초 넘게
  작은 그림 : 가장 큰 덩어리 < TINY_BIG 이고 채움 < SPARSE_FILL 이 1초 넘게 (작은 아이콘 하나만 덩그러니)
  멈춤      : 움직임 < STILL_MOT 이 2초 넘게
  난잡      : 채움 > BUSY_FILL 이 2초 넘게 (너무 꽉 참)

렌더 전 검사 scan_data() 는 브라우저에서 0.5초마다 그려 보고(window.__probe), 렌더 뒤 scan_video() 는 mp4 를 4fps 로 잼.
report() 는 문제 구간을 비트 번호·자막과 함께 돌려주고, rich() 는 풍성함 표(움직이는 시간·채움·풍성한 화면 시간)를 만듦.
"""

from __future__ import annotations

import base64
import subprocess
from pathlib import Path

EMPTY_FILL = 0.07       # 이보다 적게 차면 '빈 화면'
SPARSE_FILL = 0.16      # 이보다 적게 차고
TINY_BIG = 0.10         # 가장 큰 그림이 패널의 10% 보다 작으면 '작은 그림만 덩그러니'
BUSY_FILL = 0.62        # 이보다 많이 차면 '난잡'
RICH_FILL = (0.22, 0.62)  # 풍성한 화면: 이 범위로 차 있고, 큰 그림이 있고(RICH_BIG), 눈에 띄게 움직이는 중
RICH_BIG = 0.18
HALF_EMPTY = 0.035      # 왼쪽이나 오른쪽 반쪽 채움이 이보다 적으면 '반쪽 빔'
DOMINANT = 0.45         # 가장 큰 덩어리가 이만큼 넘으면 '주인공 한 장' (꽉 차도 난잡이 아님)
FLAT_SD = 1.5           # 빈 칸: 4px 칸(원래 16px)의 밝기 표준편차가 이보다 작으면 평평한 칸
# 움직임 기준 (평균 밝기 차이). probe = 렌더 전 검사(필름 결·떨림 뺌, 0.5초 간격) · video = 렌더된 mp4(결 포함, 0.25초 간격)
#   still  : 이보다 작으면 '멈춤' (카메라 숨쉬기만 있는 정도)   lively : 이 이상이면 '눈에 띄게 움직임'
MOT = {"probe": {"still": 1.0, "lively": 1.5}, "video": {"still": 2.4, "lively": 3.0}}
# 9점 검사용 렌더 전 기준 (2026-10-21, 폰지 1편 렌더 전/완성 mp4 비교로 맞춤): still 2.2 → 완성 영상에서 멈춰 보인 7곳을 모두 잡음,
# lively 3.0 → 렌더 전 '움직이는 시간'이 완성 mp4 와 비슷하게 나옴 (1편: 렌더 전 80% · 완성 76%)
PROBE9 = {"still": 2.2, "lively": 3.0}
AMBIENT = {"crowd", "sizzle", "propeller", "wind", "sea", "mine", "street", "office", "rain", "bells", "cheer", "ticker",
           "machine", "train", "river", "fire", "birds", "night", "market", "room", "press", "clock", "heartbeat",
           "bank", "typing", "exchange", "mill", "storm", "river", "camp", "harbor", "server",
           "gasline", "tvroom", "newsroom", "hall", "traffic", "citynight", "subway", "shovel", "riverside",
           "dock", "foundry", "switchboard", "trading", "serverroom",
           "typingpool", "pressconf", "openoffice", "classroom", "autoline",
           "dp_site", "n_bank", "n_vault"}
# ↑ 환경음(깔리는 소리) 종류: river~server = goldmusic, gasline~traffic(+crowd) = vkmusic, citynight~riverside = 집값 편 녹음, dock~serverroom = mcmusic(시총 1위 편) 합성 장소 소리 (아래 줄 = 지폐 판 녹음 장소 소리)
MEDIA = {"photo", "footage", "newsclip", "img", "still", "cine_page", "nx_cine", "mint_etch", "vk_tv",
         "mint_raw", "mint_rawoff", "mint_print", "mint_contact", "mint_loupe", "gr_depth"}   # + 지폐 판 장면 종류(2026-11-14): 원래 사진·옛 영상·인화 사진·밀착 인화지·문서 초근접    # 진짜 자료(사진·옛 영상·옛 신문·문서 지면·옛 판화)
# + nxh1_doc 은 옛 신문·증권 원본(news=True)일 때만 (다시 조판한 편지는 진짜 자료로 세지 않음)
BASE_SCORE = 0.346      # 롱폼 1편 맥도날드(풍성함 작업 전) 점수: 풍성한 화면 32.5% × (1 + 진짜 자료 6.4%) × (1 + 환경음 0%)


def _layout(size) -> dict:
    """패널·빼는 자리 (원래 화소 좌표). size = [가로, 세로]."""
    w, h = size
    if w > h:                                                        # 가로 롱폼: 패널 0~880, 개미 x<240·y>640, 이름표 x<700·y<110
        return {"panel": (0, 0, w, 880), "skip": [(0, 640, 240, 880), (0, 0, 700, 110)]}
    return {"panel": (0, 430, 1080, 960), "skip": [(0, 1290, 260, 1390)]}   # 세로 쇼츠: 패널 y 430~1390


def _mask_skip(shape, lay, sc):
    import numpy as np
    keep = np.ones(shape, bool)
    px, py = lay["panel"][0], lay["panel"][1]
    for x0, y0, x1, y1 in lay["skip"]:
        keep[max(0, int((y0 - py) * sc)): int((y1 - py) * sc), max(0, int((x0 - px) * sc)): int((x1 - px) * sc)] = False
    return keep


def stats(gray, keep) -> dict:
    """gray: 패널만 자른 흑백 (가로 480 안팎). 반환 fill·big·n(덩어리 수)."""
    import numpy as np
    from scipy.ndimage import binary_dilation, find_objects, label, uniform_filter
    g = gray.astype(float)
    base = uniform_filter(g, 41, mode="reflect")
    m = ((np.abs(g - base) > 10) | (g < base - 25)) & keep
    fill = float(m.sum() / max(1, keep.sum()))
    hw = g.shape[1] // 2                                              # 왼쪽·오른쪽 반쪽 채움 (한쪽만 텅 빈 화면 잡기)
    fl = float(m[:, :hw].sum() / max(1, keep[:, :hw].sum()))
    fr = float(m[:, hw:].sum() / max(1, keep[:, hw:].sum()))
    lab, n = label(binary_dilation(m, iterations=3))
    area = g.shape[0] * g.shape[1]
    boxes = []
    for sl in find_objects(lab):
        if sl is None:
            continue
        a = (sl[0].stop - sl[0].start) * (sl[1].stop - sl[1].start) / area
        if a > 0.004:
            boxes.append(a)
    # 빈 칸 (4.1 영상미, 2026-12-19): 원래 화면 16px(여기 4px) 칸 중 아무 무늬 없이 평평한 칸의 비율 — 볼커 편 평균 약 50%
    H4, W4 = (g.shape[0] // 4) * 4, (g.shape[1] // 4) * 4
    sd = g[:H4, :W4].reshape(H4 // 4, 4, W4 // 4, 4).std(axis=(1, 3))
    kb = keep[:H4, :W4].reshape(H4 // 4, 4, W4 // 4, 4).all(axis=(1, 3))
    flat = float(((sd < FLAT_SD) & kb).sum() / max(1, kb.sum()))
    return {"fill": round(fill, 4), "big": round(max(boxes, default=0.0), 4), "n": len(boxes), "half": round(min(fl, fr), 4),
            "flat": round(flat, 4)}


def _scan_arrays(frames, dt: float, lay, sc, mode: str) -> list[dict]:
    import numpy as np
    from . import look
    out, prev, keep = [], None, None
    for k, g in enumerate(frames):
        if keep is None:
            keep = _mask_skip(g.shape, lay, sc)
        s = stats(g, keep)
        s["t"], s["m"] = round(k * dt, 3), mode
        s["sg"] = look.sig(g).round().astype(np.int16)                 # 밝기 지문 (5초 뒤 새 판인지 — look.py)
        s["mot"] = round(float(np.mean(np.abs(g.astype(float) - prev))) if prev is not None else 99.0, 3)
        prev = g.astype(float)
        out.append(s)
    return out


def scan_video(mp4, fps: float = 4.0, size=(1920, 1080)) -> list[dict]:
    """렌더된 mp4 → 4fps 표본마다 {t, fill, big, n, mot}."""
    import numpy as np
    lay = _layout(size)
    x0, y0, pw, ph = lay["panel"]
    sc = 480 / pw
    W, H = 480, int(round(ph * sc))
    vf = f"fps={fps},crop={pw}:{ph}:{x0}:{y0},scale={W}:{H}:flags=area,format=gray"
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(mp4), "-vf", vf, "-f", "rawvideo", "-"],
                         check=True, capture_output=True).stdout
    arr = np.frombuffer(raw, np.uint8).reshape(-1, H, W)
    return _scan_arrays(list(arr), 1 / fps, lay, sc, "video")


# 렌더처럼 옛 영상 프레임·그림이 다 불러와질 때까지 기다렸다가 다시 그림 (안 기다리면 영상 조각이 빠져 '반쪽 빔' 착시 — 2026-11-13)
PROBE_JS = ("async (a) => { let u = window.__probe(a[0], a[1], a[2], a[3], a[4], a[5], a[6]); "
            "for (let i = 0; i < 4 && window.__pendingLoads && window.__pendingLoads.length; i++) { "
            "await Promise.all(window.__pendingLoads.splice(0)); u = window.__probe(a[0], a[1], a[2], a[3], a[4], a[5], a[6]); } return u; }")


def scan_data(scene: str, data: dict, step: float = 0.5, t0: float = 0.0, t1: float | None = None) -> list[dict]:
    """렌더 전: 브라우저에서 step 초마다 그려 잼 (가로 480 흑백으로 줄여 받음 — 프레임당 수십 ms)."""
    import numpy as np
    from playwright.sync_api import sync_playwright

    from .assets import ensure_fonts
    from .render import _open, size_of
    ensure_fonts()
    lay = _layout(size_of(data))
    x0, y0, pw, ph = lay["panel"]
    sc = 480 / pw
    W, H = 480, int(round(ph * sc))
    t1 = data["total"] if t1 is None else t1
    frames, boxes = [], []
    with sync_playwright() as p:
        browser, page, httpd, _meta, errors = _open(p, scene, data)
        try:
            t = t0
            while t < t1 - 1e-6:
                b64 = page.evaluate(PROBE_JS, [t, x0, y0, pw, ph, W, H])
                frames.append(np.frombuffer(base64.b64decode(b64), np.uint8).reshape(H, W))
                boxes.append(page.evaluate("() => window.__tb || []"))
                t += step
        finally:
            if errors:
                print("⚠  브라우저 오류:\n" + "\n".join(errors[:5]))
            browser.close()
            httpd.shutdown()
    out = _scan_arrays(frames, step, lay, sc, "probe")
    for s, tb in zip(out, boxes):
        s["t"] = round(s["t"] + t0, 3)
        s["edge"] = _edge_boxes(tb, pw, ph)
    return out


FINE = {"step": 0.25, "still": 1.7, "near": 5.0}                    # 완성 mp4 검사와 같은 0.25초 간격. mp4 값 = 렌더 전 값 + 0.6~1.0 (필름 입자·압축) → mp4 2.4 ≈ 여기 1.7


def fine_stills(scene: str, data: dict, samples: list[dict], pad: float = 1.0) -> list[dict]:
    """렌더 전 '멈춤'을 완성 영상과 같은 눈금으로 다시 잼 (2026-12-28 집값 편: 0.5초 간격으로는 0곳인데 완성 mp4 에서 18곳 —
    표본 간격이 두 배라 움직임도 두 배로 재졌음). 0.5초 표본에서 움직임이 적은 곳만 골라 0.25초로 다시 그림. 반환 [{kind, t0, t1, beat, cap, mot}]."""
    import numpy as np
    from playwright.sync_api import sync_playwright

    from .assets import ensure_fonts
    from .render import _open, size_of
    near = [(max(0.0, a - pad), min(data["total"], b + pad)) for a, b in _runs(samples, lambda s: s["mot"] < FINE["near"], 0.5) if b - a >= 1.0]
    if not near:
        return []
    merged = [list(near[0])]
    for a, b in near[1:]:
        if a <= merged[-1][1]:
            merged[-1][1] = max(b, merged[-1][1])
        else:
            merged.append([a, b])
    ensure_fonts()
    lay = _layout(size_of(data))
    x0, y0, pw, ph = lay["panel"]
    sc = 480 / pw
    W, H = 480, int(round(ph * sc))
    st, out = FINE["step"], []
    beats = data.get("beats") or []
    with sync_playwright() as p:
        browser, page, httpd, _meta, _errors = _open(p, scene, data)
        try:
            for a, b in merged:
                a = int(a / st) * st
                fr = [np.frombuffer(base64.b64decode(page.evaluate(PROBE_JS, [a + i * st, x0, y0, pw, ph, W, H])), np.uint8).reshape(H, W)
                      for i in range(max(2, int((min(b, data["total"] - 0.05) - a) / st) + 1))]
                ms = [{"t": a + i * st, "mot": float(np.mean(np.abs(fr[i].astype(float) - fr[i - 1].astype(float))))} for i in range(1, len(fr))]
                for u, v in _runs(ms, lambda s: s["mot"] < FINE["still"], st):
                    if v - u + 1e-6 < 2.0:
                        continue
                    bi = next((i for i, x in enumerate(beats) if x["t0"] <= u < x["t1"]), None)
                    out.append({"kind": "멈춤", "t0": round(u, 2), "t1": round(v, 2), "beat": None if bi is None else bi + 1, "cap": beats[bi]["cap"][:28] if bi is not None else "",
                                "mot": round(float(np.mean([x["mot"] for x in ms if u <= x["t"] < v])), 2)})
        finally:
            browser.close()
            httpd.shutdown()
    return out


EDGE_SKIP = ("doc", "opinion", "photo", "still", "footage", "img", "news", "clip")   # 그림 속 글자(서류·신문·사진)는 일부러 화면 밖으로 걸칠 수 있음


def _edge_boxes(tb, pw: float, ph: float, mx: float = 20, top: float = 8, bot: float = 4) -> list[dict]:
    """화면(패널) 끝에 걸린 글자 상자만. 가로 20px·위 8px·아래(자막 띠 경계) 4px 안쪽이어야 함."""
    out = []
    for b in tb or []:
        if any(k in str(b.get("type", "")) for k in EDGE_SKIP):
            continue
        if b["x0"] < mx or b["x1"] > pw - mx or b["y0"] < top or b["y1"] > ph - bot:
            out.append(b)
    return out


def _runs(samples, bad, dt) -> list[tuple[float, float]]:
    """bad(s) 가 이어지는 구간 [(시작, 끝)]."""
    runs, a = [], None
    for s in samples:
        if bad(s):
            a = s["t"] if a is None else a
        elif a is not None:
            runs.append((a, s["t"]))
            a = None
    if a is not None:
        runs.append((a, samples[-1]["t"] + dt))
    return runs


def report(samples: list[dict], data: dict | None = None, dt: float | None = None, skip_end: float = 0.0,
           still: float | None = None) -> dict:
    """문제 구간 목록 + 요약. data 가 있으면 구간마다 비트 번호·자막 앞부분을 붙임.
    skip_end: 끝 몇 초(댓글 질문 화면이 사라지는 꼬리)는 빈 화면 검사에서 뺌. still: '멈춤' 기준을 바꿀 때 (9점 검사 = PROBE9)."""
    if not samples:
        return {"problems": [], "summary": {}}
    dt = dt or (samples[1]["t"] - samples[0]["t"] if len(samples) > 1 else 0.5)
    end = samples[-1]["t"] + dt - skip_end
    still = still if still is not None else MOT[samples[0].get("m", "probe")]["still"]
    rules = [                                                      # (이름, 조건, 최소 길이 초) — 0.5초 간격이면 두 장 이상 이어질 때
        ("빈 화면", lambda s: s["fill"] < EMPTY_FILL, 1.0),
        ("작은 그림만", lambda s: s["big"] < TINY_BIG and s["fill"] < SPARSE_FILL, 1.0),
        ("반쪽 빔", lambda s: s.get("half", 1) < HALF_EMPTY, 2.5),        # 한쪽 절반이 2.5초 넘게 텅 빔 (심심해 보임)
        ("멈춤", lambda s: s["mot"] < still, 2.0),
        ("난잡", lambda s: s["fill"] > BUSY_FILL and s["big"] < DOMINANT, 2.0),   # 큰 사진 한 장이 꽉 찬 건 난잡이 아님
    ]
    rules.append(("끝 잘림", lambda s: bool(s.get("edge")), 0.0))        # 글자가 화면 끝에 닿거나 잘림 (렌더 전 검사만)
    probs = []
    beats = (data or {}).get("beats") or []
    for name, bad, minlen in rules:
        for a, b in _runs(samples, bad, dt):
            if b - a + 1e-6 < minlen or a >= end:
                continue
            bi = next((i for i, x in enumerate(beats) if x["t0"] <= a < x["t1"]), None)
            pr = {"kind": name, "t0": round(a, 2), "t1": round(b, 2), "beat": None if bi is None else bi + 1,
                  "cap": beats[bi]["cap"][:28] if bi is not None else ""}
            if name == "끝 잘림":
                ex = next((x["edge"][0] for x in samples if a <= x["t"] < b + 1e-6 and x.get("edge")), None)
                if ex:
                    pr["cap"] = f"'{ex['s']}' ({ex['type']}) x {ex['x0']}~{ex['x1']} y {ex['y0']}~{ex['y1']}"
            probs.append(pr)
    return {"problems": sorted(probs, key=lambda p: p["t0"]), "summary": rich(samples)}


def rich(samples: list[dict]) -> dict:
    """풍성함 표. moving = 눈에 띄게 움직이는 시간 비율, fill = 평균 채움,
    rich = '알맞게 차 있고(22~62%) 큰 그림이 있고(18%+) 움직이는' 시간 비율 (= 풍성한 화면 시간)."""
    import numpy as np
    s = [x for x in samples if x["mot"] < 98]
    if not s:
        return {}
    mov = np.array([x["mot"] >= MOT[x.get("m", "probe")]["lively"] for x in s])
    fill = np.array([x["fill"] for x in s])
    big = np.array([x["big"] for x in s])
    fit = (fill >= RICH_FILL[0]) & ((fill <= RICH_FILL[1]) | (big >= DOMINANT))    # 꽉 찼어도 주인공 한 장이면 풍성
    ok = fit & (big >= RICH_BIG) & mov
    return {"moving": round(float(mov.mean()), 3), "fill": round(float(fill.mean()), 3),
            "fill_p10": round(float(np.percentile(fill, 10)), 3), "big": round(float(np.median(big)), 3),
            "rich": round(float(ok.mean()), 3), "busy": round(float(((fill > BUSY_FILL) & (big < DOMINANT)).mean()), 3)}


def _union(spans, total: float) -> float:
    """[(시작, 끝)…] 이 덮는 시간 / total."""
    cov, end = 0.0, -1e9
    for a, b in sorted(spans):
        a, b = max(a, end), min(b, total)
        if b > a:
            cov += b - a
        end = max(end, b)
    return cov / max(1e-9, total)


def media_share(data: dict) -> float:
    """진짜 자료(사진·옛 영상·옛 신문·오린 그림)가 패널의 15% 넘게 크게 떠 있는 시간 비율 (episode 데이터로 계산)."""
    from .paper import _at
    lay = _layout(data.get("size") or (1080, 1920))
    area = lay["panel"][2] * lay["panel"][3]
    spans = []
    beats = data["beats"]
    for i, b in enumerate(beats):
        g_end = max(x["t1"] for x in beats if x.get("gs") == b.get("gs"))     # 같은 group 이면 다음 비트까지 남아 있음
        for it in b["vis"].get("items") or []:
            if it.get("type") not in MEDIA and not (it.get("type") == "nxh1_doc" and it.get("news")):
                continue
            sc = it["s"] if isinstance(it.get("s"), (int, float)) else it.get("sc", 1)
            full = it.get("type") == "still" and not it.get("w")                 # still 은 크기를 안 적으면 화면 가득
            if not full and (it.get("w") or 420) * (it.get("h") or 320) * sc * sc < 0.15 * area:
                continue
            t0 = b["t0"] + _at(b, it.get("t")) + it.get("dt", 0)
            out = it.get("out")
            t1 = (b["t1"] if out == "end" else b["t0"] + _at(b, out)) if out is not None else g_end
            spans.append((t0, t1))
    return round(_union(spans, data["total"]), 3)


def ambient_share(data: dict) -> float:
    """환경음(사람 웅성·바람·바다·광산·거리 …)이 깔린 시간 비율."""
    spans = [(e["t"], e["t"] + float(e.get("dur") or 2.0)) for e in data.get("sfx", []) if e.get("type") in AMBIENT]
    return round(_union(spans, data["total"]), 3)


def score(summary: dict, data: dict) -> dict:
    """풍성함 점수 = 풍성한 화면 시간 × (1 + 진짜 자료 시간) × (1 + 환경음 시간). 맥도날드 1편(전) 대비 몇 배인지 보려고 씀."""
    m, a, r = float(media_share(data)), float(ambient_share(data)), float(summary.get("rich", 0))
    return {"rich": r, "media": m, "ambient": a, "score": round(r * (1 + m) * (1 + a), 3), "vs_mcd": round(r * (1 + m) * (1 + a) / BASE_SCORE, 2)}


def static_sizes(data: dict) -> list[str]:
    """크기 하한 (행동강령 B, 가로 롱폼): 글자 36px·숫자 90px·사진/영상 가로 600px 아래면 경고. 여럿이 모인 작은 조각은 small=True 로 뺌."""
    if not (data.get("size") and data["size"][0] > data["size"][1]):
        return []
    out = []
    for i, b in enumerate(data["beats"]):
        for it in b["vis"].get("items") or []:
            if it.get("small"):
                continue
            typ = it.get("type")
            sc = it["s"] if isinstance(it.get("s"), (int, float)) else it.get("sc", 1)
            size = None
            if typ in ("text", "tag"):
                size = (it.get("size") or (60 if typ == "text" else 40)) * sc
                lim = 36
            elif typ == "num":
                size, lim = (it.get("size") or 120) * sc, 90
            elif typ == "kin":
                size, lim = (it.get("size") or 150) * sc, 90
            elif typ in ("card", "note"):
                rows = it.get("text") or [{"size": it.get("size")}]
                size, lim = min((r.get("size") or it.get("size") or 46) for r in rows) * sc, 30
            elif typ in ("photo", "footage", "newsclip"):                 # 세로 사진은 높이로 (긴 쪽이 600 넘으면 됨)
                w0 = it.get("w") or (420 if typ == "photo" else 560)
                size, lim = max(w0, it.get("h") or (w0 * 1.3 if typ == "newsclip" else 0)) * sc, 600
            if size is not None and size < lim:
                out.append(f"비트 {i + 1} {typ} 크기 {size:.0f} < {lim} ('{str(it.get('s') or it.get('img') or it.get('clip') or '')[:14]}')")
    return out


# ---------------------------------------------------------------- 9점 행동강령 (2026-10-21) — 렌더 전 자동 검사
# 사용자: 폰지 1편 8점 → "9점 이상", "옛 영상은 최소 6편", "늘 움직이고 지루하지 않게". 1편이 8점에 머문 이유 = 같은 영화 17구간 돌려쓰기 ·
# 다시 짠 서류+글자 화면 · 그래프 멈춤 7곳 · 15분 내내 비슷한 음악. 아래 기준을 못 넘으면 렌더를 멈춤 (에피소드 nine=False 면 끔).
NINE = {"min_films": 6,        # 서로 다른 옛 영화·뉴스릴 수
        "max_clip_uses": 2,    # 한 구간을 쓰는 비트 수 (같은 그룹에 이어 깔린 배경은 1번)
        "media": 0.50,         # 진짜 자료(옛 영상·사진·신문)가 패널 15% 넘게 크게 떠 있는 시간
        "text_only": 0.10,     # 글자만 있는 화면(글자·숫자·다시 짠 서류 + 흐린 배경) 시간
        "text_run": 4.0,       # 글자만 화면 한 번 최대 (장 표지는 빼고)
        "max_shot": 8.0,       # 새 그림·컷·글자·카메라 움직임 없이 이어지는 최대 시간
        "moods": 3,            # 음악 분위기 가짓수
        "mood_run": 180.0,     # 같은 분위기가 이어지는 최대 시간
        "moving": 0.90}        # 완성 mp4 에서 눈에 띄게 움직이는 시간 (렌더 뒤 검사)
TEXTY = {"text", "kin", "lower", "rule", "shade", "spot", "rect", "tag", "gleam", "sweep", "dust", "circle", "underline",
         "marker", "arrow", "line", "span", "sticker", "stamp", "speech", "card", "note", "num", "scard"}
MOOD = {"hook": "noir", "setup": "noir", "build1": "noir", "tension": "noir", "build2": "noir", "drop": "noir", "outro": "noir",
        "jazz": "jazz", "urgent": "urgent", "elegy": "elegy", "grand": "grand", "pulse": "urgent",
        "wonder": "wonder", "signal": "signal", "winter": "winter", "breakthrough": "breakthrough"}   # mood "ai" (only-AI 채널)


def _texty(typ: str) -> bool:
    return typ in TEXTY or any(k in typ for k in ("doc", "opinion", "title"))


def _item_spans(data: dict, pick) -> list[tuple[float, float]]:
    """pick(조각, 패널 넓이) 가 참인 조각이 떠 있는 (시작, 끝) 목록."""
    from .paper import _at
    lay = _layout(data.get("size") or (1080, 1920))
    area = lay["panel"][2] * lay["panel"][3]
    beats, spans = data["beats"], []
    for b in beats:
        g_end = max(x["t1"] for x in beats if x.get("gs") == b.get("gs"))
        for it in b["vis"].get("items") or []:
            if not pick(it, area):
                continue
            t0 = b["t0"] + _at(b, it.get("t")) + it.get("dt", 0)
            out = it.get("out")
            t1 = (b["t1"] if out == "end" else b["t0"] + _at(b, out)) if out is not None else g_end
            if t1 > t0:
                spans.append((t0, t1))
    return spans


def _visual(it: dict, area: float) -> bool:
    """글자가 아닌 '그림'인가: 진짜 자료(15% 넘게) · 지도·그래프·막대·사람·연표·큰 아이콘(s 2+) · 에피소드 그림(서류 빼고)."""
    typ = str(it.get("type") or "")
    if _texty(typ):
        return False
    sc = it["s"] if isinstance(it.get("s"), (int, float)) else it.get("sc", 1)
    if typ in MEDIA:                                                  # still·화면 가득 영상은 늘 큼
        return typ == "still" or (it.get("w") or 0) >= 1800 or (it.get("w") or 420) * (it.get("h") or 320) * sc * sc >= 0.15 * area
    if typ == "icon":
        return sc >= 2.0
    return True


def _gaps(spans, total: float) -> list[tuple[float, float]]:
    """spans 가 덮지 않는 구간."""
    out, cur = [], 0.0
    for a, b in sorted(spans):
        if a > cur + 1e-6:
            out.append((cur, min(a, total)))
        cur = max(cur, b)
    if cur < total - 1e-6:
        out.append((cur, total))
    return [(a, b) for a, b in out if b > a]


def clip_uses(data: dict) -> dict:
    """옛 영상 구간 → 쓰인 비트 번호 목록 (footage 조각의 seq·clip + 흐린 배경 plate 의 seq; 같은 그룹에 이어진 같은 배경은 1번)."""
    import json
    uses, prev = {}, None
    for i, b in enumerate(data["beats"]):
        for it in b["vis"].get("items") or []:
            if it.get("type") == "footage":
                for c in dict.fromkeys([q[0] for q in it.get("seq") or []] or [it.get("clip")]):
                    if c:
                        uses.setdefault(c, []).append(i + 1)
        pl = b["vis"].get("plate")
        key = (b.get("gs"), json.dumps(pl, sort_keys=True)) if isinstance(pl, dict) and pl.get("seq") else None
        if key and key != prev:
            for c in dict.fromkeys(q[0] for q in pl["seq"]):
                uses.setdefault(c, []).append(i + 1)
        prev = key
    return uses


def shot_gaps(data: dict) -> list[tuple[float, float]]:
    """새 그림·컷(영상 seq 바뀜)·글자·키네틱 낱말·카메라 당기기 없이 이어진 구간 (시작, 끝) — 긴 것부터."""
    from .paper import _at
    ev, beats = [], data["beats"]
    for b in beats:
        ev.append(b["t0"])
        g_end = max(x["t1"] for x in beats if x.get("gs") == b.get("gs"))
        ev += [b["t0"] + c["t"] for c in b.get("cam") or []]
        seqs = []
        for it in b["vis"].get("items") or []:
            t0 = b["t0"] + _at(b, it.get("t")) + it.get("dt", 0)
            ev.append(t0)
            for w in it.get("words") or []:
                if w and w[0] != "\n":
                    ev.append(b["t0"] + _at(b, w[1]) + (w[3] if len(w) > 3 and isinstance(w[3], (int, float)) else 0))
            if it.get("type") == "footage" and it.get("seq"):
                seqs.append((t0, g_end, it["seq"]))
        pl = b["vis"].get("plate")
        if isinstance(pl, dict) and pl.get("seq") and b.get("gs") == b["t0"]:
            seqs.append((b["t0"], g_end, pl["seq"]))
        for a, e, seq in seqs:
            t, k = a, 0
            while t < e and k < 400:
                t += max(0.3, float(seq[k % len(seq)][1]))
                ev.append(t)
                k += 1
    ev = sorted(x for x in ev if 0 <= x <= data["total"]) + [data["total"]]
    return sorted([(a, b) for a, b in zip(ev, ev[1:]) if b - a > 0], key=lambda g: -(g[1] - g[0]))


def mood_runs(data: dict) -> list[tuple[str, float, float]]:
    """음악 분위기 구간 (분위기, 시작, 끝). stop(정적)은 끊음."""
    plan = sorted(data.get("plan") or [], key=lambda p: p["t"])
    runs = []
    for i, p in enumerate(plan):
        en = plan[i + 1]["t"] if i + 1 < len(plan) else data["total"]
        m = MOOD.get(p["kind"])
        if m is None:
            continue
        if runs and runs[-1][0] == m and abs(runs[-1][2] - p["t"]) < 1.0:
            runs[-1] = (m, runs[-1][1], en)
        else:
            runs.append((m, p["t"], en))
    return runs


def nine(data: dict, film_of: dict | None = None, rules: dict | None = None) -> dict:
    """9점 행동강령 검사. 반환 {stats, problems:[글]}. film_of = 구간 → 영화 이름 (assets.FOOTAGE)."""
    R = {**NINE, **(rules or {})}
    total = data["total"]
    uses = clip_uses(data)
    films = sorted({((film_of or {}).get(c) or ("?",))[0] for c in uses})
    over = {c: u for c, u in uses.items() if len(u) > R["max_clip_uses"]}
    media = media_share(data)
    vis = _item_spans(data, _visual)
    holes = _gaps(vis, total)
    chap = [(b["t0"], b["t1"]) for b in data["beats"] if b.get("chap")]
    text_only = sum(b - a for a, b in holes) / max(1e-9, total)
    long_text = [(a, b) for a, b in holes if b - a > R["text_run"] and not any(c0 - 1.5 <= a and b <= c1 + 1.5 for c0, c1 in chap)]
    shots = shot_gaps(data)
    long_shots = [g for g in shots if g[1] - g[0] > R["max_shot"]]
    moods = mood_runs(data)
    fams = sorted({m for m, _, _ in moods})
    long_moods = [(m, a, b) for m, a, b in moods if b - a > R["mood_run"]]
    beats = data["beats"]

    def bt(t):
        i = next((k for k, x in enumerate(beats) if x["t0"] <= t < x["t1"]), len(beats) - 1)
        return f"비트 {i + 1} '{beats[i]['cap'][:16]}'"

    P = []
    if len(films) < R["min_films"]:
        P.append(f"옛 영상 {len(films)}편 < {R['min_films']}편 ({', '.join(films)})")
    for c, u in sorted(over.items(), key=lambda x: -len(x[1]))[:12]:
        P.append(f"같은 구간 {len(u)}번 > {R['max_clip_uses']}: {c} (비트 {', '.join(map(str, u[:8]))})")
    if media < R["media"]:
        P.append(f"진짜 자료 시간 {media:.0%} < {R['media']:.0%}")
    if text_only > R["text_only"]:
        P.append(f"글자만 화면 {text_only:.0%} > {R['text_only']:.0%}")
    for a, b in long_text[:12]:
        P.append(f"글자만 화면 {b - a:.1f}초 ({a:.1f}~{b:.1f}초, {bt(a)})")
    for a, b in long_shots[:12]:
        P.append(f"같은 화면 {b - a:.1f}초 > {R['max_shot']:.0f}초 ({a:.1f}~{b:.1f}초, {bt(a)})")
    if len(fams) < R["moods"]:
        P.append(f"음악 분위기 {len(fams)}가지 < {R['moods']} ({', '.join(fams)})")
    for m, a, b in long_moods[:8]:
        P.append(f"같은 음악({m}) {b - a:.0f}초 > {R['mood_run']:.0f}초 ({a:.0f}~{b:.0f}초)")
    n_ev = max(1, len(shots))
    stats = {"films": len(films), "film_list": films, "clips": len(uses), "max_uses": max((len(u) for u in uses.values()), default=0),
             "media": media, "text_only": round(text_only, 3), "avg_shot": round(total / n_ev, 2),
             "max_shot": round(max((b - a for a, b in shots), default=0), 2), "moods": fams}
    return {"stats": stats, "problems": P}


def moving9(samples: list[dict]) -> float:
    """렌더 전 '눈에 띄게 움직이는 시간' (PROBE9 lively 기준, 완성 mp4 와 비슷하게 나옴)."""
    s = [x["mot"] for x in samples if x["mot"] < 98]
    return round(sum(m >= PROBE9["lively"] for m in s) / max(1, len(s)), 3)


def print_nine(res: dict) -> None:
    st = res["stats"]
    print(f"   9점 검사: 옛 영상 {st['films']}편·구간 {st['clips']}개(최대 {st['max_uses']}번) · 진짜 자료 {st['media']:.0%} · "
          f"글자만 {st['text_only']:.0%} · 화면 평균 {st['avg_shot']:.1f}초(최대 {st['max_shot']:.1f}초) · 음악 {'/'.join(st['moods'])}")
    for p in res["problems"]:
        print(f"   ✗ {p}")


def print_report(rep: dict, limit: int = 40) -> None:
    sm = rep.get("summary") or {}
    if sm:
        print(f"   화면 검사: 움직이는 시간 {sm['moving']:.0%} · 평균 채움 {sm['fill']:.0%} (하위 10% {sm['fill_p10']:.0%}) · "
              f"풍성한 화면 시간 {sm['rich']:.0%} · 너무 꽉 참 {sm['busy']:.0%}")
    for p in rep["problems"][:limit]:
        print(f"   ✗ {p['kind']:6s} {p['t0']:7.2f}~{p['t1']:7.2f}초  비트 {p['beat']}  {p['cap']}")
    if len(rep["problems"]) > limit:
        print(f"   … 외 {len(rep['problems']) - limit}건")


def edge_video(mp4, fps: float = 2.0, band: int = 24, y0: int = 60, h: int = 810) -> list[tuple[float, str, float]]:
    """완성 mp4 의 왼쪽·오른쪽 끝 band px 띠에서 '어두운 바탕 위 흰·빨간 글자' 화소가 있는 시각 (사진·신문이 걸친 것도 잡힐 수 있어 눈으로 확인용).
    반환 [(초, 'L'|'R', 글자 줄 비율)]."""
    import numpy as np
    vf = (f"fps={fps},split[a][b];[a]crop={band}:{h}:0:{y0}[l];[b]crop={band}:{h}:iw-{band}:{y0}[r];[l][r]hstack")
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(mp4), "-filter_complex", vf, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                         check=True, capture_output=True).stdout
    arr = np.frombuffer(raw, np.uint8).reshape(-1, h, band * 2, 3).astype(float)
    out = []
    for k, f in enumerate(arr):
        for side, st in (("L", f[:, :band]), ("R", f[:, band:])):
            lum = st.mean(2)
            sat = (st.max(2) - st.min(2)) / np.maximum(1, st.max(2))
            txt = ((lum > 155) & (sat < 0.18)) | ((st[..., 0] > 120) & (st[..., 1] < 70) & (st[..., 2] < 75))
            rows = (txt.sum(1) >= 2) & (np.median(lum, axis=1) < 95)
            if rows.mean() > 0.02:
                out.append((round(k / fps, 1), side, round(float(rows.mean()), 3)))
    return out


def loudness_range(mp4) -> float | None:
    """완성 영상의 음량 폭(LRA, EBU R128) — 4.1 연출 '조용한 곳과 큰 곳 차이 8 LU 이상'."""
    import re
    import subprocess
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(mp4), "-vn", "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True)
    m = re.findall(r"LRA:\s*([\d.]+)\s*LU", r.stderr)
    return float(m[-1]) if m else None


if __name__ == "__main__":       # python -m shorts.motion.qa <영상.mp4> [--nine]  → 풍성함 표 + 문제 구간 (+ 9점: 움직임 90%·멈춤 0·끝 글자)
    import json
    import sys
    import subprocess as _sp
    _wh = _sp.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", sys.argv[1]],
                  capture_output=True, text=True).stdout.strip().split(",")
    _size = (int(_wh[0]), int(_wh[1])) if len(_wh) == 2 and all(x.isdigit() for x in _wh) else (1920, 1080)   # 세로 쇼츠(1080×1920)도 제 크기로 (2026-11-15: 가로로만 잘라 오류였음)
    rep = report(scan_video(sys.argv[1], size=_size))
    print_report(rep)
    print(json.dumps(rep["summary"], ensure_ascii=False))
    _lra = loudness_range(sys.argv[1])                               # 4.1 연출: 음량 폭 (볼커 편 3.7 LU)
    if _lra is not None:
        print(f"   {'✓' if _lra >= 8 else '✗'} [연출] 음량 폭 {_lra:.1f} LU (기준 ≥ 8 LU — 조용한 곳과 큰 곳의 차이, 정점 앞이 가장 조용하게)")
    if "--nine" in sys.argv:
        mv = rep["summary"].get("moving", 0)
        stills = [p for p in rep["problems"] if p["kind"] == "멈춤"]
        edges = edge_video(sys.argv[1])
        print(f"   9점(완성 영상): 움직이는 시간 {mv:.0%} (기준 {NINE['moving']:.0%}) · 멈춤 {len(stills)}곳 · 끝 글자 의심 {len(edges)}곳")
        for t, side, r in edges[:30]:
            print(f"   ? 끝 글자 {t:7.1f}초 {'왼쪽' if side == 'L' else '오른쪽'} ({r:.0%}) — 화면을 열어 확인")
        if mv < NINE["moving"] or stills:
            sys.exit(1)


# ---------------------------------------------------------------- 겹침 검사 (2026-11-13 사용자: 손그림 선이 글자를 가로지르는 곳이 "너무 많다")
def scan_overlaps(scene: str, data: dict, step: float = 0.5, t0: float = 0.0, t1: float | None = None) -> list[dict]:
    """브라우저에서 step 초마다 그려 글자·숫자 상자와 손그림 획·다른 글자·사진 상자가 겹치는 곳을 찾음.
    반환: [{t, beat, kind, a, b}] — kind = 선이 글자를 지남 · 글자끼리 · 숫자와 글자 · 사진 위 글자(띠 없음)."""
    from playwright.sync_api import sync_playwright

    from .assets import ensure_fonts
    from .render import _open, size_of
    ensure_fonts()
    lay = _layout(size_of(data))
    x0, y0, pw, ph = lay["panel"]
    t1 = data["total"] if t1 is None else t1
    beats = data["beats"]
    trans_at = [(b["t0"], b["t0"] + 0.95) for b in beats if (b.get("vis") or {}).get("trans", "dissolve") != "cut"]
    out = []
    with sync_playwright() as p:
        browser, page, httpd, _meta, errors = _open(p, scene, data)
        try:
            page.evaluate("() => { window.__all = true; }")
            t = t0
            while t < t1 - 1e-6:
                if any(a <= t < b for a, b in trans_at):              # 장면 전환 중엔 두 장면이 함께 그려져 겹침이 아님
                    t += step
                    continue
                page.evaluate(PROBE_JS, [t, x0, y0, pw, ph, 48, 22])
                rec = page.evaluate("() => window.__ra || []")
                bi = max([i for i, b in enumerate(beats) if b["t0"] <= t + 1e-6] or [0])
                for k, a, b in _overlap_pairs(rec, ph, pw):
                    out.append({"t": round(t, 2), "beat": bi, "kind": k, "a": a, "b": b})
                t += step
        finally:
            if errors:
                print("⚠  브라우저 오류:\n" + "\n".join(errors[:5]))
            browser.close()
            httpd.shutdown()
    return out


def tag_items(data: dict) -> dict:
    """검사용 사본: 모든 부품에 '비트.번호' 표(_i)를 붙임 → 브라우저가 글자마다 어느 부품 것인지 알려 줌 (그림은 그대로)."""
    beats = []
    for bi, b in enumerate(data["beats"]):
        vis = dict(b.get("vis") or {})
        if vis.get("items"):
            vis["items"] = [{**it, "_i": f"{bi}.{k}"} for k, it in enumerate(vis["items"])]
        beats.append({**b, "vis": vis})
    return {**data, "beats": beats}


def item_index(data: dict) -> dict:
    """'비트.번호' → 부품 dict."""
    return {f"{bi}.{k}": it for bi, b in enumerate(data["beats"]) for k, it in enumerate((b.get("vis") or {}).get("items") or [])}


def scan_full(scene: str, data: dict, step: float = 0.5, t0: float = 0.0, t1: float | None = None) -> dict:
    """렌더 전 검사 한 번에 (2026-12-19): step 초마다 그려 화면 표본(scan_data 와 같음)·겹침 상자(RECA)·모든 글자·그린 부품·브라우저 오류를 받음.
    없는 부품 종류는 그리기 전에 먼저 찾음(missing). 반환 {samples, recs:[{t, ra, gl, dr}], errors, missing}."""
    import numpy as np
    from playwright.sync_api import sync_playwright

    from .assets import ensure_fonts
    from .render import _open, size_of
    ensure_fonts()
    lay = _layout(size_of(data))
    x0, y0, pw, ph = lay["panel"]
    sc = 480 / pw
    W, H = 480, int(round(ph * sc))
    t1 = data["total"] if t1 is None else t1
    tagged = tag_items(data)
    used = sorted({it["type"] for b in data["beats"] for it in ((b.get("vis") or {}).get("items") or []) if it.get("type")})
    frames, boxes, recs, errors, missing = [], [], [], [], []
    with sync_playwright() as p:
        browser, page, httpd, _meta, errors = _open(p, scene, tagged)
        try:
            kinds = page.evaluate("() => window.__kinds ? window.__kinds() : null")
            if kinds is not None:
                missing = [k for k in used if k not in set(kinds)]
            if not missing:
                page.evaluate("() => { window.__all = true; window.__gly = true; }")
                t = t0
                while t < t1 - 1e-6:
                    b64 = page.evaluate(PROBE_JS, [t, x0, y0, pw, ph, W, H])
                    frames.append(np.frombuffer(base64.b64decode(b64), np.uint8).reshape(H, W))
                    tb, ra, gl, dr = page.evaluate("() => [window.__tb || [], window.__ra || [], window.__gl || [], window.__dr || []]")
                    boxes.append(tb)
                    recs.append({"t": round(t, 3), "ra": ra, "gl": gl, "dr": dr})
                    t += step
        finally:
            browser.close()
            httpd.shutdown()
    out = _scan_arrays(frames, step, lay, sc, "probe") if frames else []
    from . import look
    for s, tb, rc in zip(out, boxes, recs):
        s["t"] = round(s["t"] + t0, 3)
        s["edge"] = _edge_boxes(tb, pw, ph)
        s["base"] = look.base_of(rc, (pw, ph))                                # 맨 밑에 그린 조각 — 같은 조각이 이어지면 같은 장면 (look.stats)
    return {"samples": out, "recs": recs, "errors": list(errors), "missing": missing, "panel": (pw, ph)}


def _overlap_pairs(rec: list, ph: float, pw: float = 1920) -> list[tuple[str, str, str]]:
    texts = [r for r in rec if r["k"] in ("t", "n") and r["b"][1] < ph - 4 and (r["b"][2] - r["b"][0]) > 8]
    paths = [r["p"] for r in rec if r["k"] == "p"]
    icons = [r["b"] for r in rec if r["k"] == "i"]
    media = [r for r in rec if r["k"] == "m"]

    def shrink(b, pad=12, ft=0.1, fb=0.06):
        """글자 상자 + 둘레 여유 pad (2026-11-13: 좌우를 4% 깎던 것 → 글자 끝이 선에 붙거나 걸쳐도 통과됐음 — 첫 화면 '238조 원'·'$178.5B' 가
        통 벽에 닿은 채 나감). 위아래는 글꼴 상자가 넉넉하므로 조금만 깎고, 좌우·위아래 모두 pad 만큼 넓혀 '닿음'도 겹침으로 셈."""
        w, h = b[2] - b[0], b[3] - b[1]
        return (b[0] - pad, b[1] + h * ft - pad * 0.5, b[2] + pad, b[3] - h * fb + pad * 0.5)

    def inter(a, b):
        return max(0.0, min(a[2], b[2]) - max(a[0], b[0])) * max(0.0, min(a[3], b[3]) - max(a[1], b[1]))

    def area(b):
        return max(1.0, (b[2] - b[0]) * (b[3] - b[1]))

    res = []
    for i, r in enumerate(texts):
        bx = shrink(r["b"])
        name = r.get("s", "")
        eb = r.get("pb") or r["b"]                                    # 끝 검사는 띠까지 포함한 크기로
        if (eb[0] < 40 or eb[2] > pw - 40) and r["b"][1] < ph - 40:   # 화면 왼쪽·오른쪽 끝 40px 안 (아래 출처 줄은 제외)
            res.append(("화면 끝에 닿음", name, "왼쪽 끝" if eb[0] < 40 else "오른쪽 끝"))
        for pts in paths:                                             # 선이 글자를 지나감
            hit = False
            for (ax, ay), (cx, cy) in zip(pts, pts[1:]):
                n = max(1, int(max(abs(cx - ax), abs(cy - ay)) / 4))
                for j in range(n + 1):
                    u = j / n
                    px, py = ax + (cx - ax) * u, ay + (cy - ay) * u
                    if bx[0] <= px <= bx[2] and bx[1] <= py <= bx[3]:
                        hit = True
                        break
                if hit:
                    break
            if hit:
                res.append(("선이 글자를 지남", name, "손그림 선"))
                break
        for ib in icons:
            if inter(bx, ib) > 0.12 * area(bx):
                res.append(("그림이 글자를 덮음", name, "아이콘"))
                break
        bt = shrink(r["b"], pad=4)
        for r2 in texts[i + 1:]:
            b2 = shrink(r2["b"], pad=4)
            if r2.get("s") == name and inter(bt, b2) > 0.9 * min(area(bt), area(b2)):
                continue                                              # 같은 글자를 두 번 그린 것(이어지는 장면)
            if inter(bt, b2) > 0.02 * min(area(bt), area(b2)):
                res.append(("글자끼리 겹침" if "n" not in (r["k"], r2["k"]) else "숫자와 글자 겹침", name, r2.get("s", "")))
        if r["k"] == "t" and not r.get("plate"):
            for m in media:
                if m.get("t") == "bf_tank":
                    if inter(bx, m["b"]) > 0.15 * area(bx):
                        res.append(("글자가 통 안에 겹침", name, "통"))
                    continue
                ov = inter(bx, m["b"]) / area(bx)
                if 0.12 < ov:
                    res.append(("사진·서류 위 글자(띠 없음)", name, m.get("t", "")))
                    break
    return res


def overlaps_from(full: dict, data: dict) -> list[dict]:
    """scan_full 기록으로 scan_overlaps 와 같은 결과 (브라우저를 한 번 더 띄우지 않음)."""
    pw, ph = full.get("panel") or (1920, 880)
    beats = data["beats"]
    trans_at = [(b["t0"], b["t0"] + 0.95) for b in beats if (b.get("vis") or {}).get("trans", "dissolve") != "cut"]
    out = []
    for rc in full.get("recs") or []:
        t = rc["t"]
        if any(a <= t < b for a, b in trans_at):
            continue
        bi = max([i for i, b in enumerate(beats) if b["t0"] <= t + 1e-6] or [0])
        for k, a, b in _overlap_pairs(rc.get("ra") or [], ph, pw):
            out.append({"t": round(t, 2), "beat": bi, "kind": k, "a": a, "b": b})
    return out


def hard_errors(full: dict) -> list[str]:
    """그리기 전에 멈춰야 하는 오류: 없는 부품 종류 · 못 불러온 그림·옛 영상 프레임·파일 · 브라우저 스크립트 오류 (2026-12-19 — 전엔 경고만 찍고 빈 화면으로 렌더함)."""
    out = [f"없는 부품 종류: {k} (이름이 틀렸거나 조각 스크립트가 frame.html 에 없음)" for k in full.get("missing") or []]
    seen = set()
    for e in full.get("errors") or []:
        if e not in seen:
            seen.add(e)
            out.append(e)
    return out


def summarize_overlaps(found: list[dict], beats: list | None = None) -> list[dict]:
    """같은 비트·같은 쌍은 한 줄로 (처음 시각·횟수)."""
    seen = {}
    for f in found:
        key = (f["beat"], f["kind"], f["a"], f["b"])
        if key not in seen:
            seen[key] = {**f, "n": 0}
        seen[key]["n"] += 1
    return sorted(seen.values(), key=lambda x: (x["beat"], x["t"]))
