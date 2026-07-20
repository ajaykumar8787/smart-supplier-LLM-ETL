"""
Pydantic models that define the expected structure of extracted supplier data.
These schemas are used for validation after LLM extraction.
"""

from typing import Optional
from pydantic import BaseModel, Field


class SupplierProduct(BaseModel):
    """Schema for a single extracted supplier product listing."""

    item_name: str = Field(
        ...,
        description="Name of the product or material being sold.",
        examples=["Steel Rods", "Sodium Hydroxide"],
    )
    category: str = Field(
        ...,
        description="Product category (e.g., Construction Materials, Chemicals).",
        examples=["Construction Materials", "Chemicals", "Textiles"],
    )
    price: str = Field(
        ...,
        description="Price with currency and unit (e.g., '2500 INR/ton').",
        examples=["2500 INR/ton", "45 INR/kg"],
    )
    minimum_order_quantity: Optional[str] = Field(
        default=None,
        description="Minimum order quantity or value, if mentioned.",
        examples=["100 tons", "500 kg", "INR 5000"],
    )
    supplier_location: Optional[str] = Field(
        default=None,
        description="City or state of the supplier.",
        examples=["Mumbai", "Ahmedabad, Gujarat"],
    )
    contact_person: Optional[str] = Field(
        default=None,
        description="Name of the contact person, if mentioned.",
        examples=["Rajesh", "Mehul"],
    )
    contact_phone: Optional[str] = Field(
        default=None,
        description="Phone number, if mentioned.",
        examples=["9876543210"],
    )
    specifications: Optional[dict] = Field(
        default=None,
        description="Any technical specs like grade, purity, dimensions, etc.",
        examples=[{"grade": "IS 2062"}, {"purity": "98%"}],
    )
    delivery_time: Optional[str] = Field(
        default=None,
        description="Delivery or lead time, if mentioned.",
        examples=["7 days", "3-5 days"],
    )
    raw_text: Optional[str] = Field(
        default=None,
        description="Original unstructured text that was processed.",
    )

    def to_database_dict(self) -> dict:
        """Convert to a dictionary suitable for MongoDB insertion,
        excluding None values to keep documents clean."""
        data = self.model_dump(exclude_none=True)
        return data
