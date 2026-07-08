import uuid
from django.db import models 
from .event import Event


class EventSponsor(models.Model):
    uuid = models.UUIDField(default=uuid.uuid4, unique=True)
    event = models.ForeignKey(Event, on_delete=models.CASCADE, related_name="sponsors")
    company_name = models.CharField(max_length=255)
    logo = models.ImageField(upload_to="events/sponsors/logos/")
    website = models.URLField(blank=True)
