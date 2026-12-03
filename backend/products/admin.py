from django.contrib import admin
from .models import Product
from django.utils.html import format_html

# Register your models here.
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    # Columnas en el listado
    list_display = (
        'id',
        'name',
        'category',
        'trademark',
        'price',
        'stock',
        'is_active',
        'thumbnail',          # miniatura de la imagen
    )

    # Filtros laterales
    list_filter = ('is_active', 'category', 'trademark')

    # Búsqueda
    search_fields = ('name', 'description', 'category__name', 'trademark__name')

    # Edición rápida en el listado
    list_editable = ('price', 'stock', 'is_active')

    # Autocompletado para FKs (evita cargar TODOS los registros)
    autocomplete_fields = ('category', 'trademark')

    # Optimización de queries (evita N+1)
    list_select_related = ('category', 'trademark')

    # Solo lectura
    readonly_fields = ('image_preview',)

    # Paginación
    list_per_page = 25

    # Orden por defecto (respeta el Meta pero puedes sobreescribir)
    ordering = ('-id',)

    # Formulario organizado por secciones
    fieldsets = (
        ('Información básica', {
            'fields': ('name', 'description')
        }),
        ('Clasificación', {
            'fields': ('category', 'trademark')
        }),
        ('Inventario y precio', {
            'fields': ('price', 'stock', 'is_active')
        }),
        ('Imagen', {
            'fields': ('image', 'image_preview'),
            'classes': ('collapse',),
        }),
    )

    # -------- Columnas personalizadas --------
    @admin.display(description='Imagen')
    def thumbnail(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="height:40px;border-radius:4px;" />',
                obj.image.url
            )
        return '—'

    @admin.display(description='Vista previa')
    def image_preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="max-height:200px;border-radius:6px;" />',
                obj.image.url
            )
        return 'Sin imagen'
