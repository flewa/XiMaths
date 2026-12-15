"""Vérifie les calculs de backend/courses/notes/demonstrations/bornes-atteintes-et-theoreme-de-heine.md."""

from sympy import Interval, Rational, limit, oo, pi, sin, symbols

x, n = symbols("x n", positive=True)

# 1/x est continue sur ]0, 1] mais non bornée : elle tend vers +∞ en 0.
assert limit(1 / x, x, 0, "+") == oo

# sin(1/x) n'est pas uniformément continue sur ]0, 1] : deux points aussi proches qu'on veut,
# x_n = 1/(2nπ + π/2) et y_n = 1/(2nπ - π/2), donnent sin = 1 et sin = -1.
for k in range(1, 50):
    a, b = 1 / (2 * k * pi + pi / 2), 1 / (2 * k * pi - pi / 2)
    assert sin(1 / a) == 1 and sin(1 / b) == -1
assert limit(1 / (2 * n * pi - pi / 2) - 1 / (2 * n * pi + pi / 2), n, oo) == 0

# x² n'est pas uniformément continue sur [0, +∞[ : (n + 1/n)² - n² = 2 + 1/n² ≥ 2.
assert ((n + 1 / n) ** 2 - n**2).expand() == 2 + 1 / n**2

# Borne supérieure approchée : M - 1/n < f(x_n) ≤ M force f(x_n) → M (encadrement).
M = symbols("M")
assert limit(M - Rational(1) / n, n, oo) == M

# Le segment est fermé : la limite d'une suite de [a, b] reste dans [a, b] (ex. 1 - 1/n → 1).
assert limit(1 - 1 / n, n, oo) in Interval(0, 1)

print("Heine : 1/x non bornée, sin(1/x) et x² non uniformément continues, encadrements.")
