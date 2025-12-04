"""Basic CRUD helpers for News and Entities."""
from .db import SessionLocal
from .models import News, Entity

def upsert_news(session, url: str, title: str, text: str, source: str, published_at: str, metadata: dict = None):
    obj = session.query(News).filter(News.url == url).first()
    if obj:
        obj.title = title
        obj.text = text
        obj.metadata = metadata or obj.metadata
    else:
        obj = News(url=url, title=title, text=text, source=source, published_at=published_at, metadata=metadata or {})
        session.add(obj)
        session.flush()
    return obj

def add_entities(session, news_id: int, entities: list):
    for e in entities:
        ent = Entity(news_id=news_id, type=e.get("label") or e.get("type"), text=e.get("text"), canonical=e.get("canonical"), confidence=e.get("score") or 0.0)
        session.add(ent)
    session.commit()


def get_news_by_id(session, news_id: int):
    return session.query(News).filter(News.id == news_id).first()

