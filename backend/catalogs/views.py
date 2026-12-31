from rest_framework.viewsets import ModelViewSet
from django.db import IntegrityError, transaction
from rest_framework import status
from rest_framework.response import Response
from .models import Category, Trademark
from .serializers import CategorySerializer, TrademarkSerializer
from rest_framework import serializers
from users.permissions import IsOwnerOrReadOnly
from .pagination import CategoryPagination, TrademarkPagination
from .filters import CategoryFilter, TrademarkFilter
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import OrderingFilter


class CategoryViewSet(ModelViewSet):
  queryset = Category.objects.all()
  serializer_class = CategorySerializer
  permission_classes = [IsOwnerOrReadOnly]
  pagination_class = CategoryPagination
  filterset_class = CategoryFilter
  filter_backends = [DjangoFilterBackend, OrderingFilter]
  ordering_fields = ["name", "created_at"]
  ordering = ["name", "id"]
  
  def perform_create(self, serializer):
    try:
      with transaction.atomic():
        serializer.save()
    except IntegrityError:
      raise serializers.ValidationError({"name": "A category with this name already exists"})
    
  def perform_update(self, serializer):
    try:
        with transaction.atomic():
            serializer.save()
    except IntegrityError:
        raise serializers.ValidationError({
            "name": "A category with this name already exists"
        })
        
class TrademarkViewSet(ModelViewSet):
  queryset = Trademark.objects.all()
  serializer_class = TrademarkSerializer
  permission_classes = [IsOwnerOrReadOnly]
  pagination_class = TrademarkPagination
  filterset_class = TrademarkFilter
  filter_backends = [DjangoFilterBackend, OrderingFilter]
  ordering_fields = ["name", "created_at"]
  ordering = ["name", "id"]
  
  def perform_create(self, serializer):
      try:
        with transaction.atomic():
          serializer.save()
      except IntegrityError:
        raise serializers.ValidationError({"name": "A trademark with this name already exists."})
  
  def perform_update(self, serializer):
      try:
          with transaction.atomic():
              serializer.save()
      except IntegrityError:
          raise serializers.ValidationError({
              "name": "A trademark with this name already exists"
          })


