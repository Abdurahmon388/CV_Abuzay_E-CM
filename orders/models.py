from django.db import models
from django.conf import settings
from store.models import Product, ProductVariant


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
    shipping_method = models.CharField(max_length=60, default="Kuryer orqali (24 soat ichida)")
    payment_method = models.CharField(max_length=50, default="Uzcard / Humo")
    promo_applied = models.CharField(max_length=30, blank=True)
    total_amount = models.DecimalField(max_digits=14, decimal_places=0, default=0)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='new')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Order #{self.id} - {self.full_name}"


class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    variant = models.ForeignKey(ProductVariant, on_delete=models.SET_NULL, null=True, blank=True)
    quantity = models.PositiveIntegerField(default=1)
    price = models.DecimalField(max_digits=12, decimal_places=0)
