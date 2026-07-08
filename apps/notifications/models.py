import uuid
from django.db import models
from django.conf import settings


class Notification(models.Model):

    class NotificationType(models.TextChoices):
        INVITATION = "invitation", "Invitation"
        REGISTRATION = "registration", "Registration"
        EVENT = "event", "Event"
        PAYMENT = "payment", "Payment"
        ATTENDANCE = "attendance", "Attendance"
        TICKET = "ticket", "Ticket"
        CERTIFICATE = "certificate", "Certificate"
        SYSTEM = "system", "System"
        GENERAL = "general", "General"

    uuid = models.UUIDField(default=uuid.uuid4, unique=True, editable=False)

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="notifications"
    )

    title = models.CharField(max_length=255)
    message = models.TextField()

    notification_type = models.CharField(
        max_length=50,
        choices=NotificationType.choices,
        default=NotificationType.SYSTEM,
    )

    is_read = models.BooleanField(default=False)
    read_at = models.DateTimeField(null=True, blank=True)

    group_uuid = models.UUIDField(null=True, blank=True)
    invitation_uuid = models.UUIDField(null=True, blank=True)
    membership_uuid = models.UUIDField(null=True, blank=True)
    meeting_uuid = models.UUIDField(null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.user.email} - {self.title}"
