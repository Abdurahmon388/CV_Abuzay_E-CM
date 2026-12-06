from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('login/', views.phone_password_login_view, name='login'),
    path('telegram/', views.telegram_phone_auth_view, name='telegram_auth'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('profile/', views.profile_view, name='profile'),
]
