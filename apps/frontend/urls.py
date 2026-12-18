from django.urls import include, path

from . import views

app_name = "frontend"

urlpatterns = [
    path("", views.home, name="home"),
    path("search/", views.search, name="search"),
    path("search/suggest/", views.search_suggest, name="search_suggest"),
    path(
        "newsletter/subscribe/", views.newsletter_subscribe, name="newsletter_subscribe"
    ),
    path(
        "pages/",
        include(("apps.frontend.sections.pages.urls", "pages"), namespace="pages"),
    ),
]
