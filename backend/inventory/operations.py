"""Retry-safe posting, including the result, in the same stock transaction."""
import hashlib
import json
from uuid import UUID

from django.conf import settings
from django.core.serializers.json import DjangoJSONEncoder
from django.db import transaction
from rest_framework.exceptions import ValidationError

from .models import OperationReceipt
from .services import Conflict


@transaction.atomic
def post_once(request, operation, payload, callback):
    key = request.data.get("request_id")
    if not key:
        if getattr(settings, "STOCKROOM_REQUIRE_REQUEST_ID", False):
            raise ValidationError({"request_id": "A unique request ID is required."})
        return callback(), True
    try:
        key = UUID(str(key))
    except (ValueError, TypeError, AttributeError):
        raise ValidationError({"request_id": "Enter a valid UUID."})
    fingerprint = hashlib.sha256(json.dumps(payload, sort_keys=True, cls=DjangoJSONEncoder).encode()).hexdigest()
    previous = OperationReceipt.objects.filter(pk=key).first()
    if previous:
        if (previous.actor_id, previous.operation, previous.fingerprint) != (request.user.pk, operation, fingerprint):
            raise Conflict("This request ID belongs to a different operation.")
        return previous.result, False
    result = json.loads(json.dumps(callback(), cls=DjangoJSONEncoder))
    OperationReceipt.objects.create(pk=key, actor=request.user, operation=operation,
                                   fingerprint=fingerprint, result=result)
    return result, True
