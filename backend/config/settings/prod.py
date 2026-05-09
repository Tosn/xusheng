"""Production settings — import and override carefully."""

import os

from .base import *  # noqa: F403, F401

DEBUG = False

# Set explicit origins in production
CORS_ALLOWED_ORIGINS = [
    o.strip()
    for o in os.getenv("CORS_ALLOWED_ORIGINS", "").split(",")  # noqa: F405
    if o.strip()
]
