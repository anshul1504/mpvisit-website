from django.core.paginator import Paginator
from django.shortcuts import get_object_or_404, render

from .models import Activity, ActivityCategory, ActivityLocation


def activities_list(request):

    qs = Activity.objects.filter(is_active=True).order_by("-created_at")

    # LOCATION FILTER
    location_slugs = request.GET.getlist("location")
    if location_slugs:
        qs = qs.filter(locations__slug__in=location_slugs).distinct()

    # CATEGORY FILTER
    category_slugs = request.GET.getlist("category")
    if category_slugs:
        qs = qs.filter(categories__slug__in=category_slugs).distinct()

    # PAGINATION
    paginator = Paginator(qs, 9)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)

    context = {
        "activities": page_obj,
        "page_obj": page_obj,
        "locations": ActivityLocation.objects.all(),
        "categories": ActivityCategory.objects.all(),
        "selected_locations": location_slugs,
        "selected_categories": category_slugs,
    }

    return render(request, "frontend/activities/activities.html", context)


def activities_detail(request, slug):
    activity = get_object_or_404(Activity, slug=slug, is_active=True)
    return render(
        request, "frontend/activities/activities-details.html", {"activity": activity}
    )


from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.shortcuts import get_object_or_404

from .models import Activity, ActivityEnquiry


def activity_enquiry(request):
    if request.method == "POST":

        activity = get_object_or_404(
            Activity, id=request.POST.get("activity_id"), is_active=True
        )

        ActivityEnquiry.objects.create(
            user=None,
            activity=activity,
            phone=request.POST.get("phone"),
            preferred_date=request.POST.get("date") or None,
            message=f"Name: {request.POST.get('name', '')}\n" + request.POST.get("message", ""),
        )

        return JsonResponse({"success": True})

    return JsonResponse({"success": False}, status=400)
