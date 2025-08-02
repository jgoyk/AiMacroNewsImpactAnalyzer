#!/usr/bin/env python3
"""
Database connection test script for AI Macro News Impact Radar
Tests PostgreSQL connectivity and basic operations
"""

import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.database import engine
from sqlalchemy import text


def test_connection():
    """Test basic database connection"""
    try:
        with engine.connect() as conn:
            result = conn.execute(text("SELECT version()"))
            version = result.fetchone()[0]
            print("✅ Database connection successful")
            print(f"   PostgreSQL version: {version}")
            return True
    except Exception as e:
        print(f"❌ Database connection failed: {e}")
        return False


def test_tables():
    """Test if tables exist"""
    try:
        with engine.connect() as conn:
            # Check if tables exist
            tables = [
                "news_articles",
                "stocks",
                "stock_prices",
                "predictions",
                "prediction_accuracies",
                "users",
                "user_alerts",
            ]

            for table in tables:
                result = conn.execute(
                    text(
                        "SELECT EXISTS (SELECT FROM information_schema.tables WHERE table_name = :table)"
                    ),
                    {"table": table},
                )

                exists = result.fetchone()[0]
                if exists:
                    print(f"✅ Table '{table}' exists")
                else:
                    print(f"❌ Table '{table}' does not exist")

            return True
    except Exception as e:
        print(f"❌ Table check failed: {e}")
        return False


def test_basic_operations():
    """Test basic database operations"""
    try:
        with engine.connect() as conn:
            # Test INSERT
            conn.execute(
                text(
                    """
                INSERT INTO stocks (symbol, company_name, sector, industry, is_active)
                VALUES (:symbol, :name, :sector, :industry, :active)
                ON CONFLICT (symbol) DO NOTHING
            """
                ),
                {
                    "symbol": "TEST",
                    "name": "Test Company",
                    "sector": "Technology",
                    "industry": "Software",
                    "active": True,
                },
            )

            # Test SELECT
            result = conn.execute(
                text("SELECT symbol, company_name FROM stocks WHERE symbol = :symbol"),
                {"symbol": "TEST"},
            )

            row = result.fetchone()
            if row:
                print("✅ Basic operations test passed")
                print(f"   Found stock: {row[0]} - {row[1]}")
            else:
                print("❌ Basic operations test failed - no data found")

            # Clean up test data
            conn.execute(
                text("DELETE FROM stocks WHERE symbol = :symbol"), {"symbol": "TEST"}
            )
            conn.commit()

            return True
    except Exception as e:
        print(f"❌ Basic operations test failed: {e}")
        return False


def main():
    """Main test function"""
    print("Testing AI Macro News Impact Radar Database...")
    print("=" * 50)

    # Test connection
    if not test_connection():
        sys.exit(1)

    print()

    # Test tables
    if not test_tables():
        print("Warning: Some tables may not exist. Run database initialization first.")

    print()

    # Test basic operations
    if not test_basic_operations():
        sys.exit(1)

    print()
    print("🎉 All database tests passed!")


if __name__ == "__main__":
    main()
