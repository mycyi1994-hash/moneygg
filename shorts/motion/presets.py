"""만들 수 있는 모션 영상 목록 (이름 → 장면·데이터·음악 분위기)."""

from __future__ import annotations

from . import datasets

THEMES = {
    "gold": {"bg": ["#060a15", "#0d1326"], "blobs": ["#ffb02e", "#3d7bff", "#ff4d6d"],
             "accent": "#ffb02e", "accent2": "#ff4d6d", "accentLight": "#ffe7a8"},
    "red": {"bg": ["#0b0610", "#160b16"], "blobs": ["#ff3b4f", "#ff8a3d", "#7b2cff"],
            "accent": "#ff4057", "accent2": "#ff9a3d", "accentLight": "#ffd0d6"},
    "sky": {"bg": ["#040a18", "#081a33"], "blobs": ["#2f8cff", "#00d2ff", "#7c6cff"],
            "accent": "#38bdf8", "accent2": "#a78bfa", "accentLight": "#d6f1ff"},
    "green": {"bg": ["#04100c", "#0a1d17"], "blobs": ["#22c55e", "#00d2ff", "#facc15"],
              "accent": "#34d399", "accent2": "#facc15", "accentLight": "#d1fae5"},
    "oil": {"bg": ["#0a0805", "#17110a"], "blobs": ["#ff9f1c", "#ff4d4d", "#6b4bff"],
            "accent": "#ff9f1c", "accent2": "#ff4d4d", "accentLight": "#ffe2b8"},
}

CTA = "구독하고 다음 편 보기 🔔"


def gdp():
    d = datasets.gdp_race()
    d.update(theme=THEMES["gold"], badge="🌏 세계 경제 순위", title="세계 GDP 순위 레이스",
             sub=f"{d['keys'][0]} → {d['keys'][-1]} · 한국은 몇 위까지 올라갔을까?",
             hook="한국 GDP\n세계 몇 위?", cta=CTA, timing={"intro": 2.0, "race": 50, "outro": 6.5})
    return "race", d, "triumph"


def bigmac():
    d = datasets.bigmac_race()
    d.update(theme=THEMES["gold"], badge="🍔 빅맥 지수", title="빅맥 가격 세계 순위 26년",
             sub=f"{d['keys'][0]} → {d['keys'][-1]} · 달러로 환산한 빅맥 1개 가격",
             hook="한국 빅맥\n세계 몇 위?", cta=CTA, timing={"intro": 2.0, "race": 46, "outro": 6.5})
    return "race", d, "wonder"


def fx():
    d = datasets.fx_timeline()
    y0, y1 = d["events"] and (__import__("datetime").datetime.utcfromtimestamp(d["dates"][0] / 1000).year,
                              __import__("datetime").datetime.utcfromtimestamp(d["dates"][-1] / 1000).year)
    d.update(theme=THEMES["red"], badge="💱 원·달러 환율", title="환율이 미쳤던 순간들",
             sub=f"원·달러 환율 {y0} → {y1} · 위기 때마다 무슨 일이?",
             hook="환율이\n미쳤던 순간들", cta=CTA, timing={"intro": 2.0, "main": 50, "outro": 7})
    return "timeline", d, "tension"


def oil():
    d = datasets.oil_timeline()
    y0, y1 = (__import__("datetime").datetime.utcfromtimestamp(d["dates"][0] / 1000).year,
              __import__("datetime").datetime.utcfromtimestamp(d["dates"][-1] / 1000).year)
    d.update(theme=THEMES["oil"], badge="🛢️ 국제유가", title="기름값이 폭발한 순간들",
             sub=f"브렌트유 {y0} → {y1} · 전쟁·위기 때마다 출렁",
             hook="기름값이\n폭발한 순간들", cta=CTA, timing={"intro": 2.0, "main": 50, "outro": 7})
    return "timeline", d, "tension"


