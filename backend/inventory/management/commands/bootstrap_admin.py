from getpass import getpass
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django.core.management.base import BaseCommand, CommandError
from django.core.validators import validate_email
from django.db import transaction
from inventory.models import Staff


class Command(BaseCommand):
    help = "Interactively create the first application admin without a default password."

    @transaction.atomic
    def handle(self, *args, **options):
        if Staff.objects.filter(role="admin", is_active=True).exists():
            raise CommandError("An active administrator already exists. Use Staff & access.")
        login = input("Admin email: ").strip().lower()
        name = input("Full name: ").strip()
        password = getpass("Password: ")
        if password != getpass("Repeat password: "):
            raise CommandError("Passwords do not match.")
        user = Staff(username=login, email=login, full_name=name, role="admin")
        try:
            validate_email(login)
            if not name:
                raise ValidationError("A full name is required.")
            validate_password(password, user)
            user.full_clean(exclude=["password"])
        except ValidationError as error:
            raise CommandError(str(error)) from error
        user.set_password(password)
        user.save()
        self.stdout.write("Application administrator created.")
