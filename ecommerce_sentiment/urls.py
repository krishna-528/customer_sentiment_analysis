from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('', include('products.urls')),  # ✅ homepage
    path('admin/', admin.site.urls),
]
