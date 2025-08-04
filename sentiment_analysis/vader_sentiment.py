from pymongo import MongoClient
from nltk.sentiment.vader import SentimentIntensityAnalyzer
import nltk

# Download VADER data (only first time)
nltk.download("vader_lexicon")

# Connect to MongoDB
client = MongoClient("mongodb://localhost:27017/")
db = client["ecommerce_db"]
reviews_col = db.reviews

# Setup VADER
analyzer = SentimentIntensityAnalyzer()

# Find reviews with null sentiment
reviews = reviews_col.find({"sentiment_label": None}).limit(1000)  # limit for speed

count = 0
for review in reviews:
    text = review.get("review_text", "")
    if not text.strip():
        continue

    score = analyzer.polarity_scores(text)["compound"]

    if score >= 0.05:
        label = "positive"
    elif score <= -0.05:
        label = "negative"
    else:
        label = "neutral"

    reviews_col.update_one(
        {"_id": review["_id"]},
        {"$set": {"sentiment_score": score, "sentiment_label": label}}
    )
    count += 1

print(f"✅ Processed {count} reviews with VADER sentiment analysis.")
