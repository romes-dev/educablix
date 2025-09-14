from django.contrib import messages
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from django.contrib.auth import get_user_model
from django.core.mail import send_mail
from django.http import HttpResponse
from django.shortcuts import redirect, render, get_object_or_404
from django.urls import reverse
from .forms import SignupForm
from .models import EmailVerificationToken

try:
    import pyotp
except Exception:
    pyotp = None

User = get_user_model()


def signup(request):
    if request.method == 'POST':
        form = SignupForm(request.POST)
        if form.is_valid():
            user = form.save()
            token = EmailVerificationToken.objects.create(user=user)
            verify_url = request.build_absolute_uri(reverse('accounts:verify_email', args=[token.token]))
            send_mail(
                subject='Confirme seu e-mail - Edublix',
                message=f'Clique para confirmar seu e-mail: {verify_url}',
                from_email=None,
                recipient_list=[user.email],
            )
            messages.success(request, 'Conta criada. Verifique seu e-mail (console).')
            # Auto-login for dev convenience
            raw_password = form.cleaned_data['password']
            auth_user = authenticate(request, username=user.username, password=raw_password)
            if auth_user is not None:
                login(request, auth_user)
            return redirect('dashboards:student')
    else:
        form = SignupForm()
    return render(request, 'accounts/signup.html', {'form': form})


def verify_email(request, token: str):
    obj = get_object_or_404(EmailVerificationToken, token=token, used=False)
    obj.user.email_verified = True
    obj.user.save(update_fields=['email_verified'])
    obj.mark_used()
    messages.success(request, 'E-mail confirmado com sucesso!')
    return render(request, 'accounts/verify_email_success.html')


@login_required
def enable_2fa(request):
    user: User = request.user
    if request.method == 'POST':
        if pyotp is None:
            messages.error(request, '2FA requer pyotp instalado.')
        else:
            if not user.otp_secret:
                user.otp_secret = pyotp.random_base32()
            user.two_factor_enabled = True
            user.save(update_fields=['otp_secret', 'two_factor_enabled'])
            messages.success(request, '2FA habilitado!')
        return redirect('dashboards:student')
    # Show QR or secret if available
    otp_uri = None
    if pyotp and user.otp_secret:
        totp = pyotp.TOTP(user.otp_secret)
        otp_uri = totp.provisioning_uri(name=user.username, issuer_name='Edublix')
    return render(request, 'accounts/enable_2fa.html', {'otp_uri': otp_uri})

