"""
Database handler — manages the connection to MongoDB Atlas and
provides insert/query operations for supplier products.
"""

import logging
from datetime import datetime, timezone

from pymongo import MongoClient
from pymongo.errors import ConnectionFailure, OperationFailure

from config import settings
from models.supplier_schema import SupplierProduct

logger = logging.getLogger(__name__)


class SupplierDatabase:
    """Wrapper around MongoDB operations for the supplier collection."""

    def __init__(self):
        self._client = None
        self._db = None
        self._collection = None

    def connect(self):
        """Establish connection to MongoDB Atlas."""
        logger.info("Connecting to MongoDB Atlas...")
        try:
            self._client = MongoClient(settings.MONGODB_URI, serverSelectionTimeoutMS=5000)
            # Trigger a server check to verify the connection
            self._client.admin.command("ping")
            self._db = self._client[settings.MONGODB_DATABASE]
            self._collection = self._db[settings.MONGODB_COLLECTION]
            logger.info(
                "✓ Connected to database '%s', collection '%s'.",
                settings.MONGODB_DATABASE,
                settings.MONGODB_COLLECTION,
            )
        except ConnectionFailure as e:
            logger.error("✗ Failed to connect to MongoDB: %s", e)
            raise

    def disconnect(self):
        """Close the MongoDB connection."""
        if self._client:
            self._client.close()
            logger.info("Disconnected from MongoDB.")

    def insert_one(self, product: SupplierProduct) -> str:
        """
        Insert a single validated product into the collection.

        Returns:
            The inserted document's _id as a string.
        """
        doc = product.to_database_dict()
        doc["inserted_at"] = datetime.now(timezone.utc)

        result = self._collection.insert_one(doc)
        doc_id = str(result.inserted_id)
        logger.info("Inserted document: %s (item: %s)", doc_id, product.item_name)
        return doc_id

    def insert_many(self, products: list[SupplierProduct]) -> list[str]:
        """
        Insert multiple validated products.

        Returns:
            List of inserted document _ids as strings.
        """
        if not products:
            logger.warning("No products to insert.")
            return []

        docs = []
        for p in products:
            doc = p.to_database_dict()
            doc["inserted_at"] = datetime.now(timezone.utc)
            docs.append(doc)

        result = self._collection.insert_many(docs)
        ids = [str(oid) for oid in result.inserted_ids]
        logger.info("Inserted %d documents.", len(ids))
        return ids

    def find_all(self, limit: int = 50) -> list[dict]:
        """Retrieve all documents from the collection (up to limit)."""
        cursor = self._collection.find().limit(limit)
        docs = []
        for doc in cursor:
            doc["_id"] = str(doc["_id"])  # Convert ObjectId for JSON compatibility
            docs.append(doc)
        return docs

    def find_by_category(self, category: str) -> list[dict]:
        """Find products by category (case-insensitive partial match)."""
        cursor = self._collection.find(
            {"category": {"$regex": category, "$options": "i"}}
        )
        docs = []
        for doc in cursor:
            doc["_id"] = str(doc["_id"])
            docs.append(doc)
        return docs

    def count_documents(self) -> int:
        """Return the total number of documents in the collection."""
        return self._collection.count_documents({})

    def clear_collection(self):
        """⚠ Delete all documents in the collection. Use with caution."""
        result = self._collection.delete_many({})
        logger.warning("Cleared collection: %d documents deleted.", result.deleted_count)

    def __enter__(self):
        self.connect()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.disconnect()
