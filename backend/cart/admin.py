from django.contrib import admin
from django.utils.html import format_html
from django.db.models import Count, Sum, F, DecimalField
from django.db.models.functions import Coalesce
from .models import ShoppingCart, CartItem


class CartItemInline(admin.TabularInline):
    model = CartItem
    extra = 0
    fields = (
        "product",
        "quantity",
        "unit_price",
        "subtotal",
        "created_at",
    )
    readonly_fields = ("subtotal", "created_at")
    autocomplete_fields = ("product",)

    @admin.display(description="Subtotal")
    def subtotal(self, obj):
        if obj.pk and obj.quantity and obj.unit_price:
            return f"${obj.quantity * obj.unit_price:,.2f}"
        return "—"


@admin.register(ShoppingCart)
class ShoppingCartAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "customer",
        "items_count",
        "total_amount",
        "created_at",
        "updated_at",
    )
    list_select_related = ("customer",)
    search_fields = ("customer__username", "customer__email", "customer__first_name", "customer__last_name")
    readonly_fields = ("created_at", "updated_at")
    date_hierarchy = "created_at"
    ordering = ("-created_at",)
    inlines = [CartItemInline]

    def get_queryset(self, request):
        qs = super().get_queryset(request)
        return qs.annotate(
            _items_count=Count("items", distinct=True),
            _total_amount=Coalesce(
                Sum(F("items__quantity") * F("items__unit_price")),
                0,
                output_field=DecimalField(max_digits=12, decimal_places=2),
            ),
        )

    @admin.display(description="Items", ordering="_items_count")
    def items_count(self, obj):
        return obj._items_count

    @admin.display(description="Total", ordering="_total_amount")
    def total_amount(self, obj):
        return f"${obj._total_amount:,.2f}"


@admin.register(CartItem)
class CartItemAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "cart",
        "product",
        "quantity",
        "unit_price",
        "subtotal_display",
        "created_at",
    )
    list_filter = ("created_at", "product__category")
    search_fields = ("cart__customer__username", "cart__customer__email", "product__name")
    list_select_related = ("cart__customer", "product")
    autocomplete_fields = ("cart", "product")
    readonly_fields = ("created_at", "updated_at", "subtotal_display")
    ordering = ("-created_at",)

    @admin.display(description="Subtotal")
    def subtotal_display(self, obj):
        return f"${obj.quantity * obj.unit_price:,.2f}"