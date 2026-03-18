import ollama
from app.config import settings

def pull_model_if_needed():
    """Pull the Ollama model on startup if not already downloaded."""
    try:
        models = ollama.list()
        names = [m["name"] for m in models.get("models", [])]
        if settings.ollama_model not in names:
            print(f"⬇️  Pulling {settings.ollama_model} — first run, this takes a few minutes...")
            ollama.pull(settings.ollama_model)
            print(f"✅ {settings.ollama_model} ready")
        else:
            print(f"✅ {settings.ollama_model} already available")
    except Exception as e:
        print(f"⚠️  Could not pull model: {e}")
