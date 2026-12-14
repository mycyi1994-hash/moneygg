"""가격 타임랩스 영상(세로 쇼츠 MP4) 생성 — "○○을 N년 전에 샀으면?" 시리즈.

시간 가속(처음엔 천천히 → 점점 빠르게 → 마지막에 살짝 감속) 그래프 애니메이션 +
코드로 작곡한 웅장한 BGM(bgm.py)을 붙여 1080x1920 / 30fps MP4 로 만듭니다.

포맷 4가지:
  · 거치식   : N년 전 한 번에 100만원                (make_timelapse)
  · 고점매수 : 특정 날짜(예: 최고점)에 1억 물렸다면     (make_timelapse(start=...))
  · 적립식   : 매달 10만원씩 샀다면                   (make_timelapse(dca=...))
  · 레이스   : 비트코인 vs 금 vs 미국주식              (make_race)

    python -m shorts timelapse 비트코인 --years 10 --title "비트코인을 10년전에 샀으면?"
    python -m shorts timelapse 비트코인 --start 2021-11-10 --invest 100000000
    python -m shorts timelapse 비트코인 --dca 100000
    python -m shorts race output/data/race.csv --title "비트코인 vs 금 vs 미국주식"
"""

from __future__ import annotations

import datetime as dt
import shutil
import subprocess
from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable

from .charts import resolve_ticker

W, H, FPS = 1080, 1920, 30
BG = "#0b0f17"
FG = "#f1f3f5"
SUB = "#8b95a5"
GRID = "#1f2633"
UP = "#ff4d4f"      # 한국식: 상승=빨강
DOWN = "#4dabf7"    # 하락=파랑
ACCENT = "#f7931a"  # 비트코인 오렌지

COLORS = {"BTC-USD": "#f7931a", "ETH-USD": "#8c9eff", "DOGE-USD": "#e1b84b"}
COIN_UNIT = {"BTC-USD": "1BTC", "ETH-USD": "1ETH", "DOGE-USD": "1DOGE"}

# 화면에 잠깐 띄울 주요 사건 (날짜를 지나면 2.5초간 배너 + 그래프에 점 + 북소리)
EVENTS = {
    "BTC-USD": [
        ("2017-12-17", "1차 광풍 · 첫 2만 달러 근접"),
        ("2018-12-15", "크립토 겨울 · 80% 폭락"),
        ("2020-03-12", "코로나 쇼크 폭락"),
        ("2021-11-10", "사상 최고가 경신"),
        ("2022-05-09", "루나·테라 붕괴"),
        ("2022-11-09", "FTX 붕괴"),
        ("2024-01-10", "미국 비트코인 현물 ETF 승인"),
        ("2024-04-20", "4차 반감기"),
        ("2024-12-05", "사상 첫 10만 달러 돌파"),
        ("2025-10-06", "사상 최고가 경신"),
    ],
    "ETH-USD": [
        ("2017-06-12", "ICO 광풍 · 400달러 돌파"),
        ("2018-01-13", "1차 최고점"),
        ("2018-12-15", "크립토 겨울 · 90% 넘게 폭락"),
        ("2020-03-12", "코로나 쇼크 폭락"),
        ("2020-12-01", "이더리움 2.0 출범"),
        ("2021-11-10", "사상 최고가 경신"),
        ("2022-09-15", "더 머지 · 지분증명 전환"),
        ("2022-11-09", "FTX 붕괴"),
        ("2024-07-23", "미국 이더리움 현물 ETF 거래 시작"),
        ("2025-08-22", "4년 만에 사상 최고가"),
    ],
    "DOGE-USD": [
        ("2018-01-07", "크립토 1차 광풍"),
        ("2020-12-20", "일론 머스크 \"One word: Doge\""),
        ("2021-01-28", "레딧·머스크 열풍 하루 폭등"),
        ("2021-05-07", "사상 최고가 → 머스크 SNL 후 폭락"),
        ("2022-10-28", "머스크 트위터 인수"),
        ("2024-11-12", "머스크 '정부효율부(DOGE)' 발탁"),
    ],
}


