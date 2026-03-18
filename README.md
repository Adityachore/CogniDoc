# Cognidoc — Local AI Document Intelligence

100% local. No API keys. No cloud. No cost.

## Stack
| Component | Technology |
|-----------|-----------|
| LLM | Ollama + Llama 3 8B (runs on your NVIDIA GPU) |
| Embeddings | sentence-transformers all-MiniLM-L6-v2 |
| Vector DB | ChromaDB (local Docker volume) |
| Translation | Argos Translate (fully offline) |
| Metadata DB | MongoDB (local Docker) |
| Backend | FastAPI (Python 3.11) |
| Frontend | React + Vite + Tailwind |


```

## Project Structure
```
cognidoc/
├── docker-compose.yml        ← 5 services, all local
├── .env                      ← no secrets needed
├── backend/
│   └── app/
│       ├── main.py           ← pulls Ollama model on startup
│       ├── api/              ← ingest / query / feedback routes
│       ├── ingest/           ← PDF, DOCX, image extraction + chunking
│       ├── llm/
│       │   ├── simplify.py   ← Ollama LLM
│       │   ├── translate.py  ← Argos Translate (offline)
│       │   └── ollama_setup.py ← auto model pull
│       └── retrieve/
│           ├── embedder.py   ← sentence-transformers (local)
│           └── vector_store.py ← ChromaDB (local)
└── frontend/
    └── src/
        ├── pages/Upload.jsx
        └── pages/Query.jsx
```
