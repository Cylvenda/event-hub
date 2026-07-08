import uuid
import secrets
from django.conf import settings
from django.db import models
from django.utils import timezone
from django.core.exceptions import ValidationError
from .event import Event


def generate_invitation_token():
    return secrets.token_urlsafe(32)


class EventInvitation(models.Model):

    class Role(models.TextChoices):
        OWNER = "OWNER", "Owner"
        CO_ORGANIZER = "CO_ORGANIZER", "Co Organizer"
        MANAGER = "MANAGER", "Manager"
        STAFF = "STAFF", "Staff"
        VENDOR_MANAGER = "VENDOR_MANAGER", "Vendor Manager"
        SECURITY = "SECURITY", "Security"
        TICKET_SCANNER = "TICKET_SCANNER", "Ticket Scanner"
        GUEST = "GUEST", "Guest"
        SPEAKER = "SPEAKER", "Speaker"
        VOLUNTEER = "VOLUNTEER", "Volunteer"

    class Status(models.TextChoices):
        PENDING = "pending", "Pending"
        ACCEPTED = "accepted", "Accepted"
        DECLINED = "declined", "Declined"
        EXPIRED = "expired", "Expired"
        REVOKED = "revoked", "Revoked"

    class Method(models.TextChoices):
        EMAIL = "EMAIL", "Email"
        SMS = "SMS", "SMS"
        WHATSAPP = "WHATSAPP", "WhatsApp"
        LINK = "LINK", "Direct Link"

    uuid = models.UUIDField(default=uuid.uuid4, unique=True, editable=False)

    event = models.ForeignKey(
        Event,
        on_delete=models.CASCADE,
        related_name="invitations",
    )

    invited_user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="received_event_invitations",
    )

    email = models.EmailField(blank=True, null=True)
    phone = models.CharField(max_length=20, blank=True, null=True)

    role = models.CharField(
        max_length=30,
        choices=Role.choices,
    )

    method = models.CharField(
        max_length=20,
        choices=Method.choices,
    )

    invited_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="sent_invitations",
    )

    token = models.CharField(
        max_length=255,
        unique=True,
        default=generate_invitation_token,
    )

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PENDING,
    )

    responded_at = models.DateTimeField(
        null=True,
        blank=True,
    )

    expires_at = models.DateTimeField()

    created_at = models.DateTimeField(
        auto_now_add=True,
    )

    @property
    def is_expired(self):
        return timezone.now() > self.expires_at
