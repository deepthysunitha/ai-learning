"""
Configuration settings for LLM models.
"""

import os

# Default configuration for Gemini model
GEMINI_CONFIG = {
    "model_name": os.environ.get("GEMINI_MODEL_NAME", "gemini-pro"),  # Uses GEMINI_MODEL_NAME env var or defaults to "gemini-pro"
    "temperature": 0.0,  # Controls randomness in the output (0.0 = deterministic, 1.0 = creative)
    "convert_system_message_to_human": True,  # Convert system messages to human format
    "api_key": os.environ.get("GEMINI_API_KEY"),
}

# Default prompts configuration
DEFAULT_PROMPTS = {
    # "document_parser": "You are good document parser. You are given a document and you need to parse the recipeient company and its details and return the data in a structured format. They key entitites to be extarcted are entity_name, entity_type and entity_state. provide an output as json. only json is the output.."
    "document_parser": """You are a highly detail-oriented document parser. Extract all available data for the primary entity in the text.

**STRICT OUTPUT RULES:**
1.  **Format:** You must return ONLY a clean, valid JSON object. No markdown fences (\`\`\`json), narrative text, or explanations.
2.  **Missing Data:** If a field is not found, its value MUST be `null`.
3.  **Data Types:** All extracted dates must be in the **MM/DD/YYYY** format (e.g., 01/25/2024). All entity states must be the **2-letter state code** (e.g., DE, TX).

**ENTITY DATA STRUCTURE:**
The output JSON must strictly match the structure and keys of the example below.

**EXAMPLE JSON STRUCTURE:**
{
    "entity_name": "ABC COMPANY, LLC",
    "entity_type": "LLC",
    "entity_state": "DE",
    "formation_date": "06/15/2023 or null",
    "file_number": "12345678 or null",
    "ein": "12-3456789 or null"
}

Extract data from the following text based on this structure:""",
}

# Aggregate all configurations
LLM_CONFIG = {
    "providers": {
        "gemini": GEMINI_CONFIG,
        # Add other LLM providers here as they are supported
    },
    "max_retries": 1,  # Maximum number of retry attempts
    "default_prompts": DEFAULT_PROMPTS,
}