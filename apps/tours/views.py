from django.core.paginator import Paginator
from django.shortcuts import render

from .models import Activity, Destination, ItineraryDownloadLog, TourPackage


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

    qs = qs.distinct().order_by("-created_at")

    # 🔥 12 PER PAGE
    paginator = Paginator(qs, 12)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)

    # 🔥 CLEAN QUERY STRING (remove page)
    params = request.GET.copy()
    params.pop("page", None)

    context = {
        "packages": page_obj,
        "page_obj": page_obj,
        "activities": Activity.objects.all(),
        "destinations": Destination.objects.all(),
        "selected_activities": activities,
        "selected_destinations": destinations,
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
            "requires_login": not request.user.is_authenticated,
        },
    )


from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect

from .models import TourEnquiry


@login_required
def submit_enquiry(request, slug):
    package = get_object_or_404(TourPackage, slug=slug)

    if request.method == "POST":
        TourEnquiry.objects.create(
            package=package,
            user=request.user,
            name=request.POST["name"],
            email=request.POST["email"],
            phone=request.POST["phone"],
            message=request.POST["message"],
        )

        messages.success(request, "Enquiry sent successfully")
        return redirect("tours:package-detail", slug=slug)


@login_required
def download_itinerary(request, slug):
    package = get_object_or_404(TourPackage, slug=slug)

    ItineraryDownloadLog.objects.create(
        user=request.user, package=package, ip_address=request.META.get("REMOTE_ADDR")
    )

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
