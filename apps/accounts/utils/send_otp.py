from django.conf import settings
from django.core.mail import EmailMultiAlternatives
from django.template.loader import render_to_string
from django.utils.html import strip_tags


def send_otp_email(user, otp):
    context = {
        "user": user,
        "otp": otp,
        "site_name": settings.SITE_NAME,
        "expires_at": otp.expires_at,
    }
    html_content = render_to_string("email/otp_email.html", context)
    text_content = render_to_string("email/otp_email.txt", context)

    message = EmailMultiAlternatives(
        subject="Event Hub OTP Verification",
        body=text_content or strip_tags(html_content),
        from_email=settings.DEFAULT_FROM_EMAIL,
        to=[user.email],
    )
    message.attach_alternative(html_content, "text/html")
    message.send(fail_silently=False)
