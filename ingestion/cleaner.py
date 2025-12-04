"""HTML -> Clean text utilities for news articles."""
from bs4 import BeautifulSoup
from readability import Document
from typing import Dict
import re

def html_to_text(html: str) -> Dict:
    """Return cleaned text and a short summary from raw HTML."""
    if not html:
        return {"title": None, "text": "", "summary": ""}

    try:
        doc = Document(html)
        title = doc.short_title()
        content = doc.summary()
    except Exception:
        # fallback
        soup = BeautifulSoup(html, "html.parser")
        title = soup.title.string if soup.title else None
        content = str(soup.body) if soup.body else html

    soup = BeautifulSoup(content, "html.parser")
    # remove scripts/styles
    for s in soup(["script", "style"]):
        s.decompose()
    text = soup.get_text(separator=" ")
    # normalize whitespace
    text = re.sub(r"\s+", " ", text).strip()
    summary = text[:400]
    return {"title": title, "text": text, "summary": summary}
