from django.db import models
from django.conf import settings


class TelegramProfile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='tg_profile')
    phone = models.CharField(max_length=25, unique=True)
    telegram_chat_id = models.CharField(max_length=50, blank=True)

    def __str__(self):
        return f"{self.user.get_full_name()} ({self.phone})"
