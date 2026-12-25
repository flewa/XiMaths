from django.contrib.admin.forms import AdminAuthenticationForm
from django.core.exceptions import ValidationError

from config.throttles import AnonRouteThrottle

from . import attempts


class LimitedAdminLoginForm(AdminAuthenticationForm):
    """Connexion à l'admin, avec une limite d'essais : par adresse IP, et par compte."""

    def clean(self):
        username = self.cleaned_data.get("username")
        if username and self.cleaned_data.get("password"):
            if not AnonRouteThrottle("admin", "10/m").allow_request(self.request) or not attempts.allowed(
                self.request, username
            ):
                raise ValidationError(attempts.TOO_MANY, code="too_many")
        data = super().clean()
        if self.user_cache is not None:
            attempts.reset(self.request, username)
        return data
