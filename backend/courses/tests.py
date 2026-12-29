"""Rappels de cours : fichiers de la rédaction, import, et visibilité réservée à l'équipe
tant qu'un admin n'a pas publié la fiche."""

import re
import tempfile
from io import StringIO
from pathlib import Path

from django.core.management import call_command
from django.test import TestCase

from catalog.models import Topic
from content.tests import make_user

from .models import CourseNote
from .services import import_sources
from .sources import load_sources, parse

NOTE = """---
titre: Séries entières
programmes: MP, PSI
ordre: 3
notion: series-entieres
---

## Rayon de convergence

Soit $(a_n)_{n \\in \\mathbb{N}}$ une suite complexe.
"""


PROOF = """---
titre: Lemme des noyaux
programmes: MP, MPI
statut: au-programme
ordre: 1
notion: reduction
---

## Énoncé

Soient $P_1, \\dots, P_r$ premiers entre eux deux à deux.

## Démonstration

Par récurrence sur $r$.
"""


def source(text=NOTE, slug="series-entieres", cycle="spe", kind="fiche"):
    return parse(text, slug=slug, cycle=cycle, kind=kind)


class SourceTests(TestCase):
    def test_reads_the_header_and_keeps_the_body(self):
        note = source()
        self.assertEqual((note.title, note.programs, note.position, note.topic), ("Séries entières", "MP, PSI", 3, "series-entieres"))
        self.assertTrue(note.body.startswith("## Rayon de convergence"))

    def test_rejects_an_incomplete_or_unknown_header(self):
        for text, message in [
            ("## Sans en-tête", "en-tête"),
            ("---\ntitre: X\nprogrammes: MP\n---\nCorps", "ordre"),
            ("---\ntitre: X\nprogrammes: MP\nordre: 1\nauteur: moi\n---\nCorps", "auteur"),
            ("---\ntitre: X\nprogrammes: MP\nordre: un\n---\nCorps", "entier"),
            ("---\ntitre: X\nprogrammes: MP\nordre: 1\n---\n  \n", "vide"),
        ]:
            with self.subTest(message=message), self.assertRaisesMessage(ValueError, message):
                source(text)

    def test_a_demonstration_states_its_place_in_the_programme(self):
        proof = source(PROOF, slug="lemme-des-noyaux", kind="demonstration")
        self.assertEqual((proof.kind, proof.status, proof.cycle), ("demonstration", "au-programme", "spe"))
        with self.assertRaisesMessage(ValueError, "statut"):
            source(PROOF.replace("statut: au-programme\n", ""), slug="lemme-des-noyaux", kind="demonstration")
        with self.assertRaisesMessage(ValueError, "statut"):
            source(PROOF.replace("au-programme", "facultatif"), slug="lemme-des-noyaux", kind="demonstration")
        with self.assertRaisesMessage(ValueError, "réservé aux démonstrations"):
            source(PROOF, slug="lemme-des-noyaux")

    def test_an_article_may_state_its_place_in_the_programme(self):
        article = source(PROOF.replace("statut: au-programme\n", ""), slug="lemme-des-noyaux", kind="article")
        self.assertEqual((article.kind, article.status), ("article", ""))
        self.assertEqual(source(PROOF, slug="lemme-des-noyaux", kind="article").status, "au-programme")
        with self.assertRaisesMessage(ValueError, "statut"):
            source(PROOF.replace("au-programme", "facultatif"), slug="lemme-des-noyaux", kind="article")

    def test_articles_have_their_own_folder(self):
        with tempfile.TemporaryDirectory() as directory:
            (Path(directory) / "articles").mkdir()
            (Path(directory) / "articles" / "methode-du-pivot.md").write_text(NOTE)
            loaded = load_sources(Path(directory))
        self.assertEqual([(note.slug, note.kind) for note in loaded], [("methode-du-pivot", "article")])

    def test_search_engines_may_get_their_own_title_and_summary(self):
        header = "notion: series-entieres\ntitre_seo: Séries entières : cours et rayon de convergence\ndescription: Résumé.\n"
        note = source(NOTE.replace("notion: series-entieres\n", header))
        self.assertEqual((note.seo_title, note.description), ("Séries entières : cours et rayon de convergence", "Résumé."))
        # Sans eux, l'empreinte des textes déjà importés ne change pas.
        self.assertNotEqual(note.digest, source().digest)
        self.assertEqual(source().digest, source(NOTE).digest)
        with self.assertRaisesMessage(ValueError, "titre_seo"):
            source(NOTE.replace("notion: series-entieres\n", "notion: series-entieres\ntitre_seo: " + "x" * 71 + "\n"))
        with self.assertRaisesMessage(ValueError, "description"):
            source(NOTE.replace("notion: series-entieres\n", "notion: series-entieres\ndescription: " + "x" * 201 + "\n"))

    def test_two_files_with_the_same_name_are_refused(self):
        with tempfile.TemporaryDirectory() as directory:
            for cycle in ("sup", "spe"):
                (Path(directory) / cycle).mkdir()
                (Path(directory) / cycle / "polynomes.md").write_text(NOTE)
            with self.assertRaisesMessage(ValueError, "double"):
                load_sources(Path(directory))


