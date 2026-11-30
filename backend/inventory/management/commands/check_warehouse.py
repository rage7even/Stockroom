from django.core.management.base import BaseCommand, CommandError
from django.db.models import Sum
from inventory.models import Product, Staff, StockMovement
from inventory.services import available


class Command(BaseCommand):
    help = "Check physical/reservation ledgers and optionally production accounts. Never changes data."

    def add_arguments(self, parser):
        parser.add_argument("--production", action="store_true")

    def handle(self, *args, **options):
        problems = []
        ledger = {row["product_id"]: row for row in StockMovement.objects.values("product_id").annotate(
            physical=Sum("physical_delta"), reserved=Sum("reserved_delta"))}
        for product in Product.objects.all():
            row = ledger.get(product.pk, {"physical": 0, "reserved": 0})
            free = available(product)
            if row["physical"] != product.qty_in_stock:
                problems.append(f"{product.pk}: physical ledger does not match shelf stock")
            if row["reserved"] != product.qty_in_stock - free or free < 0:
                problems.append(f"{product.pk}: reservation invariant failed")
        if options["production"]:
            if not Staff.objects.filter(is_active=True, role="admin").exists():
                problems.append("Create an active application administrator before serving requests")
            for staff in Staff.objects.filter(is_active=True):
                if staff.check_password("Stockroom2026!"):
                    problems.append(f"Account {staff.pk} still uses the public demo password")
        if problems:
            raise CommandError("\n".join(problems))
        self.stdout.write(self.style.SUCCESS("Warehouse invariants passed."))
