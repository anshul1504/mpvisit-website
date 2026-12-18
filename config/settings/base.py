from pathlib import Path

import os

BASE_DIR = Path(__file__).resolve().parent.parent.parent


def _load_env(path):
    """Tiny .env loader (no extra dependency)."""
    if not path.exists():
        return
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            k, v = line.split("=", 1)
            os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))


_load_env(BASE_DIR / ".env")

SECRET_KEY = os.environ.get("SECRET_KEY", "dev-key")
DEBUG = True
ALLOWED_HOSTS = [
    "mpvisit.in",
    "www.mpvisit.in",
]

INSTALLED_APPS = [
    # 🎨 Admin Theme (MUST BE FIRST)
    "jazzmin",

    # Django core
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "django.contrib.sites",

    # Third-party
    "django_extensions",
    "ckeditor",
    "ckeditor_uploader",

    # Core apps
    "apps.accounts",
    "apps.agents",

    # Travel modules
    "apps.tours",
    "apps.hotels",
    "apps.cabs",
    "apps.activities",
    "apps.bookings",

    # Payments & finance
    "apps.payments",
    "apps.invoices",
    "apps.refunds",

    # Engagement & CMS
    "apps.reviews",
    "apps.coupons",
    "apps.blog",
    "apps.cms",

    # Dashboards
    "apps.dashboard",
    "apps.agent_dashboard",

    # Utilities
    "apps.notifications",
    "apps.seo",
    "apps.reports",
    "apps.frontend",
]


MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.middleware.gzip.GZipMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]


ROOT_URLCONF = "config.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
                "apps.frontend.context_processors.website_info",
                "apps.frontend.context_processors.home_about_context",
                "apps.accounts.context_processors.auth_flags",
                "apps.frontend.context_processors.home_banner",
                "apps.frontend.context_processors.home_facility_context",
                "apps.frontend.context_processors.banner_filters",
            ],
        },
    },
]

WSGI_APPLICATION = "config.wsgi.application"

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': os.environ.get('DB_NAME', ''),
        'USER': os.environ.get('DB_USER', ''),
        'PASSWORD': os.environ.get('DB_PASSWORD', ''),
        'HOST': os.environ.get('DB_HOST', 'localhost'),
        'PORT': os.environ.get('DB_PORT', '3306'),
        'CONN_MAX_AGE': 60,
    }
}

LANGUAGE_CODE = "en-us"
TIME_ZONE = "Asia/Kolkata"

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"


# Static files
STATIC_URL = "/static/"
STATIC_ROOT = "/home/mpvisiti/mpvisit.in/static"

STATICFILES_DIRS = [
    BASE_DIR / "static",   # THIS IS THE KEY LINE
]


STATICFILES_FINDERS = [
    "django.contrib.staticfiles.finders.FileSystemFinder",
    "django.contrib.staticfiles.finders.AppDirectoriesFinder",
]



import os

MEDIA_URL = "/media/"
MEDIA_ROOT = os.path.join(BASE_DIR, "media")

AUTH_USER_MODEL = "accounts.User"


SITE_ID = 1

SITE_URL = "https://mpvisit.in"

AUTHENTICATION_BACKENDS = ("django.contrib.auth.backends.ModelBackend",)

EMAIL_BACKEND = "django.core.mail.backends.smtp.EmailBackend"

EMAIL_HOST = "smtp.gmail.com"
EMAIL_PORT = 587
EMAIL_USE_TLS = True

EMAIL_HOST_USER = os.environ.get("EMAIL_HOST_USER", "")
EMAIL_HOST_PASSWORD = os.environ.get("EMAIL_HOST_PASSWORD", "")

DEFAULT_FROM_EMAIL = os.environ.get("DEFAULT_FROM_EMAIL", "MP Visit <noreply@mpvisit.in>")

EMAIL_TIMEOUT = 20


LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "handlers": {
        "console": {
            "class": "logging.StreamHandler",
        },
    },
    "loggers": {
        "django.core.mail": {
            "handlers": ["console"],
            "level": "DEBUG",
        },
    },
}


SESSION_SAVE_EVERY_REQUEST = True
SESSION_EXPIRE_AT_BROWSER_CLOSE = True


CKEDITOR_UPLOAD_PATH = "uploads/"

CKEDITOR_CONFIGS = {
    "default": {
        "toolbar": "full",
        "height": 350,
        "width": "100%",
        "extraPlugins": ",".join(
            [
                "uploadimage",
                "justify",
                "autogrow",
            ]
        ),
    }
}


# Django 4.x compatible session serializer
SESSION_SERIALIZER = "django.contrib.sessions.serializers.JSONSerializer"


# =========================
# JAZZMIN BASIC SETTINGS
# =========================

