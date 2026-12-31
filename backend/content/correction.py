"""Corrigé d'un exercice. L'ouvrir se choisit : le membre n'envoie alors plus de copie sur cet
exercice, ni en libre, ni en temps limité, ni au défi du jour, et n'y gagne plus de points. Le
texte ne part donc du serveur qu'une fois ouvert ; la page de l'exercice dit seulement qu'il
existe. Il faut un compte à l'adresse confirmée, sans quoi rien ne pourrait être retenu.

Il reste fermé tant que le lire fausserait une copie déjà partie : en relecture, en temps limité,
ou suivie d'une question de compréhension. Et pour tous, le jour où l'exercice est le défi."""

from typing import Literal

from django.db.models import Q
from django.shortcuts import get_object_or_404
from django.utils import timezone
from ninja import Router, Schema
from ninja.errors import HttpError
from ninja.security import django_auth

from accounts.permissions import contributor
from config.errors import RuleError
from moderation.comprehension import points_on_hold
from training.models import Challenge, TimedSession

from .models import CorrectionView, Exercise, Solution

router = Router(tags=["corrigé"])

CLOSED = "Tu as ouvert le corrigé de cet exercice : tu ne peux plus y envoyer de copie."
LOCKS = {
    "defi": "Cet exercice est le défi du jour : le corrigé s'ouvrira demain.",
    "chrono": "Termine d'abord ton entraînement en cours sur cet exercice.",
    "relecture": "Ta copie est en relecture : le corrigé s'ouvrira une fois la décision rendue.",
    "question": "La question posée sur ta copie n'est pas encore réglée : le corrigé s'ouvrira après.",
}


def views(user, exercise):
    """Ouvertures du corrigé par ce membre, celles d'un doublon fusionné comprises."""
    return CorrectionView.objects.filter(Q(exercise=exercise) | Q(exercise__merged_into=exercise), user=user)


def require_unopened(user, exercise):
    """À appeler avant tout ce qui mène à une copie."""
    if views(user, exercise).exists():
        raise RuleError(CLOSED)


def lock_of(user, exercise, *, now=None):
    """Ce qui garde le corrigé fermé pour l'instant : une clé de LOCKS, ou une chaîne vide."""
    now = now or timezone.now()
    if Challenge.objects.filter(template__exercise=exercise, opens_at__lte=now, closes_at__gt=now).exists():
        return "defi"
    Session = TimedSession.Status
    if TimedSession.objects.filter(user=user, exercise=exercise, status__in=[Session.RUNNING, Session.PAUSED]).exists():
        return "chrono"
    mine = Solution.objects.filter(exercise=exercise, author=user)
    if mine.filter(status=Solution.Status.UNDER_REVIEW).exists():
        return "relecture"
    if any(points_on_hold(solution) for solution in mine.filter(status=Solution.Status.VALIDATED)):
        return "question"
    return ""


class CorrectionOut(Schema):
    opened: bool
    # Vide s'il peut s'ouvrir, ou s'il l'est déjà.
    lock: Literal["", "defi", "chrono", "relecture", "question"]
    # Le texte, une fois ouvert.
    body: str


def corrected(exercise_id):
    exercise = get_object_or_404(Exercise, pk=exercise_id, status=Exercise.Status.PUBLISHED)
    if not exercise.correction:
        raise HttpError(404, "Pas de corrigé pour cet exercice.")
    return exercise


def describe(user, exercise):
    opened = views(user, exercise).exists()
    return {
        "opened": opened,
        "lock": "" if opened else lock_of(user, exercise),
        "body": exercise.correction if opened else "",
    }


@router.get("/exercises/{int:exercise_id}/correction", response=CorrectionOut, auth=django_auth)
def get_correction(request, exercise_id: int):
    return describe(request.auth, corrected(exercise_id))


@router.post("/exercises/{int:exercise_id}/correction/open", response=CorrectionOut, auth=django_auth)
def open_correction(request, exercise_id: int):
    """Ouvre le corrigé, une fois pour toutes."""
    user = contributor(request)
    exercise = corrected(exercise_id)
    if not views(user, exercise).exists():
        lock = lock_of(user, exercise)
        if lock:
            raise RuleError(LOCKS[lock])
        CorrectionView.objects.get_or_create(exercise=exercise, user=user)
    return describe(user, exercise)
