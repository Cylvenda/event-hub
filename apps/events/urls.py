from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    SendInvitationView,
    AcceptInvitationView,
    EventCategoryViewset,
    EventViewSet,
    MyInvitationsView,
    DeclineInvitationView,
)

router = DefaultRouter()

router.register(r"event-categories", EventCategoryViewset, basename="event-category")
router.register(r"events", EventViewSet, basename="event")

urlpatterns = [
    path("", include(router.urls)),
    path(
        "events/invitations/send/",
        SendInvitationView.as_view(),
        name="send-invitation",
    ),
    path(
        "events/invitations/<uuid:invitation_uuid>/accept/",
        AcceptInvitationView.as_view(),
        name="accept-invitation",
    ),
    path(
        "invitations/",
        MyInvitationsView.as_view(),
        name="my-invitations",
    ),
    path(
        "invitations/<uuid:uuid>/accept/",
        AcceptInvitationView.as_view(),
        name="accept-invitation",
    ),
    path(
        "invitations/<uuid:uuid>/decline/",
        DeclineInvitationView.as_view(),
        name="decline-invitation",
    ),
]
