"""Sign-in through the Pineapple Hub.

The hub proxies every request to this app and adds X-Hub-Secret (the shared secret it wrote into the app folder's
.env as HUB_SECRET), X-Hub-User (the person's Telegram ID, 0 for the hub admin without one), X-Hub-Name and
X-Hub-Admin. When HUB_SECRET is set:

* HubGateMiddleware refuses every request that lacks the right secret (403), so only the hub can reach wger;
* HubLoginMiddleware signs the request in as the wger user "hub-<telegram id>", creating it the first time. The
  hub admin becomes a wger superuser. Whatever account the browser session had before is replaced, so nobody can
  switch to another wger account from inside the hub.

Without HUB_SECRET both do nothing and wger works as usual.
"""

import hmac
import os
import re
from urllib.parse import unquote, urlsplit

from django.contrib.auth import login
from django.contrib.auth.models import User
from django.http import HttpResponseForbidden

SECRET = os.environ.get('HUB_SECRET', '')
_USER_RE = re.compile(r'^\d{1,20}$')


def hub_username(telegram_id: str) -> str:
    return 'hub-admin' if telegram_id == '0' else f'hub-{telegram_id}'


class HubGateMiddleware:
    """Goes first: refuses requests that did not come through the hub."""

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if not SECRET:
            return self.get_response(request)
        got = request.META.get('HTTP_X_HUB_SECRET', '')
        if not hmac.compare_digest(got.encode(), SECRET.encode()):
            response = HttpResponseForbidden('Open this app from the Pineapple Hub.')
            response['X-Hub-Required'] = '1'
            return response
        # The hub sits behind an HTTPS tunnel but talks plain HTTP to us: take the scheme from the page that made
        # the request, so Django's CSRF check compares like with like.
        source = request.META.get('HTTP_ORIGIN') or request.META.get('HTTP_REFERER') or ''
        parts = urlsplit(source)
        if parts.scheme == 'https' and parts.netloc == request.META.get('HTTP_HOST'):
            request.META['wsgi.url_scheme'] = 'https'
        return self.get_response(request)


class HubLoginMiddleware:
    """Goes right after Django's AuthenticationMiddleware."""

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if SECRET:
            telegram_id = request.META.get('HTTP_X_HUB_USER', '')
            if _USER_RE.match(telegram_id):
                self._sign_in(request, telegram_id)
        return self.get_response(request)

    @staticmethod
    def _sign_in(request, telegram_id):
        username = hub_username(telegram_id)
        admin = request.META.get('HTTP_X_HUB_ADMIN') == '1'
        name = unquote(request.META.get('HTTP_X_HUB_NAME', ''))[:150]
        current = request.user if request.user.is_authenticated else None
        if current is not None and current.username == username and current.is_superuser == admin:
            return
        user, created = User.objects.get_or_create(username=username, defaults={'first_name': name})
        if created:
            user.set_unusable_password()
        changed = created
        if user.is_superuser != admin or user.is_staff != admin:
            user.is_superuser = user.is_staff = admin
            changed = True
        if name and user.first_name != name:
            user.first_name = name
            changed = True
        if changed:
            user.save()
        login(request, user, backend='django.contrib.auth.backends.ModelBackend')
        # wger's WgerAuthenticationMiddleware (later in the chain) reads the user Django cached for this request
        request._cached_user = user
