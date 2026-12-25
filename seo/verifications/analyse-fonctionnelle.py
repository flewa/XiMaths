"""Vérifie les calculs de backend/courses/notes/licence/analyse-fonctionnelle.md."""

from random import Random

import mpmath
from sympy import Function, I, Matrix, Rational, dsolve, eye, factorial, integrate, pi, simplify, sin, sqrt, symbols, zeros

rng = Random(7)
x, t = symbols("x t", real=True)


def vecteur(n):
    return Matrix([rng.randint(-4, 4) + I * rng.randint(-4, 4) for _ in range(n)])


def scalaire(u, v):
    """Linéaire à gauche, comme dans la fiche."""
    return simplify(sum(a * b.conjugate() for a, b in zip(u, v)))


# Produit scalaire linéaire à gauche, et représentation de Riesz : f(x) = <x, a>, avec a = conjugué des coefficients.
for _ in range(5):
    u, v, a = vecteur(3), vecteur(3), vecteur(3)
    assert simplify(scalaire((2 + I) * u, v) - (2 + I) * scalaire(u, v)) == 0
    f = Matrix([[entree.conjugate() for entree in a]])
    assert simplify((f * u)[0] - scalaire(u, a)) == 0

# Projection sur un convexe : le carré [0, 1]², et l'inégalité qui la caractérise.
for _ in range(20):
    m = [Rational(rng.randint(-30, 30), 7) for _ in range(2)]
    p = [min(max(c, 0), 1) for c in m]
    for _ in range(10):
        y = [Rational(rng.randint(0, 9), 9) for _ in range(2)]
        assert sum((m[k] - p[k]) * (y[k] - p[k]) for k in range(2)) <= 0

# Lax-Milgram en dimension 2, avec une forme non symétrique : solution unique, et la majoration.
A = Matrix([[2, 3], [-3, 2]])  # a(u, v) = vᵀ A u, et a(u, u) = 2 |u|²
w = Matrix(symbols("w1 w2", real=True))
assert simplify((w.T * A * w)[0] - 2 * w.dot(w)) == 0
ell = Matrix([5, -1])
u = A.solve(ell)
assert A * u == ell and u.norm() <= ell.norm() / 2

# Parseval : une base orthonormée de C³, puis la base sqrt(2) sin(n pi x) de L²(]0, 1[) pour f = 1.
P = Matrix([[1, 1, 0], [1, -1, 0], [0, 0, 1]]) * Matrix.diag(1 / sqrt(2), 1 / sqrt(2), 1)
assert P.T * P == eye(3)
u = vecteur(3)
assert simplify(sum(abs(scalaire(u, P[:, k])) ** 2 for k in range(3)) - scalaire(u, u)) == 0
n = symbols("n", integer=True, positive=True)
coefficient = simplify(integrate(sqrt(2) * sin(n * pi * x), (x, 0, 1)))
assert coefficient.subs(n, 2) == 0 and simplify(coefficient.subs(n, 1) - 2 * sqrt(2) / pi) == 0
assert abs(mpmath.nsum(lambda k: 8 / (mpmath.pi * (2 * k + 1)) ** 2, [0, mpmath.inf]) - 1) < 1e-9

# Le décalage est injectif et isométrique, sans être surjectif : sa première coordonnée est nulle.
S = Matrix(5, 4, lambda i, j: 1 if i == j + 1 else 0)
assert S.T * S == eye(4) and S.rank() == 4 < 5 and S[0, :] == zeros(1, 4)

# Volterra : pas de valeur propre non nulle, car lambda f' = f et f(0) = 0 donnent f = 0.
f, lam = Function("f"), symbols("lambda", nonzero=True)
assert dsolve(lam * f(x).diff(x) - f(x), f(x), ics={f(0): 0}).rhs == 0
# Son spectre est {0} : le noyau de T^n est (x - t)^(n-1) / (n-1)!, et ||T^n||^(1/n) tend vers 0.
s = symbols("s", real=True)
noyau = Rational(1)
for k in range(1, 6):
    noyau = integrate(noyau.subs(x, s), (s, t, x))
    assert simplify(noyau - (x - t) ** k / factorial(k)) == 0
assert (1 / mpmath.factorial(60)) ** (mpmath.mpf(1) / 60) < 0.05

# Théorème spectral et alternative de Fredholm en dimension finie.
T = Matrix([[2, 1 - I], [1 + I, 3]])
assert T.H == T and set(T.eigenvals()) == {1, 4}
K = Matrix([[1, 1], [0, 3]])  # 1 est valeur propre : Id - K n'est ni injectif, ni surjectif.
assert (eye(2) - K).rank() == 1 and len((eye(2) - K).nullspace()) == 1
