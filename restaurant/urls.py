from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.restaurant_dashboard, name='restaurant_dashboard'),
    path('menu/manage/', views.manage_menu, name='manage_menu'),
    # etc.
]
