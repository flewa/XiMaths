"""Vérifie les calculs de backend/courses/notes/demonstrations/integrale-de-gauss.md."""

import mpmath as mp
import sympy as sp

t, x, r, theta = sp.symbols("t x r theta", real=True)
m = sp.symbols("m", real=True)
sigma = sp.symbols("sigma", positive=True)

# L'intégrale de Gauss, sur [0, +∞[ et sur ℝ.
assert sp.integrate(sp.exp(-t**2), (t, 0, sp.oo)) == sp.sqrt(sp.pi) / 2
assert sp.integrate(sp.exp(-t**2), (t, -sp.oo, sp.oo)) == sp.sqrt(sp.pi)


def F(a):
    return mp.quad(lambda s: mp.exp(-a**2 * (1 + s**2)) / (1 + s**2), [0, 1])


def G(a):
    return mp.quad(lambda s: mp.exp(-s**2), [0, a]) ** 2


# F + G est constante, égale à π/4 ; et 0 ≤ F(x) ≤ (π/4) e^{-x²}.
for a in (0, 0.3, 1, 2.5, 5):
    assert abs(F(a) + G(a) - mp.pi / 4) < 1e-12
    assert 0 <= F(a) <= mp.pi / 4 * mp.exp(-a**2) + 1e-15

# F'(x) = -2x e^{-x²} ∫_0^1 e^{-x² t²} dt = -G'(x) (dérivées numériques).
for a in (0.5, 1.7):
    assert abs(mp.diff(F, a) + mp.diff(G, a)) < 1e-10

# Coordonnées polaires, loi normale, Γ(1/2).
assert sp.integrate(sp.integrate(sp.exp(-r**2) * r, (r, 0, sp.oo)), (theta, 0, 2 * sp.pi)) == sp.pi
density = sp.exp(-(x - m) ** 2 / (2 * sigma**2)) / (sigma * sp.sqrt(2 * sp.pi))
assert sp.simplify(sp.integrate(density, (x, -sp.oo, sp.oo))) == 1
assert sp.gamma(sp.Rational(1, 2)) == sp.sqrt(sp.pi)

# Encadrement 1 - t² ≤ e^{-t²} ≤ 1/(1 + t²).
for k in range(-3000, 3001):
    s = k / 1000
    assert 1 - s**2 <= mp.exp(-s**2) <= 1 / (1 + s**2)

print("Gauss : valeur de l'intégrale, F + G = π/4, F' = -G', polaires, loi normale, Γ(1/2), encadrement.")
