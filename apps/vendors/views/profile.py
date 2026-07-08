from django.shortcuts import get_object_or_404
from rest_framework import generics, permissions, status
from rest_framework.exceptions import PermissionDenied
from rest_framework.response import Response
from rest_framework.views import APIView

from ..models import (
    VendorCategory,
    VendorContact,
    VendorDocument,
    VendorLocation,
    VendorProfile,
    VendorReview,
    VendorService,
)
from ..serializers import (
    VendorCategorySerializer,
    VendorContactSerializer,
    VendorDocumentSerializer,
    VendorLocationSerializer,
    VendorProfileSerializer,
    VendorReviewSerializer,
    VendorServiceSerializer,
)
from ..permissions import VendorOwnershipMixin


class VendorCategoryListCreateView(generics.ListCreateAPIView):
    queryset = VendorCategory.objects.all().order_by("name")
    serializer_class = VendorCategorySerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]


class VendorCategoryDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = VendorCategory.objects.all()
    serializer_class = VendorCategorySerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    lookup_field = "uuid"
    lookup_url_kwarg = "category_uuid"


class VendorProfileListCreateView(generics.ListCreateAPIView):
    queryset = VendorProfile.objects.select_related("user").prefetch_related("categories")
    serializer_class = VendorProfileSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def perform_create(self, serializer):
        serializer.save()


class VendorProfileDetailView(VendorOwnershipMixin, generics.RetrieveUpdateDestroyAPIView):
    queryset = VendorProfile.objects.select_related("user").prefetch_related("categories")
    serializer_class = VendorProfileSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    lookup_field = "uuid"
    lookup_url_kwarg = "vendor_uuid"

    def get_object(self):
        vendor_profile = super().get_object()
        if self.request.method in {"PUT", "PATCH", "DELETE"} and not self.vendor_can_manage(
            vendor_profile
        ):
            raise PermissionDenied("You do not have permission to manage this vendor.")
        return vendor_profile


class VendorContactListCreateView(VendorOwnershipMixin, generics.ListCreateAPIView):
    serializer_class = VendorContactSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def get_queryset(self):
        return VendorContact.objects.filter(
            vendor__uuid=self.kwargs["vendor_uuid"]
        ).select_related("vendor")

    def perform_create(self, serializer):
        vendor_profile = self.get_vendor_profile()
        if not self.vendor_can_manage(vendor_profile):
            raise PermissionDenied("You do not have permission to manage this vendor.")
        serializer.save(vendor=vendor_profile)


class VendorContactDetailView(VendorOwnershipMixin, generics.RetrieveUpdateDestroyAPIView):
    serializer_class = VendorContactSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    lookup_field = "uuid"
    lookup_url_kwarg = "contact_uuid"

    def get_queryset(self):
        return VendorContact.objects.filter(
            vendor__uuid=self.kwargs["vendor_uuid"]
        ).select_related("vendor")

    def get_object(self):
        contact = super().get_object()
        if self.request.method in {"PUT", "PATCH", "DELETE"} and not self.vendor_can_manage(
            contact.vendor
        ):
            raise PermissionDenied("You do not have permission to manage this vendor.")
        return contact


