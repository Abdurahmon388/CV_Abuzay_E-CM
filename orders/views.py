from django.shortcuts import render, redirect
from django.contrib import messages
from store.models import Product, ProductVariant
from .models import Order, OrderItem


def checkout_view(request):
    cart = request.session.get('cart', {})
    if not cart:
        messages.warning(request, "Avval savatga mahsulot qo'shing!")
        return redirect('/')

    cart_items = []
    subtotal_price = 0
    for key, data in cart.items():
        product = Product.objects.filter(id=data.get('product_id')).first()
        if not product:
            continue
        variant = ProductVariant.objects.filter(id=data.get('variant_id')).first() or product.variants.first()
        unit_price = int(variant.price if variant else product.base_price)
        qty = int(data.get('qty', 1))
        subtotal = unit_price * qty
        subtotal_price += subtotal
        cart_items.append({'product': product, 'variant': variant, 'qty': qty, 'price': unit_price, 'subtotal': subtotal})

    promo_code = request.session.get('promo_code', '')
    promo_percent = int(request.session.get('promo_percent', 0))
    discount_amount = (subtotal_price * promo_percent) // 100
    total_price = max(0, subtotal_price - discount_amount)

    if request.method == 'POST':
        order = Order.objects.create(
            user=request.user if request.user.is_authenticated else None,
            full_name=request.POST.get('full_name', 'Mijoz'),
            phone=request.POST.get('phone', '+998 99 123 98 78'),
            address=request.POST.get('address', 'Toshkent'),
            shipping_method=request.POST.get('shipping_method', 'Kuryer orqali (24 soat ichida)'),
            payment_method=request.POST.get('payment_method', 'Uzcard / Humo'),
            promo_applied=promo_code,
            total_amount=total_price,
        )
        for item in cart_items:
            OrderItem.objects.create(
                order=order, product=item['product'], variant=item['variant'],
                quantity=item['qty'], price=item['price']
            )
        request.session['cart'] = {}
        request.session.pop('promo_code', None)
        request.session.pop('promo_percent', None)
        request.session.modified = True
        messages.success(request, f"Buyurtmangiz (#ABZ-{order.id}) qabul qilindi! Kuzatuv raqami: #ABZ-{order.id}")
        return redirect(f'/track/?order_id=ABZ-{order.id}')

    return render(request, 'orders/checkout.html', {
        'cart_items': cart_items, 'subtotal_price': subtotal_price,
        'discount_amount': discount_amount, 'promo_code': promo_code, 'total_price': total_price,
    })
