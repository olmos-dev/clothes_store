from django.db import models
from common.models import BaseModel
from catalogs.models import Category, Trademark


# Create your models here.
class Product(BaseModel):
  name = models.CharField(max_length=200)
  description = models.TextField(null=True, blank=True)
  category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name="product", null=True, blank=True)
  trademark = models.ForeignKey(Trademark, on_delete=models.PROTECT, related_name="product", null=True, blank=True)
  price = models.DecimalField(max_digits=10, decimal_places=2)
  stock = models.PositiveIntegerField(default=0)
  is_active = models.BooleanField(default=True)
  image = models.ImageField(upload_to="products/", null=True, blank=True)
  slug = models.SlugField(max_length=255, unique=True, db_index=True)
  
  def __str__(self):
    return self.name
  
  class Meta:
    db_table = 'product'
    verbose_name = 'Product'
    verbose_name_plural = 'Products'
    ordering = ['-id']
  
  
  
