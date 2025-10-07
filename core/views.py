from django.shortcuts import render, get_object_or_404, redirect
from .models import Category, MenuItem
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login

def menu_view(request):
    categories = Category.objects.prefetch_related('items').all()
    return render(request, 'core/menu.html', {'categories': categories})

def menu_item_detail(request, item_id):
    item = get_object_or_404(MenuItem, id=item_id)
    return render(request, 'core/menu_item_detail.html', {'item': item})


def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)  # Auto-login after registration
            return redirect('menu')  # or redirect to dashboard
    else:
        form = UserCreationForm()
    return render(request, 'accounts/register.html', {'form': form})
