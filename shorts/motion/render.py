"""브라우저 캔버스로 프레임을 그려 MP4(기본 1080x1920, data["size"] 로 가로 1920x1080 도) 로 만드는 렌더러.

흐름: 로컬 웹서버 → Chromium(Playwright) 에서 web/frame.html 열기 → 장면 init(data)
     → 프레임마다 frame(t) 가 JPEG 를 돌려줌 → ffmpeg 로 인코딩 + 코드로 작곡한 BGM 합치기.
"""

from __future__ import annotations

import base64
import functools
import shutil
import subprocess
import threading
import time
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from .assets import WEB_DIR, ensure_flags, ensure_fonts

W, H = 1080, 1920


class _QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *args):  # noqa: D401 - 로그 끄기
        pass


def _serve():
    handler = functools.partial(_QuietHandler, directory=str(WEB_DIR))
    httpd = ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd


def _from_disk(route):
    """페이지 요청을 소켓 대신 web/ 폴더 파일로 바로 응답."""
    import mimetypes
    from urllib.parse import unquote, urlparse
    f = Path(WEB_DIR) / unquote(urlparse(route.request.url).path).lstrip("/")
    if f.is_file():
        route.fulfill(status=200, body=f.read_bytes(), content_type=mimetypes.guess_type(f.name)[0] or "application/octet-stream")
    else:
        route.fulfill(status=404, body=b"")


def _launch(p):
    try:
        return p.chromium.launch()
    except Exception:  # noqa: BLE001 - 설치된 크로미움 경로로 재시도
        for cand in [*sorted(Path("/opt/pw-browsers").glob("chromium-*/chrome-linux*/chrome")), Path("/opt/pw-browsers/chromium")]:
            if not cand.exists():
                continue
            return p.chromium.launch(executable_path=str(cand))
        raise


def size_of(data: dict) -> tuple[int, int]:
    """화면 크기: data["size"] = [가로, 세로] (롱폼 16:9 는 [1920, 1080]). 없으면 세로 쇼츠 1080×1920."""
    w, h = data.get("size") or (W, H)
    return int(w), int(h)


def _open(p, scene: str, data: dict):
    browser = _launch(p)
    w, h = size_of(data)
    page = browser.new_page(viewport={"width": w, "height": h}, device_scale_factor=1)
    errors: list[str] = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.on("console", lambda m: m.type == "error" and not m.text.startswith("Failed to load resource") and errors.append(m.text))
    page.on("response", lambda r: r.status >= 400 and not r.url.endswith("/favicon.ico")
            and errors.append(f"파일을 못 찾음 ({r.status}): {r.url.split('/', 3)[-1]}"))   # 무엇이 없는지 주소까지 (2026-12-19 검사기)
    httpd = _serve()
    origin = f"http://127.0.0.1:{httpd.server_address[1]}"
    page.route(f"{origin}/**", _from_disk)                                   # 윈도우 보안 프로그램(AdGuard·V3 등)이 로컬 연결을 끊어도 되게 디스크에서 바로 줌
    page.goto(f"{origin}/frame.html?w={w}&h={h}")
    try:
        meta = page.evaluate("d => window.__init(d)", {"scene": scene, **data})
    except Exception:
        print("\n".join(errors))
        raise
    return browser, page, httpd, meta, errors


def preview(scene: str, data: dict, times, out_dir: Path) -> list[str]:
    """지정한 시각(초)의 정지 화면 PNG 를 저장 (검수용)."""
    from playwright.sync_api import sync_playwright
    ensure_fonts()
    ensure_flags(data.get("flags", []))
    out_dir.mkdir(parents=True, exist_ok=True)
    paths = []
    with sync_playwright() as p:
        browser, page, httpd, meta, errors = _open(p, scene, data)
        try:
            for t in times:
                url = page.evaluate("async ([t, f]) => { let u = window.__frame(t, f); for (let i = 0; i < 4 && window.__pendingLoads && window.__pendingLoads.length; i++) { await Promise.all(window.__pendingLoads.splice(0)); u = window.__frame(t, f); } return u; }", [float(t), "png"])
                path = out_dir / f"{scene}_{t:05.1f}.png"
                path.write_bytes(base64.b64decode(url.split(",", 1)[1]))
                paths.append(str(path))
        finally:
            if errors:
                print("⚠  브라우저 오류:\n" + "\n".join(errors[:5]))
            browser.close()
            httpd.shutdown()
    return paths


