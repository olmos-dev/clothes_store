from users.models import CustomUser
from django.db import models


class Notification(models.Model):
  
  class NotificationType(models.TextChoices):

    # ORDERS
    ORDER_CREATED = "order_created", "Pedido creado"
    ORDER_CONFIRMED = "order_confirmed", "Pedido confirmado"
    ORDER_ASSIGNED = "order_assigned", "Pedido asignado"
    ORDER_DELIVERED = "order_delivered", "Pedido entregado"
    ORDER_CANCELLED = "order_cancelled", "Pedido cancelado"
    ORDER_RETURNED = "order_returned", "Pedido devuelto"

    # DELIVERIES
    DELIVERY_DATE_UPDATED = "delivery_date_updated", "Fecha de entrega actualizada"

    # STOCK
    LOW_STOCK = "low_stock", "Inventario bajo"
    OUT_OF_STOCK = "out_of_stock", "Producto agotado"
  
  recipient = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name="received_notifications")
  sender = models.ForeignKey(CustomUser, on_delete=models.SET_NULL, related_name="sent_notifications", null=True, blank=True)
  notification_type = models.CharField(max_length=30,choices=NotificationType.choices)
  title = models.CharField(max_length=200, null=True, blank=False)
  message = models.TextField(null=True, blank=True)
  data = models.JSONField(default=dict, blank=True)
  read_at = models.DateTimeField(null=True, blank=True)
  created_at = models.DateTimeField(auto_now_add=True)
  
  class Meta:
    db_table = 'notification'
    verbose_name = 'notification'
    verbose_name_plural = 'notifications'
    ordering = ['-created_at']
    indexes = [
      models.Index(fields=["recipient", "read_at"]),
      models.Index(fields=["recipient", "-created_at"]),
    ]
    
  def __str__(self):
    return self.title
  
  
  
