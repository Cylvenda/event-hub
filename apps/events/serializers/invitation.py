from rest_framework import serializers
from ..models import EventInvitation


class EventInvitationSerializer(serializers.ModelSerializer):

    # event_id = serializers.UUIDField(source="event.uuid")

    class Meta:
        model = EventInvitation
        fields = [
            "uuid",
            "event",
            "phone",
            "email",
            "role",
            "method",
            "invited_user",
            "invited_by",
            "token",
            "status",
            "responded_at",
            "expires_at",
            "created_at",
        ]
        read_only_fields = (
            "uuid",
            "token",
            "status",
            "invited_by",
            "responded_at",
        )

        def validate(self, attrs):
            """
            Enforce the conditional relationship between communication method
            and contact details before saving to the database.
            """
            method = attrs.get("method")
            email = attrs.get("email")
            phone = attrs.get("phone")

            if method == "EMAIL" and not email:
                raise serializers.ValidationError(
                    {
                        "email": "An email address is required when the method is set to EMAIL."
                    }
                )

            if method in ["SMS", "WHATSAPP"] and not phone:
                raise serializers.ValidationError(
                    {
                        "phone": "A phone number is required when the method is set to SMS or WHATSAPP."
                    }
                )

            return attrs
