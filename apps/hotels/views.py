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
        .prefetch_related("images")
    )
    g = request.GET
    search = (g.get("q") or "").strip()
    city = g.get("city") or ""
    star = g.get("star_rating") or ""
    ptype = g.get("price_type") or ""
    sort = g.get("sort") or ""

    if search:
        qs = qs.filter(name__icontains=search) | qs.filter(city__name__icontains=search)
    if city.isdigit():
        qs = qs.filter(city__id=city)
    if star.isdigit():
        qs = qs.filter(star_rating=star)
    if ptype in ("fixed", "on_request"):
        qs = qs.filter(price_type=ptype)
    qs = qs.distinct()
    qs = qs.order_by(
        {"stars": "-star_rating", "name": "name"}.get(sort, "city__name"), "name"
    )

    paginator = Paginator(qs, 9)
    page_obj = paginator.get_page(g.get("page"))
    params = g.copy()
    params.pop("page", None)

    context = {
        "hotels": page_obj,
        "page_obj": page_obj,
        "page_range": paginator.get_elided_page_range(page_obj.number, on_each_side=1, on_ends=1),
        "cities": City.objects.filter(hotel__is_active=True).distinct().order_by("name"),
        "hotel_stars": (
            Hotel.objects.filter(is_active=True)
            .values_list("star_rating", flat=True)
            .distinct()
            .order_by("-star_rating")
        ),
        "q": search,
        "selected_city": city,
        "selected_star": star,
        "selected_ptype": ptype,
        "selected_sort": sort,
        "query_string": params.urlencode(),
        "total": paginator.count,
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
def hotel_inquiry(request, slug):

    hotel = get_object_or_404(Hotel, slug=slug, is_active=True)

    if request.method == "POST":
        HotelInquiry.objects.create(
            hotel=hotel,
            user=None,
            phone=request.POST.get("phone"),
            check_in=request.POST.get("check_in"),
            check_out=request.POST.get("check_out"),
            guests=request.POST.get("guests"),
            message=f"Name: {request.POST.get('name', '')} | Email: {request.POST.get('email', '')}\n" + (request.POST.get("message") or ""),
        )

        return redirect("hotels:detail", slug=slug)

    return redirect("hotels:detail", slug=slug)
