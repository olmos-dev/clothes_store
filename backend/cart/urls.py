from django.urls import path
from .views import (
  ShoppingCartView, 
  AddCartItemView,
  EmptyShoppingCartView,
)

urlpatterns = [
  path("", ShoppingCartView.as_view(), name="shopping-cart"),
  path("items/", AddCartItemView.as_view(), name="add-cart-item"),
  path("empty/", EmptyShoppingCartView.as_view(), name="empty-shopping_cart")
]