def _render_range(scene: str, data: dict, a: int, b: int, fps: int, crf: int, part: str) -> str:
    """(나눠 그리기 일꾼) a~b-1 번째 프레임만 그려 소리 없는 영상 조각으로. 별도 프로세스에서 브라우저를 따로 띄움."""
    from playwright.sync_api import sync_playwright
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-c:v", "mjpeg", "-framerate", str(fps), "-i", "-",
           "-an", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", str(crf), "-preset", "medium", "-r", str(fps), part]
    RECYCLE = 1500                                                    # 긴 롱폼: 브라우저 메모리가 쌓여 'Target crashed' → 1,500프레임마다 새로 열고, 죽으면 그 프레임부터 이어 그림
    with sync_playwright() as p:
        browser, page, httpd, _meta, errors = _open(p, scene, data)
        proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        try:
            k, done, fails = a, 0, 0
            while k < b:
                try:
                    if not done:                                     # 새로 연 브라우저의 첫 장은 글 그늘이 다르게 나옴(한 장만 어두워 깜빡임) → 같은 장을 한 번 그려 버리고 시작
                        page.evaluate("async ([t, f]) => { let u = window.__frame(t, f); for (let i = 0; i < 4 && window.__pendingLoads && window.__pendingLoads.length; i++) { await Promise.all(window.__pendingLoads.splice(0)); u = window.__frame(t, f); } return u; }", [k / fps, "jpeg"])
                    url = page.evaluate("async ([t, f]) => { let u = window.__frame(t, f); for (let i = 0; i < 4 && window.__pendingLoads && window.__pendingLoads.length; i++) { await Promise.all(window.__pendingLoads.splice(0)); u = window.__frame(t, f); } return u; }", [k / fps, "jpeg"])
                except Exception as e:                                # 렌더러가 죽음 → 새 브라우저로 같은 프레임부터
                    fails += 1
                    if fails > 6:
                        raise
                    print(f"   ↻ 브라우저 다시 열기 (프레임 {k}, {str(e)[:60]})")
                    try:
                        browser.close(); httpd.shutdown()
                    except Exception:
                        pass
                    browser, page, httpd, _meta, errors = _open(p, scene, data)
                    done = 0
                    continue
                proc.stdin.write(base64.b64decode(url.split(",", 1)[1]))
                k += 1; done += 1
                if done >= RECYCLE and k < b:
                    browser.close(); httpd.shutdown()
                    browser, page, httpd, _meta, errors = _open(p, scene, data)
                    done = 0
        finally:
            proc.stdin.close()
            proc.wait()
            try:
                browser.close(); httpd.shutdown()
            except Exception:
                pass
    if proc.returncode != 0:
        raise RuntimeError(f"조각 인코딩 실패: {part}")
    return part


def _render_parallel(scene: str, data: dict, total: int, fps: int, crf: int, workers: int, base: Path, start: int = 0) -> list[str]:
    """프레임을 workers 개 구간으로 나눠 동시에 그림 (롱폼용, 4코어에서 약 2배 빠름). 일꾼마다 따로 파이썬·브라우저를 띄움
    (python -m shorts.motion.render --part …). start~total-1 번째 프레임만 (부분 다시 그리기). 반환: 순서대로 조각 경로."""
    import json
    import sys
    cuts = [start + round((total - start) * i / workers) for i in range(workers + 1)]
    parts = [str(base.with_suffix(f".part{i}.mp4").resolve()) for i in range(workers)]
    dfile = base.with_suffix(".data.json").resolve()
    dfile.write_text(json.dumps({"scene": scene, "data": data}, ensure_ascii=False,
                                default=lambda o: o.item() if hasattr(o, "item") else str(o)), encoding="utf-8")
    root = Path(__file__).resolve().parents[2]
    t0 = time.time()
    procs = [subprocess.Popen([sys.executable, "-m", "shorts.motion.render", "--part", str(dfile), str(cuts[i]), str(cuts[i + 1]),
                               str(fps), str(crf), parts[i]], cwd=str(root)) for i in range(workers)]
    codes = [pr.wait() for pr in procs]
    dfile.unlink(missing_ok=True)
    if any(codes):
        raise RuntimeError(f"나눠 그리기 일꾼 실패: {codes}")
    print(f"   … {total - start}프레임을 {workers}갈래로 그림 ({time.time() - t0:.0f}초)")
    return parts


