from io import StringIO
from unittest.mock import patch
from uuid import uuid4
from django.core.cache import cache
from django.core.management import call_command
from django.core.management.base import CommandError
from django.db import OperationalError
from django.test import TestCase, override_settings
from rest_framework.test import APIClient
from .models import AuditEvent, Customer, OperationReceipt, Product, Staff, StockCount, StockMovement
from . import services


@override_settings(PASSWORD_HASHERS=["django.contrib.auth.hashers.MD5PasswordHasher"])
class WarehouseTests(TestCase):
    def setUp(self):
        cache.clear()
        self.admin = Staff.objects.create_user(username="admin@example.com", password="Secure-42-Initial!", role="admin", full_name="Admin")
        self.manager = Staff.objects.create_user(username="manager@example.com", password="Secure-42-Initial!", role="manager", full_name="Manager")
        self.customer = Customer.objects.create(shop_name="Store")
        self.product = Product.objects.create(sku="AAA-TEST-BLK", product_name="Test item", price_kzt=1500, qty_in_stock=10)
        services.record(self.product, self.admin, "delivery_in", 10, 0, "Initial verified stock")
        self.api = APIClient()
        self.api.force_authenticate(self.admin)

    def staff_payload(self, **changes):
        return dict(login="new@example.com", full_name="New employee", role="manager", password="Unique-58-Secret!", reason="New warehouse employee", **changes)

    def edit_payload(self, user, **changes):
        return {"login": user.username, "full_name": user.full_name, "role": user.role,
                "is_active": user.is_active, "version": user.access_version, "reason": "Access review", **changes}

    def test_create_staff_and_never_expose_password(self):
        result = self.api.post("/api/staff", self.staff_payload(), format="json")
        self.assertEqual(result.status_code, 201, result.data)
        user = Staff.objects.get(pk=result.data["id"])
        self.assertTrue(user.check_password("Unique-58-Secret!"))
        self.assertFalse(user.is_superuser)
        self.assertNotIn("password", str(AuditEvent.objects.get().after))
        self.assertNotIn("password", str(self.api.get("/api/staff").data))

    def test_admin_role_does_not_grant_django_superuser(self):
        body = self.staff_payload()
        body["role"] = "admin"
        result = self.api.post("/api/staff", body, format="json")
        self.assertEqual(result.status_code, 201)
        user = Staff.objects.get(pk=result.data["id"])
        self.assertFalse(user.is_staff or user.is_superuser)

    def test_non_admin_roles_cannot_manage_staff_or_read_audit(self):
        for role in ("manager", "sales", "tech_support"):
            self.manager.role = role
            self.manager.save()
            self.api.force_authenticate(self.manager)
            self.assertEqual(self.api.get("/api/staff").status_code, 403)
            self.assertEqual(self.api.get("/api/audit").status_code, 403)
            self.assertEqual(self.api.post("/api/staff", self.staff_payload(), format="json").status_code, 403)

    def test_duplicate_login_and_privilege_injection_rejected(self):
        body = self.staff_payload()
        body["login"] = "ADMIN@example.com"
        self.assertEqual(self.api.post("/api/staff", body, format="json").status_code, 409)
        self.assertEqual(self.api.post("/api/staff", self.staff_payload(is_superuser=True), format="json").status_code, 400)

    def test_invalid_bindings_and_passwords(self):
        body = self.staff_payload()
        body["password"] = "12345"
        self.assertEqual(self.api.post("/api/staff", body, format="json").status_code, 400)
        body = self.staff_payload()
        body["role"] = "supplier"
        self.assertEqual(self.api.post("/api/staff", body, format="json").status_code, 400)
        self.assertEqual(self.api.post("/api/staff", self.staff_payload(shop_id=self.customer.pk), format="json").status_code, 400)

    def test_deactivation_ends_session_and_preserves_actor(self):
        session = APIClient()
        session.force_login(self.manager)
        payload = self.edit_payload(self.manager, is_active=False)
        self.assertEqual(self.api.put(f"/api/staff/{self.manager.pk}", payload, format="json").status_code, 200)
        self.assertEqual(session.get("/api/auth/me").status_code, 403)
        self.assertTrue(Staff.objects.filter(pk=self.manager.pk).exists())
        self.assertEqual(self.api.delete(f"/api/staff/{self.manager.pk}").status_code, 405)

    def test_role_change_ends_old_session_even_after_reactivation(self):
        session = APIClient()
        session.force_login(self.manager)
        payload = self.edit_payload(self.manager, role="sales")
        self.assertEqual(self.api.put(f"/api/staff/{self.manager.pk}", payload, format="json").status_code, 200)
        self.assertEqual(session.get("/api/auth/me").status_code, 403)

    def test_self_lockout_and_stale_edits_prevented(self):
        self.assertEqual(self.api.put(f"/api/staff/{self.admin.pk}", self.edit_payload(self.admin, is_active=False), format="json").status_code, 409)
        body = self.edit_payload(self.manager)
        self.assertEqual(self.api.put(f"/api/staff/{self.manager.pk}", body, format="json").status_code, 200)
        self.assertEqual(self.api.put(f"/api/staff/{self.manager.pk}", body, format="json").status_code, 409)

    def test_account_audit_failure_rolls_back(self):
        with patch("inventory.staff_management.AuditEvent.objects.create", side_effect=RuntimeError("Audit unavailable")):
            with self.assertRaises(RuntimeError):
                self.api.post("/api/staff", self.staff_payload(), format="json")
        self.assertFalse(Staff.objects.filter(username="new@example.com").exists())

    def movement(self, **changes):
        return {"request_id": str(uuid4()), "sku": self.product.pk, "quantity": 2, "source": "manual", "note": "Delivery document 17", **changes}

    def test_receipt_retry_posts_once_and_payload_is_bound(self):
        body = self.movement()
        for _ in range(2):
            self.assertEqual(self.api.post("/api/stock/receive", body, format="json").status_code, 200)
        self.product.refresh_from_db()
        self.assertEqual(self.product.qty_in_stock, 12)
        self.assertEqual(OperationReceipt.objects.count(), 1)
        self.assertEqual(self.api.post("/api/stock/receive", {**body, "quantity": 3}, format="json").status_code, 409)
        self.api.force_authenticate(self.manager)
        self.assertEqual(self.api.post("/api/stock/receive", body, format="json").status_code, 409)

    @override_settings(STOCKROOM_REQUIRE_REQUEST_ID=True)
    def test_production_requires_request_id(self):
        body = self.movement()
        body.pop("request_id")
        self.assertEqual(self.api.post("/api/stock/receive", body, format="json").status_code, 400)
        body["request_id"] = "invalid"
        self.assertEqual(self.api.post("/api/stock/receive", body, format="json").status_code, 400)

    def test_failed_post_does_not_consume_key(self):
        body = self.movement()
        with patch("inventory.services.record", side_effect=RuntimeError("Audit unavailable")):
            with self.assertRaises(RuntimeError):
                self.api.post("/api/stock/receive", body, format="json")
        self.assertFalse(OperationReceipt.objects.exists())
        self.product.refresh_from_db()
        self.assertEqual(self.product.qty_in_stock, 10)
        self.assertEqual(self.api.post("/api/stock/receive", body, format="json").status_code, 200)

    def test_order_retry_does_not_double_reserve(self):
        body = {"request_id": str(uuid4()), "customer_id": self.customer.pk, "channel": "website", "lines": [{"sku": self.product.pk, "qty": 3}]}
        first = self.api.post("/api/orders", body, format="json")
        second = self.api.post("/api/orders", body, format="json")
        self.assertEqual((first.status_code, second.status_code), (201, 200))
        self.assertEqual(first.data, second.data)
        self.assertEqual(services.available(self.product), 7)

    def new_count(self, quantity=9):
        self.api.force_authenticate(self.manager)
        snap = self.api.get(f"/api/counts/snapshot/{self.product.pk}").data
        body = {**snap, "request_id": str(uuid4()), "counted_qty": quantity, "reason": "Cycle count A-01"}
        response = self.api.post("/api/counts", body, format="json")
        self.assertEqual(response.status_code, 201, response.data)
        return response.data["id"], body

    def review(self, count_id, status="approved"):
        return self.api.post(f"/api/counts/{count_id}/review", {"status": status, "note": "Checked physical stock"}, format="json")

    def test_count_requires_second_person_and_applies_once(self):
        count_id, body = self.new_count()
        self.assertEqual(self.api.post("/api/counts", body, format="json").status_code, 200)
        self.assertEqual(self.review(count_id).status_code, 403)
        self.api.force_authenticate(self.admin)
        self.assertEqual(self.review(count_id).status_code, 200)
        self.assertEqual(self.review(count_id).status_code, 200)
        self.product.refresh_from_db()
        self.assertEqual(self.product.qty_in_stock, 9)
        self.assertEqual(StockMovement.objects.filter(movement_type="correction").count(), 1)

    def test_zero_difference_count_is_audited_without_fake_movement(self):
        count_id, _ = self.new_count(10)
        self.api.force_authenticate(self.admin)
        self.assertEqual(self.review(count_id).status_code, 200)
        self.assertEqual(StockMovement.objects.count(), 1)
        self.assertTrue(AuditEvent.objects.filter(action="count.approved").exists())

    def test_changed_stock_blocks_approval_and_allows_rejection(self):
        count_id, _ = self.new_count()
        self.api.force_authenticate(self.admin)
        self.api.post("/api/stock/receive", self.movement(), format="json")
        self.assertEqual(self.review(count_id).status_code, 409)
        self.assertEqual(self.review(count_id, "rejected").status_code, 200)
        self.product.refresh_from_db()
        self.assertEqual(self.product.qty_in_stock, 12)

    def test_count_cannot_remove_reserved_stock(self):
        services.confirm({"customer": self.customer, "channel": "website", "note": "", "lines": [{"sku": self.product.pk, "qty": 8}]}, self.manager)
        count_id, _ = self.new_count(7)
        self.api.force_authenticate(self.admin)
        self.assertEqual(self.review(count_id).status_code, 409)
        self.assertEqual(StockCount.objects.get(pk=count_id).status, "pending")

    def test_stale_snapshot_and_duplicate_pending_count_rejected(self):
        _, body = self.new_count()
        body["request_id"] = str(uuid4())
        self.assertEqual(self.api.post("/api/counts", body, format="json").status_code, 409)
        body["movement_id"] = 0
        self.assertEqual(self.api.post("/api/counts", body, format="json").status_code, 409)

    def test_manager_must_use_count_workflow_for_corrections(self):
        self.api.force_authenticate(self.manager)
        self.assertEqual(self.api.post("/api/stock/adjust", self.movement(quantity=-1), format="json").status_code, 403)

    def test_login_throttled_without_disclosing_account(self):
        self.api.force_authenticate(None)
        for _ in range(10):
            result = self.api.post("/api/auth/login", {"login": "unknown@example.com", "password": "wrong"}, format="json")
            self.assertEqual(result.status_code, 400)
        self.assertEqual(self.api.post("/api/auth/login", {"login": "unknown@example.com", "password": "wrong"}, format="json").status_code, 429)

    def test_database_busy_returns_retryable_error(self):
        with patch("inventory.services.change_stock", side_effect=OperationalError("database is locked")):
            response = self.api.post("/api/stock/receive", self.movement(), format="json")
        self.assertEqual(response.status_code, 503)
        self.assertEqual(response["Retry-After"], "2")

    def test_health_and_reconciliation(self):
        self.assertEqual(self.client.get("/api/health").json(), {"status": "ok"})
        call_command("check_warehouse", stdout=StringIO())
        Product.objects.filter(pk=self.product.pk).update(qty_in_stock=99)
        with self.assertRaises(CommandError):
            call_command("check_warehouse", stdout=StringIO())

    def test_production_gate_rejects_public_demo_password(self):
        self.manager.set_password("Stockroom2026!")
        self.manager.save()
        with self.assertRaises(CommandError):
            call_command("check_warehouse", production=True, stdout=StringIO())

    def test_report_filters_csv_escaping_and_access(self):
        self.api.post("/api/stock/receive", self.movement(note="=UNTRUSTED()"), format="json")
        report = self.api.get("/api/movement-report?q=UNTRUSTED&type=delivery_in")
        self.assertEqual(len(report.data["items"]), 1)
        exported = self.api.get("/api/movement-report?q=UNTRUSTED&export=csv")
        self.assertEqual(exported.status_code, 200)
        self.assertIn("'=UNTRUSTED()", exported.content.decode("utf-8-sig"))
        self.assertEqual(self.api.get("/api/movement-report?since=bad").status_code, 400)
        self.manager.role = "sales"
        self.api.force_authenticate(self.manager)
        self.assertEqual(self.api.get("/api/movement-report?export=csv").status_code, 403)

    def test_report_pages_do_not_duplicate_rows(self):
        StockMovement.objects.bulk_create([StockMovement(product=self.product, staff=self.admin,
            movement_type="delivery_in", physical_delta=1, note="Page test") for _ in range(105)])
        first = self.api.get("/api/movement-report").data
        second = self.api.get(f"/api/movement-report?before={first['next']}").data
        self.assertEqual((len(first["items"]), len(second["items"])), (100, 6))
        self.assertFalse({r["movement_id"] for r in first["items"]} & {r["movement_id"] for r in second["items"]})

    def test_audit_is_read_only_and_account_mutations_require_csrf(self):
        api = APIClient(enforce_csrf_checks=True)
        api.force_login(self.admin)
        self.assertEqual(api.post("/api/staff", self.staff_payload(), format="json").status_code, 403)
        self.assertEqual(self.api.post("/api/audit", {}, format="json").status_code, 405)

    def test_admin_can_manage_issues_without_superuser(self):
        result = self.api.get("/api/issues")
        self.assertEqual(result.status_code, 200)
        self.assertTrue(result.data["can_manage"])

    @override_settings(STOCKROOM_PRODUCTION=True)
    def test_production_hides_demo_and_rejects_demo_seeds_and_passwords(self):
        self.assertFalse(self.api.get("/api/auth/csrf").data["demo_enabled"])
        for command in ("seed", "seed_week11", "seed_week12", "seed_week13"):
            with self.assertRaises(CommandError):
                call_command(command, stdout=StringIO())
        payload = self.staff_payload()
        payload["password"] = "Stockroom2026!"
        self.assertEqual(self.api.post("/api/staff", payload, format="json").status_code, 400)
