from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.shortcuts import get_object_or_404, redirect, render

from .models import City, Hotel, HotelInquiry


# ===============================
# HOTEL LIST (WITH FILTERS)
# ===============================
def hotel_list(request):

    qs = (
        Hotel.objects.filter(is_active=True)
        .select_related("city")
        .prefetch_related("images", "suites")
        .order_by("-created_at")
    )

    # -----------------------
    # SEARCH FILTER
    # -----------------------
    search = request.GET.get("q")
    if search:
        qs = qs.filter(name__icontains=search)

    # -----------------------
    # CITY FILTER (SAFE)
    # -----------------------
    city_ids = [c for c in request.GET.getlist("city") if c]
    if city_ids:
        qs = qs.filter(city__id__in=city_ids)

    # -----------------------
    # STAR RATING FILTER (SAFE)
    # -----------------------
    star_ratings = [s for s in request.GET.getlist("star_rating") if s]
    if star_ratings:
        qs = qs.filter(star_rating__in=star_ratings)

    # -----------------------
    # PRICE TYPE FILTER (SAFE)
    # -----------------------
    price_types = [p for p in request.GET.getlist("price_type") if p]
    if price_types:
        qs = qs.filter(price_type__in=price_types)

    # -----------------------
    # PAGINATION
    # -----------------------
    paginator = Paginator(qs, 10)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)

    # -----------------------
    # CONTEXT
    # -----------------------
    context = {
        "hotels": page_obj,
        "page_obj": page_obj,
        # DROPDOWN DATA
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
    }

    return render(request, "frontend/hotels/hotel-suits.html", context)


# ===============================
# HOTEL DETAIL
# ===============================
def hotel_detail(request, slug):

    hotel = get_object_or_404(Hotel, slug=slug, is_active=True)

    return render(
        request,
        "frontend/hotels/hotel-details.html",
        {
            "hotel": hotel,
            "star_range": range(hotel.star_rating),
        },
    )


# ===============================
# HOTEL INQUIRY SUBMIT
# ===============================
@login_required
def hotel_inquiry(request, slug):

    hotel = get_object_or_404(Hotel, slug=slug, is_active=True)

    if request.method == "POST":
        HotelInquiry.objects.create(
            hotel=hotel,
            user=request.user,
            phone=request.POST.get("phone"),
            check_in=request.POST.get("check_in"),
            check_out=request.POST.get("check_out"),
            guests=request.POST.get("guests"),
            message=request.POST.get("message"),
        )

        return redirect("hotels:detail", slug=slug)

    return redirect("hotels:detail", slug=slug)
