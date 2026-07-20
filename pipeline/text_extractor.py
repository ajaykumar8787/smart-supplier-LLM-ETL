"""
LLM-based text extractor — sends unstructured supplier text to an LLM
and receives structured JSON back.

Supports OpenAI, Google Gemini, and Groq as providers.
"""

import json
import logging

from config import settings
from prompts.extraction_prompts import (
    EXTRACTION_SYSTEM_PROMPT,
    build_extraction_prompt,
)

logger = logging.getLogger(__name__)


def _extract_via_openai(supplier_text: str) -> dict:
    """Call OpenAI's chat completion API to extract fields."""
    from openai import OpenAI

    client = OpenAI(api_key=settings.OPENAI_API_KEY)
    user_prompt = build_extraction_prompt(supplier_text)

    logger.info("Calling OpenAI model: %s", settings.OPENAI_MODEL)

    response = client.chat.completions.create(
        model=settings.OPENAI_MODEL,
        messages=[
            {"role": "system", "content": EXTRACTION_SYSTEM_PROMPT},
            {"role": "user", "content": user_prompt},
        ],
        temperature=0.1,  # Low temp for consistent extraction
        response_format={"type": "json_object"},
    )

    raw_output = response.choices[0].message.content
    logger.debug("Raw LLM response: %s", raw_output)

    return json.loads(raw_output)


def _extract_via_gemini(supplier_text: str) -> dict:
    """Call Google Gemini API to extract fields."""
    from google import genai

    client = genai.Client(api_key=settings.GEMINI_API_KEY)
    user_prompt = build_extraction_prompt(supplier_text)
    full_prompt = f"{EXTRACTION_SYSTEM_PROMPT}\n\n{user_prompt}"

    logger.info("Calling Gemini model: %s", settings.GEMINI_MODEL)

    response = client.models.generate_content(
        model=settings.GEMINI_MODEL,
        contents=full_prompt,
    )

    raw_output = response.text.strip()

    # Gemini sometimes wraps JSON in markdown fences — strip them
    if raw_output.startswith("```"):
        lines = raw_output.split("\n")
        # Remove first line (```json) and last line (```)
        raw_output = "\n".join(lines[1:-1])

    logger.debug("Raw LLM response: %s", raw_output)

    return json.loads(raw_output)


def _extract_via_groq(supplier_text: str) -> dict:
    """Call Groq API to extract fields. Groq uses OpenAI-compatible format."""
    from groq import Groq

    client = Groq(api_key=settings.GROQ_API_KEY)
    user_prompt = build_extraction_prompt(supplier_text)

    logger.info("Calling Groq model: %s", settings.GROQ_MODEL)

    response = client.chat.completions.create(
        model=settings.GROQ_MODEL,
        messages=[
            {"role": "system", "content": EXTRACTION_SYSTEM_PROMPT},
            {"role": "user", "content": user_prompt},
        ],
        temperature=0.1,
        response_format={"type": "json_object"},
    )

    raw_output = response.choices[0].message.content
    logger.debug("Raw LLM response: %s", raw_output)

    return json.loads(raw_output)


def extract_supplier_data(supplier_text: str) -> dict:
    """
    Main extraction function — routes to the configured LLM provider.

    Args:
        supplier_text: Raw, unstructured supplier text.

    Returns:
        A dictionary with extracted fields.

    Raises:
        ValueError: If the LLM returns invalid JSON.
        EnvironmentError: If the LLM provider is not configured.
    """
    provider = settings.LLM_PROVIDER

    try:
        if provider == "openai":
            result = _extract_via_openai(supplier_text)
        elif provider == "gemini":
            result = _extract_via_gemini(supplier_text)
        elif provider == "groq":
            result = _extract_via_groq(supplier_text)
        else:
            raise EnvironmentError(
                f"Unknown LLM_PROVIDER: '{provider}'. Use 'openai', 'gemini', or 'groq'."
            )
    except json.JSONDecodeError as e:
        logger.error("LLM returned invalid JSON: %s", e)
        raise ValueError(f"Failed to parse LLM response as JSON: {e}") from e

    # Attach the original text for traceability
    result["raw_text"] = supplier_text

    logger.info("Successfully extracted data for: %s", result.get("item_name", "???"))
    return result
