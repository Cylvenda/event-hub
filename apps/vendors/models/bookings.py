import uuid

from django.conf import settings
from django.db import models
from .profile import VendorProfile, VendorService
from apps.events.models import Event


class VendorBooking(models.Model):
    uuid = models.UUIDField(default=uuid.uuid4, unique=True, editable=False)

    class Status(models.TextChoices):
        PENDING = "PENDING"
        CONFIRMED = "CONFIRMED"
        CANCELLED = "CANCELLED"
        REJECTED = "REJECTED"

    vendor = models.ForeignKey(
        VendorProfile, on_delete=models.CASCADE, related_name="bookings"
    )
    event = models.ForeignKey(Event, on_delete=models.CASCADE)
    service = models.ForeignKey(VendorService, on_delete=models.CASCADE)
    start_date = models.DateField()
    end_date = models.DateField()
    status = models.CharField(
        max_length=20, choices=Status.choices, default=Status.PENDING
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["vendor", "event", "service"],
                name="unique_vendor_service_per_event",
            )
        ]
