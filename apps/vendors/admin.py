from django.contrib import admin
from .models import (
    VendorCategory,
    VendorContact,
    VendorDocument,
    VendorLocation,
    VendorProfile,
    VendorReview,
    VendorService,
)

admin.site.register(VendorProfile)
admin.site.register(VendorCategory)
admin.site.register(VendorContact)
admin.site.register(VendorLocation)
admin.site.register(VendorService)
admin.site.register(VendorDocument)
admin.site.register(VendorReview)
