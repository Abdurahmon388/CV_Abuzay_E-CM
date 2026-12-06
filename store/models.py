import urllib.parse
from django.db import models
from django.conf import settings
from django.utils.text import slugify


class Category(models.Model):
    name = models.CharField(max_length=120, unique=True)
    name_ru = models.CharField(max_length=120, blank=True)
    name_en = models.CharField(max_length=120, blank=True)
    name_ar = models.CharField(max_length=120, blank=True)
    icon = models.CharField(max_length=50, default="smartphone")
    slug = models.SlugField(max_length=140, unique=True, blank=True)

    class Meta:
        verbose_name = "Kategoriya"
        verbose_name_plural = "Kategoriyalar"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class Product(models.Model):
    vendor = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='products', null=True, blank=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='products')
    name = models.CharField(max_length=200)
    name_ru = models.CharField(max_length=200, blank=True)
    name_en = models.CharField(max_length=200, blank=True)
    name_ar = models.CharField(max_length=200, blank=True)
    slug = models.SlugField(max_length=220, unique=True, blank=True)
    brand = models.CharField(max_length=100, default="Apple")
    sku_code = models.CharField(max_length=40, default="ABZ-2026")
    warranty_info = models.CharField(max_length=100, default="12 oy rasmiy kafolat")
    description = models.TextField()
    description_ru = models.TextField(blank=True)
    description_en = models.TextField(blank=True)
    description_ar = models.TextField(blank=True)
    material_info = models.CharField(max_length=220, default="Original flagman texnika")
    specs_json = models.JSONField(default=dict, blank=True)
    base_price = models.DecimalField(max_digits=12, decimal_places=0)
    old_price = models.DecimalField(max_digits=12, decimal_places=0, null=True, blank=True)
    monthly_installment = models.DecimalField(max_digits=12, decimal_places=0, default=150000)
    image_url = models.URLField(blank=True)
    image = models.ImageField(upload_to='products/', blank=True, null=True)
    is_featured = models.BooleanField(default=False)
    views_count = models.PositiveIntegerField(default=240)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        if self.base_price:
            self.monthly_installment = int(self.base_price) // 12
        super().save(*args, **kwargs)

    @property
    def fallback_svg(self):
        title = urllib.parse.quote(self.brand.upper())
        sub = urllib.parse.quote(self.name[:24])
        svg = (
            f"<svg xmlns='http://www.w3.org/2000/svg' width='600' height='600' viewBox='0 0 600 600'>"
            f"<rect width='600' height='600' fill='#070a10'/>"
            f"<rect x='120' y='130' width='360' height='240' rx='36' fill='#d97706' fill-opacity='0.12' stroke='#f59e0b' stroke-width='3'/>"
            f"<text x='300' y='265' fill='#fbbf24' font-family='Arial,sans-serif' font-size='44' font-weight='bold' text-anchor='middle'>{title}</text>"
            f"<text x='300' y='435' fill='#f8fafc' font-family='Arial,sans-serif' font-size='22' font-weight='bold' text-anchor='middle'>{sub}</text>"
            f"</svg>"
        )
        return "data:image/svg+xml;utf8," + svg

    @property
    def get_image(self):
        if self.image:
            return self.image.url
        return self.image_url or self.fallback_svg

    def __str__(self):
        return self.name


class ProductVariant(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='variants')
    sku = models.CharField(max_length=64, unique=True)
    color = models.CharField(max_length=50, default="Desert Titanium")
    color_hex = models.CharField(max_length=7, default="#c2a378")
    size = models.CharField(max_length=40, default="256GB")
    price = models.DecimalField(max_digits=12, decimal_places=0)
    stock = models.PositiveIntegerField(default=20)


class PromoCode(models.Model):
    code = models.CharField(max_length=30, unique=True)
    discount_percent = models.PositiveSmallIntegerField(default=10)
    is_active = models.BooleanField(default=True)
    description = models.CharField(max_length=150, default="Chegirma vaucheri")


class BlogPost(models.Model):
    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=220, unique=True, blank=True)
    category_tag = models.CharField(max_length=60, default="Tech")
    summary = models.TextField()
    content = models.TextField()
    image_url = models.URLField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)


class Review(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='reviews')
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    rating = models.PositiveSmallIntegerField(default=5)
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)


class Wishlist(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='wishlist')
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'product')
