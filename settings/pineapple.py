# ruff: noqa: F405
"""Settings for the Pineapple Hub deployment of this fork: wger plus the coach app, signed in through the hub.

Everything else is configured with the usual environment variables of settings/main.py.
"""

from .main import *  # noqa: F403

INSTALLED_APPS += ['wger.coach']
ROOT_URLCONF = 'wger.coach.root_urls'

# The hub gate goes first; the hub sign-in right after Django's own authentication.
MIDDLEWARE = ['wger.coach.hub.HubGateMiddleware'] + MIDDLEWARE
MIDDLEWARE.insert(
    MIDDLEWARE.index('django.contrib.auth.middleware.AuthenticationMiddleware') + 1,
    'wger.coach.hub.HubLoginMiddleware',
)
