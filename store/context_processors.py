from django.core.cache import cache
from .models import Category, Wishlist


def global_market_context(request):
    categories = cache.get('global_categories')
    if categories is None:
        categories = list(Category.objects.all())
        cache.set('global_categories', categories, 300)

    cart = request.session.get('cart', {})
    cart_count = sum(item.get('qty', 1) for item in cart.values())
    compare_ids = request.session.get('compare', [])

    wishlist_ids = []
    if request.user.is_authenticated:
        wishlist_ids = list(Wishlist.objects.filter(user=request.user).values_list('product_id', flat=True))

    return {
        'categories': categories,
        'cart_count': cart_count,
        'compare_count': len(compare_ids),
        'compare_ids': compare_ids,
        'wishlist_count': len(wishlist_ids),
        'wishlist_ids': wishlist_ids,
    }
