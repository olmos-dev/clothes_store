from django.shortcuts import render
from django.conf import settings
from django.http import JsonResponse
from django.middleware.csrf import get_token
from django.views.decorators.csrf import (
    csrf_protect,
    ensure_csrf_cookie,
)
from django.utils.decorators import method_decorator
from django.utils import timezone

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from rest_framework_simplejwt.serializers import (
    TokenObtainPairSerializer,
    TokenRefreshSerializer,
)
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.exceptions import TokenError


def set_refresh_cookie(response, token):
    refresh_lifetime = settings.SIMPLE_JWT[
        "REFRESH_TOKEN_LIFETIME"
    ]

    max_age = int(refresh_lifetime.total_seconds())

    response.set_cookie(
        key=settings.REFRESH_COOKIE_NAME,
        value=token,
        max_age=max_age,
        httponly=True,
        secure=settings.REFRESH_COOKIE_SECURE,
        samesite=settings.REFRESH_COOKIE_SAMESITE,
        path=settings.REFRESH_COOKIE_PATH,
    )


@ensure_csrf_cookie
def csrf_token_view(request):
    return JsonResponse({
        "csrfToken": get_token(request)
    })


@method_decorator(csrf_protect, name="dispatch")
class CookieTokenObtainPairView(APIView):

    authentication_classes = []
    permission_classes = []

    def post(self, request):

        serializer = TokenObtainPairSerializer(
            data=request.data
        )

        serializer.is_valid(raise_exception=True)

        tokens = serializer.validated_data

        response = Response({
            "access": tokens["access"],
        }, status=status.HTTP_200_OK)

        set_refresh_cookie(
            response,
            tokens["refresh"]
        )

        return response


@method_decorator(csrf_protect, name="dispatch")
class CookieTokenRefreshView(APIView):

    authentication_classes = []
    permission_classes = []

    def post(self, request):

        refresh_token = request.COOKIES.get(
            settings.REFRESH_COOKIE_NAME
        )

        if not refresh_token:
            return Response(
                {"detail": "Refresh token no encontrado."},
                status=status.HTTP_401_UNAUTHORIZED
            )

        serializer = TokenRefreshSerializer(
            data={"refresh": refresh_token}
        )

        serializer.is_valid(raise_exception=True)

        tokens = serializer.validated_data

        response = Response({
            "access": tokens["access"],
        })

        # Si SimpleJWT rota el refresh,
        # actualizamos la cookie.
        new_refresh = tokens.get("refresh")

        if new_refresh:
            set_refresh_cookie(response, new_refresh)

        return response


@method_decorator(csrf_protect, name="dispatch")
class CookieTokenLogoutView(APIView):

    authentication_classes = []
    permission_classes = []

    def post(self, request):

        refresh_token = request.COOKIES.get(
            settings.REFRESH_COOKIE_NAME
        )

        if refresh_token:
            try:
                token = RefreshToken(refresh_token)
                token.blacklist()

            except TokenError:
                pass

        response = Response(
            {"detail": "Sesión cerrada correctamente."},
            status=status.HTTP_200_OK
        )

        response.delete_cookie(
            key=settings.REFRESH_COOKIE_NAME,
            path=settings.REFRESH_COOKIE_PATH,
            samesite=settings.REFRESH_COOKIE_SAMESITE,
        )

        return response
