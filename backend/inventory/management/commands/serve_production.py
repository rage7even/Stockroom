import logging
import os
from threading import Event, Thread
from django.conf import settings
from django.core.management import call_command
from django.core.management.base import BaseCommand, CommandError
from django.db import close_old_connections


class Command(BaseCommand):
    help = "Serve one warehouse with Waitress, startup checks and hourly backup checks."

    def handle(self, *args, **options):
        if not getattr(settings, "STOCKROOM_PRODUCTION", False):
            raise CommandError("Use --settings=config.production.")
        from waitress import serve
        from config.wsgi import application
        call_command("migrate", check=True)
        call_command("check", deploy=True, fail_level="WARNING")
        call_command("check_warehouse", production=True)
        call_command("maintenance", force_backup=True)
        stop = Event()

        def maintenance():
            while not stop.wait(3600):
                try:
                    call_command("maintenance")
                    call_command("clearsessions")
                except Exception:
                    logging.getLogger(__name__).exception("Warehouse maintenance failed")
                finally:
                    close_old_connections()

        Thread(target=maintenance, daemon=True, name="warehouse-maintenance").start()
        proxy = {"trusted_proxy": "*", "trusted_proxy_headers": {"x-forwarded-proto"}} if os.environ.get("RENDER") == "true" else {}
        try:
            serve(application, host="0.0.0.0", port=int(os.environ.get("PORT", "8000")),
                  threads=4, channel_timeout=60, max_request_body_size=6*1024*1024, **proxy)
        finally:
            stop.set()
