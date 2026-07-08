from apps.accounts.models import User
from apps.notifications.services import create_notification
from .models import Event
from apps.notifications.models import Notification


def event_creation(user: User, event: Event):
    create_notification(
        user=user,
        title="EVENT CREATION",
        message="You have successfully created a new Event",
        notification_type=Notification.NotificationType.GENERAL,
    )