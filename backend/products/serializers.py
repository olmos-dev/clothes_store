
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
        
    def validate_image(self, value):
        allowed_formats = [
            "image/jpeg",
            "image/png",
            "image/webp",
        ]

        if value.content_type not in allowed_formats:
            raise serializers.ValidationError("Only JPG, PNG and WEBP images are allowed")
        
        max_size = 2 * 1024 * 1024  # 2 MB

        if value.size > max_size:
            raise serializers.ValidationError("The image must not exceed 2 MB")
        
        return value
    
