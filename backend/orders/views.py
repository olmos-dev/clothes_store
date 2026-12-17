from django.shortcuts import render
from rest_framework import filters
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.generics import ListCreateAPIView, RetrieveAPIView, UpdateAPIView
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from .models import Order
from .serializers import (OwnerOrderSerializer, DeliveryOrderSerializer, CustomerOrderSerializer,
OwnerOrderDetailSerializer, DeliveryOrderDetailSerializer, CustomerOrderDetailSerializer,
OwnerOrderUpdateSerializer, DeliveryOrderUpdateSerializer, CustomerOrderUpdateSerializer)
from .services import create_order_checkout
from users.constants import OWNER_GROUP, DELIVERY_GROUP
from .pagination import OrderPagination
from .filters import OrderFilter



class OrderView(ListCreateAPIView):
  permission_classes = [IsAuthenticated]
  pagination_class = OrderPagination
  filterset_class = OrderFilter
  filter_backends = [
      DjangoFilterBackend,    
      filters.OrderingFilter,
  ]
  ordering_fields = [
    'delivery_date',
    'created_at',
    'status',
    'total',
  ]
  ordering = ['-delivery_date', '-total', '-created_at', '-status']
  
  
  def get_serializer_class(self):
    user = self.request.user
    
    #Owner 
    if user.groups.filter(name=OWNER_GROUP).exists():
      return OwnerOrderSerializer
    
    #Delivery crew
    if user.groups.filter(name=DELIVERY_GROUP).exists():
      return DeliveryOrderSerializer
    
    return CustomerOrderSerializer
  
  def get_queryset(self):
    user = self.request.user 
    
    #Owner 
    if user.groups.filter(name=OWNER_GROUP).exists():
      return Order.objects.all().select_related("delivery_crew")
    
    #Delivery crew
    if user.groups.filter(name=DELIVERY_GROUP).exists():
      return Order.objects.filter(delivery_crew=user)
    
    #Customer
    return Order.objects.filter(customer=user)

  def create(self, request, *args, **kwargs):
    user = request.user

    #Only customer
    if user.groups.filter(name__in=[OWNER_GROUP, DELIVERY_GROUP]).exists():
      return Response(
        {"detail": "You do not have permission to make purchases"},
        status=status.HTTP_403_FORBIDDEN
      )
      
    create_order_checkout(user=user)
    return Response(status=status.HTTP_201_CREATED)


class OrderDetailView(RetrieveAPIView):
  permission_classes = [IsAuthenticated]
  lookup_field = "folio"
  
  def get_serializer_class(self):
    user = self.request.user
    
    #Owner 
    if user.groups.filter(name=OWNER_GROUP).exists():
      return OwnerOrderDetailSerializer
    
    #Delivery crew
    if user.groups.filter(name=DELIVERY_GROUP).exists():
      return DeliveryOrderDetailSerializer
    
    return CustomerOrderDetailSerializer
  
  def get_queryset(self):
    user = self.request.user 
    
    #Owner 
    if user.groups.filter(name=OWNER_GROUP).exists():
      return Order.objects.all().select_related("customer","delivery_crew").prefetch_related("items__product")
    
    #Delivery crew
    if user.groups.filter(name=DELIVERY_GROUP).exists():
      return Order.objects.filter(delivery_crew=user).select_related("customer","delivery_crew").prefetch_related("items__product")
    
    #Customer
    return Order.objects.filter(customer=user).select_related("customer","delivery_crew").prefetch_related("items__product")


class OrderUpdateView(UpdateAPIView):
  permission_classes = [IsAuthenticated]
  http_method_names = ["patch"]
  lookup_field = "folio"
  
  def get_serializer_class(self):
    user = self.request.user
    
    #Owner 
    if user.groups.filter(name=OWNER_GROUP).exists():
      return OwnerOrderUpdateSerializer
    
    #Delivery crew
    if  user.groups.filter(name=DELIVERY_GROUP).exists():
      return DeliveryOrderUpdateSerializer

    #Customer
    return CustomerOrderUpdateSerializer
  
  def get_queryset(self):
    user = self.request.user
    
    #Owner 
    if user.groups.filter(name=OWNER_GROUP).exists():
      return Order.objects.all()
    
    #Delivery crew
    if user.groups.filter(name=DELIVERY_GROUP).exists():
      return Order.objects.filter(delivery_crew=user)  
    
    #Customer
    return Order.objects.filter(customer=user)

  

