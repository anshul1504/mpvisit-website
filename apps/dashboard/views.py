from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render


@login_required(login_url="/")
def dashboard_home(request):
    user = request.user

    if user.role == "admin":
        return redirect("/admin/")

    elif user.role == "agent":
        template = "frontend/dashboard/booking-list.html"

    else:
        template = "frontend/dashboard/customer-dashboard.html"

    return render(request, template)
