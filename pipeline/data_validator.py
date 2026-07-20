"""
Data validator — takes the raw dict from the LLM and validates it
against the SupplierProduct pydantic schema.
"""

import logging
from typing import Optional

from pydantic import ValidationError

from models.supplier_schema import SupplierProduct

logger = logging.getLogger(__name__)


def validate_extracted_data(raw_data: dict) -> Optional[SupplierProduct]:
    """
    Validate LLM-extracted data against the SupplierProduct schema.

    Args:
        raw_data: Dictionary returned by the text extractor.

    Returns:
        A validated SupplierProduct instance, or None if validation fails.
    """
    try:
        product = SupplierProduct(**raw_data)
        logger.info("✓ Validation passed for: %s", product.item_name)
        return product

    except ValidationError as e:
        logger.warning("✗ Validation failed: %s", e)
        logger.debug("Raw data was: %s", raw_data)
        return None


def validate_batch(raw_data_list: list[dict]) -> list[SupplierProduct]:
    """
    Validate a batch of extracted data dicts.

    Returns only the successfully validated items.
    """
    validated = []
    for i, raw in enumerate(raw_data_list):
        product = validate_extracted_data(raw)
        if product:
            validated.append(product)
        else:
            logger.warning("Skipped item %d due to validation failure.", i + 1)

    logger.info(
        "Batch validation: %d/%d items passed.",
        len(validated),
        len(raw_data_list),
    )
    return validated
