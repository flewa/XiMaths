"""Vérifie les calculs de backend/courses/notes/articles/inegalites-de-holder-et-de-minkowski.md."""

from fractions import Fraction as F
from random import Random

from mpmath import mp, mpf, quad
from sympy import Integer, Rational, integrate, root, simplify, symbols

mp.dps = 40
EPS = mpf(10) ** -25
rng = Random(1888)


def norm(x, p):
    return sum(abs(mpf(c)) ** p for c in x) ** (1 / mpf(p))


def conjugate(p):
    return p / (p - 1)


def vector(n):
    return [mpf(rng.randint(-20, 20)) / 7 for _ in range(n)]


exponents = [mpf(11) / 10, mpf(3) / 2, mpf(2), mpf(3), mpf(7)]

# Relations entre exposants conjugués.
for p in (F(3, 2), F(2), F(3), F(11, 10), F(7)):
    q = p / (p - 1)
    assert 1 / p + 1 / q == 1 and (p - 1) * q == p and (q - 1) * p == q and (p - 1) * (q - 1) == 1
    assert p / q == p - 1

# Young : inégalité, minimum nul en a0 = b^(q-1), strict ailleurs.
for p in exponents:
    q = conjugate(p)
    for _ in range(100):
        a, b = mpf(rng.randint(0, 50)) / 9, mpf(rng.randint(1, 50)) / 9
        a0 = b ** (q - 1)
        assert abs(a0 - b ** (1 / (p - 1))) < EPS * (1 + a0) and abs(a0**p - b**q) < EPS * (1 + b**q)
        assert abs(a0**p / p + b**q / q - a0 * b) < EPS * (1 + b**q)
        gap = a**p / p + b**q / q - a * b
        assert gap > -EPS and (abs(a - a0) < EPS or gap > 0)

# Hölder et Minkowski, puis leurs cas d'égalité.
for p in exponents:
    q = conjugate(p)
    for _ in range(100):
        n = rng.randint(1, 6)
        x, y = vector(n), vector(n)
        assert sum(abs(s * t) for s, t in zip(x, y)) <= norm(x, p) * norm(y, q) + EPS
        assert norm([s + t for s, t in zip(x, y)], p) <= norm(x, p) + norm(y, p) + EPS
        # |x_k|^p = λ |y_k|^q : égalité dans Hölder.
        lam = mpf(rng.randint(1, 9)) / 4
        h = [(lam * abs(t) ** q) ** (1 / p) for t in y]
        assert abs(sum(abs(s * t) for s, t in zip(h, y)) - norm(h, p) * norm(y, q)) < EPS * 10**6
        # Positivement colinéaires : égalité dans Minkowski ; de sens contraires : inégalité stricte.
        assert abs(norm([(1 + lam) * s for s in x], p) - norm(x, p) - norm([lam * s for s in x], p)) < EPS * 10**3
        if any(x):
            assert norm([(1 - lam) * s for s in x], p) < norm(x, p) + norm([lam * s for s in x], p) - EPS
            # La norme p comme maximum.
            d = [(1 if s >= 0 else -1) * abs(s) ** (p - 1) / norm(x, p) ** (p - 1) for s in x]
            assert abs(norm(d, q) - 1) < EPS and abs(sum(s * t for s, t in zip(x, d)) - norm(x, p)) < EPS * 10**3
        assert sum(abs(s * t) for s, t in zip(x, y)) <= norm(x, 1) * max(map(abs, y)) + EPS

# Intégrales : un exemple avec changement de signe.
def f(t):
    return t - mpf(1) / 3


def g(t):
    return 1 - 2 * t


cuts = [0, mpf(1) / 3, mpf(1) / 2, mpf(2) / 3, 1]
for p in (mpf(3) / 2, mpf(3)):
    q = conjugate(p)
    left = quad(lambda t: abs(f(t) * g(t)), cuts)
    assert left < quad(lambda t: abs(f(t)) ** p, cuts) ** (1 / p) * quad(lambda t: abs(g(t)) ** q, cuts) ** (1 / q)
    total = quad(lambda t: abs(f(t) + g(t)) ** p, cuts) ** (1 / p)
    assert total < sum(quad(lambda t, u=u: abs(u(t)) ** p, cuts) ** (1 / p) for u in (f, g))

# Contre-exemple p = 1/2.
half = Rational(1, 2)
assert (Integer(1) ** half + Integer(0)) ** 2 == 1 and (Integer(1) ** half + Integer(1) ** half) ** 2 == 4 > 1 + 1

for p in (F(1, 10), F(1, 2), F(9, 10)):
    assert 1 / p > 1  # donc 2^(1/p) > 2

# Minimum de x³ + y³ sous x + 4y = 9 : 9, seulement en (1, 2).
assert Integer(4) ** Rational(3, 2) == 8 and F(9**3, 9**2) == 9
y = symbols("y", real=True)
gap = ((9 - 4 * y) ** 3 + y**3 - 9).expand()
# gap = (y - 2)² (180 - 63 y), strictement positif ailleurs sur 0 ≤ y ≤ 9/4.
assert simplify(gap - (y - 2) ** 2 * (180 - 63 * y)) == 0 and 180 - 63 * Rational(9, 4) > 0

# Comparaison des normes p, avec les constantes atteintes, et limite en l'infini.
for p, r in ((1, 2), (2, 3), (mpf(3) / 2, 5)):
    for _ in range(100):
        n = rng.randint(1, 6)
        x = vector(n)
        constant = mpf(n) ** (1 / mpf(p) - 1 / mpf(r))
        assert norm(x, r) <= norm(x, p) + EPS and norm(x, p) <= constant * norm(x, r) + EPS
        ones, first = [1] * n, [1] + [0] * (n - 1)
        assert abs(norm(ones, p) - constant * norm(ones, r)) < EPS and norm(first, p) == norm(first, r) == 1
for p in (10, 100, 1000):
    assert 3 <= norm([1, -3, 3, 2], p) <= mpf(4) ** (1 / mpf(p)) * 3
assert abs(norm([1, -3, 3, 2], 10000) - 3) < mpf("0.001")

# Trois intégrales : exposants, puis f(t) = t.
assert F(2, 3) + F(1, 3) == 1 and F(2, 3) + F(4, 3) == 2
assert F(2, 3) * F(3, 2) == 1 and F(4, 3) * 3 == 4
t = symbols("t", positive=True)
assert [integrate(t**k, (t, 0, 1)) for k in (2, 1, 4)] == [Rational(1, 3), Rational(1, 2), Rational(1, 5)]
assert Rational(1, 2) ** 2 * Rational(1, 5) == Rational(1, 20) > Rational(1, 27)
assert abs(float(1 / root(20, 3)) - 0.368) < 0.0005

# Pièges.
assert 8 > root(8, 3) ** 2 == 4
assert norm([1, 1], 1) == 2 == norm([1, 0], 1) + norm([0, 1], 1)
assert abs(1 * 1 + 2 * 4 - norm([1, 2], 3) * norm([1, 4], mpf(3) / 2)) < EPS
