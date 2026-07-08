from ..models import Event, EventMembership


class EventService:

    @staticmethod
    def create_event(*, organizer, **validated_data):
        event = Event.objects.create(organizer=organizer, **validated_data)

        EventMembership.objects.create(
            event=event,
            user=organizer,
            role=EventMembership.Role.OWNER,
            is_active=True,
            status="Active",
        )

        return event
