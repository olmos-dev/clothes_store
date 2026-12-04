from rest_framework.generics import RetrieveUpdateDestroyAPIView
from rest_framework.generics import ListCreateAPIView
from rest_framework.filters import OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend
from users.permissions import IsOwnerOrReadOnly
from .models import Product
from .serializers import ProductSerializer
from .pagination import ProductPagination
from .filters import ProductFilter
from .utils import generate_product_slug

class ProductView(ListCreateAPIView):
  serializer_class = ProductSerializer
  permission_classes = [IsOwnerOrReadOnly]
  pagination_class = ProductPagination
  filterset_class = ProductFilter
  filter_backends = [
      DjangoFilterBackend,
      OrderingFilter,
  ]
  ordering_fields = ['price',]
  ordering = ['name']
  
  def get_queryset(self):
    queryset = Product.objects.select_related("category", "trademark")
    return queryset
  
  def perform_create(self, serializer):
    name = serializer.validated_data['name']
    serializer.save(
      slug = generate_product_slug(name),
      created_by=self.request.user
    )
    
class ProductDetailView(RetrieveUpdateDestroyAPIView):
  serializer_class = ProductSerializer
  permission_classes = [IsOwnerOrReadOnly]
  lookup_field = 'slug'
  lookup_url_kwarg = 'slug'
  
  def get_queryset(self):
    queryset = Product.objects.select_related("category", "trademark")
    return queryset
  
  def perform_update(self, serializer):
    serializer.save(updated_by=self.request.user)

  def perform_destroy(self, instance):
    instance.deleted_by = self.request.user
    instance.save(update_fields=["deleted_by"])
    instance.delete()

