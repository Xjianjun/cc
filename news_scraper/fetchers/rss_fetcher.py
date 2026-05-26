"""RSS feed fetcher — parses XML feeds into article dicts."""

import logging
import feedparser
import requests
from config import REQUEST_TIMEOUT, USER_AGENT, MAX_RETRIES

logger = logging.getLogger(__name__)


def fetch_rss(site):
    """Fetch and parse an RSS feed. Returns list of article dicts."""
    name = site["name"]
    url = site["url"]
    articles = []

    headers = {"User-Agent": USER_AGENT}

    for attempt in range(MAX_RETRIES + 1):
        try:
            resp = requests.get(url, headers=headers, timeout=REQUEST_TIMEOUT)
            resp.raise_for_status()
            feed = feedparser.parse(resp.content)

            if feed.bozo and not feed.entries:
                logger.warning(f"  {name}: RSS parse error — {feed.bozo_exception}")
                return articles

            for entry in feed.entries:
                title = entry.get("title", "").strip()
                link = entry.get("link", "").strip()
                summary = entry.get("summary", "").strip()
                # Strip HTML tags from summary
                import re
                summary = re.sub(r"<[^>]+>", "", summary)[:300]

                if title and link:
                    articles.append({
                        "source": name,
                        "title": title,
                        "url": link,
                        "summary": summary,
                    })

            logger.info(f"  {name}: {len(articles)} articles from RSS")
            return articles

        except requests.RequestException as e:
            if attempt < MAX_RETRIES:
                logger.warning(f"  {name}: retry after error — {e}")
            else:
                logger.error(f"  {name}: fetch failed — {e}")

    return articles