# ---------------------------------------------------------------- 숫자 표기
def format_won(x: float) -> str:
    """1억 2,345만원 / 3,456만원 / 1,234원 / 0.25원 형태."""
    x = float(x)
    if x >= 1e8:
        eok, man = int(x // 1e8), int(round((x % 1e8) / 1e4))
        if man >= 10000:
            eok, man = eok + 1, 0
        return f"{eok:,}억 {man:,}만원" if man else f"{eok:,}억원"
    if x >= 1e4:
        return f"{int(round(x / 1e4)):,}만원"
    if x >= 100:
        return f"{int(round(x)):,}원"
    if x >= 1:
        return f"{x:,.1f}원"
    return f"{x:.2f}원"


def _axis_won(x: float) -> str:
    if x >= 1e8:
        return f"{x / 1e8:g}억"
    if x >= 1e4:
        return f"{x / 1e4:,.0f}만"
    return f"{x:,.2g}" if x < 10 else f"{x:,.0f}"


def _pct(mult: float) -> str:
    return f"{(mult - 1) * 100:+,.0f}%"


def _time_warp(n_frames: int, accel: float = 2.6, brake: float = 0.08):
    """프레임별 진행도(0→1). 속도가 점점 빨라지다가 마지막 brake 구간에서 감속."""
    import numpy as np
    u = np.linspace(0, 1, n_frames)
    speed = 1 + (accel - 1) * np.clip(u / (1 - brake), 0, 1) ** 1.5
    tail = u > (1 - brake)
    speed[tail] *= 1 - 0.75 * ((u[tail] - (1 - brake)) / brake) ** 2
    prog = np.concatenate([[0], np.cumsum(speed[:-1])])
    return prog / prog[-1], speed / speed.mean()


# ---------------------------------------------------------------- 데이터
def _load_series(symbol: str, years: int, currency: str):
    import pandas as pd
    import yfinance as yf

    end = dt.date.today() + dt.timedelta(days=1)
    start = dt.date.today().replace(year=dt.date.today().year - years)
    df = yf.download(symbol, start=str(start), end=str(end), interval="1d",
                     progress=False, auto_adjust=True)
    if df is None or df.empty:
        raise RuntimeError(f"시세 데이터가 비어있습니다: {symbol}")
    close = df["Close"]
    if isinstance(close, pd.DataFrame):
        close = close.iloc[:, 0]
    close = close.dropna()
    unit = "USD"
    if currency.upper() == "KRW" and not symbol.endswith((".KS", ".KQ")) and symbol != "KRW=X":
        fx = yf.download("KRW=X", start=str(start - dt.timedelta(days=10)), end=str(end),
                         interval="1d", progress=False, auto_adjust=True)
        if fx is not None and not fx.empty:
            fxc = fx["Close"]
            if isinstance(fxc, pd.DataFrame):
                fxc = fxc.iloc[:, 0]
            fxc = fxc.dropna().reindex(close.index.union(fxc.index)).ffill().reindex(close.index)
            close = (close * fxc).dropna()
            unit = "KRW"
        else:
            print("⚠  환율을 못 받아 달러 기준으로 그립니다.")
    elif symbol.endswith((".KS", ".KQ")):
        unit = "KRW"
    return close, unit


def load_csv_series(path: Path):
    """date,price 두 열짜리 CSV(원화 기준) → 시계열. 인터넷이 막혔을 때 직접 넣는 용도."""
    import pandas as pd
    df = pd.read_csv(path)
    s = pd.Series(df.iloc[:, 1].astype(float).values, index=pd.to_datetime(df.iloc[:, 0]))
    return s.sort_index().dropna()


# ---------------------------------------------------------------- 장면 정의
Rows = list  # [(text, color, fontsize), ...]


@dataclass
class Line:
    label: str
    color: str
    values: "object"           # np.ndarray, dates 와 같은 길이
    width: float = 3.2
    dashed: bool = False


@dataclass
class Scene:
    title: str
    subtitle: str
    dates: list
    lines: list                         # lines[0] 이 주인공(머리 점·채우기·사건 점)
    headline: Callable                  # (f_idx, vals) -> [(text,color,size), (text,color,size)]
    board: Callable                     # (f_idx, vals) -> Rows
    outro: Callable                     # (vals) -> Rows
    fmt_axis: Callable = _axis_won
    events: list = field(default_factory=list)   # [(datetime, 문구)]
    baseline: tuple | None = None       # (값, 라벨)
    date_fmt: str = "%Y.%m.%d"
    legend: bool = False
    triumphant: bool = True
    chart_box: tuple = (0.13, 0.355, 0.74, 0.325)


def _interp(arr, f: float) -> float:
    i = int(f)
    if i >= len(arr) - 1:
        return float(arr[-1])
    return float(arr[i] + (arr[i + 1] - arr[i]) * (f - i))


def render_scene(sc: Scene, out_path: Path, seconds: int = 60, intro: float = 2.0,
                 outro: float = 6.0, music: bool = True) -> str | None:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np
    from matplotlib.patches import FancyBboxPatch
    from matplotlib.ticker import FuncFormatter

    from .charts import _setup_korean_font

    if not shutil.which("ffmpeg"):
        print("❌ ffmpeg 가 필요합니다. (Windows: winget install ffmpeg / Mac: brew install ffmpeg)")
        return None
    _setup_korean_font()

    dates = sc.dates
    n = len(dates)
    t_num = np.array([d.timestamp() for d in dates])
    main = sc.lines[0]
    total = int(seconds * FPS)
    n_intro, n_outro = int(intro * FPS), int(outro * FPS)
    n_anim = total - n_intro - n_outro
    prog, speed = _time_warp(n_anim)
    span_days = (dates[-1] - dates[0]).days
    anim_sec = n_anim / FPS

    events = [(d, t) for d, t in sc.events if dates[0] <= d <= dates[-1]]
    ev_idx = [min(int(np.searchsorted(t_num, d.timestamp())), n - 1) for d, _ in events]
    ev_frame = [int(np.searchsorted(prog, ix / (n - 1))) for ix in ev_idx]   # 본편 기준 프레임
    ev_sec = [intro + j / FPS for j in ev_frame]

    # ---------- BGM ----------
    wav = None
    if music:
        try:
            from .bgm import compose_epic, write_wav

            def intensity(s):
                if s < intro:
                    return 0.0
                j = min(int((s - intro) * FPS), n_anim - 1)
                return float(prog[j]) ** 0.8

            audio = compose_epic(seconds, intro, intro + anim_sec, intensity=intensity,
                                 hits=ev_sec, triumphant=sc.triumphant)
            wav = write_wav(out_path.with_suffix(".bgm.wav"), audio)
        except ImportError:
            print("ℹ  BGM 을 넣으려면:  pip install scipy   (일단 무음으로 만듭니다)")

    # ---------- 고정 레이아웃 ----------
    fig = plt.figure(figsize=(W / 120, H / 120), dpi=120, facecolor=BG)
    title_t = fig.text(0.5, 0.925, sc.title, ha="center", va="center", fontsize=40,
                       fontweight="bold", color=FG)
    fig.canvas.draw()
    while title_t.get_window_extent().width > W * 0.92 and title_t.get_fontsize() > 20:
        title_t.set_fontsize(title_t.get_fontsize() - 1)
        fig.canvas.draw()
    fig.text(0.5, 0.885, sc.subtitle, ha="center", va="center", fontsize=17, color=SUB)
    date_txt = fig.text(0.5, 0.828, "", ha="center", va="center", fontsize=58,
                        fontweight="bold", color=main.color, family="monospace")
    head1 = fig.text(0.5, 0.775, "", ha="center", va="center", fontsize=40,
                     fontweight="bold", color=FG)
    head2 = fig.text(0.5, 0.737, "", ha="center", va="center", fontsize=24,
                     fontweight="bold", color=UP)

    ax = fig.add_axes(list(sc.chart_box), facecolor=BG)
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color(GRID)
    ax.tick_params(colors=SUB, labelsize=15, length=0)
    ax.grid(True, color=GRID, linewidth=1)
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: sc.fmt_axis(v)))
    ax.xaxis.set_major_formatter(FuncFormatter(
        lambda v, _: dt.datetime.fromtimestamp(v).strftime("'%y")))
    if sc.baseline:
        ax.axhline(sc.baseline[0], color="#c9ced6", linewidth=1.6, linestyle=(0, (6, 5)),
                   zorder=2.5)
        base_lbl = ax.text(0, sc.baseline[0], f" {sc.baseline[1]}", color="#c9ced6",
                           fontsize=16, va="bottom", ha="left", zorder=6, fontweight="bold")
    plot_lines = []
    for ln in sc.lines[::-1]:
        (pl,) = ax.plot([], [], color=ln.color, linewidth=ln.width, solid_capstyle="round",
                        zorder=3 if ln is main else 2.8,
                        linestyle=(0, (5, 4)) if ln.dashed else "-",
                        label=ln.label)
        plot_lines.append((ln, pl))
    if sc.legend:
        leg = ax.legend(handles=[pl for _, pl in plot_lines[::-1]], loc="upper left",
                        frameon=False, fontsize=19, labelcolor="linecolor", handlelength=1.2)
        for h in leg.legend_handles:
            h.set_linewidth(5)
    fill = None
    glow = ax.scatter([], [], s=900, color=main.color, alpha=0.25, zorder=4, linewidths=0)
    head = ax.scatter([], [], s=140, color="white", zorder=5, edgecolors=main.color,
                      linewidths=3)
    side_heads = ax.scatter([], [], s=70, color="white", zorder=4, linewidths=0)
    ev_dots = ax.scatter([], [], s=70, color="white", zorder=4, linewidths=0)

    banner_box = FancyBboxPatch((0.17, 0.685), 0.66, 0.030,
                                boxstyle="round,pad=0.008,rounding_size=0.02",
                                transform=fig.transFigure, facecolor="#1c2433",
                                edgecolor=main.color, linewidth=2, alpha=0, zorder=10)
    fig.patches.append(banner_box)
    banner_txt = fig.text(0.5, 0.700, "", ha="center", va="center", fontsize=22,
                          fontweight="bold", color=FG, alpha=0, zorder=11)

    # 하단 보드(투자금 환산 등): 최대 4줄
    board_top = sc.chart_box[1] - 0.06
    board_txts = [fig.text(0.5, 0, "", ha="center", va="center", color=FG,
                           fontweight="bold") for _ in range(4)]
    speed_txt = fig.text(0.5, 0, "", ha="center", va="center", fontsize=20, color=SUB)

    def layout_rows(texts, rows, y0, extra=None):
        y = y0
        prev = None
        for t, row in zip(texts, rows + [None] * (len(texts) - len(rows))):
            if row is None:
                t.set_text("")
                continue
            txt, color, size = row
            if prev is not None:
                y -= (prev + size) / 2 * 0.000868 * 1.45
            t.set_position((0.5, y))
            t.set_text(txt)
            t.set_color(color)
            t.set_fontsize(size)
            t.set_fontweight("normal" if size <= 24 else "bold")
            prev = size
        if extra is not None:
            extra.set_position((0.5, y - (prev + 20) / 2 * 0.000868 * 1.6))

    # 엔딩 카드
    end_box = FancyBboxPatch((0.07, 0.38), 0.86, 0.30,
                             boxstyle="round,pad=0.01,rounding_size=0.03",
                             transform=fig.transFigure, facecolor="#121826",
                             edgecolor=main.color, linewidth=3, alpha=0, zorder=20)
    fig.patches.append(end_box)
    end_txts = [fig.text(0.5, 0, "", ha="center", va="center", color=FG, alpha=0, zorder=21)
                for _ in range(5)]
    end_rows = sc.outro([float(ln.values[-1]) for ln in sc.lines])
    heights = [s * 0.000868 * 1.6 for _, _, s in end_rows]
    card_h = sum(heights) + 0.06
    end_box.set_bounds(0.07, 0.53 - card_h / 2, 0.86, card_h)
    y = 0.53 + card_h / 2 - 0.03
    for t, (txt, color, size), hgt in zip(end_txts, end_rows, heights):
        t.set_position((0.5, y - hgt / 2))
        t.set_text(txt)
        t.set_color(color)
        t.set_fontsize(size)
        t.set_fontweight("normal" if size <= 30 else "bold")
        y -= hgt

    all_max = max(float(np.max(ln.values)) for ln in sc.lines)
    first_max = max(float(ln.values[0]) for ln in sc.lines)
    floor = (sc.baseline[0] * 1.25) if sc.baseline else first_max * 1.6
    ymax_cam = floor
    x_cam = None

    out_path.parent.mkdir(parents=True, exist_ok=True)
    tmp = out_path.with_suffix(".tmp.mp4")
    audio_in = ["-i", str(wav)] if wav else ["-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo"]
    audio_codec = (["-af", "loudnorm=I=-14:TP=-1.0:LRA=11"] if wav else []) + \
        ["-c:a", "aac", "-b:a", "192k"]
    cmd = ["ffmpeg", "-y", "-loglevel", "error",
           "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           *audio_in, "-map", "0:v", "-map", "1:a", "-shortest",
           "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-preset", "medium",
           *audio_codec, "-movflags", "+faststart", str(tmp)]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)

    try:
        for k in range(total):
            if k < n_intro:
                p, sp = 0.0, 0.0
            elif k < n_intro + n_anim:
                j = k - n_intro
                p, sp = float(prog[j]), float(speed[j])
            else:
                p, sp = 1.0, 0.0
            f = p * (n - 1)
            i = int(f)
            xh = _interp(t_num, f)
            vals = [_interp(ln.values, f) for ln in sc.lines]
            cur_date = dt.datetime.fromtimestamp(xh)

            vis_max = 0.0
            for ln, pl in plot_lines:
                xs = np.append(t_num[: i + 1], xh)
                ys = np.append(ln.values[: i + 1], _interp(ln.values, f))
                pl.set_data(xs, ys)
                vis_max = max(vis_max, float(ys.max()))
                if ln is main:
                    mx, my = xs, ys

            # 카메라: 화면이 따라가며 확대 (부드럽게)
            target = max(vis_max * 1.18, floor)
            ymax_cam += (target - ymax_cam) * (0.12 if k else 1.0)
            ymax_cam = max(ymax_cam, vis_max * 1.05)
            x_right = xh + max((xh - t_num[0]) * 0.10, 86400 * 20)
            x_cam = x_right if x_cam is None else x_cam + (x_right - x_cam) * 0.25
            x_cam = max(x_cam, xh + 86400 * 5)
            ax.set_xlim(t_num[0], x_cam)
            ax.set_ylim(0, ymax_cam)
            yrs = list(range(dates[0].year + 1, cur_date.year + 1))
            step = 1 if len(yrs) <= 6 else 2
            ax.set_xticks([dt.datetime(y, 1, 1).timestamp() for y in yrs][::step] or [t_num[0]])
            if sc.baseline:
                base_lbl.set_x(t_num[0])

            if fill is not None:
                fill.remove()
            fill = ax.fill_between(mx, my, 0, color=main.color, alpha=0.10, linewidth=0,
                                   zorder=2)
            pulse = 1 + 0.25 * np.sin(k / FPS * 2 * np.pi * 1.5)
            glow.set_offsets([[xh, vals[0]]])
            glow.set_sizes([900 * pulse])
            head.set_offsets([[xh, vals[0]]])
            side_heads.set_offsets([[xh, v] for v in vals[1:]] or np.empty((0, 2)))

            passed = [m for m, ix in enumerate(ev_idx) if ix <= i]
            ev_dots.set_offsets([[t_num[ev_idx[m]], main.values[ev_idx[m]]] for m in passed]
                                or np.empty((0, 2)))

            # 사건 배너: 가장 최근에 지난 사건을 2.5초 동안
            b_alpha, b_text = 0.0, ""
            if passed and k < n_intro + n_anim:
                m = passed[-1]
                age = (k - n_intro - ev_frame[m]) / FPS
                if 0 <= age < 2.5:
                    b_alpha = min(1.0, age / 0.2, (2.5 - age) / 0.3)
                    b_text = f"{events[m][0]:%Y.%m}  {events[m][1]}"
            banner_box.set_alpha(b_alpha * 0.95)
            banner_txt.set_alpha(b_alpha)
            banner_txt.set_text(b_text)

            date_txt.set_text(f"{cur_date:{sc.date_fmt}}")
            (h1, c1, s1), (h2, c2, s2) = sc.headline(f, vals)
            head1.set_text(h1), head1.set_color(c1), head1.set_fontsize(s1)
            head2.set_text(h2), head2.set_color(c2), head2.set_fontsize(s2)
            layout_rows(board_txts, sc.board(f, vals), board_top, speed_txt)
            if sp > 0:
                days_per_sec = span_days / anim_sec * sp
                speed_txt.set_text(f"▶▶ 시간 가속  ·  1초 = {days_per_sec:,.0f}일")
            elif k < n_intro:
                speed_txt.set_text("▶ 곧 시작합니다")
            else:
                speed_txt.set_text("● 실제 시세 기준")

            # 엔딩 카드 페이드인
            if k >= n_intro + n_anim + int(0.6 * FPS):
                a = min(1.0, (k - n_intro - n_anim - int(0.6 * FPS)) / (0.5 * FPS))
                end_box.set_alpha(0.96 * a)
                for t in end_txts:
                    t.set_alpha(a)

            fig.canvas.draw()
            proc.stdin.write(fig.canvas.buffer_rgba().tobytes())
            if k % (FPS * 10) == 0:
                print(f"   … {k // FPS}/{seconds}초 렌더링")
    finally:
        proc.stdin.close()
        proc.wait()
        plt.close(fig)
        if wav:
            Path(wav).unlink(missing_ok=True)

    if proc.returncode != 0:
        print("❌ ffmpeg 인코딩 실패")
        return None
    tmp.replace(out_path)
    return str(out_path)


