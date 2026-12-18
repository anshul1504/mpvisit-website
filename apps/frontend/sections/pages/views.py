import os
from django.contrib import messages
from django.shortcuts import redirect, render

from apps.blog.models import Blog
from apps.frontend.models import ContactEnquiry


def contact(request):
    if request.method == "POST":
        ContactEnquiry.objects.create(
            name=request.POST.get("name"),
            phone=request.POST.get("phone"),
            email=request.POST.get("email"),
            message=request.POST.get("message"),
        )

        messages.success(
            request, "Thank you! We’ll get back to you shortly.", extra_tags="contact"
        )

        return redirect("frontend:pages:contact")

    return render(request, "frontend/pages/contact.html")


from django.core.paginator import Paginator
from django.shortcuts import render

from apps.frontend.models import Gallery


def gallery(request):
    gallery_qs = Gallery.objects.filter(is_active=True)
    locations = list(
        gallery_qs.exclude(location="").order_by("location").values_list("location", flat=True).distinct()
    )
    selected = request.GET.get("location", "")
    if selected:
        gallery_qs = gallery_qs.filter(location=selected)

    paginator = Paginator(gallery_qs, 9)
    page_obj = paginator.get_page(request.GET.get("page"))
    return render(
        request,
        "frontend/pages/gallery.html",
        {
            "page_obj": page_obj,
            "locations": locations,
            "selected_location": selected,
            "page_range": paginator.get_elided_page_range(page_obj.number, on_each_side=1, on_ends=1),
            "total": paginator.count,
        },
    )


from apps.frontend.models import (Feature, FeatureSection, HomeActivitySection,
                                  TeamSection)


def about(request):
    section = HomeActivitySection.objects.filter(is_active=True).first()
    team_section = TeamSection.objects.filter(is_active=True).first()
    latest_blogs = Blog.objects.filter(is_published=True)[:2]

    from apps.tours.models import Activity, Destination, TourPackage

    context = {
        "about_destinations": [
            d
            for d in Destination.objects.filter(is_active=True).exclude(image="")
            if d.image and os.path.exists(d.image.path)
        ][:8],
        "stat_packages": TourPackage.objects.filter(is_active=True).count(),
        "stat_destinations": Destination.objects.filter(is_active=True).count(),
        "stat_activities": Activity.objects.count(),
        "latest_blogs": latest_blogs,
        "feature_section": FeatureSection.objects.filter(is_active=True).first(),
        "features": Feature.objects.filter(is_active=True),
        "activity_section": section,
        "activity_sliders": section.sliders.filter(is_active=True) if section else [],
        "activity_tabs": section.tabs.filter(is_active=True) if section else [],
        "team_section": team_section,
        "team_members": (
            team_section.members.filter(is_active=True) if team_section else []
        ),
    }
    return render(request, "frontend/pages/about.html", context)


from apps.frontend.models import TermsAndConditions


def terms(request):
    terms = TermsAndConditions.objects.filter(is_active=True).first()
    return render(request, "frontend/pages/terms.html", {"terms": terms})


from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from apps.frontend.models import Destination, WhiteLabelItinerary


def white_label_itinerary(request):

    destinations = Destination.objects.filter(is_active=True)

    itineraries = WhiteLabelItinerary.objects.filter(is_active=True).select_related(
        "destination"
    )

    selected_destination = request.GET.get("destination")
    selected_type = request.GET.get("type")

    if selected_destination:
        itineraries = itineraries.filter(destination_id=selected_destination)

    if selected_type in ["pdf", "docx"]:
        itineraries = itineraries.filter(file_type=selected_type)

    return render(
        request,
        "frontend/pages/white_label_itinerary.html",
        {
            "destinations": destinations,
            "itineraries": itineraries,
            "selected_destination": selected_destination,
            "selected_type": selected_type,
        },
    )
