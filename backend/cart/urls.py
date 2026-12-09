from django.urls import path
from .views import (
  ShoppingCartView, 
  AddCartItemView,
  EmptyShoppingCartView,
  RemoveCartItemView,
  UpdateCartItemView
)

urlpatterns = [
  path("item/", AddCartItemView.as_view(), name="add-cart-item"),
  path("", ShoppingCartView.as_view(), name="shopping-cart"),
  path("empty/", EmptyShoppingCartView.as_view(), name="empty-shopping_cart"),
  path("item/<int:pk>/remove", RemoveCartItemView.as_view(), name="remove-cart-item"),
  path("item/<int:pk>", UpdateCartItemView.as_view(), name="update-cart-item"),
]
