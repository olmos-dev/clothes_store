from decimal import Decimal
from rest_framework import serializers
from .models import ShoppingCart, CartItem
from products.models import Product

  
class CartItemSerializer(serializers.ModelSerializer):
  product_name = serializers.CharField(source = "product.name", read_only = True)
  product_slug = serializers.CharField(source = "product.slug", read_only = True)
  subtotal = serializers.SerializerMethodField()
  
  class Meta:
    model = CartItem
    fields = [
      'id',
      'product',
      'product_name',
      'product_slug',
      'quantity',
      'unit_price',
      'subtotal',
    ]
  
  def get_subtotal(self, obj):
    return obj.quantity * obj.unit_price


class ShoppingCartSerializer(serializers.ModelSerializer):
  items = CartItemSerializer(many=True, read_only=True)
  total = serializers.SerializerMethodField()
  
  class Meta:
    model = ShoppingCart
    fields = [
      "id",
      "items",
      "total",
    ]
    
  def get_total(self, obj):
    total = sum(
      (item.quantity * item.unit_price for item in obj.items.all()),
      Decimal('0.00')
    )
    return total
  
  
class AddCartItemSerializer(serializers.Serializer):
    product = serializers.PrimaryKeyRelatedField(
      queryset = Product.objects.filter(is_active=True)
    )
    quantity = serializers.IntegerField(min_value=1)
    
    def validate_product(self, product):
      request = self.context.get("request")
      exists =  CartItem.objects.filter(cart__user_id=request.user.id, product_id=product.id).exists()
      if exists:
        raise serializers.ValidationError("Item has been added already")
      return product


class UpdateCartItemSerializer(serializers.ModelSerializer):
  
  class Meta:
    model = CartItem
    fields = ["quantity"]
  
  
        