import re
from io import StringIO

from django.contrib.auth import get_user_model
from django.core.management import call_command
from django.test import TestCase

from catalog.models import Level
from training.challenges import group_of
from training.models import Challenge, ChallengeTemplate

from .editorial import EXERCISES
from .management.commands.import_exercises import EDITORIAL_USERNAME, problems
from .models import Exercise

User = get_user_model()


def run(*args):
    out = StringIO()
    call_command("import_exercises", *args, stdout=out)
    return out.getvalue()


class EditorialExercisesTests(TestCase):
    def test_every_exercise_passes_the_checks_of_the_site(self):
        self.assertEqual(problems(EXERCISES), [])

    def test_a_broken_exercise_is_reported(self):
        broken = {**EXERCISES[0], "final_answer": "import os", "statement": r"\def\x{1} $\x$"}
        found = problems([broken])
        self.assertTrue(any("LaTeX" in line for line in found))

    def test_dry_run_writes_nothing(self):
        self.assertIn(f"{len(EXERCISES)} exercices valides", run("--dry-run"))
        self.assertFalse(Exercise.objects.exists())
        self.assertFalse(User.objects.filter(username=EDITORIAL_USERNAME).exists())

    def test_import_publishes_everything_once(self):
        self.assertIn(f"Publiés : {len(EXERCISES)}.", run())
        self.assertEqual(Exercise.objects.filter(status=Exercise.Status.PUBLISHED).count(), len(EXERCISES))
        templates = sum("challenge" in spec for spec in EXERCISES)
        self.assertEqual(ChallengeTemplate.objects.count(), templates)
        # Un défi du jour, un seul, s'ouvre dans chaque groupe de niveaux qui a reçu un gabarit.
        levels = {spec["primary_level"] for spec in EXERCISES if "challenge" in spec}
        groups = {group_of(level)[0] for level in Level.objects.filter(code__in=levels)}
        self.assertEqual(Challenge.objects.count(), len(groups))

        self.assertIn(f"Déjà là : {len(EXERCISES)}.", run())
        self.assertEqual(Exercise.objects.count(), len(EXERCISES))

    def test_the_editorial_account_stays_out_of_the_way(self):
        run()
        account = User.objects.get(username=EDITORIAL_USERNAME)
        self.assertFalse(account.has_usable_password())
        self.assertFalse(account.leaderboard_visible)
        self.assertFalse(account.email_notifications)
        self.assertIsNotNone(account.email_verified_at)


