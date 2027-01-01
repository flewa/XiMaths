"""Corrigé d'un exercice : ouvert, il ferme l'envoi de copies et les points sur cet exercice."""

import json
from datetime import timedelta

from django.utils import timezone

from accounts.services import delete_account, export_user_data
from config.errors import RuleError
from gamification.services import balance
from moderation.models import ComprehensionQuestion
from training import challenges
from training import services as training
from training.models import Challenge, ChallengeTemplate, TimedSession

from .correction import CLOSED, LOCKS
from .models import CorrectionView, Exercise, Solution
from .services import publish_solution
from .test_photos import PhotoTestCase
from .tests import make_user

TEXT = "Par récurrence, $u_n = 2^n$."


class CorrectionTestCase(PhotoTestCase):
    def setUp(self):
        super().setUp()
        Exercise.objects.filter(pk=self.exercise.pk).update(correction=TEXT)
        self.exercise.refresh_from_db()
        self.url = f"/api/exercises/{self.exercise.pk}/correction"

    def open(self, user=None):
        self.client.force_login(user or self.student)
        return self.client.post(f"{self.url}/open")

    def lock(self, user=None):
        self.client.force_login(user or self.student)
        state = self.client.get(self.url).json()
        self.assertEqual(state["body"], "")
        return state["lock"]


class ReadingTests(CorrectionTestCase):
    def test_the_text_only_leaves_the_server_once_opened(self):
        self.client.logout()
        for path in (f"/api/exercises/{self.exercise.pk}", "/api/exercises", "/api/feed"):
            response = self.client.get(path)
            self.assertNotIn("récurrence", response.content.decode(), path)
        self.assertTrue(self.client.get("/api/exercises").json()[0]["has_correction"])
        self.assertEqual(self.client.get(self.url).status_code, 401)
        self.assertEqual(self.client.post(f"{self.url}/open").status_code, 401)

        self.client.force_login(self.student)
        self.assertEqual(self.client.get(self.url).json(), {"opened": False, "lock": "", "body": ""})
        self.assertFalse(CorrectionView.objects.exists())
        self.assertEqual(self.open().json(), {"opened": True, "lock": "", "body": TEXT})
        self.assertEqual(self.open().json()["body"], TEXT)
        self.assertEqual(self.client.get(self.url).json()["body"], TEXT)
        self.assertEqual(CorrectionView.objects.count(), 1)

    def test_an_exercise_without_one_says_so(self):
        other = self.make_exercise()
        self.client.force_login(self.student)
        self.assertFalse(self.client.get(f"/api/exercises/{other.pk}").json()["has_correction"])
        self.assertEqual(self.client.get(f"/api/exercises/{other.pk}/correction").status_code, 404)
        self.assertEqual(self.client.post(f"/api/exercises/{other.pk}/correction/open").status_code, 404)

    def test_it_takes_a_confirmed_address(self):
        fresh = make_user("nouveau", level="L1")
        self.assertEqual(self.open(fresh).status_code, 403)
        self.assertFalse(CorrectionView.objects.exists())


class ClosingTests(CorrectionTestCase):
    """Une fois le corrigé ouvert, plus aucun chemin ne mène à une copie."""

    def assertClosed(self, response):
        self.assertEqual((response.status_code, response.json()["detail"]), (409, CLOSED))

    def test_no_copy_can_be_sent(self):
        token = self.open_upload()
        self.send(token)
        self.open()
        self.assertClosed(self.propose(token))
        self.assertClosed(self.client.post(f"/api/exercises/{self.exercise.pk}/photo-uploads"))
        self.assertFalse(Solution.objects.filter(author=self.student).exists())
        # Les autres exercices, et les autres membres, ne sont pas touchés.
        other = self.make_exercise()
        self.assertEqual(self.client.post(f"/api/exercises/{other.pk}/photo-uploads").status_code, 201)

    def test_no_timed_session_nor_challenge(self):
        self.open()
        with self.assertRaisesMessage(RuleError, CLOSED):
            training.start(self.student, self.exercise, minutes=30)
        template = ChallengeTemplate.objects.create(
            exercise=self.exercise, statement="Calculer ${{a}} + 1$.", parameters={"a": [1, 2]}, answer="a + 1"
        )
        fan = make_user("fan", level="L1", daily_challenge_notifications=True)
        CorrectionView.objects.create(exercise=self.exercise, user=fan)
        [challenge] = challenges.open_challenges()
        self.assertEqual(challenge.template, template)
        self.assertFalse(fan.notifications.exists())
        with self.assertRaisesMessage(RuleError, CLOSED):
            challenges.start(self.student, challenge)
        self.client.force_login(self.student)
        [shown] = self.client.get("/api/challenges/today").json()
        self.assertTrue(shown["correction_opened"])
        self.client.logout()
        self.assertFalse(self.client.get("/api/challenges/today").json()[0]["correction_opened"])

    def test_a_copy_to_redo_stays_as_it_is(self):
        solution = self.publish()
        Solution.objects.filter(pk=solution.pk).update(status=Solution.Status.NEEDS_WORK)
        token = self.open_upload()
        self.send(token)
        self.open()
        response = self.client.post(
            f"/api/solutions/{solution.pk}/revise", json.dumps({"photo_upload": token}), content_type="application/json"
        )
        self.assertClosed(response)
        solution.refresh_from_db()
        self.assertEqual(solution.status, Solution.Status.NEEDS_WORK)

    def test_a_copy_to_redo_leaves_the_to_do_list(self):
        solution = self.publish()
        Solution.objects.filter(pk=solution.pk).update(status=Solution.Status.NEEDS_WORK)
        self.client.force_login(self.student)
        before = self.client.get("/api/progress").json()
        self.assertEqual((before["summary"]["needs_work"], len(before["copies"])), (1, 1))
        self.open()
        after = self.client.get("/api/progress").json()
        self.assertEqual((after["summary"]["needs_work"], after["copies"]), (0, []))
        self.assertEqual(after["summary"]["copies_sent"], 1)

    def test_the_model_copy_stays_for_those_who_sent_theirs(self):
        other = make_user("yanis", level="L1", email_verified_at=timezone.now())
        model = self.publish(author=other)
        self.validate(model)
        Solution.objects.filter(pk=model.pk).update(model_consent=True, model_at=timezone.now())
        url = f"/api/exercises/{self.exercise.pk}/model-copy"
        self.client.force_login(self.student)
        self.assertFalse(self.client.get(url).json()["can_open"])
        # Son auteur n'a accepté de la montrer qu'aux membres qui ont envoyé la leur.
        self.open()
        self.assertFalse(self.client.get(url).json()["can_open"])

        # Qui a envoyé la sienne la lit, et n'y perd rien : il ne peut plus en envoyer.
        sent = self.publish()
        Solution.objects.filter(pk=sent.pk).update(status=Solution.Status.NEEDS_WORK)
        state = self.client.get(url).json()
        self.assertEqual((state["can_open"], state["costs_points"]), (True, False))

    def test_a_duplicate_does_not_reopen_the_way(self):
        # Le corrigé lu sur un doublon, fusionné ensuite avec l'exercice d'origine.
        merged = self.make_exercise()
        CorrectionView.objects.create(exercise=merged, user=self.student)
        Exercise.objects.filter(pk=merged.pk).update(status=Exercise.Status.MERGED, merged_into=self.exercise)
        self.client.force_login(self.student)
        self.assertClosed(self.client.post(f"/api/exercises/{self.exercise.pk}/photo-uploads"))

    def test_a_copy_that_slipped_through_earns_nothing(self):
        solution = Solution.objects.create(exercise=self.exercise, author=self.student, body="…")
        CorrectionView.objects.create(exercise=self.exercise, user=self.student)
        publish_solution(solution)
        self.validate(solution)
        self.assertEqual(solution.status, Solution.Status.VALIDATED)
        self.assertEqual(balance(self.student), 0)


