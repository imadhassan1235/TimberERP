"""
Authentication Views
====================
Handles login, logout, and dashboard.
Views are Python functions that receive a request and return a response (webpage).
"""

from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages

# Import models from other apps to show dashboard counts
from sellers.models import Seller
from buyers.models import Buyer
from workers.models import Worker
from purchases.models import Purchase
from sales.models import Sale
from expenses.models import Expense


def login_view(request):
    """
    Login Page View
    ---------------
    GET  → shows the login form
    POST → processes login credentials
    """
    # If user is already logged in, send them to dashboard
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        # Django's authenticate checks username & password against database
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)  # Creates a session for the user
            messages.success(request, f'Welcome back, {user.username}!')
            return redirect('dashboard')
        else:
            messages.error(request, 'Invalid username or password.')

    return render(request, 'authentication/login.html')


def logout_view(request):
    """Logs out the user and redirects to login page."""
    logout(request)
    messages.info(request, 'You have been logged out.')
    return redirect('login')


@login_required  # This decorator ensures only logged-in users can see the dashboard
def dashboard_view(request):
    """
    Dashboard View
    --------------
    Shows summary statistics of the entire business.
    @login_required redirects to login page if user is not authenticated.
    """

    # Count records from each module
    context = {
        'total_sellers': Seller.objects.count(),
        'total_buyers': Buyer.objects.count(),
        'total_workers': Worker.objects.count(),
        'total_purchases': Purchase.objects.count(),
        'total_sales': Sale.objects.count(),
        'total_expenses': Expense.objects.count(),

        # Financial summaries
        'total_purchase_amount': sum(p.total_amount for p in Purchase.objects.all()),
        'total_sales_amount': sum(s.total_bill for s in Sale.objects.all()),
        'total_expense_amount': sum(e.amount for e in Expense.objects.all()),

        # Recent records for quick view
        'recent_purchases': Purchase.objects.order_by('-date')[:5],
        'recent_sales': Sale.objects.order_by('-date')[:5],
        'recent_expenses': Expense.objects.order_by('-date')[:5],
    }

    return render(request, 'dashboard/dashboard.html', context)
