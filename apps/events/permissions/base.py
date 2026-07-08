from rest_framework.permissions import BasePermission


class EventRolePermission(BasePermission):

    allowed_roles = []

    def has_object_permission(self, request, view, obj):

        return obj.memberships.filter(
            user=request.user,
            role__in=self.allowed_roles,
            is_active=True,
        ).exists()
