from app.database import Base
from sqlalchemy import (
    JSON,
    Boolean,
    Column,
    DateTime,
    Float,
    ForeignKey,
    Integer,
    String,
)
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func


class Prediction(Base):
    __tablename__ = "predictions"

    id = Column(Integer, primary_key=True, index=True)
    news_article_id = Column(
        Integer, ForeignKey("news_articles.id"), nullable=False, index=True
    )
    stock_id = Column(Integer, ForeignKey("stocks.id"), nullable=False, index=True)

    # Prediction details
    confidence_score = Column(Float, nullable=False)
    impact_direction = Column(String(20), nullable=False)  # positive, negative, neutral
    impact_magnitude = Column(Float, nullable=False)
    predicted_price_change = Column(Float)
    predicted_timeframe = Column(String(20), default="24h")  # 1h, 24h, 1w, 1m

    # Model metadata
    model_version = Column(String(50))
    features_used = Column(JSON)
    model_confidence = Column(Float)

    # Timestamps
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())

    # Relationships
    news_article = relationship("NewsArticle", back_populates="predictions")
    stock = relationship("Stock", back_populates="predictions")

    def __repr__(self):
        return f"<Prediction(id={self.id}, stock_id={self.stock_id}, confidence={self.confidence_score})>"


class PredictionAccuracy(Base):
    __tablename__ = "prediction_accuracies"

    id = Column(Integer, primary_key=True, index=True)
    prediction_id = Column(
        Integer, ForeignKey("predictions.id"), nullable=False, index=True
    )

    # Actual results
    actual_price_change = Column(Float)
    actual_direction = Column(String(20))  # positive, negative, neutral
    accuracy_score = Column(Float)
    direction_correct = Column(Boolean)

    # Validation metadata
    validation_date = Column(DateTime, nullable=False)
    timeframe_used = Column(String(20))

    created_at = Column(DateTime, default=func.now())

    def __repr__(self):
        return f"<PredictionAccuracy(id={self.id}, accuracy={self.accuracy_score})>"
