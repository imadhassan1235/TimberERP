from django.urls import path
from . import views

urlpatterns = [
    path('', views.khata_home, name='khata_home'),
    path('seller/add/', views.seller_khata_add, name='seller_khata_add'),
    path('buyer/add/', views.buyer_khata_add, name='buyer_khata_add'),
    path('worker/add/', views.worker_khata_add, name='worker_khata_add'),
]
