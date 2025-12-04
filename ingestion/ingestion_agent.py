"""LangGraph-style ingestion agent (skeleton).

This module exposes a simple function `process_entry` that performs cleaning and
returns a normalized article dict suitable for downstream stages.
"""
from typing import Dict
from .cleaner import html_to_text

def process_entry(raw_entry: Dict, raw_html_fetcher=None) -> Dict:
    """Process a raw feed entry. raw_html_fetcher(url)->html can be provided.

    Returns: normalized article dict
    """
    url = raw_entry.get("url")
    html = None
    if raw_html_fetcher and url:
        try:
            html = raw_html_fetcher(url)
        except Exception:
            html = None

    # if feed gives summary/html use it
    if not html:
        html = raw_entry.get("summary") or raw_entry.get("content")

    cleaned = html_to_text(html) if html else {"title": raw_entry.get("title"), "text": ""}
    article = {
        "source": raw_entry.get("source"),
        "url": url,
        "title": cleaned.get("title") or raw_entry.get("title"),
        "text": cleaned.get("text"),
        "summary": cleaned.get("summary"),
        "published": raw_entry.get("published"),
        "raw": raw_entry,
    }
    return article
