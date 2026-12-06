# bot tg

import os
import time
from pathlib import Path
import requests

BASE_DIR = Path(__file__).resolve().parent
env_path = BASE_DIR / '.env'
if env_path.exists():
    for line in env_path.read_text(encoding='utf-8').splitlines():
        if '=' in line and not line.strip().startswith('#'):
            k, v = line.strip().split('=', 1)
            os.environ.setdefault(k, v)

TOKEN = os.environ.get('TELEGRAM_BOT_TOKEN', '9122474109:AAHhjhLZWcV-XkYxzcrvOIss7IhzGmRQz6E')
URL = f"https://api.telegram.org/bot{TOKEN}"
offset = 0

print("Abuzay Luxury Market Telegram boti ishga tushdi...")
while True:
    try:
        res = requests.get(f"{URL}/getUpdates", params={"offset": offset, "timeout": 20}).json()
        for upd in res.get("result", []):
            offset = upd["update_id"] + 1
            msg = upd.get("message", {})
            chat_id = msg.get("chat", {}).get("id")
            text = msg.get("text", "")

            if text == "/start" and chat_id:
                requests.post(f"{URL}/sendMessage", json={
                    "chat_id": chat_id,
                    "text": "Assalomu alaykum! ABUZAY LUXURY MARKET tasdiqlash kodlarini olish uchun pastdagi tugma orqali telefon raqamingizni yuboring:",
                    "reply_markup": {
                        "keyboard": [[{"text": "📱 Telefon raqamni yuborish", "request_contact": True}]],
                        "resize_keyboard": True,
                        "one_time_keyboard": True
                    }
                })
            elif msg.get("contact") and chat_id:
                requests.post(f"{URL}/sendMessage", json={
                    "chat_id": chat_id,
                    "text": "✅ Raqamingiz muvaffaqiyatli ulandi! Endi saytga qaytib «Telegramga tasdiqlash kodi olish» tugmasini bosing."
                })
    except Exception:
        time.sleep(2)