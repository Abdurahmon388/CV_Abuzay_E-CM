from django.core.cache import cache
from .models import Category, Wishlist
from .translations import UI_TRANSLATIONS


def global_market_context(request):
    lang = request.session.get('lang', 'uz')
    if lang not in UI_TRANSLATIONS:
        lang = 'uz'
    t = UI_TRANSLATIONS[lang]

    categories = cache.get('global_categories_v8')
    if categories is None:
        categories = list(Category.objects.all())
        cache.set('global_categories_v8', categories, 300)

    cart = request.session.get('cart', {})
    cart_count = sum(item.get('qty', 1) for item in cart.values())
    compare_ids = request.session.get('compare', [])

    wishlist_ids = []
    if request.user.is_authenticated:
        wishlist_ids = list(Wishlist.objects.filter(user=request.user).values_list('product_id', flat=True))

    return {
        'lang': lang,
        't': t,
        'categories': categories,
        'cart_count': cart_count,
        'compare_count': len(compare_ids),
        'wishlist_count': len(wishlist_ids),
        'wishlist_ids': wishlist_ids,
    }
