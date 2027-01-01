"""API de la progression : classements, badges, profils publics, série et objectifs."""

from datetime import date, datetime, timedelta
from typing import Literal

from django.contrib.auth import get_user_model
from django.db.models import Count, Q
from django.shortcuts import get_object_or_404
from django.utils import timezone
from ninja import Router, Schema
from ninja.errors import HttpError
from ninja.security import django_auth
from pydantic import Field

from accounts.profile import avatar_of, team_role
from accounts.schemas import AvatarOut, BadgeRefOut, featured_refs
from catalog.models import Level, Topic
from content.api import ExerciseSummary, published_exercises
from content.models import Exercise, Review, Solution
from content.services import review_progress

from . import skills, streaks
from .badges import BADGES, BADGES_BY_SLUG, next_badges
from .models import Goal, UserBadge, WeeklyStreak
from .rankings import TOP_SIZE, Week, absence_reason, neighbourhood, points_by_user, standings
from .services import balance

router = Router(tags=["progression"])
User = get_user_model()

GLOBAL = "global"
PANTHEON = "pantheon"


class EntryOut(Schema):
    rank: int
    username: str
    declared_level: str | None
    points: int
    is_me: bool
    avatar: AvatarOut
    # Vitrine du membre : jusqu'à trois badges, affichés en petit à côté du pseudo.
    featured_badges: list[BadgeRefOut]


class MyPositionOut(Schema):
    rank: int | None
    points: int | None
    message: str | None = None
    # Voisins de chaque côté, quand le visiteur est hors du top 50.
    neighbours: list[EntryOut] = []


class LeaderboardOut(Schema):
    board: str
    board_label: str
    week: str | None
    week_start: date | None
    week_end: date | None
    final: bool
    previous_week: str | None
    next_week: str | None
    peers_level: str | None
    total: int
    top: list[EntryOut]
    me: MyPositionOut | None


class BadgeOut(Schema):
    slug: str
    name: str
    criterion: str
    available: bool
    holders: int
    awarded_at: datetime | None


class EarnedBadgeOut(Schema):
    slug: str
    name: str
    criterion: str
    awarded_at: datetime


class TopicLinkOut(Schema):
    slug: str
    name: str


class MemberOut(Schema):
    username: str
    is_me: bool
    declared_level: str | None
    declared_level_name: str | None
    trust_level: str
    # Rôle dans l'équipe, annoncé à côté du pseudo ; vide pour les autres membres.
    role: Literal["", "moderateur", "administrateur"]
    joined: date
    bio: str
    avatar: AvatarOut
    # Dessin choisi en bannière ; vide, le site prend celui d'un chapitre favori.
    banner: str
    # Vitrine choisie par le membre, puis tous ses badges.
    featured_badges: list[EarnedBadgeOut]
    favorite_topics: list[TopicLinkOut]
    # Absents si le membre a masqué sa présence dans les classements.
    points: int | None
    contributor_level: int | None
    exercises_published: int
    solutions_validated: int
    reviews_done: int
    streak_weeks: int
    badges: list[EarnedBadgeOut]
    # Ses derniers exercices publiés : les solutions, elles, restent privées.
    recent_exercises: list[ExerciseSummary]


def _viewer(request):
    return request.user if request.user.is_authenticated else None


