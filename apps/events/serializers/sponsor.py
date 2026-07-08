from rest_framework import serializers
from apps.events.models import EventSponsor

class EventSponsorSerializer(serializers.ModelSerializer):

    class Meta:
        model = EventSponsor
        fields = ["uuid", "event", "company_name", "logo", "website"]
