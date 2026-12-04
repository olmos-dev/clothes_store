from django.contrib import admin
from django.utils.html import format_html

from .models import Product


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "name",
        "category_name",
        "trademark_name",
        "price",
        "stock",
        "is_active",
        "thumbnail",
    )

    list_filter = ("is_active", "category__name", "trademark__name")

    search_fields = (
        "name",
        "description",
        "category__name",
        "trademark__name",
    )

    autocomplete_fields = ("category", "trademark")

    list_select_related = ("category", "trademark")

    readonly_fields = ("image_preview",)

    list_per_page = 25

    ordering = ("-id",)

    fieldsets = (
        ("Basic Information", {
            "fields": ("name", "description")
        }),
        ("Clasification", {
            "fields": ("category", "trademark")
        }),
        ("Price and Stock", {
            "fields": ("price", "stock", "is_active")
        }),
        ("Image", {
            "fields": ("image", "image_preview"),
            "classes": ("collapse",),
        }),
    )

    @admin.display(description="Category", ordering="category__name")
    def category_name(self, obj):
        return obj.category.name if obj.category else "-"

    @admin.display(description="TradeMark", ordering="trademark__name")
    def trademark_name(self, obj):
        return obj.trademark.name if obj.trademark else "-"

    @admin.display(description="Imagen")
    def thumbnail(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="height:40px;border-radius:4px;" />',
                obj.image.url
            )
        return "—"

    @admin.display(description="Vista previa")
    def image_preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="max-height:200px;border-radius:6px;" />',
                obj.image.url
            )
        return "Sin imagen"
    