"""Vérifie les calculs de backend/courses/notes/demonstrations/theoreme-du-point-fixe.md."""

from math import cos, sin, sqrt

from sympy import Rational, diff, simplify, sqrt as ssqrt, symbols

# cos sur [0, 1] : k = sin 1 < 1, et la majoration ‖x_n - ℓ‖ ≤ k^n/(1 - k) ‖x_1 - x_0‖.
k = sin(1)
assert k < 1 and cos(1) > 0
for x0 in (0.0, 0.3, 1.0):
    xs = [x0]
    for _ in range(200):
        xs.append(cos(xs[-1]))
    ell = xs[-1]
    assert abs(cos(ell) - ell) < 1e-15
    for n in range(0, 60):
        assert abs(xs[n] - ell) <= k**n / (1 - k) * abs(xs[1] - xs[0]) + 1e-12
        assert abs(xs[n + 1] - xs[n]) <= k**n * abs(xs[1] - xs[0]) + 1e-12
assert abs(ell - 0.7390851332151607) < 1e-12

# Somme géométrique : Σ_{p≥n} k^p = k^n/(1 - k).
q = Rational(2, 3)
assert sum(q**p for p in range(5, 400)) - q**5 / (1 - q) < Rational(1, 10**60)

# f(x) = √(1 + x²) : |f'| < 1 mais pas de point fixe, car f(x) > |x|.
x = symbols("x", real=True)
f = ssqrt(1 + x**2)
assert simplify(diff(f, x) - x / ssqrt(1 + x**2)) == 0
assert all(sqrt(1 + t * t) > abs(t) for t in [i / 10 for i in range(-100, 101)])

# x ↦ x/2 sur ]0, 1] : contractante, sans point fixe dans ]0, 1].
assert all(t / 2 != t for t in [i / 100 for i in range(1, 101)])

print("Point fixe : x ↦ cos x, majorations k^n, √(1 + x²) et x/2 en contre-exemples.")
