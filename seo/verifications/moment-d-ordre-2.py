"""Vérifie les calculs de backend/courses/notes/articles/moment-d-ordre-2.md."""

from fractions import Fraction as F

from sympy import (
    Rational, binomial, diff, exp, factorial, integrate, limit, oo, pi, simplify, sqrt, summation, symbols,
)

x, t, k, n, A = symbols("x t k n A", real=True)
p, lam, s = symbols("p lambda sigma", positive=True)
m, a, b = symbols("m a b", real=True)
q = 1 - p

# Méthode 1 : |x| ≤ (1 + x²)/2, car (1 + x²)/2 - |x| = (|x| - 1)²/2.
for u in [F(j, 7) for j in range(-50, 51)]:
    assert abs(u) <= (1 + u * u) / 2
    assert (1 + u * u) / 2 - abs(u) == (abs(u) - 1) ** 2 / 2

# Méthode 2 : (X - m)² = X² - 2mX + m², d'où E(X²) - 2m² + m² = E(X²) - m².
X = symbols("X", real=True)
assert simplify((X - m) ** 2 - (X**2 - 2 * m * X + m**2)) == 0

# Méthode 3 : X² = X(X - 1) + X.
assert simplify(X**2 - (X * (X - 1) + X)) == 0

# Méthode 4 : |XY| ≤ (X² + Y²)/2 et (X + Y)² ≤ 2X² + 2Y², sur une grille de rationnels.
grid = [F(j, 3) for j in range(-12, 13)]
for u in grid:
    for v in grid:
        assert abs(u * v) <= (u * u + v * v) / 2
        assert (u + v) ** 2 <= 2 * u * u + 2 * v * v
# Cauchy-Schwarz sur des lois discrètes finies (exemples), avec Y = 1 : E(X)² ≤ E(X²).
import itertools  # noqa: E402

values = [F(-2), F(0), F(1), F(3)]
weights = [F(1, 8), F(3, 8), F(1, 4), F(1, 4)]
for xs in itertools.permutations(values):
    for ys in itertools.permutations(values):
        exy = sum(w * u * v for w, u, v in zip(weights, xs, ys))
        ex2 = sum(w * u * u for w, u in zip(weights, xs))
        ey2 = sum(w * v * v for w, v in zip(weights, ys))
        assert exy**2 <= ex2 * ey2
    ex = sum(w * u for w, u in zip(weights, xs))
    assert ex**2 <= sum(w * u * u for w, u in zip(weights, xs))

# Bernoulli : E(X²) = p.
assert simplify(0**2 * (1 - p) + 1**2 * p - p) == 0

# Binomiale : E(X²) = npq + n²p² = np(1 - p + np) ; n = 10, p = 1/2 : 27,5.
for N in range(0, 9):
    ex2 = sum(binomial(N, j) * p**j * q ** (N - j) * j**2 for j in range(N + 1))
    assert simplify(ex2 - (N * p * q + N**2 * p**2)) == 0
    assert simplify(ex2 - N * p * (1 - p + N * p)) == 0
ex2 = sum(binomial(10, j) * Rational(1, 2) ** 10 * j**2 for j in range(11))
assert ex2 == Rational(55, 2) == Rational(5, 2) + 25

# Poisson : E(X(X - 1)) = λ², E(X²) = λ² + λ, V = λ (séries à termes positifs convergentes).
fact2 = summation(k * (k - 1) * exp(-lam) * lam**k / factorial(k), (k, 2, oo))
assert simplify(fact2 - lam**2) == 0
first = summation(k * exp(-lam) * lam**k / factorial(k), (k, 1, oo))
assert simplify(first - lam) == 0
for L in [Rational(1, 3), 1, Rational(5, 2), 7]:
    partial = sum(Rational(j * j) * L**j / factorial(j) for j in range(0, 120))
    assert abs(float(partial * exp(-L)) - float(L**2 + L)) < 1e-12

