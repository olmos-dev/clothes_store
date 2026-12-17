import django_filters
from .models import Notification


class NotificationFilter(django_filters.FilterSet):
  is_read = django_filters.BooleanFilter(
    field_name="read_at",
    lookup_expr="isnull",
    exclude=True,
    label="Read?",
  )
  
  notification_type = django_filters.ChoiceFilter(
    choices=Notification.NotificationType.choices,
    label="Type",
  )
  
  title = django_filters.CharFilter()
  
  class Meta:
    model = Notification
    fields = ["is_read", "notification_type", "title"]
  
  