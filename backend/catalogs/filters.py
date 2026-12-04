import django_filters
from .models import Category, Trademark


class CategoryFilter(django_filters.FilterSet):
  name = django_filters.CharFilter(field_name='name',lookup_expr='icontains')
  
  class Meta:
      model = Category
      fields = ['name']
        

class TrademarkFilter(django_filters.FilterSet):
  name = django_filters.CharFilter(field_name="name", lookup_expr="icontains")
  
  class Meta:
    model = Trademark
    fields = ["name"]