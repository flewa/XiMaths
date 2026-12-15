"""Vérifie les calculs de backend/courses/notes/demonstrations/probleme-de-bale.md."""

from sympy import (Rational, Sum, binomial, cos, cot, expand_trig, limit, oo, pi, sin, simplify,
                   symbols, zeta)

theta, X = symbols("theta X")
m_, k = symbols("m k", positive=True, integer=True)

for m in range(1, 7):
    P = sum((-1) ** j * binomial(2 * m + 1, 2 * j + 1) * X ** (m - j) for j in range(m + 1))
    # sin((2m+1)θ) = sin^{2m+1}θ · P(cot²θ).
    lhs = expand_trig(sin((2 * m + 1) * theta))
    rhs = sin(theta) ** (2 * m + 1) * P.subs(X, cos(theta) ** 2 / sin(theta) ** 2)
    assert simplify(lhs - rhs) == 0
    # Racines cot²(kπ/(2m+1)) et leur somme m(2m - 1)/3.
    roots = [cot(i * pi / (2 * m + 1)) ** 2 for i in range(1, m + 1)]
    assert all(abs(P.subs(X, r).evalf(40)) < 1e-30 for r in roots)
    s = sum(roots).evalf(40)
    assert abs(s - Rational(m * (2 * m - 1), 3)) < 1e-30
    assert Rational(binomial(2 * m + 1, 3), binomial(2 * m + 1, 1)) == Rational(m * (2 * m - 1), 3)
    # Encadrement des sommes partielles.
    S = sum(Rational(1, i * i) for i in range(1, m + 1))
    assert pi**2 / 6 * Rational(2 * m * (2 * m - 1), (2 * m + 1) ** 2) < S < pi**2 / 6 * Rational(4 * m * (m + 1), (2 * m + 1) ** 2)
    assert m + Rational(m * (2 * m - 1), 3) == Rational(2 * m * (m + 1), 3)

# Encadrement (1) : cot² x < 1/x² < 1 + cot² x sur ]0, π/2[.
for x in (Rational(1, 100), Rational(1, 2), 1, Rational(3, 2)):
    assert cot(x) ** 2 < 1 / x**2 < 1 + cot(x) ** 2

# Les deux fractions tendent vers 1.
assert limit(2 * m_ * (2 * m_ - 1) / (2 * m_ + 1) ** 2, m_, oo) == 1
assert limit(4 * m_ * (m_ + 1) / (2 * m_ + 1) ** 2, m_, oo) == 1

# Résultat et conséquences.
assert Sum(1 / k**2, (k, 1, oo)).doit() == pi**2 / 6
assert simplify(pi**2 / 6 - pi**2 / 24 - pi**2 / 8) == 0
assert Sum(1 / (2 * k - 1) ** 2, (k, 1, oo)).doit() == pi**2 / 8
assert Sum((-1) ** (k + 1) / k**2, (k, 1, oo)).doit() == pi**2 / 12
for q in (1, 2, 3, 4):
    assert (zeta(2 * q) / pi ** (2 * q)).is_rational

print("Bâle : sin((2m+1)θ) = sin^{2m+1}θ P(cot²θ), somme des racines, encadrement, π²/8 et π²/12.")
