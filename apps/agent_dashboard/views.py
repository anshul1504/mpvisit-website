from django.contrib.auth.decorators import login_required
from django.shortcuts import render


@login_required
def agent_dashboard_home(request):
    return render(request, "frontend/dashboard.html")
