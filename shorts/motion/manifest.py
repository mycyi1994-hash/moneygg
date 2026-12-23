"""편마다 자료 목록 · 백업 · 다시 받기 (2026-12-19 6단계 재현성).

web/assets(그림·옛 영상 프레임)와 output(목소리 캐시)은 git 에 안 올라감 → 새 기계(사용자 PC·새 컨테이너)에서 같은 명령이 같은 영상을 내려면
'무엇이 필요하고 어디서 오는지'가 저장소 안에 있어야 함. 2026-12-19 발견: 볼커 편 그림 79장은 받을 주소가 등록돼 있지 않아(밀착 인화지에서 잘라 낸 것)
그림 없는 기계에서 만들면 조용히 4:3 으로 어림해 다른 영상이 나왔음.

  python -m shorts.motion.manifest <편…>             상태: 필요한 자료 · 있음/없음 · 출처(주소·백업 브랜치·없음) · 목록과 지문이 다른 파일
  python -m shorts.motion.manifest <편> --write      docs/자료목록/<편>.json 에 목록(경로·지문 sha1·크기·출처) 기록 → 커밋
  python -m shorts.motion.manifest <편> --backup     주소로 다시 받을 수 없는 그림(손으로 자른 것·문서 쪽 그림)을 브랜치 asset-cache-<편> 에 올림
                                                     (--all 이면 주소가 있는 그림까지 — 위키미디어 429 대비)
  python -m shorts.motion.manifest <편> --fetch      백업 브랜치(asset-cache-·voice-cache-<편>)에서 되살리고 → 주소로 받고 → 옛 영상 프레임·지도·폰트 → 남은 빈칸 보고
paper.make 는 그림이 모자라면 restore → 받기를 스스로 하고, 그래도 없으면 목소리·렌더 전에 멈춤.
"""

from __future__ import annotations

import hashlib
import json
import os
import subprocess
import sys
import tempfile
import time
from pathlib import Path

from .assets import ASSET_DIR, FILMS, FOOTAGE, IMAGES, WEB_DIR

ROOT = Path(__file__).resolve().parents[2]
DOCS = ROOT / "docs" / "자료목록"
REL = WEB_DIR.relative_to(ROOT)                                    # shorts/motion/web


def _ep(key: str) -> dict:
    from .paper import episodes
    return episodes()[key]()


def film_fps(ep: dict) -> tuple[int, int]:
    """옛 영상 프레임 (초당 장수, 가로) — paper.make 와 같은 규칙 (새 편 30장·1280)."""
    from .paper import _suho
    new = not ep.get("tts_legacy", (ep.get("voice") or "") not in ("", None) and ep.get("voice") != _suho())
    return ep.get("film_fps", 30 if new else 15), 1280 if new else 640


def _sha(p: Path) -> str:
    return hashlib.sha1(p.read_bytes()).hexdigest()[:16]


def _src(name: str, ep: dict):
    """그림 이름 → 출처. 공용 표(IMAGES, 다시 받으면 같은 그림) → 편의 원래 주소 표(ep['sources'], 다시 받으면 다를 수 있음) → None(손으로 넣음)."""
    if name in IMAGES:
        return {"url": IMAGES[name]}
    if name in (ep.get("sources") or {}):
        return {"orig": ep["sources"][name]}
    return None


def needs(ep: dict) -> dict:
    """편이 쓰는 자료 → {'images': {이름: 출처}, 'footage': {구간: {...}}, 'geo': 경로|None}. 자동 입체 앞 겹(_mask)은 depth.ensure 가 다시 만듦."""
    imgs = {Path(p).name: _src(Path(p).name, ep) for p in (ep.get("images") or {}).values()}
    fps, w = film_fps(ep)
    foot = {}
    for n in ep.get("footage") or []:
        film, start, dur, *wd = FOOTAGE[n]
        foot[n] = {"film": film, "url": FILMS.get(film), "start": start, "dur": dur, "fps": fps,
                   "dir": f"assets/film/{n if fps == 15 else f'{n}@{fps}'}"}
    return {"images": imgs, "footage": foot, "geo": ep.get("geo")}


def status(key: str, ep: dict | None = None) -> dict:
    ep = ep or _ep(key)
    nd = needs(ep)
    rec = {}
    lst = DOCS / f"{key}.json"
    old = json.loads(lst.read_text(encoding="utf-8")).get("images", {}) if lst.exists() else {}
    for name, src in nd["images"].items():
        p = ASSET_DIR / "img" / name
        r = {"have": p.exists(), "src": src}
        if p.exists():
            r.update(sha=_sha(p), bytes=p.stat().st_size)
            if name in old and old[name].get("sha") and old[name]["sha"] != r["sha"]:
                r["diff"] = old[name]["sha"]
        rec[name] = r
    foot = {n: {**f, "n": len(list((WEB_DIR / f["dir"]).glob("*.jpg"))) if (WEB_DIR / f["dir"]).exists() else 0}
            for n, f in nd["footage"].items()}
    return {"images": rec, "footage": foot, "geo": nd["geo"], "listed": lst.exists()}


