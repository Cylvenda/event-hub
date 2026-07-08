from rest_framework import serializers
from apps.events.models import Event, EventCategory, EventSetting, EventMembership


class EventCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = EventCategory
        fields = ["uuid", "name", "description"]


class EventSerializer(serializers.ModelSerializer):
    event_category = serializers.UUIDField(source="event_category.uuid", read_only=True)
    organizer = serializers.UUIDField(source="organizer.uuid", read_only=True)

    class Meta:
        model = Event
        fields = [
            "uuid",
            "event_category",
            "title",
            "slug",
            "organizer",
            "description",
            "short_description",
            "banner",
            "visibility",
            "status",
            "start_datetime",
            "end_datetime",
            "max_capacity",
            "created_at",
            "updated_at",
        ]
        read_only_fields = [
            "uuid",
            "slug",
            "organizer",
            "created_at",
        ]

class EventMembershipSerializer(serializers.ModelSerializer):
    user_id = serializers.UUIDField(source="user.uuid", read_only=True)
    membership_id = serializers.UUIDField(source="uuid", read_only=True)
    email = serializers.EmailField(source="user.email", read_only=True)
    first_name = serializers.CharField(source="user.first_name", read_only=True)
    last_name = serializers.CharField(source="user.last_name", read_only=True)

    class Meta:
        model = EventMembership
        fields = [
            "uuid",
            "user_id",
            "membership_id",
            "email",
            "first_name",
            "last_name",
            "role",
            "is_active",
            "status",
            "joined_at",
        ]


class EventSettingSerializer(serializers.ModelSerializer):
    class Meta:
        model = EventSetting
        fields = [
            "uuid",
            "event",
            "allow_registration",
            "require_approval",
            "allow_check_in",
            "allow_reviews",
        ]
