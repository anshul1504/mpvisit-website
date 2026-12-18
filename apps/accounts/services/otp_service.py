from datetime import timedelta

from django.contrib.auth.hashers import check_password, make_password
from django.utils import timezone
from django.utils.crypto import get_random_string

from apps.accounts.models import EmailOTP

# ===== CONFIG =====
OTP_EXPIRY_MINUTES = 10
MAX_OTPS = 3
RESEND_COOLDOWN_SECONDS = 60
MAX_ATTEMPTS = 5
BLOCK_MINUTES = 30


def can_send_otp(user):
    recent_otps = EmailOTP.objects.filter(
        user=user,
        created_at__gte=timezone.now() - timedelta(minutes=OTP_EXPIRY_MINUTES),
    )

    if recent_otps.count() >= MAX_OTPS:
        return False, "Too many OTP requests. Try later."

    last_otp = recent_otps.order_by("-created_at").first()
    if (
        last_otp
        and (timezone.now() - last_otp.created_at).seconds < RESEND_COOLDOWN_SECONDS
    ):
        return False, "Please wait before requesting another OTP."

    return True, None


def create_email_otp(user):
    allowed, msg = can_send_otp(user)
    if not allowed:
        return None, msg

    # 🔒 Invalidate all previous unused OTPs
    EmailOTP.objects.filter(user=user, is_used=False).update(is_used=True)

    # 🔐 Secure random OTP
    raw_otp = get_random_string(6, allowed_chars="0123456789")

    EmailOTP.objects.create(
        user=user,
        otp=make_password(raw_otp),  # 🔒 HASHED OTP
        expires_at=timezone.now() + timedelta(minutes=OTP_EXPIRY_MINUTES),
    )

    return raw_otp, None


def verify_email_otp(user, otp):
    record = (
        EmailOTP.objects.filter(user=user, is_used=False)
        .order_by("-created_at")
        .first()
    )

    if not record:
        return False, "Invalid email or OTP"

    if record.blocked_until and timezone.now() < record.blocked_until:
        return False, "Account temporarily blocked. Try later."

    if timezone.now() > record.expires_at:
        return False, "OTP expired"

    if record.attempts >= MAX_ATTEMPTS:
        record.blocked_until = timezone.now() + timedelta(minutes=BLOCK_MINUTES)
        record.save(update_fields=["blocked_until"])
        return False, "Too many attempts. Blocked for 30 minutes."

    # 🔐 Constant-time password check
    if not check_password(otp, record.otp):
        record.attempts += 1
        record.save(update_fields=["attempts"])
        return False, "Invalid email or OTP"

    record.is_used = True
    record.save(update_fields=["is_used"])

    return True, "OTP verified"
