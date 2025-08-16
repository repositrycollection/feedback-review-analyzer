import pytest
from nlp.casual_text_cleaner import clean_text
from services.sentiment_service import analyze_sentiment
from services.suggestion_service import generate_suggestion

def test_clean_text():
    raw = "gr8 battery, nyc performance, lol"
    cleaned = clean_text(raw)
    assert "great" in cleaned
    assert "nice" in cleaned
    assert "laughing" in cleaned

def test_sentiment_analysis_positive():
    text = "This product is amazing and works perfectly!"
    sentiment, topics = analyze_sentiment(text, "en")
    assert "5 stars" in sentiment or "4 stars" in sentiment
    assert "general" in topics

def test_sentiment_analysis_negative():
    text = "Battery drains fast and performance is poor."
    sentiment, topics = analyze_sentiment(text, "en")
    assert "1 star" in sentiment or "2 stars" in sentiment
    assert "battery" in topics
    assert "performance" in topics

def test_suggestion_generation_negative():
    topics = ["battery", "performance"]
    sentiment = "1 star"
    suggestion = generate_suggestion(topics, sentiment)
    assert "battery" in suggestion or "performance" in suggestion

def test_suggestion_generation_positive():
    topics = ["general"]
    sentiment = "5 stars"
    suggestion = generate_suggestion(topics, sentiment)
    assert "performing well" in suggestion