class EditorialNotesTests(TestCase):
    """Les fiches du dépôt : lisibles, rangées, rattachées à des notions du site."""

    def test_every_note_loads_and_points_to_a_known_topic(self):
        sources = load_sources()
        self.assertGreater(len(sources), 0)
        topics = set(Topic.objects.values_list("slug", flat=True))
        for note in sources:
            with self.subTest(note=note.slug):
                self.assertIn(note.topic, topics)
                self.assertEqual(note.body.count("$$") % 2, 0, "un bloc $$ n'est pas fermé")

    def test_positions_are_distinct_within_a_cycle(self):
        for kind, cycle in (("fiche", "sup"), ("fiche", "spe"), ("fiche", "lic"), ("demonstration", "spe"), ("article", "spe")):
            positions = [note.position for note in load_sources() if (note.kind, note.cycle) == (kind, cycle)]
            self.assertEqual(len(positions), len(set(positions)), (kind, cycle))

    def test_every_demonstration_states_the_theorem_then_proves_it(self):
        proofs = [note for note in load_sources() if note.kind == "demonstration"]
        self.assertGreater(len(proofs), 0)
        for proof in proofs:
            with self.subTest(proof=proof.slug):
                self.assertLess(proof.body.index("## Énoncé"), proof.body.index("## Démonstration"))

    def test_notes_avoid_tables_the_site_does_not_render(self):
        # Le rendu du site (react-markdown sans GFM) n'affiche pas les tableaux Markdown.
        for note in load_sources():
            with self.subTest(note=note.slug):
                self.assertFalse(any(line.lstrip().startswith("|") for line in note.body.splitlines()))

    def test_a_minus_after_an_opening_bracket_is_unary(self):
        # « ]-r, r[ » : KaTeX lit le « - » comme une soustraction et l'écarte du crochet ;
        # on écrit « ]{-}r, r[ ».
        for note in load_sources():
            with self.subTest(note=note.slug):
                self.assertIsNone(re.search(r"\][ ]*-", note.body))

    def test_notes_only_use_the_macros_the_site_provides(self):
        # \newcommand et \def ne passent pas dans le rendu du site (voir MathMarkdown).
        for note in load_sources():
            with self.subTest(note=note.slug):
                self.assertIsNone(re.search(r"\\(newcommand|def|renewcommand)\b", note.body))


