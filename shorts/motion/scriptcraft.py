"""대본 말맛·구조 검사 (2026-12-19 대본팀 재편) — '사람들이 좋아할 대본'을 막는 것들을 숫자로.

사용자 지적(2026-12-14~16, 월튼·정주영·시총 편)을 그대로 잼:
- "AI 슬롭" → 문장 끝 '~죠' 연발 · '~가 아니라 ~였습니다' 뒤집기 · 셋 나열·목록 쏟기 · 수사 질문 · 명언 끝맺음 · 판에 박힌 말.
- "뭘 말하려는지 모르겠다" → 사건을 날짜 순서로 늘어놓음(비트가 날짜로 시작·연대기 비율) · '그리고 다음은'으로만 이어짐(인과 없음).
- "마지막 멘트 다 똑같아" → 끝 질문의 꼴이 지난 편과 같음.
좋은 대본의 조건(인과로 잇기·말하듯 짧은 문장·숫자는 한 번에 하나)도 같이 잼. 기준·예문 = docs/대본법.md.

  python -m shorts.motion.scriptcraft <대본.py 또는 약칭…>      예: vk  mc  path/to/_xx_script.py
"""

from __future__ import annotations

import importlib
import importlib.util
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
EPS = ROOT / "shorts" / "motion" / "eps"

# ---------------------------------------------------------------- 말 목록
CLICHE = ("끝까지 보시면",       # 2026-12-20 시총 3판 패널 셋 다 "유튜버들이 늘 하는 말"
          "남 얘기가 아닙니다", "남의 이야기가 아닙니다", "남 일이 아닙니다", "이상하지 않나요", "생각해 보면", "놀랍게도", "흥미롭게도",
          "아이러니하게도", "그 답은 바로", "비밀은 바로", "핵심은 바로", "한 가지 분명한 것", "이야기는 여기서 끝나지 않습니다",
          "진짜 이야기는", "가장 비싸게 배웠", "역사는 반복", "운명을 바꾼", "모든 것이 바뀌었", "모든 것을 바꾼", "판도를 바꾼",
          "게임 체인저", "그렇다면 과연", "과연 그럴까요", "상상해 보세요", "상상해 보십시오", "여러분은 어떻게 생각", "정답은",
          "말 그대로", "그야말로", "다름 아닌")
ADD = ("그리고", "다음은", "그다음은", "그다음", "또 ", "또한", "같은 때", "한편", "이어서", "이번엔", "이번에는")
CAUSE = ("그런데", "하지만", "그러나", "그래서", "그러자", "그 바람에", "덕분에", "때문에", "그러니", "문제는", "그 결과", "결과는",
         "대신", "오히려", "그런데도", "그래도", "그 뒤로", "그러면", "탓에", "바람에", "그 대가로", "그 돈으로", "그럼", "물론")   # 그럼(그렇다면)·물론(반론을 받는 자리) — 사용자 대본의 말투
DATE_START = re.compile(r"^\s*(?:\d{3,4}년|\d{1,2}월|지난해|올해|그해|이듬해|그 이듬해|\d+년 뒤|\d+년 전)")
YEAR = re.compile(r"(?<!\d)(1[5-9]\d\d|20\d\d)년")
NUM = re.compile(r"\d[\d,.]*\s*(?:%|퍼센트|배|조|억|만|천|달러|원|엔|길더|위|명|개|대|척|마리|년|월|일|주|분|초)?")
VIEWER = ("여러분", "우리 돈", "우리 집", "우리로 치면", "내 돈", "내 월급", "내 대출", "제 돈", "한국", "우리나라", "원으로", "만 원", "억 원")


def load(src: str):
    """약칭(vk) · 편 키 파일(_vk_script.py) · 경로 → S [(자막, 메모, kw)…]."""
    p = Path(src)
    if p.suffix == ".md" and p.exists():
        return from_text(p.read_text(encoding="utf-8"))
    if p.suffix == ".py" and p.exists():
        spec = importlib.util.spec_from_file_location(p.stem, p)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod.S
    return importlib.import_module(f"shorts.motion.eps._{src}_script").S


