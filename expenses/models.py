from django.db import models
from django.utils import timezone

class Expense(models.Model):
    class Category(models.TextChoices):
        FOOD = "food", "Food"
        TRAVEL = "travel", "Travel"
        BILLS = "bills", "Bills"
        OTHER = "other", "Other"

    title = models.CharField(max_length=100)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    date = models.DateField(default=timezone.localdate)
    category = models.CharField(
        max_length=20, choices=Category.choices, default=Category.OTHER
    )

    def __str__(self):
        return f"{self.title} - ₹{self.amount}"