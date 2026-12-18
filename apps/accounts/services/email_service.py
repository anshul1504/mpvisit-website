import os  # ✅ REQUIRED
from email.mime.image import MIMEImage  # ✅ REQUIRED

from django.conf import settings
from django.core.mail import EmailMultiAlternatives
from django.template.loader import render_to_string
from django.utils.timezone import now

# ✅ frontend app se model
from apps.frontend.models import WebsiteInfo


def get_website_context():
    website = WebsiteInfo.objects.first()

    return {
        "site_name": website.site_name if website else "MP Visit",
        "logo_url": website.logo.url if website and website.logo else "",
        "email": website.email if website else "",
        "phone": website.phone if website else "",
        "address": website.address if website else "",
        "year": now().year,
        "site_url": getattr(settings, "SITE_URL", ""),
    }


def send_otp_email(email, otp):
    website = WebsiteInfo.objects.first()

    context = {
        "site_name": website.site_name if website else "MP Visit",
        "email": website.email if website else "",
        "phone": website.phone if website else "",
        "otp": otp,
        "expiry_minutes": 10,
        "year": now().year,
        "has_logo": bool(website and website.logo),
    }

    subject = f"{context['site_name']} | Login OTP"

    html_content = render_to_string("emails/otp_email.html", context)

    msg = EmailMultiAlternatives(
        subject=subject,
        body=f"Your OTP is {otp}",
        from_email=settings.DEFAULT_FROM_EMAIL,
        to=[email],
    )
    msg.attach_alternative(html_content, "text/html")

    # 🔥 INLINE LOGO (CID METHOD) — LOCAL + WORKING
    if website and website.logo:
        logo_path = website.logo.path  # local file path
        if os.path.exists(logo_path):
            with open(logo_path, "rb") as f:
                logo = MIMEImage(f.read())
                logo.add_header("Content-ID", "<site_logo>")
                logo.add_header("Content-Disposition", "inline", filename="logo.png")
                msg.attach(logo)

    msg.send(fail_silently=False)


def send_welcome_email(email):
    website = WebsiteInfo.objects.first()

    context = {
        "site_name": website.site_name if website else "MP Visit",
        "email": website.email if website else "",
        "phone": website.phone if website else "",
        "address": website.address if website else "",
        "year": now().year,
        "user_email": email,
        "dashboard_url": "/dashboard/",
    }

    subject = f"Welcome to {context['site_name']} 🎉"

    html_content = render_to_string("emails/welcome_email.html", context)

    msg = EmailMultiAlternatives(
        subject=subject,
        body="Welcome to our platform",
        from_email=settings.DEFAULT_FROM_EMAIL,
        to=[email],
    )
    msg.attach_alternative(html_content, "text/html")

    # 🔥 INLINE LOGO (CID)
    if website and website.logo:
        logo_path = website.logo.path
        if os.path.exists(logo_path):
            with open(logo_path, "rb") as f:
                logo = MIMEImage(f.read())
                logo.add_header("Content-ID", "<site_logo>")
                logo.add_header("Content-Disposition", "inline", filename="logo.png")
                msg.attach(logo)

    msg.send(fail_silently=True)
