"""
Unit tests for the supplier data pipeline.

These tests validate the schema, prompt building, and data validation
logic WITHOUT requiring live API keys or a database connection.
"""

import sys
import os
import pytest

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from models.supplier_schema import SupplierProduct
from pipeline.data_validator import validate_extracted_data, validate_batch
from prompts.extraction_prompts import build_extraction_prompt


# ── Schema Tests ───────────────────────────────────────────────

class TestSupplierSchema:
    """Tests for the SupplierProduct pydantic model."""

    def test_valid_full_product(self):
        """A product with all fields should validate successfully."""
        data = {
            "item_name": "Steel Rods",
            "category": "Construction Materials",
            "price": "2500 INR/ton",
            "minimum_order_quantity": "100 tons",
            "supplier_location": "Mumbai",
            "contact_person": "Rajesh",
            "contact_phone": "9876543210",
            "specifications": {"grade": "IS 2062"},
            "delivery_time": "7 days",
            "raw_text": "We sell steel rods...",
        }
        product = SupplierProduct(**data)
        assert product.item_name == "Steel Rods"
        assert product.category == "Construction Materials"
        assert product.specifications == {"grade": "IS 2062"}

    def test_valid_minimal_product(self):
        """A product with only required fields should also pass."""
        data = {
            "item_name": "Copper Wire",
            "category": "Electrical",
            "price": "500 INR/kg",
        }
        product = SupplierProduct(**data)
        assert product.item_name == "Copper Wire"
        assert product.minimum_order_quantity is None
        assert product.contact_person is None

    def test_missing_required_field(self):
        """Missing a required field should raise ValidationError."""
        data = {
            "item_name": "Steel Rods",
            # missing 'category' and 'price'
        }
        with pytest.raises(Exception):
            SupplierProduct(**data)

    def test_to_database_dict_excludes_none(self):
        """to_database_dict should not include None-valued fields."""
        data = {
            "item_name": "Test Product",
            "category": "Test",
            "price": "100 INR",
        }
        product = SupplierProduct(**data)
        db_dict = product.to_database_dict()

        assert "item_name" in db_dict
        assert "minimum_order_quantity" not in db_dict
        assert "contact_person" not in db_dict


# ── Validator Tests ────────────────────────────────────────────

class TestDataValidator:
    """Tests for the data validation functions."""

    def test_validate_valid_data(self):
        """Valid data should return a SupplierProduct instance."""
        data = {
            "item_name": "Cotton Fabric",
            "category": "Textiles",
            "price": "120 INR/meter",
        }
        result = validate_extracted_data(data)
        assert result is not None
        assert isinstance(result, SupplierProduct)
        assert result.item_name == "Cotton Fabric"

    def test_validate_invalid_data(self):
        """Invalid data (missing required fields) should return None."""
        data = {"item_name": "Incomplete"}  # missing category, price
        result = validate_extracted_data(data)
        assert result is None

    def test_validate_batch_mixed(self):
        """Batch validation should return only valid items."""
        batch = [
            {"item_name": "Product A", "category": "Cat A", "price": "10 INR"},
            {"item_name": "Incomplete"},  # invalid
            {"item_name": "Product B", "category": "Cat B", "price": "20 INR"},
        ]
        results = validate_batch(batch)
        assert len(results) == 2
        assert results[0].item_name == "Product A"
        assert results[1].item_name == "Product B"


# ── Prompt Tests ───────────────────────────────────────────────

class TestExtractionPrompts:
    """Tests for prompt template building."""

    def test_prompt_includes_supplier_text(self):
        """The built prompt should contain the input text."""
        text = "We sell copper pipes at 300 rupees per kg"
        prompt = build_extraction_prompt(text)
        assert text in prompt

    def test_prompt_includes_field_names(self):
        """The prompt should mention the fields we expect to extract."""
        prompt = build_extraction_prompt("any text")
        assert "item_name" in prompt
        assert "category" in prompt
        assert "price" in prompt
        assert "minimum_order_quantity" in prompt


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
