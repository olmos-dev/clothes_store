from rest_framework import generics, status
from rest_framework.generics import DestroyAPIView, UpdateAPIView
from rest_framework.response import Response
from django.db import transaction
from users.permissions import IsCustomerOnly
from .models import ShoppingCart, CartItem
from .serializers import (
  ShoppingCartSerializer, 
  AddCartItemSerializer, 
  CartItemSerializer,
  UpdateCartItemSerializer,
)


#SHOW CART
class ShoppingCartView(generics.RetrieveAPIView):
  serializer_class = ShoppingCartSerializer
  permission_classes = [IsCustomerOnly]
    
  def get_object(self):
    cart, _ = (
      ShoppingCart.objects.prefetch_related("items__product").get_or_create(customer=self.request.user)
    )
    return cart
    
  
#ADD ITEMS TO CART
class AddCartItemView(generics.CreateAPIView):
  serializer_class = AddCartItemSerializer
  permission_classes = [IsCustomerOnly]
  
  def perform_create(self, serializer):
    with transaction.atomic():
      cart, created = ShoppingCart.objects.get_or_create(customer = self.request.user)
      product = serializer.validated_data["product"]
      quantity = serializer.validated_data["quantity"]
          
      CartItem.objects.create(
        cart = cart, 
        product = product,
        quantity = quantity,
        unit_price = product.price
      )
  
  def create(self, request, *args, **kwargs):
    serializer = self.get_serializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    
    self.perform_create(serializer)
    
    return Response(
      {"message": "Product added to cart successfully"},
      status=status.HTTP_201_CREATED
    )    
    
#PARTIAL UPDATE - ITEMS PRODUCTS CART
class UpdateCartItemView(UpdateAPIView):
  serializer_class = UpdateCartItemSerializer
  permission_classes = [IsCustomerOnly]
  
  def get_queryset(self):
    queryset = CartItem.objects.filter(
      cart__customer = self.request.user
    )
    return queryset


#REMOVE ITEM - SHOPPING CART
class RemoveCartItemView(DestroyAPIView):
  serializer_class = CartItemSerializer
  permission_classes = [IsCustomerOnly]
  
  def get_queryset(self):
    queryset = CartItem.objects.filter(
      cart__customer = self.request.user
    )
    return queryset
  
      
#EMPTY SHOPPING CART
class EmptyShoppingCartView(generics.GenericAPIView):
    permission_classes = [IsCustomerOnly]

    def delete(self, request, *args, **kwargs):
        CartItem.objects.filter(cart__customer=request.user).delete()
        return Response(status=status.HTTP_204_NO_CONTENT)