"""Vérifie les calculs de backend/courses/notes/demonstrations/theoreme-de-schwarz.md."""

import sympy as sp

x, y, h = sp.symbols("x y h", real=True)
f = x * y * (x**2 - y**2) / (x**2 + y**2)  # prolongée par f(0, 0) = 0


def value(a, b):
    return 0 if (a, b) == (0, 0) else f.subs({x: a, y: b})


# ∂x f(0, y) = -y et ∂y f(x, 0) = x (par la définition, f(0, ·) et f(·, 0) étant nulles).
dx_at_0 = sp.limit((f.subs(x, h) - 0) / h, h, 0)
assert sp.simplify(dx_at_0 + y) == 0
dy_at_0 = sp.limit((f.subs(y, h) - 0) / h, h, 0)
assert sp.simplify(dy_at_0 - x) == 0

# Donc ∂y∂x f(0, 0) = -1 et ∂x∂y f(0, 0) = 1.
assert sp.diff(-y, y) == -1 and sp.diff(x, x) == 1

# Les dérivées croisées ne sont pas continues en (0, 0) : hors de l'origine, elles valent
# (x⁶ + 9x⁴y² - 9x²y⁴ - y⁶)/(x² + y²)³, qui vaut 1 sur l'axe y = 0 et -1 sur l'axe x = 0.
mixed = sp.simplify(sp.diff(f, x, y))
assert sp.simplify(mixed - sp.diff(f, y, x)) == 0
assert sp.simplify(mixed - (x**6 + 9 * x**4 * y**2 - 9 * x**2 * y**4 - y**6) / (x**2 + y**2) ** 3) == 0
assert sp.simplify(mixed.subs(y, 0)) == 1 and sp.simplify(mixed.subs(x, 0)) == -1

# Pour une fonction de classe C², les dérivées croisées coïncident.
g = sp.exp(x * y) * sp.sin(x + y**2) + x**3 * y
assert sp.simplify(sp.diff(g, x, y) - sp.diff(g, y, x)) == 0

print("Schwarz : contre-exemple (dérivées croisées -1 et 1 en 0, non continues), cas C².")
