from django.core import mail
from django.test import override_settings
from rest_framework import status
from rest_framework.test import APITestCase

from apps.accounts.models import OTP, User


@override_settings(
    EMAIL_BACKEND="django.core.mail.backends.locmem.EmailBackend",
    AUTH_COOKIE_SECURE=False,
    AUTH_COOKIE_SAMESITE="Lax",
    ALLOWED_HOSTS=["testserver", "localhost", "127.0.0.1"],
)
class AuthFlowTests(APITestCase):
    def register_user(self, email="flow@example.com", phone="255700000001"):
        return self.client.post(
            "/api/auth/users/",
            {
                "email": email,
                "phone": phone,
                "password": "StrongPass123!",
            },
            format="json",
        )

    def test_registration_creates_inactive_user_and_sends_otp(self):
        response = self.register_user()

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

        user = User.objects.get(email="flow@example.com")
        otp = OTP.objects.get(user=user)

        self.assertFalse(user.is_active)
        self.assertFalse(otp.is_verified)
        self.assertFalse(otp.is_used)
        self.assertEqual(response.data["expired_at"], otp.expires_at)
        self.assertEqual(len(mail.outbox), 1)
        self.assertIn(otp.code, mail.outbox[0].body)

    def test_full_auth_flow(self):
        self.register_user()
        user = User.objects.get(email="flow@example.com")
        otp = OTP.objects.get(user=user)

        verify_response = self.client.post(
            "/api/auth/users/activation/",
            {"email": user.email, "code": otp.code},
            format="json",
        )

        self.assertEqual(verify_response.status_code, status.HTTP_200_OK)

        user.refresh_from_db()
        otp.refresh_from_db()
        self.assertTrue(user.is_active)
        self.assertTrue(otp.is_verified)
        self.assertTrue(otp.is_used)

        login_response = self.client.post(
            "/api/auth/login/",
            {"email": user.email, "password": "StrongPass123!"},
            format="json",
        )

        self.assertEqual(login_response.status_code, status.HTTP_200_OK)
        self.assertIn("access", self.client.cookies)
        self.assertIn("refresh", self.client.cookies)

        verify_token_response = self.client.post("/api/auth/verify/", {}, format="json")
        self.assertEqual(verify_token_response.status_code, status.HTTP_200_OK)

        refresh_response = self.client.post("/api/auth/refresh/", {}, format="json")
        self.assertEqual(refresh_response.status_code, status.HTTP_200_OK)
        self.assertEqual(
            refresh_response.data["message"],
            "Token refreshed successfully",
        )

        refresh_cookie = self.client.cookies["refresh"].value
        logout_response = self.client.post("/api/auth/logout/", {}, format="json")
        self.assertEqual(logout_response.status_code, status.HTTP_204_NO_CONTENT)

        self.client.cookies["refresh"] = refresh_cookie
        reused_refresh_response = self.client.post(
            "/api/auth/refresh/", {}, format="json"
        )
        self.assertEqual(
            reused_refresh_response.status_code, status.HTTP_401_UNAUTHORIZED
        )

    def test_resend_otp_replaces_old_unused_code(self):
        self.register_user(email="resend@example.com", phone="255700000002")
        user = User.objects.get(email="resend@example.com")
        first_otp = OTP.objects.get(user=user)

        response = self.client.post(
            "/api/auth/resend-otp/",
            {"email": user.email},
            format="json",
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(OTP.objects.filter(user=user).count(), 1)

        latest_otp = OTP.objects.get(user=user)
        self.assertNotEqual(first_otp.pk, latest_otp.pk)
        self.assertEqual(
            response.data["data"]["expired_at"],
            latest_otp.expires_at,
        )
        self.assertEqual(len(mail.outbox), 2)
