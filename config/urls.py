from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.contrib.auth import views as auth_views
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    # FRONTEND ROOT
    path("", include(("apps.frontend.urls", "frontend"), namespace="frontend")),
    path("ckeditor/", include("ckeditor_uploader.urls")),
    path("accounts/", include("apps.accounts.urls")),
    path(
        "dashboard/",
        include(("apps.dashboard.urls", "dashboard"), namespace="dashboard"),
    ),
    path("agent/dashboard/", include("apps.agent_dashboard.urls")),
    path("hotels/", include(("apps.hotels.urls", "hotels"), namespace="hotels")),
    path(
        "activities/",
        include(("apps.activities.urls", "activities"), namespace="activities"),
    ),
    path("blog/", include(("apps.blog.urls", "blog"), namespace="blog")),
    path("tours/", include(("apps.tours.urls", "tours"), namespace="tours")),
    path("transport/", include(("apps.cabs.urls", "transport"), namespace="transport")),
    path(
        "tours/", include(("apps.tours.urls", "destination"), namespace="destination")
    ),
]

if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)