from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

admin.site.site_header = "ABUZAY MARKET — Boshqaruv Markazi"
admin.site.site_title = "Abuzay Market Admin"
admin.site.index_title = "Do'kon, Buyurtmalar va Katalog Boshqaruvi"

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('accounts.urls')),
    path('orders/', include('orders.urls')),
    path('api/v1/', include('store.api_urls')),
    path('', include('store.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
