"""Vérifie les calculs de backend/courses/notes/demonstrations/inegalite-de-cauchy-schwarz.md."""

from random import Random

from sympy import exp, expand, integrate, symbols

lam, x1, x2, y1, y2 = symbols("lambda x1 x2 y1 y2", real=True)

# Le trinôme ‖x + λy‖² = ‖y‖² λ² + 2⟨x, y⟩ λ + ‖x‖², et son discriminant.
xy = x1 * y1 + x2 * y2
nx2, ny2 = x1**2 + x2**2, y1**2 + y2**2
assert expand((x1 + lam * y1) ** 2 + (x2 + lam * y2) ** 2 - (ny2 * lam**2 + 2 * xy * lam + nx2)) == 0
# Discriminant / 4 = ⟨x, y⟩² - ‖x‖² ‖y‖² = -(x1 y2 - x2 y1)² ≤ 0.
assert expand(xy**2 - nx2 * ny2 + (x1 * y2 - x2 * y1) ** 2) == 0

rng = Random(1)
for _ in range(300):
    u = [rng.uniform(-5, 5) for _ in range(6)]
    v = [rng.uniform(-5, 5) for _ in range(6)]
    s = sum(p * q for p, q in zip(u, v))
    nu = sum(p * p for p in u) ** 0.5
    nv = sum(q * q for q in v) ** 0.5
    assert abs(s) <= nu * nv + 1e-9
    # Inégalité triangulaire.
    assert sum((p + q) ** 2 for p, q in zip(u, v)) ** 0.5 <= nu + nv + 1e-9

# Cas d'égalité : y = c x.
u = [1, -2, 3]
for c in (2, -3):
    v = [c * p for p in u]
    s = sum(p * q for p, q in zip(u, v))
    assert s**2 == sum(p * p for p in u) * sum(q * q for q in v)
    assert (s > 0) == (c > 0)  # égalité sans valeur absolue ssi c > 0

# Version intégrale, sur un exemple : (∫ f g)² ≤ ∫ f² ∫ g² sur [0, 1].
t = symbols("t")
f, g = t, exp(t)
lhs = integrate(f * g, (t, 0, 1)) ** 2
rhs = integrate(f**2, (t, 0, 1)) * integrate(g**2, (t, 0, 1))
assert lhs == 1 and (rhs - lhs).evalf() > 0

print("Cauchy-Schwarz : trinôme et discriminant, tirages, égalité, inégalité triangulaire, intégrales.")