class VendorLocationView(VendorOwnershipMixin, APIView):
    serializer_class = VendorLocationSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def get(self, request, vendor_uuid):
        vendor_profile = get_object_or_404(VendorProfile, uuid=vendor_uuid)
        location = get_object_or_404(VendorLocation, vendor=vendor_profile)
        serializer = self.serializer_class(location)
        return Response(serializer.data)

    def post(self, request, vendor_uuid):
        vendor_profile = self.get_vendor_profile()
        if not self.vendor_can_manage(vendor_profile):
            raise PermissionDenied("You do not have permission to manage this vendor.")
        if VendorLocation.objects.filter(vendor=vendor_profile).exists():
            return Response(
                {"detail": "Vendor location already exists."},
                status=status.HTTP_400_BAD_REQUEST,
            )
        serializer = self.serializer_class(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save(vendor=vendor_profile)
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    def patch(self, request, vendor_uuid):
        vendor_profile = self.get_vendor_profile()
        location = get_object_or_404(VendorLocation, vendor=vendor_profile)
        if not self.vendor_can_manage(vendor_profile):
            raise PermissionDenied("You do not have permission to manage this vendor.")
        serializer = self.serializer_class(location, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    def delete(self, request, vendor_uuid):
        vendor_profile = self.get_vendor_profile()
        location = get_object_or_404(VendorLocation, vendor=vendor_profile)
        if not self.vendor_can_manage(vendor_profile):
            raise PermissionDenied("You do not have permission to manage this vendor.")
        location.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


class VendorServiceListCreateView(VendorOwnershipMixin, generics.ListCreateAPIView):
    serializer_class = VendorServiceSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def get_queryset(self):
        return VendorService.objects.filter(
            vendor__uuid=self.kwargs["vendor_uuid"]
        ).select_related("vendor")

    def perform_create(self, serializer):
        vendor_profile = self.get_vendor_profile()
        if not self.vendor_can_manage(vendor_profile):
            raise PermissionDenied("You do not have permission to manage this vendor.")
        serializer.save(vendor=vendor_profile)


class VendorServiceDetailView(VendorOwnershipMixin, generics.RetrieveUpdateDestroyAPIView):
    serializer_class = VendorServiceSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    lookup_field = "uuid"
    lookup_url_kwarg = "service_uuid"

    def get_queryset(self):
        return VendorService.objects.filter(
            vendor__uuid=self.kwargs["vendor_uuid"]
        ).select_related("vendor")

    def get_object(self):
        service = super().get_object()
        if self.request.method in {"PUT", "PATCH", "DELETE"} and not self.vendor_can_manage(
            service.vendor
        ):
            raise PermissionDenied("You do not have permission to manage this vendor.")
        return service


class VendorDocumentListCreateView(VendorOwnershipMixin, generics.ListCreateAPIView):
    serializer_class = VendorDocumentSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def get_queryset(self):
        return VendorDocument.objects.filter(
            vendor__uuid=self.kwargs["vendor_uuid"]
        ).select_related("vendor")

    def perform_create(self, serializer):
        vendor_profile = self.get_vendor_profile()
        if not self.vendor_can_manage(vendor_profile):
            raise PermissionDenied("You do not have permission to manage this vendor.")
        serializer.save(vendor=vendor_profile)


class VendorDocumentDetailView(VendorOwnershipMixin, generics.RetrieveUpdateDestroyAPIView):
    serializer_class = VendorDocumentSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    lookup_field = "uuid"
    lookup_url_kwarg = "document_uuid"

    def get_queryset(self):
        return VendorDocument.objects.filter(
            vendor__uuid=self.kwargs["vendor_uuid"]
        ).select_related("vendor")

    def get_object(self):
        document = super().get_object()
        if self.request.method in {"PUT", "PATCH", "DELETE"} and not self.vendor_can_manage(
            document.vendor
        ):
            raise PermissionDenied("You do not have permission to manage this vendor.")
        return document


class VendorReviewListCreateView(VendorOwnershipMixin, generics.ListCreateAPIView):
    serializer_class = VendorReviewSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def get_queryset(self):
        return VendorReview.objects.filter(
            vendor__uuid=self.kwargs["vendor_uuid"]
        ).select_related("vendor", "reviewer")

    def perform_create(self, serializer):
        vendor_profile = self.get_vendor_profile()
        serializer.save(vendor=vendor_profile, reviewer=self.request.user)


class VendorReviewDetailView(VendorOwnershipMixin, generics.RetrieveUpdateDestroyAPIView):
    serializer_class = VendorReviewSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    lookup_field = "uuid"
    lookup_url_kwarg = "review_uuid"

    def get_queryset(self):
        return VendorReview.objects.filter(
            vendor__uuid=self.kwargs["vendor_uuid"]
        ).select_related("vendor", "reviewer")

    def get_object(self):
        review = super().get_object()
        if self.request.method in {"PUT", "PATCH", "DELETE"} and not self.vendor_can_manage(
            review.vendor
        ):
            raise PermissionDenied("You do not have permission to manage this vendor.")
        return review


