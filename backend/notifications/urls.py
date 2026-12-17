from django.urls import path
from .views import NotificationListView, NotificationMarkAsReadView, NotificatioDeleteView

urlpatterns = [
  path("", NotificationListView.as_view(), name="notificacion.list"),
  path("<int:pk>/read", NotificationMarkAsReadView.as_view(), name="notificacion.read"),
  path("<int:pk>", NotificatioDeleteView.as_view(), name="notification.delete"),
]