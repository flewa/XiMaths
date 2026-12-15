"""Vérifie les calculs de backend/courses/notes/demonstrations/derivation-suite-de-fonctions.md."""

from sympy import cos, diff, integrate, limit, oo, sin, sqrt, symbols

x, t, a = symbols("x t a", real=True)
n = symbols("n", positive=True, integer=True)

# u_n = sin(nx)/√n : |u_n| ≤ 1/√n → 0 uniformément, mais u_n'(0) = √n → +∞.
u = sin(n * x) / sqrt(n)
assert diff(u, x) == sqrt(n) * cos(n * x)
assert limit(1 / sqrt(n), n, oo) == 0
assert diff(u, x).subs(x, 0) == sqrt(n) and limit(sqrt(n), n, oo) == oo

# u_n(x) = u_n(a) + ∫_a^x u_n' (exemple), et la majoration |∫_a^x (u_n' - v)| ≤ |x - a| sup.
w = x**3 / 3 + x / n
assert (w.subs(x, a) + integrate(diff(w, x).subs(x, t), (t, a, x)) - w).simplify() == 0
# Ici u_n' = x² + 1/n → v = x² uniformément sur tout segment : sup |u_n' - v| = 1/n.
assert limit(1 / n, n, oo) == 0
assert (integrate(t**2, (t, 0, x)) - x**3 / 3).simplify() == 0  # u = x³/3, u' = v

print("Dérivation des limites : sin(nx)/√n, formule intégrale, convergence des dérivées.")
