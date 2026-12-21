"""Vérifie les calculs de backend/courses/notes/articles/theoreme-de-la-limite-monotone.md."""

from fractions import Fraction as F
from math import factorial, isqrt

from mpmath import agm, mp, mpf, sqrt as msqrt
from sympy import E, Rational, factorial as sfact, simplify, sqrt, symbols

mp.dps = 50
n = symbols("n", positive=True, integer=True)

# Erreur fréquente : u_n = -1/(n+1) croissante, majorée par 1, u_n < 0, de limite 0.
u = [F(-1, k + 1) for k in range(200)]
assert all(u[k] < u[k + 1] for k in range(199)) and all(x < 0 and x <= 1 for x in u)
assert abs(u[-1]) == F(1, 200)  # |u_n - 0| = 1/(n+1) → 0

# Troncatures de √2 : u_0 = 1, u_1 = 1,4, u_2 = 1,41, u_3 = 1,414 ; croissantes, < 2, irrationnel.
trunc = [F(isqrt(2 * 10 ** (2 * k)), 10**k) for k in range(40)]
assert trunc[:4] == [F(1), F(14, 10), F(141, 100), F(1414, 1000)]
assert all(trunc[k] <= trunc[k + 1] < 2 for k in range(39))
assert all(t * t < 2 < (t + F(1, 10**k)) ** 2 for k, t in enumerate(trunc))  # écart < 10^{-k} avec √2
assert not sqrt(2).is_rational

# Suites u_n = 0 et v_n = 1 + 1/(n+1) : croissante, décroissante, limites 0 et 1.
v = [1 + F(1, k + 1) for k in range(100)]
assert all(v[k + 1] < v[k] for k in range(99)) and all(x > 1 for x in v)

# Le nombre e : v_{n+1} - v_n = -1/(n (n+1) (n+1)!).
un = lambda m: sum(F(1, factorial(k)) for k in range(m + 1))
vn = lambda m: un(m) + F(1, m * factorial(m))
for m in range(1, 30):
    assert vn(m + 1) - vn(m) == F(-1, m * (m + 1) * factorial(m + 1))
    assert m * (m + 1) + m - (m + 1) ** 2 == -1
    assert un(m) < un(m + 1) and vn(m) - un(m) == F(1, m * factorial(m))
    assert Rational(un(m).numerator, un(m).denominator) < E < Rational(vn(m).numerator, vn(m).denominator)
expr = 1 / sfact(n + 1) + 1 / ((n + 1) * sfact(n + 1)) - 1 / (n * sfact(n))
assert simplify(expr + 1 / (n * (n + 1) * sfact(n + 1))) == 0
assert un(6) == F(1957, 720) and vn(6) == F(11743, 4320)
assert F(2718, 1000) < F(1957, 720) and F(11743, 4320) < F(27183, 10000)

# Moyenne arithmético-géométrique.
a_, b_ = symbols("a b", positive=True)
assert simplify((a_ + b_) / 2 - sqrt(a_ * b_) - (sqrt(a_) - sqrt(b_)) ** 2 / 2) == 0
# (√a - √b)²/2 = (a - b)² / (2 (√a + √b)²)
assert simplify((sqrt(a_) - sqrt(b_)) ** 2 / 2 - (a_ - b_) ** 2 / (2 * (sqrt(a_) + sqrt(b_)) ** 2)) == 0

for a0, b0 in [(mpf(2), mpf(1)), (mpf(10), mpf(1)), (mpf(3), mpf(3)), (mpf(7), mpf("0.01"))]:
    a, b = a0, b0
    for k in range(12):
        assert 0 < b <= a + mpf(10) ** -45
        assert a - b <= (a0 - b0) / 2**k + mpf(10) ** -45
        a1, b1 = (a + b) / 2, msqrt(a * b)
        assert a1 <= a + mpf(10) ** -45 and b1 >= b - mpf(10) ** -45 and a1 - b1 <= (a - b) / 2 + mpf(10) ** -45
        assert a1 - b1 <= (a - b) ** 2 / (8 * b) + mpf(10) ** -45
        a, b = a1, b1

a, b = mpf(2), mpf(1)
for _ in range(3):
    a, b = (a + b) / 2, msqrt(a * b)
assert abs(b - mpf("1.45679101")) < mpf("0.5e-8") and abs(a - mpf("1.45679105")) < mpf("0.5e-8")
assert mpf("1.4567910") < b < a < mpf("1.4567911")
M = agm(2, 1)
assert b <= M <= a and mpf("1.4567910") < M < mpf("1.4567911")
