"""Vérifie les calculs de backend/courses/notes/licence/martingales-mouvement-brownien.md."""

from fractions import Fraction as F
from math import comb, pi, sqrt

from sympy import Symbol, diff, erf, exp, integrate, oo, simplify, symbols
from sympy import pi as PI
from sympy import sqrt as racine

# Retour en 0 au temps 2n : par récurrence sur la loi de la marche, et l'équivalent de Stirling.
for p in (F(1, 2), F(2, 3)):
    loi = {0: F(1)}
    for n in range(1, 13):
        suivante = {}
        for k, q in loi.items():
            suivante[k + 1] = suivante.get(k + 1, 0) + q * p
            suivante[k - 1] = suivante.get(k - 1, 0) + q * (1 - p)
        loi = suivante
        if n % 2 == 0:
            assert loi[0] == comb(n, n // 2) * p ** (n // 2) * (1 - p) ** (n // 2)
n = 5000
assert abs(float(F(comb(2 * n, n), 4**n)) * sqrt(pi * n) - 1) < 1e-4

# Ruine du joueur : les formules vérifient les équations de la marche et les valeurs au bord.
N = 9
for p in (F(1, 2), F(2, 5), F(3, 4)):
    r = (1 - p) / p
    h = [F(k, N) if p == F(1, 2) else (1 - r**k) / (1 - r**N) for k in range(N + 1)]
    assert h[0] == 0 and h[N] == 1
    assert all(h[k] == p * h[k + 1] + (1 - p) * h[k - 1] for k in range(1, N))
D = [F(k * (N - k)) for k in range(N + 1)]
assert D[0] == D[N] == 0 and all(D[k] == 1 + (D[k + 1] + D[k - 1]) / 2 for k in range(1, N))

# Les martingales de la marche : r^S, et S, S² - n si p = 1/2.
p, s, m = symbols("p s m", positive=True)
r = (1 - p) / p
assert simplify(p * r + (1 - p) / r - 1) == 0
assert simplify(((s + 1) ** 2 + (s - 1) ** 2) / 2 - (m + 1) - (s**2 - m)) == 0

# Partie équitable entre -a et b : probabilité et durée.
a, b = symbols("a b", positive=True)
q = a / (a + b)
assert simplify(b * q - a * (1 - q)) == 0
assert simplify(b**2 * q + a**2 * (1 - q) - a * b) == 0

# Pari doublé : l'espérance reste, et la fortune s'annule presque sûrement.
assert F(1, 2) * 2 + F(1, 2) * 0 == 1 and F(1, 2) ** 60 < F(1, 10**18)

# Brownien : covariance, changement d'échelle, martingales (moments d'un accroissement de variance h).
x, B, lam = symbols("x B lambda", real=True)
h, t, c = symbols("h t c", positive=True)
densite = exp(-(x**2) / (2 * h)) / racine(2 * PI * h)


def esperance(f):
    return simplify(integrate(f * densite, (x, -oo, oo)))


assert esperance(1) == 1 and esperance(x) == 0 and esperance(x**2) == h
assert simplify(esperance((B + x) ** 2) - (t + h) - (B**2 - t)) == 0
saut = esperance(exp(lam * x))
assert simplify(saut * exp(-(lam**2) * h / 2)) == 1
assert simplify((c * h) / c - h) == 0  # Var(c^{-1/2} B_{ch}) = h

# Réflexion : la loi du maximum a pour densité le double de la gaussienne, de masse 1.
assert simplify(2 * integrate(densite, (x, 0, oo))) == 1
A = Symbol("A", positive=True)
assert simplify(2 * integrate(densite, (x, A, oo)) - (1 - erf(A / racine(2 * h)))) == 0

# Itô pour f(x) = x² : x² = 2 ∫ B dB + t, et l'isométrie donne la même variance.
f = B**2
assert diff(f, B) == 2 * B and diff(f, B, 2) == 2
u = Symbol("u", positive=True)
variance = esperance(((x**2 - h) / 2) ** 2)
assert simplify(variance - integrate(u, (u, 0, h))) == 0
