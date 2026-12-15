"""Vérifie les calculs de backend/courses/notes/demonstrations/theoreme-de-rolle-et-accroissements-finis.md."""

from sympy import Abs, I, Interval, Rational, S, diff, exp, pi, simplify, sin, solveset, symbols

x, a, b = symbols("x a b", real=True)

# g(x) = f(x) - f(a) - (f(b) - f(a))/(b - a) (x - a) s'annule en a et en b.
f = x**3 - x
g = f - f.subs(x, a) - (f.subs(x, b) - f.subs(x, a)) / (b - a) * (x - a)
assert simplify(g.subs(x, a)) == 0 and simplify(g.subs(x, b)) == 0

# Exemples de points c des accroissements finis.
for f, (lo, hi) in ((x**3 - x, (0, 2)), (sin(x), (0, pi / 2)), (exp(x), (0, 1)), (x**2, (-1, 3))):
    slope = (f.subs(x, hi) - f.subs(x, lo)) / (hi - lo)
    cs = solveset(diff(f, x) - slope, x, Interval.open(lo, hi))
    assert cs != S.EmptySet

# Rolle : f(a) = f(b) ⇒ f' s'annule ; exemple sin sur [0, π].
assert solveset(diff(sin(x), x), x, Interval.open(0, pi)) == {pi / 2}

# Rolle est faux à valeurs complexes : e^{it} vaut 1 en 0 et 2π, sa dérivée i e^{it} est de module 1.
t = symbols("t", real=True)
assert exp(I * 0) == 1 and exp(I * 2 * pi) == 1
assert simplify(Abs(diff(exp(I * t), t))) == 1

# |x| sur [-1, 1] : même valeur aux bouts, dérivée ±1, jamais nulle.
assert Abs(-1) == Abs(1)
assert diff(Abs(x), x).subs(x, Rational(1, 2)) == 1 and diff(Abs(x), x).subs(x, -Rational(1, 2)) == -1

# Inégalité des accroissements finis : |sin y - sin x| ≤ |y - x|.
pts = [Rational(k, 7) for k in range(-20, 21)]
assert all(Abs(sin(p) - sin(q)).evalf() <= Abs(p - q) + 1e-15 for p in pts for q in pts)

print("Rolle et accroissements finis : fonction g, exemples de c, contre-exemples e^{it} et |x|.")
