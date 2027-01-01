from datetime import timedelta

from django.core.exceptions import PermissionDenied
from django.utils import timezone

from catalog.models import Topic
from config.errors import RuleError
from gamification.models import PointTransaction
from gamification.services import balance
from moderation.models import Report
from moderation.services import create_report, resolve_report
from notifications.models import Notification

from .models import Review, Solution
from .services import alert_team, review_deadlines, revise_solution, submit_review, volunteer_review
from .tests import TL, ContentTestCase, make_user

Verdict = Review.Verdict


class ReviewFlowTestCase(ContentTestCase):
    def setUp(self):
        super().setUp()
        # Assez de relecteurs pour une réattribution ou un second tour.
        self.reviewers += [make_user(f"relecteur{i}", trust=TL.REVIEWER) for i in range(3, 7)]

    def assigned(self, solution):
        return list(solution.reviews.filter(round=solution.review_round, expired_at=None).select_related("reviewer"))


class DeadlineTests(ReviewFlowTestCase):
    def test_a_reminder_at_48_hours_then_reassignment_at_72(self):
        solution = self.publish()
        first = self.assigned(solution)[0]
        start = first.assigned_at

        self.assertEqual(review_deadlines(now=start + timedelta(hours=49)), (3, 0))
        self.assertEqual(review_deadlines(now=start + timedelta(hours=50)), (0, 0))
        self.assertTrue(Notification.objects.filter(user=first.reviewer, kind=Notification.Kind.REVIEW_REMINDER).exists())

        self.assertEqual(review_deadlines(now=start + timedelta(hours=73)), (0, 3))
        first.refresh_from_db()
        self.assertIsNotNone(first.expired_at)
        self.assertEqual(len(self.assigned(solution)), 3)
        self.assertNotIn(first.reviewer, [r.reviewer for r in self.assigned(solution)])
        with self.assertRaises(RuleError):
            submit_review(first, Verdict.CORRECT)


class VolunteerTests(ReviewFlowTestCase):
    def test_a_volunteer_review_joins_the_drawn_ones(self):
        solution = self.publish()
        volunteer = make_user("volontaire", trust=TL.REVIEWER)

        review = volunteer_review(solution, volunteer)
        status = submit_review(review, Verdict.CORRECT, feedback="Juste.")

        review.refresh_from_db()
        self.assertFalse(review.assigned)
        # Elle ne décide pas seule : les trois relectures tirées au sort restent attendues.
        self.assertEqual(status, Solution.Status.UNDER_REVIEW)
        with self.assertRaises(RuleError):
            volunteer_review(solution, volunteer)

    def test_reviewers_list_the_solutions_open_to_volunteers(self):
        solution = self.publish()
        volunteer = make_user("volontaire", trust=TL.REVIEWER, email_verified_at=timezone.now())
        self.client.force_login(volunteer)

        response = self.client.get("/api/reviews/open")

        self.assertEqual(response.status_code, 200)
        self.assertEqual([item["solution_id"] for item in response.json()], [solution.pk])

    def test_any_confirmed_member_with_the_level_can_volunteer(self):
        solution = self.publish(exercise=self.make_exercise(level="L2"))
        member = make_user("membre", trust=TL.NEW, email_verified_at=timezone.now())
        self.assertFalse(volunteer_review(solution, member).assigned)

    def test_unconfirmed_lower_level_members_and_the_author_cannot_volunteer(self):
        solution = self.publish(exercise=self.make_exercise(level="L2"))
        with self.assertRaises(PermissionDenied):
            volunteer_review(solution, make_user("membre"))  # adresse non confirmée
        with self.assertRaises(PermissionDenied):
            volunteer_review(solution, make_user("l1", level="L1", email_verified_at=timezone.now()))
        with self.assertRaises(PermissionDenied):
            volunteer_review(solution, self.student)

    def test_volunteers_only_see_copies_of_their_level_or_below(self):
        solution = self.publish(exercise=self.make_exercise(level="L2"))
        for name, level, visible in (("l1", "L1", []), ("l3", "L3", [solution.pk])):
            member = make_user(name, level=level, email_verified_at=timezone.now())
            self.client.force_login(member)
            self.assertEqual([item["solution_id"] for item in self.client.get("/api/reviews/open").json()], visible)


