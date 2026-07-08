from django.db.models import Q
from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAdminUser, IsAuthenticated
from ..models import EventCategory, Event
from ..serializers import EventCategorySerializer, EventSerializer
from ..permissions.top_event_leaders import IsEventOwnerOrSecretaryOrManager
from ..services.events import EventService


class EventCategoryViewset(ModelViewSet):
    queryset = EventCategory.objects.all()
    serializer_class = EventCategorySerializer
    permission_classes = [IsAuthenticated, IsAdminUser]
    lookup_field = "uuid"
    lookup_url_kwarg = "uuid"


class EventViewSet(ModelViewSet):
    queryset = Event.objects.all().order_by("-created_at")
    serializer_class = EventSerializer
    permission_classes = [IsAuthenticated]
    lookup_field = "uuid"
    lookup_url_kwarg = "uuid"

    def get_permissions(self):

        if self.action in [
            "update",
            "partial_update",
            "destroy",
        ]:
            return [
                IsAuthenticated(),
                IsEventOwnerOrSecretaryOrManager(),
            ]

        return [permission() for permission in self.permission_classes]

    def perform_create(self, serializer):
        EventService.create_event(
            organizer=self.request.user, **serializer.validated_data
        )

    def get_queryset(self):
        user = self.request.user
        role = user.role

        if role == "Admin":
            return Event.objects.all().order_by("-created_at")

        # Events the user organized OR is a member/invitee of (any role/status)
        return (
            Event.objects.filter(Q(organizer=user) | Q(memberships__user=user))
            .distinct()
            .order_by("-created_at")
        )
