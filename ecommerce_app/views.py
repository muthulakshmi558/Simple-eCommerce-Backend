from django.shortcuts import render
from .models import Product, Order

def home(request):
    products = Product.objects.all()
    orders = Order.objects.all()
    return render(request, "ecommerce_app/home.html", {
        "products": products,
        "orders": orders
    })
