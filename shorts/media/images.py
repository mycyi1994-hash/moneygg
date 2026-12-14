"""무료 이미지/영상 소스에서 B-roll 내려받기 (Pexels 우선, Pixabay 백업).

키가 없으면 조용히 건너뜁니다(대신 검색 키워드를 안내에 남김).
경제 소재는 영어 키워드가 더 잘 나옵니다: 'stock market', 'chart', 'won', ...
"""

from __future__ import annotations

from pathlib import Path

import requests

from ..util import http_get


def fetch_images(keywords: list[str], out_dir: Path, cfg: dict,
                 per_keyword: int = 3) -> list[str]:
    out_dir.mkdir(parents=True, exist_ok=True)
    keys = cfg.get("api_keys") or {}
    pexels = keys.get("pexels", "")
    pixabay = keys.get("pixabay", "")

    saved: list[str] = []
    for kw in keywords:
        urls: list[str] = []
        if pexels:
            urls = _pexels_search(kw, pexels, per_keyword)
        if not urls and pixabay:
            urls = _pixabay_search(kw, pixabay, per_keyword)
        for idx, url in enumerate(urls):
            p = _download(url, out_dir, f"{_safe(kw)}_{idx+1}")
            if p:
                saved.append(p)
    if not (pexels or pixabay):
        print("ℹ  이미지 API 키가 없어 이미지 다운로드는 건너뜁니다. "
              "(docs/04_API키_발급.md 참고. 없어도 나머지는 진행됩니다.)")
    return saved


def _pexels_search(query: str, api_key: str, n: int) -> list[str]:
    r = http_get("https://api.pexels.com/v1/search",
                 params={"query": query, "per_page": n, "locale": "ko-KR"},
                 headers={"Authorization": api_key})
    if r is None:
        return []
    try:
        photos = r.json().get("photos", [])
        return [p["src"]["large"] for p in photos]
    except Exception:  # noqa: BLE001
        return []


def _pixabay_search(query: str, api_key: str, n: int) -> list[str]:
    r = http_get("https://pixabay.com/api/",
                 params={"key": api_key, "q": query, "per_page": max(3, n),
                         "image_type": "photo", "lang": "ko"})
    if r is None:
        return []
    try:
        hits = r.json().get("hits", [])[:n]
        return [h["largeImageURL"] for h in hits]
    except Exception:  # noqa: BLE001
        return []


def _download(url: str, out_dir: Path, stem: str) -> str | None:
    try:
        r = requests.get(url, timeout=30)
        r.raise_for_status()
    except Exception:  # noqa: BLE001
        return None
    ext = ".jpg"
    if ".png" in url.lower():
        ext = ".png"
    path = out_dir / f"{stem}{ext}"
    path.write_bytes(r.content)
    return str(path)


def _safe(s: str) -> str:
    return "".join(c if c.isalnum() else "_" for c in s)[:30]