@router.get("/leaderboards", response=LeaderboardOut)
def leaderboard(request, board: str = GLOBAL, week: str | None = None, peers: bool = False):
    """Classement hebdomadaire global ou par niveau (code du niveau), ou Panthéon des
    points cumulés. Top 50, puis la position du visiteur et ses 5 voisins de chaque côté.
    `peers` : seulement ceux qui ont déclaré le même niveau que le visiteur."""
    viewer = _viewer(request)
    level = current = None
    if board != PANTHEON:
        if board != GLOBAL:
            level = Level.objects.filter(code=board).first()
            if level is None:
                raise HttpError(404, "Classement inconnu.")
        try:
            current = Week.parse(week) if week else Week.containing()
        except ValueError:
            raise HttpError(422, "Semaine invalide : format attendu 2026-W44.")
    peers_level = viewer.declared_level if peers and viewer and viewer.declared_level_id else None
    entries = standings(week=current, level=level, peers_level=peers_level)

    viewer_id = viewer.pk if viewer else None
    shown = [entry.user_id for entry in entries[:TOP_SIZE]]
    if viewer:
        shown += [entry.user_id for entry in neighbourhood(entries, viewer.pk)[1]]
    profiles = {user.pk: user for user in User.objects.filter(pk__in=shown).only("username", "avatar_color", "avatar_symbol", "featured_badges")}

    def out(entry):
        profile = profiles.get(entry.user_id)
        return {
            "rank": entry.rank,
            "username": entry.username,
            "declared_level": entry.declared_level,
            "points": entry.points,
            "is_me": entry.user_id == viewer_id,
            "avatar": avatar_of(profile) if profile else {"color": "sable", "symbol": entry.username[:1].upper(), "custom_symbol": False},
            "featured_badges": featured_refs(profile) if profile else [],
        }

    me = None
    if viewer:
        index, around = neighbourhood(entries, viewer.pk)
        if index is None:
            where = f"en {level.code}" if level else ""
            me = {"rank": None, "points": None, "message": absence_reason(viewer, week=current, where=where)}
        else:
            me = {
                "rank": entries[index].rank,
                "points": entries[index].points,
                "neighbours": [out(entry) for entry in around] if index >= TOP_SIZE else [],
            }

    following = current.shifted(1) if current else None
    return {
        "board": board,
        "board_label": "Panthéon" if board == PANTHEON else (level.name if level else "Global"),
        "week": current.label if current else None,
        "week_start": current.monday if current else None,
        "week_end": current.sunday if current else None,
        "final": current.is_final() if current else False,
        "previous_week": current.shifted(-1).label if current else None,
        "next_week": following.label if following and following <= Week.containing() else None,
        "peers_level": peers_level.code if peers_level else None,
        "total": len(entries),
        "top": [out(entry) for entry in entries[:TOP_SIZE]],
        "me": me,
    }


@router.get("/badges", response=list[BadgeOut])
def list_badges(request):
    """Tous les badges, avec leur critère, le nombre de détenteurs et ta date d'obtention."""
    viewer = _viewer(request)
    holders = dict(UserBadge.objects.values("badge").annotate(n=Count("pk")).values_list("badge", "n"))
    mine = (
        dict(UserBadge.objects.filter(user=viewer).values_list("badge", "awarded_at")) if viewer else {}
    )
    return [
        {
            "slug": badge.slug,
            "name": badge.name,
            "criterion": badge.criterion,
            "available": badge.earned is not None,
            "holders": holders.get(badge.slug, 0),
            "awarded_at": mine.get(badge.slug),
        }
        for badge in BADGES
    ]


# Derniers exercices publiés montrés sur un profil, dans leur onglet.
RECENT_EXERCISES = 30


def _earned_out(earned):
    badge = BADGES_BY_SLUG[earned.badge]
    return {"slug": earned.badge, "name": badge.name, "criterion": badge.criterion, "awarded_at": earned.awarded_at}


@router.get("/members/{username}", response=MemberOut)
def member(request, username: str):
    user = get_object_or_404(User.objects.select_related("declared_level"), username=username, is_active=True)
    viewer = _viewer(request)
    points = balance(user) if user.leaderboard_visible else None
    earned = {badge.badge: badge for badge in user.badges.all() if badge.badge in BADGES_BY_SLUG}
    return {
        "username": user.username,
        "is_me": viewer is not None and viewer.pk == user.pk,
        "declared_level": user.declared_level.code if user.declared_level else None,
        "declared_level_name": user.declared_level.name if user.declared_level else None,
        "trust_level": User.TrustLevel(user.trust_level).label,
        "role": team_role(user),
        "joined": user.date_joined.date(),
        "bio": user.bio,
        "avatar": avatar_of(user),
        "banner": user.banner,
        "featured_badges": [_earned_out(earned[slug]) for slug in user.featured_badges if slug in earned],
        "favorite_topics": list(user.favorite_topics.values("slug", "name")),
        "points": points,
        # Le niveau trahirait les points : masqué avec eux.
        "contributor_level": skills.contributor_level(points)["level"] if points is not None else None,
        "exercises_published": Exercise.objects.filter(
            author=user, status=Exercise.Status.PUBLISHED
        ).count(),
        "solutions_validated": Solution.objects.filter(
            author=user, status=Solution.Status.VALIDATED
        ).count(),
        "reviews_done": Review.objects.filter(reviewer=user).exclude(submitted_at=None).count(),
        "streak_weeks": streaks.streak_length(user),
        "badges": [_earned_out(badge) for badge in sorted(earned.values(), key=lambda b: b.awarded_at)],
        "recent_exercises": list(
            published_exercises().filter(author=user).order_by("-published_at")[:RECENT_EXERCISES]
        ),
    }


