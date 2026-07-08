from django.contrib import admin
from django.conf import settings
from django.urls import path, include, re_path
from django.conf.urls.static import static
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView
from apps.accounts.views import VerifyOTPView

urlpatterns = [
    # admin panel endpoint
    path("admin/", admin.site.urls),
    path("api/auth/users/activation/", VerifyOTPView.as_view(), name="otp-activation"),
    # djoser endpoints
    re_path(r"^api/auth/", include("djoser.urls")),
    # re_path(r"^api/auth/", include("djoser.urls.jwt")),
    # API DOCS ENDPOINTS
    path("api/schema/", SpectacularAPIView.as_view(), name="schema"),
    path("", SpectacularSwaggerView.as_view(url_name="schema"), name="swagger-ui"),
    # notifications endpoints
    path("api/notifications/", include("apps.notifications.urls")),
    # vendor endpoints
    path("api/vendors/", include("apps.vendors.urls")),
    # auth cookies based
    path("api/", include("apps.accounts.urls")),
    # events endpoints
    path("api/", include("apps.events.urls")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
