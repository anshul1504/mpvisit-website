from django.urls import path

from . import views

app_name = "activities"

urlpatterns = [
    path("", views.activities_list, name="list"),
    # 🔥 ALWAYS put fixed paths BEFORE slug paths
    path("enquiry/", views.activity_enquiry, name="enquiry"),
    path("<slug:slug>/", views.activities_detail, name="detail"),
]
