"""부품 목록 (2026-12-19 4단계 부품 정리) — 종이 콜라주·지폐 판 엔진의 그리기 부품(조각 type)을 한눈에.

    python -m shorts.motion.kinds              # 요약: 부품 수·파일 수·겹치는 이름·편에서 안 쓰는 파일
    python -m shorts.motion.kinds --write      # docs/부품목록.md 다시 씀 (연출가가 고르는 메뉴: 부품마다 설명·어느 편이 썼는지)

부품 장부는 브라우저에서 실제로 등록된 것(scenes/paper_kinds.js 의 window.__kindReg — 등록한 파일까지)을 읽고,
설명은 등록한 줄 위·옆의 주석에서 뽑음. 편이 쓰는 부품은 모든 편 모듈의 vis.items·shots 를 훑어 셈.
"""

from __future__ import annotations

import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

WEB = Path(__file__).parent / "web"
ROOT = Path(__file__).resolve().parents[2]
DOC = ROOT / "docs" / "부품목록.md"
OLD_ONLY = {"gr_char": "만화 인물 (옛 편만)", "gr_people": "군중 그림 (옛 편만)"}            # 새 편 금지 (4.4 인물 금지)
_REG = re.compile(r"""(?:\bD\.(\w+)\s*=(?!=)|\bD\[['"](\w+)['"]\]\s*=(?!=)|\bRAW\(\s*['"](\w+)['"])""")


def registry() -> dict:
    """브라우저에 실제로 등록된 부품 {이름: [파일…]} + 일부러 덮어쓰기 {이름: [파일…]} + 불러오며 난 오류."""
    from playwright.sync_api import sync_playwright

    from .render import _open
    data = {"title": "kinds", "beats": [{"t0": 0, "t1": 1, "caps": [], "vis": {"kind": "items", "items": []}}], "total": 1, "end": 1,
            "images": {}, "size": [1920, 1080], "look": "mint"}
    with sync_playwright() as p:
        browser, page, httpd, _meta, errors = _open(p, "paper", data)
        try:
            r = page.evaluate("() => window.__kindReg ? window.__kindReg() : null")
        finally:
            browser.close()
            httpd.shutdown()
    assert r, "부품 장부(window.__kindReg)가 없음 — scenes/paper_kinds.js 확인"
    return {"reg": r["reg"], "over": r["over"], "errors": errors}


def notes() -> dict:
    """부품 이름 → 한 줄 설명 (등록한 줄 끝 주석, 없으면 바로 위 주석 줄)."""
    out = {}
    for f in sorted((WEB / "scenes").glob("paper*.js")) + [WEB / "kits" / "paper.js"]:
        lines = f.read_text(encoding="utf-8").splitlines()
        for i, ln in enumerate(lines):
            for m in _REG.finditer(ln):
                name = next(g for g in m.groups() if g)
                rest = ln[m.end():]
                tail = rest.split("//", 1)[1].strip() if "//" in rest else ""
                if not tail:
                    j = i - 1
                    while j >= 0 and lines[j].strip().startswith("//"):
                        txt = lines[j].strip().lstrip("/ ").strip()
                        if txt and not set(txt) <= set("=-─ "):
                            tail = txt
                            break
                        j -= 1
                tail = re.sub(r"^(?:\w+\s*[:：]\s*)", "", tail)      # 'gr_depth: …' → '…'
                if tail and name not in out:
                    out[name] = tail[:110]
    return out


def _types(node, acc: Counter, item: bool = False) -> None:
    """'items' 목록 속 조각의 type 만 셈 (조각 안 props·icons 의 type 은 그 부품이 해석하는 값이라 부품 이름이 아님)."""
    if isinstance(node, dict):
        t = node.get("type")
        if item and isinstance(t, str):
            acc[t] += 1
        for k, v in node.items():
            _types(v, acc, item=(k == "items"))
    elif isinstance(node, (list, tuple)):
        for v in node:
            _types(v, acc, item=item)


