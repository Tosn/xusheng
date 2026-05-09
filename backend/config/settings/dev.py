"""Local development settings."""

from .base import *  # noqa: F403, F401

DEBUG = True

CORS_ALLOW_ALL_ORIGINS = True

# Optional: fall back to SQLite if USE_SQLITE=1 (when MySQL is not running)
import os

if os.getenv("USE_SQLITE") == "1":
    DATABASES = {
        "default": {
            "ENGINE": "django.db.backends.sqlite3",
            "NAME": BASE_DIR / "db.sqlite3",  # noqa: F405
        }
    }
