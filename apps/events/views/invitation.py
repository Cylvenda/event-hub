from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.generics import ListAPIView
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import get_object_or_404
from ..models import EventInvitation
from datetime import timedelta
from django.utils import timezone
from rest_framework import generics, status
from ..serializers import EventInvitationSerializer
from ..services.invitation_send import dispatch_invitation_message
from ..services.events import EventMembership


class SendInvitationView(generics.CreateAPIView):
    serializer_class = EventInvitationSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        # Default expiration to 3 days from now if not explicitly passed
        expires_at = self.request.data.get("expires_at") or (
            timezone.now() + timedelta(days=3)
        )

        # Save the invitation with system-calculated context
        invitation = serializer.save(
            invited_by=self.request.user, expires_at=expires_at
        )

        dispatch_invitation_message(invitation)


class MyInvitationsView(ListAPIView):
    serializer_class = EventInvitationSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return EventInvitation.objects.filter(
            invited_user=self.request.user,
        ).select_related(
            "event",
            "invited_by",
        )


class AcceptInvitationView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, uuid):

        invitation = get_object_or_404(
            EventInvitation,
            uuid=uuid,
        )

        if invitation.is_expired:
            return Response(
                {"detail": "Invitation expired."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        if invitation.status != EventInvitation.Status.PENDING:
            return Response(
                {"detail": "Invitation already processed."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        EventMembership.objects.get_or_create(
            event=invitation.event,
            user=request.user,
            defaults={
                "role": invitation.role,
            },
        )

        invitation.status = EventInvitation.Status.ACCEPTED
        invitation.responded_at = timezone.now()
        invitation.save()

        return Response({"detail": "Invitation accepted."})


class DeclineInvitationView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, uuid):

        invitation = get_object_or_404(
            EventInvitation,
            uuid=uuid,
        )

        if invitation.status != EventInvitation.Status.PENDING:
            return Response(
                {"detail": "Invitation already processed."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        invitation.status = EventInvitation.Status.DECLINED
        invitation.responded_at = timezone.now()
        invitation.save()

        return Response({"detail": "Invitation declined."})
