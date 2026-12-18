from django.shortcuts import render

from apps.blog.models import Blog
from apps.cabs.models import Vehicle, VehicleCategory
from apps.frontend.models import (Feature, FeatureSection, HomeActivitySection,
                                  HomeDealSection, Review, TeamSection)
from apps.hotels.models import City, Hotel
from apps.tours.models import Activity, Destination, TourPackage


def home(request):
    section = HomeActivitySection.objects.filter(is_active=True).first()
    team_section = TeamSection.objects.filter(is_active=True).first()
    deal_section = HomeDealSection.objects.filter(is_active=True).first()
    reviews = Review.objects.filter(is_active=True)
    blogs = Blog.objects.filter(is_published=True)
    destinations = Destination.objects.filter(tourpackage__is_active=True).distinct()

    destination_packages = {}

    for dest in destinations:
        destination_packages[dest] = (
            TourPackage.objects.filter(is_active=True, destinations=dest)
            .prefetch_related("destinations")
            .order_by("-created_at")[:6]
        )

    context = {
        "blog_main": blogs[:1],  # Left big card (1 blog)
        "blog_list": blogs[1:5],  # Right side cards (4 blogs)
        "feature_section": FeatureSection.objects.filter(is_active=True).first(),
        "features": Feature.objects.filter(is_active=True),
        "activity_section": section,
        "activity_sliders": section.sliders.filter(is_active=True) if section else [],
        "activity_tabs": section.tabs.filter(is_active=True) if section else [],
        "team_section": team_section,
        "team_members": (
            team_section.members.filter(is_active=True) if team_section else []
        ),
        "deal_section": deal_section,
        "reviews": reviews,
        # HOTEL FILTER DATA (FOR HOME PAGE DROPDOWNS)
        "cities": City.objects.all(),
        "hotel_stars": (
            Hotel.objects.filter(is_active=True)
            .values_list("star_rating", flat=True)
            .distinct()
            .order_by("star_rating")
        ),
        "has_budget": Hotel.objects.filter(
            is_active=True, price_type="budget"
        ).exists(),
        "has_luxury": Hotel.objects.filter(
            is_active=True, price_type="luxury"
        ).exists(),
        "has_deluxe": Hotel.objects.filter(
            is_active=True, price_type="deluxe"
        ).exists(),
        # 🔥 TRANSPORT DROPDOWN DATA
        "transport_categories": VehicleCategory.objects.all(),
        "packages": (
            TourPackage.objects.filter(is_active=True)
            .select_related()
            .prefetch_related("destinations")
            .order_by("-created_at")[:6]
        ),
        # ===============================
        # HOTELS (LATEST 6)
        # ===============================
        "hotels": (
            Hotel.objects.filter(is_active=True)
            .select_related("city")
            .prefetch_related("facilities")
            .order_by("-created_at")[:6]
        ),
        # ===============================
        # TRANSPORT / CABS (LATEST 6)
        # ===============================
        "vehicles": (
            Vehicle.objects.filter(is_active=True)
            .select_related("category")
            .order_by("-created_at")[:6]
        ),
        "stat_packages": TourPackage.objects.filter(is_active=True).count(),
        "stat_destinations": Destination.objects.filter(is_active=True).count(),
        "stat_activities": Activity.objects.count(),
        "destinations": destinations,
        "destination_packages": destination_packages,
    }
    return render(request, "frontend/home/index.html", context)


from django.contrib import messages
from django.shortcuts import redirect

from .models import NewsletterSubscriber


def newsletter_subscribe(request):
    if request.method == "POST":
        email = request.POST.get("email")

        if email:
            NewsletterSubscriber.objects.get_or_create(email=email)
            messages.success(
                request,
                "Thank you for subscribing to our newsletter!",
                extra_tags="newsletter",
            )
        else:
            messages.error(request, "Please enter a valid email.")

    return redirect(request.META.get("HTTP_REFERER", "/"))


def search(request):
    """Site-wide search across packages, destinations, hotels, activities and blog."""
    from django.db.models import Q
    from django.shortcuts import render

    from apps.activities.models import Activity as SiteActivity
    from apps.blog.models import Blog
    from apps.hotels.models import Hotel
    from apps.tours.models import Destination, TourPackage

    q = (request.GET.get("q") or "").strip()[:80]
    ctx = {"q": q, "packages": [], "destinations": [], "hotels": [], "activities": [], "blogs": []}
    if len(q) >= 2:
        ctx["packages"] = (
            TourPackage.objects.filter(is_active=True)
            .filter(Q(title__icontains=q) | Q(destinations__name__icontains=q) | Q(tour_id__icontains=q))
            .distinct()[:12]
        )
        ctx["destinations"] = Destination.objects.filter(is_active=True, name__icontains=q)[:8]
        ctx["hotels"] = Hotel.objects.filter(is_active=True).filter(
            Q(name__icontains=q) | Q(city__name__icontains=q)
        )[:8]
        ctx["activities"] = SiteActivity.objects.filter(is_active=True).filter(
            Q(title__icontains=q) | Q(locations__name__icontains=q) | Q(short_description__icontains=q)
        ).distinct()[:8]
        ctx["blogs"] = Blog.objects.filter(is_published=True).filter(
            Q(title__icontains=q) | Q(short_description__icontains=q)
        )[:8]
    ctx["total"] = sum(len(ctx[k]) for k in ("packages", "destinations", "hotels", "activities", "blogs"))
    return render(request, "frontend/search.html", ctx)


def search_suggest(request):
    """Lightweight JSON autocomplete for the header search box."""
    from django.db.models import Q
    from django.http import JsonResponse
    from django.urls import reverse

    from apps.activities.models import Activity as SiteActivity
    from apps.blog.models import Blog
    from apps.hotels.models import Hotel
    from apps.tours.models import Destination, TourPackage

    q = (request.GET.get("q") or "").strip()[:60]
    out = []
    if len(q) >= 2:
        for d in Destination.objects.filter(is_active=True, name__icontains=q)[:4]:
            out.append({"t": d.name, "k": "Destination", "u": reverse("tours:destination-detail", args=[d.slug])})
        for p in TourPackage.objects.filter(is_active=True).filter(
            Q(title__icontains=q) | Q(destinations__name__icontains=q)
        ).distinct()[:5]:
            out.append({"t": p.title, "k": "Tour", "u": reverse("tours:package-detail", args=[p.slug])})
        for h in Hotel.objects.filter(is_active=True, name__icontains=q)[:3]:
            out.append({"t": h.name, "k": "Hotel", "u": reverse("hotels:detail", args=[h.slug])})
        for a in SiteActivity.objects.filter(is_active=True, title__icontains=q)[:3]:
            out.append({"t": a.title, "k": "Activity", "u": reverse("activities:detail", args=[a.slug])})
        for b in Blog.objects.filter(is_published=True, title__icontains=q)[:3]:
            out.append({"t": b.title, "k": "Blog", "u": reverse("blog:blog-details", args=[b.slug])})
    return JsonResponse({"results": out})
