"""기획 게이트 검사 (2026-12-19 제작팀) — 대본을 쓰기 전·쓴 뒤 단계마다 '넘어가도 되나'를 숫자로 판정.

볼커 편이 강의처럼 된 까닭(조사 순서 = 이야기 순서, 시청자 몫 3%, 가장 센 자료 2:50, 자료 없는 문장)을 기획 문서 단계에서 막음.
문서는 docs/편/<키>/ 에 팀이 씀 (형식 = docs/제작팀.md 3절). 표는 마크다운 표, 첫 줄 = 머리글.

  python -m shorts.motion.plan_check <키> [research|thesis|outline|script|shots|panel|all]     (기본 all, 없는 문서는 건너뜀)
  → 단계마다 ✓/✗ 줄, ✗ 가 있으면 끝 코드 1. 팀 에이전트는 ✗ 를 다 고친 뒤에만 다음 단계로 넘김.
"""

from __future__ import annotations

import importlib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DOCS = ROOT / "docs" / "편"
OK_RIGHTS = ("퍼블릭 도메인", "public domain", "no known restrictions", "이용 제한 없음", "미국 정부", "u.s. government", "us government",
             "cc0", "cc by 4.0", "cc by 3.0", "cc by 2.0", "cc by")
BAD_RIGHTS = ("ap ", "associated press", "getty", "reuters", "로이터", "wide world", "cc by-sa", "cc-by-sa", "게티", "연합뉴스", "유튜브")
# 길이: 볼커 편 실측 4.94음절/초(숨 포함). 시총 1위 편 첫 시험(2026-12-20)에서 목표 9분에 3,146음절(10.6분)을 써 패널이 10:20 에 나감
SYL_PER_SEC = 4.94
LEN_BAND = (0.8, 1.1)
CLAIM_MAX = 4          # 논지 낱말이 든 비트 수 상한 (시총 1위 시험: 6비트 → 패널 "같은 말 다섯 번째", 설교로 들림)
MARKS = ("훅", "질문", "다리", "정점", "숨", "회수", "반론", "심기", "답")
SHOT_KINDS = ("초근접", "근접", "중간", "전경", "삽입", "분할", "롱테이크", "매치컷", "세트", "화면가득")


# ---------------------------------------------------------------- 읽기
def tables(md: str) -> list[list[dict]]:
    """마크다운 표들 → [[{머리글: 칸}…]…] (구분 줄 |---| 은 뺌)."""
    out, cur, head = [], None, None
    for ln in md.splitlines():
        s = ln.strip()
        if s.startswith("|") and s.endswith("|"):
            cells = [c.strip() for c in s.strip("|").split("|")]
            if head is None:
                head, cur = cells, []
            elif all(re.fullmatch(r":?-{2,}:?", c) for c in cells if c):
                continue
            else:
                cur.append(dict(zip(head, cells + [""] * (len(head) - len(cells)))))
        elif head is not None:
            out.append(cur)
            head, cur = None, None
    if head is not None:
        out.append(cur)
    return [t for t in out if t]


def _table(path: Path, need: str) -> list[dict]:
    """need 머리글이 있는 첫 표."""
    if not path.exists():
        return []
    for t in tables(path.read_text(encoding="utf-8")):
        if need in t[0]:
            return t
    return []


def sec(s: str) -> float | None:
    s = (s or "").strip()
    m = re.fullmatch(r"(\d+):(\d{1,2}(?:\.\d+)?)", s)
    if m:
        return int(m.group(1)) * 60 + float(m.group(2))
    try:
        return float(s)
    except ValueError:
        return None


def _d(key: str) -> Path:
    return DOCS / key


