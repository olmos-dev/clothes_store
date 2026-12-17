from django.contrib import admin
from django.utils.html import format_html
from django.utils import timezone
from .models import Notification


@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
  list_display = (
    "id",
    "recipient",
    "sender",
    "role",
    "notification_type",
    "title",
    "is_read",
    "created_at",
  )
  list_filter = (
    "notification_type",
    "read_at",
    "created_at",
    "sender",
  )
  search_fields = (
    "recipient__username",
    "recipient__email",
    "sender__username",
    "sender__email",
    "title",
    "message",
  )
  date_hierarchy = "created_at"
  ordering = ("-created_at",)
  list_select_related = ("recipient", "sender")
  list_per_page = 50
  readonly_fields = ("created_at", "read_at_display")
  autocomplete_fields = ("recipient", "sender")

  fieldsets = (
    (
      "Destinatario y remitente",
      {
          "fields": ("recipient", "sender", "notification_type"),
      },
    ),
    (
      "Contenido",
      {
          "fields": ("title", "message", "data"),
      },
    ),
    (
      "Estado",
      {
          "fields": ("read_at", "read_at_display", "created_at"),
      },
    ),
  )

  @admin.display(description="¿Leída?", boolean=True, ordering="read_at")
  def is_read(self, obj):
    return obj.read_at is not None

  @admin.display(description="Leída el")
  def read_at_display(self, obj):
    if obj.read_at:
        return obj.read_at.strftime("%d/%m/%Y %H:%M")
    return format_html('<span style="color:#c00;">No leída</span>')

  actions = ["mark_as_read", "mark_as_unread"]

  @admin.action(description="Marcar como leídas")
  def mark_as_read(self, request, queryset):
    updated = queryset.filter(read_at__isnull=True).update(read_at=timezone.now())
    self.message_user(request, f"{updated} notificación(es) marcada(s) como leídas.")

  @admin.action(description="Marcar como no leídas")
  def mark_as_unread(self, request, queryset):
    updated = queryset.update(read_at=None)
    self.message_user(request, f"{updated} notificación(es) marcada(s) como no leídas.")
  
  @admin.display(description="Grupo(s)")
  def role(self, obj):
    groups = obj.recipient.groups.all()
    if not groups:
        return "—"
    return ", ".join(g.name for g in groups)
