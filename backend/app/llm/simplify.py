import ollama
from app.config import settings

SIMPLIFY_PROMPT = """You are an expert at making complex documents easy to understand.
Simplify the following text for a general audience. Keep key facts, remove jargon.
Be concise — aim for 60% of the original length. Return only the simplified text, no preamble.

Text:
{text}

Simplified version:"""

async def simplify_chunk(text: str) -> str:
    response = ollama.chat(
        model=settings.ollama_model,
        messages=[{
            "role": "user",
            "content": SIMPLIFY_PROMPT.format(text=text)
        }],
        options={"temperature": 0.3}
    )
    return response["message"]["content"].strip()