def meta(key: str) -> dict:
    """00_주제.md 의 '약칭: xx' · '목표: 11분' 줄."""
    p = _d(key) / "00_주제.md"
    t = p.read_text(encoding="utf-8") if p.exists() else ""
    m1 = re.search(r"약칭\s*[:：]\s*([a-z][a-z0-9]{1,5})", t)
    m2 = re.search(r"목표\s*[:：]\s*(\d+(?:\.\d+)?)\s*분", t)
    n = _d(key) / "05a_논지.md"
    nt = n.read_text(encoding="utf-8") if n.exists() else ""
    m3 = re.search(r"논지\s*[:：]\s*(.+)", nt)
    m4 = re.search(r"주제 문장\s*[:：]\s*(.+)", t + "\n" + nt)
    m5 = re.search(r"논지 낱말\s*[:：]\s*(.+)", nt)
    m6 = re.search(r"까닭\s*[:：]\s*(.+)", nt)
    m7 = re.search(r"질문 주어\s*[:：]\s*(.+)", nt)
    m8 = re.search(r"질문 낱말\s*[:：]\s*(.+)", nt)
    m9 = re.search(r"가장 센 사실\s*[:：]\s*(.+)", nt)
    words = lambda mm: [w.strip() for w in re.split(r"[,·/]", mm.group(1)) if w.strip()] if mm else []
    return {"short": m1.group(1) if m1 else None, "minutes": float(m2.group(1)) if m2 else 11.0,
            "thesis": m3.group(1).strip() if m3 else "", "topic": m4.group(1).strip() if m4 else "",
            "claim_words": [w.strip() for w in re.split(r"[,·/]", m5.group(1)) if w.strip()] if m5 else [],
            "why": m6.group(1).strip() if m6 else "", "subject": words(m7), "qwords": words(m8),
            "hook_ids": re.findall(r"\b[FK]\d+[a-z]?\b", m9.group(1)) if m9 else []}


# ---------------------------------------------------------------- 단계별 검사: (이름, ok, 값·이유)
def research(key: str) -> list[tuple]:
    d, out = _d(key), []
    F = _table(d / "02_사실표.md", "번호")
    out.append(("사실표가 있음 (F번호·출처 URL·기준일)", len(F) >= 10, f"{len(F)}줄"))
    bad = [r.get("번호") for r in F if not re.search(r"https?://", r.get("출처 URL", "") + r.get("출처", "")) or not r.get("기준일")]
    out.append(("사실마다 1차 자료 URL·기준일", not bad, f"빠진 것 {bad[:6]}" if bad else "다 있음"))
    dup = sorted({r["번호"] for r in F if [x["번호"] for x in F].count(r["번호"]) > 1})
    out.append(("사실 번호 겹침 없음", not dup, str(dup[:6]) if dup else "-"))
    A = _table(d / "03_자료표.md", "번호")
    out.append(("자료표가 있음 (A번호·종류·권리·순위)", len(A) >= 12, f"{len(A)}줄"))
    badr = [r.get("번호") for r in A if any(b in (" " + r.get("권리", "").lower() + " ") for b in BAD_RIGHTS)
            or not any(o in r.get("권리", "").lower() for o in OK_RIGHTS)]
    out.append(("자료 권리: PD·이용 제한 없음·미국 정부·CC0·CC BY 만", not badr, f"문제 {badr[:6]}" if badr else "다 됨"))
    nourl = [r.get("번호") for r in A if not re.search(r"https?://", r.get("출처 URL", "") + r.get("출처", ""))]
    out.append(("자료마다 출처 URL", not nourl, f"빠진 것 {nourl[:6]}" if nourl else "다 있음"))
    mins = meta(key)["minutes"]
    film = sum(sec(r.get("길이", "")) or 0 for r in A if "영상" in r.get("종류", ""))
    out.append(("움직이는 옛 영상 분량 ≥ 영상 길이의 20%", film >= 0.2 * mins * 60, f"{film:.0f}초 / 필요 {0.2 * mins * 60:.0f}초"))
    rec = [r for r in A if "녹음" in r.get("종류", "")]
    out.append(("쓸 수 있는 실제 녹음 ≥ 1", bool(rec), f"{len(rec)}개"))
    rank = [r for r in A if (r.get("순위") or "").strip().isdigit()]
    out.append(("자료 순위(1 = 가장 셈)를 매김", len(rank) >= 5 and any(r["순위"].strip() == "1" for r in rank), f"{len(rank)}개"))
    K = _table(d / "04_한국다리.md", "번호")
    out.append(("한국 다리(지금 우리로 치면) ≥ 6개, 출처 URL", len(K) >= 6 and all(re.search(r"https?://", r.get("출처 URL", "") + r.get("출처", "")) for r in K),
                f"{len(K)}줄"))
    return out