# ---------------------------------------------------------------- série et objectifs


class DayOut(Schema):
    date: date
    active: bool
    future: bool


class WeekRecordOut(Schema):
    week: str
    week_start: date
    goal: int
    active_days: int
    status: str
    status_label: str


class GoalOut(Schema):
    id: int
    kind: str
    title: str
    target: int
    done: int
    deadline: date
    topic: str | None
    per_week: bool


class VacationOut(Schema):
    start: date
    end: date


class ContributorOut(Schema):
    level: int
    points: int
    floor: int
    next: int | None


class SuggestionOut(Schema):
    id: int
    title: str
    difficulty: int


class SkillOut(Schema):
    topic: str
    slug: str
    mastery: float
    solved: int
    target: int
    next: SuggestionOut | None

    @staticmethod
    def resolve_topic(obj):
        return obj["topic"].name

    @staticmethod
    def resolve_slug(obj):
        return obj["topic"].slug

    @staticmethod
    def resolve_mastery(obj):
        return round(obj["mastery"], 1)


class SummaryOut(Schema):
    # Exercices différents réussis (solution validée, hors solution générée par IA).
    validated_exercises: int
    copies_sent: int
    in_review: int
    needs_work: int
    points_week: int
    reviews_done: int


class CopyOut(Schema):
    """Une copie envoyée, vue par son auteur : où elle en est."""

    id: int
    exercise_id: int
    exercise_title: str
    status: str
    reviews_done: int
    reviews_expected: int
    published_at: datetime | None
    validated_at: datetime | None


class BadgeProgressOut(Schema):
    slug: str
    name: str
    criterion: str
    done: int
    target: int


class ProgressOut(Schema):
    week: str
    goal_days: int
    days: list[DayOut]
    active_days: int
    achieved: bool
    streak: int
    jokers_left: int
    vacation: VacationOut | None
    history: list[WeekRecordOut]
    goals: list[GoalOut]
    contributor: ContributorOut
    skills: list[SkillOut]
    summary: SummaryOut
    copies: list[CopyOut]
    next_badges: list[BadgeProgressOut]


# Copies montrées : d'abord celles à reprendre, puis celles en cours, puis les validées.
COPIES_SHOWN = 8
COPY_ORDER = {
    Solution.Status.NEEDS_WORK: 0,
    Solution.Status.UNDER_REVIEW: 1,
    Solution.Status.VALIDATED: 2,
}


def _finished(user):
    """Copies à reprendre qui ne peuvent plus l'être : leur auteur a ouvert le corrigé."""
    return Q(status=Solution.Status.NEEDS_WORK, exercise__in=user.correction_views.values("exercise"))


def _summary(user, week):
    sent = Solution.objects.filter(author=user).exclude(status__in=[Solution.Status.DRAFT, Solution.Status.HIDDEN])
    by_status = dict(sent.values_list("status").annotate(count=Count("pk")))
    validated = (
        sent.filter(status=Solution.Status.VALIDATED)
        .exclude(ai_usage=Solution.AiUsage.GENERATED)
        .values_list("exercise_id", "exercise__merged_into_id")
    )
    return {
        # Un exercice fusionné compte avec son canonique : deux doublons, un exercice.
        "validated_exercises": len({merged or exercise for exercise, merged in validated}),
        "copies_sent": sum(by_status.values()),
        "in_review": by_status.get(Solution.Status.UNDER_REVIEW, 0),
        "needs_work": sent.filter(status=Solution.Status.NEEDS_WORK).exclude(_finished(user)).count(),
        "points_week": points_by_user(week=week, user=user).get(user.pk, 0),
        "reviews_done": Review.objects.filter(reviewer=user).exclude(submitted_at=None).count(),
    }


def _copies(user):
    recent = (
        Solution.objects.filter(author=user, status__in=list(COPY_ORDER))
        .exclude(_finished(user))
        .select_related("exercise")
        .order_by("-published_at")[: COPIES_SHOWN * 3]
    )
    shown = sorted(recent, key=lambda solution: COPY_ORDER[solution.status])[:COPIES_SHOWN]
    copies = []
    for solution in shown:
        done, expected = review_progress(solution)
        copies.append(
            {
                "id": solution.pk,
                "exercise_id": solution.exercise_id,
                "exercise_title": solution.exercise.title,
                "status": solution.status,
                "reviews_done": done,
                "reviews_expected": expected,
                "published_at": solution.published_at,
                "validated_at": solution.validated_at,
            }
        )
    return copies