JAZZMIN_SETTINGS = {
    # ---- Branding ----
    "site_title": "MP Visit Admin",
    "site_header": "MP Visit",
    "site_brand": "MP Visit",
    "copyright": "MP Visit Tours & Travels",
    "welcome_sign": "Welcome back to MP Visit Control Center",
    "search_model": ["tours.TourPackage", "hotels.Hotel", "accounts.User"],
    "user_avatar": None,
    "site_logo": "admin/mpvisit-logo.png",
    "login_logo": "admin/mpvisit-logo.png",
    "site_logo_classes": "img-fluid",
    "login_logo_dark": None,

    # ---- Top Menu ----
    "topmenu_links": [
        {"name": "Dashboard", "url": "admin:index", "permissions": ["auth.view_user"]},
        {"name": "View Website", "url": "/", "new_window": True},
        {"name": "Tour Enquiries", "model": "tours.TourEnquiry"},
        {"name": "Contact Enquiries", "model": "frontend.ContactEnquiry"},
        {"model": "accounts.User"},
    ],
    "usermenu_links": [
        {"name": "Visit Website", "url": "/", "new_window": True, "icon": "fas fa-globe"},
    ],

    # ---- Sidebar / Menu ----
    "show_sidebar": True,
    "navigation_expanded": False,
    "order_with_respect_to": [
        "tours", "hotels", "cabs", "activities", "blog", "frontend", "accounts", "auth",
    ],
    "hide_apps": [],
    "icons": {
        "auth": "fas fa-shield-alt",
        "auth.Group": "fas fa-users-cog",
        "accounts": "fas fa-user-circle",
        "accounts.User": "fas fa-user",
        "accounts.EmailOTP": "fas fa-key",
        "tours": "fas fa-route",
        "tours.Destination": "fas fa-map-marked-alt",
        "tours.DestinationGallery": "fas fa-images",
        "tours.Activity": "fas fa-hiking",
        "tours.TourPackage": "fas fa-suitcase-rolling",
        "tours.TourImage": "fas fa-image",
        "tours.TourItinerary": "fas fa-list-ol",
        "tours.TourEnquiry": "fas fa-envelope-open-text",
        "tours.ItineraryDownloadLog": "fas fa-download",
        "hotels": "fas fa-hotel",
        "hotels.Hotel": "fas fa-building",
        "hotels.City": "fas fa-city",
        "hotels.HotelFacility": "fas fa-concierge-bell",
        "hotels.HotelAmenity": "fas fa-wifi",
        "hotels.HotelImage": "fas fa-image",
        "hotels.HotelSuite": "fas fa-bed",
        "hotels.HotelInquiry": "fas fa-envelope",
        "cabs": "fas fa-taxi",
        "cabs.VehicleCategory": "fas fa-th-large",
        "cabs.Vehicle": "fas fa-car-side",
        "cabs.VehicleImage": "fas fa-image",
        "cabs.TransportEnquiry": "fas fa-envelope",
        "activities": "fas fa-parachute-box",
        "activities.ActivityLocation": "fas fa-map-pin",
        "activities.ActivityCategory": "fas fa-tags",
        "activities.Activity": "fas fa-hiking",
        "activities.ActivityEnquiry": "fas fa-envelope",
        "blog": "fas fa-blog",
        "blog.Blog": "fas fa-newspaper",
        "blog.Category": "fas fa-folder",
        "blog.Tag": "fas fa-hashtag",
        "blog.Comment": "fas fa-comments",
        "frontend": "fas fa-desktop",
        "frontend.WebsiteInfo": "fas fa-cog",
        "frontend.NewsletterSubscriber": "fas fa-paper-plane",
        "frontend.ContactEnquiry": "fas fa-inbox",
        "frontend.Gallery": "fas fa-photo-video",
        "frontend.Review": "fas fa-star",
        "frontend.TeamMember": "fas fa-user-friends",
        "frontend.TermsAndConditions": "fas fa-file-contract",
        "frontend.WhiteLabelItinerary": "fas fa-file-pdf",
    },
    "default_icon_parents": "fas fa-folder-open",
    "default_icon_children": "fas fa-circle",

    # ---- UI Behaviour ----
    "related_modal_active": True,
    "show_ui_builder": False,
    "custom_css": "admin/css/mpvisit_admin.css",
    "changeform_format": "horizontal_tabs",
    "changeform_format_overrides": {
        "auth.user": "collapsible",
        "auth.group": "vertical_tabs",
    },
}

JAZZMIN_UI_TWEAKS = {
    "navbar_small_text": False,
    "footer_small_text": False,
    "body_small_text": False,
    "brand_small_text": False,
    "brand_colour": "navbar-indigo",
    "accent": "accent-indigo",
    "navbar": "navbar-white navbar-light",
    "no_navbar_border": True,
    "navbar_fixed": True,
    "layout_boxed": False,
    "footer_fixed": False,
    "sidebar": "sidebar-dark-indigo",
    "sidebar_nav_small_text": False,
    "sidebar_disable_expand": False,
    "sidebar_nav_child_indent": True,
    "sidebar_nav_compact_style": False,
    "sidebar_nav_legacy_style": False,
    "sidebar_nav_flat_style": False,
    "theme": "default",
    "dark_mode_theme": None,
    "button_classes": {
        "primary": "btn-primary",
        "secondary": "btn-outline-secondary",
        "info": "btn-info",
        "warning": "btn-warning",
        "danger": "btn-danger",
        "success": "btn-success",
    },
}

X_FRAME_OPTIONS = "SAMEORIGIN"
