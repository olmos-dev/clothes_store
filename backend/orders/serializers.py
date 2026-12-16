from django.conf import settings
from rest_framework import serializers
from .models import Order
from .services import (
  create_order_checkout, 
  retore_stock_product,
  update_order_by_owner,
  update_order_by_delivery,
)
from .models import Order, OrderItem, OrderStatus
from users.constants import OWNER_GROUP, DELIVERY_GROUP
from users.models import CustomUser

#GET ORDERS 
class OwnerOrderSerializer(serializers.ModelSerializer):
  delivery_crew_id = serializers.IntegerField(source="delivery_crew.id", read_only=True, allow_null=True)
  delivery_first_name = serializers.CharField(source="delivery_crew.first_name", read_only=True, allow_null=True)
  delivery_last_name = serializers.CharField(source="delivery_crew.last_name", read_only=True, allow_null=True)
  
  class Meta:
    model = Order
    fields = [
      "id",
      "folio",
      "status",
      "delivery_crew_id",
      "delivery_first_name",
      "delivery_last_name",
      "delivery_date",
      "total",
      "created_at",
    ]
    read_only_fields = fields

class CustomerOrderSerializer(serializers.ModelSerializer):
  class Meta:
    model = Order
    fields = [
      "id",
      "folio",
      "status",
      "delivery_date",
      "total",
      "created_at",
    ]
    read_only_fields = fields

  
def create(self, validated_data):
  user = self.context["request"].user
  return create_order_checkout(user)


class DeliveryOrderSerializer(serializers.ModelSerializer):
  total_quantity = serializers.SerializerMethodField()

  class Meta:
    model = Order
    fields = [
      "id",
      "folio",
      "status",
      "delivery_date",
      "total_quantity",
      "created_at",
    ]

  def get_total_quantity(self, obj):
    return sum(item.quantity for item in obj.items.all())

#GET ORDERS ITEMS DETAIL
class OrderItemDetailSerializer(serializers.ModelSerializer):
  subtotal = serializers.SerializerMethodField()
  product_name = serializers.CharField(source="product.name", read_only=True)
  
  class Meta:
    model = OrderItem
    fields = [
        "id",
        "product_name",
        "product_id",
        "quantity",
        "unit_price",
        "subtotal",
    ]
  
  def get_subtotal(self, obj):
    return obj.quantity * obj.unit_price

class OwnerOrderDetailSerializer(serializers.ModelSerializer):
  items = OrderItemDetailSerializer(many=True, read_only=True)
  customer_id = serializers.IntegerField(source="customer.id", read_only=True)
  customer_first_name = serializers.CharField(source="customer.first_name", read_only=True)
  customer_last_name = serializers.CharField(source="customer.last_name", read_only=True)
  customer_address = serializers.CharField(source="customer.address", read_only=True, allow_null=True)
  customer_phone = serializers.CharField(source="customer.phone", read_only=True, allow_null=True)
  delivery_crew_id = serializers.IntegerField(source="delivery_crew.id", read_only=True, allow_null=True)
  delivery_first_name = serializers.CharField(source="delivery_crew.first_name", read_only=True, allow_null=True)
  delivery_last_name = serializers.CharField(source="delivery_crew.last_name", read_only=True, allow_null=True)
  
  class Meta:
    model = Order
    fields = [
      "id",
      "folio",
      "status",
      "customer_id",
      "customer_first_name",
      "customer_last_name",
      "customer_address",
      "customer_phone",
      "delivery_crew_id",
      "delivery_first_name",
      "delivery_last_name",
      "items",
      "total",
      "created_at",
    ]
    read_only_fields = fields

class CustomerOrderDetailSerializer(serializers.ModelSerializer):
  items = OrderItemDetailSerializer(many=True, read_only=True)
  
  class Meta:
    model = Order
    fields = [
      "id",
      "folio",
      "status",
      "items",
      "delivery_date",
      "total",
      "created_at",
    ]
    read_only_fields = fields

  
  def create(self, validated_data):
    user = self.context["request"].user
    return create_order_checkout(user)


class DeliveryOrderDetailSerializer(serializers.ModelSerializer):
  total_quantity = serializers.SerializerMethodField()
  customer_first_name = serializers.CharField(source="customer.first_name",read_only=True)
  customer_last_name = serializers.CharField(source="customer.last_name",read_only=True)
  customer_address = serializers.CharField(source="customer.address", read_only=True, allow_null=True)
  customer_phone = serializers.CharField(source="customer.phone",read_only=True)

  class Meta:
    model = Order
    fields = [
      "id",
      "folio",
      "status",
      "delivery_date",
      "customer_first_name",
      "customer_last_name",
      "customer_address",
      "customer_phone",
      "total_quantity",
      "created_at",
    ]

  def get_total_quantity(self, obj):
    return sum(item.quantity for item in obj.items.all())


class OwnerOrderUpdateSerializer(serializers.ModelSerializer):
  delivery_crew_id = serializers.PrimaryKeyRelatedField(
    source="delivery_crew",
    queryset=CustomUser.objects.filter(
        groups__name=DELIVERY_GROUP
    )
  )
  class Meta:
    model = Order
    fields = [
      "delivery_crew_id",
      "delivery_date",
      "status"
    ]
     
  def update(self, instance, validated_data):
    owner = self.context["request"].user
    
    #CREATE NOTIFICATION DATABASE
    return update_order_by_owner(order=instance,owner=owner,validated_data=validated_data)
  
class DeliveryOrderUpdateSerializer(serializers.ModelSerializer):
  class Meta:
    model = Order
    fields = []

  def update(self, instance, validated_data):
    if instance.status == OrderStatus.PENDING:
      instance.status = OrderStatus.DELIVERED
      instance.save(update_fields=["status"])
      
      #CREATE NOTIFICATION DATABASE
      delivery_crew = self.context["request"].user
      update_order_by_delivery(order = instance, delivery_crew = delivery_crew)
      
      return instance
        
    else:
      raise serializers.ValidationError("This action has already been performed")
        
class CustomerOrderUpdateSerializer(serializers.ModelSerializer):
  class Meta:
      model = Order
      fields = []
      
  def update(self, instance, validated_data):
    if instance.status == OrderStatus.PENDING:
      new_status = OrderStatus.CANCELLED

    elif instance.status == OrderStatus.DELIVERED:
      new_status = OrderStatus.RETURN
      
    else:
      raise serializers.ValidationError("This action has already been performed")
    
    customer = self.context["request"].user
    
    return retore_stock_product(order_id=instance.pk, new_status=new_status, customer=customer)

