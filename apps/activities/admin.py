from django.contrib import admin

from .models import Activity, ActivityCategory, ActivityLocation


@admin.register(Activity)
class ActivityAdmin(admin.ModelAdmin):
    list_display = ("title", "is_active", "created_at")
    search_fields = ("title",)
    filter_horizontal = ("locations", "categories")
    prepopulated_fields = {"slug": ("title",)}
    readonly_fields = ("created_at",)

    fieldsets = (
        ("Basic Info", {"fields": ("title", "slug", "cover_image", "is_active")}),
        ("Relations", {"fields": ("locations", "categories")}),
        ("Content", {"fields": ("short_description", "description")}),
        ("Contact", {"fields": ("whatsapp_number",)}),
        ("Meta", {"fields": ("created_at",)}),
    )


@admin.register(ActivityLocation)
class ActivityLocationAdmin(admin.ModelAdmin):
    prepopulated_fields = {"slug": ("name",)}
    search_fields = ("name",)


@admin.register(ActivityCategory)
class ActivityCategoryAdmin(admin.ModelAdmin):
    prepopulated_fields = {"slug": ("name",)}
    search_fields = ("name",)


from .models import ActivityEnquiry


@admin.register(ActivityEnquiry)
class ActivityEnquiryAdmin(admin.ModelAdmin):
    list_display = ("activity", "user", "phone", "created_at")
    list_filter = ("activity", "created_at")
    search_fields = ("phone", "user__email", "activity__title")
    readonly_fields = ("created_at",)
