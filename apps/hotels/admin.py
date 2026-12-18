from django.contrib import admin

from .models import (City, Hotel, HotelAmenity, HotelFacility, HotelImage,
                     HotelInquiry, HotelSuite)


# ===============================
# HOTEL IMAGE INLINE
# ===============================
class HotelImageInline(admin.TabularInline):
    model = HotelImage
    extra = 1


# ===============================
# HOTEL SUITE INLINE
# ===============================
class HotelSuiteInline(admin.TabularInline):
    model = HotelSuite
    extra = 1
    fields = (
        "title",
        "price",
        "max_guests",
        "is_active",
    )


# ===============================
# HOTEL ADMIN
# ===============================
@admin.register(Hotel)
class HotelAdmin(admin.ModelAdmin):

    # 🔹 Django permission-style selector
    filter_horizontal = (
        "amenities",
        "facilities",
    )

    # ---------- LIST ----------
    list_display = (
        "hotel_id",
        "name",
        "city",
        "star_rating",
        "price_type",
        "is_active",
        "created_at",
    )

    list_filter = (
        "city",
        "star_rating",
        "price_type",
        "pets_policy",
        "is_active",
    )

    search_fields = (
        "hotel_id",
        "name",
        "address",
        "city__name",
    )

    ordering = ("-created_at",)
    list_per_page = 20

    # ---------- SLUG ----------
    prepopulated_fields = {"slug": ("name",)}

    # ---------- READONLY ----------
    readonly_fields = (
        "hotel_id",
        "created_at",
    )

    # ---------- FIELDSETS ----------
    fieldsets = (
        (
            "Basic Information",
            {
                "fields": (
                    "name",
                    "slug",
                    "city",
                    "address",
                    "cover_image",
                    "star_rating",
                )
            },
        ),
        ("Hotel Description", {"fields": ("overview",)}),  # ✅ CKEditor text
        ("Amenities / Highlights", {"fields": ("amenities",)}),  # ✅ permission-style
        ("Facilities", {"fields": ("facilities",)}),  # ✅ multi select box
        (
            "Pricing & Contact",
            {
                "fields": (
                    "price_type",
                    "starting_price",
                    "whatsapp_number",
                )
            },
        ),
        (
            "Policies",
            {
                "fields": (
                    "pets_policy",
                    "children_policy",
                    "cancellation_policy",
                    "terms_conditions",
                )
            },
        ),
        (
            "Status",
            {
                "fields": (
                    "is_active",
                    "hotel_id",
                    "created_at",
                )
            },
        ),
    )

    # ---------- INLINES ----------
    inlines = [
        HotelImageInline,
        HotelSuiteInline,
    ]


# ===============================
# CITY ADMIN
# ===============================
@admin.register(City)
class CityAdmin(admin.ModelAdmin):
    list_display = ("name", "slug")
    search_fields = ("name",)
    prepopulated_fields = {"slug": ("name",)}


# ===============================
# HOTEL SUITE ADMIN
# ===============================
@admin.register(HotelSuite)
class HotelSuiteAdmin(admin.ModelAdmin):

    list_display = (
        "hotel",
        "title",
        "price",
        "max_guests",
        "is_active",
    )

    list_filter = (
        "hotel",
        "is_active",
    )

    search_fields = (
        "title",
        "hotel__name",
    )


# ===============================
# HOTEL IMAGE ADMIN
# ===============================
@admin.register(HotelImage)
class HotelImageAdmin(admin.ModelAdmin):
    list_display = ("hotel", "image")


# ===============================
# HOTEL AMENITY ADMIN
# ===============================
@admin.register(HotelAmenity)
class HotelAmenityAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "is_active",
    )

    list_filter = ("is_active",)
    search_fields = ("name",)
    ordering = ("name",)


# ===============================
# HOTEL FACILITY ADMIN
# ===============================
@admin.register(HotelFacility)
class HotelFacilityAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "icon_class",
    )

    search_fields = ("name",)


# ===============================
# HOTEL INQUIRY ADMIN
# ===============================
@admin.register(HotelInquiry)
class HotelInquiryAdmin(admin.ModelAdmin):

    list_display = (
        "hotel",
        "user",
        "phone",
        "check_in",
        "check_out",
        "guests",
        "is_contacted",
        "created_at",
    )

    list_filter = (
        "hotel",
        "is_contacted",
        "created_at",
    )

    search_fields = (
        "hotel__name",
        "user__username",
        "user__email",
        "phone",
    )

    readonly_fields = (
        "hotel",
        "user",
        "phone",
        "check_in",
        "check_out",
        "guests",
        "message",
        "created_at",
    )

    actions = ["mark_as_contacted"]

    def mark_as_contacted(self, request, queryset):
        queryset.update(is_contacted=True)

    mark_as_contacted.short_description = "Mark selected inquiries as contacted"
