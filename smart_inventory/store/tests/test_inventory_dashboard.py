
from decimal import Decimal

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from store.models import Product, StockMovement


class InventoryDashboardTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        user_model = get_user_model()

        cls.staff_user = user_model.objects.create_user(
            username="dashboard_staff",
            password="testpass123",
            is_staff=True,
        )

        cls.normal_user = user_model.objects.create_user(
            username="dashboard_customer",
            password="testpass123",
        )

        cls.low_stock = Product.objects.create(
            name="Low Stock Keyboard",
            author="Test Author",
            price=Decimal("20.00"),
            stock=3,
            digital=True,
            is_active=True,
        )

        cls.out_of_stock = Product.objects.create(
            name="Out of Stock Mouse",
            author="Test Author",
            price=Decimal("15.00"),
            stock=0,
            digital=True,
            is_active=True,
        )

        cls.available = Product.objects.create(
            name="Available Monitor",
            author="Test Author",
            price=Decimal("150.00"),
            stock=12,
            digital=True,
            is_active=True,
        )

        cls.inactive = Product.objects.create(
            name="Inactive Product",
            author="Test Author",
            price=Decimal("10.00"),
            stock=0,
            digital=True,
            is_active=False,
        )

        cls.movement = StockMovement.objects.create(
            product=cls.low_stock,
            reason=StockMovement.Reason.SALE,
            quantity_change=-2,
            stock_before=5,
            stock_after=3,
        )

    def setUp(self):
        self.url = reverse("store:inventory_report")
        self.client.force_login(self.staff_user)

    def test_dashboard_statistics(self):
        response = self.client.get(self.url)

        self.assertEqual(response.status_code, 200)

        stats = response.context["stats"]

        self.assertEqual(stats["total_products"], 3)
        self.assertEqual(stats["total_stock"], 15)
        self.assertEqual(stats["low_stock_count"], 1)
        self.assertEqual(stats["out_of_stock_count"], 1)

    def test_low_and_out_of_stock_products(self):
        response = self.client.get(self.url)

        low_products = list(
            response.context["low_stock_products"]
        )
        out_products = list(
            response.context["out_of_stock_products"]
        )

        self.assertEqual(low_products, [self.low_stock])
        self.assertEqual(out_products, [self.out_of_stock])

        self.assertNotIn(self.inactive, out_products)

    def test_recent_stock_movements(self):
        response = self.client.get(self.url)

        movements = list(
            response.context["recent_movements"]
        )

        self.assertEqual(len(movements), 1)
        self.assertEqual(movements[0], self.movement)
        self.assertEqual(movements[0].quantity_change, -2)
        self.assertEqual(movements[0].stock_after, 3)

    def test_dashboard_template_renders(self):
        response = self.client.get(self.url)

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(
            response,
            "admin/inventory_report.html",
        )

        self.assertContains(
            response,
            "StockPilot",
        )

        self.assertContains(
            response,
            "Low Stock Keyboard",
        )

    def test_non_staff_cannot_access_dashboard(self):
        self.client.force_login(self.normal_user)

        response = self.client.get(self.url)

        self.assertEqual(response.status_code, 302)
        self.assertIn(
            reverse("admin:login"),
            response.url,
        )

    def test_anonymous_user_cannot_access_dashboard(self):
        self.client.logout()

        response = self.client.get(self.url)

        self.assertEqual(response.status_code, 302)
        self.assertIn(
            reverse("admin:login"),
            response.url,
        )

    def test_empty_inventory(self):
        StockMovement.objects.all().delete()
        Product.objects.all().delete()

        response = self.client.get(self.url)

        self.assertEqual(response.status_code, 200)

        stats = response.context["stats"]

        self.assertEqual(stats["total_products"], 0)
        self.assertEqual(stats["total_stock"], 0)
        self.assertEqual(stats["low_stock_count"], 0)
        self.assertEqual(stats["out_of_stock_count"], 0)

        self.assertContains(
            response,
            "Няма продукти с ниска наличност.",
        )

        self.assertContains(
            response,
            "Все още няма складови движения.",
        )
