from django.urls import path

from . import views

app_name = "cab"

urlpatterns = [
    path("", views.transport_list, name="list"),
    path("enquiry/", views.transport_enquiry, name="enquiry"),  # 🔼 ABOVE
    path("<slug:slug>/", views.transport_detail, name="detail"),
]