def _outline(key: str) -> list[dict]:
    rows = _table(_d(key) / "05_개요.md", "시각")
    for r in rows:
        r["_t"], r["_d"] = sec(r.get("시각", "")), sec(r.get("길이", "")) or 0.0
        r["_m"] = {m for m in MARKS if m in r.get("표시", "")}
        r["_a"] = re.findall(r"\bA\d{1,3}[a-z]?\b", r.get("자료", ""))
        r["_me"] = "✓" in r.get("나", "") or r.get("나", "").strip().lower() in ("o", "y", "예")
    return [r for r in rows if r["_t"] is not None]


def _gaps(times: list[float], total: float, start: float = 0.0) -> float:
    pts = [start, *sorted(times), total]
    return max(b - a for a, b in zip(pts, pts[1:]))


def loops(R: list[dict], total: float) -> dict:
    """개요 표시 칸의 '고리:L1'(여는 곳)·'풀이:L1'(푸는 곳) → 열린 구간. 0초 질문(큰 고리)은 셈에 넣지 않음 — 늘 열려 있으니까."""
    op, cl = {}, {}
    for r in R:
        for tag, lid in re.findall(r"(고리|풀이)\s*[:：]\s*(L\d+)", r.get("표시", "")):
            (op if tag == "고리" else cl).setdefault(lid, r["_t"] if tag == "고리" else r["_t"] + r["_d"])
    spans = sorted((op[k], cl.get(k, total)) for k in op)
    a, b = 30.0, max(30.0, total - 30.0)
    gap, cur = 0.0, a
    for s0, s1 in spans:
        if s0 > cur:
            gap = max(gap, min(s0, b) - cur)
        cur = max(cur, s1)
    gap = max(gap, b - cur) if cur < b else gap
    return {"loops": sorted(op), "open": sorted(set(op) - set(cl)), "gap": gap,
            "long": [k for k in op if k in cl and cl[k] - op[k] > 240]}


def spine(key: str, R: list[dict]) -> list[tuple]:
    """05a_논지.md: 주제 문장 · 논지 한 문장 · 장 뼈대 표(원하는 사람·막는 것·결정·대가) — 대본법 1.1~1.3."""
    out, m = [], meta(key)
    th = m["thesis"]
    out.append(("논지 한 문장 (05a_논지.md '논지:', 60음절 안)", bool(th) and len(re.findall(r"[가-힣0-9]", th)) <= 60, th[:40] or "없음"))
    out.append(("주제 문장 (사용자 말 그대로, '주제 문장:')", bool(m["topic"]), m["topic"][:40] or "없음"))
    # 2026-12-20 시총 1위 시험: 논지가 '무엇'만 말하고 '왜'가 없어 장마다 같은 결론을 되풀이 → 패널 세 바퀴 모두 1/3 (대본법 1.9)
    why = m["why"]
    out.append(("까닭 한 문장 ('까닭:' — 논지가 왜 맞는지, 세상에서 무엇이 바뀌었나)",
                len(re.findall(r"[가-힣0-9]", why)) >= 15 and why != th, why[:40] or "없음"))
    out.append(("논지 낱말 ('논지 낱말:' — 대본에서 결론을 실어 나르는 말, 되풀이 검사용)", bool(m["claim_words"]),
                " · ".join(m["claim_words"]) or "없음"))
    B = _table(_d(key) / "05a_논지.md", "원하는 사람")
    need = ("원하는 사람", "막는 것", "결정")
    empty = [r.get("장", "?") for r in B if any(r.get(c, "").strip() in ("", "-", "?") for c in need)]
    out.append(("장 뼈대 ≥ 3장, 장마다 원하는 사람·막는 것·결정", len(B) >= 3 and not empty, f"{len(B)}장 · 빈 칸 {empty[:4]}" if empty else f"{len(B)}장"))
    names = {r.get("장", "").strip() for r in B}
    stray = sorted({r.get("장", "").strip() for r in R} - names - {"", "오픈", "끝", "콜드 오픈"})
    out.append(("개요의 장이 뼈대 표에 있음 (곁가지 장 없음)", not B or not stray, str(stray[:4]) if stray else "-"))
    return out


