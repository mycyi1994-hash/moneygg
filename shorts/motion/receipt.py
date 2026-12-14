"""'영수증' 경제 채널: 돈 계산을 영수증 프린터로 출력하는 1분 쇼츠 (web/scenes/rc.js).

화면: 진한 초록 계산대 · 상단 제목 2줄 · 가운데 프린터에서 영수증이 '지이익' 출력 · 하단 자막
소리: hype.py 'receipt' (98bpm 장조 칠합) + 프린터·계산대·도장 효과음. 훅 규칙은 new_s.check_hooks 로 검사.

비트 = 영수증 한 장(또는 두 장). 줄 종류: head meta dash row total big bar gap q check text
    beat(9.0, caps, paper(head("월급 명세"), dash(), row("국민연금", 313020, mode="neg", c="red"), ...), keep=False)

    python -m shorts receipt salary            # 영상 → output/receipt/
    python -m shorts receipt salary --preview  # 검수 PNG
"""

from __future__ import annotations

import re
from pathlib import Path

from .new_s import check_hooks

# 줄마다 인쇄에 걸리는 시간(초) — 자동 시각 배정용
STEP = {"head": 0.12, "meta": 0.1, "dash": 0.06, "row": 0.55, "total": 0.5, "big": 0.25, "bar": 0.1,
        "gap": 0.03, "q": 0.3, "check": 0.45, "text": 0.3}


# ---------------------------------------------------------------- 줄 만들기
def head(s, **kw): return {"t": "head", "s": s, **kw}
def meta(s, **kw): return {"t": "meta", "s": s, **kw}
def dash(**kw): return {"t": "dash", **kw}
def gap(h=20): return {"t": "gap", "h": h}
def bar(s="", **kw): return {"t": "bar", "s": s, **kw}
def text(s, **kw): return {"t": "text", "s": s, **kw}
def q(s, **kw): return {"t": "q", "s": s, **kw}
def check(k, s, **kw): return {"t": "check", "k": k, "s": s, **kw}
def row(label, v, **kw): return {"t": "row", "l": label, "v": v, **kw}
def total(label, v, **kw): return {"t": "total", "l": label, "v": v, **kw}
def big(v, **kw): return {"t": "big", "v": v, **kw}


def paper(*lines, x=540, w=820, **kw) -> dict:
    return {"x": x, "w": w, "lines": [dict(ln) for ln in lines], **kw}


def pair(a: list, b: list) -> list[dict]:
    """영수증 두 장 나란히 (오른쪽 아래 유튜브 버튼 자리를 피하려고 바닥 990 까지만)."""
    return [paper(*a, x=296, w=456, maxB=1100), paper(*b, x=784, w=456, maxB=1100)]


def beat(dur: float, cap, papers, hook: bool = False, keep: bool = False, start: float = 0.15,
         stagger: float | None = None, stamp: dict | None = None, **kw) -> dict:
    b = {"dur": float(dur), "papers": papers if isinstance(papers, list) else [papers], "hook": hook, "keep": keep,
         "start": start, "stagger": stagger, **kw}
    if isinstance(cap, (list, tuple)):
        b["caps"] = [list(c) for c in cap]
    elif cap:
        b["cap"] = cap
    if stamp:
        b["stamp"] = stamp
    return b


def hook(dur: float, cap, papers, **kw) -> dict:
    return beat(dur, cap, papers, hook=True, **kw)


def plain(s: str) -> str:
    return re.sub(r"[*^~]", "", s)


# ---------------------------------------------------------------- 시각 배정 + 효과음
def _assign(b: dict, prev: dict | None, first: bool) -> None:
    """줄마다 인쇄 시각(at) 을 매김. keep 이면 이전 영수증 줄은 이미 인쇄된 것으로."""
    if b["keep"] and prev:
        old = prev["papers"]
        for j, p in enumerate(b["papers"]):
            done = [{**ln, "at": -9} for ln in old[j]["lines"]]
            p["lines"] = done + p["lines"]
    for p in b["papers"]:
        t = b["start"]
        for ln in p["lines"]:
            if "at" in ln and ln["at"] is not None:
                continue
            if first:
                ln["at"] = -9
                continue
            ln["at"] = round(t, 3)
            st = STEP[ln["t"]]
            if ln["t"] == "row" and b.get("stagger"):
                st = b["stagger"]
            t += st


