from rest_framework import status
from rest_framework.generics import GenericAPIView
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from apps.accounts.models import User, OTP
from apps.accounts.serializers.auth_serializer import (
    ResendOTPSerializer,
    VerifyOTPSerializer,
)
from apps.accounts.utils.send_otp import send_otp_email


class ResendOTPView(GenericAPIView):
    permission_classes = [AllowAny]
    serializer_class = ResendOTPSerializer

    def post(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        email = serializer.validated_data["email"]

        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            return Response(
                {
                    "success": False,
                    "message": "User not found",
                    "data": None,
                    "errors": {"email": ["User does not exist"]},
                    "meta": None,
                },
                status=404,
            )

        # CASE 1: already active
        if user.is_active:
            return Response(
                {
                    "success": False,
                    "message": "Account already active",
                    "data": None,
                    "errors": {"email": ["User already verified"]},
                    "meta": None,
                },
                status=400,
            )

        # CASE 2: resend OTP
        OTP.objects.filter(user=user, is_used=False).delete()

        otp = OTP.objects.create(user=user)
        send_otp_email(user, otp)

        return Response(
            {
                "success": True,
                "message": "OTP resent successfully",
                "data": {
                    "email": user.email,
                    "expired_at": otp.expires_at,
                },
                "errors": None,
                "meta": None,
            },
            status=200,
        )


class VerifyOTPView(GenericAPIView):
    permission_classes = [AllowAny]
    serializer_class = VerifyOTPSerializer

    def post(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        otp = serializer.validated_data["otp"]
        user = otp.user

        user.is_active = True
        user.save(update_fields=["is_active"])

        otp.is_verified = True
        otp.is_used = True
        otp.save(update_fields=["is_verified", "is_used"])

        return Response(
            {
                "success": True,
                "message": "OTP verified successfully",
                "data": {"email": user.email},
                "errors": None,
                "meta": None,
            },
            status=status.HTTP_200_OK,
        )
