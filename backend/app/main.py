from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import ingest, query, feedback
from app.db import connect_db, close_db
from app.llm.ollama_setup import pull_model_if_needed

app = FastAPI(title="Cognidoc API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
async def startup():
    await connect_db()
    pull_model_if_needed()

@app.on_event("shutdown")
async def shutdown():
    await close_db()

app.include_router(ingest.router, prefix="/ingest", tags=["Ingest"])
app.include_router(query.router,  prefix="/query",  tags=["Query"])
app.include_router(feedback.router, prefix="/feedback", tags=["Feedback"])

@app.get("/health")
async def health():
    return {"status": "ok", "model": "llama3:8b", "vector_db": "chromadb", "translation": "argos"}
