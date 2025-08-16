from database.db import reviews_collection
import logging

def save_review(review_data: dict):
    try:
        reviews_collection.insert_one(review_data)
        logging.info("Review saved successfully.")
    except Exception as e:
        logging.error(f"Error saving review: {e}")
