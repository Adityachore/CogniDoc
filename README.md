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

## Quickstart

```bash
# 1. Clone / unzip the project
cd cognidoc

# 2. No .env changes needed — everything is local!
#    (optional: change OLLAMA_MODEL in .env if you want a different model)

# 3. Launch everything
docker-compose up --build

# First run will automatically pull llama3:8b (~4.7GB)
# Grab a coffee — takes 5-10 min depending on your connection
```

## Services
| Service | URL |
|---------|-----|
| Frontend | http://localhost:5173 |
| API docs | http://localhost:8000/docs |
| Health | http://localhost:8000/health |
| Ollama | http://localhost:11434 |
| ChromaDB | http://localhost:8001 |

## Changing the model
Edit `.env`:
```env
OLLAMA_MODEL=mistral:7b     # lighter
OLLAMA_MODEL=llama3:8b      # recommended (default)
OLLAMA_MODEL=llama3:70b     # best quality (needs 40GB+ RAM)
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
