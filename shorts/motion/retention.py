"""8.5 행동강령 v2 (2026-11-09) — 대본·썸네일 단계 자동 검사 (롱폼·실사 다큐 새 편의 기본값).

사용자: "이탈을 최소화하고 확 끌리게, 모든 항목을 8.5 이상으로" → 미주일기 레퍼런스 6인 패널 평가
(docs/레퍼런스_미주일기_분석.md 8~9절)를 숫자 기준으로 바꾼 것. 어기면 목소리를 만들기 전·렌더 전에 멈춤.
v2 = 사용자 "행동강령 자체를 피드백해봐" 반영: v1 은 완성 8편을 전부 막았음(30초 맥박·숫자 6개) → 근거가 분명한 것만 막고
밀도 규칙은 경고로, 밀도 문제가 같은 30초에 두 가지 이상 겹치거나 아주 심할 때만 막음. 이야기 구조(주장·추락·반전)를 확인함.

막음 (problems)
  첫 30초   가장 센 숫자 3초 안 · 약속 낱말(ep['promise']) 30초 안 · 첫 질문 60초 안
  이야기    ep['story'] = {"claim": 주장 한 문장, "words": [주제 낱말 1~3], "fall": 추락 비트 번호, "turn": '그런데' 비트 번호}
            주제 낱말은 60초 안에 깔고 마지막 2분에 회수 · 추락은 전체의 35~55% · 반전은 추락 뒤 마지막 40% 안
  유지      질문·열린 고리 사이 5분 이하 · 사람(ep['hero'] 이름 + 대명사 '그는…', 비트 hero=True) 공백 3분 이하 ·
            복합 위험 = 같은 30초에 [맥박 없음 · 용어 과밀 · 숫자 연타] 중 두 가지 이상 · 아주 심함 = 맥박 공백 120초+, 용어 7+, 숫자 13+
  끝        마지막 60초에 열린 질문 · 참여 유도 없음(A/B 선택지·'댓글로 골라 주세요'·구독·좋아요 요청 금지)
  썸네일    설정 필수 · 가장 큰 글자 10자 이하 · 글자 높이 6% 이상 · 약속 낱말이 썸네일이나 제목에 있음
경고 (warnings): 맥박 공백 60초+ · 용어 4+ · 숫자 7+ (30초) · 질문 남발(1분에 1개 넘음) · 같은 전환어 남발 ·
  썸네일 글자 6~7.5% · 뒤 절반 훅이 적음 · 다음 편 예고(ep['next']) 없음
편마다 기준을 바꾸려면 에피소드 dict 의 r85_rules={...}, 끄려면 r85=False.
"""

from __future__ import annotations

import re

R85 = {
    "first_num": 3.0,      # 가장 센 숫자를 말하는 시각 상한 (초)
    "promise": 30.0,       # 썸네일·제목이 약속한 낱말을 말하는 시각 상한
    "first_ask": 60.0,     # 첫 질문 상한
    "ask_gap": 300.0,      # 질문·열린 고리 사이 최대 간격
    "hero_gap": 180.0,     # 사람 이야기가 끊기는 최대 간격
    "pulse": 60.0,         # 사람·전환어·질문 없이 흐르는 시간: 넘으면 경고 (v1 30초는 완성 8편 전부 걸림)
    "pulse_hard": 120.0,   # 넘으면 막음
    "win": 30.0,           # 밀도 검사 창 길이
    "jargon": 3,           # 창 안 전문 용어: 넘으면 경고
    "jargon_hard": 6,      # 넘으면 막음
    "nums": 6,             # 창 안 '양' 숫자: 넘으면 경고 (v1 은 막음 → 8편 전부 걸림)
    "nums_hard": 12,       # 넘으면 막음
    "fall": (0.35, 0.55),  # 추락 비트 위치 (전체 비율)
    "turn_min": 0.6,       # '그런데' 반전 비트는 이 비율 뒤
    "claim_head": 60.0,    # 주제 낱말을 깔아야 하는 시각
    "claim_tail": 120.0,   # 마지막 몇 초 안에 주제 낱말 회수
    "ask_rate": 1.0,       # 1분에 질문 이 개수 넘으면 경고 (남발)
    "turn_rate": 1 / 90,   # 같은 전환어가 90초에 1번 넘게 나오면 경고
    "back_hooks": 0.8,     # 뒤 절반 훅 < 앞 절반 × 이 값이면 경고
    "end_ask": 60.0,       # 마지막 몇 초 안에 질문이 있어야 하는지
    "thumb_big": 10,       # 썸네일 가장 큰 글자 글자 수 상한 (공백·강조 표시 빼고)
    "thumb_min": 0.06,     # 썸네일 글자 높이: 이보다 작으면 막음
    "thumb_warn": 0.075,   # 이보다 작으면 경고
}

# 롱폼 중 이 규칙이 생기기 전에 만든 편 (다시 만들 때 r85=True 로 켜면 검사)
LEGACY = {"mcd", "diamond", "luna", "argentina", "iceland", "ponzi", "ponzi_full", "kreuger", "whitney"}