class RevisionTests(ReviewFlowTestCase):
    def needs_work(self):
        solution = self.publish()
        for review in self.assigned(solution):
            submit_review(review, Verdict.INCORRECT, feedback="Étape fausse.")
        solution.refresh_from_db()
        self.assertEqual(solution.status, Solution.Status.NEEDS_WORK)
        return solution

    def test_a_revised_solution_gets_a_fresh_round_of_reviewers(self):
        solution = self.needs_work()
        previous = {r.reviewer_id for r in solution.reviews.all()}

        revised, new_round = revise_solution(solution, "Nouvelle preuve, complète cette fois : on compare à une série télescopique.")

        self.assertTrue(new_round)
        self.assertEqual((revised.status, revised.review_round), (Solution.Status.UNDER_REVIEW, 2))
        current = {r.reviewer_id for r in self.assigned(revised)}
        self.assertEqual(len(current), 3)
        self.assertFalse(current & previous)
        for review in self.assigned(revised):
            submit_review(review, Verdict.CORRECT, feedback="Juste.")
        revised.refresh_from_db()
        self.assertEqual(revised.status, Solution.Status.VALIDATED)

    def test_a_small_edit_of_a_validated_solution_stays_validated(self):
        solution = self.publish()
        for review in self.assigned(solution):
            submit_review(review, Verdict.CORRECT, feedback="Juste.")
        solution.refresh_from_db()

        _, new_round = revise_solution(solution, solution.body + " Fin.")
        self.assertFalse(new_round)
        self.assertEqual(solution.status, Solution.Status.VALIDATED)

        _, new_round = revise_solution(solution, "Une tout autre démarche, par comparaison avec une intégrale de 1/t².")
        self.assertTrue(new_round)
        self.assertEqual(solution.status, Solution.Status.UNDER_REVIEW)

    def test_only_closed_solutions_can_be_revised(self):
        with self.assertRaises(RuleError):
            revise_solution(self.publish(), "Texte assez long pour être une solution valable.")


