"""Keyword-based filtering for PV mounting/tracker related articles."""

import logging
from config import MOUNTING_KEYWORDS, COMPANY_KEYWORDS

logger = logging.getLogger(__name__)


def filter_articles(articles):
    """Filter articles by keywords. Each article gets a match list and category."""
    filtered = []

    for art in articles:
        text = (art["title"] + " " + art["summary"]).lower()
        matched = []

        for kw in MOUNTING_KEYWORDS:
            if kw.lower() in text:
                matched.append(kw)

        # Determine category
        category = "other"
        if matched:
            category = "tech"

        # Check for company/product angle
        for kw in COMPANY_KEYWORDS:
            if kw.lower() in text:
                if category == "tech":
                    category = "tech+biz"
                else:
                    category = "biz"
                matched.append(kw)

        if matched:
            art["keywords_matched"] = ", ".join(matched[:6])
            art["category"] = category
            filtered.append(art)

    return filtered