TURN = ("그런데", "하지만", "그러나", "그러자", "반면", "오히려", "결국", "그래서", "예상치 못한", "위기", "뒤집", "반전",
        "알고 보니", "그 순간", "그런데도", "정작", "문제는")
OPEN_LOOP = ("뒤에서", "잠시 뒤", "곧 보게", "곧 알게", "기억해 두", "다시 나옵니다", "다시 등장", "나중에", "이 이야기의 끝")
PRON = ("그는", "그가", "그의", "그를", "그에게", "그녀")
_NUM = re.compile(r"(?<![A-Za-z\-.\d])\d[\d,.]*(?!\d)\s*(년|월|일|시(?!간)|분(?!의)|살|세|번지|호)?")   # 날짜·시각·나이·모델 이름(GPT-4·H100)은 '양' 숫자가 아님
_EN = re.compile(r"(?<![A-Za-z])[A-Za-z][A-Za-z0-9.\-]*[A-Za-z0-9](?![A-Za-z])")   # GPT를·LV벤치 처럼 조사·한글이 붙어도 셈
_SUB = re.compile(r"구독(과|하고|이랑)?\s?(좋아요|부탁|눌러|버튼)")                   # v1 '구독과' 는 "구독과 광고" 도 잡았음
_BAIT = re.compile(r"댓글|골라 ?주세요|좋아요|알림 ?설정|(^|[\s.?])A[,.] .{1,40}B[,.] ")
_MARK = re.compile(r"[*~^_|\[\]]")


def on(ep: dict | None) -> bool:
    """롱폼(가로 16:9)·실사 다큐 새 편이면 켬. 에피소드 r85 로 직접 켜고 끔."""
    if not ep:
        return False
    if "r85" in ep:
        return bool(ep["r85"])
    return bool(ep.get("size") or ep.get("style") == "cine") and ep.get("key") not in LEGACY


def _plain(s: str) -> str:
    return " ".join(_MARK.sub(" ", s).split())


def pages_of(data: dict) -> list[tuple[float, str, dict]]:
    """build() 결과 → [(그 쪽이 뜨는 시각, 글, 비트)]."""
    out = []
    for b in data["beats"]:
        for c in b["caps"]:
            if not c[1] or len(c) > 2 and c[2]:                     # 컷을 넘어 이어 붙인 쪽 (샷 시간표) — 한 번만 셈 · 글 없는 쪽 = 자막을 내리는 자리
                continue
            out.append((round(b["t0"] + (c[0] or 0), 2), _plain(c[1]), b))
    return out


def sentences(data: dict) -> list[dict]:
    """그림 비트 → 문장 비트: 샷 시간표로 나뉜 컷(같은 of)을 하나로 (t1 = 마지막 컷 끝, caps 는 이어 붙인 쪽 빼고 문장 시작 기준)."""
    if not any("of" in b for b in data["beats"]):                  # 샷 시간표를 안 쓴 편: 그림 비트 = 문장 비트
        return data["beats"]
    out = []
    for b in data["beats"]:
        caps = [[round(b["t0"] + (c[0] or 0), 3), c[1]] for c in b["caps"] if c[1] and not (len(c) > 2 and c[2])]
        if out and "of" in b and out[-1].get("of") == b["of"]:
            out[-1]["t1"] = b["t1"]
            out[-1]["_abs"] += caps
            continue
        out.append({**b, "_abs": caps})
    for s in out:
        s["caps"] = [[round(t - s["t0"], 3), x] for t, x in s.pop("_abs")]
    return out


def _syl(s: str) -> int:
    return len(re.findall(r"[가-힣]", s)) + 2 * len(re.findall(r"[A-Za-z]+|\d+", s))


