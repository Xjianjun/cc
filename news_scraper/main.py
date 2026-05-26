#!/usr/bin/env python3
"""PV News Scraper — fetch, filter, and save PV mounting/tracker industry news.

Usage: python3 main.py [--dry-run]
"""

import sys
import os
import logging
from datetime import date

# Ensure we can import from the scraper package
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from config import RSS_SITES, HTML_SITES, LOG_FILE
from fetchers.rss_fetcher import fetch_rss
from fetchers.html_fetcher import fetch_html
from filters import filter_articles
from output import append_to_csv

logger = logging.getLogger("scraper")


def setup_logging():
    os.makedirs(os.path.dirname(LOG_FILE), exist_ok=True)
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(message)s",
        handlers=[
            logging.FileHandler(LOG_FILE, encoding="utf-8"),
            logging.StreamHandler(),
        ],
    )


def main():
    setup_logging()
    today = date.today().isoformat()
    logger.info(f"=== PV News Scraper — {today} ===")

    all_articles = []

    # Phase 1: Fetch RSS feeds
    logger.info(f"Fetching {len(RSS_SITES)} RSS feeds...")
    for site in RSS_SITES:
        articles = fetch_rss(site)
        all_articles.extend(articles)

    # Phase 2: Fetch HTML pages
    logger.info(f"Fetching {len(HTML_SITES)} HTML pages...")
    for site in HTML_SITES:
        articles = fetch_html(site)
        all_articles.extend(articles)

    logger.info(f"Total raw articles: {len(all_articles)}")

    # Phase 3: Filter by keywords
    filtered = filter_articles(all_articles)
    logger.info(f"After filtering: {len(filtered)} relevant articles")

    # Phase 4: Save to CSV
    append_to_csv(filtered, today)

    logger.info("Done.")


if __name__ == "__main__":
    main()
