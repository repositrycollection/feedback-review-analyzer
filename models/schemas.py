from pydantic import BaseModel
from typing import Optional, List

class Review(BaseModel):
    user_id: str
    product_id: str
    language: Optional[str]
    text: str

class ReviewResponse(BaseModel):
    sentiment: str
    topics: List[str]
    suggestion: str