def _sfx(beats: list[dict], end: float) -> list[dict]:
    s: list[dict] = []
    for i, b in enumerate(beats):
        t0 = b["t0"]
        if i == 0:
            s.append({"t": 0.0, "type": "thud", "gain": 1.0})
        elif b.get("hook"):
            if t0 > 12:
                s.append({"t": round(t0 - 0.7, 3), "type": "riser", "dur": 0.7, "gain": 0.35})
            s.append({"t": t0, "type": "thud", "gain": 0.9})
        if i and not b.get("keep"):
            s.append({"t": t0, "type": "swoosh", "gain": 0.25})          # 찢어서 치우는 소리
        news = [ln for p in b["papers"] for ln in p["lines"] if ln["at"] >= 0]
        if news:
            a0, a1 = min(ln["at"] for ln in news), max(ln["at"] for ln in news) + 0.2
            s.append({"t": round(t0 + a0, 3), "type": "print", "dur": round(min(a1 - a0, 4.0), 2), "gain": 0.22})
        for ln in news:
            at = t0 + ln["at"]
            if ln["t"] == "row":
                s.append({"t": round(at, 3), "type": "tick", "gain": 0.45})
            if ln["t"] == "total":
                s.append({"t": round(at + 0.1, 3), "type": "kaching", "gain": 0.45})
            if ln["t"] == "big" and ln.get("count"):
                s.append({"t": round(at, 3), "type": "slot", "dur": ln["count"], "gain": 0.3})
            if ln["t"] == "check":
                s.append({"t": round(at, 3), "type": "pop", "gain": 0.4})
            if ln.get("circle") is not None:
                s.append({"t": round(t0 + ln["circle"], 3), "type": "swoosh", "dur": 0.3, "gain": 0.2})
        if b.get("stamp"):
            s.append({"t": round(t0 + b["stamp"]["at"], 3), "type": "stamp", "gain": 0.7})
        for at, _ in (b.get("caps") or [])[1:]:
            s.append({"t": round(t0 + at, 3), "type": "pop", "gain": 0.18})
    s.append({"t": end + 0.1, "type": "ding", "gain": 0.45})
    return s


def build(title: list[str], beats: list[dict], outro: dict, check: bool = True) -> dict:
    t, out, prev = 0.0, [], None
    for i, b in enumerate(beats + [outro]):
        b = {**b, "papers": [dict(p, lines=[dict(ln) for ln in p["lines"]]) for p in b["papers"]]}
        _assign(b, prev, first=(i == 0))
        b["t0"] = round(t, 3)
        t += b["dur"]
        b["t1"] = round(t, 3)
        out.append(b)
        prev = b
    end = out[-1]["t0"]
    total_ = round(t, 2)
    if check:
        check_hooks(out[:-1], end, total_)
    return {"title": list(title), "beats": out, "total": total_, "end": end, "sfx": _sfx(out, end)}


def at_of(b: dict, label: str) -> float:
    """비트 안에서 label 줄이 인쇄되는 시각 (자막을 그 줄에 맞출 때)."""
    t = b["start"]
    for ln in b["papers"][0]["lines"]:
        if ln.get("l") == label:
            return round(t, 2)
        t += b.get("stagger") or STEP[ln["t"]] if ln["t"] == "row" else STEP[ln["t"]]
    raise KeyError(label)


def srt(data: dict) -> str:
    def ts(x: float) -> str:
        ms = int(round(x * 1000))
        return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"
    rows, k = [], 1
    for b in data["beats"]:
        caps = b.get("caps") or ([[0, b["cap"]]] if b.get("cap") else [])
        for j, (a, s) in enumerate(caps):
            t1 = b["t0"] + caps[j + 1][0] if j + 1 < len(caps) else b["t1"]
            rows.append(f"{k}\n{ts(b['t0'] + a)} --> {ts(t1 - 0.02)}\n{plain(s)}\n")
            k += 1
    return "\n".join(rows)


