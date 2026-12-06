import random
import re
import requests
from django.conf import settings
from django.contrib.auth import get_user_model, login, authenticate
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.contrib import messages
from .models import TelegramProfile
from orders.models import Order

User = get_user_model()


def normalize_phone(raw_phone):
    digits = re.sub(r'\D', '', raw_phone or '')
    if len(digits) == 9:
        digits = '998' + digits
    return '+' + digits if digits else ''


def find_telegram_chat_id_by_phone(bot_token, phone_str):
    if not bot_token:
        return None
    clean_target = re.sub(r'\D', '', phone_str)
    try:
        resp = requests.get(f"https://api.telegram.org/bot{bot_token}/getUpdates", timeout=5)
        data = resp.json()
        if data.get('ok'):
            for upd in reversed(data.get('result', [])):
                msg = upd.get('message', {})
                chat_id = str(msg.get('chat', {}).get('id', ''))
                contact = msg.get('contact', {})
                if contact:
                    c_phone = re.sub(r'\D', '', contact.get('phone_number', ''))
                    if c_phone.endswith(clean_target[-9:]):
                        return chat_id
                text = re.sub(r'\D', '', msg.get('text', ''))
                if clean_target and clean_target[-9:] in text and chat_id:
                    return chat_id
    except Exception:
        pass
    return None


def telegram_phone_auth_view(request):
    step = request.session.get('tg_step', 'form')
    pending = request.session.get('tg_pending', {})
    demo_code = request.session.get('tg_demo_code', '')
    bot_username = getattr(settings, 'TELEGRAM_BOT_USERNAME', 'AbuzayAuthBot')

    if request.method == 'POST':
        action = request.POST.get('action')

        if action == 'reset':
            for k in ['tg_step', 'tg_pending', 'tg_code', 'tg_demo_code']:
                request.session.pop(k, None)
            return redirect('telegram_auth')

        if action == 'request_code':
            first_name = request.POST.get('first_name', '').strip()
            last_name = request.POST.get('last_name', '').strip()
            phone = normalize_phone(request.POST.get('phone', ''))
            password = request.POST.get('password', '').strip()

            if not first_name or not last_name or len(phone) < 12 or len(password) < 4:
                messages.error(request, "Ism, Familiya, to'liq telefon raqam (+998...) va kamida 4 belgili parol kiriting!")
                return redirect('telegram_auth')

            code = str(random.randint(100000, 999999))
            request.session['tg_pending'] = {
                'first_name': first_name,
                'last_name': last_name,
                'phone': phone,
                'password': password,
            }
            request.session['tg_code'] = code
            request.session['tg_step'] = 'verify'

            bot_token = getattr(settings, 'TELEGRAM_BOT_TOKEN', '')
            existing_prof = TelegramProfile.objects.filter(phone=phone).first()
            chat_id = existing_prof.telegram_chat_id if (existing_prof and existing_prof.telegram_chat_id) else find_telegram_chat_id_by_phone(bot_token, phone)

            sent_to_tg = False
            if bot_token and chat_id:
                try:
                    r = requests.post(f"https://api.telegram.org/bot{bot_token}/sendMessage", json={
                        "chat_id": chat_id,
                        "text": f"🔐 ABUZAY LUXURY MARKET\nSalom, {first_name} {last_name}!\nTasdiqlash kodingiz: {code}"
                    }, timeout=5)
                    if r.status_code == 200:
                        sent_to_tg = True
                        request.session['tg_chat_id'] = chat_id
                except Exception:
                    sent_to_tg = False

            if sent_to_tg:
                request.session.pop('tg_demo_code', None)
                messages.success(request, f"Tasdiqlash kodi {phone} raqamingizdagi Telegramga yuborildi!")
            else:
                request.session['tg_demo_code'] = code
                messages.info(request, f"Telegram botga /start bosib raqamingizni ulashing yoki quyidagi kodni kiriting: {code}")

            request.session.modified = True
            return redirect('telegram_auth')

        if action == 'verify_code':
            entered = request.POST.get('code', '').strip()
            saved_code = request.session.get('tg_code')
            if entered and entered == saved_code and pending:
                phone = pending['phone']
                first_name = pending['first_name']
                last_name = pending['last_name']
                password = pending['password']
                username = phone.replace('+', 'uz_')

                user, created = User.objects.get_or_create(username=username)
                user.first_name = first_name
                user.last_name = last_name
                user.set_password(password)
                user.save()

                TelegramProfile.objects.update_or_create(
                    user=user,
                    defaults={
                        'phone': phone,
                        'telegram_chat_id': request.session.get('tg_chat_id', '')
                    }
                )

                login(request, user)
                for k in ['tg_step', 'tg_pending', 'tg_code', 'tg_demo_code', 'tg_chat_id']:
                    request.session.pop(k, None)
                messages.success(request, f"Xush kelibsiz, {first_name} {last_name}! Telegram orqali tasdiqlandi.")
                return redirect('/')
            else:
                messages.error(request, "Tasdiqlash kodi noto'g'ri! Qaytadan tekshiring.")

    return render(request, 'accounts/telegram_auth.html', {
        'step': step,
        'pending': pending,
        'demo_code': demo_code,
        'bot_username': bot_username,
    })


def phone_password_login_view(request):
    if request.method == 'POST':
        login_input = request.POST.get('login_input', '').strip()
        password = request.POST.get('password', '').strip()

        user_obj = None
        norm_phone = normalize_phone(login_input)
        if len(norm_phone) >= 12:
            prof = TelegramProfile.objects.filter(phone=norm_phone).select_related('user').first()
            if prof:
                user_obj = prof.user
        if not user_obj:
            parts = login_input.split()
            if len(parts) >= 2:
                user_obj = User.objects.filter(first_name__iexact=parts[0], last_name__iexact=parts[1]).first()
            if not user_obj:
                user_obj = User.objects.filter(username__iexact=login_input).first()

        if user_obj:
            authed = authenticate(request, username=user_obj.username, password=password)
            if authed:
                login(request, authed)
                messages.success(request, f"Xush kelibsiz, {authed.get_full_name() or authed.username}!")
                return redirect('/')
        messages.error(request, "Ism-familiya (yoki telefon raqam) yoki parol noto'g'ri!")

    return render(request, 'accounts/login.html')


@login_required
def profile_view(request):
    orders = Order.objects.filter(user=request.user).prefetch_related('items__product').order_by('-created_at')
    return render(request, 'accounts/profile.html', {'orders': orders})
