from django.urls import path

from . import views

urlpatterns = [
    path("", views.agent_dashboard_home, name="agent_dashboard_home"),
]
