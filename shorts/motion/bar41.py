"""4.1 합격선 검사 (2026-12-19, CLAUDE.md 4.1) — 볼커 편 심층 피드백에서 손으로 쟀던 수치를 렌더 전에 자동으로 잼.

화면 쪽은 qa.scan_full 결과(브라우저가 기록한 모든 글자·부품·겹침 상자)를 씀:
  glyph_issues  작은 글자(36px 미만, 손글씨 포함) · 글자끼리 겹침 · 화면 밖 글자 · 인물이 화면 끝에서 잘림 — 부품마다 RECA 를 달지 않아도 잡음
  empty_boxes   부품은 떴는데 글이 1초 넘게 늦게 옴(빈 상자) · 칸 속 줄이 늦게 채워짐
scorecard() 는 4.1 표를 한 번에 만들고(✓ 통과 · ✗ 미달 · – 사람이 볼 것), 에피소드 bar="4.1" 이면 ✗ 가 있을 때 렌더를 막음.
"""

from __future__ import annotations

import re

from . import qa, retention

BAR = {
    "flat_beat": 0.40,      # 장면마다 빈 칸 ≤ 40%
    "full_media": 0.35,     # 화면 가득 진짜 자료 ≥ 35%
    "full_area": 0.50,      # '화면 가득' = 그림 칸의 절반 넘게 (볼커 편 피드백 때 잰 11% 와 맞춤)
    "film": 0.20,           # 움직이는 옛 영상 ≥ 20%
    "film_area": 0.12,      # 앞에 또렷이 (패널의 12% 넘게, 불투명도 0.5 넘게)
    "cards": 8,             # 원문 카드 ≤ 8장
    "min_px": 36,           # 글자·손글씨 ≥ 36px
    "me": 0.25,             # 시청자 몫 ≥ 25% (고리를 단 새 편은 35% 이하 — 대본법 1.2)
    "me_band": (0.0, 0.35),  # 2026-12-31: 아래 한도와 '다리 공백 ≤ 3분' 을 없앰 — 채우려고 장마다 지금으로 돌아와 같은 말을 되풀이함(대본법 1.9)
    "loop_gap": 120,        # 궁금증 고리가 하나도 안 열린 구간 ≤ 2분 (대본법 1.5)
    "dates": 2.0,           # 날짜 30초에 ≤ 2개
    "ask_gap": 300,         # 시청자 질문 공백 ≤ 5분
    "peak": 40.0,           # 정점 ≥ 40초
    "breath_gap": 200,      # 숨 쉬는 곳(내레이션이 4~8초 물러남) 사이 ≤ 3분 남짓
    "breath": (4.0, 8.0),
    "lra": 8.0,             # 음량 폭 ≥ 8 LU (완성 mp4)
    "amb": 0.50,            # 장소 소리 ≥ 50%
    "strong": 15.0,         # 가장 센 진짜 자료 ≤ 15초
    "thumb_lines": 2,       # 썸네일 글 ≤ 2줄
    "thumb_168": 9.0,       # 168px 로 줄였을 때 글자 높이 ≥ 9px (원래 1280 기준 약 69px)
    "chapters": 3,          # 설명란 챕터 ≥ 3개
    "rush": 3,              # 몰아치기: 한 문장에 그림 3개+ 인 곳 ≥ 3곳 (4.5 완급)
    "hold": 3,              # 붙들기: 한 그림이 문장 3개+ 를 붙드는 곳 ≥ 3곳
    "long_take": 20.0,      # 롱테이크: 20초+ 컷 없는 장면 ≥ 1곳 (4.4)
    "same_gap": 0.6,        # 말 끝 0.2~0.6초 뒤에 넘기는 컷 ≤ 60% (볼커 편: 거의 다 0.36초 — 기계적 넘김)
    "same_sfx": 0.4,        # 같은 넘김 소리 ≤ 넘김의 40% (볼커 편 111번)
    "new_plate": 0.5,       # 5초 뒤 새 판 ≤ 50% (bar "4.2"부터 막음) — 렌더 전 방식으로 집값 편 57%, 완성본 방식으로 올라간 세 편 82~99% (docs/화면법.md)
    "echo": 0.20,           # 말하는 구절을 그대로 옮긴 큰 글이 떠 있는 시간 ≤ 20% (bar "4.2"부터 막음) — 집값 편 22%, AI 중산층 편 40%(목소리 없이 어림)
}
PEOPLE = {"gr_char", "gr_people"}   # 만화 인물·군중 그림 — 새 편 금지 (2026-12-19 사용자 "인물은 아예 빼버려야지"), 사람은 진짜 사진·영상으로만
HAND = re.compile(r"NanumPen|Gaegu", re.I)
NO_TEXT_OK = {"gr_char", "gr_people", "gr_air", "vk_air", "gr_grade", "vk_grade", "vk_bg", "gr_depth", "mint_raw", "mint_rawoff",
              "mint_print", "mint_etch", "nx_draw", "nx_cine", "gr_flow", "gr_line", "gr_bars", "mint_map", "vk_tv", "vk_tape"}   # 글 없이도 되는 부품
FILL_TEXT = {"hp_stack", "hp_book", "hp_memo"}   # 말을 따라 칸이 차고·쪽이 넘어가고·손글씨가 써지는 부품: 줄 수가 느는 것이 그림의 내용이라 '줄이 늦게'는 안 셈. 대신 떠 있는데 글이 하나도 없는 때가 1초를 넘으면 빈 상자 (처음뿐 아니라 가운데도)
ANIM_TEXT = {"vk_flap", "vk_gauge", "vk_tally", "mint_count", "gr_bars", "gr_line"}   # 숫자가 돌거나 차오르는 부품 (칸이 늘어나는 게 아님)
EDGE_OK = {"mint_raw", "mint_rawoff", "mint_print", "nxh1_doc", "gr_page", "mint_contact", "mint_loupe", "vk_tv"}   # 지면·사진 속 글자는 일부러 걸칠 수 있음


