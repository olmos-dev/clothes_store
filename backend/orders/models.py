from django.conf import settings
from django.db import models
from products.models import Product
from common.models import BaseModel
from django.core.validators import MinValueValidator

# Create your models here.
class OrderStatus(models.TextChoices):
  PENDING = "PENDING", "Pending"
  DELIVERED = "DELIVERED", "Delivered"
  CANCELLED = "CANCELLED", "Cancelled"
  RETURN = "RETURN", "Return"
  
class Order(BaseModel):
  folio = models.CharField(max_length=20, unique=True, db_index=True)
  customer = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete = models.CASCADE, related_name="orders")
  delivery_crew = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete = models.CASCADE, related_name="deliveries", null=True, blank=True)
  delivery_date = models.DateField(null=True, blank=True)
  status = models.CharField(max_length=20, choices=OrderStatus, default=OrderStatus.PENDING, db_index=True)
  total = models.DecimalField(max_digits=10, decimal_places=2)
  
  def __str__(self):
    return self.folio
  
  class Meta:
    db_table = 'order'
    verbose_name = 'Order'
    verbose_name_plural = 'Orders'
    ordering = ['-id']

class OrderItem(BaseModel):
  order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name="items")
  product = models.ForeignKey(Product, on_delete=models.PROTECT, related_name="order_items")
  quantity = models.PositiveBigIntegerField(default=1, validators=[MinValueValidator(1)])
  unit_price = models.DecimalField(max_digits=10, decimal_places=2)
  
  class Meta:
    db_table = 'order_item'
    verbose_name = 'Order Item'
    verbose_name_plural = 'Order Items'
    ordering = ['-id']
  
  
