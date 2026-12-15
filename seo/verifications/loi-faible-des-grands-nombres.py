"""Vérifie les calculs de backend/courses/notes/demonstrations/loi-faible-des-grands-nombres.md."""

from itertools import product

from sympy import Rational, symbols, simplify

# Markov et Bienaymé-Tchebychev sur une loi discrète : dé équilibré.
faces = range(1, 7)
P = Rational(1, 6)
E = sum(P * k for k in faces)
V = sum(P * (k - E) ** 2 for k in faces)
for a in (1, 2, Rational(7, 2), 5, 6):
    assert sum(P for k in faces if k >= a) <= E / a
for eps in (Rational(1, 2), 1, 2, Rational(5, 2)):
    assert sum(P for k in faces if abs(k - E) >= eps) <= V / eps**2

# E(S_n / n) = m et V(S_n / n) = σ²/n, calculés exactement pour n = 3 lancers.
n = 3
outcomes = list(product(faces, repeat=n))
mean = sum(Rational(sum(o), n) for o in outcomes) / len(outcomes)
var = sum((Rational(sum(o), n) - mean) ** 2 for o in outcomes) / len(outcomes)
assert mean == E and var == V / n
for eps in (Rational(1, 2), 1, Rational(3, 2)):
    prob = Rational(sum(1 for o in outcomes if abs(Rational(sum(o), n) - E) >= eps), len(outcomes))
    assert prob <= V / (n * eps**2)

# Bernoulli : σ² = p(1 - p) ≤ 1/4 ; erreur 0,01 avec probabilité ≥ 0,95 dès n = 50 000.
p = symbols("p", real=True)
assert simplify(Rational(1, 4) - p * (1 - p) - (p - Rational(1, 2)) ** 2) == 0
assert Rational(1, 4 * 50000) / Rational(1, 100) ** 2 == Rational(1, 20)
assert 1 - Rational(1, 20) == Rational(95, 100)

print("Grands nombres : Markov et Tchebychev sur un dé, E et V de la moyenne, n = 50 000.")