def render(scene: str, data: dict, out_path: Path, fps: int = 30, mood: str = "epic",
           music: bool = True, seed: int = 7, voice: list[dict] | None = None, crf: int = 17,
           workers: int = 1) -> str | None:
    """장면을 MP4 로 렌더링. 성공 시 경로. voice = [{t, path}] 내레이션 조각 (음악은 말할 때 작아짐)."""
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("ℹ  고퀄리티 영상을 만들려면:  pip install playwright  →  playwright install chromium")
        return None
    if not shutil.which("ffmpeg"):
        print("❌ ffmpeg 가 필요합니다. (Windows: winget install ffmpeg / Mac: brew install ffmpeg)")
        return None
    ensure_fonts()
    ensure_flags(data.get("flags", []))
    out_path.parent.mkdir(parents=True, exist_ok=True)

    with sync_playwright() as p:
        browser, page, httpd, meta, errors = _open(p, scene, data)
        try:
            duration = float(meta["duration"])
            total = int(round(duration * fps))
            wav = None
            if music:
                if data.get("mix"):                                   # 에피소드 믹스 설정 (지폐 판 BGM 크기 등)
                    meta = {**meta, "mix": data["mix"]}
                if data.get("vary"):
                    meta = {**meta, "vary": True}
                meta = {**meta, **{k: data[k] for k in ("score", "levels") if data.get(k)}}
                wav = _compose_music(meta, duration, out_path, mood, seed, voice)
            tmp = out_path.with_suffix(".tmp.mp4")
            audio_in = ["-i", str(wav)] if wav else ["-f", "lavfi", "-i",
                                                      "anullsrc=r=44100:cl=stereo"]
            audio_opts = (["-af", master_af(wav, data.get("master"))] if wav else []) + ["-c:a", "aac", "-b:a", "192k"]
            cmd = ["ffmpeg", "-y", "-loglevel", "error",
                   "-f", "image2pipe", "-c:v", "mjpeg", "-framerate", str(fps), "-i", "-",
                   *audio_in, "-map", "0:v", "-map", "1:a", "-shortest",
                   "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", str(crf), "-preset", "medium",
                   "-r", str(fps), *audio_opts, "-movflags", "+faststart", str(tmp)]
            if workers > 1:                                        # 나눠 그리기 → 이어 붙이고 소리 입힘
                parts = _render_parallel(scene, data, total, fps, crf, workers, out_path)
                lst = out_path.with_suffix(".parts.txt")
                lst.write_text("".join(f"file '{Path(x).resolve()}'\n" for x in parts), encoding="utf-8")
                cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lst), *audio_in,
                       "-map", "0:v", "-map", "1:a", "-shortest", "-c:v", "copy", *audio_opts, "-movflags", "+faststart", str(tmp)]
                rc = subprocess.run(cmd).returncode
                for x in [*parts, lst]:
                    Path(x).unlink(missing_ok=True)
                if wav:
                    Path(wav).unlink(missing_ok=True)
                if rc != 0:
                    print("❌ ffmpeg 이어 붙이기 실패")
                    return None
                tmp.replace(out_path)
                if wav:
                    fix_loudness(out_path)
                return str(out_path)
            proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
            t0 = time.time()
            try:
                for k in range(total):
                    url = page.evaluate("async ([t, f]) => { let u = window.__frame(t, f); for (let i = 0; i < 4 && window.__pendingLoads && window.__pendingLoads.length; i++) { await Promise.all(window.__pendingLoads.splice(0)); u = window.__frame(t, f); } return u; }", [k / fps, "jpeg"])
                    proc.stdin.write(base64.b64decode(url.split(",", 1)[1]))
                    if k and k % (fps * 10) == 0:
                        print(f"   … {k // fps}/{int(duration)}초 렌더링 "
                              f"({(time.time() - t0) / k * 1000:.0f}ms/프레임)")
            finally:
                proc.stdin.close()
                proc.wait()
                if wav:
                    Path(wav).unlink(missing_ok=True)
            if errors:
                print("⚠  브라우저 오류:\n" + "\n".join(errors[:5]))
            if proc.returncode != 0:
                print("❌ ffmpeg 인코딩 실패")
                return None
            tmp.replace(out_path)
            if wav:
                fix_loudness(out_path)
            return str(out_path)
        finally:
            browser.close()
            httpd.shutdown()


def keyframes(mp4) -> list[float]:
    """영상의 키프레임 시각(초). 부분 다시 그리기는 키프레임에서 키프레임까지만 바꿔 끼움 (-c copy 로 이어 붙일 수 있게)."""
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-skip_frame", "nokey", "-show_entries", "frame=pts_time",
                        "-of", "csv=p=0", str(mp4)], capture_output=True, text=True, check=True)
    vals = (ln.split(",")[0].strip() for ln in r.stdout.splitlines())
    return sorted({float(x) for x in vals if x and x != "N/A"})


def _frames(mp4) -> int:
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_packets", "-show_entries", "stream=nb_read_packets",
                        "-of", "csv=p=0", str(mp4)], capture_output=True, text=True, check=True)
    return int(r.stdout.strip())


