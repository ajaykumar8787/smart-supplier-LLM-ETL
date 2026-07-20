"""
run_pipeline.py — Main entry point for the Supplier Data Pipeline.

Workflow:
  1. Load sample supplier texts
  2. Extract structured data from each text using an LLM
  3. Validate extracted data against the schema
  4. Insert validated data into MongoDB Atlas
  5. Print a summary
"""

import json
import logging
import sys
import os

# Add project root to path so imports work when running as a script
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config.settings import validate_config
from data.sample_supplier_texts import SAMPLE_SUPPLIER_TEXTS
from pipeline.text_extractor import extract_supplier_data
from pipeline.data_validator import validate_extracted_data
from pipeline.database_handler import SupplierDatabase

# ── Logging setup ──────────────────────────────────────────────
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s │ %(levelname)-7s │ %(name)s │ %(message)s",
    datefmt="%H:%M:%S",
)
logger = logging.getLogger("pipeline")


def run_pipeline(texts: list[str] = None):
    """
    Execute the full extraction → validation → storage pipeline.

    Args:
        texts: List of supplier text strings. Defaults to sample data.
    """
    if texts is None:
        texts = SAMPLE_SUPPLIER_TEXTS

    # ── Step 0: Validate configuration ──
    logger.info("=" * 60)
    logger.info("🚀 SUPPLIER DATA PIPELINE — Starting")
    logger.info("=" * 60)

    validate_config()
    logger.info("✓ Configuration validated.")

    # ── Step 1: Extract ──
    logger.info("")
    logger.info("📤 STEP 1: Extracting data from %d supplier texts...", len(texts))
    logger.info("-" * 60)

    extracted = []
    failed_extractions = 0

    for i, text in enumerate(texts, start=1):
        preview = text[:80].replace("\n", " ") + ("..." if len(text) > 80 else "")
        logger.info("[%d/%d] Processing: \"%s\"", i, len(texts), preview)

        try:
            data = extract_supplier_data(text)
            extracted.append(data)
            logger.info("  → Extracted: %s", data.get("item_name", "???"))
        except Exception as e:
            logger.error("  ✗ Extraction failed: %s", e)
            failed_extractions += 1

    logger.info("")
    logger.info(
        "Extraction complete: %d succeeded, %d failed.",
        len(extracted),
        failed_extractions,
    )

    # ── Step 2: Validate ──
    logger.info("")
    logger.info("🔍 STEP 2: Validating extracted data...")
    logger.info("-" * 60)

    validated = []
    for data in extracted:
        product = validate_extracted_data(data)
        if product:
            validated.append(product)

    logger.info(
        "Validation complete: %d/%d items passed.", len(validated), len(extracted)
    )

    if not validated:
        logger.warning("No valid products to insert. Exiting.")
        return

    # ── Step 3: Store in MongoDB ──
    logger.info("")
    logger.info("💾 STEP 3: Inserting %d products into MongoDB...", len(validated))
    logger.info("-" * 60)

    with SupplierDatabase() as db:
        inserted_ids = db.insert_many(validated)

        # ── Step 4: Summary ──
        total_in_db = db.count_documents()

    logger.info("")
    logger.info("=" * 60)
    logger.info("✅ PIPELINE COMPLETE")
    logger.info("=" * 60)
    logger.info("  Texts processed:    %d", len(texts))
    logger.info("  Extractions OK:     %d", len(extracted))
    logger.info("  Validations OK:     %d", len(validated))
    logger.info("  Documents inserted: %d", len(inserted_ids))
    logger.info("  Total in database:  %d", total_in_db)
    logger.info("")

    # Print a sample of what was stored
    logger.info("📋 Sample output (first inserted document):")
    sample = validated[0].to_database_dict()
    print(json.dumps(sample, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    run_pipeline()
