"""Vérifie les calculs de backend/courses/notes/demonstrations/theoreme-de-bolzano-weierstrass.md."""

from math import sin
from random import Random

from sympy import Matrix, Rational, floor, sqrt as ssqrt


# Les pics donnent une sous-suite décroissante ; hors des pics, une sous-suite strictement croissante.
rng = Random(2)
for _ in range(50):
    u = [rng.uniform(-1, 1) for _ in range(200)]
    peaks = [i for i in range(len(u)) if all(u[i] >= u[m] for m in range(i + 1, len(u)))]
    assert all(u[a] >= u[b] for a, b in zip(peaks, peaks[1:]))
    start = max(peaks[:-1], default=-1) + 1  # après l'avant-dernier pic, seul le dernier indice est un pic
    idx = [start]
    while idx[-1] < len(u) - 1 and idx[-1] not in peaks:
        idx.append(next(m for m in range(idx[-1] + 1, len(u)) if u[m] > u[idx[-1]]))
    assert all(u[a] < u[b] for a, b in zip(idx, idx[1:]))

# Exemple : sin n, bornée, a des pics en nombre infini (on en compte beaucoup sur un horizon fini).
u = [sin(k) for k in range(3000)]
peaks = [i for i in range(2000) if all(u[i] >= u[m] for m in range(i + 1, 3000))]
assert all(u[a] >= u[b] for a, b in zip(peaks, peaks[1:]))

# Faux dans ℚ : les troncatures décimales de √2 sont rationnelles, croissantes, et tendent vers √2 ∉ ℚ.
t = [floor(10**k * ssqrt(2)) / 10**k for k in range(1, 20)]
assert all(x.is_rational for x in t) and all(a <= b for a, b in zip(t, t[1:]))
assert all(0 <= ssqrt(2) - x < Rational(1, 10**k) for k, x in enumerate(t, start=1))
assert not ssqrt(2).is_rational

# Faux dans ℓ² : ‖e_n - e_m‖ = √2.
e = lambda k: Matrix([1 if i == k else 0 for i in range(10)])
assert all((e(a) - e(b)).norm() == ssqrt(2) for a in range(10) for b in range(10) if a != b)

print("Bolzano-Weierstrass : pics et sous-suites monotones, contre-exemples dans ℚ et dans ℓ².")
