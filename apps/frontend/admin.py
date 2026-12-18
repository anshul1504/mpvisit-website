from django.contrib import admin

from .models import NewsletterSubscriber, WebsiteInfo


@admin.register(WebsiteInfo)
class WebsiteInfoAdmin(admin.ModelAdmin):
    fieldsets = (
        (
            "Basic Info",
            {
                "fields": (
                    "site_name",
                    "site_title",
                    "site_description",
                    "site_keywords",
                )
            },
        ),
        ("Branding", {"fields": ("logo", "logo2", "favicon", "barcode")}),
        ("Contact", {"fields": ("email", "phone", "phone2", "address")}),
        (
            "Social Media",
            {
                "fields": (
                    "facebook_url",
                    "instagram_url",
                    "twitter_url",
                    "youtube_url",
                    "linkedin_url",
                )
            },
        ),
        (
            "Top Bar",
            {
                "fields": (
                    "announcement_text",
                    "announcement_link",
                    "announcement_link_text",
                )
            },
        ),
        ("Newsletter", {"fields": ("newsletter_title", "newsletter_description")}),
        ("Footer", {"fields": ("footer_text",)}),
        ("SEO", {"fields": ("meta_title", "meta_description", "meta_keywords")}),
    )


@admin.register(NewsletterSubscriber)
class NewsletterSubscriberAdmin(admin.ModelAdmin):
    list_display = ("email", "created_at")
    search_fields = ("email",)
    ordering = ("-created_at",)


from .models import ContactEnquiry


@admin.register(ContactEnquiry)
class ContactEnquiryAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "phone", "created_at")
    search_fields = ("name", "email")


from django.contrib import admin

from .models import Gallery


@admin.register(Gallery)
class GalleryAdmin(admin.ModelAdmin):
    list_display = ("title", "location", "is_active", "created_at")
    list_filter = ("location", "is_active")
    search_fields = ("title",)


from django.contrib import admin

from .models import HomeAbout, HomeCounter, HomeFacility


@admin.register(HomeAbout)
class HomeAboutAdmin(admin.ModelAdmin):
    list_display = ("heading", "years_experience")


@admin.register(HomeFacility)
class HomeFacilityAdmin(admin.ModelAdmin):
    list_display = ("title", "order", "is_active")
    list_editable = ("order", "is_active")


@admin.register(HomeCounter)
class HomeCounterAdmin(admin.ModelAdmin):
    list_display = ("title", "value", "suffix", "order", "is_active")
    list_editable = ("order", "is_active")


from django.contrib import admin

from .models import Feature, FeatureSection


@admin.register(FeatureSection)
class FeatureSectionAdmin(admin.ModelAdmin):
    list_display = ("heading", "tag", "is_active")


@admin.register(Feature)
class FeatureAdmin(admin.ModelAdmin):
    list_display = ("title", "order", "is_secondary", "is_active")
    list_editable = ("order", "is_secondary", "is_active")
    ordering = ("order",)


from django.contrib import admin

from .models import (HomeActivityPoint, HomeActivitySection,
                     HomeActivitySlider, HomeActivityTab)


# ✅ BULLET POINT INLINE (THIS WAS CORRECT)
class HomeActivityPointInline(admin.TabularInline):
    model = HomeActivityPoint
    extra = 1


# ✅ TAB ADMIN (YAHI PE POINTS DIKHENGE)
@admin.register(HomeActivityTab)
class HomeActivityTabAdmin(admin.ModelAdmin):
    list_display = ("title", "section", "order", "is_active")
    list_filter = ("section", "is_active")
    inlines = [HomeActivityPointInline]


# ✅ TAB INLINE (SECTION KE ANDAR TAB DIKHANE KE LIYE)
class HomeActivityTabInline(admin.StackedInline):
    model = HomeActivityTab
    extra = 1
    show_change_link = True  # 🔥 VERY IMPORTANT


class HomeActivitySliderInline(admin.TabularInline):
    model = HomeActivitySlider
    extra = 1


@admin.register(HomeActivitySection)
class HomeActivitySectionAdmin(admin.ModelAdmin):
    list_display = ("heading", "is_active")
    inlines = [
        HomeActivitySliderInline,
        HomeActivityTabInline,
    ]


from django.contrib import admin

from .models import TeamMember, TeamSection


class TeamMemberInline(admin.TabularInline):
    model = TeamMember
    extra = 1


@admin.register(TeamSection)
class TeamSectionAdmin(admin.ModelAdmin):
    list_display = ("heading", "is_active")
    inlines = [TeamMemberInline]


@admin.register(TeamMember)
class TeamMemberAdmin(admin.ModelAdmin):
    list_display = ("name", "designation", "order", "is_active")
    list_filter = ("is_active",)


from .models import TermsAndConditions


@admin.register(TermsAndConditions)
class TermsAndConditionsAdmin(admin.ModelAdmin):
    list_display = ("title", "is_active")


from django.contrib import admin

from .models import (HomeBannerSection, HomeBannerSlide, HomeDeal,
                     HomeDealSection, HomeFacilityPoint, HomeFacilitySection,
                     HomeFacilitySlide)


class HomeBannerSlideInline(admin.TabularInline):
    model = HomeBannerSlide
    extra = 1


@admin.register(HomeBannerSection)
class HomeBannerSectionAdmin(admin.ModelAdmin):
    inlines = [HomeBannerSlideInline]


class HomeFacilityPointInline(admin.TabularInline):
    model = HomeFacilityPoint
    extra = 1


class HomeFacilitySlideInline(admin.StackedInline):
    model = HomeFacilitySlide
    extra = 1
    show_change_link = True


@admin.register(HomeFacilitySection)
class HomeFacilitySectionAdmin(admin.ModelAdmin):
    inlines = [HomeFacilitySlideInline]


@admin.register(HomeFacilitySlide)
class HomeFacilitySlideAdmin(admin.ModelAdmin):
    inlines = [HomeFacilityPointInline]


@admin.register(HomeDealSection)
class HomeDealSectionAdmin(admin.ModelAdmin):
    list_display = ("heading", "is_active")


@admin.register(HomeDeal)
class HomeDealAdmin(admin.ModelAdmin):
    list_display = ("title", "style", "order", "is_active")
    list_filter = ("style", "is_active")


from django.contrib import admin

from .models import Review


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ("name", "rating", "is_active", "created_at")
    list_filter = ("is_active", "rating")
    search_fields = ("name", "message")
    list_editable = ("is_active",)


# apps/frontend/admin.py

from django.contrib import admin

from .models import WhiteLabelItinerary


@admin.register(WhiteLabelItinerary)
class WhiteLabelItineraryAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "destination",
        "file_type",
        "is_active",
        "created_at",
    )

    list_filter = (
        "file_type",
        "is_active",
        "destination",
    )

    search_fields = ("title",)
