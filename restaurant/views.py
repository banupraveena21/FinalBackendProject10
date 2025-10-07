from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Restaurant, RestaurantMenuItem
from core.models import MenuItem
from .forms import RestaurantMenuItemForm  # assume you create this

@login_required
def restaurant_dashboard(request):
    restaurant = Restaurant.objects.get(user=request.user)
    menu_items = restaurant.menu_items.select_related('menu_item').all()
    return render(request, 'restaurant/dashboard.html', {'restaurant': restaurant, 'menu_items': menu_items})

@login_required
def manage_menu(request):
    restaurant = Restaurant.objects.get(user=request.user)
    if request.method == 'POST':
        form = RestaurantMenuItemForm(request.POST)
        if form.is_valid():
            rm = form.save(commit=False)
            rm.restaurant = restaurant
            rm.save()
            return redirect('restaurant_dashboard')
    else:
        form = RestaurantMenuItemForm()
    return render(request, 'restaurant/manage_menu.html', {'form': form})
