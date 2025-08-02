"""
MongoDB configuration and utilities for AI Macro News Impact Radar
Handles raw news data storage and unstructured content
"""

from datetime import datetime
from typing import Any, Dict, List, Optional

from app.config import settings
from pymongo import MongoClient
from pymongo.collection import Collection
from pymongo.errors import ConnectionFailure, ServerSelectionTimeoutError


class MongoDBManager:
    """MongoDB manager for the application"""

    def __init__(self):
        """Initialize MongoDB connection"""
        try:
            self.client = MongoClient(
                settings.MONGODB_URL,
                serverSelectionTimeoutMS=5000,
                connectTimeoutMS=5000,
                socketTimeoutMS=5000,
                maxPoolSize=10,
                minPoolSize=1,
            )

            # Test connection
            self.client.admin.command("ping")
            self.db = self.client[settings.MONGODB_DB]
            self._connected = True
            print("✅ MongoDB connection successful")

        except (ConnectionFailure, ServerSelectionTimeoutError) as e:
            print(f"❌ MongoDB connection failed: {e}")
            self.client = None
            self.db = None
            self._connected = False

    def is_connected(self) -> bool:
        """Check if MongoDB is connected"""
        if not self._connected or not self.client:
            return False
        try:
            self.client.admin.command("ping")
            return True
        except:
            return False

    def get_collection(self, collection_name: str) -> Optional[Collection]:
        """Get a MongoDB collection"""
        if not self.is_connected():
            return None
        try:
            return self.db[collection_name]
        except (Exception, AttributeError) as e:
            print(f"Error getting collection {collection_name}: {e}")
            return None

    def insert_document(
        self, collection_name: str, document: Dict[str, Any]
    ) -> Optional[str]:
        """Insert a document into a collection"""
        collection = self.get_collection(collection_name)
        if collection is None:
            return None

        try:
            # Add timestamp if not present
            if "created_at" not in document:
                document["created_at"] = datetime.utcnow()

            result = collection.insert_one(document)
            return str(result.inserted_id)
        except Exception as e:
            print(f"Error inserting document into {collection_name}: {e}")
            return None

    def insert_many_documents(
        self, collection_name: str, documents: List[Dict[str, Any]]
    ) -> Optional[List[str]]:
        """Insert multiple documents into a collection"""
        collection = self.get_collection(collection_name)
        if collection is None:
            return None

        try:
            # Add timestamps if not present
            for doc in documents:
                if "created_at" not in doc:
                    doc["created_at"] = datetime.utcnow()

            result = collection.insert_many(documents)
            return [str(id) for id in result.inserted_ids]
        except Exception as e:
            print(f"Error inserting documents into {collection_name}: {e}")
            return None

    def find_document(
        self, collection_name: str, query: Dict[str, Any]
    ) -> Optional[Dict[str, Any]]:
        """Find a single document in a collection"""
        collection = self.get_collection(collection_name)
        if collection is None:
            return None

        try:
            return collection.find_one(query)
        except Exception as e:
            print(f"Error finding document in {collection_name}: {e}")
            return None

    def find_documents(
        self,
        collection_name: str,
        query: Dict[str, Any],
        limit: int = 100,
        sort: Optional[List] = None,
    ) -> List[Dict[str, Any]]:
        """Find multiple documents in a collection"""
        collection = self.get_collection(collection_name)
        if collection is None:
            return []

        try:
            cursor = collection.find(query).limit(limit)
            if sort:
                cursor = cursor.sort(sort)
            return list(cursor)
        except Exception as e:
            print(f"Error finding documents in {collection_name}: {e}")
            return []

    def update_document(
        self, collection_name: str, query: Dict[str, Any], update: Dict[str, Any]
    ) -> bool:
        """Update a document in a collection"""
        collection = self.get_collection(collection_name)
        if collection is None:
            return False

        try:
            # Add updated timestamp
            update["$set"]["updated_at"] = datetime.utcnow()

            result = collection.update_one(query, update)
            return result.modified_count > 0
        except Exception as e:
            print(f"Error updating document in {collection_name}: {e}")
            return False

    def delete_document(self, collection_name: str, query: Dict[str, Any]) -> bool:
        """Delete a document from a collection"""
        collection = self.get_collection(collection_name)
        if collection is None:
            return False

        try:
            result = collection.delete_one(query)
            return result.deleted_count > 0
        except Exception as e:
            print(f"Error deleting document from {collection_name}: {e}")
            return False

    def count_documents(
        self, collection_name: str, query: Optional[Dict[str, Any]] = None
    ) -> int:
        """Count documents in a collection"""
        collection = self.get_collection(collection_name)
        if collection is None:
            return 0

        try:
            if query:
                return collection.count_documents(query)
            else:
                return collection.count_documents({})
        except Exception as e:
            print(f"Error counting documents in {collection_name}: {e}")
            return 0

    def create_index(
        self, collection_name: str, field: str, index_type: str = "ascending"
    ) -> bool:
        """Create an index on a collection"""
        collection = self.get_collection(collection_name)
        if collection is None:
            return False

        try:
            if index_type == "text":
                collection.create_index([(field, "text")])
            elif index_type == "descending":
                collection.create_index([(field, -1)])
            else:
                collection.create_index([(field, 1)])
            return True
        except Exception as e:
            print(f"Error creating index on {collection_name}.{field}: {e}")
            return False

    def aggregate(
        self, collection_name: str, pipeline: List[Dict[str, Any]]
    ) -> List[Dict[str, Any]]:
        """Perform aggregation on a collection"""
        collection = self.get_collection(collection_name)
        if collection is None:
            return []

        try:
            return list(collection.aggregate(pipeline))
        except Exception as e:
            print(f"Error performing aggregation on {collection_name}: {e}")
            return []


