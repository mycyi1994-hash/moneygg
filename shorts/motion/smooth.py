"""렌더한 영상의 '렉 걸리는 듯한 끊김' 검사 (2026-11-11 사용자 지시).

python -m shorts.motion.smooth <mp4> [--json out.json]

프레임마다 앞 프레임과의 차이(192×108 회색)를 재서 세 가지를 찾음:
  - 반쪽 움직임(judder): 움직이는 구간인데 프레임 하나 걸러 하나만 바뀜 → 초당 15장 실사·느린 그림이 뚝뚝 끊겨 보임
  - 튐(pop): 큰 변화가 2~4프레임 안에 몰림 → 0.1초짜리 전환·번쩍임 (한 프레임 컷은 의도한 컷으로 봄)
  - 깜빡임(flicker): 1초 안에 큰 변화가 4번 넘게 → 사진 넘김 타임랩스·번쩍이는 효과
오픈AI 편(25:43)에서 반쪽 움직임 55초·튐 3곳·깜빡임 1곳을 찾았음.
"""

from __future__ import annotations

import json
import subprocess
import sys

import numpy as np

W, H = 192, 108


def diffs(path: str) -> np.ndarray:
    p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-i", str(path), "-vf", f"scale={W}:{H},format=gray", "-f", "rawvideo", "-"],
                         stdout=subprocess.PIPE)
    prev, d = None, []
    while True:
        b = p.stdout.read(W * H)
        if len(b) < W * H:
            break
        f = np.frombuffer(b, np.uint8).astype(np.int16)
        d.append(0.0 if prev is None else float(np.abs(f - prev).mean()))
        prev = f
    return np.array(d, np.float32)


