from datetime import datetime

from django.db import transaction
from djoser.serializers import UserCreateSerializer
from rest_framework import serializers

from apps.accounts.models import OTP, User
from apps.accounts.utils.send_otp import send_otp_email


class RegisterSerializer(UserCreateSerializer):
    expired_at = serializers.SerializerMethodField(read_only=True)

    class Meta(UserCreateSerializer.Meta):
        fields = ("uuid", "email", "phone", "password", "expired_at")

    @transaction.atomic
    def create(self, validated_data):

        email = validated_data.get("email")
        user = User.objects.filter(email=email).first()

        # CASE 1: active user exists
        if user and user.is_active:
            raise serializers.ValidationError({"email": "User already exists"})

        # CASE 2: inactive user → resend OTP (DO NOT return user)
        if user and not user.is_active:

            OTP.objects.filter(user=user, is_used=False).delete()

            otp = OTP.objects.create(user=user)
            send_otp_email(user, otp)

            return user  # OK only if view handles response properly

        # CASE 3: new user
        user = super().create(validated_data)

        user.is_active = False
        user.save(update_fields=["is_active"])

        otp = OTP.objects.create(user=user)
        send_otp_email(user, otp)

        return user

    def get_expired_at(self, obj) -> datetime | None:
        otp = (
            obj.otps.filter(is_used=False, is_verified=False)
            .order_by("-created_at")
            .first()
        )
        return otp.expires_at if otp else None


class VerifyOTPSerializer(serializers.Serializer):
    email = serializers.EmailField()
    code = serializers.CharField(max_length=6)

    def validate(self, attrs):

        email = attrs.get("email")
        code = attrs.get("code")

        otp = (
            OTP.objects.filter(user__email=email, code=code, is_verified=False)
            .order_by("-created_at")
            .first()
        )

        if not otp:
            raise serializers.ValidationError({"otp": "Invalid OTP"})

        if otp.is_expired():
            raise serializers.ValidationError({"otp": "OTP expired"})

        self.user = otp.user
        attrs["otp"] = otp
        return attrs


class ResendOTPSerializer(serializers.Serializer):
    email = serializers.EmailField()

    class Meta:
        fields = ("email",)