def trillion():
    stages = [
        (1e8, "1억원", "🧴", "1억원 = 20cm", "500mL 생수병 높이 · 5만원권 2,000장", False),
        (1e9, "10억원", "🧍", "10억원 = 2m", "사람 키보다 높아요 · 2만 장", False),
        (1e10, "100억원", "🏢", "100억원 = 20m", "아파트 7층 높이 · 20만 장", False),
        (1e11, "1,000억원", "🏙️", "1,000억원 = 200m", "63빌딩(249m)에 육박 · 200만 장", False),
        (1e12, "1조원", "⛰️", "1조원 = 2km", "롯데월드타워 3.6개 · 한라산보다 높다!", True),
        (1e13, "10조원", "🏔️", "10조원 = 20km", "에베레스트 2배 넘게 · 비행기보다 높다", False),
        (1e14, "100조원", "🚀", "100조원 = 200km", "우주 경계(100km)를 뚫었다!", True),
        (1e15, "1,000조원", "🛰️", "1,000조원 = 2,000km", "국제우주정거장 높이의 5배", False),
    ]
    d = {
        "stages": [{"amount": a, "label": lb, "cmp": {"icon": ic, "title": tt, "sub": sb, "shake": sh}}
                   for a, lb, ic, tt, sb, sh in stages],
        "theme": THEMES["gold"], "badge": "💰 돈의 크기", "title": "1조원을 쌓으면 얼마나 높을까?",
        "sub": "5만원권을 실제 비율로 쌓아봤다 · 지폐 1장 두께 약 0.1mm 기준",
        "hook": "1조원,\n쌓으면 얼마나 높을까?", "cta": CTA,
        "outro": [
            {"t": "5만원권을 쌓으면", "size": 32, "color": "#aab3c5", "weight": 700},
            {"t": "1억원 → 20cm", "size": 40},
            {"t": "1조원 → 2km", "size": 66, "fam": "title", "grad": ["#ffffff", "#ffe7a8"], "glow": "#ffb02e", "gap": 10},
            {"t": "한라산(1,947m)보다 높다", "size": 34, "color": "#ffd27a", "weight": 800},
            {"t": "100조원 → 200km, 우주 도착 🚀", "size": 38, "gap": 14},
            {"t": "※ 지폐 1장 두께 약 0.1mm로 계산", "size": 24, "color": "#8c97ab", "weight": 500, "gap": 6},
        ],
    }
    return "scale", d, "wonder"


