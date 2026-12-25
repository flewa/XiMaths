"""Limite d'essais de mot de passe, commune à la connexion du site et à celle de l'admin : les
deux ouvrent la même session, une limite sur une seule des deux ne servirait à rien.

On compte par compte et par adresse IP, pour arrêter qui insiste, et par compte seul, pour
arrêter qui change d'adresse. Le compte se débloque seul au bout d'un quart d'heure ; entre-temps,
Google et « Mot de passe oublié » marchent toujours.
"""

import hashlib

from django.core.cache import cache
from django.db.models import Q
from ninja.throttling import BaseThrottle

from .models import User

WINDOW = 15 * 60
PER_ADDRESS = 10
PER_ACCOUNT = 40

TOO_MANY = "Trop d'essais : réessaie dans un quart d'heure, ou choisis « Mot de passe oublié »."


def account_for(identifier):
    """Le compte qui a ce pseudo ou cette adresse email, ou None."""
    identifier = identifier.strip()
    return User.objects.filter(Q(username__iexact=identifier) | Q(email__iexact=identifier)).first()


def _keys(request, identifier):
    account = account_for(identifier)
    # Un pseudo inconnu se compte aussi : la réponse ne doit pas dire si le compte existe.
    owner = account.pk if account else hashlib.sha256(identifier.strip().lower().encode()).hexdigest()
    return f"essais:{owner}:{BaseThrottle().get_ident(request)}", f"essais:{owner}"


def _count(key):
    cache.add(key, 0, WINDOW)
    try:
        return cache.incr(key)
    except ValueError:  # la fenêtre vient d'expirer
        cache.set(key, 1, WINDOW)
        return 1


def allowed(request, identifier):
    """Compte un essai, et dit s'il peut avoir lieu. À appeler avant de vérifier le mot de passe."""
    by_address, by_account = _keys(request, identifier)
    # Un essai refusé pour l'adresse ne pèse pas sur le compte : sinon, une seule adresse
    # suffirait à bloquer son propriétaire partout.
    return _count(by_address) <= PER_ADDRESS and _count(by_account) <= PER_ACCOUNT


def reset(request, identifier):
    """Bon mot de passe, ou mot de passe changé : les essais passés ne comptent plus."""
    cache.delete_many(_keys(request, identifier))
