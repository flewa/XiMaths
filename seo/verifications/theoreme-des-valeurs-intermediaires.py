"""Vérifie les calculs de backend/courses/notes/demonstrations/theoreme-des-valeurs-intermediaires.md."""

from fractions import Fraction

from sympy import cos, sqrt


def dichotomy(f, a, b, steps):
    """La construction de la preuve, avec f(a) ≤ 0 ≤ f(b)."""
    for _ in range(steps):
        m = (a + b) / 2
        if f(m) <= 0:
            a = m
        else:
            b = m
        assert f(a) <= 0 <= f(b)
    return a, b


# x² - 2 sur [0, 2] : la dichotomie encadre √2 à (b - a)/2^n près.
a, b = dichotomy(lambda t: t * t - 2, Fraction(0), Fraction(2), 30)
assert b - a == Fraction(2, 2**30)
assert a <= sqrt(2) <= b

# Dix étapes divisent l'incertitude par 2^10 = 1024, « environ mille ».
assert 2**10 == 1024

# Sur ℚ : x² - 2 change de signe sur [0, 2] sans s'y annuler.
assert all(Fraction(p, q) ** 2 != 2 for q in range(1, 300) for p in range(0, 2 * q + 1))

# Point fixe de f : [0, 1] → [0, 1] continue, via x ↦ f(x) - x (ici x - cos x, après réduction).
a, b = dichotomy(lambda t: t - float(cos(t)), 0.0, 1.0, 40)
assert abs(float(cos(a)) - a) < 1e-10

# Polynôme de degré impair : x³ - x - 1 change de signe sur [1, 2].
a, b = dichotomy(lambda t: t**3 - t - 1, Fraction(1), Fraction(2), 40)
assert abs(float(a) - 1.324717957244746) < 1e-9

print("TVI : dichotomie (√2, point fixe de cos, racine de x³ - x - 1), contre-exemple sur ℚ.")
