"""wger's URLs plus the coach's (/<language>/coach/...). Used as ROOT_URLCONF by settings/pineapple.py."""

from django.conf.urls.i18n import i18n_patterns
from django.urls import include, path

from wger.urls import urlpatterns as wger_urlpatterns

urlpatterns = i18n_patterns(
    path('coach/', include(('wger.coach.urls', 'coach'), namespace='coach')),
) + wger_urlpatterns
