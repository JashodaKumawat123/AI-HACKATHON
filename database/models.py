from sqlalchemy import Column, Integer, String, DateTime, Text, ForeignKey, JSON, Float
from sqlalchemy.orm import relationship
from .db import Base
import datetime


class News(Base):
    __tablename__ = "news"
    id = Column(Integer, primary_key=True, index=True)
    url = Column(String, unique=True, index=True, nullable=False)
    title = Column(String)
    text = Column(Text)
    published_at = Column(String)
    source = Column(String)
    metadata = Column(JSON, default={})
    created_at = Column(DateTime, default=datetime.datetime.utcnow)


class Entity(Base):
    __tablename__ = "entities"
    id = Column(Integer, primary_key=True, index=True)
    news_id = Column(Integer, ForeignKey("news.id"), index=True)
    type = Column(String)
    text = Column(String)
    canonical = Column(String)
    confidence = Column(Float)
    news = relationship("News", backref="entities")
