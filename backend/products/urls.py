from django.urls import path
from .views import ProductDetailView, ProductView


urlpatterns = [
  path("products", ProductView.as_view(), name="products"),
  path("products/<slug:slug>/", ProductDetailView.as_view(),name="product-detail"),
]