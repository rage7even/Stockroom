import logging
from django.db import OperationalError
from rest_framework.response import Response
from rest_framework.views import exception_handler as default_handler


def exception_handler(exc, context):
    if isinstance(exc, OperationalError) and ("locked" in str(exc).lower() or "busy" in str(exc).lower()):
        logging.getLogger(__name__).warning("Database busy; request may be retried with its original request ID")
        return Response({"detail": "Warehouse is busy. Retry the same request shortly."},
                        status=503, headers={"Retry-After": "2"})
    return default_handler(exc, context)
