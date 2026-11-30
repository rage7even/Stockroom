import csv
from django.db.models import Q
from django.http import HttpResponse
from rest_framework import serializers
from rest_framework.decorators import api_view
from rest_framework.exceptions import ValidationError
from rest_framework.response import Response
from .models import StockMovement
from .views import warehouse


class ReportQuery(serializers.Serializer):
    q = serializers.CharField(required=False, max_length=150, allow_blank=True)
    type = serializers.CharField(required=False, max_length=20, allow_blank=True)
    since = serializers.DateField(required=False)
    until = serializers.DateField(required=False)
    before = serializers.IntegerField(required=False, min_value=1)
    export = serializers.ChoiceField(required=False, choices=["csv"])


def movement_data(row):
    return dict(movement_id=row.pk, sku=row.product_id, product_name=row.product.product_name,
        movement_type=row.movement_type, physical_delta=row.physical_delta, reserved_delta=row.reserved_delta,
        moved_at=row.moved_at, staff_name=row.staff.full_name, source=row.source, note=row.note, order_id=row.order_id)


@api_view(["GET"])
def report(request):
    warehouse(request.user)
    form = ReportQuery(data=request.query_params)
    form.is_valid(raise_exception=True)
    data = form.validated_data
    if data.get("since") and data.get("until") and data["since"] > data["until"]:
        raise ValidationError("Start date must not be after end date.")
    rows = StockMovement.objects.select_related("product", "staff").order_by("-pk")
    if data.get("q"):
        term = data["q"]
        rows = rows.filter(Q(product__sku__icontains=term) | Q(product__product_name__icontains=term) |
                           Q(staff__full_name__icontains=term) | Q(note__icontains=term) | Q(order__order_id__icontains=term))
    if data.get("type"):
        rows = rows.filter(movement_type=data["type"])
    if "since" in data:
        rows = rows.filter(moved_at__date__gte=data["since"])
    if "until" in data:
        rows = rows.filter(moved_at__date__lte=data["until"])
    if data.get("export") == "csv":
        from .week11 import csv_cell
        page = list(rows[:10001])
        if len(page) > 10000:
            raise ValidationError("Narrow the date range to export at most 10000 movements.")
        response = HttpResponse(content_type="text/csv; charset=utf-8")
        response["Content-Disposition"] = 'attachment; filename="stockroom-movements.csv"'
        response["Cache-Control"] = "private, no-store"
        response.write("\ufeff")
        writer = csv.writer(response)
        writer.writerow(["ID", "SKU", "Product", "Type", "Physical delta", "Reserved delta", "UTC time", "Staff", "Source", "Reference", "Order"])
        for row in page:
            writer.writerow([csv_cell(value) for value in [row.pk, row.product_id, row.product.product_name,
                row.movement_type, row.physical_delta, row.reserved_delta, row.moved_at.isoformat(),
                row.staff.full_name, row.source, row.note, row.order_id or ""]])
        return response
    if "before" in data:
        rows = rows.filter(pk__lt=data["before"])
    page = list(rows[:101])
    return Response({"items": [movement_data(row) for row in page[:100]], "next": page[99].pk if len(page) > 100 else None})
