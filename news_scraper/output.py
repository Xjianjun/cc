"""CSV output — read/write the cumulative results file."""

import csv
import os
import logging
from datetime import date
from config import CSV_FILE, CSV_HEADERS

logger = logging.getLogger(__name__)


def load_existing_urls():
    """Return set of URLs already in the CSV for dedup."""
    urls = set()
    if not os.path.exists(CSV_FILE):
        return urls

    try:
        with open(CSV_FILE, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                u = row.get("url", "").strip()
                if u:
                    urls.add(u)
    except Exception:
        logger.debug("Could not read existing CSV for dedup")
    return urls


def append_to_csv(articles, today=None):
    """Append new articles to CSV, deduplicating by URL."""
    if not articles:
        logger.info("No new articles to write.")
        return

    if today is None:
        today = date.today().isoformat()

    existing_urls = load_existing_urls()
    new_count = 0
    file_exists = os.path.exists(CSV_FILE)

    os.makedirs(os.path.dirname(CSV_FILE), exist_ok=True)

    with open(CSV_FILE, "a", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=CSV_HEADERS)
        if not file_exists:
            writer.writeheader()

        for art in articles:
            if art["url"] in existing_urls:
                continue
            existing_urls.add(art["url"])
            writer.writerow({
                "date": today,
                "source": art["source"],
                "title": art["title"],
                "url": art["url"],
                "summary": art.get("summary", ""),
                "keywords_matched": art.get("keywords_matched", ""),
                "category": art.get("category", ""),
            })
            new_count += 1

    logger.info(f"Wrote {new_count} new articles to {CSV_FILE}")
