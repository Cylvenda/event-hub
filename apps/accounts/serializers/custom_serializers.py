from djoser.serializers import UserSerializer
from rest_framework import serializers
from apps.accounts.models import User, UserProfile, District, Region


class UserProfileSerializer(serializers.ModelSerializer):
    region_uuid = serializers.UUIDField(
        source="region.uuid", required=False, allow_null=True
    )
    district_uuid = serializers.UUIDField(
        source="district.uuid", required=False, allow_null=True
    )
    region_name = serializers.CharField(source="region.name", read_only=True)
    district_name = serializers.CharField(source="district.name", read_only=True)

    class Meta:
        model = UserProfile
        fields = (
            "uuid",
            "profile_image",
            "date_of_birth",
            "gender",
            "country",
            "tribe",
            "marital_status",
            "occupation",
            "veo_name",
            "region_uuid",
            "region_name",
            "district_uuid",
            "district_name",
            "residence",
            "nida_number",
            "is_profile_complete",
        )

    def update(self, instance, validated_data):
        # Explicitly check for presence in validated_data to support partial updates and nulling
        if "region" in validated_data:
            region_data = validated_data.pop("region", {})
            region_uuid = region_data.get("uuid", None) if region_data else None
            if region_uuid:
                instance.region = Region.objects.filter(uuid=region_uuid).first()
            else:
                instance.region = None

        if "district" in validated_data:
            district_data = validated_data.pop("district", {})
            district_uuid = district_data.get("uuid", None) if district_data else None
            if district_uuid:
                instance.district = District.objects.filter(uuid=district_uuid).first()
            else:
                instance.district = None

        for attr, value in validated_data.items():
            setattr(instance, attr, value)

        instance.save()

        # Check all required fields to update completion flag
        required_fields = [
            instance.date_of_birth,
            instance.gender,
            instance.education,
            instance.marital_status,
            instance.region,
            instance.district,
            instance.residence,
        ]

        if all(required_fields):
            instance.is_profile_complete = True
        else:
            instance.is_profile_complete = False
        instance.save()

        return instance


class RegionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Region
        fields = ("uuid", "name")


class DistrictSerializer(serializers.ModelSerializer):
    region_uuid = serializers.UUIDField(source="region.uuid", read_only=True)

    class Meta:
        model = District
        fields = ("uuid", "name", "region_uuid")


class CustomUserSerializer(UserSerializer):
    user_profile = UserProfileSerializer(
        source="profile", required=False, allow_null=True
    )

    class Meta(UserSerializer.Meta):
        model = User
        fields = (
            "uuid",
            "first_name",
            "last_name",
            "username",
            "email",
            "phone",
            "is_active",
            "role",
            "user_profile",
        )
