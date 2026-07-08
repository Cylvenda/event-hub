import uuid
from django.db import models
from apps.accounts.models.user import User
from apps.accounts.models.location import Region, District


# User Profile
class UserProfile(models.Model):

    class Gender(models.TextChoices):
        MALE = "Male"
        FEMALE = "Female"
        OTHER = "Other"
        PREFER_NOT_TO_SAY = "Prefer not to say"

    class MaritalStatus(models.TextChoices):
        SINGLE = "Single"
        MARRIED = "Married"
        DIVORCED = "Divorced"
        WIDOWED = "Widowed"
        SEPARATED = "Separated"

    uuid = models.UUIDField(default=uuid.uuid4, unique=True, editable=False)
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="profile")

    # Personal Info
    date_of_birth = models.DateField(null=True, blank=True)
    gender = models.CharField(
        max_length=20, choices=Gender.choices, null=True, blank=True
    )
    profile_image = models.ImageField(
        upload_to="profiles/pictures/",
        null=True,
        blank=True,
    )

    # Background Info
    country = models.CharField(max_length=100, default="Tanzania")
    tribe = models.CharField(max_length=100, null=True, blank=True)
    marital_status = models.CharField(
        max_length=20, choices=MaritalStatus.choices, null=True, blank=True
    )
    occupation = models.CharField(max_length=100, null=True, blank=True)

    # Location Info
    region = models.ForeignKey(Region, on_delete=models.SET_NULL, null=True, blank=True)
    district = models.ForeignKey(
        District, on_delete=models.SET_NULL, null=True, blank=True
    )
    address = models.CharField(max_length=255, null=True, blank=True)
    residence = models.CharField(max_length=255, null=True, blank=True)

    veo_name = models.CharField(max_length=100, null=True, blank=True)
    nida_number = models.CharField(max_length=100, null=True, blank=True)

    # System
    is_profile_complete = models.BooleanField(default=False)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.user.email
