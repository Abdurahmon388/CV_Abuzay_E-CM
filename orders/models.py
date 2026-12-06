from django.db import models
from django.conf import settings
from store.models import Product


class Order(models.Model):
    STATUS_CHOICES = [
        ('new', 'Yangi buyurtma'),
        ('processing', 'Tayyorlanmoqda'),
        ('shipping', 'Yetkazib berilmoqda'),
        ('delivered', 'Yetkazib berildi'),
    ]
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True)
    full_name = models.CharField(max_length=150)
    phone = models.CharField(max_length=30)
    address = models.TextField()
    payment_method = models.CharField(max_length=50, default="Uzcard / Humo")
    total_amount = models.DecimalField(max_digits=14, decimal_places=0, default=0)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='new')
    created_at = models.DateTimeField(auto_now_add=True)


class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    price = models.DecimalField(max_digits=12, decimal_places=0)
