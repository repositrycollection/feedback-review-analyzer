import streamlit as st
import pandas as pd
from pymongo import MongoClient
from services.sentiment_service import analyze_sentiment
from services.suggestion_service import generate_suggestion
from core.config import Config

client = MongoClient(Config.MONGO_URI)
db = client[Config.DB_NAME]
collection = db[Config.COLLECTION_NAME]

st.set_page_config(page_title="Feedback Review Analyzer", layout="wide")
st.title("📊 Feedback Review Analyzer Dashboard")

st.header("📝 Submit a Review")

with st.form("review_form"):
    user_id = st.text_input("User ID")
    product_id = st.text_input("Product ID")
    language = st.selectbox("Language", ["en", "hi", "bn"])
    text = st.text_area("Review Text")
    submitted = st.form_submit_button("Analyze")

if submitted and text:
    sentiment, topics = analyze_sentiment(text, language)
    suggestion = generate_suggestion(topics, sentiment)

    review_data = {
        "user_id": user_id,
        "product_id": product_id,
        "language": language,
        "text": text,
        "sentiment": sentiment,
        "topics": topics,
        "suggestion": suggestion
    }

    collection.insert_one(review_data)
    st.success("Review submitted and analyzed!")
    st.write("**Sentiment:**", sentiment)
    st.write("**Topics:**", topics)
    st.write("**Suggestion:**", suggestion)

st.header("📈 Review Analytics")

data = pd.DataFrame(list(collection.find()))
if not data.empty:
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Sentiment Distribution")
        sentiment_counts = data["sentiment"].value_counts()
        st.bar_chart(sentiment_counts)

    with col2:
        st.subheader("Topic Frequency")
        all_topics = sum(data["topics"].tolist(), [])
        topic_series = pd.Series(all_topics).value_counts()
        st.bar_chart(topic_series)

    st.subheader("Recent Reviews")
    st.dataframe(data[["user_id", "product_id", "language", "sentiment", "topics", "suggestion"]].tail(10))
else:
    st.info("No reviews submitted yet.")
