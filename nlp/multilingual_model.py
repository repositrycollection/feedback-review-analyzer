from transformers import pipeline

sentiment_pipeline = pipeline(
    "sentiment-analysis",
    model="nlptown/bert-base-multilingual-uncased-sentiment"
)

def get_sentiment(text: str) -> str:
    result = sentiment_pipeline(text[:512])[0]
    return result['label']
