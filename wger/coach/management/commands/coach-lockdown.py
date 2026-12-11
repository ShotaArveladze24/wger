"""Makes the password sign-in of the default "admin" account unusable: behind the hub people sign in through it."""

from django.contrib.auth.models import User
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = 'Disable password sign-in for the default admin account'

    def handle(self, **options):
        for user in User.objects.filter(username='admin'):
            if user.has_usable_password():
                user.set_unusable_password()
                user.save(update_fields=['password'])
                self.stdout.write('coach-lockdown: admin password disabled')