def outline(key: str) -> list[tuple]:
    out = []
    R = _outline(key)
    out.append(("개요 표가 있음 (시각·길이·장·비트·자료·사실·나·표시)", len(R) >= 30, f"{len(R)}비트"))
    if not R:
        return out
    total = max(r["_t"] + r["_d"] for r in R)
    mins = meta(key)["minutes"]
    out.append(("길이 = 목표 −20%~+10%", LEN_BAND[0] * mins * 60 <= total <= LEN_BAND[1] * mins * 60,
                f"{total / 60:.1f}분 / 목표 {mins:g}분"))
    A = {r["번호"]: r for r in _table(_d(key) / "03_자료표.md", "번호")}
    nomat = [r.get("시각") for r in R if not r["_a"]]
    out.append(("자료 없는 비트 0 (비트마다 A번호)", not nomat, f"{len(nomat)}곳 {nomat[:5]}" if nomat else "0"))
    unknown = sorted({a for r in R for a in r["_a"] if A and a not in A})
    out.append(("개요의 자료 번호가 자료표에 있음", not unknown, str(unknown[:6]) if unknown else "다 있음"))
    top = [a for a, r in A.items() if (r.get("순위") or "").strip() in ("1", "2", "3")]
    first = min([r["_t"] for r in R if set(r["_a"]) & set(top)] or [9e9])
    out.append(("가장 센 진짜 자료(순위 1~3)가 15초 안", first <= 15, f"{first:.0f}초" if first < 9e9 else "안 나옴"))
    me = sum(r["_d"] for r in R if r["_me"])
    out.append(("시청자 몫(한국·내 돈) 20~35% — 주제를 덮지 않게", 0.20 * total <= me <= 0.35 * total, f"{me / total:.0%}"))
    br = [r["_t"] for r in R if "다리" in r["_m"] or r["_me"]]
    g = _gaps(br, total, 30.0)
    out.append(("'지금 우리로' 다리 간격 ≤ 3분", g <= 180, f"가장 긴 공백 {g / 60:.1f}분"))
    qs = [r["_t"] for r in R if "질문" in r["_m"]]
    out.append(("0초 질문 ≤ 30초 · 질문 표시는 처음·끝 합쳐 ≤ 3 (수사 질문 대신 고리)", bool(qs) and min(qs) <= 30 and len(qs) <= 3,
                f"첫 {min(qs):.0f}초 · {len(qs)}개" if qs else "질문 없음"))
    lp = loops(R, total)
    out.append(("작은 고리(고리:L1 → 풀이:L1) ≥ 3개, 모두 풀림", len(lp["loops"]) >= 3 and not lp["open"], f"{len(lp['loops'])}개 · 안 풀림 {lp['open'][:4]}"))
    out.append(("고리 없는 구간 ≤ 2분 (30초 ~ 끝 30초 전)", lp["gap"] <= 120, f"가장 긴 {lp['gap'] / 60:.1f}분"))
    out.append(("연 고리는 4분 안에 풂", lp["long"] == [], f"{lp['long'][:4]}" if lp["long"] else "-"))
    out += spine(key, R)
    pk = [r for r in R if "정점" in r["_m"]]
    pkd = sum(r["_d"] for r in pk)
    contiguous = all(abs((a["_t"] + a["_d"]) - b["_t"]) < 1.0 for a, b in zip(pk, pk[1:]))
    out.append(("정점 1곳 ≥ 40초 (이어진 비트)", pkd >= 40 and contiguous, f"{pkd:.0f}초{'' if contiguous else ' (끊김)'}"))
    bt = [r for r in R if "숨" in r["_m"]]
    out.append(("숨 쉬는 곳 3분마다, 4~8초", bool(bt) and _gaps([r["_t"] for r in bt], total) <= 200 and all(4 <= r["_d"] <= 8 for r in bt),
                f"{len(bt)}곳 · 가장 긴 간격 {_gaps([r['_t'] for r in bt], total) / 60:.1f}분" if bt else "없음"))
    i0 = R.index(pk[0]) if pk else 0                                   # 정점 첫 비트 바로 앞 비트
    pre = R[i0 - 1] if i0 > 0 else None
    calm = bool(pre) and ("숨" in pre["_m"] or "정적" in pre.get("표시", ""))
    out.append(("정점 바로 앞 정적(표시 '숨' 또는 '정적')", calm, (pre.get("시각") + " " + pre.get("표시", "")) if pre else "정점 없음"))
    seen, dup = {}, []
    for r in R:
        for a in r["_a"]:
            if a in seen and "회수" not in r["_m"]:
                dup.append(a)
            seen.setdefault(a, r["_t"])
    out.append(("같은 자료 두 번 안 씀 (회수 비트 빼고)", not dup, f"{sorted(set(dup))[:6]}" if dup else "-"))
    film = sum(r["_d"] for r in R if any("영상" in A.get(a, {}).get("종류", "") for a in r["_a"]))
    out.append(("움직이는 옛 영상이 화면의 20%+", film >= 0.2 * total, f"{film / total:.0%}"))
    plant = sum("심기" in r["_m"] for r in R)
    pay = sum("회수" in r["_m"] for r in R)
    out.append(("심은 것은 회수 (심기 수 ≤ 회수 수)", pay >= plant, f"심기 {plant} · 회수 {pay}"))
    out.append(("끝 = 답 + 첫 장면 회수", bool(R) and any("답" in r["_m"] for r in R[-6:]) and any("회수" in r["_m"] for r in R[-6:]), "끝 6비트"))
    return out


