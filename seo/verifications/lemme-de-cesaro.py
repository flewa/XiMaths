"""Vérifie les calculs de backend/courses/notes/demonstrations/lemme-de-cesaro.md."""

import math

import sympy as sp

# La réciproque est fausse : u_n = (-1)^n n'a pas de limite, mais sa moyenne v_n tend vers 0.
total = 0
for n in range(1, 10001):
    total += (-1) ** n
    assert abs(total / n) <= 1 / n

# Développement en 0 : 1/sin²x = 1/x² + 1/3 + o(1).
x = sp.symbols("x")
assert sp.limit(1 / sp.sin(x) ** 2 - 1 / x**2, x, 0) == sp.Rational(1, 3)

# Application : u_{n+1} = sin u_n, avec u_0 dans ]0, π[ ; n u_n² → 3, soit u_n ~ √(3/n).
for u0 in (0.5, 1.0, 3.0):
    u = u0
    for _ in range(10**6):
        u = math.sin(u)
    assert abs(10**6 * u * u - 3) < 0.01, (u0, 10**6 * u * u)

# Sommation de Cesàro : Σ (-1)^n (n ≥ 0) a pour somme de Cesàro 1/2.
partial, mean_sum = 0, 0
for n in range(100000):
    partial += (-1) ** n
    mean_sum += partial
assert abs(mean_sum / 100000 - 0.5) < 1e-4

print("Cesàro : réciproque fausse, développement de 1/sin², u_n ~ √(3/n), somme de Cesàro 1/2.")