def redo(scene: str, data: dict, src, a: float, b: float, out_path: Path, fps: int = 30, crf: int = 17, workers: int = 1) -> dict:
    """완성 영상 src 의 a~b 초만 다시 그려 끼움 (CLAUDE.md 7절: 전체를 다시 인코딩하면 필름 입자가 뭉개져 움직임 값이 0.2~0.3 떨어짐).
    고칠 구간을 앞뒤 키프레임까지 넓혀 그 프레임만 그리고 → 원본은 그 키프레임에서 -c copy 로 잘라 → 이어 붙이고 원본 소리 그대로.
    끝에 풀기 오류 0 · 프레임 수가 원본과 같은지 확인. 반환: {mp4, a, b, frames}."""
    import tempfile
    src, out_path = Path(src), Path(out_path)
    n = _frames(src)
    kf = keyframes(src)
    ka = max([k for k in kf if k <= a + 1e-3] or [0.0])
    later = [k for k in kf if k >= b - 1e-3]
    fa, fb = round(ka * fps), (round(later[0] * fps) if later else n)
    assert 0 <= fa < fb <= n, f"다시 그릴 구간이 이상함: 프레임 {fa}~{fb} (전체 {n})"
    print(f"   다시 그리기: {ka:.2f}~{fb / fps:.2f}초 (키프레임에 맞춰 넓힘, 프레임 {fa}~{fb - 1} · {fb - fa}장)")
    with tempfile.TemporaryDirectory(dir=str(out_path.parent)) as td:
        tdp = Path(td)
        new = _render_parallel(scene, data, fb, fps, crf, max(1, workers), tdp / "new.mp4", start=fa)
        cuts = [f for f in (fa, fb) if 0 < f < n]
        if cuts:
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(src), "-map", "0:v", "-c", "copy", "-f", "segment",
                            "-segment_frames", ",".join(map(str, cuts)), "-reset_timestamps", "1", str(tdp / "seg%03d.mp4")], check=True)
            segs = sorted(tdp.glob("seg*.mp4"))
            assert len(segs) == len(cuts) + 1, f"원본 자르기 조각 수가 다름: {len(segs)}"
        pieces = ([segs[0]] if fa > 0 else []) + list(map(Path, new)) + ([segs[-1]] if fb < n else [])   # 앞 원본 + 새로 그린 것 + 뒤 원본
        lst = tdp / "list.txt"
        lst.write_text("".join(f"file '{p.resolve()}'\n" for p in pieces), encoding="utf-8")
        tmp = out_path.with_suffix(".redo.mp4")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-i", str(src),
                        "-map", "0:v", "-map", "1:a?", "-c", "copy", "-movflags", "+faststart", str(tmp)], check=True)
    err = subprocess.run(["ffmpeg", "-v", "error", "-i", str(tmp), "-f", "null", "-"], capture_output=True, text=True).stderr.strip()
    m = _frames(tmp)
    if err or m != n:
        raise RuntimeError(f"끼운 영상 확인 실패 (원본 그대로 둠): 프레임 {m}/{n}, 풀기 오류 {err[:300]}")
    tmp.replace(out_path)
    return {"mp4": str(out_path), "a": ka, "b": fb / fps, "frames": fb - fa}


def put_sound(src, wav, out_path) -> str:
    """영상 src 의 그림은 그대로 복사하고 소리만 wav(마지막 음량 맞춤까지 끝난 것)로 바꿔 out_path 에 씀. 프레임 수가 그대로인지 확인."""
    src, out_path = Path(src), Path(out_path)
    n, tmp = _frames(src), out_path.with_suffix(".snd.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(src), "-i", str(wav), "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                    "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(tmp)], check=True)
    m = _frames(tmp)
    if m != n:
        raise RuntimeError(f"소리 끼우기 실패 (원본 그대로 둠): 프레임 {m}/{n}")
    tmp.replace(out_path)
    fix_loudness(out_path)
    return str(out_path)


def master_af(wav, mode: str | None = None) -> str:
    """마지막 음량 맞춤 필터.
    기본(옛 편 그대로): 한 번에 맞추는 loudnorm — 조용한 곳은 키우고 큰 곳은 눌러 음량 폭(LRA)이 납작해짐 (볼커 편 3.7 LU).
    'linear'(지폐 판 롱폼 기본, 2026-12-19): 섞은 소리 전체 LUFS 를 재서 한 번에 같은 만큼만 키우고/줄이고 봉우리만 리미터로 →
    설계한 조용한 곳·큰 곳 차이가 그대로 남음 (4.1 연출 '음량 폭 ≥ 8 LU')."""
    lim = "alimiter=limit={:.2f}:attack={}:release={}:level=false:latency=true"
    if mode == "linear":
        L = measure_lufs(wav)
        if L is not None and L > -70:
            return f"volume={-14.0 - L:.2f}dB,aresample=44100," + lim.format(0.79, 3, 120)
    # 음량 맞춤 뒤 리미터: 0초 타격음이 loudnorm 초반에 0dB 를 넘는 걸 막음 (약 -1.5dBFS)
    return "loudnorm=I=-14:TP=-1.0:LRA=11,aresample=44100," + lim.format(0.84, 1, 60)


def level_env(levels, n: int, sr: int, ramp: float = 1.2, hit: float = 0.06):
    """비트 lvl(dB) → 소리 높낮이 곡선 (n,). 비트 밖은 0dB. 내려갈 땐 ramp 초에 걸쳐 천천히, 6dB 넘게 올라갈 땐 hit 초 만에 (정적 → 쾅)."""
    import numpy as np
    db = np.zeros(n, dtype=np.float32)
    for t0, t1, v in levels:
        db[max(0, int(t0 * sr)): min(n, int(t1 * sr))] = v
    out = db.copy()
    edges = np.flatnonzero(np.diff(db)) + 1
    for e in edges:
        a, b = float(db[e - 1]), float(db[e])
        L = max(1, int((hit if b - a > 6 else ramp) * sr))
        m = min(L, n - e)
        stop = np.flatnonzero(np.diff(db[e:e + m]))           # 다음 경계 전까지만
        m = int(stop[0]) + 1 if len(stop) else m
        out[e:e + m] = a + (b - a) * (np.arange(m, dtype=np.float32) + 1) / L
    return (10 ** (out / 20)).astype(np.float32)


def measure_lufs(path) -> float | None:
    """영상 전체 음량 (EBU R128 통합 LUFS)."""
    import re
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-af", "ebur128", "-f", "null", "-"],
                       capture_output=True, text=True)
    m = re.findall(r"I:\s+(-?[\d.]+) LUFS", r.stderr)
    return float(m[-1]) if m else None