YEAR = re.compile(r"(?<!\d)(1[5-9]\d\d|20\d\d)년")
BACK_YEARS = 5                                                          # 이보다 크게 뒤로 가면 '왔다 갔다'


def one_line(S, subject: list[str], qwords: list[str], hook_ids: list[str] | None = None) -> list[tuple]:
    """한 줄기 검사 (2026-12-20 사용자 '이야기가 중구난방' — 시총 1위 2판: 0초 질문 '왜 바뀌나' ≠ 끝 답 '돌아오나',
    중간 다리가 삼성 26년·한국 돈 따위 질문 밖으로 4번 왕복). 장 표시(chap=)가 셋 이상인 대본에만.
    ① 0초 질문(ask 첫 비트)의 '질문 낱말'이 마지막 장에서 답해짐 ② 콜드 오픈과 마지막 장 사이의 시청자 몫·다리(me=True) 비트는
    '질문 주어'를 말함 ③ 그 사이 과거 비트(me 아님)의 해는 한 방향 — 지금까지 나온 가장 늦은 해보다 5년 넘게 뒤로 가지 않음."""
    plain = [re.sub(r"[|*~_]", "", c) for c, _, _ in S]
    kws = [kw for _, _, kw in S]
    starts = [i for i, kw in enumerate(kws) if kw.get("chap")]
    if len(starts) < 3:
        return []
    out = []
    if not subject or not qwords or not hook_ids:
        out.append(("05a_논지.md 에 '질문 주어:'·'질문 낱말:'·'가장 센 사실:' (한 줄기·훅 검사용)", False,
                    "예) 질문 주어: 엔비디아 / 질문 낱말: 돌아올 · 돌아왔 / 가장 센 사실: F37"))
        return out
    t, early = 0.0, set()
    for (c, _, kw), txt in zip(S, plain):
        if t <= 15.0:
            early |= {x.strip() for x in str(kw.get("ids", "")).split(",")}
        t += float(kw.get("pre") or 0) + len(re.findall(r"[가-힣0-9]", txt)) / 6.2
    miss = [h for h in hook_ids if h not in early]
    out.append(("가장 센 사실이 첫 15초 안 (05a '가장 센 사실:' — 뉴스 전달 문장으로 열지 않음)", not miss,
                f"{' · '.join(hook_ids)} {'15초 안' if not miss else '없음: ' + ' · '.join(miss)}"))
    body0 = starts[1] if starts[0] == 0 else starts[0]
    last = starts[-1]
    ask = next((i for i, kw in enumerate(kws) if kw.get("ask")), None)
    q_ok = ask is not None and any(w in plain[ask] for w in qwords)
    a_ok = any(w in plain[i] for i in range(last, len(S)) for w in qwords)
    out.append(("0초 질문 = 끝 답 ('질문 낱말'이 0초 질문과 마지막 장에 다 있음)", q_ok and a_ok,
                f"0초 질문 {'✓' if q_ok else '없음'} · 끝 {'✓' if a_ok else '없음'} ({' · '.join(qwords)})"))
    off = [kws[i].get("k", str(i)) for i in range(body0, last) if kws[i].get("me") and not any(w in plain[i] for w in subject)]
    out.append(("중간 다리는 질문 주어 이야기 (me 비트에 '질문 주어')", not off, f"{len(off)}곳 {off[:5]}" if off else "다 있음"))
    hi, back = 0, []
    for i in range(body0, last):
        if kws[i].get("me"):
            continue
        m = YEAR.search(plain[i])
        if not m:
            continue
        y = int(m.group(1))
        if hi and y < hi - BACK_YEARS:
            back.append(f"{kws[i].get('k', i)}:{hi}→{y}")
        hi = max(hi, y)
    out.append((f"콜드 오픈 뒤 시간 한 방향 (과거 비트가 {BACK_YEARS}년 넘게 뒤로 가는 곳 0)", not back, str(back[:4]) if back else "-"))
    return out


