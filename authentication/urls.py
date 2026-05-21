"""
Authentication URL Patterns
============================
Maps URL paths to view functions for login/logout.
"""

from django.urls import path
from . import views

urlpatterns = [
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
]