def usage() -> dict:
    """편 키 → 그 편이 쓰는 부품 Counter (vis.items·shots 안 모든 type)."""
    from .paper import episodes
    out = {}
    for key, fn in sorted(episodes().items()):
        try:
            ep = fn()
        except Exception as e:                                      # noqa: BLE001 — 자료가 없어 못 만드는 옛 편은 건너뜀 (보고에 적음)
            out[key] = e
            continue
        c = Counter()
        for b in ep.get("beats") or []:
            _types(b.get("vis"), c)
            _types(b.get("shots"), c)
        out[key] = c
    return out


SHARED_EPS = {"_kit", "_items", "_nx", "_mint_back", "_cine", "_cutkit", "__init__"}      # 모든 편이 같이 쓰는 도우미 (eps/)
_FAM = {"an": "anthropic", "bf": "buffett", "gr": "gold", "gl": "gold", "nv": "nvidia", "oa": "openai", "vk": "volcker", "kr": "kreuger", "hp": "housing",
        "am": "aimid", "dp": "depr", "jy": "jung", "wt": "walton", "mc": "mcap"}   # 아랫줄 = 2026-12-31 에 합친 갈래의 편들


def _fam() -> dict:
    """약칭 → 편 키. 옛 편은 _FAM, 제작팀 2판 편은 docs/편/<키>/00_주제.md 의 '약칭:' 줄(예: tc → topcap)."""
    out = dict(_FAM)
    for f in sorted((Path(__file__).resolve().parents[2] / "docs" / "편").glob("*/00_주제.md")):
        m = re.search(r"약칭\s*[:：]\s*([a-z][a-z0-9]{1,5})", f.read_text(encoding="utf-8"))
        if m:
            out.setdefault(m.group(1), f.parent.name)
    return out


def _family(stem: str) -> str:
    head = stem.lstrip("_").split("_")[0]
    return _fam().get(head, head)


def eps_deps() -> list[str]:
    """편 모듈이 다른 편 모듈에서 가져오는 곳 (공용 도우미 _kit·_items·_nx·_mint_back·_cine 빼고). 0 이어야 함 —
    한 편을 고치다 다른 편이 깨지지 않게 (2026-12-19: 볼커 편이 오픈AI·골드·버핏 편 도우미를 빌려 쓰던 것을 공용으로 옮김)."""
    out = []
    for f in sorted((Path(__file__).parent / "eps").glob("*.py")):
        me = _family(f.stem)
        for m in re.finditer(r"(?m)^\s*from \.(\w+) import ([^\n(]+|\([^)]*\))", f.read_text(encoding="utf-8")):
            mod = m.group(1)
            if mod in SHARED_EPS:
                continue
            other = _family(mod)
            if other != me and not (me.startswith(other) or other.startswith(me)):
                out.append(f"{f.name} ← {mod}: {m.group(2).strip()[:60]}")
    return out


