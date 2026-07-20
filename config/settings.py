"""
Application configuration — loads environment variables and provides
a single source of truth for all settings used across the pipeline.
"""

import os
from dotenv import load_dotenv

# Load .env file from project root
load_dotenv()


# --- LLM Provider Configuration ---

LLM_PROVIDER = os.getenv("LLM_PROVIDER", "openai").lower()

# OpenAI
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")

# Google Gemini
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-2.0-flash")

# Groq
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
GROQ_MODEL = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")


# --- MongoDB Atlas Configuration ---

MONGODB_URI = os.getenv("MONGODB_URI", "")
MONGODB_DATABASE = os.getenv("MONGODB_DATABASE", "supplier_marketplace")
MONGODB_COLLECTION = os.getenv("MONGODB_COLLECTION", "supplier_products")


# --- Validation ---

def validate_config():
    """Check that the minimum required config is present."""
    errors = []

    if LLM_PROVIDER == "openai" and not OPENAI_API_KEY:
        errors.append("OPENAI_API_KEY is missing. Set it in your .env file.")
    elif LLM_PROVIDER == "gemini" and not GEMINI_API_KEY:
        errors.append("GEMINI_API_KEY is missing. Set it in your .env file.")
    elif LLM_PROVIDER == "groq" and not GROQ_API_KEY:
        errors.append("GROQ_API_KEY is missing. Set it in your .env file.")
    elif LLM_PROVIDER not in ("openai", "gemini", "groq"):
        errors.append(f"Unknown LLM_PROVIDER '{LLM_PROVIDER}'. Use 'openai', 'gemini', or 'groq'.")

    if not MONGODB_URI:
        errors.append("MONGODB_URI is missing. Set it in your .env file.")

    if errors:
        raise EnvironmentError(
            "Configuration errors:\n" + "\n".join(f"  • {e}" for e in errors)
        )
