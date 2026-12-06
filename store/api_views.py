from django.db.models import Q
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from .models import Product


@api_view(['POST'])
@permission_classes([AllowAny])
def ai_support_chat(request):
    user_msg = request.data.get('message', '').strip()
    if not user_msg:
        return Response({'reply': "Savolingizni yozing..."})
    lower = user_msg.lower()
    if any(w in lower for w in ['promo', 'chegirma', 'скидк', 'discount']):
        reply = "Savatda <b>ABUZAY10</b> (10%) yoki <b>STAFF20</b> (20%) promokodini kiriting!"
    else:
        keywords = [w for w in lower.split() if len(w) > 2]
        q = Q()
        for kw in keywords:
            q |= Q(name__icontains=kw) | Q(brand__icontains=kw)
        matched = Product.objects.filter(q)[:3] if keywords else Product.objects.filter(is_featured=True)[:3]
        lines = "<br>".join([f"• <a href='/product/{p.slug}/' class='text-amber-600 underline font-bold'>{p.name}</a> — {int(p.base_price):,}".replace(",", " ") + " so'm" for p in matched])
        reply = f"Tavsiya etilgan qurilmalar:<br>{lines}" if lines else "Katalogimizdagi smartfon va noutbuklarni ko'ring!"
    return Response({'reply': reply})
