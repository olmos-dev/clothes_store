from django.db import transaction
from decimal import Decimal
from django.db.models import Sum
from rest_framework import status
import time
from rest_framework.response import Response
from rest_framework.exceptions import NotFound, ValidationError
from notifications.models import Notification
from notifications.services import create_notification, send_order_notify
from .utils import generate_order_folio  
from users.constants import OWNER_GROUP, DELIVERY_GROUP 
from cart.models import (
  ShoppingCart, 
  CartItem,
)
from .models import(
  Order,
  OrderItem,
  OrderStatus
)
from products.models import (
  Product
)
from users.models import CustomUser
from .utils import generate_order_folio


@transaction.atomic
def create_order_checkout(user):
  
  #Retrieve and lock the shopping cart
  try:
    cart = ShoppingCart.objects.select_for_update().get(customer=user)
  except ShoppingCart.DoesNotExist:
    raise NotFound({"message": "Cart does not exist"})
  
  #Retrieve and lock the items in the shopping cart
  cart_items = list(
    CartItem.objects.select_for_update()
    .select_related("product")
    .filter(cart=cart)
    .order_by("product_id")
  )
  if not cart_items:
     raise ValidationError({"message":"The cart is empty"})
  
  #Retrieve and lock the products
  product_ids = [item.product_id for item in cart_items]
  
  products = {
    product.id: product
    for product in Product.objects.filter(
        pk__in=product_ids
    ).order_by("pk").select_for_update()
  }
  
  #Checking items cart with products
  order_items = []
  price_changes = []
  total = Decimal("0.00")
  
  for item in cart_items:
    product = products.get(item.product_id)
    
    if not product or not product.is_active:
      raise ValidationError({"message": f"Product {item.product_id} is unavailable."})

    if product.stock < item.quantity:
      raise ValidationError({ "message": f"Insufficient stock for {product.name}"})
    
    if product.price != item.unit_price:
      price_changes.append({
        "product_id": product.id,
        "name": product.name,
        "old_price": item.unit_price,
        "new_price": product.price,
      })
      
    #prepare order items  
    unit_price = product.price
    subtotal = unit_price * item.quantity
    total += subtotal
   
    order_items.append({
      "product": product,
      "quantity": item.quantity,
      "unit_price": unit_price
    })
  
  #create order
  order = Order.objects.create(
    folio = generate_order_folio(),
    customer = user,
    created_by = user,
    total=total,
  )
  
  #crete cart items
  OrderItem.objects.bulk_create([
      OrderItem(
          order=order,
          product=item["product"],
          quantity=item["quantity"],
          unit_price=item["unit_price"],
          created_by = user,
      )
      for item in order_items
  ])
  
  #updating stock values from product
  owner = CustomUser.objects.get(groups__name=OWNER_GROUP)
  
  for item in cart_items:
    product = products[item.product_id]
    product.stock -= item.quantity
    product.save(update_fields=["stock"])

    if product.stock == 0:
      create_notification(
        recipient=owner,
        sender=None,
        notification_type=Notification.NotificationType.OUT_OF_STOCK,
        title="Inventario agotado",
        message=f"Se agotó el inventario de: {product.name}",
        data={
          "product_id": product.id,
          "product_name": product.name,
          "stock": product.stock,
        },
      )
      
    elif product.stock == 1:
      create_notification(
        recipient=owner,
        sender=None,
        notification_type=Notification.NotificationType.LOW_STOCK,
        title="Inventario bajo",
        message=f"Solo queda la última unidad: {product.name}",
        data={
          "product_id": product.id,
          "product_name": product.name,
          "stock": product.stock,
        },
      )
      
  #empty cart
  #CartItem.objects.filter(cart=cart).delete()
  
  #CREATE NOTIFICACION (DATABASE)
  create_notification(
    recipient=owner,
    sender=user,
    notification_type=Notification.NotificationType.ORDER_CREATED,
    title="Tiene un nuevo pedido solicitado",
    message=f"Se ha recibido el pedido con el folio: {order.folio}",
    data={
      "order_id": order.id,
      "folio": order.folio,
      "created_at": order.created_at.isoformat(),
      "total": str(order.total),
    },
  )
  
  #SEND EMAIL NOTIFICACION
  transaction.on_commit(
    lambda:send_order_notify(
      owner,
      order,
      notification_type = Notification.NotificationType.ORDER_CREATED,
      title ="Nuevo pedido solicitado",
      message ="Se ha recibido el pedido",
    )
  )
  
  return order, price_changes


RESTORE_STOCK_STATUSES = {
    OrderStatus.CANCELLED,
    OrderStatus.RETURN,
}

