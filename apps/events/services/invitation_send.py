from django.core.mail import send_mail
from django.conf import settings


def dispatch_invitation_message(invitation):
    """
    Constructs the target URL and handles dispatching
    the invite based on the specified delivery channel.
    """
    # Build your frontend link pointing to the registration page
    invite_url = f"{settings.DOMAIN}/invitations/accept/{invitation.uuid}/"

    message_body = (
        f"You have been invited to join the event '{invitation.event.title}' as a {invitation.role}.\n"
        f"Click the link below to accept your invitation:\n{invite_url}"
    )

    if invitation.method == "EMAIL":
        send_mail(
            subject=f"Invitation to join {invitation.event.title}",
            message=message_body,
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[invitation.email],
            fail_silently=False,
        )

    elif invitation.method == "SMS":
        # sms_client.messages.create(body=message_body, to=invitation.phone)
        pass

    elif invitation.method == "WHATSAPP":
        # Example using WhatsApp Business API wrapper
        pass

    elif invitation.method == "LINK":
        # No automated delivery required; organizer will copy-paste manually
        pass
