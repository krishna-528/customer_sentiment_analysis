from pymongo import MongoClient
import json
from datetime import datetime
import os

# Connect to MongoDB (local)
client = MongoClient("mongodb://localhost:27017/")
db = client["ecommerce_db"]
reviews_col = db["reviews"]

# Insert function for Amazon JSON reviews
def insert_amazon_reviews(file_path, category):
    print(f"Inserting from: {file_path} | Category: {category}")
    with open(file_path, 'r', encoding='utf-8') as file:
        for i, line in enumerate(file):
            try:
                data = json.loads(line)
                doc = {
                    "product_id": data.get("asin"),
                    "platform": "Amazon",
                    "category": category,
                    "review_text": data.get("reviewText"),
                    "rating": data.get("overall"),
                    "review_date": datetime.strptime(data.get("reviewTime", "01 01, 2023"), "%m %d, %Y"),
                    "sentiment_score": None,
                    "sentiment_label": None
                }
                reviews_col.insert_one(doc)
                if i % 10000 == 0:
                    print(f"Inserted {i} reviews...")
            except:
                continue

#  Update this path to your folder
base_path = r"C:\Users\venka\Music\thesis"
books_path = os.path.join(base_path, "Books.json")
electronics_path = os.path.join(base_path, "Electronics.json")

# Run insertions
insert_amazon_reviews(books_path, "Books")
insert_amazon_reviews(electronics_path, "Electronics")

print(" All reviews inserted into MongoDB!")