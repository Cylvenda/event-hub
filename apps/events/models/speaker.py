import uuid
from django.db import models
from .event import Event


class EventSpeaker(models.Model):
    uuid = models.UUIDField(default=uuid.uuid4, unique=True)
    event = models.ForeignKey(Event, on_delete=models.CASCADE, related_name="speakers")
    full_name = models.CharField(max_length=255)
    title = models.CharField(max_length=255)
    bio = models.TextField()
    photo = models.ImageField(upload_to="events/speakers/photos/")