def fix_loudness(path, target: float = -14.0, tol: float = 0.6) -> float | None:
    """한 번에 맞추는 loudnorm 은 쾅 소리가 많으면(봉우리가 높으면) 목표보다 작게 끝남 → 재서 모자라면 키우고 리미터로 봉우리만 눌러 다시 씀.
    영상은 그대로 복사, 소리만 다시 인코딩. 반환: 최종 LUFS."""
    path = Path(path)
    now = measure_lufs(path)
    if now is None or abs(now - target) <= tol:
        fix_peak(path)
        return now
    for _ in range(2):
        tmp = path.with_suffix(".lufs.mp4")
        gain = target - now
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(path), "-c:v", "copy",
                        "-af", f"volume={gain:.2f}dB,alimiter=limit=0.84:attack=1:release=60:level=false:latency=true",
                        "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(tmp)], check=True)
        tmp.replace(path)
        now = measure_lufs(path)
        if now is None or abs(now - target) <= tol:
            break
    print(f"   음량 맞춤: {now} LUFS")
    fix_peak(path)
    return now


def measure_tp(path) -> float | None:
    """실제 최대치(true peak, dBTP). 소리만 읽음."""
    import re
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True)
    m = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", r.stderr)
    return float(m[-1]) if m else None


def fix_peak(path, max_tp: float = -1.0) -> float | None:
    """마지막 AAC 인코딩이 봉우리를 다시 올려 0 dBTP 를 넘는 일이 있음(크뤼게르 편 +0.6) → 넘으면 리미터로 봉우리만 눌러 소리만 다시 씀."""
    path = Path(path)
    tp = measure_tp(path)
    if tp is None or tp <= max_tp:
        return tp
    lim = 10 ** ((max_tp - 1.2) / 20)                     # AAC 가 다시 1dB 안팎 올리므로 여유를 둠
    tmp = path.with_suffix(".tp.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(path), "-c:v", "copy",
                    "-af", f"aresample=176400,alimiter=limit={lim:.3f}:attack=1:release=60:level=false:latency=true,aresample=44100",
                    "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(tmp)], check=True)
    tmp.replace(path)
    tp2 = measure_tp(path)
    print(f"   최대치 맞춤: {tp:+.1f} → {tp2:+.1f} dBTP")
    return tp2


def _compose_music(meta: dict, duration: float, out_path: Path, mood: str, seed: int, voice=None):
    try:
        import numpy as np

        from ..media.bgm import STYLES, compose_epic, compose_style, write_wav
    except ImportError:
        print("ℹ  BGM 을 넣으려면:  pip install scipy   (일단 무음으로 만듭니다)")
        return None
    samples = np.asarray(meta.get("intensity") or [0.5], dtype=float)
    step = float(meta.get("intensityStep", 0.1))

    def intensity(s: float) -> float:
        i = min(int(s / step), len(samples) - 1)
        return float(np.clip(samples[i], 0, 1))

    kw = dict(intensity=intensity, hits=meta.get("cues", []), triumphant=bool(meta.get("triumphant", True)), seed=seed)
    from ..media.hype import HYPE_STYLES, compose_hype
    protect = []
    if mood == "mystery":    # 영어 Mystery Lab: 장면이 준 구간표(plan)대로 훅·정적·라이저·드롭
        from ..media.mystery import compose_mystery, hit_times
        audio = compose_mystery(duration, meta.get("plan"), meta.get("sfx", []), seed=seed)
        protect = hit_times(meta.get("plan"), meta.get("sfx", []))
    elif mood in ("calm", "noir", "ai", "mint", "docfilm", "mintnoir", "goldrush", "seventies", "score", "walton", "jung", "mcap", "aimid", "depr", "pension"):  # 롱폼: calm 편안한 · noir 실화 다큐 · ai 현대 AI 채널 (모두 아주 작게) — 효과음·환경음은 따로 또렷하게
        from ..media.mystery import hit_times
        import numpy as np
        if mood == "calm":
            from ..media.calm import compose_calm as compose
        elif mood == "ai":
            from ..media.aimusic import compose_ai as compose
        elif mood == "mint":                                        # 경제 롱폼 '지폐 판화 판': 피치카토·오르골·째깍
            from ..media.mintmusic import compose_mint as compose
        elif mood == "docfilm":                                     # 경제 다큐: 피아노 오스티나토·현악 패드·첼로·낮은 맥박 (2026-11-14)
            from ..media.docfilm import compose_docfilm as compose
        elif mood == "mintnoir":                                    # 지폐 판 + 어두운 실화 다큐 음악 변주 판 (2026-11-14 사용자 선택 '2번')
            from ..media.mintmusic import compose_mint_noir as compose
        elif mood == "goldrush":                                    # 경제 롱폼 2편 AI 골드러시 전용: 1848 포크 · 2026 신스 · 시대별 효과음 (2026-11-19 "재탕" 피드백)
            from ..media.goldmusic import compose_goldrush as compose
        elif mood == "seventies":                                   # 경제 롱폼 3편 대통령 대 중앙은행: 실제 악기 소리(사운드폰트) 70년대 소울·펑크·디스코 (2026-12-08)
            from ..media.vkmusic import compose_seventies as compose
        elif mood == "score":                                       # 악보를 데이터로 (에피소드 score={…}) → 사운드폰트 연주 (2026-12-19, 편마다 새 음악을 모듈 없이)
            from functools import partial

            from ..media.score import compose_score
            compose = partial(compose_score, score=meta.get("score"))
        elif mood == "walton":                                      # 경제 롱폼 4편 월튼 가문: 잡화점 홍키통크·컨트리 길·한국 매장 음악 (2026-12-14)
            from ..media.wtmusic import compose_walton as compose
        elif mood == "jung":                                        # 경제 롱폼 5편 정주영: 단소·가야금 5음계 · 건설 행진 · 조선소 쇳소리 · 사막 · 지금 (2026-12-15)
            from ..media.jymusic import compose_jung as compose
        elif mood == "mcap":                                        # 경제 롱폼 6편 시총 1위의 역사: 바로크 · 래그타임 · 스윙→오르간 · 시티팝 · 브레이크비트 · 피아노 (2026-12-16)
            from ..media.mcmusic import compose_mcap as compose
        elif mood == "aimid":                                       # 경제 롱폼 7편 AI 중산층: 로즈·808 · 피치카토·클라비넷 · 쿨 재즈 비브라폰 · 통기타 · 폴리신스 (2026-12-21)
            from ..media.ammusic import compose_aimid as compose
        elif mood == "depr":                                        # 경제 롱폼 8편 대공황 전 먼저 무너진 산업: 마림바·우드블록 · 클라리넷·밴조·튜바 · 비올라·하프 (2026-12-23)
            from ..media.dpmusic import compose_depr as compose
        elif mood == "pension":                                     # 경제 롱폼 9편 국민연금: 멜로디카·보사 기타 · 신스 아르페지오 · 풍금 · 호른과 첼로 (2026-12-29)
            from ..media.npmusic import compose_pension as compose
        else:
            from ..media.noir import compose_noir as compose
        res = compose(duration, meta.get("plan"), meta.get("sfx", []), seed=seed, music=bool(meta.get("bgm", True)),
                      **({"vary": True} if mood == "noir" and meta.get("vary") else {}))   # 누아르 '변주' 판 (구간마다 조·진행·노래가 바뀜)
        bed, fx = res[0], res[1]
        amb = res[2] if len(res) > 2 else None                       # 지폐 판: 장소 소리(녹음)는 따로 받아 따로 크기를 맞춤
        if meta.get("levels"):                                       # 비트 lvl: 음악·효과음·장소 소리의 높낮이 설계 (목소리는 그대로, 전체 크기 맞춤은 _mix_voice 가)
            from ..media.bgm import SR
            ev = level_env(meta["levels"], bed.shape[1], SR)
            bed, fx = bed * ev[None, :], fx * ev[None, : fx.shape[1]] if fx is not None else fx
            amb = amb * ev[None, : amb.shape[1]] if amb is not None else None
        if voice:
            mx = meta.get("mix") or {}                                   # 음악 크기: 말하는 동안 폰 대역에서 목소리보다 phone_db 작게 · 전체로 min_lu 작게
            audio = _mix_voice(bed, voice, protect=hit_times(meta.get("plan"), meta.get("sfx", [])),
                               phone_db=mx.get("phone_db", 13.0 if mood == "noir" else 17.0), min_lu=mx.get("min_lu", 10.0 if mood == "noir" else 14.0),
                               fx=fx, fx_lu=mx.get("fx_lu", 8.0), amb=amb, amb_lu=mx.get("amb_lu", 19.0),
                               gap_lift=mx.get("gap_lift", 0.0),
                               fx_free=[(e["t"], e["t"] + 5) for e in meta.get("sfx", []) if e.get("type") in (mx.get("fx_free") or ())])
        else:
            mix = bed * 0.35 + fx + (amb if amb is not None else 0)
            audio = (mix / (np.max(np.abs(mix)) + 1e-9) * 0.95).astype(np.float32)
        return write_wav(out_path.with_suffix(".bgm.wav"), audio)
    elif mood == "paper":    # 한국어 종이 콜라주 해설: 같은 구간표, 다큐 '호기심' 그루브 (마림바·피아노·시계)
        from ..media.docu import compose_paper
        from ..media.mystery import hit_times
        audio = compose_paper(duration, meta.get("plan"), meta.get("sfx", []), seed=seed)
        protect = hit_times(meta.get("plan"), meta.get("sfx", []))
    elif mood in HYPE_STYLES:  # 도파민 스타일 (D 웹툰 hype / B 앱 pop2 / C 게임 chip2) + 장면이 지정한 효과음
        audio = compose_hype(mood, duration, float(meta.get("intro", 1.7)), float(meta["animEnd"]),
                             sfx_list=meta.get("sfx", []), **kw)
    elif mood in STYLES:      # 시안 A·B·C 전용 음악 (다큐 피아노 / 팝 / 8비트)
        audio = compose_style(mood, duration, float(meta.get("intro", 1.5)), float(meta["animEnd"]), **kw)
    else:
        audio = compose_epic(duration, float(meta.get("intro", 1.5)), float(meta["animEnd"]), mood=mood, **kw)
    if voice:
        audio = _mix_voice(audio, voice, protect=protect)
    return write_wav(out_path.with_suffix(".bgm.wav"), audio)


def _decode(path: str, sr: int):
    """오디오 파일 → 모노 float32 (ffmpeg)."""
    import numpy as np
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-f", "f32le", "-ac", "1", "-ar", str(sr), "-"],
                         check=True, capture_output=True).stdout
    return np.frombuffer(raw, dtype="<f4").astype(float)


