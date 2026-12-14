"""경제 쇼츠용 차트(주가/환율/코인) 이미지 생성.

yfinance + matplotlib 로 그립니다. 한글 라벨이 깨지지 않게 한글 폰트를 설정합니다.
requirements-media.txt 설치가 필요합니다. 없으면 안내만 하고 건너뜁니다.
"""

from __future__ import annotations

from pathlib import Path

# 자주 쓰는 티커 별칭 → yfinance 심볼
TICKER_ALIASES = {
    "코스피": "^KS11", "kospi": "^KS11",
    "코스닥": "^KQ11", "kosdaq": "^KQ11",
    "s&p": "^GSPC", "sp500": "^GSPC", "에스앤피": "^GSPC",
    "나스닥": "^IXIC", "nasdaq": "^IXIC",
    "환율": "KRW=X", "원달러": "KRW=X", "달러": "KRW=X", "usdkrw": "KRW=X",
    "삼성전자": "005930.KS", "sk하이닉스": "000660.KS",
    "비트코인": "BTC-USD", "btc": "BTC-USD", "이더리움": "ETH-USD", "eth": "ETH-USD",
    "도지코인": "DOGE-USD", "도지": "DOGE-USD", "doge": "DOGE-USD",
}


def resolve_ticker(name: str) -> str | None:
    key = name.strip().lower().replace(" ", "")
    return TICKER_ALIASES.get(key)


def _setup_korean_font() -> None:
    import matplotlib
    import matplotlib.pyplot as plt
    matplotlib.rcParams["axes.unicode_minus"] = False
    for cand in ("Malgun Gothic", "AppleGothic", "NanumGothic", "NanumBarunGothic"):
        try:
            plt.rcParams["font.family"] = cand
            # 실제 사용 가능한지 확인
            from matplotlib.font_manager import findfont, FontProperties
            findfont(FontProperties(family=cand), fallback_to_default=False)
            return
        except Exception:  # noqa: BLE001
            continue
    try:  # pip 로 설치되는 나눔고딕 (Linux/서버용)
        import koreanize_matplotlib  # noqa: F401
        return
    except ImportError:
        pass
    print("⚠  한글 폰트를 못 찾았습니다. 차트 한글이 □ 로 보일 수 있어요. "
          "(Linux: sudo apt install fonts-nanum)")


def make_chart(ticker_or_name: str, out_dir: Path, period: str = "3mo",
               label: str = "") -> str | None:
    """티커/별칭으로 최근 추세 선그래프 PNG 생성. 실패 시 None."""
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        import yfinance as yf
    except ImportError:
        print("ℹ  차트를 그리려면:  pip install -r requirements-media.txt")
        return None

    symbol = resolve_ticker(ticker_or_name) or ticker_or_name
    try:
        df = yf.download(symbol, period=period, interval="1d", progress=False)
    except Exception as e:  # noqa: BLE001
        print(f"⚠  시세 다운로드 실패({symbol}): {type(e).__name__}")
        return None
    if df is None or df.empty:
        print(f"⚠  시세 데이터가 비어있습니다: {symbol}")
        return None

    _setup_korean_font()
    out_dir.mkdir(parents=True, exist_ok=True)
    title = label or f"{ticker_or_name} ({symbol})"

    close = df["Close"]
    first = float(close.iloc[0])
    last = float(close.iloc[-1])
    pct = (last - first) / first * 100 if first else 0.0
    color = "#e03131" if pct >= 0 else "#1971c2"  # 한국식: 상승=빨강

    fig, ax = plt.subplots(figsize=(9, 16 / 3), dpi=120)  # 세로 쇼츠 상단에 어울리는 비율
    ax.plot(close.index, close.values, color=color, linewidth=2.4)
    ax.fill_between(close.index, close.values, close.min(), color=color, alpha=0.08)
    ax.set_title(f"{title}\n{last:,.0f}  ({pct:+.1f}%)", fontsize=16, loc="left")
    ax.grid(True, alpha=0.2)
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()

    path = out_dir / f"chart_{symbol.replace('^','').replace('=','').replace('.','_')}.png"
    fig.savefig(path, bbox_inches="tight")
    plt.close(fig)
    return str(path)
