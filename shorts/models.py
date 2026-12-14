"""공통 데이터 모델."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class Article:
    """개별 기사 하나."""
    title: str
    link: str
    source: str                       # 언론사/피드 이름
    published: datetime | None = None
    summary: str = ""

    def age_hours(self, now: datetime) -> float:
        if not self.published:
            return 9999.0
        return max(0.0, (now - self.published).total_seconds() / 3600.0)


@dataclass
class Story:
    """같은 사건을 다룬 기사들을 묶은 '스토리'(순위의 단위)."""
    key_title: str                    # 대표 제목
    articles: list[Article] = field(default_factory=list)
    score: float = 0.0
    signals: dict[str, float] = field(default_factory=dict)  # 점수 세부(coverage 등)

    @property
    def sources(self) -> list[str]:
        return sorted({a.source for a in self.articles})

    @property
    def coverage(self) -> int:
        return len(self.sources)

    @property
    def newest(self) -> Article:
        return min(self.articles, key=lambda a: a.age_hours(datetime.now()))

    def to_dict(self) -> dict:
        return {
            "key_title": self.key_title,
            "score": round(self.score, 4),
            "coverage": self.coverage,
            "sources": self.sources,
            "signals": {k: round(v, 4) for k, v in self.signals.items()},
            "articles": [
                {
                    "title": a.title,
                    "link": a.link,
                    "source": a.source,
                    "published": a.published.isoformat() if a.published else None,
                    "summary": a.summary,
                }
                for a in self.articles
            ],
        }
