"""Vérifie les calculs de backend/courses/notes/articles/theoreme-de-la-bijection.md."""

from fractions import Fraction as F
from math import acos, asin, atan, cos, isclose, log, pi, sin, tan

from mpmath import findroot, mp, mpf
from sympy import S, cbrt, diff, limit, oo, real_roots, solveset, symbols
from sympy import log as ln

x = symbols("x", real=True)
t = symbols("t", positive=True)

# Rédaction : x³ + x − 1 a une seule racine réelle, dans ]0, 1[.
f = x**3 + x - 1
assert diff(f, x) == 3 * x**2 + 1 and solveset(diff(f, x), x, S.Reals) == S.EmptySet
assert limit(f, x, -oo) == -oo and limit(f, x, oo) == oo
assert (f.subs(x, 0), f.subs(x, 1)) == (-1, 1)
roots = real_roots(f)
assert len(roots) == 1 and 0 < roots[0].evalf() < 1

# Étape 4 sur un exemple : le δ de la preuve convient (f = x³ + x − 1, réciproque par dichotomie).
g = lambda s: s**3 + s - 1


def inverse(y, low=-10.0, high=10.0):
    for _ in range(80):
        middle = (low + high) / 2
        low, high = (middle, high) if g(middle) < y else (low, middle)
    return low


for x0 in (-1.5, 0.0, 0.7, 2.0):
    for eps in (0.5, 0.1, 0.01):
        delta = min(g(x0) - g(x0 - eps), g(x0 + eps) - g(x0))
        assert delta > 0
        for k in range(-99, 100):
            assert abs(inverse(g(x0) + delta * k / 100) - x0) < eps

# Dérivée de la réciproque : 1/f'(a) ; racine cubique non dérivable en 0.
for a in (-1.0, 0.0, 0.5, 2.0):
    h = 1e-6
    slope = (inverse(g(a) + h) - inverse(g(a) - h)) / (2 * h)
    assert isclose(slope, 1 / (3 * a**2 + 1), rel_tol=1e-4)
assert limit(cbrt(t) / t, t, 0, "+") == oo

# Suite de solutions : x + ln x = n, x_n ~ n.
assert diff(t + ln(t), t) == 1 + 1 / t
mp.dps = 30
previous = mpf(0)
for n in (0, 1, 2, 10, 100, 10**4, 10**8):
    root = findroot(lambda s: s + mp.log(s), 1) if n == 0 else findroot(lambda s: s + mp.log(s) - n, max(n - log(n), 0.9))
    assert root > previous and abs(root + mp.log(root) - n) < mpf(10) ** -15
    previous = root
assert abs(previous / 10**8 - 1) < 1e-6

# Il faut un intervalle : [0, 1[ ∪ [2, 3] → [0, 2], la réciproque saute de 1 à 2 en 1.
broken = lambda s: s if s < 1 else s - 1
domain = [F(k, 100) for k in range(100)] + [2 + F(k, 100) for k in range(101)]
images = [broken(s) for s in domain]
assert images == sorted(set(images)) and images == [F(k, 100) for k in range(201)]
assert domain[images.index(F(99, 100))] == F(99, 100) and domain[images.index(F(1))] == 2

# Il faut la continuité : la valeur 1/2 n'est pas prise.
jump = lambda s: s if s <= 0 else s + 1
values = [jump(F(k, 50)) for k in range(-200, 201)]
assert values == sorted(set(values)) and not any(0 < v <= 1 for v in values)

# Fonctions usuelles définies par le théorème.
for k in range(-9, 10):
    y = k / 10
    assert isclose(sin(asin(y)), y, abs_tol=1e-12) and -pi / 2 <= asin(y) <= pi / 2
    assert isclose(cos(acos(y)), y, abs_tol=1e-12) and 0 <= acos(y) <= pi
    assert isclose(tan(atan(5 * y)), 5 * y, abs_tol=1e-9) and -pi / 2 < atan(5 * y) < pi / 2

print("Bijection : équation type, δ de la preuve, dérivée de la réciproque, suite x + ln x = n, contre-exemples.")
