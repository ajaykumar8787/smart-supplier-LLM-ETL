"""
Prompt templates for LLM-based extraction.
Kept separate so they're easy to iterate on without touching pipeline logic.
"""

EXTRACTION_SYSTEM_PROMPT = (
    "You are a data extraction assistant for a B2B supplier marketplace. "
    "Your job is to read unstructured supplier text and extract structured "
    "product information. Be precise and consistent."
)

EXTRACTION_USER_PROMPT_TEMPLATE = """
Analyze the following supplier text and extract structured product information.

--- SUPPLIER TEXT ---
{supplier_text}
--- END ---

Extract the following fields. If a field is not mentioned, set it to null.

Required fields:
- item_name: Name of the product or material
- category: Product category (e.g., "Construction Materials", "Chemicals", "Textiles", "Electronics", "Agriculture", "Packaging", "Industrial", "Leather Goods")
- price: Price with currency and unit (e.g., "2500 INR/ton", "45 INR/kg")

Optional fields:
- minimum_order_quantity: Minimum order quantity or value as a string (e.g., "100 tons", "500 kg")
- supplier_location: City or region of the supplier
- contact_person: Name of the contact person
- contact_phone: Phone number
- specifications: An object with any technical specs (grade, purity, dimensions, etc.)
- delivery_time: Delivery or lead time

IMPORTANT:
- If the text contains multiple products, extract only the PRIMARY product.
- Normalize prices to include "INR" as the currency.
- Respond ONLY with a valid JSON object. No explanations, no markdown fences.
"""


def build_extraction_prompt(supplier_text: str) -> str:
    """Fill in the template with the given supplier text."""
    return EXTRACTION_USER_PROMPT_TEMPLATE.format(supplier_text=supplier_text)
