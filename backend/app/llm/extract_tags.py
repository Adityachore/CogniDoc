import os
import json
import ollama
from app.config import settings

# Load the prompt template
_PROMPT_PATH = os.path.join(os.path.dirname(__file__), "tag_extraction_prompt.txt")
with open(_PROMPT_PATH, "r", encoding="utf-8") as f:
    TAG_EXTRACTION_PROMPT = f.read()

async def extract_tags_from_chunk(chunk_text: str) -> dict:
    """
    Extracts structured entities, tags, and metadata from a document chunk.
    Uses Ollama in JSON mode for structured output.
    """
    try:
        response = ollama.chat(
            model=settings.ollama_model,
            messages=[
                {"role": "system", "content": TAG_EXTRACTION_PROMPT},
                {"role": "user", "content": chunk_text}
            ],
            options={"temperature": 0.1},
            format="json"  # Enforces JSON output from Llama 3
        )
        
        content = response["message"]["content"]
        return json.loads(content)
    except Exception as e:
        print(f"⚠️ Tag extraction failed for chunk: {e}")
        return {}
