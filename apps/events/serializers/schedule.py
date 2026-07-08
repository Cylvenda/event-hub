from rest_framework import serializers
from apps.events.models import EventSchedule

class EventScheduleSerializer(serializers.ModelSerializer):

    class Meta:
        model = EventSchedule
        fields = ["uuid", "event", "title", "description", "starts_at", "ends_at"]
