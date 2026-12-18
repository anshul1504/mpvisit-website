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
    "site_brand": "MP Visit Dashboard",

    # ---- Logo (optional, agar static me logo ho) ----
    # "site_logo": "frontend/img/logo.png",
    # "login_logo": "frontend/img/logo.png",

    # ---- Welcome text ----
    "welcome_sign": "Welcome to MP Visit Administration",

    # ---- Top Menu ----
    "topmenu_links": [
        {"name": "Website", "url": "/", "new_window": True},
        {"model": "auth.User"},
    ],

    # ---- Sidebar ----
    "show_sidebar": True,
    "navigation_expanded": True,

    # ---- UI Behaviour ----
    "related_modal_active": True,
    "show_ui_builder": False,

    # ---- Form layout ----
    "changeform_format": "horizontal_tabs",
}

JAZZMIN_UI_TWEAKS = {
    "theme": "flatly",              # clean & light
    
    "navbar": "navbar-dark",
    "sidebar": "sidebar-dark-primary",
    "accent": "accent-primary",
}

