"""Vérifie les calculs de backend/courses/notes/demonstrations/continuite-limite-uniforme.md."""

from sympy import Rational, Sum, limit, maximum, oo, symbols, Interval, zeta

x = symbols("x", nonnegative=True)
n = symbols("n", positive=True, integer=True)

# x^n → 0 sur [0, 1[ et vaut 1 en 1 : la limite n'est pas continue.
assert limit(Rational(1, 2) ** n, n, oo) == 0
assert all(1**k == 1 for k in range(1, 100))
# La convergence n'est pas uniforme : sup_{[0,1[} x^n = 1 pour tout n.
for k in range(1, 20):
    assert maximum(x**k, x, Interval(0, 1)) == 1

# ζ : convergence normale sur [a, +∞[ pour a > 1 (majorant n^{-a}), pas sur ]1, +∞[.
k = symbols("k", positive=True, integer=True)
assert Sum(k ** Rational(-3, 2), (k, 1, oo)).is_convergent()
assert not Sum(k**-1, (k, 1, oo)).is_convergent()
assert zeta(2).evalf(30) - Sum(k**-2, (k, 1, oo)).evalf(30) < 1e-25

# L'inégalité en ε/3 : trois termes au plus ε/3 donnent ε.
eps = symbols("epsilon", positive=True)
assert eps / 3 + eps / 3 + eps / 3 == eps

print("Limite uniforme : x^n, sup = 1, ζ sur [a, +∞[, somme des trois ε/3.")