class ImportTests(TestCase):
    def test_import_creates_drafts_and_is_idempotent(self):
        self.assertEqual(import_sources([source()]), (1, 0, 0))
        note = CourseNote.objects.get(slug="series-entieres")
        self.assertFalse(note.published)
        self.assertEqual(note.topic.slug, "series-entieres")
        self.assertEqual(import_sources([source()]), (0, 0, 0))

    def test_a_changed_text_goes_back_to_draft(self):
        import_sources([source()])
        note = CourseNote.objects.get()
        note.published_at = note.updated_at
        note.save()
        self.assertEqual(import_sources([source(NOTE.replace("complexe", "de complexes"))]), (0, 1, 1))
        self.assertFalse(CourseNote.objects.get().published)

    def test_a_new_position_keeps_the_note_published(self):
        import_sources([source()])
        CourseNote.objects.update(published_at="2026-11-01T10:00:00Z")
        self.assertEqual(import_sources([source(NOTE.replace("ordre: 3", "ordre: 4"))]), (0, 1, 0))
        note = CourseNote.objects.get()
        self.assertTrue(note.published)
        self.assertEqual(note.position, 4)

    def test_a_new_search_title_keeps_the_note_published(self):
        import_sources([source()])
        CourseNote.objects.update(published_at="2026-11-01T10:00:00Z")
        header = "notion: series-entieres\ntitre_seo: Séries entières : rayon de convergence\ndescription: Le cours.\n"
        self.assertEqual(import_sources([source(NOTE.replace("notion: series-entieres\n", header))]), (0, 1, 0))
        note = CourseNote.objects.get()
        self.assertTrue(note.published)
        self.assertEqual((note.seo_title, note.description), ("Séries entières : rayon de convergence", "Le cours."))

    def test_an_unknown_topic_stops_the_import(self):
        with self.assertRaisesMessage(ValueError, "inconnues"):
            import_sources([source(NOTE.replace("notion: series-entieres", "notion: alchimie"))])
        self.assertFalse(CourseNote.objects.exists())

    def test_command_imports_the_editorial_notes(self):
        out = StringIO()
        call_command("import_course_notes", stdout=out)
        self.assertEqual(CourseNote.objects.count(), len(load_sources()))
        self.assertFalse(CourseNote.objects.filter(published_at__isnull=False).exists())
        self.assertIn("nouvelles", out.getvalue())


class ApiTests(TestCase):
    def setUp(self):
        import_sources([source(), source(NOTE.replace("Séries entières", "Polynômes"), slug="polynomes", cycle="sup")])
        self.admin = make_user("admin", is_staff=True, email_verified_at="2026-01-01T00:00:00Z")
        self.member = make_user("lea", email_verified_at="2026-01-01T00:00:00Z")

    def test_drafts_are_hidden_from_visitors_and_members(self):
        self.assertEqual(self.client.get("/api/course-notes").json(), [])
        self.assertEqual(self.client.get("/api/course-notes/polynomes").status_code, 404)
        self.client.force_login(self.member)
        self.assertEqual(self.client.get("/api/course-notes").json(), [])
        self.assertEqual(self.client.get("/api/course-notes/polynomes").status_code, 404)

    def test_staff_sees_drafts_and_publishes_them(self):
        self.client.force_login(self.admin)
        listed = self.client.get("/api/course-notes").json()
        self.assertEqual([(note["slug"], note["published"]) for note in listed], [("polynomes", False), ("series-entieres", False)])
        detail = self.client.get("/api/course-notes/series-entieres").json()
        self.assertIn("Rayon de convergence", detail["body"])
        self.assertEqual((detail["seo_title"], detail["description"]), ("", ""))
        published = self.client.post("/api/course-notes/series-entieres/publish").json()
        self.assertTrue(published["published"])
        self.assertEqual(CourseNote.objects.get(slug="series-entieres").published_by, self.admin)

        self.client.logout()
        listed = self.client.get("/api/course-notes").json()
        self.assertEqual([note["slug"] for note in listed], ["series-entieres"])
        self.assertEqual(self.client.get("/api/course-notes?topic=series-entieres").json()[0]["topic_name"], "Séries entières")
        self.assertEqual(self.client.get("/api/course-notes?topic=polynomes").json(), [])
        self.assertEqual(self.client.get("/api/course-notes/series-entieres").status_code, 200)

    def test_unpublish_hides_the_note_again(self):
        self.client.force_login(self.admin)
        self.client.post("/api/course-notes/polynomes/publish")
        self.assertFalse(self.client.post("/api/course-notes/polynomes/unpublish").json()["published"])
        self.client.logout()
        self.assertEqual(self.client.get("/api/course-notes/polynomes").status_code, 404)

    def test_only_staff_may_publish(self):
        self.assertEqual(self.client.post("/api/course-notes/polynomes/publish").status_code, 401)
        self.client.force_login(self.member)
        self.assertEqual(self.client.post("/api/course-notes/polynomes/publish").status_code, 403)
        self.assertFalse(CourseNote.objects.get(slug="polynomes").published)

    def test_demonstrations_are_listed_apart_from_the_notes(self):
        import_sources([source(PROOF, slug="lemme-des-noyaux", kind="demonstration")])
        self.client.force_login(self.admin)
        self.client.post("/api/course-notes/lemme-des-noyaux/publish")
        self.client.logout()
        self.assertEqual(self.client.get("/api/course-notes").json(), [])
        listed = self.client.get("/api/course-notes?kind=demonstration").json()
        self.assertEqual([(note["slug"], note["kind"], note["status"]) for note in listed], [("lemme-des-noyaux", "demonstration", "au-programme")])
        self.assertEqual(self.client.get("/api/course-notes/lemme-des-noyaux").json()["kind"], "demonstration")
        self.assertEqual(self.client.get("/api/course-notes?kind=roman").status_code, 400)

    def test_articles_are_listed_apart(self):
        import_sources([source(PROOF, slug="lemme-des-noyaux", kind="article")])
        self.client.force_login(self.admin)
        self.client.post("/api/course-notes/lemme-des-noyaux/publish")
        self.client.logout()
        self.assertEqual(self.client.get("/api/course-notes?kind=demonstration").json(), [])
        listed = self.client.get("/api/course-notes?kind=article").json()
        self.assertEqual([(note["slug"], note["kind"]) for note in listed], [("lemme-des-noyaux", "article")])

    def test_me_tells_the_site_who_is_staff(self):
        self.client.force_login(self.admin)
        self.assertTrue(self.client.get("/api/auth/me").json()["is_staff"])
        self.client.force_login(self.member)
        self.assertFalse(self.client.get("/api/auth/me").json()["is_staff"])


