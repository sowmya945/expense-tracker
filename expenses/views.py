from django.db.models import Sum
from django.shortcuts import render
from .models import Expense

def expense_list(request):
    expenses = Expense.objects.order_by("-date", "-id")
    total = expenses.aggregate(total=Sum("amount"))["total"] or 0
    return render(request, "expenses/list.html",
                  {"expenses": expenses, "total": total})