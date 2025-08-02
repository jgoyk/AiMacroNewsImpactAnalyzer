#!/usr/bin/env python3
"""
Database initialization script for AI Macro News Impact Radar
Creates all tables and indexes in PostgreSQL
"""

import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.config import settings
from app.database import engine, init_db
from app.models import *  # Import all models to register them with SQLAlchemy
from sqlalchemy import create_engine, text


def create_database():
    """Create the database if it doesn't exist"""
    # Connect to PostgreSQL server (not specific database)
    # Use Docker container name when running in Docker
    host = "postgres" if os.getenv("DOCKER_ENV") else settings.POSTGRES_HOST
    server_url = (
        f"postgresql://{settings.POSTGRES_USER}:{settings.POSTGRES_PASSWORD}"
        f"@{host}:{settings.POSTGRES_PORT}/postgres"
    )
    server_engine = create_engine(server_url)

    try:
        with server_engine.connect() as conn:
            # Check if database exists
            result = conn.execute(
                text("SELECT 1 FROM pg_database WHERE datname = :db_name"),
                {"db_name": settings.POSTGRES_DB},
            )

            if not result.fetchone():
                # Create database
                conn.execute(text(f"CREATE DATABASE {settings.POSTGRES_DB}"))
                print(f"Database '{settings.POSTGRES_DB}' created successfully")
            else:
                print(f"Database '{settings.POSTGRES_DB}' already exists")

    except Exception as e:
        print(f"Error creating database: {e}")
        return False

    return True


def create_tables():
    """Create all tables and indexes"""
    try:
        # Initialize database tables
        init_db()
        print("All tables created successfully")

        # Create additional indexes for performance
        with engine.connect() as conn:
            # News articles indexes
            conn.execute(
                text(
                    """
                CREATE INDEX IF NOT EXISTS idx_news_published_at 
                ON news_articles (published_at DESC)
            """
                )
            )

            conn.execute(
                text(
                    """
                CREATE INDEX IF NOT EXISTS idx_news_source_published 
                ON news_articles (source, published_at DESC)
            """
                )
            )

            conn.execute(
                text(
                    """
                CREATE INDEX IF NOT EXISTS idx_news_sentiment 
                ON news_articles (sentiment_score, published_at DESC)
            """
                )
            )

            # Stocks indexes
            conn.execute(
                text(
                    """
                CREATE INDEX IF NOT EXISTS idx_stocks_symbol 
                ON stocks (symbol)
            """
                )
            )

            conn.execute(
                text(
                    """
                CREATE INDEX IF NOT EXISTS idx_stocks_sector 
                ON stocks (sector, is_active)
            """
                )
            )

            # Stock prices indexes
            conn.execute(
                text(
                    """
                CREATE INDEX IF NOT EXISTS idx_stock_prices_stock_date 
                ON stock_prices (stock_id, date DESC)
            """
                )
            )

            # Predictions indexes
            conn.execute(
                text(
                    """
                CREATE INDEX IF NOT EXISTS idx_predictions_news_stock 
                ON predictions (news_article_id, stock_id)
            """
                )
            )

            conn.execute(
                text(
                    """
                CREATE INDEX IF NOT EXISTS idx_predictions_confidence 
                ON predictions (confidence_score DESC, created_at DESC)
            """
                )
            )

            # Users indexes
            conn.execute(
                text(
                    """
                CREATE INDEX IF NOT EXISTS idx_users_email 
                ON users (email)
            """
                )
            )

            conn.execute(
                text(
                    """
                CREATE INDEX IF NOT EXISTS idx_users_username 
                ON users (username)
            """
                )
            )

            conn.commit()
            print("All indexes created successfully")

    except Exception as e:
        print(f"Error creating tables: {e}")
        return False

    return True


def main():
    """Main initialization function"""
    print("Initializing AI Macro News Impact Radar Database...")

    # Create database
    if not create_database():
        print("Failed to create database")
        sys.exit(1)

    # Create tables and indexes
    if not create_tables():
        print("Failed to create tables")
        sys.exit(1)

    print("Database initialization completed successfully!")


if __name__ == "__main__":
    main()
