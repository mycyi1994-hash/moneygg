"""진짜 사진을 자동으로 입체(2.5D)로 — 사람·물체(앞)와 배경(뒤)을 나눠 겹을 만들고, 카메라 움직임을 이름으로 (2026-12-19).

인물 캐릭터를 빼면서(사용자 "인물은 아예 빼버려야지") 화면의 뼈대가 진짜 사진·영상이 됨. 그런데 gr_depth 는 겹 경계를
사람이 띠·타원·다각형 숫자로 그려 줘야 했음(사진마다 손 작업) → 이 모듈이 대신 함.

· 앞 겹 = U²-Net 계열 '눈에 띄는 물체' 분할 (silueta 43MB, 없으면 u2netp 4.6MB · Apache-2.0, rembg 공개 모델 파일을 그대로 받아 onnxruntime 으로 돌림)
· 결과는 web/assets/img/_mask/<사진>.png (검정 + 알파) · .json (앞 물체 상자·무게중심·넓이) 로 저장해 다시 씀
· build() 가 gr_depth 조각의 auto="push" 같은 이름을 겹·카메라 키프레임으로 펼침 (paper._auto_depth)

카메라 이름 (사진 위):  push 다가가기(긴장, 앞 물체 쪽으로) · pull 당기기(충격, 확대에서 빠르게 물러남) · pan 훑기(왼→오, 가로 사진) ·
                        tilt 위→아래 · rack 초점 이동(뒤 → 앞 물체) · away 멀어지기(고립, 천천히 물러남) · still 거의 멈춤(숨 쉬는 곳)
"""

from __future__ import annotations

import hashlib
import json
import urllib.request
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter

WEB = Path(__file__).parent / "web"
IMG = WEB / "assets" / "img"
MASKS = IMG / "_mask"
MODELS = Path.home() / ".cache" / "moneygg-models"
MODEL_URL = "https://github.com/danielgatis/rembg/releases/download/v0.0.0/{}.onnx"
MODEL_SHA = {"silueta": "75da6c8d2f8096ec", "u2netp": "309c8469258dda74"}     # sha256 앞 16자 (받은 파일 확인)
MOVES = ("push", "pull", "pan", "tilt", "rack", "away", "still")


def _model(name: str) -> Path:
    MODELS.mkdir(parents=True, exist_ok=True)
    p = MODELS / f"{name}.onnx"
    if not p.exists():
        tmp = p.with_suffix(".part")
        urllib.request.urlretrieve(MODEL_URL.format(name), tmp)
        tmp.rename(p)
    sha = hashlib.sha256(p.read_bytes()).hexdigest()[:16]
    if MODEL_SHA.get(name) and sha != MODEL_SHA[name]:
        p.unlink()
        raise RuntimeError(f"분할 모델 {name} 파일이 예상과 다름 (sha {sha}) — 지우고 다시 받으세요")
    return p


_SESS = {}


def _session(name: str):
    if name not in _SESS:
        import onnxruntime as ort
        _SESS[name] = ort.InferenceSession(str(_model(name)), providers=["CPUExecutionProvider"])
    return _SESS[name]


def saliency(img: Image.Image, model: str = "silueta") -> np.ndarray:
    """사진 → 앞 물체 확률 (0~1, 사진 크기). U²-Net 입력: 320×320, ImageNet 평균·표준편차."""
    try:
        sess = _session(model)
    except Exception:                                              # noqa: BLE001 — 큰 모델을 못 받으면 작은 모델로
        model = "u2netp"
        sess = _session(model)
    rgb = img.convert("RGB")
    x = np.asarray(rgb.resize((320, 320), Image.LANCZOS), dtype=np.float32) / 255.0
    x = (x - np.array([0.485, 0.456, 0.406], np.float32)) / np.array([0.229, 0.224, 0.225], np.float32)
    x = x.transpose(2, 0, 1)[None]
    out = sess.run(None, {sess.get_inputs()[0].name: x})[0][0, 0]
    lo, hi = float(out.min()), float(out.max())
    out = (out - lo) / (hi - lo + 1e-8)
    m = Image.fromarray((out * 255).astype(np.uint8)).resize(rgb.size, Image.LANCZOS)
    return np.asarray(m, dtype=np.float32) / 255.0


