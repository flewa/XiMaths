"""Écritures dans le ledger des points : crédit idempotent, plafonds, annulations."""

from datetime import datetime, time, timedelta

from django.db import IntegrityError, transaction
from django.db.models import Q, Sum
from django.utils import timezone

from notifications.models import Notification
from notifications.services import notify

from .models import PointTransaction
from .scoring import (
    DAILY_COUNT_CAPS,
    MEMBER_MIN_DAYS,
    MEMBER_MIN_POINTS,
    POINTS,
    UNVALIDATED_DAILY_CAP,
    UNVALIDATED_REASONS,
)

Reason = PointTransaction.Reason


def source_key(obj):
    """Identifie l'objet à l'origine des points : (« app.modèle », pk)."""
    return obj._meta.label_lower, obj.pk


def start_of_day(now=None):
    """Minuit du jour en cours, heure de Paris (TIME_ZONE)."""
    local = timezone.localtime(now)
    return timezone.make_aware(datetime.combine(local.date(), time.min))


def balance(user, *, since=None, level=None):
    qs = PointTransaction.objects.filter(user=user)
    if since is not None:
        qs = qs.filter(created_at__gte=since)
    if level is not None:
        qs = qs.filter(level=level)
    return qs.aggregate(total=Sum("amount"))["total"] or 0


def _capped_amount(user, reason, amount, now):
    """Réduit `amount` selon les plafonds quotidiens ; 0 si un plafond est atteint."""
    if amount <= 0 or reason not in UNVALIDATED_REASONS:
        return amount
    today = PointTransaction.objects.filter(user=user, created_at__gte=start_of_day(now))
    if today.filter(reason=reason).count() >= DAILY_COUNT_CAPS[reason]:
        return 0
    spent = (
        today.filter(reason__in=UNVALIDATED_REASONS).aggregate(total=Sum("amount"))["total"]
        or 0
    )
    return max(0, min(amount, UNVALIDATED_DAILY_CAP - spent))


def award(user, reason, source, *, amount=None, level=None, now=None):
    """Crédite (ou débite) des points pour `source`.

    Idempotent : une même source ne rapporte qu'une fois par motif, et un
    second appel renvoie l'écriture existante. Renvoie None si un plafond
    ramène le montant à zéro.
    """
    now = now or timezone.now()
    source_type, source_id = source_key(source)
    lookup = {"user": user, "reason": reason, "source_type": source_type, "source_id": source_id}
    existing = PointTransaction.objects.filter(**lookup).first()
    if existing:
        return existing

    amount = POINTS[reason] if amount is None else amount
    amount = _capped_amount(user, reason, amount, now)
    if amount == 0:
        return None
    try:
        with transaction.atomic():
            txn = PointTransaction.objects.create(
                **lookup, amount=amount, level=level, created_at=now
            )
    except IntegrityError:
        # Une écriture concurrente pour la même source a gagné la course.
        return PointTransaction.objects.get(**lookup)
    if amount > 0:
        promote_new_member(user, now=now)
    return txn


def promote_new_member(user, *, now=None):
    """Nouveau → Membre dès 7 jours d'ancienneté et 30 points. Les niveaux
    suivants restent attribués à la main pour l'instant."""
    now = now or timezone.now()
    if (
        user.trust_level == user.TrustLevel.NEW
        and user.date_joined <= now - timedelta(days=MEMBER_MIN_DAYS)
        and balance(user) >= MEMBER_MIN_POINTS
    ):
        user.trust_level = user.TrustLevel.MEMBER
        user.save(update_fields=["trust_level"])
        notify(
            user,
            Notification.Kind.PROMOTION,
            "Tu es maintenant Membre",
            "Tes votes sur les exercices comptent désormais.",
            "/classements",
            now=now,
        )
        return True
    return False


def reverse(txn, *, now=None):
    """Annule une écriture par l'écriture opposée. Idempotent."""
    if txn.reason == Reason.REVERSAL:
        raise ValueError("On n'annule pas une annulation.")
    existing = PointTransaction.objects.filter(reverses=txn).first()
    if existing:
        return existing
    source_type, source_id = source_key(txn)
    return PointTransaction.objects.create(
        user=txn.user,
        amount=-txn.amount,
        reason=Reason.REVERSAL,
        source_type=source_type,
        source_id=source_id,
        level=txn.level,
        reverses=txn,
        created_at=now or timezone.now(),
    )


