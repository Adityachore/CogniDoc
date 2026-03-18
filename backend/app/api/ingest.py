from fastapi import APIRouter, UploadFile, File, HTTPException
from datetime import datetime, timezone
from app.db import get_db
from app.ingest.extractor import extract_text, SUPPORTED
from app.ingest.chunker import chunk_text
from app.llm.simplify import simplify_chunk
from app.llm.extract_tags import extract_tags_from_chunk
from app.retrieve.embedder import embed
from app.retrieve.vector_store import upsert_chunks

router = APIRouter()

@router.post("/")
async def ingest_file(file: UploadFile = File(...)):
    if file.content_type not in SUPPORTED:
        raise HTTPException(400, f"Unsupported type: {file.content_type}. Use PDF, DOCX, or image.")

    file_bytes = await file.read()
    raw_text, file_type = extract_text(file_bytes, file.content_type)

    if not raw_text:
        raise HTTPException(422, "Could not extract text from file.")

    chunks = chunk_text(raw_text)
    simplified = [await simplify_chunk(c) for c in chunks]
    tags = [await extract_tags_from_chunk(c) for c in chunks]
    vectors = embed(simplified)

    db = get_db()
    
    # Aggregate raw_tags across all chunks to the doc level
    all_raw_tags = []
    for t in tags:
        if "raw_tags" in t and isinstance(t.get("raw_tags"), list):
            all_raw_tags.extend(t["raw_tags"])
    unique_tags = list(set(all_raw_tags))

    doc = {
        "filename": file.filename,
        "file_type": file_type,
        "content_type": file.content_type,
        "chunk_count": len(chunks),
        "status": "processing",
        "uploaded_at": datetime.now(timezone.utc),
        "tags_extracted": unique_tags,
        "chunk_tags": tags
    }
    result = await db.documents.insert_one(doc)
    doc_id = str(result.inserted_id)

    vector_ids = upsert_chunks(doc_id, simplified, vectors)

    await db.documents.update_one(
        {"_id": result.inserted_id},
        {"$set": {"status": "ready", "pinecone_ids": vector_ids}}
    )

    return {
        "doc_id": doc_id,
        "filename": file.filename,
        "chunks": len(chunks),
        "status": "ready",
        "tags": unique_tags
    }
