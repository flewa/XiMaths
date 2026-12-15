"""Tests de seo/controle.py : python -m unittest discover -s seo/tests"""

import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import controle  # noqa: E402

PROOF = """---
titre: Théorème de Wilson
programmes: MPSI, MP
statut: hors-programme
ordre: 41
notion: congruences
{extra}---

## Énoncé

Un entier $p \\geq 2$ est premier si et seulement si $(p - 1)! \\equiv -1 \\ [p]$.

## Démonstration

Voir le [petit théorème de Fermat](/demonstrations/petit-theoreme-de-fermat).
"""

ENGLISH = """---
title: {title}
kind: proof
french: theoreme-de-wilson
levels: First year of university
description: {description}
---

## Statement

See [Fermat's little theorem](/en/fermats-little-theorem-proof).
"""


class ControlTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        root = Path(self.directory.name)
        (root / "notes" / "demonstrations").mkdir(parents=True)
        (root / "notes" / "articles").mkdir()
        (root / "en").mkdir()
        (root / "checks").mkdir()
        self.root = root
        patcher = mock.patch.multiple(controle, NOTES=root / "notes", ENGLISH=root / "en", CHECKS=root / "checks")
        patcher.start()
        self.addCleanup(patcher.stop)
        self.addCleanup(self.directory.cleanup)

    def write(self, relative, text):
        path = self.root / relative
        path.write_text(text, encoding="utf-8")
        return path

    def test_a_changed_text_needs_a_script_that_checks_its_computations(self):
        path = self.write("notes/demonstrations/theoreme-de-wilson.md", PROOF.format(extra=""))
        errors, _ = controle.check(path)
        self.assertTrue(any("seo/verifications/theoreme-de-wilson.py" in error for error in errors))
        self.write("checks/theoreme-de-wilson.py", "assert 721 == 7 * 103\n")
        self.assertEqual(controle.check(path), ([], []))

    def test_an_article_is_checked_like_a_proof(self):
        article = PROOF.format(extra="").replace("statut: hors-programme\n", "")
        path = self.write("notes/articles/theoreme-de-wilson.md", article)
        errors, _ = controle.check(path)
        self.assertTrue(any("seo/verifications/theoreme-de-wilson.py" in error for error in errors))
        self.write("checks/theoreme-de-wilson.py", "")
        self.assertEqual(controle.check(path), ([], []))

    def test_a_see_also_line_needs_no_computation_check(self):
        before = ENGLISH.format(title="Wilson's theorem: proof", description="d" * 130)
        links = "\nSee also: [Fermat's little theorem](/en/fermats-little-theorem-proof).\n"
        path = self.write("en/wilson-theorem-proof.md", before + links)
        with mock.patch.object(controle, "previous_version", return_value=before):
            self.assertEqual(controle.check(path, base="origin/main"), ([], []))
        path = self.write("en/wilson-theorem-proof.md", before.replace("## Statement", "## Statement\n\n$7! = 5040$") + links)
        with mock.patch.object(controle, "previous_version", return_value=before):
            errors, _ = controle.check(path, base="origin/main")
        self.assertTrue(any("seo/verifications/theoreme-de-wilson.py" in error for error in errors))

    def test_search_title_and_description_have_bounds(self):
        self.write("checks/theoreme-de-wilson.py", "")
        extra = "titre_seo: " + "t" * 61 + "\ndescription: trop courte\n"
        errors, _ = controle.check(self.write("notes/demonstrations/theoreme-de-wilson.md", PROOF.format(extra=extra)))
        self.assertEqual(len(errors), 2)

    def test_english_pages_need_a_short_title_and_a_fitting_description(self):
        self.write("checks/theoreme-de-wilson.py", "")
        good = ENGLISH.format(title="Wilson's theorem: proof", description="d" * 130)
        self.assertEqual(controle.check(self.write("en/wilson-theorem-proof.md", good)), ([], []))
        bad = ENGLISH.format(title="W" * 61, description="d" * 200)
        self.assertEqual(len(controle.check(self.write("en/wilson-theorem-proof.md", bad))[0]), 2)

    def test_drafts_links_and_hollow_phrases(self):
        self.write("checks/theoreme-de-wilson.py", "")
        text = PROOF.format(extra="").replace("Voir le [petit théorème de Fermat](/demonstrations/petit-theoreme-de-fermat).",
                                              "Il est essentiel de conclure. TODO")
        errors, warnings = controle.check(self.write("notes/demonstrations/theoreme-de-wilson.md", text))
        self.assertIn("aucun lien vers une autre page du site.", errors)
        self.assertTrue(any("TODO" in error for error in errors))
        self.assertEqual(warnings, ["tournure creuse : « il est essentiel »."])

    def test_a_broken_header_is_an_error(self):
        self.write("checks/theoreme-de-wilson.py", "")
        text = PROOF.format(extra="").replace("statut: hors-programme\n", "")
        errors, _ = controle.check(self.write("notes/demonstrations/theoreme-de-wilson.md", text))
        self.assertTrue(any("statut" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
