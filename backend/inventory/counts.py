"""A count captures a stock snapshot; a second person approves its variance."""
from django.db import transaction
from django.db.models import Max
from django.shortcuts import get_object_or_404
from django.utils import timezone
from rest_framework import serializers
from rest_framework.decorators import api_view
from rest_framework.exceptions import PermissionDenied
from rest_framework.response import Response

from .models import AuditEvent, Product, StockCount, StockMovement
from .serializers import Integer
from .services import Conflict, available, record
from .views import validate, warehouse


def stock_version(product):
    return StockMovement.objects.filter(product=product).aggregate(value=Max("pk"))["value"] or 0


def count_data(row):
    return dict(id=row.pk, sku=row.product_id, product_name=row.product.product_name,
                expected_qty=row.expected_qty, counted_qty=row.counted_qty,
                difference=row.counted_qty-row.expected_qty, status=row.status, reason=row.reason,
                created_by=row.created_by_id, created_by_name=row.created_by.full_name,
                created_at=row.created_at, reviewed_at=row.reviewed_at, review_note=row.review_note,
                reviewed_by_name=row.reviewed_by.full_name if row.reviewed_by else None)


class CountInput(serializers.Serializer):
    request_id = serializers.UUIDField()
    sku = serializers.CharField(max_length=24)
    expected_qty = Integer(min_value=0, max_value=2147483647)
    movement_id = Integer(min_value=0)
    counted_qty = Integer(min_value=0, max_value=10000000)
    reason = serializers.CharField(min_length=3, max_length=300)


@api_view(["GET"])
def snapshot(request, sku):
    warehouse(request.user)
    with transaction.atomic():
        product = get_object_or_404(Product, pk=sku)
        return Response(dict(sku=sku, expected_qty=product.qty_in_stock, movement_id=stock_version(product)))


@api_view(["GET", "POST"])
@transaction.atomic
def counts(request):
    warehouse(request.user)
    if request.method == "GET":
        rows = StockCount.objects.select_related("product", "created_by", "reviewed_by").order_by("-created_at")
        return Response([count_data(row) for row in rows[:500]])
    data = validate(CountInput, request.data).validated_data
    existing = StockCount.objects.filter(pk=data["request_id"]).first()
    if existing:
        if existing.created_by_id != request.user.pk or any([
            existing.product_id != data["sku"], existing.expected_qty != data["expected_qty"],
            existing.counted_qty != data["counted_qty"], existing.movement_id != data["movement_id"],
            existing.reason != data["reason"],
        ]):
            raise Conflict("This count ID belongs to another submission.")
        return Response(count_data(existing))
    product = get_object_or_404(Product.objects.select_for_update(), pk=data["sku"])
    if product.qty_in_stock != data["expected_qty"] or stock_version(product) != data["movement_id"]:
        raise Conflict("Stock changed during counting. Refresh the snapshot and recount.")
    if StockCount.objects.filter(product=product, status="pending").exists():
        raise Conflict("Review the pending count for this product first.")
    row = StockCount.objects.create(pk=data["request_id"], product=product, created_by=request.user,
        expected_qty=data["expected_qty"], counted_qty=data["counted_qty"],
        movement_id=data["movement_id"], reason=data["reason"])
    return Response(count_data(row), status=201)


class ReviewInput(serializers.Serializer):
    status = serializers.ChoiceField(choices=["approved", "rejected"])
    note = serializers.CharField(min_length=3, max_length=300)


@api_view(["POST"])
@transaction.atomic
def review(request, count_id):
    warehouse(request.user)
    row = get_object_or_404(StockCount.objects.select_for_update(), pk=count_id)
    data = validate(ReviewInput, request.data).validated_data
    if row.created_by_id == request.user.pk:
        raise PermissionDenied("A second warehouse employee must review this count.")
    if row.status != "pending":
        if row.status == data["status"] and row.reviewed_by_id == request.user.pk and row.review_note == data["note"]:
            return Response(count_data(row))
        raise Conflict("This count has already been reviewed.")
    if data["status"] == "approved":
        product = Product.objects.select_for_update().get(pk=row.product_id)
        if product.qty_in_stock != row.expected_qty or stock_version(product) != row.movement_id:
            raise Conflict("Stock changed after this count. Reject it and recount.")
        delta = row.counted_qty - row.expected_qty
        if available(product) + delta < 0:
            raise Conflict("This count would remove reserved stock. Resolve reservations first.")
        if delta:
            product.qty_in_stock = row.counted_qty
            product.save(update_fields=["qty_in_stock"])
            record(product, request.user, "correction", delta, 0, f"Count {row.pk}: {row.reason}"[:300])
    row.status = data["status"]
    row.reviewed_by = request.user
    row.reviewed_at = timezone.now()
    row.review_note = data["note"]
    row.save(update_fields=["status", "reviewed_by", "reviewed_at", "review_note"])
    AuditEvent.objects.create(actor=request.user, action=f"count.{row.status}", target=f"count:{row.pk}",
        reason=row.review_note, before={"quantity": row.expected_qty}, after={"counted": row.counted_qty})
    return Response(count_data(row))