class TeamTests(ReviewFlowTestCase):
    """Le filet : l'équipe du site voit les copies en attente, est prévenue quand l'une
    d'elles attend trop, et sa relecture vaut décision."""

    def setUp(self):
        super().setUp()
        self.team = make_user("equipe", is_staff=True, email_verified_at=timezone.now())

    def test_the_team_lists_waiting_copies_and_corrects_one(self):
        solution = self.publish()
        self.client.force_login(self.team)

        [item] = self.client.get("/api/reviews/open").json()
        self.assertEqual((item["solution_id"], item["reviews_done"], item["reviews_expected"]), (solution.pk, 0, 3))

        task = self.client.post(f"/api/solutions/{solution.pk}/volunteer").json()
        self.assertEqual(task["solution_id"], solution.pk)
        result = self.client.post(
            f"/api/reviews/{task['id']}",
            {"verdict": "correcte", "feedback": "Preuve juste et bien rédigée."},
            content_type="application/json",
        )
        self.assertEqual(result.json()["solution_status"], "validated")
        self.assertEqual(self.client.get("/api/reviews/open").json(), [])

    def test_the_team_corrects_again_a_copy_it_sent_back(self):
        solution = self.publish()
        peer = make_user("volontaire", trust=TL.REVIEWER, email_verified_at=timezone.now())
        submit_review(volunteer_review(solution, peer), Verdict.GAPS, feedback="À préciser.")
        submit_review(volunteer_review(solution, self.team), Verdict.INCORRECT, feedback="Il manque un cas.")
        solution.refresh_from_db()
        self.assertEqual(solution.status, Solution.Status.NEEDS_WORK)
        revise_solution(solution, "Une tout autre démarche, qui traite aussi le cas manquant.")

        # Un pair n'y revient pas : la copie reprise a besoin d'un regard neuf.
        with self.assertRaises(RuleError):
            volunteer_review(solution, peer)
        self.client.force_login(peer)
        self.assertEqual(self.client.get("/api/reviews/open").json(), [])

        # L'équipe, elle, la retrouve dans Relectures comme dans la gestion du site.
        self.client.force_login(self.team)
        self.assertEqual([item["solution_id"] for item in self.client.get("/api/reviews/open").json()], [solution.pk])
        self.assertTrue(self.client.get("/api/panel/solutions").json()["items"][0]["can_take"])
        task = self.client.post(f"/api/solutions/{solution.pk}/volunteer").json()
        self.assertEqual(self.client.get("/api/reviews/open").json(), [])
        self.assertFalse(self.client.get("/api/panel/solutions").json()["items"][0]["can_take"])
        self.assertEqual(self.client.post(f"/api/solutions/{solution.pk}/volunteer").status_code, 409)
        result = self.client.post(
            f"/api/reviews/{task['id']}", {"verdict": "correcte", "feedback": "Juste."}, content_type="application/json"
        )
        self.assertEqual(result.json()["solution_status"], "validated")
        # Son avis du premier tour reste dans l'historique.
        self.assertEqual(
            list(solution.reviews.filter(reviewer=self.team).order_by("round").values_list("round", "verdict")),
            [(1, "incorrecte"), (2, "correcte")],
        )

    def correct(self, solution, verdict):
        """L'équipe prend la copie et rend son verdict, par l'API."""
        self.client.force_login(self.team)
        task = self.client.post(f"/api/solutions/{solution.pk}/volunteer")
        self.assertEqual(task.status_code, 201, task.content)
        self.assertEqual([item["id"] for item in self.client.get("/api/reviews").json()], [task.json()["id"]])
        self.assertEqual(self.client.get("/api/auth/me").json()["pending_reviews"], 1)
        result = self.client.post(
            f"/api/reviews/{task.json()['id']}", {"verdict": verdict, "feedback": "Avis de l'équipe."}, content_type="application/json"
        )
        solution.refresh_from_db()
        self.assertEqual(result.json()["solution_status"], solution.status)
        self.assertEqual(self.client.get("/api/reviews").json(), [])
        return solution.status

    def shown_points(self):
        return self.client.get("/api/panel/solutions").json()["items"][0]["points"]

    def test_the_team_corrects_at_any_time_and_its_last_verdict_decides(self):
        solution = self.publish()
        self.validate(solution)
        earned, exercise_author = balance(self.student), balance(self.author)
        self.assertGreater(earned, 0)

        self.client.force_login(self.team)
        [item] = self.client.get("/api/reviews/decided").json()
        self.assertEqual((item["solution_id"], item["status"]), (solution.pk, "validated"))

        # Validée à tort : elle est à reprendre, et ses points sont repris.
        self.assertEqual(self.correct(solution, "incorrecte"), "needs_work")
        self.assertIsNone(solution.validated_at)
        self.assertEqual((balance(self.student), self.shown_points()), (0, 0))
        self.assertEqual(balance(self.author), exercise_author - 3)
        # Finalement juste : les points reviennent, une seule fois ; et ainsi de suite.
        self.assertEqual(self.correct(solution, "lacunes"), "validated")
        self.assertEqual((balance(self.student), self.shown_points()), (earned, earned))
        self.assertEqual(balance(self.author), exercise_author)
        self.assertEqual(self.correct(solution, "incorrecte"), "needs_work")
        self.assertEqual((balance(self.student), self.shown_points()), (0, 0))
        self.assertEqual(self.correct(solution, "correcte"), "validated")
        self.assertEqual((balance(self.student), self.shown_points()), (earned, earned))

        # Corriger quatre fois la même copie ne rapporte à l'équipe qu'une relecture.
        rewards = PointTransaction.objects.filter(user=self.team, reason=PointTransaction.Reason.REVIEW_AGREED)
        self.assertEqual(rewards.count(), 1)
        # L'auteur lit toutes ces corrections.
        self.client.force_login(self.student)
        mine = self.client.get(f"/api/exercises/{solution.exercise_id}/my-solutions").json()
        self.assertEqual(sum(review["comment"] == "Avis de l'équipe." for review in mine[0]["reviews"]), 4)

    def test_confirming_a_decision_only_adds_a_comment(self):
        solution = self.publish()
        self.validate(solution)
        earned, validated_at = balance(self.student), solution.validated_at
        self.assertEqual(self.correct(solution, "correcte"), "validated")
        self.assertEqual((balance(self.student), solution.validated_at), (earned, validated_at))
        last = Notification.objects.filter(user=self.student).latest("pk")
        self.assertEqual(last.title, "L'équipe a corrigé ta copie")
        self.assertIn("reste validée", last.body)

    def test_a_copy_sent_back_then_validated_pays_again(self):
        solution = self.publish()
        self.validate(solution)
        earned = balance(self.student)
        self.correct(solution, "incorrecte")
        revise_solution(solution, "Une tout autre démarche, plus complète.")
        self.correct(solution, "correcte")
        self.assertEqual(balance(self.student), earned)

    def test_a_new_validation_does_not_give_back_points_taken_by_a_report(self):
        solution = self.publish()
        self.validate(solution)
        report = create_report(self.author, reason=Report.Reason.UNDECLARED_AI, solution=solution)
        resolve_report(report, confirmed=True, moderator=self.team, note="Aveu de l'auteur.")
        self.assertEqual(balance(self.student), 0)
        self.correct(solution, "incorrecte")
        self.correct(solution, "correcte")
        self.assertEqual(balance(self.student), 0)

    def test_only_the_team_corrects_a_decided_copy_and_never_its_own(self):
        solution = self.publish()
        self.validate(solution)
        peer = make_user("volontaire", trust=TL.REVIEWER)
        with self.assertRaises(RuleError):
            volunteer_review(solution, peer)
        self.client.force_login(peer)
        self.assertEqual(self.client.get("/api/reviews/decided").json(), [])

        own = self.publish(author=self.team)
        self.validate(own)
        with self.assertRaises(PermissionDenied):
            volunteer_review(own, self.team)
        self.client.force_login(self.team)
        self.assertEqual([item["solution_id"] for item in self.client.get("/api/reviews/decided").json()], [solution.pk])

        solution.status = Solution.Status.HIDDEN
        solution.save()
        with self.assertRaises(RuleError):
            volunteer_review(solution, self.team)

    def test_a_decision_clears_the_reviews_nobody_finished(self):
        solution = self.publish()
        peer = make_user("volontaire", trust=TL.REVIEWER)
        unfinished, team_review = volunteer_review(solution, peer), volunteer_review(solution, self.team)
        self.validate(solution)
        self.assertEqual(solution.status, Solution.Status.VALIDATED)

        # Ni l'un ni l'autre ne la retrouve dans sa file ; l'équipe peut encore rendre la sienne.
        for member in (peer, self.team):
            self.client.force_login(member)
            self.assertEqual(self.client.get("/api/reviews").json(), [])
        unfinished.refresh_from_db()
        with self.assertRaises(RuleError):
            submit_review(unfinished, Verdict.CORRECT, feedback="Trop tard.")
        team_review.refresh_from_db()
        self.assertEqual(submit_review(team_review, Verdict.INCORRECT, feedback="Un cas manque."), "needs_work")

    def test_a_review_the_team_let_pass_can_be_taken_again(self):
        solution = self.publish()
        expired = Review.objects.create(solution=solution, reviewer=self.team, expired_at=timezone.now())
        review = volunteer_review(solution, self.team)
        self.assertEqual((review.pk, review.expired_at, review.assigned), (expired.pk, None, False))
        self.assertEqual(submit_review(review, Verdict.CORRECT, feedback="Juste."), Solution.Status.VALIDATED)

    def test_the_team_is_alerted_once_a_day_about_copies_waiting_three_days(self):
        solution = self.publish()
        sent = solution.updated_at
        kind = Notification.Kind.TEAM_ALERT

        self.assertEqual(alert_team(now=sent + timedelta(hours=71)), 0)
        self.assertEqual(alert_team(now=sent + timedelta(hours=73)), 1)
        alert = Notification.objects.get(user=self.team, kind=kind)
        self.assertEqual(alert.title, "Une copie attend l'équipe")
        # Par email aussi : envoyé aussitôt, ou retenu jusqu'à 8 h pendant les heures calmes.
        self.assertTrue(alert.email_pending or alert.emailed_at)
        # L'alerte porte l'heure réelle : on la date de l'heure simulée, pour la suite.
        Notification.objects.filter(pk=alert.pk).update(created_at=sent + timedelta(hours=73))
        # Pas deux fois dans la journée ; de nouveau le lendemain, tant qu'elle attend.
        self.assertEqual(alert_team(now=sent + timedelta(hours=80)), 0)
        self.assertEqual(alert_team(now=sent + timedelta(hours=97)), 1)
        # Une copie corrigée n'alerte plus personne.
        submit_review(volunteer_review(solution, self.team), Verdict.CORRECT, feedback="Juste.")
        self.assertEqual(alert_team(now=sent + timedelta(hours=130)), 0)
        self.assertFalse(Notification.objects.filter(kind=kind).exclude(user=self.team).exists())

    def test_the_author_gets_one_email_at_the_first_review_and_one_at_the_result(self):
        def subjects():
            # Aussitôt, ou à 8 h si le test tourne pendant les heures calmes.
            sent = Notification.objects.filter(user=self.student).exclude(emailed_at=None, email_pending=False)
            return [notification.title for notification in sent.order_by("created_at")]

        solution = self.publish()
        first, second, third = self.assigned(solution)
        self.assertEqual(subjects(), [])
        submit_review(first, Verdict.CORRECT, feedback="Juste.")
        self.assertEqual(subjects(), ["Ta copie a été relue"])
        submit_review(second, Verdict.CORRECT, feedback="Juste.")
        self.assertEqual(subjects(), ["Ta copie a été relue"])
        submit_review(third, Verdict.CORRECT, feedback="Juste.")
        self.assertEqual(subjects(), ["Ta copie a été relue", "Ta copie est validée"])

    def test_the_author_of_a_late_copy_reads_who_can_still_review_it(self):
        def late(solution, hours):
            Solution.objects.filter(pk=solution.pk).update(updated_at=timezone.now() - timedelta(hours=hours))
            self.client.force_login(solution.author)
            [mine] = self.client.get(f"/api/exercises/{self.exercise.pk}/my-solutions").json()
            return mine["late"]

        solution = self.publish()
        self.assertEqual(late(solution, 71), "")
        self.assertEqual(late(solution, 73), "team")
        # Seul dans l'équipe : personne d'autre ne peut relire sa copie, on ne promet rien.
        own = self.publish(author=self.team)
        self.assertEqual(late(own, 73), "nobody")
        make_user("equipe2", is_staff=True, email_verified_at=timezone.now())
        self.assertEqual(late(own, 73), "team")
        # Une copie décidée n'attend plus personne.
        submit_review(volunteer_review(solution, self.team), Verdict.CORRECT, feedback="Juste.")
        self.assertEqual(late(solution, 500), "")

    def test_a_team_member_is_never_asked_to_correct_their_own_copy(self):
        # Pas assez de relecteurs : la copie du membre de l'équipe attend l'équipe…
        for reviewer in self.reviewers[1:]:
            reviewer.declared_level = None
            reviewer.save(update_fields=["declared_level"])
        self.publish(author=self.team)
        # … mais pas lui : ni alerte, ni « à traiter », ni dans le filtre des copies en attente.
        self.assertEqual(alert_team(), 0)
        self.client.force_login(self.team)
        overview = self.client.get("/api/panel/overview").json()
        self.assertEqual((overview["late"], overview["own_late"]), (0, 1))
        self.assertEqual(self.client.get("/api/panel/solutions?status=late").json()["items"], [])
        # Un autre membre de l'équipe, lui, la voit et en est prévenu.
        other = make_user("equipe2", is_staff=True, email_verified_at=timezone.now())
        self.assertEqual(alert_team(), 1)
        self.client.force_login(other)
        self.assertEqual(self.client.get("/api/panel/overview").json()["late"], 1)

    def test_a_copy_without_enough_reviewers_goes_to_the_team_at_once(self):
        # Un seul relecteur possible (les autres n'ont pas déclaré de niveau) : la copie ne peut
        # pas atteindre le consensus.
        for reviewer in self.reviewers[1:]:
            reviewer.declared_level = None
            reviewer.save(update_fields=["declared_level"])
        solution = self.publish()
        self.assertEqual(len(self.assigned(solution)), 1)
        # L'équipe est prévenue dès l'envoi, sans attendre 72 heures.
        alert = Notification.objects.get(user=self.team, kind=Notification.Kind.TEAM_ALERT)
        self.assertEqual(alert.title, "Une copie attend l'équipe")
        self.client.force_login(self.team)
        self.assertEqual(self.client.get("/api/panel/overview").json()["late"], 1)
        [item] = self.client.get("/api/panel/solutions?status=late").json()["items"]
        self.assertTrue(item["short_staffed"])


