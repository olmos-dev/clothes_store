from django.shortcuts import render
from rest_framework import generics, permissions
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.filters import SearchFilter, OrderingFilter
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from django.utils import timezone
from django.db.models import Count, Q
from .models import Notification
from .serializers import NotificationSerializer, NotificationMarkAsReadSerializer
from .pagination import NotificationPagination
from .filters import NotificationFilter

class NotificationListView(generics.ListAPIView):
  serializer_class = NotificationSerializer
  permission_classes = [IsAuthenticated]
  filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
  pagination_class = NotificationPagination
  filterset_class = NotificationFilter
  search_fields = ["title"]
  ordering_fields = ["created_at", "read_at"]

  def get_queryset(self):
    return Notification.objects.filter(recipient=self.request.user).order_by("-created_at")

  def list(self, request, *args, **kwargs):
    queryset = self.filter_queryset(self.get_queryset())

    counts = queryset.aggregate(
      total=Count("id"),
      read=Count("id", filter=Q(read_at__isnull=False)),
      unread=Count("id", filter=Q(read_at__isnull=True))
    )

    page = self.paginate_queryset(queryset)

    if page is not None:
      serializer = self.get_serializer(page, many=True)
      response = self.get_paginated_response(serializer.data)
      response.data["counts"] = counts
      return response

    serializer = self.get_serializer(queryset, many=True)

    return Response({
      "counts": counts,
      "results": serializer.data
    })
    
    
class NotificationMarkAsReadView(generics.UpdateAPIView): 
  serializer_class = NotificationMarkAsReadSerializer
  permission_classes = [IsAuthenticated]
  http_method_names = ["patch"]
  
  def get_queryset(self):  
    return Notification.objects.filter(recipient=self.request.user)
  
class NotificatioDeleteView(generics.DestroyAPIView):
  serializer_class = NotificationSerializer
  permission_classes = [IsAuthenticated]
  
  def get_queryset(self):  
    return Notification.objects.filter(recipient=self.request.user)
  
  


