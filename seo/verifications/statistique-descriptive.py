"""Vérifie les calculs de backend/courses/notes/sup/statistique-descriptive.md."""

from fractions import Fraction as F
from math import ceil, isclose, sqrt
from random import Random

from sympy import Rational, diff, expand, solve, symbols


def moyenne(x):
    return F(sum(x)) / len(x)


def covariance(x, y):
    mx, my = moyenne(x), moyenne(y)
    return sum((a - mx) * (b - my) for a, b in zip(x, y)) / len(x)


def variance(x):
    return covariance(x, x)


def mediane(x):
    x, n = sorted(x), len(x)
    return F(x[(n + 1) // 2 - 1]) if n % 2 else F(x[n // 2 - 1] + x[n // 2]) / 2


def quartile(x, part):
    # La plus petite valeur telle qu'au moins cette part des données lui soit inférieure ou égale.
    return min(c for c in x if F(sum(v <= c for v in x), len(x)) >= part)


# Exemple des huit notes.
notes = [8, 9, 9, 10, 12, 13, 15, 20]
assert sum(notes) == 96 and moyenne(notes) == 12
assert mediane(notes) == 11
assert quartile(notes, F(1, 4)) == 9 == sorted(notes)[1]
assert quartile(notes, F(3, 4)) == 13 == sorted(notes)[5]
assert sum(v * v for v in notes) == 1264 and variance(notes) == 14
assert round(sqrt(14), 1) == 3.7

# Exemple de la droite de régression.
x, y = [0, 1, 2, 3, 4], [1, 3, 4, 6, 6]
assert (moyenne(x), moyenne(y)) == (2, 4)
assert (variance(x), variance(y), covariance(x, y)) == (2, F(36, 10), F(26, 10))
a = covariance(x, y) / variance(x)
assert a == F(13, 10) and moyenne(y) - a * moyenne(x) == F(14, 10)
r = float(covariance(x, y)) / sqrt(variance(x) * variance(y))
assert isclose(r, 2.6 / sqrt(7.2)) and round(r, 2) == 0.97

# Les formules générales, sur des séries tirées au hasard, en calcul exact.
rng = Random(7)
u, v = symbols("u v")
for _ in range(25):
    n = rng.randint(3, 9)
    x = [rng.randint(-9, 9) for _ in range(n)]
    y = [rng.randint(-9, 9) for _ in range(n)]
    if variance(x) == 0 or variance(y) == 0:
        continue
    # Koenig-Huygens, pour la variance et pour la covariance.
    assert variance(x) == F(sum(t * t for t in x), n) - moyenne(x) ** 2
    assert covariance(x, y) == F(sum(s * t for s, t in zip(x, y)), n) - moyenne(x) * moyenne(y)
    # Transformation affine, avec une pente positive, négative ou nulle.
    for p in (3, -2, 0):
        z = [p * t + 5 for t in x]
        assert moyenne(z) == p * moyenne(x) + 5 and variance(z) == p**2 * variance(x)
        assert mediane(z) == p * mediane(x) + 5
        # La corrélation garde sa valeur si p > 0, et change de signe si p < 0.
        assert covariance(z, y) == p * covariance(x, y)
    # Écarts à un réel m quelconque.
    for m in (0, F(1, 2), -4):
        assert sum((t - m) ** 2 for t in x) / F(n) == variance(x) + (moyenne(x) - m) ** 2
    # Variance d'une somme.
    assert variance([s + t for s, t in zip(x, y)]) == variance(x) + 2 * covariance(x, y) + variance(y)
    # |r| <= 1.
    assert covariance(x, y) ** 2 <= variance(x) * variance(y)
    # Moindres carrés : un seul point critique, le couple annoncé, et le minimum annoncé.
    S = expand(sum((t - u * s - v) ** 2 for s, t in zip(x, y)) * Rational(1, n))
    sol = solve([diff(S, u), diff(S, v)], [u, v], dict=True)
    a = covariance(x, y) / variance(x)
    b = moyenne(y) - a * moyenne(x)
    assert sol == [{u: Rational(a.numerator, a.denominator), v: Rational(b.numerator, b.denominator)}]
    mini = variance(y) - covariance(x, y) ** 2 / variance(x)
    assert S.subs(sol[0]) == Rational(mini.numerator, mini.denominator)

# |r| = 1 quand les points sont alignés.
x = [1, 2, 4, 7]
assert covariance(x, [3 - 2 * t for t in x]) ** 2 == variance(x) * variance([3 - 2 * t for t in x])

# Pièges. La moyenne des moyennes, et celle des variances, ne sont pas celles du tout.
g, h = [0, 2], [10, 10, 10, 14]
assert moyenne(g + h) != (moyenne(g) + moyenne(h)) / 2 and variance(g + h) != (variance(g) + variance(h)) / 2
# Corrélation nulle, et pourtant y = x².
x = [-2, -1, 0, 1, 2]
assert covariance(x, [t * t for t in x]) == 0
# La droite de régression de x en y n'est pas celle de y en x.
x, y = [0, 1, 2, 3, 4], [1, 3, 4, 6, 6]
assert covariance(x, y) / variance(x) != variance(y) / covariance(x, y)
# Rang des quartiles : le même que par la formule usuelle.
for n in range(1, 40):
    assert quartile(list(range(1, n + 1)), F(1, 4)) == ceil(F(n, 4))