def mask(name: str, force: bool = False, model: str = "silueta") -> dict:
    """사진 파일 이름(assets/img 안) → 앞 겹 알파 PNG + 정보. 이미 있으면 다시 씀.
    반환 {key, png, box:[x0,y0,x1,y1](0~1), c:[cx,cy](0~1), area(0~1), ok(나눌 만한가)}."""
    src = IMG / name
    stem = Path(name).stem
    MASKS.mkdir(parents=True, exist_ok=True)
    js, png = MASKS / f"{stem}.json", MASKS / f"{stem}.png"
    if js.exists() and png.exists() and not force:
        return json.loads(js.read_text(encoding="utf-8"))
    im = Image.open(src)
    if max(im.size) > 1600:                                        # 겹 그림은 1600px 이면 충분 (화면 1920 에서 1.12배 확대)
        im = im.copy()
        im.thumbnail((1600, 1600), Image.LANCZOS)
    p = saliency(im, model)
    hard = (p > 0.5).astype(np.float32)
    area = float(hard.mean())
    a = Image.fromarray((np.clip((p - 0.35) / 0.3, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2))
    rgba = Image.new("RGBA", im.size, (0, 0, 0, 0))
    rgba.putalpha(a)
    rgba.save(png, optimize=True)
    ys, xs = np.nonzero(hard)
    if len(xs):
        W, H = im.size
        box = [round(float(xs.min()) / W, 3), round(float(ys.min()) / H, 3), round(float(xs.max()) / W, 3), round(float(ys.max()) / H, 3)]
        c = [round(float(xs.mean()) / W, 3), round(float(ys.mean()) / H, 3)]
    else:
        box, c = [0, 0, 1, 1], [0.5, 0.5]
    info = {"key": f"{stem}__fg", "png": f"assets/img/_mask/{stem}.png", "box": box, "c": c, "area": round(area, 3),
            "ok": 0.03 <= area <= 0.75, "model": model}
    js.write_text(json.dumps(info, ensure_ascii=False), encoding="utf-8")
    return info


def info(name: str) -> dict | None:
    """저장해 둔 겹 정보 (없으면 None — build 는 사진 처리 없이도 돌아야 함)."""
    js = MASKS / f"{Path(name).stem}.json"
    return json.loads(js.read_text(encoding="utf-8")) if js.exists() else None


def layers(meta: dict | None) -> list[dict]:
    """gr_depth 겹: 앞 물체(깊이 0.9) + 바닥 띠(0.55, 앞 물체가 작을 때). 나눌 수 없으면 바닥 띠만."""
    out = []
    if meta and meta.get("ok"):
        if meta["area"] < 0.25:
            out.append({"band": [0.72, 1.0], "d": 0.5, "feather": 0.06})
        out.append({"mask": meta["key"], "d": 0.9, "feather": 0.004})
    else:
        out.append({"band": [0.66, 1.0], "d": 0.6, "feather": 0.05})
    return out


def move(kind: str, meta: dict | None, dur: float, strength: float = 1.0) -> dict:
    """사진 위 카메라 이름 → gr_depth 의 cam=[[t,[x,y,z]]…] (x·y 는 −1~1 흐름) · focus=[[t,d]…].
    앞 물체 무게중심이 있으면 그쪽으로 다가감."""
    assert kind in MOVES, f"사진 카메라 이름 '{kind}' 없음 (있는 것: {', '.join(MOVES)})"
    cx, cy = (meta or {}).get("c") or [0.5, 0.45]
    tx, ty = round((cx - 0.5) * 1.6, 2), round((cy - 0.5) * 1.4, 2)     # 화면 흐름 단위로 (사진 가장자리 = ±0.8)
    d = max(1.0, dur)
    s = strength
    if kind == "push":
        return {"cam": [[0, [0, 0, 1.0]], [d, [tx * 0.6 * s, ty * 0.6 * s, 1 + 0.16 * s]]], "focus": [[0, 0.55], [d * 0.6, 0.9]]}
    if kind == "pull":
        return {"cam": [[0, [tx * 0.7, ty * 0.7, 1 + 0.32 * s]], [min(1.4, d * 0.4), [tx * 0.15, ty * 0.15, 1.04]], [d, [0, 0, 1.0]]],
                "focus": [[0, 0.9], [d, 0.9]]}
    if kind == "pan":
        return {"cam": [[0, [-0.75 * s, ty * 0.3, 1.1]], [d, [0.75 * s, ty * 0.3, 1.1]]]}
    if kind == "tilt":
        return {"cam": [[0, [tx * 0.3, -0.7 * s, 1.1]], [d, [tx * 0.3, 0.6 * s, 1.1]]]}
    if kind == "rack":
        return {"cam": [[0, [0, 0, 1.04]], [d, [tx * 0.3, ty * 0.3, 1.1]]], "focus": [[0, 0.05], [min(d, 1.2) + 0.3, 0.05], [min(d, 2.6) + 0.6, 0.9]]}
    if kind == "away":
        return {"cam": [[0, [tx * 0.5, ty * 0.5, 1 + 0.2 * s]], [d, [0, 0, 1.0]]], "focus": [[0, 0.9], [d, 0.6]]}
    return {"cam": [[0, [0, 0, 1.02]], [d, [0.05, 0, 1.05]]]}                 # still


def ensure(ep: dict) -> list[str]:
    """에피소드의 auto 사진(gr_depth auto=…)마다 앞 겹을 만들어 둠 (paper.make 가 build 전에 부름). 반환: 만든·있는 사진 이름."""
    names = []
    imgs = ep.get("images") or {}
    for b in ep["beats"]:
        vs = [b["vis"]] + list(b.get("shots") or [])
        for v in vs:
            for it in v.get("items") or []:
                if it.get("type") == "gr_depth" and it.get("auto") and it.get("img") in imgs:
                    n = Path(imgs[it["img"]]).name
                    if n not in names and (IMG / n).exists():
                        mask(n)
                        names.append(n)
    return names
