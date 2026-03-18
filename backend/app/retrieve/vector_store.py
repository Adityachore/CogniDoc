import chromadb
from app.config import settings

_client = chromadb.HttpClient(host=settings.chroma_host, port=settings.chroma_port)
_collection = _client.get_or_create_collection(
    name=settings.chroma_collection,
    metadata={"hnsw:space": "cosine"}
)

def upsert_chunks(doc_id: str, chunks: list[str], vectors: list[list[float]]) -> list[str]:
    ids = [f"{doc_id}_{i}" for i in range(len(chunks))]
    _collection.upsert(
        ids=ids,
        embeddings=vectors,
        documents=chunks,
        metadatas=[{"doc_id": doc_id, "chunk_index": i} for i in range(len(chunks))]
    )
    return ids

def search(query_vector: list[float], top_k: int = 5) -> list[dict]:
    results = _collection.query(
        query_embeddings=[query_vector],
        n_results=top_k,
        include=["documents", "metadatas", "distances"]
    )
    output = []
    for i, doc_id in enumerate(results["ids"][0]):
        output.append({
            "id": doc_id,
            "text": results["documents"][0][i],
            "doc_id": results["metadatas"][0][i].get("doc_id"),
            "score": round(1 - results["distances"][0][i], 3),  # cosine: 1-distance = similarity
        })
    return output
