"""« L'exercice de la semaine » par email : double accord, un envoi par semaine, départ en un clic."""

import json
import re
from datetime import datetime, timedelta

from django.core import mail
from django.core.cache import cache
from django.utils import timezone

from accounts.services import delete_account
from catalog.models import Level
from content.management.commands.run_jobs import weekly_exercises
from content.tests import ContentTestCase, make_user

from .models import WeeklyExerciseSubscription as Subscription
from .weekly_exercise import purge_unconfirmed

MONDAY = timezone.make_aware(datetime(2027, 1, 11, 9))


class WeeklyExerciseTests(ContentTestCase):
    def setUp(self):
        super().setUp()
        cache.clear()
        self.level = Level.objects.get(code="L1")
        self.exercise.levels.add(self.level)

    def ask(self, email="camille@example.com", level="L1"):
        payload = json.dumps({"email": email, "level": level})
        return self.client.post("/api/weekly-exercise", payload, content_type="application/json")

    def confirm(self, token=None):
        token = token or re.search(r"confirmer=(\S+)", mail.outbox[-1].body)[1]
        return self.client.post("/api/weekly-exercise/confirm", json.dumps({"token": token}), content_type="application/json")

    def test_nothing_is_sent_before_the_address_agrees(self):
        self.assertEqual(self.ask(" Camille@Example.com ").status_code, 204)
        self.assertEqual(mail.outbox[0].to, ["camille@example.com"])
        self.assertEqual(weekly_exercises(MONDAY), 0)
        self.assertEqual(self.confirm().json(), {"level": self.level.name})
        self.assertEqual(weekly_exercises(MONDAY), 1)
        sent = mail.outbox[-1]
        self.assertIn(self.exercise.title, sent.subject)
        self.assertIn(f"/exercices/{self.exercise.pk}", sent.body)
        # Une fois par semaine, le lundi, hors heures calmes.
        self.assertEqual(weekly_exercises(MONDAY + timedelta(hours=1)), 0)
        self.assertEqual(weekly_exercises(MONDAY + timedelta(days=1)), 0)
        self.assertEqual(weekly_exercises(MONDAY + timedelta(days=7)), 1)

    def test_asking_again_says_nothing_and_does_not_flood(self):
        self.ask()
        self.assertEqual(self.ask().status_code, 204)
        self.assertEqual(len(mail.outbox), 1)

    def test_a_confirmed_member_changes_level_only_by_confirming(self):
        self.ask()
        self.confirm()
        Subscription.objects.update(asked_at=timezone.now() - timedelta(hours=1))
        self.ask(level="L2")
        self.assertEqual(Subscription.objects.get().level.code, "L1")
        self.confirm()
        self.assertEqual(Subscription.objects.get().level.code, "L2")

    def test_leaving_erases_the_address(self):
        self.ask()
        self.confirm()
        weekly_exercises(MONDAY)
        link = mail.outbox[-1].extra_headers["List-Unsubscribe"].strip("<>")
        path = link[link.index("/api") :]
        # Gmail appelle le lien en POST ; une personne le suit en GET.
        self.assertIn("exercice=1", self.client.post(path)["Location"])
        self.assertFalse(Subscription.objects.exists())
        self.assertIn("exercice=1", self.client.get(path)["Location"])
        self.assertIn("erreur=1", self.client.get("/api/weekly-exercise/leave?token=faux")["Location"])

    def test_bad_requests_are_refused(self):
        self.assertEqual(self.ask(email="camille").status_code, 422)
        self.assertEqual(self.ask(level="ZZ").status_code, 422)
        self.assertEqual(self.confirm("faux").status_code, 400)
        self.assertEqual(mail.outbox, [])

    def test_a_request_never_confirmed_is_erased(self):
        self.ask()
        self.assertEqual(purge_unconfirmed(), 0)
        self.assertEqual(purge_unconfirmed(now=timezone.now() + timedelta(days=8)), 1)

    def test_deleting_the_account_stops_it_too(self):
        user = make_user("camille")
        self.ask(user.email)
        delete_account(user)
        self.assertFalse(Subscription.objects.exists())
