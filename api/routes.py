from fastapi import APIRouter
from models.schemas import Review, ReviewResponse
from services.sentiment_service import analyze_sentiment
from services.suggestion_service import generate_suggestion
from database.review_repository import save_review

router = APIRouter()

@router.post("/submit-review", response_model=ReviewResponse)
def submit_review(review: Review):
    sentiment, topics = analyze_sentiment(review.text, review.language)
    suggestion = generate_suggestion(topics, sentiment)

    review_data = review.dict()
    review_data.update({
        "sentiment": sentiment,
        "topics": topics,
        "suggestion": suggestion
    })

    save_review(review_data)
    return ReviewResponse(sentiment=sentiment, topics=topics, suggestion=suggestion)
