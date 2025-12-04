"""Simple RSS fetcher.

Usage:
  from ingestion.fetch_rss import fetch_feed
  entries = fetch_feed(url)
"""
import feedparser
import requests
from typing import List, Dict

def fetch_feed(url: str, timeout: int = 10) -> List[Dict]:
    """Fetch RSS/Atom feed and return list of entries with minimal fields."""
    try:
        parsed = feedparser.parse(url)
    except Exception:
        return []

    entries = []
    for e in parsed.entries:
        raw = {
            "id": e.get("id") or e.get("guid") or e.get("link"),
            "url": e.get("link"),
            "title": e.get("title"),
            "published": e.get("published"),
            "summary": e.get("summary"),
            "source": parsed.feed.get("title"),
        }
        entries.append(raw)
    return entries
