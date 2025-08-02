#!/usr/bin/env python3
"""
MongoDB connection test script for AI Macro News Impact Radar
Tests MongoDB connectivity and basic operations
"""

import os
import sys
from datetime import datetime

from bson import ObjectId

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.mongodb import MongoDBManager, NewsDataManager


def test_mongodb_connection():
    """Test basic MongoDB connection"""
    try:
        mongodb = MongoDBManager()

        if mongodb.is_connected():
            print("✅ MongoDB connection successful")
            return True
        else:
            print("❌ MongoDB connection failed")
            return False
    except Exception as e:
        print(f"❌ MongoDB connection error: {e}")
        return False


def test_basic_operations():
    """Test basic MongoDB operations"""
    try:
        mongodb = MongoDBManager()

        if not mongodb.is_connected():
            print("❌ MongoDB not connected, skipping operations test")
            return False

        test_collection = "test_collection"

        # Test document insertion
        test_document = {
            "title": "Test Article",
            "content": "This is a test article for MongoDB operations",
            "source": "test_source",
            "published_at": datetime.utcnow(),
            "tags": ["test", "mongodb", "python"],
        }

        doc_id = mongodb.insert_document(test_collection, test_document)
        if doc_id is not None:
            print("✅ Document insertion successful")
        else:
            print("❌ Document insertion failed")
            return False

        # Test document retrieval
        try:
            # Convert string ID to ObjectId
            object_id = ObjectId(doc_id)
            retrieved_doc = mongodb.find_document(test_collection, {"_id": object_id})
            if retrieved_doc is not None and retrieved_doc["title"] == "Test Article":
                print("✅ Document retrieval successful")
            else:
                print("❌ Document retrieval failed")
                return False
        except Exception as e:
            print(f"❌ Document retrieval failed: {e}")
            return False

        # Test document update
        update_result = mongodb.update_document(
            test_collection,
            {"_id": object_id},
            {"$set": {"title": "Updated Test Article"}},
        )
        if update_result:
            print("✅ Document update successful")
        else:
            print("❌ Document update failed")
            return False

        # Verify update
        updated_doc = mongodb.find_document(test_collection, {"_id": object_id})
        if updated_doc is not None and updated_doc["title"] == "Updated Test Article":
            print("✅ Document update verified")
        else:
            print("❌ Document update verification failed")
            return False

        # Test document deletion
        delete_result = mongodb.delete_document(test_collection, {"_id": object_id})
        if delete_result:
            print("✅ Document deletion successful")
        else:
            print("❌ Document deletion failed")
            return False

        # Verify deletion
        deleted_doc = mongodb.find_document(test_collection, {"_id": object_id})
        if deleted_doc is None:
            print("✅ Document deletion verified")
        else:
            print("❌ Document still exists after deletion")
            return False

        return True
    except Exception as e:
        print(f"❌ Basic operations test failed: {e}")
        return False


