from django.contrib import admin

from .models import Vehicle, VehicleCategory, VehicleImage


# ==============================
# VEHICLE IMAGE INLINE
# ==============================
class VehicleImageInline(admin.TabularInline):
    model = VehicleImage
    extra = 1


# ==============================
# VEHICLE CATEGORY ADMIN
# ==============================
@admin.register(VehicleCategory)
class VehicleCategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "code")
    search_fields = ("name", "code")
    prepopulated_fields = {"slug": ("name",)}


# ==============================
# VEHICLE ADMIN
# ==============================
@admin.register(Vehicle)
class VehicleAdmin(admin.ModelAdmin):

    inlines = [VehicleImageInline]

    list_display = (
        "name",
        "vehicle_id",
        "category",
        "seating_capacity",
        "ac_type",
        "show_price",
        "is_active",
        "created_at",
    )

    list_filter = (
        "category",
        "ac_type",
        "show_price",
        "pet_friendly",
        "driver_included",
        "is_active",
    )

    search_fields = (
        "name",
        "vehicle_id",
    )

    readonly_fields = (
        "vehicle_id",
        "created_at",
    )

    prepopulated_fields = {"slug": ("name",)}

    fieldsets = (
        (
            "Basic Vehicle Info",
            {
                "fields": (
                    "category",
                    "name",
                    "slug",
                    "vehicle_id",
                    "cover_image",
                    "is_active",
                )
            },
        ),
        (
            "Capacity & Type",
            {
                "fields": (
                    "seating_capacity",
                    "luggage_capacity",
                    "ac_type",
                )
            },
        ),
        (
            "Pricing Rules",
            {
                "fields": (
                    "show_price",
                    "price_per_km",
                    "price_per_day",
                    "minimum_km_per_day",
                    "extra_km_charge",
                    "extra_hour_charge",
                    "night_charge_applicable",
                )
            },
        ),
        (
            "Operational Rules",
            {
                "fields": (
                    "fuel_policy",
                    "driver_included",
                    "toll_included",
                    "parking_included",
                )
            },
        ),
        (
            "Allowed / Suitability",
            {
                "fields": (
                    "pet_friendly",
                    "smoking_allowed",
                    "suitable_for",
                )
            },
        ),
        (
            "Content (Frontend Visible)",
            {
                "fields": (
                    "short_description",
                    "description",
                    "inclusions",
                    "exclusions",
                    "terms_conditions",
                    "cancellation_policy",
                )
            },
        ),
        ("Contact", {"fields": ("whatsapp_number",)}),
        ("Meta", {"fields": ("created_at",)}),
    )


from .models import TransportEnquiry


@admin.register(TransportEnquiry)
class TransportEnquiryAdmin(admin.ModelAdmin):
    list_display = (
        "vehicle",
        "user",
        "phone",
        "travel_date",
        "created_at",
    )

    list_filter = (
        "vehicle",
        "created_at",
    )

    search_fields = (
        "phone",
        "user__email",
        "vehicle__name",
    )

    readonly_fields = ("created_at",)
