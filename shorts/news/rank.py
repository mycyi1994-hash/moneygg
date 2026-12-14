"""기사 묶기(클러스터링) + '핫함' 점수 계산.

핵심 아이디어:
  1) 비슷한 제목의 기사들을 같은 '스토리'로 묶는다 (여러 언론사가 다룸 = 핫함).
  2) 스토리마다 점수를 매긴다:
       coverage(몇 개 언론사) + recency(최신성) + naver/gdelt 볼륨(선택).
"""

from __future__ import annotations

import math
import re
from datetime import datetime

from ..models import Article, Story

# 제목에서 의미 없는 말 + '사건을 특정하지 못하는' 일반 등락/보도 단어를 불용어로.
# (이런 단어로 묶으면 서로 다른 사건이 잘못 합쳐지므로 제외한다.)
_STOPWORDS = {
    # 일반
    "속보", "단독", "종합", "그리고", "하지만", "관련", "오늘", "이날", "기자",
    "뉴스", "사진", "영상", "및", "등", "년", "월", "일", "것", "수", "더",
    # 등락/보도 상투어 (사건 식별력이 없음)
    "상승", "하락", "급등", "급락", "상승세", "하락세", "강세", "약세", "마감",
    "돌파", "전망", "발표", "출시", "공개", "예상", "기록", "최고", "최대", "최저",
    "전년", "대비", "이유", "분석", "정리", "총정리", "이것", "무슨",
}
# 붙는 조사(끝 1글자)를 떼어내 '매수에' → '매수' 처럼 정규화하기 위한 목록
_JOSA = {"은", "는", "이", "가", "을", "를", "에", "의", "로", "도", "과", "와", "만"}
_TOKEN_RE = re.compile(r"[0-9a-zA-Z가-힣]+")


def _stem(token: str) -> str:
    """길이 3자 이상이면 끝의 조사 1글자를 떼어 정규화."""
    if len(token) >= 3 and token[-1] in _JOSA:
        return token[:-1]
    return token


def _tokens(title: str) -> set[str]:
    """제목을 유의미한 토큰 집합으로. (기호 제거, 2글자+, 불용어 제외, 조사 정규화)"""
    out = set()
    for t in _TOKEN_RE.findall(title):
        t = _stem(t)
        if len(t) < 2 or t in _STOPWORDS:
            continue
        out.add(t)
    return out


def _similarity(a: set[str], b: set[str]) -> float:
    """자카드 유사도."""
    if not a or not b:
        return 0.0
    inter = len(a & b)
    union = len(a | b)
    return inter / union if union else 0.0


def cluster(articles: list[Article], threshold: float = 0.35) -> list[Story]:
    """제목 유사도로 기사들을 스토리로 묶는다 (그리디).

    병합 기준(둘 중 하나면 같은 사건으로 봄):
      · 핵심 토큰을 2개 이상 공유 (고유명사 2개가 겹치면 사실상 같은 사건), 또는
      · 자카드 유사도 >= threshold.
    한 단어(예: '상승')만 겹치는 서로 다른 사건이 잘못 합쳐지는 걸 막는다.
    """
    token_cache = [(_tokens(a.title), a) for a in articles]
    stories: list[Story] = []
    story_tokens: list[set[str]] = []

    for toks, art in token_cache:
        best_i, best_score = -1, 0.0
        for i, stoks in enumerate(story_tokens):
            shared = len(toks & stoks)
            sim = _similarity(toks, stoks)
            if _same_link(stories[i], art):
                best_i, best_score = i, 1.0
                break
            if shared >= 2 or sim >= threshold:
                # 더 잘 맞는 스토리를 고르기 위해 점수화(공유 토큰 수 우선)
                score = shared + sim
                if score > best_score:
                    best_i, best_score = i, score
        if best_i >= 0:
            stories[best_i].articles.append(art)
            story_tokens[best_i] |= toks
        else:
            stories.append(Story(key_title=art.title, articles=[art]))
            story_tokens.append(set(toks))
    # 대표 제목을 '가장 최신 기사' 제목으로 갱신
    now = datetime.now()
    for s in stories:
        s.key_title = min(s.articles, key=lambda a: a.age_hours(now)).title
    return stories


def _same_link(story: Story, art: Article) -> bool:
    return any(a.link and a.link == art.link for a in story.articles)


def _norm(values: list[float]) -> list[float]:
    """0~1 정규화 (최댓값 기준)."""
    if not values:
        return []
    m = max(values)
    if m <= 0:
        return [0.0] * len(values)
    return [v / m for v in values]


def score_stories(stories: list[Story], weights: dict[str, float],
                  naver_volume: dict[str, int] | None = None,
                  gdelt_hits: dict[str, int] | None = None) -> list[Story]:
    """스토리 점수화. weights 예: {coverage,recency,naver_volume,gdelt_volume}."""
    now = datetime.now()
    naver_volume = naver_volume or {}
    gdelt_hits = gdelt_hits or {}

    coverage_raw = [float(s.coverage) for s in stories]
    recency_raw = [math.exp(-s.newest.age_hours(now) / 6.0) for s in stories]  # τ=6h
    naver_raw = [math.log1p(_match_volume(s, naver_volume)) for s in stories]
    gdelt_raw = [float(_match_count(s, gdelt_hits)) for s in stories]

    cov, rec = _norm(coverage_raw), _norm(recency_raw)
    nav, gde = _norm(naver_raw), _norm(gdelt_raw)

    w = weights
    for i, s in enumerate(stories):
        signals = {
            "coverage": cov[i],
            "recency": rec[i],
            "naver_volume": nav[i],
            "gdelt_volume": gde[i],
        }
        s.signals = signals
        s.score = (
            w.get("coverage", 0.45) * signals["coverage"]
            + w.get("recency", 0.25) * signals["recency"]
            + w.get("naver_volume", 0.15) * signals["naver_volume"]
            + w.get("gdelt_volume", 0.15) * signals["gdelt_volume"]
        )
    stories.sort(key=lambda s: s.score, reverse=True)
    return stories


def _match_volume(story: Story, naver_volume: dict[str, int]) -> float:
    """스토리 토큰과 겹치는 네이버 키워드의 최대 total."""
    toks = _tokens(story.key_title)
    best = 0
    for kw, total in naver_volume.items():
        if kw in toks or any(kw in t for t in toks):
            best = max(best, total)
    return float(best)


def _match_count(story: Story, gdelt_hits: dict[str, int]) -> int:
    toks = _tokens(story.key_title)
    best = 0
    for kw, cnt in gdelt_hits.items():
        if kw in toks:
            best = max(best, cnt)
    return best
