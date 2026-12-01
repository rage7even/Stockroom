import os
import secrets

from django.conf import settings
from django.core.management import call_command
from django.core.management.base import BaseCommand, CommandError
from django.core.wsgi import get_wsgi_application


class Command(BaseCommand):
    help = "Start the classroom demo on a single free Render web service."

    def handle(self, *args, **options):
        if os.environ.get("RENDER") != "true":
            raise CommandError("This command is for Render. Run the local demo using start.bat.")
        from waitress import serve

        if not os.environ.get("DJANGO_SECRET_KEY"):
            # In-memory key for the same lifetime as the free instance's demo data.
            settings.SECRET_KEY = secrets.token_urlsafe(64)
        call_command("migrate", interactive=False)
        call_command("seed")
        call_command("seed_week11", catalogue=True, if_demo=True)
        call_command("seed_week13")
        call_command("collectstatic", interactive=False, verbosity=0)
        serve(
            get_wsgi_application(),
            host="0.0.0.0",
            port=int(os.environ.get("PORT", "8000")),
            threads=4,
            max_request_body_size=8 * 1024 * 1024,
            trusted_proxy="*",
            trusted_proxy_headers={"x-forwarded-proto"},
        )