def points_from(user, reason, sources):
    """Total déjà crédité à `user` pour `reason` depuis ces objets (pour les plafonds par cible)."""
    sources = list(sources)
    if not sources:
        return 0
    source_type = sources[0]._meta.label_lower
    return (
        PointTransaction.objects.filter(
            user=user,
            reason=reason,
            source_type=source_type,
            source_id__in=[s.pk for s in sources],
        ).aggregate(total=Sum("amount"))["total"]
        or 0
    )


def _earned_from(target):
    """Écritures nées d'un exercice ou d'une solution : la publication, les votes reçus et, pour une
    solution, sa validation (y compris les +3 de l'auteur de l'exercice, et la justification d'un
    défi). Pour un exercice, aussi les +3 que son auteur a reçus par solution."""
    source_type, source_id = source_key(target)
    vote_ids = list(target.votes.values_list("pk", flat=True))
    earned = Q(source_type=source_type, source_id=source_id) | Q(
        source_type="content.vote", source_id__in=vote_ids
    )
    if source_type == "content.exercise" and target.author_id:
        earned |= Q(
            user_id=target.author_id,
            reason=Reason.EXERCISE_SOLVED,
            source_type="content.solution",
            source_id__in=list(target.solutions.values_list("pk", flat=True)),
        )
    session = getattr(target, "timed_session", None) if source_type == "content.solution" else None
    if session is not None:
        session_type, session_id = source_key(session)
        earned |= Q(reason=Reason.CHALLENGE_JUSTIFIED, source_type=session_type, source_id=session_id)
    return PointTransaction.objects.filter(earned).exclude(reason__in=[Reason.REVERSAL, Reason.PLAGIARISM_PENALTY])


def _standing(txn):
    """(écriture, annulation) où en est une écriture : annulée puis rétablie, elle peut l'être encore.
    L'annulation est None si les points sont acquis."""
    while True:
        reversal = PointTransaction.objects.filter(reverses=txn).first()
        if reversal is None:
            return txn, None
        source_type, source_id = source_key(reversal)
        restored = PointTransaction.objects.filter(
            reason=Reason.APPEAL_RESTORED, source_type=source_type, source_id=source_id
        ).first()
        if restored is None:
            return txn, reversal
        txn = restored


@transaction.atomic
def reverse_points_from(target, *, now=None):
    """Annule les points nés d'un exercice ou d'une solution retirés (_earned_from). Les
    solveurs d'un exercice retiré, de bonne foi, gardent les leurs."""
    standing = [_standing(txn) for txn in _earned_from(target)]
    return [reverse(txn, now=now) for txn, reversal in standing if reversal is None]


@transaction.atomic
def apply_plagiarism(solution, *, now=None):
    """Plagiat confirmé par un humain : annule tous les points issus de la solution
    (y compris ceux de l'auteur de l'exercice et des votes reçus), puis −50 à l'auteur."""
    reverse_points_from(solution, now=now)
    return award(
        solution.author,
        Reason.PLAGIARISM_PENALTY,
        solution,
        level=solution.exercise.primary_level,
        now=now,
    )


@transaction.atomic
def restore_points_from(target, *, now=None):
    """Appel accepté, ou copie validée à nouveau : rétablit les points annulés d'un contenu, et
    lève la pénalité de plagiat. Le ledger reste en ajout seul : on ajoute des écritures."""
    source_type, source_id = source_key(target)
    restored = [
        award(txn.user, Reason.APPEAL_RESTORED, reversal, amount=-reversal.amount, level=reversal.level, now=now)
        for txn, reversal in map(_standing, _earned_from(target))
        if reversal is not None
    ]
    penalty = PointTransaction.objects.filter(
        reason=Reason.PLAGIARISM_PENALTY, source_type=source_type, source_id=source_id, reversed_by__isnull=True
    ).first()
    if penalty:
        restored.append(reverse(penalty, now=now))
    return restored
