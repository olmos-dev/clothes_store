from django.urls import path

from .views import (
    csrf_token_view,
    CookieTokenObtainPairView,
    CookieTokenRefreshView,
    CookieTokenLogoutView,
)

urlpatterns = [
    path("csrf/", csrf_token_view),

    path(
        "jwt/create/",
        CookieTokenObtainPairView.as_view()
    ),

    path(
        "jwt/refresh/",
        CookieTokenRefreshView.as_view()
    ),

    path(
        "jwt/logout/",
        CookieTokenLogoutView.as_view()
    ),
]