def _goal_out(goal, now):
    done, target = streaks.goal_progress(goal, now=now)
    return {
        "id": goal.pk,
        "kind": goal.kind,
        "title": goal.title,
        "target": target,
        "done": done,
        "deadline": goal.deadline,
        "topic": goal.topic.name if goal.topic else None,
        "per_week": goal.kind == Goal.Kind.TIMED_WEEKLY,
    }


@router.get("/progress", response=ProgressOut, auth=django_auth)
def progress(request):
    """Semaine en cours, série, jokers, mode vacances, objectifs personnels, niveau de
    contributeur et carte de compétences."""
    user = request.auth
    now = timezone.now()
    today = timezone.localdate(now)
    week = Week.containing(now)
    active = streaks.active_days(user, week.start, week.end)
    vacation = streaks.current_vacation(user, today)
    history = WeeklyStreak.objects.filter(user=user)[:12]
    achieved = len(active) >= user.weekly_goal_days
    return {
        "week": week.label,
        "goal_days": user.weekly_goal_days,
        "days": [
            {"date": day, "active": day in active, "future": day > today}
            for day in (week.monday + timedelta(days=offset) for offset in range(7))
        ],
        "active_days": len(active),
        "achieved": achieved,
        # La semaine en cours compte dès que l'objectif est atteint.
        "streak": streaks.streak_length(user) + (1 if achieved else 0),
        "jokers_left": max(0, streaks.JOKERS_PER_MONTH - streaks.jokers_used(user, today)),
        "vacation": vacation and {"start": vacation[0], "end": vacation[1]},
        "history": [
            {
                "week": record.week,
                "week_start": Week.parse(record.week).monday,
                "goal": record.goal,
                "active_days": record.active_days,
                "status": record.status,
                "status_label": record.get_status_display(),
            }
            for record in history
        ],
        "goals": [
            _goal_out(goal, now)
            for goal in Goal.objects.filter(user=user, deadline__gte=today).select_related("topic")
        ],
        "contributor": skills.contributor_level(balance(user)),
        "skills": skills.skills_map(user),
        "summary": _summary(user, week),
        "copies": _copies(user),
        "next_badges": [
            {"slug": badge.slug, "name": badge.name, "criterion": badge.criterion, "done": done, "target": target}
            for badge, done, target in next_badges(user)
        ],
    }


class WeeklyGoalIn(Schema):
    days: int = Field(ge=2, le=7)


@router.put("/progress/goal", response={204: None}, auth=django_auth)
def weekly_goal(request, payload: WeeklyGoalIn):
    streaks.set_goal(request.auth, payload.days)
    return 204, None


class VacationIn(Schema):
    until: date


@router.post("/progress/vacation", response={204: None}, auth=django_auth)
def start_vacation(request, payload: VacationIn):
    """Mode examens ou vacances : la série est suspendue, 4 semaines au plus."""
    streaks.start_vacation(request.auth, payload.until)
    return 204, None


@router.delete("/progress/vacation", response={204: None}, auth=django_auth)
def end_vacation(request):
    streaks.end_vacation(request.auth)
    return 204, None


class GoalIn(Schema):
    kind: Literal["solutions", "chrono_semaine"]
    target: int = Field(ge=1, le=200)
    deadline: date
    title: str = Field(default="", max_length=120)
    topic: str | None = Field(None, description="Slug du chapitre.")


@router.post("/goals", response={201: GoalOut}, auth=django_auth)
def create_goal(request, payload: GoalIn):
    topic = get_object_or_404(Topic, slug=payload.topic) if payload.topic else None
    goal = streaks.create_goal(
        request.auth,
        kind=payload.kind,
        target=payload.target,
        deadline=payload.deadline,
        title=payload.title,
        topic=topic,
    )
    return 201, _goal_out(goal, timezone.now())


@router.delete("/goals/{int:goal_id}", response={204: None}, auth=django_auth)
def delete_goal(request, goal_id: int):
    get_object_or_404(Goal, pk=goal_id, user=request.auth).delete()
    return 204, None
