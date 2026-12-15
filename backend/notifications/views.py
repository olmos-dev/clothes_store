from django.shortcuts import render
from rest_framework import generics, permissions
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.utils import timezone
from .models import Notification
from .serializers import NotificationSerializer, NotificationMarkAsReadSerializer


class NotificationListView(generics.ListAPIView):
  serializer_class = NotificationSerializer
  permission_classes = [IsAuthenticated]
  
  def get_queryset(self):  
    user = self.request.user
    queryset = Notification.objects.filter(recipient=user)
    return queryset
  
class NotificationMarkAsReadView(generics.UpdateAPIView): 
  serializer_class = NotificationMarkAsReadSerializer
  permission_classes = [IsAuthenticated]
  
  def get_queryset(self):  
    user = self.request.user
    queryset = Notification.objects.filter(recipient=user)
    return queryset
  
  


