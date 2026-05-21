from django.urls import path
from . import views

urlpatterns = [
    path('', views.seller_list, name='seller_list'),
    path('add/', views.seller_add, name='seller_add'),
    path('<int:pk>/edit/', views.seller_edit, name='seller_edit'),
    path('<int:pk>/delete/', views.seller_delete, name='seller_delete'),
    path('<int:pk>/detail/', views.seller_detail, name='seller_detail'),
]
