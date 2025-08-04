from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["ecommerce_db"]

# Extract unique products from reviews
pipeline = [
    {"$group": {
        "_id": "$product_id",
        "category": {"$first": "$category"},
        "platform": {"$first": "$platform"}
    }}
]

results = db.reviews.aggregate(pipeline)

# Prepare and insert into products collection
products = []
for doc in results:
    products.append({
        "product_id": doc["_id"],
        "name": f"Product {doc['_id']}",  # Placeholder name
        "category": doc["category"],
        "platform": doc["platform"],
        "price": 0,  # Placeholder
        "description": "",
        "image_url": ""
    })

if products:
    db.products.drop()  # optional
    db.products.insert_many(products)
    print(f"✅ Inserted {len(products)} products into 'products' collection.")
else:
    print("⚠️ No products extracted.")
