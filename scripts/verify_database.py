"""
verify_database.py — Query MongoDB Atlas to inspect stored supplier data.

Run this after the pipeline to confirm that data was stored correctly.
"""

import json
import logging
import sys
import os

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config.settings import validate_config
from pipeline.database_handler import SupplierDatabase

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s │ %(levelname)-7s │ %(message)s",
    datefmt="%H:%M:%S",
)
logger = logging.getLogger("verify")


def verify():
    """Query and display all stored supplier products."""
    validate_config()

    with SupplierDatabase() as db:
        total = db.count_documents()
        logger.info("Total documents in collection: %d", total)

        if total == 0:
            logger.warning("No documents found. Run the pipeline first.")
            return

        # Fetch all documents
        logger.info("")
        logger.info("=" * 60)
        logger.info("📦 ALL STORED SUPPLIER PRODUCTS")
        logger.info("=" * 60)

        docs = db.find_all(limit=50)
        for i, doc in enumerate(docs, start=1):
            # Remove internal fields for cleaner display
            doc.pop("inserted_at", None)
            doc_id = doc.pop("_id", None)

            print(f"\n-- Document {i} (ID: {doc_id}) --")
            print(json.dumps(doc, indent=2, ensure_ascii=True))

        # Example: query by category
        print("\n")
        logger.info("=" * 60)
        logger.info("🔎 QUERY EXAMPLE: Products in 'Construction' category")
        logger.info("=" * 60)

        construction = db.find_by_category("Construction")
        if construction:
            for doc in construction:
                doc.pop("inserted_at", None)
                doc.pop("_id", None)
                print(json.dumps(doc, indent=2, ensure_ascii=True))
        else:
            logger.info("No products found in 'Construction' category.")


if __name__ == "__main__":
    verify()
