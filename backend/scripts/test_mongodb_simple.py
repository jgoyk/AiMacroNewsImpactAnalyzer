#!/usr/bin/env python3
"""
Simple MongoDB test script for debugging
"""

import os
import sys
from datetime import datetime

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.mongodb import MongoDBManager


def test_simple_mongodb():
    """Simple MongoDB test"""
    print("Testing simple MongoDB operations...")
    print("=" * 50)

    try:
        # Initialize MongoDB
        mongodb = MongoDBManager()

        if not mongodb.is_connected():
            print("❌ MongoDB not connected")
            return False

        print("✅ MongoDB connected")

        # Test collection access
        test_collection = "test_simple"
        collection = mongodb.get_collection(test_collection)

        if collection is None:
            print("❌ Collection is None")
            return False

        print("✅ Collection retrieved successfully")

        # Test simple document insertion
        test_doc = {"test": "simple", "timestamp": datetime.utcnow(), "value": 123}

        # Insert directly using the collection
        result = collection.insert_one(test_doc)
        if result.inserted_id:
            print("✅ Direct insertion successful")
        else:
            print("❌ Direct insertion failed")
            return False

        # Find the document
        found_doc = collection.find_one({"_id": result.inserted_id})
        if found_doc and found_doc["test"] == "simple":
            print("✅ Direct retrieval successful")
        else:
            print("❌ Direct retrieval failed")
            return False

        # Clean up
        collection.delete_one({"_id": result.inserted_id})
        print("✅ Cleanup successful")

        return True

    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback

        traceback.print_exc()
        return False


if __name__ == "__main__":
    if test_simple_mongodb():
        print("\n🎉 Simple MongoDB test passed!")
    else:
        print("\n❌ Simple MongoDB test failed!")
        sys.exit(1)
