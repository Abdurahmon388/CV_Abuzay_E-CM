from django.contrib import admin
from .models import Category, Product, ProductVariant, PromoCode, BlogPost, Review, Wishlist

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'name_ru', 'name_en', 'name_ar', 'slug')

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'brand', 'base_price', 'old_price', 'is_featured')
    list_filter = ('category', 'brand', 'is_featured')
    list_editable = ('base_price', 'is_featured')

admin.site.register(ProductVariant)
admin.site.register(PromoCode)
admin.site.register(BlogPost)
admin.site.register(Review)
admin.site.register(Wishlist)
