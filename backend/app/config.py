from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    # LLM
    llm_provider: str = "ollama"
    ollama_base_url: str = "http://ollama:11434"
    ollama_model: str = "llama3:8b"

    # ChromaDB
    chroma_host: str = "chromadb"
    chroma_port: int = 8000
    chroma_collection: str = "cognidoc"

    # MongoDB
    mongo_uri: str = "mongodb://mongodb:27017"
    mongo_db: str = "cognidoc"

    # App
    max_chunk_size: int = 400
    chunk_overlap: int = 50
    top_k_results: int = 5

    class Config:
        env_file = ".env"
        extra = "ignore"

settings = Settings()