def _script_mod(key: str):
    s = meta(key)["short"]
    if not s:
        return None
    try:
        return importlib.import_module(f"shorts.motion.eps._{s}_script")
    except ModuleNotFoundError:
        return None


def script(key: str) -> list[tuple]:
    out = []
    mod = _script_mod(key)
    out.append(("대본 모듈 eps/_<약칭>_script.py 가 있음 (00_주제.md '약칭:')", mod is not None and hasattr(mod, "S"), meta(key)["short"] or "약칭 없음"))
    if mod is None or not hasattr(mod, "S"):
        return out
    F = {r["번호"] for r in _table(_d(key) / "02_사실표.md", "번호")}
    K = {r["번호"] for r in _table(_d(key) / "04_한국다리.md", "번호")}
    A = {r["번호"] for r in _table(_d(key) / "03_자료표.md", "번호")}
    S = mod.S
    nocite, badcite, nomat, badmat = [], [], [], []
    for cap, _note, kw in S:
        k = kw.get("k", cap[:12])
        refs = [x.strip() for x in str(kw.get("ids", "")).split(",") if x.strip()]
        plain = re.sub(r"[|*~_]", "", cap)
        if re.search(r"\d", plain) and not refs:
            nocite.append(k)
        badcite += [f"{k}:{x}" for x in refs if F and re.fullmatch(r"[FK]\d+[a-z]?", x) and x not in F | K]
        mats = [x.strip() for x in str(kw.get("mat", "")).split(",") if x.strip()]
        if not mats:
            nomat.append(k)
        badmat += [f"{k}:{x}" for x in mats if A and x not in A]
    out.append(("숫자가 있는 비트는 사실 번호(ids=)", not nocite, f"{len(nocite)}곳 {nocite[:5]}" if nocite else "다 있음"))
    out.append(("ids 가 사실표·한국다리에 있음", not badcite, str(badcite[:5]) if badcite else "다 있음"))
    out.append(("비트마다 자료 번호(mat=)", not nomat, f"{len(nomat)}곳 {nomat[:5]}" if nomat else "다 있음"))
    out.append(("mat 이 자료표에 있음", not badmat, str(badmat[:5]) if badmat else "다 있음"))
    caps = [re.sub(r"[|*~_\s]", "", c) for c, _, _ in S]
    rep = sorted({c for c in caps if len(c) > 8 and caps.count(c) > 1})
    out.append(("같은 문장 반복 없음", not rep, str(rep[:3]) if rep else "-"))
    lecture = [kw.get("k") for c, _, kw in S if re.search(r"따라가 보겠습니다|알아보겠습니다|살펴보겠습니다|정리해 보겠습니다", c)]
    out.append(("강의 예고 없음('따라가 보겠습니다' 등)", not lecture, str(lecture[:4]) if lecture else "-"))
    lo = {kw["loop"] for _, _, kw in S if kw.get("loop")}
    pa = {kw["pay"] for _, _, kw in S if kw.get("pay")}
    out.append(("대본에 고리 표시 loop=/pay= ≥ 3, 모두 풀림", len(lo) >= 3 and lo <= pa, f"{len(lo)}개 · 안 풀림 {sorted(lo - pa)[:4]}"))
    syl = sum(len(re.findall(r"[가-힣0-9]", re.sub(r"[|*~_]", "", c))) for c, _, _ in S)
    est, mins = syl / SYL_PER_SEC / 60, meta(key)["minutes"]
    out.append((f"길이 어림 = 목표 −20%~+10% (음절 ÷ {SYL_PER_SEC:g}/초)", LEN_BAND[0] * mins <= est <= LEN_BAND[1] * mins,
                f"{est:.1f}분 · {syl}음절 / 목표 {mins:g}분 = 최대 {int(LEN_BAND[1] * mins * 60 * SYL_PER_SEC)}음절"))
    cw = meta(key)["claim_words"]
    if cw:                                                                # 같은 결론은 세 번까지(열기·가운데·끝) + 한 번 여유
        said = [kw.get("k", "?") for c, _, kw in S if any(w in re.sub(r"[|*~_]", "", c) for w in cw)]
        out.append((f"논지 되풀이: '{'·'.join(cw)}' 가 든 비트 ≤ {CLAIM_MAX} (대본법 1.9 — 장마다 새 까닭)", len(said) <= CLAIM_MAX,
                    f"{len(said)}비트 {said[:8]}"))
    m = meta(key)
    out += one_line(S, m["subject"], m["qwords"], m["hook_ids"])
    from . import scriptcraft
    out += [(f"말맛: {n}", ok, v) for n, ok, v in scriptcraft.check(S, others=ending_others(meta(key)["short"]))]
    return out