class NewsDataManager:
    """Manager for news-related data in MongoDB"""

    def __init__(self, mongodb: MongoDBManager):
        self.mongodb = mongodb
        self.raw_news_collection = "raw_news_articles"
        self.processed_news_collection = "processed_news_articles"
        self.news_metadata_collection = "news_metadata"
        self.social_media_collection = "social_media_posts"
        self.government_announcements_collection = "government_announcements"

    def store_raw_news(self, news_data: Dict[str, Any]) -> Optional[str]:
        """Store raw news article data"""
        return self.mongodb.insert_document(self.raw_news_collection, news_data)

    def store_processed_news(self, news_data: Dict[str, Any]) -> Optional[str]:
        """Store processed news article data"""
        return self.mongodb.insert_document(self.processed_news_collection, news_data)

    def store_social_media_post(self, post_data: Dict[str, Any]) -> Optional[str]:
        """Store social media post data"""
        return self.mongodb.insert_document(self.social_media_collection, post_data)

    def store_government_announcement(
        self, announcement_data: Dict[str, Any]
    ) -> Optional[str]:
        """Store government announcement data"""
        return self.mongodb.insert_document(
            self.government_announcements_collection, announcement_data
        )

    def get_recent_news(
        self, source: Optional[str] = None, limit: int = 50
    ) -> List[Dict[str, Any]]:
        """Get recent news articles"""
        query = {}
        if source:
            query["source"] = source

        return self.mongodb.find_documents(
            self.raw_news_collection, query, limit=limit, sort=[("published_at", -1)]
        )

    def get_news_by_keywords(
        self, keywords: List[str], limit: int = 50
    ) -> List[Dict[str, Any]]:
        """Get news articles containing specific keywords"""
        # Create text search query
        text_query = " ".join(keywords)

        pipeline = [
            {
                "$search": {
                    "text": {
                        "query": text_query,
                        "path": ["title", "content", "summary"],
                    }
                }
            },
            {"$limit": limit},
            {"$sort": {"published_at": -1}},
        ]

        return self.mongodb.aggregate(self.raw_news_collection, pipeline)

    def get_news_statistics(self) -> Dict[str, Any]:
        """Get news statistics"""
        stats = {}

        # Total articles by source
        pipeline = [
            {"$group": {"_id": "$source", "count": {"$sum": 1}}},
            {"$sort": {"count": -1}},
        ]

        source_stats = self.mongodb.aggregate(self.raw_news_collection, pipeline)
        stats["articles_by_source"] = source_stats

        # Articles by date (last 7 days)
        from datetime import datetime, timedelta

        week_ago = datetime.utcnow() - timedelta(days=7)

        pipeline = [
            {"$match": {"published_at": {"$gte": week_ago}}},
            {
                "$group": {
                    "_id": {
                        "$dateToString": {"format": "%Y-%m-%d", "date": "$published_at"}
                    },
                    "count": {"$sum": 1},
                }
            },
            {"$sort": {"_id": 1}},
        ]

        daily_stats = self.mongodb.aggregate(self.raw_news_collection, pipeline)
        stats["articles_by_date"] = daily_stats

        return stats


# Global MongoDB instance
mongodb = MongoDBManager()
news_data_manager = NewsDataManager(mongodb)


def get_mongodb() -> MongoDBManager:
    """Get the global MongoDB instance"""
    return mongodb


def get_news_data_manager() -> NewsDataManager:
    """Get the global news data manager instance"""
    return news_data_manager