def estimate(ep: dict) -> dict:
    """목소리를 만들기 전 검사용: 비트 길이를 음절 수로 어림 (필재: 초당 6.2음절 — 완성 롱폼 8편과 맞춰 오차 대부분 ±2%, 최대 8% ·
    수호 1.0: 약 6.7음절 — 첫 수호 편(오픈AI 26.5분 +2%, 쇼츠 4편 −1~−5%)과 맞음 · 에피소드 sps 로 바꿈).
    비트 dur 에 적은 임시 길이보다 훨씬 실제에 가까움 (예: 아이슬란드 편 dur 합 4분 35초 → 어림 7분 34초 · 실제 7분 38초)."""
    from ..tts.typecast import DEFAULT_VOICE, SUHO, TEMPOS
    from .paper import build
    data, _ = build({**ep, "hook_gap": 1e9})
    vid = ep.get("voice") or DEFAULT_VOICE                      # 같은 문장: 수호 1.0 = 7.4, 필재 1.1 = 6.8음절/초 → 속도 비례로
    sps = ep.get("sps", 6.2 * (7.4 / 6.8) * ep.get("tempo", TEMPOS[SUHO]) if vid == SUHO else 6.2)
    t = 0.0
    sent = {}                                                   # 샷 시간표로 나뉜 컷: 문장 길이를 컷 길이 비율로 나눔
    for b in data["beats"]:
        sent.setdefault(b.get("of", id(b)), []).append(b)
    orig = {id(b): (b["t0"], b["t1"]) for b in data["beats"]}    # 고쳐 쓰기 전 시각 (같은 문장의 다음 컷이 고친 첫 컷 시각으로 비율을 재던 것 — 2026-12-21)
    for b in data["beats"]:
        grp = sent[b.get("of", id(b))]
        whole = max(0.1, orig[id(grp[-1])][1] - orig[id(grp[0])][0])
        old = max(0.1, orig[id(b)][1] - orig[id(b)][0])
        new = max(1.0, _syl(grp[0]["say"]) / sps + 0.35) * (old / whole if len(grp) > 1 else 1.0)
        k = new / old
        b["caps"] = [[(c[0] or 0) * k, c[1], *c[2:]] for c in b["caps"]]
        b["hook_at"] = b.get("hook_at", 0) * k
        b["t0"], b["t1"], b["_old"] = round(t, 3), round(t + new, 3), b["t0"]
        t += new
    moved = {b.pop("_old"): b["t0"] for b in data["beats"]}        # 그림판 시작(gs)도 새 시각으로 (샷 표·붙들기 셈)
    for b in data["beats"]:
        if "gs" in b:
            b["gs"] = moved.get(b["gs"], b["t0"])
    data["total"] = data["end"] = round(t, 2)
    return data


# ---- 2026-12-19 검사기 고침 (볼커 편: 검사기는 질문 공백 3.0분이라 했지만 실제 시청자 질문 공백은 5분 55초 — 닉슨 대사 속 '?'를 셈)
_QUOTE = re.compile(r"[“\"「『‘][^”\"」』’]*[”\"」』’]")         # 작은따옴표(')는 '71년 같은 줄임에도 써서 뺌
_DATE = re.compile(r"(?<![\d.,])(?:(?:1[5-9]|20)\d{2}\s*년(?:\s*\d{1,2}\s*월)?(?:\s*\d{1,2}\s*일)?|[1-9]0\s*년대|'\d{2}\s*년|\d{1,2}\s*월(?:\s*\d{1,2}\s*일)?)"
                   r"|(?:지난|오는|이번 달|이달)\s*\d{1,2}\s*일")   # 날짜 = 연도·월·일·연대 ('10년 뒤'·'90일 동안' 같은 기간은 뺌)
KOREA = ("한국", "우리나라", "국내", "서울", "원화", "환율", "코스피", "한국은행", "한은", "만 원", "억 원", "조 원", "전세", "아파트값")
VIEWER = ("여러분", "내 월급", "내 대출", "내 돈", "내 통장", "우리 집", "우리 돈", "우리로 치면", "지금 우리", "당신의")


def beat_texts(data: dict) -> list[tuple[dict, str, list[tuple[float, str]]]]:
    """비트마다 (비트, 자막 전체, [(쪽 시각, 쪽 글)])."""
    out = []
    for b in sentences(data):
        pg = [(round(b["t0"] + (c[0] or 0), 2), _plain(c[1])) for c in b["caps"]]
        out.append((b, " ".join(s for _, s in pg), pg))
    return out


def viewer_asks(data: dict) -> list[float]:
    """시청자에게 묻는 질문 시각. 비트에 ask='Q…' 가 하나라도 있으면 그 비트만 질문으로 셈 (인용·대사 속 '?' 는 질문이 아님 —
    볼커 편 닉슨 '갈 데까지 간 건가?'). ask 표시가 없는 편은 따옴표 밖 '?' 만."""
    bt = beat_texts(data)
    tagged = any(b.get("ask") for b, _, _ in bt)
    out = []
    for b, text, pg in bt:
        if tagged and not b.get("ask"):
            continue
        if not tagged and "?" not in _QUOTE.sub("", text):
            continue
        out.append(next((t for t, s in pg if "?" in s), pg[0][0] if pg else b["t0"]))
    return out


def loop_stats(data: dict) -> dict | None:
    """궁금증 고리(비트 loop='L1' 여는 곳 → pay='L1' 푸는 곳). 0초 질문(ask)은 늘 열려 있으니 셈에 넣지 않음.
    tagged=False 면 None (옛 편은 질문 공백으로 잼). gap = 30초~끝 30초 전에서 열린 고리가 하나도 없는 가장 긴 구간."""
    bt = beat_texts(data)
    op, cl = {}, {}
    for b, _, _ in bt:
        if b.get("loop"):
            op.setdefault(b["loop"], b["t0"])
        if b.get("pay"):
            cl.setdefault(b["pay"], b["t1"])
    if not op:
        return None
    total = float(data["total"])
    a, z = 30.0, max(30.0, total - 30.0)
    gap, at, cur = 0.0, (a, a), a
    for s0, s1 in sorted((op[k], cl.get(k, total)) for k in op):
        if s0 > cur and min(s0, z) - cur > gap:
            gap, at = min(s0, z) - cur, (cur, min(s0, z))
        cur = max(cur, s1)
    if cur < z and z - cur > gap:
        gap, at = z - cur, (cur, z)
    return {"n": len(op), "open": sorted(set(op) - set(cl)), "gap": round(gap), "gap_at": (round(at[0]), round(at[1])),
            "long": sorted(k for k in op if k in cl and cl[k] - op[k] > 240)}


