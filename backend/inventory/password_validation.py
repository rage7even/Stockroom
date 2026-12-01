from django.conf import settings
from django.core.exceptions import ValidationError


class PublicDemoPasswordValidator:
    def validate(self, password, user=None):
        if getattr(settings, "STOCKROOM_PRODUCTION", False) and password == "Stockroom2026!":
            raise ValidationError("The public demo password cannot be used in production.", code="public_demo_password")

    def get_help_text(self):
        return "Do not use the publicly documented demo password."
