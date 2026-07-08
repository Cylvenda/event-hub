from rest_framework import serializers
from apps.events.models import EventSpeaker


class EventSpeakerSerializer(serializers.ModelSerializer):
    class Meta:
        model = EventSpeaker
        fields = ["uuid", "event", "full_name", "title", "bio", "photo"]
