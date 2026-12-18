from django.core.paginator import Paginator
from django.shortcuts import get_object_or_404, render

from .models import Vehicle, VehicleCategory


def transport_list(request):

    qs = Vehicle.objects.filter(is_active=True).select_related("category")

    # VEHICLE CATEGORY FILTER
    category_slug = request.GET.get("category")
    if category_slug:
        qs = qs.filter(category__slug=category_slug)

    # SEARCH
    search = request.GET.get("search")
    if search:
        qs = qs.filter(name__icontains=search)

    paginator = Paginator(qs, 9)
    page_obj = paginator.get_page(request.GET.get("page"))

    context = {
        "vehicles": page_obj,
        "page_obj": page_obj,
        # dropdown ke liye (sirf wahi jo exist karta hai)
        "categories": VehicleCategory.objects.filter(),
        "selected_category": category_slug,
        "search": search,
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

    # 🔒 LOGIN CHECK (AJAX SAFE)
    if not request.user.is_authenticated:
        return JsonResponse({"success": False, "login_required": True}, status=401)

    vehicle_id = request.POST.get("vehicle")
    phone = request.POST.get("phone")

    if not vehicle_id or not phone:
        return JsonResponse({"success": False})

    try:
        vehicle = Vehicle.objects.get(id=vehicle_id, is_active=True)
    except Vehicle.DoesNotExist:
        return JsonResponse({"success": False, "error": "Invalid vehicle"})

    TransportEnquiry.objects.create(
        user=request.user,
        vehicle=vehicle,
        phone=phone,
        travel_date=request.POST.get("travel_date") or None,
        message=request.POST.get("message", ""),
    )

    return JsonResponse({"success": True})
