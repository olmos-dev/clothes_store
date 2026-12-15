from django.db import transaction
from decimal import Decimal
from django.db.models import Sum
from rest_framework import status
from rest_framework.response import Response
from rest_framework.exceptions import NotFound, ValidationError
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
  for item in cart_items:
    product = products[item.product_id]
    product.stock -= item.quantity
    product.save(update_fields=["stock"])
  
  #empty cart
  #CartItem.objects.filter(cart=cart).delete()
  
  return order, price_changes

RESTORE_STOCK_STATUSES = {
    OrderStatus.CANCELLED,
    OrderStatus.RETURN,
}


@transaction.atomic
def retore_stock_product(order_id, new_status):

    order = (
        Order.objects
        .select_for_update()
        .get(pk=order_id)
    )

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

      product_ids = [
        item["product_id"] for item in items
      ]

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

    return order
  
  
    
  
  