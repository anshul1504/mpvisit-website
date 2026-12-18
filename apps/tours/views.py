from django.core.paginator import Paginator
from django.shortcuts import render

from .models import Activity, Destination, ItineraryDownloadLog, TourPackage


DURATION_RANGES = {"1-2": (1, 2), "3-4": (3, 4), "5-6": (5, 6), "7+": (7, 99)}
BUDGET_RANGES = {
    "under-10000": (0, 10000),
    "10000-20000": (10000, 20000),
    "20000-35000": (20000, 35000),
    "35000+": (35000, 10**7),
}
DURATION_CHOICES = [("1-2", "1-2 Nights"), ("3-4", "3-4 Nights"), ("5-6", "5-6 Nights"), ("7+", "7+ Nights")]
BUDGET_CHOICES = [("under-10000", "Under ₹10,000"), ("10000-20000", "₹10,000 - ₹20,000"), ("20000-35000", "₹20,000 - ₹35,000"), ("35000+", "₹35,000 & above")]


def package_grid(request):
    qs = TourPackage.objects.filter(is_active=True).prefetch_related(
        "destinations", "activities"
    )

    # 🔥 MULTI VALUES
    activities = request.GET.getlist("activity")
    destinations = request.GET.getlist("destination")

    if activities:
        qs = qs.filter(activities__slug__in=activities)

    if destinations:
        qs = qs.filter(destinations__slug__in=destinations)

    # DURATION (nights) and BUDGET (per-person price) filters
    duration = request.GET.get("duration", "")
    budget = request.GET.get("budget", "")
    if duration in DURATION_RANGES:
        lo, hi = DURATION_RANGES[duration]
        qs = qs.filter(nights__gte=lo, nights__lte=hi)
    if budget in BUDGET_RANGES:
        lo, hi = BUDGET_RANGES[budget]
        qs = qs.filter(price_type="fixed", price__gte=lo, price__lte=hi)

    sort = request.GET.get("sort", "")
    ordering = {
        "price-low": ("price", "-created_at"),
        "price-high": ("-price", "-created_at"),
        "duration": ("nights", "-created_at"),
    }.get(sort, ("-created_at",))
    qs = qs.distinct().order_by(*ordering)

    paginator = Paginator(qs, 9)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)

    # 🔥 CLEAN QUERY STRING (remove page)
    params = request.GET.copy()
    params.pop("page", None)

    context = {
        "packages": page_obj,
        "page_obj": page_obj,
        "activities": Activity.objects.filter(tourpackage__is_active=True).distinct().order_by("name"),
        "destinations": Destination.objects.filter(tourpackage__is_active=True).distinct().order_by("name"),
        "selected_sort": sort,
        "page_range": paginator.get_elided_page_range(page_obj.number, on_each_side=1, on_ends=1),
        "selected_activities": activities,
        "selected_destinations": destinations,
        "selected_duration": duration,
        "selected_budget": budget,
        "duration_choices": DURATION_CHOICES,
        "budget_choices": BUDGET_CHOICES,
        "total_results": paginator.count,
        "query_string": params.urlencode(),
    }

    return render(request, "frontend/tours/package-grid.html", context)


from django.shortcuts import get_object_or_404, render

from .models import TourPackage


def package_detail(request, slug):
    package = get_object_or_404(TourPackage, slug=slug, is_active=True)

    return render(
        request,
        "frontend/tours/package-details.html",
        {
            "package": package,
        },
    )


from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect

from .models import TourEnquiry


def submit_enquiry(request, slug):
    package = get_object_or_404(TourPackage, slug=slug)

    if request.method == "POST":
        TourEnquiry.objects.create(
            package=package,
            user=None,
            name=request.POST["name"],
            email=request.POST["email"],
            phone=request.POST["phone"],
            message=request.POST["message"],
        )

        messages.success(request, "Enquiry sent successfully")
        return redirect("tours:package-detail", slug=slug)


def download_itinerary(request, slug):
    package = get_object_or_404(TourPackage, slug=slug)

    ItineraryDownloadLog.objects.create(
        user=None, package=package, ip_address=request.META.get("REMOTE_ADDR")
    )

    if not package.itinerary_file:
        return redirect("tours:package-detail", slug=slug)
    return redirect(package.itinerary_file.url)


from django.db.models import Count, Q
from django.shortcuts import render

from .models import Destination


def destination_list(request):
    qs = (
        Destination.objects.annotate(
            tour_count=Count(
                "tourpackage", filter=Q(tourpackage__is_active=True), distinct=True
            )
        )
        .filter(tour_count__gt=0)
        .order_by("name")
    )

    paginator = Paginator(qs, 12)  # 🔥 12 cards per page
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)

    return render(
        request,
        "frontend/home/destination-list.html",
        {
            "destinations": page_obj,  # 🔥 IMPORTANT
            "page_obj": page_obj,
        },
    )


from django.shortcuts import get_object_or_404, render

from .models import Destination, DestinationGallery, TourPackage


def destination_detail(request, slug):
    destination = get_object_or_404(Destination, slug=slug, is_active=True)

    packages = TourPackage.objects.filter(
        is_active=True, destinations=destination
    ).prefetch_related("destinations")

    galleries = DestinationGallery.objects.filter(destination=destination)

    return render(
        request,
        "frontend/home/destination-details.html",
        {
            "destination": destination,
            "packages": packages,
            "galleries": galleries,
        },
    )
