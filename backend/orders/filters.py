import django_filters
from .models import Order, OrderStatus
from users.models import CustomUser


class OrderFilter(django_filters.FilterSet):
  folio = django_filters.CharFilter(field_name="folio", lookup_expr="icontains")
  status = django_filters.ChoiceFilter(choices=OrderStatus, field_name="status", lookup_expr="exact")
  delivery_date = django_filters.DateFilter()
  customer = django_filters.ModelChoiceFilter(
      queryset=CustomUser.objects.all(),
      field_name='customer',
      lookup_expr='exact',
  )
  delivery_crew = django_filters.ModelChoiceFilter(
      queryset=CustomUser.objects.all(),
      field_name='delivery_crew',
      lookup_expr='exact',
  )
  
  class Meta:
    model = Order
    fields = ["folio","status","delivery_date", "customer", "delivery_crew"]
    