# ---------------------------------------------------------------- 시나리오
def _peak_row(dates, values, base, fmt):
    import numpy as np
    m = int(np.argmax(values))
    return (f"최고점({dates[m]:%Y.%m})엔 {fmt(values[m])}", SUB, 26) if m < len(values) - 1 \
        and values[m] > values[-1] * 1.15 and values[m] > base else None


def make_timelapse(name: str, out_path: Path, years: int = 10, seconds: int = 60,
                   title: str = "", invest: float = 1_000_000, currency: str = "KRW",
                   intro: float = 2.0, outro: float = 6.0, csv: Path | None = None,
                   start: str | None = None, dca: float | None = None,
                   music: bool = True) -> str | None:
    """단일 종목 타임랩스 MP4. 성공 시 경로, 실패 시 None.

    start : 'YYYY-MM-DD' 를 주면 그날 invest 원을 넣은 '고점매수' 포맷(원금 기준선 표시).
    dca   : 매달 이 금액씩 사는 '적립식' 포맷.
    csv   : 인터넷 대신 그 파일(date,price / 원화)을 사용.
    """
    try:
        import numpy as np
        import pandas as pd
        import matplotlib  # noqa: F401
    except ImportError:
        print("ℹ  영상을 만들려면:  pip install -r requirements-media.txt")
        return None

    symbol = resolve_ticker(name) or name
    try:
        if csv:
            series, unit = load_csv_series(Path(csv)), "KRW"
            if not start:
                series = series[series.index >= series.index[-1] - pd.DateOffset(years=years)]
        else:
            series, unit = _load_series(symbol, years, currency)
    except Exception as e:  # noqa: BLE001
        print(f"⚠  시세 데이터를 못 가져왔습니다({symbol}): {e}")
        print("   인터넷(야후 파이낸스) 접속이 막혀 있으면 --csv 로 시세 파일을 넣어주세요.")
        return None
    if start:
        series = series[series.index >= pd.Timestamp(start)]
    if len(series) < 10:
        print("❌ 시세 데이터가 너무 적습니다.")
        return None

    dates = list(series.index.to_pydatetime())
    price = series.values.astype(float)
    fmt = format_won if unit == "KRW" else (lambda v: f"${v:,.0f}")
    color = COLORS.get(symbol, ACCENT)
    coin = COIN_UNIT.get(symbol, "1주")
    span_txt = f"{dates[0]:%Y.%m.%d} → {dates[-1]:%Y.%m.%d}"
    unit_txt = "원화 기준 · 실제 시세" if unit == "KRW" else "달러 기준 · 실제 시세"
    events = [(dt.datetime.fromisoformat(d), t) for d, t in EVENTS.get(symbol, [])]
    invest_lbl = format_won(invest) if unit == "KRW" else f"${invest:,.0f}"
    years_txt = f"{round((dates[-1] - dates[0]).days / 365.25):.0f}년"

    if dca:
        # 매달 같은 날 dca 원어치 매수
        s = pd.Series(price, index=series.index)
        buy_day = dates[0].day
        buys = s[[d.day == buy_day for d in dates]]
        coins = (dca / buys).reindex(s.index).fillna(0).cumsum().values
        invested = (pd.Series(dca, index=buys.index).reindex(s.index).fillna(0)
                    .cumsum().values)
        value = coins * price
        lines = [Line("평가금액", color, value), Line("투자원금", "#c9ced6", invested,
                                                    width=2.4, dashed=True)]
        title = title or f"매달 {format_won(dca)}씩 {name} 샀으면?"
        dca_lbl = format_won(dca)

        def headline(f, v):
            p = _interp(price, f)
            return [(f"{coin} = {fmt(p)}", FG, 40),
                    (f"누적 원금 {fmt(v[1])}  ({int(round(v[1] / dca))}개월)", SUB, 24)]

        def board(f, v):
            mult = v[0] / v[1]
            return [(f"매달 {dca_lbl}씩 넣었다면 지금", SUB, 24),
                    (fmt(v[0]), UP if mult >= 1 else DOWN, 50),
                    (f"수익률 {_pct(mult)}", UP if mult >= 1 else DOWN, 26)]

        def outro_rows(v):
            mult = v[0] / v[1]
            return [(f"{years_txt} 동안 매달 {dca_lbl}씩", FG, 30),
                    (f"원금 {fmt(v[1])} →", SUB, 30),
                    (fmt(v[0]), UP if mult >= 1 else DOWN, 62),
                    (f"수익률 {_pct(mult)}  ·  ×{mult:,.1f}배", color, 30)]

        sc = Scene(title, f"{span_txt}  ·  매달 {dates[0].day}일 매수 · {unit_txt}", dates,
                   lines, headline, board, outro_rows, events=events,
                   triumphant=value[-1] >= invested[-1], legend=True)
    elif start:
        value = invest * price / price[0]
        title = title or f"{name} {dates[0]:%Y.%m}에 {invest_lbl} 넣었다면?"
        bottom = int(np.argmin(value))
        events = [e for e in events if e[0] > dates[0]]
        if value[bottom] < invest * 0.9:
            events.append((dates[bottom], f"바닥 · 원금 {_pct(value[bottom] / invest)}"))
            rec = np.nonzero(value[bottom:] >= invest)[0]
            if len(rec):
                d = dates[bottom + rec[0]]
                months = (d.year - dates[0].year) * 12 + d.month - dates[0].month
                events.append((d, f"원금 회복! ({months}개월 만)"))
        events.sort()

        def headline(f, v):
            mult = v[0] / invest
            return [(f"{coin} = {fmt(_interp(price, f))}", FG, 40),
                    (f"원금 대비 {_pct(mult)}", UP if mult >= 1 else DOWN, 26)]

        def board(f, v):
            mult = v[0] / invest
            return [(f"{dates[0]:%Y.%m.%d}에 {invest_lbl} 넣었다면 지금", SUB, 24),
                    (fmt(v[0]), UP if mult >= 1 else DOWN, 50)]

        def outro_rows(v):
            mult = v[0] / invest
            rows = [(f"{dates[0]:%Y.%m} {invest_lbl}이", FG, 30),
                    (f"바닥엔 {fmt(value[bottom])}  ({_pct(value[bottom] / invest)})", DOWN, 30),
                    (f"지금 {fmt(v[0])}", UP if mult >= 1 else DOWN, 56),
                    (f"원금 대비 {_pct(mult)}", color, 30)]
            return rows

        sc = Scene(title, f"{span_txt}  ·  {unit_txt}", dates,
                   [Line(name, color, value)], headline, board, outro_rows,
                   events=events, baseline=(invest, f"원금 {invest_lbl}"),
                   triumphant=value[-1] >= invest)
    else:
        title = title or f"{name}을 {years}년 전에 샀으면?"

        def headline(f, v):
            mult = v[0] / price[0]
            return [(f"{coin} = {fmt(v[0])}", FG, 40),
                    (f"{_pct(mult)}  (×{mult:,.1f}배)", UP if mult >= 1 else DOWN, 24)]

        def board(f, v):
            mult = v[0] / price[0]
            return [(f"{years_txt} 전 {invest_lbl} 넣었다면 지금", SUB, 24),
                    (fmt(invest * mult), UP if mult >= 1 else DOWN, 50)]

        def outro_rows(v):
            mult = v[0] / price[0]
            rows = [(f"{years_txt} 전 {invest_lbl}이", FG, 32),
                    (fmt(invest * mult), UP if mult >= 1 else DOWN, 64),
                    (f"수익률 {_pct(mult)}  ·  ×{mult:,.0f}배", color, 30)]
            peak = _peak_row(dates, invest * price / price[0], invest * 1.0, fmt)
            if peak:
                rows.append(peak)
            return rows

        sc = Scene(title, f"{span_txt}  ·  {unit_txt}", dates,
                   [Line(name, color, price)], headline, board, outro_rows,
                   events=events, triumphant=price[-1] >= price[0])

    return render_scene(sc, out_path, seconds, intro, outro, music)


