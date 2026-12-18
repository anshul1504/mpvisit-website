from django.urls import path

from . import views
from .views import package_grid

app_name = "tours"

urlpatterns = [
    path("packages/", package_grid, name="package-grid"),
    path("package/<slug:slug>/", views.package_detail, name="package-detail"),
    path("package/<slug:slug>/enquiry/", views.submit_enquiry, name="submit-enquiry"),
    path(
        "package/<slug:slug>/download-itinerary/",
        views.download_itinerary,
        name="download-itinerary",
    ),
    path("destinations/", views.destination_list, name="destination-list"),
    path(
        "destinations/<slug:slug>/", views.destination_detail, name="destination-detail"
    ),
]
