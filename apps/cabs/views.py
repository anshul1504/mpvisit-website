from django.core.paginator import Paginator
from django.shortcuts import get_object_or_404, render

from .models import Vehicle, VehicleCategory


def transport_list(request):
    qs = Vehicle.objects.filter(is_active=True).select_related("category")
    g = request.GET
    category_slug = g.get("category") or ""
    search = (g.get("search") or g.get("q") or "").strip()
    seats = g.get("seats") or ""
    if category_slug:
        qs = qs.filter(category__slug=category_slug)
    if search:
        qs = qs.filter(name__icontains=search)
    if seats == "small":
        qs = qs.filter(seating_capacity__lte=4)
    elif seats == "medium":
        qs = qs.filter(seating_capacity__gt=4, seating_capacity__lte=8)
    elif seats == "large":
        qs = qs.filter(seating_capacity__gt=8)
    qs = qs.order_by("seating_capacity", "name")

    paginator = Paginator(qs, 9)
    page_obj = paginator.get_page(g.get("page"))
    params = g.copy()
    params.pop("page", None)

    context = {
        "vehicles": page_obj,
        "page_obj": page_obj,
        "page_range": paginator.get_elided_page_range(page_obj.number, on_each_side=1, on_ends=1),
        "categories": VehicleCategory.objects.filter(vehicles__is_active=True).distinct(),
        "selected_category": category_slug,
        "selected_seats": seats,
        "search": search,
        "query_string": params.urlencode(),
        "total": paginator.count,
    }
    return render(request, "frontend/transport/transport.html", context)


def transport_detail(request, slug):

    vehicle = get_object_or_404(
        Vehicle.objects.select_related("category").prefetch_related("images"),
        slug=slug,
        is_active=True,
    )

    return render(
        request,
        "frontend/transport/transport-detail.html",
        {
            "vehicle": vehicle,
            "vehicles": Vehicle.objects.filter(is_active=True),
        },
    )


from django.contrib.auth import get_user_model
from django.http import JsonResponse

from .models import TransportEnquiry, Vehicle


def transport_enquiry(request):
    if request.method != "POST":
        return JsonResponse({"success": False}, status=400)

    vehicle_id = request.POST.get("vehicle")
    phone = request.POST.get("phone")

    if not vehicle_id or not phone:
        return JsonResponse({"success": False})

    try:
        vehicle = Vehicle.objects.get(id=vehicle_id, is_active=True)
    except Vehicle.DoesNotExist:
        return JsonResponse({"success": False, "error": "Invalid vehicle"})

    TransportEnquiry.objects.create(
        user=None,
        vehicle=vehicle,
        phone=phone,
        travel_date=request.POST.get("travel_date") or None,
        message=f"Name: {request.POST.get('name', '')}\n" + request.POST.get("message", ""),
    )

    return JsonResponse({"success": True})
