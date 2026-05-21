from django.urls import path
from . import views

urlpatterns = [
    path('', views.buyer_list, name='buyer_list'),
    path('add/', views.buyer_add, name='buyer_add'),
    path('<int:pk>/edit/', views.buyer_edit, name='buyer_edit'),
    path('<int:pk>/delete/', views.buyer_delete, name='buyer_delete'),
    path('<int:pk>/detail/', views.buyer_detail, name='buyer_detail'),
]
