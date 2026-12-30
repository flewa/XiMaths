"""Vérifie les calculs de backend/courses/notes/articles/diagonale-de-cantor.md."""

from fractions import Fraction as F
from itertools import combinations, product
from math import floor
from random import Random

rng = Random(1891)


def digits(x, count):
    """Les `count` premières décimales du développement propre de x dans [0, 1[."""
    result = []
    for _ in range(count):
        x *= 10
        result.append(floor(x))
        x -= floor(x)
    return result


def value(prefix, period):
    """La valeur exacte de 0,prefix(period)(period)…"""
    head = sum(F(d, 10**k) for k, d in enumerate(prefix, 1))
    cycle = sum(F(d, 10**k) for k, d in enumerate(period, 1))
    return head + cycle / (1 - F(1, 10 ** len(period))) / 10 ** len(prefix)


def change(digit):
    return 4 if digit == 5 else 5


# L'exemple de l'idée.
rows = [[5, 1, 0, 5, 1], [1, 4, 1, 5, 9], [3, 3, 3, 3, 3], [7, 1, 8, 2, 8], [0, 0, 0, 0, 0]]
diagonal = [rows[i][i] for i in range(5)]
assert diagonal == [5, 4, 3, 2, 0]
assert [change(d) for d in diagonal] == [4, 5, 5, 5, 5]
assert value([4], [9]) == F(1, 2) == value([5], [0])

# Lemme : 9 Σ_{k>m} 10^-k = 10^-m, et deux écritures (périodiques) du même nombre sont égales,
# ou finissent l'une par des 0, l'autre par des 9.
for m in range(8):
    assert value([0] * m, [9]) == F(1, 10**m)
seen = {}
for prefix in product(range(10), repeat=3):
    for period in range(10):
        seen.setdefault(value(prefix, [period]), set()).add((*prefix, *[period] * 5))
for writings in seen.values():
    assert len(writings) <= 2
    if len(writings) == 2:
        assert {w[-1] for w in writings} == {0, 9}

# Étape 2 : bornes 4/9 et 5/9, et x différent de chaque terme, sur des listes au hasard.
assert value([], [4]) == F(4, 9) and value([], [5]) == F(5, 9)
for _ in range(200):
    size = 12
    numbers = []
    for _ in range(size):
        q = rng.randint(1, 400)
        numbers.append(F(rng.randrange(q), q))
    c = [change(digits(x, size)[n]) for n, x in enumerate(numbers)]
    # Quelle que soit la suite (des 4 et des 5), x est entre ces deux bornes, hors de la liste.
    low, high = value(c, [4]), value(c, [5])
    assert F(4, 9) <= low < high <= F(5, 9)
    assert not any(low <= x <= high for x in numbers)

# Segments emboîtés : x_n est hors de I_n, de longueur (b - a)/3^n.
for _ in range(100):
    left, right = F(-1), F(2)
    for n in range(1, 25):
        x = F(rng.randint(-1000, 2000), 1000) if n % 2 else (left if n % 4 else right)
        third = (right - left) / 3
        assert left + third < right - third
        a, b = left, right
        if not left <= x <= left + third:
            right = left + third
        else:
            left = right - third
        assert not left <= x <= right and a <= left < right <= b and right - left == F(3, 3**n)

# Théorème de Cantor : toutes les applications de E dans P(E), pour E de 0 à 3 éléments.
for size in range(4):
    parts = [frozenset(c) for r in range(size + 1) for c in combinations(range(size), r)]
    for f in product(parts, repeat=size):
        assert frozenset(x for x in range(size) if x not in f[x]) not in f

# Parties finies de N : A ↦ Σ 2^k est une bijection.
assert sum(2**k for k in (0, 1, 3)) == 11
codes = [sum(2**k for k in c) for r in range(11) for c in combinations(range(10), r)]
assert sorted(codes) == list(range(2**10))

# Plan privé d'une partie dénombrable : le point C, sur un exemple (grille de rationnels).
A, B, s, t = (F(0), F(0)), (F(1), F(0)), F(2), F(-3)
cx = (B[1] - A[1] + s * A[0] - t * B[0]) / (s - t)
assert A[1] + s * (cx - A[0]) == B[1] + t * (cx - B[0])

# Piège : retirer 1 à chaque chiffre (0 devient 9) redonne x_1.
trap = [F(1, 2)] + [F(0)] * 20
assert [digits(x, 21)[n] for n, x in enumerate(trap)] == [5] + [0] * 20
assert [(digits(x, 21)[n] - 1) % 10 for n, x in enumerate(trap)] == [4] + [9] * 20
assert value([4], [9]) == trap[0]

# A ↦ Σ 10^-(k+1) est injective (parties de {0, …, 11}).
images = {sum(F(1, 10 ** (k + 1)) for k in c) for r in range(13) for c in combinations(range(12), r)}
assert len(images) == 2**12