def scan(d: np.ndarray, fps: int = 30) -> dict:
    n = len(d)
    judder = []
    for s in range(0, n - fps, fps):
        w = d[s:s + fps].astype(float)
        m = int(w.argmax())                                          # 컷 한 번(프레임 하나만 크게 바뀜)은 반쪽 움직임이 아님 → 가장 큰 한 칸은 빼고 봄
        md = float(np.median(w)); big = 4 * max(0.05, md)
        if w[m] > big:                                               # 그 앞뒤로 이어진 큰 변화(빠른 떠오름·전환의 시작이 창 끝에 걸림)도 함께 뺌 — 2026-11-12 앤트로픽 15:43 거짓 경보
            a = m
            while a - 1 >= 0 and w[a - 1] > big:
                a -= 1
            b = m
            while b + 1 < len(w) and w[b + 1] > big:
                b += 1
            w[a:b + 1] = md
        if w.mean() < 0.3:
            continue
        ev, od = w[0::2].mean(), w[1::2].mean()
        if max(ev, od) > 2.0 * min(ev, od) + 0.2:
            judder.append(s / fps)
    pops = []
    i = 2
    while i < n - 6:
        if d[i] > 6:
            j = i
            while j < n and d[j] > 3:
                j += 1
            run = j - i
            quiet = d[max(0, i - 3):i].max() < 2.0 and d[j:j + 3].max() < 2.0
            if 2 <= run <= 4 and quiet:
                pops.append(round(i / fps, 2))
            i = j + 1
        else:
            i += 1
    spike = np.zeros(n, bool)                                      # 앞뒤보다 툭 튀는 프레임 (겹쳐 바뀌는 디졸브는 앞뒤가 비슷해서 안 걸림)
    spike[1:-1] = (d[1:-1] > 3.0) & (d[1:-1] > 2.5 * np.maximum(d[:-2], d[2:]))
    flick = []
    for s in range(0, n - fps, fps // 2):
        if spike[s:s + fps].sum() >= 4:
            flick.append(s / fps)
    def ranges(ts, gap=1.5):
        out = []
        for t in ts:
            if out and t - out[-1][1] <= gap:
                out[-1][1] = t
            else:
                out.append([t, t])
        return [[round(a, 1), round(b + 1, 1)] for a, b in out]
    return {"frames": n, "judder_s": len(judder), "judder": ranges(judder), "pops": pops, "flicker": ranges(flick)}


def _ncc(a, b) -> float:
    a = a.astype(np.float32) - a.mean(); b = b.astype(np.float32) - b.mean()
    d = float(np.sqrt((a * a).sum() * (b * b).sum()))
    return float((a * b).sum() / d) if d > 1e-6 else 0.0


def _back(a, m, c) -> bool:
    """가운데 프레임에서 바뀐 자리(M)만 보고: 그 자리가 넓게 바뀌었고, 끝 프레임이 그 자리에서 첫 프레임과 같은 모양인지."""
    M = np.abs(m - a) > 20
    if M.mean() < 0.004:
        return False
    return _ncc(a[M], c[M]) > 0.7 and _ncc(a[M], m[M]) < 0.6


def gaps(path: str, fps: int = 30) -> list[float]:
    """사라짐(A → 빈 화면 → A): 같은 그림이 4~20프레임 사라졌다가 그대로 다시 뜨는 곳 (2026-11-11 화면 평가자 지적 —
    같은 그림판을 이어 쓰는 비트에서 앞 비트 그림이 끝 0.3초 전에 먼저 사라지고 다음 비트가 같은 그림을 다시 띄움)."""
    p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-i", str(path), "-vf", f"scale={W}:{H},format=gray", "-f", "rawvideo", "-"],
                         stdout=subprocess.PIPE)
    buf, out, i, skip = [], [], 0, -1
    while True:
        b = p.stdout.read(W * H)
        if len(b) < W * H:
            break
        c = np.frombuffer(b, np.uint8).astype(np.int16)
        buf.append(c)
        if len(buf) > 24:
            buf.pop(0)
        if i > skip and len(buf) >= 8:
            for L in range(4, min(21, len(buf) - 2)):
                a0 = buf[-L - 2]
                dc = np.abs(c - a0).mean()
                mids = buf[-L - 1:-1]
                dms = [np.abs(m - a0).mean() for m in mids]
                dm = float(np.mean(dms))
                if dm > 3.0 and dc < 0.4 * dm and min(dms[len(dms) // 4: 3 * len(dms) // 4 + 1]) > 0.6 * dm \
                        and _back(a0, mids[len(mids) // 2], c):   # 사라진 자리에 같은 모양이 돌아옴 (어두운 판의 장 전환·흐르는 무늬는 빼고)
                    out.append(round((i - L) / fps, 2))
                    skip = i + 30
                    break
        i += 1
    return out


def jumps(path: str, fps: int = 30) -> list[float]:
    """한 프레임 튐: 자막 띠(아래 22%)를 뺀 화면에서, 앞뒤 두 프레임 변화보다 4배 넘게 크고 화면 평균 2.5 이상 바뀐 단 한 프레임
    (2026-11-12 오픈AI 화면 평가: 그림판이 다른 즉시 전환·판 설정 바뀜·조각 이름 충돌로 그림이 한 프레임에 사라지거나 옮겨 감).
    의도한 컷(실사 컷 등)도 잡히니 시각을 보고 판단."""
    import subprocess
    wh = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", path],
                        capture_output=True, text=True).stdout.strip().split(",")
    tall = len(wh) == 2 and int(wh[1]) > int(wh[0])
    W, H = (180, 320) if tall else (320, 180)
    y0, y1 = (int(H * 0.28), int(H * 0.70)) if tall else (0, int(H * 0.78))   # 쇼츠: 그림 칸만 (위 제목·아래 자막 뺌)
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", path, "-vf", f"scale={W}:{H},format=gray", "-f", "rawvideo", "-"],
                         stdout=subprocess.PIPE)
    prev, d = None, []
    while True:
        buf = p.stdout.read(W * H)
        if len(buf) < W * H:
            break
        f = np.frombuffer(buf, np.uint8).reshape(H, W)[y0:y1].astype(np.int16)
        if prev is not None:
            d.append(float(np.abs(f - prev).mean()))
        prev = f
    d = np.array(d)
    out = []
    for k in range(2, len(d) - 2):
        nb = max(d[k - 2], d[k - 1], d[k + 1], d[k + 2])
        if d[k] >= 2.5 and d[k] > 4 * max(nb, 0.15):
            out.append(round((k + 1) / fps, 2))
    return out


def mmss(t: float) -> str:
    return f"{int(t // 60)}:{t % 60:04.1f}"


def main(argv: list[str]) -> int:
    path = argv[0]
    r = scan(diffs(path))
    print(f"끊김 검사 {path}: 반쪽 움직임 {r['judder_s']}초 · 튐 {len(r['pops'])}곳 · 깜빡임 {len(r['flicker'])}구간")
    for a, b in r["judder"]:
        print(f"   반쪽 움직임 {mmss(a)}~{mmss(b)}")
    for t in r["pops"]:
        print(f"   튐 {mmss(t)}")
    for a, b in r["flicker"]:
        print(f"   깜빡임 {mmss(a)}~{mmss(b)}")
    if "--gaps" in argv:
        g = gaps(path)
        r["gaps"] = g
        print(f"   사라짐(같은 그림이 잠깐 사라졌다 다시 뜸) {len(g)}곳" + (": " + ", ".join(mmss(t) for t in g) if g else ""))
    if "--jumps" in argv:
        j = jumps(path)
        r["jumps"] = j
        print(f"   한 프레임 튐(자막 띠 뺌) {len(j)}곳" + (": " + ", ".join(mmss(t) for t in j[:40]) if j else ""))
    if "--json" in argv:
        json.dump(r, open(argv[argv.index("--json") + 1], "w"), ensure_ascii=False)
    return 0 if not (r["judder_s"] or r["pops"] or r["flicker"] or r.get("gaps")) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
