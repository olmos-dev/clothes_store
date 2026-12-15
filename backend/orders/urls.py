from django.urls import path
from .views import OrderView, OrderDetailView, OrderUpdateView

urlpatterns = [
  path("", OrderView.as_view(), name="orders"),
  path("<str:folio>/", OrderDetailView.as_view(), name="orders.show"),
  path("<str:folio>/update/", OrderUpdateView.as_view(), name="orders.update"),
]