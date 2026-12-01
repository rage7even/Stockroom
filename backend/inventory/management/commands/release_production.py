"""Release on the attached disk; backup before migrations, never seed demo data."""
import os
from contextlib import closing
import sqlite3
from datetime import datetime, timezone
from pathlib import Path
from django.conf import settings
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django.core.management import call_command
from django.core.management.base import BaseCommand, CommandError
from django.core.validators import validate_email
from django.db import transaction
from inventory.models import Staff


class Command(BaseCommand):
    help = "Back up, migrate, initialize cache/static files, optionally bootstrap first admin, then serve."

    def add_arguments(self, parser):
        parser.add_argument("--prepare-only", action="store_true")

    def handle(self, *args, **options):
        if not getattr(settings, "STOCKROOM_PRODUCTION", False):
            raise CommandError("Use --settings=config.production.")
        path = Path(settings.DATABASES["default"]["NAME"])
        if not path.parent.is_dir():
            raise CommandError("The database directory must already exist on a persistent disk.")
        if os.environ.get("RENDER") == "true" and os.environ.get("STOCKROOM_DISK_CONFIRMED") != "true":
            raise CommandError("Attach the persistent disk, then set STOCKROOM_DISK_CONFIRMED=true.")
        if path.exists():
            folder = path.parent / "backups"
            folder.mkdir(exist_ok=True)
            backup = folder / ("pre-release-" + datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S-%f") + ".db")
            with closing(sqlite3.connect(f"{path.as_uri()}?mode=ro", uri=True)) as source, closing(sqlite3.connect(backup)) as target:
                source.backup(target)
                if target.execute("PRAGMA integrity_check").fetchone()[0] != "ok" or target.execute("PRAGMA foreign_key_check").fetchall():
                    raise CommandError("Pre-release database integrity check failed.")
            self.stdout.write(f"Pre-release backup: {backup}")
        call_command("migrate", interactive=False)
        call_command("createcachetable")
        call_command("collectstatic", interactive=False, verbosity=0)
        with transaction.atomic():
            if not Staff.objects.filter(is_active=True, role="admin").exists():
                login = os.environ.get("STOCKROOM_BOOTSTRAP_EMAIL", "").strip().lower()
                password = os.environ.get("STOCKROOM_BOOTSTRAP_PASSWORD", "")
                user = Staff(username=login, email=login, full_name="Warehouse administrator", role="admin")
                try:
                    validate_email(login)
                    validate_password(password, user)
                    user.full_clean(exclude=["password"])
                except ValidationError as error:
                    raise CommandError("Configure a unique bootstrap email and strong password, or run bootstrap_admin interactively.") from error
                user.set_password(password)
                user.save()
                self.stdout.write("First application administrator created. Remove the bootstrap environment variables.")
        call_command("check_warehouse", production=True)
        if not options["prepare_only"]:
            call_command("serve_production")