def from_text(md: str) -> list:
    """사람이 읽는 원고(마크다운) → S 와 같은 꼴. 문단 하나 = 비트 하나.
    제목(#)·목록(-)·표(|)·인용(>)·[화면]/[소리] 줄·**[확인]** 같은 꼬리표는 뺌. '## 대본' 절이 있으면 그 아래만."""
    m = re.search(r"^##\s*\d*\.?\s*대본.*$", md, re.M)
    if m:
        md = md[m.end():]
    paras, cur = [], []
    for ln in md.splitlines():
        t = ln.strip()
        if not t:
            if cur:
                paras.append(" ".join(cur))
                cur = []
            continue
        if t.startswith(("#", "-", "|", ">", "`", "---", "*[", "**[")) or re.match(r"^\d+\.\s*$", t):
            continue
        t = re.sub(r"\*\*\[[^\]]*\]\*\*|\[[^\]]*\]|`[^`]*`", "", t)
        t = re.sub(r"^\d+\.\s+", "", t).replace("**", "").strip()
        if t:
            cur.append(t)
    if cur:
        paras.append(" ".join(cur))
    return [(p, "", {"k": f"p{i}"}) for i, p in enumerate(paras)]


def _plain(s: str) -> str:
    return re.sub(r"[|*~_]", "", s)


def sentences(cap: str) -> list[str]:
    """자막 한 비트 → 문장들 ('|' 는 쪽 나눔일 뿐, 문장 끝은 . ? ! 로)."""
    t = re.sub(r"\s+", " ", _plain(cap)).strip()
    out = [x.strip() for x in re.split(r"(?<=[.?!])\s+", t) if x.strip()]
    return out


def _syl(s: str) -> int:
    return len(re.findall(r"[가-힣]", s)) + len(re.findall(r"\d", s))


def _in_quote(sent: str) -> bool:
    return bool(re.search(r"[\"“'‘]", sent))


def measure(S) -> dict:
    beats = [_plain(c) for c, _, _ in S]
    kws = [kw for _, _, kw in S]
    sents = [(i, s) for i, c in enumerate(beats) for s in sentences(c)]
    n = max(1, len(sents))
    asks = {i for i, kw in enumerate(kws) if kw.get("ask")}
    ends = [s for _, s in sents]

    jyo = [s for s in ends if re.search(r"(죠|지요)[.?!]?$", s)]
    notbut = [s for s in ends if re.search(r"(?:이|가) 아니라\b|아니라,", s)]
    notbut += [a for _, a in sents if re.search(r"(?:이|가|도) 아닙니다[.]?$", a)]                  # "석유도, 반도체도, 은행도 아닙니다." 뒤에 답
    triple = [s for s in ends if re.search(r"(\S+도,?\s+){2,}\S+도\b", s) or s.count(",") >= 4]     # '첫째·둘째·셋째'는 세지 않음: 사용자가 직접 쓴 국민연금 편이 답을 차례로 세는 데 씀 (2026-12-31, '첫째 아이'도 잘못 잡혔음)
    # 수사 질문: 0초 질문(ask 비트)·끝 질문·인용 속 '?' 는 빼고
    rq = [s for i, s in sents if (s.endswith("?") or re.search(r"(까요|나요|ㄹ까|을까|는가)[.?]?$", s))
          and i not in asks and i < len(beats) - 2 and not _in_quote(s)]
    cl = [(c, s) for s in ends for c in CLICHE if c in s]

    first = [sentences(c)[0] if sentences(c) else "" for c in beats]
    date_start = [i for i, s in enumerate(first) if DATE_START.match(s)]
    years = [(i, int(m.group(1))) for i, c in enumerate(beats) for m in [YEAR.search(c)] if m]
    pairs = list(zip(years, years[1:]))
    chrono = sum(b[1] >= a[1] for a, b in pairs) / len(pairs) if pairs else 0.0
    cause = [i for i, s in enumerate(first) if s.startswith(CAUSE) or any(f" {w}" in s[:12] for w in ("그런데", "하지만", "그래서", "그러자"))]
    add = [i for i, s in enumerate(first) if s.startswith(ADD)]
    nums = [len(NUM.findall(re.sub(r"\d{4}년", "", s))) for _, s in sents]
    heavy = [s for (_, s), k in zip(sents, nums) if k >= 3]
    syl = [_syl(s) for _, s in sents]
    mean = sum(syl) / n
    sd = (sum((x - mean) ** 2 for x in syl) / n) ** 0.5
    longs = [s for s in ends if _syl(s) > 55]
    viewer = [i for i, c in enumerate(beats) if any(v in c for v in VIEWER)]
    tail = [s for _, s in sents[-8:] if s.endswith("?") and not _in_quote(s)]          # 끝 질문 = 끝 몇 문장 안의 마지막 '?'
    last_ask = tail[-1] if tail else next((beats[i] for i in sorted(asks, reverse=True)), beats[-1] if beats else "")
    return {
        "beats": len(beats), "sents": len(sents),
        "jyo": jyo, "notbut": notbut, "triple": triple, "rq": rq, "cliche": cl,
        "date_start": date_start, "chrono": chrono, "years": len(years),
        "cause": cause, "add": add, "heavy": heavy, "syl_mean": mean, "syl_sd": sd, "long": longs,
        "viewer": viewer, "last_ask": last_ask,
    }


