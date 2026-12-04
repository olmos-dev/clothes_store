
from rest_framework import serializers
from .models import Product


class ProductSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(
        source="category.name",
        read_only=True
    )
    
    trademark_name = serializers.CharField(
        source="trademark.name",
        read_only=True
    )

    class Meta:
        model = Product
        fields = [
            "id",
            "name",
            "description",
            "category",
            "category_name",
            "trademark",
            "trademark_name",
            "price",
            "stock",
            "is_active",
            "image",
            "slug",
            "created_at",
            "updated_at",
            "created_by",
            "updated_by",
            "deleted_by",
        ]

        read_only_fields = [
            "id",
            "slug",
            "created_at",
            "updated_at",
            "created_by",
            "updated_by",
            "deleted_by",
        ]
