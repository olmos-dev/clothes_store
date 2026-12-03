from rest_framework.routers import DefaultRouter
from .views import CategoryViewSet, TrademarkViewSet

router = DefaultRouter()

router.register(
  r'categories',
  CategoryViewSet,
  basename='category'
)

router.register(
  r'trademarks',
  TrademarkViewSet,
  basename='trademark'
)

urlpatterns = router.urls