def lotto():
    from math import comb
    total = comb(45, 6)                       # 8,145,060
    p2 = total // 6                           # 보너스 포함 5개
    p3 = total / (comb(6, 5) * comb(38, 1))   # 5개
    p4 = total / (comb(6, 4) * comb(39, 2))   # 4개
    p5 = total / (comb(6, 3) * comb(39, 3))   # 3개
    weeks = total / 5
    years = weeks / 52.1775
    d = {
        "theme": THEMES["sky"], "badge": "🎱 로또 6/45", "title": "로또 1등 확률, 눈으로 보면",
        "sub": f"조합 {total:,}개 중 단 하나 · 2,870 × 2,838 격자", "hook": "로또 1등 확률\n눈으로 보면?",
        "cta": CTA, "balls": [7, 13, 22, 31, 38, 44],
        "milestones": [
            {"n": 100, "icon": "🎯", "title": "100개 중 1개", "sub": "여기까진 해볼 만하죠?", "color": "#38bdf8"},
            {"n": 10_000, "icon": "😰", "title": "1만 개 중 1개", "sub": "벌써 막막해지는 중", "color": "#a78bfa"},
            {"n": 1_000_000, "icon": "😱", "title": "100만 개 중 1개", "sub": "아직 절반도 안 왔어요", "color": "#ff9a3d"},
            {"n": total, "icon": "💀", "title": f"{total:,}개 중 단 1개", "sub": "이게 로또 1등 확률입니다",
             "color": "#ff4057", "shake": True},
        ],
        "compare": [
            {"kind": "coins", "icon": "🪙", "chip": "비교 ①", "title": "동전 23번 연속 앞면",
             "sub": f"확률 1/{2**23:,} — 로또 1등과 거의 같아요", "big": f"1 / {2**23:,}", "color": "#ffcf33"},
            {"kind": "years", "icon": "⏳", "chip": "비교 ②", "title": "매주 5천원씩 산다면",
             "sub": "5게임씩 매주 사도 평균 이만큼 걸려요", "value": round(years), "emoji": "🦣",
             "note": "구석기 시대부터 매주 사야 겨우 1번", "color": "#38bdf8"},
            {"kind": "won", "icon": "💸", "chip": "비교 ③", "title": "모든 조합을 다 사려면",
             "sub": f"{total:,}게임 × 1,000원", "value": total * 1000, "emoji": "💰",
             "note": "당첨금은 판매액의 50% → 다 사면 손해", "color": "#34d399"},
        ],
        "outro": [
            {"t": "로또 6/45 등수별 당첨 확률", "size": 32, "color": "#aab3c5", "weight": 700},
            {"t": f"1등  1 / {total:,}", "size": 50, "fam": "title", "grad": ["#ffffff", "#ffe08a"], "glow": "#ffcf33", "gap": 6},
            {"t": f"2등  1 / {p2:,}", "size": 36, "tab": True},
            {"t": f"3등  1 / {round(p3):,}", "size": 36, "tab": True},
            {"t": f"4등  1 / {round(p4):,}", "size": 36, "tab": True},
            {"t": f"5등  1 / {round(p5):,}", "size": 36, "tab": True},
            {"t": f"한 장 사면 1등 확률 {100 / total:.7f}%", "size": 26, "color": "#8c97ab", "weight": 600, "gap": 8},
        ],
    }
    return "lotto", d, "suspense"


