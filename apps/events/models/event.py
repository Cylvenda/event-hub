import uuid
from django.utils.text import slugify
from django.conf import settings
from django.db import models
from django.core.exceptions import ValidationError


class EventCategory(models.Model):
    uuid = models.UUIDField(default=uuid.uuid4, unique=True)
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)


class Event(models.Model):

    class Status(models.TextChoices):
        DRAFT = "DRAFT", "Draft"
        PUBLISHED = "PUBLISHED", "Published"
        ONGOING = "ONGOING", "Ongoing"
        COMPLETED = "COMPLETED", "Completed"
        CANCELLED = "CANCELLED", "Cancelled"

    class Visibility(models.TextChoices):
        PUBLIC = "PUBLIC", "Public"
        PRIVATE = "PRIVATE", "Private"
        INVITE_ONLY = "INVITE_ONLY", "Invite Only"

    uuid = models.UUIDField(default=uuid.uuid4, unique=True)
    event_category = models.ForeignKey(
        EventCategory,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="events",
    )
    organizer = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="events"
    )
    title = models.CharField(max_length=255)
    slug = models.SlugField(unique=True, null=True, blank=True)
    description = models.TextField(null=True, blank=True)
    short_description = models.CharField(max_length=500, null=True, blank=True)
    banner = models.ImageField(upload_to="events/banners/", null=True, blank=True)
    visibility = models.CharField(
        max_length=20, choices=Visibility.choices, default=Visibility.PUBLIC
    )
    status = models.CharField(
        max_length=20, choices=Status.choices, default=Status.DRAFT
    )
    start_datetime = models.DateTimeField()
    end_datetime = models.DateTimeField()
    max_capacity = models.PositiveIntegerField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def clean(self):
        super().clean()
        if self.start_datetime and self.end_datetime:
            if self.start_datetime >= self.end_datetime:
                raise ValidationError({"end_datetime": "The end date and time must be after the start date and time."})

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)


class EventMembership(models.Model):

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
        PENDING = "PENDING", "Pending"
        ACTIVE = "ACTIVE", "Active"
        SUSPENDED = "SUSPENDED", "Suspended"
        REMOVED = "REMOVED", "Removed"
        INVITED = "INVITED", "Invited"

    uuid = models.UUIDField(default=uuid.uuid4, unique=True, editable=False)
    event = models.ForeignKey(
        "Event", on_delete=models.CASCADE, related_name="memberships"
    )
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="event_memberships",
    )
    role = models.CharField(max_length=30, choices=Role.choices, default=Role.GUEST)
    status = models.CharField(
        max_length=20, choices=Status.choices, default=Status.PENDING
    )
    invited_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="sent_event_invites",
    )
    joined_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["event", "user"], name="unique_user_event_membership"
            )
        ]
        indexes = [
            models.Index(fields=["event", "role"]),
            models.Index(fields=["user", "event"]),
            models.Index(fields=["status"]),
        ]

    def __str__(self):
        return f"{self.user.email} -> {self.event} ({self.role})"


class EventSetting(models.Model):
    uuid = models.UUIDField(default=uuid.uuid4, unique=True)
    event = models.OneToOneField(
        Event, on_delete=models.CASCADE, related_name="settings"
    )
    allow_registration = models.BooleanField(default=True)
    require_approval = models.BooleanField(default=False)
    allow_check_in = models.BooleanField(default=True)
    allow_reviews = models.BooleanField(default=True)
