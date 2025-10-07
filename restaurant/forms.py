from django import forms
from .models import RestaurantMenuItem

class RestaurantMenuItemForm(forms.ModelForm):
    class Meta:
        model = RestaurantMenuItem
        fields = ['menu_item']
