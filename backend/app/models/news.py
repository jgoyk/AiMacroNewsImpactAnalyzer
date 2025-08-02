from app.database import Base
from sqlalchemy import JSON, Boolean, Column, DateTime, Float, Integer, String, Text
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func


class NewsArticle(Base):
    __tablename__ = "news_articles"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(500), nullable=False, index=True)
    content = Column(Text, nullable=False)
    summary = Column(Text)
    source = Column(String(100), nullable=False, index=True)
    url = Column(String(1000), unique=True, nullable=False)
    published_at = Column(DateTime, nullable=False, index=True)
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())

    # AI analysis fields
    sentiment_score = Column(Float)
    sentiment_label = Column(String(50))
    economic_theme = Column(String(100))
    impact_magnitude = Column(Float)
    confidence_score = Column(Float)

    # Processing status
    is_processed = Column(Boolean, default=False)
    processing_errors = Column(JSON)

    # Metadata
    author = Column(String(200))
    category = Column(String(100))
    tags = Column(JSON)
    language = Column(String(10), default="en")

    # Relationships
    predictions = relationship("Prediction", back_populates="news_article")

    def __repr__(self):
        return f"<NewsArticle(id={self.id}, title='{self.title[:50]}...')>"
