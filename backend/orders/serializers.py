from rest_framework import serializers
from .models import Order
from .services import create_order_checkout
from .models import Order, OrderItem

#GET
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

#POST