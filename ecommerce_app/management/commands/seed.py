from django.core.management.base import BaseCommand
from ecommerce_app.models import Category, Product, Order, OrderItem

class Command(BaseCommand):
    help = "Insert sample categories, products, and orders"

    def handle(self, *args, **kwargs):
        Category.objects.all().delete()
        Product.objects.all().delete()
        Order.objects.all().delete()

        electronics = Category.objects.create(name="Electronics")
        clothing = Category.objects.create(name="Clothing")

        p1 = Product.objects.create(name="Laptop", price=75000, description="High performance laptop", in_stock=True, category=electronics)
        p2 = Product.objects.create(name="Headphones", price=2500, description="Noise cancelling", in_stock=True, category=electronics)
        p3 = Product.objects.create(name="Smartphone", price=30000, description="Latest model", in_stock=False, category=electronics)
        p4 = Product.objects.create(name="T-Shirt", price=500, description="Cotton t-shirt", in_stock=True, category=clothing)
        p5 = Product.objects.create(name="Jeans", price=1200, description="Blue denim", in_stock=True, category=clothing)
        p6 = Product.objects.create(name="Jacket", price=3000, description="Winter jacket", in_stock=True, category=clothing)

        order1 = Order.objects.create()
        OrderItem.objects.create(order=order1, product=p1, quantity=1)
        OrderItem.objects.create(order=order1, product=p2, quantity=2)

        order2 = Order.objects.create()
        OrderItem.objects.create(order=order2, product=p4, quantity=3)
        OrderItem.objects.create(order=order2, product=p5, quantity=1)

        self.stdout.write(self.style.SUCCESS("Sample data inserted successfully!"))