def ending_others(short: str | None) -> dict:
    """지난 편들의 끝 질문 {약칭: 문장} — 끝 질문 꼴을 편마다 바꾸게(사용자 2026-12-16 '마지막 멘트 다 똑같아')."""
    from . import scriptcraft
    out = {}
    for f in sorted((ROOT / "shorts" / "motion" / "eps").glob("_*_script.py")):
        s = f.stem[1:-len("_script")]
        if s == short or "shorts" in s:
            continue
        try:
            out[s] = scriptcraft.measure(scriptcraft.load(s))["last_ask"]
        except Exception:  # noqa: BLE001 — 옛 편이 데이터 파일을 못 찾아도 비교에서만 빠짐
            continue
    return out


def panel(key: str) -> list[tuple]:
    """07_패널.md — 시청자 패널 셋이 대본을 처음부터 읽은 결과 (대본법 4절 7). 판정원이 '논지 일치'를 채움."""
    out = []
    P = _table(_d(key) / "07_패널.md", "시청자")
    out.append(("패널 ≥ 3명", len(P) >= 3, f"{len(P)}명"))
    if not P:
        return out
    yes = lambda r, c: r.get(c, "").strip().startswith(("✓", "예", "o", "O", "y"))  # noqa: E731
    stay = sum(yes(r, "끝까지") for r in P)
    out.append(("끝까지 본 패널 ≥ 2/3", stay * 3 >= 2 * len(P), f"{stay}/{len(P)}"))
    same = sum(yes(r, "논지 일치") for r in P)
    out.append(("한 줄 요지가 논지와 같음 ≥ 2/3 ('뭘 말하려는지 모르겠다' 방지)", same * 3 >= 2 * len(P), f"{same}/{len(P)}"))
    early = [r.get("시청자") for r in P if (sec(r.get("나간 시각", "")) or 9e9) < 60]
    out.append(("1분 안에 나간 패널 0", not early, str(early) if early else "-"))
    return out


