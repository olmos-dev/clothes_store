from rest_framework import serializers
from .models import Notification
from django.utils import timezone


class NotificationSerializer(serializers.ModelSerializer):
  class Meta:
    model = Notification
    fields = [
      "id",
      "notification_type",
      "title",
      "message",
      "data",
      "read_at",
      "created_at",
    ]
    read_only_fields = fields
    
class NotificationMarkAsReadSerializer(serializers.ModelSerializer):
  class Meta:
    model = Notification
    fields = []
    
  def update(self, instance, validated_data):
    if instance.created_at is None:
      instance.read_at = timezone.now()
      instance.save(update_fields=["read_at"])
    return instance
        
      