# ================================================================ 월급 계산 (2026년 10월 기준)
# 근로자 몫: 국민연금 4.75%(9.5%의 절반, 기준소득월액 상한 659만원 '26.7~'27.6) · 건강보험 3.595%(7.19%의 절반)
#           장기요양 = 건강보험료 × 0.9448/7.19 · 고용보험 0.9%  (원 단위 10원 미만 버림)
# 소득세: 연말정산 방식 단순 계산 (1인 가구 · 비과세·추가 공제 없음 · 표준세액공제 13만원) + 지방소득세 10%
# 회사 몫: 국민연금·건강·장기요양 같은 금액 + 고용보험 1.15%(150인 미만) + 퇴직금 적립(연봉의 1/12), 산재보험 제외
NPS_RATE, NPS_CAP = 0.095, 6_590_000
HI_RATE, LTC_RATE, EI_RATE, EI_BOSS = 0.0719, 0.009448, 0.009, 0.0115
TAX_BR = [(14e6, .06, 0), (50e6, .15, 1.26e6), (88e6, .24, 5.76e6), (150e6, .35, 15.44e6), (300e6, .38, 19.94e6),
          (500e6, .40, 25.94e6), (1e9, .42, 35.94e6), (float("inf"), .45, 65.94e6)]


def _f10(x: float) -> int:
    return int(x // 10 * 10)


def pay(annual: float, nps_rate: float = NPS_RATE) -> dict:
    m = annual / 12
    np_ = _f10(min(m, NPS_CAP) * nps_rate / 2)
    hi = _f10(m * HI_RATE / 2)
    lt = _f10(hi * LTC_RATE / HI_RATE)
    ei = _f10(m * EI_RATE)
    ins = (np_ + hi + lt + ei) * 12
    g = annual
    if g <= 5e6:
        ded = g * 0.7
    elif g <= 15e6:
        ded = 3.5e6 + (g - 5e6) * 0.4
    elif g <= 45e6:
        ded = 7.5e6 + (g - 15e6) * 0.15
    elif g <= 1e8:
        ded = 12e6 + (g - 45e6) * 0.05
    else:
        ded = 14.75e6 + (g - 1e8) * 0.02
    base = g - min(ded, 2e7) - 1.5e6 - ins                       # 근로소득공제 · 본인 기본공제 · 4대보험 공제
    calc = next(base * r - k for lim, r, k in TAX_BR if base <= lim)
    credit = calc * 0.55 if calc <= 1.3e6 else 715_000 + (calc - 1.3e6) * 0.3
    if g <= 33e6:
        cap = 740_000
    elif g <= 70e6:
        cap = max(660_000, 740_000 - (g - 33e6) * 0.008)
    elif g <= 120e6:
        cap = max(500_000, 660_000 - (g - 70e6) / 2)
    else:
        cap = max(200_000, 500_000 - (g - 120e6) / 2)
    tax_y = max(0.0, calc - min(credit, cap) - 130_000)
    tax, loc = _f10(tax_y / 12), _f10(tax_y / 12 * 0.1)
    net = round(m) - (np_ + hi + lt + ei + tax + loc)
    boss = (np_ + hi + lt + _f10(m * EI_BOSS)) * 12 + annual / 12
    return dict(gross=round(m), nps=np_, hi=hi, ltc=lt, ei=ei, tax=tax, local=loc, net=net,
                net_y=net * 12, lost_y=annual - net * 12, ins_y=(np_ + hi + lt + ei) * 12, tax_y=(tax + loc) * 12,
                boss_y=boss, cost_y=annual + boss)


# ================================================================ 1편: 연봉 1억 실수령액
def salary() -> dict:
    P = pay(1e8)
    p5, p2 = pay(5e7), pay(2e8)
    ladder = [(3e7, "3천"), (5e7, "5천"), (7e7, "7천"), (1e8, "1억"), (1.5e8, "1.5억"), (2e8, "2억")]
    lad = [(name, pay(a)) for a, name in ladder]
    lost_pct = round(P["lost_y"] / 1e8 * 100)
    tax_x = (P["tax"] + P["local"]) / (p5["tax"] + p5["local"])
    net_x = p2["net"] / P["net"]
    nps33 = pay(1e8, 0.13)["nps"]
    more = nps33 - P["nps"]
    my_pct = round(P["net_y"] / P["cost_y"] * 100)
    assert abs(sum([P["net_y"], P["tax_y"], P["ins_y"], P["boss_y"]]) - P["cost_y"]) < 100

    b3 = beat(9.6, None, paper(
        head("월급 명세 영수증"), meta("연봉 1억 · 1인 가구 · 2026년"), dash(),
        row("월급", P["gross"], mode="num"), dash(),
        row("국민연금", P["nps"], mode="neg", c="red"),
        row("건강보험", P["hi"], mode="neg", c="red"),
        row("장기요양", P["ltc"], mode="neg", c="red"),
        row("고용보험", P["ei"], mode="neg", c="red"),
        row("소득세", P["tax"], mode="neg", c="red"),
        row("지방소득세", P["local"], mode="neg", c="red"),
        dash(), total("실수령", P["net"], mode="won", c="green"), bar("THANK YOU")), stagger=0.75)
    b3["caps"] = [[0, f"월급 *{P['gross'] / 1e4:,.0f}만원*에서 하나씩 빠진다"],
                  [at_of(b3, "국민연금"), f"국민연금 *{P['nps'] / 1e4:.0f}만*, 건강보험 *{P['hi'] / 1e4:.0f}만*"],
                  [at_of(b3, "소득세"), f"제일 큰 건 ~소득세 {P['tax'] / 1e4:.0f}만원~"],
                  [at_of(b3, "지방소득세") + 1.2, f"남는 건 *{P['net'] / 1e4:.0f}만원*"]]
    for ln in b3["papers"][0]["lines"]:
        if ln.get("l") == "소득세":
            ln["circle"] = at_of(b3, "소득세") + 0.3
            ln["cw"] = 200

    b5 = beat(6.6, None, paper(
        head("연봉별 실수령 영수증"), meta("월 실수령 · 떼이는 비율"), dash(),
        *[row(f"연봉 {n}", p["net"], r=f"{round(p['lost_y'] / (p['gross'] * 12) * 100)}%",
              **({"hl": 0} if n == "1억" else {})) for n, p in lad]), stagger=0.6)
    for ln in b5["papers"][0]["lines"]:
        if ln.get("l") == "연봉 1억":
            ln["hl"] = at_of(b5, "연봉 1억") + 0.2
    b5["caps"] = [[0, "연봉이 오를수록 *떼이는 비율*도 커진다"],
                  [at_of(b5, "연봉 2억") + 0.2, f"2억이면 ~{round(p2['lost_y'] / 2e8 * 100)}%~가 사라짐"]]

    b7 = beat(5.2, None, paper(
        head("국민연금 보험료율"), meta("근로자 + 회사 합계"), dash(),
        row("2025년", "9.0%"), row("2026년", "9.5%", hl=1.0), row("2027년", "10.0%"),
        row("2030년", "11.5%"), row("2033년", "13.0%", c="red")), stagger=0.5)
    b7["caps"] = [[0, "근데 국민연금은 *매년 오른다*"], [at_of(b7, "2033년") + 0.1, "2033년엔 ~13%~까지"]]
    for ln in b7["papers"][0]["lines"]:
        if ln.get("l") == "2033년":
            ln["circle"] = at_of(b7, "2033년") + 0.35
            ln["cw"] = 150

    beats = [
        hook(3.0, f"연봉 1억인데 통장엔 *월 {P['net'] / 1e4:.0f}만원*", paper(
            head("급여 영수증"), meta("2026년 · 연봉 1억원"), dash(),
            big(P["net"], l="이번 달 통장에 들어온 돈", sub=f"월급 *{P['gross'] / 1e4:,.0f}만원* 중", size=190))),
        hook(3.2, f"1년에 *{P['lost_y'] / 1e4:,.0f}만원*이 사라진다", paper(
            head("1년 동안 떼인 돈"), meta("세금 + 4대보험"), dash(),
            big(P["lost_y"], pre="-", c="red", count=0.7, size=170, sub=f"연봉의 *{lost_pct}%*"), gap(40)),
            start=0.0, stamp={"s": "증발", "at": 0.85, "x": 760, "y": 1130, "rot": -12, "size": 76}),
        hook(4.0, f"회사는 *{P['cost_y'] / 1e8:.0f}억 {P['cost_y'] % 1e8 / 1e4:,.0f}만원* 쓰는데\n내 통장엔 *{P['net_y'] / 1e4:,.0f}만원*",
             pair([head("회사 영수증", size=50), meta("나한테 쓴 돈", size=36), dash(),
                   big(P["cost_y"], size=88, count=0.8), gap(30), meta("연봉+4대보험+퇴직금", size=30)],
                  [head("내 영수증", size=50), meta("통장에 들어온 돈", size=36), dash(),
                   big(P["net_y"], size=88, count=0.8, c="green"), gap(30), meta("1년 실수령", size=30)]), start=0.0),
        b3,
        hook(4.4, f"연봉은 *2배*인데\n세금은 ~{tax_x:.1f}배~",
             pair([head("연봉 5천", size=54), meta("한 달 세금", size=36), dash(),
                   big(p5["tax"] + p5["local"], size=100), gap(30)],
                  [head("연봉 1억", size=54), meta("한 달 세금", size=36), dash(),
                   big(P["tax"] + P["local"], size=100, c="red", count=0.8), gap(30)]), start=0.0,
             stamp={"s": f"{tax_x:.1f}배", "at": 1.3, "x": 540, "y": 1250, "rot": -8, "size": 96}),
        b5,
        beat(3.8, f"연봉 2배 올려도 통장은 *{net_x:.2f}배*", paper(
            head("연봉 1억 → 2억"), dash(),
            big(round(net_x, 2), dec=2, unit="배", l="통장에 들어오는 돈은", c="blue", count=0.8, from_=1,
                sub="연봉은 *2배*인데", size=190), gap(30))),
        b7,
        hook(4.2, f"같은 월급인데 연금만 *월 {more / 1e4:.1f}만원* 더", paper(
            head("연봉 1억 · 국민연금 (월)"), meta("지금 상한액 기준"), dash(),
            row("지금 9.5%", P["nps"], mode="num"), row("2033년 13%", nps33, mode="num", c="red"), dash(),
            big(more, pre="+", mode="won", c="red", l="더 내는 돈", size=130, count=0.6,
                sub=f"1년이면 *{more * 12 / 1e4:.0f}만원*")), start=0.0, stagger=0.3),
        beat(4.8, [[0, f"회사가 쓴 돈 중 *내 통장엔 {my_pct}%*"], [2.6, "나머지는 세금·보험·퇴직금"]], paper(
            head(f"회사가 쓴 {P['cost_y'] / 1e8:.0f}억 {P['cost_y'] % 1e8 / 1e4:,.0f}만원"), meta("1년 · 어디로 갔나"), dash(),
            row("내 통장", P["net_y"], r=f"{my_pct}%", c="green", rc="green", hl=0.5),
            row("세금", P["tax_y"], r=f"{round(P['tax_y'] / P['cost_y'] * 100)}%"),
            row("4대보험(나)", P["ins_y"], r=f"{round(P['ins_y'] / P['cost_y'] * 100)}%"),
            row("회사 몫·퇴직금", P["boss_y"], r=f"{round(P['boss_y'] / P['cost_y'] * 100)}%")), stagger=0.4),
    ]
    for b in beats:                                   # 같은 big 값이 처음부터 보이도록 from_ 이름 정리
        for p in b["papers"]:
            for ln in p["lines"]:
                if "from_" in ln:
                    ln["from"] = ln.pop("from_")
    outro = beat(7.0, [[0, "너라면?"], [1.6, "댓글로 *A, B* 골라줘!"]], paper(
        head("Q. 너라면?", size=72), dash(),
        check("A", "연봉 1억 · 주5일 야근", c="red"), check("B", "연봉 7천 · 주4일 칼퇴", c="blue"), dash(),
        meta("자료: 국민연금공단·건강보험공단(2026)", size=30), meta("소득세법 · 1인 가구 단순 계산", size=30),
        bar("COMMENT A / B")), stagger=0.5)
    data = build(["연봉 1억 받으면", f"통장엔 *월 {P['net'] / 1e4:.0f}만원*"], beats, outro)

    yt_title = f"연봉 1억인데 1년에 {P['lost_y'] / 1e4:,.0f}만원이 사라진다"
    rows = "\n".join(f"- 연봉 {n}: 월 실수령 약 {p['net'] / 1e4:,.0f}만원 (떼이는 비율 {round(p['lost_y'] / (p['gross'] * 12) * 100)}%)"
                     for n, p in lad)
    desc = (
        f"연봉 1억 직장인의 월급 영수증. 월급 {P['gross']:,}원에서 국민연금 {P['nps']:,}원, 건강보험 {P['hi']:,}원, "
        f"장기요양 {P['ltc']:,}원, 고용보험 {P['ei']:,}원, 소득세 {P['tax']:,}원, 지방소득세 {P['local']:,}원이 빠지고 "
        f"통장에는 약 {P['net']:,}원이 들어옵니다. 1년이면 약 {P['lost_y'] / 1e4:,.0f}만원(연봉의 {lost_pct}%)이 세금과 4대보험으로 나갑니다.\n\n"
        f"연봉 1억 vs 주4일 연봉 7천? 댓글로 A, B 골라 주세요.\n\n"
        f"연봉별 월 실수령액 (2026년 기준 단순 계산)\n{rows}\n\n"
        "계산 기준과 자료\n"
        "- 국민연금 보험료율 9.5% (근로자 4.75%), 기준소득월액 상한 659만원 (2026.7~2027.6, 보건복지부). 2027년 10%부터 매년 0.5%p 올라 2033년 13%\n"
        "- 건강보험료율 7.19% (근로자 3.595%), 장기요양보험료율 0.9448% (국민건강보험공단, 2026년)\n"
        "- 고용보험 근로자 0.9%, 회사 0.9% + 0.25% (150인 미만 기업)\n"
        "- 소득세: 1인 가구, 비과세 수당과 추가 공제 없음, 근로소득공제·기본공제·근로소득세액공제·표준세액공제만 넣은 연말정산 방식 계산 + 지방소득세 10%. "
        "실제 매달 원천징수(간이세액표)와 연말정산 결과는 부양가족·비과세 식대·카드 사용 등에 따라 달라집니다\n"
        "- 회사가 쓰는 돈: 연봉 + 회사 몫 4대보험(산재보험 제외) + 퇴직금 적립(연봉의 12분의 1)\n"
        f"- 2033년 국민연금 추가 부담은 지금 상한액(659만원) 그대로라고 가정한 값 (월 {more:,}원)\n"
        "- 투자·세무 조언이 아닙니다\n\n"
        "#shorts #연봉1억 #실수령액 #월급 #세금 #4대보험 #국민연금 #직장인"
    )
    return {"key": "salary", "file": "R01_연봉1억_실수령_영수증", "yt_title": yt_title, "desc": desc, "data": data,
            "mood": "receipt"}


EPISODES = {"salary": salary}


def make(key: str, out_dir: Path, preview: bool = False, times=None) -> dict:
    from .render import preview as _preview, render as _render
    ep = EPISODES[key]()
    data = ep["data"]
    out_dir.mkdir(parents=True, exist_ok=True)
    res = {"total": data["total"]}
    if preview:
        ts = times or [round(b["t0"] + min(2.5, (b["t1"] - b["t0"]) * 0.8), 2) for b in data["beats"]]
        res["png"] = _preview("rc", data, [0.0] + ts, out_dir / "preview" / key)
        return res
    mp4 = _render("rc", data, out_dir / f"{ep['file']}.mp4", mood=ep["mood"])
    (out_dir / f"{ep['file']}.srt").write_text(srt(data), encoding="utf-8")
    (out_dir / f"{ep['yt_title']}.txt").write_text(ep["desc"] + "\n", encoding="utf-8")
    res.update(mp4=mp4, srt=str(out_dir / f"{ep['file']}.srt"), txt=str(out_dir / f"{ep['yt_title']}.txt"))
    return res