# 기준 (docs/대본법.md 2절) — 볼커·버핏·골드·월튼·정주영·시총 6편을 재서 사용자 지적이 나온 편을 막는 선으로 정함
RULES = {
    "jyo": 0.03,          # '~죠' 문장 비율 ≤ 3%
    "notbut": 2,          # '~가 아니라 ~' 뒤집기 ≤ 2번 (사용자가 직접 쓴 국민연금 편 2번)
    "triple": 2,          # 셋 나열·목록 쏟기(쉼표 4개+) ≤ 2번
    "rq": 2,              # 수사 질문(0초·끝 질문·인용 제외) ≤ 2번
    "cliche": 0,          # 판에 박힌 말 0
    "date_start": 0.20,   # 날짜로 시작하는 비트 ≤ 20%
    "chrono": 0.85,       # 연대기 순서 비율 ≤ 85% (해 4개 이상일 때)
    "cause": 0.15,        # 인과·반전 말로 여는 비트 ≥ 15% (2026-12-31: 20% → 사용자가 직접 쓴 국민연금 편 18% 에 맞춤)
    "add_over_cause": 1.0,  # '그리고·다음은' 으로 여는 비트 ≤ 인과 비트
    "heavy": 7,           # 한 문장에 숫자 3개+ ≤ 7번 (2026-12-31: 3 → 사용자가 직접 쓴 국민연금 편 7번. 시총 2판은 16번)
    "long": 0.08,         # 55음절 넘는 문장 ≤ 8%
}


