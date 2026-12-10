
from decimal import Decimal

from django.conf import settings
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from store.models import Product, StockMovement

DEMO_PRODUCTS = [
    ("DEMO-SP-001", "Python Backend Handbook", "Alex Morgan", "29.90", 18),
    ("DEMO-SP-002", "Django Development Guide", "Daniel Brooks", "34.90", 12),
    ("DEMO-SP-003", "PostgreSQL Essentials", "Sarah Wilson", "39.90", 5),
    ("DEMO-SP-004", "Docker for Developers", "James Carter", "32.50", 3),
    ("DEMO-SP-005", "Git and GitHub Workflow", "Emily Clark", "24.90", 1),
    ("DEMO-SP-006", "REST API Design", "Michael Reed", "37.90", 0),
    ("DEMO-SP-007", "Software Testing Basics", "Anna Scott", "27.50", 0),
    ("DEMO-SP-008", "Clean Architecture Notes", "Robert Hill", "42.00", 22),
    ("DEMO-SP-009", "Web Security Fundamentals", "Laura White", "45.00", 7),
    ("DEMO-SP-010", "Deployment and DevOps", "Chris Evans", "35.90", 4),
]


class Command(BaseCommand):
    help = "Create demo products for StockPilot."

    def add_arguments(self, parser):
        parser.add_argument(
            "--allow-production-demo",
            action="store_true",
            help="Allow seeding an isolated production demo environment.",
        )

    @transaction.atomic
    def handle(self, *args, **options):
        if not settings.DEBUG and not options["allow_production_demo"]:
            raise CommandError(
                "Demo seeding is disabled when DEBUG=False. "
                "Use --allow-production-demo only for a dedicated demo."
            )

        created_count = 0
        skipped_count = 0

        for sku, name, author, price, stock in DEMO_PRODUCTS:
            product, created = Product.objects.get_or_create(
                sku=sku,
                defaults={
                    "name": name,
                    "author": author,
                    "price": Decimal(price),
                    "stock": stock,
                    "digital": False,
                    "is_active": True,
                    "description": (
                        f"Demo book: {name}. "
                        "Sample product for the StockPilot inventory system."
                    ),
                    "publication_year": 2025,
                },
            )

            if not created:
                skipped_count += 1
                continue

            created_count += 1

            # Record the initial inventory as an opening adjustment.
            if stock > 0:
                StockMovement.objects.create(
                    product=product,
                    reason=StockMovement.Reason.ADJUSTMENT,
                    quantity_change=stock,
                    stock_before=0,
                    stock_after=stock,
                )

        self.stdout.write(
            self.style.SUCCESS(
                f"Created: {created_count} demo products. "
                f"Skipped existing: {skipped_count}."
            )
        )
