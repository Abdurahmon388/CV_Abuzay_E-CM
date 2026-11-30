import random
from django.conf import settings
from django.core.mail import send_mail
from django.contrib.auth import get_user_model, login, update_session_auth_hash
from django.contrib.auth.forms import UserCreationForm, PasswordChangeForm
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.contrib import messages
from orders.models import Order

User = get_user_model()


def gmail_otp_login_view(request):
    """Bepul Google Gmail orqali 6 xonali SMS/Email OTP kod bilan tizimga kirish"""
    step = request.session.get('otp_step', 'email')
    target_email = request.session.get('otp_email', '')
    demo_code = request.session.get('otp_demo_hint', '')

    if request.method == 'POST':
        action = request.POST.get('action')

        if action == 'reset':
            request.session.pop('otp_step', None)
            request.session.pop('otp_code', None)
            request.session.pop('otp_email', None)
            request.session.pop('otp_demo_hint', None)
            return redirect('gmail_otp')

        if action == 'send_code':
            email = request.POST.get('email', '').strip().lower()
            if not email or '@' not in email:
                messages.error(request, "To'g'ri Google Gmail manzilini kiriting!")
                return redirect('gmail_otp')

            code = str(random.randint(100000, 999999))
            request.session['otp_email'] = email
            request.session['otp_code'] = code
            request.session['otp_step'] = 'verify'

            try:
                send_mail(
                    subject=f"Abuzay Market — Tasdiqlash kodingiz: {code}",
                    message=f"Assalomu alaykum! Abuzay Market tizimiga kirish uchun 6 xonali tasdiqlash kodingiz: {code}",
                    from_email=settings.DEFAULT_FROM_EMAIL if hasattr(settings, 'DEFAULT_FROM_EMAIL') else 'noreply@abuzay.uz',
                    recipient_list=[email],
                    fail_silently=False,
                )
                if settings.EMAIL_HOST_USER and settings.EMAIL_HOST_PASSWORD:
                    request.session.pop('otp_demo_hint', None)
                    messages.success(request, f"6 xonali tasdiqlash kodi {email} Gmail pochtangizga yuborildi!")
                else:
                    request.session['otp_demo_hint'] = code
                    messages.info(request, f"Gmail SMTP ulanmagan (Demo rejim): Sizning kodingiz — {code}")
            except Exception:
                request.session['otp_demo_hint'] = code
                messages.warning(request, f"Gmail ulanishida cheklov (Demo rejim): Sizning kodingiz — {code}")

            return redirect('gmail_otp')

        if action == 'verify_code':
            entered = request.POST.get('code', '').strip()
            saved_code = request.session.get('otp_code')
            if entered and entered == saved_code:
                username_base = target_email.split('@')[0]
                user, created = User.objects.get_or_create(
                    email=target_email,
                    defaults={'username': username_base}
                )
                login(request, user)
                for k in ['otp_step', 'otp_code', 'otp_email', 'otp_demo_hint']:
                    request.session.pop(k, None)
                messages.success(request, f"Gmail ({target_email}) muvaffaqiyatli tasdiqlandi! Xush kelibsiz!")
                return redirect('/')
            else:
                messages.error(request, "Noto'g'ri tasdiqlash kodi kiritildi! Qayta urinib ko'ring.")

    return render(request, 'accounts/gmail_otp.html', {
        'step': step,
        'target_email': target_email,
        'demo_code': demo_code,
    })


def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Xush kelibsiz! Hisobingiz muvaffaqiyatli yaratildi.")
            return redirect('/')
    else:
        form = UserCreationForm()
    return render(request, 'accounts/register.html', {'form': form})


@login_required
def profile_view(request):
    if request.method == 'POST' and 'old_password' in request.POST:
        pw_form = PasswordChangeForm(request.user, request.POST)
        if pw_form.is_valid():
            user = pw_form.save()
            update_session_auth_hash(request, user)
            messages.success(request, "Parolingiz muvaffaqiyatli yangilandi!")
            return redirect('profile')
        else:
            messages.error(request, "Parolni yangilashda xatolik: ma'lumotlarni tekshiring.")
    else:
        pw_form = PasswordChangeForm(request.user)

    orders = Order.objects.filter(user=request.user).prefetch_related('items__product').order_by('-created_at')
    return render(request, 'accounts/profile.html', {'orders': orders, 'pw_form': pw_form})
