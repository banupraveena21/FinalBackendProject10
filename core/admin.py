from django.contrib import admin
from .models import UserProfile  # replace with your actual models
from .models import Category, MenuItem  # import models you have

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'phone_number', 'address']  # customize as per model fields
    search_fields = ['user__username', 'phone_number']

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'description']
    search_fields = ['name']

@admin.register(MenuItem)
class MenuItemAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'price']
    search_fields = ['name', 'category__name']