RACE_EVENTS = [
    ("2017-12-01", "비트코인 1차 광풍"),
    ("2020-03-01", "코로나 쇼크 · 전 자산 급락"),
    ("2022-03-01", "미국 금리 인상 시작"),
    ("2024-01-01", "비트코인 현물 ETF 승인"),
    ("2025-10-01", "금·비트코인 동반 사상 최고"),
]

RACE_COLORS = ["#f7931a", "#ffd43b", "#4dabf7", "#69db7c", "#da77f2"]


def make_race(csv: Path, out_path: Path, title: str = "", invest: float = 1_000_000,
              seconds: int = 60, events: list | None = None, note: str = "",
              music: bool = True) -> str | None:
    """여러 자산 수익 레이스. csv: date + 자산별 원화가격 열들(첫 열이 주인공)."""
    import pandas as pd

    df = pd.read_csv(csv)
    df.index = pd.to_datetime(df.iloc[:, 0])
    df = df.iloc[:, 1:].astype(float).dropna()
    dates = list(df.index.to_pydatetime())
    names = list(df.columns)
    vals = {c: invest * df[c].values / df[c].values[0] for c in names}
    lines = [Line(c, RACE_COLORS[k % len(RACE_COLORS)], vals[c], width=3.2 if k == 0 else 2.8)
             for k, c in enumerate(names)]
    invest_lbl = format_won(invest)
    years_txt = f"{round((dates[-1] - dates[0]).days / 365.25):.0f}년"
    title = title or " vs ".join(names) + f", {years_txt} 승자는?"
    color_of = {ln.label: ln.color for ln in lines}

    def ranking(v):
        return sorted(zip(names, v), key=lambda x: -x[1])

    def headline(f, v):
        r = ranking(v)
        return [(f"1위 {r[0][0]}", color_of[r[0][0]], 40),
                (f"{invest_lbl} → {format_won(r[0][1])}  (×{r[0][1] / invest:,.1f}배)",
                 color_of[r[0][0]], 24)]

    def board(f, v):
        rows = [(f"{years_txt} 전 {invest_lbl}씩 넣었다면 지금", SUB, 24)]
        for k, (nm, x) in enumerate(ranking(v)):
            rows.append((f"{k + 1}. {nm}  {format_won(x)}", color_of[nm], 34))
        return rows

    def outro_rows(v):
        r = ranking(v)
        rows = [(f"{years_txt} 전 {invest_lbl}씩, 승자는", FG, 30),
                (r[0][0], color_of[r[0][0]], 66),
                (f"{format_won(r[0][1])}  (×{r[0][1] / invest:,.0f}배)", color_of[r[0][0]], 32)]
        rows.append(("  ·  ".join(f"{nm} ×{x / invest:,.1f}" for nm, x in r[1:]), SUB, 26))
        return rows

    sc = Scene(title, f"{dates[0]:%Y.%m} → {dates[-1]:%Y.%m}  ·  {note or '원화 기준 · 실제 시세'}",
               dates, lines, headline, board, outro_rows,
               events=[(dt.datetime.fromisoformat(d), t) for d, t in (RACE_EVENTS if events is None else events)],
               date_fmt="%Y.%m", legend=True, chart_box=(0.13, 0.40, 0.74, 0.28))
    return render_scene(sc, out_path, seconds, music=music)
