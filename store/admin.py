from django.contrib import admin
from django.utils.html import format_html
from .models import Product


def format_price_in_rands(price):
    """Format price with R symbol and 2 decimal places."""
    return f'R{price:,.2f}'


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    """
    Admin configuration for Product model.
    """
    list_display = ['name', 'formatted_price', 'stock_quantity', 'created_at']
    list_filter = ['created_at', 'stock_quantity']
    search_fields = ['name', 'description']
    readonly_fields = ['created_at', 'updated_at', 'formatted_price_field']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'description')
        }),
        ('Pricing and Inventory', {
            'fields': ('price', 'formatted_price_field', 'stock_quantity')
        }),
        ('Media', {
            'fields': ('image',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def formatted_price(self, obj):
        return format_price_in_rands(obj.price)
    formatted_price.short_description = 'Price (R)'
    formatted_price.admin_order_field = 'price'
    
    def formatted_price_field(self, obj):
        return format_price_in_rands(obj.price)
    formatted_price_field.short_description = 'Current Price'
