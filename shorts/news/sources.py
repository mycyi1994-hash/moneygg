"""뉴스/데이터 소스: RSS(표준 라이브러리 파싱), GDELT, CoinGecko, 네이버.

모든 함수는 실패해도 예외를 던지지 않고 빈 리스트/기본값을 돌려주도록 설계했습니다.
(피드 하나가 죽어도 아침 다이제스트는 계속 만들어져야 하므로.)
"""

from __future__ import annotations

import xml.etree.ElementTree as ET
from datetime import datetime, timedelta

from ..models import Article
from ..util import clean_text, http_get, parse_date

# RSS/Atom 네임스페이스 태그를 무시하고 로컬 태그명만 보기 위한 헬퍼
def _localname(tag: str) -> str:
    return tag.rsplit("}", 1)[-1].lower()


def _find_text(elem: ET.Element, *names: str) -> str:
    names_l = {n.lower() for n in names}
    for child in elem.iter():
        if _localname(child.tag) in names_l:
            # Atom <link href="...">
            if _localname(child.tag) == "link" and not (child.text or "").strip():
                href = child.attrib.get("href")
                if href:
                    return href.strip()
            if child.text and child.text.strip():
                return child.text.strip()
    return ""


def fetch_rss(name: str, url: str) -> list[Article]:
    """RSS 2.0 또는 Atom 피드를 파싱해 Article 리스트로."""
    resp = http_get(url)
    if resp is None:
        return []
    try:
        # 인코딩 자동 판별(한국 피드는 utf-8 또는 euc-kr 혼재)
        content = resp.content
        root = ET.fromstring(content)
    except ET.ParseError:
        try:
            root = ET.fromstring(resp.text)
        except Exception:  # noqa: BLE001
            print(f"   (건너뜀) RSS 파싱 실패: {name}")
            return []

    items: list[Article] = []
    for elem in root.iter():
        if _localname(elem.tag) not in ("item", "entry"):
            continue
        title = clean_text(_find_text(elem, "title"))
        if not title:
            continue
        link = _find_text(elem, "link", "guid")
        summary = clean_text(_find_text(elem, "description", "summary", "content"))
        date_raw = _find_text(elem, "pubDate", "published", "updated", "date")
        items.append(Article(
            title=title,
            link=link,
            source=name,
            published=parse_date(date_raw),
            summary=summary[:300],
        ))
    return items


def fetch_all_rss(feeds: list[dict]) -> list[Article]:
    out: list[Article] = []
    for feed in feeds:
        name = feed.get("name") or feed.get("url", "RSS")
        url = feed.get("url", "")
        if not url:
            continue
        got = fetch_rss(name, url)
        print(f"   · {name}: {len(got)}건")
        out.extend(got)
    return out


def fetch_gdelt(keywords: list[str], window_hours: int = 24, maxrecords: int = 60) -> list[Article]:
    """GDELT DOC 2.0 — 한국어 경제 기사(키 불필요). '떡상 중' 주제 보강용."""
    query_terms = " OR ".join(f'"{k}"' for k in keywords[:6]) if keywords else "경제"
    query = f"({query_terms}) sourcelang:korean"
    resp = http_get(
        "https://api.gdeltproject.org/api/v2/doc/doc",
        params={
            "query": query,
            "mode": "artlist",
            "format": "json",
            "maxrecords": str(maxrecords),
            "timespan": f"{window_hours}h",
            "sort": "datedesc",
        },
    )
    if resp is None:
        return []
    try:
        data = resp.json()
    except Exception:  # noqa: BLE001
        return []
    out: list[Article] = []
    for a in data.get("articles", []):
        title = clean_text(a.get("title", ""))
        if not title:
            continue
        pub = None
        seendate = a.get("seendate", "")
        # 형식: 20260706T090000Z
        try:
            pub = datetime.strptime(seendate, "%Y%m%dT%H%M%SZ").astimezone().replace(tzinfo=None)
        except Exception:  # noqa: BLE001
            pub = None
        out.append(Article(title=title, link=a.get("url", ""),
                            source=f"GDELT/{a.get('domain', 'web')}", published=pub))
    return out


def fetch_coingecko_trending(demo_key: str = "") -> list[Article]:
    """CoinGecko 24시간 인기 코인 → 스토리 후보로."""
    headers = {"x-cg-demo-api-key": demo_key} if demo_key else {}
    resp = http_get("https://api.coingecko.com/api/v3/search/trending", headers=headers)
    if resp is None:
        return []
    try:
        data = resp.json()
    except Exception:  # noqa: BLE001
        return []
    now = datetime.now()
    out: list[Article] = []
    for c in data.get("coins", [])[:7]:
        item = c.get("item", {})
        name = item.get("name")
        symbol = (item.get("symbol") or "").upper()
        if not name:
            continue
        rank = item.get("market_cap_rank")
        title = f"{name}({symbol}) 24시간 검색 급상승" + (f" · 시총 {rank}위" if rank else "")
        out.append(Article(
            title=title,
            link=f"https://www.coingecko.com/en/coins/{item.get('id', '')}",
            source="CoinGecko-트렌딩",
            published=now,
            summary="CoinGecko 24시간 인기 코인",
        ))
    return out


def fetch_naver_news(keyword: str, client_id: str, client_secret: str,
                     display: int = 20) -> tuple[list[Article], int]:
    """네이버 뉴스 검색 API. (기사들, total=색인된 총 기사수) 반환. total 은 '화제성' 신호."""
    if not client_id or not client_secret:
        return [], 0
    resp = http_get(
        "https://openapi.naver.com/v1/search/news.json",
        params={"query": keyword, "display": display, "sort": "date"},
        headers={"X-Naver-Client-Id": client_id, "X-Naver-Client-Secret": client_secret},
    )
    if resp is None:
        return [], 0
    try:
        data = resp.json()
    except Exception:  # noqa: BLE001
        return [], 0
    total = int(data.get("total", 0))
    out: list[Article] = []
    for it in data.get("items", []):
        out.append(Article(
            title=clean_text(it.get("title", "")),
            link=it.get("originallink") or it.get("link", ""),
            source=f"네이버:{keyword}",
            published=parse_date(it.get("pubDate")),
            summary=clean_text(it.get("description", ""))[:300],
        ))
    return out, total


def within_window(articles: list[Article], window_hours: int) -> list[Article]:
    """최근 window_hours 이내 기사만. 날짜 없는 건 최근으로 간주(포함)."""
    now = datetime.now()
    cutoff = now - timedelta(hours=window_hours)
    kept = []
    for a in articles:
        if a.published is None or a.published >= cutoff:
            kept.append(a)
    return kept
