from django.test import TestCase
from django.urls import reverse
from .models import Expense

class CategoryTests(TestCase):
    def test_add_expense_saves_category(self):
        self.client.post(reverse("add_expense"), {
            "title": "Lunch",
            "amount": "120",
            "date": "2026-12-15",
            "category": "food",
        })
        expense = Expense.objects.get()
        self.assertEqual(expense.category, "food")

    def test_list_shows_category(self):
        Expense.objects.create(title="Bus", amount=50, category="travel")
        response = self.client.get(reverse("expense_list"))
        self.assertContains(response, "(Travel)")
