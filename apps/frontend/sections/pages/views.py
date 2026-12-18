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

    paginator = Paginator(gallery_qs, 9)  # SAME UI GRID
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)

    return render(request, "frontend/pages/gallery.html", {"page_obj": page_obj})


from apps.frontend.models import (Feature, FeatureSection, HomeActivitySection,
                                  TeamSection)


def about(request):
    section = HomeActivitySection.objects.filter(is_active=True).first()
    team_section = TeamSection.objects.filter(is_active=True).first()
    latest_blogs = Blog.objects.filter(is_published=True)[:2]

    context = {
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


@login_required(login_url="/")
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