class ReviewerTests(ReviewFlowTestCase):
    """Le tableau de bord du relecteur : ses relectures, ses avis confirmés, ses points."""

    def test_a_reviewer_reads_their_own_reviews_only(self):
        solution = self.publish()
        first, second, third = self.assigned(solution)
        submit_review(first, Verdict.CORRECT, feedback="Juste.")

        self.client.force_login(first.reviewer)
        mine = self.client.get("/api/reviews/mine").json()
        self.assertEqual((mine["done"], mine["judged"], mine["agreed"], mine["points"]), (1, 0, 0, 0))
        [done] = mine["recent"]
        self.assertEqual((done["verdict"], done["agreed"]), ("correcte", None))
        # Relecture anonyme : rien sur l'auteur ni sur les autres relecteurs.
        self.assertNotIn(solution.author.username, str(mine))

        submit_review(second, Verdict.CORRECT, feedback="Juste.")
        submit_review(third, Verdict.INCORRECT, feedback="Fausse.")
        solution.refresh_from_db()
        mine = self.client.get("/api/reviews/mine").json()
        self.assertEqual((mine["judged"], mine["agreed"]), (1, 1))
        self.assertEqual(mine["points"], 2)
        self.assertTrue(mine["recent"][0]["agreed"])

        self.client.force_login(third.reviewer)
        mine = self.client.get("/api/reviews/mine").json()
        self.assertEqual((mine["judged"], mine["agreed"], mine["points"]), (1, 0, 0))

    def test_a_review_comes_with_its_topics(self):
        solution = self.publish()
        solution.exercise.topics.add(Topic.objects.get(slug="analyse"))
        first = self.assigned(solution)[0]
        self.client.force_login(first.reviewer)
        [task] = self.client.get("/api/reviews").json()
        self.assertIn("Analyse", task["topics"])
        submit_review(first, Verdict.CORRECT, feedback="Juste.")
        [done] = self.client.get("/api/reviews/mine").json()["recent"]
        self.assertEqual(done["topics"], task["topics"])

    def test_visitors_have_no_reviews(self):
        self.assertEqual(self.client.get("/api/reviews/mine").status_code, 401)
