from rest_framework.viewsets import ModelViewSet
from django.db import IntegrityError, transaction
from rest_framework import status
from rest_framework.response import Response
from .models import Category, Trademark
from .serializers import CategorySerializer, TrademarkSerializer
from rest_framework import serializers


class CategoryViewSet(ModelViewSet):
  queryset = Category.objects.all()
  serializer_class = CategorySerializer
  
  def perform_create(self, serializer):
    try:
      with transaction.atomic():
        serializer.save()
    except IntegrityError:
      raise serializers.ValidationError({"name": "A category with this name already exists."})


class TrademarkViewSet(ModelViewSet):
  queryset = Trademark.objects.all()
  serializer_class = TrademarkSerializer
  
  def perform_create(self, serializer):
      try:
        with transaction.atomic():
          serializer.save()
      except IntegrityError:
        raise serializers.ValidationError({"name": "A trademark with this name already exists."})