def date_stats(data: dict, win: float = 30.0) -> dict:
    """날짜(1971년·10월 6일·70년대) 개수 · 30초당 평균 · 가장 빽빽한 30초 · 날짜로 시작하는 비트."""
    hits = []
    starts = 0
    for b, text, pg in beat_texts(data):
        for t, s in pg:
            hits += [t] * len(_DATE.findall(s))
        if _DATE.match(text.lstrip("…—- ")):
            starts += 1
    total = float(data["total"]) or 1.0
    worst, at = 0, 0.0
    for k in range(0, max(1, int(total - win) + 1), 5):
        n = sum(1 for t in hits if k <= t < k + win)
        if n > worst:
            worst, at = n, float(k)
    return {"n": len(hits), "per30": round(len(hits) / total * win, 2), "worst": worst, "worst_at": at, "starts": starts}


def viewer_share(data: dict) -> dict:
    """시청자 몫(내 돈·한국): 비트에 me=True 를 달면 그 비트들, 없으면 한국·'내 월급' 같은 낱말로 어림. 시간 비율 · 가장 긴 공백."""
    bt = beat_texts(data)
    tagged = any(b.get("me") for b, _, _ in bt)
    spans = []
    for b, text, _ in bt:
        hit = b.get("me") if tagged else any(w in _QUOTE.sub("", text) for w in KOREA + VIEWER)
        if hit:
            spans.append((b["t0"], b["t1"]))
    total = float(data["total"]) or 1.0
    t = sum(b - a for a, b in spans)
    g, a, b, prev = 0.0, 0.0, total, 0.0                             # 공백 = 시청자 몫 구간과 구간 사이 (구간 안은 공백 아님)
    for s0, s1 in sorted(spans) + [(total, total)]:
        if s0 - prev > g:
            g, a, b = s0 - prev, prev, s0
        prev = max(prev, s1)
    return {"share": round(t / total, 3), "sec": round(t, 1), "gap": round(g), "gap_at": (round(a), round(b)), "tagged": tagged}


def _count_nums(text: str) -> int:
    return sum(1 for m in _NUM.finditer(text) if not m.group(1))


def _screen_num(data: dict, limit: float) -> float | None:
    """첫 그림에서 limit 초 안에 뜨는 화면 숫자(글·숫자 조각)의 시각. 때 표시('2022년 3월 서울')처럼 날짜뿐인 글은 안 셈."""
    b = (data.get("beats") or [{}])[0]
    out = []
    for it in (b.get("vis") or {}).get("items") or []:
        t, s = it.get("t"), str(it.get("s") or it.get("n") or "")
        if it.get("type") in ("text", "num", "vk_num", "mint_num") and isinstance(t, (int, float)) and t <= limit:
            if any(ch.isdigit() for ch in re.sub(r"\d+년(?:대)?|\d+월|\d+일", "", s)):
                out.append(float(b.get("t0") or 0) + t)
    return min(out) if out else None


def _count_jargon(text: str, words: list[str], allow: set[str]) -> int:
    n = sum(text.count(w) for w in words)
    n += sum(1 for m in _EN.finditer(text) if re.sub(r"[\d.\-]+$", "", m.group(0)).rstrip("-") not in allow
             and m.group(0) not in allow and not any(m.group(0) in w for w in words))      # GPT-4 = GPT (모델 이름)
    return n


def _gaps(times: list[float], start: float, end: float) -> tuple[float, float, float]:
    """사건 시각 목록 → (가장 긴 공백 길이, 시작, 끝)."""
    pts = [start] + sorted(times) + [end]
    return max(((b - a, a, b) for a, b in zip(pts, pts[1:])), default=(0.0, start, end))


def _runs(times: list[float], start: float, end: float, limit: float) -> list[tuple[float, float]]:
    """사건 사이 공백 중 limit 을 넘는 것 전부 → [(시작, 끝)]."""
    pts = [start] + sorted(times) + [end]
    return [(a, b) for a, b in zip(pts, pts[1:]) if b - a > limit]


def _mmss(t: float) -> str:
    return f"{int(t) // 60}:{int(t) % 60:02d}"


def thumb_texts(ep: dict) -> list[tuple[str, float]] | None:
    """에피소드 썸네일 설정 → [(글, 글자 크기 px)]. 설정이 없으면 None."""
    pl = thumb_places(ep)
    return None if pl is None else [(s, size) for s, size, _ in pl]


