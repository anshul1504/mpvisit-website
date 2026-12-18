from .models import (HomeAbout, HomeBannerSection, HomeCounter, HomeFacility,
                     TeamSection, WebsiteInfo)


def website_info(request):
    return {"website": WebsiteInfo.objects.first()}


def home_about_context(request):
    return {
        "team_section": TeamSection.objects.filter(is_active=True).first(),
        "home_about": HomeAbout.objects.first(),
        "home_facilities": HomeFacility.objects.filter(is_active=True),
        "home_counters": HomeCounter.objects.filter(is_active=True),
    }


def home_banner(request):
    section = HomeBannerSection.objects.filter(is_active=True).first()

    # 🔥 IMPORTANT: slides ko bhi filter karo
    if section:
        section.slides_filtered = section.slides.filter(is_active=True)

    return {"home_banner": section}


from .models import HomeFacilitySection


def home_facility_context(request):
    return {
        "facility_section": HomeFacilitySection.objects.filter(is_active=True).first()
    }


from apps.activities.models import ActivityCategory, ActivityLocation
from apps.hotels.models import City
from apps.tours.models import Activity, Destination


def banner_filters(request):
    return {
        "tour_destinations": Destination.objects.all(),
        "tour_activities": Activity.objects.all(),
        "hotel_cities": City.objects.all(),
        "activity_locations": ActivityLocation.objects.all(),
        "activity_categories": ActivityCategory.objects.all(),
    }
