"""Vérifie les calculs de backend/courses/notes/demonstrations/irrationalite-de-racine-de-2.md."""

from math import isqrt

from sympy import cbrt, log, simplify, sqrt

# Aucune fraction p/q avec q ≤ 2000 n'a pour carré 2 ; p² = 2q² impose p pair puis q pair.
for q in range(1, 2001):
    p = isqrt(2 * q * q)
    assert p * p != 2 * q * q
for p in range(0, 200):
    assert (p * p) % 2 == p % 2  # p² pair ⟺ p pair

# √n rationnel ⟺ n carré parfait.
for m in range(0, 200):
    assert sqrt(m).is_rational == (isqrt(m) ** 2 == m)

# Descente infinie : si √2 = p/q, alors √2 = (2q - p)/(p - q), avec 0 < p - q < q.
s = sqrt(2)
assert simplify((2 - s) / (s - 1) - s) == 0  # (2q - p)/(p - q) en remplaçant p par √2 q
assert 1 < s < 2 and 0 < s - 1 < 1

# Autres irrationnels de la remarque.
assert not cbrt(2).is_rational and not sqrt(3).is_rational
assert all(10**p != 2**q for p in range(1, 40) for q in range(1, 140))
assert (log(2, 10)).is_rational is not True

print("√2 : pas de p/q avec q ≤ 2000, critère des carrés parfaits, descente, ∛2, √3, log₁₀ 2.")
