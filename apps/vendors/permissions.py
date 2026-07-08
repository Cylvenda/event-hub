from django.shortcuts import get_object_or_404
from rest_framework.permissions import IsAuthenticated
from .models import VendorProfile

class VendorOwnershipMixin:
    def vendor_can_manage(self, vendor_profile):
        user = self.request.user
        return user.is_authenticated and (
            user == vendor_profile.user or user.is_staff or user.is_superuser
        )

    def get_vendor_profile(self):
        return get_object_or_404(VendorProfile, uuid=self.kwargs["vendor_uuid"])
