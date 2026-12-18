from django.db.models import Q
from django.core.paginator import Paginator
from django.shortcuts import get_object_or_404, render

from .models import Activity, ActivityCategory, ActivityLocation


def activities_list(request):
    qs = Activity.objects.filter(is_active=True).prefetch_related("locations", "categories").order_by("-created_at")

    q = request.GET.get("q", "").strip()
    if q:
        qs = qs.filter(Q(title__icontains=q) | Q(short_description__icontains=q) | Q(locations__name__icontains=q)).distinct()

    selected_location = request.GET.get("location", "")
    if selected_location:
        qs = qs.filter(locations__slug=selected_location).distinct()

    selected_category = request.GET.get("category", "")
    if selected_category:
        qs = qs.filter(categories__slug=selected_category).distinct()

    paginator = Paginator(qs, 9)
    page_obj = paginator.get_page(request.GET.get("page"))
    params = request.GET.copy()
    params.pop("page", None)

    context = {
        "activities": page_obj,
        "page_obj": page_obj,
        "page_range": paginator.get_elided_page_range(page_obj.number, on_each_side=1, on_ends=1),
        "total": paginator.count,
        "q": q,
        "locations": ActivityLocation.objects.filter(activities__is_active=True).distinct().order_by("name"),
        "categories": ActivityCategory.objects.filter(activities__is_active=True).distinct().order_by("name"),
        "selected_location": selected_location,
        "selected_category": selected_category,
        "query_string": params.urlencode(),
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
