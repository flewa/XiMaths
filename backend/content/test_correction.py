"""Corrigé d'un exercice : lisible sur demande, et ce que l'ouverture change pour les points."""

import json
from datetime import timedelta

from django.utils import timezone

from catalog.models import Level
from content.editorial import EXERCISES
from content.models import CorrectionView, ModelCopyView
from content.tests import ContentTestCase, make_user
from training.models import Challenge, ChallengeTemplate


class CorrectionTests(ContentTestCase):
    def setUp(self):
        super().setUp()
        self.reader = make_user("lecteur")
        self.admin = make_user("equipe", is_staff=True, is_superuser=True)
        self.exercise.correction = "Par récurrence, $u_n = 2^n$."
        self.exercise.save()

    def detail(self):
        return self.client.get(f"/api/exercises/{self.exercise.pk}").json()

    def open(self):
        return self.client.post(f"/api/exercises/{self.exercise.pk}/correction/open")

    def test_visitors_read_it_and_lists_announce_it(self):
        self.assertEqual(self.detail()["correction"], "Par récurrence, $u_n = 2^n$.")
        self.assertFalse(self.detail()["correction_opened"])
        listed = self.client.get("/api/exercises").json()[0]
        self.assertTrue(listed["has_correction"])
        self.assertNotIn("correction", listed)
        self.assertEqual(self.open().status_code, 401)

    def test_a_copy_sent_after_opening_earns_nothing(self):
        self.client.force_login(self.reader)
        self.assertEqual(self.open().status_code, 204)
        self.assertEqual(self.open().status_code, 204)
        self.assertEqual(CorrectionView.objects.count(), 1)
        self.assertTrue(self.detail()["correction_opened"])
        after = self.publish(author=self.reader)
        self.assertTrue(after.after_model)
        # La copie modèle, elle, reste fermée tant que rien n'a été envoyé.
        self.assertFalse(ModelCopyView.objects.exists())

    def test_a_copy_sent_before_keeps_its_points(self):
        before = self.publish(author=self.reader)
        self.client.force_login(self.reader)
        self.open()
        before.refresh_from_db()
        self.assertFalse(before.after_model)

    def test_hidden_while_the_exercise_is_the_daily_challenge(self):
        template = ChallengeTemplate.objects.create(
            exercise=self.exercise, statement="{{a}}", parameters={"a": [2]}, answer="a"
        )
        now = timezone.now()
        Challenge.objects.create(
            level=Level.objects.get(code=self.exercise.primary_level.code),
            date=timezone.localdate(),
            template=template,
            opens_at=now,
            closes_at=now + timedelta(hours=1),
        )
        detail = self.detail()
        self.assertEqual((detail["correction"], detail["has_correction"]), ("", False))

    def test_the_team_edits_it(self):
        self.client.force_login(self.admin)
        url = f"/api/panel/exercises/{self.exercise.pk}"
        current = self.client.get(url).json()
        payload = {key: current[key] for key in ("title", "statement", "hints", "final_answer", "difficulty", "primary_level", "levels", "topics")}
        put = lambda **extra: self.client.put(url, json.dumps({**payload, "reason": "Coquille.", **extra}), "application/json")  # noqa: E731
        self.assertEqual(put(correction="Nouveau.").json()["correction"], "Nouveau.")
        self.assertEqual(put().json()["correction"], "Nouveau.")
        self.assertEqual(put(correction=r"\def\a{b}").status_code, 422)

    def test_editorial_corrections_match_their_exercises(self):
        corrected = [spec for spec in EXERCISES if spec.get("correction")]
        self.assertGreaterEqual(len(corrected), 60)
        for spec in corrected:
            with self.subTest(spec["title"]):
                self.assertGreater(len(spec["correction"]), 300)
                # Le site n'affiche pas les tableaux Markdown.
                self.assertNotIn("\n|", spec["correction"])
                # Chaque formule ouverte est refermée.
                self.assertEqual(spec["correction"].replace("$$", "").count("$") % 2, 0)
                self.assertEqual(spec["correction"].count("$$") % 2, 0)
