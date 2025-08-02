#!/usr/bin/env python3
"""
Redis connection test script for AI Macro News Impact Radar
Tests Redis connectivity and basic operations
"""

import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.cache import RedisCache, SessionManager


def test_redis_connection():
    """Test basic Redis connection"""
    try:
        cache = RedisCache()

        if cache.is_connected():
            print("✅ Redis connection successful")
            return True
        else:
            print("❌ Redis connection failed")
            return False
    except Exception as e:
        print(f"❌ Redis connection error: {e}")
        return False


def test_basic_operations():
    """Test basic Redis operations"""
    try:
        cache = RedisCache()

        if not cache.is_connected():
            print("❌ Redis not connected, skipping operations test")
            return False

        # Test SET/GET
        test_key = "test:key"
        test_value = {"message": "Hello Redis!", "number": 42}

        if cache.set(test_key, test_value, expire=60):
            print("✅ SET operation successful")
        else:
            print("❌ SET operation failed")
            return False

        retrieved_value = cache.get(test_key)
        if retrieved_value == test_value:
            print("✅ GET operation successful")
        else:
            print("❌ GET operation failed")
            return False

        # Test EXISTS
        if cache.exists(test_key):
            print("✅ EXISTS operation successful")
        else:
            print("❌ EXISTS operation failed")
            return False

        # Test TTL
        ttl = cache.ttl(test_key)
        if ttl > 0:
            print(f"✅ TTL operation successful (TTL: {ttl}s)")
        else:
            print("❌ TTL operation failed")
            return False

        # Test DELETE
        if cache.delete(test_key):
            print("✅ DELETE operation successful")
        else:
            print("❌ DELETE operation failed")
            return False

        # Verify deletion
        if not cache.exists(test_key):
            print("✅ Key deletion verified")
        else:
            print("❌ Key still exists after deletion")
            return False

        return True
    except Exception as e:
        print(f"❌ Basic operations test failed: {e}")
        return False


def test_session_management():
    """Test session management functionality"""
    try:
        cache = RedisCache()
        session_mgr = SessionManager(cache)

        if not cache.is_connected():
            print("❌ Redis not connected, skipping session test")
            return False

        # Test session creation
        user_id = 123
        session_data = {"theme": "dark", "language": "en"}

        session_id = session_mgr.create_session(user_id, session_data)
        if session_id:
            print("✅ Session creation successful")
        else:
            print("❌ Session creation failed")
            return False

        # Test session retrieval
        retrieved_session = session_mgr.get_session(session_id)
        if retrieved_session and retrieved_session["user_id"] == user_id:
            print("✅ Session retrieval successful")
        else:
            print("❌ Session retrieval failed")
            return False

        # Test session update
        updated_data = {"theme": "light"}
        if session_mgr.update_session(session_id, updated_data):
            print("✅ Session update successful")
        else:
            print("❌ Session update failed")
            return False

        # Verify update
        updated_session = session_mgr.get_session(session_id)
        if (
            updated_session
            and updated_session["data"]["theme"] == "light"
            and updated_session["data"]["language"] == "en"
        ):
            print("✅ Session update verified")
        else:
            print("❌ Session update verification failed")
            return False

        # Test session deletion
        if session_mgr.delete_session(session_id):
            print("✅ Session deletion successful")
        else:
            print("❌ Session deletion failed")
            return False

        # Verify deletion
        if not session_mgr.get_session(session_id):
            print("✅ Session deletion verified")
        else:
            print("❌ Session still exists after deletion")
            return False

        return True
    except Exception as e:
        print(f"❌ Session management test failed: {e}")
        return False


def main():
    """Main test function"""
    print("Testing Redis for AI Macro News Impact Radar...")
    print("=" * 50)

    # Test connection
    if not test_redis_connection():
        print("\n❌ Redis connection failed. Make sure Redis is running.")
        sys.exit(1)

    print()

    # Test basic operations
    if not test_basic_operations():
        print("\n❌ Basic Redis operations failed.")
        sys.exit(1)

    print()

    # Test session management
    if not test_session_management():
        print("\n❌ Session management failed.")
        sys.exit(1)

    print()
    print("🎉 All Redis tests passed!")


if __name__ == "__main__":
    main()
