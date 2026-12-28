from django.test import SimpleTestCase

from .answers import answer_latex


class AnswerLatexTests(SimpleTestCase):
    """Le résultat attendu, tel que le relecteur le lit à côté de la copie."""

    def test_the_drawn_values_are_worked_out(self):
        for text, expected in [
            ("-1/((4) + 1)^2", r"- \frac{1}{25}"),
            ("((4) + 1)*((3) + 1)", "20"),
            ("(1 + (4))*e", "5 e"),
            ("pi/(2*(4)^3)", r"\frac{\pi}{128}"),
            ("(((4) - 1)*e^(4) + 1)/(4)^2", r"\frac{3 e^{4} + 1}{16}"),
            ("sqrt((4))", "2"),
        ]:
            with self.subTest(text):
                self.assertEqual(answer_latex(text), expected)

    def test_the_form_chosen_by_the_author_is_kept(self):
        for text, expected in [
            ("(1 + sqrt(5))/2", r"\frac{1 + \sqrt{5}}{2}"),
            ("e - 1", "e - 1"),
            ("2*e - e^2", "2 e - e^{2}"),
            ("pi/(3*sqrt(3))", r"\frac{\pi}{3 \sqrt{3}}"),
            ("n(n-1)", r"n \left(n - 1\right)"),
            ("1/2", r"\frac{1}{2}"),
            ("1,5", "1{,}5"),
            ("2^100 - 1", "2^{100} - 1"),
            ("oo", r"\infty"),
        ]:
            with self.subTest(text):
                self.assertEqual(answer_latex(text), expected)

    def test_what_cannot_be_read_stays_as_text(self):
        for text in ["", "lambda", "import os", "(a", "1/(0)", "9^9^9"]:
            with self.subTest(text):
                self.assertEqual(answer_latex(text), "")
