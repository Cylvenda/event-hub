from rest_framework import serializers

from apps.vendors.models import (
    VendorCategory,
    VendorContact,
    VendorDocument,
    VendorLocation,
    VendorProfile,
    VendorReview,
    VendorService,
)


class VendorCategorySerializer(serializers.ModelSerializer):
    uuid = serializers.UUIDField(read_only=True)

    class Meta:
        model = VendorCategory
        fields = ["uuid", "name", "description"]


class VendorProfileSerializer(serializers.ModelSerializer):
    categories = serializers.SlugRelatedField(
        slug_field="uuid",
        queryset=VendorCategory.objects.all(),
        many=True,
        required=False,
    )
    user = serializers.UUIDField(source="user.uuid", read_only=True)
    categories_detail = VendorCategorySerializer(
        source="categories", many=True, read_only=True
    )

    class Meta:
        model = VendorProfile
        fields = [
            "uuid",
            "user",
            "business_name",
            "slug",
            "description",
            "logo",
            "cover_image",
            "categories",
            "categories_detail",
            "status",
            "verified_at",
            "average_rating",
            "total_reviews",
            "created_at",
        ]
        read_only_fields = [
            "uuid",
            "user",
            "status",
            "verified_at",
            "average_rating",
            "total_reviews",
            "created_at",
        ]

    def create(self, validated_data):
        categories = validated_data.pop("categories", [])
        vendor_profile = VendorProfile.objects.create(
            user=self.context["request"].user,
            **validated_data,
        )
        if categories:
            vendor_profile.categories.set(categories)
        return vendor_profile

    def update(self, instance, validated_data):
        categories = validated_data.pop("categories", None)
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()
        if categories is not None:
            instance.categories.set(categories)
        return instance


class VendorContactSerializer(serializers.ModelSerializer):
    uuid = serializers.UUIDField(read_only=True)
    vendor = serializers.UUIDField(source="vendor.uuid", read_only=True)

    class Meta:
        model = VendorContact
        fields = ["uuid", "vendor", "business_phone", "business_email", "is_primary"]
        read_only_fields = ["uuid", "vendor"]


class VendorLocationSerializer(serializers.ModelSerializer):
    uuid = serializers.UUIDField(read_only=True)
    vendor = serializers.UUIDField(source="vendor.uuid", read_only=True)

    class Meta:
        model = VendorLocation
        fields = [
            "uuid",
            "vendor",
            "country",
            "region",
            "district",
            "ward",
            "street",
            "latitude",
            "longitude",
        ]
        read_only_fields = ["uuid", "vendor"]


class VendorServiceSerializer(serializers.ModelSerializer):
    uuid = serializers.UUIDField(read_only=True)
    vendor = serializers.UUIDField(source="vendor.uuid", read_only=True)

    class Meta:
        model = VendorService
        fields = [
            "uuid",
            "vendor",
            "name",
            "description",
            "starting_price",
            "is_active",
        ]
        read_only_fields = ["uuid", "vendor"]


class VendorDocumentSerializer(serializers.ModelSerializer):
    uuid = serializers.UUIDField(read_only=True)
    vendor = serializers.UUIDField(source="vendor.uuid", read_only=True)

    class Meta:
        model = VendorDocument
        fields = [
            "uuid",
            "vendor",
            "document_type",
            "national_id_number",
            "lisence_number",
            "voters_id_number",
            "file",
            "verified",
            "uploaded_at",
        ]
        read_only_fields = ["uuid", "vendor", "verified", "uploaded_at"]


class VendorReviewSerializer(serializers.ModelSerializer):
    uuid = serializers.UUIDField(read_only=True)
    vendor = serializers.UUIDField(source="vendor.uuid", read_only=True)
    reviewer = serializers.UUIDField(source="reviewer.uuid", read_only=True)

    class Meta:
        model = VendorReview
        fields = ["uuid", "vendor", "reviewer", "rating", "comment", "created_at"]
        read_only_fields = ["uuid", "vendor", "reviewer", "created_at"]
