from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('lang/<str:lang_code>/', views.set_language_view, name='set_language'),
    path('product/<slug:slug>/', views.product_detail, name='product_detail'),
    path('compare/', views.compare_view, name='compare_view'),
    path('compare/toggle/<int:product_id>/', views.toggle_compare, name='toggle_compare'),
    path('cart/', views.cart_view, name='cart_view'),
    path('cart/add/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('cart/qty/<str:key>/<str:action>/', views.update_cart_qty, name='update_cart_qty'),
    path('wishlist/', views.wishlist_view, name='wishlist_view'),
    path('wishlist/toggle/<int:product_id>/', views.toggle_wishlist, name='toggle_wishlist'),
    path('track/', views.track_order_view, name='track_order'),
    path('about/', views.about_view, name='about'),
    path('blog/', views.blog_list_view, name='blog'),
    path('terms/', views.terms_view, name='terms'),
]
