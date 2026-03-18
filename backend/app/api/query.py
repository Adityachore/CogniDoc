from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from datetime import datetime, timezone
from app.db import get_db
from app.retrieve.embedder import embed_single
from app.retrieve.vector_store import search
from app.config import settings
import ollama

router = APIRouter()

class QueryRequest(BaseModel):
    question: str
    language: str = "en"

RAG_PROMPT = """Answer the question using ONLY the context below.
Be concise and clear. If the answer is not in the context, say "I couldn't find that in the document."

Context:
{context}

Question: {question}

Answer:"""

@router.post("/")
async def query_docs(req: QueryRequest):
    if not req.question.strip():
        raise HTTPException(400, "Question cannot be empty.")

    q_vec = embed_single(req.question)
    matches = search(q_vec, top_k=settings.top_k_results)

    if not matches:
        return {"answer": "No relevant documents found. Please upload a document first.", "sources": []}

    context = "\n\n".join(f"[{i+1}] {m['text']}" for i, m in enumerate(matches))

    response = ollama.chat(
        model=settings.ollama_model,
        messages=[{"role": "user", "content": RAG_PROMPT.format(context=context, question=req.question)}],
        options={"temperature": 0.2}
    )
    answer = response["message"]["content"].strip()

    db = get_db()
    log = await db.queries.insert_one({
        "question": req.question,
        "answer": answer,
        "sources": [m["id"] for m in matches],
        "timestamp": datetime.now(timezone.utc),
        "feedback": None,
    })

    return {
        "query_id": str(log.inserted_id),
        "answer": answer,
        "sources": [{"id": m["id"], "text": m["text"], "score": m["score"]} for m in matches]
    }
