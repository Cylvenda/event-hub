from apps.events.models import EventMembership
from .base import EventRolePermission


class IsEventOwnerOrSecretaryOrManager(EventRolePermission):

    allowed_roles = [
        EventMembership.Role.OWNER,
        EventMembership.Role.CO_ORGANIZER,
        EventMembership.Role.MANAGER,
    ]