def _sub(x, keep: int = 3, sec: float = 3.0):
    """긴 소리의 음량(LUFS)을 잴 때 3초 덩어리 3개 중 1개만 이어 붙여 잼 (30분 넘는 롱폼 메모리 절약, 값은 거의 같음). x: (L,) 또는 (L, C)."""
    import numpy as np
    from ..media.bgm import SR
    B = int(sec * SR)
    nb = len(x) // B
    if nb < keep * 3:
        return x
    return np.concatenate([x[i * B:(i + 1) * B] for i in range(0, nb, keep)], axis=0)


MIX_STATS: dict | None = None


def headroom(vo, mus, speech, sr: int, win: float = 2.0) -> dict | None:
    """말하는 2초 구간(말이 절반 넘게)마다 목소리 RMS − 음악 RMS (dB). → {n, median, under12, worst:[가장 좁은 구간 시작 초 3개]}."""
    import numpy as np
    w = int(win * sr)
    rows = []
    for i in range(0, min(len(vo), len(mus)) - w + 1, w):
        if speech[i:i + w].mean() < 0.5:
            continue
        v = np.sqrt(np.mean(np.square(vo[i:i + w], dtype=np.float64))) + 1e-9
        m = np.sqrt(np.mean(np.square(mus[i:i + w], dtype=np.float64))) + 1e-9
        rows.append((20 * np.log10(v / m), i / sr))
    if not rows:
        return None
    d = sorted(r[0] for r in rows)
    return {"n": len(rows), "median": round(float(d[len(d) // 2]), 1), "under12": round(sum(1 for x in d if x < 12) / len(d), 3),
            "worst": [t for _, t in sorted(rows)[:3]]}


def _mix_voice(music, clips: list[dict], protect=(), phone_db: float = 10.0, min_lu: float = 6.0,
               duck_db: float = 3.0, mid_duck_db: float = 4.0, fx=None, fx_lu: float = 8.0, amb=None, amb_lu: float = 19.0,
               gap_lift: float = 0.0, fx_free=()):
    """내레이션을 얹고 음악 크기를 '측정해서' 맞춤 (BS.1770 LUFS, pyloudnorm).

    - 말하는 동안, 폰이 내는 대역(400Hz~6kHz)에서 음악이 목소리보다 phone_db 만큼 작게 (덕킹 포함).
      쇼츠는 말이 90% 넘게 이어져서 '틈'을 기준으로 맞추면 음악이 거의 안 들림 → 말하는 구간 기준 (틈에선 3dB 올라옴)
    - 다만 전체 음량(LUFS)으로는 음악이 목소리보다 min_lu 이상 작게 (이어폰에서 말을 덮지 않게)
    - 목소리 핵심 대역(2~4kHz)만 mid_duck_db 더 비켜 줌 — 폰이 내는 나머지 대역은 살림
    - 임팩트(protect) 직후 0.35초는 줄이지 않음 → 훅·공개 순간의 '쾅'은 목소리만큼 크게
    - fx(효과음·환경음, 따로 받은 것)는 전체 음량이 목소리보다 fx_lu 만큼 작게 (음악 크기와 상관없이 또렷하게)
    """
    import numpy as np
    from scipy.ndimage import maximum_filter1d, uniform_filter1d

    from ..media.bgm import SR, _bp
    n = music.shape[1]
    music = np.asarray(music, dtype=np.float32)                   # 30분 넘는 롱폼: 32비트로 (2026-11-11 엔비디아 편 메모리 부족)
    vo = np.zeros(n, dtype=np.float32)
    for c in clips:
        x = _decode(c["path"], SR)
        s0 = int(float(c["t"]) * SR)
        if s0 < 0:                                               # 0초보다 앞선 부분(무음)은 잘라 냄
            x, s0 = x[-s0:], 0
        if s0 >= n:
            continue
        m = min(len(x), n - s0)
        vo[s0:s0 + m] += x[:m] * float(c.get("gain", 1.0))
    a = uniform_filter1d(np.abs(vo), int(0.02 * SR))
    on = (a > 0.03 * (a.max() + 1e-9)).astype(np.float32); del a
    on = maximum_filter1d(on, int(0.4 * SR))                     # 말 앞뒤 0.2초 유지 (미리 줄이고 천천히 복귀)
    env = uniform_filter1d(on, int(0.15 * SR)); del on
    if protect:
        prot = np.zeros(n, dtype=np.float32)
        for h in protect:
            prot[max(0, int(h * SR)): min(n, int((h + 0.35) * SR))] = 1
        env *= 1 - uniform_filter1d(prot, int(0.03 * SR))
    mid = _bp(music, 2000, 4000).astype(np.float32)
    shaped = ((music - mid) + mid * (10 ** (-mid_duck_db * env / 20)).astype(np.float32)) * (10 ** (-duck_db * env / 20)).astype(np.float32)
    del mid
    try:
        import pyloudnorm as pyln
        meter = pyln.Meter(SR)
        loud = lambda x: meter.integrated_loudness(_sub(np.asarray(x, dtype=np.float64)) if len(x) > 600 * SR else np.asarray(x, dtype=np.float64))   # noqa: E731
    except ImportError:                                          # 없으면 대략값 (RMS dB)
        loud = lambda x: 20 * np.log10(np.sqrt(np.mean(np.asarray(x) ** 2)) + 1e-12)   # noqa: E731
    sp = env > 0.5
    L_voice = None
    if not np.any(music):                                        # 음악 없음 (bgm: False) → 효과음만
        g = 0.0
        if sp.sum() > SR:
            L_voice = loud(vo[sp])
    elif sp.sum() > SR:
        db = lambda x: 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-12)   # noqa: E731
        g_phone = 10 ** ((db(_bp(vo, 400, 6000)[sp]) - phone_db - db(_bp(shaped.mean(axis=0), 400, 6000)[sp])) / 20)
        L_voice, L_music = loud(vo[sp]), loud(shaped.T[sp])
        g_cap = 10 ** ((L_voice - min_lu - L_music) / 20) if np.isfinite(L_music) else g_phone
        g = min(g_phone, g_cap)
    else:
        g = 0.5
    if gap_lift:                                                  # 1.6초 넘게 말이 없는 곳(숨 쉬는 곳·끝)에서만 음악을 gap_lift dB 올림
        talk = maximum_filter1d((env > 0.05).astype(np.float32), int(1.6 * SR))
        talk = -maximum_filter1d(-talk, int(1.6 * SR))             # 짧은 틈은 메우고 긴 틈만 남김
        shaped = shaped * (10 ** (gap_lift * uniform_filter1d(1 - talk, int(0.5 * SR)) / 20)).astype(np.float32)
    mix = shaped * g + vo
    global MIX_STATS
    MIX_STATS = headroom(vo, shaped.mean(axis=0) * g, env > 0.5, SR)   # 4.1: 2초 구간마다 목소리 대비 음악 여유 (2026-12-11 '초반 음악이 커서 목소리가 안 들림')
    if MIX_STATS:
        print(f"   음악 여유(말하는 2초 구간 {MIX_STATS['n']}개): 가운데 {MIX_STATS['median']:.1f}dB · 12dB 미만 {MIX_STATS['under12']:.0%}"
              f" (기준 15dB 안팎, 12dB 미만 10% 이하){'' if MIX_STATS['under12'] <= 0.10 else ' ✗ — 가장 좁은 곳 ' + ', '.join(f'{int(t) // 60}:{int(t) % 60:02d}' for t in MIX_STATS['worst'])}")
    if fx is not None and np.any(fx):
        ref = fx.copy() if fx_free else fx                        # 정점의 '쾅'은 평균 크기 계산에서 뺌 (넣으면 키운 만큼 전체가 도로 작아짐)
        for a0, b0 in fx_free:
            ref[:, max(0, int(a0 * SR)): int(b0 * SR)] = 0
        L_fx = loud(ref.T)
        g_fx = 10 ** ((L_voice - fx_lu - L_fx) / 20) if (L_voice is not None and np.isfinite(L_fx)) else 0.5
        mix = mix + fx[:, :n] * g_fx
    if amb is not None and np.any(amb):                               # 장소 소리: 깔린 동안의 음량이 목소리보다 amb_lu 만큼 작게 (비트마다 준 크기 차이는 그대로)
        L_amb = loud(amb.T)
        g_amb = 10 ** ((L_voice - amb_lu - L_amb) / 20) if (L_voice is not None and np.isfinite(L_amb)) else 0.1
        mix = mix + amb[:, :n] * g_amb
    return (mix / (np.max(np.abs(mix)) + 1e-9) * 0.95).astype(np.float32)


if __name__ == "__main__":       # 나눠 그리기 일꾼: python -m shorts.motion.render --part <data.json> <a> <b> <fps> <crf> <조각.mp4>
    import json
    import sys
    if len(sys.argv) == 8 and sys.argv[1] == "--part":
        job = json.loads(Path(sys.argv[2]).read_text(encoding="utf-8"))
        ensure_fonts()
        _render_range(job["scene"], job["data"], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6]), sys.argv[7])
