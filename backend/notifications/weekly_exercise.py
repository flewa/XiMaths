"""« L'exercice de la semaine » : un email le lundi, pour qui n'a pas de compte.

Double accord : l'adresse reçoit d'abord un lien, et rien d'autre tant qu'il n'est pas suivi. La
réponse à l'inscription est la même que l'adresse soit déjà inscrite ou non.
"""

from datetime import date, timedelta

from django.conf import settings
from django.core import signing
from django.core.mail import EmailMessage
from django.utils import timezone

from content.latex import plain_math
from content.models import Exercise

from .models import WeeklyExerciseSubscription as Subscription

CONFIRM_SALT = "ximaths.exercice-semaine.confirmer"
LEAVE_SALT = "ximaths.exercice-semaine.quitter"
CONFIRM_WITHIN = timedelta(days=7)
ASK_EVERY = timedelta(minutes=10)
# Le service d'envoi limite le nombre d'emails par jour : le reste part à l'heure suivante.
BATCH = 40
# Un lundi quelconque : les semaines se comptent à partir de là.
FIRST_MONDAY = date(2026, 1, 5)


def subscribe(email, level):
    """Enregistre la demande et envoie le lien de confirmation."""
    email = email.strip().lower()
    now = timezone.now()
    subscription, created = Subscription.objects.get_or_create(email=email, defaults={"level": level, "asked_at": now})
    if not created:
        if now - subscription.asked_at < ASK_EVERY:
            return  # une adresse ne se fait pas inonder par quelqu'un d'autre
        subscription.asked_at = now
        subscription.save(update_fields=["asked_at"])
    token = signing.dumps({"id": subscription.pk, "level": level.pk}, salt=CONFIRM_SALT)
    link = f"{settings.FRONTEND_URL}/exercice-de-la-semaine?confirmer={token}"
    EmailMessage(
        "Confirme ton inscription à l'exercice de la semaine",
        f"Quelqu'un, sans doute toi, a demandé à recevoir un exercice de maths ({level.name}) chaque lundi.\n\n"
        f"Pour confirmer, ouvre ce lien dans les 7 jours :\n{link}\n\n"
        "Si ce n'est pas toi, ne fais rien : tu ne recevras plus d'email, et ton adresse sera effacée.",
        None,
        [email],
    ).send()


def confirm(token):
    """Active l'abonnement (ou change son niveau). None si le lien n'est plus valable."""
    try:
        data = signing.loads(token, salt=CONFIRM_SALT, max_age=CONFIRM_WITHIN)
    except signing.BadSignature:
        return None
    subscription = Subscription.objects.filter(pk=data["id"]).first()
    if subscription is None:
        return None
    subscription.level_id = data["level"]
    subscription.confirmed_at = subscription.confirmed_at or timezone.now()
    subscription.save(update_fields=["level", "confirmed_at"])
    return subscription


def leave(token):
    """Efface l'abonnement. Un lien déjà suivi répond comme la première fois."""
    try:
        data = signing.loads(token, salt=LEAVE_SALT)
    except signing.BadSignature:
        return False
    Subscription.objects.filter(pk=data["id"]).delete()
    return True


def leave_url(subscription):
    token = signing.dumps({"id": subscription.pk}, salt=LEAVE_SALT)
    return f"{settings.FRONTEND_URL}/api/weekly-exercise/leave?token={token}"


def pick(level, today):
    """L'exercice de ce lundi pour ce niveau : ils passent l'un après l'autre."""
    candidates = Exercise.objects.filter(status=Exercise.Status.PUBLISHED, levels=level).order_by("pk")
    count = candidates.count()
    return candidates[(today - FIRST_MONDAY).days // 7 % count] if count else None


def send_weekly(*, now=None):
    """Envoie l'exercice de la semaine à ceux qui ne l'ont pas encore reçu."""
    now = now or timezone.now()
    today = timezone.localtime(now).date()
    iso = today.isocalendar()
    week = f"{iso.year}-W{iso.week:02d}"
    waiting = (
        Subscription.objects.filter(confirmed_at__isnull=False).exclude(last_week=week).select_related("level").order_by("pk")
    )
    chosen, sent = {}, 0
    for subscription in waiting[:BATCH]:
        level = subscription.level
        if level.pk not in chosen:
            chosen[level.pk] = pick(level, today)
        exercise = chosen[level.pk]
        # Noté avant l'envoi : une panne au milieu fait manquer un email, jamais deux fois le même.
        subscription.last_week = week
        subscription.save(update_fields=["last_week"])
        if exercise is None:
            continue
        leaving = leave_url(subscription)
        after = "Un corrigé t'attend sur la page, fermé jusqu'à ce que tu l'ouvres." if exercise.correction else ""
        EmailMessage(
            f"L'exercice de la semaine : {plain_math(exercise.title)}",
            f"Ton exercice de {level.name} cette semaine, difficulté {exercise.difficulty_declared} sur 5 :\n\n"
            f"{plain_math(exercise.title)}\n"
            f"{settings.FRONTEND_URL}/exercices/{exercise.pk}?utm_source=exercice-semaine\n\n"
            f"Cherche-le à la main. Avec un compte, tu peux envoyer la photo de ta copie pour qu'elle soit relue. {after}".rstrip()
            + f"\n\nNe plus recevoir cet email : {leaving}",
            None,
            [subscription.email],
            headers={"List-Unsubscribe": f"<{leaving}>", "List-Unsubscribe-Post": "List-Unsubscribe=One-Click"},
        ).send()
        sent += 1
    return sent


def purge_unconfirmed(*, now=None):
    """Une demande jamais confirmée s'efface au bout de 7 jours."""
    limit = (now or timezone.now()) - CONFIRM_WITHIN
    return Subscription.objects.filter(confirmed_at=None, asked_at__lt=limit).delete()[0]
