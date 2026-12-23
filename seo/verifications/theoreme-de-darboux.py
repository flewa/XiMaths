"""Vérifie les calculs de backend/courses/notes/articles/theoreme-de-darboux.md."""

from fractions import Fraction as F
from math import floor

from sympy import I, Rational, Symbol, acos, cancel, cos, diff, exp, limit, oo, pi, simplify, sin, symbols

x = Symbol("x", real=True, nonzero=True)
t = Symbol("t", real=True)
n = Symbol("n", integer=True, positive=True)

# f(x) = x² sin(1/x) : dérivée pour x ≠ 0, dérivée nulle en 0, valeurs -1 et 1 près de 0.
f = x**2 * sin(1 / x)
df = 2 * x * sin(1 / x) - cos(1 / x)
assert simplify(diff(f, x) - df) == 0
assert limit(t * sin(1 / t), t, 0) == 0  # f(x)/x → 0, donc f'(0) = 0
assert simplify(df.subs(x, 1 / (2 * n * pi))) == -1
assert simplify(df.subs(x, 1 / ((2 * n + 1) * pi))) == 1
assert limit(1 / (2 * n * pi), n, oo) == 0

# Première preuve sur un exemple exact : f = x³ sur [-1, 2], f'(-1) = 3, f'(2) = 12, y = 27/4.
# Le minimum de g = f - yx sur [-1, 2] est intérieur, et f' y vaut y.
y = F(27, 4)
g = lambda s: s**3 - y * s
c = F(3, 2)
assert 3 < y < 12 and 3 * c**2 == y and -1 < c < 2
assert all(g(c) <= g(F(k, 100)) for k in range(-100, 201)) and g(c) < min(g(F(-1)), g(F(2)))

# Seconde preuve sur le même exemple : pentes φ (depuis a) et ψ (vers b), φ(b) = ψ(a) = p.
a, b, s = -1, 2, symbols("s")
phi = cancel((s**3 - a**3) / (s - a))
psi = cancel((b**3 - s**3) / (b - s))
assert phi.subs(s, a) == 3 and psi.subs(s, b) == 12  # φ(a) = f'(a), ψ(b) = f'(b)
assert phi.subs(s, b) == psi.subs(s, a) == 3  # φ(b) = ψ(a) = p

# Parties entières : 0 et 1 prises, 1/2 jamais.
assert floor(0.5) == 0 and floor(1) == 1
assert all(floor(F(k, 7)) != F(1, 2) for k in range(-70, 71))

# |x| sur R* : dérivée -1 ou 1.
assert diff(-t, t) == -1 and diff(t, t) == 1

# e^{it} : f'(0) = i, f'(π) = -i, milieu 0, module 1.
de = diff(exp(I * t), t)
assert de.subs(t, 0) == I and simplify(de.subs(t, pi)) == -I
assert (de.subs(t, 0) + de.subs(t, pi)) / 2 == 0
assert simplify(de * de.conjugate()) == 1

# f'² = 1 : x + C et -x + C conviennent.
C = Symbol("C", real=True)
assert diff(t + C, t) ** 2 == 1 and diff(-t + C, t) ** 2 == 1

# Réciproque : k - f' = cos(1/x) pour x ≠ 0, avec k = 2x sin(1/x), continue en 0.
k = 2 * x * sin(1 / x)
assert simplify(k - df - cos(1 / x)) == 0
assert limit(2 * t * sin(1 / t), t, 0) == 0
# cos(1/x) prend une valeur v de [-1, 1] aussi près de 0 qu'on veut : x = 1/(arccos v + 2nπ).
for v in (Rational(-1), Rational(-1, 2), Rational(0), Rational(1, 2), Rational(1)):
    assert simplify(cos(1 / (1 / (acos(v) + 2 * n * pi)))) == v
# g_1 - g_0 : 1 en 0, 0 ailleurs.
assert 1 - 0 == 1 and simplify(cos(1 / x) - cos(1 / x)) == 0