def thumb_places(ep: dict) -> list[tuple[str, float, float | None]] | None:
    """썸네일 글 조각마다 (글, 크기 px, 가운데 y). 줄 수는 y 로 셈 (bar41.thumb_lines)."""
    from .eps import load_thumbs
    from .paper_thumb import SPECS
    fn = {**load_thumbs(), **SPECS}.get(ep.get("key"))
    if not fn:
        return None
    spec = fn(ep)
    return [(_plain(str(it.get("s", "")).replace("[", "").replace("]", "")), float(it.get("size") or 0), it.get("y"))
            for it in spec.get("over", []) + spec.get("art", []) if it.get("type") in ("thumb_big", "nxthumb_text")]   # nxthumb_text = 미주일기식 세리프 글 ([…] = 상자)


def check(data: dict, ep: dict, rules: dict | None = None, thumbs: bool = True) -> dict:
    """대본·썸네일 검사 → {'stats', 'problems'(렌더 금지), 'warnings'}."""
    R = {**R85, **(ep.get("r85_rules") or {}), **(rules or {})}
    pages = pages_of(data)
    total = float(data["total"])
    probs, warns, st = [], [], {}
    hero = [h for h in ep.get("hero") or [] if h]
    people = hero + (list(PRON) if ep.get("hero_pron", True) else [])
    jargon = list(ep.get("jargon") or [])
    allow = set(ep.get("plain_en") or []) | set(hero)

    # ---- 첫 30초
    num_t = next((t for t, s, _ in pages if _count_nums(s)), None)
    scr = _screen_num(data, R["first_num"])                          # 0초 화면에 떠 있는 숫자도 셈 (말로는 늦게 나와도 됨)
    num_t = scr if scr is not None and (num_t is None or scr < num_t) else num_t
    st["first_num"] = num_t
    if num_t is None or num_t > R["first_num"]:
        probs.append(f"첫 숫자가 {R['first_num']:.0f}초 안에 없음 ({'없음' if num_t is None else _mmss(num_t)}) → 0초 화면·첫 문장에 가장 센 숫자")
    promise = [p for p in ep.get("promise") or [] if p]
    if not promise:
        probs.append("ep['promise'] 없음 → 썸네일·제목이 약속하는 낱말(1~3개)을 적고 첫 30초 대본에 넣을 것")
    for w in promise:
        t = next((t for t, s, _ in pages if w in s), None)
        if t is None or t > R["promise"]:
            probs.append(f"약속 낱말 '{w}' 이(가) {R['promise']:.0f}초 안에 안 나옴 ({'없음' if t is None else _mmss(t)})")
    asks = viewer_asks(data)                                       # 인용·대사 속 '?' 는 빼고 (2026-12-19)
    st["asks"] = len(asks)
    if not asks or asks[0] > R["first_ask"]:
        probs.append(f"첫 질문이 {R['first_ask']:.0f}초 안에 없음 → '왜'형 질문으로 오늘 풀 궁금증을 걸 것")
    if len(asks) > R["ask_rate"] * total / 60:
        warns.append(f"질문 {len(asks)}개 = 1분에 {len(asks) / total * 60:.1f}개 → 남발하면 공식처럼 들림, 꼭 필요한 질문만")

    # ---- 이야기 구조 (주장 하나 · 추락 · 반전)
    story = ep.get("story") or {}
    beats = sentences(data)                                         # ep['story'] 의 비트 번호 = 대본 문장 번호
    if not story.get("claim") or not story.get("words"):
        probs.append("ep['story'] 의 claim(주장 한 문장)·words(주제 낱말 1~3개) 없음 → 일화는 이 주장의 증거만 고를 것")
    for w in story.get("words") or []:
        ts = [t for t, s, _ in pages if w in s]
        if not ts or ts[0] > R["claim_head"]:
            probs.append(f"주제 낱말 '{w}' 을(를) {R['claim_head']:.0f}초 안에 깔지 않음 ({'없음' if not ts else _mmss(ts[0])})")
        if not ts or ts[-1] < total - R["claim_tail"]:
            probs.append(f"주제 낱말 '{w}' 을(를) 마지막 {R['claim_tail'] / 60:.0f}분에 회수하지 않음 (마지막 {_mmss(ts[-1]) if ts else '없음'})")
    for k, lo, hi, name in (("fall", *R["fall"], "추락"), ("turn", R["turn_min"], 1.0, "'그런데' 반전")):
        i = story.get(k)
        if i is None:
            probs.append(f"ep['story']['{k}'] ({name} 비트 번호) 없음")
        elif not 0 <= i < len(beats):
            probs.append(f"ep['story']['{k}'] 비트 번호 {i} 가 범위 밖 (비트 {len(beats)}개)")
        else:
            x = beats[i]["t0"] / total
            st[k] = round(x, 2)
            if not lo <= x <= hi:
                probs.append(f"{name} 위치 {x:.0%} ({_mmss(beats[i]['t0'])}) → {lo:.0%}~{hi:.0%} 안으로")
    if story.get("fall") is not None and story.get("turn") is not None and story["turn"] <= story["fall"]:
        probs.append("'그런데' 반전이 추락보다 앞에 있음")

    # ---- 유지
    tagged_loops = [bb["t0"] for bb in beats if bb.get("loop") or bb.get("pay")]      # 새 편: 대본의 loop=/pay= 표시 (대본법 1.5)
    loops = asks + (tagged_loops or [t for t, s, _ in pages if any(p in s for p in OPEN_LOOP)])
    end_ask = [t for t in asks if t >= total - R["end_ask"]]
    mid = [t for t in loops if t < total - R["end_ask"]]
    g, a, b = _gaps(mid, mid[0] if mid else 0.0, total - R["end_ask"])
    st["ask_gap"] = round(g)
    if g > R["ask_gap"]:
        probs.append(f"질문·열린 고리 공백 {_mmss(a)}–{_mmss(b)} ({g / 60:.1f}분) > {R['ask_gap'] / 60:.0f}분 → 예상과 어긋나는 사실 하나로 작은 고리를 여세요"
                     " (수사 질문·'뒤에서 다시' 말고 — docs/대본법.md 1.5)")
    if not hero:
        probs.append("ep['hero'] 없음 → 주인공·주요 인물 이름 목록을 적을 것 (사람 공백 검사)")
    hero_t = [t for t, s, _ in pages if any(h in s for h in people)] + [bb["t0"] for bb in beats if bb.get("hero")]
    g, a, b = _gaps(hero_t, 0.0, total)
    st["hero_gap"] = round(g)
    if hero and g > R["hero_gap"]:
        probs.append(f"사람 공백 {_mmss(a)}–{_mmss(b)} ({g / 60:.1f}분) > {R['hero_gap'] / 60:.0f}분 → 인물 장면·이름·회고를 넣을 것")
    pulse_t = [t for t, s, _ in pages if "?" in s or any(w in s for w in TURN)] + hero_t
    g, a, b = _gaps(pulse_t, 0.0, total)
    st["pulse_gap"] = round(g)
    flat = _runs(pulse_t, 0.0, total, R["pulse"])
    for a, b in flat:
        (probs if b - a > R["pulse_hard"] else warns).append(
            f"{_mmss(a)}–{_mmss(b)} {b - a:.0f}초 동안 사람·전환어·질문이 없음 ({'아주 심함 ' if b - a > R['pulse_hard'] else ''}> {R['pulse']:.0f}초)")
    W, worst_j, worst_n, seen = R["win"], 0, 0, []
    for k in range(0, max(1, int(total - W) + 1), 5):
        seg = " ".join(s for t, s, _ in pages if k <= t < k + W)
        j, n = _count_jargon(seg, jargon, allow), _count_nums(seg)
        worst_j, worst_n = max(worst_j, j), max(worst_n, n)
        flags = []
        if j > R["jargon"]:
            flags.append(f"용어 {j}개")
        if n > R["nums"]:
            flags.append(f"숫자 {n}개")
        flags += [f"맥박 없음 {b2 - a2:.0f}초" for a2, b2 in flat if a2 < k + W and b2 > k][:1]
        if not flags or (seen and k - seen[-1] < W):
            continue
        seen.append(k)
        hard = j > R["jargon_hard"] or n > R["nums_hard"]
        msg = f"{_mmss(k)}–{_mmss(k + W)} " + " · ".join(flags)
        if len(flags) >= 2 or hard:
            probs.append(f"{msg} → {'아주 심함' if hard and len(flags) < 2 else '복합 위험'}: 용어·숫자를 줄이고 사람 장면이나 질문을 넣을 것")
        elif not flags[0].startswith("맥박"):
            warns.append(f"{msg} (30초 기준 용어 {R['jargon']}·숫자 {R['nums']}개 초과)")
    st["jargon_max"], st["nums_max"] = worst_j, worst_n
    for w in TURN:
        c = sum(s.count(w) for _, s, _ in pages)
        if w in ("그런데", "하지만", "그러나") and c > R["turn_rate"] * total:
            warns.append(f"'{w}' {c}번 = {total / c:.0f}초에 1번 → 같은 전환어 남발은 공식처럼 들림")
    hooks = [bb["t0"] + bb.get("hook_at", 0) for bb in beats if bb.get("hook")]
    front = sum(1 for t in hooks if t < total / 2)
    back = len(hooks) - front
    st["hooks"] = (front, back)
    if back < front * R["back_hooks"]:
        warns.append(f"뒤 절반 훅 {back}번 < 앞 절반 {front}번 × {R['back_hooks']} → 뒤 절반에도 '와' 순간")

    # ---- 끝
    if not end_ask:
        probs.append(f"마지막 {R['end_ask']:.0f}초에 질문이 없음 → 열린 질문으로 끝낼 것 (A/B 선택지·댓글 유도는 쓰지 않음)")
    subs = [_mmss(t) for t, s, _ in pages if _SUB.search(s)]
    if subs:
        probs.append(f"구독 요청 금지 ({', '.join(subs)}) → 다음 편 예고나 열린 질문으로")
    baits = [_mmss(t) for t, s, _ in pages if _BAIT.search(s)]
    if baits and ep.get("series") == "only-AI":                    # 2026-11-10 사용자 지시: A/B·댓글 유도 금지
        probs.append(f"참여 유도 금지 ({', '.join(baits)}) → A/B 선택지·'댓글로 골라 주세요'를 빼고 열린 질문만")
    nxt = [_mmss(t) for t, s, _ in pages if re.search(r"다음 편", s)]
    if nxt and ep.get("series") == "only-AI":                      # 2026-11-11 사용자 지시: 다음 편 예고 없이 그냥 끝냄
        probs.append(f"다음 편 예고 금지 ({', '.join(nxt)}) → 열린 질문·첫 장면 회수로 끝낼 것")
    elif not ep.get("next") and ep.get("series") != "only-AI":
        warns.append("다음 편 예고(ep['next']) 없음 → 엔딩에 '다음 편' 한 줄을 넣으면 연속 시청이 늘어남")

    # ---- 앞으로 나아가기 (2026-11-11 사용자 지시: '같은 말을 계속 하는 느낌', '나중에 말합니다'류 금지)
    if ep.get("series") == "only-AI" and R.get("forward", True):
        for p_ in forward(pages):
            probs.append(p_)
        for w_ in tts_risk(pages):
            warns.append(w_)
        if not ep.get("ladder"):
            warns.append("ep['ladder'] (질문 사다리: 장마다 여는 질문 Q1~) 없음 → 질문이 든 비트에 ask='Q1' 처럼 달면 같은 질문 되풀이를 막음")
        else:
            nq = sorted({_mmss(t) for t, s, b in pages if "?" in s and not b.get("ask") and t < total - 60})
            if nq:
                warns.append(f"사다리 번호 없는 질문 {len(nq)}곳 ({', '.join(nq[:5])}) → ask='Q…' 를 달거나 질문을 빼기")

    # ---- 썸네일·제목
    if thumbs and not ep.get("thumb_by_user"):           # 썸네일을 사용자가 직접 만드는 편은 검사하지 않음 (2026-12-21 AI 중산층 편)
        tt = thumb_texts(ep)
        w0, h0 = ep.get("size") or [1080, 1920]
        H = min(w0, h0) if w0 > h0 else h0
        if tt is None:
            probs.append("썸네일 설정 없음 → 대본과 함께 썸네일(THUMBS)을 먼저 만들 것 (포장 = 첫 30초와 같은 약속)")
        elif tt:
            big = max(tt, key=lambda x: x[1])
            n = len(big[0].replace(" ", ""))
            st["thumb_big"] = (big[0], n)
            if n > R["thumb_big"]:
                probs.append(f"썸네일 가장 큰 글자 '{big[0]}' {n}자 > {R['thumb_big']}자")
            for s, size in tt:
                if size < R["thumb_min"] * H:
                    probs.append(f"썸네일 글자 '{s}' {size:.0f}px < 화면 높이 {R['thumb_min']:.0%} ({R['thumb_min'] * H:.0f}px) → 폰에서 안 보임, 키우거나 뺄 것")
                elif size < R["thumb_warn"] * H:
                    warns.append(f"썸네일 글자 '{s}' {size:.0f}px — 화면 높이 {size / H:.1%}, 폰에서 작게 보임")
            pool = " ".join(s for s, _ in tt) + " " + _plain(ep.get("yt_title", ""))
            for w in promise:
                if w not in pool:
                    probs.append(f"약속 낱말 '{w}' 이(가) 썸네일·제목에 없음")
    return {"stats": st, "problems": probs, "warnings": warns, "rules": R}


