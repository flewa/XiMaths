"""Vérifie les calculs de backend/courses/notes/articles/sommes-de-riemann.md."""

from fractions import Fraction as F

from mpmath import mp, mpf
from sympy import Rational, Symbol, atan, diff, exp, integrate, limit, log, oo, pi, simplify, sqrt, summation, symbols

mp.dps = 30
x, t = symbols("x t", real=True)
n, k = symbols("n k", integer=True, positive=True)
a, b, K, h = symbols("a b K h", positive=True)


def left(f, lo, hi, m):
    step = F(hi - lo, m)
    return step * sum(f(lo + j * step) for j in range(m))


def right(f, lo, hi, m):
    step = F(hi - lo, m)
    return step * sum(f(lo + j * step) for j in range(1, m + 1))


# Cas lipschitzien : ∫ K(t - x_k) = K h²/2, et n fois cela = K(b-a)²/(2n).
assert simplify(integrate(K * t, (t, 0, h)) - K * h**2 / 2) == 0
assert simplify(n * K * ((b - a) / n) ** 2 / 2 - K * (b - a) ** 2 / (2 * n)) == 0
# Majoration atteinte pour f(x) = Kx (toute valeur de n), et T_n - S_n = h(f(b) - f(a)).
S = (b - a) / n * summation(K * (a + k * (b - a) / n), (k, 0, n - 1))
assert simplify(K * (b**2 - a**2) / 2 - S - K * (b - a) ** 2 / (2 * n)) == 0
# x² sur [-1, 2] : K = 4, intégrale 3 ; majoration exacte et limite de n(∫ - S_n) = 3/2 · (4 - 1).
sq = lambda s: s * s
for m in range(1, 60):
    assert abs(3 - left(sq, -1, 2, m)) <= F(4 * 9, 2 * m)
    assert right(sq, -1, 2, m) - left(sq, -1, 2, m) == F(3, m) * 3
s2 = 3 / n * summation((-1 + 3 * k / n) ** 2, (k, 0, n - 1))
assert limit(n * (3 - s2), n, oo) == Rational(9, 2) == Rational(3, 2) * (4 - 1)

# Continue par morceaux, avec un saut en c = 1/3 et une valeur isolée : l'erreur est au plus 4(p+1)Mh.
step = lambda s: F(0) if s < F(1, 3) else (F(5) if s == F(1, 3) else F(1))
for m in (7, 30, 99, 300):  # p = 2, M = 5, epsilon = 0 (constante sur chaque morceau)
    assert abs(F(2, 3) - left(step, 0, 1, m)) <= 4 * 3 * 5 * F(1, m)

# Vitesse : l'intégration par parties, sur exp.
c, d = symbols("c d", real=True)
assert simplify(integrate(exp(t) - exp(c), (t, c, d)) - integrate((d - t) * exp(t), (t, c, d))) == 0
assert simplify(integrate(d - t, (t, c, d)) - (d - c) ** 2 / 2) == 0

# Intégrales des exercices.
assert integrate(1 / (1 + x), (x, 0, 1)) == log(2)
assert integrate(1 / (1 + x**2), (x, 0, 1)) == pi / 4
assert integrate(1 / (1 + x), (x, 0, 2)) == log(3)
prim = x * log(1 + x**2) - 2 * x + 2 * atan(x)
assert simplify(diff(prim, x) - log(1 + x**2)) == 0
val = simplify(prim.subs(x, 1) - prim.subs(x, 0))
assert simplify(val - (log(2) - 2 + pi / 2)) == 0
assert simplify(exp(val) - 2 * exp(pi / 2 - 2)) == 0
assert simplify(integrate(1 / sqrt(1 + x), (x, 0, 1)) - 2 * (sqrt(2) - 1)) == 0

# Les suites elles-mêmes, avec les bornes explicites K(b-a)²/(2n) (+ epsilon d'arrondi).
N, tiny = 2000, mpf(10) ** -20
u = sum(mpf(1) / (N + j) for j in range(1, N + 1))
v = sum(mpf(N) / (N * N + j * j) for j in range(1, N + 1))
w = sum(mpf(1) / j for j in range(N + 1, 3 * N + 1))
lp = sum(mp.log(1 + mpf(j * j) / (N * N)) for j in range(1, N + 1)) / N
assert abs(u - mp.log(2)) <= mpf(1) / (2 * N) + tiny  # |f'| ≤ 1
assert abs(v - mp.pi / 4) <= mpf(1) / (2 * N) + tiny  # |2x/(1+x²)²| ≤ 1
assert abs(w - mp.log(3)) <= mpf(4) / (2 * 2 * N) + tiny  # sur [0, 2], 2N intervalles
assert abs(lp - (mp.log(2) - 2 + mp.pi / 2)) <= mpf(1) / (2 * N) + tiny  # |2x/(1+x²)| ≤ 1
assert abs(N * (mp.log(2) - u) - mpf(1) / 4) < mpf(1) / N  # limite 1/4

# sin(k/n²) : |s_n - (n+1)/(2n)| ≤ 1/(6n²), et |sin x - x| ≤ x³/6.
assert limit(summation(k, (k, 1, n)) / n**2, n, oo) == Rational(1, 2)
for m in (1, 2, 5, 50, 400):
    s = sum(mp.sin(mpf(j) / m**2) for j in range(1, m + 1))
    assert abs(s - mpf(m + 1) / (2 * m)) <= mpf(1) / (6 * m * m)

# Pièges : factorisation de 1/√(n+k), encadrement de Σ n/(n²+k), encadrement de (1/n) Σ ln(k/n).
assert simplify(1 / sqrt(n + k) - sqrt(n) / n / sqrt(1 + k / n)) == 0
for m in range(1, 60):
    r = sum(F(m, m * m + j) for j in range(1, m + 1))
    assert F(m * m, m * m + m) <= r <= F(m * m, m * m + 1)
y = Symbol("y", positive=True)
assert simplify(integrate(log(t), (t, 1 / y, 1)) - (-1 + 1 / y + log(y) / y)) == 0
for m in (1, 2, 3, 10, 100, 2000):
    q = sum(mp.log(mpf(j) / m) for j in range(1, m + 1)) / m
    assert -1 + mpf(1) / m - tiny <= q <= -1 + mpf(1) / m + mp.log(m) / m + tiny
    assert abs(mp.exp(q) - mp.factorial(m) ** (mpf(1) / m) / m) < tiny

# Points quelconques : ∫ |t - ξ| = ((ξ-c)² + (d-ξ)²)/2 ≤ (d-c)²/2, l'écart étant (ξ-c)(d-ξ) ≥ 0.
xi = Symbol("xi", real=True)
cost = integrate(xi - t, (t, c, xi)) + integrate(t - xi, (t, xi, d))
assert simplify(cost - ((xi - c) ** 2 + (d - xi) ** 2) / 2) == 0
assert simplify((d - c) ** 2 / 2 - cost - (xi - c) * (d - xi)) == 0
# Points k/n + 1/(n√2) : irrationnels, dans [k/n, (k+1)/n].
assert 0 < 1 / sqrt(2) < 1 and sqrt(2).is_irrational