def shots(key: str) -> list[tuple]:
    out = []
    T = _table(_d(key) / "06_샷표.md", "샷")
    out.append(("샷 설계표가 있음 (비트·시각·샷·카메라·전환·그림·소리·장소 소리·음량)", len(T) >= 30, f"{len(T)}줄"))
    if not T:
        return out
    kinds = [next((s for s in SHOT_KINDS if s in r.get("샷", "").replace(" ", "")), "?") for r in T]
    same = [T[i].get("비트") for i in range(1, len(T)) if kinds[i] == kinds[i - 1] and kinds[i] != "?"]
    out.append(("같은 샷 종류 연속 ≤ 10%", len(same) <= 0.1 * len(T), f"{len(same)}곳"))
    out.append(("샷 종류 ≥ 6가지", len(set(kinds) - {"?"}) >= 6, ", ".join(sorted(set(kinds) - {"?"}))))
    lt = [r for r in T if "롱테이크" in r.get("샷", "")]
    out.append(("롱테이크(20~30초 컷 없이) ≥ 1", bool(lt), f"{len(lt)}"))
    rush = [r for r in T if re.search(r"몰아치기|한 문장 안", r.get("샷", "") + r.get("메모", ""))]
    hold = [r for r in T if re.search(r"붙들기", r.get("샷", "") + r.get("메모", ""))]
    out.append(("몰아치기 + 붙들기 ≥ 3곳", len(rush) + len(hold) >= 3, f"몰아치기 {len(rush)} · 붙들기 {len(hold)}"))
    amb = [r for r in T if r.get("장소 소리", "").strip() not in ("", "-", "없음")]
    out.append(("장소 소리 ≥ 50%", len(amb) >= 0.5 * len(T), f"{len(amb) / len(T):.0%}"))
    tr = [re.sub(r"\s", "", r.get("전환", "")) for r in T]
    top = max(set(tr), key=tr.count) if tr else ""
    out.append(("같은 전환 ≤ 40% (뜻으로: 시간=녹아들기·충격=컷·같은 자리=매치컷)", tr.count(top) <= 0.4 * len(tr), f"'{top}' {tr.count(top) / len(tr):.0%}"))
    cams = [re.sub(r"\s", "", r.get("카메라", "")) for r in T]
    out.append(("카메라 움직임 ≥ 4가지", len(set(cams) - {"", "-"}) >= 4, ", ".join(sorted(set(cams) - {"", "-"}))[:80]))
    lv = [sec(r.get("음량", "")) for r in T if sec(r.get("음량", "")) is not None]
    out.append(("음량 흐름 설계: 가장 조용한 곳과 큰 곳 차이 ≥ 8dB", bool(lv) and max(lv) - min(lv) >= 8, f"{(max(lv) - min(lv)):.0f}dB" if lv else "음량 칸 없음"))
    people = [r.get("비트") for r in T if re.search(r"캐릭터|만화 인물|gr_char|gr_people|마스코트", r.get("그림", ""))]
    out.append(("만화 인물·군중 그림·마스코트 없음 (사람은 진짜 자료로만)", not people, str(people[:4]) if people else "-"))
    return out


def thesis(key: str) -> list[tuple]:
    """05a_논지.md 만 (대본팀 1단계 — 개요 전에)."""
    return spine(key, [])


STAGES = {"research": research, "thesis": thesis, "outline": outline, "script": script, "shots": shots, "panel": panel}


def run(key: str, stages=("research", "outline", "script", "shots", "panel"), quiet: bool = False) -> dict:   # thesis 는 outline 안에 들어 있음
    res = {}
    for st in stages:
        rows = STAGES[st](key)
        res[st] = rows
        if not quiet:
            print(f"── {st}")
            for name, ok, val in rows:
                print(f"  {'✓' if ok else '✗'} {name} — {val}")
    res["fails"] = [f"{st}: {n} — {v}" for st in stages for n, ok, v in res[st] if not ok]
    return res


def main(argv: list[str]) -> int:
    if not argv:
        print(__doc__)
        return 1
    key, st = argv[0], (argv[1] if len(argv) > 1 else "all")
    if not _d(key).exists():
        print(f"❌ 기획 폴더가 없음: docs/편/{key} (00_주제.md 부터)")
        return 1
    stages = tuple(k for k in STAGES if k != "thesis") if st == "all" else (st,)
    assert all(s in STAGES for s in stages), f"단계는 {', '.join(STAGES)} 또는 all"
    r = run(key, stages)
    n = len(r["fails"])
    print("\n✅ 통과" if not n else f"\n✗ {n}건 — 고친 뒤 다시")
    return 1 if r["fails"] else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
