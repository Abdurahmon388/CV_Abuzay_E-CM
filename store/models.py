import urllib.parse
from django.db import models
from django.conf import settings
from django.utils.text import slugify


class Category(models.Model):
    name = models.CharField(max_length=120, unique=True, verbose_name="Kategoriya nomi (UZ)")
    name_ru = models.CharField(max_length=120, blank=True, verbose_name="Nomi (RU)")
    name_en = models.CharField(max_length=120, blank=True, verbose_name="Nomi (EN)")
    icon = models.CharField(max_length=50, default="package", verbose_name="Lucide Icon")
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
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='products', verbose_name="Kategoriya")
    name = models.CharField(max_length=200, verbose_name="Mahsulot nomi")
    name_ru = models.CharField(max_length=200, blank=True)
    name_en = models.CharField(max_length=200, blank=True)
    slug = models.SlugField(max_length=220, unique=True, blank=True)
    brand = models.CharField(max_length=100, default="Abuzay", verbose_name="Brend")
    sku_code = models.CharField(max_length=40, default="ABZ-2026", verbose_name="Artikul (SKU)")
    seller_name = models.CharField(max_length=150, default="ABUZAY OFFICIAL STORE MCHJ")
    seller_phone = models.CharField(max_length=30, default="+998 99 123 98 78")
    location = models.CharField(max_length=120, default="Toshkent sh., Uchtepa tumani")
    warranty_info = models.CharField(max_length=100, default="12 oy rasmiy kafolat")
    description = models.TextField(verbose_name="Batafsil tavsif")
    material_info = models.CharField(max_length=220, default="Original sifatli mahsulot")
    specs_json = models.JSONField(default=dict, blank=True, verbose_name="Texnik xususiyatlar (JSON)")
    base_price = models.DecimalField(max_digits=12, decimal_places=0, verbose_name="Narxi (so'm)")
    old_price = models.DecimalField(max_digits=12, decimal_places=0, null=True, blank=True, verbose_name="Eski narxi")
    monthly_installment = models.DecimalField(max_digits=12, decimal_places=0, default=15000)
    image_url = models.URLField(blank=True, verbose_name="Rasm URL")
    image = models.ImageField(upload_to='products/', blank=True, null=True, verbose_name="Fayldan rasm")
    is_featured = models.BooleanField(default=False, verbose_name="TOP mahsulot")
    views_count = models.PositiveIntegerField(default=140)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = "Mahsulot"
        verbose_name_plural = "Mahsulotlar"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        if self.base_price:
            self.monthly_installment = int(self.base_price) // 12
        super().save(*args, **kwargs)

    @property
    def discount_percent(self):
        if self.old_price and self.old_price > self.base_price:
            return int(((self.old_price - self.base_price) / self.old_price) * 100)
        return 0

    @property
    def fallback_svg(self):
        # 100% offline/online ishlaydigan chiroyli brendlangan SVG karta
        title = urllib.parse.quote(self.brand.upper())
        sub = urllib.parse.quote(self.name[:24])
        svg = (
            f"<svg xmlns='http://www.w3.org/2000/svg' width='600' height='600' viewBox='0 0 600 600'>"
            f"<defs><linearGradient id='g' x1='0' y1='0' x2='1' y2='1'>"
            f"<stop offset='0%' stop-color='#0f172a'/><stop offset='55%' stop-color='#0052ff'/><stop offset='100%' stop-color='#0ea5e9'/>"
            f"</linearGradient></defs>"
            f"<rect width='600' height='600' fill='url(#g)'/>"
            f"<circle cx='490' cy='110' r='130' fill='white' fill-opacity='0.08'/>"
            f"<rect x='180' y='140' width='240' height='220' rx='36' fill='white' fill-opacity='0.14' stroke='white' stroke-opacity='0.35' stroke-width='4'/>"
            f"<text x='300' y='265' fill='white' font-family='Arial,sans-serif' font-size='44' font-weight='bold' text-anchor='middle'>{title}</text>"
            f"<text x='300' y='430' fill='#e0f2fe' font-family='Arial,sans-serif' font-size='24' font-weight='bold' text-anchor='middle'>{sub}</text>"
            f"<text x='300' y='475' fill='#7dd3fc' font-family='Arial,sans-serif' font-size='18' text-anchor='middle'>ABUZAY MARKET OFFICIAL</text>"
            f"</svg>"
        )
        return "data:image/svg+xml;utf8," + svg

    @property
    def get_image(self):
        if self.image:
            return self.image.url
        return self.image_url or self.fallback_svg

    @property
    def total_stock(self):
        total = sum(v.stock for v in self.variants.all())
        return total if total > 0 else 25

    @property
    def avg_rating(self):
        revs = self.reviews.all()
        return round(sum(r.rating for r in revs) / len(revs), 1) if revs else 4.9

    def __str__(self):
        return self.name


class ProductImage(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='gallery')
    image = models.ImageField(upload_to='products/gallery/', blank=True, null=True)
    image_url = models.URLField(blank=True)
    alt_text = models.CharField(max_length=120, blank=True)

    @property
    def url(self):
        return self.image.url if self.image else (self.image_url or self.product.fallback_svg)


class ProductVariant(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='variants')
    sku = models.CharField(max_length=64, unique=True)
    color = models.CharField(max_length=50, default="Ko'k / Qora")
    color_hex = models.CharField(max_length=7, default="#0052ff")
    size = models.CharField(max_length=40, default="Standard")
    price = models.DecimalField(max_digits=12, decimal_places=0)
    stock = models.PositiveIntegerField(default=25)


class PromoCode(models.Model):
    code = models.CharField(max_length=30, unique=True)
    discount_percent = models.PositiveSmallIntegerField(default=10)
    is_active = models.BooleanField(default=True)
    description = models.CharField(max_length=150, default="Chegirma vaucheri")

    class Meta:
        verbose_name = "Promokod / Gift Card"
        verbose_name_plural = "Promokodlar / Gift Cards"


class BlogPost(models.Model):
    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=220, unique=True, blank=True)
    category_tag = models.CharField(max_length=60, default="Texnologiya")
    summary = models.TextField()
    content = models.TextField()
    image_url = models.URLField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = "Blog maqola"
        verbose_name_plural = "Blog va Yangiliklar"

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
