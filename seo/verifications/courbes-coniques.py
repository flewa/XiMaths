"""Vérifie les calculs de backend/courses/notes/spe/courbes-coniques.md."""

from sympy import (
    Function, Matrix, Rational, cos, cosh, diff, expand, integrate, limit, pi, series, simplify, sin, sinh, solve, sqrt,
    symbols, trigsimp,
)

t = symbols("t", real=True)
x, y = symbols("x y", real=True)
R, a, b, p = symbols("R a b p", positive=True)


def norme(v):
    return sqrt(v[0] ** 2 + v[1] ** 2)


def courbure(M):
    d1, d2 = M.diff(t), M.diff(t, 2)
    return (d1[0] * d2[1] - d1[1] * d2[0]) / norme(d1) ** 3


# Les quatre points, sur le modèle (t^p, t^q) : de part et d'autre de t = 0, la courbe change-t-elle
# de côté de la tangente (l'axe des x), et repart-elle dans l'autre sens le long de cette tangente ?
def nature(P, Q):
    (x0, y0), (x1, y1) = [((h**P), (h**Q)) for h in (-Rational(1, 10), Rational(1, 10))]
    traverse, avance = y0 * y1 < 0, x0 * x1 < 0
    return {(False, True): "ordinaire", (True, True): "inflexion",
            (True, False): "première espèce", (False, False): "seconde espèce"}[traverse, avance]


assert [nature(1, 2), nature(3, 4), nature(1, 3), nature(3, 5), nature(2, 3), nature(4, 6)] == [
    "ordinaire", "ordinaire", "inflexion", "inflexion", "première espèce", "seconde espèce"]

# Courbure d'un graphe et d'un cercle.
f = Function("f")
g = courbure(Matrix([t, f(t)]))
assert simplify(g - diff(f(t), t, 2) / (1 + diff(f(t), t) ** 2) ** Rational(3, 2)) == 0
assert simplify(courbure(Matrix([R * cos(t), R * sin(t)])) - 1 / R) == 0
# Elle change de signe avec le sens de parcours.
assert simplify(courbure(Matrix([R * cos(-t), R * sin(-t)])) + 1 / R) == 0

# Frenet et développée, sur la parabole : dT/ds = γN, dN/ds = -γT, et la développée est tangente aux normales.
M = Matrix([t, t**2])
v = norme(M.diff(t))
T = M.diff(t) / v
N = Matrix([-T[1], T[0]])
gamma = courbure(M)
assert simplify(T.diff(t) / v - gamma * N) == Matrix([0, 0])
assert simplify(N.diff(t) / v + gamma * T) == Matrix([0, 0])
centre = M + N / gamma
d = simplify(centre.diff(t))
assert simplify(d[0] * N[1] - d[1] * N[0]) == 0

# Ellipse : MF = e d(M, D), somme des distances, aire, tangente.
c = sqrt(a**2 - b**2)
E = Matrix([a * cos(t), b * sin(t)])
MF2 = (E[0] - c) ** 2 + E[1] ** 2
assert trigsimp(expand(MF2 - (a - c * cos(t)) ** 2)) == 0
assert simplify((c / a) * (a**2 / c - a * cos(t)) - (a - c * cos(t))) == 0
MF2g = (E[0] + c) ** 2 + E[1] ** 2
assert trigsimp(expand(MF2g - (a + c * cos(t)) ** 2)) == 0
assert simplify((a - c * cos(t)) + (a + c * cos(t)) - 2 * a) == 0
assert simplify(integrate(a * cos(t) * diff(b * sin(t), t), (t, 0, 2 * pi)) - pi * a * b) == 0
assert simplify(E.diff(t)[0] * E[0] / a**2 + E.diff(t)[1] * E[1] / b**2) == 0

# Hyperbole : foyers, différence des distances, asymptotes.
c = sqrt(a**2 + b**2)
H = Matrix([a * cosh(t), b * sinh(t)])
assert simplify(expand(((H[0] - c) ** 2 + H[1] ** 2 - (c * cosh(t) - a) ** 2).rewrite("exp"))) == 0
assert simplify(expand(((H[0] + c) ** 2 + H[1] ** 2 - (c * cosh(t) + a) ** 2).rewrite("exp"))) == 0
assert simplify((c / a) * (a * cosh(t) - a**2 / c) - (c * cosh(t) - a)) == 0
assert limit(b * sqrt(x**2 / a**2 - 1) - b * x / a, x, float("inf")) == 0

# Parabole : distance au foyer, tangente.
P = Matrix([t**2 / (2 * p), t])
assert simplify((P[0] - p / 2) ** 2 + P[1] ** 2 - (P[0] + p / 2) ** 2) == 0
assert simplify((y * t - p * (x + t**2 / (2 * p))).subs({x: P[0] + P.diff(t)[0], y: P[1] + P.diff(t)[1]})) == 0

# Cycloïde : vitesse, longueur d'une arche, rebroussement en 0.
C = Matrix([R * (t - sin(t)), R * (1 - cos(t))])
assert trigsimp(expand(C.diff(t)[0] ** 2 + C.diff(t)[1] ** 2) - 4 * R**2 * sin(t / 2) ** 2).simplify() == 0
assert integrate(2 * R * sin(t / 2), (t, 0, 2 * pi)) == 8 * R
assert C.diff(t).subs(t, 0) == Matrix([0, 0])
assert C.diff(t, 2).subs(t, 0) == Matrix([0, R]) and C.diff(t, 3).subs(t, 0) == Matrix([R, 0])

# L'ellipse tournée x² + xy + y² = 1.
S = Matrix([[1, Rational(1, 2)], [Rational(1, 2), 1]])
assert S.eigenvals() == {Rational(3, 2): 1, Rational(1, 2): 1}
grand, petit = 1 / sqrt(Rational(1, 2)), 1 / sqrt(Rational(3, 2))
assert simplify(grand - sqrt(2)) == 0 and simplify(petit - sqrt(Rational(2, 3))) == 0
assert simplify(pi * grand * petit - 2 * pi / sqrt(3)) == 0

# Un déterminant positif sans point réel.
assert solve(x**2 + y**2 + 1, x) == []
# Le développement de la cycloïde confirme les deux branches : x impair, y pair.
assert series(C[0] / R, t, 0, 5).removeO() == t**3 / 6 and series(C[1] / R, t, 0, 4).removeO() == t**2 / 2
