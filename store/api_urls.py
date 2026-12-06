from django.urls import path
from .api_views import ai_support_chat

urlpatterns = [
    path('ai-support/', ai_support_chat, name='api-ai-support'),
]