def _inter(a, b) -> float:
    return max(0.0, min(a[2], b[2]) - max(a[0], b[0])) * max(0.0, min(a[3], b[3]) - max(a[1], b[1]))


def _area(b) -> float:
    return max(1.0, (b[2] - b[0]) * (b[3] - b[1]))


def _mmss(t: float) -> str:
    return f"{int(t) // 60}:{int(t) % 60:02d}"


def trans_windows(data: dict) -> list[tuple[float, float]]:
    return [(b["t0"], b["t0"] + 0.95) for b in data["beats"] if (b.get("vis") or {}).get("trans", "dissolve") != "cut"]


def beat_at(data: dict, t: float) -> int:
    return max([i for i, b in enumerate(data["beats"]) if b["t0"] <= t + 1e-6] or [0])


def _runs(times: list[float], step: float) -> list[tuple[float, float]]:
    out = []
    for t in sorted(times):
        if out and t - out[-1][1] <= step * 1.6:
            out[-1][1] = t
        else:
            out.append([t, t])
    return [(a, b + step) for a, b in out]


HANGUL = re.compile(r"[가-힣]")


def _chars(v) -> set:
    """부품 dict 안의 모든 글(문자열)에 든 글자."""
    if isinstance(v, str):
        return set(v)
    if isinstance(v, dict):
        return set().union(*[_chars(x) for k, x in v.items() if k != "_i"]) if v else set()
    if isinstance(v, (list, tuple)):
        return set().union(*[_chars(x) for x in v]) if v else set()
    return set()


def _dedupe(gl: list[dict]) -> list[dict]:
    """같은 부품이 같은 자리에 같은 글을 두 번(외곽선+채움·그림자) 그린 것은 하나로."""
    out = []
    for g in gl:
        if any(h["id"] == g["id"] and h["s"] == g["s"] and _inter(h["b"], g["b"]) > 0.8 * min(_area(h["b"]), _area(g["b"])) for h in out):
            continue
        out.append(g)
    return out


