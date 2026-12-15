"""Vérifie les calculs de backend/courses/notes/demonstrations/formule-de-stirling.md."""

from sympy import (E, Rational, binomial, factorial, integrate, limit, log, oo, pi, series, simplify,
                   sin, sqrt, symbols)

n, h, t = symbols("n h t", positive=True)
p = symbols("p", positive=True, integer=True)

# Étape 1 : ln(u_{n+1}/u_n) = 1 - (n + 1/2) ln(1 + 1/n) = -1/(12 n²) + O(1/n³).
d = 1 - (1 / h + Rational(1, 2)) * log(1 + h)  # h = 1/n
assert series(d, h, 0, 3).removeO() == -h**2 / 12
assert series((1 / h + Rational(1, 2)) * log(1 + h), h, 0, 3).removeO() == 1 + h**2 / 12
assert Rational(1, 3) - Rational(1, 4) == Rational(1, 12)

# Étape 2 : Wallis. W_0 = π/2, W_1 = 1, W_{n+2} = (n+1)/(n+2) W_n et W_{2p} = (2p)!/(2^{2p} (p!)²) π/2.
W = lambda k: integrate(sin(t) ** k, (t, 0, pi / 2))
assert W(0) == pi / 2 and W(1) == 1
for k in range(0, 8):
    assert simplify(W(k + 2) - Rational(k + 1, k + 2) * W(k)) == 0
    assert simplify((k + 1) * W(k + 1) * W(k) - pi / 2) == 0
for q in range(0, 5):
    assert simplify(W(2 * q) - factorial(2 * q) / (2 ** (2 * q) * factorial(q) ** 2) * pi / 2) == 0

# Étape 3 : identification de C, et la formule elle-même.
C = symbols("C", positive=True)
assert simplify(pi / 2 * C * sqrt(2 * p) / (C**2 * p) * sqrt(p) - pi * sqrt(2) / (2 * C)) == 0
assert simplify((pi * sqrt(2) / (2 * sqrt(2 * pi)) - sqrt(pi) / 2)) == 0
for m in (10, 100, 1000):
    ratio = (factorial(m) / (sqrt(2 * pi * m) * (m / E) ** m)).evalf(30)
    # Remarque : 1 + 1/(12n) + O(1/n²).
    assert abs(ratio - (1 + Rational(1, 12 * m))) < Rational(1, m**2)

# Applications : C(2n, n) ~ 4^n / √(πn).
assert limit(binomial(2 * p, p) * sqrt(pi * p) / 4**p, p, oo) == 1

print("Stirling : -1/(12n²), intégrales de Wallis, C = √(2π), terme 1/(12n), C(2n, n).")
