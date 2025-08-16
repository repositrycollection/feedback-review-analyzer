from pymongo import MongoClient

# Connect to MongoDB server (update the URI as needed)
client = MongoClient("mongodb://localhost:27017")

# Select your database
db = client["your_database_name"]

# Select the reviews collection
reviews_collection = db["reviews"]
