from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.db import get_db
from bson import ObjectId

router = APIRouter()

class FeedbackRequest(BaseModel):
    query_id: str
    rating: int   # 1 = thumbs up, -1 = thumbs down
    comment: str = ""

@router.post("/")
async def submit_feedback(req: FeedbackRequest):
    db = get_db()
    result = await db.queries.update_one(
        {"_id": ObjectId(req.query_id)},
        {"$set": {"feedback": req.rating, "feedback_comment": req.comment}}
    )
    if result.matched_count == 0:
        raise HTTPException(404, "Query not found.")
    return {"status": "ok"}
