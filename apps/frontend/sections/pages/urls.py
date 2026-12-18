from django.urls import path
from django.views.generic import TemplateView

from .views import about, contact, gallery, terms, white_label_itinerary

app_name = "pages"

urlpatterns = [
    path("about/", about, name="about"),
    path("contact/", contact, name="contact"),
    path("gallery/", gallery, name="gallery"),
    path("terms/", terms, name="terms"),
    path(
        "privacy/",
        TemplateView.as_view(template_name="frontend/pages/privacy.html"),
        name="privacy",
    ),
    path(
        "faq/",
        TemplateView.as_view(template_name="frontend/pages/faq.html"),
        name="faq",
    ),
    # ✅ NEW WHITE LABEL PAGE
    path("white-label-itinerary/", white_label_itinerary, name="white_label_itinerary"),
]
