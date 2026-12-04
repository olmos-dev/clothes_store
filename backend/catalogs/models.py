from django.db import models
from common.models import BaseModel
from django.db.models import Q

# Create your models here.
class Category(BaseModel):
  name = models.CharField(max_length=200)
  
  def __str__(self):
    return self.name
  
  class Meta:
    constraints = [
        models.UniqueConstraint(
            fields=["name"],
            condition=Q(deleted__isnull=True),
            name="unique_active_category_name",
        )
    ]
    db_table = 'category'
    verbose_name = 'Category'
    verbose_name_plural = 'Categories'
    ordering = ['-id']
    

  
class Trademark(BaseModel):
  name = models.CharField(max_length=200)
  
  def __str__(self):
    return self.name

  class Meta:
    constraints = [
        models.UniqueConstraint(
            fields=["name"],
            condition=Q(deleted__isnull=True),
            name="unique_active_trademark_name",
        )
    ]
    db_table = 'trademark'
    verbose_name = 'Trademark'
    verbose_name_plural = 'Trademarks'
    ordering = ['-id']
    
    