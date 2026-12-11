from django.contrib import admin
from django.utils.html import format_html
from django.db.models import Count, Sum, F, DecimalField
from django.db.models.functions import Coalesce
from .models import Order, OrderItem, OrderStatus


# ─────────────────────────────────────────────────────────────
# INLINE: items dentro del pedido
# ─────────────────────────────────────────────────────────────
class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    fields = (
        "product",
        "quantity",
        "unit_price",
        "subtotal",
    )
    readonly_fields = ("subtotal",)
    autocomplete_fields = ("product",)

    @admin.display(description="Subtotal")
    def subtotal(self, obj):
        if obj.pk and obj.quantity and obj.unit_price:
            return f"${obj.quantity * obj.unit_price:,.2f}"
        return "—"


# ─────────────────────────────────────────────────────────────
# ORDER
# ─────────────────────────────────────────────────────────────
@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = (
        "folio",
        "customer",
        "status_badge",
        "items_count",
        "computed_total",
        "delivery_crew",
        "delivery_date",
        "created_at",   # viene de BaseModel
    )
    list_filter = (
        "status",
        "delivery_date",
        "created_at",
    )
    search_fields = (
        "folio",
        "customer__username",
        "customer__email",
        "customer__first_name",
        "customer__last_name",
        "delivery_crew__username",
    )
    list_select_related = ("customer", "delivery_crew")
    autocomplete_fields = ("customer", "delivery_crew")
    readonly_fields = ("total", "created_at", "updated_at")
    date_hierarchy = "created_at"
    ordering = ("-id",)
    inlines = [OrderItemInline]

    fieldsets = (
        ("Identificación", {
            "fields": ("folio", "customer", "status")
        }),
        ("Entrega", {
            "fields": ("delivery_crew", "delivery_date"),
        }),
        ("Totales", {
            "fields": ("total",),
        }),
        ("Auditoría", {
            "fields": ("created_at", "updated_at"),
            "classes": ("collapse",),
        }),
    )

    # ── Queryset optimizado con anotaciones ──────────────────
    def get_queryset(self, request):
        qs = super().get_queryset(request)
        return qs.annotate(
            _items_count=Count("items", distinct=True),
            _computed_total=Coalesce(
                Sum(F("items__quantity") * F("items__unit_price")),
                0,
                output_field=DecimalField(max_digits=12, decimal_places=2),
            ),
        )

    @admin.display(description="Items", ordering="_items_count")
    def items_count(self, obj):
        return obj._items_count

    @admin.display(description="Total", ordering="_computed_total")
    def computed_total(self, obj):
        return f"${obj._computed_total:,.2f}"

    # ── Badge de color por estado ────────────────────────────
    @admin.display(description="Status", ordering="status")
    def status_badge(self, obj):
        colors = {
            OrderStatus.PENDING: "#f0ad4e",    # naranja
            OrderStatus.DELIVERED: "#5cb85c",  # verde
            OrderStatus.CANCELLED: "#d9534f",  # rojo
        }
        return format_html(
            '<span style="background:{};color:#fff;padding:3px 8px;'
            'border-radius:10px;font-size:11px;">{}</span>',
            colors.get(obj.status, "#777"),
            obj.get_status_display(),
        )

    # ── Recalcular el total al guardar ───────────────────────
    def save_model(self, request, obj, form, change):
        super().save_model(request, obj, form, change)
        # Recalcula total a partir de los items y guárdalo
        agg = obj.items.aggregate(
            t=Coalesce(
                Sum(F("quantity") * F("unit_price")),
                0,
                output_field=DecimalField(max_digits=12, decimal_places=2),
            )
        )
        if obj.total != agg["t"]:
            obj.total = agg["t"]
            obj.save(update_fields=["total"])


# ─────────────────────────────────────────────────────────────
# ORDER ITEM (vista independiente)
# ─────────────────────────────────────────────────────────────
@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "order",
        "product",
        "quantity",
        "unit_price",
        "subtotal_display",
    )
    list_filter = ("order__status",)
    search_fields = (
        "order__folio",
        "order__customer__username",
        "product__name",
    )
    list_select_related = ("order__customer", "product")
    autocomplete_fields = ("order", "product")
    readonly_fields = ("subtotal_display",)
    ordering = ("-id",)

    @admin.display(description="Subtotal")
    def subtotal_display(self, obj):
        return f"${obj.quantity * obj.unit_price:,.2f}"