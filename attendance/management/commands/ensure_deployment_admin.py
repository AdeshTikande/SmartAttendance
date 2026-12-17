import os

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand, CommandError


class Command(BaseCommand):
    help = 'Create the configured deployment administrator if it does not exist.'

    def handle(self, *args, **options):
        username = os.environ.get('DJANGO_SUPERUSER_USERNAME')
        password = os.environ.get('DJANGO_SUPERUSER_PASSWORD')
        if not username or not password:
            raise CommandError(
                'Set DJANGO_SUPERUSER_USERNAME and DJANGO_SUPERUSER_PASSWORD.'
            )

        user_model = get_user_model()
        user = user_model.objects.filter(username=username).first()
        if user is None:
            user_model.objects.create_superuser(
                username=username,
                email=os.environ.get('DJANGO_SUPERUSER_EMAIL', ''),
                password=password,
            )
            self.stdout.write(self.style.SUCCESS('Deployment administrator created.'))
        elif not user.is_superuser:
            raise CommandError(
                f'The configured account "{username}" exists but is not a superuser.'
            )
        else:
            self.stdout.write('Deployment administrator already exists.')
