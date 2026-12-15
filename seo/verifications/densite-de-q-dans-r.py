"""Vérifie les calculs de backend/courses/notes/demonstrations/densite-de-q-dans-r.md."""

from fractions import Fraction

from sympy import Rational, floor as sfloor, pi, sqrt, E

# Construction p = ⌊qx⌋ + 1 avec q(y - x) > 1 : x < p/q < y.
pairs = [(Rational(1, 3), Rational(1, 3) + Rational(1, 1000)), (sqrt(2), sqrt(2) + Rational(1, 10**6)),
         (-pi, -pi + Rational(1, 50)), (E, E + Rational(1, 7))]
for x, y in pairs:
    q = int(sfloor(1 / (y - x))) + 1
    assert q * (y - x) > 1
    p = int(sfloor(q * x)) + 1
    assert x < Rational(p, q) < y
    # Un irrationnel : r rationnel entre x - √2 et y - √2, puis s = r + √2.
    qq = int(sfloor(1 / (y - x))) + 1
    pp = int(sfloor(qq * (x - sqrt(2)))) + 1
    s = Rational(pp, qq) + sqrt(2)
    assert x < s < y and not s.is_rational

# Troncature décimale : 0 ≤ x - r_n < 10^{-n}.
for x in (sqrt(2), pi, E, Rational(-7, 3)):
    for n in range(1, 15):
        r = sfloor(10**n * x) / 10**n
        assert 0 <= x - r < Rational(1, 10**n)

# f(r) = f(1) r sur ℚ pour f additive : f(p/q) = p f(1/q) et q f(1/q) = f(1).
a = Fraction(5, 2)
f = lambda t: a * t
assert all(f(Fraction(p, q)) == f(1) * Fraction(p, q) for p in range(-5, 6) for q in range(1, 6))

print("Densité : rationnel et irrationnel entre x et y, troncatures décimales, fonctions additives.")
