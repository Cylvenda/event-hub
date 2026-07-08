from django.conf import settings
from rest_framework import serializers, status
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
    TokenVerifyView,
)

from apps.accounts.serializers.custom_serializers import CustomUserSerializer
from config.responses.api_response import ApiResponse


def set_auth_cookie(response, key, value, max_age):
    response.set_cookie(
        key=key,
        value=value,
        max_age=max_age,
        path=settings.AUTH_COOKIE_PATH,
        secure=settings.AUTH_COOKIE_SECURE,
        httponly=settings.AUTH_COOKIE_HTTP_ONLY,
        samesite=settings.AUTH_COOKIE_SAMESITE,
    )


def clear_auth_cookie(response, key):
    response.delete_cookie(
        key,
        path=settings.AUTH_COOKIE_PATH,
        samesite=settings.AUTH_COOKIE_SAMESITE,
    )


class LogoutSerializer(serializers.Serializer):
    pass


class CustomTokenObtainPairView(TokenObtainPairView):
    permission_classes = [AllowAny]

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        tokens = serializer.validated_data
        access_token = tokens.get("access")
        refresh_token = tokens.get("refresh")
        user = serializer.user

        response = ApiResponse.success(
            message="Login successful",
            data={
                "user": CustomUserSerializer(user).data,
                "tokens": {
                    "access": access_token,
                    "refresh": refresh_token,
                },
            },
            status_code=status.HTTP_200_OK,
        )

        set_auth_cookie(
            response, "access", access_token, settings.AUTH_COOKIE_ACCESS_MAX_AGE
        )
        set_auth_cookie(
            response, "refresh", refresh_token, settings.AUTH_COOKIE_REFRESH_MAX_AGE
        )

        return response


class CustomTokenRefreshView(TokenRefreshView):
    permission_classes = [AllowAny]

    def post(self, request, *args, **kwargs):
        refresh_token = request.COOKIES.get("refresh")

        if refresh_token:
            data = request.data.copy()
            data["refresh"] = refresh_token
            request._full_data = data

        response = super().post(request, *args, **kwargs)

        if response.status_code == status.HTTP_200_OK:
            access_token = response.data.get("access")
            rotated_refresh_token = response.data.get("refresh", refresh_token)

            response = ApiResponse.success(
                message="Token refreshed successfully",
                data={
                    "tokens": {
                        "access": access_token,
                        "refresh": rotated_refresh_token,
                    }
                },
                status_code=status.HTTP_200_OK,
            )

            set_auth_cookie(
                response, "access", access_token, settings.AUTH_COOKIE_ACCESS_MAX_AGE
            )
            set_auth_cookie(
                response,
                "refresh",
                rotated_refresh_token,
                settings.AUTH_COOKIE_REFRESH_MAX_AGE,
            )

        return response


class CustomTokenVerifyView(TokenVerifyView):
    permission_classes = [AllowAny]

    def post(self, request, *args, **kwargs):
        access_token = request.COOKIES.get("access")

        if access_token:
            data = request.data.copy()
            data["token"] = access_token
            request._full_data = data

        return super().post(request, *args, **kwargs)


class LogoutView(APIView):
    serializer_class = LogoutSerializer

    def post(self, request, *args, **kwargs):
        refresh_token = request.COOKIES.get("refresh")

        if refresh_token:
            try:
                RefreshToken(refresh_token).blacklist()
            except Exception:
                pass

        response = Response(status=status.HTTP_204_NO_CONTENT)
        clear_auth_cookie(response, "access")
        clear_auth_cookie(response, "refresh")
        return response
