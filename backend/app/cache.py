"""
Redis cache configuration and utilities for AI Macro News Impact Radar
Handles caching, session management, and Redis connections
"""

import pickle
from datetime import timedelta
from typing import Any, Optional, Union

import redis
from app.config import settings


class RedisCache:
    """Redis cache manager for the application"""

    def __init__(self):
        """Initialize Redis connection"""
        self.redis_client = redis.Redis(
            host=settings.REDIS_HOST,
            port=settings.REDIS_PORT,
            db=settings.REDIS_DB,
            decode_responses=False,  # Keep as bytes for pickle compatibility
            socket_connect_timeout=5,
            socket_timeout=5,
            retry_on_timeout=True,
            health_check_interval=30,
        )

        # Test connection
        try:
            self.redis_client.ping()
        except redis.ConnectionError as e:
            print(f"Warning: Redis connection failed: {e}")
            self.redis_client = None

    def is_connected(self) -> bool:
        """Check if Redis is connected"""
        if not self.redis_client:
            return False
        try:
            self.redis_client.ping()
            return True
        except Exception:
            return False

    def set(
        self, key: str, value: Any, expire: Optional[Union[int, timedelta]] = None
    ) -> bool:
        """Set a key-value pair in Redis"""
        if not self.is_connected():
            return False

        try:
            # Serialize value using pickle for complex objects
            serialized_value = pickle.dumps(value)

            if isinstance(expire, timedelta):
                expire_seconds = int(expire.total_seconds())
            else:
                expire_seconds = expire

            if expire_seconds:
                return self.redis_client.setex(key, expire_seconds, serialized_value)
            else:
                return self.redis_client.set(key, serialized_value)
        except Exception as e:
            print(f"Error setting Redis key {key}: {e}")
            return False

    def get(self, key: str) -> Optional[Any]:
        """Get a value from Redis"""
        if not self.is_connected():
            return None

        try:
            value = self.redis_client.get(key)
            if value is not None:
                return pickle.loads(value)
            return None
        except Exception as e:
            print(f"Error getting Redis key {key}: {e}")
            return None

    def delete(self, key: str) -> bool:
        """Delete a key from Redis"""
        if not self.is_connected():
            return False

        try:
            return bool(self.redis_client.delete(key))
        except Exception as e:
            print(f"Error deleting Redis key {key}: {e}")
            return False

    def exists(self, key: str) -> bool:
        """Check if a key exists in Redis"""
        if not self.is_connected():
            return False

        try:
            return bool(self.redis_client.exists(key))
        except Exception as e:
            print(f"Error checking Redis key {key}: {e}")
            return False

    def expire(self, key: str, time: Union[int, timedelta]) -> bool:
        """Set expiration time for a key"""
        if not self.is_connected():
            return False

        try:
            if isinstance(time, timedelta):
                time_seconds = int(time.total_seconds())
            else:
                time_seconds = time

            return bool(self.redis_client.expire(key, time_seconds))
        except Exception as e:
            print(f"Error setting expiration for Redis key {key}: {e}")
            return False

    def ttl(self, key: str) -> int:
        """Get time to live for a key"""
        if not self.is_connected():
            return -2  # Key doesn't exist

        try:
            return self.redis_client.ttl(key)
        except Exception as e:
            print(f"Error getting TTL for Redis key {key}: {e}")
            return -2

    def flush_db(self) -> bool:
        """Clear all keys from the current database"""
        if not self.is_connected():
            return False

        try:
            self.redis_client.flushdb()
            return True
        except Exception as e:
            print(f"Error flushing Redis database: {e}")
            return False


class SessionManager:
    """Session management using Redis"""

    def __init__(self, cache: RedisCache):
        self.cache = cache
        self.session_prefix = "session:"
        self.default_expire = timedelta(hours=24)

    def create_session(self, user_id: int, session_data: dict) -> str:
        """Create a new user session"""
        import secrets

        session_id = secrets.token_urlsafe(32)
        session_key = f"{self.session_prefix}{session_id}"

        from datetime import datetime

        session_info = {
            "user_id": user_id,
            "created_at": str(datetime.now()),
            "data": session_data,
        }

        if self.cache.set(session_key, session_info, self.default_expire):
            return session_id
        return None

    def get_session(self, session_id: str) -> Optional[dict]:
        """Get session data by session ID"""
        session_key = f"{self.session_prefix}{session_id}"
        return self.cache.get(session_key)

    def update_session(self, session_id: str, session_data: dict) -> bool:
        """Update session data"""
        session_key = f"{self.session_prefix}{session_id}"
        current_session = self.cache.get(session_key)

        if current_session:
            current_session["data"].update(session_data)
            return self.cache.set(session_key, current_session, self.default_expire)
        return False

    def delete_session(self, session_id: str) -> bool:
        """Delete a session"""
        session_key = f"{self.session_prefix}{session_id}"
        return self.cache.delete(session_key)

    def refresh_session(self, session_id: str) -> bool:
        """Refresh session expiration time"""
        session_key = f"{self.session_prefix}{session_id}"
        session_data = self.cache.get(session_key)

        if session_data:
            return self.cache.set(session_key, session_data, self.default_expire)
        return False


# Cache keys for different data types
class CacheKeys:
    """Constants for cache keys"""

    # News cache keys
    NEWS_ARTICLE = "news:article:{}"  # news:article:{article_id}
    NEWS_FEED = "news:feed:{}"  # news:feed:{source}
    NEWS_SENTIMENT = "news:sentiment:{}"  # news:sentiment:{article_id}

    # Stock cache keys
    STOCK_PRICE = "stock:price:{}"  # stock:price:{symbol}
    STOCK_INFO = "stock:info:{}"  # stock:info:{symbol}
    STOCK_HISTORY = "stock:history:{}"  # stock:history:{symbol}

    # Prediction cache keys
    PREDICTION_RESULT = "prediction:result:{}"  # prediction:result:{prediction_id}
    PREDICTION_MODEL = "prediction:model:{}"  # prediction:model:{model_version}

    # User cache keys
    USER_PROFILE = "user:profile:{}"  # user:profile:{user_id}
    USER_PREFERENCES = "user:preferences:{}"  # user:preferences:{user_id}

    # Analytics cache keys
    ANALYTICS_SUMMARY = "analytics:summary:{}"  # analytics:summary:{date}
    ANALYTICS_ACCURACY = "analytics:accuracy:{}"  # analytics:accuracy:{model_version}


# Global cache instance
cache = RedisCache()
session_manager = SessionManager(cache)


def get_cache() -> RedisCache:
    """Get the global cache instance"""
    return cache


def get_session_manager() -> SessionManager:
    """Get the global session manager instance"""
    return session_manager
