from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Q
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Category, Product, ProductVariant, PromoCode, BlogPost, Wishlist, Review
from orders.models import Order


def home(request):
    products = Product.objects.select_related('category').prefetch_related('variants').all()
    q = request.GET.get('q', '').strip()
    cat_slug = request.GET.get('category', '').strip()
    sort = request.GET.get('sort', '').strip()
    tag = request.GET.get('tag', '').strip()

    if q:
        products = products.filter(
            Q(name__icontains=q) | Q(name_ru__icontains=q) | Q(brand__icontains=q) |
            Q(description__icontains=q) | Q(category__name__icontains=q)
        )
    if cat_slug:
        products = products.filter(category__slug=cat_slug)
    if tag == 'top':
        products = products.filter(is_featured=True)
    elif tag == 'sale':
        products = products.filter(old_price__isnull=False)

    if sort == 'price_asc':
        products = products.order_by('base_price')
    elif sort == 'price_desc':
        products = products.order_by('-base_price')

    latest_posts = BlogPost.objects.all()[:3]
    return render(request, 'store/home.html', {
        'products': products,
        'active_category': cat_slug,
        'latest_posts': latest_posts,
    })


def product_detail(request, slug):
    product = get_object_or_404(
        Product.objects.select_related('category').prefetch_related('variants', 'gallery', 'reviews__user'),
        slug=slug
    )
    product.views_count += 1
    product.save(update_fields=['views_count'])

    if request.method == 'POST' and 'rating' in request.POST:
        if request.user.is_authenticated:
            Review.objects.create(
                product=product, user=request.user,
                rating=int(request.POST.get('rating', 5)),
                comment=request.POST.get('comment', '').strip()
            )
            messages.success(request, "Sharhingiz qo'shildi!")
        return redirect('product_detail', slug=slug)

    related_products = Product.objects.filter(category=product.category).exclude(id=product.id)[:4]
    return render(request, 'store/product_detail.html', {'product': product, 'related_products': related_products})


def compare_view(request):
    compare_ids = request.session.get('compare', [])
    products = Product.objects.filter(id__in=compare_ids).select_related('category')
    return render(request, 'store/compare.html', {'products': products})


def toggle_compare(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    compare = request.session.get('compare', [])
    if product.id in compare:
        compare.remove(product.id)
        messages.info(request, f"«{product.name}» taqqoslashdan olib tashlandi.")
    else:
        if len(compare) >= 4:
            compare.pop(0)
        compare.append(product.id)
        messages.success(request, f"«{product.name}» taqqoslash ro'yxatiga qo'shildi!")
    request.session['compare'] = compare
    request.session.modified = True
    return redirect(request.META.get('HTTP_REFERER', '/compare/'))


def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    qty = int(request.POST.get('qty', request.GET.get('qty', 1)))
    variant_id = request.POST.get('variant_id', request.GET.get('variant_id'))
    variant = ProductVariant.objects.filter(id=variant_id, product=product).first() if variant_id else product.variants.first()
    if not variant:
        variant = product.variants.first()

    cart = request.session.get('cart', {})
    key = f"{product.id}_{variant.id if variant else 0}"
    if key in cart:
        cart[key]['qty'] += max(1, qty)
    else:
        cart[key] = {'product_id': product.id, 'variant_id': variant.id if variant else None, 'qty': max(1, qty)}

    request.session['cart'] = cart
    request.session.modified = True
    if request.POST.get('buy_now') == '1' or request.GET.get('buy_now') == '1':
        return redirect('/orders/checkout/')
    messages.success(request, f"«{product.name}» savatga qo'shildi!")
    return redirect(request.META.get('HTTP_REFERER', '/cart/'))


def cart_view(request):
    if request.method == 'POST' and 'promo_code' in request.POST:
        code_str = request.POST.get('promo_code', '').strip().upper()
        promo = PromoCode.objects.filter(code__iexact=code_str, is_active=True).first()
        if promo:
            request.session['promo_code'] = promo.code
            request.session['promo_percent'] = promo.discount_percent
            messages.success(request, f"Promokod «{promo.code}» faollashtirildi (-{promo.discount_percent}%)!")
        else:
            request.session.pop('promo_code', None)
            request.session.pop('promo_percent', None)
            messages.error(request, "Bunday promokod topilmadi.")
        return redirect('cart_view')

    cart = request.session.get('cart', {})
    cart_items = []
    subtotal_price = 0
    for key, data in list(cart.items()):
        product = Product.objects.filter(id=data.get('product_id')).first()
        if not product:
            continue
        variant = ProductVariant.objects.filter(id=data.get('variant_id')).first() or product.variants.first()
        unit_price = int(variant.price if variant else product.base_price)
        qty = int(data.get('qty', 1))
        subtotal = unit_price * qty
        subtotal_price += subtotal
        cart_items.append({'key': key, 'product': product, 'variant': variant, 'unit_price': unit_price, 'qty': qty, 'subtotal': subtotal})

    promo_code = request.session.get('promo_code', '')
    promo_percent = int(request.session.get('promo_percent', 0))
    discount_amount = (subtotal_price * promo_percent) // 100
    final_price = max(0, subtotal_price - discount_amount)

    return render(request, 'store/cart.html', {
        'cart_items': cart_items, 'subtotal_price': subtotal_price,
        'promo_code': promo_code, 'discount_amount': discount_amount, 'total_price': final_price,
    })


def update_cart_qty(request, key, action):
    cart = request.session.get('cart', {})
    if key in cart:
        if action == 'plus':
            cart[key]['qty'] += 1
        elif action == 'minus':
            cart[key]['qty'] -= 1
            if cart[key]['qty'] <= 0:
                del cart[key]
        elif action == 'remove':
            del cart[key]
        request.session['cart'] = cart
        request.session.modified = True
    return redirect('cart_view')


@login_required
def wishlist_view(request):
    items = Wishlist.objects.select_related('product__category').filter(user=request.user)
    return render(request, 'store/wishlist.html', {'items': items})


@login_required
def toggle_wishlist(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    obj, created = Wishlist.objects.get_or_create(user=request.user, product=product)
    if not created:
        obj.delete()
        messages.info(request, "Saralanganlardan olib tashlandi.")
    else:
        messages.success(request, "Saralanganlarga saqlandi!")
    return redirect(request.META.get('HTTP_REFERER', '/'))


def track_order_view(request):
    order = None
    searched = False
    code = request.GET.get('order_id', '').strip().upper().replace('#ABZ-', '').replace('ABZ-', '').replace('#', '')
    if code:
        searched = True
        if code.isdigit():
            order = Order.objects.prefetch_related('items__product').filter(id=int(code)).first()
    return render(request, 'store/track.html', {'order': order, 'searched': searched, 'query_code': request.GET.get('order_id', '')})


def about_view(request):
    return render(request, 'store/about.html')


def blog_list_view(request):
    return render(request, 'store/blog.html', {'posts': BlogPost.objects.all()})


def terms_view(request):
    return render(request, 'store/terms.html')


def api_playground_view(request):
    return render(request, 'store/api_hub.html')
