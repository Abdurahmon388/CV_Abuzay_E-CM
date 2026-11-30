from django.contrib import admin
from .models import Order, OrderItem

class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'full_name', 'phone', 'shipping_method', 'payment_method', 'total_amount', 'status', 'created_at')
    list_filter = ('status', 'payment_method')
    list_editable = ('status',)
    inlines = [OrderItemInline]
