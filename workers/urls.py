from django.urls import path
from . import views

urlpatterns = [
    path('', views.worker_list, name='worker_list'),
    path('add/', views.worker_add, name='worker_add'),
    path('<int:pk>/edit/', views.worker_edit, name='worker_edit'),
    path('<int:pk>/delete/', views.worker_delete, name='worker_delete'),
]
