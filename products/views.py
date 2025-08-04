from django.shortcuts import render
from django.conf import settings

def product_list(request):
    db = settings.MONGO_DB
    products = list(db.products.find().limit(100))

    selected_product = None
    reviews = []

    product_id = request.GET.get("product_id")
    if product_id:
        selected_product = db.products.find_one({"product_id": product_id})
        reviews = list(db.reviews.find({"product_id": product_id}).sort("review_date", -1))

    return render(request, 'products/product_list.html', {
        "products": products,
        "selected_product": selected_product,
        "reviews": reviews,
    })
