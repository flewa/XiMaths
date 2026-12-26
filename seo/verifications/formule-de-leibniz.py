"""Vérifie les calculs de backend/courses/notes/articles/formule-de-leibniz.md."""

from sympy import (
    Abs, Function, Poly, Symbol, atan, binomial, cos, diff, exp, expand, factorial, ff, limit, log, pi, simplify, sin, symbols,
)

x, a = symbols("x a", real=True)
t = Symbol("t", positive=True)
f, g = Function("f")(x), Function("g")(x)

# La formule, n ≤ 7, et la formule de Pascal avec ses conventions.
for n in range(8):
    assert expand(diff(f * g, x, n) - sum(binomial(n, k) * diff(f, x, k) * diff(g, x, n - k) for k in range(n + 1))) == 0
    assert binomial(n, -1) == binomial(n, n + 1) == 0
    assert all(binomial(n, j - 1) + binomial(n, j) == binomial(n + 1, j) for j in range(n + 2))

# Dérivées usuelles.
for n in range(7):
    assert simplify(diff(exp(a * x), x, n) - a**n * exp(a * x)) == 0
    assert simplify(diff(sin(x), x, n) - sin(x + n * pi / 2)) == 0
    assert simplify(diff(cos(x), x, n) - cos(x + n * pi / 2)) == 0
    assert simplify(diff(1 / (x - a), x, n) - (-1) ** n * factorial(n) / (x - a) ** (n + 1)) == 0
    if n >= 1:
        assert simplify(diff(log(t), t, n) - (-1) ** (n - 1) * factorial(n - 1) / t**n) == 0
    for p in range(6):
        expected = factorial(p) / factorial(p - n) * x ** (p - n) if n <= p else 0
        assert expand(diff(x**p, x, n) - expected) == 0

# Exemple 1 : (x² + 1) sin x, y compris n = 0 et n = 1.
for n in range(8):
    angle = x + n * pi / 2
    long = (x**2 + 1) * sin(angle) + 2 * n * x * sin(angle - pi / 2) + n * (n - 1) * sin(angle - pi)
    short = (x**2 + 1 - n * (n - 1)) * sin(angle) - 2 * n * x * cos(angle)
    exact = diff((x**2 + 1) * sin(x), x, n)
    assert simplify(exact - long) == 0 and simplify(exact - short) == 0

# Exemple 2 : x^(n−1) ln x.
for n in range(1, 8):
    assert simplify(diff(t ** (n - 1) * log(t), t, n) - factorial(n - 1) / t) == 0
    for k in range(n):
        term = diff(t ** (n - 1), t, k) * diff(log(t), t, n - k)
        assert simplify(term - (-1) ** (n - k - 1) * factorial(n - 1) / t) == 0
    assert sum((-1) ** (n - k - 1) * binomial(n, k) for k in range(n)) == 1

# Exemple 3 : l'équation dérivée, puis les valeurs en 0.
F = atan(x)
assert simplify((1 + x**2) * diff(F, x)) == 1
for n in range(1, 7):
    left = (1 + x**2) * diff(F, x, n + 1) + 2 * n * x * diff(F, x, n) + n * (n - 1) * diff(F, x, n - 1)
    assert simplify(left) == 0
for p in range(5):
    assert diff(F, x, 2 * p).subs(x, 0) == 0
    assert diff(F, x, 2 * p + 1).subs(x, 0) == (-1) ** p * factorial(2 * p)

# Polynômes : multiplicité et dérivées en a.
Q = x**2 + 3 * x + 5
for m in range(1, 5):
    P = (x - a) ** m * Q
    assert all(expand(diff(P, x, k).subs(x, a)) == 0 for k in range(m))
    assert expand(diff(P, x, m).subs(x, a) - factorial(m) * Q.subs(x, a)) == 0
    for j in range(m + 1):
        assert expand(diff((x - a) ** m, x, j) - ff(m, j) * (x - a) ** (m - j)) == 0
assert Poly(expand(Abs(x) * Abs(x)), x) == Poly(x**2, x)
assert limit(Abs(x) / x, x, 0, "+") == 1 and limit(Abs(x) / x, x, 0, "-") == -1

print("Leibniz : n ≤ 7, dérivées usuelles, trois exemples, multiplicité, contre-exemple |x|.")
