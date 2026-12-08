"""
Django settings for the QUICK MARKET project.

Anything secret, or anything that differs between your computer and the
live server, is read from environment variables. On your computer those
come from the .env file (see .env.example). This file is public on
GitHub, so never write real secrets in it.
"""

import os
from pathlib import Path

from django.core.exceptions import ImproperlyConfigured
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent

# Read .env if it exists. Real environment variables (set on the live
# server) take priority over the file.
load_dotenv(BASE_DIR / ".env")


def env_bool(name, default=False):
    """Read a true/false setting such as DJANGO_DEBUG=True."""
    value = os.environ.get(name)
    if value is None:
        return default
    return value.strip().lower() in {"1", "true", "yes", "on"}


def env_list(name, default=""):
    """Read a comma-separated setting such as DJANGO_ALLOWED_HOSTS=a.com,b.com."""
    value = os.environ.get(name, default)
    return [item.strip() for item in value.split(",") if item.strip()]


# Safe default: debug mode is OFF unless .env turns it on.
DEBUG = env_bool("DJANGO_DEBUG", default=False)

SECRET_KEY = os.environ.get("DJANGO_SECRET_KEY", "")
if not SECRET_KEY or SECRET_KEY == "change-me":
    raise ImproperlyConfigured(
        "DJANGO_SECRET_KEY is missing. Copy .env.example to .env and set a "
        "long random value (the command to generate one is in .env.example)."
    )

ALLOWED_HOSTS = env_list("DJANGO_ALLOWED_HOSTS", default="localhost,127.0.0.1")


# Applications -------------------------------------------------------------

INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "django.contrib.humanize",  # number formatting such as 525,000
    # QUICK MARKET apps
    "accounts",
    "marketplace",
]

# Our own user model (accounts/models.py), so users can get phone-number
# login and payout details later without rebuilding the database.
AUTH_USER_MODEL = "accounts.User"

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "quickmarket.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        # Shared page templates (header, footer, pages) live in /templates.
        "DIRS": [BASE_DIR / "templates"],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

WSGI_APPLICATION = "quickmarket.wsgi.application"


# Database -----------------------------------------------------------------
# SQLite (a single file, db.sqlite3) is enough on your computer.
# The live server will use PostgreSQL; that switch happens on deploy day.

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
    }
}


# Passwords ----------------------------------------------------------------

AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]


# Language and time --------------------------------------------------------

LANGUAGE_CODE = "en"
TIME_ZONE = "Africa/Douala"
USE_I18N = True
USE_TZ = True


# Static files (CSS, JavaScript, site images) and uploads ------------------

STATIC_URL = "static/"
STATICFILES_DIRS = [BASE_DIR / "static"]  # our CSS, JavaScript and site images
STATIC_ROOT = BASE_DIR / "staticfiles"  # filled by "collectstatic" on the live server

MEDIA_URL = "media/"
MEDIA_ROOT = BASE_DIR / "media"  # photos uploaded by sellers

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