@transaction.atomic
def update_order_by_owner(order, owner, validated_data):
  #UPDATE ORDER FIELDS
  for field, value in validated_data.items():
    setattr(order, field, value)
  order.save()
  
  #CREATE NOTIFICACION (DATABASE) - TO DELIVERY CREW
  create_notification(
    recipient=order.delivery_crew,
    sender=owner,
    notification_type=Notification.NotificationType.ORDER_ASSIGNED,
    title="Pedido asignado",
    message=f"Se Le asignó el pedido {order.folio}",
    data={
      "order_id": order.id,
      "folio": order.folio,
      "delivery_date":order.delivery_date.isoformat(),
      "status":order.status,
    },
  )
  
  #CREATE NOTIFICACION (DATABASE) - TO CUSTOMER
  create_notification(
    recipient=order.customer,
    sender=owner,
    notification_type=Notification.NotificationType.ORDER_CONFIRMED,
    title="Su pedido ha sido confirmado",
    message=f"El pedido pronto sera enviado. Folio del pedido: {order.folio}.",
    data={
      "order_id": order.id,
      "folio": order.folio,
      "delivery_date":order.delivery_date.isoformat(),
    },
  )
  
  #SEND EMAIL NOTIFICACION
  transaction.on_commit(
    lambda:send_order_notify(
      order.delivery_crew,
      order,
      notification_type=Notification.NotificationType.ORDER_ASSIGNED,
      title ="Pedido asignado",
      message ="El pedido esta en proceso de entrega",
    )
  )
  
  return order

@transaction.atomic
def update_order_by_delivery(order, delivery_crew):
  owner = CustomUser.objects.get(groups__name=OWNER_GROUP)
  #CREATE NOTIFICATION (DATABASE) - TO OWNER
  create_notification(
    recipient=owner,
    sender=delivery_crew,
    notification_type=Notification.NotificationType.ORDER_DELIVERED,
    title="El pedido ha sido entregado",
    message=f"El pedido se entrego con el folio del pedido: {order.folio}.",
    data={
      "order_id": order.id,
      "folio": order.folio,
      "delivery_date":order.delivery_date.isoformat()
    },
  )
  
  #SEND EMAIL NOTIFICACION
  transaction.on_commit(
    lambda:send_order_notify(
      owner,
      order,
      notification_type=Notification.NotificationType.ORDER_DELIVERED,
      title="Pedido entregado",
      message ="El pedido termino el proceso de entrega",
    )
  )


  
@transaction.atomic
def retore_stock_product(order_id, new_status, customer):
  order = (Order.objects.select_for_update().get(pk=order_id))
  
  # Validate status
  if new_status not in OrderStatus.values:
    raise ValidationError("Invalid order stat")
  
  # Do not allow modifications to completed orders
  if order.status in RESTORE_STOCK_STATUSES:
    raise ValidationError("This order is already finalized.")
  
  # Do not allow the same state to be repeated
  if order.status == new_status:
    raise ValidationError("The order already has this status")

  # Restore stock
  if new_status in RESTORE_STOCK_STATUSES:
    items = (
      order.items
      .values("product_id")
      .annotate(total_quantity=Sum("quantity"))
      .order_by("product_id")
    )
    
    product_ids = [item["product_id"] for item in items]
    
    products = (
      Product.objects
      .select_for_update()
      .filter(pk__in=product_ids)
      .order_by("pk")
    )

    products_map = {
      product.pk: product
      for product in products
    }

    for item in items:
      product = products_map[item["product_id"]]
      product.stock += item["total_quantity"]
      product.save(update_fields=["stock"])
      
  order.status = new_status
  order.save(update_fields=["status"])
  
  #CREATE NOTIFICATION (DATABASE) - TO OWNER
  if new_status == OrderStatus.CANCELLED: 
    noti_type = Notification.NotificationType.ORDER_CANCELLED
    noti_title = "cancelado"
  if new_status == OrderStatus.RETURN: 
    noti_type = Notification.NotificationType.ORDER_RETURNED
    noti_title = "devuelto"
  
  owner = CustomUser.objects.get(groups__name=OWNER_GROUP)
  
  create_notification(
    recipient=owner,
    sender=customer,
    notification_type=noti_type,
    title=f"El pedido ha sido {noti_title}",
    message=f"El pedido ha sido {noti_title}. Folio del pedido: {order.folio}.",
    data={
      "order_id": order.id,
      "folio": order.folio,
      "delivery_date":order.delivery_date.isoformat(),
      "cancelled_date":order.updated_at.isoformat(),
    },
  )
  
  #SEND EMAIL NOTIFICACION
  transaction.on_commit(
    lambda:send_order_notify(
      owner,
      order,
      notification_type=noti_type,
      title=f"Pedido {noti_title}",
      message = f"Se realiza el proceso para ser {noti_title}",
    )
  )


  return order