_DEFER = re.compile(r"(뒤에서|나중에|이따가|끝에서|마지막에)\s*(다시|더|자세히)?\s*(하겠|말하|말씀|다루|살펴|이야기하|중요해|만나|만납|짚)|기억하시나요")


def _bigr(s: str) -> set:
    t = re.sub(r"[^0-9A-Za-z가-힣]", "", s)
    return {t[i:i + 2] for i in range(len(t) - 1)}


def forward(pages: list) -> list[str]:
    """이야기가 앞으로 가는지: 미루는 말 · 뜻이 같은 질문 되풀이 · 같은 문장·인용 되풀이(60초 넘게 떨어져 4번 넘게)."""
    out = []
    beats, ids = [], {}                                            # 자막 쪽이 아니라 비트(문장) 단위로 — 쪽이 나뉘어도 잡게
    for t, s, b in pages:
        k = id(b)
        if k not in ids:
            ids[k] = len(beats)
            beats.append([t, s, b])
        else:
            beats[ids[k]][1] += " " + s
    pages = [tuple(x) for x in beats]
    defer = [(t, s) for t, s, _ in pages if _DEFER.search(s)]
    for t, s in defer:
        out.append(f"미루는 말 {_mmss(t)} '{_plain(s)[:30]}' → 지금 말하거나 빼기 (2026-11-11 사용자 지시)")
    qs = []
    for t, s, _ in pages:
        for q in re.findall(r"[^.?!]*\?", _plain(s)):
            if len(q.strip()) >= 8:
                qs.append((t, q.strip()))
    seen = []
    for t, q in qs:
        b = _bigr(q)
        for t0, q0, b0 in seen:
            if b and b0 and len(b & b0) / len(b | b0) >= 0.5 and t - t0 > 30:
                out.append(f"같은 질문 되풀이 {_mmss(t0)} '{q0[:26]}' ↔ {_mmss(t)} '{q[:26]}' → 장마다 새 질문 하나 (질문 사다리)")
                break
        seen.append((t, q, b))
    ids_seen = {}                                                  # 질문 사다리: 질문이 든 비트는 q="Q3" 처럼 사다리 번호를 달고, 번호마다 한 번만
    for t, s, b in pages:
        if "?" in s and b.get("ask"):
            if b["ask"] in ids_seen:
                out.append(f"질문 사다리 {b['ask']} 를 두 번 물음 ({_mmss(ids_seen[b['ask']])}, {_mmss(t)}) → 장마다 새 질문")
            ids_seen.setdefault(b["ask"], t)
    first, reps = {}, []
    N = 14
    for t, s, _ in pages:
        x = re.sub(r"[^0-9A-Za-z가-힣]", "", _plain(s))
        hit = None
        for i in range(len(x) - N + 1):
            g = x[i:i + N]
            if g in first and t - first[g][0] > 60:
                hit = (first[g], t, g)
                break
        for i in range(len(x) - N + 1):
            first.setdefault(x[i:i + N], (t, s))
        if hit:
            reps.append(hit)
    if len(reps) > 3:
        ex = " · ".join(f"{_mmss(a[0])}↔{_mmss(b)} '{g}'" for a, b, g in reps[:6])
        out.append(f"같은 문장·인용 되풀이 {len(reps)}곳 (3곳까지) → 한 번만, 다시 부를 땐 새 정보를 붙여서: {ex}")
    return out


