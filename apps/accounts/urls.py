from django.urls import path

from .views import logout_view, send_otp_view, verify_otp_view

app_name = "accounts"

urlpatterns = [
    path("send-otp/", send_otp_view, name="send_otp"),
    path("verify-otp/", verify_otp_view, name="verify_otp"),
    path("logout/", logout_view, name="logout"),
]
