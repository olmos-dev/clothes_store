from rest_framework import serializers
from .models import Category, Trademark

class CategorySerializer(serializers.ModelSerializer):
  class Meta:
    model = Category
    fields = ['id', 'name']
    read_only_fields = ['id']  
    
class TrademarkSerializer(serializers.ModelSerializer):
  class Meta:
    model = Trademark
    fields = ["id","name"]
    read_only_fields = ['id'] 