class SearchTests(TestCase):
    """La recherche de tout le site : titre, puis notion, puis texte ; sans accents ni brouillons."""

    @classmethod
    def setUpTestData(cls):
        import_sources(
            [
                source(NOTE.replace("Séries entières", "Développements usuels"), slug="cite"),
                source(PROOF, slug="noyaux", kind="demonstration", cycle=""),
                source(NOTE.replace("ordre: 3", "ordre: 4"), slug="titre"),
                source(
                    NOTE.replace("Séries entières", "Formulaire").replace("ordre: 3", "ordre: 5").replace(
                        "notion: series-entieres\n", ""
                    ),
                    slug="texte",
                ),
            ]
        )
        CourseNote.objects.exclude(slug="noyaux").update(published_at="2026-01-01T00:00:00Z")

    def slugs(self, query):
        return [note["slug"] for note in self.client.get("/api/search", {"q": query}).json()]

    def test_the_title_comes_before_the_topic_and_the_text(self):
        self.assertEqual(self.slugs("series entieres"), ["titre", "cite"])
        self.assertEqual(self.slugs("SÉRIES entières"), ["titre", "cite"])
        self.assertEqual(set(self.slugs("rayon de convergence")), {"cite", "titre", "texte"})

    def test_a_draft_stays_hidden_and_an_empty_search_finds_nothing(self):
        self.assertEqual(self.slugs("noyaux"), [])
        self.assertEqual(self.slugs("  "), [])


