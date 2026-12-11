from django.conf import settings
from django.db import models
from django.core.validators import MinValueValidator
from products.models import Product


class ShoppingCart(models.Model):
  customer = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete = models.CASCADE, related_name="shopping_cart")
  created_at = models.DateTimeField(auto_now_add=True)
  updated_at = models.DateTimeField(auto_now=True)
  
  def __str__(self):
    return f"Shopping Cart - {self.customer}"
      
  class Meta:
    db_table = 'shopping_cart'
    verbose_name = 'cart'
    verbose_name_plural = 'carts'

class CartItem(models.Model):
  cart = models.ForeignKey(ShoppingCart, on_delete=models.CASCADE, related_name="items")
  product = models.ForeignKey(Product, on_delete=models.PROTECT, related_name="cart_items")
  quantity = models.PositiveBigIntegerField(default=1, validators=[MinValueValidator(1)])
  unit_price = models.DecimalField(max_digits=10, decimal_places=2)
  created_at = models.DateTimeField(auto_now_add=True)
  updated_at = models.DateTimeField(auto_now=True)
  
  class Meta:
    db_table = 'cart_item'
    verbose_name = 'cart item'
    verbose_name_plural = 'cart items'
    constraints = [
      models.UniqueConstraint(
        fields=['cart', 'product'],
        name='unique_product_per_cart'
      )
    ]
    
  def __str__(self):
    return f"{self.product.name} - {self.quantity}"
