"""HTML page fetcher — scrapes news listing pages for article links."""

import logging
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup
from config import REQUEST_TIMEOUT, USER_AGENT, MAX_RETRIES

logger = logging.getLogger(__name__)


def fetch_html(site):
    """Scrape a news listing page. Returns list of article dicts."""
    name = site["name"]
    url = site["url"]
    selector = site["article_selector"]
    articles = []
    seen = set()

    headers = {"User-Agent": USER_AGENT}

    for attempt in range(MAX_RETRIES + 1):
        try:
            resp = requests.get(url, headers=headers, timeout=REQUEST_TIMEOUT)
            resp.raise_for_status()
            soup = BeautifulSoup(resp.content, "html.parser")

            for link in soup.select(selector):
                title = (link.get_text(strip=True) or "").strip()
                href = (link.get("href") or "").strip()

                if not title or not href or len(title) < 10:
                    continue

                full_url = urljoin(url, href)

                if full_url in seen:
                    continue
                seen.add(full_url)

                articles.append({
                    "source": name,
                    "title": title,
                    "url": full_url,
                    "summary": "",
                })

            logger.info(f"  {name}: {len(articles)} articles from HTML")
            return articles

        except requests.RequestException as e:
            if attempt < MAX_RETRIES:
                logger.warning(f"  {name}: retry after error — {e}")
            else:
                logger.error(f"  {name}: fetch failed — {e}")

    return articles
