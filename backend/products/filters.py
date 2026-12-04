import django_filters
from .models import Product


class ProductFilter(django_filters.FilterSet):
    name = django_filters.CharFilter(
        field_name='name',
        lookup_expr='icontains'
    )
    
    category = django_filters.NumberFilter(
        field_name='category__id'
    )
    
    trademark = django_filters.NumberFilter(
        field_name='trademark__id'
    )
    
    is_active = django_filters.BooleanFilter(
        field_name='is_active'
    )

    class Meta:
        model = Product
        fields = [
            'name',
            'category',
            'trademark',
            'is_active',
        ]