"""Second facteur de l'admin : après le mot de passe, un code à six chiffres envoyé par email.

Le site et l'admin partagent la même session : se connecter sur le site avec un compte de l'équipe
ouvrirait l'admin. Le contrôle est donc fait à chaque page de l'admin, et pas à la connexion.

Email en panne ? Sur le serveur : `python manage.py code_admin <pseudo>` donne un code.
"""

import secrets

from django import forms
from django.contrib import admin
from django.contrib.auth import REDIRECT_FIELD_NAME
from django.core.cache import cache
from django.core.mail import send_mail
from django.http import HttpResponseRedirect
from django.shortcuts import render
from django.urls import reverse
from django.utils.crypto import constant_time_compare, salted_hmac
from django.utils.http import url_has_allowed_host_and_scheme, urlencode

LIFETIME = 10 * 60
TRIES = 5
# Un email au plus par minute, même si la page est rechargée.
RESEND_AFTER = 60
SESSION_KEY = "admin_code_user"


def _key(user):
    return f"code-admin:{user.pk}"


def _digest(user, code):
    # Lié au mot de passe : en changer annule le code en attente.
    return salted_hmac("accounts.admin_code", f"{user.pk}:{user.password}:{code}").hexdigest()


def create_code(user):
    """Un nouveau code, qui remplace le précédent. Seule son empreinte est gardée."""
    code = f"{secrets.randbelow(10**6):06}"
    cache.set(_key(user), _digest(user, code), LIFETIME)
    cache.delete(f"{_key(user)}:essais")
    return code


def hold_email(user):
    """Un code donné autrement : la page du code n'en envoie pas un autre, qui l'annulerait."""
    cache.set(f"{_key(user)}:envoi", 1, LIFETIME)


def send_code(user):
    """Envoie un code, sauf si le précédent vient de partir. Dit si l'envoi a réussi."""
    if not cache.add(f"{_key(user)}:envoi", 1, RESEND_AFTER):
        return True
    code = create_code(user)
    sent = send_mail(
        f"{code} : ton code pour l'administration de XiMaths",
        f"Bonjour {user.username},\n\n"
        f"Ton code pour ouvrir l'administration de XiMaths : {code}\n\n"
        "Il est valable 10 minutes.\n\n"
        "Si ce n'est pas toi, quelqu'un connaît ton mot de passe : change-le tout de suite.",
        None,
        [user.email],
        fail_silently=True,
    )
    if not sent:
        cache.delete(f"{_key(user)}:envoi")
    return bool(sent)


def check_code(user, code):
    """Vrai si c'est le bon code. Il ne sert qu'une fois, et s'annule après trop d'essais."""
    expected = cache.get(_key(user))
    if expected is None:
        return False
    tries = f"{_key(user)}:essais"
    cache.add(tries, 0, LIFETIME)
    if cache.incr(tries) > TRIES:
        cache.delete(_key(user))
        return False
    if not constant_time_compare(expected, _digest(user, code)):
        return False
    cache.delete_many([_key(user), tries])
    return True


def mask(email):
    """« camille@exemple.fr » → « c•••@exemple.fr »."""
    name, _, domain = email.partition("@")
    return f"{name[:1]}•••@{domain}"


class CodeForm(forms.Form):
    code = forms.CharField(
        label="Code à six chiffres",
        max_length=12,
        widget=forms.TextInput(
            attrs={"inputmode": "numeric", "autocomplete": "one-time-code", "autofocus": True, "size": 10}
        ),
    )

    def clean_code(self):
        return "".join(self.cleaned_data["code"].split())


def _next(request):
    url = request.POST.get(REDIRECT_FIELD_NAME) or request.GET.get(REDIRECT_FIELD_NAME) or ""
    safe = url_has_allowed_host_and_scheme(url, {request.get_host()}, require_https=request.is_secure())
    return url if safe else reverse("admin:index")


def _allowed(user):
    return user.is_authenticated and user.is_active and user.is_staff


def code_view(request):
    user = request.user
    if not _allowed(user):
        return HttpResponseRedirect(f"{reverse('admin:login')}?{urlencode({REDIRECT_FIELD_NAME: _next(request)})}")
    form = CodeForm(request.POST or None)
    sent = True
    if request.method == "POST" and "renvoyer" not in request.POST:
        if form.is_valid():
            if check_code(user, form.cleaned_data["code"]):
                # Nouvel identifiant de session : celui d'avant ne donne pas accès à l'admin.
                request.session.cycle_key()
                request.session[SESSION_KEY] = user.pk
                return HttpResponseRedirect(_next(request))
            form.add_error("code", "Ce code n'est pas le bon, ou il a expiré. Vérifie-le, ou demandes-en un autre.")
    else:
        sent = send_code(user)
        form = CodeForm()
    context = {
        **admin.site.each_context(request),
        "title": "Code de connexion",
        "form": form,
        "sent": sent,
        "address": mask(user.email),
        "next": _next(request),
    }
    return render(request, "accounts/admin_code.html", context)


class AdminCodeMiddleware:
    """Sans le code, aucune page de l'admin, sauf la connexion et la déconnexion."""

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if request.path.startswith(reverse("admin:index")) and self.locked(request):
            query = urlencode({REDIRECT_FIELD_NAME: request.get_full_path()})
            return HttpResponseRedirect(f"{reverse('admin-code')}?{query}")
        return self.get_response(request)

    @staticmethod
    def locked(request):
        free = {reverse("admin:login"), reverse("admin:logout"), reverse("admin-code")}
        return (
            request.path not in free
            and _allowed(request.user)
            and request.session.get(SESSION_KEY) != request.user.pk
        )
