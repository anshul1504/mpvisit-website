from django.contrib import admin
from django.utils.html import format_html

from .models import (Activity, Destination, ItineraryDownloadLog, TourEnquiry,
                     TourImage, TourItinerary, TourPackage)


# ===============================
# ITINERARY INLINE
# ===============================
class TourItineraryInline(admin.TabularInline):
    model = TourItinerary
    extra = 1


# ===============================
# TOUR PACKAGE ADMIN
# ===============================
@admin.register(TourPackage)
class TourPackageAdmin(admin.ModelAdmin):
    list_display = (
        "tour_id",
        "title",
        "price_type",
        "price",
        "is_active",
        "created_at",
    )
    list_filter = ("is_active", "price_type", "created_at")
    search_fields = ("tour_id", "title")
    prepopulated_fields = {"slug": ("title",)}
    filter_horizontal = ("destinations", "activities", "gallery_images")
    inlines = [TourItineraryInline]
    readonly_fields = ("tour_id", "created_at")

    def save_model(self, request, obj, form, change):
        if not obj.slug:
            obj.slug = slugify(obj.title)
        super().save_model(request, obj, form, change)

    def save_related(self, request, form, formsets, change):
        super().save_related(request, form, formsets, change)

        obj = form.instance
        if not obj.tour_id:
            obj.tour_id = obj.generate_tour_id()
            obj.save(update_fields=["tour_id"])

# ===============================
# TOUR ENQUIRY ADMIN (WHATSAPP)
# ===============================
@admin.register(TourEnquiry)
class TourEnquiryAdmin(admin.ModelAdmin):
    list_display = (
        "package",
        "name",
        "phone",
        "created_at",
        "whatsapp_link",
    )
    search_fields = ("package__tour_id", "name", "phone", "email")
    readonly_fields = ("created_at",)

    def whatsapp_link(self, obj):
        return format_html(
            '<a href="https://wa.me/{}?text='
            "Tour%20Enquiry%0A"
            "-----------------%0A"
            "Tour%20ID:%20{}%0A"
            "Tour:%20{}%0A"
            "Name:%20{}%0A"
            "Phone:%20{}%0A"
            "Message:%20{}"
            '" target="_blank" style="color:green;font-weight:bold;">WhatsApp</a>',
            obj.phone,
            obj.package.tour_id,
            obj.package.title,
            obj.name,
            obj.phone,
            obj.message,
        )

    whatsapp_link.short_description = "WhatsApp Enquiry"


# ===============================
# ITINERARY DOWNLOAD LOG ADMIN
# ===============================
@admin.register(ItineraryDownloadLog)
class ItineraryDownloadLogAdmin(admin.ModelAdmin):
    list_display = ("package", "user", "downloaded_at", "ip_address")
    readonly_fields = ("downloaded_at", "ip_address")
    search_fields = ("package__tour_id", "user__email")


# ===============================
# SIMPLE ADMINS
# ===============================
from django.contrib import admin

from .models import Destination, DestinationGallery


class DestinationGalleryInline(admin.TabularInline):
    model = DestinationGallery
    extra = 1


@admin.register(Destination)
class DestinationAdmin(admin.ModelAdmin):
    list_display = ("name", "is_active", "created_at")
    list_filter = ("is_active",)
    search_fields = ("name",)
    prepopulated_fields = {"slug": ("name",)}
    inlines = [DestinationGalleryInline]


@admin.register(Activity)
class ActivityAdmin(admin.ModelAdmin):
    prepopulated_fields = {"slug": ("name",)}
    search_fields = ("name",)


@admin.register(TourImage)
class TourImageAdmin(admin.ModelAdmin):
    pass