class RetiredNotesTests(TestCase):
    """Fiches retirées parce qu'elles en doublaient une autre."""

    def test_two_notes_never_share_a_title(self):
        titles = [source.title for source in load_sources()]
        self.assertEqual(sorted({title for title in titles if titles.count(title) > 1}), [])

    def test_a_retired_note_points_to_a_note_that_exists(self):
        from .sources import RETIRED

        slugs = {source.slug for source in load_sources()}
        self.assertFalse(RETIRED.keys() & slugs)
        self.assertLessEqual(set(RETIRED.values()), slugs)

    def test_the_site_redirects_the_same_notes(self):
        import json

        from django.conf import settings

        from .sources import RETIRED

        path = Path(settings.BASE_DIR).parent / "frontend" / "src" / "lib" / "retired-notes.json"
        self.assertEqual(json.loads(path.read_text(encoding="utf-8")), RETIRED)

    def test_the_revision_pages_only_cite_what_exists(self):
        """Pages de révision et outils du site (frontend/content/) : un texte ou un exercice mal
        nommé disparaîtrait de la page sans rien dire."""
        from django.conf import settings

        from content.editorial import EXERCISES
        from content.latex import plain_math

        slugs = {source.slug for source in load_sources()}
        titles = {plain_math(exercise["title"]) for exercise in EXERCISES}
        content = Path(settings.BASE_DIR).parent / "frontend" / "content"
        pages = [*(content / "reviser").glob("*.md"), *(content / "outils").glob("*.md")]
        self.assertGreater(len(pages), 5)
        for page in pages:
            text = page.read_text(encoding="utf-8")
            cited = [slug.strip() for line in re.findall(r"^@cours (.+)$", text, re.M) for slug in line.split(",")]
            lists = re.findall(r"^@exercices\n((?:- .+\n?)+)", text, re.M)
            exercises = [line[2:] for block in lists for line in block.splitlines()]
            with self.subTest(page=page.name):
                self.assertEqual(set(cited) - slugs, set())
                self.assertEqual(set(exercises) - titles, set())
                self.assertTrue(exercises or re.search(r"^@banque ", text, re.M))

    def test_the_import_deletes_a_retired_note(self):
        from io import StringIO

        from django.core.management import call_command

        from .sources import RETIRED

        slug = next(iter(RETIRED))
        CourseNote.objects.create(slug=slug, title="Doublon", cycle="sup", programs="MPSI", body="Texte.")
        out = StringIO()
        call_command("import_course_notes", stdout=out)
        self.assertFalse(CourseNote.objects.filter(slug=slug).exists())
        self.assertIn("Retirées (en double) : 1.", out.getvalue())



class IndexNowTests(TestCase):
    """Bing est prévenu des textes publiés (IndexNow), en production seulement."""

    def test_the_key_is_published_at_the_root_of_the_site(self):
        from django.conf import settings

        from .indexnow import KEY

        path = Path(settings.BASE_DIR).parent / "frontend" / "public" / f"{KEY}.txt"
        self.assertEqual(path.read_text(encoding="utf-8").strip(), KEY)

    def test_nothing_is_sent_outside_production(self):
        from unittest import mock

        from . import indexnow

        with mock.patch("urllib.request.urlopen") as urlopen:
            self.assertFalse(indexnow.notify(["/demonstrations/theoreme-de-wilson"]))
        urlopen.assert_not_called()

    def test_the_engine_gets_the_full_addresses(self):
        import json
        from unittest import mock

        from django.test import override_settings

        from . import indexnow

        response = mock.MagicMock(status=202)
        response.__enter__.return_value = response
        with override_settings(INDEXNOW_ENABLED=True, FRONTEND_URL="https://ximaths.fr"), mock.patch(
            "urllib.request.urlopen", return_value=response
        ) as urlopen:
            self.assertTrue(indexnow.notify(["/rappels/series-entieres"]))
        payload = json.loads(urlopen.call_args.args[0].data)
        self.assertEqual(payload["host"], "ximaths.fr")
        self.assertEqual(payload["urlList"], ["https://ximaths.fr/rappels/series-entieres"])
        self.assertEqual(payload["keyLocation"], f"https://ximaths.fr/{indexnow.KEY}.txt")

    def test_a_refusal_never_stops_the_publication(self):
        from unittest import mock

        from django.test import override_settings

        from . import indexnow

        with override_settings(INDEXNOW_ENABLED=True), mock.patch("urllib.request.urlopen", side_effect=OSError("hors ligne")):
            with self.assertLogs("courses.indexnow", "WARNING"):
                self.assertFalse(indexnow.notify(["/rappels/series-entieres"]))

    def test_publishing_a_note_tells_the_engine(self):
        from unittest import mock

        from . import services

        import_sources([source(PROOF, slug="lemme-des-noyaux", kind="demonstration")])
        admin = make_user("admin", is_staff=True, email_verified_at="2026-01-01T00:00:00Z")
        with mock.patch("courses.indexnow.notify_later") as notify_later:
            services.publish(CourseNote.objects.get(), admin)
        notify_later.assert_called_once_with(["/demonstrations/lemme-des-noyaux"])

    def test_an_article_has_its_own_address(self):
        from .services import public_path

        self.assertEqual(public_path(CourseNote(slug="methode", kind="article")), "/articles/methode")
        self.assertEqual(public_path(CourseNote(slug="lemme", kind="demonstration")), "/demonstrations/lemme")
        self.assertEqual(public_path(CourseNote(slug="series", kind="fiche")), "/rappels/series")