# Géométrique : Σ_{k≥2} k(k-1) x^{k-2} = 2/(1-x)³ (dérivée seconde de 1/(1-x)).
assert simplify(diff(1 / (1 - x), x, 2) - 2 / (1 - x) ** 3) == 0
for P in [Rational(1, 6), Rational(1, 2), Rational(3, 4)]:
    Q = 1 - P
    assert P * Q * 2 / (1 - Q) ** 3 == 2 * Q / P**2
    assert 2 * Q / P**2 + 1 / P == (2 - P) / P**2
    assert (2 - P) / P**2 - 1 / P**2 == (1 - P) / P**2
    partial = sum(Rational(j * j) * Q ** (j - 1) * P for j in range(1, 400))
    assert abs(float(partial) - float((2 - P) / P**2)) < 1e-9
# Le dé, p = 1/6 : E(X²) = 66, E(X) = 6, V = 30.
P = Rational(1, 6)
assert (2 - P) / P**2 == 66 and 1 / P == 6 and (1 - P) / P**2 == 30

# Uniforme sur [a, b] : (a² + ab + b²)/3 ; sur [0, 1] : 1/3, V = 1/12.
assert simplify(integrate(x**2, (x, a, b)) / (b - a) - (a**2 + a * b + b**2) / 3) == 0
assert simplify((b**3 - a**3) / (3 * (b - a)) - (a**2 + a * b + b**2) / 3) == 0
assert integrate(x**2, (x, 0, 1)) == Rational(1, 3)
assert Rational(1, 3) - Rational(1, 4) == Rational(1, 12)

# Exponentielle : E(X²) = 2/λ², intégration par parties, V = 1/λ².
assert simplify(integrate(x**2 * lam * exp(-lam * x), (x, 0, oo)) - 2 / lam**2) == 0
assert limit(A**2 * exp(-lam * A), A, oo) == 0
assert simplify(integrate(x * exp(-lam * x), (x, 0, oo)) - 1 / lam**2) == 0
assert simplify(2 / lam * (1 / lam) - 2 / lam**2) == 0

# Normale : φ' = -xφ, E(Z²) = 1, x φ(x) → 0, puis E(X²) = m² + σ².
phi = exp(-(x**2) / 2) / sqrt(2 * pi)
assert simplify(diff(phi, x) + x * phi) == 0
assert simplify(integrate(x**2 * phi, (x, -oo, oo)) - 1) == 0
assert integrate(phi, (x, -oo, oo)) == 1
assert limit(x * phi, x, oo) == 0 and limit(x * phi, x, -oo) == 0
assert integrate(x * phi, (x, -oo, oo)) == 0
dens = exp(-((x - m) ** 2) / (2 * s**2)) / (s * sqrt(2 * pi))
assert simplify(integrate(x**2 * dens, (x, -oo, oo)) - (m**2 + s**2)) == 0

# Pièges : le dé équilibré, E(X²) = 91/6, E(X)² = 49/4.
assert sum(F(j * j, 6) for j in range(1, 7)) == F(91, 6)
assert sum(F(j, 6) for j in range(1, 7)) ** 2 == F(49, 4)
assert F(91, 6) > F(49, 4)

# Contre-exemple : P(X = n) = 4/(n(n+1)(n+2)), loi ; E(X) = 2 ; E(X²) = +∞.
assert simplify(2 / (n * (n + 1) * (n + 2)) - (1 / (n * (n + 1)) - 1 / ((n + 1) * (n + 2)))) == 0
for N in [10, 100, 1000]:
    total = sum(F(4, j * (j + 1) * (j + 2)) for j in range(1, N + 1))
    assert total == 1 - F(2, (N + 1) * (N + 2))  # → 1, par télescopage
    mean = sum(F(4, (j + 1) * (j + 2)) for j in range(1, N + 1))
    assert mean == 2 - F(4, N + 2)  # → 2
# n² P(X = n) = 4n/((n+1)(n+2)) ≥ 2/(3n) pour n ≥ 1 : minoration par une série harmonique divergente.
for j in range(1, 2000):
    assert F(4 * j, (j + 1) * (j + 2)) >= F(2, 3 * j)
assert limit(n * 4 * n / ((n + 1) * (n + 2)), n, oo) == 4

# Cauchy : |x| / (π(1 + x²)) ~ 1/(π|x|) en +∞ ; la densité est bien une densité.
assert limit((x / (pi * (1 + x**2))) / (1 / (pi * x)), x, oo) == 1
assert integrate(1 / (pi * (1 + x**2)), (x, -oo, oo)) == 1

print("moment-d-ordre-2 : tout est vérifié.")
