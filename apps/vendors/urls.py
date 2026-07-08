from django.urls import path

from .views.profile import (
    VendorCategoryDetailView,
    VendorCategoryListCreateView,
    VendorContactDetailView,
    VendorContactListCreateView,
    VendorDocumentDetailView,
    VendorDocumentListCreateView,
    VendorLocationView,
    VendorProfileDetailView,
    VendorProfileListCreateView,
    VendorReviewDetailView,
    VendorReviewListCreateView,
    VendorServiceDetailView,
    VendorServiceListCreateView,
)

urlpatterns = [
    path("categories/", VendorCategoryListCreateView.as_view(), name="vendor-category-list"),
    path(
        "categories/<uuid:category_uuid>/",
        VendorCategoryDetailView.as_view(),
        name="vendor-category-detail",
    ),
    path("profiles/", VendorProfileListCreateView.as_view(), name="vendor-profile-list"),
    path(
        "profiles/<uuid:vendor_uuid>/",
        VendorProfileDetailView.as_view(),
        name="vendor-profile-detail",
    ),
    path(
        "profiles/<uuid:vendor_uuid>/location/",
        VendorLocationView.as_view(),
        name="vendor-location",
    ),
    path(
        "profiles/<uuid:vendor_uuid>/contacts/",
        VendorContactListCreateView.as_view(),
        name="vendor-contact-list",
    ),
    path(
        "profiles/<uuid:vendor_uuid>/contacts/<uuid:contact_uuid>/",
        VendorContactDetailView.as_view(),
        name="vendor-contact-detail",
    ),
    path(
        "profiles/<uuid:vendor_uuid>/services/",
        VendorServiceListCreateView.as_view(),
        name="vendor-service-list",
    ),
    path(
        "profiles/<uuid:vendor_uuid>/services/<uuid:service_uuid>/",
        VendorServiceDetailView.as_view(),
        name="vendor-service-detail",
    ),
    path(
        "profiles/<uuid:vendor_uuid>/documents/",
        VendorDocumentListCreateView.as_view(),
        name="vendor-document-list",
    ),
    path(
        "profiles/<uuid:vendor_uuid>/documents/<uuid:document_uuid>/",
        VendorDocumentDetailView.as_view(),
        name="vendor-document-detail",
    ),
    path(
        "profiles/<uuid:vendor_uuid>/reviews/",
        VendorReviewListCreateView.as_view(),
        name="vendor-review-list",
    ),
    path(
        "profiles/<uuid:vendor_uuid>/reviews/<uuid:review_uuid>/",
        VendorReviewDetailView.as_view(),
        name="vendor-review-detail",
    ),
]
