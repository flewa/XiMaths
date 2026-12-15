"""Vérifie les calculs de backend/courses/notes/demonstrations/theoreme-de-weierstrass.md."""

from sympy import Abs, Rational, binomial, expand, symbols

x = symbols("x")

for n in range(1, 12):
    p = [binomial(n, k) * x**k * (1 - x) ** (n - k) for k in range(n + 1)]
    assert expand(sum(p)) == 1
    assert expand(sum(k * p[k] for k in range(n + 1))) == expand(n * x)
    assert expand(sum(k * (k - 1) * p[k] for k in range(n + 1))) == expand(n * (n - 1) * x**2)
    assert expand(sum((k - n * x) ** 2 * p[k] for k in range(n + 1))) == expand(n * x * (1 - x))
    for k in range(1, n + 1):
        assert k * binomial(n, k) == n * binomial(n - 1, k - 1)
    for k in range(2, n + 1):
        assert k * (k - 1) * binomial(n, k) == n * (n - 1) * binomial(n - 2, k - 2)

# Le calcul de la variance, ligne par ligne.
n = symbols("n")
assert expand(n * (n - 1) * x**2 + n * x - 2 * n * x * n * x + n**2 * x**2 - n * x * (1 - x)) == 0
# x(1 - x) ≤ 1/4, d'où 2M x(1 - x)/(nδ²) ≤ M/(2nδ²).
assert expand(Rational(1, 4) - x * (1 - x) - (x - Rational(1, 2)) ** 2) == 0

# Bernstein converge uniformément vers |x - 1/2| (continue, non dérivable en 1/2).
f = lambda t: Abs(t - Rational(1, 2))
grid = [Rational(i, 50) for i in range(51)]
errs = []
for n in (10, 40, 160):
    B = sum(f(Rational(k, n)) * binomial(n, k) * x**k * (1 - x) ** (n - k) for k in range(n + 1))
    errs.append(max(Abs(B.subs(x, g) - f(g)).evalf(30) for g in grid))
assert errs[0] > errs[1] > errs[2] and errs[2] < 0.04

print("Weierstrass : trois identités de Bernstein pour n ≤ 11, variance, approximation de |x - 1/2|.")