def report(key: str, st: dict | None = None) -> list[str]:
    """빈칸 목록 (사람이 읽는 문장). 빈 목록 = 다 있음."""
    st = st or status(key)
    out = []
    gone = [n for n, r in st["images"].items() if not r["have"]]
    nosrc = [n for n in gone if not st["images"][n]["src"]]
    if gone:
        out.append(f"그림 {len(gone)}장 없음 (그중 받을 주소가 없는 것 {len(nosrc)}장: {', '.join(nosrc[:6])}{' …' if len(nosrc) > 6 else ''})")
    diff = [n for n, r in st["images"].items() if r.get("diff")]
    if diff:
        out.append(f"목록과 지문이 다른 그림 {len(diff)}장 (다시 받은 그림이 원래와 다를 수 있음): {', '.join(diff[:6])}")
    film = [n for n, f in st["footage"].items() if not f["n"]]
    if film:
        out.append(f"옛 영상 구간 {len(film)}개 프레임 없음 (주소에서 다시 뽑음): {', '.join(film[:6])}")
    return out


def write(key: str) -> Path:
    st = status(key)
    missing = [n for n, r in st["images"].items() if not r["have"]]
    assert not missing, f"그림이 없는 채로 목록을 쓰면 지문이 비게 됨 → 먼저 --fetch: {missing[:5]}"
    DOCS.mkdir(parents=True, exist_ok=True)
    doc = {"key": key, "made": time.strftime("%Y-%m-%d"),
           "note": "web/assets 는 git 에 없음 → python -m shorts.motion.manifest <편> --fetch 로 되살림. src.url = 다시 받으면 같은 그림, "
                   "src.orig = 원래 주소(잘라 낸 그림이라 다시 받으면 다름 → 백업 브랜치), src 없음 = 손으로 만든 것(백업 브랜치에만 있음)",
           "images": {n: {"sha": r["sha"], "bytes": r["bytes"], **({"src": r["src"]} if r["src"] else {})} for n, r in sorted(st["images"].items())},
           "footage": {n: {k: f[k] for k in ("film", "url", "start", "dur", "fps", "n")} for n, f in sorted(st["footage"].items())},
           "geo": st["geo"]}
    p = DOCS / f"{key}.json"
    p.write_text(json.dumps(doc, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return p


# ---------------------------------------------------------------- 백업 브랜치 (작업 폴더·지금 브랜치는 건드리지 않음: git 배관 명령만)
def _git(*a, env=None, check=True, inp=None) -> str:
    r = subprocess.run(["git", *a], cwd=str(ROOT), capture_output=True, text=True, env=env, input=inp)
    if check and r.returncode:
        raise RuntimeError(f"git {' '.join(a[:3])} 실패: {r.stderr.strip()[:300]}")
    return r.stdout.strip()


def _fetch_branch(br: str) -> str | None:
    """원격 브랜치를 가져와 커밋 id (없으면 None)."""
    for i in range(3):
        r = subprocess.run(["git", "fetch", "-q", "origin", br], cwd=str(ROOT), capture_output=True, text=True)
        if r.returncode == 0:
            return _git("rev-parse", "FETCH_HEAD")
        if "couldn't find remote ref" in r.stderr or "not found" in r.stderr.lower():
            return None
        time.sleep(2 * (i + 1))
    return None


def cut_films(ep: dict) -> list[Path]:
    """손으로 잘라 만든 영화 조각(주소로 받으면 전체가 와서 구간 초가 안 맞는 것) — 에피소드 assets['cut_films'] 에 이름을 적음."""
    return [ASSET_DIR / "film" / f"_{f}.mp4" for f in (ep.get("assets") or {}).get("cut_films") or []]


def backup(key: str, every: bool = False, push: bool = True) -> int:
    """주소로 다시 받을 수 없는 그림(every=True 면 전부)을 asset-cache-<편> 브랜치에 더해 올림. 반환: 새로 올린 파일 수."""
    st = status(key)
    files = [ASSET_DIR / "img" / n for n, r in st["images"].items() if r["have"] and (every or not (r["src"] or {}).get("url"))]
    films = [p for p in cut_films(_ep(key)) if p.exists()]
    files += films
    if not files:
        print("   올릴 그림 없음 (모두 주소로 다시 받을 수 있음)")
        return 0
    br = f"asset-cache-{key}"
    parent = _fetch_branch(br)
    with tempfile.TemporaryDirectory() as td:
        env = {**os.environ, "GIT_INDEX_FILE": str(Path(td) / "index")}
        if parent:
            _git("read-tree", parent, env=env)
        have = set(_git("ls-files", env=env).splitlines()) if parent else set()
        new = 0
        for f in files:
            rel = str(f.relative_to(ROOT))
            blob = _git("hash-object", "-w", str(f))
            _git("update-index", "--add", "--cacheinfo", f"100644,{blob},{rel}", env=env)
            new += rel not in have
        tree = _git("write-tree", env=env)
    if parent and _git("rev-parse", f"{parent}^{{tree}}") == tree:
        print(f"   {br}: 바뀐 것 없음")
        return 0
    msg = f"{key} 자료 백업: 그림 {len(files) - len(films)}장{f' + 자른 영화 {len(films)}개' if films else ''} (주소로 다시 받을 수 없는 것{' + 주소 있는 것' if every else ''})"
    commit = _git("commit-tree", tree, *(["-p", parent] if parent else []), "-m", msg)
    _git("update-ref", f"refs/heads/{br}", commit)
    if push:
        for i in range(4):
            r = subprocess.run(["git", "-c", "push.negotiate=true", "push", "-q", "origin", f"{br}:{br}"], cwd=str(ROOT), capture_output=True, text=True)
            if r.returncode == 0:
                break
            time.sleep(2 ** (i + 1))
        else:
            raise RuntimeError(f"{br} 올리기 실패: {r.stderr.strip()[:300]}")
    print(f"   {br}: 그림 {len(files)}장 (새로 {new}장) {'올림' if push else '로컬에만'}")
    return new


def restore(key: str, quiet: bool = False) -> int:
    """asset-cache-<편> · voice-cache-<편> 브랜치에서 그림·목소리 캐시를 되살림 (있는 파일은 그대로). 반환: 되살린 파일 수."""
    n = 0
    for br in (f"asset-cache-{key}", f"voice-cache-{key}"):
        c = _fetch_branch(br)
        if not c:
            continue
        paths = [p for p in _git("ls-tree", "-r", "--name-only", c).splitlines()
                 if p.startswith(str(REL / "assets")) or p.startswith(f"output/paper/voice/{key}/")]
        todo = [p for p in paths if not (ROOT / p).exists()]
        if not todo:
            continue
        arc = subprocess.run(["git", "archive", c, *todo], cwd=str(ROOT), capture_output=True, check=True).stdout
        subprocess.run(["tar", "-x", "--skip-old-files", "-C", str(ROOT)], input=arc, check=True)
        n += len(todo)
        if not quiet:
            print(f"   {br}: {len(todo)}개 되살림")
    return n


def fetch(key: str, ep: dict | None = None, strict: bool = True) -> list[str]:
    """되살리기 → 주소로 받기(공용 표, 그다음 편의 원래 주소 표) → 옛 영상 프레임 → 지도. 반환: 남은 빈칸 문장 (빈 목록 = 다 됨)."""
    from .assets import ensure_footage, ensure_geo, ensure_images
    ep = ep or _ep(key)
    st = status(key, ep)
    if any(not r["have"] for r in st["images"].values()) or any(not p.exists() for p in cut_films(ep)):
        restore(key, quiet=not strict)
    st = status(key, ep)
    gone = [n for n, r in st["images"].items() if not r["have"] and r["src"]]
    if gone:
        orig = {n: st["images"][n]["src"]["orig"] for n in gone if "orig" in st["images"][n]["src"]}
        IMAGES.update(orig)                                          # 원래 주소로라도 (잘라 낸 그림이면 다를 수 있음 → report 가 지문으로 알림)
        failed = []
        try:
            for n in gone:                                          # 한 장이 막혀도(위키미디어 429) 나머지는 받음
                try:
                    ensure_images([n], strict=strict)
                except Exception as e:                              # noqa: BLE001
                    failed.append(f"{n} ({str(e)[:60]})")
        finally:
            for n in orig:
                IMAGES.pop(n, None)
        if failed:
            print(f"   ⚠ 못 받은 그림 {len(failed)}장: {'; '.join(failed[:4])}")
    if ep.get("footage"):
        fps, w = film_fps(ep)
        ensure_footage(ep["footage"], fps=fps, width=w)
    if ep.get("geo"):
        ensure_geo(Path(ep["geo"]).stem)
    return report(key, status(key, ep))


def main(argv: list[str]) -> int:
    from .paper import episodes
    flags = {a for a in argv if a.startswith("--")}
    keys = [a for a in argv if not a.startswith("--")]
    E = episodes()
    bad = [k for k in keys if k not in E]
    if not keys or bad:
        print(__doc__ if not keys else f"❌ 없는 에피소드: {', '.join(bad)}")
        return 1
    rc = 0
    for k in keys:
        print(f"📦 {k}")
        if "--fetch" in flags:
            fetch(k)
        if "--backup" in flags:
            backup(k, every="--all" in flags)
        if "--write" in flags:
            print(f"   목록: {write(k).relative_to(ROOT)}")
        st = status(k)
        im = st["images"]
        print(f"   그림 {len(im)}장: 있음 {sum(r['have'] for r in im.values())} · 주소 {sum(bool((r['src'] or {}).get('url')) for r in im.values())}"
              f" · 원래 주소만 {sum('orig' in (r['src'] or {}) for r in im.values())} · 출처 없음 {sum(not r['src'] for r in im.values())}"
              f" · 옛 영상 구간 {len(st['footage'])}개 · 목록 파일 {'있음' if st['listed'] else '없음'}")
        for line in report(k, st):
            print(f"   ✗ {line}")
            rc = 1
    return rc


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
