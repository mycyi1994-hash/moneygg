"""비트 시트: 렌더 없이 고른 비트만 그려 한 장으로 모아 봄 (화면 만드는 중 · 전달 전 눈 검사).

  python -m shorts.motion.sheet <편> [--beats o_buy,o_say] [--at 0.1,0.5,0.9] [--sec 3.4,7:02] [--cols 3] [--full] [--out 폴더] [--shots]

저장해 둔 목소리(output/paper/voice/<편>)가 있으면 실제 말 시각으로(크레딧 안 씀), 없으면 음절 수 어림으로 셈함.
--at = 그림(샷)마다 그 길이의 몇 할 지점 · --sec = 전체 시각을 콕 집어 · --full = 한 장씩 1920 PNG 도 남김 · --shots = 샷 표(실제 시각).
칸 위 이름표 = 전체 시각 · 비트 이름 · 샷 번호.
"""
from __future__ import annotations

import argparse
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def data_of(key: str) -> tuple[dict, dict, bool]:
    """편 → (렌더 데이터, 에피소드, 실제 목소리 시각인지). 목소리는 캐시에 있을 때만 씀 — 새로 합성하지 않음."""
    data, ep, clips = load(key)
    return data, ep, clips is not None


def load(key: str) -> tuple[dict, dict, list | None]:
    """편 → (렌더 데이터, 에피소드, 목소리 조각들 또는 None = 어림 시각)."""
    from . import depth, manifest
    from .assets import ensure_footage
    from .paper import breathe, build, episodes, narrate, tighten
    from .retention import estimate
    from ..tts import typecast
    ep = episodes()[key]()
    if ep.get("footage"):
        fps, w = manifest.film_fps(ep)
        ep["footage_meta"] = ensure_footage(ep["footage"], fps=fps, width=w)
    depth.ensure(ep)
    vdir, take = ROOT / "output/paper/voice" / key, None
    if vdir.exists() and any(vdir.iterdir()):
        real, env = typecast.requests, os.environ.get("TYPECAST_API_KEY")

        class _NoCall:                                              # 새로 합성하지 않음 (크레딧): 캐시에 없으면 어림으로
            def __getattr__(self, n):
                raise RuntimeError("저장된 목소리가 없는 문장이 있음")
        try:
            typecast.requests = _NoCall()
            os.environ["TYPECAST_API_KEY"] = env or "cache-only"
            take = narrate(ep, vdir)
            tg = ep.get("tight", (0.32, 0.24))
            take = tighten(take, min_gap=tg[0], keep=tg[1])
            if ep.get("breathe"):
                take = breathe(take, ep["beats"], *ep["breathe"])
        except Exception as e:                                      # noqa: BLE001  목소리가 모자라면 어림으로
            print(f"   ! 저장된 목소리를 못 씀 ({str(e)[:80]}) → 음절 수 어림")
            take = None
        finally:
            typecast.requests = real
            if env is None:
                os.environ.pop("TYPECAST_API_KEY", None)
    if take:
        data, clips = build(ep, take)
        return data, ep, clips or []
    return estimate(ep), ep, None


def mmss(t: float) -> str:
    return f"{int(t // 60)}:{t % 60:04.1f}"


def pick(data: dict, ep: dict, beats: list[str] | None, at: list[float]) -> list[tuple[float, str]]:
    """그릴 시각과 이름표: 고른 비트의 샷마다 at 할 지점."""
    keys = [b.get("k") or str(i) for i, b in enumerate(ep["beats"])]
    out, n = [], {}
    for b in data["beats"]:
        k = keys[b["of"]] if "of" in b else (b.get("k") or "?")
        n[k] = n.get(k, 0) + 1
        if beats and k not in beats:
            continue
        for a in at:
            t = b["t0"] + (b["t1"] - b["t0"]) * a
            out.append((round(t, 2), f"{mmss(t)}  {k} #{n[k]}"))
    return out


def montage(paths: list[str], labels: list[str], out: Path, cols: int = 3, w: int = 640) -> Path:
    from PIL import Image, ImageDraw, ImageFont
    ims = []
    font = ImageFont.truetype(str(ROOT / "shorts/motion/web/assets/fonts/Pretendard-Black.otf"), 22)
    for p, s in zip(paths, labels):
        im = Image.open(p).convert("RGB")
        im = im.resize((w, round(im.height * w / im.width)))
        c = Image.new("RGB", (w, im.height + 30), "#111")
        c.paste(im, (0, 30))
        ImageDraw.Draw(c).text((8, 2), s, fill="#ffd84a", font=font)
        ims.append(c)
    h = max(i.height for i in ims)
    rows = -(-len(ims) // cols)
    sheet = Image.new("RGB", (cols * w + (cols - 1) * 6, rows * (h + 6)), "#444")
    for i, im in enumerate(ims):
        sheet.paste(im, ((i % cols) * (w + 6), (i // cols) * (h + 6)))
    sheet.save(out, quality=88)
    return out


def main(argv: list[str] | None = None) -> int:
    from . import bar41
    from .paper import _sec
    from .render import preview
    a = argparse.ArgumentParser(prog="shorts.motion.sheet")
    a.add_argument("key")
    a.add_argument("--beats")
    a.add_argument("--at", default="0.35,0.85")
    a.add_argument("--sec")
    a.add_argument("--cols", type=int, default=3)
    a.add_argument("--per", type=int, default=12, help="시트 한 장에 몇 칸")
    a.add_argument("--full", action="store_true")
    a.add_argument("--out")
    a.add_argument("--shots", action="store_true")
    o = a.parse_args(argv)
    data, ep, real = data_of(o.key)
    print(f"{'실제 목소리 시각' if real else '어림 시각'} · 전체 {mmss(data['total'])} · 그림 {len(data['beats'])}개")
    if o.shots:
        bar41.print_shots(data, ep.get("look"))
        return 0
    want = pick(data, ep, o.beats.split(",") if o.beats else None, [float(x) for x in o.at.split(",")]) if not o.sec else \
        [(t, mmss(t)) for t in (_sec(x) for x in o.sec.split(","))]
    assert want, "고른 비트가 없음"
    out = Path(o.out) if o.out else ROOT / "output/paper/sheet" / o.key
    out.mkdir(parents=True, exist_ok=True)
    tmp = out / "_full"
    paths = [str(p) for p in preview("paper", data, [t for t, _ in want], tmp)]
    for i in range(0, len(want), o.per):
        f = montage(paths[i:i + o.per], [s for _, s in want[i:i + o.per]], out / f"sheet_{(o.beats or 'all').split(',')[0]}_{i // o.per:02d}.jpg", o.cols)
        print(f"   {f}")
    if o.full:
        print(f"   한 장씩: {tmp}")
    else:
        for p in set(paths):
            Path(p).unlink(missing_ok=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
