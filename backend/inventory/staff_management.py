"""Administrative account lifecycle. Accounts are deactivated, never erased."""
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError as DjangoValidationError
from django.db import IntegrityError, transaction
from django.shortcuts import get_object_or_404
from rest_framework import serializers
from rest_framework.decorators import api_view
from rest_framework.exceptions import PermissionDenied, ValidationError
from rest_framework.response import Response

from .models import AuditEvent, Customer, Staff, Supplier
from .serializers import Integer
from .services import Conflict


def administrator(user):
    if not user.is_active or user.role != "admin":
        raise PermissionDenied("Administrator access required.")


def staff_data(user):
    return dict(id=user.pk, login=user.username, full_name=user.full_name, role=user.role,
                is_active=user.is_active, shop_id=user.shop_id, supplier_id=user.supplier_id,
                version=user.access_version)


class StaffInput(serializers.Serializer):
    login = serializers.EmailField(max_length=150)
    full_name = serializers.CharField(max_length=80)
    role = serializers.ChoiceField(choices=["admin", "manager", "sales", "tech_support", "supplier"])
    shop_id = serializers.PrimaryKeyRelatedField(queryset=Customer.objects.all(), allow_null=True, default=None)
    supplier_id = serializers.PrimaryKeyRelatedField(queryset=Supplier.objects.all(), allow_null=True, default=None)
    is_active = serializers.BooleanField(default=True)
    password = serializers.CharField(max_length=128, trim_whitespace=False, required=False, write_only=True)
    reason = serializers.CharField(min_length=3, max_length=300)
    version = Integer(min_value=0, required=False)

    def validate(self, data):
        unknown = set(self.initial_data) - set(self.fields)
        if unknown:
            raise ValidationError("Unsupported fields: " + ", ".join(sorted(unknown)))
        data["login"] = data["login"].lower()
        if (data["role"] == "supplier") != (data["supplier_id"] is not None):
            raise ValidationError("Supplier accounts require a supplier; other roles cannot have one.")
        if data["shop_id"] and data["role"] != "sales":
            raise ValidationError("Only sales accounts may be linked to a store.")
        if self.instance is None and "password" not in data:
            raise ValidationError({"password": "Set an initial password."})
        if self.instance is not None and "version" not in data:
            raise ValidationError({"version": "Reload the account before editing."})
        candidate = Staff(username=data["login"], full_name=data["full_name"], email=data["login"])
        if "password" in data:
            try:
                validate_password(data["password"], candidate)
            except DjangoValidationError as error:
                raise ValidationError({"password": error.messages}) from error
        duplicate = Staff.objects.filter(username__iexact=data["login"])
        if self.instance:
            duplicate = duplicate.exclude(pk=self.instance.pk)
        if duplicate.exists():
            raise Conflict("This login already exists.")
        return data


@api_view(["GET", "POST"])
def accounts(request):
    administrator(request.user)
    if request.method == "GET":
        return Response([staff_data(row) for row in Staff.objects.order_by("full_name", "pk")])
    with transaction.atomic():
        form = StaffInput(data=request.data)
        form.is_valid(raise_exception=True)
        data = form.validated_data
        user = Staff()
        apply_fields(user, data)
        try:
            with transaction.atomic():
                user.save()
        except IntegrityError as error:
            raise Conflict("This login already exists.") from error
        AuditEvent.objects.create(actor=request.user, action="staff.create", target=f"staff:{user.pk}",
                                  reason=data["reason"], after=staff_data(user))
    return Response(staff_data(user), status=201)


def apply_fields(user, data):
    user.username = data["login"]
    user.email = data["login"]
    user.full_name = data["full_name"]
    user.role = data["role"]
    user.shop = data["shop_id"]
    user.supplier = data["supplier_id"]
    user.is_active = data["is_active"]
    # Application admins do not automatically get Django superuser privileges.
    if user.role != "admin":
        user.is_staff = user.is_superuser = False
    if "password" in data:
        user.set_password(data["password"])


@api_view(["PUT"])
@transaction.atomic
def account(request, staff_id):
    administrator(request.user)
    user = get_object_or_404(Staff.objects.select_for_update(), pk=staff_id)
    form = StaffInput(instance=user, data=request.data)
    form.is_valid(raise_exception=True)
    data = form.validated_data
    if data["version"] != user.access_version:
        raise Conflict("This account changed. Reload it before saving.")
    if user.pk == request.user.pk:
        raise Conflict("Use your profile to edit yourself. Another administrator must change your access.")
    if user.role == "admin" and user.is_active and (data["role"] != "admin" or not data["is_active"]):
        if not Staff.objects.filter(role="admin", is_active=True).exclude(pk=user.pk).exists():
            raise Conflict("Keep at least one active administrator.")
    before = staff_data(user)
    apply_fields(user, data)
    user.access_version += 1
    try:
        with transaction.atomic():
            user.save()
    except IntegrityError as error:
        raise Conflict("This login already exists.") from error
    AuditEvent.objects.create(
        actor=request.user, action="staff.update", target=f"staff:{user.pk}", reason=data["reason"],
        before=before, after={**staff_data(user), "password_changed": "password" in data},
    )
    return Response(staff_data(user))


@api_view(["GET"])
def audit(request):
    administrator(request.user)
    try:
        before_id = int(request.query_params.get("before", "0"))
    except ValueError:
        raise ValidationError("Invalid audit cursor.")
    rows = AuditEvent.objects.select_related("actor").order_by("-pk")
    if before_id:
        rows = rows.filter(pk__lt=before_id)
    page = list(rows[:101])
    return Response({"items": [dict(id=row.pk, actor=row.actor.full_name, action=row.action,
        target=row.target, reason=row.reason, before=row.before, after=row.after,
        created_at=row.created_at) for row in page[:100]],
        "next": page[99].pk if len(page) > 100 else None})
