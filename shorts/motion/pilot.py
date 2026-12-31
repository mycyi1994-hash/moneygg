"""파일럿: 완성본과 같은 화질·소리로 짧은 토막만 렌더 (전체 렌더 전에 사람이 눈과 귀로 보는 용도, 완본 아님).

  python -m shorts.motion.pilot <편> [--from 0] [--to 30] [--part 기] [--out 파일.mp4] [--sound] [--workers 3]

--part 기|승|전|결 = 그 파트만 (대본 비트의 part 표시로 나눔 — 화면도 대본처럼 한 파트씩 만들어 사용자에게 보임, 2026-12-31).

저장된 목소리(output/paper/voice/<편>)로만 만듦 — 새로 합성하지 않음. 소리는 편 전체를 섞은 뒤(마지막 음량 맞춤까지) 그 토막만 자르므로 완성본과 같음.
--sound = 그림 없이 전체 소리만 (output/paper/pilot/<편>_mix.wav).
"""
from __future__ import annotations

import argparse
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def mix(data: dict, ep: dict, clips: list, out: Path) -> Path:
    """편 전체 소리(목소리+음악+효과음+장소 소리, 마지막 음량 맞춤까지)를 wav 로."""
    from playwright.sync_api import sync_playwright
    from .render import _compose_music, _open, master_af
    with sync_playwright() as p:                                       # 구간표(plan)·효과음은 장면이 알려 줌 (render 와 같은 길)
        browser, _page, httpd, meta, _err = _open(p, "paper", data)
        browser.close()
        httpd.shutdown()
    meta = {**meta, **({"mix": data["mix"]} if data.get("mix") else {}), **({"vary": True} if data.get("vary") else {}), **{k: data[k] for k in ("score", "levels") if data.get(k)}}
    wav = _compose_music(meta, float(meta["duration"]), out, ep["mood"], 7, clips)
    full = out.with_suffix(".wav")
    tmp = out.with_suffix(".m.wav")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(wav), "-af", master_af(wav, data.get("master")), "-ar", "44100", str(tmp)], check=True)
    if Path(wav) != full:
        Path(wav).unlink(missing_ok=True)
    tmp.replace(full)
    return full


def main(argv: list[str] | None = None) -> int:
    from .paper import _sec
    from .render import _render_parallel
    from .sheet import load, mmss
    a = argparse.ArgumentParser(prog="shorts.motion.pilot")
    a.add_argument("key")
    a.add_argument("--from", dest="a", default="0")
    a.add_argument("--to", dest="b", default="30")
    a.add_argument("--part")
    a.add_argument("--out")
    a.add_argument("--sound", action="store_true")
    a.add_argument("--workers", type=int, default=3)
    o = a.parse_args(argv)
    data, ep, clips = load(o.key)
    if not clips:
        raise SystemExit("저장된 목소리가 없음 → 먼저 목소리를 만들거나 voice-cache 브랜치에서 되살릴 것")
    span = None
    if o.part:                                                         # 소리를 섞기 전에 파트 이름부터 확인
        from .look import part_spans
        spans = part_spans(data)
        if o.part not in spans:
            raise SystemExit(f"파트 '{o.part}' 표시가 없음 — 대본 비트에 part=\"기\" 처럼 적을 것 (있는 파트: {', '.join(spans) or '없음'})")
        span = spans[o.part]
    d = ROOT / "output/paper/pilot"
    d.mkdir(parents=True, exist_ok=True)
    wav = mix(data, ep, clips, d / f"{o.key}_mix.wav")
    print(f"   전체 소리: {wav}")
    if o.sound:
        return 0
    t0, t1 = _sec(o.a), min(_sec(o.b), float(data["total"]))
    if span:
        t0, t1 = span
    out = Path(o.out) if o.out else d / f"{o.key}_pilot_{o.part + '_' if o.part else ''}{int(t0)}-{int(t1)}.mp4"
    fps = 30
    parts = _render_parallel("paper", data, round(t1 * fps), fps, ep.get("crf", 17), o.workers, out.with_suffix(".tmp.mp4"), start=round(t0 * fps))
    lst = out.with_suffix(".txt")
    lst.write_text("".join(f"file '{p}'\n" for p in parts), encoding="utf-8")
    dur = t1 - t0
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-ss", f"{t0:.3f}", "-t", f"{dur:.3f}", "-i", str(wav),
                    "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-af", f"afade=t=out:st={max(0, dur - 0.8):.2f}:d=0.8", "-c:a", "aac", "-b:a", "192k",
                    "-t", f"{dur:.3f}", "-movflags", "+faststart", str(out)], check=True)
    for p in [*parts, str(lst)]:
        Path(p).unlink(missing_ok=True)
    print(f"✅ 파일럿 {mmss(t0)}~{mmss(t1)} (완본 아님): {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