def won(x: float) -> str:
    x = float(x)
    if x >= 1e8:
        eok, man = int(x // 1e8), int(round((x % 1e8) / 1e4))
        return f"{eok}억 {man:,}만원" if man else f"{eok}억원"
    return f"{int(round(x / 1e4)):,}만원"


def compound(monthly: int = 500_000, years: int = 30):
    n = years * 12
    sc = [("현금", "💵", 0.00, "이자 0% (장롱)", "#a0aec0"),
          ("예금", "🏦", 0.03, "연 3% 가정", "#38bdf8"),
          ("주식", "📈", 0.07, "연 7% 가정", "#ffb02e")]
    principal = [monthly * m for m in range(n + 1)]
    scen = []
    for name, icon, r, lab, col in sc:
        i = r / 12
        vals = [monthly * m if i == 0 else monthly * ((1 + i) ** m - 1) / i for m in range(n + 1)]
        scen.append({"name": name, "icon": icon, "rate": r, "rateLabel": lab, "color": col,
                     "values": [round(v) for v in vals]})
    cash, dep, stk = (s_["values"] for s_ in scen)
    cross = next(m for m in range(1, n + 1) if stk[m] - principal[m] >= principal[m])
    ev = []
    for y in (10, 20):
        m = y * 12
        ev.append({"m": m, "icon": "⏱️", "date": f"{y}년 후", "title": f"넣은 돈 {won(principal[m])}",
                   "sub": f"현금 {won(cash[m])} · 예금 {won(dep[m])} · 주식 {won(stk[m])}", "color": "#34d399"})
    ev.append({"m": cross, "icon": "🚀", "date": f"{cross // 12}년 {cross % 12}개월",
               "title": "주식: 불어난 돈 > 넣은 돈!", "sub": f"이자만 {won(stk[cross] - principal[cross])} — 복리가 원금을 추월",
               "color": "#ffb02e", "shake": True})
    ev.sort(key=lambda e: e["m"])
    d = {
        "theme": THEMES["green"], "badge": "💸 복리의 마법", "title": f"월 {monthly // 10000}만원, {years}년 넣으면?",
        "sub": "똑같은 돈을 현금 · 예금 · 주식에 넣었을 때", "hook": f"월 {monthly // 10000}만원\n{years}년 뒤 얼마?",
        "cta": CTA, "monthly": monthly, "principal": principal, "scenarios": scen, "events": ev,
        "assume": "월복리 · 세금/수수료/물가 제외",
        "outro": [
            {"t": f"{years}년 동안 넣은 돈 {won(principal[n])}", "size": 32, "color": "#aab3c5", "weight": 700},
            {"t": f"💵 현금  {won(cash[n])}", "size": 38},
            {"t": f"🏦 예금(3%)  {won(dep[n])}", "size": 38},
            {"t": f"📈 주식(7%)  {won(stk[n])}", "size": 52, "fam": "title", "grad": ["#ffffff", "#ffe08a"], "glow": "#ffb02e", "gap": 8},
            {"t": f"같은 돈, {stk[n] / cash[n]:.1f}배 차이", "size": 40, "color": "#7ef0c1", "weight": 900, "gap": 6},
            {"t": "※ 수익률은 가정치이며 실제 결과는 다를 수 있어요", "size": 23, "color": "#8c97ab", "weight": 500, "gap": 6},
        ],
    }
    return "compound", d, "triumph"


# ---------------------------------------------------------------- 시안 A (에디토리얼)
def a_gold():
    return "ed_gold", datasets.gold_history(), "docu"


def a_cash():
    return "ed_cash", datasets.cash_value_kr(), "docu"


# ---------------------------------------------------------------- 시안 B (핀테크 앱)
def b_hold():
    return "app_hold", datasets.stock_holding(), "pop"


def b_life():
    return "app_life", datasets.life_expectancy(), "pop"


# ---------------------------------------------------------------- 시안 C (레이싱·아케이드)
def c_chase():
    d = datasets.percapita_chase()
    d.update(timing={"intro": 2.0, "main": 44, "hold": 2.8, "outro": 6.5})
    return "arc_chase", d, "chip"


def c_vix():
    return "arc_vix", datasets.vix_fear(), "chip"


PRESETS = {
    "gdp": ("세계 GDP 순위 레이스", gdp),
    "bigmac": ("빅맥 가격 세계 순위", bigmac),
    "fx": ("환율이 미쳤던 순간들 (원·달러 40년)", fx),
    "oil": ("기름값이 폭발한 순간들 (국제유가)", oil),
    "trillion": ("1조원을 쌓으면 얼마나 높을까?", trillion),
    "lotto": ("로또 1등 확률 눈으로 보기", lotto),
    "compound": ("월 50만원 30년 복리 (현금·예금·주식)", compound),
    "a_gold": ("[A안] 금도 고점에 사면 26년 물린다 (금값 190년)", a_gold),
    "a_cash": ("[A안] 1990년 1억, 금고에 넣어뒀다면 (현금의 가치)", a_cash),
    "b_hold": ("[B안] 미국 주식, 몇 년 들고 있어야 안 잃을까?", b_hold),
    "b_life": ("[B안] 한국인 기대수명, 세계 몇 위?", b_life),
    "c_chase": ("[C안] 가나보다 가난했던 한국, 일본 턱밑까지 (1인당 GDP 레이스)", c_chase),
    "c_vix": ("[C안] 공포에 사라: 공포지수 40 넘었을 때 샀다면?", c_vix),
}

# ---------------------------------------------------------------- 도파민 시리즈 (D 웹툰 · B 앱 · C 게임)
from . import new_b, new_c, new_d, new_s  # noqa: E402

for _m in (new_d, new_b, new_c, new_s):
    PRESETS.update(_m.PRESETS)
