from django.urls import path
from . import views

app_name= 'orders'

urlpatterns = [
    path('add-to-cart/<int:item_id>/', views.add_to_cart, name= 'add_to_cart'),
    path('remove-from-cart/<int:item_id>/', views.remove_from_cart, name='remove_from_cart'),
    path('cart/', views.cart_view, name='cart'),
    path('checkout/', views.checkout_view, name='checkout'),
    path('order/confirm/', views.order_confirmation, name='order_confirmation'),
]