def tts_risk(pages: list, n: int = 7, window: int = 90) -> list[str]:
    """Typecast 가 헷갈리기 쉬운 곳 (2026-11-11 실측: 가까이 붙은 같은 구절에서 앞뒤를 오가며 되풀이·빠뜨림).
    이어진 두 비트 안에서 n글자 넘는 같은 구절이 window 글자 안에 두 번 나오면 알림 — 다른 말로 바꾸면 받아쓰기 재합성이 줄어듦."""
    beats, seen = [], set()
    for t, s, b in pages:
        if id(b) in seen:
            beats[-1][1] += s
        else:
            seen.add(id(b))
            beats.append([t, s])
    out = []
    for i in range(len(beats)):
        text = re.sub(r"[^0-9A-Za-z가-힣]", "", _plain(beats[i][1] + (beats[i + 1][1] if i + 1 < len(beats) else "")))
        own = len(re.sub(r"[^0-9A-Za-z가-힣]", "", _plain(beats[i][1])))
        for j in range(0, min(own, len(text) - n)):
            g = text[j:j + n]
            if re.search(r"니다|습니|입니|였다|했다|이다", g):        # 문장 끝맺음이 걸친 조각은 빼고 (흔해서 알림만 늘어남)
                continue
            k = text.find(g, j + n)
            if 0 < k - j <= window:
                out.append(f"목소리 위험 {_mmss(beats[i][0])} '{g}' 가 가까이 두 번 → 한쪽을 다른 말로 (Typecast 되풀이 방지)")
                break
    return out


def report(res: dict) -> None:
    st = res["stats"]
    print(f"   8.5 대본 검사 v2: 첫 숫자 {st.get('first_num')}초 · 질문 {st.get('asks')}개(질문·고리 최대 공백 {st.get('ask_gap', 0) / 60:.1f}분) · "
          f"사람 공백 최대 {st.get('hero_gap', 0) / 60:.1f}분 · 맥박 공백 최대 {st.get('pulse_gap')}초 · "
          f"30초 용어 최대 {st.get('jargon_max')} · 숫자 최대 {st.get('nums_max')} · 훅 앞/뒤 {st.get('hooks')}"
          + (f" · 추락 {st['fall']:.0%}" if "fall" in st else "") + (f" · 반전 {st['turn']:.0%}" if "turn" in st else "")
          + (f" · 썸네일 큰 글자 '{st['thumb_big'][0]}'({st['thumb_big'][1]}자)" if st.get("thumb_big") else ""))
    for p in res["problems"]:
        print(f"   ✖ {p}")
    for w in res["warnings"]:
        print(f"   △ {w}")
