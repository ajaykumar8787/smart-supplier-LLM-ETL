"""
process_custom_text.py — Process your own supplier text through the pipeline.

Usage:
  python scripts/process_custom_text.py

You'll be prompted to enter/paste your supplier text, and the pipeline
will extract, validate, and store it in MongoDB.
"""

import json
import logging
import sys
import os

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config.settings import validate_config
from pipeline.text_extractor import extract_supplier_data
from pipeline.data_validator import validate_extracted_data
from pipeline.database_handler import SupplierDatabase

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)-7s | %(message)s",
    datefmt="%H:%M:%S",
)
logger = logging.getLogger("custom")


def process_single_text(text: str, save_to_db: bool = True):
    """Process a single supplier text through the full pipeline."""

    # Step 1: Extract
    print("\n" + "=" * 60)
    print("  STEP 1: Extracting structured data using LLM...")
    print("=" * 60)

    extracted = extract_supplier_data(text)
    print("\nExtracted JSON:")
    print(json.dumps(extracted, indent=2, ensure_ascii=True))

    # Step 2: Validate
    print("\n" + "=" * 60)
    print("  STEP 2: Validating against schema...")
    print("=" * 60)

    product = validate_extracted_data(extracted)

    if not product:
        print("\n[FAILED] Validation failed. The extracted data is incomplete.")
        print("Missing required fields: item_name, category, or price.")
        return None

    print("\n[PASSED] Validation successful!")

    # Step 3: Store in MongoDB
    if save_to_db:
        print("\n" + "=" * 60)
        print("  STEP 3: Storing in MongoDB Atlas...")
        print("=" * 60)

        with SupplierDatabase() as db:
            doc_id = db.insert_one(product)
            total = db.count_documents()

        print(f"\n[STORED] Document ID: {doc_id}")
        print(f"Total documents in database: {total}")
    else:
        print("\n[SKIP] Skipping database storage (preview mode).")

    # Final output
    print("\n" + "=" * 60)
    print("  FINAL STRUCTURED OUTPUT")
    print("=" * 60)
    clean_output = product.to_database_dict()
    # Remove raw_text for cleaner display
    display = {k: v for k, v in clean_output.items() if k != "raw_text"}
    print(json.dumps(display, indent=2, ensure_ascii=True))

    return product


def main():
    """Interactive mode — enter supplier text and see results."""
    validate_config()

    print("\n" + "#" * 60)
    print("#   SUPPLIER DATA PIPELINE — Custom Text Processor")
    print("#" * 60)

    while True:
        print("\nOptions:")
        print("  1. Enter supplier text manually")
        print("  2. Try a quick example")
        print("  3. View all stored products")
        print("  4. Exit")

        choice = input("\nYour choice (1/2/3/4): ").strip()

        if choice == "1":
            print("\nPaste your supplier text below (press Enter twice to submit):")
            print("-" * 40)

            lines = []
            while True:
                line = input()
                if line == "":
                    break
                lines.append(line)

            if not lines:
                print("No text entered. Try again.")
                continue

            text = "\n".join(lines)
            print(f"\nYour input ({len(text)} chars):")
            print(f'  "{text[:100]}{"..." if len(text) > 100 else ""}"')

            save = input("\nSave to MongoDB? (y/n, default=y): ").strip().lower()
            save_to_db = save != "n"

            process_single_text(text, save_to_db=save_to_db)

        elif choice == "2":
            examples = [
                "Cement OPC 53 grade, Ultratech brand. Price 380 per bag. "
                "Minimum 100 bags. Delivery in Hyderabad. Contact Suresh 9123456789.",

                "We have organic honey from Kashmir. Pure and natural. "
                "500g jar for Rs.450. Bulk rate Rs.350 per jar for 50+ jars. "
                "Contact Farooq.",

                "Industrial gloves latex coated available. "
                "Pack of 12 pairs Rs.600. MOQ 50 packs. Shipping all India. "
                "Based in Coimbatore. Call 8877665544.",
            ]

            print("\nQuick examples:")
            for i, ex in enumerate(examples, 1):
                print(f"  {i}. \"{ex[:70]}...\"")

            pick = input("\nChoose example (1/2/3): ").strip()
            if pick in ("1", "2", "3"):
                text = examples[int(pick) - 1]
                print(f"\nProcessing: \"{text[:80]}...\"")
                process_single_text(text, save_to_db=True)
            else:
                print("Invalid choice.")

        elif choice == "3":
            with SupplierDatabase() as db:
                total = db.count_documents()
                print(f"\nTotal products in database: {total}")
                docs = db.find_all(limit=20)
                for i, doc in enumerate(docs, 1):
                    doc.pop("inserted_at", None)
                    doc.pop("_id", None)
                    doc.pop("raw_text", None)
                    print(f"\n-- Product {i} --")
                    print(json.dumps(doc, indent=2, ensure_ascii=True))

        elif choice == "4":
            print("\nGoodbye!")
            break

        else:
            print("Invalid choice. Enter 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
