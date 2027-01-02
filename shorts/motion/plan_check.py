"""기획 게이트 검사 (2026-12-19 제작팀) — 대본을 쓰기 전·쓴 뒤 단계마다 '넘어가도 되나'를 숫자로 판정.

2026-12-31 단순화: 논지·개요·패널 관문을 없앰(사용자 '좀 단순화해봐') — 방향은 사용자가 인트로를 보고 고르고, 여기서는 사실·자료·길이·말투만 셈.
볼커 편이 강의처럼 된 까닭(조사 순서 = 이야기 순서, 시청자 몫 3%, 가장 센 자료 2:50, 자료 없는 문장)을 기획 문서 단계에서 막음.
문서는 docs/편/<키>/ 에 팀이 씀 (형식 = docs/제작팀.md 3절). 표는 마크다운 표, 첫 줄 = 머리글.

  python -m shorts.motion.plan_check <키> [research|script|shots|all]     (기본 all, 없는 문서는 건너뜀)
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
LEN_BAND = (0.6, 1.1)     # 2026-12-31: 아래 한도 0.8 → 0.6. 모자란 길이를 채우려고 되풀이·예를 더하지 않게(대본법 1.9 의 6)
CLAIM_MAX = 4          # 논지 낱말이 든 비트 수 상한 (시총 1위 시험: 6비트 → 패널 "같은 말 다섯 번째", 설교로 들림)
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
    n = next((f for f in (_d(key) / "05_지도.md", _d(key) / "05a_논지.md") if f.exists()), _d(key) / "05a_논지.md")   # 새 편 = 지도
    nt = n.read_text(encoding="utf-8") if n.exists() else ""
    m5 = re.search(r"논지 낱말\s*[:：]\s*(.+)", nt)
    m8 = re.search(r"질문 낱말\s*[:：]\s*(.+)", nt)
    m9 = re.search(r"가장 센 사실\s*[:：]\s*(.+)", nt)
    words = lambda mm: [w.strip() for w in re.split(r"[,·/]", mm.group(1)) if w.strip()] if mm else []
    return {"short": m1.group(1) if m1 else None, "minutes": float(m2.group(1)) if m2 else 11.0, "must": bool(re.search(r"목표\s*[:：][^\n]*꼭", t)),
            "claim_words": [w.strip() for w in re.split(r"[,·/]", m5.group(1)) if w.strip()] if m5 else [],
            "qwords": words(m8),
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


YEAR = re.compile(r"(?<!\d)(1[5-9]\d\d|20\d\d)년")
BACK_YEARS = 5                                                          # 이보다 크게 뒤로 가면 '왔다 갔다'


def one_line(S, qwords: list[str], hook_ids: list[str] | None = None) -> list[tuple]:
    """한 줄기 검사 (2026-12-20 사용자 '이야기가 중구난방' — 시총 1위 2판: 0초 질문 '왜 바뀌나' ≠ 끝 답 '돌아오나',
    중간 다리가 삼성 26년·한국 돈 따위 질문 밖으로 4번 왕복). 장 표시(chap=)가 셋 이상인 대본에만.
    ① 0초 질문(ask 첫 비트)의 '질문 낱말'이 마지막 장에서 답해짐 ② 콜드 오픈과 마지막 장 사이 과거 비트(me 아님)의 해는 한 방향 — 지금까지 나온 가장 늦은 해보다 5년 넘게 뒤로 가지 않음. ①과 훅은 지도에 그 줄이 있을 때만 봄."""
    plain = [re.sub(r"[|*~_]", "", c) for c, _, _ in S]
    kws = [kw for _, _, kw in S]
    starts = [i for i, kw in enumerate(kws) if kw.get("chap")]
    if len(starts) < 3:
        return []
    out = []
    t, early = 0.0, set()
    for (c, _, kw), txt in zip(S, plain):
        if t <= 15.0:
            early |= {x.strip() for x in str(kw.get("ids", "")).split(",")}
        t += float(kw.get("pre") or 0) + len(re.findall(r"[가-힣0-9]", txt)) / 6.2
    if hook_ids:
        miss = [h for h in hook_ids if h not in early]
        out.append(("가장 센 사실이 첫 15초 안 (지도 '가장 센 사실:' — 뉴스 전달 문장으로 열지 않음)", not miss,
                    f"{' · '.join(hook_ids)} {'15초 안' if not miss else '없음: ' + ' · '.join(miss)}"))
    body0 = starts[1] if starts[0] == 0 else starts[0]
    last = starts[-1]
    if qwords:
        ask = next((i for i, kw in enumerate(kws) if kw.get("ask")), None)
        q_ok = ask is not None and any(w in plain[ask] for w in qwords)
        a_ok = any(w in plain[i] for i in range(last, len(S)) for w in qwords)
        out.append(("0초 질문 = 끝 답 ('질문 낱말'이 0초 질문과 마지막 장에 다 있음)", q_ok and a_ok,
                    f"0초 질문 {'✓' if q_ok else '없음'} · 끝 {'✓' if a_ok else '없음'} ({' · '.join(qwords)})"))
    hi, back = 0, []
    for i in range(body0, last):
        if kws[i].get("part") == "전":                                  # 전의 되짚기 한 번은 허락 (믿던 '원래'를 찾아가 뒤집는 이야기 — 2027-01-01 전기요금 편)
            hi = 0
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
    if meta(key)["must"]:                                                  # '목표: 10분 (꼭)' = 사용자가 길이를 정한 편. 물건 판 실측 5.85음절/초(쉼 포함, 전기요금 편 1판)
        est = syl / 5.85 / 60
        out.append((f"사용자가 정한 길이 {mins:g}분 (−5%~+8%)", 0.95 * mins <= est <= 1.08 * mins, f"{est:.1f}분 · {syl}음절 (필요 {int(0.95 * mins * 351)}~{int(1.08 * mins * 351)}음절)"))
    else:
        out.append((f"길이 어림 = 목표 −40%~+10% (음절 ÷ {SYL_PER_SEC:g}/초)", LEN_BAND[0] * mins <= est <= LEN_BAND[1] * mins,
                    f"{est:.1f}분 · {syl}음절 / 목표 {mins:g}분 = 최대 {int(LEN_BAND[1] * mins * 60 * SYL_PER_SEC)}음절"))
    cw = meta(key)["claim_words"]
    if cw:                                                                # 같은 결론은 세 번까지(열기·가운데·끝) + 한 번 여유
        said = [kw.get("k", "?") for c, _, kw in S if any(w in re.sub(r"[|*~_]", "", c) for w in cw)]
        out.append((f"논지 되풀이: '{'·'.join(cw)}' 가 든 비트 ≤ {CLAIM_MAX} (대본법 1.9 — 장마다 새 까닭)", len(said) <= CLAIM_MAX,
                    f"{len(said)}비트 {said[:8]}"))
    m = meta(key)
    out += one_line(S, m["qwords"], m["hook_ids"])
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
    out += scenes(key)
    return out


PARTS = ("기", "승", "전", "결")
SCENE_MEAN = 12.0        # 한 장면 평균 길이(초) — 올라간 편들은 5초마다 새 판이었음 (docs/화면법.md)


def scenes(key: str) -> list[tuple]:
    """샷표 맨 위의 판 약속(## 판)과 장면 표(## 장면) — 문장마다 새 판을 짜지 않고 장면으로 설계했나 (2026-12-31, docs/화면법.md)."""
    path = _d(key) / "06_샷표.md"
    text = path.read_text(encoding="utf-8") if path.exists() else ""
    m = re.search(r"(?ms)^##[^\n]*판[^\n]*\n(.*?)(?=^## |\Z)", text)
    lines = [x for x in (m.group(1).splitlines() if m else []) if x.strip()]
    out = [("판 약속이 있음 (## 판: 바탕 둘·색 셋을 한 줄씩)", len(lines) >= 2, f"{len(lines)}줄" if m else "없음")]
    SC = _table(path, "장면")
    if not SC:
        return out + [("장면 표가 있음 (## 장면: 장면·파트·장소·비트·길이·달라지는 것·들어오는 길)", False, "없음")]
    lens = [sec(r.get("길이", "").replace("초", "")) for r in SC]
    known = [x for x in lens if x is not None]
    mean = sum(known) / len(known) if known else 0.0
    out.append((f"한 장면 평균 ≥ {SCENE_MEAN:.0f}초 (문장마다 새 판 금지)", len(known) == len(SC) and mean >= SCENE_MEAN, f"장면 {len(SC)}개 · 평균 {mean:.0f}초"))
    place: dict = {}
    for r in SC:
        place.setdefault(r.get("파트", "").strip(), set()).add(re.sub(r"\s", "", r.get("장소", "")))
    over = {p: len(s) for p, s in place.items() if len(s) > 2}
    miss = [p for p in PARTS if p not in place]
    out.append(("파트(기·승·전·결)마다 장소 ≤ 2곳", not over and not miss, (f"없는 파트 {miss} " if miss else "") + (f"넘는 파트 {over}" if over else "") or "기·승·전·결 모두"))
    cross = [r for a, r in zip(SC, SC[1:]) if a.get("파트", "").strip() != r.get("파트", "").strip()]
    bare = [r.get("장면") for r in cross if r.get("들어오는 길", "").strip() in ("", "-", "없음")]
    out.append(("파트가 바뀌는 장면마다 들어오는 길(05_다리의 그림)이 적힘", not bare, str(bare) if bare else f"{len(cross)}곳"))
    return out


def engine(key: str) -> str:
    """00_주제.md 의 '엔진: cut' (물건 판, docs/편집법.md). 없으면 옛 판."""
    f = _d(key) / "00_주제.md"
    m = re.search(r"^엔진\s*[:：]\s*([a-z]+)", f.read_text(encoding="utf-8") if f.exists() else "", re.M)
    return m.group(1) if m else "paper"


def cut_scenes(key: str) -> list[tuple]:
    """물건 판 look 단계: 이 편의 물건 표(## 물건)와 색 뜻(## 색)."""
    path = _d(key) / "06_샷표.md"
    text = path.read_text(encoding="utf-8") if path.exists() else ""
    O = _table(path, "물건")
    miss = [r.get("물건") for r in O if not r.get("말하는 것", "").strip() or not r.get("움직임", "").strip()]
    parts = {p for r in O for p in PARTS if p in r.get("파트", "")}
    m = re.search(r"(?ms)^##[^\n]*색[^\n]*\n(.*?)(?=^## |\Z)", text)
    return [("물건 표가 있음 (## 물건: 물건·말하는 것·움직임·파트) ≥ 8가지", len(O) >= 8, f"{len(O)}가지"),
            ("물건마다 말하는 것·움직임", not miss, str(miss[:4]) if miss else "다 있음"),
            ("기·승·전·결에 물건이 다 있음", len(parts) == 4, ",".join(sorted(parts)) or "없음"),
            ("색 뜻이 있음 (## 색: 노랑·빨강·파랑이 이 편에서 뜻하는 것)", bool(m and len(m.group(1).strip()) > 10), "있음" if m else "없음")]


def cut_shots(key: str) -> list[tuple]:
    """물건 판 샷표(## 장면 표) — 편집법 2절."""
    path = _d(key) / "06_샷표.md"
    T = _table(path, "낱말마다 나오는 것")
    out = cut_scenes(key) + [("장면 표가 있음 (## 장면) ≥ 30줄", len(T) >= 30, f"{len(T)}줄")]
    if not T:
        return out
    mod = _script_mod(key)
    have = {r.get("비트", "").strip().split(".")[0] for r in T}
    lost = [kw["k"] for _, _, kw in mod.S if kw["k"] not in have] if mod else []
    photo = [r for r in T if re.search(r"사진|영상", r.get("바탕", ""))]
    cuts = [r for r in T if re.sub(r"\s", "", r.get("넘김", "")) in ("컷", "cut", "")]
    thin = [r.get("비트") for r in T if len(re.findall(r"[·;/→]|,", r.get("낱말마다 나오는 것", ""))) < 1 and not re.search(r"사진|영상", r.get("바탕", ""))]
    num = [r.get("비트") for r in T if re.search(r"\d[\d,.]*\s*(원|%|조|억|배|만)", r.get("낱말마다 나오는 것", "")) and r.get("출처", "").strip() in ("", "-")]
    side = [r.get("비트") for r in T if re.search(r"작게|사진은|영상은|EPSIS|빼고'|\d{4}년 (미국|울산|서울)'", r.get("낱말마다 나오는 것", ""))]
    people = [r.get("비트") for r in T if re.search(r"캐릭터|마스코트|만화 인물", " ".join(r.values()))]
    return out + [("대본 비트마다 장면", not lost, str(lost[:6]) if lost else "다 있음"),
                  ("화면 가득 사진·영상 30~60%", 0.28 <= len(photo) / len(T) <= 0.62, f"{len(photo) / len(T):.0%}"),
                  ("넘김의 컷 ≥ 70%", len(cuts) >= 0.68 * len(T), f"{len(cuts) / len(T):.0%}"),
                  ("물건 장면마다 낱말에 맞춰 둘 이상 나옴", len(thin) <= 2, str(thin[:6]) if thin else "다 됨"),
                  ("숫자 장면마다 출처 칸(화면에는 안 나옴)", not num, str(num[:6]) if num else "다 있음"),
                  ("화면에 곁다리 글 없음", not side, str(side[:5]) if side else "-"),
                  ("만화 인물·마스코트 없음", not people, str(people[:4]) if people else "-")]


STAGES = {"research": research, "script": script, "shots": lambda k: cut_shots(k) if engine(k) == "cut" else shots(k)}
def _only(words: str):
    """research 관문 중 한 조사원의 줄만 — 셋이 동시에 일하는데 남의 빈 파일 때문에 두 번씩 반려되던 것을 고침 (2027-01-01 전기요금 편: 조사원 한 명이 한도를 다 씀)."""
    return lambda key: [r for r in research(key) if re.search(words, r[0])]


EXTRA = {"facts": _only("사실"), "archive": _only("자료표|자료 권리|자료마다|옛 영상|녹음|자료 순위"), "bridge": _only("한국 다리"), "scenes": lambda k: cut_scenes(k) if engine(k) == "cut" else scenes(k)}       # 판·장면만 따로 (econ-plan step "look" 의 관문). all 에는 안 들어감 — shots 가 같은 줄을 이미 셈


def waived(key: str, name: str) -> str:
    """00_주제.md 의 '풀어 줌: <기준 이름 일부> — <까닭>' (PD 가 까닭을 적은 것만. 결함에는 쓰지 않음)."""
    p = _d(key) / "00_주제.md"
    for m in re.finditer(r"^풀어 줌\s*[:：]\s*(.+?)\s*—\s*(.+)$", p.read_text(encoding="utf-8") if p.exists() else "", re.M):
        if m.group(1) in name:
            return m.group(2)
    return ""


def run(key: str, stages=("research", "script", "shots"), quiet: bool = False) -> dict:
    res = {}
    for st in stages:
        rows = (STAGES.get(st) or EXTRA[st])(key)
        res[st] = rows
        if not quiet:
            print(f"── {st}")
            for name, ok, val in rows:
                print(f"  {'✓' if ok else '△' if waived(key, name) else '✗'} {name} — {val}" + (f' (풀어 줌: {waived(key, name)})' if not ok and waived(key, name) else ''))
    res["fails"] = [f"{st}: {n} — {v}" for st in stages for n, ok, v in res[st] if not ok and not waived(key, name)]
    return res


def main(argv: list[str]) -> int:
    if not argv:
        print(__doc__)
        return 1
    key, st = argv[0], (argv[1] if len(argv) > 1 else "all")
    if not _d(key).exists():
        print(f"❌ 기획 폴더가 없음: docs/편/{key} (00_주제.md 부터)")
        return 1
    stages = tuple(STAGES) if st == "all" else (st,)
    assert all(s in STAGES or s in EXTRA for s in stages), f"단계는 {', '.join(STAGES)}, {', '.join(EXTRA)} 또는 all"
    r = run(key, stages)
    n = len(r["fails"])
    print("\n✅ 통과" if not n else f"\n✗ {n}건 — 고친 뒤 다시")
    return 1 if r["fails"] else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
