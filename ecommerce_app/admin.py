from django.contrib import admin
from .models import Category, Product, Order, OrderItem

class ProductAdmin(admin.ModelAdmin):
    list_display = ("name", "price", "in_stock", "category")
    list_filter = ("in_stock", "category")
    search_fields = ("name", "description")


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 1


class OrderAdmin(admin.ModelAdmin):
    list_display = ("id", "created_at")
    inlines = [OrderItemInline]


admin.site.register(Category)
admin.site.register(Product, ProductAdmin)
admin.site.register(Order, OrderAdmin)
