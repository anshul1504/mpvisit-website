import json

from django.contrib.auth import get_user_model, login, logout
from django.http import JsonResponse
from django.middleware.csrf import get_token
from django.shortcuts import redirect
from django.views.decorators.http import require_POST

from apps.accounts.services.email_service import (send_otp_email,
                                                  send_welcome_email)
from apps.accounts.services.otp_service import (create_email_otp,
                                                verify_email_otp)

User = get_user_model()


# =========================
# SEND OTP
# =========================
@require_POST
def send_otp_view(request):
    try:
        data = json.loads(request.body.decode("utf-8"))
    except json.JSONDecodeError:
        return JsonResponse({"error": "Invalid request"}, status=400)

    email = data.get("email")
    if not email:
        return JsonResponse({"error": "Invalid request"}, status=400)

    # 🔐 Prevent user enumeration
    user, _ = User.objects.get_or_create(email=email, defaults={"role": "customer"})

    otp, error = create_email_otp(user)
    if error:
        return JsonResponse({"error": error}, status=429)

    try:
        send_otp_email(user.email, otp)
    except Exception as e:
        print("EMAIL ERROR:", e)
        return JsonResponse(
            {"error": "Unable to send OTP. Try again later."}, status=500
        )

    return JsonResponse(
        {
            "success": True,
            "message": "OTP sent",
            "resend_after": 60,
            "csrf_token": get_token(request),
        }
    )


# =========================
# VERIFY OTP
# =========================
@require_POST
def verify_otp_view(request):
    try:
        data = json.loads(request.body.decode("utf-8"))
    except json.JSONDecodeError:
        return JsonResponse({"error": "Invalid request"}, status=400)

    email = data.get("email")
    otp = data.get("otp")

    if not email or not otp:
        return JsonResponse({"error": "Invalid email or OTP"}, status=400)

    user = User.objects.filter(email=email).first()
    if not user:
        return JsonResponse({"error": "Invalid email or OTP"}, status=400)

    ok, msg = verify_email_otp(user, otp)
    if not ok:
        return JsonResponse({"error": msg}, status=400)

    # ✅ FIRST TIME LOGIN CHECK
    is_first_login = not user.email_verified

    # ✅ MARK VERIFIED
    if is_first_login:
        user.email_verified = True
        user.save(update_fields=["email_verified"])

        # 🔥 SEND WELCOME EMAIL (ONLY ONCE)
        try:
            from apps.accounts.services.email_service import send_welcome_email

            send_welcome_email(user.email)
        except Exception as e:
            print("WELCOME EMAIL ERROR:", e)

    login(request, user)

    # 🔥 Redirect back to same page (or home)
    redirect_url = request.META.get("HTTP_REFERER", "/")

    return JsonResponse({"success": True, "redirect": redirect_url})


# =========================
# POST LOGIN REDIRECT
# =========================


# =========================
# LOGOUT
# =========================
def logout_view(request):
    logout(request)
    return redirect("/")