def glyph_issues(scan: dict, data: dict, min_px: float = BAR["min_px"], min_len: float = 1.0) -> list[dict]:
    """모든 글자 기록으로 화면 문제 찾기 → [{kind, t0, t1, beat, a, b}] (같은 부품·같은 글은 이어진 시간으로 묶고 min_len 초 넘는 것만).
    작은 글자 · 화면 밖 글자 · 엉뚱한 글자(넘김 중 스침) · 띠·장식에 먹힘 · 글자끼리 겹침 · 인물(든 손·물건 포함)이 화면 끝에서 잘림."""
    recs = scan.get("recs") or []
    if not recs:
        return []
    pw, ph = scan.get("panel") or (1920, 880)
    step = recs[1]["t"] - recs[0]["t"] if len(recs) > 1 else 0.5
    items = qa.item_index(data)
    trans = trans_windows(data)
    seen = {}                                                          # (부품, 글) 이 나온 표본 수 — 늘 있는 글은 '스침'이 아님
    for rc in recs:
        for g in rc.get("gl") or []:
            if g.get("id"):
                seen[(g["id"], g["s"])] = seen.get((g["id"], g["s"]), 0) + 1
    hits: dict[tuple, dict] = {}

    def hit(kind, iid, s, t, v=None, note=""):
        h = hits.setdefault((kind, iid, "" if kind == "작은 글자" else s), {"ts": [], "v": [], "note": note, "ss": []})   # 작은 글자는 부품 하나에 한 줄
        h["ts"].append(t)
        if s not in h["ss"]:
            h["ss"].append(s)
        if v is not None:
            h["v"].append(v)

    for rc in recs:
        t = rc["t"]
        if any(a <= t < b for a, b in trans):
            continue
        gl = _dedupe([g for g in rc.get("gl") or [] if g.get("id") and g.get("a", 1) >= 0.5])
        ra = rc.get("ra") or []
        for g in gl:
            it = items.get(g["id"]) or {}
            b = g["b"]
            if g["px"] < min_px and not it.get("small"):
                hit("작은 글자", g["id"], g["s"], t, g["px"], " 손글씨" if HAND.search(g.get("f", "")) else "")
            out = max(-b[0], b[2] - pw, -b[1], b[3] - ph)
            if out > 6 and it.get("type") not in EDGE_OK and it.get("type") != "gr_char" and not it.get("bleed"):   # 인물 옷의 배지 글자 등은 몸과 함께 잘려도 됨
                hit("자막 띠 침범" if b[3] - ph == out else "화면 밖 글자", g["id"], g["s"], t, out)
            stray = [c for c in HANGUL.findall(g["s"]) if c not in _chars(it)] if it else []
            if stray and len(g["s"].strip()) == 1 and seen.get((g["id"], g["s"]), 0) < 3:   # 숫자판 칸에 한 글자씩 스치는 것
                hit("엉뚱한 글자", g["id"], g["s"], t, None, f" 부품 글에 없는 '{''.join(stray[:3])}'이 스침")
            for x in ra:
                if x.get("k") == "x" and x.get("id") != g["id"] and _inter(b, x["b"]) > 0.10 * _area(b):
                    hit("띠·장식에 먹힘", g["id"], g["s"], t, _inter(b, x["b"]) / _area(b), f" ({(items.get(x.get('id')) or {}).get('type', x.get('t', '?'))})")
        for i, g in enumerate(gl):
            for h in gl[i + 1:]:
                if g["id"] == h["id"] or (items.get(g["id"]) or {}).get("noov") or (items.get(h["id"]) or {}).get("noov"):
                    continue
                o = _inter(g["b"], h["b"]) / min(_area(g["b"]), _area(h["b"]))
                if o > 0.15:
                    a_, b_ = sorted([(g["id"], g["s"]), (h["id"], h["s"])])
                    hit("글자끼리 겹침", a_[0], a_[1], t, o, f" ↔ '{b_[1]}' ({(items.get(b_[0]) or {}).get('type', '?')})")
        body: dict[str, list] = {}
        for r in ra:                                                   # 인물 = 몸 + 든 손·물건
            if r.get("k") == "m" and r.get("t") in ("gr_char", "gr_hand") and r.get("id"):
                q = body.setdefault(r["id"], list(r["b"]))
                q[:] = [min(q[0], r["b"][0]), min(q[1], r["b"][1]), max(q[2], r["b"][2]), max(q[3], r["b"][3])]
        for iid, q in body.items():
            cut = max(0, -q[0], q[2] - pw)
            off = q[2] <= 0 or q[0] >= pw                               # 다 나간 인물은 잘림이 아님
            if cut > 20 and not off and not (items.get(iid) or {}).get("move") and not (items.get(iid) or {}).get("bleed"):   # 걸어 들어오고 나가는 인물은 일부러
                hit("인물이 화면 끝에서 잘림", iid, (items.get(iid) or {}).get("who", "인물"), t, cut, " (왼쪽)" if -q[0] >= q[2] - pw else " (오른쪽)")
    out = []
    unit = {"작은 글자": "{:.0f}px", "화면 밖 글자": "{:.0f}px 나감", "자막 띠 침범": "그림 칸 아래로 {:.0f}px (자막과 붙음)", "띠·장식에 먹힘": "{:.0%} 가려짐", "글자끼리 겹침": "{:.0%} 겹침",
            "인물이 화면 끝에서 잘림": "{:.0f}px 잘림"}
    for (kind, iid, s), h in hits.items():
        if kind == "작은 글자":
            s = h["ss"][0] + (f" 외 {len(h['ss']) - 1}개" if len(h["ss"]) > 1 else "")
        v = (sorted(h["v"])[len(h["v"]) // 2] if kind == "작은 글자" else max(h["v"])) if h["v"] else None   # 작은 글자 = 가운데 값 (나타날 때 커지는 순간은 빼고)
        runs = [(a, b) for a, b in _runs(h["ts"], step) if b - a + 1e-6 >= (0 if kind == "엉뚱한 글자" else min_len)]   # 넘김 중 스치는 글자는 한 장만 잡혀도
        if runs:
            bi = int(str(iid).split(".")[0]) if iid else beat_at(data, runs[0][0])
            out.append({"kind": kind, "t0": round(runs[0][0], 2), "t1": round(runs[-1][1], 2), "beat": bi + 1, "a": s, "n": 1 if kind == "작은 글자" else len(runs),
                        "b": (unit[kind].format(v) if v is not None and kind in unit else "") + h["note"], "type": (items.get(iid) or {}).get("type")})
    return sorted(out, key=lambda x: x["t0"])


def late_slots(scan: dict, data: dict, lead: float = 1.5) -> list[dict]:
    """빈 칸이 먼저 보이고 글이 늦게 옴 (부품이 서로 다를 때 — 볼커 편 9:19 이름표 '기준금리'만 있고 숫자 19% 는 2~5초 뒤, 7:24 빈 각목):
    ① 숫자 글이 같은 줄기(위·아래) 이름표보다 lead 초 넘게 늦게 나옴 ② 글을 적는 판(gr_prop surf)이 떠 있는데 그 위 글이 lead 초 넘게 늦게 옴."""
    recs = scan.get("recs") or []
    items = qa.item_index(data)
    first: dict[tuple, tuple] = {}
    last: dict[tuple, float] = {}
    surf: dict[str, tuple] = {}
    for rc in recs:
        for g in rc.get("gl") or []:
            if g.get("id") and g.get("a", 1) >= 0.5:
                if (g["id"], g["s"]) not in first:
                    first[(g["id"], g["s"])] = (rc["t"], g["b"])
                last[(g["id"], g["s"])] = rc["t"]
        for r in rc.get("ra") or []:
            if r.get("surf") and r.get("id") and r["id"] not in surf:
                surf[r["id"]] = (rc["t"], r["b"])
    out = []
    by_beat: dict[int, list] = {}
    for (iid, s), (t, b) in first.items():
        by_beat.setdefault(int(iid.split(".")[0]), []).append((t, b, iid, s))
    for bi, gl in by_beat.items():
        for tn, bn, idn, sn in gl:
            if not re.search(r"\d", sn) or (items.get(idn) or {}).get("type") in ANIM_TEXT:
                continue
            cx, hn = (bn[0] + bn[2]) / 2, bn[3] - bn[1]
            best = None
            for tl, bl, idl, sl in gl:
                if idl == idn or re.search(r"\d", sl) or tn - tl < lead or last.get((idl, sl), 0) < tn:   # 이름표가 값이 나올 때도 떠 있어야
                    continue
                wl, hl = bl[2] - bl[0], bl[3] - bl[1]
                gap = max(bl[1] - bn[3], bn[1] - bl[3])
                if abs((bl[0] + bl[2]) / 2 - cx) < max(60, 0.5 * wl) and -0.2 * hn < gap < 1.6 * max(hn, hl) and (best is None or gap < best[0]):
                    best = (gap, tl, sl)
            if best:
                out.append({"kind": "빈 칸(값이 늦게)", "t0": round(best[1], 2), "t1": round(tn, 2), "beat": bi + 1, "a": best[2],
                            "b": f"'{sn}' 이 {tn - best[1]:.1f}초 늦게 — 칸·이름표와 값은 함께", "type": (items.get(idn) or {}).get("type")})
    for sid, (ts, sb) in surf.items():
        bi = int(sid.split(".")[0])
        for tl, bl, idl, sl in by_beat.get(bi, []):
            if idl != sid and _inter(bl, sb) > 0.5 * _area(bl) and tl - ts >= lead:
                out.append({"kind": "빈 판(글이 늦게)", "t0": round(ts, 2), "t1": round(tl, 2), "beat": bi + 1, "a": (items.get(sid) or {}).get("kind", "판"),
                            "b": f"위의 글 '{sl}' 이 {tl - ts:.1f}초 늦게", "type": "gr_prop"})
                break
    return sorted(out, key=lambda x: x["t0"])


def empty_boxes(scan: dict, data: dict, lead: float = 1.0, late: float = 1.5) -> list[dict]:
    """부품이 떴는데 글이 lead 초 넘게 늦게 옴(빈 상자) · 뜬 지 late 초 뒤에도 칸 속 줄이 2줄 넘게 비어 있음(줄이 늦게)."""
    recs = scan.get("recs") or []
    items = qa.item_index(data)
    drawn: dict[str, list[float]] = {}
    lines: dict[str, dict[float, int]] = {}
    for rc in recs:
        t = rc["t"]
        for d in rc.get("dr") or []:
            if d.get("id") and d.get("a", 1) >= 0.5:
                drawn.setdefault(d["id"], []).append(t)
        per: dict[str, set] = {}
        for g in rc.get("gl") or []:
            if g.get("id") and g.get("a", 1) >= 0.5:
                per.setdefault(g["id"], set()).add(g["s"])
        for k, v in per.items():
            lines.setdefault(k, {})[t] = len(v)
    out = []
    for iid, ts in drawn.items():
        it = items.get(iid) or {}
        if it.get("type") in NO_TEXT_OK or it.get("type") in ANIM_TEXT or it.get("cont") or iid not in lines:
            continue
        t_draw, lt = min(ts), lines[iid]
        t_text = min(lt)
        bi = int(iid.split(".")[0])
        if t_text - t_draw >= lead:
            out.append({"kind": "빈 상자", "t0": round(t_draw, 2), "t1": round(t_text, 2), "beat": bi + 1, "a": it.get("type"),
                        "b": f"글이 {t_text - t_draw:.1f}초 늦게 옴"})
            continue
        if it.get("type") in FILL_TEXT:                              # 처음엔 글이 있었어도 중간에 비면 잡음
            gone = [t for t in ts if t >= t_text and t not in lt and not any(a <= t < b for a, b in trans_windows(data))]
            out += [{"kind": "빈 상자", "t0": round(a, 2), "t1": round(b, 2), "beat": bi + 1, "a": it.get("type"), "b": f"글이 {b - a:.1f}초 동안 하나도 없음"}
                    for a, b in _runs(gone, recs[1]["t"] - recs[0]["t"] if len(recs) > 1 else 0.5) if b - a > lead]
            continue
        n_max = max(lt.values())
        n_early = max([n for t, n in lt.items() if t <= t_draw + late] or [0])
        if n_max - n_early >= 2:
            t_full = min(t for t, n in lt.items() if n == n_max)
            out.append({"kind": "줄이 늦게 채워짐", "t0": round(t_draw, 2), "t1": round(t_full, 2), "beat": bi + 1, "a": it.get("type"),
                        "b": f"{n_early}줄 → {n_max}줄 ({t_full - t_draw:.1f}초 뒤)"})
    return sorted(out, key=lambda x: x["t0"])


# ---------------------------------------------------------------- 4.1 수치
def _clip_item(it: dict) -> bool:
    return bool(it.get("clip")) or any((ch or {}).get("clip") for _, ch in (it.get("src") or []) if isinstance(ch, dict))


def screen_stats(scan: dict, data: dict) -> dict:
    """빈 칸(장면별 평균) · 화면 가득 진짜 자료 · 움직이는 옛 영상(앞) · 손글씨 최소 크기."""
    samples, recs = scan.get("samples") or [], scan.get("recs") or []
    pw, ph = scan.get("panel") or (1920, 880)
    area = pw * ph
    items = qa.item_index(data)
    beats = data["beats"]
    flat_b: dict[int, list[float]] = {}
    for s in samples:
        if "flat" in s:
            flat_b.setdefault(beat_at(data, s["t"]), []).append(s["flat"])
    per_beat = {i: sum(v) / len(v) for i, v in flat_b.items() if v}
    full = film = 0
    hand: dict[tuple, list] = {}
    real = set(qa.MEDIA) | {"gr_depth"}
    for rc in recs:
        a_ok = {d["id"]: d.get("a", 1) for d in rc.get("dr") or [] if d.get("id")}
        best_media, best_film = 0.0, 0.0
        for r in rc.get("ra") or []:
            if r.get("k") != "m" or not r.get("id"):
                continue
            it = items.get(r["id"]) or {}
            if a_ok.get(r["id"], 0) < 0.5:
                continue
            b = [max(0, r["b"][0]), max(0, r["b"][1]), min(pw, r["b"][2]), min(ph, r["b"][3])]
            frac = _area(b) / area if b[2] > b[0] and b[3] > b[1] else 0.0
            if it.get("media") is False or float(it.get("alpha", 1)) < 0.5:      # 옅게 깐 배경 사진은 진짜 자료로 안 셈 (4.4 땜질 금지)
                continue
            if it.get("type") in real or _clip_item(it):
                best_media = max(best_media, frac)
            if _clip_item(it):
                best_film = max(best_film, frac)
        full += best_media >= BAR["full_area"]
        film += best_film >= BAR["film_area"]
        for g in rc.get("gl") or []:
            if HAND.search(g.get("f", "")) and g.get("a", 1) >= 0.6 and g.get("id"):
                hand.setdefault((g["id"], g["s"]), []).append(g["px"])
    n = max(1, len(recs))
    over = sorted(((i, v) for i, v in per_beat.items() if v > BAR["flat_beat"]), key=lambda x: -x[1])
    return {"flat_mean": round(sum(per_beat.values()) / max(1, len(per_beat)), 3), "flat_over": over, "beats": len(beats),
            "full_media": round(full / n, 3), "film": round(film / n, 3),
            "hand_min": min(sorted(v)[len(v) // 2] for v in hand.values()) if hand else None}   # 손글씨 한 줄마다 가운데 값 → 가장 작은 줄


def cards(data: dict) -> int:
    """원문 카드(직독직해 gr_dual) 장 수 — 앞 비트에서 이어지는 것(cont)은 한 장."""
    return sum(1 for b in data["beats"] for it in (b.get("vis") or {}).get("items") or [] if it.get("type") == "gr_dual" and not it.get("cont"))


def people(data: dict) -> dict:
    """만화 인물·군중 그림·마스코트 개수 (새 편 금지)."""
    out = {}
    for b in data["beats"]:
        for it in (b.get("vis") or {}).get("items") or []:
            if it.get("type") in PEOPLE and not it.get("cont"):
                out[it["type"]] = out.get(it["type"], 0) + 1
    if data.get("mascot", True):
        out["마스코트"] = 1
    return out


def breaths(data: dict) -> dict:
    """내레이션이 물러나는 곳(비트 사이 말 없는 시간 4초+) 목록과 가장 긴 공백."""
    beats = data["beats"]
    gaps = []
    spans = [(b["t0"] + b["say_span"][0], b["t0"] + b["say_span"][1]) for b in beats if b.get("say_span")]   # 말 구간 (절대 시각)
    for (_, a), (c, _) in zip(spans, spans[1:]):
        if c - a >= BAR["breath"][0]:
            gaps.append((round(a, 1), round(c - a, 1)))
    total = float(data["total"])
    pts = [0.0] + [a for a, _ in gaps] + [total]
    return {"list": gaps, "gap": round(max(b - a for a, b in zip(pts, pts[1:]))), "known": any(b.get("say_span") for b in beats)}


def peak(data: dict, ep: dict) -> dict | None:
    """정점: 에피소드 peak=[첫 비트 키, 끝 비트 키] 또는 비트 peak=True. 길이와 그 안·바로 앞의 정적(음악 'stop')."""
    beats = data["beats"]
    idx = [i for i, b in enumerate(beats) if b.get("peak")]
    pk = ep.get("peak")
    if pk and not idx:
        keys = [b.get("k") for b in beats]
        if pk[0] in keys and pk[-1] in keys:
            idx = list(range(keys.index(pk[0]), len(keys) - keys[::-1].index(pk[-1])))   # 끝 키의 마지막 컷까지 (샷 시간표)
    if not idx:
        return None
    t0, t1 = beats[idx[0]]["t0"], beats[idx[-1]]["t1"]
    stops = [s for s in data.get("plan") or [] if s.get("kind") == "stop" and t0 - 3 <= float(s.get("t0", s.get("t", -99))) <= t1]
    return {"t0": t0, "t1": t1, "len": round(t1 - t0, 1), "stop": bool(stops)}


def strongest(data: dict, scan: dict | None) -> float | None:
    """가장 센 진짜 자료가 처음 나오는 시각: 실제 녹음(비트 tape) 또는 화면 가득 옛 영상·사진(검사 기록)."""
    ts = [b["t0"] + float((b.get("tape") or {}).get("at", 0.4)) for b in data["beats"] if b.get("tape")]
    if scan:
        pw, ph = scan.get("panel") or (1920, 880)
        items = qa.item_index(data)
        for rc in scan.get("recs") or []:
            if any(r.get("k") == "m" and _clip_item(items.get(r.get("id")) or {}) and _area(r["b"]) >= BAR["full_area"] * pw * ph
                   for r in rc.get("ra") or []):
                ts.append(rc["t"])
                break
    return min(ts) if ts else None


def planned_strongest(data: dict) -> float | None:
    """화면 검사(scan) 전 어림 (2026-12-20 topcap — 귀로 확인한 녹음이 없는 편): 화면 계획(비트 vis)에 실제로 그릴 조각 가운데
    '화면 가득'(패널의 절반 넘게)·또렷한(불투명도 0.5+) 옛 영상이 처음 나오는 시각. 비트 메모 글은 세지 않음(조각만) ·
    조각 시각이 낱말(cue)이면 목소리 전엔 몰라 뺌. 화면 검사 기록이 생기면 strongest() 가 그 기록으로 다시 잼."""
    _, _, pw, ph = qa._layout(data.get("size") or (1080, 1920))["panel"]
    ts = []
    for b in data["beats"]:
        for it in (b.get("vis") or {}).get("items") or []:
            t = it.get("t", 0)
            if (_clip_item(it) and isinstance(t, (int, float)) and float(it.get("alpha", 1)) >= 0.5
                    and float(it.get("w") or 0) * float(it.get("h") or 0) >= BAR["full_area"] * pw * ph):
                ts.append(float(b["t0"]) + float(t))
    return min(ts) if ts else None


def chapters(desc: str) -> list[tuple[int, str]]:
    out = []
    for line in (desc or "").splitlines():
        m = re.match(r"\s*(?:(\d{1,2}):)?(\d{1,2}):(\d{2})\s+(\S.*)", line)
        if m:
            out.append((int(m.group(1) or 0) * 3600 + int(m.group(2)) * 60 + int(m.group(3)), m.group(4)))
    return out


def thumb_lines(ep: dict) -> tuple[int, float] | None:
    """썸네일 글 줄 수 · 168px 로 줄였을 때 가장 작은 글자 높이.
    글자 크기는 그리는 화면 기준 → 가로 롱폼은 1920 으로 그려 1280 으로 줄이므로 168/1920 (예전엔 늘 168/1280 이라 1.5배 크게 셈, 2026-12-22)."""
    tt = retention.thumb_texts(ep)
    if not tt:
        return None
    n, rows = 0, []                                                # 한 줄에 나란히 놓은 낱말들(색·크기만 다름)은 한 줄로 셈 — 전엔 조각 수를 줄 수로 세어 두 줄짜리가 5줄로 찍힘 (2026-12-24)
    for s, size, y in sorted(retention.thumb_places(ep), key=lambda x: -x[1]):
        k = len([x for x in re.split(r"\n|\|", s) if x.strip()]) or 1
        if k == 1 and y is not None:
            a, b = y - size / 2, y + size / 2
            if any(min(b, d) - max(a, c) >= 0.6 * size for c, d in rows):
                continue
            rows.append((a, b))
        n += k
    w, h = (ep.get("size") or [1280, 720])[:2]
    return n, round(min(size for _, size in tt) * 168 / (w if w > h else 1280), 1)


SHOT_ROWS = ("만화 인물", "몰아치기(한 문장에 그림 3개+)", "붙들기(한 그림에 문장 3개+)", "롱테이크(20초+ 한 장면)", "같은 넘김 소리")   # 목소리 전에도 잴 수 있는 연출 줄


def _speech(data: dict) -> list[tuple[float, float]]:
    """말 구간 (절대 시각, 이어진 것은 합침)."""
    sp = sorted((b["t0"] + b["say_span"][0], b["t0"] + b["say_span"][1]) for b in data["beats"] if b.get("say_span"))
    out = []
    for a, c in sp:
        if out and a <= out[-1][1] + 0.05:
            out[-1] = (out[-1][0], max(out[-1][1], c))
        else:
            out.append((a, c))
    return out


def shot_list(data: dict, look: str | None = None) -> list[dict]:
    """그림 비트 → 샷 (그림이 실제로 바뀌는 곳마다 하나: 새 그림판이거나 다른 그림판으로 돌아옴. 붙들기·같은 그림판은 한 샷).
    샷마다 시작·길이·넘김(trans, 화면에 보이는 것)·넘김 소리·문장 수·말 끝에서 컷까지(gap, 말 중간이면 None)."""
    from .paper import TRANS_SFX, _MINT_TRANS
    beats, total = data["beats"], float(data["total"])
    look = look or data.get("look")
    sfxmap = _MINT_TRANS if look == "mint" else TRANS_SFX
    speech = _speech(data)
    out = []
    for r, b in enumerate(beats):
        if r and b.get("gs") == beats[r - 1].get("gs"):
            out[-1]["sent"].add(b.get("of", r))
            continue
        t = b["t0"]
        tr = (b["vis"].get("trans") or "slide") if r and b.get("gs") == t else "cut"
        inside = any(a + 0.05 < t < c - 0.05 for a, c in speech)
        last = max([c for a, c in speech if c <= t + 0.05] or [None]) if speech and not inside else None
        out.append({"t": t, "trans": tr if r else "-", "sfx": [e["type"] for e in sfxmap.get(tr, [])] if r and b["vis"].get("trans_sfx") is not False else [],   # trans_sfx=False = 넘김 소리를 끈 곳
                    "sent": {b.get("of", r)}, "gap": None if inside or last is None else round(t - last, 2), "mid": inside,
                    "label": b["vis"].get("shot") or b["vis"].get("label") or "", "r": r})
    for k, s in enumerate(out):
        s["len"] = round((out[k + 1]["t"] if k + 1 < len(out) else total) - s["t"], 2)
        s["n_sent"] = len(s.pop("sent"))
    return out


def shot_stats(data: dict, look: str | None = None) -> dict:
    """연출 수치: 컷 길이 분포 · 몰아치기(한 문장에 그림 3개+) · 붙들기(한 그림에 문장 3개+) · 롱테이크 · 말 끝→컷 간격 · 같은 넘김 소리."""
    sh = shot_list(data, look)
    lens = sorted(s["len"] for s in sh)
    q = lambda p: lens[min(len(lens) - 1, int(p * len(lens)))] if lens else 0.0          # noqa: E731
    per = {}                                                      # 문장마다 몇 그림에 걸쳤나
    sent = retention.sentences(data)
    starts = [s["t"] for s in sh] + [float(data["total"])]
    for k, b in enumerate(sent):
        n = sum(1 for j in range(len(sh)) if starts[j] < b["t1"] - 1e-6 and starts[j + 1] > b["t0"] + 1e-6)
        per[k] = n
    gaps = [s["gap"] for s in sh[1:] if s["gap"] is not None]
    mech = sum(1 for g in gaps if 0.2 <= g <= 0.6)
    snd = {}
    for s in sh[1:]:
        for x in set(s["sfx"]):
            snd[x] = snd.get(x, 0) + 1
    top = max(snd.items(), key=lambda kv: kv[1]) if snd else ("", 0)
    return {"n": len(sh), "median": q(0.5), "p10": q(0.1), "p90": q(0.9), "max": lens[-1] if lens else 0.0,
            "rush": sum(1 for n in per.values() if n >= 3), "hold": sum(1 for s in sh if s["n_sent"] >= 3),
            "long": sum(1 for s in sh if s["len"] >= BAR["long_take"]), "cuts": len(sh) - 1,
            "mid": sum(1 for s in sh[1:] if s["mid"]), "gap_mean": round(sum(gaps) / len(gaps), 2) if gaps else None,
            "mech": round(mech / len(gaps), 2) if gaps else 0.0, "sfx_top": top[0], "sfx_n": top[1],
            "sfx_share": round(top[1] / max(1, len(sh) - 1), 2), "shots": sh}


def print_shots(data: dict, look: str | None = None) -> None:
    """샷 표: 시작 · 길이 · 넘김 · 소리 · 문장 수 · 말 끝→컷 (말 중간 컷은 '말 중')."""
    st = shot_stats(data, look)
    print(f"샷 {st['n']}개 · 길이 가운데 {st['median']:.1f}초 (10% {st['p10']:.1f} · 90% {st['p90']:.1f} · 가장 긴 {st['max']:.1f}) · "
          f"몰아치기 {st['rush']} · 붙들기 {st['hold']} · 롱테이크 {st['long']} · 말 중간 컷 {st['mid']}/{st['cuts']}")
    for s in st["shots"]:
        gap = "말 중" if s["mid"] else ("" if s["gap"] is None else f"+{s['gap']:.2f}")
        print(f"  {_mmss(s['t'])} {s['len']:5.1f}초  {s['trans']:<9} {'·'.join(s['sfx']) or '-':<16} 문장 {s['n_sent']}  {gap:<6} {s['label']}")


def scorecard(data: dict, ep: dict, scan: dict | None = None, audio: dict | None = None, overlaps: int | None = None,
              stills: int | None = None, rich: float | None = None) -> dict:
    """4.1 합격선 표 → {'rows': [(부분, 기준, 값, 목표, ok)], 'fails': [...]}. ok: True 통과 · False 미달 · None 사람이 봄/아직 못 잼."""
    R = {**BAR, **(ep.get("bar_rules") or {})}
    rows = []

    def row(part, name, val, goal, ok):
        rows.append((part, name, val, goal, ok))

    if scan:
        ss = screen_stats(scan, data)
        row("영상미", "장면마다 빈 칸", f"평균 {ss['flat_mean']:.0%}, 넘는 장면 {len(ss['flat_over'])}/{ss['beats']}", f"≤ {R['flat_beat']:.0%}",
            not ss["flat_over"])
        row("영상미", "화면 가득 진짜 자료", f"{ss['full_media']:.0%}", f"≥ {R['full_media']:.0%}", ss["full_media"] >= R["full_media"])
        row("영상미", "움직이는 옛 영상(앞)", f"{ss['film']:.0%}", f"≥ {R['film']:.0%}", ss["film"] >= R["film"])
        hm = ss["hand_min"]
        row("영상미", "손글씨 크기", "없음" if hm is None else f"최소 {hm:.0f}px", f"≥ {R['min_px']}px", hm is None or hm >= R["min_px"])
    else:
        row("영상미", "빈 칸·진짜 자료·옛 영상", "화면 검사 때 잼", "", None)
    if scan:                                                        # 겉모습 (2026-12-31, look.py · docs/화면법.md): bar "4.2" 편만 막고 그 전 편은 값만 보임
        from . import look
        v42 = str(ep.get("bar", "")) >= "4.2"
        lk = look.from_samples(scan.get("samples") or [])
        if lk:
            row("영상미", "5초 뒤 새 판(한 장면 오래)", f"{lk['new']:.0%} (같은 장면 길이 가운데 {lk['run']:.0f}초, 가장 긴 {lk['longest']:.0f}초)",
                f"≤ {R['new_plate']:.0%}", lk["new"] <= R["new_plate"] if v42 else None)
        ec = look.echo(scan, data)
        row("영상미", "말을 받아 적은 큰 글", f"{ec['share']:.0%} ({len(ec['list'])}줄" + (f": {ec['list'][0][1][:18]}…" if ec["list"] else "") + ")",
            f"≤ {R['echo']:.0%}", ec["share"] <= R["echo"] if v42 else None)
    nc = cards(data)
    row("영상미", "원문 카드", f"{nc}장", f"≤ {R['cards']}", nc <= R["cards"])
    pp = people(data)
    row("영상미", "만화 인물", "없음" if not pp else f"{sum(pp.values())}조각 ({', '.join(f'{k} {v}' for k, v in pp.items())})", "0 (사람은 진짜 자료로만)", not pp)
    me = retention.viewer_share(data)
    lp = retention.loop_stats(data)
    if lp is None:
        row("대본", "시청자 몫(내 돈·한국)", f"{me['share']:.0%}" + ("" if me["tagged"] else " (낱말로 어림 — 비트에 me=True)"), f"≥ {R['me']:.0%}",
            me["share"] >= R["me"])
    else:
        lo, hi = R["me_band"]
        row("대본", "시청자 몫(내 돈·한국)", f"{me['share']:.0%}" + ("" if me["tagged"] else " (낱말로 어림 — 비트에 me=True)"),
            f"≤ {hi:.0%}", lo <= me["share"] <= hi)
    row("대본", "'지금으로' 다리 공백", f"{me['gap'] / 60:.1f}분 ({_mmss(me['gap_at'][0])}–{_mmss(me['gap_at'][1])})", "참고 (채우려고 끼우지 않음)", None)
    ds = retention.date_stats(data)
    row("대본", "날짜 (30초당)", f"{ds['per30']:.1f}개 (모두 {ds['n']}, 가장 빽빽한 30초 {ds['worst']}개 {_mmss(ds['worst_at'])}, 날짜로 시작하는 비트 {ds['starts']})",
        f"≤ {R['dates']:.0f}", ds["per30"] <= R["dates"])
    asks = sorted(retention.viewer_asks(data))
    total = float(data["total"])
    if lp is None:
        g, a, b = retention._gaps(asks, 0.0, total)
        row("대본", "시청자 질문 공백", f"{g / 60:.1f}분 ({_mmss(a)}–{_mmss(b)}, 인용 속 '?' 뺌)", f"≤ {R['ask_gap'] / 60:.0f}분", g <= R["ask_gap"])
    else:
        row("대본", "궁금증 고리 공백", f"{lp['gap'] / 60:.1f}분 ({_mmss(lp['gap_at'][0])}–{_mmss(lp['gap_at'][1])}, 고리 {lp['n']}개"
            + (f", 안 풀림 {lp['open']}" if lp["open"] else "") + ")", f"≤ {R['loop_gap'] / 60:.0f}분", lp["gap"] <= R["loop_gap"] and not lp["open"])
    row("대본", "한 주장에 증거", "사람이 봄", "≤ 3", None)
    pk = peak(data, ep)
    row("연출", "정점 길이", "표시 없음 (ep['peak'] = [첫 비트, 끝 비트])" if not pk else f"{pk['len']:.0f}초 ({_mmss(pk['t0'])}–{_mmss(pk['t1'])})",
        f"≥ {R['peak']:.0f}초", bool(pk) and pk["len"] >= R["peak"])
    row("연출", "정점 앞 정적→쾅", "정점 없음" if not pk else ("있음" if pk["stop"] else "없음"), "있음", bool(pk) and pk["stop"])
    br = breaths(data)
    if br["known"]:
        row("연출", "숨 쉬는 곳(4초+ 말 없음)", f"{len(br['list'])}곳, 가장 긴 공백 {br['gap'] / 60:.1f}분", f"3분마다", br["gap"] <= R["breath_gap"])
    else:
        row("연출", "숨 쉬는 곳", "목소리 뒤에 잼", "3분마다", None)
    if audio and audio.get("lra") is not None:
        row("연출", "음량 폭", f"{audio['lra']:.1f} LU", f"≥ {R['lra']:.0f} LU", audio["lra"] >= R["lra"])
    else:
        row("연출", "음량 폭", "완성 mp4 에서 잼 (python -m shorts.motion.qa <mp4>)", f"≥ {R['lra']:.0f} LU", None)
    amb = qa.ambient_share(data)
    row("연출", "장소 소리", f"{amb:.0%}", f"≥ {R['amb']:.0%}", amb >= R["amb"])
    sh = shot_stats(data, ep.get("look"))                          # 샷 시간표 (2026-12-19): 완급 · 넘김
    row("연출", "몰아치기(한 문장에 그림 3개+)", f"{sh['rush']}곳 (샷 {sh['n']}개, 길이 가운데 {sh['median']:.1f}초)", f"≥ {R['rush']}곳", sh["rush"] >= R["rush"])
    row("연출", "붙들기(한 그림에 문장 3개+)", f"{sh['hold']}곳", f"≥ {R['hold']}곳", sh["hold"] >= R["hold"])
    row("연출", "롱테이크(20초+ 한 장면)", f"{sh['long']}곳 (가장 긴 {sh['max']:.0f}초)", "1곳+", sh["long"] >= 1)
    if sh["gap_mean"] is not None:
        row("연출", "말 끝→컷 간격", f"0.2~0.6초에 {sh['mech']:.0%} (평균 {sh['gap_mean']:.2f}초, 말 중간 컷 {sh['mid']})", f"≤ {R['same_gap']:.0%}",
            sh["mech"] <= R["same_gap"])
    row("연출", "같은 넘김 소리", f"{sh['sfx_top'] or '없음'} {sh['sfx_n']}번 ({sh['sfx_share']:.0%})", f"≤ {R['same_sfx']:.0%}", sh["sfx_share"] <= R["same_sfx"])
    st = strongest(data, scan)
    plan = planned_strongest(data) if st is None and not scan else None      # 화면 검사 전: 화면 계획 속 화면 가득 옛 영상 (렌더 전 검사에서 다시 잼)
    st = st if plan is None else plan
    if st is None and scan is None:     # 목소리·렌더 전(대본 검사)이고 화면 계획에도 없으면 판정하지 않음 — 렌더 검사 기록으로 잼
        row("흡인력", "가장 센 진짜 자료", "렌더에서 잼 (대본에 녹음 tape 없음 — 화면 가득 옛 영상은 검사 기록으로)", f"≤ 0:{R['strong']:02.0f}", None)
    else:
        row("흡인력", "가장 센 진짜 자료", "없음" if st is None else _mmss(st) + (" (화면 계획: 화면 가득 옛 영상, 화면 검사에서 다시 잼)" if plan is not None else ""),
            f"≤ 0:{R['strong']:02.0f}", st is not None and st <= R["strong"])
    tl = thumb_lines(ep)
    row("흡인력", "썸네일 글", "설정 없음" if not tl else f"{tl[0]}줄, 168px 에서 글자 {tl[1]:.0f}px", f"≤ {R['thumb_lines']}줄 · ≥ {R['thumb_168']:.0f}px",
        bool(tl) and tl[0] <= R["thumb_lines"] and tl[1] >= R["thumb_168"])
    kw = [w for w in (ep.get("keywords") or []) + (ep.get("hero") or []) if w]
    title = ep.get("yt_title", "")
    hit = [w for w in kw if w in title]
    row("흡인력", "제목 검색어", ", ".join(hit) if hit else f"없음 (후보: {', '.join(kw[:4])})", "1개+", bool(hit))
    ch = chapters(ep.get("desc", ""))
    ok_ch = len(ch) >= R["chapters"] and ch[0][0] == 0 and all(b2[0] - b1[0] >= 10 for b1, b2 in zip(ch, ch[1:]))
    row("흡인력", "설명란 챕터", f"{len(ch)}개", f"{R['chapters']}개+, 0:00 시작", ok_ch)
    row("흡인력", "쇼츠 3편", "사람이 봄", "3편", None)
    if stills is not None:
        row("공통", "멈춤", f"{stills}곳", "0", stills == 0)
    if overlaps is not None:
        row("공통", "겹침·잘림·빈 상자", f"{overlaps}곳", "0", overlaps == 0)
    if rich is not None:
        row("공통", "풍성함", f"{rich:.2f}", "≥ 3.5", rich >= 3.5)
    waive = ep.get("bar_waive") or {}                               # {기준 이름: 까닭} 못 맞춘 것을 알고 넘어감: 표에는 그대로 ✗ + 까닭, 렌더만 막지 않음 (전달할 때 사용자에게 먼저 말할 것)
    return {"rows": rows, "fails": [r for r in rows if r[4] is False and r[1] not in waive], "waived": {r[1]: waive[r[1]] for r in rows if r[4] is False and r[1] in waive}}


def on(ep: dict | None) -> bool:
    """4.1 표를 막는 기준으로 쓸지: 에피소드 bar='4.1' (4편부터). 그 밖의 지폐 판 편은 표만 보여 줌."""
    return bool(ep) and str(ep.get("bar", "")) in ("4.1", "4.2")     # 4.2 = 4.1 + 겉모습 두 줄(5초 뒤 새 판 · 말을 받아 적은 큰 글)


def print_card(card: dict) -> None:
    print("   ── 4.1 합격선 ──")
    for part, name, val, goal, ok in card["rows"]:
        mark = "✓" if ok else ("–" if ok is None else "✗")
        print(f"   {mark} [{part}] {name}: {val}" + (f"  (기준 {goal})" if goal else ""))
    for name, why in (card.get("waived") or {}).items():
        print(f"   ✗ 못 맞춘 채 넘어감 — {name}: {why}")
    print(f"   4.1 미달 {len(card['fails']) + len(card.get('waived') or {})}개" + (f" (그 가운데 까닭을 적고 넘어간 것 {len(card['waived'])}개)" if card.get("waived") else ""))


def print_issues(found: list[dict], limit: int = 40) -> None:
    for f in found[:limit]:
        print(f"   ✗ {f['kind']:12s} {_mmss(f['t0'])}~{_mmss(f['t1'])} 비트 {f['beat']}  '{str(f['a'])[:30]}' {f['b']}" + (f" ({f['n']}번)" if f.get('n', 1) > 1 else ""))
    if len(found) > limit:
        print(f"   … 그 밖 {len(found) - limit}곳")
