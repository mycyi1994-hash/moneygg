"""오늘의 경제 뉴스 Top N 다이제스트 생성."""

from __future__ import annotations

import json
from collections import Counter
from datetime import datetime
from pathlib import Path

from ..config import OUTPUT_DIR, api_key
from ..models import Story
from . import sources
from .rank import _tokens, cluster, score_stories


def build_digest(cfg: dict) -> list[Story]:
    news_cfg = cfg.get("news", {})
    window = int(news_cfg.get("window_hours", 24))
    keywords = news_cfg.get("keywords", [])

    print("① RSS 수집 중…")
    articles = sources.fetch_all_rss(news_cfg.get("rss_feeds", []))

    # 네이버 뉴스(선택) — 키워드별 화제성(total) 신호도 함께 수집
    naver_volume: dict[str, int] = {}
    cid = api_key(cfg, "naver_client_id")
    csec = api_key(cfg, "naver_client_secret")
    if cid and csec:
        print("② 네이버 뉴스 보강 중…")
        for kw in keywords[:8]:
            arts, total = sources.fetch_naver_news(kw, cid, csec, display=10)
            articles.extend(arts)
            naver_volume[kw] = total

    # GDELT(선택) — 전세계 기사량으로 화제성 보강
    gdelt_hits: dict[str, int] = {}
    if news_cfg.get("use_gdelt", True):
        print("③ GDELT(글로벌 화제성) 수집 중…")
        gdelt_arts = sources.fetch_gdelt(keywords, window_hours=window)
        articles.extend(gdelt_arts)
        # 키워드별 등장 횟수 = 간이 화제성
        text_blob = " ".join(a.title for a in gdelt_arts)
        for kw in keywords:
            gdelt_hits[kw] = text_blob.count(kw)

    # CoinGecko(선택) — 인기 코인
    if news_cfg.get("use_coingecko", True):
        print("④ CoinGecko 인기 코인 수집 중…")
        articles.extend(sources.fetch_coingecko_trending(api_key(cfg, "coingecko_demo")))

    print(f"   → 총 {len(articles)}건 수집")

    # 최근 window 시간 이내만
    articles = sources.within_window(articles, window)

    # 클러스터링 + 점수
    print("⑤ 사건별로 묶고 순위 매기는 중…")
    threshold = float(cfg.get("ranking", {}).get("cluster_similarity", 0.35))
    stories = cluster(articles, threshold=threshold)
    weights = cfg.get("ranking", {}).get("weights", {})
    stories = score_stories(stories, weights, naver_volume, gdelt_hits)

    top_n = int(news_cfg.get("top_n", 10))
    return stories[:top_n]


def _keywords_of(story: Story, k: int = 5) -> list[str]:
    toks = list(_tokens(story.key_title))
    # 등장 빈도 높은 토큰 우선(제목 여러 개일 때)
    c = Counter()
    for a in story.articles:
        c.update(_tokens(a.title))
    ranked = [w for w, _ in c.most_common()]
    return ranked[:k] or toks[:k]


def render_markdown(stories: list[Story], date_str: str) -> str:
    lines = [f"# 📈 오늘의 경제 뉴스 Top {len(stories)}  ({date_str})", ""]
    lines.append("> 원하는 번호를 골라 이렇게 말하세요:  `python -m shorts brief 3`  (또는 Claude Code에게 \"3번으로 쇼츠 만들어줘\")")
    lines.append("")
    for i, s in enumerate(stories, 1):
        kw = ", ".join(_keywords_of(s))
        lines.append(f"## {i}. {s.key_title}")
        lines.append(f"- 🔥 점수 **{s.score:.3f}**  ·  다룬 곳 **{s.coverage}곳** ({', '.join(s.sources[:6])})")
        lines.append(f"- 🏷️ 키워드: {kw}")
        # 대표 링크 몇 개
        for a in s.articles[:3]:
            when = a.published.strftime("%m/%d %H:%M") if a.published else "시간미상"
            if a.link:
                lines.append(f"- [{when}] [{a.source}] {a.title}  \n  {a.link}")
        lines.append("")
    return "\n".join(lines)


def save_digest(stories: list[Story], when: datetime | None = None) -> tuple[Path, Path]:
    when = when or datetime.now()
    date_str = when.strftime("%Y-%m-%d")
    out_dir = OUTPUT_DIR / "digest"
    out_dir.mkdir(parents=True, exist_ok=True)

    json_path = out_dir / f"{date_str}.json"
    md_path = out_dir / f"{date_str}.md"

    payload = {
        "date": date_str,
        "generated_at": when.isoformat(),
        "count": len(stories),
        "stories": [s.to_dict() for s in stories],
    }
    json_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    md_path.write_text(render_markdown(stories, date_str), encoding="utf-8")
    return md_path, json_path


def load_latest_digest() -> dict | None:
    out_dir = OUTPUT_DIR / "digest"
    if not out_dir.exists():
        return None
    files = sorted(out_dir.glob("*.json"))
    if not files:
        return None
    return json.loads(files[-1].read_text(encoding="utf-8"))
