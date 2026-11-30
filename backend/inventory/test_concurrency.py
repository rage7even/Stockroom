from concurrent.futures import ThreadPoolExecutor
from uuid import uuid4
from django.db import connection, connections
from django.test import TransactionTestCase
from rest_framework.test import APIClient
from .models import Customer, Product, Staff, StockMovement
from .services import available, record


class ConcurrentWarehouseTests(TransactionTestCase):
    """Independent DB connections compete for the same stock, not mocked locks."""
    def _fixture_teardown(self):
        # Django flush deletes rows; suspend delete guards only during test cleanup.
        with connection.cursor() as cursor:
            cursor.execute("SELECT name, sql FROM sqlite_master WHERE type='trigger' AND name IN ('history_no_delete', 'audit_no_delete')")
            triggers = cursor.fetchall()
            for name, _ in triggers:
                cursor.execute(f'DROP TRIGGER "{name}"')
        try:
            super()._fixture_teardown()
        finally:
            with connection.cursor() as cursor:
                for _, sql in triggers:
                    cursor.execute(sql)

    def setUp(self):
        self.staff = Staff.objects.create(username="worker@example.com", role="manager")
        self.customer = Customer.objects.create(shop_name="Concurrent store")
        self.product = Product.objects.create(sku="CONCURRENT", price_kzt=100, qty_in_stock=10)
        record(self.product, self.staff, "delivery_in", 10, 0, "Opening balance")

    def post(self, path, payload):
        api = APIClient()
        api.force_authenticate(self.staff)
        try:
            return api.post(path, payload, format="json").status_code
        finally:
            connections.close_all()

    def test_competing_orders_cannot_oversell(self):
        payloads = [{"request_id": str(uuid4()), "customer_id": self.customer.pk, "channel": "website",
                     "lines": [{"sku": self.product.pk, "qty": 7}]} for _ in range(2)]
        with ThreadPoolExecutor(max_workers=2) as workers:
            results = list(workers.map(lambda p: self.post("/api/orders", p), payloads))
        for index, status in enumerate(results):
            if status == 503:
                results[index] = self.post("/api/orders", payloads[index])
        self.assertEqual(sorted(results), [201, 409])
        self.product.refresh_from_db()
        self.assertEqual((self.product.qty_in_stock, available(self.product)), (10, 3))

    def test_parallel_receipt_retries_do_not_lose_or_duplicate_stock(self):
        body = {"request_id": str(uuid4()), "sku": self.product.pk, "quantity": 2,
                "source": "manual", "note": "One physical delivery"}
        with ThreadPoolExecutor(max_workers=4) as workers:
            results = list(workers.map(lambda _: self.post("/api/stock/receive", body), range(4)))
        self.assertTrue(all(status in (200, 503) for status in results), results)
        self.assertEqual(self.post("/api/stock/receive", body), 200)
        self.product.refresh_from_db()
        self.assertEqual(self.product.qty_in_stock, 12)
        self.assertEqual(StockMovement.objects.filter(note=body["note"]).count(), 1)
