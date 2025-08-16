from nlp.multilingual_model import get_sentiment
from nlp.casual_text_cleaner import clean_text
from utils.language_utils import detect_language

def analyze_sentiment(text: str, lang: str = None):
    cleaned_text = clean_text(text)
    lang = lang or detect_language(cleaned_text)
    
    sentiment = get_sentiment(cleaned_text)
    
    topics = []
    if "battery" in cleaned_text:
        topics.append("battery")
    if "performance" in cleaned_text:
        topics.append("performance")
    if not topics:
        topics.append("general")
    
    return sentiment, topics