def check(S, rules: dict | None = None, others: dict | None = None) -> list[tuple[str, bool, str]]:
    """(이름, ok, 값) 목록. others = {편: 끝 질문} — 끝 질문 꼴이 지난 편과 겹치는지."""
    R = {**RULES, **(rules or {})}
    m = measure(S)
    nb, ns = max(1, m["beats"]), max(1, m["sents"])
    ex = lambda xs: " · ".join(f"「{x[:26]}」" for x in xs[:2])  # noqa: E731
    out = [
        ("'~죠' 끝 ≤ 3%", len(m["jyo"]) <= R["jyo"] * ns, f"{len(m['jyo'])}문장 {ex(m['jyo'])}"),
        (f"'~가 아니라 ~' 뒤집기 ≤ {R['notbut']}", len(m["notbut"]) <= R["notbut"], f"{len(m['notbut'])} {ex(m['notbut'])}"),
        ("셋 나열·목록 쏟기 ≤ 2", len(m["triple"]) <= R["triple"], f"{len(m['triple'])} {ex(m['triple'])}"),
        ("수사 질문 ≤ 2 (0초·끝 질문 제외)", len(m["rq"]) <= R["rq"], f"{len(m['rq'])} {ex(m['rq'])}"),
        ("판에 박힌 말 0", len(m["cliche"]) <= R["cliche"], ", ".join(sorted({c for c, _ in m["cliche"]}))[:60] or "0"),
        ("날짜로 시작하는 비트 ≤ 20%", len(m["date_start"]) <= R["date_start"] * nb, f"{len(m['date_start']) / nb:.0%}"),
        ("연대기 나열 아님 (해 순서 비율 ≤ 85%)", m["years"] < 4 or m["chrono"] <= R["chrono"], f"{m['chrono']:.0%} ({m['years']}비트에 해)"),
        (f"인과·반전으로 여는 비트 ≥ {R['cause']:.0%}", len(m["cause"]) >= R["cause"] * nb, f"{len(m['cause']) / nb:.0%}"),
        ("'그리고·다음은' ≤ 인과 비트", len(m["add"]) <= R["add_over_cause"] * max(1, len(m["cause"])), f"그리고 {len(m['add'])} · 인과 {len(m['cause'])}"),
        (f"숫자 3개+ 문장 ≤ {R['heavy']}", len(m["heavy"]) <= R["heavy"], f"{len(m['heavy'])} {ex(m['heavy'])}"),
        ("55음절 넘는 문장 ≤ 8%", len(m["long"]) <= R["long"] * ns, f"{len(m['long']) / ns:.0%}"),
    ]
    if others:
        sim = {k: _sim(m["last_ask"], v) for k, v in others.items()}
        k, v = max(sim.items(), key=lambda kv: kv[1]) if sim else ("-", 0.0)
        out.append(("끝 질문 꼴이 지난 편과 다름 (겹침 ≤ 35%)", v <= 0.35, f"가장 비슷한 편 {k} {v:.0%}"))
    return out


def _shape(s: str) -> set:
    """끝 질문의 '꼴' — 낱말 대신 말 뼈대(여러분·몇·어디·어느 쪽·~나요)를 비교."""
    s = _plain(s)
    two = {"둘 중"} if re.search(r"(까요|나요|가요)\s*,.+(까요|나요|가요)\?", s) else set()
    keys = ("여러분", "몇 주", "몇 %", "몇", "어디", "어느 쪽", "무엇", "누구", "얼마", "어떻게", "왜", "생각하시나요", "계신가요", "갖고",
            "있나요", "할까요", "일까요", "댓글", "내 돈", "나라면")       # '지금' 은 너무 흔해서 꼴로 안 셈
    return two | {k for k in keys if k in s} | set(re.findall(r"[가-힣]{2}(?=[?.]?$)", s.strip()))


def _sim(a: str, b: str) -> float:
    A, B = _shape(a), _shape(b)
    return len(A & B) / len(A | B) if A | B else 0.0


def table(names: list[str]) -> list[dict]:
    rows = []
    for nm in names:
        S = load(nm)
        m = measure(S)
        c = check(S)
        rows.append({"name": Path(nm).stem.strip("_").replace("_script", ""), "m": m, "fails": [x for x in c if not x[1]], "rows": c})
    return rows


def main(argv: list[str]) -> int:
    if not argv:
        print(__doc__)
        return 1
    bad = 0
    for r in table(argv):
        print(f"── {r['name']}  ({r['m']['beats']}비트 · {r['m']['sents']}문장 · 평균 {r['m']['syl_mean']:.0f}음절)")
        for name, ok, val in r["rows"]:
            print(f"  {'✓' if ok else '✗'} {name} — {val}")
        bad += len(r["fails"])
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
