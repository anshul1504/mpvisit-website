from django.contrib import admin

from .models import EmailOTP, User


@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ("email", "role", "is_active", "email_verified")
    list_filter = ("role", "is_active")
    search_fields = ("email",)
    ordering = ("-date_joined",)

    fieldsets = (
        ("Login Info", {"fields": ("email", "password")}),
        ("Role & Status", {"fields": ("role", "is_active", "email_verified")}),
        ("Permissions", {"fields": ("is_staff", "is_superuser")}),
    )


@admin.register(EmailOTP)
class EmailOTPAdmin(admin.ModelAdmin):
    list_display = ("user", "otp", "is_used", "attempts", "created_at")
    readonly_fields = ("otp", "created_at")