def test_news_data_manager():
    """Test news data manager functionality"""
    try:
        mongodb = MongoDBManager()
        news_manager = NewsDataManager(mongodb)

        if not mongodb.is_connected():
            print("❌ MongoDB not connected, skipping news manager test")
            return False

        # Test raw news storage
        raw_news = {
            "title": "Federal Reserve Announces Interest Rate Decision",
            "content": "The Federal Reserve has announced its latest interest rate decision...",
            "source": "Reuters",
            "url": "https://example.com/fed-announcement",
            "published_at": datetime.utcnow(),
            "author": "John Doe",
            "category": "Economics",
            "raw_content": "Full raw content here...",
            "metadata": {"word_count": 500, "reading_time": 2, "language": "en"},
        }

        news_id = news_manager.store_raw_news(raw_news)
        if news_id:
            print("✅ Raw news storage successful")
        else:
            print("❌ Raw news storage failed")
            return False

        # Test processed news storage
        processed_news = {
            "original_id": news_id,
            "title": "Federal Reserve Announces Interest Rate Decision",
            "summary": "Fed announces interest rate changes affecting markets",
            "sentiment_score": 0.2,
            "sentiment_label": "neutral",
            "economic_theme": "monetary_policy",
            "impact_magnitude": 0.8,
            "extracted_entities": ["Federal Reserve", "interest rates", "markets"],
            "processed_at": datetime.utcnow(),
        }

        processed_id = news_manager.store_processed_news(processed_news)
        if processed_id:
            print("✅ Processed news storage successful")
        else:
            print("❌ Processed news storage failed")
            return False

        # Test social media post storage
        social_post = {
            "platform": "Twitter",
            "author": "@economist",
            "content": "Breaking: Fed announces rate decision #markets #economy",
            "published_at": datetime.utcnow(),
            "engagement": {"likes": 150, "retweets": 45, "replies": 12},
            "sentiment_score": 0.1,
        }

        social_id = news_manager.store_social_media_post(social_post)
        if social_id:
            print("✅ Social media post storage successful")
        else:
            print("❌ Social media post storage failed")
            return False

        # Test government announcement storage
        gov_announcement = {
            "agency": "Federal Reserve",
            "announcement_type": "interest_rate_decision",
            "title": "FOMC Statement",
            "content": "The Federal Open Market Committee decided to...",
            "published_at": datetime.utcnow(),
            "impact_level": "high",
            "affected_sectors": ["banking", "real_estate", "technology"],
        }

        gov_id = news_manager.store_government_announcement(gov_announcement)
        if gov_id:
            print("✅ Government announcement storage successful")
        else:
            print("❌ Government announcement storage failed")
            return False

        # Test recent news retrieval
        recent_news = news_manager.get_recent_news(limit=5)
        if recent_news:
            print(f"✅ Recent news retrieval successful ({len(recent_news)} articles)")
        else:
            print("❌ Recent news retrieval failed")
            return False

        # Test news statistics
        stats = news_manager.get_news_statistics()
        if stats:
            print("✅ News statistics retrieval successful")
        else:
            print("❌ News statistics retrieval failed")
            return False

        # Clean up test data
        mongodb.delete_document("raw_news_articles", {"_id": news_id})
        mongodb.delete_document("processed_news_articles", {"_id": processed_id})
        mongodb.delete_document("social_media_posts", {"_id": social_id})
        mongodb.delete_document("government_announcements", {"_id": gov_id})

        return True
    except Exception as e:
        print(f"❌ News data manager test failed: {e}")
        return False


def test_index_creation():
    """Test MongoDB index creation"""
    try:
        mongodb = MongoDBManager()

        if not mongodb.is_connected():
            print("❌ MongoDB not connected, skipping index test")
            return False

        test_collection = "test_index_collection"

        # Create indexes
        if mongodb.create_index(test_collection, "published_at", "descending"):
            print("✅ Descending index creation successful")
        else:
            print("❌ Descending index creation failed")
            return False

        if mongodb.create_index(test_collection, "source", "ascending"):
            print("✅ Ascending index creation successful")
        else:
            print("❌ Ascending index creation failed")
            return False

        if mongodb.create_index(test_collection, "title", "text"):
            print("✅ Text index creation successful")
        else:
            print("❌ Text index creation failed")
            return False

        return True
    except Exception as e:
        print(f"❌ Index creation test failed: {e}")
        return False


def main():
    """Main test function"""
    print("Testing MongoDB for AI Macro News Impact Radar...")
    print("=" * 50)

    # Test connection
    if not test_mongodb_connection():
        print("\n❌ MongoDB connection failed. Make sure MongoDB is running.")
        sys.exit(1)

    print()

    # Test basic operations
    if not test_basic_operations():
        print("\n❌ Basic MongoDB operations failed.")
        sys.exit(1)

    print()

    # Test news data manager
    if not test_news_data_manager():
        print("\n❌ News data manager failed.")
        sys.exit(1)

    print()

    # Test index creation
    if not test_index_creation():
        print("\n❌ Index creation failed.")
        sys.exit(1)

    print()
    print("🎉 All MongoDB tests passed!")


if __name__ == "__main__":
    main()