def report(write: bool = False) -> dict:
    R = registry()
    reg, over = R["reg"], R["over"]
    U = usage()
    used_by = defaultdict(list)
    for key, c in U.items():
        if isinstance(c, Counter):
            for t in c:
                used_by[t].append(key)
    js = "\n".join(f.read_text(encoding="utf-8") for f in (WEB / "scenes").glob("*.js"))
    inner = {k for k in reg if re.search(rf"\bD\.{k}\(|\bD\[['\"]{k}['\"]\]\(|type:\s*['\"]{k}['\"]", js)}   # 다른 부품이 부르는 것
    py = "\n".join(f.read_text(encoding="utf-8") for f in Path(__file__).parent.rglob("*.py") if f.name != "kinds.py")
    inner |= {k for k in reg if re.search(rf"['\"]{k}['\"]", py)}     # 썸네일·편 도우미 코드가 이름으로 부르는 것 (THUMBS 는 ep 가 있어야 만들어져서)
    by_file = defaultdict(list)
    for k, fs in reg.items():
        by_file[fs[0]].append(k)
    accidental = {k: fs for k, fs in reg.items() if len(set(fs)) > 1 and not set(fs[1:]) <= set(over.get(k, []))}
    unknown = sorted(t for t in used_by if t not in reg)
    dead = sorted(f for f, ks in by_file.items() if not any(k in used_by or k in inner for k in ks))
    print(f"부품 {len(reg)}개 · 파일 {len(by_file)}개 · 일부러 덮어쓰기 {len(over)}개 · 실수 겹침 {len(accidental)}개 · 불러오기 오류 {len(R['errors'])}개")
    for k, fs in accidental.items():
        print(f"   ✗ 겹침 '{k}': {' → '.join(fs)}")
    for e in R["errors"]:
        print(f"   ✗ {e}")
    bad = {k: v for k, v in U.items() if not isinstance(v, Counter)}
    print(f"편 {len(U)}개 훑음" + (f" (못 만든 편 {len(bad)}: {', '.join(bad)})" if bad else ""))
    if unknown:
        print(f"   ✗ 편이 쓰는데 없는 부품: {', '.join(unknown)}")
    n_unused = sum(1 for k in reg if k not in used_by and k not in inner)
    deps = eps_deps()
    print(f"편끼리 의존 {len(deps)}곳" + "".join(f"\n   ✗ {d}" for d in deps))
    print(f"어느 편도 안 쓰고 다른 부품도 안 부르는 부품 {n_unused}개 · 그런 부품만 있는 파일 {len(dead)}개: {', '.join(dead) or '없음'}")
    if write:
        N = notes()
        lines = ["# 부품 목록 (종이 콜라주·지폐 판 엔진)", "",
                 "`python -m shorts.motion.kinds --write` 가 만든 파일 — 손으로 고치지 않음. 연출가는 여기서 부품을 고르고, 새 부품을 만들기 전에 비슷한 것이 있는지 먼저 찾음.",
                 f"부품 {len(reg)}개 · 파일 {len(by_file)}개. '쓴 편' = 그 부품을 vis.items 에 넣은 편(많은 순 3개), '부품 속' = 다른 부품이나 썸네일·도우미 코드가 불러 씀.",
                 "새 편 금지: " + ", ".join(f"`{k}` {v}" for k, v in OLD_ONLY.items()) + ". 일부러 덮어쓴 이름: "
                 + ", ".join(f"`{k}`({', '.join(Path(f).stem for f in v)})" for k, v in sorted(over.items())) + ".", ""]
        for f in sorted(by_file, key=lambda x: (x in dead, x)):
            ks = sorted(by_file[f])
            lines += [f"## {f}" + (" — 지금 어느 편도 안 씀" if f in dead else "") + f" ({len(ks)}개)", "", "| 부품 | 설명 | 쓴 편 |", "| --- | --- | --- |"]
            for k in ks:
                eps = sorted(used_by.get(k, []), key=lambda e: -U[e][k])
                who = ", ".join(eps[:3]) + (f" 외 {len(eps) - 3}" if len(eps) > 3 else "") if eps else ("부품 속" if k in inner else "—")
                desc = OLD_ONLY.get(k) or N.get(k, "")
                lines.append(f"| `{k}` | {desc.replace('|', '/')} | {who} |")
            lines.append("")
        DOC.parent.mkdir(parents=True, exist_ok=True)
        DOC.write_text("\n".join(lines), encoding="utf-8")
        print(f"→ {DOC.relative_to(ROOT)}")
    return {"kinds": len(reg), "files": len(by_file), "accidental": accidental, "errors": R["errors"], "unknown": unknown, "dead": dead, "deps": deps}


if __name__ == "__main__":
    r = report(write="--write" in sys.argv)
    sys.exit(1 if r["accidental"] or r["errors"] or r["unknown"] or r["deps"] else 0)
