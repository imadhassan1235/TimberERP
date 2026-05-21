"""
Main URL Configuration
======================
This file connects all app URLs together.
Think of it as a phone directory - each path leads to an app.
"""

from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView

urlpatterns = [
    # Django admin panel (built-in)
    path('admin/', admin.site.urls),

    # Authentication (login/logout)
    path('auth/', include('authentication.urls')),

    # Dashboard (home after login)
    path('dashboard/', include('authentication.dashboard_urls')),

    # Sellers module
    path('sellers/', include('sellers.urls')),

    # Buyers module
    path('buyers/', include('buyers.urls')),

    # Workers module
    path('workers/', include('workers.urls')),

    # Purchases module
    path('purchases/', include('purchases.urls')),

    # Sales module
    path('sales/', include('sales.urls')),

    # Expenses module
    path('expenses/', include('expenses.urls')),

    # Khata/Ledger module
    path('khata/', include('khata.urls')),

    # Root URL redirects to dashboard
    path('', RedirectView.as_view(url='/dashboard/', permanent=False)),
]