class LockTests(CorrectionTestCase):
    """Il ne s'ouvre pas pendant qu'une copie est jugée ou s'écrit."""

    def assertLocked(self, reason, user=None):
        self.assertEqual(self.lock(user), reason)
        response = self.open(user)
        self.assertEqual((response.status_code, response.json()["detail"]), (409, LOCKS[reason]))

    def test_while_the_copy_is_under_review_then_open_with_its_points_kept(self):
        solution = self.publish()
        self.assertLocked("relecture")
        self.validate(solution)
        earned = balance(self.student)
        self.assertGreater(earned, 0)
        self.assertEqual(self.open().status_code, 200)
        self.assertEqual(balance(self.student), earned)

    def test_during_a_timed_session(self):
        session = training.start(self.student, self.exercise, minutes=30)
        self.assertLocked("chrono")
        training.pause(session)
        self.assertLocked("chrono")
        training.abandon(session)
        self.assertEqual(self.open().status_code, 200)

    def test_for_everyone_while_it_is_the_daily_challenge(self):
        template = ChallengeTemplate.objects.create(
            exercise=self.exercise, statement="Calculer ${{a}} + 1$.", parameters={"a": [1, 2]}, answer="a + 1"
        )
        now = timezone.now()
        challenge = Challenge.objects.create(
            level=self.exercise.primary_level,
            date=timezone.localdate(),
            template=template,
            opens_at=now - timedelta(hours=1),
            closes_at=now + timedelta(hours=1),
        )
        self.assertLocked("defi")
        # Parti juste avant minuit, un défi se finit après : son corrigé attend encore.
        TimedSession.objects.create(
            user=self.student, exercise=self.exercise, challenge=challenge, parameters={"a": 1}, duration_s=1800, started_at=now, last_tick_at=now
        )
        Challenge.objects.update(closes_at=now)
        self.assertLocked("chrono")

    def test_while_a_question_holds_the_points(self):
        solution = self.publish()
        self.validate(solution)
        question = ComprehensionQuestion.objects.create(
            solution=solution, user=self.student, integrity_score=0.8, status=ComprehensionQuestion.Status.SENT
        )
        self.assertLocked("question")
        question.delete()
        self.assertEqual(self.lock(), "")


class TeamAndDataTests(CorrectionTestCase):
    def test_the_team_edits_it(self):
        self.client.force_login(make_user("equipe", is_staff=True, is_superuser=True))
        url = f"/api/panel/exercises/{self.exercise.pk}"
        current = self.client.get(url).json()
        self.assertEqual(current["correction"], TEXT)
        kept = ("title", "statement", "hints", "final_answer", "difficulty", "primary_level", "levels", "topics")

        def put(**extra):
            payload = {**{key: current[key] for key in kept}, "reason": "Coquille.", **extra}
            return self.client.put(url, json.dumps(payload), content_type="application/json")

        self.assertEqual(put(correction="Nouveau.").json()["correction"], "Nouveau.")
        self.assertEqual(put().json()["correction"], "Nouveau.")
        self.assertEqual(put(correction=r"\def\a{b}").status_code, 422)

    def test_the_opening_is_exported_and_leaves_with_the_account(self):
        self.open()
        [opened] = export_user_data(self.student)["corriges_ouverts"]
        self.assertEqual(opened["exercice"], self.exercise.pk)
        delete_account(self.student)
        self.assertFalse(CorrectionView.objects.exists())
