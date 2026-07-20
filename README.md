# 🏭 Supplier Data Pipeline

> A Python pipeline that transforms unstructured supplier text into structured JSON using LLM APIs and stores it in MongoDB Atlas — simulating real-world B2B data cleaning workflows.

## 🎯 What It Does

1. **Ingests** messy, unstructured supplier descriptions (e.g., _"We sell steel rods, min order 100, price 2500 rupees per ton"_)
2. **Extracts** structured fields using an LLM API (OpenAI / Google Gemini)
3. **Validates** the extracted JSON against a defined schema
4. **Stores** clean, structured data into MongoDB Atlas
5. **Verifies** the stored data via database queries

## 📂 Project Structure

```
supplier-data-pipeline/
├── config/
│   └── settings.py              # Environment and app configuration
├── data/
│   └── sample_supplier_texts.py # Simulated messy supplier inputs
├── models/
│   └── supplier_schema.py       # Data validation schemas
├── pipeline/
│   ├── text_extractor.py        # LLM-based field extraction
│   ├── data_validator.py        # JSON schema validation
│   └── database_handler.py      # MongoDB CRUD operations
├── prompts/
│   └── extraction_prompts.py    # Prompt templates for the LLM
├── scripts/
│   ├── run_pipeline.py          # Main entry point — runs full pipeline
│   └── verify_database.py       # Query MongoDB to verify stored data
├── tests/
│   └── test_pipeline.py         # Unit tests
├── .env.example                 # Template for environment variables
├── requirements.txt             # Python dependencies
└── README.md                    # This file
```

## 🛠 Tech Stack

| Tool            | Purpose                              |
|-----------------|--------------------------------------|
| **Python 3.10+**| Core scripting language              |
| **OpenAI API**  | LLM for text → structured extraction|
| **Google Gemini**| Alternative LLM provider            |
| **MongoDB Atlas**| Cloud database for structured JSON  |
| **pymongo**     | MongoDB driver for Python            |
| **pydantic**    | Data validation and schema models    |

## ⚡ Quick Start

### 1. Clone & Install

```bash
cd supplier-data-pipeline
pip install -r requirements.txt
```

### 2. Configure Environment

```bash
cp .env.example .env
```

Edit `.env` and fill in your API keys:

```env
# Choose one LLM provider
OPENAI_API_KEY=sk-your-openai-key-here
GEMINI_API_KEY=your-gemini-key-here
LLM_PROVIDER=openai   # or "gemini"

# MongoDB Atlas connection
MONGODB_URI=mongodb+srv://user:password@cluster.mongodb.net/
MONGODB_DATABASE=supplier_marketplace
```

### 3. Run the Pipeline

```bash
python -m scripts.run_pipeline
```

### 4. Verify Stored Data

```bash
python -m scripts.verify_database
```

### 5. Run Tests

```bash
python -m pytest tests/ -v
```

## 📊 Example

**Input (messy text):**
```
We sell steel rods, min order 100, price 2500 rupees per ton.
Contact: Rajesh, Mumbai. Grade: IS 2062.
```

**Output (structured JSON):**
```json
{
  "item_name": "Steel Rods",
  "category": "Construction Materials",
  "price": "2500 INR/ton",
  "minimum_order_quantity": 100,
  "supplier_location": "Mumbai",
  "contact_person": "Rajesh",
  "specifications": {"grade": "IS 2062"},
  "raw_text": "We sell steel rods, min order 100..."
}
```

## 📝 Resume Line

> _"Built a Python pipeline using LLM APIs to transform unstructured supplier text into structured JSON and store it in MongoDB Atlas, simulating real-world B2B data cleaning workflows."_

## 📜 License

MIT License
