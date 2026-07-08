from rest_framework import serializers

from apps.vendors.models import VendorBooking


class VendorBookingSerializer(serializers.ModelSerializer):
    uuid = serializers.UUIDField(read_only=True)
    vendor = serializers.UUIDField(source="vendor.uuid", read_only=True)
    event = serializers.UUIDField(source="event.uuid", read_only=True)

    class Meta:
        model = VendorBooking
        fields = ["uuid", "vendor", "event", "start_date", "end_date", "status"]
        read_only_fields = ["uuid", "vendor", "event"]
