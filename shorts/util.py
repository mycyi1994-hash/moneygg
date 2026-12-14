"""공통 유틸리티: HTTP 요청, 텍스트 정리, 날짜 파싱, 슬러그."""

from __future__ import annotations

import re
import unicodedata
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime

import requests

USER_AGENT = "shorts-news-bot/0.1 (+https://github.com/)"
DEFAULT_TIMEOUT = 15


def http_get(url: str, *, params: dict | None = None, headers: dict | None = None,
             timeout: int = DEFAULT_TIMEOUT) -> requests.Response | None:
    """GET 요청. 실패하면 None 을 돌려주고 죽지 않는다(피드 하나 죽어도 전체는 계속)."""
    h = {"User-Agent": USER_AGENT}
    if headers:
        h.update(headers)
    try:
        r = requests.get(url, params=params, headers=h, timeout=timeout)
        r.raise_for_status()
        return r
    except Exception as e:  # noqa: BLE001 - 네트워크 오류는 조용히 건너뜀
        print(f"   (건너뜀) 요청 실패: {url}  → {type(e).__name__}")
        return None


_TAG_RE = re.compile(r"<[^>]+>")
_WS_RE = re.compile(r"\s+")


def clean_text(s: str) -> str:
    """HTML 태그/엔티티/공백 정리 (네이버 결과의 <b> 태그 등)."""
    if not s:
        return ""
    s = _TAG_RE.sub("", s)
    s = (s.replace("&lt;", "<").replace("&gt;", ">").replace("&amp;", "&")
           .replace("&quot;", '"').replace("&#39;", "'").replace("&apos;", "'")
           .replace("&nbsp;", " "))
    return _WS_RE.sub(" ", s).strip()


def parse_date(raw: str | None) -> datetime | None:
    """RSS 의 다양한 날짜 형식을 datetime(로컬 tz-naive)으로."""
    if not raw:
        return None
    raw = raw.strip()
    # RFC822 (RSS 표준): "Mon, 06 Jul 2026 09:00:00 +0900"
    try:
        dt = parsedate_to_datetime(raw)
        if dt is not None:
            return _to_naive_local(dt)
    except Exception:  # noqa: BLE001
        pass
    # ISO8601 (Atom): "2026-07-06T09:00:00+09:00"
    for fmt in ("%Y-%m-%dT%H:%M:%S%z", "%Y-%m-%dT%H:%M:%SZ",
                "%Y-%m-%d %H:%M:%S", "%Y-%m-%dT%H:%M:%S"):
        try:
            dt = datetime.strptime(raw, fmt)
            return _to_naive_local(dt)
        except ValueError:
            continue
    return None


def _to_naive_local(dt: datetime) -> datetime:
    """tz 정보를 로컬 시간으로 변환 후 naive 로 통일 (비교 편의)."""
    if dt.tzinfo is not None:
        dt = dt.astimezone().replace(tzinfo=None)
    return dt


def now_local() -> datetime:
    return datetime.now()


def korean_syllable_count(text: str) -> int:
    """공백 제외 한국어 음절(글자) 수. 분량 계산의 기준."""
    return sum(1 for ch in text if not ch.isspace())


_SLUG_STRIP = re.compile(r"[^0-9a-zA-Z가-힣]+")


def slugify(title: str, maxlen: int = 40) -> str:
    """제목 → 폴더 이름으로 쓸 수 있는 안전한 슬러그."""
    title = unicodedata.normalize("NFC", title)
    s = _SLUG_STRIP.sub("_", title).strip("_")
    return s[:maxlen] or "story"
