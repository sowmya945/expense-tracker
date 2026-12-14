from django.db.models import Sum
from django.shortcuts import get_object_or_404, redirect, render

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

def edit_expense(request, pk):
    expense = get_object_or_404(Expense, pk=pk)
    form = ExpenseForm(request.POST or None, instance=expense)
    if form.is_valid():
        form.save()
        return redirect("expense_list")
    return render(request, "expenses/form.html",
                  {"form": form, "expense": expense})

def delete_expense(request, pk):
    expense = get_object_or_404(Expense, pk=pk)
    if request.method == "POST":
        expense.delete()
        return redirect("expense_list")
    return render(request, "expenses/delete.html", {"expense": expense})