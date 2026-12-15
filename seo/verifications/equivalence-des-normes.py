"""Vérifie les calculs de backend/courses/notes/demonstrations/equivalence-des-normes.md."""

from random import Random

# Majoration : N(x) ≤ β N∞(x) avec β = Σ N(e_i), pour N = norme 1 et norme 2 dans une base.
rng = Random(0)
for _ in range(500):
    v = [rng.uniform(-10, 10) for _ in range(4)]
    ninf = max(abs(c) for c in v)
    n1 = sum(abs(c) for c in v)
    n2 = sum(c * c for c in v) ** 0.5
    assert n1 <= 4 * ninf + 1e-12 and n2 <= 4 * ninf + 1e-12
    # Minoration : α = min sur la sphère de N∞ ; pour N1 et N2, α = 1.
    assert n1 >= ninf - 1e-12 and n2 >= ninf - 1e-12

# Dimension infinie : P_n = 1 + X + … + X^n, N1(P_n) = n + 1 et N∞(P_n) = 1.
for n in range(0, 50):
    coeffs = [1] * (n + 1)
    assert sum(abs(c) for c in coeffs) == n + 1 and max(abs(c) for c in coeffs) == 1

print("Équivalence des normes : N1, N2 contre N∞ en dimension 4, contre-exemple sur ℝ[X].")
