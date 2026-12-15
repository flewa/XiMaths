"""Vérifie les calculs de backend/courses/notes/demonstrations/theoreme-d-abel-radial.md."""

from sympy import Rational, Sum, atan, limit, log, oo, pi, series, simplify, symbols

x = symbols("x")
n, k = symbols("n k", integer=True, nonnegative=True)

# Transformation d'Abel : Σ_{n≤N} a_n x^n = S - (1 - x) Σ_{n<N} r_n x^n - r_N x^N, avec a_n = r_{n-1} - r_n.
a = [Rational((-1) ** i, i + 1) for i in range(12)]  # une suite quelconque, tronquée
S = sum(a)
r = [S - sum(a[: i + 1]) for i in range(12)]  # r_n = Σ_{k>n} a_k (pour la suite tronquée)
r_ = lambda i: S if i == -1 else r[i]
for i in range(12):
    assert a[i] == r_(i - 1) - r_(i)
for Nn in range(0, 12):
    lhs = sum(a[i] * x**i for i in range(Nn + 1))
    rhs = S - (1 - x) * sum(r[i] * x**i for i in range(Nn)) - r[Nn] * x**Nn
    assert simplify(lhs - rhs) == 0

# (1 - x) Σ_{n≥N} x^n = x^N.
for t in (Rational(0), Rational(1, 3), Rational(9, 10)):
    for Nn in range(0, 6):
        assert (1 - t) * Sum(t**n, (n, Nn, oo)).doit() == t**Nn

# Applications : ln 2 et π/4.
assert Sum((-1) ** (k + 1) / k, (k, 1, oo)).doit() == log(2)
assert Sum((-1) ** k / (2 * k + 1), (k, 0, oo)).doit() == pi / 4
assert series(log(1 + x), x, 0, 6).removeO() == sum(Rational((-1) ** (i + 1), i) * x**i for i in range(1, 6))
assert series(atan(x), x, 0, 8).removeO() == sum(Rational((-1) ** i, 2 * i + 1) * x ** (2 * i + 1) for i in range(4))
assert limit(log(1 + x), x, 1, "-") == log(2) and limit(atan(x), x, 1, "-") == pi / 4

# La réciproque est fausse : Σ (-1)^n x^n = 1/(1 + x) → 1/2, mais Σ (-1)^n diverge.
assert limit(1 / (1 + x), x, 1, "-") == Rational(1, 2)
assert not Sum((-1) ** n, (n, 0, oo)).is_convergent()

print("Abel radial : transformation d'Abel, ln 2, π/4, contre-exemple 1/(1 + x).")
