from django.contrib import admin

from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser
from app import models

@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    list_display = ('id','username', 'email', 'role', 'phone_number', 'Address', 'is_staff', 'is_active')
    list_filter = ('role', 'is_staff', 'is_active')

    fieldsets = (
        (None, {'fields': ('username', 'password')}),
        ('Personal Info', {
            'fields': ('first_name', 'last_name', 'email', 'phone_number', 'Address')
        }),
        ('Role & Permissions', {
            'fields': ('role', 'is_staff', 'is_active', 'is_superuser', 'groups', 'user_permissions')
        }),
        ('Important Dates', {'fields': ('last_login', 'date_joined')}),
    )

    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': (
                'username', 'email', 'role', 'phone_number', 'Address',
                'password1', 'password2', 'is_staff', 'is_active'
            )}
        ),
    )

    search_fields = ('username', 'email', 'phone_number')
    ordering = ('username',)

@admin.register(models.Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'shopkeeper', 'name')
    search_fields = ('name', 'shopkeeper__username')
    list_filter = ('shopkeeper',)

# Item admin
@admin.register(models.Item)
class ItemAdmin(admin.ModelAdmin):
    list_display = ('id', 'category', 'product_name', 'quantity', 'price','description')
    search_fields = ('product_name', 'category__name')
    list_filter = ('category',)

# Cart admin
@admin.register(models.Cart)
class CartAdmin(admin.ModelAdmin):
    list_display = ('id', 'customer', 'item', 'quantity')
    search_fields = ('customer__username', 'item__product_name')
    list_filter = ('customer',)

# Order admin
@admin.register(models.Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'customer', 'payment', 'status')
    search_fields = ('customer__username',)
    list_filter = ('status', 'customer')

# OrderItem admin
@admin.register(models.OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
    list_display = ('id', 'order', 'item', 'quantity')
    search_fields = ('order__id', 'item__product_name')
    list_filter = ('order',)
