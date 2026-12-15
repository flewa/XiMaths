"""Tests de seo/opportunites.py : python -m unittest discover -s seo/tests"""

import sys
import tempfile
import unittest
from datetime import date
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import opportunites as op  # noqa: E402

SITE = "https://ximaths.fr"


def page(address, impressions, position, ctr, clicks=None):
    return {
        "adresse": f"{SITE}{address}",
        "impressions": impressions,
        "position": position,
        "ctr": ctr,
        "clics": round(impressions * ctr) if clicks is None else clicks,
    }


class CurveTests(unittest.TestCase):
    def test_the_expected_rate_falls_with_the_position(self):
        rates = [op.expected_ctr(p / 2) for p in range(1, 80)]
        self.assertEqual(rates, sorted(rates, reverse=True))
        self.assertAlmostEqual(op.expected_ctr(4.5), (0.08 + 0.06) / 2)


class AddressTests(unittest.TestCase):
    def test_only_editorial_texts_map_to_a_file(self):
        self.assertEqual(op.text_for(f"{SITE}/demonstrations/theoreme-de-wilson").name, "theoreme-de-wilson.md")
        self.assertEqual(op.text_for(f"{SITE}/rappels/arithmetique").parent.name, "sup")
        self.assertEqual(op.text_for(f"{SITE}/en/wilson-theorem-proof").parent, op.ENGLISH)
        for address in ("/", "/exercices/12", "/chapitres/suites", "/demonstrations/inconnue", "/articles/inconnu"):
            self.assertIsNone(op.text_for(f"{SITE}{address}"))

    def test_files_map_back_to_their_address(self):
        self.assertEqual(op.address_for("frontend/content/en/wilson-theorem-proof.md"), f"{SITE}/en/wilson-theorem-proof")
        self.assertEqual(
            op.address_for("backend/courses/notes/licence/topologie.md"), f"{SITE}/rappels/topologie"
        )
        self.assertEqual(
            op.address_for("backend/courses/notes/demonstrations/theoreme-de-wilson.md"),
            f"{SITE}/demonstrations/theoreme-de-wilson",
        )
        self.assertEqual(
            op.address_for("backend/courses/notes/articles/methode-du-pivot.md"),
            f"{SITE}/articles/methode-du-pivot",
        )
        self.assertIsNone(op.address_for("frontend/src/app/page.tsx"))

    def test_an_article_maps_to_its_file(self):
        with tempfile.TemporaryDirectory() as directory, mock.patch.object(op, "NOTES", Path(directory)):
            (Path(directory) / "articles").mkdir()
            (Path(directory) / "articles" / "methode-du-pivot.md").write_text("---\n---\n")
            self.assertEqual(op.text_for(f"{SITE}/articles/methode-du-pivot").parent.name, "articles")


class CandidateTests(unittest.TestCase):
    pages = [
        page("/demonstrations/theoreme-de-wilson", 400, 8.0, 0.005),  # beaucoup de marge
        page("/demonstrations/formule-de-stirling", 100, 6.0, 0.01),
        page("/demonstrations/lemme-de-cesaro", 20, 6.0, 0.0),  # trop peu vue
        page("/en/wilson-theorem-proof", 300, 2.0, 0.02),  # bien placée, titre faible
        page("/exercices/12", 900, 7.0, 0.0),  # pas un texte de la rédaction
        page("/rappels/arithmetique", 200, 35.0, 0.0),  # trop loin
    ]

    def test_pages_to_rewrite_are_sorted_by_missed_clicks(self):
        found = op.rewrite_candidates(self.pages, [], date(2026, 12, 15))
        self.assertEqual(
            [row["adresse"] for row in found],
            [f"{SITE}/demonstrations/theoreme-de-wilson", f"{SITE}/demonstrations/formule-de-stirling"],
        )

    def test_a_recent_rewrite_is_left_alone(self):
        log = [{"date": "2026-12-01", "adresse": f"{SITE}/demonstrations/theoreme-de-wilson"}]
        found = op.rewrite_candidates(self.pages, log, date(2026, 12, 15))
        self.assertNotIn(f"{SITE}/demonstrations/theoreme-de-wilson", [row["adresse"] for row in found])

    def test_weak_titles_include_well_placed_pages(self):
        found = [row["adresse"] for row in op.title_candidates(self.pages, [], date(2026, 12, 15))]
        self.assertIn(f"{SITE}/en/wilson-theorem-proof", found)
        self.assertNotIn(f"{SITE}/exercices/12", found)

    def test_orphan_queries_have_no_page_made_for_them(self):
        pairs = [
            {**page("/", 50, 9.0, 0.0), "requete": "exercices corrigés prépa"},
            {**page("/demonstrations/theoreme-de-wilson", 40, 5.0, 0.0), "requete": "théorème de wilson"},
            {**page("/demonstrations/theoreme-de-wilson", 30, 40.0, 0.0), "requete": "nombres de carmichael"},
            {**page("/", 3, 9.0, 0.0), "requete": "rare"},
        ]
        found = [item["requete"] for item in op.orphan_queries(pairs)]
        self.assertEqual(found, ["exercices corrigés prépa", "nombres de carmichael"])


class JudgeTests(unittest.TestCase):
    def test_a_title_that_lost_a_third_of_its_clicks_is_reverted(self):
        address = f"{SITE}/en/wilson-theorem-proof"
        log = [
            {"date": "2026-10-01", "adresse": address, "ctr_avant": "0.03", "verdict": ""},
            {"date": "2026-12-10", "adresse": address, "ctr_avant": "0.03", "verdict": ""},  # trop récent
        ]
        verdicts = op.judge(log, [page("/en/wilson-theorem-proof", 100, 3.0, 0.015)], date(2026, 11, 15), "titre")
        self.assertEqual([entry["verdict"] for entry in verdicts], ["perdu : reprendre l'ancien titre"])

    def test_a_rewrite_that_climbed_is_won(self):
        address = f"{SITE}/demonstrations/theoreme-de-wilson"
        log = [{"date": "2026-10-01", "adresse": address, "clics_avant": "2", "position_avant": "9.0", "verdict": ""}]
        verdicts = op.judge(log, [page("/demonstrations/theoreme-de-wilson", 100, 6.5, 0.03)], date(2026, 11, 15), "refonte")
        self.assertEqual(verdicts[0]["verdict"], "gagnée")


class ReportTests(unittest.TestCase):
    def test_the_report_lists_each_section(self):
        data = {
            "site": "sc-domain:ximaths.fr",
            "periodes": {"recente": {"debut": "2026-11-15", "fin": "2026-12-12"}},
            "pages": {"recente": CandidateTests.pages, "precedente": []},
            "pages_requetes": {"recente": [{**page("/", 50, 9.0, 0.0), "requete": "exercices corrigés prépa"}]},
        }
        with tempfile.TemporaryDirectory() as directory, mock.patch.multiple(
            op, TITLE_LOG=Path(directory) / "t.csv", REWRITE_LOG=Path(directory) / "r.csv"
        ):
            text = op.report(data, date(2026, 12, 15))
        for heading in ("## Pages à refaire", "## Titres à réécrire", "## Requêtes orphelines", "## Changements à juger"):
            self.assertIn(heading, text)
        self.assertIn("theoreme-de-wilson.md", text)
        self.assertIn("« exercices corrigés prépa »", text)


if __name__ == "__main__":
    unittest.main()