class FilieresTests(TestCase):
    """Prépas BCPST, ECG, B/L et MPI : des exercices déjà publiés les rejoignent."""

    def test_every_new_level_has_exercises(self):
        for code in ["MPI", "BCPST1", "BCPST2", "ECG1", "ECG2", "BL1", "BL2"]:
            count = sum(code in spec["levels"] for spec in EXERCISES)
            self.assertGreaterEqual(count, 10, code)

    def test_mp_exercises_are_also_mpi(self):
        self.assertTrue(all("MPI" in spec["levels"] for spec in EXERCISES if "MP" in spec["levels"]))

    def test_no_complex_numbers_nor_differential_equations_in_ecg_and_bl(self):
        outside = {"nombres-complexes", "equations-differentielles", "determinants"}
        for spec in EXERCISES:
            if {"ECG1", "ECG2", "BL1", "BL2"} & set(spec["levels"]):
                self.assertFalse(outside & set(spec["topics"]), spec["title"])

    def test_an_exercise_already_published_gains_its_new_levels(self):
        run()
        spec = next(spec for spec in EXERCISES if "BCPST1" in spec["levels"] and spec["primary_level"] != "BCPST1")
        exercise = Exercise.objects.get(title=spec["title"])
        exercise.levels.remove(Level.objects.get(code="BCPST1"))
        l3 = Level.objects.get(code="M2")
        exercise.levels.add(l3)

        self.assertIn("Mis à jour : 1.", run())
        codes = set(exercise.levels.values_list("code", flat=True))
        # Le niveau manquant revient ; celui qu'on avait ajouté à la main n'est pas retiré.
        self.assertIn("BCPST1", codes)
        self.assertIn("M2", codes)

    def test_a_correction_of_the_editorial_reaches_the_published_exercise(self):
        run()
        spec = next(spec for spec in EXERCISES if spec["title"].startswith("Ruine du joueur"))
        exercise = Exercise.objects.get(title=spec["title"])
        # L'exercice tel qu'il était publié avant la correction.
        Exercise.objects.filter(pk=exercise.pk).update(statement="Ancien énoncé.", hints=["Ancienne indication."], final_answer="3/10")

        self.assertIn("Mis à jour : 1.", run())
        exercise.refresh_from_db()
        self.assertEqual(exercise.statement, spec["statement"].strip())
        self.assertEqual(exercise.final_answer, "7/10")
        self.assertEqual(len(exercise.hints), len(spec["hints"]))

    def test_an_exercise_corrected_by_the_team_keeps_its_content(self):
        from django.utils import timezone

        run()
        spec = next(spec for spec in EXERCISES if spec["title"].startswith("Ruine du joueur"))
        Exercise.objects.filter(title=spec["title"]).update(statement="Version de l'équipe.", edited_by_team_at=timezone.now())
        run()
        self.assertEqual(Exercise.objects.get(title=spec["title"]).statement, "Version de l'équipe.")

    def test_every_exercise_has_a_correction(self):
        self.assertEqual([spec["title"] for spec in EXERCISES if not spec.get("correction")], [])

    def test_a_correction_answers_every_question(self):
        """Les questions 1, 2, 3… de l'énoncé se retrouvent dans le corrigé."""
        missing = []
        for spec in EXERCISES:
            asked = set(re.findall(r"^(\d+)\. ", spec["statement"], re.M))
            answered = set(re.findall(r"\*\*(\d+)\.", spec["correction"]))
            if len(asked) > 1 and asked - answered:
                missing.append((spec["title"], sorted(asked - answered)))
        self.assertEqual(missing, [])

    def test_corrections_reach_the_published_exercises(self):
        from django.utils import timezone

        run()
        self.assertFalse(Exercise.objects.filter(correction="").exists())
        spec = next(spec for spec in EXERCISES if spec["title"].startswith("Ruine du joueur"))
        exercise = Exercise.objects.get(title=spec["title"])

        # Déjà en ligne avant son corrigé : il le reçoit, même si l'équipe a changé ses indications.
        Exercise.objects.filter(pk=exercise.pk).update(correction="", edited_by_team_at=timezone.now())
        self.assertIn("Mis à jour : 1.", run())
        exercise.refresh_from_db()
        self.assertEqual(exercise.correction, spec["correction"].strip())

        # Le corrigé de l'équipe reste, et un énoncé qu'elle a changé ne reçoit pas celui du dépôt.
        Exercise.objects.filter(pk=exercise.pk).update(correction="Corrigé de l'équipe.")
        run()
        exercise.refresh_from_db()
        self.assertEqual(exercise.correction, "Corrigé de l'équipe.")
        Exercise.objects.filter(pk=exercise.pk).update(correction="", statement="Énoncé de l'équipe.")
        run()
        exercise.refresh_from_db()
        self.assertEqual(exercise.correction, "")

    def test_the_public_bank_keeps_its_numbers_source_and_licence(self):
        from .editorial.ccinp import EXERCISES as CCINP

        self.assertEqual([spec["bank_number"] for spec in CCINP], list(range(1, 113)))
        # Des énoncés seuls : ni indication ni réponse ajoutées à ceux du concours.
        self.assertFalse([spec for spec in CCINP if spec.get("hints") or spec.get("final_answer")])
        run()
        exercise = Exercise.objects.get(bank="ccinp", bank_number=41)
        self.assertEqual((exercise.source_type, exercise.license), ("reproduit", "CC-BY-NC-SA-3.0-FR"))
        self.assertIn("exercice 41", exercise.source_reference)
        self.assertEqual(Exercise.objects.exclude(bank="").count(), 112)
        self.assertFalse(Exercise.objects.filter(bank="").exclude(license="CC-BY-SA-4.0").exists())

        found = self.client.get("/api/exercises", {"q": "ccinp exercice 41"}).json()
        self.assertIn(("ccinp", 41), [(item["bank"], item["bank_number"]) for item in found])
        # Les 112 du CCINP et les 153 oraux des Mines et de Centrale.
        everything = self.client.get("/api/exercises").json()
        self.assertEqual(sum(item["from_contest"] for item in everything), 265)
        # Celui d'un compte supprimé reste dans la liste, sans auteur.
        Exercise.objects.filter(source_type=Exercise.SourceType.INSPIRED).update(author=None)
        everything = self.client.get("/api/exercises").json()
        self.assertEqual(sum(item["from_contest"] for item in everything), 112)

        # Le numéro le reconnaît, même si son titre a changé.
        Exercise.objects.filter(pk=exercise.pk).update(title="Ancien titre", license="CC-BY-SA-4.0")
        self.assertIn("Mis à jour : 1.", run())
        exercise.refresh_from_db()
        self.assertEqual((exercise.title, exercise.license), (CCINP[40]["title"], "CC-BY-NC-SA-3.0-FR"))

    def test_the_classics_of_lot_5_are_statements_for_mp_without_answers(self):
        from .editorial.lot5 import EXERCISES as LOT5

        self.assertEqual(len(LOT5), 31)
        for spec in LOT5:
            self.assertIn("MP", spec["levels"], spec["title"])
            self.assertFalse(spec.get("final_answer"), spec["title"])


class OralExercisesTests(TestCase):
    """Lots 11 à 13 : les oraux des Mines et de Centrale."""

    def setUp(self):
        from .editorial import LOT11, LOT12, LOT13

        self.specs = LOT11 + LOT12 + LOT13

    def test_each_oral_names_its_competition(self):
        self.assertEqual(len(self.specs), 153)
        for spec in self.specs:
            self.assertRegex(spec["source_reference"], r"^oral (Mines-Ponts|Centrale-Supélec) MP(/MPI)?( 20\d\d)?$")
            self.assertEqual(spec["levels"], ["MP", "MPI", "L3"])

    def test_the_source_reaches_the_published_exercise(self):
        run()
        exercise = Exercise.objects.get(title=self.specs[0]["title"])
        self.assertEqual(exercise.source_reference, "oral Mines-Ponts MP/MPI 2024")
        self.assertEqual(exercise.source_type, Exercise.SourceType.INSPIRED)

    def test_a_question_keeps_its_formulas_and_its_number(self):
        # Une ligne non décalée sous une question sort de la liste, et les numéros suivants se perdent.
        for spec in self.specs:
            in_item = False
            for line in spec["statement"].strip().split("\n"):
                if re.match(r"\d+\. |- ", line):
                    in_item = True
                elif not line:
                    in_item = False
                elif in_item:
                    self.assertTrue(line.startswith("   "), f"{spec['title']} : {line}")
