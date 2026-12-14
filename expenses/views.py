from django.db.models import Sum
from django.shortcuts import redirect, render

from .forms import ExpenseForm
from .models import Expense


def expense_list(request):
    expenses = Expense.objects.order_by("-date", "-id")
    total = expenses.aggregate(total=Sum("amount"))["total"] or 0
    return render(request, "expenses/list.html",
                  {"expenses": expenses, "total": total})


def add_expense(request):
    form = ExpenseForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect("expense_list")
    return render(request, "expenses/form.html", {"form": form})