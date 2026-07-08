from django.urls import path
from apps.accounts.views import (
    CustomTokenObtainPairView,
    CustomTokenRefreshView,
    CustomTokenVerifyView,
    LogoutView,
    RegionListView,
    DistrictListView,
    ResendOTPView,
    VerifyOTPView,
)

urlpatterns = [
    path("auth/login/", CustomTokenObtainPairView.as_view(), name="login"),
    path("auth/refresh/", CustomTokenRefreshView.as_view(), name="token_refresh"),
    path("auth/verify/", CustomTokenVerifyView.as_view(), name="token_verify"),
    path("auth/logout/", LogoutView.as_view(), name="logout"),
    path("auth/verify-otp/", VerifyOTPView.as_view(), name="verify-otp"),
    path("auth/resend-otp/", ResendOTPView.as_view(), name="resend-otp"),

    # locations
    path("regions/", RegionListView.as_view(), name="region-list"),
    path("districts/", DistrictListView.as_view(), name="district-list"),
]
