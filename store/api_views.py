from django.db.models import Q, Sum, Avg, Count
from rest_framework import viewsets, filters, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from .models import Category, Product, PromoCode, BlogPost
from orders.models import Order
from .serializers import CategorySerializer, ProductSerializer, PromoCodeSerializer, BlogPostSerializer


class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    lookup_field = 'slug'


class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.select_related('category').prefetch_related('variants').all()
    serializer_class = ProductSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name', 'brand', 'sku_code', 'description', 'category__name']
    ordering_fields = ['base_price', 'created_at', 'views_count']


class PromoCodeViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = PromoCode.objects.filter(is_active=True)
    serializer_class = PromoCodeSerializer


class BlogPostViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = BlogPost.objects.all()
    serializer_class = BlogPostSerializer


@api_view(['GET'])
@permission_classes([AllowAny])
def market_analytics(request):
    stats = Product.objects.aggregate(total_products=Count('id'), avg_price=Avg('base_price'), total_views=Sum('views_count'))
    orders_stats = Order.objects.aggregate(total_orders=Count('id'), gmv_revenue=Sum('total_amount'))
    return Response({
        'status': 'healthy',
        'version': 'v4.0 Ultimate',
        'catalog': {
            'categories': Category.objects.count(),
            'products': stats['total_products'] or 0,
            'average_price_uzs': round(float(stats['avg_price'] or 0), 2),
            'total_views': stats['total_views'] or 0,
        },
        'commerce': {
            'total_orders': orders_stats['total_orders'] or 0,
            'total_gmv_uzs': float(orders_stats['gmv_revenue'] or 0),
        }
    })


@api_view(['POST'])
@permission_classes([AllowAny])
def ai_support_chat(request):
    user_msg = request.data.get('message', '').strip()
    if not user_msg:
        return Response({'error': "Xabar bo'sh"}, status=status.HTTP_400_BAD_REQUEST)
    lower = user_msg.lower()
    if any(w in lower for w in ['promo', 'chegirma', 'vaucher', 'kod']):
        reply = "Savatda <b>ABUZAY10</b> (10%) yoki <b>STAFF20</b> (20%) promokodlarini ishlating!"
    elif any(w in lower for w in ['nasiya', 'muddatli', 'ssuda', 'oyiga']):
        reply = "Barcha mahsulotlar <b>0% boshlang'ich to'lov</b> bilan 12 oygacha halol nasiyaga beriladi!"
    elif any(w in lower for w in ['otp', 'gmail', 'kod', 'kirish', 'login']):
        reply = "Kirish sahifasida <b>Google Gmail orqali 6 xonali OTP kod</b> bilan bir zumda tasdiqlab kirishingiz mumkin!"
    else:
        keywords = [w for w in lower.split() if len(w) > 2]
        q = Q()
        for kw in keywords:
            q |= Q(name__icontains=kw) | Q(brand__icontains=kw) | Q(category__name__icontains=kw)
        matched = Product.objects.filter(q)[:3] if keywords else Product.objects.filter(is_featured=True)[:3]
        if matched.exists():
            lines = "<br>".join([f"• <a href='/product/{p.slug}/' class='text-blue-600 underline font-bold'>{p.name}</a> — {int(p.base_price):,} so'm" for p in matched])
            reply = f"Topilgan mahsulotlar:<br>{lines}"
        else:
            reply = "Katalogdan mahsulot tanlang yoki +998 99 123 98 78 raqamiga murojaat qiling."
    return Response({'reply': reply})
